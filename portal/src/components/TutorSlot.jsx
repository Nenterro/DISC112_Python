// The AI tutor (Phase B, see DESIGN.md). It lives in a dock on the right of every page
// (components/TutorDock.jsx). Pages tell it what they show by placing a slot, which
// draws nothing itself:
//   <TutorSlot surface="watch"  context={{ video, time, pause, play, seek }} />
//   <TutorSlot surface="folder" context={{ folderName, folder, snapFiles, files, file }} />
//   <TutorSlot surface="lab"    context={{ lab, task, folderName, folder, snapFiles, files, file }} />
// With VITE_TUTOR_URL unset the dock is not shown. When the service is off or over a cap
// it shows "The tutor is resting" and the rest of the page works as normal.
import { useCallback, useEffect, useRef, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import Icon from './Icon';
import CreateFile from './CreateFile';
import Markdown from '../lib/markdown';
import { clock } from '../lib/format';
import {
  appendMessages, blocksOf, chapterAt, clearConversation, pendingCalls,
  questionOf, resultsById, sendTurn, studentContext, tutorStatus, useConversation, videoById,
} from '../lib/tutor';
import { latestTutorContext, useRegisterTutorPage } from '../lib/tutorPage';
import './Tutor.css';

const RESTING = 'The tutor is resting; try again later.';
const baseName = (p) => String(p || '').split(/[\\/]/).pop();

export default function TutorSlot({ surface, context = {} }) {
  useRegisterTutorPage(surface, context);
  return null;
}

// Ask the dock a question from anywhere on the site (e.g. "Explain my answer" on a check-in).
export function askTutor(text, extra = {}) {
  window.dispatchEvent(new CustomEvent('disc112:ask-tutor', { detail: { text, extra } }));
}

export function TutorPanel({ surface, context = {}, onClose }) {
  const navigate = useNavigate();
  const { messages = [] } = useConversation();
  const [status, setStatus] = useState(null);
  const [draft, setDraft] = useState('');
  const [moment, setMoment] = useState(null);      // { time, chapter } for "Ask about this moment"
  const [live, setLive] = useState(null);          // { text, status } while a reply streams in
  const [notice, setNotice] = useState(null);      // { kind, text }: errors, refusals; not stored
  const [busy, setBusy] = useState(false);
  const [preview, setPreview] = useState(null);    // a proposed file open in Create file
  const handled = useRef(new Set());               // tool_use ids already answered from this page
  const abortRef = useRef(null);
  const inputRef = useRef(null);
  const logRef = useRef(null);
  const ctxRef = useRef(context);
  ctxRef.current = latestTutorContext() || context; // newest player closures

  useEffect(() => { let on = true; tutorStatus().then((s) => on && setStatus(s)); return () => { on = false; }; }, []);
  useEffect(() => () => abortRef.current?.abort(), []);
  // Keep the newest message in view.
  useEffect(() => { const el = logRef.current; if (el) el.scrollTop = el.scrollHeight; }, [messages.length, live?.text, live?.status, notice]);

  // ---- one request ------------------------------------------------------------------
  const run = useCallback(async (turn) => {
    setBusy(true);
    setNotice(null);
    setLive({ text: '', status: null });
    const ac = new AbortController();
    abortRef.current = ac;
    let handoff = null;
    await sendTurn(turn, {
      signal: ac.signal,
      onEvent: (e) => {
        if (e.type === 'text') setLive((l) => ({ ...(l || {}), text: (l?.text || '') + e.text }));
        else if (e.type === 'status') setLive((l) => ({ ...(l || {}), status: e.text }));
        else if (e.type === 'commit') { appendMessages(e.messages); setLive(null); }
        else if (e.type === 'browser_tools') handoff = e.calls;
        else if (e.type === 'refusal') setNotice({ kind: 'refusal', text: 'I can\'t help with that one. Try asking about the course in a different way, or ask your TA.' });
        else if (e.type === 'error') {
          setNotice({ kind: e.code, text: e.message || RESTING });
          if (e.code === 'resting') tutorStatus(true).then(setStatus);
        } else if (e.type === 'done' && e.stop === 'max_tokens') {
          setNotice({ kind: 'cut', text: 'That reply was cut short. Ask for the rest, or ask about a smaller part.' });
        }
      },
    });
    abortRef.current = null;
    setLive(null);
    setBusy(false);
    if (handoff) answerCalls(handoff, true);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // ---- browser-side tools -------------------------------------------------------------
  const findFile = (path) => {
    const files = ctxRef.current.files;
    if (!files) return null;
    const want = String(path).replace(/^\.?[\\/]/, '').toLowerCase();
    return files.find((f) => f.path.toLowerCase() === want) || files.find((f) => f.name.toLowerCase() === baseName(want).toLowerCase()) || null;
  };
  // The tutor may read any file in the connected folder: connecting it was the consent.
  const readResult = (call) => {
    if (!ctxRef.current.files) return { tool_use_id: call.id, status: 'no_folder' };
    const f = findFile(call.input?.path);
    if (!f || f.text == null) return { tool_use_id: call.id, status: 'not_found' };
    return { tool_use_id: call.id, status: 'read', path: f.path, text: f.text };
  };

  function answerCalls(calls, fresh) {
    const todo = calls.filter((c) => !handled.current.has(c.id));
    if (!todo.length) return;
    todo.forEach((c) => handled.current.add(c.id));
    const results = [];
    for (const c of todo) {
      const input = c.input || {};
      if (c.name === 'seek_video') {
        results.push({ tool_use_id: c.id, status: videoById(input.video_id)?.available ? 'shown' : 'not_available' });
      } else if (c.name === 'propose_file') {
        results.push({ tool_use_id: c.id, status: 'shown' });
        if (fresh) setPreview({ name: baseName(input.path), text: String(input.content || '') });
      } else if (c.name === 'read_student_file') {
        results.push(readResult(c));
      }
    }
    run({ kind: 'tool_results', results });
  }

  // A reload (or another page) left the tutor waiting on this browser: answer now.
  useEffect(() => {
    if (!status?.available || busy) return;
    const pending = pendingCalls(messages);
    if (pending.length) answerCalls(pending, false);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [status?.available, messages.length]);

  // ---- asking ----------------------------------------------------------------------------
  const ask = (text, extra = {}) => {
    const q = text.trim();
    if (!q || busy) return;
    const ctx = { ...ctxRef.current, ...(moment ? { momentTime: moment.time } : {}) };
    setDraft('');
    setMoment(null);
    run({ kind: 'ask', text: q, context: studentContext(surface, ctx), ...extra });
  };
  // "Explain this" buttons elsewhere on the page send their question here.
  const askRef = useRef(null);
  askRef.current = ask;
  useEffect(() => {
    const on = (e) => askRef.current?.(e.detail.text, e.detail.extra || {});
    window.addEventListener('disc112:ask-tutor', on);
    return () => window.removeEventListener('disc112:ask-tutor', on);
  }, []);

  const askMoment = () => {
    const c = latestTutorContext() || context;
    c.pause?.();
    const time = c.time?.();
    setMoment({ time, chapter: chapterAt(c.video, time)?.title });
    setTimeout(() => inputRef.current?.focus(), 0);
  };
  const file = context.file;
  const askFile = () => {
    if (!file || file.text == null) return;
    ask('Help me find the problem in this file.', { file: { path: file.path, text: file.text } });
  };
  const startOver = () => {
    if (messages.length && !confirm('Start a new conversation? This one is cleared from this device.')) return;
    abortRef.current?.abort();
    clearConversation();
    handled.current = new Set();
    setNotice(null);
  };

  if (!status) return null;
  if (!status.available && !messages.length) {
    return (
      <section className="tutor tutor--resting" aria-live="polite">
        <h2><span className="tutor-title"><Icon name="puzzle" size={16} /> Tutor</span>{onClose && <CloseBtn onClose={onClose} />}</h2>
        <p className="muted">{RESTING} Everything else on this page works as normal.</p>
      </section>
    );
  }

  const results = resultsById(messages);
  const video = context.video;
  const folderOn = Array.isArray(context.files);
  const seesWhat = surface === 'watch'
    ? <>this video ({video?.id}), where you are in it, any question open over it, and your progress (videos watched, check-in scores).</>
    : <>which page you're on{context.lab ? ` (${context.lab.title})` : ''}, the file you have open, and your progress.{' '}
      {folderOn
        ? <strong className="tutor-folder-note">It can read any file in your connected folder{context.folderName ? ` (${context.folderName})` : ''}.</strong>
        : 'Connect your lab folder and it can read your files too.'}</>;
  return (
    <section className="tutor" aria-label="Tutor">
      <h2>
        <span className="tutor-title"><Icon name="puzzle" size={16} /> Ask the tutor</span>
        <span className="tutor-head-right">
          {messages.length > 0 && <button className="tutor-link" onClick={startOver}>New conversation</button>}
          {onClose && <CloseBtn onClose={onClose} />}
        </span>
      </h2>
      <p className="tutor-sees"><Icon name="lock" size={13} /> <span><strong>The tutor can see</strong> {seesWhat}</span></p>

      <div className="tutor-actions">
        {surface === 'watch' && video && (
          <button className="btn btn--small" onClick={askMoment} disabled={busy}><Icon name="pause" size={13} /> Ask about this moment</button>
        )}
        {surface !== 'watch' && file?.text != null && (
          <button className="btn btn--small" onClick={askFile} disabled={busy}><Icon name="search" size={13} /> Help me find the problem in {file.name}</button>
        )}
      </div>

      <div className="tutor-log" ref={logRef} aria-live="polite">
          {!(messages.length > 0 || live || notice) && (
            <div className="tutor-empty">
              <p>Ask anything about Python, a video, a lab task or your own code.</p>
              <p className="tutor-small">It gives hints first, and writes code only if you ask for it and say yes.</p>
            </div>
          )}
          {messages.map((m, i) => (m.role === 'user'
            ? <UserTurn key={i} message={m} />
            : <AssistantTurn key={i} message={m} results={results} onPreview={setPreview}
                onSeek={(v, t) => {
                  const c = latestTutorContext() || context;
                  if (surface === 'watch' && video?.id === v.id && c.seek) { c.seek(t); c.play?.(); window.scrollTo({ top: 0, behavior: 'smooth' }); }
                  else navigate(`/watch/${v.slug}?t=${Math.floor(t)}`);
                }} />))}
          {live && (
            <div className="tutor-msg tutor-msg--tutor tutor-msg--live">
              {live.text ? <Markdown text={live.text} /> : null}
              <p className="tutor-thinking"><span className="tutor-dots" />{live.status || (live.text ? 'Writing…' : 'Thinking…')}</p>
            </div>
          )}
          {notice && <p className={`tutor-notice tutor-notice--${notice.kind}`}>{notice.text}</p>}
      </div>

      {status.available || messages.length ? (
        <form className="tutor-form" onSubmit={(e) => { e.preventDefault(); ask(draft); }}>
          {moment && (
            <div className="tutor-moment">
              <Icon name="pause" size={12} /> About {clock(moment.time || 0)}{moment.chapter ? ` · ${moment.chapter}` : ''}
              <button type="button" aria-label="Don't ask about this moment" onClick={() => setMoment(null)}><Icon name="x" size={12} /></button>
            </div>
          )}
          <textarea
            ref={inputRef}
            value={draft}
            rows={2}
            maxLength={status.limits?.maxQuestionChars || 2000}
            placeholder={moment ? 'What would you like to know about this moment?' : 'Ask about Python, a video or a lab task…'}
            onChange={(e) => setDraft(e.target.value)}
            onKeyDown={(e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); ask(draft); } }}
          />
          <div className="tutor-form-row">
            <span className="tutor-hint">Hints first: the tutor writes code only if you ask and say yes.</span>
            {busy
              ? <button type="button" className="btn btn--small" onClick={() => abortRef.current?.abort()}>Stop</button>
              : <button type="submit" className="btn btn--small btn--primary" disabled={!draft.trim()}>Send</button>}
          </div>
        </form>
      ) : null}

      {preview && (
        <CreateFile
          proposed={preview}
          folder={context.folder || null}
          snapFiles={context.snapFiles || null}
          onClose={() => setPreview(null)}
        />
      )}
    </section>
  );
}

function CloseBtn({ onClose }) {
  return <button className="tutor-close" onClick={onClose} aria-label="Hide the tutor" title="Hide the tutor"><Icon name="x" size={15} /></button>;
}

function UserTurn({ message }) {
  const { text, shared } = questionOf(message);
  if (!text && !shared.length) return null; // tool results: shown on the tutor's side
  return (
    <div className="tutor-msg tutor-msg--you">
      {shared.map((p) => <span key={p} className="tutor-chip"><Icon name="file" size={12} /> Sent {p}</span>)}
      {text && <p>{text}</p>}
    </div>
  );
}

function AssistantTurn({ message, results, onPreview, onSeek }) {
  const parts = blocksOf(message).filter((b) => (b.type === 'text' && b.text.trim()) || b.type === 'tool_use');
  if (!parts.length) return null;
  return (
    <div className="tutor-msg tutor-msg--tutor">
      {parts.map((b, i) => (b.type === 'text'
        ? <Markdown key={i} text={b.text} />
        : <ToolUse key={i} use={b} result={results.get(b.id)} onPreview={onPreview} onSeek={onSeek} />))}
    </div>
  );
}

function ToolUse({ use, result, onPreview, onSeek }) {
  const input = use.input || {};
  const body = typeof result?.content === 'string' ? result.content : '';
  switch (use.name) {
    case 'seek_video': {
      const v = videoById(input.video_id);
      if (!v?.available) return null;
      const ch = chapterAt(v, Number(input.t));
      return (
        <button className="tutor-seek" onClick={() => onSeek(v, Number(input.t))}>
          <Icon name="play" size={13} /> Show me: {v.id} at {clock(Number(input.t))}{ch ? ` · ${ch.title}` : ''}
        </button>
      );
    }
    case 'propose_file':
      return (
        <div className="tutor-tool">
          <Icon name="file" size={14} /> <span>Suggested file: <strong>{baseName(input.path)}</strong></span>
          <button className="btn btn--small" onClick={() => onPreview({ name: baseName(input.path), text: String(input.content || '') })}>Preview</button>
        </div>
      );
    case 'read_student_file':
      return (
        <p className="tutor-tool tutor-tool--muted">
          <Icon name="file" size={13} />
          {!result ? `Reading ${input.path}…`
            : body.includes('<shared_file') ? `Read ${body.match(/path="([^"]*)"/)?.[1] || input.path} from your lab folder`
              : body.includes('No lab folder') ? `Couldn't read ${input.path}: no lab folder connected here`
                : `Couldn't find ${input.path} in your lab folder`}
        </p>
      );
    case 'get_transcript': {
      const v = videoById(input.video_id);
      return <p className="tutor-tool tutor-tool--muted"><Icon name="play" size={12} /> Checked video {v?.id || input.video_id}, {clock(Number(input.from_s))}–{clock(Number(input.to_s))}</p>;
    }
    case 'get_lab_task':
      return <p className="tutor-tool tutor-tool--muted"><Icon name="book" size={12} /> Checked the lab sheet ({input.lab}, {input.task})</p>;
    default:
      return null;
  }
}
