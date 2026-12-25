"""Shared helpers for year batch yb48 (G3 W21: perimeter of a rectangle, perimeter of rectilinear shapes, perimeter of
regular polygons, identify angles, understand angles as turns, equivalent lengths km and m; G4 W21: understand and use
degrees, kilograms and kilometers, millimeters and milliliters, convert units of length). Not a lesson (the leading
underscore keeps it from auto-loading).
Re-exports the yb40 / yb23 / yb18 note and sheet helpers and adds big, plain pictures: labeled rectangles, rectilinear
shapes (plain or on a square grid), regular polygons with equal-side marks, angles (with a right-angle square), turn
pictures, degree circles, a km bar, double number lines, conversion tables and mm rulers. Every picture uses svg._svg."""
import math
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb40 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, pick, choices, TF, wq, Wm, nc, W,  # noqa: F401
                        calc, mc, tf_rows, T, place, turn, arrow, F, INK, RED, YEL, GRN, BLU)

GREY = "#8d98a4"
FILL = "#fdf0c8"
BLUE_L = "#cfe6fa"
GRIDC = "#b9c6d3"


def svgw(w, h, b, write=False):
    out = nc(svg._svg(round(w), round(h), b))
    return W(out) if write else out


def _lab(x, y, t, fs, col=INK):
    return T(x, y + fs * 0.36, t, fs, fill=col)


