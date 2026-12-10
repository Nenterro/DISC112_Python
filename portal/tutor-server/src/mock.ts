// TUTOR_MOCK=1: scripted, streamed replies with the same shapes as the real API, so the
// site and the tests run without credentials or cost. It also checks each request the
// way the API would for the things this service must get right (adaptive thinking, the
// fallback opt-in, no forced tool_choice, thinking blocks passed back unchanged), and
// imitates prompt caching: a second request with the same prefix reports cache reads.
import { createHash } from 'node:crypto';
import type Anthropic from '@anthropic-ai/sdk';
import type { Message, ModelClient, ModelStream, StreamEvent, StreamParams } from './model.js';

type Params = Omit<StreamParams, 'stream'>;
type Block = Anthropic.Beta.Messages.BetaContentBlock;
type MessageParam = Anthropic.Beta.Messages.BetaMessageParam;

export class MockRequestError extends Error {
  status = 400;
}

const est = (s: string) => Math.ceil(s.length / 3.6);
let ids = 0;
const nextId = (p: string) => `${p}_mock${String(++ids).padStart(6, '0')}`;

const blocks = (m: MessageParam | undefined) => (!m ? [] : typeof m.content === 'string' ? [{ type: 'text', text: m.content }] : m.content) as Array<Record<string, any>>;
const textOf = (m: MessageParam | undefined) => blocks(m).filter((b) => b.type === 'text').map((b) => b.text as string).join('\n');

function validate(p: Params) {
  const fail = (why: string) => { throw new MockRequestError(`mock 400: ${why}`); };
  if (p.thinking?.type !== 'adaptive') fail('thinking must be {type:"adaptive"} on this model');
  if (!p.output_config?.effort) fail('set output_config.effort explicitly');
  if (p.tool_choice && (p.tool_choice.type === 'any' || p.tool_choice.type === 'tool')) fail('tool_choice type "tool" and "any" are not supported for this model');
  if (p.fallbacks !== 'default' || !p.betas?.includes('server-side-fallback-2026-07-01')) fail('expected fallbacks:"default" with the server-side-fallback-2026-07-01 beta');
  const sys = p.system;
  if (!Array.isArray(sys) || !sys.at(-1)?.cache_control) fail('the last system block needs cache_control');
  for (const t of p.tools || []) if (!('strict' in t) || !t.strict) fail(`tool ${'name' in t ? t.name : '?'} should be strict`);
  if (p.messages[0]?.role !== 'user') fail('first message must be user');
  for (const m of p.messages) {
    for (const b of blocks(m)) {
      if (b.type === 'thinking' && !(typeof b.signature === 'string' && b.signature.startsWith('mock-signature-') && b.thinking === '')) {
        fail('a thinking block was modified (signature or text changed)');
      }
    }
  }
  // Every tool_use must be answered in the next user message.
  p.messages.forEach((m, i) => {
    if (m.role !== 'assistant') return;
    const uses = blocks(m).filter((b) => b.type === 'tool_use').map((b) => b.id);
    if (!uses.length) return;
    const next = p.messages[i + 1];
    const answered = new Set(blocks(next).filter((b) => b.type === 'tool_result').map((b) => b.tool_use_id));
    for (const id of uses) if (!answered.has(id)) fail(`tool_use ${id} has no tool_result in the next message`);
  });
}

type Plan = { text?: string; tool?: { name: string; input: Record<string, unknown> }; refuse?: boolean };

