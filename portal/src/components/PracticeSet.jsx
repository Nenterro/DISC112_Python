// A unit's practice problems (course/practice/u<N>.json), laid out like a lab sheet:
// a white page per tier, each problem with its sample run in an IDLE shell, and an IDLE
// editor to write the answer in and check it (marked like the "write the code" check-ins:
// lib/codecheck.js). Drafts are shown only with ?preview=1.
import { useEffect, useState } from 'react';
import { useSearchParams } from 'react-router-dom';
import Icon from './Icon';
import IdleWindow, { IdleEditorInput, transcriptLines } from './IdleWindow';
import { RunShell } from './CheckinCard';
import { askTutor } from './TutorSlot';
import { findUnit } from '../lib/course';
import { gradeCode, startCode } from '../lib/codecheck';
import { warmPython } from '../lib/pyrun';
import { TUTOR_ON } from '../lib/tutor';
import './PracticeSet.css';

const KEY = 'disc112.practice.v1';
const load = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return {}; } };
const save = (id, value) => {
  const all = load();
  all[id] = { ...(all[id] || {}), ...value, at: Date.now() };
  try { localStorage.setItem(KEY, JSON.stringify(all)); } catch { /* full */ }
};

// `code` in backticks → inline code.
function Inline({ text }) {
  return String(text).split(/(`[^`]+`)/g).map((part, i) => (part.startsWith('`') && part.endsWith('`')
    ? <code key={i}>{part.slice(1, -1)}</code> : part));
}

export default function PracticeSet({ unit }) {
  const [params] = useSearchParams();
  const set = findUnit(unit)?.practice;
  const preview = params.get('preview') === '1';
  const [done, setDone] = useState(load);
  if (!set || (set.status !== 'released' && !preview)) {
    return <div className="empty">Practice problems for this unit are coming soon.</div>;
  }
  const all = set.tiers.flatMap((t) => t.problems);
  const solved = all.filter((p) => done[`u${unit}-${p.id}`]?.correct).length;

  return (
    <div className="practice">
      {set.status !== 'released' && (
        <div className="lab-ask"><Icon name="alert" size={16} /><p><strong>Draft for review.</strong> Students don't see this set until it is released.</p></div>
      )}
      <p className="practice-intro">{set.intro} <strong>{solved} of {all.length} solved on this device.</strong></p>
      <nav className="practice-toc">
        {set.tiers.map((t) => (
          <a key={t.key} href={`#tier-${t.key}`}>{t.title} <span>{t.problems.filter((p) => done[`u${unit}-${p.id}`]?.correct).length}/{t.problems.length}</span></a>
        ))}
      </nav>
      {set.tiers.map((t) => (
        <section key={t.key} id={`tier-${t.key}`} className="practice-page">
          <h2>{t.title}</h2>
          <p className="practice-blurb">{t.blurb}</p>
          <ol className="practice-list">
            {t.problems.map((p) => (
              <Problem key={p.id} unit={unit} p={p} state={done[`u${unit}-${p.id}`]}
                onSolved={() => setDone(load())} />
            ))}
          </ol>
        </section>
      ))}
    </div>
  );
}

