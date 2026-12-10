// Where the student is, sent by the site with each question. It goes in the
// messages (after the cached prefix), never in `system`, so it can change freely.
import { clock, type Course } from './course.js';

export interface StudentContext {
  /** The student's local date and time, as the browser shows it. */
  now?: string;
  /** watch | folder | lab | other */
  page?: string;
  video?: { id: string; time?: number; chapter?: string };
  lab?: { key: string; task?: string };
  /** The file open on screen (its name). */
  openFile?: string;
  /** The connected lab folder's name, and the paths of the files in it (no contents). */
  folder?: string;
  files?: string[];
  /** Ids of the videos marked watched on this device. */
  watched?: string[];
  /** Check-in scores per video id. */
  checkins?: Record<string, { right: number; answered: number; total: number }>;
  /** Steps of "Start here" done, out of 5. */
  startSteps?: number;
}

const MAX_FILES = 300;
const clean = (s: unknown, max = 120) => String(s ?? '').replace(/[<>\n\r]/g, ' ').slice(0, max).trim();

/** The furthest point in the course the student has reached: the later of the furthest
 *  video watched and the video open now. Returns the plan index, or -1. */
export function position(course: Course, ctx: StudentContext): number {
  const ids = [...(ctx.watched || []), ...(ctx.video?.id ? [ctx.video.id] : [])];
  return ids.reduce((best, id) => Math.max(best, course.order(String(id))), -1);
}

export function renderContext(course: Course, ctx: StudentContext = {}): string {
  const out: string[] = ['<student_context>'];
  if (ctx.now) out.push(`Student's local time: ${clean(ctx.now, 60)}`);

  const v = ctx.video?.id ? course.video(String(ctx.video.id)) : undefined;
  if (ctx.page === 'watch' && v) {
    const t = Number(ctx.video?.time);
    const at = Number.isFinite(t) ? ` at ${clock(t)}` : '';
    const ch = ctx.video?.chapter ? `, chapter "${clean(ctx.video.chapter)}"` : '';
    out.push(`Page: watching video ${v.id} "${v.title}"${at}${ch}.`);
  } else if (ctx.page === 'lab' && ctx.lab?.key) {
    out.push(`Page: the lab page for ${clean(ctx.lab.key, 30)}${ctx.lab.task ? `, looking at "${clean(ctx.lab.task)}"` : ''}.`);
  } else if (ctx.page === 'folder') {
    out.push('Page: My lab folder (their files, live from their computer).');
  } else if (ctx.page) {
    out.push(`Page: ${clean(ctx.page, 40)}.`);
  }
  if (ctx.openFile) out.push(`File open on screen: ${clean(ctx.openFile, 200)}.`);
  if (Array.isArray(ctx.files)) {
    const list = ctx.files.slice(0, MAX_FILES).map((f) => clean(f, 200)).filter(Boolean);
    const more = ctx.files.length > MAX_FILES ? ` (and ${ctx.files.length - MAX_FILES} more)` : '';
    out.push(`Lab folder connected${ctx.folder ? ` ("${clean(ctx.folder, 80)}")` : ''}: the student agreed that you may read any file in it with read_student_file. Files${list.length ? '' : ': none yet'}${list.length ? ` (${ctx.files.length}): ${list.join(', ')}${more}` : ''}.`);
  } else {
    out.push('Lab folder: not connected on this page, so read_student_file can\'t read anything. If you need their code, ask them to paste it, or to open My lab folder.');
  }

  const pos = position(course, ctx);
  const finished = course.data.videos.filter((x) => x.available);
  if (pos < 0) {
    out.push('Position: no videos watched yet. Explain only in plain words, and point them to video 1.1 to start.');
  } else {
    const upTo = course.data.videos[pos];
    const taught = finished.filter((x) => course.order(x.id) <= pos).map((x) => x.id);
    const next = course.data.videos.slice(pos + 1).find((x) => x.kind !== 'lab');
    out.push(`Position: up to video ${upTo.id} "${upTo.title}". Taught so far (you may use these ideas): ${taught.join(', ')}.${next ? ` Not yet taught: everything from ${next.id} "${next.title}" on.` : ''}`);
  }
  const watched = (ctx.watched || []).map((id) => course.video(String(id))?.id).filter(Boolean);
  out.push(`Marked watched: ${watched.length ? watched.join(', ') : 'none'}.`);
  const scores = Object.entries(ctx.checkins || {})
    .map(([id, s]) => [course.video(id)?.id, s] as const)
    .filter(([id, s]) => id && s && Number(s.answered) > 0)
    .map(([id, s]) => `${id}: ${Number(s.right)} of ${Number(s.total)} right`);
  if (scores.length) out.push(`Check-in questions: ${scores.join('; ')}.`);
  if (ctx.startSteps != null) out.push(`"Start here" set-up steps done: ${Number(ctx.startSteps)} of 5.`);
  out.push('</student_context>');
  return out.join('\n');
}
