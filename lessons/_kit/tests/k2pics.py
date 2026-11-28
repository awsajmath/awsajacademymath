"""Small pictures for the K-G2 unit-test banks (same flat, ink-outlined look as tests/items.py)."""
import math
from tests.items import _svg, F, INK

RED, BLUE, YEL, GRN = "#d62828", "#2f86d6", "#f2c300", "#3a9d4a"


def _txt(x, y, t, fs=28, bold=True, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}"{" font-weight=\"700\"" if bold else ""} text-anchor="{anchor}">{t}</text>'


def mixed_cubes(cols, s=30, gap=6):
    """a row of cubes in the given colours (list of colour strings)."""
    b = ''.join(f'<rect x="{4 + i * (s + gap)}" y="4" width="{s}" height="{s}" fill="{c}" stroke="{INK}" stroke-width="2"/>'
                for i, c in enumerate(cols))
    return _svg(8 + len(cols) * (s + gap) - gap, s + 8, b)


def train(n, s=28, col=BLUE):
    """a cube train (joined cubes)."""
    b = ''.join(f'<rect x="{4 + i * s}" y="4" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="2"/>' for i in range(n))
    return _svg(8 + n * s, s + 8, b)


def trains(ns, s=26, col=BLUE, labels="ABCD"):
    """cube trains stacked, left-aligned, each with a letter."""
    b = ''
    for r, n in enumerate(ns):
        y = 4 + r * (s + 14)
        b += _txt(16, y + s * .8, labels[r], fs=24)
        b += ''.join(f'<rect x="{40 + i * s}" y="{y}" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="2"/>' for i in range(n))
    return _svg(48 + max(ns) * s, 8 + len(ns) * (s + 14) - 14, b)


def match_rows(top, bottom, r=15, gap=44, c1=RED, c2=BLUE):
    """two rows of counters lined up (one to one): is there one for each?"""
    b = ''
    for i in range(top):
        b += f'<circle cx="{8 + r + i * gap}" cy="{6 + r}" r="{r}" fill="{c1}" stroke="{INK}" stroke-width="2"/>'
    for i in range(bottom):
        b += f'<rect x="{8 + i * gap}" y="{6 + 2 * r + 30}" width="{2 * r}" height="{2 * r}" fill="{c2}" stroke="{INK}" stroke-width="2"/>'
    n = max(top, bottom)
    return _svg(16 + 2 * r + (n - 1) * gap, 12 + 4 * r + 30, b)


def scatter(n, r=14, color=RED, w=260, h=120, seed=3):
    """n counters scattered (not in rows): count them."""
    import random
    rnd = random.Random(seed * 31 + n)
    pts = []
    tries = 0
    while len(pts) < n and tries < 5000:
        tries += 1
        x, y = rnd.uniform(r + 4, w - r - 4), rnd.uniform(r + 4, h - r - 4)
        if all((x - a) ** 2 + (y - c) ** 2 > (2 * r + 8) ** 2 for a, c in pts):
            pts.append((x, y))
    b = ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="2"/>' for x, y in pts)
    return _svg(w, h, b)


# ------------------------------------------------------------------ shapes
def _poly(cx, cy, R, k, rot=-90):
    return ' '.join(f'{cx + R * math.cos(math.radians(rot + 360 * i / k)):.1f},{cy + R * math.sin(math.radians(rot + 360 * i / k)):.1f}'
                    for i in range(k))


