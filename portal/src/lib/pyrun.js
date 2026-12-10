// Run a short program in the browser (Python 3.12.7 through Pyodide, in a worker).
// The first run downloads Python (about 10 MB, then cached by the browser).
//   const r = await runPython({ filename, code, hidden, inputs, vars })
//   r = { transcript: [{ type, text }], vars: { name: repr|null }, error, timedOut?, failed? }
const TIME_LIMIT_MS = 6000;
let worker = null;
let booted = false;
let seq = 0;
const waiting = new Map();

function getWorker() {
  if (worker) return worker;
  worker = new Worker(new URL('./pyworker.js', import.meta.url), { type: 'module' });
  worker.onmessage = (e) => {
    const w = waiting.get(e.data.id);
    if (!w) return;
    waiting.delete(e.data.id);
    w.resolve(e.data);
  };
  worker.onerror = () => {
    for (const w of waiting.values()) w.resolve({ failed: 'Python could not start in this browser.' });
    waiting.clear();
    worker = null;
    booted = false;
  };
  return worker;
}

function send(msg, timeout) {
  const w = getWorker();
  return new Promise((resolve) => {
    waiting.set(msg.id, { resolve });
    w.postMessage(msg);
    if (timeout) {
      setTimeout(() => {
        if (!waiting.has(msg.id)) return;
        waiting.delete(msg.id);
        // A program that never ends: stop Python and start a fresh one next time.
        w.terminate();
        if (worker === w) { worker = null; booted = false; }
        resolve({ timedOut: true, transcript: [{ type: 'note', text: 'Stopped: the program was still running after 6 seconds.' }], vars: {} });
      }, timeout);
    }
  });
}

/** Start downloading Python early (e.g. when a code question opens). */
let warming = null;
export function warmPython() {
  if (booted) return Promise.resolve(true);
  warming ||= send({ id: `warm${++seq}`, warm: true }).then((r) => {
    booted = !!r.ok;
    warming = null;
    return booted;
  });
  return warming;
}
export const pythonReady = () => booted;

export async function runPython({ filename = 'answer.py', code, hidden = '', inputs = [], vars = [] }) {
  if (!booted && !(await warmPython())) return { failed: 'Python could not start in this browser.', transcript: [], vars: {} };
  const id = `r${++seq}`;
  return send({ id, path: `C:/DISC112 Labs/${filename}`, code, hidden, inputs, vars }, TIME_LIMIT_MS);
}
