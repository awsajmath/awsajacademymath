"""Shared helpers for year batch yb71 (K W06: estimate on a number line to 20; G4 W38: compare calculations, compare
volume, find the difference; G5 W37: nets of 3D shapes, pie charts with percentages; G5 W38: consolidation of
arithmetic, problem solving across strands, end-of-year investigation projects, reasoning tasks).
Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb67 / yb66 note and sheet helpers and adds big, plain pictures: a number line with a paint spill on it,
two number lines stacked (0 to 10 above 10 to 20), solids built from unit cubes (yb54), nets drawn on a square grid
(cube, cuboid, triangular prism, square-based pyramid, tetrahedron, and shapes that are NOT nets), 3D solids (g1 shapes),
pie charts with percentage labels and a key, a thermometer pair, and a "compare" row (2 calculations with a circle
between). Every picture uses svg._svg."""
import math
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices, cq,  # noqa: F401
                        raw_row, lettered_row, place, nc, W, T, INK, RED, YEL, GRN, BLU, tf_rows, vis, svgw, _lab, _wh,
                        FILL, GREY, GRIDC, BLUE_L, ORANGE, num, nline, xcubes, ebar, MINUS, mbar)
from defs._yb66 import therm, therms  # noqa: F401
from defs._yb54 import solid as csolid, cuboid, iso_dots, layers  # noqa: F401
from defs._g1_shapes import solid as shape3d  # noqa: F401

PALE = "#fff8e1"
GREEN_L = "#cdeccb"
TEAL = "#5fbfbf"
PIE_COLS = ["#7fb6e8", "#f6c85f", "#8fd18a", "#f08a7e", "#c3a3e6", "#f7a35c"]


# ---------------------------------------------------------------- K: number lines to 20
def kline(lo, hi, step=1, label_list=None, w=680, fs=34, **k):
    """a big K number line; label_list = the numbers written under the line (default: the 2 ends)."""
    return nline(lo, hi, step, w=w, fs=fs, label_list=label_list if label_list is not None else [lo, hi], **k)


def kdraw(lo, hi, step=1, label_list=None, w=680, fs=34, room=72, **k):
    """a K number line with room above it to draw an arrow (students write on it)."""
    return nc(kline(lo, hi, step, label_list, w=w, fs=fs, top=room, **k))


def spill(lo, hi, a, b, step=None, w=680, fs=34, label_list=None):
    """a number line with a paint spill covering the line from a to b (the number is hidden under the paint)."""
    step = step or (hi - lo)
    s = kline(lo, hi, step, label_list, w=w, fs=fs, top=90)
    edge = max(34, max(len(num(lo)), len(num(hi))) * fs * 0.3 + 10)
    x0, x1 = edge, w - edge
    X = lambda v: x0 + (v - lo) * (x1 - x0) / (hi - lo)
    xa, xb, y = X(a), X(b), 90
    cx, rx = (xa + xb) / 2, (xb - xa) / 2
    blob = (f'<path d="M{xa:.1f},{y} C{xa:.1f},{y - 60} {cx - rx * 0.3:.1f},{y - 70} {cx:.1f},{y - 52} '
            f'C{cx + rx * 0.4:.1f},{y - 76} {xb:.1f},{y - 58} {xb:.1f},{y - 4} C{xb + 8:.1f},{y + 40} {cx + rx * 0.3:.1f},{y + 44} '
            f'{cx:.1f},{y + 30} C{cx - rx * 0.4:.1f},{y + 48} {xa - 8:.1f},{y + 40} {xa:.1f},{y} Z" fill="{TEAL}" stroke="#2f8f8f" '
            f'stroke-width="2" data-cell="0"/>')
    return s[:s.rindex('</svg>')] + blob + '</svg>'


def stack2(top, bottom, gap=26):
    return nc(svg.stack(top, bottom, gap=gap))


# ---------------------------------------------------------------- G4: compare calculations
def cmp(left, right):
    """2 calculations with a box between them to write <, > or =."""
    return fr(f"{left} {{B}} {right}")