function Problem({ unit, p, state, onSolved }) {
  const id = `u${unit}-${p.id}`;
  const [code, setCode] = useState(() => state?.code ?? startCode(p));
  const [grade, setGrade] = useState(null);
  const [marking, setMarking] = useState(false);
  const [open, setOpen] = useState(false);
  const [showModel, setShowModel] = useState(false);
  const filename = `${p.id}.py`;
  useEffect(() => { if (open) warmPython(); }, [open]);
  useEffect(() => { const t = setTimeout(() => save(id, { code }), 400); return () => clearTimeout(t); }, [id, code]);

  const check = async () => {
    setMarking(true);
    const g = await gradeCode({ ...p, filename }, code);
    setMarking(false);
    setGrade(g);
    if (g.correct) { save(id, { correct: true, code }); onSolved(); }
  };
  const sample = p.samples?.[0];
  const ask = () => askTutor(
    `I'm doing practice problem ${p.id} "${p.title}" (Unit ${unit}). The problem: ${p.statement.join(' ')}${sample ? `\n\nThe sample run shows:\n${sample.transcript.map((t) => t.text).join('')}` : ''}\n\nMy code:\n${code}\n\n${grade ? `It was marked ${grade.correct ? 'right' : 'wrong'}${grade.reason ? ` (${grade.reason})` : ''}.` : 'I haven\'t checked it yet.'} Can you give me a hint?`,
  );

  return (
    <li className="practice-problem" id={`p-${p.id}`}>
      <h3>
        <span className="practice-id">{p.id}</span> {p.title}
        {state?.correct && <span className="practice-solved"><Icon name="check" size={13} /> Solved</span>}
        <span className="practice-after">after video {p.after}</span>
      </h3>
      {p.statement.map((s, i) => <p key={i}><Inline text={s} /></p>)}
      {sample && (
        <div className="practice-sample">
          <div className="practice-label">{p.showOutput || !p.inputs ? 'Your program should show' : `Sample run${p.samples.length > 1 ? 's' : ''} (what you type is in black)`}</div>
          <div className="practice-samples">
            {p.samples.map((s, i) => (
              <IdleWindow key={i} kind="shell" filename={filename} lines={[{ type: 'restart' }, ...transcriptLines(s.transcript), { type: 'in', text: '' }]} className="practice-idle" />
            ))}
          </div>
        </div>
      )}

      {!open ? (
        <button className="btn btn--small" onClick={() => setOpen(true)}>
          <Icon name="file" size={13} /> {state?.code && state.code !== startCode(p) ? 'Carry on with my answer' : 'Write it here'}
        </button>
      ) : (
        <div className="practice-work">
          <IdleEditorInput filename={filename} value={code} onChange={(v) => { setCode(v); setGrade(null); }}
            readOnly={marking} rows={Math.max(3, p.answer.split('\n').length + 1)}
            onKeyDown={(e) => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); check(); } }} />
          <div className="practice-actions">
            <button className="btn btn--primary btn--small" onClick={check} disabled={marking || !code.trim()}>
              {marking ? 'Running…' : 'Run and check'}
            </button>
            {grade && !grade.correct && !showModel && <button className="btn btn--small" onClick={() => setShowModel(true)}>Show an answer</button>}
            {TUTOR_ON && <button className="btn btn--small" onClick={ask}><Icon name="puzzle" size={13} /> Ask the tutor for a hint</button>}
            <span className="practice-key">Ctrl + Enter also checks</span>
          </div>
          {grade && (
            <div className={`ci-result ${grade.correct ? 'ci-result--right' : 'ci-result--wrong'}`} aria-live="polite">
              <strong>{grade.correct ? 'Right.' : 'Not yet.'}</strong>
              {grade.reason && <span> {grade.reason}</span>}
              {grade.correct && grade.runs.length > 1 && <span> It worked for all {grade.runs.length} sample runs.</span>}
              {grade.runs?.length > 0 && (
                <div className={`ci-runs ${grade.correct ? '' : 'ci-runs--two'}`}>
                  <div><div className="ci-run-label">Your program{grade.runs.at(-1).inputs.length ? `, typing ${grade.runs.at(-1).inputs.join(', ')}` : ''}</div><RunShell filename={filename} transcript={grade.runs.at(-1).mine.transcript} /></div>
                  {!grade.correct && <div><div className="ci-run-label">It should show</div><RunShell filename={filename} transcript={grade.runs.at(-1).expected.transcript} /></div>}
                </div>
              )}
            </div>
          )}
          {(showModel || grade?.correct) && (
            <div className="practice-model">
              <div className="ci-run-label">{grade?.correct ? 'One way to write it, the class way' : 'One right answer'}</div>
              <IdleWindow kind="editor" filename={filename} code={p.answer} />
            </div>
          )}
        </div>
      )}
    </li>
  );
}
