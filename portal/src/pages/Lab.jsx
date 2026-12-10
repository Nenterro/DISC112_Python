import { useMemo, useState } from 'react';
import { Link, Navigate, useParams } from 'react-router-dom';
import Icon from '../components/Icon';
import CreateFile from '../components/CreateFile';
import SheetView from '../components/SheetView';
import TutorSlot from '../components/TutorSlot';
import { CodeView, ago } from './LabFolder';
import { chaptersFor, findLab, fileForTask, guideOf, headingLine } from '../lib/labs';
import { findUnit } from '../lib/course';
import { setLabFile, useLabFiles, useProgress } from '../lib/progress';
import { useFolderMode, useLiveFolder, useSnapshotFolder } from '../lib/useFolder';
import { useNow } from '../lib/useNow';
import { clock } from '../lib/format';
import './LabFolder.css';
import './Lab.css';

const chapterLink = (c) => `/watch/${c.slug}?t=${Math.floor(c.start)}`;

export default function Lab() {
  const { key } = useParams();
  const lab = findLab(key);
  const mode = useFolderMode();
  const live = useLiveFolder({ enabled: mode === 'live' });
  const snapshot = useSnapshotFolder({ enabled: mode === 'snapshot' });
  const chosen = useLabFiles();
  const progress = useProgress();
  const now = useNow(1000);
  const [selected, setSelected] = useState(0);
  const [creating, setCreating] = useState(null); // initial choice for the dialog

  const files = mode === 'live' ? (live.granted ? live.files : null) : snapshot.snap?.files || null;
  const pyFiles = useMemo(() => (files || []).filter((f) => /\.py$/i.test(f.name)), [files]);

  if (!lab) return <Navigate to="/" replace />;
  const unit = findUnit(lab.unit);
  const guide = guideOf(lab);
  const setup = chaptersFor(lab, lab.setupChapters);
  const matches = lab.tasks.map((t) => fileForTask(lab, t, pyFiles, chosen));
  const task = lab.tasks[selected] || lab.tasks[0];
  const match = matches[selected];
  const scrollTo = lab.files === 'one' && match?.file ? headingLine(match.file.text, task) : -1;
  const folderName = mode === 'live' ? live.active?.name : snapshot.snap?.name;

  const openCreate = (t) => setCreating(lab.files === 'one' ? lab.key : `${lab.key}/${t.key}`);
  const onCreated = (name, how) => { if (how === 'written') live.rescan(); };

  return (
    <div className="page lab-page">
      <header className="unit-head">
        <p className="eyebrow"><span className="pill pill--labs">Lab</span> Unit {unit.number} · {lab.section}</p>
        <h1>{lab.title}: {lab.subtitle}</h1>
        <p className="lede">
          The lab sheet, exactly as it is handed out. Try the tasks yourself first. If you get stuck, or want to check
          your work, the guide sections under the sheet take you to the right part of the {guide?.id || 'guide'} video.
          {lab.unitNote && <> {lab.unitNote}</>}
        </p>
        <div className="lab-links">
          <button className="btn btn--primary" onClick={() => openCreate(lab.tasks[0])}><Icon name="file" size={14} /> Create {lab.files === 'one' ? 'my lab file' : 'my task files'}</button>
          {guide?.available && (
            <Link to={`/watch/${guide.slug}`} className="btn">
              <Icon name="play" size={14} /> Watch the {guide.id} guide{progress[guide.slug]?.watched && <span className="lab-watched"><Icon name="check" size={12} /></span>}
            </Link>
          )}
        </div>
      </header>

      <SheetView src={`/sheets/${lab.key}.docx`} title={`${lab.title} lab sheet`} />

      <section className="card lab-guide">
        <h2>The {guide?.id || ''} guide, section by section</h2>
        <p className="muted">Each link opens the guide video at that moment.</p>
        {setup.length > 0 && (
          <div className="lab-guide-row">
            <h3>Before the tasks</h3>
            <div className="lab-chapters">
              {setup.map((c) => (
                <Link key={c.start} to={chapterLink(c)} className="lab-chapter"><Icon name="play" size={12} /> {c.title} <span>{clock(c.start)}</span></Link>
              ))}
            </div>
          </div>
        )}
        {lab.tasks.map((t) => {
          const chs = chaptersFor(lab, t.chapters);
          return (
            <div key={t.key} className="lab-guide-row">
              <h3>{t.title}{t.marks && <span className="lab-marks">{t.marks} marks</span>}</h3>
              {chs.length > 0 ? (
                <div className="lab-chapters">
                  {chs.map((c) => (
                    <Link key={c.start} to={chapterLink(c)} className="lab-chapter"><Icon name="play" size={12} /> {c.title} <span>{clock(c.start)}</span></Link>
                  ))}
                </div>
              ) : <p className="muted">Not in this guide yet.</p>}
              {t.ambiguity && <div className="lab-ask"><Icon name="alert" size={16} /><p>{t.ambiguity}</p></div>}
            </div>
          );
        })}
      </section>

      <section className="card lab-before">
        <h2>Good to know</h2>
        <p className="lab-filerule"><Icon name="file" size={16} /> {lab.fileRule}</p>
        <ul className="lab-rules">{lab.rules.map((r) => <li key={r}>{r}</li>)}</ul>
      </section>

      <h2 className="lab-files-title">Your files</h2>
      <FolderStrip mode={mode} live={live} snapshot={snapshot} now={now} />

      <div className="lab-grid">
        <ol className="lab-tasks">
          {lab.tasks.map((t, i) => {
            const m = matches[i];
            return (
              <li key={t.key} className={`card lab-task ${i === selected ? 'lab-task--on' : ''}`} onClick={() => setSelected(i)}>
                <h2>
                  <button className="lab-task-title" onClick={() => setSelected(i)} aria-pressed={i === selected}>{t.title}</button>
                  {t.marks && <span>{t.marks} marks</span>}
                </h2>
                <div className="lab-file" onClick={(e) => e.stopPropagation()}>
                  {!files ? (
                    <span className="lab-file-none">Connect your lab folder (above) to see your file for this task here.</span>
                  ) : m.file ? (
                    <>
                      <span className="lf-ext lf-ext--py">py</span>
                      <button className="lab-file-name" onClick={() => setSelected(i)}>{m.file.path}</button>
                      <span className="lab-file-when">saved {ago(m.file.lastModified, now)}</span>
                    </>
                  ) : (
                    <span className="lab-file-none">No file for this task yet.</span>
                  )}
                  <span className="lab-file-actions">
                    {files && pyFiles.length > 0 && (
                      <select
                        value={chosen[m.key] && pyFiles.some((f) => f.path === chosen[m.key]) ? chosen[m.key] : ''}
                        onChange={(e) => setLabFile(m.key, e.target.value)}
                        aria-label="Which file is this task in?"
                        title="Which file is this task in?"
                      >
                        <option value="">Find it by its name</option>
                        {pyFiles.map((f) => <option key={f.path} value={f.path}>{f.path}</option>)}
                      </select>
                    )}
                    {(!m.file || !files) && (
                      <button className="btn btn--small" onClick={() => { setSelected(i); openCreate(t); }}>
                        <Icon name={mode === 'live' && live.granted ? 'file' : 'download'} size={14} /> Create {lab.files === 'one' ? 'the lab file' : 'this file'}
                      </button>
                    )}
                  </span>
                </div>
              </li>
            );
          })}
        </ol>

        <aside className="lab-side">
          <section className="card lf-viewer lab-viewer">
            {match?.file ? (
              <>
                <CodeView file={match.file} now={now} scrollTo={scrollTo} />
                <p className="lab-viewer-foot">
                  {match.how === 'name' ? `Found by its name in ${folderName}.` : `Chosen for this task.`}
                  {lab.files === 'one' && scrollTo < 0 && ` No "${task.heading}" heading found yet.`}
                  {mode === 'snapshot' && ' Saved since then? Press Refresh above.'}
                </p>
              </>
            ) : (
              <div className="lab-viewer-empty">
                <Icon name="file" size={26} />
                <p>{files ? `Your file for ${task.title.split(':')[0]} will show here, updating as you save.` : 'Connect your lab folder to see your file here while you work.'}</p>
              </div>
            )}
          </section>
          <TutorSlot surface="lab" context={{
            lab, task, file: match?.file, files, folderName,
            folder: mode === 'live' && live.granted ? live.active : null,
            snapFiles: mode === 'snapshot' ? snapshot.snap?.files || [] : null,
          }} />
        </aside>
      </div>

      {creating && (
        <CreateFile
          initial={creating}
          folder={mode === 'live' && live.granted ? live.active : null}
          snapFiles={mode === 'snapshot' ? snapshot.snap?.files || [] : null}
          onClose={() => setCreating(null)}
          onCreated={onCreated}
          onConnect={mode === 'live' ? async () => { if (await live.connect()) setCreating(null); } : null}
        />
      )}
      <div className="pager">
        <Link to={`/unit/${unit.number}/labs`}><Icon name="back" size={16} /> Unit {unit.number} labs</Link>
      </div>
    </div>
  );
}

