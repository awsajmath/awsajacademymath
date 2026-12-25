"""Shared helpers for year batch yb56 (G3 W25: hours, minutes and seconds, analog and digital times, to and from the
24-hour clock; G4 W25: lines of symmetry, reflection, translation with coordinates, estimate volume; G5 W25: dual bar
charts, measure and classify angles). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb47 / yb48 / yb38 note and sheet helpers and adds big, plain pictures: a 24-hour day line, an elapsed
time line with jumps, conversion tables, 2D shapes with lines of symmetry, half shapes on a square grid, coordinate
grids with a mirror line, cube solids and everyday objects for volume, dual (double) bar graphs and a protractor.
Every picture uses svg._svg."""
import math
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb47 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, choices, TF, wq, Wm, calc, mc,  # noqa: F401
                        clock, dclock, dayline, nc, W, labeled, T, INK, RED, YEL, GRN, BLU, svgw, tf_rows)
from defs._yb48 import angle, angles_row, table, draw_space  # noqa: F401
from defs._yb13 import sized, grid_plus, plotgrid, pbox, pboxes, given, wline, bubble, hstack, vstack  # noqa: F401
from defs._cc_b6 import cubes  # noqa: F401

ORANGE = "#e07b00"
SOFT = "#fff3c4"
SKY = "#cfe0f5"


# ---------------------------------------------------------------- time
def t12(h, m):
    """24-hour (h, m) -> '7:05 a.m.' (12 a.m. at midnight, 12 p.m. at noon)."""
    hh = h % 12 or 12
    return f"{hh}:{m:02d} {'a.m.' if h < 12 else 'p.m.'}"


def t24(h, m):
    return f"{h:02d}:{m:02d}"


