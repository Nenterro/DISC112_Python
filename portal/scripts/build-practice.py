"""Run every practice problem's model answer (course/practice/u*.json) with each of its input
sets, and store what the shell shows as `samples`, so the page's sample runs always match
the marking. Fails if an answer errors.

  course/.venv/Scripts/python portal/scripts/build-practice.py
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
src = (ROOT / 'portal/src/lib/pyworker.js').read_text(encoding='utf-8')
exec(re.search(r'String\.raw`([\s\S]*?)`;', src).group(1))
bad = 0
for f in sorted((ROOT / 'course/practice').glob('u*.json')):
    data = json.loads(f.read_text(encoding='utf-8'))
    for tier in data['tiers']:
        for p in tier['problems']:
            prog = (p['given'] + '\n' + p['answer']) if p.get('given') else p['answer']
            samples = []
            for inputs in (p.get('inputs') or [[]]):
                res = json.loads(_run(f"C:/DISC112 Labs/{p['id']}.py", prog, p.get('hidden', ''), inputs, p.get('check', [])))
                if res['error']:
                    print(f"BAD {f.stem} {p['id']}: {res['error']}"); bad += 1
                samples.append({'inputs': inputs, 'transcript': res['transcript']})
                shown = ''.join(t['text'] for t in res['transcript'])
                print(f"{p['id']} {inputs}:\n{shown}")
            p['samples'] = samples
    f.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print('FAILED' if bad else 'all good', bad)
sys.exit(1 if bad else 0)
