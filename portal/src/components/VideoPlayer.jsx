import { createPortal } from 'react-dom';
import { forwardRef, useCallback, useEffect, useImperativeHandle, useMemo, useRef, useState } from 'react';
import { clock } from '../lib/format';
import { parseVtt } from '../lib/vtt';
import { savePrefs, usePrefs } from '../lib/progress';
import { crossedCheckin } from '../lib/checkins';
import Icon from './Icon';
import './VideoPlayer.css';

const SPEED_MIN = 0.5, SPEED_MAX = 3, SPEED_STEP = 0.05, SPEED_KEY_STEP = 0.25;
const SPEED_TICKS = [0.5, 1, 1.5, 2, 2.5, 3];
const fmtSpeed = (s) => `${Number(s.toFixed(2))}×`;

/**
 * Course video player.
 *  - captions from a WebVTT file, drawn by the player (toggle with CC or "c")
 *  - chapter markers: the seek bar is split into one segment per chapter, with
 *    a gap between segments; hovering shows the chapter title
 *  - previous / next chapter buttons and a chapter menu
 *  - playback speed slider, 0.5x to 3x in 0.05 steps
 *  - check-in questions: when normal playback crosses a check-in's time the video
 *    pauses and onCheckin(index) is called (once per viewing; seeking past one
 *    doesn't count). The page then passes the question card in as `overlay`,
 *    which is drawn over the video (also in full screen) and turns off the
 *    player's keyboard shortcuts while it's open.
 *
 * Props: src, captionsSrc, chapters [{start,end,title}], startAt, onTime(t, duration),
 *        onChapterChange(index), onEnded, checkins [{t, ...}], onCheckin(index), overlay
 * Ref:   seek(seconds), play(), pause(), time(), isPlaying()
 */
