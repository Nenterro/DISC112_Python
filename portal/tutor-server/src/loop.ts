// One request from the browser = one turn of the tutor:
//   1. build the new user message (the question with where the student is, or the
//      results of the browser's tools);
//   2. stream the model's reply, sending text to the browser as it comes;
//   3. if the model calls a server-side tool, run it and go round again;
//      if it calls a browser-side tool, stop and hand the call to the browser;
//   4. send the browser every new message to append to its copy of the conversation
//      ("commit"), exactly as the API returned it, thinking blocks included.
// The service keeps no conversation state: the browser sends the full history each time.
import type Anthropic from '@anthropic-ai/sdk';
import { createHash } from 'node:crypto';
import type { Config } from './config.js';
import type { Course } from './course.js';
import { isApiError, type Message, type ModelClient, type StreamParams } from './model.js';
import { renderContext, type StudentContext } from './student.js';
import {
  BROWSER_TOOLS, SERVER_TOOLS, checkInput, formatBrowserResult, runServerTool, sharedFileBlock, toolDefinitions,
  type BrowserToolResult,
} from './tools.js';

type MessageParam = Anthropic.Beta.Messages.BetaMessageParam;
type ContentBlockParam = Anthropic.Beta.Messages.BetaContentBlockParam;
type ContentBlock = Anthropic.Beta.Messages.BetaContentBlock;
type ToolResultBlockParam = Anthropic.Beta.Messages.BetaToolResultBlockParam;

export type Turn =
  | { kind: 'ask'; text: string; context?: StudentContext; file?: { path: string; text: string } }
  | { kind: 'tool_results'; results: BrowserToolResult[] };

export interface TurnRequest { device: string; messages: MessageParam[]; turn: Turn }

export interface Usage {
  input_tokens: number; output_tokens: number;
  cache_read_input_tokens: number; cache_creation_input_tokens: number;
  requests: number; fallback: boolean;
}
export type TutorEvent =
  | { type: 'text'; text: string }
  | { type: 'status'; text: string }
  | { type: 'commit'; messages: MessageParam[] }
  | { type: 'browser_tools'; calls: { id: string; name: string; input: unknown }[] }
  | { type: 'refusal' }
  | { type: 'error'; code: string; message: string }
  | { type: 'done'; stop: string; usage: Usage };

export class InputError extends Error {
  constructor(public code: string, message: string) { super(message); }
}

// ---- request checks -------------------------------------------------------------------
export function checkRequest(body: unknown, cfg: Config): TurnRequest {
  const b = body as Partial<TurnRequest> | null;
  if (!b || typeof b !== 'object') throw new InputError('bad_request', 'The request must be a JSON object.');
  if (typeof b.device !== 'string' || !/^[A-Za-z0-9_-]{8,64}$/.test(b.device)) throw new InputError('bad_request', 'Missing or bad device id.');
  if (!Array.isArray(b.messages)) throw new InputError('bad_request', 'messages must be a list.');
  if (b.messages.length > cfg.maxMessages) throw new InputError('too_long', 'This conversation is long. Start a new one to keep going.');
  b.messages.forEach((m, i) => {
    if (!m || (m.role !== 'user' && m.role !== 'assistant') || !(typeof m.content === 'string' || Array.isArray(m.content))) {
      throw new InputError('bad_request', `Message ${i} is not a user or assistant message.`);
    }
  });
  if (b.messages.length && b.messages[0].role !== 'user') throw new InputError('bad_request', 'The conversation must start with the student.');
  const t = b.turn as Turn | undefined;
  if (!t || (t.kind !== 'ask' && t.kind !== 'tool_results')) throw new InputError('bad_request', 'turn.kind must be ask or tool_results.');
  if (t.kind === 'ask') {
    if (typeof t.text !== 'string' || !t.text.trim()) throw new InputError('bad_request', 'Type a question first.');
    if (t.text.length > cfg.maxQuestionChars) throw new InputError('too_big', `Questions can be up to ${cfg.maxQuestionChars} characters.`);
    if (t.file && (typeof t.file.path !== 'string' || typeof t.file.text !== 'string')) throw new InputError('bad_request', 'file needs path and text.');
    if (t.file && t.file.text.length > cfg.maxFileChars * 2) throw new InputError('too_big', 'That file is too big to share with the tutor.');
  } else {
    if (!Array.isArray(t.results)) throw new InputError('bad_request', 'turn.results must be a list.');
    const last = b.messages.at(-1);
    if (!last || last.role !== 'assistant') throw new InputError('bad_request', 'There is no tool call to answer.');
  }
  return b as TurnRequest;
}

