// The one place that talks to the Claude API. The loop only sees ModelClient, so the
// mock (mock.ts) can stand in for it in tests and in TUTOR_MOCK=1 mode.
import Anthropic from '@anthropic-ai/sdk';

export type StreamParams = Anthropic.Beta.Messages.MessageCreateParamsStreaming;
export type StreamEvent = Anthropic.Beta.Messages.BetaRawMessageStreamEvent;
export type Message = Anthropic.Beta.Messages.BetaMessage;

export interface ModelStream extends AsyncIterable<StreamEvent> {
  finalMessage(): Promise<Message>;
  abort(): void;
}
export interface ModelClient {
  stream(params: Omit<StreamParams, 'stream'>, options?: { signal?: AbortSignal }): ModelStream;
}

/** The real client. Zero-arg constructor: credentials come from ANTHROPIC_API_KEY or an
 *  `ant auth login` profile, never from this code. */
export function anthropicClient(): ModelClient {
  const client = new Anthropic();
  return {
    stream: (params, options) => client.beta.messages.stream(params, options),
  };
}

/** The real pre-warm call (warm.ts): one non-streamed request with max_tokens 0. */
export function anthropicWarmSender(params: Anthropic.Beta.Messages.MessageCreateParamsNonStreaming) {
  const client = new Anthropic();
  return async () => (await client.beta.messages.create(params)).usage;
}

/** API errors the student should see as "resting" (try later), not as a bug. */
export function isBusyError(err: unknown) {
  return err instanceof Anthropic.RateLimitError
    || err instanceof Anthropic.InternalServerError
    || err instanceof Anthropic.APIConnectionError
    || (err instanceof Anthropic.APIError && (err.status === 529 || err.status === 503));
}
export function isAuthError(err: unknown) {
  return err instanceof Anthropic.AuthenticationError || err instanceof Anthropic.PermissionDeniedError;
}
export function isApiError(err: unknown) {
  return err instanceof Anthropic.APIError;
}