def shape(kind, s=70, fill="#fdeebd"):
    """one 2-D shape about s wide: circle, square, rectangle, triangle, hexagon, pentagon, oval, rhombus, octagon, semicircle."""
    st = f'fill="{fill}" stroke="{INK}" stroke-width="3"'
    c = s / 2 + 4
    if kind == 'circle': body, w, h = f'<circle cx="{c}" cy="{c}" r="{s / 2}" {st}/>', s + 8, s + 8
    elif kind == 'oval': body, w, h = f'<ellipse cx="{c}" cy="{s * .32 + 4}" rx="{s / 2}" ry="{s * .32}" {st}/>', s + 8, s * .64 + 8
    elif kind == 'square': body, w, h = f'<rect x="4" y="4" width="{s}" height="{s}" {st}/>', s + 8, s + 8
    elif kind == 'rectangle': body, w, h = f'<rect x="4" y="4" width="{s * 1.5}" height="{s * .7}" {st}/>', s * 1.5 + 8, s * .7 + 8
    elif kind == 'triangle': body, w, h = f'<polygon points="4,{s * .9 + 4} {s + 4},{s * .9 + 4} {c},4" {st}/>', s + 8, s * .9 + 8
    elif kind == 'rhombus': body, w, h = f'<polygon points="{c},4 {s + 4},{c} {c},{s + 4} 4,{c}" {st}/>', s + 8, s + 8
    elif kind == 'semicircle': body, w, h = f'<path d="M4,{s / 2 + 4} A{s / 2},{s / 2} 0 0 1 {s + 4},{s / 2 + 4} Z" {st}/>', s + 8, s / 2 + 8
    else:
        k = {'pentagon': 5, 'hexagon': 6, 'octagon': 8}[kind]
        body, w, h = f'<polygon points="{_poly(c, c, s / 2, k, -90 if k != 8 else -67.5)}" {st}/>', s + 8, s + 8
    return _svg(w, h, body)


def shapes_row(kinds, s=64, gap=26, fill="#fdeebd"):
    """shapes side by side, bottoms lined up."""
    import re
    parts, x, H = '', 4, 0
    sv = [shape(k, s, fill) for k in kinds]
    dims = [(float(re.search(r'width="([\d.]+)"', q).group(1)), float(re.search(r'height="([\d.]+)"', q).group(1))) for q in sv]
    H = max(h for _, h in dims)
    for q, (w, h) in zip(sv, dims):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', q)
        parts += f'<svg x="{x}" y="{H - h}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
        x += w + gap
    return _svg(x - gap + 4, H, parts)


def solid(kind, s=70):
    """a 3-D shape drawn simply: cube, cuboid, sphere, cylinder, cone, pyramid."""
    st = f'stroke="{INK}" stroke-width="2.6"'
    if kind == 'sphere':
        b = (f'<circle cx="{s / 2 + 4}" cy="{s / 2 + 4}" r="{s / 2}" fill="#bfe0f5" {st}/>'
             f'<ellipse cx="{s / 2 + 4}" cy="{s / 2 + 4}" rx="{s / 2}" ry="{s / 7}" fill="none" stroke="{INK}" stroke-width="1.4" stroke-dasharray="5 4"/>')
        return _svg(s + 8, s + 8, b)
    if kind == 'cylinder':
        rx, ry, h = s * .4, s * .14, s * .9
        cx = rx + 4
        b = (f'<path d="M4,{ry + 4} V{ry + 4 + h} A{rx},{ry} 0 0 0 {2 * rx + 4},{ry + 4 + h} V{ry + 4}" fill="#f8cfca" {st}/>'
             f'<ellipse cx="{cx}" cy="{ry + 4}" rx="{rx}" ry="{ry}" fill="#fbe3e0" {st}/>')
        return _svg(2 * rx + 8, 2 * ry + h + 8, b)
    if kind == 'cone':
        rx, ry, h = s * .4, s * .14, s
        b = (f'<path d="M4,{h + 4} L{rx + 4},4 L{2 * rx + 4},{h + 4} A{rx},{ry} 0 0 1 4,{h + 4} Z" fill="#fdeebd" {st}/>'
             f'<path d="M4,{h + 4} A{rx},{ry} 0 0 0 {2 * rx + 4},{h + 4}" fill="none" stroke="{INK}" stroke-width="1.4" stroke-dasharray="5 4"/>')
        return _svg(2 * rx + 8, h + ry + 8, b)
    if kind == 'pyramid':
        b = (f'<polygon points="4,{s * .85 + 4} {s * .7 + 4},{s + 4} {s * .45 + 4},4" fill="#fdeebd" {st}/>'
             f'<polygon points="{s * .7 + 4},{s + 4} {s + 4},{s * .8 + 4} {s * .45 + 4},4" fill="#f1d98a" {st}/>')
        return _svg(s + 8, s + 8, b)
    w = s * (1.5 if kind == 'cuboid' else 1)
    d = s * .3
    b = (f'<rect x="4" y="{d + 4}" width="{w}" height="{s}" fill="#d6ecd0" {st}/>'
         f'<polygon points="4,{d + 4} {d + 4},4 {w + d + 4},4 {w + 4},{d + 4}" fill="#e8f5e3" {st}/>'
         f'<polygon points="{w + 4},{d + 4} {w + d + 4},4 {w + d + 4},{s + 4} {w + 4},{s + d + 4}" fill="#b9dcb0" {st}/>')
    return _svg(w + d + 8, s + d + 8, b)