def cbars(rows, top=None, w=600, h=62, fs=30, gap=18):
    """bar models drawn to the same scale, one bar per row, lined up on the left. rows = [[(label, value, kind), ...]];
    kind "a" blue, "b" yellow, "x" taken away (gray, crossed out). top = the scale (default: the longest bar)."""
    top = top or max(sum(v for _, v, _k in r) for r in rows)
    fills = {"a": "#cfe6fa", "b": "#ffe3a3", "x": "#e6e6e6", "c": "#cdeccb"}
    b, y = "", 6
    for r in rows:
        x = 6
        for lab, v, k in r:
            pw = (w - 12) * v / top
            b += f'<rect x="{x:.1f}" y="{y}" width="{pw:.1f}" height="{h}" fill="{fills[k]}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
            if k == "x":
                b += (f'<line x1="{x:.1f}" y1="{y}" x2="{x + pw:.1f}" y2="{y + h}" stroke="{RED}" stroke-width="3"/>'
                      f'<line x1="{x:.1f}" y1="{y + h}" x2="{x + pw:.1f}" y2="{y}" stroke="{RED}" stroke-width="3"/>')
            b += T(x + pw / 2, y + h / 2 + fs * 0.36, lab, fs, fill=RED if k == "x" else INK)
            x += pw
        y += h + gap
    return nc(svg._svg(w, round(y - gap + 6), b))


# ---------------------------------------------------------------- G5: nets on a square grid
def _poly(pts, fill, sw=3.2):
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" stroke="{INK}" '
            f'stroke-width="{sw}" stroke-linejoin="round" data-cell="0"/>')


NETS = {
    # each face: ("r", x, y, w, h) rectangle in grid units, or ("t", [(x, y), ...]) triangle in grid units
    "cube": [("r", 1, 0, 1, 1), ("r", 0, 1, 1, 1), ("r", 1, 1, 1, 1), ("r", 2, 1, 1, 1), ("r", 3, 1, 1, 1), ("r", 1, 2, 1, 1)],
    "cube2": [("r", 0, 0, 1, 1), ("r", 0, 1, 1, 1), ("r", 1, 1, 1, 1), ("r", 2, 1, 1, 1), ("r", 3, 1, 1, 1), ("r", 3, 2, 1, 1)],
    "cube3": [("r", 0, 0, 1, 1), ("r", 1, 0, 1, 1), ("r", 1, 1, 1, 1), ("r", 2, 1, 1, 1), ("r", 2, 2, 1, 1), ("r", 3, 2, 1, 1)],
    "cube_t": [("r", 1, 0, 1, 1), ("r", 0, 1, 1, 1), ("r", 1, 1, 1, 1), ("r", 2, 1, 1, 1), ("r", 1, 2, 1, 1), ("r", 1, 3, 1, 1)],
    # NOT nets of a cube
    "not_cube_row": [("r", 0, 1, 1, 1), ("r", 1, 1, 1, 1), ("r", 2, 1, 1, 1), ("r", 3, 1, 1, 1), ("r", 4, 1, 1, 1), ("r", 2, 0, 1, 1)],
    "not_cube_sq": [("r", 0, 0, 1, 1), ("r", 1, 0, 1, 1), ("r", 0, 1, 1, 1), ("r", 1, 1, 1, 1), ("r", 2, 1, 1, 1), ("r", 2, 2, 1, 1)],
    "not_cube_5": [("r", 1, 0, 1, 1), ("r", 0, 1, 1, 1), ("r", 1, 1, 1, 1), ("r", 2, 1, 1, 1), ("r", 1, 2, 1, 1)],
    "cuboid": [("r", 1, 0, 2, 1), ("r", 0, 1, 1, 1.5), ("r", 1, 1, 2, 1.5), ("r", 3, 1, 1, 1.5), ("r", 4, 1, 2, 1.5), ("r", 1, 2.5, 2, 1)],
    "tri_prism": [("r", 1, 0, 3, 1), ("r", 1, 1, 3, 1), ("r", 1, 2, 3, 1), ("t", [(1, 1), (1, 2), (0.13, 1.5)]), ("t", [(4, 1), (4, 2), (4.87, 1.5)])],
    "sq_pyramid": [("r", 1, 1, 1, 1), ("t", [(1, 1), (2, 1), (1.5, 0)]), ("t", [(2, 1), (2, 2), (3, 1.5)]), ("t", [(1, 2), (2, 2), (1.5, 3)]),
                   ("t", [(1, 1), (1, 2), (0, 1.5)])],
    "tetra": [("t", [(0, 3.464), (2, 3.464), (1, 1.732)]), ("t", [(2, 3.464), (4, 3.464), (3, 1.732)]), ("t", [(1, 1.732), (3, 1.732), (2, 0)]),
              ("t", [(1, 1.732), (3, 1.732), (2, 3.464)])],
    "not_pyramid": [("r", 1, 1, 1, 1), ("t", [(1, 1), (2, 1), (1.5, 0)]), ("t", [(2, 1), (2, 2), (3, 1.5)]),
                    ("t", [(1, 1), (1, 2), (0, 1.5)])],
}


