"""Angle pictures for year batch yb59 (G4 W27: calculate angles around a point; G5 W27: angles in quadrilaterals,
angles in polygons). Not a lesson (the leading underscore keeps it from auto-loading).
Every angle is drawn to its true size: a polygon is built from its interior angles (and some side lengths), so a
quadrilateral marked 120° really has a 120° corner. Pictures: angles around a point (rays from one dot, each angle
with its own arc and label, right angles as squares), polygons with interior angle arcs, equal-side tick marks, parallel
arrows and the triangles from one vertex, and shapes that meet at a point. Every picture uses svg._svg."""
import math
import svg
from defs._yb59 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, choices, TF, wq, Wm, calc, mc,  # noqa: F401
                        nc, W, INK, RED, BLU)
from defs._yb55 import ttable  # noqa: F401
from defs._cc_b4 import angle_split  # noqa: F401

F = 'font-family="Andika, sans-serif"'
ARC = "#2f6fd1"
SECT = ["#fde2c8", "#cfe0f5", "#d8f0ee", "#fff3b0", "#e6d6f2", "#fde2e2"]


def _t(x, y, t, fs, col=INK):
    return (f'<text x="{x:.1f}" y="{y + fs * 0.36:.1f}" {F} font-size="{fs}" font-weight="700" fill="{col}" '
            f'text-anchor="middle">{t}</text>')


def _lab(v):
    """an angle label: a number is degrees (black), a letter or ? is the unknown (red)."""
    if v is None:
        return None, INK
    if isinstance(v, (int, float)):
        return f"{v:g}°", INK
    return str(v), RED


# ---------------------------------------------------------------- angles around a point
def around(parts, labels=None, R=170, start=90, fs=50, circle=True, fill=True):
    """angles around a point: rays from one dot; parts = the true sizes (they add to 360), drawn clockwise from
    `start` (degrees, counterclockwise from the right; 90 = straight up). labels: one per part, a number (degrees,
    black), a letter or '?' (red, the unknown), or None (no label); default = the numbers. A 90° part gets a square."""
    assert abs(sum(parts) - 360) < 1e-6, parts
    labels = labels if labels is not None else list(parts)
    # the sheet prints pictures with one viewBox at one size per page, so each diagram gets its own (tiny) padding
    pad = 8 + (sum((i + 1) * p for i, p in enumerate(parts)) + len(str(labels))) % 97 / 100
    c = R + pad
    b = ""
    if circle:
        b += f'<circle cx="{c}" cy="{c}" r="{R}" fill="none" stroke="#9fb4c8" stroke-width="2"/>'
    rays, a = [], start
    for p in parts:
        rays.append(a)
        a -= p
    P = lambda ang, r: (c + r * math.cos(math.radians(ang)), c - r * math.sin(math.radians(ang)))
    for i, p in enumerate(parts):
        a0, a1 = rays[i], rays[i] - p
        lab, col = _lab(labels[i])
        if fill:
            r = R * 0.3 if p > 60 else R * 0.42
            x0, y0 = P(a0, r)
            x1, y1 = P(a1, r)
            b += (f'<path d="M{c},{c} L{x0:.1f},{y0:.1f} A{r:.1f},{r:.1f} 0 {1 if p > 180 else 0} 1 {x1:.1f},{y1:.1f} Z" '
                  f'fill="{SECT[i % 6]}" stroke="none"/>')
        if abs(p - 90) < 1e-6:
            q = R * 0.13
            u, v = P(a0, q), P(a1, q)
            w = (u[0] + v[0] - c, u[1] + v[1] - c)
            b += (f'<path d="M{u[0]:.1f},{u[1]:.1f} L{w[0]:.1f},{w[1]:.1f} L{v[0]:.1f},{v[1]:.1f}" fill="none" '
                  f'stroke="{ARC}" stroke-width="3"/>')
        else:
            r = R * 0.3 if p > 60 else R * 0.42
            x0, y0 = P(a0, r)
            x1, y1 = P(a1, r)
            b += (f'<path d="M{x0:.1f},{y0:.1f} A{r:.1f},{r:.1f} 0 {1 if p > 180 else 0} 1 {x1:.1f},{y1:.1f}" fill="none" '
                  f'stroke="{ARC}" stroke-width="3.5"/>')
        if lab:
            m = a0 - p / 2
            lr = R * (0.6 if p >= 75 else 0.8)
            x, y = P(m, lr)
            b += _t(x, y, lab, fs if (p >= 55 or col == RED) else fs * 0.82, col)
    for a in rays:
        x, y = P(a, R)
        b += f'<line x1="{c}" y1="{c}" x2="{x:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    b += f'<circle cx="{c}" cy="{c}" r="7" fill="{RED}" data-cell="0"/>'
    return nc(svg._svg(2 * c, 2 * c, b))


