import { useEffect, useRef, useState } from 'react';
import Icon from './Icon';
import IdleWindow, { IdleEditorInput, transcriptLines } from './IdleWindow';
import { askTutor } from './TutorSlot';
import { correctText, isCorrect } from '../lib/checkins';
import { gradeCode, modelProgram, startCode } from '../lib/codecheck';
import { warmPython } from '../lib/pyrun';
import { TUTOR_ON } from '../lib/tutor';
import './CheckinCard.css';

const KIND_LABEL = { mcq: 'Quick check', predict: 'Predict the output', type: 'Type the answer', code: 'Write the code' };

/** The code above a question, as IDLE shows it: an editor (default) or the shell. */
export function QuestionCode({ c }) {
  if (c.shell) return <IdleWindow kind="shell" filename={c.filename || 'program.py'} lines={c.shell} className="ci-idle" />;
  if (c.code) return <IdleWindow kind="editor" filename={c.filename || 'program.py'} code={c.code} className="ci-idle" />;
  return null;
}

/** A shell window showing one run: RESTART, then what the program printed and what was typed. */
export function RunShell({ filename, transcript = [] }) {
  const lines = [{ type: 'restart' }, ...transcriptLines(transcript), { type: 'in', text: '' }];
  return <IdleWindow kind="shell" filename={filename} lines={lines} className="ci-idle" />;
}

/**
 * One check-in question, drawn over the video by the player.
 *   onAnswer({ correct, answer })  saves the result (called once, when the student checks)
 *   onSkip()                       closes without answering
 *   onContinue()                   closes after the explanation
 *   onTurnOff()                    turns check-ins off for every video
 */