def net(kind, cell=90, cols=None, nums=False, fill="#cfe3f7"):
    """a net drawn big: rectangles and triangles (grid units = cell px). nums: number the faces."""
    faces = NETS[kind]
    pad = 8
    b, cen = "", []
    xs, ys = [], []
    for f in faces:
        pts = [(f[1], f[2]), (f[1] + f[3], f[2]), (f[1] + f[3], f[2] + f[4]), (f[1], f[2] + f[4])] if f[0] == "r" else f[1]
        xs += [p[0] for p in pts]
        ys += [p[1] for p in pts]
    mx, my = min(xs), min(ys)
    for i, f in enumerate(faces):
        pts = [(f[1], f[2]), (f[1] + f[3], f[2]), (f[1] + f[3], f[2] + f[4]), (f[1], f[2] + f[4])] if f[0] == "r" else f[1]
        P = [(pad + (x - mx) * cell, pad + (y - my) * cell) for x, y in pts]
        col = (cols[i] if cols else fill)
        b += _poly(P, col)
        cen.append((sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P)))
    if nums:
        for i, (x, y) in enumerate(cen, 1):
            b += T(x, y + 11, i, 32)
    return nc(svg._svg(round(2 * pad + (max(xs) - mx) * cell), round(2 * pad + (max(ys) - my) * cell), b))


def nets_row(kinds, cell=50, gap=50, fs=44, per=4, letters=True):
    """nets laid out in a grid (`per` in a row), each in an equal slot, a big letter A, B, C under each."""
    pics = [net(k, cell=cell) for k in kinds]
    sw = max(_wh(p)[0] for p in pics)
    sh = max(_wh(p)[1] for p in pics)
    b = ""
    for i, p in enumerate(pics):
        r, c = divmod(i, per)
        w_, h_ = _wh(p)
        x0, y0 = c * (sw + gap), r * (sh + fs + 40)
        inner, _ = place(p, x0 + (sw - w_) / 2, y0 + (sh - h_) / 2)
        b += inner + (T(x0 + sw / 2, y0 + sh + fs + 6, "ABCDEF"[i], fs) if letters else "")
    rows = (len(pics) + per - 1) // per
    cols = min(per, len(pics))
    return nc(svg._svg(round(cols * (sw + gap) - gap), round(rows * (sh + fs + 40) - 20), b))


def solids_row(kinds, size=130, gap=44, fs=30, names=None):
    """3D solids side by side; names (optional) under each."""
    pics = [shape3d(k, size=size) for k in kinds]
    H = max(_wh(p)[1] for p in pics)
    x, b = 0, ""
    for i, p in enumerate(pics):
        w_, h_ = _wh(p)
        inner, _ = place(p, x, H - h_)
        b += inner
        if names:
            b += T(x + w_ / 2, H + fs + 8, names[i], fs)
        x += w_ + gap
    return nc(svg._svg(round(x - gap), round(H + (fs + 18 if names else 4)), b))


