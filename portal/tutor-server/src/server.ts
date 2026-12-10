// The tutor's HTTP service.
//   GET  /api/tutor/status   { available, mock }       the site shows or rests the panel
//   POST /api/tutor          a server-sent event stream of TutorEvent (see loop.ts)
//   GET  /healthz            "ok"
// Plain node:http, no framework. Runs behind Nginx Proxy Manager in production.
import http from 'node:http';
import { pathToFileURL } from 'node:url';
import { loadConfig, type Config } from './config.js';
import { loadCourse, type Course } from './course.js';
import { InputError, checkRequest, runTurn, type TutorEvent } from './loop.js';
import { mockClient } from './mock.js';
import { anthropicClient, anthropicWarmSender, isAuthError, isBusyError, type ModelClient } from './model.js';
import { Warmer, warmParams } from './warm.js';

export interface Deps { cfg: Config; course: Course; client: ModelClient | null; warmer?: Warmer | null; log?: (line: string) => void }

export function createTutorServer({ cfg, course, client, warmer = null, log = console.log }: Deps) {
  let restingUntil = 0; // set after an authentication failure, so the site rests quietly

  const available = () => cfg.enabled && !!client && Date.now() >= restingUntil;

  const originOk = (origin: string | undefined) =>
    !origin || !cfg.allowedOrigins.length || cfg.allowedOrigins.includes(origin);

  function cors(req: http.IncomingMessage, res: http.ServerResponse) {
    const origin = req.headers.origin;
    if (origin && originOk(origin)) {
      res.setHeader('Access-Control-Allow-Origin', cfg.allowedOrigins.length ? origin : '*');
      res.setHeader('Vary', 'Origin');
      res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
      res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
      res.setHeader('Access-Control-Max-Age', '600');
    }
  }
  const json = (res: http.ServerResponse, status: number, body: unknown, headers: Record<string, string> = {}) => {
    res.writeHead(status, { 'Content-Type': 'application/json', 'Cache-Control': 'no-store', ...headers });
    res.end(JSON.stringify(body));
  };

  async function readBody(req: http.IncomingMessage): Promise<string> {
    const max = cfg.maxBodyKb * 1024;
    let size = 0;
    const parts: Buffer[] = [];
    for await (const chunk of req) {
      size += (chunk as Buffer).length;
      if (size > max) throw new InputError('too_big', 'This conversation is too long to send. Start a new one.');
      parts.push(chunk as Buffer);
    }
    return Buffer.concat(parts).toString('utf8');
  }

  async function handleTutor(req: http.IncomingMessage, res: http.ServerResponse) {
    if (!available()) return json(res, 503, { code: 'resting', message: 'The tutor is resting; try again later.' });

    let request;
    try {
      const raw = await readBody(req);
      let body: unknown;
      try { body = JSON.parse(raw); } catch { throw new InputError('bad_request', 'The request is not valid JSON.'); }
      request = checkRequest(body, cfg);
    } catch (err) {
      if (err instanceof InputError) return json(res, err.code === 'too_big' ? 413 : 400, { code: err.code, message: err.message });
      throw err;
    }

    res.writeHead(200, {
      'Content-Type': 'text/event-stream; charset=utf-8',
      'Cache-Control': 'no-store',
      Connection: 'keep-alive',
      'X-Accel-Buffering': 'no', // let nginx pass each event straight through
    });
    const abort = new AbortController();
    res.on('close', () => { if (!res.writableEnded) abort.abort(); });
    const emit = (e: TutorEvent) => { if (!res.writableEnded) res.write(`data: ${JSON.stringify(e)}\n\n`); };
    const started = Date.now();
    let stop = 'error';
    let usage: unknown = null;
    try {
      await runTurn(request, { course, cfg, client: client!, onCacheTouch: (t) => warmer?.touch(t) }, (e) => {
        if (e.type === 'done') { stop = e.stop; usage = e.usage; }
        emit(e);
      }, abort.signal);
    } catch (err) {
      if (abort.signal.aborted) { stop = 'closed'; }
      else if (err instanceof InputError) emit({ type: 'error', code: err.code, message: err.message });
      else if (isAuthError(err)) {
        restingUntil = Date.now() + 5 * 60_000;
        log(`tutor: authentication failed (${(err as Error).message}); resting for 5 minutes`);
        emit({ type: 'error', code: 'resting', message: 'The tutor is resting; try again later.' });
      } else if (isBusyError(err)) {
        emit({ type: 'error', code: 'resting', message: 'The tutor is resting; try again later.' });
      } else {
        log(`tutor: error ${(err as Error)?.stack || err}`);
        emit({ type: 'error', code: 'failed', message: 'Something went wrong with the tutor. Try again in a moment.' });
      }
    } finally {
      res.end();
      log(`tutor: ${new Date().toISOString()} device=${request.device.slice(0, 8)} turn=${request.turn.kind} stop=${stop} ms=${Date.now() - started} usage=${JSON.stringify(usage)}`);
    }
  }

  return http.createServer(async (req, res) => {
    try {
      const url = new URL(req.url || '/', 'http://x');
      cors(req, res);
      if (req.method === 'OPTIONS') { res.writeHead(originOk(req.headers.origin) ? 204 : 403); return res.end(); }
      if (url.pathname === '/healthz') { res.writeHead(200, { 'Content-Type': 'text/plain' }); return res.end('ok'); }
      if (!originOk(req.headers.origin)) return json(res, 403, { code: 'forbidden', message: 'This site may not use the tutor.' });
      if (url.pathname === '/api/tutor/status' && req.method === 'GET') {
        return json(res, 200, { available: available(), mock: cfg.mock, limits: { maxQuestionChars: cfg.maxQuestionChars, maxMessages: cfg.maxMessages } });
      }
      if (url.pathname === '/api/tutor' && req.method === 'POST') return await handleTutor(req, res);
      json(res, 404, { code: 'not_found' });
    } catch (err) {
      log(`tutor: unexpected ${(err as Error)?.stack || err}`);
      if (!res.headersSent) json(res, 500, { code: 'failed', message: 'Something went wrong.' });
      else res.end();
    }
  });
}

