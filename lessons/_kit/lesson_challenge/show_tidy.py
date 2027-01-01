#!/usr/bin/env python3
"""Show answer pictures after run.py: the entries of problems that were swapped out go (show_pics/drawn, picks, skip.json), and the new
problems with choices to circle but no right choice, or with a picture but no finished one, are named.
    node ../show_pics/build_show_pics.js --check --list /tmp/sp.json > /tmp/sp.log;  python3 show_tidy.py /tmp/sp.log /tmp/sp.json;  then build_show_pics.js"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SP = os.path.join(HERE, '..', 'show_pics')
A = json.load(open(os.path.join(HERE, 'applied.json'), encoding='utf-8'))
swapped = {s for s, v in A.items() if any(x['mode'] == 'swap' for x in v.values())}
gone = {}
for l in open(sys.argv[1], encoding='utf-8'):
    m = re.search(r'(drawn|picks|skip)\.json: no slide of (\S+) has the key (\S+) any more', l)
    if m and m[2] in swapped: gone.setdefault(m[1], []).append((m[2], m[3]))
for n, G in gone.items():
    p = os.path.join(SP, n + '.json'); t = open(p, encoding='utf-8').read(); D = json.loads(t)
    for s, k in G:
        D[s].pop(k)
        if not D[s]: D.pop(s)
    j = lambda x, sep=(', ', ': '): json.dumps(x, ensure_ascii=False, separators=sep)
    tight = '": {"' in t and '":[[' in t
    open(p, 'w', encoding='utf-8').write('{\n' + ',\n'.join(f'{j(s)}: {{' + (',' if tight else ', ').join(f'{j(k)}{":" if tight else ": "}{j(v, (",", ":")) if tight else j(v)}' for k, v in e.items()) + '}' for s, e in D.items()) + '\n}\n')
    print(n, len(G), 'gone')
L = {(x['s'], x['q']): x for x in json.load(open(sys.argv[2], encoding='utf-8'))}; J = {}
for s, v in A.items():
    for k, e in v.items():
        x = L.get((s, e['q']))
        if not x: print('NO SLIDE', s, k); continue
        if x['ch'] and 'pick' not in x: print('CHOICES', s, k, x['key'], '|', x['p'], '|', x['ch'], '|', x['a'])
        elif x['box'] and not x['src'] and not x['ch']: print('PICTURE', s, k, x['key'], '|', x['p'], '|', x['a'])
