// Reading a folder from the student's computer.
//
// Chrome / Edge ("live"): showDirectoryPicker gives a handle we can re-read at
// any time. Handles are remembered in IndexedDB, so the folder comes back on the
// next visit (the browser may ask for one click to re-allow access, or not at
// all if the student chose "Allow on every visit"). Changes are picked up by
// FileSystemObserver where the browser has it, otherwise by checking every 1.5 s.
//
// Safari / Firefox ("snapshot"): only <input webkitdirectory> exists. It gives a
// one-time copy of the files; to see new changes the student picks the folder
// again. We keep the last snapshot in IndexedDB so it's still shown next visit.
//
// Writing (Chrome / Edge): the folder is opened read-write, so the site can create
// a lab file for the student (always after a preview and a click, see
// components/CreateFile.jsx). Folders remembered from before read-write was added,
// or where the student refused editing, stay readable; the site asks for write
// access again only when the student clicks Create. Safari / Firefox get a download.
//
// Nothing here uploads anything: files are only read inside the browser.

import { idbGet, idbSet } from './idb';

export const LIVE_SUPPORTED = typeof window !== 'undefined' && 'showDirectoryPicker' in window;
export const OBSERVER_SUPPORTED = typeof window !== 'undefined' && 'FileSystemObserver' in window;

const TEXT_EXT = /\.(py|pyw|txt|md|csv|json|log)$/i;
const SKIP_DIR = /^(__pycache__|node_modules|venv|\.venv|env)$/;
const MAX_TEXT = 256 * 1024;
const MAX_FILES = 1500;
const MAX_DEPTH = 6;
const POLL_MS = 1500;
const POLL_MS_WITH_OBSERVER = 10000;

const isHidden = (name) => name.startsWith('.') || name.startsWith('~$');
const isText = (path, size) => TEXT_EXT.test(path) && size <= MAX_TEXT;

// ---- diffs ----------------------------------------------------------------------
const norm = (t) => (t ?? '').replace(/\r\n?/g, '\n');

// Line diff between two versions: how many lines were added and removed, and
// which lines of the new version are new or edited (an edited line counts as
// one removed + one added, like git). Common start and end are skipped first,
// so the LCS only runs on the part that changed.
export function lineDiff(oldText, newText) {
  const a = norm(oldText).split('\n'), b = norm(newText).split('\n');
  let p = 0;
  while (p < a.length && p < b.length && a[p] === b[p]) p++;
  let s = 0;
  while (s < a.length - p && s < b.length - p && a[a.length - 1 - s] === b[b.length - 1 - s]) s++;
  const A = a.slice(p, a.length - s), B = b.slice(p, b.length - s);
  const n = A.length, m = B.length;
  const lines = new Set();
  if (n * m > 4_000_000) { // huge rewrite: don't bother aligning
    for (let j = 0; j < m; j++) lines.add(p + j);
    return { added: m, removed: n, lines };
  }
  const dp = Array.from({ length: n + 1 }, () => new Uint32Array(m + 1));
  for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) dp[i][j] = A[i] === B[j] ? dp[i + 1][j + 1] + 1 : Math.max(dp[i + 1][j], dp[i][j + 1]);
  let i = 0, j = 0, added = 0, removed = 0;
  while (i < n && j < m) {
    if (A[i] === B[j]) { i++; j++; }
    else if (dp[i + 1][j] >= dp[i][j + 1]) { removed++; i++; }
    else { lines.add(p + j); added++; j++; }
  }
  removed += n - i;
  for (; j < m; j++) { lines.add(p + j); added++; }
  return { added, removed, lines };
}

// Compare the previous file map with a fresh one; returns the merged entries
// (remembering when each last changed) and a list of events.
function compare(prev, next, { first }) {
  const now = Date.now();
  const events = [];
  const merged = new Map();
  for (const [path, f] of next) {
    const old = prev.get(path);
    const changed = !old || old.lastModified !== f.lastModified || old.size !== f.size;
    merged.set(path, { ...f, changedAt: changed && !first ? now : old?.changedAt ?? null });
    if (first) continue;
    if (!old) events.push({ type: 'added', path, at: now });
    else if (changed) {
      if (f.text != null && old.text === f.text) events.push({ type: 'saved', path, at: now });
      else {
        const d = lineDiff(old.text, f.text);
        events.push({ type: 'changed', path, at: now, added: d.added, removed: d.removed });
      }
    }
  }
  if (!first) for (const path of prev.keys()) if (!next.has(path)) events.push({ type: 'removed', path, at: now });
  return { merged, events };
}

