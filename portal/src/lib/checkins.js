// Check-in questions inside videos: timing and marking. Pure functions, so they
// can be tested without a browser (scripts/test-checkins.mjs).
//
// Data (course/checkins/<file_stem>.json, copied into the manifest):
//   [{ t, question, kind: 'mcq'|'predict'|'type', options, answer, explain, chapter, code? }]
//   mcq / predict with options: answer is the index (from 0) of the right option.
//   predict without options, and type: answer is the exact text, or a list of accepted texts.
//   code (optional): a program shown above the question, e.g. for "predict the output".

// The longest jump between two time readings that still counts as normal playback.
// Readings come every animation frame (or every ~250 ms from timeupdate); even at
// 3x speed that is well under a second. Anything bigger is a seek.
export const MAX_PLAY_STEP = 1.5;

export const checkinKey = (c) => String(c.id ?? c.t);

/**
 * Which check-in (index) did playback cross between two time readings?
 * Returns -1 when none did, or when the move was a seek rather than playback.
 *   prev, now: seconds  ·  checkins: sorted by t  ·  fired: Set of indexes already shown this viewing
 */
export function crossedCheckin(prev, now, checkins, fired) {
  if (!checkins?.length || prev == null || now == null) return -1;
  const step = now - prev;
  if (step <= 0 || step > MAX_PLAY_STEP) return -1;
  for (let i = 0; i < checkins.length; i++) {
    const t = checkins[i].t;
    if (t > prev && t <= now && !fired.has(i)) return i;
  }
  return -1;
}

const clean = (s) => String(s ?? '').replace(/\r\n?/g, '\n').trim();

// Typed answers must match exactly (spaces, capitals and punctuation count, as in
// the labs), apart from spaces or blank lines before and after the whole answer.
export function isCorrect(c, given) {
  if (given == null) return false;
  if (c.options?.length) return Number(given) === Number(c.answer);
  const accepted = Array.isArray(c.answer) ? c.answer : [c.answer];
  return accepted.some((a) => clean(a) === clean(given));
}

// The right answer as text, to show after a wrong one.
export function correctText(c) {
  if (c.options?.length) return c.options[c.answer];
  return Array.isArray(c.answer) ? c.answer[0] : c.answer;
}

// Score for one video from saved results: { right, answered, total }.
export function scoreFor(checkins = [], results = {}) {
  let right = 0, answered = 0;
  for (const c of checkins) {
    const r = results[checkinKey(c)];
    if (!r || r.correct == null) continue;
    answered++;
    if (r.correct) right++;
  }
  return { right, answered, total: checkins.length };
}