# ------------------------------------------------------------------ measures, data
def bars(lengths, unit=28, h=22, labels="ABCD", cols=(RED, BLUE, GRN, YEL)):
    """strips (ribbons, pencils) left-aligned, with a letter each: which is longer / shorter?"""
    b = ''
    for r, L in enumerate(lengths):
        y = 4 + r * (h + 16)
        b += _txt(16, y + h * .8, labels[r], fs=24)
        b += f'<rect x="40" y="{y}" width="{L * unit}" height="{h}" rx="6" fill="{cols[r % 4]}" stroke="{INK}" stroke-width="2"/>'
    return _svg(48 + max(lengths) * unit, 8 + len(lengths) * (h + 16) - 16, b)


def towers(heights, s=22, gap=40, labels="ABCD", col=BLUE):
    """cube towers standing on one line, each with a letter: which is taller?"""
    H = max(heights) * s
    b = ''
    for i, n in enumerate(heights):
        x = 6 + i * (s + gap)
        for k in range(n):
            b += f'<rect x="{x}" y="{4 + H - (k + 1) * s}" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
        b += _txt(x + s / 2, H + 32, labels[i], fs=24)
    return _svg(12 + len(heights) * (s + gap) - gap, H + 40, b)


def measured(n, unit=34, h=20, col=RED, cube=BLUE):
    """a strip with n cubes under it (measure the length in cubes)."""
    b = f'<rect x="4" y="4" width="{n * unit}" height="{h}" rx="6" fill="{col}" stroke="{INK}" stroke-width="2"/>'
    b += ''.join(f'<rect x="{4 + i * unit}" y="{h + 12}" width="{unit}" height="{unit}" fill="{cube}" stroke="{INK}" stroke-width="2"/>' for i in range(n))
    return _svg(8 + n * unit, h + unit + 16, b)


def ruler_strip(n, unit=40, h=20, col=RED, label="cm"):
    """a strip lying on a ruler from 0 to n (+2) units: read the length."""
    m = n + 2
    b = f'<rect x="20" y="4" width="{n * unit}" height="{h}" rx="5" fill="{col}" stroke="{INK}" stroke-width="2"/>'
    y = h + 10
    b += f'<rect x="10" y="{y}" width="{m * unit + 20}" height="46" fill="#fdf6d8" stroke="{INK}" stroke-width="2"/>'
    for i in range(m + 1):
        x = 20 + i * unit
        b += f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 16}" stroke="{INK}" stroke-width="2"/>' + _txt(x, y + 38, i, fs=18, bold=False)
    b += _txt(m * unit + 4, y + 38, label, fs=14, bold=False, anchor="end") if False else ''
    return _svg(m * unit + 36, y + 50, b)


def tally(n, h=40):
    """tally marks for n (groups of 5 with a gate)."""
    b, x = '', 6
    for g in range(0, n, 5):
        k = min(5, n - g)
        x0 = x
        for i in range(min(k, 4)):
            b += f'<line x1="{x}" y1="4" x2="{x}" y2="{h}" stroke="{INK}" stroke-width="3"/>'
            x += 12
        if k == 5:
            b += f'<line x1="{x0 - 6}" y1="{h - 4}" x2="{x - 2}" y2="8" stroke="{INK}" stroke-width="3"/>'
        x += 16
    return _svg(x, h + 6, b)


