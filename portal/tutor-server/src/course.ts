// The course context built by build-context.mjs: the cached system prompt, and the
// data the server-side tools read from.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import type Anthropic from '@anthropic-ai/sdk';
import { TUTOR_RULES } from './rules.js';

type TextBlockParam = Anthropic.Beta.Messages.BetaTextBlockParam;

export interface Cue { s: number; e: number; text: string }
export interface Chapter { start: number; end: number; title: string }
export interface VideoData {
  id: string; unit: number; title: string; kind: string; slug: string;
  available: boolean; chapters: Chapter[]; cues: Cue[];
}
export interface LabData {
  key: string; sheet: string; text: string;
  tasks: { label: string; line: number; endLine: number }[];
}
export interface CourseData { videos: VideoData[]; labs: LabData[] }

export interface Course {
  bundle: string;
  data: CourseData;
  /** `system`: the rules, then the course bundle, with the cache breakpoint on the last block. */
  system: TextBlockParam[];
  video(id: string): VideoData | undefined;
  lab(key: string): LabData | undefined;
  /** Position of a video id in watch order (plan order), or -1. */
  order(id: string): number;
}

const HERE = path.dirname(fileURLToPath(import.meta.url));
// dist/src/course.js -> tutor-server/context ; src/course.ts (tests via dist too)
export const CONTEXT_DIR = process.env.TUTOR_CONTEXT_DIR || path.resolve(HERE, '..', '..', 'context');

export function loadCourse(dir = CONTEXT_DIR): Course {
  const bundleFile = path.join(dir, 'bundle.md');
  const dataFile = path.join(dir, 'data.json');
  if (!fs.existsSync(bundleFile) || !fs.existsSync(dataFile)) {
    throw new Error(`No course context in ${dir}. Run "npm run context" first.`);
  }
  const bundle = fs.readFileSync(bundleFile, 'utf8');
  const data = JSON.parse(fs.readFileSync(dataFile, 'utf8')) as CourseData;
  return makeCourse(bundle, data);
}

export function makeCourse(bundle: string, data: CourseData): Course {
  const byId = new Map(data.videos.map((v, i) => [v.id.toLowerCase(), { v, i }]));
  const labs = new Map(data.labs.map((l) => [l.key.toLowerCase(), l]));
  return {
    bundle,
    data,
    system: [
      { type: 'text', text: TUTOR_RULES },
      // One breakpoint at the end of the stable prefix: tools + rules + bundle are cached
      // together, for 1 hour (the longest TTL); warm.ts keeps it from lapsing during the day.
      { type: 'text', text: bundle, cache_control: { type: 'ephemeral', ttl: '1h' } },
    ],
    video: (id) => byId.get(normaliseVideoId(id))?.v,
    lab: (key) => labs.get(key.trim().toLowerCase().replace(/\s+/g, '').replace(/^s2lab/, 's2-lab')),
    order: (id) => byId.get(normaliseVideoId(id))?.i ?? -1,
  };
}

// "1.7", "video 1.7", "l1a", "L1a", "1-7" (a slug) all mean the same video.
export function normaliseVideoId(id: string) {
  let s = String(id).trim().toLowerCase().replace(/^video\s*/, '');
  if (/^\d+-[0-9a-z]+$/.test(s)) s = s.replace('-', '.');
  if (/^l\d+-0$/.test(s)) s = s.replace('-', '.');
  return s;
}

export const clock = (s: number) => {
  const t = Math.max(0, Math.floor(s));
  return `${Math.floor(t / 60)}:${String(t % 60).padStart(2, '0')}`;
};