const VideoPlayer = forwardRef(function VideoPlayer(
  { src, captionsSrc, chapters = [], startAt = 0, onTime, onChapterChange, onEnded, title, checkins = [], onCheckin, overlay = null },
  ref,
) {
  const wrapRef = useRef(null);
  const videoRef = useRef(null);
  const barRef = useRef(null);
  const prefs = usePrefs();
  const [playing, setPlaying] = useState(false);
  const [time, setTime] = useState(0);
  const [duration, setDuration] = useState(0);
  const [buffered, setBuffered] = useState(0);
  const [cues, setCues] = useState([]);
  const [hover, setHover] = useState(null); // { x, t }
  const [dragging, setDragging] = useState(false);
  const [menu, setMenu] = useState(null); // 'speed' | 'chapters' | null
  const [idle, setIdle] = useState(false);
  const [fullscreen, setFullscreen] = useState(false);
  const [flash, setFlash] = useState(null); // brief centre feedback, e.g. "1.5x"
  const idleTimer = useRef();
  const flashTimer = useRef();

  const updatePrefs = useCallback((patch) => savePrefs(patch), []);

  // Chapters always cover the whole video; without any, the bar is one segment.
  const segments = useMemo(() => {
    const end = duration || chapters.at(-1)?.end || 0;
    if (!chapters.length) return [{ start: 0, end, title: '' }];
    return chapters.map((c, i) => ({ ...c, end: i === chapters.length - 1 ? Math.max(c.end, end) : chapters[i + 1].start }));
  }, [chapters, duration]);
  const total = segments.at(-1)?.end || 1;
  const chapterAt = useCallback(
    (t) => Math.max(0, segments.findIndex((c, i) => t >= c.start && (t < c.end || i === segments.length - 1))),
    [segments],
  );
  const current = chapterAt(time);

  useEffect(() => { onChapterChange?.(current); }, [current, onChapterChange]);

  // ---- captions -------------------------------------------------------------
  useEffect(() => {
    setCues([]);
    if (!captionsSrc) return;
    let live = true;
    fetch(captionsSrc).then((r) => (r.ok ? r.text() : '')).then((t) => live && setCues(parseVtt(t))).catch(() => {});
    return () => { live = false; };
  }, [captionsSrc]);
  const cue = prefs.captions && (playing || time > 0) ? cues.find((c) => time >= c.start && time < c.end) : null;

  // ---- media element wiring ---------------------------------------------------
  useEffect(() => {
    const v = videoRef.current;
    v.volume = prefs.volume;
    v.muted = prefs.muted;
  }, [prefs.volume, prefs.muted, src]);

  // Playback rate: applied once the slider settles, not on every pixel of a drag.
  // Chromium can stall its audio if the rate changes dozens of times a second.
  useEffect(() => {
    const id = setTimeout(() => {
      const v = videoRef.current;
      if (!v || v.playbackRate === prefs.speed) return;
      v.preservesPitch = true;
      v.playbackRate = prefs.speed;
    }, 120);
    return () => clearTimeout(id);
  }, [prefs.speed, src]);

  // Audio watchdog (Chromium/WebKit, which report decoded audio bytes): if the video
  // is playing and audible but no new audio has been decoded for 3 seconds, the
  // audio pipeline has stalled. Seeking to the current position restarts it.
  useEffect(() => {
    const v = videoRef.current;
    if (!playing || !v || typeof v.webkitAudioDecodedByteCount !== 'number') return;
    let last = v.webkitAudioDecodedByteCount, lastT = v.currentTime;
    const id = setInterval(() => {
      const bytes = v.webkitAudioDecodedByteCount, t = v.currentTime;
      const audible = !v.muted && v.volume > 0;
      const moving = t - lastT > 1;
      const nearEnd = v.duration && t > v.duration - 6;
      if (audible && moving && !nearEnd && last > 0 && bytes === last && !v.seeking) {
        v.currentTime = t; // re-sync: restarts audio decoding
      }
      last = bytes; lastT = t;
    }, 3000);
    return () => clearInterval(id);
  }, [playing, src]);

  // Smooth time updates while playing (timeupdate alone fires only ~4x a second).
  useEffect(() => {
    if (!playing) return;
    let raf;
    const tick = () => { const t = videoRef.current.currentTime; setTime(t); advance(t); raf = requestAnimationFrame(tick); };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [playing]);

  // ---- check-ins ----------------------------------------------------------------
  // lastT is the previous time reading. Seeks move it without checking, so only
  // normal playback can cross a check-in. `fired` holds the ones shown this viewing.
  const lastT = useRef(null);
  const fired = useRef(new Set());
  const qs = useRef({ checkins, onCheckin, overlay, on: prefs.checkins });
  qs.current = { checkins, onCheckin, overlay, on: prefs.checkins };
  const advance = (now) => {
    const v = videoRef.current;
    const { checkins: list, onCheckin: fire, overlay: open, on } = qs.current;
    if (!v) return;
    // While paused (or a card is open) keep the last reading: seeks update it
    // themselves, and a check-in fired at the same moment as another needs it.
    if (open || (v.paused && !v.seeking)) return;
    const prev = lastT.current;
    lastT.current = now;
    if (!on || v.seeking) return;
    const i = crossedCheckin(prev, now, list, fired.current);
    if (i < 0) return;
    fired.current.add(i);
    lastT.current = list[i].t; // a second check-in crossed in the same step still fires next
    v.pause();
    fire?.(i);
  };

  const lastReport = useRef(0);
  const onTimeUpdate = () => {
    const v = videoRef.current;
    if (!playing) setTime(v.currentTime);
    advance(v.currentTime);
    if (v.buffered.length) setBuffered(v.buffered.end(v.buffered.length - 1));
    if (Math.abs(v.currentTime - lastReport.current) > 2) {
      lastReport.current = v.currentTime;
      onTime?.(v.currentTime, v.duration);
    }
  };

  const seek = useCallback((t) => {
    const v = videoRef.current;
    const clamped = Math.min(Math.max(0, t), (v.duration || total) - 0.05);
    v.currentTime = clamped;
    lastT.current = clamped;
    setTime(clamped);
  }, [total]);

  const togglePlay = useCallback(() => {
    const v = videoRef.current;
    if (v.paused || v.ended) v.play().catch(() => {}); else v.pause();
  }, []);

  useImperativeHandle(ref, () => ({
    seek,
    play: () => videoRef.current.play().catch(() => {}),
    pause: () => videoRef.current.pause(),
    time: () => videoRef.current.currentTime,
    isPlaying: () => !videoRef.current.paused,
  }), [seek]);

  const showFlash = (text) => {
    setFlash(text);
    clearTimeout(flashTimer.current);
    flashTimer.current = setTimeout(() => setFlash(null), 700);
  };

  // "Previous" goes to the start of this chapter, or to the one before if we
  // are already within 3 seconds of the start (like a music player).
  const prevChapter = useCallback(() => {
    const i = chapterAt(videoRef.current.currentTime);
    const into = videoRef.current.currentTime - segments[i].start;
    seek(segments[into > 3 || i === 0 ? i : i - 1].start);
  }, [chapterAt, segments, seek]);
  const nextChapter = useCallback(() => {
    const i = chapterAt(videoRef.current.currentTime);
    if (i < segments.length - 1) seek(segments[i + 1].start);
  }, [chapterAt, segments, seek]);

  const setSpeed = useCallback((s) => {
    const n = Number((Math.round(Math.min(SPEED_MAX, Math.max(SPEED_MIN, s)) / SPEED_STEP) * SPEED_STEP).toFixed(2));
    updatePrefs({ speed: n });
    return n;
  }, [updatePrefs]);

  const toggleFullscreen = useCallback(() => {
    if (document.fullscreenElement) document.exitFullscreen();
    else wrapRef.current.requestFullscreen?.();
  }, []);
  useEffect(() => {
    const f = () => setFullscreen(document.fullscreenElement === wrapRef.current);
    document.addEventListener('fullscreenchange', f);
    return () => document.removeEventListener('fullscreenchange', f);
  }, []);

  // ---- keyboard ---------------------------------------------------------------
  useEffect(() => {
    const onKey = (e) => {
      if (e.target.closest('input, textarea, select, [contenteditable]') && e.target.type !== 'range') return;
      if (e.target.type === 'range' && e.key.startsWith('Arrow')) return; // the slider handles its own arrows
      if (!wrapRef.current?.isConnected) return;
      if (qs.current.overlay) return; // a question card is open: keys belong to it
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      const v = videoRef.current;
      const k = e.key;
      let handled = true;
      if (k === ' ' || k === 'k') togglePlay();
      else if (k === 'ArrowLeft' && e.shiftKey) prevChapter();
      else if (k === 'ArrowRight' && e.shiftKey) nextChapter();
      else if (k === 'ArrowLeft') { seek(v.currentTime - 5); showFlash('− 5s'); }
      else if (k === 'ArrowRight') { seek(v.currentTime + 5); showFlash('+ 5s'); }
      else if (k === 'j') { seek(v.currentTime - 10); showFlash('− 10s'); }
      else if (k === 'l') { seek(v.currentTime + 10); showFlash('+ 10s'); }
      else if (k === 'c') { updatePrefs({ captions: !prefs.captions }); showFlash(prefs.captions ? 'Captions off' : 'Captions on'); }
      else if (k === 'f') toggleFullscreen();
      else if (k === 'm') updatePrefs({ muted: !prefs.muted });
      else if (k === '>' || (k === '.' && e.shiftKey)) showFlash(fmtSpeed(setSpeed(prefs.speed + SPEED_KEY_STEP)));
      else if (k === '<' || (k === ',' && e.shiftKey)) showFlash(fmtSpeed(setSpeed(prefs.speed - SPEED_KEY_STEP)));
      else handled = false;
      if (handled) { e.preventDefault(); poke(); }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  });

  // ---- auto-hide controls -------------------------------------------------------
  const poke = () => {
    setIdle(false);
    clearTimeout(idleTimer.current);
    idleTimer.current = setTimeout(() => setIdle(true), 2600);
  };
  const controlsHidden = idle && playing && !menu && !dragging;

  // ---- seek bar ---------------------------------------------------------------
  const timeFromX = (clientX) => {
    const r = barRef.current.getBoundingClientRect();
    const f = Math.min(1, Math.max(0, (clientX - r.left) / r.width));
    return { t: f * total, x: Math.min(r.width - 70, Math.max(70, f * r.width)) };
  };
  const onBarDown = (e) => {
    e.preventDefault();
    barRef.current.setPointerCapture(e.pointerId);
    setDragging(true);
    seek(timeFromX(e.clientX).t);
  };
  const onBarMove = (e) => {
    const h = timeFromX(e.clientX);
    setHover(h);
    if (dragging) seek(h.t);
  };
  const onBarUp = (e) => {
    setDragging(false);
    barRef.current.releasePointerCapture?.(e.pointerId);
  };
  const hoverChapter = hover ? segments[chapterAt(hover.t)] : null;

  // When a speed menu or chapter menu is open, a click elsewhere closes it.
  useEffect(() => {
    if (!menu) return;
    const close = (e) => { if (!e.target.closest('.vp-menu, .vp-menu-btn')) setMenu(null); };
    window.addEventListener('pointerdown', close);
    return () => window.removeEventListener('pointerdown', close);
  }, [menu]);

  const volumeShown = prefs.muted ? 0 : prefs.volume;

  return (
    <div
      ref={wrapRef}
      className={`vp ${controlsHidden ? 'vp--idle' : ''} ${fullscreen ? 'vp--fs' : ''} ${overlay ? 'vp--card' : ''}`}
      onPointerMove={poke}
      onPointerLeave={() => { setHover(null); setIdle(true); }}
    >
      <video
        ref={videoRef}
        src={src}
        preload="metadata"
        playsInline
        onClick={togglePlay}
        onDoubleClick={toggleFullscreen}
        onPlay={() => { setPlaying(true); poke(); }}
        onPause={() => { setPlaying(false); onTime?.(videoRef.current.currentTime, videoRef.current.duration); }}
        onEnded={() => { setPlaying(false); onTime?.(videoRef.current.duration, videoRef.current.duration); onEnded?.(); }}
        onTimeUpdate={onTimeUpdate}
        onSeeking={() => { lastT.current = videoRef.current.currentTime; }}
        onProgress={onTimeUpdate}
        onLoadedMetadata={(e) => {
          setDuration(e.currentTarget.duration);
          e.currentTarget.preservesPitch = true;
          e.currentTarget.playbackRate = prefs.speed;
          if (startAt > 0) seek(startAt);
        }}
      />

      {!playing && time === 0 && (
        <button className="vp-bigplay" onClick={togglePlay} aria-label="Play">
          <Icon name="play" size={34} />
        </button>
      )}
      {flash && <div className="vp-flash">{flash}</div>}

      {cue && (
        <div className="vp-caption" aria-live="off">
          {cue.text.split('\n').map((line, i) => <span key={i}>{line}</span>)}
        </div>
      )}

      <div className="vp-controls" onPointerDown={(e) => e.stopPropagation()}>
        {/* chapter-segmented seek bar */}
        <div
          ref={barRef}
          className={`vp-bar ${dragging ? 'vp-bar--drag' : ''}`}
          onPointerDown={onBarDown}
          onPointerMove={onBarMove}
          onPointerUp={onBarUp}
          onPointerLeave={() => !dragging && setHover(null)}
          role="slider"
          aria-label="Seek"
          aria-valuemin={0}
          aria-valuemax={Math.round(total)}
          aria-valuenow={Math.round(time)}
          aria-valuetext={`${clock(time)} of ${clock(total)}`}
          tabIndex={0}
        >
          {segments.map((c, i) => {
            const len = c.end - c.start || 1;
            const played = Math.min(1, Math.max(0, (time - c.start) / len));
            const loaded = Math.min(1, Math.max(0, (buffered - c.start) / len));
            const hovered = hoverChapter === c && segments.length > 1;
            return (
              <div key={i} className={`vp-seg ${hovered ? 'vp-seg--hover' : ''}`} style={{ flexGrow: len }}>
                <div className="vp-seg-loaded" style={{ transform: `scaleX(${loaded})` }} />
                <div className="vp-seg-played" style={{ transform: `scaleX(${played})` }} />
                {i === current && <div className="vp-thumb" style={{ left: `${played * 100}%` }} />}
              </div>
            );
          })}
          {prefs.checkins && checkins.map((c, i) => (
            <span key={`q${i}`} className="vp-qmark" style={{ left: `${(c.t / total) * 100}%` }} />
          ))}
          {hover && (
            <div className="vp-tip" style={{ left: hover.x }}>
              {hoverChapter?.title && <div className="vp-tip-title">{hoverChapter.title}</div>}
              <div className="vp-tip-time">{clock(hover.t)}</div>
            </div>
          )}
        </div>

        <div className="vp-row">
          <button className="vp-btn" onClick={togglePlay} aria-label={playing ? 'Pause (k)' : 'Play (k)'} title={playing ? 'Pause (k)' : 'Play (k)'}>
            <Icon name={playing ? 'pause' : 'play'} />
          </button>
          {segments.length > 1 && (
            <>
              <button className="vp-btn" onClick={prevChapter} aria-label="Previous chapter" title="Previous chapter (Shift + ←)">
                <Icon name="prev" />
              </button>
              <button className="vp-btn" onClick={nextChapter} disabled={current >= segments.length - 1} aria-label="Next chapter" title="Next chapter (Shift + →)">
                <Icon name="next" />
              </button>
            </>
          )}

          <div className="vp-volume">
            <button className="vp-btn" onClick={() => updatePrefs({ muted: !prefs.muted })} aria-label="Mute (m)" title="Mute (m)">
              <Icon name={volumeShown === 0 ? 'mute' : 'volume'} />
            </button>
            <input
              type="range" min={0} max={1} step={0.05} value={volumeShown}
              onChange={(e) => updatePrefs({ volume: +e.target.value, muted: +e.target.value === 0 })}
              aria-label="Volume"
              style={{ '--fill': `${volumeShown * 100}%` }}
            />
          </div>

          <span className="vp-time">{clock(time)} <span>/ {clock(total)}</span></span>

          {segments.length > 1 && (
            <button className="vp-chapter-label vp-menu-btn" onClick={() => setMenu(menu === 'chapters' ? null : 'chapters')} title="Chapters">
              <span className="vp-dot">•</span>
              <span className="vp-chapter-text">{segments[current].title}</span>
              <Icon name="chevron" size={16} />
            </button>
          )}

          <div className="vp-spacer" />

          <button
            className={`vp-btn vp-cc ${prefs.captions ? 'vp-cc--on' : ''}`}
            onClick={() => updatePrefs({ captions: !prefs.captions })}
            disabled={!cues.length}
            aria-pressed={prefs.captions}
            aria-label="Captions (c)" title="Captions (c)"
          >CC</button>

          <button className="vp-btn vp-speed-btn vp-menu-btn" onClick={() => setMenu(menu === 'speed' ? null : 'speed')} aria-label="Playback speed" title="Playback speed (< >)">
            {fmtSpeed(prefs.speed)}
          </button>

          <button className="vp-btn" onClick={toggleFullscreen} aria-label="Full screen (f)" title="Full screen (f)">
            <Icon name={fullscreen ? 'shrink' : 'expand'} />
          </button>
        </div>

        {menu === 'speed' && (
          <div className="vp-menu vp-menu--speed">
            <div className="vp-menu-head">
              <span>Playback speed</span>
              <strong>{fmtSpeed(prefs.speed)}</strong>
            </div>
            <input
              type="range" min={SPEED_MIN} max={SPEED_MAX} step={SPEED_STEP} value={prefs.speed}
              onChange={(e) => setSpeed(+e.target.value)}
              aria-label="Playback speed"
              style={{ '--fill': `${((prefs.speed - SPEED_MIN) / (SPEED_MAX - SPEED_MIN)) * 100}%` }}
              autoFocus
            />
            <div className="vp-speed-ticks">
              {SPEED_TICKS.map((s) => (
                <button key={s} className={s === prefs.speed ? 'on' : ''} onClick={() => setSpeed(s)}
                  style={{ left: `${((s - SPEED_MIN) / (SPEED_MAX - SPEED_MIN)) * 100}%` }}>{s}×</button>
              ))}
            </div>
          </div>
        )}

        {menu === 'chapters' && (
          <div className="vp-menu vp-menu--chapters">
            <div className="vp-menu-head"><span>Chapters</span><span>{segments.length}</span></div>
            <ol>
              {segments.map((c, i) => (
                <li key={i}>
                  <button className={i === current ? 'on' : ''} onClick={() => { seek(c.start); setMenu(null); }}>
                    <span className="n">{i + 1}</span>
                    <span className="t">{c.title}</span>
                    <span className="s">{clock(c.start)}</span>
                  </button>
                </li>
              ))}
            </ol>
          </div>
        )}
      </div>
      {title && fullscreen && <div className="vp-fs-title">{title}</div>}
      {overlay && (fullscreen
        ? <div className="vp-overlay" onPointerDown={(e) => e.stopPropagation()}>{overlay}</div>
        // Outside full screen the question opens over the whole page, so code has room.
        : createPortal(<div className="vp-overlay vp-overlay--page">{overlay}</div>, document.body))}
    </div>
  );
});

export default VideoPlayer;
