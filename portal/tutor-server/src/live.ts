// Live checks against the real API. Only for a machine with credentials
// (ANTHROPIC_API_KEY or an `ant auth login` profile); each makes at most 2 calls.
//   npm run count-tokens   size of the cached prefix (tools + rules + course), 1 call
//   npm run smoke          2 short questions in a row; the second must read the cache
import Anthropic from '@anthropic-ai/sdk';
import { loadConfig } from './config.js';
import { loadCourse } from './course.js';
import { runTurn, type TutorEvent } from './loop.js';
import { anthropicClient } from './model.js';
import { toolDefinitions } from './tools.js';

const cfg = loadConfig();
const course = loadCourse();
const cmd = process.argv[2];

if (cmd === 'count-tokens') {
  const client = new Anthropic();
  const r = await client.beta.messages.countTokens({
    model: cfg.model,
    system: course.system,
    tools: toolDefinitions(course),
    thinking: { type: 'adaptive' },
    messages: [{ role: 'user', content: 'x' }],
  });
  console.log(`cached prefix (tools + rules + course) plus a one-character question: ${r.input_tokens} tokens`);
} else if (cmd === 'smoke') {
  const client = anthropicClient();
  const say = async (messages: Anthropic.Beta.Messages.BetaMessageParam[], text: string) => {
    let reply = '';
    let done: Extract<TutorEvent, { type: 'done' }> | undefined;
    let commit: Anthropic.Beta.Messages.BetaMessageParam[] = [];
    await runTurn({ device: 'live-smoke-test', messages, turn: { kind: 'ask', text, context: { page: 'watch', video: { id: '1.7', time: 240 }, watched: ['1.1', '1.2', '1.3', '1.4', '1.5', '1.6'] } } },
      { course, cfg: { ...cfg, maxServerRounds: 1 }, client }, (e) => {
        if (e.type === 'text') reply += e.text;
        if (e.type === 'commit') commit = e.messages;
        if (e.type === 'done') done = e;
        if (e.type === 'error' || e.type === 'refusal') console.log('event:', e);
      });
    console.log(`\n--- ${text}\n${reply}\nstop=${done?.stop} usage=${JSON.stringify(done?.usage)}`);
    return { history: [...messages, ...commit], usage: done?.usage };
  };
  const first = await say([], 'In one sentence: why does input() give me text?');
  const second = await say(first.history, 'Thanks. One more short sentence: what does int() do?');
  const ok = (second.usage?.cache_read_input_tokens || 0) > 0;
  console.log(ok ? '\nPASS: the second request read the prompt cache.' : '\nFAIL: no cache reads on the second request.');
  process.exitCode = ok ? 0 : 1;
} else {
  console.log('usage: node dist/src/live.js count-tokens | smoke');
}
