"""Check every check-in question in course/checkins/*.json against real Python.

  course/.venv/Scripts/python portal/scripts/check-checkins.py [stem ...]

- code questions: the model answer (given + answer) runs without an error for every input set,
  and doesn't break its own forbid/require rules.
- predict/type questions with `code` and no inputs: the program's output must equal the
  right option / the answer text.
Uses the same runner as the site (src/lib/pyworker.js), so tracebacks match.
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
src = (ROOT / 'portal/src/lib/pyworker.js').read_text(encoding='utf-8')
exec(re.search(r'String\.raw`([\s\S]*?)`;', src).group(1))
PATH = 'C:/DISC112 Labs/answer.py'

def output(res):
    return ''.join(t['text'] for t in res['transcript'] if t['type'] != 'note')

bad = 0
stems = sys.argv[1:]
for f in sorted((ROOT / 'course/checkins').glob('*.json')):
    if stems and f.stem not in stems:
        continue
    for i, c in enumerate(json.loads(f.read_text(encoding='utf-8')), 1):
        where = f'{f.stem} #{i} (t={c.get("t")})'
        if c.get('kind') == 'code':
            prog = (c['given'] + '\n' + c['answer']) if c.get('given') else c['answer']
            for r in c.get('forbid', []):
                if re.search(r['pattern'], prog, re.M): print(f'BAD {where}: model answer breaks forbid {r["pattern"]}'); bad += 1
            for r in c.get('require', []):
                if not re.search(r['pattern'], prog, re.M): print(f'BAD {where}: model answer misses require {r["pattern"]}'); bad += 1
            for inputs in (c.get('inputs') or [[]]):
                res = json.loads(_run(PATH, prog, c.get('hidden', ''), inputs, c.get('check', [])))
                if res['error']:
                    print(f'BAD {where}: model answer fails: {res["error"]}'); bad += 1
                else:
                    shown = output(res).rstrip('\n')
                    print(f'ok  {where}: code, inputs={inputs} -> {shown!r} vars={res["vars"]}')
        elif c.get('code') and c.get('kind') in ('predict', 'type') and not c.get('noRun'):
            res = json.loads(_run(PATH, c['code'], '', c.get('inputs', []), []))
            got = output(res).strip('\n')
            want = c['options'][c['answer']] if c.get('options') else (c['answer'][0] if isinstance(c['answer'], list) else c['answer'])
            if got.strip() != str(want).strip():
                print(f'BAD {where}: program shows {got!r}, answer says {want!r}'); bad += 1
            else:
                print(f'ok  {where}: {c["kind"]}')
        else:
            print(f'--  {where}: {c.get("kind")} (not run)')
print('FAILED' if bad else 'all good', bad)
sys.exit(1 if bad else 0)
