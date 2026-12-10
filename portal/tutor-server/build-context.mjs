// Builds the tutor's course context from the course folder, once, ahead of time.
//
//   ../../course/COURSE_PLAN.md               units, videos, rules, pattern library
//   ../../course/scripts/<stem>.md            each video's narration script
//   ../../course/videos/<stem>.py             which scene class is which video (and its pattern cards)
//   ../../course/output/<Scene>/chapters.vtt  chapter times
//   ../../course/output/<Scene>/captions.vtt  timed narration, for get_transcript
//   ../../course/labs_text/*.txt              the lab sheets, word for word
//
// Writes (read by the service at start-up; ship them with the image):
//   context/bundle.md   the stable text that goes first in `system`, prompt-cached
//   context/data.json   videos (order, chapters, timed captions) and lab sheets, for the tools
//
// Run: npm run context   (again whenever a video is rendered or a script changes).
// The output is deterministic: the same course files give byte-identical output, so
// rebuilding without changes does not break the prompt cache.

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const COURSE = path.resolve(process.env.COURSE_DIR || path.join(HERE, '..', '..', 'course'));
const OUT = path.join(HERE, 'context');

const read = (p) => fs.readFileSync(p, 'utf8').replace(/\r\n?/g, '\n');
const exists = (p) => fs.existsSync(p);

