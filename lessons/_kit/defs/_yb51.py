"""Shared helpers for year batch yb51 (G4 W22: draw lines and angles accurately, measure angles up to 180°, area of
rectangles, perimeter of rectangles, convert between metric and imperial units; G5 W22: area and perimeter, area of a
right-angled triangle, area of a triangle (counting squares), area of any triangle; K W23: fewer, more, same).
Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb41 note and sheet helpers and adds big, plain pictures: a protractor with an inner and an outer
scale, plain angles, a start line to draw on, rectangles and rectilinear shapes with side lengths, triangles on
squared paper, triangles with a base and a dashed perpendicular height, a centimeter ruler, a double number line for
unit conversions, and named rows of objects (K). Every picture uses svg._svg (width, height, viewBox)."""
import math
import re
import svg
from lessons import BOX, SBOX, lines, yes_no  # noqa: F401
from defs._yb41 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, pick, choices, TF, wq, Wm, calc, nc, W,  # noqa: F401
                        labeled, mc, tf_rows, INK, RED, YEL, GRN, BLU, finish, area, rect_cells, unit_sq, row_of, T)
from defs._yb37 import sf, sfrac  # noqa: F401
from defs._yb19 import named_rows  # noqa: F401

F = 'font-family="Andika, sans-serif"'
ARM = "#1f6fd1"
ARC = "#e0461f"
PFILL = "#e8f1fb"
SH = {"b": "#9ecbe8", "o": "#f7b77a", "g": "#a8d58f", "p": "#f4b6c2", "y": "#ffe27a", "v": "#cdb8ea"}


