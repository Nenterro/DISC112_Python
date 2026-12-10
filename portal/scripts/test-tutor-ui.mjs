// End-to-end test of the AI tutor panel, in headless Edge over the DevTools protocol,
// against the tutor service in mock mode (no credentials, no API calls).
//
//   cd tutor-server && npm run build && cd .. && node scripts/test-tutor-ui.mjs
//
// Starts and always stops: the mock tutor (port 8791), a Vite dev server (5191) with
// VITE_TUTOR_URL pointing at it, and Edge with a throwaway profile (debug port 9231).
// The lab folder is an OPFS folder standing in for the folder picker.
import { spawn, execSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const PORTAL = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SERVER = path.join(PORTAL, 'tutor-server');
const TUTOR_PORT = 8791, SITE_PORT = 5191, DEBUG_PORT = 9231;
const SITE = `http://localhost:${SITE_PORT}`;
const EDGE = process.env.EDGE || 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const SHOTS = process.env.SHOTS || '';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const procs = [];
function start(cmd, args, opts) {
  const p = spawn(cmd, args, { stdio: ['ignore', 'pipe', 'pipe'], ...opts });
  p.out = '';
  p.stdout.on('data', (d) => { p.out += d; });
  p.stderr.on('data', (d) => { p.out += d; });
  procs.push(p);
  return p;
}
function stopAll() {
  for (const p of procs) {
    if (p.exitCode != null) continue;
    try { execSync(`taskkill /pid ${p.pid} /T /F`, { stdio: 'ignore' }); } catch { try { p.kill(); } catch { /* gone */ } }
  }
}
process.on('exit', stopAll);
process.on('SIGINT', () => { stopAll(); process.exit(1); });

async function waitHttp(url, ms = 30000) {
  const t0 = Date.now();
  for (;;) {
    try { const r = await fetch(url); if (r.ok || r.status < 500) return; } catch { /* not yet */ }
    if (Date.now() - t0 > ms) throw new Error(`timed out waiting for ${url}`);
    await sleep(250);
  }
}
function startTutor(env = {}) {
  const p = start(process.execPath, ['dist/src/server.js'], {
    cwd: SERVER,
    env: { ...process.env, PORT: String(TUTOR_PORT), TUTOR_MOCK: '1', TUTOR_ALLOWED_ORIGINS: SITE, ANTHROPIC_API_KEY: '', ...env },
  });
  return p;
}

// ---- tiny DevTools client ---------------------------------------------------------------
let ws, nextId = 0;
const pending = new Map();
const listeners = [];
async function connect() {
  const list = await (await fetch(`http://127.0.0.1:${DEBUG_PORT}/json/list`)).json();
  const page = list.find((t) => t.type === 'page');
  ws = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
  ws.onmessage = (m) => {
    const msg = JSON.parse(m.data);
    if (msg.id && pending.has(msg.id)) { const { res, rej } = pending.get(msg.id); pending.delete(msg.id); msg.error ? rej(new Error(msg.error.message)) : res(msg.result); }
    else listeners.forEach((l) => l(msg));
  };
}
const cdp = (method, params = {}) => new Promise((res, rej) => { const id = ++nextId; pending.set(id, { res, rej }); ws.send(JSON.stringify({ id, method, params })); });
async function js(expression) {
  const r = await cdp('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true });
  if (r.exceptionDetails) throw new Error(`page error: ${r.exceptionDetails.exception?.description || r.exceptionDetails.text}`);
  return r.result.value;
}
async function waitFor(expression, label, ms = 10000) {
  const t0 = Date.now();
  for (;;) {
    let v; try { v = await js(expression); } catch { v = null; }
    if (v) return v;
    if (Date.now() - t0 > ms) throw new Error(`timed out: ${label}`);
    await sleep(100);
  }
}
async function go(url) {
  await cdp('Page.navigate', { url: SITE + url });
  await waitFor('document.readyState === "complete" && !!document.querySelector("#root > *")', `load ${url}`);
}
const shot = async (name) => {
  if (!SHOTS) return;
  const { data } = await cdp('Page.captureScreenshot', { format: 'png', captureBeyondViewport: false });
  fs.writeFileSync(path.join(SHOTS, `${name}.png`), Buffer.from(data, 'base64'));
};

// In-page helpers, installed on every page load.
const HELPERS = `
window.__t = {
  text: () => document.querySelector('.tutor')?.innerText || '',
  btn: (label, root = document) => [...root.querySelectorAll('button')].find((b) => b.innerText.trim().includes(label)),
  click(label, root) { const b = this.btn(label, root); if (!b) throw new Error('no button: ' + label); b.click(); return true; },
  type(text) {
    const t = document.querySelector('.tutor-form textarea');
    Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set.call(t, text);
    t.dispatchEvent(new Event('input', { bubbles: true }));
    return true;
  },
  send(text) { this.type(text); return new Promise((r) => setTimeout(() => { this.click('Send'); r(true); }, 50)); },
  idle: () => !!document.querySelector('.tutor') && !document.querySelector('.tutor-msg--live') && !![...document.querySelectorAll('.tutor button')].find((b) => b.innerText.trim() === 'Send'),
  convo: () => JSON.parse(localStorage.getItem('disc112.tutor.v1') || '{"messages":[]}').messages,
};
// The folder picker can't be driven headless: an OPFS folder stands in for it.
window.showDirectoryPicker = async () => (await navigator.storage.getDirectory()).getDirectoryHandle('DISC112 Labs', { create: true });
`;

// ---- checks --------------------------------------------------------------------------------
let passed = 0, failed = 0;
async function check(label, fn) {
  try {
    const ok = await fn();
    if (ok === false) throw new Error('returned false');
    passed++; console.log(`  ok   ${label}`);
  } catch (err) {
    failed++; console.log(`  FAIL ${label}: ${err.message}`);
  }
}

async function main() {
  if (!fs.existsSync(path.join(SERVER, 'dist/src/server.js'))) throw new Error('build the tutor server first: cd tutor-server && npm run build');
  let tutor = startTutor();
  const site = start(process.execPath, [path.join(PORTAL, 'node_modules/vite/bin/vite.js'), '--port', String(SITE_PORT), '--strictPort', '--bypass-lock'], {
    cwd: PORTAL, env: { ...process.env, VITE_TUTOR_URL: `http://localhost:${TUTOR_PORT}` },
  });
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'tutor-edge-'));
  start(EDGE, ['--headless=new', `--remote-debugging-port=${DEBUG_PORT}`, `--user-data-dir=${profile}`, '--no-first-run', '--window-size=1400,1000', '--autoplay-policy=no-user-gesture-required', 'about:blank']);
  await waitHttp(`http://localhost:${TUTOR_PORT}/healthz`);
  await waitHttp(SITE);
  await waitHttp(`http://127.0.0.1:${DEBUG_PORT}/json/version`);
  await connect();
  await cdp('Page.enable');
  await cdp('Runtime.enable');
  await cdp('Page.addScriptToEvaluateOnNewDocument', { source: HELPERS });
  listeners.push((m) => { if (m.method === 'Page.javascriptDialogOpening') cdp('Page.handleJavaScriptDialog', { accept: true }); });
  const requests = [];
  await cdp('Network.enable');
  listeners.push((m) => { if (m.method === 'Network.requestWillBeSent' && m.params.request.url.includes('/api/tutor') && m.params.request.method === 'POST') requests.push(JSON.parse(m.params.request.postData || '{}')); });

  // Skip the first-visit redirect to Start here.
  await go('/');
  await js(`localStorage.setItem('disc112.onboarding.v1', JSON.stringify({ seen: Date.now(), skipped: true })); localStorage.setItem('disc112.progress.v1', JSON.stringify({ '1-1': { watched: true }, '1-2': { watched: true } })); true`);

  console.log('Watch page');
  await go('/watch/1-7?t=230');
  await check('panel shows, with what the tutor can see', () => waitFor(`__t.text().includes('Ask the tutor') && __t.text().includes('this video (1.7)')`, 'panel'));
  await check('"Ask about this moment" pauses the video and marks the moment', async () => {
    await js(`document.querySelector('video').play().catch(()=>{}); true`);
    await sleep(600);
    await js(`__t.click('Ask about this moment')`);
    await waitFor(`document.querySelector('video').paused`, 'paused');
    return waitFor(`/About 3:5\\d/.test(document.querySelector('.tutor-moment')?.innerText || '')`, 'moment chip');
  });
  await check('question streams in; server tool runs; "Show me" link; browser tool answered by itself', async () => {
    await js(`__t.send('What does this moment mean?')`);
    await waitFor(`!!document.querySelector('.tutor-msg--live')`, 'streaming draft', 5000);
    await waitFor(`__t.text().includes('Watch that part') && __t.idle()`, 'continuation after seek_video', 15000);
    const t = await js('__t.text()');
    return t.includes('Checked video 1.7') && /Show me: 1\.7 at \d+:\d\d/.test(t) && t.includes('input()');
  });
  await check('request carried the moment and progress, not file contents', () => {
    const ask = requests.find((r) => r.turn?.kind === 'ask');
    const c = ask?.turn.context;
    return c?.page === 'watch' && c.video.id === '1.7' && c.video.time >= 230 && c.video.time < 240 && c.watched.includes('1.1') && !ask.turn.file;
  });
  await check('the browser sent the seek_video result in a second request', () => requests.some((r) => r.turn?.kind === 'tool_results' && r.turn.results[0]?.status === 'shown'));
  await check('"Show me" seeks this video', async () => {
    await js(`document.querySelector('video').currentTime = 500; true`);
    await js(`[...document.querySelectorAll('.tutor-seek')][0].click(); true`);
    return waitFor(`Math.abs(document.querySelector('video').currentTime - 210) < 3`, 'seeked');
  });
  await check('conversation stored with thinking blocks and signatures', async () => {
    const msgs = await js('__t.convo()');
    const thinking = msgs.flatMap((m) => (Array.isArray(m.content) ? m.content : [])).filter((b) => b.type === 'thinking');
    return msgs.length === 6 && thinking.length === 3 && thinking.every((b) => b.signature.startsWith('mock-signature-'));
  });
  await shot('tutor-watch');

  await check('code reply: markdown, Python highlighting, the offer', async () => {
    await js(`__t.send('how do I add numbers from input?')`);
    await waitFor(`__t.text().includes('Want me to show the code?') && __t.idle()`, 'offer');
    return js(`!!document.querySelector('.tutor .md-code .tk-bi') && !!document.querySelector('.tutor .md p strong') && !!document.querySelector('.tutor .md p code')`);
  });
  await check('yes: the proposed file opens in the Create-file preview', async () => {
    await js(`__t.send('yes please')`);
    await waitFor(`document.querySelector('.cf')?.innerText.includes('A file the tutor suggests')`, 'preview');
    const t = await js(`document.querySelector('.cf').innerText`);
    return t.includes('str(total_items)') && t.includes('items_total.py') && !t.includes('What is this file for?');
  });
  await shot('tutor-propose');
  await js(`__t.click('Cancel', document.querySelector('.cf'))`);
  await waitFor(`__t.text().includes('The preview is open') && __t.idle()`, 'after propose');

  await check('reload: the conversation is still there, and nothing is re-sent', async () => {
    const before = requests.length;
    const count = (await js('__t.convo()')).length;
    await go('/watch/1-7');
    await waitFor(`__t.text().includes('Suggested file: items_total.py')`, 'restored');
    await sleep(1200);
    return requests.length === before && (await js('__t.convo()')).length === count;
  });
  await check('refusal: a calm message, nothing stored', async () => {
    const count = (await js('__t.convo()')).length;
    await js(`__t.send('refuse-test')`);
    await waitFor(`__t.text().includes("I can't help with that one") && __t.idle()`, 'refusal');
    return (await js('__t.convo()')).length === count;
  });
  await check('New conversation clears it on this device', async () => {
    await js(`__t.click('New conversation')`);
    await waitFor(`__t.convo().length === 0 && !document.querySelector('.tutor-log')`, 'cleared');
    return true;
  });

  console.log('My lab folder');
  await js(`(async () => {
    const dir = await (await navigator.storage.getDirectory()).getDirectoryHandle('DISC112 Labs', { create: true });
    const f = await dir.getFileHandle('L8-2029-11-001.py', { create: true });
    const w = await f.createWritable();
    await w.write("# Name: Ali\\n# Task 2\\nfirst = input('Enter first number: ')\\nsecond = input('Enter second number: ')\\nprint('The sum of the numbers is : ' + str(first + second))\\n");
    await w.close();
    return true;
  })()`);
  await go('/folder');
  await js(`__t.btn('Choose folder').click(); true`);
  await check('folder connected; panel offers help with the open file', () => waitFor(`__t.text().includes('Help me find the problem in L8-2029-11-001.py')`, 'help button', 8000));
  await check('panel says the tutor can read files in the connected folder', () =>
    waitFor(`__t.text().includes('It can read any file in your connected folder (DISC112 Labs)')`, 'folder note'));
  await check('the tutor reads the file directly: no share prompt, the reply points to a line', async () => {
    await js(`__t.send('there is a problem in my file')`);
    await waitFor(`/Look at line 3/.test(__t.text()) && __t.idle()`, 'line hint');
    const ask = requests.filter((r) => r.turn?.kind === 'ask').at(-1);
    const res = requests.at(-1);
    return !(await js(`!!document.querySelector('.tutor-share')`))
      && !JSON.stringify(ask).includes('Enter first number')
      && res.turn.kind === 'tool_results' && res.turn.results[0].status === 'read' && res.turn.results[0].text.includes('Enter first number')
      && (await js('__t.text()')).includes('Read L8-2029-11-001.py from your lab folder');
  });
  await check('the question carried the folder\'s file list (names only)', () => {
    const c = requests.filter((r) => r.turn?.kind === 'ask').at(-1).turn.context;
    return c.folder === 'DISC112 Labs' && Array.isArray(c.files) && c.files.includes('L8-2029-11-001.py');
  });
  await check('"Help me find the problem" shares that file with the question', async () => {
    await js(`__t.click('Help me find the problem')`);
    await waitFor(`__t.idle() && document.querySelectorAll('.tutor-msg--you').length >= 2`, 'help reply');
    const r = requests.at(-1);
    return r.turn.kind === 'ask' && r.turn.file?.path === 'L8-2029-11-001.py' && (await js('__t.text()')).includes('Sent L8-2029-11-001.py');
  });
  await shot('tutor-folder');

  console.log('Lab page');
  await go('/lab/lab8');
  await check('lab page panel; get_lab_task runs on the server and the sheet is quoted', async () => {
    await waitFor(`__t.text().includes('Ask the tutor') && __t.text().includes('Lab 8')`, 'panel');
    await js(`__t.send('what is the exact output for this task?')`);
    await waitFor(`__t.text().includes('Checked the lab sheet (lab8, 2)') && __t.idle()`, 'lab task');
    const c = requests.at(-1).turn.context;
    return c.page === 'lab' && c.lab.key === 'lab8' && (await js(`!!document.querySelector('.tutor .md-code--text')`));
  });
  await js(`__t.click('New conversation')`);

  console.log('No limits, and resting');
  tutor.kill(); try { execSync(`taskkill /pid ${tutor.pid} /T /F`, { stdio: 'ignore' }); } catch { /* gone */ }
  tutor = startTutor({ TUTOR_DEVICE_LIMIT: '1', TUTOR_DAILY_CAP: '1' });  // old settings: ignored now
  await waitHttp(`http://localhost:${TUTOR_PORT}/healthz`);
  await go('/watch/1-7');
  await check('no limit: question after question is answered (old limit settings are ignored)', async () => {
    await waitFor(`__t.text().includes('Ask the tutor')`, 'panel');
    for (let i = 1; i <= 4; i++) {
      await js(`__t.send('question number ${i}')`);
      await waitFor(`__t.idle() && __t.convo().length === ${i * 2}`, `answer ${i}`);
    }
    return !(await js(`__t.text().includes('asked a lot')`));
  });
  await js(`__t.click('New conversation')`);
  tutor.kill(); try { execSync(`taskkill /pid ${tutor.pid} /T /F`, { stdio: 'ignore' }); } catch { /* gone */ }
  await sleep(500);
  await go('/watch/1-8');
  await check('service off: "The tutor is resting", and the page still works', async () => {
    await waitFor(`__t.text().includes('The tutor is resting; try again later.')`, 'resting');
    await js(`__t.btn('Mark as watched').click(); true`);
    await waitFor(`!!__t.btn('Watched')`, 'mark watched');
    return js(`!!document.querySelector('video') && !document.querySelector('.tutor textarea')`);
  });
  await shot('tutor-resting');
  tutor = startTutor({ TUTOR_ENABLED: '0' });
  await waitHttp(`http://localhost:${TUTOR_PORT}/healthz`);
  await go('/lab/s2-lab9');
  await check('service switched off (TUTOR_ENABLED=0): resting too', () => waitFor(`__t.text().includes('The tutor is resting')`, 'resting off'));

  console.log(`\n${passed} passed, ${failed} failed`);
  site.out.includes('error') && console.log('(vite output mentions "error":)\n' + site.out.split('\n').filter((l) => /error/i.test(l)).slice(0, 5).join('\n'));
  return failed;
}

main().then((f) => { stopAll(); process.exit(f ? 1 : 0); }, (err) => { console.error(err); stopAll(); process.exit(1); });