/** Decides the scripted reply from the conversation so far. */
export function plan(messages: MessageParam[]): Plan {
  const last = messages.at(-1);
  const lastBlocks = blocks(last);
  const results = lastBlocks.filter((b) => b.type === 'tool_result');
  const prevAssistant = [...messages].reverse().find((m) => m.role === 'assistant');
  const asked = (name: string) => blocks(prevAssistant).find((b) => b.type === 'tool_use' && b.name === name);
  const contextText = lastBlocks.filter((b) => b.type === 'text').map((b) => b.text as string).find((t) => t.startsWith('<student_context>')) || '';

  if (results.length && !lastBlocks.some((b) => b.type === 'text' && !String(b.text).startsWith('<student_context>'))) {
    const r = results[0];
    const body = typeof r.content === 'string' ? r.content : JSON.stringify(r.content);
    const transcript = asked('get_transcript');
    if (transcript) {
      const t = Number(transcript.input.from_s) + 20;
      const firstLine = body.split('\n').find((l: string) => l.startsWith('[')) || '';
      return {
        text: `Here's what the video says around there:\n\n> ${firstLine.replace(/^\[[^\]]*\]\s*/, '')}\n\nIn short: \`input()\` always gives back **text** (a string), even when you type digits. Which line in your program turns that text into a number?`,
        tool: { name: 'seek_video', input: { video_id: String(transcript.input.video_id), t: Math.max(0, Math.round(t - 20)) } },
      };
    }
    if (asked('get_lab_task')) return { text: `The sheet says:\n\n\`\`\`text\n${body.split('\n').slice(2, 8).join('\n')}\n\`\`\`\n\nLook closely at the spaces in the message. What does your program print for the same input?` };
    if (asked('read_student_file')) {
      if (/<shared_file/.test(body)) return { text: fileHint(body) };
      return { text: 'I couldn\'t open that file. Which file in your lab folder is it, or can you paste the lines you want help with?' };
    }
    if (asked('seek_video')) return { text: 'Watch that part, then come back and tell me what you think the fix is.' };
    if (asked('propose_file')) return { text: 'The preview is open. Nothing is saved until you click **Create**. Read it line by line first: can you say what each line does?' };
    return { text: 'Thanks. What would you like to look at next?' };
  }

  const question = String(lastBlocks.filter((b) => b.type === 'text').at(-1)?.text || '');
  const shared = lastBlocks.find((b) => b.type === 'text' && String(b.text).startsWith('<shared_file'));
  if (/refuse-test/i.test(question)) return { refuse: true };
  const offered = /Want me to show the code\?/.test(textOf(prevAssistant));
  if (offered && /^\s*(yes|yes please|show me|please do|ok|sure)\b/i.test(question)) {
    return {
      text: 'Here it is as a file you can look at. Nothing is saved unless you click Create.',
      tool: { name: 'propose_file', input: { path: 'items_total.py', content: "# Total items in an order\ntea = int(input('Cups of tea: '))\nsamosas = int(input('Samosas: '))\nbiscuits = int(input('Packs of biscuits: '))\ntotal_items = tea + samosas + biscuits\nprint('Total items: ' + str(total_items))\n" } },
    };
  }
  if (shared) return { text: fileHint(String(shared.text)) };
  const open = contextText.match(/File open on screen: (.+?)\.$/m)?.[1];
  if (open && /file|problem|bug|wrong|error|help/i.test(question)) {
    return { text: 'I can help with that. I need to see the file first.', tool: { name: 'read_student_file', input: { path: open } } };
  }
  const watching = contextText.match(/watching video (\S+) "[^"]*" at (\d+):(\d+)/);
  if (watching && /moment|this|here|mean|why|what/i.test(question)) {
    const t = Number(watching[2]) * 60 + Number(watching[3]);
    return { text: 'Let me check what the video says at that point.', tool: { name: 'get_transcript', input: { video_id: watching[1], from_s: Math.max(0, t - 20), to_s: t + 20 } } };
  }
  const lab = contextText.match(/lab page for (\S+?),? /);
  if (lab && /task|sheet|output|exact/i.test(question)) {
    return { text: 'Let me check the sheet.', tool: { name: 'get_lab_task', input: { lab: lab[1], task: '2' } } };
  }
  return {
    text: 'Good question. Think about what **type** of value you have. For example:\n\n```python\nprice = input(\'Price: \')\nprint(type(price))\n```\n\nWhat do you think this shows if you type `50`? Try it in the IDLE shell.\n\nWant me to show the code?',
  };
}

