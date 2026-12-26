#!/usr/bin/env python3
"""A question before the answer in Steps (Tim, 26 Dec, audit: "students think first").

Steps whose words ask nothing get one question written by hand. The Steps window shows it over the picture of the step before;
the next press shows the step, which is the answer. Steps with a question of their own (askOf in player/probsteps.js) need none.

Data: _kit/steps_ask/<grade>.json   {lesson: {problem: {"k": the step that answers (0 = the first), "ask": the question,
                                     "n": how many steps the window shows, "step": that step's words, "w": mark of the written steps}}}
In the lesson: steps-write/<lesson>.json, problem: "asks": {"n": 4, "2": "Which bar is taller?"}. The player leaves the question
out when the number of steps is no longer n.

  python3 lessons/_kit/steps_ask.py            writes the questions into steps-write (safe to run again, also after a merge)
  python3 lessons/_kit/steps_ask.py --check    lists problems whose steps changed after the question was written; ends with 1
  python3 lessons/_kit/steps_ask.py --keep LESSON PROBLEM ...    a person read the changed steps and the question still fits
Then publish.py --write (the Steps window reads the packed copy).
"""
import glob, hashlib, json, os, re, sys

B = os.path.dirname(os.path.abspath(__file__))
SW = os.path.join(os.path.dirname(B), 'steps-write')
DATA = os.path.join(B, 'steps_ask')
LINE = re.compile(r'(?:\n  )?"asks": \{[^{}\n]*\},(?: |(?=\n))')      # on a line of its own, or in a problem written on one line


def mark(e): return hashlib.sha1(json.dumps((e or {}).get('steps'), ensure_ascii=False).encode()).hexdigest()[:8]


def data(): return {f: json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(os.path.join(DATA, '*.json')))}


def save(f, d):
    open(f, 'w', encoding='utf-8').write('{\n' + ',\n'.join(
        f' {json.dumps(s)}: {{\n' + ',\n'.join(f'  {json.dumps(q)}: {json.dumps(v, ensure_ascii=False)}' for q, v in ps.items()) + '\n }'
        for s, ps in sorted(d.items())) + '\n}\n')


def main(a):
    D = data(); keep = set(zip(a[1::2], a[2::2])) if a[:1] == ['--keep'] else set(); check = '--check' in a
    old, wrote, total = [], 0, 0
    for f, d in D.items():
        for s, ps in d.items():
            p = os.path.join(SW, s + '.json')
            if not os.path.exists(p): old += [(s, q, 'no steps-write file') for q in ps]; continue
            was = open(p, encoding='utf-8').read(); t = LINE.sub('', was); W = json.loads(t)
            for q, v in ps.items():
                total += 1
                if q not in W: old.append((s, q, 'the problem has no written steps')); continue
                if (s, q) in keep: v['w'] = mark(W[q])
                if v['w'] != mark(W[q]): old.append((s, q, f'steps changed: "{v["ask"]}"  now: ' + ' / '.join(W[q].get('steps') or []))); continue
                line = f'"asks": {json.dumps({"n": v["n"], str(v["k"]): v["ask"]}, ensure_ascii=False)},'
                t, n = re.subn(rf'(?m)^ {re.escape(json.dumps(q))}: \{{(\n?)', lambda m: m[0] + ('  ' + line + '\n' if m[1] else line + ' '), t)
                if n != 1: sys.exit(f'{s} {q}: could not find its place')
            json.loads(t)
            if t != was:
                wrote += 1
                if check: old.append((s, '', 'the questions are not in steps-write: run steps_ask.py'))
                else: open(p, 'w', encoding='utf-8').write(t)
        if keep: save(f, d)
    for x in old: print(*x, sep=' | ')
    print(f'{total} questions, {len(old)} to look at' + ('' if check else f', {wrote} files written'))
    return 1 if old and check else 0


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