def straight(parts, labels=None, R=170, fs=44):
    """angles on a straight line (they add to 180): a horizontal line, rays above it from one dot, left to right."""
    assert abs(sum(parts) - 180) < 1e-6
    labels = labels if labels is not None else list(parts)
    pad = 26
    cx, cy = R + pad, R * 0.75 + pad
    P = lambda ang, r: (cx + r * math.cos(math.radians(ang)), cy - r * math.sin(math.radians(ang)))
    b = f'<line x1="{pad}" y1="{cy}" x2="{2 * R + pad}" y2="{cy}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    a = 180
    for i, p in enumerate(parts):
        a0, a1 = a, a - p
        r = R * 0.28 if p > 60 else R * 0.4
        x0, y0 = P(a0, r)
        x1, y1 = P(a1, r)
        b += f'<path d="M{x0:.1f},{y0:.1f} A{r:.1f},{r:.1f} 0 0 1 {x1:.1f},{y1:.1f}" fill="none" stroke="{ARC}" stroke-width="3.5"/>'
        lab, col = _lab(labels[i])
        if lab:
            x, y = P(a0 - p / 2, R * (0.55 if p >= 40 else 0.7))
            b += _t(x, y, lab, fs, col)
        if i < len(parts) - 1:
            x, y = P(a1, R * 0.95)
            b += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
        a = a1
    b += f'<circle cx="{cx}" cy="{cy}" r="7" fill="{RED}" data-cell="0"/>'
    return nc(svg._svg(2 * R + 2 * pad, cy + pad, b))


