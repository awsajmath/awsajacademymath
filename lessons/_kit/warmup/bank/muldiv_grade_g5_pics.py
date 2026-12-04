"""Drawings for the Grade 5 Multiplication and Division lessons (bank/muldiv_grade_g5.py). Our own SVG code, in the
lessons' plain style (dark outline, flat colors, Andika labels at 22 px or more). Counted and read things carry data
attributes, so solve() can check what the picture really shows:
    data-val    a number shown in a box (machines, charts, lists, tables)
    data-dot    one dot of an array;  data-cube one cube of a layer;  data-part one bar part
Each drawing is about 260 to 480 units wide, with an aspect ratio near the cards' (about 1.5 to 5 wide to 1).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import svg  # noqa: E402

F = 'font-family="Andika, sans-serif"'
INK = '#222'
RED, YEL, BLU, GRN = '#d62828', '#f2c300', '#2f6fd1', '#3f9a4a'
LBLU, LGRN, LYEL, GRAY = '#dbe8f7', '#d6ecd0', '#fdf1c4', '#8a8a8a'


def _svg(w, h, body):
    return svg._svg(round(w), round(h), body)


def text(x, y, t, fs=26, w='700', anchor='middle', fill=INK, extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}"{extra}>{t}</text>'


def box(x, y, w, h, fill='white', rx=8, sw=2.5, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"{extra}/>'


def arrow(x1, x2, y):
    return (f'<line x1="{x1:.1f}" y1="{y}" x2="{x2 - 9:.1f}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
            f'<polygon points="{x2 - 11:.1f},{y - 7} {x2:.1f},{y} {x2 - 11:.1f},{y + 7}" fill="{INK}"/>')


def _w(t, per=15, lo=58): return max(lo, per * len(str(t)) + 26)


# ---------------------------------------------------------------- function machines and chains
def machine(vals, ops, fs=26):
    """vals: one more than ops; each a number string, '?' (to find) or None (no box: the ops sit side by side).
    ops: '× 6', '+ 15' ... drawn in blue machine boxes. Values carry data-val, ops data-op."""
    h, y0 = 64, 6
    cy = y0 + h / 2
    x, b, gap = 4, '', 30
    for i, v in enumerate(vals):
        if v is not None:
            w = _w(v)
            fill = LYEL if v == '?' else 'white'
            b += box(x, y0, w, h, fill, extra=f' data-val="{v}"') + text(x + w / 2, cy + 9, v, fs)
            x += w
            if i < len(ops): b += arrow(x + 3, x + gap - 3, cy); x += gap
        if i < len(ops):
            w = _w(ops[i], 14, 70)
            b += box(x, y0 - 4, w, h + 8, LBLU, rx=4, extra=f' data-op="{ops[i]}"') + text(x + w / 2, cy + 9, ops[i], fs)
            x += w
            b += arrow(x + 3, x + gap - 3, cy); x += gap
    return _svg(x + 4, h + 2 * y0 + 2, b)


# ---------------------------------------------------------------- place value chart (× and ÷ by 10, 100, 1,000)
PLACES = [(3, 'Th'), (2, 'H'), (1, 'T'), (0, 'O'), (-1, 't'), (-2, 'h'), (-3, 'th')]


def pv_chart(digits, cols, label, cw=46):
    """digits: {place: digit} of the number (place 0 = ones, -1 = tenths); cols: the places shown, greatest first.
    Two rows: the number, and an empty row for the answer. The ÷/× label sits at the left of the answer row."""
    lw, hh, rh = 74, 30, 46
    W = lw + len(cols) * cw + 6
    b = ''
    for i, p in enumerate(cols):
        x = lw + i * cw
        name = dict(PLACES)[p]
        b += f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{LBLU if p >= 0 else LGRN}" stroke="{INK}" stroke-width="2"/>'
        b += text(x + cw / 2, 2 + hh - 8, name, 21)
        for r in (0, 1):
            y = 2 + hh + r * rh
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="{"#f7f7f7" if r else "white"}" stroke="{INK}" stroke-width="2"/>'
        if p in digits:
            b += text(x + cw / 2, 2 + hh + rh - 12, digits[p], 30, extra=f' data-val="{p}:{digits[p]}"')
    if 0 in cols and -1 in cols:                                  # the decimal point on the line between O and t
        x = lw + cols.index(0) * cw + cw
        for r in (0, 1):
            b += f'<circle cx="{x}" cy="{2 + hh + r * rh + rh - 9}" r="4.5" fill="{INK}"/>'
    b += text(lw / 2, 2 + hh + rh + rh / 2 + 9, label, 23, fill=BLU)
    return _svg(W, 4 + hh + 2 * rh, b)


# ---------------------------------------------------------------- short division (the bus stop)
def bus(dividend, divisor, cell=40):
    """divisor, then the dividend's digits under the bracket; an empty row above for the answer."""
    ds = str(dividend)
    x0 = 12 + cell * (len(str(divisor)) * .7 + .7)
    y0 = 10 + cell
    b = text(x0 - 14, y0 + cell * .72, str(divisor), 30, anchor='end', extra=f' data-val="d:{divisor}"')
    for i, ch in enumerate(ds):
        x = x0 + 8 + i * cell
        b += f'<rect x="{x:.1f}" y="{y0 - cell:.1f}" width="{cell}" height="{cell}" fill="{LYEL}" stroke="#bbb" stroke-width="1.5"/>'
        b += text(x + cell / 2, y0 + cell * .72, ch, 30)
    b += f'<line x1="{x0}" y1="{y0 + 2}" x2="{x0 + 14 + len(ds) * cell:.1f}" y2="{y0 + 2}" stroke="{INK}" stroke-width="3.5"/>'
    b += f'<path d="M{x0},{y0 + 2} Q{x0 + 10},{y0 + cell * .55} {x0},{y0 + cell + 4}" fill="none" stroke="{INK}" stroke-width="3.5"/>'
    b = b.replace('<line', f'<line data-val="n:{dividend}"', 1)
    return _svg(x0 + 22 + len(ds) * cell, y0 + cell + 10, b)