def table(rows, head=None, cw=(150, 130), rh=46, fs=24, cell=None):
    """a simple table: rows = [(label, content_svg_or_text), ...]."""
    import re
    b, y = '', 4
    allr = ([head] if head else []) + rows
    W = sum(cw)
    for r, row in enumerate(allr):
        x = 4
        for c, v in enumerate(row):
            fill = "#eef3fb" if (head and r == 0) else "white"
            b += f'<rect x="{x}" y="{y}" width="{cw[c]}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
            if isinstance(v, str) and v.startswith('<svg'):
                w = float(re.search(r'width="([\d.]+)"', v).group(1)); hh = float(re.search(r'height="([\d.]+)"', v).group(1))
                sc = min(1, (rh - 8) / hh, (cw[c] - 10) / w)
                inner = re.sub(r'^<svg[^>]*>|</svg>$', '', v)
                b += f'<svg x="{x + 6}" y="{y + (rh - hh * sc) / 2:.1f}" width="{w * sc:.1f}" height="{hh * sc:.1f}" viewBox="0 0 {w} {hh}">{inner}</svg>'
            else:
                b += _txt(x + cw[c] / 2, y + rh / 2 + fs * .36, v, fs=fs, bold=(head and r == 0))
            x += cw[c]
        y += rh
    return _svg(W + 8, y + 4, b)


def pictogram(rows, sym=RED, r=13, gap=32, lw=110, fs=22):
    """a pictogram: rows = [(label, count)], one circle per item."""
    b = ''
    for i, (lab, n) in enumerate(rows):
        y = 6 + i * (2 * r + 16)
        b += _txt(6, y + r + fs * .36, lab, fs=fs, anchor="start")
        for k in range(n):
            b += f'<circle cx="{lw + r + k * gap}" cy="{y + r}" r="{r}" fill="{sym}" stroke="{INK}" stroke-width="2"/>'
    mx = max(n for _, n in rows)
    return _svg(lw + 2 * r + (mx - 1) * gap + 10, 12 + len(rows) * (2 * r + 16) - 16, b)


def bar_chart(rows, top=10, step=2, ch=26, bw=46, gap=26, fs=20):
    """a block chart / bar chart: rows = [(label, value)], y-axis 0..top."""
    lw = 34
    H = 190
    u = H / top
    b = ''
    x0, y0 = lw + 6, H + 8
    for v in range(0, top + 1, step):
        y = y0 - v * u
        b += f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + len(rows) * (bw + gap) + gap}" y2="{y:.1f}" stroke="#bbb" stroke-width="1"/>'
        b += _txt(x0 - 6, y + fs * .36, v, fs=fs - 2, bold=False, anchor="end")
    for i, (lab, val) in enumerate(rows):
        x = x0 + gap + i * (bw + gap)
        b += f'<rect x="{x}" y="{y0 - val * u:.1f}" width="{bw}" height="{val * u:.1f}" fill="{BLUE}" stroke="{INK}" stroke-width="2"/>'
        b += _txt(x + bw / 2, y0 + fs + 6, lab, fs=fs, bold=False)
    b += f'<line x1="{x0}" y1="8" x2="{x0}" y2="{y0}" stroke="{INK}" stroke-width="2.5"/><line x1="{x0}" y1="{y0}" x2="{x0 + len(rows) * (bw + gap) + gap}" y2="{y0}" stroke="{INK}" stroke-width="2.5"/>'
    return _svg(x0 + len(rows) * (bw + gap) + gap + 6, y0 + fs + 14, b)


# ------------------------------------------------------------------ fractions of shapes
def parts(kind, n, shaded, s=110, col="#f2c300"):
    """a rectangle (strips), circle (sectors) or square (quarters grid) cut into n equal parts, `shaded` shaded."""
    st = f'stroke="{INK}" stroke-width="2.6"'
    b = ''
    if kind == 'circle':
        c, R = s / 2 + 4, s / 2
        for i in range(n):
            a0, a1 = math.radians(-90 + 360 * i / n), math.radians(-90 + 360 * (i + 1) / n)
            x0, y0, x1, y1 = c + R * math.cos(a0), c + R * math.sin(a0), c + R * math.cos(a1), c + R * math.sin(a1)
            fill = col if i < shaded else "white"
            b += f'<path d="M{c},{c} L{x0:.1f},{y0:.1f} A{R},{R} 0 0 1 {x1:.1f},{y1:.1f} Z" fill="{fill}" {st}/>'
        return _svg(s + 8, s + 8, b)
    if kind == 'unequal':   # a rectangle cut into n UNEQUAL parts
        ws = [s * 1.4 * w for w in ([.2, .8] if n == 2 else [.15, .25, .6] if n == 3 else [.1, .2, .3, .4])]
        x = 4
        for i, w in enumerate(ws):
            b += f'<rect x="{x:.1f}" y="4" width="{w:.1f}" height="{s * .6}" fill="{col if i < shaded else "white"}" {st}/>'
            x += w
        return _svg(s * 1.4 + 8, s * .6 + 8, b)
    if kind == 'grid':      # square in 4 (2 x 2)
        h = s / 2
        for i in range(4):
            r, c = divmod(i, 2)
            b += f'<rect x="{4 + c * h}" y="{4 + r * h}" width="{h}" height="{h}" fill="{col if i < shaded else "white"}" {st}/>'
        return _svg(s + 8, s + 8, b)
    w = s * 1.4 / n
    for i in range(n):
        b += f'<rect x="{4 + i * w:.1f}" y="4" width="{w:.1f}" height="{s * .6}" fill="{col if i < shaded else "white"}" {st}/>'
    return _svg(s * 1.4 + 8, s * .6 + 8, b)


