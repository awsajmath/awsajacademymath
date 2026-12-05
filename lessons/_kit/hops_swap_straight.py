"""Redraw the straight place value shift arrows as hops (Tim, 4 Dec; DESIGN_RULES 4, variant 1b) in already printed
assessment pages, without a re-render, so every item stays the same (Tim, 5 Dec evening: items stay the same).

Two old drawings are read: defs/_yb21.pvd(shift=...) (orange straight lines from each digit to its new column, a dot
at the end, the move "÷ 100" right of the answer row) and defs/_yb78.shift (blue straight lines with arrowheads, the
move between the rows). The chart itself is kept element for element (column heads, digits, write-in boxes, key
digits, decimal point); only the arrows and the move label go. The rows move down to make room for the hop band and
the hops, the ringed leading digit, the named move and the caption are drawn by the same code the lessons use
(defs/_yb21._shift_hops). The new drawing keeps the old picture's width on the page; the height follows its shape
(--fit keeps it inside the old box instead). Re-print after with answer_boxes.py --pdf.

    python3 lessons/_kit/hops_swap_straight.py [--fit] files...     prints each page changed and how many charts
"""
import os, re, sys

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import io, contextlib
with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
    import lessons  # noqa: F401  (the defs import each other through it)

HEADS = {"HTh", "TTh", "Th", "H", "T", "O", "Tth", "Hth", "Thth"}
SVG = re.compile(r'<svg\b(?:(?!</svg>).)*?</svg>', re.S)
EL = re.compile(r'<text\b[^>]*>[^<]*</text>|<(?:rect|line|polygon|circle|path)\b[^>]*/>|<g\b(?:(?!</g>).)*</g>', re.S)
A = lambda e, k: (lambda m: float(m.group(1)) if m else None)(re.search(r'\s' + k + r'="([-0-9.]+)"', e))


def _ys(e):
    """the y of an element for sorting it into a row."""
    if e.startswith('<polygon'):
        ys = [float(p.split(',')[1]) for p in re.search(r'points="([^"]+)"', e).group(1).split()]
        return sum(ys) / len(ys)
    for k in ('y', 'cy', 'y1'):
        v = A(e, k)
        if v is not None:
            return v
    return None


