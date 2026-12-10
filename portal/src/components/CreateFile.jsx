import { useEffect, useMemo, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import Icon from './Icon';
import { canWrite, downloadFile, existingFile, writeFile } from '../lib/folders';
import { fileChoices, findLab, templateFor } from '../lib/labs';
import { highlightPython } from '../lib/highlight';
import { saveStudent, setLabFile, useStudent } from '../lib/progress';
import './CreateFile.css';

const BAD_CHARS = /[\\/:*?"<>|]/;
const withPy = (n) => (/\.py$/i.test(n.trim()) ? n.trim() : `${n.trim()}.py`);

/**
 * "Create file": the student picks a lab (or a task) or a blank file, sees the file,
 * and only a click writes it. Never replaces a file without an explicit tick.
 *   folder     the connected folder ({ name, handle }) in Chrome/Edge, else null
 *   snapFiles  files of the Safari/Firefox snapshot, to warn about a name in use
 *   initial    'blank' | '<labKey>' | '<labKey>/<taskKey>'
 *   onCreated(name, how)  how: 'written' | 'downloaded'. A written lab file is also
 *                         remembered as that task's file (progress.setLabFile).
 *   onConnect  shown when there's no folder yet (Chrome/Edge)
 *   proposed   { name, text }: a file the AI tutor suggests (propose_file). The same
 *              preview and the same Create click; the lab/template choice is hidden.
 */
export default function CreateFile({ onClose, folder = null, snapFiles = null, initial = 'blank', onCreated, onConnect, proposed = null }) {
  const student = useStudent();
  const choices = useMemo(() => fileChoices(), []);
  const [choice, setChoice] = useState(initial);
  const picked = proposed ? null : choices.find((c) => c.value === choice) || null;
  const tpl = proposed
    ? { name: proposed.name, text: proposed.text.endsWith('\n') ? proposed.text : `${proposed.text}\n` }
    : templateFor(student, picked?.lab, picked?.task);
  const [name, setName] = useState(tpl.name);
  const [nameTouched, setNameTouched] = useState(false);
  const [exists, setExists] = useState(null); // existing file name, or null
  const [replace, setReplace] = useState(false);
  const [state, setState] = useState({ step: 'edit' }); // edit | busy | done | denied | error
  const dialog = useRef(null);

  // The file name follows the choice and the ID until the student edits it.
  useEffect(() => { if (!nameTouched) setName(tpl.name); }, [tpl.name, nameTouched]);

  const fileName = name.trim() ? withPy(name) : '';
  const nameError = !name.trim() ? 'Give the file a name.' : BAD_CHARS.test(name) ? 'A file name can\'t contain \\ / : * ? " < > |' : null;
  const missing = picked && (!student.name.trim() || !student.id.trim());

  // Is the name already taken in the folder?
  useEffect(() => {
    setReplace(false);
    if (!fileName || nameError) { setExists(null); return; }
    if (snapFiles) {
      const hit = snapFiles.find((f) => !f.path.includes('/') && f.name.toLowerCase() === fileName.toLowerCase());
      setExists(hit?.name || null);
      return;
    }
    if (!folder) { setExists(null); return; }
    let live = true;
    const id = setTimeout(() => existingFile(folder.handle, fileName).then((n) => live && setExists(n)).catch(() => live && setExists(null)), 150);
    return () => { live = false; clearTimeout(id); };
  }, [fileName, nameError, folder, snapFiles]);

  useEffect(() => {
    dialog.current?.querySelector('select, input')?.focus();
    const onKey = (e) => { if (e.key === 'Escape') onClose(); };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [onClose]);

  const preview = useMemo(() => highlightPython(tpl.text.replace(/\n$/, '')), [tpl.text]);
  const blocked = !!nameError || !!missing || (exists && !replace) || state.step === 'busy';

  const create = async () => {
    if (blocked) return;
    setState({ step: 'busy' });
    try {
      if (!(await canWrite(folder.handle, true))) { setState({ step: 'denied' }); return; }
      const saved = await writeFile(folder.handle, fileName, tpl.text, { replace: !!exists && replace });
      setState({ step: 'done', how: 'written', name: saved });
      if (!proposed && choice !== 'blank') setLabFile(choice, saved); // the lab page shows this file for the task
      onCreated?.(saved, 'written');
    } catch (err) {
      if (err?.name === 'ExistsError') { setExists(fileName); setState({ step: 'edit' }); return; }
      setState({ step: 'error', message: err?.message || String(err) });
    }
  };
  const download = () => {
    if (nameError || missing) return;
    downloadFile(fileName, tpl.text);
    setState({ step: 'done', how: 'downloaded', name: fileName });
    onCreated?.(fileName, 'downloaded');
  };

  const lab = picked?.lab || (choice !== 'blank' ? findLab(choice.split('/')[0]) : null);

  // Drawn in <body>: pages animate in with a transform, which would trap a fixed
  // overlay inside the page instead of covering the window.
  return createPortal(
    <div className="cf-scrim" onPointerDown={(e) => e.target === e.currentTarget && onClose()}>
      <div className="cf glass-panel" role="dialog" aria-modal="true" aria-labelledby="cf-title" ref={dialog}>
        <div className="cf-head">
          <h2 id="cf-title"><Icon name="file" size={18} /> {proposed ? 'A file the tutor suggests' : 'Create a file'}</h2>
          <button className="sb-icon-btn" onClick={onClose} aria-label="Close"><Icon name="x" size={18} /></button>
        </div>

        {state.step === 'done' ? (
          <div className="cf-done">
            <div className="lf-empty-icon"><Icon name="check" size={28} /></div>
            {state.how === 'written' ? (
              <>
                <h3>{state.name} is in {folder.name}</h3>
                <p>Open it in IDLE: click <strong>File</strong>, then <strong>Open…</strong>, go to your <strong>{folder.name}</strong> folder and choose <strong>{state.name}</strong>. Write your code under the task heading, then save with Control S (Command S on a Mac).</p>
              </>
            ) : (
              <>
                <h3>{state.name} was downloaded</h3>
                <p>Your browser saved it in your <strong>Downloads</strong> folder (or asked you where to save it). Move it into your <strong>DISC112 Labs</strong> folder in Documents, then open it in IDLE with <strong>File</strong>, then <strong>Open…</strong>.</p>
                <p className="lf-small">If a file with this name was already in Downloads, your browser may have added a number to the name. Rename it back before you move it.</p>
              </>
            )}
            <div className="btn-row"><button className="btn btn--primary" onClick={onClose}>Done</button></div>
          </div>
        ) : (
          <>
            <div className="cf-form">
              {proposed && <p className="lf-small">Read it before you save it. The tutor can make mistakes: run it in IDLE and check the output against the lab sheet.</p>}
              {!proposed && (<>
              <label className="cf-field">
                <span>What is this file for?</span>
                <select value={choice} onChange={(e) => { setChoice(e.target.value); setNameTouched(false); }}>
                  {choices.map((c) => <option key={c.value} value={c.value}>{c.label}</option>)}
                  <option value="blank">A blank file (name and ID only)</option>
                </select>
              </label>
              <div className="cf-row">
                <label className="cf-field">
                  <span>Your name</span>
                  <input value={student.name} onChange={(e) => saveStudent({ name: e.target.value })} placeholder="Ali Khan" autoComplete="name" />
                </label>
                <label className="cf-field">
                  <span>Your ID (roll number)</span>
                  <input value={student.id} onChange={(e) => saveStudent({ id: e.target.value })} placeholder="2029-11-001" />
                </label>
              </div>
              <p className="lf-small">Kept on this device only, so you don't have to type them again.</p>
              </>)}
              <label className="cf-field">
                <span>File name</span>
                <input value={name} onChange={(e) => { setName(e.target.value); setNameTouched(true); }} placeholder="e.g. practice.py" spellCheck={false} />
              </label>
              {lab && <p className="cf-rule"><Icon name="book" size={14} /> {lab.fileRule}</p>}
              {nameError && name && <p className="cf-warn">{nameError}</p>}
              {missing && <p className="cf-warn">Add your name and ID: the lab sheet asks for them at the top of the file, and your ID goes in the file name.</p>}
            </div>

            <div className="cf-preview">
              <div className="cf-preview-head">Preview: <strong>{fileName || '…'}</strong></div>
              <pre className="lf-code cf-code">
                {preview.map((toks, i) => (
                  <div key={i} className="lf-ln">
                    <span className="lf-num">{i + 1}</span>
                    <code>{toks.length ? toks.map(([c, v], j) => (c ? <span key={j} className={c}>{v}</span> : v)) : ' '}</code>
                  </div>
                ))}
              </pre>
            </div>

            {exists && (
              <div className="cf-exists">
                <p><strong>{exists}</strong> already exists in {folder?.name || 'your folder'}.{' '}
                  {folder ? 'Creating it again would replace everything in it with the lines above.' : 'Your browser will save the download under another name, so nothing is replaced.'}</p>
                {folder && (
                  <label className="cf-check">
                    <input type="checkbox" checked={replace} onChange={(e) => setReplace(e.target.checked)} />
                    Yes, replace my existing {exists}. Its current contents will be lost.
                  </label>
                )}
              </div>
            )}
            {state.step === 'denied' && (
              <p className="cf-warn">Your browser didn't allow this site to save files in {folder.name}. You can try again and choose Allow, or download the file and move it into the folder yourself.</p>
            )}
            {state.step === 'error' && <p className="cf-warn">The file couldn't be saved: {state.message}</p>}

            <div className="cf-actions">
              {folder ? (
                <>
                  <button className={`btn ${exists ? 'btn--danger' : 'btn--primary'}`} onClick={create} disabled={blocked}>
                    <Icon name="file" size={16} /> {state.step === 'busy' ? 'Saving…' : exists ? `Replace ${exists}` : `Create in ${folder.name}`}
                  </button>
                  <button className="btn" onClick={download} disabled={!!nameError || !!missing}><Icon name="download" size={16} /> Download instead</button>
                </>
              ) : (
                <>
                  <button className="btn btn--primary" onClick={download} disabled={!!nameError || !!missing}><Icon name="download" size={16} /> Download the file</button>
                  {onConnect && <button className="btn" onClick={onConnect}><Icon name="folder" size={16} /> Connect your lab folder first</button>}
                </>
              )}
              <button className="btn cf-cancel" onClick={onClose}>Cancel</button>
            </div>
            <p className="lf-small cf-foot">
              {folder ? 'Nothing is saved until you click the button. The file is written straight into your folder on this computer; nothing is uploaded.'
                : 'This browser can\'t save into folders, so the file is downloaded. Nothing is uploaded.'}
            </p>
          </>
        )}
      </div>
    </div>,
    document.body,
  );
}