def groups(n_groups, each, r=11, gap=27, color=RED):
    """equal groups: n_groups rings, each holding `each` counters."""
    per = min(each, 3)
    rows = (each + per - 1) // per
    gw, gh = per * gap + 14, rows * gap + 14
    b = ''
    for g in range(n_groups):
        x0 = 4 + g * (gw + 14)
        b += f'<rect x="{x0}" y="4" width="{gw}" height="{gh}" rx="16" fill="none" stroke="{INK}" stroke-width="2.4"/>'
        for k in range(each):
            rr, c = divmod(k, per)
            b += f'<circle cx="{x0 + 7 + gap / 2 + c * gap}" cy="{4 + 7 + gap / 2 + rr * gap}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="1.6"/>'
    return _svg(8 + n_groups * (gw + 14) - 14, gh + 8, b)


def colsum(a, op, b, fs=46):
    """a sum written in a column (the answer goes in the box under it)."""
    w = fs * .62
    da, db = str(a), str(b)
    n = max(len(da), len(db))
    W = (n + 1.6) * w + 12
    xr = W - 8
    b_ = _txt(xr, fs + 4, da, fs=fs, anchor="end") + _txt(xr, 2 * fs + 12, db, fs=fs, anchor="end")
    b_ += _txt(10, 2 * fs + 12, op, fs=fs, anchor="start")
    b_ += f'<line x1="6" y1="{2 * fs + 26}" x2="{W - 4}" y2="{2 * fs + 26}" stroke="{INK}" stroke-width="3.5"/>'
    return _svg(W, 2 * fs + 32, b_)


def crossed(n, k, per_row=5, r=15, gap=40, color=RED):
    """n counters, the last k crossed out (take away)."""
    rows = (n + per_row - 1) // per_row
    b = ''
    for i in range(n):
        rr, c = divmod(i, per_row)
        cx, cy = 6 + r + c * gap, 6 + r + rr * gap
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="2"/>'
        if i >= n - k:
            d = r + 3
            b += (f'<line x1="{cx - d}" y1="{cy - d}" x2="{cx + d}" y2="{cy + d}" stroke="{INK}" stroke-width="3.5"/>'
                  f'<line x1="{cx - d}" y1="{cy + d}" x2="{cx + d}" y2="{cy - d}" stroke="{INK}" stroke-width="3.5"/>')
    return _svg(12 + 2 * r + (min(n, per_row) - 1) * gap, 12 + 2 * r + (rows - 1) * gap, b)


def two_colour(a, b_, per_row=10, r=14, gap=34, c1=RED, c2=YEL):
    """a counters of one colour then b_ of another, in a row (parts of a whole)."""
    n = a + b_
    rows = (n + per_row - 1) // per_row
    b = ''
    for i in range(n):
        rr, c = divmod(i, per_row)
        b += f'<circle cx="{6 + r + c * gap}" cy="{6 + r + rr * gap}" r="{r}" fill="{c1 if i < a else c2}" stroke="{INK}" stroke-width="2"/>'
    return _svg(12 + 2 * r + (min(n, per_row) - 1) * gap, 12 + 2 * r + (rows - 1) * gap, b)