def _tick(x1, y1, x2, y2, n=1, L=14, col=INK):
    """n small equal-side tick marks across the middle of the segment."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    d = math.hypot(dx, dy) or 1
    ux, uy = dx / d, dy / d
    nx, ny = -uy, ux
    b = ""
    for i in range(n):
        o = (i - (n - 1) / 2) * 8
        cx, cy = mx + ux * o, my + uy * o
        b += (f'<line x1="{cx - nx * L / 2:.1f}" y1="{cy - ny * L / 2:.1f}" x2="{cx + nx * L / 2:.1f}" y2="{cy + ny * L / 2:.1f}" '
              f'stroke="{col}" stroke-width="3"/>')
    return b


# ---------------------------------------------------------------- rectangles and rectilinear shapes
def poly(pts, labels=None, unit="cm", scale=40, fs=30, fill=FILL, grid=False, ticks=None, right=False, write=False, pad=None):
    """a polygon from integer (or real) points (x right, y down), scaled by `scale` px per unit. labels: one per side
    (side i goes from pts[i] to pts[i+1]): a string, a number (gets the unit), None (no label) or "auto" for all sides
    (the true length with the unit). grid=True draws a square grid (1 square = 1 unit) behind it. tick marks: list of check
    counts per side (equal-side marks). right=True marks every corner with a small right-angle square."""
    n = len(pts)
    P = [(x * scale, y * scale) for x, y in pts]
    area = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n))
    sgn = 1 if area > 0 else -1
    bx = [p[0] for p in P]
    by = [p[1] for p in P]
    labs = []
    order = sorted(range(n), key=lambda i: abs(P[(i + 1) % n][1] - P[i][1]) >= 1e-9)   # horizontal sides first
    for i in order:
        if labels is None: break
        lab = labels if labels == "auto" else labels[i]
        if lab is None: continue
        if lab == "auto":
            L_ = math.hypot(pts[(i + 1) % n][0] - pts[i][0], pts[(i + 1) % n][1] - pts[i][1])
            lab = f"{L_:g} {unit}"
        elif isinstance(lab, (int, float)):
            lab = f"{lab:g} {unit}"
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1
        d = math.hypot(dx, dy) or 1
        nx, ny = dy / d * sgn, -dx / d * sgn        # outward normal
        ux, uy = dx / d, dy / d
        hw = len(str(lab)) * fs * 0.29            # half the text width
        off = fs * 0.75 + abs(nx) * hw
        lx, ly = (x1 + x2) / 2 + nx * off, (y1 + y2) / 2 + ny * off
        ux, uy = dx / d, dy / d
        def clear(x, y):
            return not any(abs(a[0] - x) < a[3] + hw + 6 and abs(a[1] - y) < fs * 1.1 for a in labs)
        if not clear(lx, ly):
            mx0, my0 = (x1 + x2) / 2, (y1 + y2) / 2
            cands = []
            for k in range(1, 10):
                st = k * fs * 0.4
                for sd in (1, -1):
                    cx_, cy_ = lx + ux * sd * st, ly + uy * sd * st
                    t = (cx_ - mx0) * ux + (cy_ - my0) * uy           # stay beside the side
                    if abs(t) <= d / 2: cands.append((cx_, cy_))
                cands.append((lx + nx * st, ly + ny * st))
            for cx_, cy_ in cands:
                if clear(cx_, cy_):
                    lx, ly = cx_, cy_
                    break
        labs.append((lx, ly, str(lab), hw))
        bx += [lx - hw - 4, lx + hw + 4]
        by += [ly - fs * 0.6, ly + fs * 0.6]
    pad = pad if pad is not None else 12
    if grid: pad = max(pad, scale * 0.6)
    minx, miny = min(bx) - pad, min(by) - pad
    Wd, Hd = max(bx) + pad - minx, max(by) + pad - miny
    b = ""
    gl = ""
    if grid:
        # picture fixes (G4): an even grid of whole squares (no ragged ends), drawn again over the fill so every
        # square inside the shape can be counted.
        gx0, gx1 = math.ceil(minx / scale) * scale, math.floor((minx + Wd) / scale) * scale
        gy0, gy1 = math.ceil(miny / scale) * scale, math.floor((miny + Hd) / scale) * scale
        gx = gx0
        while gx <= gx1 + 1e-6:
            gl += f'<line x1="{gx - minx:.1f}" y1="{gy0 - miny:.1f}" x2="{gx - minx:.1f}" y2="{gy1 - miny:.1f}" stroke="{GRIDC}" stroke-width="1.4"/>'
            gx += scale
        gy = gy0
        while gy <= gy1 + 1e-6:
            gl += f'<line x1="{gx0 - minx:.1f}" y1="{gy - miny:.1f}" x2="{gx1 - minx:.1f}" y2="{gy - miny:.1f}" stroke="{GRIDC}" stroke-width="1.4"/>'
            gy += scale
        b += gl
    P = [(x - minx, y - miny) for x, y in P]
    pp = " ".join(f"{x:.1f},{y:.1f}" for x, y in P)
    b += f'<polygon points="{pp}" fill="{fill}" stroke="{INK}" stroke-width="4" stroke-linejoin="round" data-cell="0"/>'
    if grid:
        b += gl + f'<polygon points="{pp}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    if right:
        q = min(16, scale * 0.35)
        for i in range(n):
            a, c, d = P[i - 1], P[i], P[(i + 1) % n]
            u = ((a[0] - c[0]), (a[1] - c[1])); v = ((d[0] - c[0]), (d[1] - c[1]))
            lu, lv = math.hypot(*u) or 1, math.hypot(*v) or 1
            u = (u[0] / lu * q, u[1] / lu * q); v = (v[0] / lv * q, v[1] / lv * q)
            cross = u[0] * v[1] - u[1] * v[0]
            if abs(u[0] * v[0] + u[1] * v[1]) < 1e-6 and cross * sgn < 0:   # a convex (inside) right angle
                b += (f'<path d="M{c[0] + u[0]:.1f},{c[1] + u[1]:.1f} L{c[0] + u[0] + v[0]:.1f},{c[1] + u[1] + v[1]:.1f} '
                      f'L{c[0] + v[0]:.1f},{c[1] + v[1]:.1f}" fill="none" stroke="{INK}" stroke-width="2"/>')
    if ticks:
        for i in range(n):
            if ticks[i]:
                (x1, y1), (x2, y2) = P[i], P[(i + 1) % n]
                b += _tick(x1, y1, x2, y2, ticks[i])
    for lx, ly, t, _hw in labs:
        b += _lab(lx - minx, ly - miny, t, fs, RED if t.startswith("?") else INK)
    return svgw(Wd, Hd, b, write)


def rect(l, w, unit="cm", labels="lw", scale=None, fs=34, fill=FILL, grid=False, ticks=False, maxw=250, maxh=125):
    """a rectangle l long and w wide. labels: "lw" (top and left), "all", "none", or a list [top, right, bottom, left]."""
    sc = scale or min(maxw / l, maxh / w, 60)
    pts = [(0, 0), (l, 0), (l, w), (0, w)]
    if labels == "lw": lab = [l, None, None, w]
    elif labels == "all": lab = [l, w, l, w]
    elif labels == "none": lab = None
    else: lab = labels
    return poly(pts, lab, unit, sc, fs, fill, grid, [1, 2, 1, 2] if ticks else None, right=not grid)


def square(s, unit="cm", fs=32, ticks=True, size=170):
    sc = size / s
    return poly([(0, 0), (s, 0), (s, s), (0, s)], [s, None, None, None], unit, sc, fs, FILL, False,
                [1, 1, 1, 1] if ticks else None, right=True)


def gridshape(pts, scale=44, fill=FILL):
    """a rectilinear shape drawn on a square grid (1 square = 1 cm), no labels."""
    return poly(pts, None, scale=scale, fill=fill, grid=True)


# ---------------------------------------------------------------- regular polygons
def regpoly(n, side=None, unit="cm", R=100, fs=40, ticks=True, fill=FILL, labels=None, irregular=None):
    """a regular polygon with n sides, flat bottom; `side` labels the bottom side; tick marks marks every side as equal.
    irregular: list of n radii factors to draw a NOT regular polygon (non-example)."""
    pts = []
    rot = math.pi / 2 - math.pi / n
    for i in range(n):
        a = rot + 2 * math.pi * i / n
        r = R * (irregular[i] if irregular else 1)
        pts.append((r * math.cos(a), r * math.sin(a)))
    # side 0 goes from pts[0] to pts[1]: with rot it is the bottom side
    lab = labels if labels is not None else ([side] + [None] * (n - 1) if side is not None else None)
    return poly(pts, lab, unit, 1, fs, fill, False, [1] * n if ticks else None)


# ---------------------------------------------------------------- angles
def angle(deg, rot=0, R=150, mark=True, arc=True, label=None, fs=34, dot=True, col=INK, w=None):
    """an angle: one arm along rot (degrees, counterclockwise from the right), the other at rot + deg. A small square
    at a right angle, otherwise an arc. label: text inside the arc (e.g. "a" or "90°")."""
    a0, a1 = math.radians(rot), math.radians(rot + deg)
    ends = [(R * math.cos(a0), -R * math.sin(a0)), (R * math.cos(a1), -R * math.sin(a1))]
    xs = [0] + [e[0] for e in ends]
    ys = [0] + [e[1] for e in ends]
    if arc or label:
        for t in range(0, 101, 10):
            aa = a0 + (a1 - a0) * t / 100
            xs.append(R * .35 * math.cos(aa)); ys.append(-R * .35 * math.sin(aa))
    pad = 22
    ox, oy = pad - min(xs), pad - min(ys)
    Wd, Hd = max(xs) - min(xs) + 2 * pad, max(ys) - min(ys) + 2 * pad
    b = ""
    for ex, ey in ends:
        b += f'<line x1="{ox:.1f}" y1="{oy:.1f}" x2="{ox + ex:.1f}" y2="{oy + ey:.1f}" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'
    if mark and deg == 90:
        q = R * 0.16
        u = (q * math.cos(a0), -q * math.sin(a0)); v = (q * math.cos(a1), -q * math.sin(a1))
        b += (f'<path d="M{ox + u[0]:.1f},{oy + u[1]:.1f} L{ox + u[0] + v[0]:.1f},{oy + u[1] + v[1]:.1f} L{ox + v[0]:.1f},{oy + v[1]:.1f}" '
              f'fill="none" stroke="{BLU}" stroke-width="3"/>')
    elif arc and deg != 180:
        r = R * 0.24
        x0, y0 = ox + r * math.cos(a0), oy - r * math.sin(a0)
        x1, y1 = ox + r * math.cos(a1), oy - r * math.sin(a1)
        b += f'<path d="M{x0:.1f},{y0:.1f} A{r:.1f},{r:.1f} 0 {1 if deg > 180 else 0} 0 {x1:.1f},{y1:.1f}" fill="none" stroke="{BLU}" stroke-width="3.5"/>'
    if label:
        m = (a0 + a1) / 2
        lr = R * 0.45
        b += _lab(ox + lr * math.cos(m), oy - lr * math.sin(m), label, fs, BLU)
    if dot:
        b += f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="6" fill="{INK}" data-cell="0"/>'
    return svgw(Wd, Hd, b)


def angles_row(specs, R=110, gap=30, fs=40, letters=True, h=None, cols=None, mark=True):
    """several angles in a grid (2 per row when there are 3 or more), a big letter under each.
    specs: [(deg, rot), ...] or degrees. mark=False: no square on a right angle (the student finds it)."""
    pics = [angle(*(s if isinstance(s, tuple) else (s, 0)), R=R, mark=mark, arc=mark) for s in specs]
    cols = cols or (2 if len(pics) >= 3 else len(pics))
    cw = max(_wh(p)[0] for p in pics)
    ch = h or max(_wh(p)[1] for p in pics)
    rowh = ch + (fs * 1.5 if letters else 0) + 16
    b = ""
    for i, p in enumerate(pics):
        w_, h_ = _wh(p)
        x0 = (i % cols) * (cw + gap)
        y0 = (i // cols) * rowh
        inner, _ = place(p, x0 + (cw - w_) / 2, y0 + (ch - h_) / 2)
        b += inner
        if letters:
            b += _lab(x0 + cw / 2, y0 + ch + fs * 0.75, "ABCDEFG"[i], fs)
    rows = (len(pics) + cols - 1) // cols
    return svgw(cols * (cw + gap) - gap, rows * rowh - 16, b)


def _wh(s):
    import re
    m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', s)
    return float(m.group(1)), float(m.group(2))


def draw_space(w=340, h=230, dots=True, cell=34):
    """dot paper to draw angles on (students write into it)."""
    b = ""
    if dots:
        for x in range(int(cell / 2), w, cell):
            for y in range(int(cell / 2), h, cell):
                b += f'<circle cx="{x}" cy="{y}" r="3" fill="#9aa6b2"/>'
    return W(svg._svg(w, h, b))


def shape_angles(kind="trap", fs=30):
    """a shape with its angles lettered inside (to sort into right, acute, obtuse). kind: 'trap' (2 right, 1 acute,
    1 obtuse), 'tri' (right triangle), 'pent' (a house shape: 3 obtuse... )."""
    if kind == "trap":
        pts = [(0, 0), (5, 0), (7, 4), (0, 4)]          # top-left right, top-right obtuse, bottom-right acute, bottom-left right
        P = [(30 + x * 50, 30 + y * 50) for x, y in pts]
        labs = ["a", "b", "c", "d"]
    elif kind == "house":
        pts = [(0, 2), (3, 0), (6, 2), (6, 5), (0, 5)]
        P = [(30 + x * 80, 30 + y * 80) for x, y in pts]
        labs = ["a", "b", "c", "d", "e"]
    else:  # right triangle
        pts = [(0, 0), (0, 4), (6, 4)]
        P = [(30 + x * 50, 30 + y * 50) for x, y in pts]
        labs = ["a", "b", "c"]
    n = len(P)
    pp = " ".join(f"{x:.1f},{y:.1f}" for x, y in P)
    b = f'<polygon points="{pp}" fill="{FILL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round" data-cell="0"/>'
    cx, cy = sum(p[0] for p in P) / n, sum(p[1] for p in P) / n
    for i, ((x, y), lab) in enumerate(zip(P, labs)):
        dx, dy = cx - x, cy - y
        d = math.hypot(dx, dy)
        (ax, ay), (bx, by) = P[i - 1], P[(i + 1) % n]
        u, v = (ax - x, ay - y), (bx - x, by - y)
        if abs(u[0] * v[0] + u[1] * v[1]) < 1e-6:          # picture fixes G3: a right angle gets its square mark
            lu, lv = math.hypot(*u), math.hypot(*v)
            q = 16
            p1 = (x + u[0] / lu * q, y + u[1] / lu * q); p3 = (x + v[0] / lv * q, y + v[1] / lv * q)
            p2 = (p1[0] + v[0] / lv * q, p1[1] + v[1] / lv * q)
            b += (f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" fill="none" '
                  f'stroke="{INK}" stroke-width="2.5"/>')
        b += _lab(x + dx / d * 46, y + dy / d * 46, lab, fs, BLU)
    Wd = max(p[0] for p in P) + 30
    Hd = max(p[1] for p in P) + 30
    return svgw(Wd, Hd, b)


# ---------------------------------------------------------------- turns and degrees
def turn_deg(frac, R=110, fs=34, label=None, start=90, cw=True, show_deg=True):
    """a circle with the turn shaded as a sector from the start arm (start: degrees, 90 = up), clockwise.
    frac 0.25, 0.5, 0.75 or 1. label: text under the circle (e.g. "90°")."""
    cx, cy = R + 20, R + 20
    b = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="white" stroke="{GREY}" stroke-width="3" data-cell="0"/>'
    a0 = math.radians(start)
    sgn = -1 if cw else 1
    a1 = a0 + sgn * 2 * math.pi * frac
    if frac >= 1:
        b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{BLUE_L}" stroke="{BLU}" stroke-width="3" data-cell="0"/>'
    else:
        x0, y0 = cx + R * math.cos(a0), cy - R * math.sin(a0)
        x1, y1 = cx + R * math.cos(a1), cy - R * math.sin(a1)
        large = 1 if frac > 0.5 else 0
        sweep = 1 if cw else 0
        b += (f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{R},{R} 0 {large} {sweep} {x1:.1f},{y1:.1f} Z" fill="{BLUE_L}" '
              f'stroke="{BLU}" stroke-width="3" data-cell="0"/>')
    for a in (a0, a1):
        b += f'<line x1="{cx}" y1="{cy}" x2="{cx + R * math.cos(a):.1f}" y2="{cy - R * math.sin(a):.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    if frac == 0.25:
        q = 18
        u = (q * math.cos(a0), -q * math.sin(a0)); v = (q * math.cos(a1), -q * math.sin(a1))
        b += (f'<path d="M{cx + u[0]:.1f},{cy + u[1]:.1f} L{cx + u[0] + v[0]:.1f},{cy + u[1] + v[1]:.1f} L{cx + v[0]:.1f},{cy + v[1]:.1f}" '
              f'fill="none" stroke="{INK}" stroke-width="2.5"/>')
    b += f'<circle cx="{cx}" cy="{cy}" r="6" fill="{INK}" data-cell="0"/>'
    H = 2 * R + 40
    if label:
        b += _lab(cx, H + fs * 0.6, label, fs)
        H += fs * 1.4
    return svgw(2 * R + 40, H, b)


def turns_row(fracs, R=80, gap=36, labels=None, fs=30):
    pics = [turn_deg(f, R=R, label=(labels[i] if labels else None), fs=fs) for i, f in enumerate(fracs)]
    x, b, H = 0, "", max(_wh(p)[1] for p in pics)
    for p in pics:
        w_, h_ = _wh(p)
        inner, _ = place(p, x, 0)
        b += inner
        x += w_ + gap
    return svgw(x - gap, H, b)


def compass4(fs=34, R=120, face=None):
    """a big compass: N, E, S, W around a circle; face: a red arrow pointing to 'N', 'E', 'S' or 'W'."""
    c = R + fs * 1.4
    b = f'<circle cx="{c}" cy="{c}" r="{R}" fill="white" stroke="{GREY}" stroke-width="3" data-cell="0"/>'
    for t, (dx, dy) in {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}.items():
        b += f'<line x1="{c}" y1="{c}" x2="{c + dx * R:.1f}" y2="{c + dy * R:.1f}" stroke="{GRIDC}" stroke-width="2"/>'
        b += _lab(c + dx * (R + fs * 0.8), c + dy * (R + fs * 0.8), t, fs)
    if face:
        dx, dy = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}[face]
        ex, ey = c + dx * R * 0.8, c + dy * R * 0.8
        b += f'<line x1="{c}" y1="{c}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{RED}" stroke-width="9" stroke-linecap="round"/>'
        ang = math.atan2(dy, dx)
        hl = 26
        p1 = (ex + hl * math.cos(ang), ey + hl * math.sin(ang))
        p2 = (ex + hl * .8 * math.cos(ang + 2.3), ey + hl * .8 * math.sin(ang + 2.3))
        p3 = (ex + hl * .8 * math.cos(ang - 2.3), ey + hl * .8 * math.sin(ang - 2.3))
        b += f'<polygon points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" fill="{RED}" data-cell="0"/>'
    b += f'<circle cx="{c}" cy="{c}" r="7" fill="{INK}" data-cell="0"/>'
    return svgw(2 * c, 2 * c, b)


def clock_turn(h_from, h_to, r=110, fs=26):
    """a clock face with only the minute hand path: shows the minute hand turning from 12 (h_from = 0) to h_to
    (a number 3, 6, 9, 12 as quarter, half...). Hands: start gray, end red."""
    c = r + 10
    b = f'<circle cx="{c}" cy="{c}" r="{r}" fill="white" stroke="{INK}" stroke-width="5" data-cell="0"/>'
    for n in range(1, 13):
        a = math.radians(n * 30)
        b += T(c + (r - 26) * math.sin(a), c - (r - 26) * math.cos(a) + fs * 0.36, n, fs)
    for hh, col in ((h_from, "#b8bfc7"), (h_to, RED)):
        a = math.radians(hh * 30)
        b += (f'<line x1="{c}" y1="{c}" x2="{c + r * .7 * math.sin(a):.1f}" y2="{c - r * .7 * math.cos(a):.1f}" stroke="{col}" '
              f'stroke-width="8" stroke-linecap="round"/>')
    b = svg.lift_numbers(b)       # picture fixes (G4, Tim's clock rule): the hands never hide a number
    b += f'<circle cx="{c}" cy="{c}" r="7" fill="{INK}" data-cell="0"/>'
    return svgw(2 * c, 2 * c, b)


# ---------------------------------------------------------------- measures and conversions
def bar_parts(total_lab, parts, w=520, h=64, fs=28, unit_top=None, blank=None):
    """a bar model: the whole (top label) split into equal parts, each labeled (blank index -> '?')."""
    n = len(parts)
    b = f'<rect x="10" y="{fs * 1.6:.1f}" width="{w}" height="{h}" fill="{BLUE_L}" stroke="{INK}" stroke-width="3" data-cell="0"/>'
    b += _lab(10 + w / 2, fs * 0.7, total_lab, fs)
    b += (f'<path d="M10,{fs * 1.4:.1f} L10,{fs * 1.2:.1f} L{10 + w},{fs * 1.2:.1f} L{10 + w},{fs * 1.4:.1f}" fill="none" '
          f'stroke="{INK}" stroke-width="2"/>')
    for i, p in enumerate(parts):
        x0 = 10 + w * i / n
        if i: b += f'<line x1="{x0:.1f}" y1="{fs * 1.6:.1f}" x2="{x0:.1f}" y2="{fs * 1.6 + h:.1f}" stroke="{INK}" stroke-width="3"/>'
        b += _lab(x0 + w / n / 2, fs * 1.6 + h / 2, "?" if blank == i else p, fs, RED if blank == i else INK)
    return svgw(w + 20, fs * 1.6 + h + 10, b)


def dnl(top, bottom, w=540, fs=36, unit_top="km", unit_bot="m", blanks=(), hl=None):
    """a double number line: top values (unit_top) over bottom values (unit_bot) at equal marks. blanks: indexes in
    the bottom row shown as an empty box (a '?' in red when the index is negative: -i-1 for the top row)."""
    n = len(top)
    x0, x1 = 70, w - 30
    yt, yb = fs * 1.8, fs * 1.8 + 60
    b = (f'<line x1="{x0 - 20}" y1="{yt}" x2="{x1 + 20}" y2="{yt}" stroke="{INK}" stroke-width="3"/>'
         f'<line x1="{x0 - 20}" y1="{yb}" x2="{x1 + 20}" y2="{yb}" stroke="{INK}" stroke-width="3"/>')
    b += T(8, yt + fs * 0.36, unit_top, fs, fill=BLU, anchor="start") + T(8, yb + fs * 0.36, unit_bot, fs, fill=BLU, anchor="start")
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(n - 1, 1)
        b += f'<line x1="{x:.1f}" y1="{yt - 10}" x2="{x:.1f}" y2="{yt + 10}" stroke="{INK}" stroke-width="2.5"/>'
        b += f'<line x1="{x:.1f}" y1="{yb - 10}" x2="{x:.1f}" y2="{yb + 10}" stroke="{INK}" stroke-width="2.5"/>'
        tv = top[i]
        if (-i - 1) in blanks or tv is None:
            b += _lab(x, yt - fs * 0.9, "?", fs, RED)
        else:
            b += _lab(x, yt - fs * 0.9, tv, fs)
        bv = bottom[i]
        if i in blanks or bv is None:
            b += _lab(x, yb + fs * 1.0, "?", fs, RED)
        else:
            b += _lab(x, yb + fs * 1.0, bv, fs)
    return svgw(w, yb + fs * 1.8, b)


def table(head, rows, cw=None, rh=60, fs=38, hfill="#dcebfa"):
    """a plain table: head = [col titles], rows = [[cells]]; '?' cells are red."""
    nc_ = len(head)
    cw = cw or [150] * nc_
    Wd = sum(cw) + 8
    Hd = rh * (len(rows) + 1) + 8
    b = ""
    y = 4
    for r, cells in enumerate([head] + rows):
        x = 4
        for c, t in enumerate(cells):
            fillc = hfill if r == 0 else "white"
            b += f'<rect x="{x}" y="{y}" width="{cw[c]}" height="{rh}" fill="{fillc}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
            b += _lab(x + cw[c] / 2, y + rh / 2, t, fs, RED if str(t) == "?" else INK)
            x += cw[c]
        y += rh
    return svgw(Wd, Hd, b)


def ruler_mm(cm=10, start=0, end=None, ppc=52, fs=22, obj="pencil", arrow=None):
    """a ruler in cm with mm marks; an object (a pencil or a ribbon) from start to end (cm, may be decimal).
    arrow: a red arrow at that cm value (decimal ok) instead of an object."""
    x0 = 24
    Wd = x0 * 2 + cm * ppc
    top = 80 if (end is not None or arrow is not None) else 10
    b = f'<rect x="{x0 - 14}" y="{top}" width="{cm * ppc + 28}" height="78" rx="6" fill="#f7e7b4" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    for i in range(cm * 10 + 1):
        x = x0 + i * ppc / 10
        L_ = 30 if i % 10 == 0 else (20 if i % 5 == 0 else 12)
        b += f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{top + L_}" stroke="{INK}" stroke-width="{2.2 if i % 10 == 0 else 1.2}"/>'
        if i % 10 == 0:
            b += T(x, top + 58, i // 10, fs)
    b += T(x0 + cm * ppc - 4, top + 74, "cm", 16, anchor="end", fill="#555")
    if end is not None:
        xa, xb = x0 + start * ppc, x0 + end * ppc
        if obj == "pencil":
            b += (f'<rect x="{xa:.1f}" y="30" width="{xb - xa - 30:.1f}" height="34" fill="#f2c300" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
                  f'<polygon points="{xb - 30:.1f},30 {xb:.1f},47 {xb - 30:.1f},64" fill="#f4d9b0" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
                  f'<polygon points="{xb - 9:.1f},41.5 {xb:.1f},47 {xb - 9:.1f},52.5" fill="{INK}" data-cell="0"/>'
                  f'<rect x="{xa:.1f}" y="30" width="16" height="34" fill="#f08aa0" stroke="{INK}" stroke-width="2.4" data-cell="0"/>')
        else:
            b += f'<rect x="{xa:.1f}" y="36" width="{xb - xa:.1f}" height="22" rx="3" fill="#e05f8a" stroke="{INK}" stroke-width="2" data-cell="0"/>'
        b += (f'<line x1="{xa:.1f}" y1="22" x2="{xa:.1f}" y2="{top}" stroke="{GREY}" stroke-width="1.6" stroke-dasharray="4 3"/>'
              f'<line x1="{xb:.1f}" y1="22" x2="{xb:.1f}" y2="{top}" stroke="{GREY}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    if arrow is not None:
        xa = x0 + arrow * ppc
        b += (f'<line x1="{xa:.1f}" y1="14" x2="{xa:.1f}" y2="{top - 6}" stroke="{RED}" stroke-width="5"/>'
              f'<polygon points="{xa - 10:.1f},{top - 20} {xa + 10:.1f},{top - 20} {xa:.1f},{top - 2}" fill="{RED}" data-cell="0"/>')
    return svgw(Wd, top + 86, b)


def signpost(rows, fs=30, w=330):
    """a road sign with places and distances: rows = [(place, distance text)]."""
    rh = fs * 1.9
    b = f'<rect x="{w / 2 - 8}" y="{len(rows) * rh + 8}" width="16" height="60" fill="#8a6a45" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    for i, (p, d) in enumerate(rows):
        y = 4 + i * rh
        b += f'<rect x="4" y="{y}" width="{w - 8}" height="{rh - 8}" rx="8" fill="#2e7d4f" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        b += T(20, y + (rh - 8) / 2 + fs * 0.36, p, fs, fill="white", anchor="start")
        b += T(w - 20, y + (rh - 8) / 2 + fs * 0.36, d, fs, fill="white", anchor="end")
    return svgw(w, len(rows) * rh + 70, b)


def lettered_row(pics, gap=36, fs=40, h=None):
    """pictures side by side, scaled to the same height, a big letter A, B, C under each (for "Circle all ...")."""
    H = h or 150
    x, b = 0, ""
    for i, p in enumerate(pics):
        w_, h_ = _wh(p)
        ww = w_ * H / h_
        inner, _ = place(p, x, 0, ww)
        b += inner + _lab(x + ww / 2, H + fs * 0.9, "ABCDEFG"[i], fs)
        x += ww + gap
    return svgw(x - gap, H + fs * 1.6, b)


def raw_row(pics, gap=40, fs=40, letters=True):
    """pictures side by side at their own size (bottoms lined up), a big letter under each."""
    H = max(_wh(p)[1] for p in pics)
    x, b = 0, ""
    for i, p in enumerate(pics):
        w_, h_ = _wh(p)
        inner, _ = place(p, x, H - h_)
        b += inner
        if letters: b += _lab(x + w_ / 2, H + fs * 0.9, "ABCDEFG"[i], fs)
        x += w_ + gap
    return svgw(x - gap, H + (fs * 1.6 if letters else 0), b)


def quarters_circle(R=90, shade=4):
    """a circle split into 4 equal quarters, `shade` of them shaded."""
    c = R + 8
    b = ""
    for i in range(4):
        a0, a1 = math.radians(90 - 90 * i), math.radians(-90 * i)
        x0, y0 = c + R * math.cos(a0), c - R * math.sin(a0)
        x1, y1 = c + R * math.cos(a1), c - R * math.sin(a1)
        f = BLUE_L if i < shade else "white"
        b += f'<path d="M{c},{c} L{x0:.1f},{y0:.1f} A{R},{R} 0 0 1 {x1:.1f},{y1:.1f} Z" fill="{f}" stroke="{INK}" stroke-width="3" data-cell="0"/>'
    return svgw(2 * c, 2 * c, b)
