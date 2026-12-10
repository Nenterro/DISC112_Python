// Builds the portal's course data from the course folder.
//
//   course/COURSE_PLAN.md        -> units, video ids, titles, what each teaches
//   course/videos/u*_*.py        -> which scene class belongs to which video id
//   course/output/<Scene>/       -> chapters.vtt, captions.vtt (written on every render)
//   course/videos/media/videos/  -> the rendered MP4s (best quality available)
//   course/checkins/<stem>.json  -> check-in questions shown during the video (optional)
//
// Writes:
//   src/generated/course.json    -> bundled into the site
//   public/captions/<slug>.vtt   -> served by Vercel with the site (same origin, no CORS)
//   media-staging/<slug>.mp4     -> exactly what gets uploaded to the video server
//
// Run: npm run manifest   (also runs automatically before `npm run dev`)

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const PORTAL = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const COURSE = path.resolve(PORTAL, '../course');
const PLAN = path.join(COURSE, 'COURSE_PLAN.md');
const VIDEOS_DIR = path.join(COURSE, 'videos');
const OUTPUT_DIR = path.join(COURSE, 'output');
const MEDIA_DIR = path.join(VIDEOS_DIR, 'media', 'videos');
// FINAL_DIR can point elsewhere (e.g. the server's video folder, which holds only released finals).
const FINAL_DIR = process.env.FINAL_DIR ? path.resolve(process.env.FINAL_DIR) : path.join(COURSE, 'final');
// MEDIA_STAGE=0: don't copy MP4s into media-staging (the server serves them straight from FINAL_DIR).
const STAGE = process.env.MEDIA_STAGE !== '0';
// RELEASED_FILE (e.g. on Vercel, which has no video files): a JSON list of released file stems.
// Those videos are listed as available and served from MEDIA_BASE as <stem>.mp4.
const RELEASED = process.env.RELEASED_FILE
  ? new Set(JSON.parse(fs.readFileSync(path.resolve(process.env.RELEASED_FILE), 'utf8')))
  : null;
const CHECKINS_DIR = path.join(COURSE, 'checkins');

const OUT_JSON = path.join(PORTAL, 'src', 'generated', 'course.json');
const CAPTIONS_OUT = path.join(PORTAL, 'public', 'captions');
const STAGING = path.join(PORTAL, 'media-staging');

// Best first. A video only rendered at 480p15 is marked as a draft on the site.
const QUALITIES = ['2160p60', '1440p60', '1080p60', '720p30', '480p15'];
const FINAL_QUALITIES = new Set(['final']); // only accepted finals count as released

const slugOf = (id) => id.toLowerCase().replace(/\./g, '-');

// ---- 1. Parse the plan --------------------------------------------------------
const plan = fs.readFileSync(PLAN, 'utf8').split(/\r?\n/);
const units = [];
let unit = null;
const ROW = /^\|\s*(L\d[a-z0-9.]*|\d+\.[0-9A-Z]+)\s*\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|/;