def pw(whole, a, b, r=22):
    """a part-whole model (whole on top); use '' or '?' for the missing number."""
    W = 6 * r + 40
    cx = W / 2
    yt, yb = r + 4, 3 * r + 40
    xa, xb = r + 6, W - r - 6
    s = f'stroke="{INK}" stroke-width="2.6"'
    o = f'<line x1="{cx}" y1="{yt}" x2="{xa}" y2="{yb}" {s}/><line x1="{cx}" y1="{yt}" x2="{xb}" y2="{yb}" {s}/>'
    for (x, y, v) in ((cx, yt, whole), (xa, yb, a), (xb, yb, b)):
        o += f'<circle cx="{x}" cy="{y}" r="{r}" fill="white" {s}/>' + _txt(x, y + r * .36, v, fs=r)
    return _svg(W, yb + r + 6, o)


def _obj(kind, cx, cy, s):
    """a small object drawn from the shape kit (centred)."""
    import re
    q = shape(kind, s) if kind not in ('cube', 'cuboid', 'sphere', 'cylinder', 'cone', 'pyramid') else solid(kind, s)
    w = float(re.search(r'width="([\d.]+)"', q).group(1)); h = float(re.search(r'height="([\d.]+)"', q).group(1))
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', q)
    return f'<svg x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'


def balance(left, right, tilt=0, s=64):
    """a balance scale: left / right = (kind, label) or a number of cubes; tilt = -1 left side down, 1 right down, 0 level."""
    W, H = 360, 190
    cx, py = W / 2, 70
    d = -22 * tilt   # tilt -1: left side down (yl larger)
    yl, yr = py + d, py - d
    b = (f'<polygon points="{cx - 26},{H - 6} {cx + 26},{H - 6} {cx},{py + 8}" fill="#9aa7b4" stroke="{INK}" stroke-width="2.4"/>'
         f'<line x1="{cx - 130}" y1="{yl}" x2="{cx + 130}" y2="{yr}" stroke="{INK}" stroke-width="5"/>')
    for x, y, it in ((cx - 130, yl, left), (cx + 130, yr, right)):
        b += f'<path d="M{x - 52},{y + 34} L{x + 52},{y + 34}" stroke="{INK}" stroke-width="4"/>'
        b += f'<line x1="{x}" y1="{y}" x2="{x - 44}" y2="{y + 34}" stroke="{INK}" stroke-width="1.5"/><line x1="{x}" y1="{y}" x2="{x + 44}" y2="{y + 34}" stroke="{INK}" stroke-width="1.5"/>'
        if isinstance(it, int):
            for k in range(it):
                r_, c_ = divmod(k, 4)
                b += f'<rect x="{x - 46 + c_ * 23}" y="{y + 12 - r_ * 22}" width="22" height="22" fill="{BLUE}" stroke="{INK}" stroke-width="1.6"/>'
        else:
            b += _obj(it, x, y + 34 - s / 2 - 2, s)
    return _svg(W, H, b)


def glass(level, w=70, h=110, col="#7fc3ee"):
    """a glass with water up to `level` (0..1)."""
    b = ''
    if level > 0:
        wh = (h - 8) * level
        b += f'<rect x="8" y="{h - wh:.1f}" width="{w - 8}" height="{wh:.1f}" fill="{col}"/>'
    b += f'<path d="M4,4 L8,{h + 4} L{w},{h + 4} L{w + 4},4" fill="none" stroke="{INK}" stroke-width="3.2"/>'
    return _svg(w + 8, h + 8, b)


def glasses(levels, labels="ABCD"):
    import re
    return labeled_row([glass(l) for l in levels], labels)


def labeled_row(svgs, labels="ABCD", gap=40, fs=28):
    from tests.items import labeled
    return labeled(*zip(labels, svgs), gap=gap, fs=fs)


def place(items, cols=5, rows=1, cell=74, grid=True):
    """shapes on a grid: items = [(kind, col, row)] (0-based)."""
    b = ''
    if grid:
        for r in range(rows):
            for c in range(cols):
                b += f'<rect x="{4 + c * cell}" y="{4 + r * cell}" width="{cell}" height="{cell}" fill="white" stroke="#9aa7b4" stroke-width="2" data-cell="0"/>'
    for kind, c, r in items:
        b += _obj(kind, 4 + c * cell + cell / 2, 4 + r * cell + cell / 2, cell * .62)
    return _svg(8 + cols * cell, 8 + rows * cell, b)