# ---------------------------------------------------------------- lists of numbers (factors, multiples)
def lists(rows, cw=None, fs=25):
    """rows: [(label, [numbers])]; one row of number cells for each."""
    lw = max(len(l) for l, _ in rows) * 13 + 22
    cw = cw or max(46, max(len(str(n)) for _, ns in rows for n in ns) * 15 + 18)
    rh, b = 46, ''
    n = max(len(ns) for _, ns in rows)
    for r, (lab, ns) in enumerate(rows):
        y = 4 + r * (rh + 8)
        b += text(lw - 10, y + rh / 2 + 9, lab, 23, anchor='end')
        for i, v in enumerate(ns):
            x = lw + i * cw
            b += box(x, y, cw, rh, LBLU if r % 2 == 0 else LGRN, rx=0, sw=2, extra=f' data-val="{r}:{v}"') + text(x + cw / 2, y + rh / 2 + 9, f'{v:,}', fs)
    return _svg(lw + n * cw + 6, 8 + len(rows) * (rh + 8) - 8, b)


def multiples(d, k=9, per_row=5, cw=78):
    """the multiples of d, 1 × d to k × d: a small '× 3' over each multiple."""
    rh, b = 50, ''
    rows = (k + per_row - 1) // per_row
    for i in range(k):
        x, y = 4 + (i % per_row) * cw, 4 + (i // per_row) * (rh + 6)
        b += box(x, y, cw, rh, LBLU if i % 2 == 0 else 'white', rx=0, sw=2, extra=f' data-val="m:{(i + 1) * d}"')
        b += text(x + cw / 2, y + 16, f'{i + 1} × {d}', 15, '400', fill='#555') + text(x + cw / 2, y + 43, f'{(i + 1) * d:,}', 25)
    return _svg(8 + per_row * cw, 8 + rows * (rh + 6) - 6, b)


def table(heads, rows_vals, cw=60, fs=26):
    """a 2-row table: heads ('x', 'y'), rows_vals [[...], [...]] with '?' to find. Values carry data-val r:c:v."""
    lw, rh, b = 52, 48, ''
    n = len(rows_vals[0])
    for r in range(2):
        y = 4 + r * rh
        b += box(4, y, lw, rh, LBLU, rx=0, sw=2) + text(4 + lw / 2, y + rh / 2 + 9, heads[r], fs)
        for c in range(n):
            v = rows_vals[r][c]
            x = 4 + lw + c * cw
            b += box(x, y, cw, rh, LYEL if v == '?' else 'white', rx=0, sw=2, extra=f' data-val="{r}:{c}:{v}"')
            b += text(x + cw / 2, y + rh / 2 + 9, v, fs)
    return _svg(8 + lw + n * cw, 8 + 2 * rh, b)


# ---------------------------------------------------------------- arrays, squares, cube layers
def array(r, c, s=24, col=BLU, extra_col=0):
    """r rows of c dots (data-dot); extra_col more dots (red) in a short column at the right, so the columns are the
    groups of r and the red dots are the ones left over."""
    b = ''
    gap = 8 if extra_col else 0
    for i in range(r):
        for j in range(c):
            b += f'<circle data-dot="1" cx="{6 + s / 2 + j * s:.1f}" cy="{6 + s / 2 + i * s:.1f}" r="{s * .36:.1f}" fill="{col}" stroke="{INK}" stroke-width="1.3"/>'
    for i in range(extra_col):
        b += f'<circle data-dot="1" cx="{6 + gap + s / 2 + c * s:.1f}" cy="{6 + s / 2 + i * s:.1f}" r="{s * .36:.1f}" fill="{RED}" stroke="{INK}" stroke-width="1.3"/>'
    cols = c + (1 if extra_col else 0)
    return _svg(12 + gap + cols * s, 12 + r * s, b)


def layers(l, w, h, s=22, label=True):
    """a box built from cubes, as h layers of l × w squares side by side (data-cube), each labeled 'layer 1' ..."""
    gap, b = 24, ''
    lw = l * s
    top = 30 if label else 4
    for k in range(h):
        x0 = 6 + k * (lw + gap)
        if label: b += text(x0 + lw / 2, 22, f'layer {k + 1}', 18, '400', fill='#555')
        for i in range(w):
            for j in range(l):
                b += f'<rect data-cube="1" x="{x0 + j * s}" y="{top + i * s}" width="{s}" height="{s}" fill="{YEL if k % 2 == 0 else "#f6a96b"}" stroke="{INK}" stroke-width="1.6"/>'
    return _svg(12 + h * lw + (h - 1) * gap, top + w * s + 6, b)


# ---------------------------------------------------------------- bars and part-whole
def bar_times(a, k, name_a='A', name_b='B', u=56, fs=24):
    """two bars: name_a is 1 part of a; name_b is k parts of a (data-part)."""
    lw, h = 46, 44
    b = text(lw - 8, 4 + h / 2 + 8, name_a, fs, anchor='end') + box(lw, 4, u, h, LYEL, rx=0, sw=2) + text(lw + u / 2, 4 + h / 2 + 9, a, fs)
    y = 4 + h + 12
    b += text(lw - 8, y + h / 2 + 8, name_b, fs, anchor='end')
    for i in range(k):
        b += box(lw + i * u, y, u, h, LBLU, rx=0, sw=2, extra=' data-part="1"') + text(lw + i * u + u / 2, y + h / 2 + 9, a, fs)
    return _svg(lw + k * u + 6, y + h + 6, b)


def bar_known(n, k, total, u=64, fs=23):
    """k parts of n with the total marked over them, and 1 more part of n (dashed), for n × (k + 1)."""
    h, y = 44, 40
    b = ''
    for i in range(k):
        b += box(4 + i * u, y, u, h, LBLU, rx=0, sw=2, extra=' data-part="1"') + text(4 + i * u + u / 2, y + h / 2 + 8, n, fs)
    x = 4 + k * u
    b += f'<rect data-part="2" x="{x}" y="{y}" width="{u}" height="{h}" fill="{LYEL}" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>' + text(x + u / 2, y + h / 2 + 8, n, fs)
    b += (f'<path d="M6,{y - 6} L6,{y - 14} L{2 + k * u},{y - 14} L{2 + k * u},{y - 6}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
          + text(4 + k * u / 2, y - 20, f'{total:,}', fs, extra=f' data-val="t:{total}"'))
    return _svg(10 + (k + 1) * u, y + h + 6, b)


def bar_two_step(top_label, parts, W=330, fs=23):
    """a whole bar (top_label) over a bar split into parts [(label, width share)]."""
    h = 46
    b = box(4, 4, W, h, LBLU, rx=0, sw=2) + text(4 + W / 2, 4 + h / 2 + 8, top_label, fs)
    x = 4
    tot = sum(s for _, s in parts)
    for i, (lab, s) in enumerate(parts):
        w = W * min(.75, max(.25, s / tot)) if i == 0 else W - (x - 4)      # wide enough for its label
        b += box(x, 4 + h + 8, w, h, LYEL if lab == '?' else LGRN, rx=0, sw=2) + text(x + w / 2, 4 + h + 8 + h / 2 + 8, lab, fs)
        x += w
    return _svg(W + 8, 2 * h + 16, b)


def frac_bar(n, d, shade, W=330, fs=24):
    """a bar of n split into d equal parts, shade of them shaded; n labeled over the bar."""
    h, y = 46, 34
    b = f'<path d="M6,{y - 6} L6,{y - 14} L{2 + W},{y - 14} L{2 + W},{y - 6}" fill="none" stroke="{INK}" stroke-width="2.5"/>' + text(4 + W / 2, y - 18, n, fs, extra=f' data-val="n:{n}"')
    for i in range(d):
        x = 4 + W * i / d
        b += box(x, y, W / d, h, GRN if i < shade else 'white', rx=0, sw=2, extra=f' data-part="{1 if i < shade else 0}"')
    return _svg(W + 8, y + h + 6, b)


def part_whole(whole, a, b_, fs=26):
    """the whole in a box on top, two parts under it, joined by lines."""
    W, b, bh = 300, '', 44
    for i, (x, v) in enumerate(((W / 2, whole), (W * .25, a), (W * .75, b_))):
        y = 6 if i == 0 else 70
        w = _w(v)
        if i:
            b += f'<line x1="{W / 2}" y1="{6 + bh}" x2="{x}" y2="{y}" stroke="{INK}" stroke-width="2.5"/>'
        b += box(x - w / 2, y, w, bh, LYEL if i == 0 else LBLU, extra=f' data-val="{"w" if i == 0 else "p"}:{v}"') + text(x, y + 31, v, fs)
    return _svg(W, 120, b)


def rect_sides(l, w, unit='m', fs=24):
    """a rectangle with its length and width labeled (not to scale beyond 2:1)."""
    rw, rh = 200, 70
    return _svg(80 + rw + 12, 10 + rh + 40, box(80, 10, rw, rh, LGRN, rx=0)
                + text(80 + rw / 2, 10 + rh + 30, f'{l} {unit}', fs, extra=f' data-val="l:{l}"')
                + text(72, 10 + rh / 2 + 8, f'{w} {unit}', fs, anchor='end', extra=f' data-val="w:{w}"'))


def pairs(n, s=30):
    """n cubes in pairs: 2 rows; an odd one sits alone at the end (data-dot)."""
    b, cols = '', (n + 1) // 2
    for i in range(n):
        c, r = i // 2, i % 2
        b += f'<rect data-dot="1" x="{6 + c * (s + 8)}" y="{6 + r * (s + 4)}" width="{s}" height="{s}" fill="{RED if r == 0 else BLU}" stroke="{INK}" stroke-width="1.6"/>'
    return _svg(12 + cols * (s + 8) - 8, 12 + 2 * s + 4, b)


# ---------------------------------------------------------------- columns (add, subtract) and the grid method
def column(a, b_, op, cell=36, fs=28):
    """a over b_ in columns (ones under ones) with the sign, a line, and an empty answer row."""
    sa, sb = f'{a:,}', f'{b_:,}'
    n = max(len(sa), len(sb)) + 1
    W = 44 + n * cell * .8
    def row(s, y):
        out, x = '', W - 8
        for ch in reversed(s):
            if ch == ',':
                out += text(x + 2, y, ',', fs)
                continue
            out += text(x - cell * .32, y, ch, fs)
            x -= cell * .8
        return out
    b = row(sa, 34) + row(sb, 34 + cell) + text(18, 34 + cell, op, fs)
    b += f'<line x1="8" y1="{40 + cell}" x2="{W}" y2="{40 + cell}" stroke="{INK}" stroke-width="3"/>'
    b += f'<rect x="8" y="{46 + cell}" width="{W - 8}" height="{cell + 4}" fill="{LYEL}" stroke="#bbb" stroke-width="1.5"/>'
    return _svg(W + 6, 54 + 2 * cell + 4, f'<g data-val="a:{a}"><g data-val="b:{b_}">{b}</g></g>')


def grid(a_parts, b_parts, cw=76, rh=40, fs=24):
    """the grid method: × in the corner, a's parts across the top, b's parts down the side, empty cells."""
    b = box(4, 4, cw * .7, rh, LBLU, rx=0, sw=2) + text(4 + cw * .35, 4 + rh / 2 + 9, '×', fs)
    for i, p in enumerate(a_parts):
        x = 4 + cw * .7 + i * cw
        b += box(x, 4, cw, rh, LBLU, rx=0, sw=2, extra=f' data-val="a:{p}"') + text(x + cw / 2, 4 + rh / 2 + 9, f'{p:,}', fs)
    for j, q in enumerate(b_parts):
        y = 4 + rh + j * rh
        b += box(4, y, cw * .7, rh, LGRN, rx=0, sw=2, extra=f' data-val="b:{q}"') + text(4 + cw * .35, y + rh / 2 + 9, f'{q:,}', fs)
        for i in range(len(a_parts)):
            b += box(4 + cw * .7 + i * cw, y, cw, rh, 'white', rx=0, sw=2)
    return _svg(8 + cw * .7 + len(a_parts) * cw, 8 + rh * (1 + len(b_parts)), b)