# ---------------------------------------------------------------- G5: pie charts with percentages
def _wedge(cx, cy, r, a0, a1, fill):
    """a pie slice from angle a0 to a1 (degrees, clockwise from 12 o'clock)."""
    p = lambda a: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    large = 1 if a1 - a0 > 180 else 0
    if a1 - a0 >= 359.99:
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="3" data-cell="0"/>'
    return (f'<path d="M{cx:.1f},{cy:.1f} L{x0:.1f},{y0:.1f} A{r},{r} 0 {large} 1 {x1:.1f},{y1:.1f} Z" fill="{fill}" '
            f'stroke="{INK}" stroke-width="3" stroke-linejoin="round" data-cell="0"/>')


def piechart(parts, r=150, fs=30, key=True, labels="pct", title=None, kw=None):
    """a pie chart. parts = [(name, percent), ...] (percent None = a "?" slice, sized by what is left; a (name, pct,
    shown) triple shows `shown` in the slice instead, e.g. "?" or "" ). labels: "pct" writes the % in each slice, "name"
    writes the name, None writes nothing. key: a color key on the right."""
    known = sum(p[1] for p in parts if p[1] is not None)
    nunk = sum(1 for p in parts if p[1] is None)
    rest = (100 - known) / nunk if nunk else 0
    cx, cy = r + 10, r + 10 + (fs + 14 if title else 0)
    b = T(cx, fs + 2, title, fs) if title else ""
    a = 0.0
    mids = []
    for i, p in enumerate(parts):
        v = p[1] if p[1] is not None else rest
        a1 = a + 360 * v / 100
        b += _wedge(cx, cy, r, a, a1, PIE_COLS[i % len(PIE_COLS)])
        mids.append(((a + a1) / 2, v, p))
        a = a1
    for m, v, p in mids:
        if labels is None:
            continue
        txt = p[2] if len(p) > 2 else ("?" if p[1] is None else (f"{p[1]:g}%" if labels == "pct" else p[0]))
        if txt == "":
            continue
        rr = r * (0.6 if v >= 12 else 0.74)
        x, y = cx + rr * math.sin(math.radians(m)), cy - rr * math.cos(math.radians(m))
        f2 = fs if v >= 9 else fs * 0.8
        b += T(x, y + f2 * 0.36, txt, f2, fill=(RED if txt == "?" else INK))
    Wd = 2 * r + 20
    Hd = cy + r + 10
    if key == "below":
        cols_ = 2
        kw = kw or max(len(p[0]) for p in parts) * fs * 0.56 + fs + 30
        for i, p in enumerate(parts):
            rr, cc = divmod(i, cols_)
            x, y = 10 + cc * kw, Hd + 14 + rr * (fs + 14)
            b += (f'<rect x="{x}" y="{y:.1f}" width="{fs}" height="{fs}" fill="{PIE_COLS[i % len(PIE_COLS)]}" stroke="{INK}" '
                  f'stroke-width="2" data-cell="0"/>' + T(x + fs + 10, y + fs * 0.82, p[0], fs, anchor="start"))
        Wd = max(Wd, 10 + cols_ * kw)
        Hd += 14 + ((len(parts) + 1) // 2) * (fs + 14)
    elif key:
        kx = Wd + 20
        kw = kw or max(len(p[0]) for p in parts) * fs * 0.56 + 60
        ky = cy - len(parts) * (fs + 16) / 2
        for i, p in enumerate(parts):
            y = ky + i * (fs + 16)
            b += (f'<rect x="{kx}" y="{y:.1f}" width="{fs}" height="{fs}" fill="{PIE_COLS[i % len(PIE_COLS)]}" stroke="{INK}" '
                  f'stroke-width="2" data-cell="0"/>' + T(kx + fs + 12, y + fs * 0.82, p[0], fs, anchor="start"))
        Wd = kx + kw
    return nc(svg._svg(round(Wd), round(Hd), b))


def hundred_pct(shaded, s=30, cols=None):
    """a 10 by 10 grid: shaded = list of counts, each in its own color (filled down the columns), so 1 square = 1%."""
    cols = cols or PIE_COLS
    b, k = "", 0
    owner = []
    for i, n in enumerate(shaded):
        owner += [i] * n
    for c in range(10):
        for r_ in range(10):
            fill = PIE_COLS[owner[k] % len(PIE_COLS)] if k < len(owner) else "white"
            b += f'<rect x="{6 + c * s}" y="{6 + r_ * s}" width="{s}" height="{s}" fill="{fill}" stroke="#555" stroke-width="1.4" data-cell="0"/>'
            k += 1
    b += f'<rect x="6" y="6" width="{10 * s}" height="{10 * s}" fill="none" stroke="{INK}" stroke-width="3"/>'
    return nc(svg._svg(12 + 10 * s, 12 + 10 * s, b))


def pct_table(rows, head=("Color", "Percent"), cw=(220, 170), rh=58, fs=32):
    """a small table: rows = [(name, value)] (value None = an empty box)."""
    Wd, Hd = sum(cw) + 8, rh * (len(rows) + 1) + 8
    b = ""
    x = 4
    for j, h in enumerate(head):
        b += f'<rect x="{x}" y="4" width="{cw[j]}" height="{rh}" fill="#dcebfa" stroke="{INK}" stroke-width="2" data-cell="0"/>'
        b += T(x + cw[j] / 2, 4 + rh * 0.66, h, fs)
        x += cw[j]
    for i, row in enumerate(rows):
        x = 4
        y = 4 + rh * (i + 1)
        for j, v in enumerate(row):
            b += f'<rect x="{x}" y="{y}" width="{cw[j]}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2" data-cell="0"/>'
            if v is None:
                b += f'<rect x="{x + 16}" y="{y + 8}" width="{cw[j] - 32}" height="{rh - 16}" rx="5" fill="white" stroke="#555" stroke-width="2.2"/>'
            else:
                b += T(x + cw[j] / 2, y + rh * 0.66, v, fs)
            x += cw[j]
    return svg._svg(Wd, Hd, b)


# ---------------------------------------------------------------- G4: difference through zero
def aline(lo, hi, step=1, label_every=None, arcs=(), w=680, fs=28, top=96, **k):
    """a number line (negative numbers with a true minus) with labeled jump arcs above it: arcs = [(a, b, label)]
    (label None = an empty box to write in, "" = no label)."""
    s = nline(lo, hi, step, label_every=label_every, w=w, fs=fs, top=top, **k)
    edge = max(34, max(len(num(lo)), len(num(hi))) * fs * 0.3 + 10)
    x0, x1 = edge, w - edge
    X = lambda v: x0 + (v - lo) * (x1 - x0) / (hi - lo)
    b = ""
    cols = [BLU, ORANGE, GRN]
    for i, (a, c, lab) in enumerate(arcs):
        xa, xc = X(a), X(c)
        cap = top - 40 if lab is not None else top - 16 - fs * 1.25 - 3   # a write-in box above the arc stays inside
        hgt = min(cap, max(22, abs(xc - xa) * 0.32))
        col = cols[i % 3]
        b += (f'<path d="M{xa:.1f},{top - 4} Q{(xa + xc) / 2:.1f},{top - 4 - 2 * hgt:.1f} {xc:.1f},{top - 4}" fill="none" '
              f'stroke="{col}" stroke-width="3.6"/>')
        d = 8 if c > a else -8
        b += f'<polygon points="{xc:.1f},{top - 4} {xc - d:.1f},{top - 17} {xc - d * 0.2:.1f},{top - 18}" fill="{col}"/>'
        ym = top - 4 - hgt - 8
        if lab is None:
            b += (f'<rect x="{(xa + xc) / 2 - 30:.1f}" y="{ym - fs * 1.25:.1f}" width="60" height="{fs * 1.4:.1f}" rx="5" fill="white" '
                  f'stroke="#555" stroke-width="2.2"/>')
        elif lab != "":
            b += T((xa + xc) / 2, ym, lab, fs, fill=col)
    return s[:s.rindex('</svg>')] + b + '</svg>'