# ---------------------------------------------------------------- polygons built from their angles
def build(angles, lens):
    """vertices (math coords, y up) of a polygon with these interior angles (in order, counterclockwise) and side
    lengths lens (the first n - 2 sides; the last 2 are solved so the shape closes)."""
    n = len(angles)
    assert abs(sum(angles) - (n - 2) * 180) < 1e-6, angles
    h, heads = 0.0, []
    for i in range(n):
        heads.append(h)
        h += 180 - angles[(i + 1) % n]
    u = [(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in heads]
    sx = sum(lens[i] * u[i][0] for i in range(n - 2))
    sy = sum(lens[i] * u[i][1] for i in range(n - 2))
    a, b_ = u[n - 2], u[n - 1]
    det = a[0] * b_[1] - a[1] * b_[0]
    l1 = (-sx * b_[1] + sy * b_[0]) / det
    l2 = (-a[0] * sy + a[1] * sx) / det
    assert l1 > 0 and l2 > 0, (angles, lens, l1, l2)
    L = list(lens) + [l1, l2]
    pts, x, y = [], 0.0, 0.0
    for i in range(n):
        pts.append((x, y))
        x += L[i] * u[i][0]
        y += L[i] * u[i][1]
    return pts


def regular(n, side=1.0):
    return build([(n - 2) * 180 / n] * n, [side] * (n - 2))


def _interior(P, i):
    n = len(P)
    o, a, c = P[i], P[i - 1], P[(i + 1) % n]
    a1 = math.degrees(math.atan2(-(a[1] - o[1]), a[0] - o[0]))
    a2 = math.degrees(math.atan2(-(c[1] - o[1]), c[0] - o[0]))
    return a1, a2


def poly(angles=None, lens=None, pts=None, labels=None, s=180, fs=44, fill="#cfe0f5", ticks=(), par=(), diags=None,
         vlabels=None, rot=0, arcs=True, write=False, vdots=False):
    """a polygon drawn to its true angles, about s px per unit of length. angles + lens (see build) or pts (math
    coords). labels: one per vertex (number = degrees, letter / '?' = red unknown, None = no label).
    tick marks: groups of side indexes with equal-length tick marks [(0, 2), (1, 3)]; side i joins vertex i and i + 1.
    par: groups of parallel sides with arrows. diags: a vertex index: dashed lines from it to every other vertex
    (the triangles). vlabels: letters at the vertices (outside). rot: turn the whole shape (degrees)."""
    P = pts or build(angles, lens)
    if rot:
        r = math.radians(rot)
        P = [(x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r)) for x, y in P]
    n = len(P)
    xs, ys = [p[0] for p in P], [p[1] for p in P]
    pad = 22 + (fs if vlabels else 0)
    Q = [((x - min(xs)) * s + pad, (max(ys) - y) * s + pad) for x, y in P]
    Wd = (max(xs) - min(xs)) * s + 2 * pad
    Hd = (max(ys) - min(ys)) * s + 2 * pad
    b = (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in Q)}" fill="{fill}" stroke="{INK}" stroke-width="5" '
         f'stroke-linejoin="round" data-cell="0"/>')
    if diags is not None:
        for j in range(n):
            if j in (diags, (diags + 1) % n, (diags - 1) % n):
                continue
            b += (f'<line x1="{Q[diags][0]:.1f}" y1="{Q[diags][1]:.1f}" x2="{Q[j][0]:.1f}" y2="{Q[j][1]:.1f}" stroke="{RED}" '
                  f'stroke-width="4" stroke-dasharray="12 7"/>')
    ang = [None] * n
    for i in range(n):
        a1, a2 = _interior(Q, i)
        d = (a2 - a1) % 360          # sweep from the edge to the previous vertex to the next one (svg y down: clockwise)
        if d > 180:                  # keep the interior side (shape is counterclockwise in math coords)
            a1, a2, d = a2, a1, 360 - d
        ang[i] = (a1, d)
    labels = labels or [None] * n
    for i in range(n):
        a1, d = ang[i]
        ox, oy = Q[i]
        lab, col = _lab(labels[i])
        Pp = lambda t, r: (ox + r * math.cos(math.radians(t)), oy - r * math.sin(math.radians(t)))
        if abs(d - 90) < 0.6:
            q = 20
            u, v = Pp(a1, q), Pp(a1 + d, q)
            w = (u[0] + v[0] - ox, u[1] + v[1] - oy)
            b += (f'<path d="M{u[0]:.1f},{u[1]:.1f} L{w[0]:.1f},{w[1]:.1f} L{v[0]:.1f},{v[1]:.1f}" fill="none" '
                  f'stroke="{ARC}" stroke-width="3"/>')
        elif arcs and (lab or arcs == "all"):
            r = 26 if d > 70 else 34
            x0, y0 = Pp(a1, r)
            x1, y1 = Pp(a1 + d, r)
            b += f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 0 0 {x1:.1f},{y1:.1f}" fill="none" stroke="{ARC}" stroke-width="3.5"/>'
        if lab:
            tw = fs * 0.3 * len(lab)
            lr = max(60, tw * 0.95 / math.sin(math.radians(d / 2)) + 8)
            x, y = Pp(a1 + d / 2, lr)
            b += _t(x, y, lab, fs, col)
        if vlabels:
            x, y = Pp(a1 + d / 2 + 180, fs * 0.9)
            b += _t(x, y, vlabels[i], fs, INK)
            if vdots and vlabels[i]:          # picture fixes (G5): a dot shows which corner the letter names
                b += f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="8" fill="{INK}"/>'
    sides = [(Q[i], Q[(i + 1) % n]) for i in range(n)]
    for k, grp in enumerate(ticks):
        for i in grp:
            (x1, y1), (x2, y2) = sides[i]
            Ls = math.dist((x1, y1), (x2, y2))
            ux, uy = (x2 - x1) / Ls, (y2 - y1) / Ls
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            for t in range(k + 1):
                o = (t - k / 2) * 9
                cx, cy = mx + ux * o, my + uy * o
                b += (f'<line x1="{cx - uy * 11:.1f}" y1="{cy + ux * 11:.1f}" x2="{cx + uy * 11:.1f}" y2="{cy - ux * 11:.1f}" '
                      f'stroke="{INK}" stroke-width="3"/>')
    for k, grp in enumerate(par):
        for i in grp:
            (x1, y1), (x2, y2) = sides[i]
            Ls = math.dist((x1, y1), (x2, y2))
            ux, uy = (x2 - x1) / Ls, (y2 - y1) / Ls
            if ux < -1e-6 or (abs(ux) < 1e-6 and uy < 0):
                ux, uy = -ux, -uy
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            for t in range(k + 1):
                cx, cy = mx + ux * (t * 11 + 8), my + uy * (t * 11 + 8)
                b += (f'<polyline points="{cx - ux * 12 - uy * 8:.1f},{cy - uy * 12 + ux * 8:.1f} {cx:.1f},{cy:.1f} '
                      f'{cx - ux * 12 + uy * 8:.1f},{cy - uy * 12 - ux * 8:.1f}" fill="none" stroke="{INK}" stroke-width="3"/>')
    out = svg._svg(round(Wd), round(Hd), b)
    return W(out) if write else nc(out)


