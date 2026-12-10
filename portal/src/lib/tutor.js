// The AI tutor, browser side (Phase B). The service (portal/tutor-server) keeps no
// conversation: this device stores it, full content blocks included (thinking blocks
// too, unchanged), and sends it with every question.
//
//   VITE_TUTOR_URL   where the service is, e.g. https://tutor.example.com, or "/" for the same site. Unset: no tutor.
//
// Stored per device (localStorage):
//   disc112.device.v1      a random id (no login); the service only sends a hash of it on
//   disc112.tutor.v1       the conversation: { messages, updatedAt }
//
// Files: when a lab folder is connected, the tutor may read any file in it (connecting
// the folder is the student's consent; the panel says so). Their names go with each
// question; a file's text only when the tutor reads it or the student asks about it.
import { useSyncExternalStore } from 'react';
import { allVideos, findVideo } from './course';
import { getAllCheckins, getAllProgress, getOnboarding } from './progress';
import { scoreFor } from './checkins';

// "/" means the tutor is served by the same site (the server's nginx proxies /api/tutor).
const RAW_TUTOR_URL = import.meta.env.VITE_TUTOR_URL || '';
export const TUTOR_URL = RAW_TUTOR_URL.replace(/\/$/, '');
export const TUTOR_ON = RAW_TUTOR_URL !== '';

export const BROWSER_TOOLS = new Set(['read_student_file', 'propose_file', 'seek_video']);

// ---- device id ------------------------------------------------------------------------
export function deviceId() {
  let id = localStorage.getItem('disc112.device.v1');
  if (!id || !/^[A-Za-z0-9_-]{8,64}$/.test(id)) {
    id = (crypto.randomUUID?.() || `${Date.now()}-${Math.random().toString(36).slice(2)}`).replace(/[^A-Za-z0-9_-]/g, '');
    localStorage.setItem('disc112.device.v1', id);
  }
  return id;
}

// ---- small stores -------------------------------------------------------------------------
function store(key, fallback) {
  const read = () => { try { return JSON.parse(localStorage.getItem(key)) ?? fallback; } catch { return fallback; } };
  let state = read();
  const listeners = new Set();
  // Another tab changed it: follow.
  window.addEventListener('storage', (e) => { if (e.key === key) { state = read(); listeners.forEach((l) => l()); } });
  return {
    get: () => state,
    set(next) {
      state = next;
      try { localStorage.setItem(key, JSON.stringify(state)); } catch { /* full: kept in memory for this visit */ }
      listeners.forEach((l) => l());
    },
    use: () => useSyncExternalStore((l) => { listeners.add(l); return () => listeners.delete(l); }, () => state),
  };
}

const convo = store('disc112.tutor.v1', { messages: [] });
export const useConversation = convo.use;
export const getMessages = () => convo.get().messages || [];
export const appendMessages = (msgs) => convo.set({ messages: [...getMessages(), ...msgs], updatedAt: Date.now() });
export const clearConversation = () => convo.set({ messages: [], updatedAt: Date.now() });

// The old "Share this file?" permissions are no longer used.
try { localStorage.removeItem('disc112.tutorShare.v1'); } catch { /* ignore */ }

// ---- what the tutor is told about the student ---------------------------------------------
const idOfSlug = new Map(allVideos.map((v) => [v.slug, v.id]));

/** Where the student is: page, video and time, lab and task, the open file's name,
 *  and their progress. File contents never go here. */
const MAX_FILE_NAMES = 500;
export function studentContext(surface, ctx = {}) {
  const progress = getAllProgress();
  const watched = Object.entries(progress).filter(([, p]) => p?.watched).map(([slug]) => idOfSlug.get(slug)).filter(Boolean);
  const checkins = {};
  for (const [slug, results] of Object.entries(getAllCheckins())) {
    const v = findVideo(slug);
    if (!v?.checkins?.length) continue;
    const s = scoreFor(v.checkins, results);
    if (s.answered) checkins[v.id] = { right: s.right, answered: s.answered, total: v.checkins.length };
  }
  const steps = Object.keys(getOnboarding().steps || {}).length;
  const out = { now: new Date().toLocaleString(), page: surface, watched, checkins, startSteps: steps };
  if (surface === 'watch' && ctx.video) {
    const time = ctx.momentTime ?? ctx.time?.();
    const chapter = chapterAt(ctx.video, time);
    out.video = { id: ctx.video.id, ...(Number.isFinite(time) ? { time: Math.round(time) } : {}), ...(chapter ? { chapter: chapter.title } : {}) };
  }
  if (surface === 'watch' && ctx.checkin) {
    const c = ctx.checkin, d = ctx.checkin.draft || {};
    const answer = c.options ? c.options[c.answer] : Array.isArray(c.answer) ? c.answer[0] : c.answer;
    out.checkin = {
      number: c.number, kind: c.kind, question: c.question,
      ...(c.code ? { code: c.code } : {}), ...(c.shell ? { shell: c.shell.map((l) => (l.type === 'in' ? '>>> ' : '') + l.text).join('\n') } : {}),
      ...(c.given ? { given: c.given } : {}), ...(c.options ? { options: c.options } : {}),
      answer: c.kind === 'code' ? (c.given ? `${c.given}\n${c.answer}` : c.answer) : answer,
      explain: c.explain,
      ...(d.choice != null ? { studentChoice: d.choice } : {}), ...(d.typed ? { studentTyped: d.typed } : {}),
      ...(d.checked ? { checked: d.checked } : {}),
    };
  }
  if (surface === 'lab' && ctx.lab) out.lab = { key: ctx.lab.key, ...(ctx.task ? { task: ctx.task.title } : {}) };
  if (ctx.file?.path) out.openFile = ctx.file.path;
  if (Array.isArray(ctx.files)) {
    out.folder = ctx.folderName || '';
    out.files = ctx.files.map((f) => f.path).slice(0, MAX_FILE_NAMES);
  }
  return out;
}