export default function CheckinCard({ checkin: c, number, total, onAnswer, onSkip, onContinue, onTurnOff, onState, onContinueLabel = 'Continue the video' }) {
  const [choice, setChoice] = useState(null);
  const [typed, setTyped] = useState('');
  const [done, setDone] = useState(null); // { correct, answer } once checked
  const first = useRef(null);
  const next = useRef(null);
  const hasOptions = !!c.options?.length;
  const mono = c.kind === 'predict';
  const isCode = c.kind === 'code';
  const [code, setCode] = useState(() => (isCode ? startCode(c) : ''));
  const [marking, setMarking] = useState(false);
  const [showModel, setShowModel] = useState(false);
  useEffect(() => { if (isCode) warmPython(); }, [isCode]);
  // Tell the page (and so the tutor) what the student has picked or typed, and the result.
  useEffect(() => {
    onState?.({
      choice: choice == null ? null : c.options?.[choice],
      typed: isCode ? code : typed,
      checked: done ? { correct: done.correct, reason: done.grade?.reason || null } : null,
    });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [choice, typed, code, done]);

  useEffect(() => { first.current?.focus(); }, []);
  useEffect(() => { if (done) next.current?.focus(); }, [done]);

  const ready = isCode ? code.trim() !== startCode(c).trim() && code.trim() !== '' : hasOptions ? choice != null : typed.trim() !== '';
  const check = async () => {
    if (!ready || done || marking) return;
    if (isCode) {
      setMarking(true);
      const g = await gradeCode(c, code);
      setMarking(false);
      const result = { correct: g.correct, answer: code };
      setDone({ ...result, grade: g });
      onAnswer(result);
      return;
    }
    const answer = hasOptions ? choice : typed;
    const result = { correct: isCorrect(c, answer), answer };
    setDone(result);
    onAnswer(result);
  };
  const tryAgain = () => { setDone(null); setShowModel(false); };
  const explainMine = () => askTutor(
    `I answered a check-in question${c.chapter ? ` in the chapter "${c.chapter}"` : ''}. The question: ${c.question}\n\nMy code:\n${code}\n\nIt was marked ${done?.correct ? 'right' : 'wrong'}${done?.grade?.reason ? ` (${done.grade.reason})` : ''}. Can you explain${done?.correct ? ' why it works' : ' what is wrong, with a hint first'}?`,
  );

  const expectedLines = String(correctText(c) ?? '').split('\n').length;

  return (
    <div className="ci-card" role="dialog" aria-modal="true" aria-labelledby="ci-q">
      <div className="ci-top">
        <span className="ci-kind">{KIND_LABEL[c.kind] || 'Quick check'}</span>
        <span className="ci-count">Question {number} of {total}{c.chapter && <> · {c.chapter}</>}</span>
      </div>
      <h2 id="ci-q" className="ci-question">{c.question}</h2>
      {!isCode && <QuestionCode c={c} />}

      {isCode ? (
        <IdleEditorInput
          filename={c.filename || 'answer.py'}
          value={code}
          onChange={setCode}
          readOnly={!!done || marking}
          rows={Math.max(2, modelProgram(c).split('\n').length)}
          inputRef={first}
          onKeyDown={(e) => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); check(); } }}
          label="Your code"
        />
      ) : hasOptions ? (
        <div className={`ci-options ${mono ? 'ci-options--mono' : ''}`} role="radiogroup" aria-labelledby="ci-q">
          {c.options.map((o, i) => {
            const state = !done ? (choice === i ? 'picked' : '')
              : i === c.answer ? 'right' : i === choice ? 'wrong' : 'dim';
            return (
              <button
                key={i}
                ref={i === 0 ? first : null}
                role="radio"
                aria-checked={choice === i}
                className={`ci-option ${state ? `ci-option--${state}` : ''}`}
                onClick={() => !done && setChoice(i)}
                disabled={!!done && state === 'dim'}
              >
                <span className="ci-letter">{String.fromCharCode(65 + i)}</span>
                {mono ? <pre className="ci-out ci-out--idle">{o}</pre> : <span>{o}</span>}
                {done && i === c.answer && <span className="ci-mark ci-mark--right"><Icon name="check" size={16} /></span>}
                {done && i === choice && i !== c.answer && <span className="ci-mark ci-mark--wrong"><Icon name="x" size={16} /></span>}
              </button>
            );
          })}
        </div>
      ) : (
        <textarea
          ref={first}
          className={`ci-typed ${done ? (done.correct ? 'ci-typed--right' : 'ci-typed--wrong') : ''}`}
          value={typed}
          onChange={(e) => setTyped(e.target.value)}
          onKeyDown={(e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); check(); } }}
          rows={Math.max(1, expectedLines)}
          readOnly={!!done}
          spellCheck={false}
          placeholder={expectedLines > 1 ? 'Type each line of output (Shift + Enter for a new line)' : 'Type your answer'}
          aria-label="Your answer"
        />
      )}

      {done && (
        <div className={`ci-result ${done.correct ? 'ci-result--right' : 'ci-result--wrong'}`} aria-live="polite">
          <strong>{done.correct ? 'Right.' : 'Not quite.'}</strong>
          {isCode && done.grade?.reason && <span> {done.grade.reason}</span>}
          {!done.correct && !hasOptions && !isCode && (
            <div className="ci-expected">The answer is: <pre>{correctText(c)}</pre></div>
          )}
          {isCode && done.grade?.runs?.length > 0 && (
            <div className={`ci-runs ${done.correct ? '' : 'ci-runs--two'}`}>
              <div><div className="ci-run-label">Your program</div><RunShell filename={c.filename || 'answer.py'} transcript={done.grade.runs.at(-1).mine.transcript} /></div>
              {!done.correct && <div><div className="ci-run-label">The right answer shows</div><RunShell filename={c.filename || 'answer.py'} transcript={done.grade.runs.at(-1).expected.transcript} /></div>}
            </div>
          )}
          {isCode && (done.correct || showModel) && (
            <div><div className="ci-run-label">{done.correct ? 'One way to write it, the class way' : 'One right answer'}</div><IdleWindow kind="editor" filename={c.filename || 'answer.py'} code={modelProgram(c)} className="ci-idle" /></div>
          )}
          {(done.correct || !isCode || showModel) && <p>{c.explain}</p>}
        </div>
      )}

      <div className="ci-actions">
        {!done ? (
          <>
            <button className="btn btn--primary" onClick={check} disabled={!ready || marking}>{marking ? 'Running your code…' : isCode ? 'Run and check' : 'Check my answer'}</button>
            <button className="btn" onClick={onSkip}>Skip this question</button>
          </>
        ) : (
          <>
            {isCode && !done.correct && <button className="btn" onClick={tryAgain}>Fix my code</button>}
            {isCode && !done.correct && !showModel && <button className="btn" onClick={() => setShowModel(true)}>Show an answer</button>}
            {isCode && TUTOR_ON && <button className="btn" onClick={explainMine}><Icon name="puzzle" size={14} /> Ask the tutor</button>}
            <button ref={next} className="btn btn--primary" onClick={onContinue}><Icon name="play" size={14} /> {onContinueLabel}</button>
          </>
        )}
        {onTurnOff && <button className="ci-off" onClick={onTurnOff} title="You can turn them back on below the video or on the This device page">Turn off questions</button>}
      </div>
    </div>
  );
}
