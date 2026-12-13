#!/usr/bin/env python3
"""Redraw the plain gray riyal notes and dirham coins already built into the lessons with the improved note (lessons.py _note; Ana 13 Dec).
Only lessons/<slug>/{index,sheet,extra,group}.html; assessments are left alone. Papers that change are re-printed.
    python3 -I lessons/_kit/notes_redraw.py [--no-pdf]"""
import glob, os, re, sys
B = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.abspath(os.path.join(B, '..'))
sys.path.insert(0, B)
from lessons import _note, _coin
# any plain gray note (a rect) or coin (a circle) followed by its value text, from the lesson builders' several renderers
OLD = re.compile(r'<rect ((?:[\w-]+="[^"]*" ?)*?)/>\s*<text [^>]*>QR ([\d,]+)</text>')
COIN = re.compile(r'<circle ((?:[\w-]+="[^"]*" ?)*?)/>\s*<text [^>]*>(\d+ dh|0\.\d\d)</text>')
GRAY_NOTE, GRAY_COIN = {'#f4f4f4', '#f2f2f2', '#eeeeee', '#efefef'}, {'#efefef', '#d9d9d9', '#eeeeee', '#e9e9e9'}
attrs = lambda a: dict(re.findall(r'([\w-]+)="([^"]*)"', a))
keep = lambda A: ''.join(f' {k}="{v}"' for k, v in A.items() if k.startswith('data-'))   # data-cell etc. stay on the shape


def note_sub(m):
    A = attrs(m.group(1))
    if A.get('fill', '').lower() not in GRAY_NOTE or not all(k in A for k in ('x', 'y', 'width', 'height')): return m.group(0)
    out = _note(num(A['x']), num(A['y']), m.group(2), num(A['width']), num(A['height']))
    return out.replace('<rect ', '<rect' + keep(A) + ' ', 1)


def coin_sub(m):
    A, lab = attrs(m.group(1)), m.group(2)
    if A.get('fill', '').lower() not in GRAY_COIN or not all(k in A for k in ('cx', 'cy', 'r')): return m.group(0)
    v = int(lab[:-3]) if lab.endswith(' dh') else round(float(lab) * 100)
    return _coin(num(A['cx']), num(A['cy']), num(A['r']), v, lab).replace('<circle ', '<circle' + keep(A) + ' ', 1)


num = lambda s: int(float(s)) if float(s).is_integer() else float(s)


def main(pdf=True):
    files = n = 0; papers = []
    for f in sorted(glob.glob(os.path.join(SITE, '*', '*.html'))):
        if os.path.basename(f) not in ('index.html', 'sheet.html', 'extra.html', 'group.html'): continue
        h = open(f, encoding='utf-8').read()
        h2 = OLD.sub(note_sub, h); h2 = COIN.sub(coin_sub, h2)
        k = int(h2 != h)
        if not k: continue
        open(f, 'w', encoding='utf-8').write(h2); files += 1; n += h2.count('fill-opacity=".55"') + h2.count('fill-opacity=".45"') - h.count('fill-opacity=".55"') - h.count('fill-opacity=".45"')
        if os.path.basename(f) in ('sheet.html', 'extra.html'): papers.append(f)
    print(f'{n} notes and coins redrawn in {files} files; {len(papers)} papers to re-print')
    if pdf and papers:
        from answer_boxes import reprint
        for p in papers:
            print(os.path.relpath(p, SITE), reprint(p), flush=True)


if __name__ == '__main__':
    main('--no-pdf' not in sys.argv)
