// Every setting of the tutor service, in one place. All of them come from the
// environment (see .env.example); the defaults suit local development.

const num = (v: string | undefined, fallback: number) => {
  const n = Number(v);
  return v != null && v !== '' && Number.isFinite(n) ? n : fallback;
};
const bool = (v: string | undefined, fallback = false) =>
  v == null || v === '' ? fallback : /^(1|true|yes|on)$/i.test(v);
const list = (v: string | undefined) => (v || '').split(',').map((s) => s.trim()).filter(Boolean);

export type Effort = 'low' | 'medium' | 'high' | 'xhigh' | 'max';
const EFFORTS: Effort[] = ['low', 'medium', 'high', 'xhigh', 'max'];

export function loadConfig(env: NodeJS.ProcessEnv = process.env) {
  const effort = (env.TUTOR_EFFORT || 'medium') as Effort;
  if (!EFFORTS.includes(effort)) throw new Error(`TUTOR_EFFORT must be one of ${EFFORTS.join(', ')}`);
  return {
    port: num(env.PORT, 8787),
    host: env.HOST || '0.0.0.0',
    /** Off switch: when false the service answers every request with "resting". */
    enabled: bool(env.TUTOR_ENABLED, true),
    /** Scripted replies, no API calls, no credentials needed. */
    mock: bool(env.TUTOR_MOCK),

    // ---- model (instructor decisions; change here only) ----
    model: env.TUTOR_MODEL || 'claude-sonnet-5-6',
    /** The only thinking control on this model. Kept fixed per deployment: changing it
     *  between requests would invalidate the prompt cache. */
    effort,
    maxTokens: num(env.TUTOR_MAX_TOKENS, 16000),
    /** Server-side refusal fallback (beta). */
    fallbackBeta: 'server-side-fallback-2026-07-01',
    /** Lets a request say what happens to thinking written under an older prompt (beta). */
    bindingBeta: 'thinking-binding-controls-2026-08-01',
    /** Tool rounds the service runs by itself in one request before it stops. */
    maxServerRounds: num(env.TUTOR_MAX_SERVER_ROUNDS, 6),

    // ---- size guards (technical only: there is no limit on how much students ask) ----
    /** Largest request body, in KB (the whole conversation travels each time). */
    maxBodyKb: num(env.TUTOR_MAX_BODY_KB, 4000),
    /** Longest question a student can type. */
    maxQuestionChars: num(env.TUTOR_MAX_QUESTION_CHARS, 10000),
    /** Longest file the tutor is given (characters); longer files are cut, with a note. */
    maxFileChars: num(env.TUTOR_MAX_FILE_CHARS, 100000),
    /** Messages in one conversation before the student is asked to start a new one. */
    maxMessages: num(env.TUTOR_MAX_MESSAGES, 600),
    /** Browser origins allowed to call the service. Empty: any origin (development only). */
    allowedOrigins: list(env.TUTOR_ALLOWED_ORIGINS),

    // ---- keeping the course context in the prompt cache ----
    /** Pre-warm the cache (max_tokens: 0) just before the 1-hour TTL lapses. Real API only. */
    warm: bool(env.TUTOR_WARM, false), // off by default: single user, cheaper to pay one cold write per session
    /** Local hours to keep it warm, "08-24" = 8:00 to midnight ("22-06" wraps past midnight). */
    warmHours: env.TUTOR_WARM_HOURS || '08-24',
    /** Warm this many minutes before the TTL would lapse. */
    warmLeadMin: num(env.TUTOR_WARM_LEAD_MIN, 5),
  };
}
export type Config = ReturnType<typeof loadConfig>;