def _t(x, y, s, fs=24, color=INK, weight="700", anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def _pt(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


# ---------------------------------------------------------------- angles and the protractor
def protractor(deg=None, R=210, base="right", fs=17, arc=True, arms=True, mark=None):
    """a protractor (semicircle) with an outer scale (0 on the left) and an inner scale (0 on the right), numbers
    turned to face the center like a real protractor. deg: the angle drawn (blue arms from the center): base 'right'
    = one arm on the inner 0 line; base 'left' = one arm on the outer 0 line. mark: a red dot at this many degrees,
    read from the base side (for drawing: 'mark the degree')."""
    ext = R * 1.07
    pad = 10
    cx, cy = ext + pad, ext + pad
    ri = R - 72          # picture fixes (G4): was R - 84; the inner numbers get a longer arc (more room)
    b = (f'<path d="M{cx-R},{cy} A{R},{R} 0 0 1 {cx+R},{cy} Z" fill="{PFILL}" fill-opacity="0.85" stroke="{INK}" stroke-width="2.4"/>'
         f'<path d="M{cx-ri},{cy} A{ri},{ri} 0 0 1 {cx+ri},{cy}" fill="none" stroke="#7a8794" stroke-width="1.4"/>')
    for v in range(181):
        L = 18 if v % 10 == 0 else 12 if v % 5 == 0 else 6
        x1, y1 = _pt(cx, cy, R, v)
        x2, y2 = _pt(cx, cy, R - L, v)
        b += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="{1.8 if L > 6 else 0.9}"/>'
        if v % 10 == 0:
            xi, yi = _pt(cx, cy, ri - 6, v)
            xi2, yi2 = _pt(cx, cy, ri + 8, v)
            b += f'<line x1="{xi:.1f}" y1="{yi:.1f}" x2="{xi2:.1f}" y2="{yi2:.1f}" stroke="#7a8794" stroke-width="1.4"/>'
    import math as _m
    fo = min(fs, 0.86 * (R - 22 - fs * 0.5) * _m.pi / 18 / 1.68)        # assessment fix 7: 3-digit numbers fit a 10 degree step
    fi = min(fs * 0.86, 0.86 * (ri + 14 + fs * 0.36) * _m.pi / 18 / 1.68)
    # picture fixes (G4): "100110120130" still ran together (Andika digits are about 0.6 em wide): a 3-digit number
    # now takes at most 70% of its 10 degree step, so there is a clear gap between every 2 numbers on both scales.
    fo = min(fo, 0.70 * (R - 24) * _m.pi / 18 / 1.8)
    fi = min(fi, 0.70 * (ri + 14) * _m.pi / 18 / 1.8)
    for v in range(0, 181, 10):
        rot = 90 - v
        for r, val, f, col, wt in ((R - 22 - fo * 0.5, 180 - v, fo, INK, "700"), (ri + 14 + fi * 0.5, v, fi, "#2f5d93", "700")):
            x, y = _pt(cx, cy, r, v)
            if v in (0, 180):
                if val == 180: continue      # picture fixes (G4): the end "180" sat on top of "170"; the 0s stay
                x, y = _pt(cx, cy, r, 4 if v == 0 else 176)
            b += (f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{f:.1f}" font-weight="{wt}" fill="{col}" text-anchor="middle" letter-spacing="-0.8" '
                  f'dominant-baseline="middle" transform="rotate({rot} {x:.1f} {y:.1f})">{val}</text>')
    b += (f'<line x1="{cx-R}" y1="{cy}" x2="{cx+R}" y2="{cy}" stroke="{INK}" stroke-width="2.4"/>'
          f'<line x1="{cx}" y1="{cy-12}" x2="{cx}" y2="{cy}" stroke="{INK}" stroke-width="2"/>')
    if deg is not None and arms:
        a0 = 0 if base == "right" else 180
        a1 = deg if base == "right" else 180 - deg
        for a in (a0, a1):
            x, y = _pt(cx, cy, ext, a)
            b += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{ARM}" stroke-width="4.5" stroke-linecap="round"/>'
        if arc:
            r = 40
            lo, hi = min(a0, a1), max(a0, a1)
            x1, y1 = _pt(cx, cy, r, lo)
            x2, y2 = _pt(cx, cy, r, hi)
            b += f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 0 0 {x2:.1f},{y2:.1f}" fill="none" stroke="{ARC}" stroke-width="3.6"/>'
    if mark is not None:
        a1 = mark if base == "right" else 180 - mark
        x, y = _pt(cx, cy, R + 9, a1)
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{ARC}"/>'
        if deg is None:
            x2, y2 = _pt(cx, cy, ext, 0 if base == "right" else 180)
            b += f'<line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{ARM}" stroke-width="4.5" stroke-linecap="round"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="5.5" fill="{ARC}"/>'
    return nc(svg._svg(2 * cx, cy + pad, b))


def angle(deg, L=230, rot=0, arc=True, label=None, fs=30, write=False, flip=False):
    """a plain angle: two arms from one vertex. rot: the direction of the first arm (degrees, 0 = right).
    flip: the second arm turns clockwise. label: a letter by the arc."""
    a0 = rot
    a1 = rot - deg if flip else rot + deg
    pts = [(0, 0), _pt(0, 0, L, a0), _pt(0, 0, L, a1)]
    r = 40 if deg > 30 else 60
    arcp = [_pt(0, 0, r, a0 + (a1 - a0) * k / 24) for k in range(25)]
    allp = pts + arcp
    minx, maxx = min(p[0] for p in allp), max(p[0] for p in allp)
    miny, maxy = min(p[1] for p in allp), max(p[1] for p in allp)
    pad = 16 + (fs if label else 0)
    ox, oy = pad - minx, pad - miny
    P = [(x + ox, y + oy) for x, y in pts]
    b = "".join(f'<line x1="{P[0][0]:.1f}" y1="{P[0][1]:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="3.6" stroke-linecap="round"/>'
                for x, y in P[1:])
    if arc:
        if abs(deg - 90) < 0.1:
            u = _pt(0, 0, 26, a0); v = _pt(0, 0, 26, a1)
            q = (u[0] + v[0], u[1] + v[1])
            b += (f'<path d="M{u[0]+ox:.1f},{u[1]+oy:.1f} L{q[0]+ox:.1f},{q[1]+oy:.1f} L{v[0]+ox:.1f},{v[1]+oy:.1f}" '
                  f'fill="none" stroke="{ARC}" stroke-width="3"/>')
        else:
            d = "M" + " L".join(f"{x+ox:.1f},{y+oy:.1f}" for x, y in arcp)
            b += f'<path d="{d}" fill="none" stroke="{ARC}" stroke-width="3.2"/>'
    if label:
        x, y = _pt(0, 0, r + fs * 0.9, (a0 + a1) / 2)
        b += _t(x + ox, y + oy + fs * 0.36, label, fs)
    b += f'<circle cx="{P[0][0]:.1f}" cy="{P[0][1]:.1f}" r="4.5" fill="{INK}"/>'
    s = svg._svg(maxx - minx + 2 * pad, maxy - miny + 2 * pad, b)
    return W(s) if write else nc(s)


def start_line(L=300, rot=0, H=None, dot_left=True, label=None, fs=26):
    """a start line to draw an angle on: a line with a dot at its end (the vertex). The space above is for drawing."""
    H = H or int(L * 0.75)
    x0 = 30 if dot_left else L + 30
    x1 = L + 30 if dot_left else 30
    y = H - 24
    b = (f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="3.6" stroke-linecap="round"/>'
         f'<circle cx="{x0}" cy="{y}" r="6" fill="{ARC}"/>')
    if label:
        b += _t(L / 2 + 30, y + fs + 8, label, fs)
        H += fs + 6
    return W(svg._svg(L + 60, H, b))


def angle_set(degs, L=120, gap=36, fs=26, rots=None):
    """several plain angles in a row, A B C under them."""
    rots = rots or [0] * len(degs)
    return labeled([angle(d, L=L, rot=r) for d, r in zip(degs, rots)], gap=gap, fs=fs)


# ---------------------------------------------------------------- rectangles and rectilinear shapes
def _inside(pts, x, y):
    c = False
    n = len(pts)
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def shape(pts, labels=None, unit=40, fill="b", fs=24, corners=False, letter=None, dashed=(), marks=(), write=False,
          along=None):
    """a polygon from points in units [(x, y), ...] (y down), drawn `unit` px per unit. labels: {edge index: text}
    (edge i joins point i to point i+1), placed outside the edge. corners: right-angle marks in every 90° corner.
    dashed: [((x1, y1), (x2, y2)), ...] dashed lines (heights, cut lines). marks: [(x, y, dir)] right-angle marks at
    a point, dir = (dx1, dy1, dx2, dy2) unit directions of the two arms. letter: a big letter in the middle.
    along: {edge index: t} where along the edge its label sits first (0 = point i, 1 = point i+1; default 0.5). Picture
    fixes (G5): the 2 notch labels of an L-shape are moved apart, each to the open end of its own edge."""
    labels = labels or {}
    along = along or {}
    P = [(x * unit, y * unit) for x, y in pts]
    minx, maxx = min(p[0] for p in P), max(p[0] for p in P)
    miny, maxy = min(p[1] for p in P), max(p[1] for p in P)
    lw = max([len(re.sub("<[^>]+>", "", str(t))) for t in labels.values()] + [0]) * fs * 0.55
    padx, pady = 12 + lw, 12 + fs
    ox, oy = padx - minx, pady - miny
    Q = [(x + ox, y + oy) for x, y in P]
    pp = " ".join(f"{x:.1f},{y:.1f}" for x, y in Q)
    b = f'<polygon points="{pp}" fill="{SH.get(fill, fill)}" stroke="{INK}" stroke-width="3" stroke-linejoin="round" data-cell="0"/>'
    for (a, c) in dashed:
        b += (f'<line x1="{a[0]*unit+ox:.1f}" y1="{a[1]*unit+oy:.1f}" x2="{c[0]*unit+ox:.1f}" y2="{c[1]*unit+oy:.1f}" '
              f'stroke="{INK}" stroke-width="2.6" stroke-dasharray="9,6"/>')
    n = len(Q)
    k = 16
    if corners:
        for i in range(n):
            p0, p1, p2 = Q[i - 1], Q[i], Q[(i + 1) % n]
            u = (p0[0] - p1[0], p0[1] - p1[1]); v = (p2[0] - p1[0], p2[1] - p1[1])
            lu, lv = math.hypot(*u), math.hypot(*v)
            if lu and lv and abs(u[0] * v[0] + u[1] * v[1]) < 1e-6:
                u = (u[0] / lu * k, u[1] / lu * k); v = (v[0] / lv * k, v[1] / lv * k)
                mx, my = p1[0] + u[0] + v[0], p1[1] + u[1] + v[1]
                if _inside(Q, mx, my):
                    b += (f'<path d="M{p1[0]+u[0]:.1f},{p1[1]+u[1]:.1f} L{mx:.1f},{my:.1f} L{p1[0]+v[0]:.1f},{p1[1]+v[1]:.1f}" '
                          f'fill="none" stroke="{INK}" stroke-width="1.8"/>')
    for (x, y, d) in marks:
        X, Y = x * unit + ox, y * unit + oy
        u, v = (d[0] * k, d[1] * k), (d[2] * k, d[3] * k)
        b += (f'<path d="M{X+u[0]:.1f},{Y+u[1]:.1f} L{X+u[0]+v[0]:.1f},{Y+u[1]+v[1]:.1f} L{X+v[0]:.1f},{Y+v[1]:.1f}" '
              f'fill="none" stroke="{INK}" stroke-width="2"/>')
    placed = []
    for i, t in labels.items():
        (x1, y1), (x2, y2) = Q[i], Q[(i + 1) % n]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        L = math.hypot(x2 - x1, y2 - y1) or 1
        nx, ny = (y2 - y1) / L, -(x2 - x1) / L
        if _inside(Q, mx + nx * 6, my + ny * 6):
            nx, ny = -nx, -ny
        if isinstance(t, tuple):          # (text, "in"): put the label inside the shape (a height)
            t = t[0]; nx, ny = -nx, -ny
        tw = len(re.sub("<[^>]+>", "", str(t))) * fs * 0.55
        tries = [(t_, k_) for k_ in range(5) for t_ in ((along[i],) if i in along else ()) + (0.5, 0.7, 0.3)]
        for t_, k_ in tries:                      # slide along the edge, then push out, until it clears earlier labels
            ex, ey = x1 + (x2 - x1) * t_, y1 + (y2 - y1) * t_
            d = 12 + abs(nx) * tw / 2 + abs(ny) * fs * 0.5 + k_ * fs * 0.6
            lx = ex + nx * d
            ly = ey + ny * d + fs * 0.36
            bb = (lx - tw / 2, ly - fs * 0.8, lx + tw / 2, ly + fs * 0.1)
            if not any(bb[0] < o[2] and o[0] < bb[2] and bb[1] < o[3] and o[1] < bb[3] for o in placed):
                break
        placed.append(bb)
        b += _t(lx, ly, t, fs)
    if letter:
        cx = sum(p[0] for p in Q) / n; cy = sum(p[1] for p in Q) / n
        b += _t(cx, cy + fs * 0.5, letter, fs * 1.3)
    s = svg._svg(maxx - minx + 2 * padx, maxy - miny + 2 * pady, b)
    return W(s) if write else s


def rect(w, h, wl=None, hl=None, unit=40, fill="b", fs=34, letter=None, both=False):
    """a rectangle w by h units with its length under it and its width at the right (both: all 4 sides labeled)."""
    lab = {}
    if wl is not None: lab[2] = wl
    if hl is not None: lab[1] = hl
    if both:
        lab[0] = wl; lab[3] = hl
    return shape([(0, 0), (w, 0), (w, h), (0, h)], lab, unit=unit, fill=fill, fs=fs, corners=True, letter=letter)


def rects(*pics, gap=40, fs=28, letters=True):
    return labeled(list(pics), gap=gap, fs=fs) if letters else row_of(list(pics), gap)


# ---------------------------------------------------------------- squared paper with triangles
def grid_shape(cols, rows, polys, cell=36, key=True, fs=20, dashed=(), write=False, letters=None, on_top=False):
    """squared paper cols x rows with polygons drawn on it: polys = [(points in grid units, fill), ...].
    key: '1 cm' with arrows above the top right square. letters: [(x, y, 'A')] in grid units.
    on_top=True (picture fixes, G5): the grid lines are drawn again over the shapes in mid gray, so the squares
    inside a shape can be counted."""
    top = 36 if key else 6
    x0, y0 = 6, top
    b = ""
    for r in range(rows + 1):
        b += f'<line x1="{x0}" y1="{y0+r*cell}" x2="{x0+cols*cell}" y2="{y0+r*cell}" stroke="#a9b4bf" stroke-width="1.3"/>'
    for c in range(cols + 1):
        b += f'<line x1="{x0+c*cell}" y1="{y0}" x2="{x0+c*cell}" y2="{y0+rows*cell}" stroke="#a9b4bf" stroke-width="1.3"/>'
    for pts, fill in polys:
        pp = " ".join(f"{x0+x*cell:.1f},{y0+y*cell:.1f}" for x, y in pts)
        b += f'<polygon points="{pp}" fill="{SH.get(fill, fill)}" fill-opacity="0.85" stroke="{INK}" stroke-width="3" stroke-linejoin="round" data-cell="0"/>'
    if on_top and polys:
        for r in range(rows + 1):
            b += f'<line x1="{x0}" y1="{y0+r*cell}" x2="{x0+cols*cell}" y2="{y0+r*cell}" stroke="#7b8794" stroke-width="1.4"/>'
        for c in range(cols + 1):
            b += f'<line x1="{x0+c*cell}" y1="{y0}" x2="{x0+c*cell}" y2="{y0+rows*cell}" stroke="#7b8794" stroke-width="1.4"/>'
        for pts, fill in polys:
            pp = " ".join(f"{x0+x*cell:.1f},{y0+y*cell:.1f}" for x, y in pts)
            b += f'<polygon points="{pp}" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    for (a, c) in dashed:
        b += (f'<line x1="{x0+a[0]*cell:.1f}" y1="{y0+a[1]*cell:.1f}" x2="{x0+c[0]*cell:.1f}" y2="{y0+c[1]*cell:.1f}" '
              f'stroke="{INK}" stroke-width="2.6" stroke-dasharray="8,6"/>')
    for (x, y, t) in (letters or []):
        b += _t(x0 + x * cell, y0 + y * cell + fs * 0.4, t, fs * 1.3)
    if key:
        X = x0 + (cols - 1) * cell
        b += (f'<line x1="{X}" y1="{top-12}" x2="{X+cell}" y2="{top-12}" stroke="{INK}" stroke-width="1.8"/>'
              f'<line x1="{X}" y1="{top-18}" x2="{X}" y2="{top-6}" stroke="{INK}" stroke-width="1.8"/>'
              f'<line x1="{X+cell}" y1="{top-18}" x2="{X+cell}" y2="{top-6}" stroke="{INK}" stroke-width="1.8"/>'
              + _t(X - 8, top - 6, "1 cm", fs, anchor="end"))
    s = svg._svg(cols * cell + 12, top + rows * cell + 6, b)
    return W(s) if write else nc(s)


def tri(pts, base=None, height=None, foot=None, top=None, sides=None, unit=34, fill="b", fs=24, letter=None, extra=()):
    """a triangle with a base label (edge 0 = pts[0] to pts[1]), a dashed perpendicular height from `top` to `foot`
    (both in units) with its label beside it, and a right-angle mark at the foot. sides: {edge: label} for the other
    (slanted) sides. A right-angled triangle: give foot=None and put the height on an edge in `sides`."""
    lab = dict(sides or {})
    if base is not None:
        lab[0] = base
    dashed, marks = list(extra), []
    if foot is not None and top is not None:
        dashed.append((top, foot))
        bx, by = pts[1][0] - pts[0][0], pts[1][1] - pts[0][1]
        L = math.hypot(bx, by)
        ux, uy = bx / L, by / L
        hx, hy = top[0] - foot[0], top[1] - foot[1]
        Hh = math.hypot(hx, hy)
        vx, vy = hx / Hh, hy / Hh
        # mark on the side of the foot that lies on the base segment
        sgn = 1 if (foot[0] - pts[0][0]) * ux + (foot[1] - pts[0][1]) * uy < L - 0.5 else -1
        marks.append((foot[0], foot[1], (sgn * ux, sgn * uy, vx, vy)))
    s = shape(pts, lab, unit=unit, fill=fill, fs=fs, dashed=dashed, marks=marks, letter=letter, corners=foot is None)
    if height is not None and foot is not None:
        # height label: to the right of the dashed line, half way up
        m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', s)
        P = [(x * unit, y * unit) for x, y in pts]
        lw = max([len(re.sub("<[^>]+>", "", str(t))) for t in lab.values()] + [0]) * fs * 0.55
        ox = 12 + lw - min(p[0] for p in P)
        oy = 12 + fs - min(p[1] for p in P)
        left = foot[0] > (pts[0][0] + pts[1][0]) / 2          # put the label on the wider side of the triangle
        lo_, hi_ = min(pts[0][0], pts[1][0]), max(pts[0][0], pts[1][0])
        if foot[0] > hi_ + 0.01 or foot[0] < lo_ - 0.01:      # picture fixes (G5): a height outside the triangle is
            left = foot[0] < lo_                              # labeled on its outer side, away from the slanted side
        mx = (top[0] + foot[0]) / 2 * unit + ox + (-10 if left else 10)
        my = (top[1] * 0.35 + foot[1] * 0.65) * unit + oy + fs * 0.36
        lab = (f'<text x="{mx:.1f}" y="{my:.1f}" {F} font-size="{fs}" font-weight="700" fill="{INK}" text-anchor="{"end" if left else "start"}" '
               f'stroke="white" stroke-width="7" paint-order="stroke" stroke-linejoin="round">{height}</text>')
        s = s.replace("</svg>", lab + "</svg>")
    return s


# ---------------------------------------------------------------- measuring
def ruler_cm(n=10, start=0, end=None, cm=46, fs=22, obj="line"):
    """a centimeter ruler 0 to n with millimeter marks; a blue line (or ribbon) above it from `start` to `end` cm."""
    x0, y0 = 20, 46
    w = n * cm
    b = f'<rect x="{x0-12}" y="{y0}" width="{w+24}" height="70" rx="6" fill="#fff4c2" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
    for i in range(n * 10 + 1):
        x = x0 + i * cm / 10
        L = 26 if i % 10 == 0 else 17 if i % 5 == 0 else 10
        b += f'<line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y0+L}" stroke="{INK}" stroke-width="{1.8 if L > 10 else 0.9}"/>'
        if i % 10 == 0:
            b += _t(x, y0 + 50, i // 10, fs)
    b += _t(x0 + w - 4, y0 + 66, "cm", fs * 0.7, anchor="end")
    if end is not None:
        xa, xb = x0 + start * cm, x0 + end * cm
        if obj == "ribbon":
            b += f'<rect x="{xa:.1f}" y="{y0-30}" width="{xb-xa:.1f}" height="22" fill="#e85d9a" stroke="{INK}" stroke-width="2" data-cell="0"/>'
        else:
            b += f'<line x1="{xa:.1f}" y1="{y0-12}" x2="{xb:.1f}" y2="{y0-12}" stroke="{ARM}" stroke-width="6" stroke-linecap="butt"/>'
        b += (f'<line x1="{xa:.1f}" y1="{y0-40}" x2="{xa:.1f}" y2="{y0}" stroke="{ARM}" stroke-width="1.4" stroke-dasharray="4,3"/>'
              f'<line x1="{xb:.1f}" y1="{y0-40}" x2="{xb:.1f}" y2="{y0}" stroke="{ARM}" stroke-width="1.4" stroke-dasharray="4,3"/>')
    return nc(svg._svg(w + 40, y0 + 78, b))


def dnl(top, bot, top_vals, bot_vals, unit=None, w=600, fs=24, gap=86):
    """a double number line: two aligned lines (top unit over bottom unit). top_vals / bot_vals: the labels at equal
    steps (None = an empty box to write in). top, bot: the unit names at the left."""
    n = len(top_vals)
    x0, lx = 120, 110
    step = (w - x0 - 60) / (n - 1)
    y1 = 62 if None in top_vals else 40
    y2 = y1 + gap
    b = (f'<line x1="{x0-10}" y1="{y1}" x2="{x0+(n-1)*step+20}" y2="{y1}" stroke="{INK}" stroke-width="3"/>'
         f'<line x1="{x0-10}" y1="{y2}" x2="{x0+(n-1)*step+20}" y2="{y2}" stroke="{INK}" stroke-width="3"/>'
         + _t(lx - 20, y1 + 8, top, fs, anchor="end") + _t(lx - 20, y2 + 8, bot, fs, anchor="end"))
    for i in range(n):
        x = x0 + i * step
        b += (f'<line x1="{x:.1f}" y1="{y1-10}" x2="{x:.1f}" y2="{y1+10}" stroke="{INK}" stroke-width="2.4"/>'
              f'<line x1="{x:.1f}" y1="{y2-10}" x2="{x:.1f}" y2="{y2+10}" stroke="{INK}" stroke-width="2.4"/>')
        for v, y, up in ((top_vals[i], y1, True), (bot_vals[i], y2, False)):
            ty = y - 18 if up else y + 18 + fs * 0.8
            if v is None:
                bw = max(56, step - 14)
                by = y - 50 if up else y + 14
                b += f'<rect x="{x-bw/2:.1f}" y="{by}" width="{bw:.1f}" height="36" rx="4" fill="white" stroke="#555" stroke-width="2" data-cell="1"/>'
            else:
                b += _t(x, ty, v, fs)
    s = svg._svg(w, y2 + 60, b)
    return W(s) if (None in top_vals or None in bot_vals) else nc(s)


def fact_card(text, w=560, h=64, fs=28, fill="#e9f5d7"):
    """a fact box: '1 inch ≈ 2.5 cm'."""
    b = (f'<rect x="4" y="4" width="{w-8}" height="{h-8}" rx="12" fill="{fill}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
         + _t(w / 2, h / 2 + fs * 0.36, text, fs))
    return svg._svg(w, h, b)


# ---------------------------------------------------------------- K: named rows to compare
def krow(kind, n, s=50, gap=10, col=None, slots=0):
    """n pictures in one row, lined up from the left (so rows can be matched one to one). slots: empty dashed
    places after them (to draw in)."""
    from defs._cc_b1 import obj
    b = ""
    for i in range(n):
        cx = 6 + s / 2 + i * (s + gap)
        b += obj(kind, cx, 6 + s / 2, s * 0.9, col) if kind != "cube" else (
            f'<rect x="{cx-s*0.42:.1f}" y="{6+s*0.08:.1f}" width="{s*0.84:.1f}" height="{s*0.84:.1f}" rx="4" fill="{col or GRN}" stroke="{INK}" stroke-width="2"/>')
    tot = n + slots
    for i in range(n, tot):
        cx = 6 + s / 2 + i * (s + gap)
        b += f'<rect x="{cx-s*0.42:.1f}" y="{6+s*0.08:.1f}" width="{s*0.84:.1f}" height="{s*0.84:.1f}" rx="6" fill="white" stroke="#888" stroke-width="2" stroke-dasharray="6,4" data-cell="1"/>'
    s_ = svg._svg(12 + max(tot, 1) * (s + gap) - gap, s + 12, b)
    return W(s_) if slots else nc(s_)


def kcompare(rows, kind="cube", s=50, fs=30, cols=(GRN, BLU, RED)):
    """named rows: rows = [("Ali", 5), ("Sara", 7)] (or (name, n, slots)). The rows line up from the left."""
    out = []
    for i, r in enumerate(rows):
        name, n = r[0], r[1]
        sl = r[2] if len(r) > 2 else 0
        out.append((name, krow(kind, n, s=s, col=cols[i % len(cols)] if kind in ("cube", "counter") else None, slots=sl)))
    p = named_rows(out, fs=fs, lw=max(len(n) for n, *_ in rows) * fs * 0.62 + 18, gap=18)
    return W(p) if any(len(r) > 2 and r[2] for r in rows) else nc(p)


def kbox(kind, n, w=300, h=130, s=48, seed=3, label=None, fs=30):
    """a box with n pictures spread out in it (not in a line), a letter under it."""
    import random
    from defs._cc_b1 import obj
    rnd = random.Random(seed)
    cols = max(1, min(n, round((n * w / h) ** 0.5)))
    rws = (n + cols - 1) // cols
    cw, ch = (w - 12) / cols, (h - 12) / max(rws, 1)
    cells = [(c, r) for r in range(rws) for c in range(cols)]
    rnd.shuffle(cells)
    b = f'<rect x="3" y="3" width="{w}" height="{h}" rx="12" fill="#f6f9fc" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
    for c, r in cells[:n]:
        jx, jy = rnd.uniform(-0.18, 0.18) * cw, rnd.uniform(-0.18, 0.18) * ch
        b += obj(kind, 9 + c * cw + cw / 2 + jx, 9 + r * ch + ch / 2 + jy, min(s, cw * 0.82, ch * 0.82))
    H = h + 6
    if label:
        b += _t(3 + w / 2, h + fs + 12, label, fs)
        H += fs + 12
    return nc(svg._svg(w + 6, H, b))


def kboxes(*specs, w=190, h=190, s=50, gap=30):
    """boxes of pictures side by side, A B C under them: specs = (kind, n), ..."""
    return row_of([kbox(k, n, w=w, h=h, s=s, seed=7 + i, label=chr(65 + i)) for i, (k, n) in enumerate(specs)], gap)


def tf_blank(n=0, cell=56, col=RED):
    """a ten frame with n counters; the rest empty to draw in."""
    b = ""
    for i in range(10):
        x, y = 4 + (i % 5) * cell, 4 + (i // 5) * cell
        b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2.4" data-cell="1"/>'
        if i < n:
            b += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*0.37}" fill="{col}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    s = svg._svg(8 + 5 * cell, 8 + 2 * cell, b)
    return W(s) if n < 10 else nc(s)


def space(w=560, h=240, dot=None):
    """an empty drawing space with a light border (draw lines and angles here). dot: (x, y) a start point."""
    b = f'<rect x="3" y="3" width="{w-6}" height="{h-6}" rx="10" fill="white" stroke="#9aa7b4" stroke-width="1.6" stroke-dasharray="7,5"/>'
    if dot:
        b += f'<circle cx="{dot[0]}" cy="{dot[1]}" r="6" fill="{ARC}"/>'
    return W(svg._svg(w, h, b))