// ---- building messages ------------------------------------------------------------------
const blocksOf = (m: MessageParam | undefined): ContentBlockParam[] =>
  !m ? [] : typeof m.content === 'string' ? [{ type: 'text', text: m.content }] : (m.content as ContentBlockParam[]);

const toolUsesOf = (m: MessageParam | undefined) =>
  blocksOf(m).filter((b): b is Anthropic.Beta.Messages.BetaToolUseBlockParam => b.type === 'tool_use');

/** The new user message for this request. Tool calls the conversation left unanswered are
 *  answered first (the API requires it), so a student can always move on. */
export function buildUserMessage(req: TurnRequest, course: Course, cfg: Config): MessageParam {
  const last = req.messages.at(-1);
  const pending = last?.role === 'assistant' ? toolUsesOf(last) : [];

  if (req.turn.kind === 'tool_results') {
    const byId = new Map(req.turn.results.map((r) => [r.tool_use_id, r]));
    const results: ToolResultBlockParam[] = pending.map((use) => {
      if (SERVER_TOOLS.has(use.name)) return runServerTool(course, use);
      const r = byId.get(use.id);
      const block = formatBrowserResult(use.name, (use.input || {}) as Record<string, unknown>, r, cfg.maxFileChars);
      return { ...block, tool_use_id: use.id };
    });
    if (!results.length) throw new InputError('bad_request', 'The last message has no tool call to answer.');
    return { role: 'user', content: results };
  }

  const content: ContentBlockParam[] = pending.map((use) => ({
    type: 'tool_result', tool_use_id: use.id, is_error: true,
    content: 'Not done: the student asked something new instead.',
  }));
  content.push({ type: 'text', text: renderContext(course, req.turn.context) });
  if (req.turn.file) content.push({ type: 'text', text: sharedFileBlock(req.turn.file.path, req.turn.file.text, cfg.maxFileChars) });
  content.push({ type: 'text', text: req.turn.text.trim() });
  return { role: 'user', content };
}

/** Thinking blocks are tied to the rules, tools and course text they were written under.
 *  Browsers keep conversations across deployments, so after a course update an old
 *  conversation would be refused (400). With drop_block the API leaves out the old
 *  thinking and answers. warm.ts sends the same setting, so both share one cache entry. */
export const THINKING = { type: 'adaptive', block_binding: { prefix_mismatch_behavior: 'drop_block' } } as const;

/** The request to the API. Everything before the conversation (tools, rules, course) is
 *  the same on every request; the breakpoint on the last system block caches it, and the
 *  top-level cache_control caches the growing conversation as well. */
export function buildParams(course: Course, cfg: Config, messages: MessageParam[], device: string): Omit<StreamParams, 'stream'> {
  return {
    model: cfg.model,
    max_tokens: cfg.maxTokens,
    thinking: THINKING,
    output_config: { effort: cfg.effort },
    betas: [cfg.fallbackBeta, cfg.bindingBeta],
    fallbacks: 'default',
    system: course.system,
    tools: toolDefinitions(course),
    cache_control: { type: 'ephemeral' },
    metadata: { user_id: createHash('sha256').update(device).digest('hex').slice(0, 32) },
    messages,
  };
}

/** What may be sent back next time. After a mid-reply fallback, thinking and tool_use
 *  blocks before the last `fallback` block are dropped; the fallback block stays in place
 *  (the API's echo rules for server-side fallback). Everything else goes back unchanged. */
export function echoable(content: ContentBlock[]): ContentBlock[] {
  let cut = -1;
  content.forEach((b, i) => { if (b.type === 'fallback') cut = i; });
  if (cut < 0) return content;
  return content.filter((b, i) => i >= cut || !(b.type === 'thinking' || b.type === 'redacted_thinking' || b.type === 'tool_use' || b.type === 'server_tool_use'));
}

const emptyUsage = (): Usage => ({ input_tokens: 0, output_tokens: 0, cache_read_input_tokens: 0, cache_creation_input_tokens: 0, requests: 0, fallback: false });

function addUsage(total: Usage, m: Message) {
  const u = m.usage;
  total.input_tokens += u.input_tokens || 0;
  total.output_tokens += u.output_tokens || 0;
  total.cache_read_input_tokens += u.cache_read_input_tokens || 0;
  total.cache_creation_input_tokens += u.cache_creation_input_tokens || 0;
  total.requests += 1;
  if ((u.iterations || []).some((it) => it.type === 'fallback_message')) total.fallback = true;
}