def arrow_turn(a0, a1, s=90):
    """two arrows: before (pointing a0 degrees, 0 = up) -> after (a1)."""
    def arr(cx, cy, a):
        r = math.radians(a)
        dx, dy = math.sin(r), -math.cos(r)
        x2, y2 = cx + dx * s * .4, cy + dy * s * .4
        x1, y1 = cx - dx * s * .3, cy - dy * s * .3
        px, py = -dy, dx
        hd = f'{x2 + dx * 12:.1f},{y2 + dy * 12:.1f} {x2 + px * 12:.1f},{y2 + py * 12:.1f} {x2 - px * 12:.1f},{y2 - py * 12:.1f}'
        return (f'<circle cx="{cx}" cy="{cy}" r="{s / 2}" fill="#f4f7fb" stroke="#9aa7b4" stroke-width="2"/>'
                f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{RED}" stroke-width="7"/><polygon points="{hd}" fill="{RED}"/>')
    b = arr(4 + s / 2, 4 + s / 2, a0) + arr(4 + s * 1.5 + 70, 4 + s / 2, a1)
    b += f'<line x1="{s + 18}" y1="{4 + s / 2}" x2="{s + 56}" y2="{4 + s / 2}" stroke="{INK}" stroke-width="3"/><polygon points="{s + 66},{4 + s / 2} {s + 52},{s / 2 - 4} {s + 52},{s / 2 + 12}" fill="{INK}"/>'
    return _svg(2 * s + 80, s + 8, b)


def ordinal_row(kinds, s=64, gap=22):
    """shapes in a line with 'start' and an arrow under the first one (count from the left)."""
    import re
    row = shapes_row(kinds, s=s, gap=gap)
    w = float(re.search(r'width="([\d.]+)"', row).group(1)); h = float(re.search(r'height="([\d.]+)"', row).group(1))
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', row)
    b = f'<svg x="0" y="0" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
    y = h + 34
    b += _txt(8, y + 30, "start", fs=30, anchor="start")
    b += f'<line x1="{s / 2 + 4}" y1="{y - 4}" x2="{s / 2 + 4}" y2="{h + 6}" stroke="{RED}" stroke-width="4"/><polygon points="{s / 2 - 6},{h + 16} {s / 2 + 14},{h + 16} {s / 2 + 4},{h + 2}" fill="{RED}"/>'
    return _svg(w, y + 40, b)


def arrows_row(angles, s=70, gap=20):
    """arrows in a row, each turned (0 = up, 90 = right ...)."""
    b = ''
    for i, a in enumerate(angles):
        cx, cy = 4 + s / 2 + i * (s + gap), 4 + s / 2
        r = math.radians(a); dx, dy = math.sin(r), -math.cos(r); px, py = -dy, dx
        x2, y2 = cx + dx * s * .3, cy + dy * s * .3
        b += (f'<rect x="{cx - s / 2}" y="{cy - s / 2}" width="{s}" height="{s}" fill="white" stroke="#9aa7b4" stroke-width="2" data-cell="0"/>'
              f'<line x1="{cx - dx * s * .35:.1f}" y1="{cy - dy * s * .35:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{RED}" stroke-width="7"/>'
              f'<polygon points="{x2 + dx * 12:.1f},{y2 + dy * 12:.1f} {x2 + px * 12:.1f},{y2 + py * 12:.1f} {x2 - px * 12:.1f},{y2 - py * 12:.1f}" fill="{RED}"/>')
    return _svg(8 + len(angles) * (s + gap) - gap, s + 8, b)


def split_square(s=110, diag=True):
    """a square cut along a diagonal (2 triangles)."""
    b = f'<rect x="4" y="4" width="{s}" height="{s}" fill="#fdeebd" stroke="{INK}" stroke-width="3"/>'
    b += f'<line x1="4" y1="4" x2="{s + 4}" y2="{s + 4}" stroke="{INK}" stroke-width="3"/>'
    return _svg(s + 8, s + 8, b)


def clock4(h, m, r=80):
    """a clock face with 12 ticks, the numbers 12, 3, 6 and 9 only, and the hands (hour hand moves with the minutes)."""
    c = r + 6
    b = f'<circle cx="{c}" cy="{c}" r="{r}" fill="white" stroke="{INK}" stroke-width="4"/>'
    for i in range(12):
        a = math.radians(i * 30)
        x1, y1, x2, y2 = c + math.sin(a) * r * .86, c - math.cos(a) * r * .86, c + math.sin(a) * r * .97, c - math.cos(a) * r * .97
        b += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="3"/>'
    for n in (12, 3, 6, 9):
        a = math.radians(n * 30)
        b += _txt(c + math.sin(a) * r * .68, c - math.cos(a) * r * .68 + r * .1, n, fs=r * .26)
    ha = math.radians((h % 12) * 30 + m * .5); ma = math.radians(m * 6)
    b += f'<line x1="{c}" y1="{c}" x2="{c + math.sin(ha) * r * .5:.1f}" y2="{c - math.cos(ha) * r * .5:.1f}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    b += f'<line x1="{c}" y1="{c}" x2="{c + math.sin(ma) * r * .8:.1f}" y2="{c - math.cos(ma) * r * .8:.1f}" stroke="{RED}" stroke-width="4.5" stroke-linecap="round"/>'
    b += f'<circle cx="{c}" cy="{c}" r="5" fill="{INK}"/>'
    return _svg(2 * c, 2 * c, b)


def ruler(n, minor=False, unit=44, label_to=None, col=RED, word=None):
    """a strip n units long (n may be a decimal: 4.6 = 4 cm 6 mm) lying on a ruler numbered 0..label_to;
    minor=True adds 10 small ticks per unit (millimeters)."""
    m = label_to if label_to is not None else min(10, int(n) + 2)
    h = 20
    b = f'<rect x="20" y="4" width="{n * unit:.1f}" height="{h}" rx="5" fill="{col}" stroke="{INK}" stroke-width="2"/>'
    y = h + 10
    b += f'<rect x="10" y="{y}" width="{m * unit + 20}" height="50" fill="#fdf6d8" stroke="{INK}" stroke-width="2"/>'
    for i in range(m + 1):
        x = 20 + i * unit
        b += f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 18}" stroke="{INK}" stroke-width="2.2"/>' + _txt(x, y + 40, i, fs=19, bold=False)
        if minor and i < m:
            for k in range(1, 10):
                xx = x + k * unit / 10
                b += f'<line x1="{xx:.1f}" y1="{y}" x2="{xx:.1f}" y2="{y + (12 if k == 5 else 8)}" stroke="{INK}" stroke-width="1"/>'
    if word: b += _txt(m * unit + 8, y + 40, word, fs=15, bold=False, anchor="end")
    return _svg(m * unit + 36, y + 54, b)


