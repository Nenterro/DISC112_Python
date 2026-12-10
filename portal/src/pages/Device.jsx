import { useEffect, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import { allVideos } from '../lib/course';
import { exportProgress, importProgress, persistStorage, resetProgress, savePrefs, saveStudent, useCheckins, usePrefs, useProgress, useStudent } from '../lib/progress';
import { LIVE_SUPPORTED, folderPermission, forgetFolder, listFolders, loadSnapshot } from '../lib/folders';
import Icon from '../components/Icon';

export default function Device() {
  const progress = useProgress();
  const ready = allVideos.filter((v) => v.available);
  const watched = ready.filter((v) => progress[v.slug]?.watched);
  const started = ready.filter((v) => !progress[v.slug]?.watched && progress[v.slug]?.position > 5);
  const last = Object.values(progress).reduce((m, p) => Math.max(m, p.at || 0), 0);

  const [storage, setStorage] = useState(null);
  const [message, setMessage] = useState(null);
  const fileInput = useRef(null);
  useEffect(() => { persistStorage().then(setStorage); }, []);

  const download = () => {
    const blob = new Blob([exportProgress()], { type: 'application/json' });
    const a = Object.assign(document.createElement('a'), {
      href: URL.createObjectURL(blob),
      download: `disc112-progress-${new Date().toISOString().slice(0, 10)}.json`,
    });
    a.click();
    URL.revokeObjectURL(a.href);
  };
  const restore = async (e) => {
    const file = e.target.files[0];
    e.target.value = '';
    if (!file) return;
    try {
      const n = importProgress(await file.text());
      setMessage({ ok: true, text: n ? `Restored ${n} item${n === 1 ? '' : 's'} (videos and check-in answers) from the backup.` : 'Nothing new in that backup: this device was already up to date.' });
    } catch (err) {
      setMessage({ ok: false, text: err.message || 'That file could not be read.' });
    }
  };
  const reset = () => {
    if (confirm('Clear all watched marks, resume positions, check-in answers and Start here steps on this device? This cannot be undone, so download a backup first if unsure.')) {
      resetProgress();
      setMessage({ ok: true, text: 'Progress on this device was cleared.' });
    }
  };

  return (
    <div className="page device">
      <header className="unit-head">
        <p className="eyebrow">This device</p>
        <h1>Progress and data</h1>
        <p className="lede">
          Your progress is saved in this browser, on this device. There are no accounts, so a different
          computer or browser starts fresh. To move your progress, download a backup here and restore it there.
        </p>
      </header>

      <div className="stat-row">
        <div className="stat card"><span className="stat-n">{watched.length}<small>/{ready.length}</small></span><span>videos watched</span></div>
        <div className="stat card"><span className="stat-n">{started.length}</span><span>in progress</span></div>
        <div className="stat card"><span className="stat-n stat-n--sm">{last ? new Date(last).toLocaleDateString(undefined, { day: 'numeric', month: 'short' }) : '–'}</span><span>last watched</span></div>
      </div>

      {message && <div className={`notice ${message.ok ? 'notice--ok' : 'notice--bad'}`}>{message.text}</div>}

      <section className="card device-card">
        <h2>Backup</h2>
        <p className="muted">A small file with your watched videos, where you stopped in each one, your check-in answers, your Start here steps and your settings.</p>
        <div className="btn-row">
          <button className="btn btn--primary" onClick={download}>Download backup</button>
          <button className="btn" onClick={() => fileInput.current.click()}>Restore from a backup</button>
          <input ref={fileInput} type="file" accept="application/json,.json" hidden onChange={restore} />
          <button className="btn btn--danger" onClick={reset}>Clear progress</button>
        </div>
      </section>

      <section className="card device-card">
        <h2>Keep progress safe</h2>
        {storage === 'persisted' && <p className="muted"><span className="ok-dot" /> This browser will keep your progress even when it is short of space.</p>}
        {storage === 'not-persisted' && (
          <>
            <p className="muted">Browsers can clear saved data for sites you haven't used in a while, or when the computer is short of space. You can ask this browser to keep it.</p>
            <div className="btn-row"><button className="btn" onClick={async () => setStorage(await persistStorage(true))}>Ask the browser to keep it</button></div>
          </>
        )}
        {storage === 'unsupported' && <p className="muted">This browser doesn't support this. A backup file is the safe option.</p>}
      </section>

      <SettingsCard />

      <FoldersCard />
    </div>
  );
}

function FoldersCard() {
  const [folders, setFolders] = useState(null);
  const [perms, setPerms] = useState({});
  const [snap, setSnap] = useState(null);

  const load = async () => {
    if (LIVE_SUPPORTED) {
      const list = await listFolders();
      const p = {};
      for (const f of list) p[f.id] = await folderPermission(f.handle).catch(() => 'denied');
      setFolders(list);
      setPerms(p);
    } else {
      setSnap(await loadSnapshot());
      setFolders([]);
    }
  };
  useEffect(() => { load(); }, []);
  if (folders === null) return null;

  return (
    <section className="card device-card">
      <h2>Lab folders</h2>
      {LIVE_SUPPORTED ? (
        folders.length ? (
          <>
            <p className="muted">This browser remembers these folders between visits. “Needs a click” means it will ask you to allow access again when you open My lab folder.</p>
            <ul className="folder-list">
              {folders.map((f) => (
                <li key={f.id}>
                  <Icon name="folder" size={16} />
                  <span className="folder-name">{f.name}</span>
                  <span className={`folder-perm ${perms[f.id] === 'granted' ? 'ok' : ''}`}>{perms[f.id] === 'granted' ? 'Allowed' : 'Needs a click'}</span>
                  <button className="btn btn--small" onClick={async () => { await forgetFolder(f.id); load(); }}>Forget</button>
                </li>
              ))}
            </ul>
          </>
        ) : <p className="muted">No folders yet. <Link to="/folder" className="text-link">Connect your lab folder</Link>.</p>
      ) : (
        <p className="muted">
          This browser can't remember folders, only the last copy you chose
          {snap ? <> (<strong>{snap.name}</strong>, {new Date(snap.takenAt).toLocaleString()})</> : ''}. In Chrome or Edge the folder is remembered and updates live.
        </p>
      )}
    </section>
  );
}

function SettingsCard() {
  const prefs = usePrefs();
  const student = useStudent();
  const answered = Object.values(useCheckins()).reduce((n, v) => n + Object.values(v || {}).filter((r) => r.correct != null).length, 0);
  return (
    <section className="card device-card">
      <h2>Settings</h2>
      <label className="ci-toggle setting">
        <input type="checkbox" checked={prefs.checkins} onChange={(e) => savePrefs({ checkins: e.target.checked })} />
        <span>
          Pause videos for check-in questions
          <small>Short questions at the end of some chapters. {answered ? `You've answered ${answered} so far.` : ''}</small>
        </span>
      </label>
      <div className="setting-row">
        <span>Name and ID for new lab files</span>
        <small>{student.name || student.id ? `${student.name || '(no name)'} · ${student.id || '(no ID)'}` : 'Not set. You can enter them when you create a file.'}</small>
        {(student.name || student.id) && <button className="btn btn--small" onClick={() => saveStudent({ name: '', id: '' })}>Forget them</button>}
      </div>
    </section>
  );
}