for (const line of plan) {
  const head = line.match(/^## Unit (\d+)\s*[—-]\s*(.+?)\s*(?:\((.+)\))?\s*$/);
  if (head) {
    unit = { number: Number(head[1]), title: head[2].trim(), book: head[3] || '', prepares: '', videos: [] };
    units.push(unit);
    continue;
  }
  if (/^## /.test(line)) { unit = null; continue; }
  if (!unit) continue;
  const prep = line.match(/^Prepares for:\s*(.+)$/);
  if (prep) { unit.prepares = prep[1].replace(/\*\*/g, ''); continue; }
  const row = line.match(ROW);
  if (!row) continue;
  const [, id, rawTitle, teaches, buildsOn] = row;
  let kind = 'concept';
  let title = rawTitle;
  if (/^L\d+\.0$/.test(id)) kind = 'routine';          // L1.0 'How to tackle a lab task' is a concept video
  else if (id.startsWith('L')) kind = 'lab';
  else if (/^Practice:\s*/.test(title)) { kind = 'practice'; title = title.replace(/^Practice:\s*/, ''); }
  else if (/^P:\s*/.test(title)) { kind = 'pattern'; title = title.replace(/^P:\s*/, ''); }
  else if (/^D:\s*/.test(title)) { kind = 'debugging'; title = title.replace(/^D:\s*/, ''); }
  unit.videos.push({ id, slug: slugOf(id), title, kind, teaches, buildsOn });
}

// ---- 2. Map video source files to ids ----------------------------------------
// u1_03_arithmetic.py -> 1.3 · u1_L0_... -> L1.0 · u1_La_... -> L1a · u2_D_... -> 2.D
function idFromFile(file) {
  const m = file.match(/^u(\d+)_([A-Za-z0-9]+)_/);
  if (!m) return null;
  const [, u, part] = m;
  if (/^\d+$/.test(part)) return `${u}.${Number(part)}`;
  if (/^L\d+$/.test(part)) return `L${u}.${part.slice(1)}`;
  if (/^L[a-z]$/.test(part)) return `L${u}${part.slice(1)}`;
  return `${u}.${part}`;
}

const sceneById = {};
for (const file of fs.readdirSync(VIDEOS_DIR)) {
  if (!file.endsWith('.py')) continue;
  const id = idFromFile(file);
  if (!id) continue;
  const src = fs.readFileSync(path.join(VIDEOS_DIR, file), 'utf8');
  const cls = src.match(/^class (\w+)\((?:Narrated|Course)Scene\)/m);
  if (cls) sceneById[id] = { scene: cls[1], stem: file.replace(/\.py$/, '') };
}

// ---- Check-in questions ------------------------------------------------------
// Format (see src/lib/checkins.js and src/lib/codecheck.js): [{ t, question, kind, options, answer, explain, chapter, code?, shell? }]
// Bad entries are reported and left out, so one typo can't break the site.
const KINDS = new Set(['mcq', 'predict', 'type', 'code']);
function readCheckins(stem, duration) {
  const file = path.join(CHECKINS_DIR, `${stem}.json`);
  if (!fs.existsSync(file)) return [];
  let list;
  try { list = JSON.parse(fs.readFileSync(file, 'utf8')); } catch (e) {
    console.warn(`checkins/${stem}.json: not valid JSON (${e.message}); skipped`);
    return [];
  }
  if (!Array.isArray(list)) { console.warn(`checkins/${stem}.json: must be a list; skipped`); return []; }
  const ok = list.filter((c, i) => {
    const bad = (why) => { console.warn(`checkins/${stem}.json #${i + 1}: ${why}; skipped`); return false; };
    if (typeof c?.t !== 'number' || c.t <= 0 || (duration && c.t >= duration)) return bad('t must be a time inside the video, in seconds');
    if (!c.question) return bad('no question');
    if (!KINDS.has(c.kind)) return bad(`kind must be mcq, predict, type or code`);
    if (c.kind === 'code' && (c.options || typeof c.answer !== 'string')) return bad('a code question has no options, and its answer is the model code');
    if (c.shell != null && !Array.isArray(c.shell)) return bad('shell must be a list of { type, text } lines');
    if (c.options != null && (!Array.isArray(c.options) || c.options.length < 2)) return bad('options must be a list of at least 2');
    if (c.kind === 'mcq' && !c.options) return bad('an mcq needs options');
    if (c.kind === 'type' && c.options) return bad('a typed question has no options');
    if (c.options && !(Number.isInteger(c.answer) && c.answer >= 0 && c.answer < c.options.length)) return bad('answer must be the index of the right option');
    if (c.kind !== 'code' && !c.options && !(typeof c.answer === 'string' || (Array.isArray(c.answer) && c.answer.length))) return bad('answer must be the expected text');
    if (!c.explain) return bad('no explanation');
    return true;
  });
  return ok.sort((a, b) => a.t - b.t);
}

// ---- 3. Read chapters, copy captions, stage media ------------------------------
const toSeconds = (t) => {
  const [h, m, s] = t.split(':');
  return Number(h) * 3600 + Number(m) * 60 + Number(s);
};
function readVtt(file) {
  if (!fs.existsSync(file)) return [];
  const cues = [];
  const blocks = fs.readFileSync(file, 'utf8').replace(/\r/g, '').split(/\n\n+/);
  for (const b of blocks) {
    const lines = b.split('\n');
    const i = lines.findIndex((l) => l.includes('-->'));
    if (i < 0) continue;
    const [a, z] = lines[i].split('-->').map((x) => x.trim().split(' ')[0]);
    cues.push({ start: toSeconds(a), end: toSeconds(z), text: lines.slice(i + 1).join('\n').trim() });
  }
  return cues;
}

function placeFile(src, dest) {
  // Hard link when possible (no extra disk space), copy otherwise. Skip if unchanged.
  if (fs.existsSync(dest)) {
    const a = fs.statSync(src), b = fs.statSync(dest);
    if (a.size === b.size && a.mtimeMs <= b.mtimeMs) return;
    fs.rmSync(dest);
  }
  try { fs.linkSync(src, dest); } catch { fs.copyFileSync(src, dest); }
}

fs.mkdirSync(path.dirname(OUT_JSON), { recursive: true });
fs.mkdirSync(CAPTIONS_OUT, { recursive: true });
fs.mkdirSync(STAGING, { recursive: true });

let ready = 0, drafts = 0, checkinCount = 0;
for (const u of units) {
  for (const v of u.videos) {
    const src = sceneById[v.id];
    v.available = false;
    if (!src) continue;
    const outDir = path.join(OUTPUT_DIR, src.scene);
    let mp4 = null, quality = null;
    // Accepted finals (course/final/<stem>.mp4, 1080p) win over anything in the render cache.
    const fin = path.join(FINAL_DIR, `${src.stem}.mp4`);
    if (RELEASED) { if (RELEASED.has(src.stem)) { mp4 = fin; quality = 'final'; } }
    else if (fs.existsSync(fin)) { mp4 = fin; quality = 'final'; }
    for (const q of (mp4 || RELEASED) ? [] : QUALITIES) {
      const f = path.join(MEDIA_DIR, src.stem, q, `${src.scene}.mp4`);
      if (fs.existsSync(f)) { mp4 = f; quality = q; break; }
    }
    if (!mp4) continue;

    v.chapters = readVtt(path.join(outDir, 'chapters.vtt')).map(({ start, end, text }) => ({ start, end, title: text }));
    const caps = path.join(outDir, 'captions.vtt');
    v.captions = fs.existsSync(caps);
    if (v.captions) fs.copyFileSync(caps, path.join(CAPTIONS_OUT, `${v.slug}.vtt`));
    const last = readVtt(caps).at(-1);
    v.duration = Math.max(v.chapters.at(-1)?.end || 0, last?.end || 0);

    v.checkins = readCheckins(src.stem, v.duration);
    if (v.checkins.length) checkinCount += v.checkins.length;

    if (STAGE && !RELEASED) placeFile(mp4, path.join(STAGING, `${v.slug}.mp4`));
    // The file name the site asks MEDIA_BASE for: staged copies use the slug, server finals keep their stem.
    v.file = (STAGE && !RELEASED) ? `${v.slug}.mp4` : path.basename(mp4);
    v.available = true;
    v.draft = !FINAL_QUALITIES.has(quality);
    v.quality = quality;
    ready++;
    if (v.draft) drafts++;
  }
}

// ---- 4. Practice problems (course/practice/u<N>.json, samples from build-practice.py) ----
// A unit's set is shown only when its status is "released"; drafts show with ?preview=1.
let practiceCount = 0;
for (const u of units) {
  const file = path.join(COURSE, 'practice', `u${u.number}.json`);
  if (!fs.existsSync(file)) continue;
  try {
    u.practice = JSON.parse(fs.readFileSync(file, 'utf8'));
    practiceCount += u.practice.tiers.reduce((n, t) => n + t.problems.length, 0);
  } catch (e) { console.warn(`practice/u${u.number}.json: ${e.message}; skipped`); }
}

const course = {
  title: 'DISC 112 · Python',
  subtitle: 'Programming for business, from your first print() to lists',
  book: 'Automate the Boring Stuff with Python, 2nd ed.',
  generatedAt: new Date().toISOString(),
  units,
};
fs.writeFileSync(OUT_JSON, JSON.stringify(course, null, 2));

const total = units.reduce((n, u) => n + u.videos.length, 0);
console.log(`course.json: ${units.length} units, ${total} videos planned, ${ready} rendered (${drafts} draft quality), ${checkinCount} check-in questions, ${practiceCount} practice problems`);