function fileHint(body: string) {
  const lines = body.split('\n').filter((l) => /^\s*\d+ \| /.test(l));
  const hit = lines.find((l) => /input\(/.test(l) && !/int\(|float\(/.test(l)) || lines.find((l) => /print\(.*,/.test(l)) || lines[0] || '';
  const n = hit.match(/^\s*(\d+)/)?.[1] || '1';
  return `Look at **line ${n}**:\n\n\`\`\`python\n${hit.replace(/^\s*\d+ \| /, '')}\n\`\`\`\n\nWhat type of value does this line store? What happens when you add two of those with \`+\`?\n\nWant me to show the code?`;
}

class MockStream implements ModelStream {
  private aborted = false;
  private done: Promise<Message>;
  private resolve!: (m: Message) => void;
  private reject!: (e: unknown) => void;
  constructor(private events: StreamEvent[], private message: Message, private delayMs: number, private signal?: AbortSignal) {
    this.done = new Promise((res, rej) => { this.resolve = res; this.reject = rej; });
    this.done.catch(() => {});
  }
  async *[Symbol.asyncIterator]() {
    try {
      for (const ev of this.events) {
        if (this.aborted || this.signal?.aborted) throw new Error('aborted');
        if (this.delayMs) await new Promise((r) => setTimeout(r, this.delayMs));
        yield ev;
      }
      this.resolve(this.message);
    } catch (e) { this.reject(e); throw e; }
  }
  finalMessage() { return this.done; }
  abort() { this.aborted = true; }
}

export function mockClient({ delayMs = 18 } = {}): ModelClient & { calls: Params[] } {
  const cachedPrefixes = new Set<string>();
  const calls: Params[] = [];
  return {
    calls,
    stream(params, options) {
      calls.push(params);
      validate(params);
      const p = plan(params.messages);
      const prefix = JSON.stringify([params.model, params.tools, params.system]);
      const key = createHash('sha256').update(prefix).digest('hex');
      const prefixTokens = est(prefix);
      const hit = cachedPrefixes.has(key);
      cachedPrefixes.add(key);

      const content: Block[] = [{ type: 'thinking', thinking: '', signature: `mock-signature-${nextId('sig')}` } as Block];
      if (p.text) content.push({ type: 'text', text: p.text, citations: null } as Block);
      if (p.tool) content.push({ type: 'tool_use', id: nextId('toolu'), name: p.tool.name, input: p.tool.input, caller: { type: 'direct' } } as unknown as Block);
      const stop = p.refuse ? 'refusal' : p.tool ? 'tool_use' : 'end_turn';
      const message = {
        id: nextId('msg'), type: 'message', role: 'assistant', model: params.model,
        content: p.refuse ? [] : content,
        stop_reason: stop, stop_sequence: null,
        stop_details: p.refuse ? { type: 'refusal', category: null, explanation: null } : null,
        container: null, context_management: null, diagnostics: null,
        usage: {
          input_tokens: est(JSON.stringify(params.messages)),
          output_tokens: est(p.text || '') + 20,
          cache_creation_input_tokens: hit ? 0 : prefixTokens,
          cache_read_input_tokens: hit ? prefixTokens : 0,
          cache_creation: null, fallback_credit: null, inference_geo: null, iterations: null, server_tool_use: null, service_tier: 'standard', speed: null,
        },
      } as unknown as Message;

      const events: StreamEvent[] = [];
      if (p.refuse) {
        events.push({ type: 'content_block_start', index: 0, content_block: { type: 'text', text: '', citations: null } } as unknown as StreamEvent);
        events.push({ type: 'content_block_delta', index: 0, delta: { type: 'text_delta', text: 'I was starting to answer, but ' } } as unknown as StreamEvent);
      } else if (p.text) {
        const chunks = p.text.match(/[\s\S]{1,14}/g) || [];
        for (const c of chunks) events.push({ type: 'content_block_delta', index: 1, delta: { type: 'text_delta', text: c } } as unknown as StreamEvent);
      }
      events.push({ type: 'message_stop' } as StreamEvent);
      return new MockStream(events, message, delayMs, options?.signal);
    },
  };
}
