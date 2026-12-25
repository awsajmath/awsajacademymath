"""Shared helpers for year batch yb55 (G3 W24: years months weeks and days, compare and order angles, quadrilaterals;
G4 W24: translation; K W25: compare groups by matching, compare capacity; G2 W25: collect and represent data, draw bar
charts, two-way tables, make 3D shapes). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb48 / yb47 / yb40 note and sheet helpers and adds big, plain pictures: bar graphs (to read or to draw
on), picture graphs, quadrilaterals with equal-side tick marks, right-angle marks and parallel arrows, translation grids,
straw-and-clay-ball skeletons of 3D shapes, matching rows (K) and containers with the cups that fill them (K).
Every picture uses svg._svg."""
import math
import re
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb48 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices, rect,  # noqa: F401
                        angle, angles_row, shape_angles, draw_space, raw_row, turn, nc, W, T, place, F, INK, RED, YEL, GRN,
                        BLU, tf_rows, vis)
from defs._yb47 import calendar, months_chart, weeks, dotpaper, shape as shape2, clock  # noqa: F401
from defs._yb36 import tally, dtable, blocks, mixed  # noqa: F401
from defs._yb38 import glass, glasses  # noqa: F401
from defs._yb18 import labeled  # noqa: F401
from defs._cc_b1 import obj  # noqa: F401
from defs._g1_shapes import solid, solids, _poly, _proj, VIEW  # noqa: F401
from defs._cc_b6 import cubes  # noqa: F401

GREY = "#8d98a4"
GRIDC = "#b9c6d3"
BARS = ["#5fb5ee", "#f6a04d", "#8fd18a", "#ffd84d", "#c59be6", "#ef7f6c"]


def svgw(w, h, b, write=False):
    out = svg._svg(round(w), round(h), b)
    return W(out) if write else nc(out)


def _wh(s):
    m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', s)
    return float(m.group(1)), float(m.group(2))


def _inner(s):
    return s[s.index('>') + 1:s.rindex('</svg>')]


# ---------------------------------------------------------------- data (G2)
def bar_graph(cats, vals, top, step=1, every=None, uh=None, cw=104, gap=36, fs=26, scale=True, write=None, cols=None,
              ylab=None, H=230):
    """a vertical bar graph. vals: one total per category; None = no bar (students draw it). top: the top of the
    scale; step: one gridline per step; every: label every `every` units (default step). scale=False: the scale
    numbers are boxes for students to write (except 0). Bars are equal width with equal gaps."""
    every = every or step
    n = len(cats)
    uh = uh or H / top
    x0 = 70 if ylab is None else 96
    y0 = 18
    Hg = top * uh
    b = ""
    for k in range(0, top + 1, step):
        y = y0 + Hg - k * uh
        b += f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + n * (cw + gap) + gap}" y2="{y:.1f}" stroke="{GRIDC}" stroke-width="1.6"/>'
        if k % every == 0:
            if scale or k == 0:
                b += T(x0 - 10, y + fs * 0.36, k, fs, w="400", anchor="end")
            else:
                b += f'<rect x="{x0 - 58}" y="{y - 15:.1f}" width="50" height="30" fill="white" stroke="{INK}" stroke-width="1.6" data-cell="1"/>'
    for i, c in enumerate(cats):
        x = x0 + gap + i * (cw + gap)
        v = vals[i]
        if v:
            b += (f'<rect x="{x}" y="{y0 + Hg - v * uh:.1f}" width="{cw}" height="{v * uh:.1f}" fill="{(cols or BARS)[i % 6]}" '
                  f'stroke="{INK}" stroke-width="2.4" data-cell="0"/>')
        b += T(x + cw / 2, y0 + Hg + fs + 10, c, fs)
    b += f'<line x1="{x0}" y1="{y0 - 6}" x2="{x0}" y2="{y0 + Hg}" stroke="{INK}" stroke-width="3"/>'
    b += f'<line x1="{x0}" y1="{y0 + Hg}" x2="{x0 + n * (cw + gap) + gap}" y2="{y0 + Hg}" stroke="{INK}" stroke-width="3"/>'
    if ylab:
        xl = max(22, round(0.8 * (fs - 2) + 3))          # the turned title's tall letters stay inside the left edge
        b += (f'<text x="{xl}" y="{y0 + Hg / 2:.1f}" {F} font-size="{fs - 2}" font-weight="700" text-anchor="middle" '
              f'transform="rotate(-90 {xl} {y0 + Hg / 2:.1f})">{ylab}</text>')
    wr = write if write is not None else (any(v is None for v in vals) or not scale)
    return svgw(x0 + n * (cw + gap) + gap + 8, y0 + Hg + fs + 20, b, wr)


