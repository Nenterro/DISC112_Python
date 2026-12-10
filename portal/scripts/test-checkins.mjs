// Checks the check-in timing and marking rules in src/lib/checkins.js.
// Run: npm test
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { crossedCheckin, isCorrect, scoreFor, checkinKey, correctText } from '../src/lib/checkins.js';

const qs = JSON.parse(fs.readFileSync(new URL('../../course/checkins/u1_01_first_program.json', import.meta.url), 'utf8'));
let n = 0;
const test = (name, fn) => { fn(); n++; console.log(`ok  ${name}`); };

// Simulates a viewing (mirrors advance() in VideoPlayer.jsx): a list of time readings, each either normal playback or a
// seek. Returns the check-ins that fired, in order, the way the player does it.
function view(readings, checkins = qs) {
  const fired = new Set(), out = [];
  let last = null;
  for (const r of readings) {
    if (r.seek != null) { last = r.seek; continue; } // the player moves lastT on every seek
    const i = crossedCheckin(last, r, checkins, fired);
    last = r;
    if (i >= 0) { fired.add(i); out.push(i); last = checkins[i].t; }
  }
  return out;
}
// Normal playback from a to b, one reading every `step` seconds (one frame at 1x ≈ 0.017).
const play = (a, b, step = 0.25) => { const r = []; for (let t = a; t <= b + 1e-9; t += step) r.push(+t.toFixed(3)); return r; };

test('playing through fires each check-in once, in order', () => {
  assert.deepEqual(view(play(0, 568, 0.25)), [0, 1, 2]);
});
test('works at 3x speed with timeupdate-sized steps', () => {
  assert.deepEqual(view(play(0, 568, 0.75)), [0, 1, 2]);
});
test('works with frame-sized steps', () => {
  assert.deepEqual(view(play(270, 280, 1 / 60)), [0]);
});
test('seeking past a check-in does not fire it', () => {
  assert.deepEqual(view([...play(260, 270), { seek: 300 }, ...play(300, 310)]), []);
});
test('a seek with a small jump (arrow key, 5 s) over a check-in does not fire it', () => {
  assert.deepEqual(view([...play(270, 272), { seek: 277 }, ...play(277, 280)]), []);
});
test('without a seek event, a jump bigger than one playback step is still not playback', () => {
  assert.deepEqual(view([270, 272, 277, 278]), []);
});
test('seeking back and playing through again does not fire it twice in one viewing', () => {
  assert.deepEqual(view([...play(270, 280), { seek: 260 }, ...play(260, 280)]), [0]);
});
test('starting (resuming) after a check-in never fires it', () => {
  assert.deepEqual(view([{ seek: 400 }, ...play(400, 568)]), [2]);
});
test('starting exactly at a check-in time does not fire it', () => {
  assert.deepEqual(view([{ seek: 274.9 }, ...play(274.9, 276)]), []);
});
test('landing exactly on the time during playback fires it', () => {
  assert.deepEqual(view([274.5, 274.9]), [0]);
});
test('paused / going backwards never fires', () => {
  assert.equal(crossedCheckin(280, 270, qs, new Set()), -1);
  assert.equal(crossedCheckin(274, 274, qs, new Set()), -1);
});
test('two check-ins crossed in one step fire one at a time', () => {
  const close = [{ t: 10 }, { t: 10.2 }];
  assert.deepEqual(view([9.9, 10.3, 10.4], close), [0, 1]);
});

test('sample file: times are inside the right chapters', () => {
  // chapters.vtt of FirstProgram: end of each chapter the question is about
  const ends = { 'The editor: write, save, run': [152.367, 275.4], 'Exactly as written': [275.4, 355.033], "Switching code off with '''": [407.933, 483.233] };
  for (const q of qs) {
    const [a, b] = ends[q.chapter];
    assert.ok(q.t > a && q.t < b, `${q.chapter}: ${q.t}`);
    assert.ok(b - q.t < 1, 'asked at the end of the chapter');
  }
});
test('marking: options by index, typed answers exact', () => {
  assert.equal(isCorrect(qs[0], 1), true);
  assert.equal(isCorrect(qs[0], 0), false);
  assert.equal(isCorrect(qs[1], 1), true);
  assert.equal(isCorrect(qs[2], 'Your order is ready'), true);
  assert.equal(isCorrect(qs[2], '  Your order is ready\n'), true);
  assert.equal(isCorrect(qs[2], "'Your order is ready'"), false);
  assert.equal(isCorrect(qs[2], 'your order is ready'), false);
  assert.equal(isCorrect(qs[2], 'Your  order is ready'), false);
  assert.equal(correctText(qs[1]), 'Thank you for visiting\nWelcome to the shop');
});
test('score counts answered questions; skipped ones are not answered', () => {
  const r = { [checkinKey(qs[0])]: { correct: true }, [checkinKey(qs[1])]: { correct: false }, [checkinKey(qs[2])]: { correct: null } };
  assert.deepEqual(scoreFor(qs, r), { right: 1, answered: 2, total: 3 });
});
console.log(`\n${n} checks passed`);