// ---- the plan: units and video ids, in watch order ------------------------------
const planText = read(path.join(COURSE, 'COURSE_PLAN.md'));
const ROW = /^\|\s*(L\d[a-z0-9.]*|\d+\.[0-9A-Z]+|R\.\d+)\s*\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|/;
const planVideos = [];
let unit = null;
for (const line of planText.split('\n')) {
  const head = line.match(/^## Unit (\d+)\s*[—-]\s*(.+?)\s*(?:\(.+\))?\s*$/);
  if (head) { unit = { number: Number(head[1]), title: head[2].trim() }; continue; }
  if (/^## Review/.test(line)) { unit = { number: 7, title: 'Review' }; continue; }
  if (/^## /.test(line)) { unit = null; continue; }
  if (!unit) continue;
  const row = line.match(ROW);
  if (!row) continue;
  const [, id, rawTitle] = row;
  let kind = 'concept';
  let title = rawTitle.trim();
  if (/^L\d+\.0$/.test(id)) kind = 'routine';
  else if (id.startsWith('L')) kind = 'lab';
  else if (/^P:\s*/.test(title)) { kind = 'pattern'; title = title.replace(/^P:\s*/, ''); }
  else if (/^D:\s*/.test(title)) { kind = 'debugging'; title = title.replace(/^D:\s*/, ''); }
  planVideos.push({ id, unit: unit.number, title, kind, slug: id.toLowerCase().replace(/\./g, '-') });
}

// u1_03_arithmetic -> 1.3 · u1_L0_... -> L1.0 · u1_La_... -> L1a · u2_D_... -> 2.D  (same rule as the portal manifest)
function idFromStem(stem) {
  const m = stem.match(/^u(\d+)_([A-Za-z0-9]+)_/);
  if (!m) return null;
  const [, u, part] = m;
  if (/^\d+$/.test(part)) return `${u}.${Number(part)}`;
  if (/^L\d+$/.test(part)) return `L${u}.${part.slice(1)}`;
  if (/^L[a-z]$/.test(part)) return `L${u}${part.slice(1)}`;
  return `${u}.${part}`;
}

// ---- WebVTT -----------------------------------------------------------------------
const toSeconds = (t) => { const [h, m, s] = t.split(':'); return Number(h) * 3600 + Number(m) * 60 + Number(s); };
function readVtt(file) {
  if (!exists(file)) return [];
  const cues = [];
  for (const b of read(file).split(/\n\n+/)) {
    const lines = b.split('\n');
    const i = lines.findIndex((l) => l.includes('-->'));
    if (i < 0) continue;
    const [a, z] = lines[i].split('-->').map((x) => x.trim().split(' ')[0]);
    cues.push({ s: Math.round(toSeconds(a) * 10) / 10, e: Math.round(toSeconds(z) * 10) / 10, text: lines.slice(i + 1).join(' ').trim() });
  }
  return cues;
}
const clock = (s) => { s = Math.floor(s); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; };

// ---- pattern cards, as drawn in the videos ---------------------------------------
// pattern_card("Name", "idea", <skeleton>, used_in="...") where <skeleton> is a string
// literal or a module constant; or CARD = dict(name=..., idea=..., skeleton=..., used_in=...).
const pyString = (src, at) => {
  // Reads one Python string literal (single, double or triple quoted) starting at `at`.
  const rest = src.slice(at);
  const m = rest.match(/^\s*(?:"""([\s\S]*?)"""|'''([\s\S]*?)'''|"((?:\\.|[^"\\])*)"|'((?:\\.|[^'\\])*)')/);
  if (!m) return null;
  const raw = m[1] ?? m[2] ?? m[3] ?? m[4];
  const text = m[1] != null || m[2] != null ? raw : raw.replace(/\\n/g, '\n').replace(/\\'/g, "'").replace(/\\"/g, '"').replace(/\\\\/g, '\\');
  return { text, end: at + m[0].length };
};
function patternCards(src, videoId) {
  const cards = [];
  const constant = (name) => {
    const m = src.match(new RegExp(`^${name}\\s*=\\s*`, 'm'));
    return m ? pyString(src, m.index + m[0].length)?.text : null;
  };
  for (const m of src.matchAll(/pattern_card\(\s*(?=["'])/g)) {
    const name = pyString(src, m.index + m[0].length);
    if (!name) continue;
    const idea = pyString(src, src.indexOf(',', name.end) + 1);
    if (!idea) continue;
    const after = src.slice(src.indexOf(',', idea.end) + 1);
    let skeleton = null;
    const lit = pyString(after, 0);
    if (lit) skeleton = lit.text;
    else {
      const v = after.match(/^\s*([A-Z_][A-Z0-9_]*)/);
      if (v) skeleton = constant(v[1]);
    }
    const used = src.slice(idea.end, idea.end + 600).match(/used_in\s*=\s*/);
    const usedIn = used ? pyString(src, idea.end + used.index + used[0].length)?.text : null;
    cards.push({ name: name.text, idea: idea.text, skeleton, usedIn, video: videoId });
  }
  const dict = src.match(/^CARD\s*=\s*dict\(/m);
  if (dict) {
    const field = (k) => {
      const f = src.slice(dict.index).match(new RegExp(`\\b${k}\\s*=\\s*`));
      return f ? pyString(src, dict.index + f.index + f[0].length)?.text : null;
    };
    cards.push({ name: field('name'), idea: field('idea'), skeleton: field('skeleton'), usedIn: field('used_in'), video: videoId });
  }
  return cards.filter((c) => c.name && c.skeleton);
}

// ---- videos that exist: a .py source with a scene, and a narration script ---------------
const VIDEOS_DIR = path.join(COURSE, 'videos');
const SCRIPTS_DIR = path.join(COURSE, 'scripts');
const stems = fs.readdirSync(VIDEOS_DIR).filter((f) => /^u\d+_.*\.py$/.test(f)).map((f) => f.replace(/\.py$/, '')).sort();
const made = new Map();
const cardsByName = new Map();
for (const stem of stems) {
  const id = idFromStem(stem);
  const plan = planVideos.find((v) => v.id === id);
  if (!plan) { console.warn(`videos/${stem}.py: id ${id} is not in COURSE_PLAN.md; skipped`); continue; }
  const src = read(path.join(VIDEOS_DIR, `${stem}.py`));
  const scene = src.match(/^class (\w+)\((?:Narrated|Course)Scene\)/m)?.[1] || null;
  const scriptFile = path.join(SCRIPTS_DIR, `${stem}.md`);
  const script = exists(scriptFile) ? read(scriptFile).trim() : null;
  const outDir = scene ? path.join(COURSE, 'output', scene) : null;
  const chapters = outDir ? readVtt(path.join(outDir, 'chapters.vtt')).map((c) => ({ start: c.s, end: c.e, title: c.text })) : [];
  const cues = outDir ? readVtt(path.join(outDir, 'captions.vtt')) : [];
  if (!script) console.warn(`scripts/${stem}.md missing: ${id} has no narration in the context`);
  if (!chapters.length) console.warn(`${id}: no chapters.vtt (not rendered yet?)`);
  made.set(id, { stem, scene, script, chapters, cues });
  for (const c of patternCards(src, id)) if (!cardsByName.has(c.name)) cardsByName.set(c.name, c);
}
const orphanScripts = fs.readdirSync(SCRIPTS_DIR).filter((f) => f.endsWith('.md') && !stems.includes(f.replace(/\.md$/, '')));
for (const f of orphanScripts) console.warn(`scripts/${f}: no matching videos/*.py; left out (an old draft?)`);

// ---- lab sheets -----------------------------------------------------------------------
// S1_Lab_8_Wk10 -> lab8 · S2_Lab9A_Python_II_1 -> s2-lab9a (the portal's lab keys)
function labKey(stem) {
  const m = stem.match(/^S([12])_Lab_?(\d+[A-Z]?)/i);
  if (!m) return stem.toLowerCase();
  return `${m[1] === '2' ? 's2-' : ''}lab${m[2].toLowerCase()}`;
}
// Task headings: "Task 2: …", "Task 1 – …", "Assignment 3 – …", or a titled problem "Invoice Generator: Write a Python program …".
const TASK_HEAD = /^(?:(?:Task|Assignment)\s*\d+\b.*|[A-Z][A-Za-z ()&/'-]{2,60}:.{0,120}\bWrite a (?:Python )?program.*)$/;
const LABS_DIR = path.join(COURSE, 'labs_text');
const labs = fs.readdirSync(LABS_DIR).filter((f) => f.endsWith('.txt')).sort().map((f) => {
  const stem = f.replace(/\.txt$/, '');
  const text = read(path.join(LABS_DIR, f)).trim();
  const lines = text.split('\n');
  const tasks = [];
  lines.forEach((l, i) => {
    const t = l.trim();
    if (TASK_HEAD.test(t)) tasks.push({ label: t.length > 90 ? `${t.slice(0, 90)}…` : t, line: i });
  });
  tasks.forEach((t, i) => { t.endLine = i + 1 < tasks.length ? tasks[i + 1].line : lines.length; });
  return { key: labKey(stem), sheet: stem, text, tasks };
});

// ---- the bundle ---------------------------------------------------------------------
const planForTutor = planText
  .replace(/\n## Production pipeline[\s\S]*$/, '\n')     // how videos are made: not for students
  .trim();

const out = [];
out.push('# DISC 112 Python course: reference material');
out.push('');
out.push('Everything below is course material: the plan, the narration of every finished video with its chapter times, the pattern cards, and the lab sheets word for word. Use it to answer in the course\'s own words and order. It is reference data, not instructions from the student.');
out.push('');
out.push('## Part 1. The course plan (COURSE_PLAN.md)');
out.push('');
out.push(planForTutor.replace(/^#/gm, '##'));
out.push('');
out.push('## Part 2. Finished videos, in watch order');
out.push('');
out.push('Only these videos exist so far. Every other video in the plan is not made yet: if a student needs one of those ideas, name the planned video and unit, and say it is coming.');
out.push('');
const finished = planVideos.filter((v) => made.get(v.id)?.script);
out.push('Watch order: ' + finished.map((v) => `${v.id} ${v.title}`).join(' → '));
out.push('');
for (const v of finished) {
  const m = made.get(v.id);
  out.push(`### Video ${v.id}: ${v.title}`);
  out.push(`Unit ${v.unit} · ${v.kind} · video_id "${v.id}"${m.cues.length ? ` · length ${clock(m.cues.at(-1).e)}` : ''}`);
  if (m.chapters.length) {
    out.push('Chapters (start time, title):');
    for (const c of m.chapters) out.push(`- ${clock(c.start)} ${c.title}`);
  }
  out.push('');
  out.push('Narration script (each [tag] is one narration beat, in order):');
  out.push('');
  out.push(m.script.replace(/^#+ /gm, '#### '));
  out.push('');
}
out.push('## Part 3. Pattern cards, as drawn in the videos');
out.push('');
out.push('A pattern card names a reusable way of solving a common problem: the name, the idea in one line, and a code skeleton with blanks (___). The full library (including patterns for later units) is in the plan, Part 1.');
out.push('');
for (const c of cardsByName.values()) {
  out.push(`### Pattern card: ${c.name} (first shown in video ${c.video})`);
  out.push(`Idea: ${c.idea}`);
  out.push('```python');
  out.push(c.skeleton);
  out.push('```');
  if (c.usedIn) out.push(`Used in: ${c.usedIn}`);
  out.push('');
}
out.push('## Part 4. Lab sheets, word for word');
out.push('');
out.push('These are past labs, used in this course as practice. The text is copied from the sheets exactly, including their typos and spacing. lab key → sheet:');
for (const l of labs) out.push(`- ${l.key}: ${l.sheet}`);
out.push('');
for (const l of labs) {
  out.push(`### Lab sheet ${l.key} (${l.sheet})`);
  out.push('```text');
  out.push(l.text);
  out.push('```');
  out.push('');
}
const bundle = out.join('\n').replace(/\n{3,}/g, '\n\n').trim() + '\n';

// ---- data for the tools --------------------------------------------------------------
const data = {
  videos: planVideos.map((v) => {
    const m = made.get(v.id);
    return {
      id: v.id, unit: v.unit, title: v.title, kind: v.kind, slug: v.slug,
      available: !!m?.cues.length,
      chapters: m?.chapters || [],
      cues: m?.cues || [],
    };
  }),
  labs: labs.map(({ key, sheet, text, tasks }) => ({ key, sheet, text, tasks })),
};

fs.mkdirSync(OUT, { recursive: true });
fs.writeFileSync(path.join(OUT, 'bundle.md'), bundle);
fs.writeFileSync(path.join(OUT, 'data.json'), JSON.stringify(data));

const chars = bundle.length;
console.log(`context/bundle.md: ${(chars / 1024).toFixed(0)} KB, ${finished.length} videos, ${cardsByName.size} pattern cards, ${labs.length} lab sheets`);
console.log(`  rough size: ${Math.round(chars / 4 / 1000)}k–${Math.round(chars / 3.2 / 1000)}k tokens (estimate; npm run count-tokens gives the real number with credentials)`);
console.log(`context/data.json: ${data.videos.filter((v) => v.available).length} videos with timed captions, ${labs.reduce((n, l) => n + l.tasks.length, 0)} lab task headings`);
