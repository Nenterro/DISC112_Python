// Marking "write the code" questions (kind: 'code'). The student's program and the model
// answer are both run (lib/pyrun.js) with the same typed inputs; the answer is right when
// the shell shows exactly the same thing, the named variables end with the same values,
// and the class-style rules hold. So any correct way of writing it counts, but only
// output that matches character for character, as in the labs.
//
// Question fields (course/checkins/*.json):
//   given    lines already in the editor (part of the file, so line numbers match IDLE)
//   starter  text the student starts from below them (default: nothing)
//   answer   the model answer: the student's part, written the class way
//   inputs   [[...typed answers for one run], ...]  (default: one run, nothing typed)
//   check    variable names whose final values must match, e.g. ["total"]
//   hidden   code run first and not shown (rarely needed)
//   forbid   [{ pattern, message }]  regexes the code must not contain (class style)
//   require  [{ pattern, message }]  regexes it must contain
//   filename shown in the title bar (default answer.py)
import { runPython } from './pyrun';

export const startCode = (c) => [c.given, c.starter ?? ''].filter((x) => x != null && x !== '').join('\n') + (c.given && !c.starter ? '\n' : '');
export const modelProgram = (c) => (c.given ? `${c.given}\n${c.answer}` : c.answer);

const shellText = (t = []) => t.map((x) => `${x.type}:${x.text}`).join('\u0000');
const outputOnly = (t = []) => t.filter((x) => x.type !== 'note').map((x) => x.text).join('');

/** Text-only marking, for when Python can't start: the answer lines, ignoring spaces at line ends. */
function textMatch(c, code) {
  const norm = (s) => String(s).replace(/\r\n?/g, '\n').split('\n').map((l) => l.trimEnd()).filter((l) => l.trim()).join('\n');
  const accepted = [modelProgram(c), ...(c.alsoAccept || []).map((a) => (c.given ? `${c.given}\n${a}` : a))];
  return accepted.some((a) => norm(a) === norm(code));
}

/**
 * The class style for output (lab sheets: other styles get 1/3 of the marks): no commas
 * between the values in print() (end= is allowed) and no f-strings. Strings and comments
 * are blanked first, so a comma inside quotes is fine. Returns a message, or null.
 */
export function classStyleIssue(code) {
  const bare = String(code)
    .replace(/[rRbBuU]?('''[\s\S]*?'''|"""[\s\S]*?""")/g, '""')
    .replace(/#[^\n]*/g, '');
  const noStrings = bare.replace(/'(?:\\.|[^'\\\n])*'|"(?:\\.|[^"\\\n])*"/g, '""');
  if (/(^|[^\w])[fF][rR]?""/.test(noStrings)) return 'Build the line with + and str(), the way the videos do. The lab sheets give other styles only a third of the marks.';
  for (const m of noStrings.matchAll(/\bprint\s*\(/g)) {
    let depth = 1, i = m.index + m[0].length, arg = '';
    for (; i < noStrings.length && depth; i++) {
      const ch = noStrings[i];
      if (ch === '(') depth++;
      else if (ch === ')') depth--;
      if (depth === 1 && ch === ',') {
        if (!/^\s*end\s*=/.test(noStrings.slice(i + 1))) return 'Join the pieces with + (and str() for numbers) instead of commas inside print(). Commas there get only a third of the marks in the labs.';
      }
      arg += ch;
    }
  }
  return null;
}

/**
 * { correct, runs: [{ inputs, mine, expected }], reason, textOnly? }
 *   mine / expected: transcripts for the shell windows.
 */
export async function gradeCode(c, code) {
  const filename = c.filename || 'answer.py';
  const style = c.allowCommas ? null : classStyleIssue(code);
  if (style) return { correct: false, reason: style, runs: [] };
  for (const r of c.forbid || []) {
    if (new RegExp(r.pattern, 'm').test(code)) return { correct: false, reason: r.message, runs: [] };
  }
  for (const r of c.require || []) {
    if (!new RegExp(r.pattern, 'm').test(code)) return { correct: false, reason: r.message, runs: [] };
  }
  const sets = c.inputs?.length ? c.inputs : [[]];
  const runs = [];
  for (const inputs of sets) {
    const [mine, expected] = await Promise.all([
      runPython({ filename, code, hidden: c.hidden, inputs, vars: c.check || [] }),
      runPython({ filename, code: modelProgram(c), hidden: c.hidden, inputs, vars: c.check || [] }),
    ]);
    if (mine.failed || expected.failed) {
      const ok = textMatch(c, code);
      return { correct: ok, textOnly: true, runs: [], reason: ok ? null : "Python couldn't start in this browser, so your code was compared with the model answer as text." };
    }
    runs.push({ inputs, mine, expected });
    if (mine.timedOut) return { correct: false, runs, reason: 'Your program was still running after 6 seconds.' };
    if (mine.error) return { correct: false, runs, reason: `Your program stopped with ${mine.error.kind}${mine.error.line ? ` on line ${mine.error.line}` : ''}.` };
    if (shellText(mine.transcript) !== shellText(expected.transcript)) {
      const a = outputOnly(mine.transcript), b = outputOnly(expected.transcript);
      return { correct: false, runs, reason: a === b ? 'The output is right, but it came out differently (check your prompts and inputs).' : 'The shell shows something different from the right answer. Compare the two windows below, character by character.' };
    }
    for (const n of c.check || []) {
      if (mine.vars?.[n] !== expected.vars?.[n]) {
        return { correct: false, runs, reason: mine.vars?.[n] == null ? `There is no variable called ${n} at the end.` : `${n} ends up as ${mine.vars[n]}, but it should be ${expected.vars[n]}.` };
      }
    }
  }
  return { correct: true, runs };
}