def day24(marks=(), w=600, fs=24, every=3):
    """one day as a number line from 00:00 to 24:00: 12-hour times (a.m. / p.m.) above, 24-hour times below.
    The a.m. half is light yellow, the p.m. half light blue. marks = [(hours from midnight, label)] as red arrows."""
    x0, y = 52, 92
    X = lambda hrs: x0 + w * hrs / 24
    b = (f'<rect x="{x0}" y="{y - 26}" width="{w / 2}" height="26" fill="{SOFT}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         f'<rect x="{x0 + w / 2}" y="{y - 26}" width="{w / 2}" height="26" fill="{SKY}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         + T(x0 + w / 4, y - 6, "a.m.", fs) + T(x0 + 3 * w / 4, y - 6, "p.m.", fs))
    b += f'<line x1="{x0}" y1="{y}" x2="{x0 + w}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for hh in range(25):
        lab = hh % every == 0
        b += f'<line x1="{X(hh):.1f}" y1="{y}" x2="{X(hh):.1f}" y2="{y + (16 if lab else 8)}" stroke="{INK}" stroke-width="{2.6 if lab else 1.4}"/>'
        if lab:
            top = "12" if hh in (0, 12, 24) else str(hh % 12)
            b += T(X(hh), y - 34, top, fs - 2, w="400")
            b += T(X(hh), y + 22 + fs * .8, f"{hh % 24:02d}:00" if hh < 24 else "00:00", fs - 6, fill=BLU)
    for hh, lab in marks:
        b += (f'<line x1="{X(hh):.1f}" y1="{y + 52 + fs}" x2="{X(hh):.1f}" y2="{y + 4}" stroke="{RED}" stroke-width="4"/>'
              f'<polygon points="{X(hh):.1f},{y + 2} {X(hh) - 8:.1f},{y + 16} {X(hh) + 8:.1f},{y + 16}" fill="{RED}" data-cell="0"/>'
              + T(X(hh), y + 76 + fs, lab, fs, fill=RED))
    H = y + (86 + fs * 1.4 if marks else 30 + fs)
    return svgw(2 * x0 + w, H, b)


def tline(points, jumps, w=600, fs=28, boxes=(), write=None):
    """an elapsed time line: points = [(position 0..1, label)], label '' or None = a write-in box under it.
    jumps = [(i, j, text)] arcs from point i to point j with text above ('' = a box above)."""
    x0, y = 72, 120
    X = lambda p: x0 + w * p
    b = f'<line x1="{x0 - 20}" y1="{y}" x2="{x0 + w + 20}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for k, (p, lab) in enumerate(points):
        b += f'<line x1="{X(p):.1f}" y1="{y - 14}" x2="{X(p):.1f}" y2="{y + 14}" stroke="{INK}" stroke-width="3"/>'
        if lab:
            b += T(X(p), y + 26 + fs * .7, lab, fs)
        else:
            b += f'<rect x="{X(p) - 62:.1f}" y="{y + 22}" width="124" height="{fs * 1.7:.0f}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
    for i, j, t in jumps:
        a, c = X(points[i][0]), X(points[j][0])
        mid, hgt = (a + c) / 2, min(70, (c - a) * .45 + 20)
        b += f'<path d="M{a:.1f},{y - 6} Q{mid:.1f},{y - 6 - hgt * 1.6:.1f} {c - 4:.1f},{y - 8}" fill="none" stroke="{BLU}" stroke-width="3.4"/>'
        b += f'<polygon points="{c:.1f},{y - 6} {c - 14:.1f},{y - 14} {c - 9:.1f},{y - 22}" fill="{BLU}" data-cell="0"/>'
        if t:
            b += T(mid, y - 12 - hgt * .8 - 8, t, fs - 2, fill=BLU)
        else:
            b += f'<rect x="{mid - 50:.1f}" y="{y - 22 - hgt * .8 - fs * 1.3:.1f}" width="100" height="{fs * 1.4:.0f}" fill="white" stroke="{BLU}" stroke-width="2.4"/>'
    out = svg._svg(round(2 * x0 + w), round(y + 34 + fs * 1.7), b)
    wr = (any(not l for _, l in points) or any(not t for *_, t in jumps)) if write is None else write
    return W(out) if wr else nc(out)


def clock24(txt, w=250, h=104, fs=52):
    """a digital clock (24-hour time on the display, no a.m. / p.m.)."""
    return dclock(txt, w=w, h=h, fs=fs)


def blank_digital(w=250, h=104):
    """an empty digital display to write the time in."""
    b = (f'<rect x="4" y="4" width="{w}" height="{h}" rx="16" fill="#e7ebef" stroke="{INK}" stroke-width="3" data-cell="0"/>'
         f'<rect x="18" y="18" width="{w - 28}" height="{h - 28}" rx="8" fill="white" stroke="{INK}" stroke-width="2.4"/>')
    return W(svg._svg(w + 8, h + 8, b))


# ---------------------------------------------------------------- symmetry (unit shapes, coordinates -1..1, y down)
SHAPES = {
    "square": [(-1, -1), (1, -1), (1, 1), (-1, 1)],
    "rectangle": [(-1, -.6), (1, -.6), (1, .6), (-1, .6)],
    "triangle": [(0, -1), (.9, .8), (-.9, .8)],                 # isosceles
    "equilateral": [(0, -.945), (.95, .7), (-.95, .7)],       # exactly equilateral: height = 1.9 × √3 / 2
    "right triangle": [(-.6, -.95), (-.6, .95), (.65, .95)],
    "scalene": [(-.9, .8), (.95, .8), (-.3, -.9)],
    "rhombus": [(0, -1), (.65, 0), (0, 1), (-.65, 0)],
    "kite": [(0, -1), (.6, -.35), (0, 1), (-.6, -.35)],
    "parallelogram": [(-.55, -.6), (1, -.6), (.55, .6), (-1, .6)],
    "trapezoid": [(-.5, -.6), (.5, -.6), (1, .6), (-1, .6)],    # isosceles
    "pentagon": [(math.sin(math.radians(72 * i)), -math.cos(math.radians(72 * i))) for i in range(5)],
    "hexagon": [(math.cos(math.radians(60 * i)), math.sin(math.radians(60 * i)) * .95) for i in range(6)],
    "octagon": [(math.cos(math.radians(22.5 + 45 * i)), math.sin(math.radians(22.5 + 45 * i))) for i in range(8)],
    "arrow": [(-1, -.3), (.2, -.3), (.2, -.75), (1, 0), (.2, .75), (.2, .3), (-1, .3)],
    "L": [(-.8, -1), (-.2, -1), (-.2, .4), (.8, .4), (.8, 1), (-.8, 1)],
    "house": [(0, -1), (.9, -.2), (.9, 1), (-.9, 1), (-.9, -.2)],
    "heart": None, "circle": None,
}
FILLS = {"square": "#cfe0f5", "rectangle": "#fde2c8", "triangle": "#cfe8c8", "equilateral": "#cfe8c8", "right triangle": "#e6d6f2",
         "scalene": "#e2ecd8", "rhombus": "#fff3b0", "kite": "#d8f0ee", "parallelogram": "#fde2e2", "trapezoid": "#e6d6f2",
         "pentagon": "#e6d6f2", "hexagon": "#fff3b0", "octagon": "#d8f0ee", "arrow": "#cfe0f5", "L": "#fde2c8", "house": "#fde2e2",
         "heart": "#fde2e2", "circle": "#fde2e2"}
# lines of symmetry per shape, as point pairs in unit coordinates
SYM = {
    "square": [((0, -1.25), (0, 1.25)), ((-1.25, 0), (1.25, 0)), ((-1.2, -1.2), (1.2, 1.2)), ((-1.2, 1.2), (1.2, -1.2))],
    "rectangle": [((0, -.85), (0, .85)), ((-1.25, 0), (1.25, 0))],
    "triangle": [((0, -1.2), (0, 1.05))],
    "right triangle": [], "scalene": [], "parallelogram": [],
    "rhombus": [((0, -1.25), (0, 1.25)), ((-.9, 0), (.9, 0))],
    "kite": [((0, -1.25), (0, 1.25))],
    "trapezoid": [((0, -.85), (0, .85))],
    "arrow": [((-1.25, 0), (1.25, 0))],
    "house": [((0, -1.25), (0, 1.25))],
    "heart": [((0, -1.15), (0, 1.2))],
    "L": [],
}


def _sym_poly(kind):
    P = SHAPES[kind]
    if kind == "pentagon":
        lines = []
        for i in range(5):
            a = P[i]
            o = ((P[(i + 2) % 5][0] + P[(i + 3) % 5][0]) / 2, (P[(i + 2) % 5][1] + P[(i + 3) % 5][1]) / 2)
            lines.append(((a[0] * 1.2, a[1] * 1.2), (o[0] * 1.3, o[1] * 1.3)))
        return lines
    if kind == "equilateral":                    # 3 lines: each vertex to the middle of the opposite side
        g = (sum(p[0] for p in P) / 3, sum(p[1] for p in P) / 3)
        out = []
        for i in range(3):
            a, b, c = P[i], P[(i + 1) % 3], P[(i + 2) % 3]
            m = ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2)
            out.append(((g[0] + (a[0] - g[0]) * 1.22, g[1] + (a[1] - g[1]) * 1.22), (g[0] + (m[0] - g[0]) * 1.6, g[1] + (m[1] - g[1]) * 1.6)))
        return out
    if kind in ("hexagon", "octagon"):
        n = len(P)
        out = []
        for i in range(n // 2):
            a, c = P[i], P[i + n // 2]
            out.append(((a[0] * 1.2, a[1] * 1.2), (c[0] * 1.2, c[1] * 1.2)))
            m1 = ((P[i][0] + P[i + 1][0]) / 2, (P[i][1] + P[i + 1][1]) / 2)
            m2 = ((P[(i + n // 2) % n][0] + P[(i + n // 2 + 1) % n][0]) / 2, (P[(i + n // 2) % n][1] + P[(i + n // 2 + 1) % n][1]) / 2)
            out.append(((m1[0] * 1.3, m1[1] * 1.3), (m2[0] * 1.3, m2[1] * 1.3)))
        return out
    return SYM.get(kind, [])


def nsym(kind):
    return "many" if kind == "circle" else len(_sym_poly(kind))


def sshape(kind, s=120, lines=None, extra=(), write=False, show=None):
    """one 2D shape about 2s wide. lines: 'all' (dashed red lines of symmetry), a list of indexes into its lines, or
    None. extra = [((x1, y1), (x2, y2), color)] other lines (a wrong line to check). show: draw only, no lines."""
    pad = s * .35
    c = pad + s * 1.05
    X = lambda p: (c + p[0] * s, c + p[1] * s)
    st = f'fill="{FILLS[kind]}" stroke="{INK}" stroke-width="4" stroke-linejoin="round" data-cell="0"'
    if kind == "circle":
        b = f'<circle cx="{c}" cy="{c}" r="{s}" {st}/>'
        L = [((0, -1.25), (0, 1.25)), ((-1.25, 0), (1.25, 0))]
    elif kind == "heart":
        b = (f'<path d="M{c},{c + s * .95} C{c - s * 1.3},{c + s * .1} {c - s * .9},{c - s * 1.05} {c},{c - s * .45} '
             f'C{c + s * .9},{c - s * 1.05} {c + s * 1.3},{c + s * .1} {c},{c + s * .95} Z" {st}/>')
        L = SYM["heart"]
    else:
        b = f'<polygon points="{" ".join("%.1f,%.1f" % X(p) for p in SHAPES[kind])}" {st}/>'
        L = _sym_poly(kind)
    idx = range(len(L)) if lines == "all" else (lines or [])
    for i in idx:
        (a, d) = L[i]
        (x1, y1), (x2, y2) = X(a), X(d)
        b += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{RED}" stroke-width="4" stroke-dasharray="12 8"/>'
    for a, d, col in extra:
        (x1, y1), (x2, y2) = X(a), X(d)
        b += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="4" stroke-dasharray="12 8"/>'
    out = svg._svg(round(2 * c), round(2 * c), b)
    return W(out) if write else nc(out)


def shapes_row(kinds, s=70, gap=26, letters=True, lines=None, write=True, fs=34):
    """shapes in a row, a big letter under each (students draw lines or circle)."""
    pics = [sshape(k, s=s, lines=lines) for k in kinds]
    out = labeled(pics, gap=gap, fs=fs) if letters else hstack(*pics, gap=gap)
    return W(out) if write else nc(out)


def symgrid(cols, rows, cells, line, cell=40, write=True, done=False):
    """a square grid with some squares shaded and a dashed red line of symmetry. line = ('v', k) a vertical line k
    squares from the left, or ('h', k) from the top. done=True also shades the reflected squares (an answer)."""
    o = 6
    sh = set(cells)
    if done:
        for (cc, rr) in cells:
            sh.add((2 * line[1] - 1 - cc, rr) if line[0] == "v" else (cc, 2 * line[1] - 1 - rr))
    b = ""
    for (cc, rr) in sh:
        b += f'<rect x="{o + cc * cell}" y="{o + rr * cell}" width="{cell}" height="{cell}" fill="#7fb2e8" data-cell="0"/>'
    for cc in range(cols + 1):
        b += f'<line x1="{o + cc * cell}" y1="{o}" x2="{o + cc * cell}" y2="{o + rows * cell}" stroke="#8a9bb0" stroke-width="1.6"/>'
    for rr in range(rows + 1):
        b += f'<line x1="{o}" y1="{o + rr * cell}" x2="{o + cols * cell}" y2="{o + rr * cell}" stroke="#8a9bb0" stroke-width="1.6"/>'
    if line[0] == "v":
        x = o + line[1] * cell
        b += f'<line x1="{x}" y1="{o - 4}" x2="{x}" y2="{o + rows * cell + 4}" stroke="{RED}" stroke-width="5" stroke-dasharray="12 7"/>'
    else:
        y = o + line[1] * cell
        b += f'<line x1="{o - 4}" y1="{y}" x2="{o + cols * cell + 4}" y2="{y}" stroke="{RED}" stroke-width="5" stroke-dasharray="12 7"/>'
    out = svg._svg(2 * o + cols * cell, 2 * o + rows * cell, b)
    return W(out) if write else nc(out)


# ---------------------------------------------------------------- reflection / translation on a coordinate grid
def mgrid(xmax=10, ymax=10, cell=32, shape=(), image=(), mirror=None, pts=(), write=False, fill="#9ecbe8", ifill="#f6c35a", k=6.0):
    """a first-quadrant grid with a shape (list of (x, y) vertices, blue), an image (yellow) and a mirror line:
    ('x', 5) the vertical line x = 5 or ('y', 4) the horizontal line y = 4, dashed orange."""
    polys = []
    if shape:
        polys.append((list(shape), fill))
    if image:
        polys.append((list(image), ifill))
    kw = {}
    if mirror:
        kw["vline" if mirror[0] == "x" else "hline"] = mirror[1]
    if write:
        return plotgrid(xmax, ymax, cell=cell, k=k, polys=polys, pts=list(pts), **kw)
    return grid_plus(xmax, ymax, cell=cell, polys=polys, pts=list(pts), **kw)


def reflect(pts, mirror):
    ax, k = mirror
    return [(2 * k - x, y) if ax == "x" else (x, 2 * k - y) for x, y in pts]


def move(pts, dx, dy):
    return [(x + dx, y + dy) for x, y in pts]


# ---------------------------------------------------------------- volume
def layer_solid(l, w, h, s=30, col="A"):
    """a rectangular prism built from unit cubes (every cube drawn)."""
    return nc(cubes([(0, 0, 0, l, w, h, col)], s=s))


def one_layer(l, w, layers_hint=None, s=34, col="B"):
    """one layer of cubes; layers_hint draws faint outlines of the full height above it."""
    blocks = [(0, 0, 0, l, w, 1, col)]
    return nc(cubes(blocks, s=s))


def obj(kind, w=230, h=200, fs=26, label=None):
    """an everyday object to estimate: 'cylinder' (a can), 'cone', 'sphere' (a ball), 'box' (a cereal box),
    'pyramid', 'hexprism'. Plain drawings, no brands."""
    b = ""
    cx = w / 2
    if kind == "cylinder":
        rx, ry, top, bot = w * .32, w * .1, 24, h - 24
        b = (f'<path d="M{cx - rx},{top} L{cx - rx},{bot} A{rx},{ry} 0 0 0 {cx + rx},{bot} L{cx + rx},{top}" fill="#c4dff7" stroke="{INK}" stroke-width="3.4" data-cell="0"/>'
             f'<ellipse cx="{cx}" cy="{top}" rx="{rx}" ry="{ry}" fill="#e3f0fb" stroke="{INK}" stroke-width="3.4" data-cell="0"/>')
    elif kind == "cone":
        rx, ry, bot = w * .34, w * .1, h - 24
        b = (f'<path d="M{cx},16 L{cx + rx},{bot} A{rx},{ry} 0 0 1 {cx - rx},{bot} Z" fill="#fbe2a6" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round" data-cell="0"/>'
             f'<path d="M{cx - rx},{bot} A{rx},{ry} 0 0 0 {cx + rx},{bot}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="7 5"/>')
    elif kind == "sphere":
        r = min(w, h) * .42
        cy = h / 2
        b = (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fde2e2" stroke="{INK}" stroke-width="3.4" data-cell="0"/>'
             f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * .3}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="7 5"/>')
    elif kind == "pyramid":
        bot = h - 30
        b = (f'<polygon points="{cx},14 {cx + w * .4},{bot} {cx - w * .1},{bot + 18}" fill="#cdeac4" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round" data-cell="0"/>'
             f'<polygon points="{cx},14 {cx - w * .1},{bot + 18} {cx - w * .4},{bot - 8}" fill="#9ad38b" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round" data-cell="0"/>')
    elif kind == "box":
        bw, bh, d = w * .5, h * .72, w * .16
        x0, y0 = cx - bw / 2 - d / 2, 18 + d
        b = (f'<polygon points="{x0},{y0} {x0 + d},{y0 - d} {x0 + bw + d},{y0 - d} {x0 + bw},{y0}" fill="#fbe2a6" stroke="{INK}" stroke-width="3" data-cell="0"/>'
             f'<polygon points="{x0 + bw},{y0} {x0 + bw + d},{y0 - d} {x0 + bw + d},{y0 + bh - d} {x0 + bw},{y0 + bh}" fill="#d39a2a" stroke="{INK}" stroke-width="3" data-cell="0"/>'
             f'<rect x="{x0}" y="{y0}" width="{bw}" height="{bh}" fill="#f6c35a" stroke="{INK}" stroke-width="3" data-cell="0"/>')
    elif kind == "hexprism":
        r, ry, top, bot = w * .3, w * .1, 30, h - 30
        hx = [(cx + r * math.cos(math.radians(a)), ry * math.sin(math.radians(a))) for a in range(0, 360, 60)]
        side = " ".join(f"{x:.1f},{bot + y:.1f}" for x, y in hx[0:4])
        b = (f'<polygon points="{cx + r},{top} {cx + r},{bot} {side} {cx - r},{top}" fill="#e6d6f2" stroke="{INK}" stroke-width="3" data-cell="0"/>'
             f'<polygon points="{" ".join(f"{x:.1f},{top + y:.1f}" for x, y in hx)}" fill="#f3ebfa" stroke="{INK}" stroke-width="3" data-cell="0"/>')
        for x, y in hx[1:3]:
            b += f'<line x1="{x:.1f}" y1="{top + y:.1f}" x2="{x:.1f}" y2="{bot + y:.1f}" stroke="{INK}" stroke-width="2.4"/>'
    H = h
    if label:
        b += T(cx, h + fs, label, fs)
        H = h + fs + 10
    return nc(svg._svg(round(w), round(H), b))


# ---------------------------------------------------------------- dual bar graph
def dbar(cats, a, b_, step, top, key=("A", "B"), cols=("#2f6fd1", "#f2a33a"), ylab=None, title=None, cw=None, ph=300,
         fs=24, write=None, minor=None):
    """a dual (double) bar graph: categories along the bottom, 2 bars each (a in the first color, b_ in the second);
    a value None = no bar (students draw it). Gridlines every `step` (labeled), `minor` lighter lines between."""
    n = len(cats)
    cw = cw or max(96, min(150, 560 // n))
    x0, y0 = 70, 64
    Wd = cw * n
    Y = lambda v: y0 + ph - ph * v / top
    s = ""
    if title:
        s += T(x0 + Wd / 2, 24, title, fs + 2)
    # key
    kx = x0 + Wd / 2 - 150
    for i, (k, c) in enumerate(zip(key, cols) if b_ is not None else ()):
        s += f'<rect x="{kx + i * 170}" y="36" width="26" height="20" fill="{c}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
        s += T(kx + i * 170 + 34, 53, k, fs - 2, anchor="start")
    if minor:
        v = 0
        while v <= top + 1e-9:
            s += f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x0 + Wd}" y2="{Y(v):.1f}" stroke="#e3e8ef" stroke-width="1.2"/>'
            v += minor
    v = 0
    while v <= top + 1e-9:
        s += f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x0 + Wd}" y2="{Y(v):.1f}" stroke="#b9c4d2" stroke-width="1.6"/>'
        s += T(x0 - 10, Y(v) + fs * .36, f"{v:,g}", fs - 2, w="400", anchor="end")
        v += step
    for i, cat in enumerate(cats):
        cx = x0 + cw * (i + .5)
        bw = cw * .3
        pairs = ((a[i], cols[0]), (b_[i], cols[1])) if b_ is not None else ((a[i], cols[0]),)
        for j, (val, c) in enumerate(pairs):
            x = (cx - bw - 2 if j == 0 else cx + 2) if b_ is not None else cx - bw / 2
            if val is not None:
                s += f'<rect x="{x:.1f}" y="{Y(val):.1f}" width="{bw:.1f}" height="{ph * val / top:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
        s += T(cx, y0 + ph + fs + 6, cat, fs - 2, w="400")
    s += (f'<line x1="{x0}" y1="{y0 + ph}" x2="{x0 + Wd}" y2="{y0 + ph}" stroke="{INK}" stroke-width="3"/>'
          f'<line x1="{x0}" y1="{y0 - 6}" x2="{x0}" y2="{y0 + ph}" stroke="{INK}" stroke-width="3"/>')
    if ylab:
        xl = max(18, round(0.78 * (fs - 2) + 2))          # the turned title's tall letters stay inside the left edge
        s += (f'<text x="{xl}" y="{y0 + ph / 2}" font-family="Andika, sans-serif" font-size="{fs - 2}" font-weight="700" fill="{INK}" '
              f'text-anchor="middle" transform="rotate(-90 {xl} {y0 + ph / 2})">{ylab}</text>')
    out = svg._svg(round(x0 + Wd + 16), round(y0 + ph + fs + 18), s)
    wr = (None in a or (b_ is not None and None in b_)) if write is None else write
    return W(out) if wr else nc(out)


# ---------------------------------------------------------------- protractor
def protractor(deg, rot=0, R=230, fs=18, arms=True, label=None, ghost=None):
    """a protractor (semicircle, two scales: outer 0 on the left, inner 0 on the right) with its center on the vertex,
    the base along the arm at rot = 0 (the right arm on the inner 0). The second arm at deg (counterclockwise).
    Picture fixes (G5): a bigger protractor (R 200 -> 230) so the inner numbers do not run together, and the numbers
    are drawn over the red arms with a white outline, so an arm never strikes through the number it points to."""
    pad = 34
    cx, cy = pad + R, pad + R + 4
    b = (f'<path d="M{cx - R},{cy} A{R},{R} 0 0 1 {cx + R},{cy} Z" fill="#eaf3fc" fill-opacity="0.85" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
         f'<path d="M{cx - R * .62},{cy} A{R * .62},{R * .62} 0 0 1 {cx + R * .62},{cy}" fill="none" stroke="#8a9bb0" stroke-width="1.4"/>')
    nums = ""
    for d in range(0, 181):
        a = math.radians(d)
        ln = 16 if d % 10 == 0 else (10 if d % 5 == 0 else 5)
        x1, y1 = cx + R * math.cos(a), cy - R * math.sin(a)
        x2, y2 = cx + (R - ln) * math.cos(a), cy - (R - ln) * math.sin(a)
        b += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="{1.6 if d % 10 == 0 else .9}"/>'
        if d % 10 == 0:
            ro, ri = R - 32, R - 62
            fo = min(fs, round(0.86 * ro * math.pi / 18 / 1.68, 1))           # assessment fix 7: 3-digit numbers fit a 10 degree step
            fi = min(fs - 3, round(0.86 * ri * math.pi / 18 / 1.68, 1))
            nums += T(cx + ro * math.cos(a), cy - ro * math.sin(a) + fo * .36, 180 - d, fo, w="700")          # outer: 0 at left
            nums += T(cx + ri * math.cos(a), cy - ri * math.sin(a) + fi * .36, d, fi, w="400", fill=BLU)    # inner: 0 at right
    if arms:
        a1 = math.radians(deg)
        L_ = R + 24
        b += (f'<line x1="{cx}" y1="{cy}" x2="{cx + L_}" y2="{cy}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>'
              f'<line x1="{cx}" y1="{cy}" x2="{cx + L_ * math.cos(a1):.1f}" y2="{cy - L_ * math.sin(a1):.1f}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>')
    b += f'<line x1="{cx - R}" y1="{cy}" x2="{cx + R}" y2="{cy}" stroke="{INK}" stroke-width="2"/>'
    b += f'<g stroke="#ffffff" stroke-width="4.5" stroke-linejoin="round" paint-order="stroke">{nums}</g>'
    b += f'<circle cx="{cx}" cy="{cy}" r="6" fill="{INK}" data-cell="0"/>'
    if label:
        b += T(cx, cy + 34, label, fs + 8, fill=RED)
    return nc(svg._svg(round(2 * cx), round(cy + (44 if label else 14)), b))


def tools_clock(t, to=None):
    return {"k": "clock", "time": t, **({"to": to} if to else {})}


def lines3(fs=30):
    """3 lines with big letters: A horizontal, B vertical, C diagonal."""
    b = (f'<line x1="20" y1="90" x2="160" y2="90" stroke="{BLU}" stroke-width="6" stroke-linecap="round"/>'
         f'<line x1="270" y1="20" x2="270" y2="160" stroke="{BLU}" stroke-width="6" stroke-linecap="round"/>'
         f'<line x1="380" y1="30" x2="500" y2="150" stroke="{BLU}" stroke-width="6" stroke-linecap="round"/>'
         + T(90, 205, "A", fs) + T(270, 205, "B", fs) + T(440, 205, "C", fs))
    return nc(svg._svg(520, 220, b))


def dotgrid(cols=9, rows=7, cell=38):
    """a plain square grid to draw on (students write)."""
    o = 6
    b = ""
    for c in range(cols + 1):
        b += f'<line x1="{o + c * cell}" y1="{o}" x2="{o + c * cell}" y2="{o + rows * cell}" stroke="#9fb4c8" stroke-width="1.5"/>'
    for r in range(rows + 1):
        b += f'<line x1="{o}" y1="{o + r * cell}" x2="{o + cols * cell}" y2="{o + r * cell}" stroke="#9fb4c8" stroke-width="1.5"/>'
    return W(svg._svg(2 * o + cols * cell, 2 * o + rows * cell, b))


def big_pic(svg_text, k=4.5):
    """keep a reading picture (graph, protractor) about k grade-box-heights tall on the sheet, so the sheet moves
    problems to Extra Practice instead of shrinking the picture."""
    return sized(svg_text, k)
