#!/usr/bin/env python3
"""Lesson sheets and Extra Practice: a number of 2 or more digits gets the joined digit box, not one wide box (Audit 3.0, 28-10-03;
DESIGN_RULES 1). The numbers are those the key page writes in the boxes: {page: {data-q: {"v": [a number or "" for each box], "a": answer}}}.

    python3 lessons/_kit/key_fill/sheet_digits.py in.json [size.json]
Boxes whose answer can vary stay plain. size.json (sheet_small.json here): page#question -> .8 for smaller digit boxes where the full
size does not fit, 0 for a plain box. Changed pages: in.json.digits; print them with reprint_text.py."""
import json, os, re, sys

B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(B))
ROOT = os.path.abspath(os.path.join(B, '..', '..', '..'))
import answer_boxes as AB, fix_test_keys as FT, render_sheet2 as R2
ANY = re.compile(r'\b(any|example|e\.g\.|vary|varies|such as|one way|more than one|other answers?)\b', re.I)


def main(f, size=os.path.join(B, 'sheet_small.json')):
    D = json.load(open(f)); small = json.load(open(size)) if os.path.exists(size) else {}; done, n = [], 0
    for page, Q in sorted(D.items()):
        p = os.path.join(ROOT, page); h = h0 = open(p, encoding='utf-8', newline='').read()
        m = re.search(r'<body class="[^"]*\b(pk|k|g[1-5])\b', h) or re.search(r'lessons/(pk|k|g[1-5])-', page); g = m.group(1); grade = AB.GRADE_OF.get(g); bd = f'<body class="{g}">'
        for a, z in reversed(FT.cells(h)):
            q = re.match(r'<div data-q="([^"]*)"', h[a:]).group(1); k = small.get(f'{page}#{q}', 1)
            if q not in Q or ANY.search(Q[q]['a']) or not k: continue
            c = h[a:z]; bs = FT.boxes(c); V = Q[q]['v']
            if len(bs) != len(V): print('  ', page, q, len(bs), 'boxes,', len(V), 'numbers'); continue
            for (s, e), t in reversed(list(zip(bs, V))):
                if t and 'dstrip' not in c[s:e].split('>')[0]: c = c[:s] + AB.points(bd + R2.digit_strip(t, grade, key=False, k=k))[len(bd):] + c[e:]
            if c != h[a:z]: h = h[:a] + c + h[z:]; n += 1
        if h == h0: continue
        h = AB.restyle(h)
        if '/* joined box v2' not in h: h = h.replace('</head>', f'<style>{AB.POINT_CSS}</style></head>', 1)
        open(p, 'w', encoding='utf-8', newline='').write(h); done.append(page)
    open(f + '.digits', 'w').write('\n'.join(done) + '\n'); print(f'{n} questions on {len(done)} pages with digit boxes')


if __name__ == '__main__': main(*sys.argv[1:])
