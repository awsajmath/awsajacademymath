#!/usr/bin/env python3
"""What the lesson keys (sheet.html?key, extra.html?key) write in each problem: lessons/_kit/key_fills.json, from solve.js.

    node lessons/_kit/key_fill/solve.js /tmp/l.json @list.txt      list.txt: lessons/<slug>/sheet.html and extra.html
    python3 lessons/_kit/key_fill/lessons.py /tmp/l.json...        put them in key_fills.json, then run add_keys.py
Boxes with data-an are filled by player/sheetkey.js from the page itself, so they are not in the list."""
import json, os, sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'key_fills.json')


def one(r):
    d = {'b': [x[:2] for x in r['b'] if len(x) < 3 or not x[2]], 'c': r['c'], 'r': r['r'], 'o': r.get('o'), 'x': r.get('x'), 'd': r.get('d'), 'w': r.get('w')}
    d = {k: v for k, v in d.items() if v}
    if d: d['n'] = r['n']
    if r['open'] or r.get('bopen'): d['u'] = 1                          # some boxes stay empty: the red answer line stays
    return d


def main(files):
    D = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {}
    for f in files:
        for page, L in json.load(open(f)).items():
            page = page[len('lessons/'):-len('.html')]
            P = {}
            for r in L:
                d = one(r) if r['ans'] else None
                if d: P[r['q']] = {'a': r['ans'], **d}
            if P: D[page] = P
            else: D.pop(page, None)
    with open(OUT, 'w', encoding='utf-8') as h:
        h.write('{\n' + ',\n'.join(json.dumps(k) + ': ' + json.dumps(D[k], ensure_ascii=False, separators=(',', ':')) for k in sorted(D)) + '\n}\n')
    print(len(D), 'pages,', sum(len(p) for p in D.values()), 'problems,', os.path.getsize(OUT) // 1024, 'KB')


if __name__ == '__main__': main(sys.argv[1:])