/** The chapter playing at time t (seconds). */
export function chapterAt(video, t) {
  if (!video?.chapters?.length || !Number.isFinite(t)) return null;
  return [...video.chapters].reverse().find((c) => t >= c.start) || video.chapters[0];
}

// ---- talking to the service -----------------------------------------------------------------
let statusCache = null;
/** { available: bool } — "resting" when the service is off, over its cap, or unreachable. */
export async function tutorStatus(force = false) {
  if (!TUTOR_ON) return { available: false };
  if (!force && statusCache && Date.now() - statusCache.at < 60_000) return statusCache.value;
  let value;
  try {
    const r = await fetch(`${TUTOR_URL}/api/tutor/status`, { cache: 'no-store' });
    value = r.ok ? await r.json() : { available: false };
  } catch { value = { available: false }; }
  statusCache = { at: Date.now(), value };
  return value;
}

/**
 * Sends one turn and calls onEvent for each server-sent event:
 *   text, status, commit, browser_tools, refusal, error, done (see tutor-server/src/loop.ts).
 * HTTP refusals (rate limit, cap, too long) arrive as one { type: 'error', code, message }.
 */
export async function sendTurn(turn, { onEvent, signal } = {}) {
  let res;
  try {
    res = await fetch(`${TUTOR_URL}/api/tutor`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ device: deviceId(), messages: getMessages(), turn }),
      signal,
    });
  } catch (err) {
    if (err?.name === 'AbortError') return;
    onEvent({ type: 'error', code: 'resting', message: 'The tutor is resting; try again later.' });
    return;
  }
  if (!res.ok || !res.body) {
    const body = await res.json().catch(() => ({}));
    if (res.status === 503) statusCache = { at: Date.now(), value: { available: false } };
    onEvent({ type: 'error', code: body.code || 'failed', message: body.message || 'The tutor is resting; try again later.' });
    return;
  }
  const reader = res.body.pipeThrough(new TextDecoderStream()).getReader();
  let buf = '';
  try {
    for (;;) {
      const { value, done } = await reader.read();
      if (done) break;
      buf += value;
      let cut;
      while ((cut = buf.indexOf('\n\n')) >= 0) {
        const chunk = buf.slice(0, cut);
        buf = buf.slice(cut + 2);
        const line = chunk.split('\n').find((l) => l.startsWith('data: '));
        if (line) { try { onEvent(JSON.parse(line.slice(6))); } catch { /* a broken event is skipped */ } }
      }
    }
  } catch (err) {
    if (err?.name !== 'AbortError') onEvent({ type: 'error', code: 'failed', message: 'The connection to the tutor dropped. Try again.' });
  }
}

// ---- reading the stored conversation --------------------------------------------------------
const blocksOf = (m) => (typeof m?.content === 'string' ? [{ type: 'text', text: m.content }] : m?.content || []);
export { blocksOf };

/** Browser-side tool calls the last message is still waiting on. */
export function pendingCalls(messages = getMessages()) {
  const last = messages.at(-1);
  if (last?.role !== 'assistant') return [];
  return blocksOf(last).filter((b) => b.type === 'tool_use' && BROWSER_TOOLS.has(b.name));
}

/** tool_use id -> its tool_result block, across the conversation. */
export function resultsById(messages) {
  const map = new Map();
  for (const m of messages) if (m.role === 'user') for (const b of blocksOf(m)) if (b.type === 'tool_result') map.set(b.tool_use_id, b);
  return map;
}

/** What the student typed in a stored user message (not the site's context or tool results). */
export function questionOf(m) {
  const texts = blocksOf(m).filter((b) => b.type === 'text');
  const q = texts.filter((b) => !b.text.startsWith('<student_context>') && !b.text.startsWith('<shared_file')).at(-1);
  const shared = texts.map((b) => b.text.match(/^<shared_file path="([^"]*)"/)?.[1]).filter(Boolean);
  return { text: q?.text || '', shared };
}

export const videoById = (id) => allVideos.find((v) => v.id.toLowerCase() === String(id).toLowerCase());