# a row named for a color is drawn in that color (audit G2: the "Yellow" row was orange and the "Red" row yellow)
_NAMED = {"red": "#e8574f", "blue": "#5aa9e6", "green": "#8fd18b", "yellow": "#f7d84a", "orange": "#f5a142", "purple": "#a98bd9",
          "pink": "#f2a0c4", "white": "#ffffff", "black": "#444444", "brown": "#a9744f"}


def pic_graph(cats, vals, key="1 child", r=20, gap=8, lab_w=120, fs=26, per=10, col=None):
    """a picture graph: one row per category, one circle per child; None = an empty row to draw in. The key under it."""
    n = len(cats)
    rh = 2 * r + 18
    mx = per
    Wd = lab_w + mx * (2 * r + gap) + 20
    b = ""
    for i, c in enumerate(cats):
        y = 6 + i * rh
        b += f'<rect x="4" y="{y}" width="{Wd - 8}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2" data-cell="0"/>'
        b += f'<line x1="{lab_w}" y1="{y}" x2="{lab_w}" y2="{y + rh}" stroke="{INK}" stroke-width="2"/>'
        b += T(lab_w / 2, y + rh / 2 + fs * 0.36, c, fs)
        v = vals[i]
        if v is None:
            b += f'<rect x="{lab_w + 6}" y="{y + 5}" width="{Wd - lab_w - 18}" height="{rh - 10}" fill="white" stroke="{GREY}" stroke-dasharray="5 5" stroke-width="1.4" data-cell="1"/>'
            continue
        for k in range(v):
            cx = lab_w + 12 + r + k * (2 * r + gap)
            b += f'<circle cx="{cx}" cy="{y + rh / 2}" r="{r}" fill="{col or _NAMED.get(str(c).lower(), BARS[i % 6])}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    ky = 6 + n * rh + 34
    b += (f'<circle cx="{lab_w + 12 + r}" cy="{ky - 8}" r="{r}" fill="{col or BARS[0]}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
          + T(lab_w + 22 + 2 * r, ky, f"= {key}", fs, w="700", anchor="start") + T(lab_w - 10, ky, "Key:", fs, anchor="end"))
    return svgw(Wd, ky + 14, b, any(v is None for v in vals))


def ttable(heads, rows, w0=150, w=118, rh=54, fs=26):
    """a two-way table (or any table): heads = column names (first is the corner), rows = lists; None = a box."""
    return dtable(heads, rows, widths=[w0] + [w] * (len(heads) - 1), rh=rh, fs=fs)


