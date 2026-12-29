#!/usr/bin/env python3
"""A label of a picture printed on the words of its question (Audit 3.0, 28-10-02): the picture gets room above or below, so the
label stands clear ("top" or "bottom", mm of room). Where the frame has no room left, the picture is drawn a little smaller and
keeps its other edge in place ("less-top", "less-bottom", or "less-mid" when both edges need room; scale).

    python3 lessons/_kit/clear_labels.py list.json      list.json: [[page, data-q, picture number in the cell, side, size], ...]
Safe to run again (the margin is replaced). Then reprint_text.py on the pages."""
import json, os, re, sys

B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B); ROOT = os.path.abspath(os.path.join(B, '..', '..'))
import fix_test_keys as FT


def tops(c):
    """the start tags of the pictures of a cell (not a picture inside a picture)"""
    out, d = [], 0
    for m in re.finditer(r'<svg\b[^>]*?(/?)>|</svg>', c):
        if m.group(0) == '</svg>': d -= 1; continue
        if not d: out.append(m)
        if not m.group(1): d += 1
    return out


def main(f):
    n = 0
    for page, q, i, side, mm in json.load(open(f)):
        p = os.path.join(ROOT, page); h = open(p, encoding='utf-8', newline='').read()
        a, z = next(x for x in FT.cells(h) if h[x[0]:].startswith(f'<div data-q="{q}"')); m = tops(h[a:z])[i]; t = m.group(0)
        if side[:4] == 'less':                                          # the drawing gets a larger view box: WeasyPrint loses a picture that has a transform
            o = re.search(r'\sdata-vb="([^"]*)"', t); vb = re.search(r'\sviewBox="([^"]*)"', t); x, y, w, v = map(float, (o or vb).group(1).split())
            dx, dy = w / mm - w, v / mm - v; k = dict(top=1, bottom=0, mid=.5)[side[5:]]
            t2 = (t.replace(o.group(0), '') if o else t).replace(vb.group(0), f' data-vb="{(o or vb).group(1)}" viewBox="{x - dx / 2:.6g} {y - dy * k:.6g} {w + dx:.6g} {v + dy:.6g}"')
        else:
            s = re.search(r'\sstyle="([^"]*)"', t); st = re.sub(rf'margin-{side}:[^;]*;?', '', s.group(1)).rstrip(';') if s else ''
            new = f' style="{st + ";" if st else ""}margin-{side}:{mm:g}mm"'
            t2 = t.replace(s.group(0), new) if s else t.replace('<svg', '<svg' + new, 1)
        if t2 != t: open(p, 'w', encoding='utf-8', newline='').write(h[:a] + h[a:z][:m.start()] + t2 + h[a:z][m.end():] + h[z:]); n += 1
    print(f'{n} pictures moved')


if __name__ == '__main__': main(sys.argv[1])