// ---- the turn -----------------------------------------------------------------------------
export async function runTurn(
  req: TurnRequest, deps: { course: Course; cfg: Config; client: ModelClient; onCacheTouch?: (startedAt: number) => void },
  emit: (e: TutorEvent) => void, signal?: AbortSignal,
): Promise<void> {
  const { course, cfg, client } = deps;
  const usage = emptyUsage();
  const fresh: MessageParam[] = [buildUserMessage(req, course, cfg)];
  const convo = [...req.messages, ...fresh];
  let retries = 0;
  let schemaRetries = 0;

  for (let round = 0; round < cfg.maxServerRounds; round++) {
    let message: Message;
    const roundStart = Date.now();
    try {
      const stream = client.stream(buildParams(course, cfg, convo, req.device), { signal });
      for await (const ev of stream) {
        if (ev.type === 'content_block_delta' && ev.delta.type === 'text_delta') emit({ type: 'text', text: ev.delta.text });
      }
      message = await stream.finalMessage();
      retries = 0;
      deps.onCacheTouch?.(roundStart); // this request refreshed the cached prefix
    } catch (err) {
      // A dropped connection or unparseable tool input: re-issue the round once.
      // API errors (rate limits, auth, bad request) are the caller's to report.
      if (isApiError(err) || signal?.aborted || retries++ >= 1) throw err;
      emit({ type: 'status', text: 'Reconnecting…' });
      round--;
      continue;
    }
    addUsage(usage, message);

    // Always check why it stopped before reading the content.
    if (message.stop_reason === 'refusal') {
      // The whole fallback chain declined. Drop the partial reply: nothing is committed.
      emit({ type: 'refusal' });
      emit({ type: 'done', stop: 'refusal', usage });
      return;
    }
    if ((message.stop_reason as string) === 'schema_enforcement_failed') { // newer than this SDK's types
      // A tool call that never matched its schema: discard the reply and ask once more.
      if (schemaRetries++ < 1) {
        emit({ type: 'status', text: 'Trying that again…' });
        round--;
        continue;
      }
      emit({ type: 'error', code: 'failed', message: 'Something went wrong with the tutor. Try again in a moment.' });
      emit({ type: 'done', stop: 'schema_enforcement_failed', usage });
      return;
    }
    const content = echoable(message.content);
    const uses = content.filter((b): b is Anthropic.Beta.Messages.BetaToolUseBlock => b.type === 'tool_use');
    if (message.stop_reason === 'max_tokens' && uses.length) {
      // A tool input cut off mid-way can still look valid: never run it.
      emit({ type: 'error', code: 'cut_off', message: 'The reply got too long. Try asking about one smaller part.' });
      emit({ type: 'done', stop: 'max_tokens', usage });
      return;
    }
    const assistant: MessageParam = { role: 'assistant', content: content as ContentBlockParam[] };
    convo.push(assistant);
    fresh.push(assistant);

    if (message.stop_reason === 'pause_turn') continue;

    if (uses.length) {
      const forBrowser = uses.filter((u) => BROWSER_TOOLS.has(u.name) && !checkInput(u.name, u.input));
      if (forBrowser.length) {
        // Server tools in the same message are run when the browser sends its results.
        emit({ type: 'commit', messages: fresh });
        emit({ type: 'browser_tools', calls: forBrowser.map((u) => ({ id: u.id, name: u.name, input: u.input })) });
        emit({ type: 'done', stop: 'browser_tools', usage });
        return;
      }
      const results: ToolResultBlockParam[] = uses.map((u) => (SERVER_TOOLS.has(u.name)
        ? runServerTool(course, u)
        : { type: 'tool_result', tool_use_id: u.id, is_error: true, content: JSON.stringify({ INVALID_INPUT: checkInput(u.name, u.input) ?? 'unknown tool', received: u.input }) }));
      const names = new Set(uses.map((u) => u.name));
      emit({ type: 'status', text: names.has('get_transcript') ? 'Checking the video…' : names.has('get_lab_task') ? 'Checking the lab sheet…' : 'Working…' });
      const toolMsg: MessageParam = { role: 'user', content: results };
      convo.push(toolMsg);
      fresh.push(toolMsg);
      continue;
    }

    // end_turn, stop_sequence, or max_tokens on a plain text answer (kept, and flagged).
    emit({ type: 'commit', messages: fresh });
    emit({ type: 'done', stop: message.stop_reason || 'end_turn', usage });
    return;
  }
  // Too many tool rounds in one go: keep what happened so far.
  emit({ type: 'commit', messages: fresh });
  emit({ type: 'done', stop: 'rounds', usage });
}