// Folder status above the tasks: connect, allow again, live, or snapshot + Refresh.
function FolderStrip({ mode, live, snapshot, now }) {
  if (mode === 'live') {
    if (live.folders === null) return null;
    if (!live.folders.length) {
      return (
        <div className="lab-strip">
          <Icon name="folder" size={18} />
          <span>Connect your <strong>DISC112 Labs</strong> folder to see your files beside each task, and to create them from here.</span>
          <button className="btn btn--primary" onClick={live.connect}>Choose folder</button>
        </div>
      );
    }
    if (!live.granted) {
      return (
        <div className="lab-strip">
          <Icon name="lock" size={18} />
          <span>Your browser asks you to allow access to <strong>{live.active.name}</strong> again.</span>
          <button className="btn btn--primary" onClick={() => live.reconnect(live.active)}>Allow access</button>
        </div>
      );
    }
    return (
      <div className="lab-strip lab-strip--ok">
        <span className="lf-pulse" />
        <span>Live from <strong>{live.active.name}</strong>: your files update here each time you save in IDLE.</span>
        <Link to="/folder" className="text-link">My lab folder</Link>
      </div>
    );
  }
  const { snap, busy, inputProps, choose } = snapshot;
  return (
    <div className="lab-strip">
      <input {...inputProps} />
      <Icon name="folder" size={18} />
      {snap ? <span>Snapshot of <strong>{snap.name}</strong> from {ago(snap.takenAt, now)}. Saved since then? Press Refresh.</span>
        : <span>Choose your <strong>DISC112 Labs</strong> folder to see your files beside each task.</span>}
      <button className="btn btn--primary" onClick={choose} disabled={busy}>
        <Icon name={snap ? 'refresh' : 'folder'} size={15} /> {busy ? 'Reading…' : snap ? 'Refresh' : 'Choose folder'}
      </button>
    </div>
  );
}