# ---------------------------------------------------------------- quadrilaterals (G3)
QPTS = {
    "square": [(0, 0), (1, 0), (1, 1), (0, 1)],
    "rectangle": [(0, 0), (1.7, 0), (1.7, 0.9), (0, 0.9)],
    "rhombus": [(0, 0), (1, 0), (1.6, 0.8), (0.6, 0.8)],
    "parallelogram": [(0, 0), (1.4, 0), (1.85, 0.8), (0.45, 0.8)],
    "trapezoid": [(0.45, 0), (1.25, 0), (1.7, 0.9), (0, 0.9)],
    "kite": [(0.55, 0), (1.1, 0.45), (0.55, 1.35), (0, 0.45)],
    "quad": [(0.1, 0.12), (1.3, 0), (1.45, 1.0), (0, 0.8)],
    "triangle": [(0.6, 0), (1.2, 1.0), (0, 1.0)],
    "pentagon": [(0.55, 0), (1.1, 0.4), (0.9, 1.05), (0.2, 1.05), (0, 0.4)],
    "hexagon": [(0.3, 0), (0.9, 0), (1.2, 0.52), (0.9, 1.04), (0.3, 1.04), (0, 0.52)],
    "tallrect": [(0, 0), (0.7, 0), (0.7, 1.4), (0, 1.4)],
    "dtrap": [(0, 0), (1.0, 0), (1.5, 0.9), (0, 0.9)],     # trapezoid with 2 right angles
}
QFILL = {"square": "#cfe0f5", "rectangle": "#fde2c8", "rhombus": "#e6d6f2", "parallelogram": "#d8f0ee", "trapezoid": "#fff3b0",
         "kite": "#cfe8c8", "quad": "#fde2e2", "triangle": "#e2ecd8", "pentagon": "#e6d6f2", "hexagon": "#fff3b0",
         "tallrect": "#fde2c8", "dtrap": "#fff3b0"}


def _rot(pts, deg):
    a = math.radians(deg)
    return [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in pts]


