import { useCallback, useMemo, useRef, useState } from 'react';
import { Link, Navigate, useParams, useSearchParams } from 'react-router-dom';
import VideoPlayer from '../components/VideoPlayer';
import VideoRow from '../components/VideoRow';
import CheckinCard from '../components/CheckinCard';
import TutorSlot from '../components/TutorSlot';
import NextStepChoice, { conceptsDone } from '../components/NextStepChoice';
import Icon from '../components/Icon';
import { TourOffer } from '../components/Tour';
import Md from '../lib/Md';
import { allVideos, captionsSrc, findUnit, findVideo, KIND_LABEL, sectionOf, SECTIONS, videoSrc } from '../lib/course';
import { getProgress, markWatched, saveCheckin, savePrefs, saveProgress, useCheckins, usePrefs, useProgress } from '../lib/progress';
import { checkinKey, scoreFor } from '../lib/checkins';
import { LABS } from '../lib/labs';
import { clock, minutes } from '../lib/format';

const SHORTCUTS = [
  ['Space / K', 'Play or pause'],
  ['← →', 'Back or forward 5 seconds'],
  ['J / L', 'Back or forward 10 seconds'],
  ['Shift + ← →', 'Previous or next chapter'],
  ['C', 'Captions on or off'],
  ['< >', 'Slower or faster'],
  ['F', 'Full screen'],
  ['M', 'Mute'],
];

