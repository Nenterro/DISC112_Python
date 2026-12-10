"""Run lesson code for real and record every step, so the walkthrough can only show what Python actually does.

trace(code, inputs) -> list of Step.
Each Step is one executed line: the line number, the variables before and after it, and the
shell output it produced (prompts, typed input, prints, errors).
"""
import contextlib
import io
import sys
import traceback
import types
from dataclasses import dataclass, field

FILENAME = "<lesson>"


@dataclass
class Step:
    line: int
    func: str                      # '<module>' or the function name
    depth: int                     # 0 at module level, 1 inside a function called from module, ...
    before: dict
    after: dict
    output: list = field(default_factory=list)   # [(kind, text)], kind in out | in | err
    error: str | None = None
    error_lines: list = field(default_factory=list)   # the traceback exactly as IDLE prints it


def _snapshot(frame):
    snap = {}
    for k, v in frame.f_locals.items():
        if k.startswith("__") or k in ("input", "print"):
            continue
        if isinstance(v, (types.ModuleType, types.FunctionType, type)):
            continue
        try:
            snap[k] = eval(repr(v)) if isinstance(v, (list, tuple, dict)) else v
        except Exception:
            snap[k] = v
    return snap


def idle_error_lines(exc, code, path):
    """The traceback IDLE 3.12 shows for `exc`: frames with source line (no ^^^ carets: IDLE drops them), then the message
    (with the 'Did you mean' hint, which IDLE gets the same way)."""
    src = code.split("\n")
    frames = []
    for fs in traceback.extract_tb(exc.__traceback__):
        if fs.filename != FILENAME:
            continue
        # No column info on purpose: IDLE 3.12's run.cleanup_traceback turns each frame into a plain
        # (file, line, name, source) tuple before printing, so real IDLE shows NO ^^^ caret lines.
        frames.append(traceback.FrameSummary(path, fs.lineno, fs.name, lookup_line=False, line=src[fs.lineno - 1] + "\n"))
    lines = ["Traceback (most recent call last):\n"]
    for chunk in traceback.format_list(frames):
        lines += chunk.splitlines(keepends=True)
    if isinstance(exc, (NameError, AttributeError)):
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            sys.__excepthook__(type(exc), exc, exc.__traceback__)
        lines.append(err.getvalue().split("\n")[-2] + "\n")
    else:
        lines += traceback.format_exception_only(type(exc), exc)
    return lines


def trace(code, inputs=(), extra_globals=None, path="C:/DISC112 Labs/lab.py"):
    inputs = list(inputs)
    out = []
    events = []

    def fake_input(prompt=""):
        out.append(("out", str(prompt)))
        value = inputs.pop(0) if inputs else ""
        out.append(("in", value + "\n"))
        return value

    def fake_print(*args, sep=" ", end="\n"):
        out.append(("out", sep.join(str(a) for a in args) + end))

    g = {"__name__": "__main__", "input": fake_input, "print": fake_print}
    if extra_globals:
        g.update(extra_globals)

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != FILENAME:
            return None
        if event == "line":
            depth, f = 0, frame.f_back
            while f is not None and f.f_code.co_filename == FILENAME:
                depth += 1
                f = f.f_back
            events.append(dict(line=frame.f_lineno, func=frame.f_code.co_name, depth=depth,
                               vars=_snapshot(frame), out_idx=len(out)))
        return tracer

    error = None
    error_lines = []
    compiled = compile(code, FILENAME, "exec")
    sys.settrace(tracer)
    try:
        exec(compiled, g)
    except Exception as e:  # the lesson may demonstrate an error on purpose
        error = f"{type(e).__name__}: {e}"
        error_lines = idle_error_lines(e, code, path)
    finally:
        sys.settrace(None)

    final_vars = {k: v for k, v in g.items()
                  if not k.startswith("__") and k not in ("input", "print")
                  and not isinstance(v, (types.ModuleType, types.FunctionType, type))}

    steps = []
    for i, ev in enumerate(events):
        nxt = events[i + 1] if i + 1 < len(events) else None
        after = nxt["vars"] if nxt and nxt["func"] == ev["func"] else (final_vars if ev["depth"] == 0 else ev["vars"])
        end_idx = nxt["out_idx"] if nxt else len(out)
        steps.append(Step(ev["line"], ev["func"], ev["depth"], ev["vars"], after, out[ev["out_idx"]:end_idx]))
    if error and steps:
        steps[-1].error = error
        steps[-1].error_lines = error_lines
        steps[-1].after = steps[-1].before
    return steps


if __name__ == "__main__":
    demo = "a = input('Enter: ')\nb = a * 3\nprint(b)\nc = b + 1\n"
    for s in trace(demo, ["4"]):
        print(s)
