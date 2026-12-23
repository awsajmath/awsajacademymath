#!/usr/bin/env python3
"""A child's name in a picture that runs into the bar, star or counter next to it, made small enough to fit.

    python3 lessons/_kit/name_fit.py            # the lesson pages (slides, sheets, Extra Practice), changed PDFs printed again
    python3 lessons/_kit/name_fit.py --check    # report only

Longer names came in on 18 Dec (tiny_names.py), into pictures drawn for short ones: "Khadija" was cut to "Khadi" by the bar.
fit(svg) is also called for every assessment question (render_unit_test.make_item)."""
import glob, io, os, re, sys

B = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(B))
_F = {}
TEXT = re.compile(r'(<text x="([-\d.]+)" y="([-\d.]+)")([^>]*)>([A-Z][a-z]{2,})</text>')


def width(name, bold):
    if bold not in _F:
        from fontTools.ttLib import TTFont
        f = TTFont(os.path.join(B, 'fonts', f'andika-latin-{700 if bold else 400}-normal.woff'))
        _F[bold] = (f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm)
    cm, hm, u = _F[bold]
    return sum(hm[cm[ord(c)]][0] for c in name if ord(c) in cm) / u


def lefts(svg, x, y):
    """the left edges of the shapes right of x on the line of text at y (shapes in a moved group are not read)."""
    out = []
    for r in re.finditer(r'<(rect|circle|polygon)\b([^>]*)>', svg):
        if 'transform' in r[2]: continue
        a = {k: float(v) for k, v in re.findall(r'\b(x|y|cx|cy|r|width|height)="([-\d.]+)"', r[2])}
        if r[1] == 'rect': l, t, b = a.get('x', 0), a.get('y', 0), a.get('y', 0) + a.get('height', 0)
        elif r[1] == 'circle': l, t, b = a.get('cx', 0) - a.get('r', 0), a.get('cy', 0) - a.get('r', 0), a.get('cy', 0) + a.get('r', 0)
        else:
            p = [float(n) for n in re.findall(r'[-\d.]+', (re.search(r'points="([^"]*)"', r[2]) or [0, ''])[1])]
            if len(p) < 6: continue
            l, t, b = min(p[::2]), min(p[1::2]), max(p[1::2])
        if l > x + 8 and t < y and b > y - 12: out.append(l)
    return out


def fit(svg, log=None):
    if not isinstance(svg, str) or '<text' not in svg or svg.count('<svg') > 1 or re.search(r'<g[^>]*transform', svg): return svg
    def one(m):
        z = re.search(r'font-size="([\d.]+)"', m[4])
        if not z or re.search(r'text-anchor="(middle|end)"|transform|textLength', m[4]): return m[0]
        x, y, size = float(m[2]), float(m[3]), float(z[1])
        L = lefts(svg, x, y)
        if not L: return m[0]
        w = width(m[5], bool(re.search(r'font-weight="(bold|700|800|900)"', m[4])))
        room = min(L) - x - .15 * size
        if w * size <= min(L) - x - 1.5: return m[0]
        new = room / w
        if new < .6 * size: return m[0]                          # not a label beside a shape
        if log is not None: log.append((m[5], size, round(new, 1)))
        return m[1] + m[4].replace(z[0], f'font-size="{int(new * 10) / 10:g}"') + f'>{m[5]}</text>'
    return TEXT.sub(one, svg)


def main(check):
    ch = []
    for f in sorted(p for n in ('index', 'sheet', 'extra') for p in glob.glob(os.path.join(ROOT, 'lessons', '*', n + '.html'))):
        h = io.open(f, encoding='utf-8', newline='').read(); log = []
        n = re.sub(r"<svg\b(?:(?!<svg\b).)*?</svg>", lambda m: fit(m[0], log), h, flags=re.S)
        if n != h:
            r = os.path.relpath(f, ROOT); ch.append(r); print(r, sorted(set(log)))
            if not check: io.open(f, 'w', encoding='utf-8', newline='').write(n)
    if ch and not check:
        sys.path.insert(0, B)
        import fix_box_sums as F
        F.reprint([f for f in ch if not f.endswith('index.html')])
    print(len(ch), 'pages'); return ch


if __name__ == '__main__': sys.exit(1 if main('--check' in sys.argv) and '--check' in sys.argv else 0)