export default function Watch() {
  const { slug } = useParams();
  const [params] = useSearchParams();
  const video = findVideo(slug);
  const player = useRef(null);
  const [chapter, setChapter] = useState(0);
  const allProgress = useProgress();
  const progress = allProgress[slug];
  const prefs = usePrefs();
  const results = useCheckins()[slug] || {};
  // The open check-in card: { index, resume } (resume: play again when it closes).
  const [card, setCard] = useState(null);
  const [cardDraft, setCardDraft] = useState(null); // what the student has chosen or typed so far

  // Start from ?t=seconds if given, else resume where the student left off
  // (unless they'd basically finished it).
  const startAt = useMemo(() => {
    const t = Number(params.get('t'));
    if (t > 0) return t;
    const p = getProgress(slug);
    if (p?.position > 10 && p.duration && p.position < p.duration - 15) return p.position;
    return 0;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [slug]);

  const onTime = useCallback((t, d) => saveProgress(slug, t, d), [slug]);
  // Reached during playback: the player has already paused.
  const onCheckin = useCallback((index) => setCard({ index, resume: true }), []);

  if (!video || !video.available) return <Navigate to={video ? `/unit/${video.unit}` : '/'} replace />;

  const unit = findUnit(video.unit);
  const section = sectionOf(video);
  // Concept videos lead to concept videos; a guide video is reached only from its lab
  // page's task sections, and leads back there.
  const isGuide = video?.kind === 'lab';
  const ready = allVideos.filter((v) => v.available && v.kind !== 'lab');
  const here = ready.findIndex((v) => v.slug === slug);
  const sameUnit = (v) => v && v.unit === video?.unit;
  const prevVideo = isGuide ? null : ready[here - 1];
  const nextVideo = isGuide || !sameUnit(ready[here + 1]) ? null : ready[here + 1];
  const lastConcept = !isGuide && !nextVideo;
  const upNext = isGuide ? [] : ready.slice(here + 1, here + 4).filter(sameUnit);
  const labPage = isGuide ? LABS.find((l) => l.guide === video.id) : null;
  const buildsOn = (video.buildsOn || '').split(/,\s*/).filter(Boolean).map((ref) => {
    const v = allVideos.find((x) => x.id === ref.trim());
    if (v?.available) return <Link key={ref} to={`/watch/${v.slug}`} className="ref">{v.id} {v.title}</Link>;
    const u = ref.match(/^Unit (\d+)$/);
    if (u) return <Link key={ref} to={`/unit/${u[1]}`} className="ref">{ref}</Link>;
    return <span key={ref} className="ref ref--plain">{v ? `${v.id} ${v.title}` : ref}</span>;
  });

  const jump = (t) => { player.current?.seek(t); player.current?.play(); };

  const checkins = video.checkins || [];
  const score = scoreFor(checkins, results);
  // Opened again from the list under the video: pause, and resume afterwards only
  // if the video was playing.
  const openCheckin = (index) => {
    const playing = player.current?.isPlaying();
    player.current?.pause();
    setCard({ index, resume: playing });
  };
  const closeCard = () => {
    const resume = card?.resume;
    setCard(null);
    setCardDraft(null);
    if (resume) player.current?.play();
  };
  const current = card && checkins[card.index];
  const overlay = current ? (
    <CheckinCard
      key={card.index}
      checkin={current}
      number={card.index + 1}
      total={checkins.length}
      onAnswer={(r) => saveCheckin(slug, checkinKey(current), r)}
      onSkip={() => {
        if (!results[checkinKey(current)]) saveCheckin(slug, checkinKey(current), { correct: null, skipped: true });
        closeCard();
      }}
      onContinue={closeCard}
      onTurnOff={() => { savePrefs({ checkins: false }); closeCard(); }}
      onState={setCardDraft}
    />
  ) : null;

  return (
    <div className="page page--watch">
      <div className="watch">
        <div className="watch-main">
          {video.slug === allVideos.find((v) => v.available)?.slug && <TourOffer lead="Before you start: a 2-minute tour of the site" />}
          <VideoPlayer
            key={slug}
            ref={player}
            src={videoSrc(video)}
            captionsSrc={video.captions ? captionsSrc(video) : null}
            chapters={video.chapters}
            startAt={startAt}
            onTime={onTime}
            onChapterChange={setChapter}
            title={`${video.id} · ${video.title}`}
            checkins={checkins}
            onCheckin={onCheckin}
            overlay={overlay}
          />

          <div className="watch-head">
            <div>
              <p className="eyebrow">
                <span className={`pill pill--${section.key}`}>{video.id}</span>
                {KIND_LABEL[video.kind]} · {minutes(video.duration)}
                {video.draft && <span className="tag">draft render</span>}
              </p>
              <h1>{video.title}</h1>
            </div>
            <div className="watch-actions">
              <button className={`btn ${progress?.watched ? 'btn--done' : ''}`} onClick={() => markWatched(slug, !progress?.watched)}>
                <Icon name="check" size={16} /> {progress?.watched ? 'Watched' : 'Mark as watched'}
              </button>
              {prevVideo && (
                <Link to={`/watch/${prevVideo.slug}`} className="btn" title={`${prevVideo.id} ${prevVideo.title}`}>
                  <Icon name="back" size={16} /> {prevVideo.id}
                </Link>
              )}
              {nextVideo && (
                <Link to={`/watch/${nextVideo.slug}`} className="btn btn--primary">
                  Next: {nextVideo.id} <Icon name="chevron" size={16} />
                </Link>
              )}
              {lastConcept && (
                <button className="btn btn--primary" onClick={() => document.getElementById('next-choice')?.scrollIntoView({ behavior: 'smooth', block: 'center' })}>
                  Next: practice or labs <Icon name="chevron" size={16} />
                </button>
              )}
              {labPage && (
                <Link to={`/lab/${labPage.key}`} className="btn btn--primary">
                  <Icon name="back" size={16} /> Back to the {labPage.title} page
                </Link>
              )}
            </div>
          </div>

          {video.teaches && (
            <section className="card">
              <h2>In this video</h2>
              <p className="teaches"><Md text={video.teaches} /></p>
              {buildsOn.length > 0 && video.buildsOn !== 'nothing' && (
                <p className="builds-on"><span>Builds on</span> {buildsOn}</p>
              )}
            </section>
          )}

          {checkins.length > 0 && (
            <section className="card ci-list">
              <h2>
                Check-in questions
                <span>{score.answered ? `${score.right} of ${checkins.length} right` : `${checkins.length} in this video`}</span>
              </h2>
              <ol>
                {checkins.map((c, i) => {
                  const r = results[checkinKey(c)];
                  const status = !r ? ['', 'Not answered yet'] : r.correct == null ? ['', 'Skipped'] : r.correct ? ['right', 'Right'] : ['wrong', 'Not quite'];
                  return (
                    <li key={i}>
                      <button className="ci-time" onClick={() => { player.current?.seek(Math.max(0, c.t - 20)); }} title="Go to just before this question">{clock(c.t)}</button>
                      <span className="ci-q">{c.question}</span>
                      <span className={`ci-status ${status[0] ? `ci-status--${status[0]}` : ''}`}>{status[1]}</span>
                      <button className="btn btn--small" onClick={() => openCheckin(i)}>{r ? 'Try again' : 'Open'}</button>
                    </li>
                  );
                })}
              </ol>
              <div className="ci-list-foot">
                <label className="ci-toggle">
                  <input type="checkbox" checked={prefs.checkins} onChange={(e) => savePrefs({ checkins: e.target.checked })} />
                  Pause the video for these questions (all videos)
                </label>
              </div>
            </section>
          )}

          <TutorSlot surface="watch" context={{
            video,
            checkin: current ? { ...current, number: card.index + 1, draft: cardDraft } : null,
            time: () => player.current?.time(),
            pause: () => player.current?.pause(),
            play: () => player.current?.play(),
            seek: (t) => player.current?.seek(t),
          }} />

          <details className="card shortcuts">
            <summary>Keyboard shortcuts</summary>
            <dl>{SHORTCUTS.map(([k, d]) => <div key={k}><dt>{k}</dt><dd>{d}</dd></div>)}</dl>
          </details>
        </div>

        <aside className="watch-side">
          {video.chapters?.length > 1 && (
            <section className="card chapters">
              <h2>Chapters <span>{video.chapters.length}</span></h2>
              <ol>
                {video.chapters.map((c, i) => (
                  <li key={i}>
                    <button className={i === chapter ? 'on' : ''} onClick={() => jump(c.start)}>
                      <span className="n">{i + 1}</span>
                      <span className="t">{c.title}</span>
                      <span className="s">{clock(c.start)}</span>
                    </button>
                  </li>
                ))}
              </ol>
            </section>
          )}

          {!isGuide && (lastConcept || conceptsDone(video.unit, allProgress)) && (
            <section className="card" id="next-choice"><NextStepChoice unit={video.unit} compact title={`Unit ${video.unit} concepts done: next`} /></section>
          )}
          {upNext.length > 0 && (
            <section className="card">
              <h2>Up next</h2>
              {upNext.map((v) => <VideoRow key={v.id} video={v} compact />)}
            </section>
          )}
        </aside>
      </div>
    </div>
  );
}
