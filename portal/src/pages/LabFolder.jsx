import { useEffect, useMemo, useRef, useState } from 'react';
import { lineDiff } from '../lib/folders';
import { useFolderMode, useLiveFolder, useSnapshotFolder } from '../lib/useFolder';
import { highlightPython } from '../lib/highlight';
import { useNow } from '../lib/useNow';
import Icon from '../components/Icon';
import CreateFile from '../components/CreateFile';
import TutorSlot from '../components/TutorSlot';
import './LabFolder.css';

export function ago(ts, now) {
  if (!ts) return '';
  const s = Math.max(0, Math.round((now - ts) / 1000));
  if (s < 5) return 'just now';
  if (s < 60) return `${s}s ago`;
  if (s < 3600) return `${Math.floor(s / 60)} min ago`;
  if (s < 86400) return `${Math.floor(s / 3600)} h ago`;
  return new Date(ts).toLocaleDateString();
}
const clockTime = (ts) => new Date(ts).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' });
const kb = (n) => (n < 1024 ? `${n} B` : `${(n / 1024).toFixed(1)} KB`);

export default function LabFolder() {
  const live = useFolderMode() === 'live';
  return (
    <div className="page lab-folder">
      <header className="lf-head">
        <p className="eyebrow">Your work</p>
        <h1>My lab folder</h1>
        <p className="lede">
          {live
            ? 'Connect the folder where you save your labs. Every time you save in IDLE, your files update here. The site can also create a lab file for you, with the header and task headings ready.'
            : 'Choose the folder where you save your labs to see your files here. After saving in IDLE, press Refresh to see the changes.'}
        </p>
        <p className="lf-privacy"><Icon name="lock" size={14} /> Your files stay on this computer. Nothing is uploaded.</p>
      </header>
      {live ? <LiveFolder /> : <SnapshotFolder />}
    </div>
  );
}

// ---- Chrome / Edge -------------------------------------------------------------------
function LiveFolder() {
  const { folders, perms, active, granted, files, events, watch, connect, reconnect, forget, setActiveId, rescan } = useLiveFolder();
  const [creating, setCreating] = useState(false);

  if (folders === null) return null;
  if (!folders.length) {
    return (
      <div className="lf-empty glass-panel">
        <div className="lf-empty-icon"><Icon name="folder" size={30} /></div>
        <h2>Connect your lab folder</h2>
        <p>Choose your <strong>DISC112 Labs</strong> folder (in Documents). Your browser will ask whether this site may view the files in it, and whether it may save files there. The site only saves a file when you click Create.</p>
        <button className="btn btn--primary" onClick={connect}><Icon name="folder" size={16} /> Choose folder</button>
        <p className="lf-small">Works in Chrome and Edge. The folder is remembered on this device. Next time you may need one click to allow it again.</p>
      </div>
    );
  }

  return (
    <>
      <div className="lf-bar">
        <div className="lf-folders" role="tablist">
          {folders.map((f) => (
            <div key={f.id} className={`lf-chip ${f.id === active?.id ? 'on' : ''}`}>
              <button role="tab" aria-selected={f.id === active?.id} onClick={() => (perms[f.id] === 'granted' ? setActiveId(f.id) : reconnect(f))}>
                <Icon name="folder" size={15} /> {f.name}
                {perms[f.id] !== 'granted' && <span className="lf-chip-note">allow</span>}
              </button>
              <button className="lf-chip-x" onClick={() => forget(f)} aria-label={`Forget ${f.name}`} title="Forget this folder"><Icon name="x" size={13} /></button>
            </div>
          ))}
          <button className="lf-add" onClick={connect}><Icon name="plus" size={15} /> Add folder</button>
        </div>
        {granted && <button className="btn" onClick={() => setCreating(true)}><Icon name="file" size={16} /> Create file</button>}
        {granted && <LiveStatus watch={watch} />}
      </div>

      {active && !granted && (
        <div className="lf-empty glass-panel">
          <div className="lf-empty-icon"><Icon name="lock" size={28} /></div>
          <h2>Allow access to “{active.name}” again</h2>
          <p>Your browser remembers this folder, but asks you to confirm access when you come back. It's one click.</p>
          <button className="btn btn--primary" onClick={() => reconnect(active)}>Allow access</button>
          <p className="lf-small">Tip: choose <strong>Allow on every visit</strong> in the browser's prompt and you won't be asked again.</p>
        </div>
      )}
      {granted && watch.error && <div className="lf-error">{watch.error} <button className="btn" onClick={connect}>Choose it again</button></div>}
      {granted && files && <FolderView key={active.id} files={files} events={events} folder={active} />}
      {creating && (
        <CreateFile folder={active} onClose={() => setCreating(false)} onCreated={() => rescan()} />
      )}
    </>
  );
}

