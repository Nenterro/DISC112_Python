// Keeps the course context in the prompt cache during the day.
//
// The cached prefix (tools + rules + course, ~70k tokens) has a 1-hour TTL, counted from the
// start of the last request that wrote or read it. Every real tutor request refreshes it. When
// no request has come for a while, during the active hours, this sends a pre-warm request a few
// minutes before the TTL would lapse: the pattern from the prompt-caching guide ("Pre-warming"),
// `max_tokens: 0`, not streamed, the same model, tools, system, thinking and effort as real
// traffic, the breakpoint on the last system block (no top-level automatic caching, which would
// key the cache to the placeholder message). It bills a cache read, no output.
//
// The scheduling is pure (decide/inHours) and tested with a fake clock; the real call is only
// made by the server when credentials exist, never in tests or mock mode.
import type Anthropic from '@anthropic-ai/sdk';
import type { Config } from './config.js';
import type { Course } from './course.js';
import { THINKING } from './loop.js';
import { toolDefinitions } from './tools.js';

export const CACHE_TTL_MS = 60 * 60_000;

/** "08-24" -> { start: 8, end: 24 }. "22-06" wraps past midnight. "0-24" or "always" = all day. */
export function parseHours(spec: string): { start: number; end: number } {
  if (/^(always|all|24h)$/i.test(spec.trim())) return { start: 0, end: 24 };
  const m = spec.trim().match(/^(\d{1,2})(?::00)?\s*-\s*(\d{1,2})(?::00)?$/);
  if (!m) throw new Error(`TUTOR_WARM_HOURS must look like 08-24, not "${spec}"`);
  const start = Number(m[1]), end = Number(m[2]);
  if (start > 23 || end > 24 || start === end) throw new Error(`TUTOR_WARM_HOURS out of range: "${spec}"`);
  return { start, end };
}

/** Is local time `t` inside the active hours? */
export function inHours(t: number, hours: { start: number; end: number }): boolean {
  const d = new Date(t);
  const h = d.getHours() + d.getMinutes() / 60;
  return hours.start < hours.end ? h >= hours.start && h < hours.end : h >= hours.start || h < hours.end;
}

/** Should a warm be sent now? lastRefresh: start time of the last request that touched the
 *  cache (a real request or a warm), or null if none yet. */
export function decide(now: number, lastRefresh: number | null, hours: { start: number; end: number }, leadMs: number): 'warm' | 'fresh' | 'off_hours' {
  if (!inHours(now, hours)) return 'off_hours';
  if (lastRefresh != null && now - lastRefresh < CACHE_TTL_MS - leadMs) return 'fresh';
  return 'warm';
}

/** The pre-warm request: identical prefix to real traffic (see loop.buildParams), max_tokens 0. */
export function warmParams(course: Course, cfg: Config): Anthropic.Beta.Messages.MessageCreateParamsNonStreaming {
  return {
    model: cfg.model,
    max_tokens: 0,
    thinking: THINKING,
    output_config: { effort: cfg.effort },
    betas: [cfg.fallbackBeta, cfg.bindingBeta],
    fallbacks: 'default',
    system: course.system,
    tools: toolDefinitions(course),
    messages: [{ role: 'user', content: 'warmup' }],
  };
}

export type WarmUsage = { cache_read_input_tokens: number | null; cache_creation_input_tokens: number | null; input_tokens: number };

export class Warmer {
  private last: number | null = null;
  private busy = false;
  private timer: ReturnType<typeof setInterval> | null = null;
  private hours: { start: number; end: number };
  constructor(
    private send: () => Promise<WarmUsage>,
    private opts: { hours: string; leadMin: number; now?: () => number; log?: (s: string) => void },
  ) { this.hours = parseHours(opts.hours); }

  private now() { return (this.opts.now || Date.now)(); }

  /** A real request touched the cache at time t (its start time). */
  touch(t = this.now()) { if (this.last == null || t > this.last) this.last = t; }
  get lastRefresh() { return this.last; }

  /** One check; the timer calls this every minute. Returns what it decided. */
  async tick(): Promise<'warm' | 'fresh' | 'off_hours' | 'busy' | 'failed'> {
    if (this.busy) return 'busy';
    const started = this.now();
    const d = decide(started, this.last, this.hours, this.opts.leadMin * 60_000);
    if (d !== 'warm') return d;
    this.busy = true;
    try {
      const u = await this.send();
      this.touch(started);
      this.opts.log?.(`tutor: cache warm ${new Date(started).toISOString()} cache_read=${u.cache_read_input_tokens ?? 0} cache_creation=${u.cache_creation_input_tokens ?? 0} input=${u.input_tokens}`);
      return 'warm';
    } catch (err) {
      this.opts.log?.(`tutor: cache warm failed (${(err as Error)?.message || err}); will try again in a minute`);
      return 'failed';
    } finally {
      this.busy = false;
    }
  }

  start(everyMs = 60_000) {
    this.stop();
    this.timer = setInterval(() => { void this.tick(); }, everyMs);
    this.timer.unref?.();
    void this.tick();
  }
  stop() { if (this.timer) clearInterval(this.timer); this.timer = null; }
}