def polys_row(pics, gap=40, fs=36, letters=True):
    """pictures side by side, bottoms lined up, a big letter under each."""
    from defs._yb48 import raw_row
    return raw_row(pics, gap=gap, fs=fs, letters=letters)


def square_tris(x_lab="x", fs=34, s=150, lr=64):
    """a square with an equilateral triangle on its right side and one under its bottom side; at the square's bottom
    right corner the angles are 90°, 60°, 60° and the gap x (150°)."""
    r3 = math.sqrt(3) / 2
    sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
    t1 = [(1, 0), (1 + r3, 0.5), (1, 1)]          # on the right side
    t2 = [(0, 0), (0.5, -r3), (1, 0)]             # under the bottom side
    allp = sq + t1 + t2
    pad = 40
    mnx, mxy = min(p[0] for p in allp), max(p[1] for p in allp)
    X = lambda p: ((p[0] - mnx) * s + pad, (mxy - p[1]) * s + pad)
    Wd = (max(p[0] for p in allp) - mnx) * s + 2 * pad
    Hd = (mxy - min(p[1] for p in allp)) * s + 2 * pad
    b = ""
    for pts, col in ((sq, "#cfe0f5"), (t1, "#fff3b0"), (t2, "#d8f0ee")):
        b += (f'<polygon points="{" ".join("%.1f,%.1f" % X(p) for p in pts)}" fill="{col}" stroke="{INK}" stroke-width="5" '
              f'stroke-linejoin="round" data-cell="0"/>')
    ox, oy = X((1, 0))
    P = lambda t, rr: (ox + rr * math.cos(math.radians(t)), oy - rr * math.sin(math.radians(t)))

    def arc(a0, a1, r, col):
        x0, y0 = P(a0, r)
        x1, y1 = P(a1, r)
        return f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 {1 if a1 - a0 > 180 else 0} 0 {x1:.1f},{y1:.1f}" fill="none" stroke="{col}" stroke-width="3.5"/>'
    # at the square's bottom right corner: triangle 1 from 30° to 90°, square 90° to 180°, triangle 2 180° to 240°,
    # the gap x from 240° round to 390° (150°)
    b += arc(30, 90, 30, ARC) + arc(180, 240, 30, ARC) + arc(240, 390, 34, RED)
    q = 20
    u, v = P(90, q), P(180, q)
    b += f'<path d="M{u[0]:.1f},{u[1]:.1f} L{u[0] + v[0] - ox:.1f},{u[1] + v[1] - oy:.1f} L{v[0]:.1f},{v[1]:.1f}" fill="none" stroke="{ARC}" stroke-width="3"/>'
    for t, lab, col in ((60, "60°", INK), (210, "60°", INK), (135, "90°", INK), (315, x_lab, RED)):
        x, y = P(t, lr if t != 315 else max(70, lr + 6))
        b += _t(x, y, lab, fs * (0.85 if col == INK else 1), col)
    return nc(svg._svg(round(Wd), round(Hd), b))