def qshape(kind, s=120, rot=0, marks=True, par=False, fill=None, sw=4, label=None, fs=30):
    """a polygon (QPTS kind) about s px per unit. marks: equal-side tick marks and right-angle squares. par: parallel arrows.
    'circle', 'open' and 'curved' come from _yb47.shape."""
    if kind in ("circle", "open", "curved"):
        return shape2(kind, s * 0.95)
    pts = _rot(QPTS[kind], rot)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    pad = 26
    P = [((x - min(xs)) * s + pad, (y - min(ys)) * s + pad) for x, y in pts]
    n = len(P)
    b = (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="{fill or QFILL[kind]}" stroke="{INK}" '
         f'stroke-width="{sw}" stroke-linejoin="round" data-cell="0"/>')
    sides = [(P[i], P[(i + 1) % n]) for i in range(n)]
    L = [math.dist(a, c) for a, c in sides]
    if marks:
        groups = []
        for i, l in enumerate(L):
            for g in groups:
                if abs(L[g[0]] - l) < 0.5:
                    g.append(i)
                    break
            else:
                groups.append([i])
        k = 0
        for g in groups:
            if len(g) < 2: continue
            k += 1
            for i in g:
                (x1, y1), (x2, y2) = sides[i]
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                ux, uy = (x2 - x1) / L[i], (y2 - y1) / L[i]
                for t in range(k):
                    o = (t - (k - 1) / 2) * 8
                    cx, cy = mx + ux * o, my + uy * o
                    b += (f'<line x1="{cx - uy * 9:.1f}" y1="{cy + ux * 9:.1f}" x2="{cx + uy * 9:.1f}" y2="{cy - ux * 9:.1f}" '
                          f'stroke="{INK}" stroke-width="3"/>')
        for i in range(n):
            a, o, c = P[i - 1], P[i], P[(i + 1) % n]
            v1 = (a[0] - o[0], a[1] - o[1])
            v2 = (c[0] - o[0], c[1] - o[1])
            l1, l2 = math.hypot(*v1), math.hypot(*v2)
            if abs((v1[0] * v2[0] + v1[1] * v2[1]) / (l1 * l2)) < 0.03:
                q = 16
                p1 = (o[0] + v1[0] / l1 * q, o[1] + v1[1] / l1 * q)
                p2 = (o[0] + v2[0] / l2 * q, o[1] + v2[1] / l2 * q)
                p3 = (p1[0] + v2[0] / l2 * q, p1[1] + v2[1] / l2 * q)
                b += (f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {p3[0]:.1f},{p3[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="none" '
                      f'stroke="{INK}" stroke-width="2.4"/>')
    if par:
        k = 0
        used = set()
        for i in range(n):
            for j in range(i + 1, n):
                if i in used or j in used: continue
                (a1, a2), (c1, c2) = sides[i], sides[j]
                u = ((a2[0] - a1[0]) / L[i], (a2[1] - a1[1]) / L[i])
                v = ((c2[0] - c1[0]) / L[j], (c2[1] - c1[1]) / L[j])
                if abs(u[0] * v[1] - u[1] * v[0]) < 0.02:
                    k += 1
                    used |= {i, j}
                    for (p1, p2), l in (((a1, a2), L[i]), ((c1, c2), L[j])):
                        d = ((p2[0] - p1[0]) / l, (p2[1] - p1[1]) / l)
                        if d[0] < -1e-6 or (abs(d[0]) < 1e-6 and d[1] < 0): d = (-d[0], -d[1])
                        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
                        for t in range(k):
                            cx, cy = mx + d[0] * (t * 10 + l * 0.28), my + d[1] * (t * 10 + l * 0.28)
                            b += (f'<polyline points="{cx - d[0] * 10 - d[1] * 7:.1f},{cy - d[1] * 10 + d[0] * 7:.1f} {cx:.1f},{cy:.1f} '
                                  f'{cx - d[0] * 10 + d[1] * 7:.1f},{cy - d[1] * 10 - d[0] * 7:.1f}" fill="none" stroke="{RED}" stroke-width="3"/>')
    Wd = (max(xs) - min(xs)) * s + 2 * pad
    Hd = (max(ys) - min(ys)) * s + 2 * pad
    if label:
        b += T(Wd / 2, Hd + fs, label, fs)
        Hd += fs + 10
    return svgw(Wd, Hd, b)


def qrow(kinds, s=90, gap=36, fs=30, rots=None, marks=True, par=False):
    """shapes side by side with letters A, B, C under them."""
    rots = rots or [0] * len(kinds)
    return nc(labeled([qshape(k, s, r, marks, par) for k, r in zip(kinds, rots)], gap=gap, fs=fs))


def qgrid(kinds, per=4, s=80, cw=190, ch=190, fs=30, rots=None, marks=False):
    """shapes in a grid of cells, a letter under each (for "circle all")."""
    rots = rots or [0] * len(kinds)
    b = ""
    for i, (k, r) in enumerate(zip(kinds, rots)):
        p = qshape(k, s, r, marks)
        w, h = _wh(p)
        sc = min(1, (cw - 20) / w, (ch - 50) / h)
        x = (i % per) * cw + (cw - w * sc) / 2
        y = (i // per) * ch + (ch - 40 - h * sc) / 2
        inner, _ = place(p, x, y, w * sc)
        b += inner + T((i % per) * cw + cw / 2, (i // per) * ch + ch - 8, chr(65 + i), fs)
    rows = (len(kinds) + per - 1) // per
    return svgw(per * cw, rows * ch, b)


# ---------------------------------------------------------------- translation (G4)
def tgrid(cols=12, rows=8, cell=40, shapes=(), dots=(), arrows=(), write=False, fs=26):
    """a square grid. shapes: [(pts, color, label)], pts on grid points (x right, y DOWN from the top-left);
    dots: [(x, y, label)]; arrows: [((x1, y1), (x2, y2))] red arrows along grid lines."""
    o = 14
    X = lambda x: o + x * cell
    Y = lambda y: o + y * cell
    b = ""
    for c in range(cols + 1):
        b += f'<line x1="{X(c)}" y1="{Y(0)}" x2="{X(c)}" y2="{Y(rows)}" stroke="{GRIDC}" stroke-width="1.6"/>'
    for r in range(rows + 1):
        b += f'<line x1="{X(0)}" y1="{Y(r)}" x2="{X(cols)}" y2="{Y(r)}" stroke="{GRIDC}" stroke-width="1.6"/>'
    for pts, col, lab in shapes:
        b += (f'<polygon points="{" ".join(f"{X(x)},{Y(y)}" for x, y in pts)}" fill="{col}" fill-opacity="0.75" stroke="{INK}" '
              f'stroke-width="3.4" stroke-linejoin="round" data-cell="0"/>')
        if lab:
            cx = sum(p[0] for p in pts) / len(pts)
            cy = sum(p[1] for p in pts) / len(pts)
            b += T(X(cx), Y(cy) + fs * 0.36, lab, fs)
    for x, y, lab in dots:
        b += f'<circle cx="{X(x)}" cy="{Y(y)}" r="8" fill="{RED}" data-cell="0"/>'
        if lab: b += T(X(x) + 16, Y(y) - 10, lab, fs, anchor="start")
    for (x1, y1), (x2, y2) in arrows:
        ax, ay, bx, by = X(x1), Y(y1), X(x2), Y(y2)
        d = math.hypot(bx - ax, by - ay) or 1
        ux, uy = (bx - ax) / d, (by - ay) / d
        b += (f'<line x1="{ax}" y1="{ay}" x2="{bx - ux * 10:.1f}" y2="{by - uy * 10:.1f}" stroke="{RED}" stroke-width="4"/>'
              f'<polygon points="{bx},{by} {bx - ux * 16 - uy * 9:.1f},{by - uy * 16 + ux * 9:.1f} {bx - ux * 16 + uy * 9:.1f},{by - uy * 16 - ux * 9:.1f}" fill="{RED}"/>')
    return svgw(2 * o + cols * cell, 2 * o + rows * cell, b, write)


def moved(pts, dx, dy):
    return [(x + dx, y + dy) for x, y in pts]


# ---------------------------------------------------------------- 3D shapes (G2)
STRAW = "#e0574f"
BALL = "#4f8fd6"


def skeleton(kind, size=150, yaw=None, pitch=None, pad=22):
    """a straw-and-clay-ball model: every edge a straw, every vertex a ball (all can be seen and counted)."""
    yaw = VIEW[kind][0] if yaw is None else yaw
    pitch = VIEW[kind][1] if pitch is None else pitch
    V, Fc = _poly(kind)
    P = [_proj(v, yaw, pitch) for v in V]
    xs, ys = [p[0] for p in P], [-p[1] for p in P]
    sc = size / max(max(xs) - min(xs), max(ys) - min(ys))
    S = [((x - min(xs)) * sc + pad, (y - min(ys)) * sc + pad) for x, y in zip(xs, ys)]
    E = set()
    for f in Fc:
        for i in range(len(f)):
            a, c = f[i], f[(i + 1) % len(f)]
            E.add((min(a, c), max(a, c)))
    b = ""
    for a, c in sorted(E):
        b += (f'<line x1="{S[a][0]:.1f}" y1="{S[a][1]:.1f}" x2="{S[c][0]:.1f}" y2="{S[c][1]:.1f}" stroke="{STRAW}" '
              f'stroke-width="7" stroke-linecap="round"/>')
    for x, y in S:
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{BALL}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    return svgw((max(xs) - min(xs)) * sc + 2 * pad, (max(ys) - min(ys)) * sc + 2 * pad, b)


def kit(straws, balls, fs=28):
    """a straw and a clay ball with the counts beside them (the kit to make a shape)."""
    b = (f'<line x1="14" y1="30" x2="110" y2="30" stroke="{STRAW}" stroke-width="8" stroke-linecap="round"/>'
         + T(124, 40, f"{straws} straws", fs, anchor="start")
         + f'<circle cx="62" cy="84" r="13" fill="{BALL}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         + T(124, 94, f"{balls} clay balls", fs, anchor="start"))
    return svgw(330, 112, b)


def row_pics(pics, gap=40, fs=30, letters=True):
    return nc(labeled(pics, gap=gap, fs=fs)) if letters else nc(svg.side_by_side(*pics, gap=gap))


# ---------------------------------------------------------------- K: matching rows
def worm(cx, cy, s):
    h = s / 2
    d = f"M{cx - h:.1f},{cy:.1f} q{h * 0.25:.1f},{-h * 0.5:.1f} {h * 0.5:.1f},0 t{h * 0.5:.1f},0 t{h * 0.5:.1f},0 t{h * 0.5:.1f},0"
    return (f'<path d="{d}" fill="none" stroke="#c0567a" stroke-width="{s * 0.16:.1f}" stroke-linecap="round"/>'
            f'<circle cx="{cx + h:.1f}" cy="{cy:.1f}" r="{s * 0.11:.1f}" fill="#c0567a"/>'
            f'<circle cx="{cx + h + 1:.1f}" cy="{cy - 2:.1f}" r="2" fill="{INK}"/>')


def thing(kind, cx, cy, s):
    if kind == "worm":
        return worm(cx, cy, s * 0.9)
    if kind == "seat":
        return (f'<rect x="{cx - s * 0.35:.1f}" y="{cy - s * 0.45:.1f}" width="{s * 0.7:.1f}" height="{s * 0.5:.1f}" rx="8" fill="#6aa3d8" stroke="{INK}" stroke-width="2.4"/>'
                f'<rect x="{cx - s * 0.42:.1f}" y="{cy + 0.02 * s:.1f}" width="{s * 0.84:.1f}" height="{s * 0.3:.1f}" rx="8" fill="#6aa3d8" stroke="{INK}" stroke-width="2.4"/>')
    return obj(kind, cx, cy, s)


def match(top, nt, bot, nb, lines=0, s=74, gap=26, write=None, lab=None, fs=26):
    """2 rows to match one to one: nt `top` things over nb `bot` things, lined up from the left. lines = how many
    matching lines are already drawn. write: students draw lines (default when lines < the smaller row)."""
    step = s + gap
    lw = 0
    n = max(nt, nb)
    b = ""
    y1, y2 = 10 + s / 2, 10 + s * 1.5 + 90
    for i in range(nt):
        b += thing(top, lw + 14 + s / 2 + i * step, y1, s)
    for i in range(nb):
        b += thing(bot, lw + 14 + s / 2 + i * step, y2, s)
    for i in range(min(lines, nt, nb)):
        x = lw + 14 + s / 2 + i * step
        b += f'<line x1="{x}" y1="{y1 + s * 0.55:.1f}" x2="{x}" y2="{y2 - s * 0.55:.1f}" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>'
    wr = write if write is not None else lines < min(nt, nb)
    return svgw(28 + n * step - gap, y2 + s / 2 + 12, b, wr)


def scatter_match(top, nt, bot, nb, s=74):
    """the 2 groups NOT lined up (the bottom row spread out, so a longer row is not more): students draw lines."""
    step = s + 26
    b = ""
    for i in range(nt):
        b += thing(top, 14 + s / 2 + i * (s + 6), 10 + s / 2, s)
    for i in range(nb):
        b += thing(bot, 14 + s / 2 + i * step * 1.2, 10 + s * 1.5 + 90, s)
    Wd = max(28 + nt * (s + 6) - 6, 28 + (nb - 1) * step * 1.2 + s)
    return svgw(Wd, 10 + s * 2 + 102, b, True)


# ---------------------------------------------------------------- K: capacity in cups
def scoop(x, y, s=1.0, full=True):
    w, h = 50 * s, 44 * s
    return (f'<path d="M{x},{y} L{x + w:.1f},{y} L{x + w - 9 * s:.1f},{y + h:.1f} L{x + 9 * s:.1f},{y + h:.1f} Z" '
            f'fill="{"#a9d3f2" if full else "white"}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round" data-cell="0"/>')


def holds(kind, n, label=None, cs=0.9, per=5, s=1.0, fs=34, level=1.0):
    """a container (full) with the n cups that filled it in rows of `per` under it, and a letter."""
    g = glass(level, kind, s)
    gw, gh = _wh(g)
    cw = 58 * cs
    rows = (n + per - 1) // per
    Wd = max(gw, min(n, per) * cw + 10)
    inner, _ = place(g, (Wd - gw) / 2, 0, gw)
    b = inner
    y = gh + 14
    for i in range(n):
        r, c = divmod(i, per)
        k = min(per, n - r * per)
        x0 = (Wd - k * cw) / 2
        b += scoop(x0 + c * cw + 3, y + r * 50 * cs, cs)
    y += rows * 50 * cs + 6
    if label:
        b += T(Wd / 2, y + fs, label, fs)
        y += fs + 10
    return svgw(Wd + 4, y, b)


def holds_row(items, gap=60):
    """[(kind, n, label), ...] side by side, bottoms lined up."""
    pics = [holds(k, n, lab) for k, n, lab in items]
    H = max(_wh(p)[1] for p in pics)
    x, b = 0, ""
    for p in pics:
        w, h = _wh(p)
        inner, _ = place(p, x, H - h, w)
        b += inner
        x += w + gap
    return svgw(x - gap, H, b)


# ---------------------------------------------------------------- angles in one row (G3)
def arow(specs, R=90, fs=36, gap=24, letters=True, lens=None):
    """angles side by side in ONE row, equal cells, a big letter under each. specs: degrees (the angle opens upward,
    split evenly about the vertical) or (deg, rot). lens: arm length per angle (default R)."""
    pics = []
    for i, s in enumerate(specs):
        d, r = (s if isinstance(s, tuple) else (s, 90 - s / 2))
        pics.append(angle(d, r, R=(lens[i] if lens else R)))
    cw = max(_wh(p)[0] for p in pics)
    ch = max(_wh(p)[1] for p in pics)
    b = ""
    for i, p in enumerate(pics):
        w_, h_ = _wh(p)
        x = i * (cw + gap)
        inner, _ = place(p, x + (cw - w_) / 2, ch - h_, w_)
        b += inner
        if letters:
            b += T(x + cw / 2, ch + fs + 4, chr(65 + i), fs)
    return svgw(len(pics) * (cw + gap) - gap, ch + (fs + 14 if letters else 4), b)


def pg_draw(cats, vals, key="1 child", head=("Choice", "Number"), r=20, gap=8, per=7, fs=28, rh=64, lab_w=140, num_w=110):
    """a picture graph to draw, with the data in the same rows: label | number | empty row to draw circles in.
    vals = the totals (shown) ; the key under it."""
    dw = per * (2 * r + gap) + 24
    Wd = lab_w + num_w + dw + 8
    b = ""
    y = 4
    for x, w, t in ((4, lab_w, head[0]), (4 + lab_w, num_w, head[1]), (4 + lab_w + num_w, dw, "Picture graph")):
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{rh * 0.8:.0f}" fill="#dcebfa" stroke="{INK}" stroke-width="2.2"/>' + T(x + w / 2, y + rh * 0.4 + fs * 0.33, t, fs - 2)
    y += rh * 0.8
    for c, v in zip(cats, vals):
        b += (f'<rect x="4" y="{y:.0f}" width="{lab_w}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2.2"/>' + T(4 + lab_w / 2, y + rh / 2 + fs * 0.36, c, fs)
              + f'<rect x="{4 + lab_w}" y="{y:.0f}" width="{num_w}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2.2"/>'
              + T(4 + lab_w + num_w / 2, y + rh / 2 + fs * 0.36, v, fs, w="400")
              + f'<rect x="{4 + lab_w + num_w}" y="{y:.0f}" width="{dw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2.2" data-cell="1"/>')
        y += rh
    ky = y + 40
    b += (T(4 + lab_w + num_w - 10, ky, "Key:", fs, anchor="end")
          + f'<circle cx="{4 + lab_w + num_w + 12 + r}" cy="{ky - 9}" r="{r}" fill="{BARS[0]}" stroke="{INK}" stroke-width="2"/>'
          + T(4 + lab_w + num_w + 22 + 2 * r, ky, f"= {key}", fs, anchor="start"))
    return svgw(Wd, ky + 14, b, True)