// ---- run directly: node dist/src/server.js ----
if (import.meta.url === pathToFileURL(process.argv[1] || '').href) {
  const cfg = loadConfig();
  const course = loadCourse();
  let client: ModelClient | null = null;
  if (cfg.mock) client = mockClient();
  else {
    try { client = anthropicClient(); } catch (err) {
      console.log(`tutor: no Claude API credentials (${(err as Error).message}). Set ANTHROPIC_API_KEY or run "ant auth login". Resting until then.`);
    }
  }
  // Keep the course context cached through the day (real API only: never in mock mode).
  let warmer: Warmer | null = null;
  if (cfg.warm && client && !cfg.mock && cfg.enabled) {
    warmer = new Warmer(anthropicWarmSender(warmParams(course, cfg)), { hours: cfg.warmHours, leadMin: cfg.warmLeadMin, log: console.log });
    warmer.start();
    console.log(`tutor: keeping the course context warm ${cfg.warmHours} local time (${cfg.warmLeadMin} min before the 1-hour cache lapses)`);
  }
  const server = createTutorServer({ cfg, course, client, warmer });
  server.listen(cfg.port, cfg.host, () => {
    console.log(`tutor: listening on http://${cfg.host}:${cfg.port} (${cfg.mock ? 'MOCK replies' : cfg.model + ', effort ' + cfg.effort}${cfg.enabled ? '' : ', switched OFF'})`);
    console.log(`tutor: context ${Math.round(course.bundle.length / 1024)} KB; origins: ${cfg.allowedOrigins.join(', ') || 'any (set TUTOR_ALLOWED_ORIGINS in production)'}`);
  });
  const stop = () => { warmer?.stop(); server.close(() => process.exit(0)); };
  process.on('SIGINT', stop);
  process.on('SIGTERM', stop);
}