const sortFiles = (map) => [...map.values()].sort((a, b) => a.path.localeCompare(b.path, undefined, { numeric: true }));

// ---- live (Chrome / Edge) ---------------------------------------------------------
const FOLDERS_KEY = 'folders.v1';

export async function listFolders() {
  return (await idbGet(FOLDERS_KEY)) || [];
}

export async function pickFolder() {
  const handle = await window.showDirectoryPicker({ id: 'disc112-labs', mode: 'readwrite', startIn: 'documents' });
  const list = await listFolders();
  for (const f of list) if (await f.handle.isSameEntry(handle)) return f;
  const folder = { id: crypto.randomUUID(), name: handle.name, handle, addedAt: Date.now() };
  await idbSet(FOLDERS_KEY, [...list, folder]);
  return folder;
}

export async function forgetFolder(id) {
  await idbSet(FOLDERS_KEY, (await listFolders()).filter((f) => f.id !== id));
}

// 'granted' | 'prompt' | 'denied' for reading. With request=true (needs a click),
// asks for read-write first and falls back to read only if editing is refused.
export async function folderPermission(handle, request = false) {
  if (!handle.queryPermission) return 'granted';
  let p = await handle.queryPermission({ mode: 'read' });
  if (p !== 'granted' && request) {
    const rw = await handle.requestPermission({ mode: 'readwrite' }).catch(() => 'denied');
    p = rw === 'granted' ? 'granted' : await handle.requestPermission({ mode: 'read' }).catch(() => 'prompt');
  }
  return p;
}

// Can the site save files into this folder right now? With request=true (needs a
// click) the browser asks the student.
export async function canWrite(handle, request = false) {
  if (!handle?.queryPermission) return false;
  let p = await handle.queryPermission({ mode: 'readwrite' });
  if (p !== 'granted' && request) p = await handle.requestPermission({ mode: 'readwrite' }).catch(() => 'denied');
  return p === 'granted';
}

// The name of an existing file in the folder's top level that matches `name`,
// ignoring capitals (Windows and macOS treat L8.py and l8.py as the same file).
export async function existingFile(dir, name) {
  const want = name.toLowerCase();
  for await (const [n, h] of dir.entries()) if (h.kind === 'file' && n.toLowerCase() === want) return n;
  return null;
}

// Writes a text file into the folder's top level. Refuses to replace an existing
// file unless replace is true (the caller must have asked the student).
export async function writeFile(dir, name, text, { replace = false } = {}) {
  const existing = await existingFile(dir, name);
  if (existing && !replace) {
    const err = new Error(`${existing} already exists.`);
    err.name = 'ExistsError';
    throw err;
  }
  const fh = await dir.getFileHandle(existing || name, { create: true });
  const w = await fh.createWritable();
  await w.write(text);
  await w.close();
  return existing || name;
}