def redraw(old, fit=False):
    """the new svg for an old straight-arrow shift chart, or None when old is not one."""
    from defs._yb21 import _shift_hops
    head, body = old.split('>', 1)
    body = body.rsplit('</svg>', 1)[0]
    els = EL.findall(body)
    if len(''.join(els)) < len(body.strip()) * .98:
        return None                                           # something not understood: leave the picture as it is
    txt = lambda e: re.sub(r'<[^>]+>', '', e).strip()
    heads = [(A(e, 'x'), txt(e)) for e in els if e.startswith('<text') and txt(e) in HEADS and (A(e, 'y') or 99) < 40]
    if len(heads) < 3:
        return None
    heads.sort()
    cw = heads[1][0] - heads[0][0]
    cols = [t for _, t in heads]
    x0 = heads[0][0] - cw / 2
    if abs(x0 - 4) > 1:
        return None
    lines = [e for e in els if e.startswith('<line') and 'dasharray' not in e]
    arrows = [e for e in lines if abs(A(e, 'x2') - A(e, 'x1')) > cw * .6 and abs(A(e, 'y2') - A(e, 'y1')) > 15]
    if not arrows:
        return None
    cells = [e for e in els if e.startswith('<rect') and abs((A(e, 'width') or 0) - cw) < .5 and (A(e, 'y') or 0) > 30]
    ys = sorted({A(e, 'y') for e in cells})
    if len(ys) != 2:
        return None
    rh = A(cells[0], 'height')
    y0, y1 = ys
    hb = y0                                                   # the column heads end where row 0 starts
    a = arrows[0]
    k = round(abs(A(a, 'x2') - A(a, 'x1')) / cw)
    d = 'right' if A(a, 'x2') > A(a, 'x1') else 'left'
    right = x0 + len(cols) * cw
    acol = re.search(r'stroke="([^"]+)"', a).group(1)
    op = None
    keep0, keep1, keeph = [], [], []
    for e in els:
        y = _ys(e)
        t = txt(e) if e.startswith('<text') else ''
        if e in arrows:
            continue
        if e.startswith(('<circle', '<polygon')) and f'fill="{acol}"' in e:
            continue                                          # the old arrows' dots and heads
        if t and re.search(r'[×÷?]', t) and (A(e, 'x') or 0) >= right - 1:
            op = t                                            # the move label: named above the hops now
            continue
        if y is None:
            keeph.append(e); continue
        if y < hb - .5:
            keeph.append(e)
        elif y < y0 + rh + .5:
            keep0.append(e)
        elif y >= y1 - .5:
            keep1.append(e)
        # anything between the rows is the old arrows' heads and dots: dropped
    row0 = {}
    for e in keep0:
        t = txt(e) if e.startswith('<text') else ''
        if re.fullmatch(r'\d', t):
            j = round((A(e, 'x') - x0 - cw / 2) / cw)
            if 0 <= j < len(cols):
                row0[cols[j]] = t
    hp = _shift_hops(cols, [row0, {}], (k, d), op, cw)
    band, gap = hp['band'], 14
    n0 = y0 + band
    n1 = n0 + rh + gap
    out = ''.join(keeph)
    for xx in range(1, len(cols)):                            # the columns carry on through the hop band
        x = x0 + xx * cw
        out += f'<line x1="{x:g}" y1="{hb:g}" x2="{x:g}" y2="{n0:g}" stroke="#c9d3dc" stroke-width="1.5" stroke-dasharray="5 5"/>'
    out += f'<g transform="translate(0,{n0 - y0:g})">' + ''.join(keep0) + '</g>'
    out += f'<g transform="translate(0,{n1 - y1:g})">' + ''.join(keep1) + '</g>'
    out += hp['draw'](n0, rh, n1 + rh)
    W = max(right + 4, hp['w'])
    H = n1 + rh + 6 + hp['cap_h']
    # the old picture's attributes on the new drawing
    st = re.search(r'style="([^"]*)"', head)
    vb_old = [float(v) for v in re.search(r'viewBox="([^"]+)"', head).group(1).split()]
    if st:
        s = st.group(1)
        w = re.search(r'(?<![-\w])width:([0-9.]+)px', s); hh = re.search(r'(?<![-\w])height:([0-9.]+)px', s)
        if w and hh:
            ow, oh = float(w.group(1)), float(hh.group(1))
            sc = ow / vb_old[2]                               # the same scale as the old chart: cells stay the same size
            if fit:
                sc = min(sc, oh / H, ow / W)
            elif W * sc > ow:
                sc = ow / W
            s = re.sub(r'(?<![-\w])width:[0-9.]+px', f'width:{W * sc:.3f}px', s)
            s = re.sub(r'(?<![-\w])height:[0-9.]+px', f'height:{H * sc:.3f}px', s)
            s = re.sub(r';?min-height:[0-9.]+mm', '', s)
        head = head.replace(st.group(0), f'style="{s}"')
    head = re.sub(r'viewBox="[^"]*"', f'viewBox="0 0 {W:g} {H:g}"', head)
    head = re.sub(r' width="[0-9.]+"', f' width="{W:g}"', head, count=1)
    head = re.sub(r' height="[0-9.]+"', f' height="{H:g}"', head, count=1)
    return head + '>' + out + '</svg>'


def swap(html, fit=False):
    n = [0]

    def one(m):
        old = m.group(0)
        new = redraw(old, fit)
        if new is None:
            return old
        n[0] += 1
        return new
    return SVG.sub(one, html), n[0]


if __name__ == '__main__':
    args = sys.argv[1:]
    fit = '--fit' in args
    for f in [a for a in args if a != '--fit']:
        h = open(f, encoding='utf-8', newline='').read()
        h2, n = swap(h, fit)
        if n:
            open(f, 'w', encoding='utf-8', newline='').write(h2)
            print(f, n, flush=True)
