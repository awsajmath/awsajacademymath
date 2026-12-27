"""Number Fluency: today's skill first (Tim, 27 Dec: Grade 1 adding first, then every grade).
In a lesson that has it, a fluency round starts with 4 problems on the lesson's own skill, with no timer. Then the ladder.

  reads   lessons/_kit/nf_today/<grade>.py       what each lesson of the grade practices (how to write one: nf_today/README.md)
  writes  lessons/player/fluency/today-<grade>.json   {lesson: {name, card: [way, example, ...], s: [texts], sets: [[[problem, answer, extra?] x 4], ...]}}  (packed: see pack)
  read by lessons/player/numfluency.js (the class's grade picks the file)

Run from the repo root:  python3 lessons/_kit/build_nf_today.py [G3 ...]      (no grade: all)
Then the checks:         node lessons/_kit/check_nf_today.js [G3 ...]  and  lessons/_kit/handoff/team/tests/nf_today_test.js
"""
import importlib
import json
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nf_today'))
from kit import ROOT, build  # noqa: E402



def pack(d):
    """smaller files: a text a lesson uses 2 times or more is kept once in 's'; a picture is [name, numbers, say, how] (nfcards.js unpack)"""
    use = Counter()
    pic = {}
    for s in d['sets']:
        for f in s:
            g = f[2].get('g') if len(f) > 2 and set(f[2]) == {'g'} else None
            pic[id(f)] = g if g and g['k'] == 'pic' and set(g) <= {'k', 'n', 'v', 'say', 'how'} else None
            use[f[0]] += 1
            for k in ('n', 'say', 'how'):
                if pic[id(f)] and g.get(k):
                    use[g[k]] += 1
    S = [t for t, n in use.items() if n > 1 and len(t) > 3]
    at = {t: i for i, t in enumerate(S)}
    out = []
    for s in d['sets']:
        L = []
        for f in s:
            g, q = pic[id(f)], [at.get(f[0], f[0]), f[1]]
            if g:
                x = [at.get(g['n'], g['n']), g['v'], at.get(g.get('say'), g.get('say', '')), at.get(g.get('how'), g.get('how', ''))]
                while x[-1] == '':
                    x.pop()
                q.append(x)
            elif len(f) > 2:
                q.append(f[2])
            L.append(q)
        out.append(L)
    return {**d, **({'s': S} if S else {}), 'sets': out}


for g in sys.argv[1:] or ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']:
    if not os.path.exists(os.path.join(ROOT, 'lessons', '_kit', 'nf_today', g + '.py')):
        continue
    M = importlib.import_module(g)
    here = json.load(open(os.path.join(ROOT, 'lessons', 'player', 'fluency', g + '.json'), encoding='utf-8'))['lessons']
    left = [s for s in here if s not in M.SPEC and s not in M.SKIP and "-mixed-review-" not in s]   # a review day has 4 skills: its round starts on the ladder
    d = build(M.SPEC)
    p = os.path.join(ROOT, 'lessons', 'player', 'fluency', 'today-' + g + '.json')
    with open(p, 'w', encoding='utf-8') as f:
        f.write('{\n' + ',\n'.join(json.dumps(k) + ': ' + json.dumps(pack(v), ensure_ascii=False, separators=(',', ':')) for k, v in d.items()) + '\n}\n')
    print(g, len(d), 'lessons,', sum(len(v['sets']) for v in d.values()) * 4, 'problems,', os.path.getsize(p), 'bytes,', len(M.SKIP), 'skipped,', len(left), 'not decided yet')
    if left:
        print('   ', ' '.join(left[:400]))