// Safari / Firefox, or no write access: the browser downloads the file instead.
export function downloadFile(name, text) {
  const blob = new Blob([text], { type: 'text/x-python' });
  const a = Object.assign(document.createElement('a'), { href: URL.createObjectURL(blob), download: name });
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

async function scanHandle(root, prev) {
  const out = new Map();
  async function walk(dir, prefix, depth) {
    if (depth > MAX_DEPTH) return;
    for await (const [name, h] of dir.entries()) {
      if (out.size >= MAX_FILES || isHidden(name)) continue;
      if (h.kind === 'directory') {
        if (!SKIP_DIR.test(name)) await walk(h, `${prefix}${name}/`, depth + 1);
        continue;
      }
      const path = prefix + name;
      const file = await h.getFile();
      const old = prev.get(path);
      const same = old && old.lastModified === file.lastModified && old.size === file.size;
      const text = isText(path, file.size) ? (same ? old.text : await file.text()) : null;
      out.set(path, { path, name, size: file.size, lastModified: file.lastModified, text });
    }
  }
  await walk(root, '', 0);
  return out;
}

/**
 * Watches a folder handle. Calls onUpdate(files, events) after every scan that
 * finds something (and once at the start), onError(err) if the folder can't be
 * read any more (moved, deleted, permission withdrawn).
 * Returns { stop, rescan, mode: 'observer' | 'polling' }.
 */
export async function watchFolder(root, { onUpdate, onError, onScan }) {
  let files = new Map();
  let first = true, scanning = false, again = false, stopped = false, debounce;

  async function rescan() {
    if (stopped) return;
    if (scanning) { again = true; return; }
    scanning = true;
    try {
      const next = await scanHandle(root, files);
      const { merged, events } = compare(files, next, { first });
      files = merged;
      if (first || events.length) onUpdate(sortFiles(files), events);
      first = false;
      onScan?.(Date.now());
    } catch (err) {
      onError?.(err);
    } finally {
      scanning = false;
      if (again && !stopped) { again = false; rescan(); }
    }
  }
  const soon = () => { clearTimeout(debounce); debounce = setTimeout(rescan, 120); };

  let observer = null;
  if (OBSERVER_SUPPORTED) {
    try {
      observer = new window.FileSystemObserver(soon);
      await observer.observe(root, { recursive: true });
    } catch { observer = null; }
  }
  // Polling stays on as a safety net even with an observer, just less often.
  const timer = setInterval(rescan, observer ? POLL_MS_WITH_OBSERVER : POLL_MS);
  // Coming back from IDLE: check straight away.
  const onFocus = () => document.visibilityState === 'visible' && soon();
  window.addEventListener('focus', onFocus);
  document.addEventListener('visibilitychange', onFocus);

  await rescan();
  return {
    mode: observer ? 'observer' : 'polling',
    rescan,
    stop() {
      stopped = true;
      clearInterval(timer);
      clearTimeout(debounce);
      observer?.disconnect();
      window.removeEventListener('focus', onFocus);
      document.removeEventListener('visibilitychange', onFocus);
    },
  };
}

// ---- snapshot (Safari / Firefox) ----------------------------------------------------
const SNAPSHOT_KEY = 'snapshot.v1';

export async function loadSnapshot() {
  const s = await idbGet(SNAPSHOT_KEY);
  if (!s) return null;
  return { ...s, files: s.files.map((f) => ({ ...f, changedAt: null })) };
}

// Turns the FileList from <input webkitdirectory> into a snapshot, compared
// with the previous one (if any) to say what changed since the last refresh.
export async function takeSnapshot(fileList, previous) {
  const list = [...fileList];
  if (!list.length) return null;
  const name = list[0].webkitRelativePath.split('/')[0] || 'Folder';
  const next = new Map();
  for (const file of list) {
    const parts = file.webkitRelativePath.split('/').slice(1); // drop the folder's own name
    if (parts.some((p, i) => isHidden(p) || (i < parts.length - 1 && SKIP_DIR.test(p)))) continue;
    if (parts.length - 1 > MAX_DEPTH || next.size >= MAX_FILES) continue;
    const path = parts.join('/');
    // Read now: the File objects can't be trusted once the file changes on disk.
    const text = isText(path, file.size) ? await file.text() : null;
    next.set(path, { path, name: file.name, size: file.size, lastModified: file.lastModified, text });
  }
  const sameFolder = previous && previous.name === name;
  const prevMap = new Map((sameFolder ? previous.files : []).map((f) => [f.path, f]));
  const { merged, events } = compare(prevMap, next, { first: !sameFolder });
  const snapshot = { name, takenAt: Date.now(), files: sortFiles(merged) };
  await idbSet(SNAPSHOT_KEY, { ...snapshot, files: snapshot.files.map(({ changedAt, ...f }) => f) });
  return { snapshot, events, first: !sameFolder };
}