function LiveStatus({ watch }) {
  const now = useNow(1000);
  if (!watch.lastScan) return <span className="lf-status">Reading folder…</span>;
  return (
    <span className="lf-status lf-status--live" title={watch.mode === 'observer' ? 'Your browser reports changes as they happen' : 'Checking for changes every 1.5 seconds'}>
      <span className="lf-status-main"><span className="lf-pulse" /> Live</span>
      <span className="lf-status-sub">{watch.mode === 'observer' ? 'watching for saves' : 'checking every 1.5 s'} · checked {ago(watch.lastScan, now)}</span>
    </span>
  );
}

// ---- Safari / Firefox -------------------------------------------------------------------
function SnapshotFolder() {
  const { snap, events, busy, inputProps, choose } = useSnapshotFolder();
  const [creating, setCreating] = useState(false);
  const now = useNow(5000);
  const picker = <input {...inputProps} />;

  if (snap === undefined) return picker;
  if (!snap) {
    return (
      <div className="lf-empty glass-panel">
        {picker}
        <div className="lf-empty-icon"><Icon name="folder" size={30} /></div>
        <h2>Choose your lab folder</h2>
        <p>Pick your <strong>DISC112 Labs</strong> folder (in Documents). Your browser may call this an “upload”, but nothing leaves your computer.</p>
        <button className="btn btn--primary" onClick={choose} disabled={busy}><Icon name="folder" size={16} /> Choose folder</button>
        <button className="btn" onClick={() => setCreating(true)}><Icon name="download" size={16} /> Download a new lab file</button>
        <p className="lf-small">Your browser can't watch folders live or save into them. In Chrome or Edge this page updates by itself and can create files in the folder.</p>
        {creating && <CreateFile onClose={() => setCreating(false)} />}
      </div>
    );
  }

  return (
    <>
      {picker}
      <div className="lf-bar">
        <div className="lf-folders">
          <div className="lf-chip on"><span className="lf-chip-static"><Icon name="folder" size={15} /> {snap.name}</span></div>
        </div>
        <button className="btn" onClick={() => setCreating(true)}><Icon name="download" size={16} /> New file</button>
        <span className="lf-status">
          Snapshot from {clockTime(snap.takenAt)}
          <span className="lf-status-sub">{ago(snap.takenAt, now)} · saved since then? Press Refresh</span>
        </span>
        <button className="btn btn--primary" onClick={choose} disabled={busy}>
          <Icon name="refresh" size={16} /> {busy ? 'Reading…' : 'Refresh'}
        </button>
      </div>
      <FolderView key={snap.name} files={snap.files} events={events} snapshot folder={{ name: snap.name }} />
      {creating && <CreateFile snapFiles={snap.files} onClose={() => setCreating(false)} />}
    </>
  );
}

// ---- shared view: file tree, code viewer, activity ---------------------------------------
function buildTree(files) {
  const root = { dirs: new Map(), files: [] };
  for (const f of files) {
    const parts = f.path.split('/');
    let node = root;
    parts.slice(0, -1).forEach((p, i) => {
      if (!node.dirs.has(p)) node.dirs.set(p, { name: p, path: parts.slice(0, i + 1).join('/'), dirs: new Map(), files: [] });
      node = node.dirs.get(p);
    });
    node.files.push(f);
  }
  return root;
}

