import { useEffect, useRef, useState } from 'react';
import Icon from './Icon';
import { correctText, isCorrect } from '../lib/checkins';
import './CheckinCard.css';

const KIND_LABEL = { mcq: 'Quick check', predict: 'Predict the output', type: 'Type the answer' };

/**
 * One check-in question, drawn over the video by the player.
 *   onAnswer({ correct, answer })  saves the result (called once, when the student checks)
 *   onSkip()                       closes without answering
 *   onContinue()                   closes after the explanation
 *   onTurnOff()                    turns check-ins off for every video
 */
export default function CheckinCard({ checkin: c, number, total, onAnswer, onSkip, onContinue, onTurnOff }) {
  const [choice, setChoice] = useState(null);
  const [typed, setTyped] = useState('');
  const [done, setDone] = useState(null); // { correct, answer } once checked
  const first = useRef(null);
  const next = useRef(null);
  const hasOptions = !!c.options?.length;
  const mono = c.kind === 'predict';

  useEffect(() => { first.current?.focus(); }, []);
  useEffect(() => { if (done) next.current?.focus(); }, [done]);

  const ready = hasOptions ? choice != null : typed.trim() !== '';
  const check = () => {
    if (!ready || done) return;
    const answer = hasOptions ? choice : typed;
    const result = { correct: isCorrect(c, answer), answer };
    setDone(result);
    onAnswer(result);
  };

  const expectedLines = String(correctText(c) ?? '').split('\n').length;

  return (
    <div className="ci-card" role="dialog" aria-modal="true" aria-labelledby="ci-q">
      <div className="ci-top">
        <span className="ci-kind">{KIND_LABEL[c.kind] || 'Quick check'}</span>
        <span className="ci-count">Question {number} of {total}{c.chapter && <> · {c.chapter}</>}</span>
      </div>
      <h2 id="ci-q" className="ci-question">{c.question}</h2>
      {c.code && <pre className="ci-code"><code>{c.code}</code></pre>}

      {hasOptions ? (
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
                {mono ? <pre className="ci-out">{o}</pre> : <span>{o}</span>}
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
          {!done.correct && !hasOptions && (
            <div className="ci-expected">The answer is: <pre>{correctText(c)}</pre></div>
          )}
          <p>{c.explain}</p>
        </div>
      )}

      <div className="ci-actions">
        {!done ? (
          <>
            <button className="btn btn--primary" onClick={check} disabled={!ready}>Check my answer</button>
            <button className="btn" onClick={onSkip}>Skip this question</button>
          </>
        ) : (
          <button ref={next} className="btn btn--primary" onClick={onContinue}><Icon name="play" size={14} /> Continue the video</button>
        )}
        <button className="ci-off" onClick={onTurnOff} title="You can turn them back on below the video or on the This device page">Turn off questions</button>
      </div>
    </div>
  );
}