def line_plot(values, lo, hi, unit=56, fs=20):
    """a line plot: an X above the number line for each value."""
    from collections import Counter
    cnt = Counter(values)
    top = max(cnt.values())
    y0 = 10 + top * 26
    b = f'<line x1="10" y1="{y0}" x2="{(hi - lo) * unit + 50}" y2="{y0}" stroke="{INK}" stroke-width="2.5"/>'
    for v in range(lo, hi + 1):
        x = 30 + (v - lo) * unit
        b += f'<line x1="{x}" y1="{y0 - 6}" x2="{x}" y2="{y0 + 6}" stroke="{INK}" stroke-width="2"/>' + _txt(x, y0 + 28, v, fs=fs, bold=False)
        for k in range(cnt.get(v, 0)):
            b += _txt(x, y0 - 8 - k * 26, "X", fs=24)
    return _svg((hi - lo) * unit + 60, y0 + 36, b)


def money(items, fs=20):
    """notes and coins: items = [('QR', 5), ('dh', 50), ...]; notes are green rectangles, coins grey circles."""
    b, x = '', 4
    for kind, v in items:
        if kind == 'QR':
            b += (f'<rect x="{x}" y="4" width="96" height="50" rx="5" fill="#cfe8c8" stroke="{INK}" stroke-width="2"/>'
                  f'<rect x="{x + 6}" y="10" width="84" height="38" rx="3" fill="none" stroke="#5c8a52" stroke-width="1.2"/>' + _txt(x + 48, 37, f"QR {v}", fs=fs))
            x += 106
        else:
            b += f'<circle cx="{x + 27}" cy="29" r="26" fill="#e6e2d6" stroke="{INK}" stroke-width="2"/>' + _txt(x + 27, 30, v, fs=fs) + _txt(x + 27, 46, "dh", fs=13, bold=False)
            x += 62
    return _svg(x, 58, b)