function FolderView({ files, events, snapshot = false, folder }) {
  const byPath = useMemo(() => new Map(files.map((f) => [f.path, f])), [files]);
  const [selected, setSelected] = useState(() => {
    const py = [...files].filter((f) => f.text != null).sort((a, b) => b.lastModified - a.lastModified);
    return py.find((f) => f.path.endsWith('.py'))?.path || py[0]?.path || null;
  });
  const [follow, setFollow] = useState(true);
  const [closed, setClosed] = useState(() => new Set());
  const now = useNow(1000);

  // Follow mode: jump to the file that was just saved. If several changed at
  // once (a Safari refresh), prefer an edited file over a new one.
  const lastEvent = events[0];
  useEffect(() => {
    if (!follow || !lastEvent) return;
    const batch = events.filter((e) => e.at === lastEvent.at && byPath.get(e.path)?.text != null);
    const pick = batch.find((e) => e.type === 'changed') || batch.find((e) => e.type === 'added') || batch.find((e) => e.type === 'saved');
    if (pick) setSelected(pick.path);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [lastEvent]);

  // Remember each file's previous text so that whichever file is shown (even
  // one we jump to after it was saved) can highlight the lines that changed.
  const seen = useRef(null);
  const [marks, setMarks] = useState({}); // path -> { lines:Set, at }
  useEffect(() => {
    const prev = seen.current;
    seen.current = new Map(files.map((f) => [f.path, f.text]));
    if (!prev) return;
    const fresh = {};
    for (const f of files) {
      const old = prev.get(f.path);
      if (old != null && f.text != null && old !== f.text) fresh[f.path] = { lines: lineDiff(old, f.text).lines, at: Date.now() };
    }
    if (Object.keys(fresh).length) setMarks((m) => ({ ...m, ...fresh }));
  }, [files]);

  const tree = useMemo(() => buildTree(files), [files]);
  const file = selected ? byPath.get(selected) : null;

  const toggle = (path) => setClosed((s) => { const n = new Set(s); n.has(path) ? n.delete(path) : n.add(path); return n; });

  const renderDir = (node, depth) => (
    <>
      {[...node.dirs.values()].sort((a, b) => a.name.localeCompare(b.name)).map((d) => (
        <li key={d.path}>
          <button className="lf-node lf-node--dir" style={{ paddingLeft: 10 + depth * 14 }} onClick={() => toggle(d.path)} aria-expanded={!closed.has(d.path)}>
            <span className={`lf-caret ${closed.has(d.path) ? '' : 'open'}`}><Icon name="chevron" size={13} /></span>
            <Icon name="folder" size={15} /> {d.name}
          </button>
          {!closed.has(d.path) && <ul>{renderDir(d, depth + 1)}</ul>}
        </li>
      ))}
      {node.files.map((f) => {
        const fresh = f.changedAt && now - f.changedAt < 10000;
        const ext = (f.name.split('.').pop() || '').toLowerCase();
        return (
          <li key={f.path}>
            <button
              className={`lf-node ${f.path === selected ? 'on' : ''} ${f.text == null ? 'lf-node--bin' : ''}`}
              style={{ paddingLeft: 10 + depth * 14 + 18 }}
              onClick={() => setSelected(f.path)}
              title={f.path}
            >
              <span className={`lf-ext lf-ext--${ext === 'py' ? 'py' : 'other'}`}>{ext.slice(0, 3) || '—'}</span>
              <span className="lf-name">{f.name}</span>
              {fresh && <span className="lf-fresh" title="Just saved" />}
              <span className="lf-when">{ago(f.lastModified, now)}</span>
            </button>
          </li>
        );
      })}
    </>
  );

  return (
    <div className="lf-grid">
      <aside className="lf-side">
        <section className="card lf-tree">
          <h2>Files <span>{files.length}</span></h2>
          {files.length ? <ul>{renderDir(tree, 0)}</ul> : <p className="lf-small">This folder is empty.</p>}
        </section>
        <section className="card lf-activity">
          <h2>
            Activity
            <label className="lf-follow" title="Show each file as soon as it's saved">
              <input type="checkbox" checked={follow} onChange={(e) => setFollow(e.target.checked)} /> Follow saves
            </label>
          </h2>
          {events.length ? (
            <ol>
              {events.map((e, i) => (
                <li key={`${e.at}-${e.path}-${i}`}>
                  <button onClick={() => e.path && byPath.has(e.path) && setSelected(e.path)} disabled={!e.path || !byPath.has(e.path)}>
                    <span className={`lf-ev lf-ev--${e.type}`} />
                    <span className="lf-ev-main">
                      <span className="lf-ev-file">{e.path ? e.path.split('/').pop() : 'No changes'}</span>
                      <span className="lf-ev-detail">{describe(e)}</span>
                    </span>
                    <span className="lf-ev-time">{clockTime(e.at)}</span>
                  </button>
                </li>
              ))}
            </ol>
          ) : (
            <p className="lf-small">{snapshot ? 'After you save in IDLE, press Refresh. Changes show up here.' : 'Save a file in IDLE and it will show up here.'}</p>
          )}
        </section>
      </aside>

      <section className="lf-viewer card">
        {file ? <CodeView file={file} now={now} mark={marks[file.path]} /> : <p className="lf-small lf-pad">Choose a file to view it.</p>}
      </section>
      <TutorSlot surface="folder" context={{ folderName: folder?.name, folder: folder?.handle ? folder : null, snapFiles: snapshot ? files : null, files, file }} />
    </div>
  );
}

function describe(e) {
  if (e.type === 'added') return 'new file';
  if (e.type === 'removed') return 'deleted';
  if (e.type === 'saved') return 'saved, no changes';
  if (e.type === 'nochange') return 'nothing changed since the last refresh';
  const parts = [];
  if (e.added) parts.push(`+${e.added}`);
  if (e.removed) parts.push(`−${e.removed}`);
  return parts.length ? `${parts.join(' ')} line${e.added + e.removed === 1 ? '' : 's'}` : 'edited';
}

// Also used by the lab pages. scrollTo: a line (from 0) to bring into view.
export function CodeView({ file, now, mark, scrollTo = -1 }) {
  const lines = useMemo(() => (file.text == null ? null : highlightPython(file.text.replace(/\r\n?/g, '\n'))), [file.text]);
  const body = useRef(null);
  // Changed lines glow for 4 seconds after a save.
  const active = mark && now - mark.at < 4000 ? mark : null;

  useEffect(() => {
    if (!mark || Date.now() - mark.at > 4000) return;
    body.current?.querySelector('.lf-ln--mark')?.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
  }, [mark, file.path]);
  useEffect(() => {
    if (scrollTo < 0 || !body.current) return;
    const row = body.current.children[scrollTo];
    if (row) body.current.scrollTop = row.offsetTop - body.current.offsetTop - 8;
  }, [scrollTo, file.path]);

  return (
    <>
      <div className="lf-viewer-head">
        <div className="lf-viewer-path">
          {file.path.split('/').map((p, i, a) => (
            <span key={i} className={i === a.length - 1 ? 'last' : ''}>{p}</span>
          ))}
        </div>
        <div className="lf-viewer-meta">
          Saved {ago(file.lastModified, now)} · {kb(file.size)}{lines && ` · ${lines.length} lines`}
        </div>
      </div>
      {lines ? (
        <pre className="lf-code" ref={body}>
          {lines.map((toks, i) => {
            const marked = active?.lines.has(i);
            return (
              <div key={marked ? `${i}-${mark.at}` : i} className={`lf-ln ${marked ? 'lf-ln--mark' : ''}`}>
                <span className="lf-num">{i + 1}</span>
                <code>{toks.length ? toks.map(([c, v], j) => (c ? <span key={j} className={c}>{v}</span> : v)) : ' '}</code>
              </div>
            );
          })}
        </pre>
      ) : (
        <p className="lf-small lf-pad">This kind of file can't be shown here.</p>
      )}
    </>
  );
}
