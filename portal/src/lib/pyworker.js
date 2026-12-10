// Runs student code in Python 3.12 (Pyodide), off the page's thread so a loop that never
// ends can be stopped. Messages in: { id, files: [{ path, code }], hidden, inputs, vars }.
// Messages out: { id, transcript: [{ type: 'out'|'stdin'|'err'|'note', text }], vars, error }.
const PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v0.27.7/full/';
let ready = null;

const RUNNER = String.raw`
import sys, builtins, traceback, json

class _Tap:
    def __init__(self, kind, log): self.kind, self.log = kind, log
    def write(self, s):
        if s:
            if self.log and self.log[-1][0] == self.kind: self.log[-1][1] += s
            else: self.log.append([self.kind, s])
        return len(s)
    def flush(self): pass

def _run(path, code, hidden, inputs, names):
    log = []
    out, err = _Tap('out', log), _Tap('err', log)
    g = {'__name__': '__main__', '__builtins__': builtins}
    queue = list(inputs)
    def _input(prompt=''):
        out.write(str(prompt))
        if not queue:
            raise EOFError('the check has no more typed answers for input()')
        v = str(queue.pop(0))
        stdin = _Tap('stdin', log); stdin.write(v + '\n')
        return v
    old = sys.stdout, sys.stderr, builtins.input
    sys.stdout, sys.stderr, builtins.input = out, err, _input
    error = None
    try:
        if hidden:
            exec(compile(hidden, '<setup>', 'exec'), g)
        try:
            compiled = compile(code, path, 'exec')
        except SyntaxError as e:
            error = {'kind': 'SyntaxError', 'line': e.lineno, 'msg': e.msg}
            log.append(['note', 'IDLE would not run this: a SyntaxError box would open (' + str(e.msg) + ', line ' + str(e.lineno) + ').'])
            compiled = None
        if compiled is not None:
            try:
                exec(compiled, g)
            except BaseException as e:
                tb = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == path]
                # IDLE 3.12 prints no ^^^ marks: frames without column information.
                frames = [traceback.FrameSummary(f.filename, f.lineno, f.name, lookup_line=False, line=(code.split('\n')[f.lineno - 1] if f.lineno else '')) for f in tb]
                text = 'Traceback (most recent call last):\n' + ''.join(traceback.format_list(frames)) + ''.join(traceback.format_exception_only(type(e), e))
                err.write(text)
                error = {'kind': type(e).__name__, 'line': tb[-1].lineno if tb else None, 'msg': str(e)}
    finally:
        sys.stdout, sys.stderr, builtins.input = old
    vals = {}
    for n in names:
        vals[n] = repr(g[n]) if n in g else None
    return json.dumps({'transcript': [{'type': k, 'text': t} for k, t in log], 'vars': vals, 'error': error})
`;

async function boot() {
  const { loadPyodide } = await import(/* @vite-ignore */ `${PYODIDE}pyodide.mjs`);
  const py = await loadPyodide({ indexURL: PYODIDE });
  py.runPython(RUNNER);
  return py;
}

self.onmessage = async (e) => {
  const { id, warm, path, code, hidden, inputs, vars } = e.data;
  try {
    ready ||= boot();
    const py = await ready;
    if (warm) { self.postMessage({ id, ok: true }); return; }
    const run = py.globals.get('_run');
    const json = run(path, code, hidden || '', py.toPy(inputs || []), py.toPy(vars || []));
    run.destroy?.();
    self.postMessage({ id, ...JSON.parse(json) });
  } catch (err) {
    self.postMessage({ id, failed: String(err?.message || err) });
  }
};
