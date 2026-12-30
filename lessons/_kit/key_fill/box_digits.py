#!/usr/bin/env python3
"""Assessments: a number of 2 or more digits gets the joined digit box, not one wide box (Audit 3.0, 28-11-02; DESIGN_RULES 1).
answer_boxes.py --digits reads the answers from the key's red line; here they come from solve.js, so every box is found.

    python3 lessons/_kit/key_fill/box_digits.py /tmp/k.json       /tmp/k.json: solve.js on the keys, run before apply.py
The student's page and its key change together. Boxes whose answer can vary stay plain. Changed pages: /tmp/k.json.digits"""
import json, os, re, sys

B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(B))
ROOT = os.path.abspath(os.path.join(B, '..', '..', '..'))
import answer_boxes as AB, fix_test_keys as FT

NUM = re.compile(r'\d[\d,]*(?:\.\d+)?$')
ANY = re.compile(r'\b(any|example|e\.g\.|vary|varies|such as)\b', re.I)


def values(c, r):
    """the number of each plain box of a key's question ('' for a box that is no number or a digit box already)"""
    v = {x[0]: str(x[1]) for x in r['b']}; out = []
    for i, (a, z) in enumerate(FT.boxes(c)):
        b = c[a:z]; k = re.search(r'<span class="kan"[^>]*>([^<]*)</span>', b); an = re.search(r'data-an="([^"]*)"', b.split('>')[0])
        t = v.get(i) or (k and k.group(1)) or (an and an.group(1)) or ''
        out.append('' if 'dstrip' in b.split('>')[0] or not NUM.match(t) else t)
    return out if any(len(re.sub(r'\D', '', t)) > 1 for t in out) and not ANY.search(r['ans']) else []


SMALL = os.path.join(B, 'box_small.json')                              # page#question -> .8: digit boxes at 80% (the full size runs out of its cell); 0: the plain box stays


def put(h, V, key, page):
    """h with digit boxes for the plain boxes of each question of V (red digits on the key)"""
    import render_sheet2 as R2
    m = re.search(r'<body class="[^"]*\b(pk|k|g[1-5])\b', h); grade = AB.GRADE_OF.get(m.group(1)) if m else None; small = json.load(open(SMALL)); bd = f'<body class="{m.group(1) if m else ""}">'
    for a, z in reversed(FT.cells(h)):
        q = re.match(r'<div data-q="([^"]*)"', h[a:]).group(1)
        if q not in V: continue
        c = h[a:z]; bs = FT.boxes(c); k = small.get(f'{page}#{q}', 1)
        if not k: continue
        if len(bs) != len(V[q]): print('  ', q, len(bs), 'boxes,', len(V[q]), 'answers'); continue
        for (s, e), t in reversed(list(zip(bs, V[q]))):
            if t:
                c = c[:s] + AB.points(bd + R2.digit_strip(t, grade, key=key, k=k))[len(bd):] + c[e:]
        h = h[:a] + c + h[z:]
    return h


def main(f):
    K = json.load(open(f)); done, n = [], 0
    for key in sorted(K):
        p = os.path.join(ROOT, key); h = open(p, encoding='utf-8', newline='').read(); V = {}; R = {r['q']: r for r in K[key]}
        for a, z in FT.cells(h):
            q = re.match(r'<div data-q="([^"]*)"', h[a:]).group(1); v = values(h[a:z], R[q]) if q in R else []
            if any(v): V[q] = v
        if not V: continue
        n += len(V)
        for g, k in ((key, True), (key.replace('-key.html', '.html'), False)):
            p = os.path.join(ROOT, g); h = open(p, encoding='utf-8', newline='').read(); h2 = put(h, V, k, key.replace('-key.html', ''))
            if h2 != h: h2 = AB.restyle(h2)
            if h2 != h and '/* joined box v2' not in h2: h2 = h2.replace('</head>', f'<style>{AB.POINT_CSS}</style></head>', 1)
            if h2 != h: open(p, 'w', encoding='utf-8', newline='').write(h2); done.append(g)
    open(f + '.digits', 'w').write('\n'.join(done) + '\n')
    print(f'{n} questions on {len(done)} pages with digit boxes')


if __name__ == '__main__': main(sys.argv[1])
