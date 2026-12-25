"""Geometry bank, Grade 4 lessons (warmups-all, phase 2): the contract and PER-GRADE MODULES are in bank/__init__.py.

The skills follow the G4 lessons' own questions (lessons/_kit/defs/g4_*.py, WRM Y5 Shape and Position and direction
blocks; CCSS 4.G.A.1 to 4.G.A.3, 4.MD.C.5 to 4.MD.C.7): degrees and turns, acute, right, obtuse and reflex angles,
estimating, measuring and drawing angles with a protractor, angles that add (a split angle, on a straight line, around
a point), missing lengths and angles in shapes, points, lines, line segments and rays, regular polygons, lines of
symmetry, coordinates (read, plot, missing vertices), reflection in a horizontal or vertical line, translation (on a
grid and with coordinates) and 3D shapes (faces, edges, vertices). Core and Support (Support: smaller or rounder
numbers, a picture that shows the numbers, fewer words, 2 choices where it fits).

Drawings are our own SVG: the helpers of geometry_g3.py and geometry_draw.py, plus a fan of angles (fan: rays from one
vertex, every angle drawn to size and labeled), a protractor with an inner and an outer scale (protractor) and a line,
ray or line segment (plsr_pic). Elements the answer is read from carry a class, so solve() measures the answer again
from the PICTURE where it can:
  line.ar data-i (a ray of a fan), line.ray (the 2 arms of an angle), line.base, circle.pcen, circle.pdot data-l (a
  protractor), polygon.shp (a shape), line.diag (a diagonal), circle.pt data-l and line.xaxis data-u (a grid, from
  geometry_g3.grid), line.mirror (a mirror line on a grid), polygon.tshp data-l (a shape on a grid), polygon.ah (an
  arrowhead), circle.lp data-l (a labeled point on a line).
Skills the base modules already make (fev, symline, symfigure, translate, transdesc, polygons) are made by them and
solved by them.
"""
import math
import re

from . import geometry as base
from . import geometry_draw as D
from . import geometry_g3 as G3
from .geometry_g3 import S, digits, choice, circle, shuffled, xy, _pp, _attr, _els

INK, FONT, ORANGE = D.INK, D.FONT, D.ORANGE
BLUE, RED, GREEN = G3.BLUE, G3.RED, G3.GREEN
NAMES = G3.NAMES
DEG = '°'

SKILLS = {
    'solids4': 'faces, edges or vertices of a 3D shape (hidden ones too); name the shape from its faces',
    'angadd': 'angles are additive: the whole angle from its parts, or a missing part (the whole given)',
    'angpoint': 'angles around a point add to 360°: find the missing angle',
    'angline': 'angles on a straight line add to 180°: find the missing angle; equal angles on a line',
    'angclass4': 'acute, right, obtuse or reflex: from a picture or from the number of degrees',
    'protdraw': 'drawing an angle with a protractor: which dot to join to the vertex (the scale that starts at 0)',
    'angest': 'estimate an angle: the best estimate (benchmarks 45°, 90°, 135°, 180°)',
    'shapemiss': 'missing lengths (rectilinear shapes, a square from its perimeter) and angles in shapes',
    'protread': 'measure an angle with a protractor (the scale that starts at 0 on the arm)',
    'plsr': 'a point, a line, a line segment or a ray: circle one, name one',
    'coordprob4': 'missing vertices of a rectangle or a square from coordinates; the length of a side',
    'coordread4': 'read and plot coordinates on a grid to 8; points on the same horizontal line',
    'reflect4': 'reflect a point in a horizontal or vertical mirror line: the coordinates of the image',
    'regpoly4': 'regular or irregular polygons: circle the regular one; equal sides and equal angles',
    'trans4': 'translate a shape: which shape is a translation; one translation after another',
    'transcoord': 'translate a point by its coordinates: the new point; where it started',
    'degrees': 'degrees in a turn (90°, 180°, 270°, 360°); the minute hand; which way after a turn',
}
MIN_H = {   # mm: the smallest height each picture can print at and still be read (labels about 3 mm)
    'angadd': 30, 'angpoint': 29, 'angline': 26, 'angclass4': 24, 'protdraw': 42, 'angest': 24, 'shapemiss': 30,
    'protread': 40, 'plsr': 16, 'coordprob4': 36, 'coordread4': 40, 'reflect4': 40, 'regpoly4': 24, 'trans4': 40,
    'transcoord': 34, 'degrees': 26, 'solids4': 26,
}


def mk(skill, grade, level, prompt, answer, picture='', min_h=None, **kw):
    return G3.mk(skill, grade, level, prompt, answer, picture, min_h=min_h or MIN_H.get(skill, 24), **kw)


def dg(v):
    return digits(v, DEG)


def plural(n, w):
    return f'{n} {w}' + ('' if n == 1 else 's')


# ---------------------------------------------------------------- skill from the lesson title (G4)
RULES = [('3d shape', 'solids4'), ('additive', 'angadd'), ('around a point', 'angpoint'), ('straight line', 'angline'),
         ('classify angles', 'angclass4'), ('draw lines and angles', 'protdraw'), ('estimate angles', 'angest'),
         ('lengths and angles', 'shapemiss'), ('measure angles', 'protread'), ('line segments', 'plsr'),
         ('problem solving with coordinates', 'coordprob4'), ('read and plot', 'coordread4'), ('reflection', 'reflect4'),
         ('regular and irregular', 'regpoly4'), ('translation with coordinates', 'transcoord'), ('translation', 'trans4'),
         ('degrees', 'degrees'), ('lines of symmetry', 'symline')]


def an(w, cap=False):
    """'a' or 'an' before a word (an octagon, an equilateral triangle)."""
    a = 'an' if str(w)[:1].lower() in 'aeiou' else 'a'
    return f'{a.capitalize() if cap else a} {w}'


def skill_of(title, grade):
    t = title.lower()
    for k, v in RULES:
        if k in t: return v
    raise NotImplementedError(title)


def make(skill, grade, level, rng, title=''):
    if skill == 'symline':                          # Lines of symmetry: the G3 symmetry questions, Core and Support
        f = G3.symline if level == 'Support' or rng.random() < .6 else G3.symfigure
        it = f(grade, level, rng)
        if it['prompt'] == 'How many lines of symmetry does the shape have?': it['prompt'] = 'How many lines of symmetry?'
        return it
    return FN[skill](grade, level, rng)


# ================================================================ drawings
def _sec_size(rays, i, j):
    return (rays[j] - rays[i]) % 360 or 360


def fan(rays, secs, W=300, H=220, fs=22, pad=8, ray_w=5):
    """Rays (class ar, data-i) from one vertex at the given directions (degrees, counterclockwise from the right), drawn
    to size. secs: (i, j, label, unknown) for the angle from ray i counterclockwise to ray j: an arc (orange; red for an
    unknown) and its label on the middle line of the angle; label None and a 90° angle: the right-angle square only."""
    def arc_r(si): return 30 + 12 * (si % 2)
    pts0 = [(0.0, 0.0)] + [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in rays]
    k, extra, lab = None, [], {}
    for _ in range(4):
        P, k, m = D.fit(pts0 + extra, W, H, pad)
        extra, lab = [], {}
        for si, (i, j, t, unk) in enumerate(secs):
            s = _sec_size(rays, i, j)
            r = arc_r(si)
            for q in range(0, 13):                           # the arc, so it stays inside the box
                a = math.radians(rays[i] + s * q / 12)
                extra.append((r * math.cos(a) / k, r * math.sin(a) / k))
            if t is None: continue
            b = math.radians(rays[i] + s / 2)
            w, h = len(str(t)) * fs * .56 + 4, fs * .9
            hw = math.hypot(w / 2, h / 2) + 3
            d = max(r + fs * .8, hw / math.sin(math.radians(s / 2)) if s < 180 else r + hw)
            cx, cy = d * math.cos(b) / k, d * math.sin(b) / k
            lab[si] = (cx, cy, d / k)
            extra += [(cx - w / 2 / k, cy - h / 2 / k), (cx + w / 2 / k, cy + h / 2 / k)]
    P, k, m = D.fit(pts0 + extra, W, H, pad)
    v = P[0]
    body = ''
    for si, (i, j, t, unk) in enumerate(secs):
        s = _sec_size(rays, i, j)
        a1, a2 = math.radians(rays[i]), math.radians(rays[i] + s)
        if t is None and abs(s - 90) < 1e-6:
            q = 16
            p1 = (v[0] + q * math.cos(a1), v[1] - q * math.sin(a1)); p3 = (v[0] + q * math.cos(a2), v[1] - q * math.sin(a2))
            p2 = (p1[0] + p3[0] - v[0], p1[1] + p3[1] - v[1])
            body += f'<polyline class="ramark" points="{_pp([p1, p2, p3])}" fill="none" stroke="{INK}" stroke-width="2.6"/>'
            continue
        r = arc_r(si)
        q1 = (v[0] + r * math.cos(a1), v[1] - r * math.sin(a1)); q2 = (v[0] + r * math.cos(a2), v[1] - r * math.sin(a2))
        col = RED if unk else ORANGE
        body += f'<path d="M{q1[0]:.1f},{q1[1]:.1f} A{r},{r} 0 {1 if s > 180 else 0} 0 {q2[0]:.1f},{q2[1]:.1f}" fill="none" stroke="{col}" stroke-width="4"/>'
    for i, a in enumerate(rays):
        p = P[i + 1]
        body += f'<line class="ar" data-i="{i}" x1="{v[0]:.1f}" y1="{v[1]:.1f}" x2="{p[0]:.1f}" y2="{p[1]:.1f}" stroke="{INK}" stroke-width="{ray_w}" stroke-linecap="round"/>'
    body += f'<circle cx="{v[0]:.1f}" cy="{v[1]:.1f}" r="5" fill="{INK}"/>'
    for si, (cx, cy, dk) in lab.items():
        t, unk = secs[si][2], secs[si][3]
        X, Y = m((cx, cy))
        body += D.text(X, Y + fs * .35, t, fs=fs, fill=RED if unk else INK)
    return D.svg(W, H, body)


def protractor(base_side='right', deg=None, dots=(), scales=2, W=470, H=262, fs=18):
    """A protractor (center class pcen) with 2 scales: red numbers near the edge (0 at the right) and blue numbers
    inside them (0 at the left); scales=1: the red scale only. deg: the 2 arms of a deg angle (class ray), one along 0 on base_side. Without
    deg, the base arm only (class base) and lettered dots (class pdot, data-l) on the edge at the given math angles."""
    R, cx, cy = 180, W / 2, H - 20
    P = lambda a, r: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
    body = f'<path d="M{cx - R},{cy} A{R},{R} 0 0 1 {cx + R},{cy} Z" fill="#eaf4fb" stroke="#5b7c99" stroke-width="2.6"/>'
    for v in range(0, 181, 5):
        L = 14 if v % 10 == 0 else 7
        (x1, y1), (x2, y2) = P(v, R), P(v, R - L)
        body += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#33414e" stroke-width="{2 if L > 7 else 1.4}"/>'
    lift = lambda a: 8 if a == 0 else 172 if a == 180 else a          # 0 and 180 sit just above the base line
    for v in range(0, 181, 20):
        x, y = P(lift(v), R - 32)                             # the red numbers, near the edge: 0 at the right
        body += D.text(x, y + fs * .36, v, fs=fs, fill=RED)
        if scales == 2:
            x, y = P(lift(180 - v), R - 60)                   # the blue numbers, inside: 0 at the left
            body += D.text(x, y + fs * .36, v, fs=fs, fill=BLUE)
    b0 = 0 if base_side == 'right' else 180
    if deg is not None:
        a2 = deg if base_side == 'right' else 180 - deg
        lo, hi = min(b0, a2), max(b0, a2)
        (u1, v1), (u2, v2) = P(lo, 42), P(hi, 42)
        body += f'<path d="M{u1:.1f},{v1:.1f} A42,42 0 0 0 {u2:.1f},{v2:.1f}" fill="none" stroke="{ORANGE}" stroke-width="4"/>'
        for a in (b0, a2):
            x, y = P(a, R + 14)
            body += f'<line class="ray" x1="{cx:.1f}" y1="{cy:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    else:
        x, y = P(b0, R + 14)
        body += f'<line class="base" x1="{cx:.1f}" y1="{cy:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
        for lab, a in dots:
            x, y = P(a, R + 8)
            tx, ty = P(a, R + 26)
            body += (f'<circle class="pdot" data-l="{lab}" cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{GREEN}" stroke="{INK}" stroke-width="1.6"/>'
                     + D.text(tx, ty + 8, lab, fs=22))
    body += f'<circle class="pcen" cx="{cx:.1f}" cy="{cy:.1f}" r="5" fill="{INK}"/>'
    return D.svg(W, H, body)


def _ah(tip, d, s=16):
    """An arrowhead (class ah) at tip, pointing along unit vector d."""
    nx, ny = -d[1], d[0]
    b = (tip[0] - d[0] * s, tip[1] - d[1] * s)
    return f'<polygon class="ah" points="{_pp([tip, (b[0] + nx * s * .55, b[1] + ny * s * .55), (b[0] - nx * s * .55, b[1] - ny * s * .55)])}" fill="{INK}"/>'


def plsr_pic(kind, a='A', b='B', W=240, H=100, rot=0.0, fs=24):
    """A line segment, a ray or a line through 2 labeled points (class lp, data-l). kind 'segment': both points are
    endpoints; 'ray': endpoint a, arrow past b; 'line': arrows at both ends. Arrowheads are polygon.ah."""
    c, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    L = (W - 40) / 2
    cx, cy = W / 2, H / 2 + 10
    u = (c, -s_)
    end = lambda t: (cx + u[0] * t, cy + u[1] * t)
    t0, t1 = (-L, L)
    pa, pb = (-L + 12, L - 12) if kind == 'segment' else ((-L + 12, L * .35) if kind == 'ray' else (-L * .45, L * .35))
    body = f'<line class="seg" x1="{end(t0 + (0 if kind == "line" else 12))[0]:.1f}" y1="{end(t0 + (0 if kind == "line" else 12))[1]:.1f}" x2="{end(t1 - (12 if kind == "segment" else 0))[0]:.1f}" y2="{end(t1 - (12 if kind == "segment" else 0))[1]:.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    if kind in ('ray', 'line'): body += _ah(end(t1 + 4), u)
    if kind == 'line': body += _ah(end(t0 - 4), (-u[0], -u[1]))
    for lab, t in ((a, pa), (b, pb)):
        x, y = end(t)
        body += f'<circle class="lp" data-l="{lab}" cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{INK}"/>' + D.text(x, y - 16, lab, fs=fs)
    return D.svg(W, H, body)


def grid_geom(s):
    ax = _els(s, 'line', 'xaxis')[0]
    return float(_attr(ax, 'x1')), float(_attr(ax, 'y1')), float(_attr(ax, 'data-u'))


def grid_add(s, body):
    return s[:s.rindex('</svg>')] + body + '</svg>'


def grid_mirror(s, axis, m, n):
    """A thick dashed red mirror line on a G3 grid: x = m (axis 'v') or y = m (axis 'h')."""
    ox, oy, u = grid_geom(s)
    if axis == 'v':
        x = ox + m * u
        e = f'<line class="mirror" x1="{x:.1f}" y1="{oy + 4:.1f}" x2="{x:.1f}" y2="{oy - n * u - 4:.1f}" stroke="{RED}" stroke-width="4.5" stroke-dasharray="10 6"/>'
    else:
        y = oy - m * u
        e = f'<line class="mirror" x1="{ox - 4:.1f}" y1="{y:.1f}" x2="{ox + n * u + 4:.1f}" y2="{y:.1f}" stroke="{RED}" stroke-width="4.5" stroke-dasharray="10 6"/>'
    return grid_add(s, e)


def grid_shapes(s, shapes, fs=22):
    """Lettered shapes (class tshp, data-l) on a G3 grid: shapes = [(label, points, fill)]."""
    ox, oy, u = grid_geom(s)
    body = ''
    for lab, pts, fill in shapes:
        Pp = [(ox + x * u, oy - y * u) for x, y in pts]
        body += f'<polygon class="tshp" data-l="{lab}" points="{_pp(Pp)}" fill="{fill}" fill-opacity=".85" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
        gx = sum(p[0] for p in Pp) / len(Pp); gy = sum(p[1] for p in Pp) / len(Pp)
        body += D.text(gx, gy + fs * .36, lab, fs=fs)
    return grid_add(s, body)


def _inside(pt, P):
    x, y, c = pt[0], pt[1], False
    for i in range(len(P)):
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % len(P)]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c


def poly_pic(pts, W=280, H=220, fill=None, labels=None, fs=22, ra=True, ticks=False, angles=None, ext=None, segs=(),
             pad=16, rot=0.0):
    """A polygon (class shp) drawn to scale from abstract corners (y up).
    labels: one text per side (side i from corner i to corner i + 1), outside the shape; '' for none.
    ra: the small square in every 90° corner. tick marks: marks on equal sides.
    angles: {corner: (text, unknown)} inside the shape on the corner's middle line, with an arc (red for an unknown);
            text None at a 90° corner: the square only.
    ext: (corner, text): the side into that corner carried on past it (class ext) and the angle outside labeled.
    segs: [(p, q)] more lines in abstract points (class diag), e.g. a diagonal."""
    if rot: pts = G3.rot_pts(pts, rot); segs = [tuple(G3.rot_pts([p, q], rot)) for p, q in segs]
    n = len(pts)
    allp = list(pts) + [p for sg in segs for p in sg]
    if ext:
        i = ext[0]
        a, b = pts[i - 1], pts[i]
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        span = max(max(p[0] for p in pts) - min(p[0] for p in pts), max(p[1] for p in pts) - min(p[1] for p in pts))
        e_end = (b[0] + (b[0] - a[0]) / L * span * .42, b[1] + (b[1] - a[1]) / L * span * .42)
        allp.append(e_end)
    P, k, m = D.fit(allp, W, H, pad + (fs * 2.1 if labels else 0) + (fs * 1.2 if ext else 0))
    Q = P[:n]
    body = f'<polygon class="shp" points="{_pp(Q)}" fill="{fill or D.FILLS[0]}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    for j, (p, q) in enumerate(segs):
        (x1, y1), (x2, y2) = m(p), m(q)
        body += f'<line class="diag" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{BLUE}" stroke-width="3.4"/>'
    Ls = [math.hypot(Q[(i + 1) % n][0] - Q[i][0], Q[(i + 1) % n][1] - Q[i][1]) for i in range(n)]
    if ticks:
        groups = []
        for i in range(n):
            for g in groups:
                if abs(Ls[g[0]] - Ls[i]) < .01 * max(Ls): g.append(i); break
            else: groups.append([i])
        mark = 0
        for g in groups:
            if len(g) < 2: continue
            mark += 1
            for i in g: body += G3._ticks(Q[i], Q[(i + 1) % n], mark)
    angs = {i: _poly_angle(Q, i) for i in range(n)}
    convex = {i: _inside(((Q[i - 1][0] + Q[(i + 1) % n][0]) / 2 * .02 + Q[i][0] * .98, (Q[i - 1][1] + Q[(i + 1) % n][1]) / 2 * .02 + Q[i][1] * .98), Q) for i in range(n)}
    angles = angles or {}
    for i in range(n):
        b = Q[i]
        u = (Q[i - 1][0] - b[0], Q[i - 1][1] - b[1]); v = (Q[(i + 1) % n][0] - b[0], Q[(i + 1) % n][1] - b[1])
        lu, lv = math.hypot(*u), math.hypot(*v)
        u, v = (u[0] / lu, u[1] / lu), (v[0] / lv, v[1] / lv)
        right = abs(angs[i] - 90) < .5 and convex[i]
        t, unk = angles.get(i, (None, False)) if i in angles else (None, False)
        if (ra and right and t is None) or (i in angles and t is None and right):
            s = 15
            q3 = [(b[0] + u[0] * s, b[1] + u[1] * s), (b[0] + (u[0] + v[0]) * s, b[1] + (u[1] + v[1]) * s), (b[0] + v[0] * s, b[1] + v[1] * s)]
            body += f'<polyline class="ramark" points="{_pp(q3)}" fill="none" stroke="{INK}" stroke-width="2.6"/>'
            continue
        if i not in angles: continue
        th = math.radians(angs[i])
        r = min(28, .3 * min(lu, lv))
        q1, q2 = (b[0] + u[0] * r, b[1] + u[1] * r), (b[0] + v[0] * r, b[1] + v[1] * r)
        sweep = 1 if (u[0] * v[1] - u[1] * v[0]) > 0 else 0
        body += f'<path d="M{q1[0]:.1f},{q1[1]:.1f} A{r:.1f},{r:.1f} 0 0 {sweep} {q2[0]:.1f},{q2[1]:.1f}" fill="none" stroke="{RED if unk else ORANGE}" stroke-width="3.6"/>'
        bx, by = u[0] + v[0], u[1] + v[1]; bl = math.hypot(bx, by) or 1
        bx, by = bx / bl, by / bl
        w, h = len(str(t)) * fs * .56 + 4, fs * .9
        hw = math.hypot(w / 2, h / 2) + 2
        d = max(r + fs * .55, hw / math.sin(th / 2))
        d = min(d, .5 * min(lu, lv) + 8)
        body += D.text(b[0] + bx * d, b[1] + by * d + fs * .35, t, fs=fs, fill=RED if unk else INK)
    if labels:
        for i, t in enumerate(labels):
            if not t: continue
            a, b = Q[i], Q[(i + 1) % n]
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            nx, ny = -(b[1] - a[1]), b[0] - a[0]
            dl = math.hypot(nx, ny) or 1; nx, ny = nx / dl, ny / dl
            if _inside((mx + nx * 3, my + ny * 3), Q): nx, ny = -nx, -ny
            off = fs * .6 + abs(nx) * len(str(t)) * fs * .3
            body += D.text(mx + nx * off, my + ny * off + fs * .35, t, fs=fs)
    if ext:
        i, t = ext
        b = Q[i]
        e = m(e_end)
        body += f'<line class="ext" x1="{b[0]:.1f}" y1="{b[1]:.1f}" x2="{e[0]:.1f}" y2="{e[1]:.1f}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
        u = (e[0] - b[0], e[1] - b[1]); v = (Q[(i + 1) % n][0] - b[0], Q[(i + 1) % n][1] - b[1])
        lu, lv = math.hypot(*u), math.hypot(*v)
        u, v = (u[0] / lu, u[1] / lu), (v[0] / lv, v[1] / lv)
        th = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1])))
        r = 26
        q1, q2 = (b[0] + u[0] * r, b[1] + u[1] * r), (b[0] + v[0] * r, b[1] + v[1] * r)
        sweep = 1 if (u[0] * v[1] - u[1] * v[0]) > 0 else 0
        body += f'<path d="M{q1[0]:.1f},{q1[1]:.1f} A{r},{r} 0 0 {sweep} {q2[0]:.1f},{q2[1]:.1f}" fill="none" stroke="{ORANGE}" stroke-width="3.6"/>'
        bx, by = u[0] + v[0], u[1] + v[1]; bl = math.hypot(bx, by) or 1
        w, h = len(str(t)) * fs * .56 + 4, fs * .9
        d = max(r + fs * .6, (math.hypot(w / 2, h / 2) + 2) / math.sin(th / 2))
        body += D.text(b[0] + bx / bl * d, b[1] + by / bl * d + fs * .35, t, fs=fs)
    return D.svg(W, H, body)


# ================================================================ 3D shapes
CLUE = {   # flat faces, face shapes, a curved surface; the words of the clue
    'cube': (6, ['square'], False, 'I have 6 faces. All my faces are squares.'),
    'rectangular prism': (6, ['rectangle'], False, 'I have 6 faces. They are rectangles, not all squares.'),
    'square pyramid': (5, ['square', 'triangle'], False, 'I have 5 faces: 1 square and 4 triangles.'),
    'triangular prism': (5, ['rectangle', 'triangle'], False, 'I have 5 faces: 2 triangles and 3 rectangles.'),
    'triangular pyramid': (4, ['triangle'], False, 'I have 4 faces. They are all triangles.'),
    'cylinder': (2, ['circle'], True, 'I have 2 flat faces that are circles and 1 curved surface.'),
    'cone': (1, ['circle'], True, 'I have 1 flat face that is a circle and 1 curved surface.'),
}
CLUE_CONF = {'cube': ['rectangular prism', 'square pyramid'], 'rectangular prism': ['cube', 'triangular prism'],
             'square pyramid': ['triangular pyramid', 'triangular prism'], 'triangular prism': ['square pyramid', 'rectangular prism'],
             'triangular pyramid': ['square pyramid', 'triangular prism'], 'cylinder': ['cone', 'sphere'], 'cone': ['cylinder', 'square pyramid']}


def solids4(grade, level, rng):
    sup = level == 'Support'
    if sup:
        return base.fev(grade, level, rng, what=rng.choice(['faces', 'vertices']), kinds=['cube', 'square pyramid'])
    if rng.random() < .65:
        return base.fev(grade, level, rng, kinds=['cube', 'rectangular prism', 'square pyramid', 'triangular prism', 'triangular pyramid'])
    k = rng.choice(list(CLUE))
    nf, shapes, curved, words = CLUE[k]
    names = shuffled(rng, [k] + CLUE_CONF[k])
    return mk('solids4', grade, level, words + ' What am I?', choice(names, names.index(k)),
              mistakes=f'{CLUE_CONF[k][0]}: it has some of the same faces. Count every face.',
              say='Count the faces. Then look at the shape of each face.',
              stuck='Hold up real 3D shapes. Count the faces of each one with the student. Reteach: 3D shapes.',
              ell='Say "face", "square", "triangle", "rectangle", "circle". Point to the faces on a real shape.',
              tier2='Use a table: shape, faces, face shapes. Match the clue to a row.',
              calc=dict(faces=nf, shapes=shapes, curved=curved),
              steps=[S('Count the flat faces.', nf), S('Look at the face shapes.', ', '.join(shapes)), S('I am a', k)])


# ================================================================ angles that add
def angadd(grade, level, rng):
    sup = level == 'Support'
    rot = 0 if sup else rng.randint(0, 35)
    while True:
        if sup:
            p1, p2 = rng.randint(3, 7) * 10, rng.randint(3, 7) * 10
        else:
            p1, p2 = rng.randint(32, 110), rng.randint(32, 110)
        if p1 + p2 <= (140 if sup else 172) and abs(p1 + p2 - 90) > 4: break
    rays = [rot, rot + p1, rot + p1 + p2]
    find_whole = sup or rng.random() < .4
    if find_whole:
        pic = fan(rays, [(0, 1, f'{p1}{DEG}', False), (1, 2, f'{p2}{DEG}', False)], 300, 220)
        return mk('angadd', grade, level, 'Find the whole angle.', dg(p1 + p2), pic,
                  mistakes=f'{abs(p1 - p2)}: subtracted. The whole is the parts added together.',
                  say='The whole angle is made of the 2 parts. Add them.',
                  stuck='Draw the 2 parts on tracing paper and lay them side by side. Reteach: angles are additive.',
                  ell='Say "part" and "whole". Use the frame: "___° + ___° = ___°."',
                  tier2='Write the 2 numbers one under the other and add.',
                  calc=dict(i=0, j=2),
                  steps=[S('The 2 parts:', f'{p1}° and {p2}°'), S('Add the parts.', f'{p1} + {p2} = {p1 + p2}'), S('The whole angle is', f'{p1 + p2}°')])
    w = p1 + p2
    pic = fan(rays, [(0, 1, f'{p1}{DEG}', False), (1, 2, 'a', True)], 300, 220)
    return mk('angadd', grade, level, f'The whole angle is {w}{DEG}. Find angle a.', dg(p2), pic,
              mistakes=f'{w + p1}: added. a is a part: subtract the part you know from the whole.',
              say=f'The whole is {w}°. One part is {p1}°. The missing part is the whole take away the part.',
              stuck='Show the whole angle with 2 rulers, then put a third ruler in to split it. Reteach: angles are additive.',
              ell='Say "whole" (both arms out) and "part". Use the frame: "___° − ___° = ___°."',
              tier2='Use a bar model: the whole on top, the 2 parts below.',
              calc=dict(i=1, j=2),
              steps=[S('The whole angle:', f'{w}°'), S('Subtract the part you know.', f'{w} − {p1} = {p2}'), S('a =', f'{p2}°')])


def _parts(rng, total, n, lo, step=1, unk_lo=None):
    """n angle sizes that add to total, each at least lo (the last, the unknown, at least unk_lo), multiples of step."""
    unk_lo = unk_lo or lo
    while True:
        cuts = sorted(rng.randint(1, total // step - 1) * step for _ in range(n - 1))
        xs = [b - a for a, b in zip([0] + cuts, cuts + [total])]
        if all(x >= lo for x in xs[:-1]) and xs[-1] >= unk_lo and len(set(cuts)) == n - 1: return xs


def angline(grade, level, rng):
    sup = level == 'Support'
    tilt = 0 if sup else rng.choice([0, 0, 0, 12, -10])
    if not sup and rng.random() < .3:
        n = rng.choice([3, 4, 5])
        a = 180 // n
        rays = [tilt + a * i for i in range(n)] + [tilt + 180]
        pic = fan(rays, [(i, i + 1, 'a', i == 0) for i in range(n)], 320, 180 if n < 5 else 200)
        return mk('angline', grade, level, f'The {n} angles are equal. Find angle a.', dg(a), pic,
                  mistakes=f'{360 // n}: used 360°. Angles on a straight line add to 180°.',
                  say=f'The angles on a straight line add to 180°. {n} equal angles: 180 ÷ {n}.',
                  stuck='Fold a strip of paper into equal angles along a straight edge. Reteach: angles on a straight line.',
                  ell='Say "straight line: 180°". Use the frame: "180 ÷ ___ = ___°."',
                  tier2='Write a + a + … = 180 and try numbers.',
                  calc=dict(i=0, j=1),
                  steps=[S('Angles on a straight line add to', '180°'), S(f'{n} equal angles.', f'180 ÷ {n} = {a}'), S('a =', f'{a}°')])
    n = 2 if sup or rng.random() < .5 else 3
    xs = _parts(rng, 180, n, 40 if sup else 36, 10 if sup else 1, 40 if sup else 36)
    rays = [tilt]
    for x in xs: rays.append(rays[-1] + x)
    unk = rng.randrange(n) if not sup else n - 1
    secs = [(i, i + 1, 'a' if i == unk else f'{xs[i]}{DEG}', i == unk) for i in range(n)]
    pic = fan(rays, secs, 320, 190)
    known = [x for i, x in enumerate(xs) if i != unk]
    return mk('angline', grade, level, 'Find angle a.', dg(xs[unk]), pic,
              read='The angles are on a straight line. Find angle a.',
              mistakes=f'{360 - sum(known)}: used 360°. Angles on a straight line add to 180°.',
              say='Angles on a straight line add to 180°. Subtract the angles you know from 180°.',
              stuck='Put a pencil along the line and turn it from one end to the other: half a turn, 180°. Reteach: angles on a straight line.',
              ell='Say "straight line: 180 degrees". Use the frame: "180 − ___ = ___°."',
              tier2='Add the angles you know first. Then subtract from 180.',
              calc=dict(i=unk, j=unk + 1),
              steps=[S('Angles on a straight line add to', '180°'), S('Add the angles you know.', ' + '.join(map(str, known)) + f' = {sum(known)}' if len(known) > 1 else f'{known[0]}'),
                     S('Subtract from 180.', f'180 − {sum(known)} = {xs[unk]}'), S('a =', f'{xs[unk]}°')])


def angpoint(grade, level, rng):
    sup = level == 'Support'
    rot = rng.randint(0, 89)
    if not sup and rng.random() < .25:              # equal angles
        n = rng.choice([3, 4, 5, 6])
        a = 360 // n
        rays = [rot + a * i for i in range(n)]
        pic = fan(rays, [(i, (i + 1) % n, 'x', i == 0) for i in range(n)], 260, 240)
        return mk('angpoint', grade, level, f'The {n} angles are equal. Find angle x.', dg(a), pic,
                  mistakes=f'{180 // n}: used 180°. Angles around a point add to 360°.',
                  say=f'Angles around a point add to 360°. {n} equal angles: 360 ÷ {n}.',
                  stuck='Cut a paper circle into equal slices. Reteach: angles around a point.',
                  ell='Say "around a point: 360 degrees". Use the frame: "360 ÷ ___ = ___°."',
                  tier2=f'Count the angles: {n}. Share 360 into {n} equal parts.',
                  calc=dict(i=0, j=1),
                  steps=[S('Angles around a point add to', '360°'), S(f'{n} equal angles.', f'360 ÷ {n} = {a}'), S('x =', f'{a}°')])
    square = sup and rng.random() < .5
    if square:                                      # a right angle (the square), one angle given
        k = rng.randint(6, 16) * 10
        xs = [90, k, 270 - k]
        labels = [None, f'{k}{DEG}', 'x']
    else:
        n = 3 if sup or rng.random() < .55 else 4
        xs = _parts(rng, 360, n, 50 if sup else 40, 10 if sup else 1, 50 if sup else 40)
        labels = [f'{v}{DEG}' for v in xs[:-1]] + ['x']
    n = len(xs)
    rays = [rot]
    for v in xs[:-1]: rays.append(rays[-1] + v)
    pic = fan(rays, [(i, (i + 1) % n, labels[i], i == n - 1) for i in range(n)], 260, 240)
    known = xs[:-1]
    x = 360 - sum(known)
    return mk('angpoint', grade, level, 'Find angle x.', dg(x), pic,
              read='The angles go around a point.' + (' The square shows a right angle.' if square else '') + ' Find angle x.',
              mistakes=f'{180 - sum(known)}: used 180°. Angles around a point add to 360°.' if sum(known) < 180 else f'{sum(known)}: added, did not subtract from 360°.',
              say='Angles around a point add to 360°: a full turn. Add the angles you know. Subtract from 360°.',
              stuck='Turn a pencil all the way round the point: a full turn, 360°. Reteach: angles around a point.',
              ell='Say "full turn: 360 degrees". Use the frame: "360 − ___ = ___°."',
              tier2='The square is 90°. Write 90 on the picture first.' if square else 'Add the angles you know first. Then subtract from 360.',
              calc=dict(i=n - 1, j=0),
              steps=[S('Angles around a point add to', '360°'), S('Add the angles you know.', ' + '.join(map(str, known)) + f' = {sum(known)}'),
                     S('Subtract from 360.', f'360 − {sum(known)} = {x}'), S('x =', f'{x}°')])


# ================================================================ naming, estimating, measuring and drawing angles
ATYPES = ['acute', 'right', 'obtuse', 'reflex']


def akind(d):
    return 'acute' if d < 90 else 'right' if d == 90 else 'obtuse' if d < 180 else 'straight' if d == 180 else 'reflex'


def _type_opts(rng, want, n):
    near = {'acute': ['acute', 'right', 'obtuse'], 'right': ['acute', 'right', 'obtuse'], 'obtuse': ['right', 'obtuse', 'reflex'],
            'reflex': ['acute', 'obtuse', 'reflex']}[want]
    if n == 2:
        other = {'acute': 'obtuse', 'right': 'acute', 'obtuse': 'acute', 'reflex': 'obtuse'}[want]
        near = [t for t in ATYPES if t in (want, other)]
    return near


def angclass4(grade, level, rng):
    sup = level == 'Support'
    if not sup and rng.random() < .35:
        want = rng.choice(ATYPES)
        d = {'acute': rng.choice([rng.randint(5, 85), 89, rng.randint(60, 88)]), 'right': 90,
             'obtuse': rng.choice([91, rng.randint(95, 175), 179]), 'reflex': rng.choice([181, rng.randint(190, 350), rng.randint(185, 270)])}[want]
        opts = _type_opts(rng, want, 3)
        return mk('angclass4', grade, level, f'An angle measures {d}{DEG}. Circle its type.', choice(opts, opts.index(want)),
                  mistakes={'acute': 'right or obtuse: compare with 90°. Less than 90° is acute.', 'right': 'acute or obtuse: exactly 90° is a right angle.',
                            'obtuse': 'reflex or right: between 90° and 180° is obtuse.', 'reflex': 'obtuse: greater than 180° is reflex.'}[want],
                  say='Compare with 90° and 180°. Less than 90°: acute. 90°: right. Between 90° and 180°: obtuse. More than 180°: reflex.',
                  stuck='Draw a number line 0 to 360. Mark 90 and 180. Where is the angle? Reteach: classify angles.',
                  ell='Show each angle with your arms and say its name.', tier2='Write < 90, = 90, < 180 or > 180 first.',
                  calc=dict(deg=d),
                  steps=[S('Compare with 90° and 180°.', f'{d}°'), S({'acute': 'Less than 90°.', 'right': 'Exactly 90°.', 'obtuse': 'Between 90° and 180°.',
                                                                    'reflex': 'More than 180°.'}[want], ''), S(f'It is {"an" if want[0] in "aeio" else "a"} {want} angle.', want)])
    want = rng.choice(['acute', 'obtuse', 'reflex'] if sup else ATYPES)
    d = {'acute': rng.randint(30, 60) if sup else rng.randint(20, 80), 'right': 90,
         'obtuse': rng.randint(115, 150) if sup else rng.randint(100, 165), 'reflex': rng.randint(220, 300) if sup else rng.randint(200, 320)}[want]
    rot = 0 if sup else rng.randint(0, 70)
    sec = (0, 1, None, True) if d != 90 else (0, 1, None, False)
    pic = fan([rot, rot + d], [sec], 240, 190)
    opts = _type_opts(rng, want, 2 if sup else 3)
    return mk('angclass4', grade, level, 'Circle the name of the marked angle.', choice(opts, opts.index(want)), pic,
              mistakes={'acute': 'obtuse: mixed up the words. Acute is less than a right angle.', 'right': 'acute or obtuse: the square shows 90°.',
                        'obtuse': 'reflex: look at the marked angle (the red arc), not the angle outside it.',
                        'reflex': 'obtuse: the red arc goes the long way round. It is more than a straight line.'}[want],
              say='Look at the red arc. Compare it with a right angle (90°) and a straight line (180°).',
              stuck='Put a paper corner and a ruler on the angle. Reteach: classify angles.',
              ell='Show with your arms: acute, right, obtuse, reflex. Student copies and says the name.',
              tier2='Is it smaller than a square corner? Is it more than a straight line?',
              calc=dict(i=0, j=1),
              steps=[S('Look at the marked angle.', ''), S('Compare with 90° and 180°.', ''), S(f'It is {"an" if want[0] in "aeio" else "a"} {want} angle.', want)])


def protdraw(grade, level, rng):
    sup = level == 'Support'
    side = 'right' if sup else rng.choice(['right', 'left'])
    while True:
        t = rng.randint(2, 16) * 10 if sup else rng.randint(4, 32) * 5
        if abs(t - 90) >= 20 and (not sup or 20 <= t <= 160): break
    at = lambda v: v if side == 'right' else 180 - v              # math angle of the mark for v on the right scale
    vals = [t, 180 - t] if sup else [t, 180 - t, t + 10 if t + 10 < 175 else t - 10]
    labs = ['A', 'B', 'C'][:len(vals)]
    pos = sorted(vals, key=lambda v: -at(v))                       # letters A, B, C from left to right
    dots = [(labs[i], at(v)) for i, v in enumerate(pos)]
    right = labs[pos.index(t)]
    wrongL = labs[pos.index(180 - t)]
    scale = 'red' if side == 'right' else 'blue'
    pic = protractor(side, dots=dots, scales=1 if sup else 2)
    return mk('protdraw', grade, level, f'Which dot makes a {t}{DEG} angle?', circle(labs, labs.index(right)), pic,
              read=f'The line goes along 0 on the {side}. You draw a {t}° angle. Which dot do you join to the center? Circle it.',
              mistakes=f'{wrongL}: read the other scale ({180 - t}°). Use the scale that starts at 0 on the line.',
              say=f'The line is on 0 on the {side}. Count up from that 0: ' + ('the red numbers.' if side == 'right' else 'the blue numbers.') + f' Find {t}.',
              stuck='Put a real protractor on the line. Put a finger on the 0 on the line. Count up in tens. Reteach: draw lines and angles accurately.',
              ell='Point: "center", "zero", "line". Count the tens with the student.',
              tier2=f'Trace the {scale} scale from 0 with a finger.',
              calc=dict(target=t),
              steps=[S(f'The line is on 0 on the {side}.', '0'), S(f'Use the {scale} numbers. Count up to {t}.', f'{t}°'), S(f'Join dot {right} to the center.', right)])


def angest(grade, level, rng):
    sup = level == 'Support'
    while True:
        d = rng.randint(4, 34) * 5
        if not sup or abs(d - 90) >= 25: break
    if sup:
        o = d + 70 if d < 90 else d - 70
        opts = sorted([d, o])
    else:
        cand = [d + s for s in (-90, -60, -45, 45, 60, 90) if 10 <= d + s <= 175]
        a = rng.choice(cand); b = rng.choice([c for c in cand if abs(c - a) >= 35] or [c for c in cand if c != a])
        opts = sorted([d, a, b])
    rot = 0 if sup else rng.randint(0, 60)
    L = (1, 1) if sup else rng.choice([(1, 1), (1, .65), (.65, 1)])
    pic = D.angle(d, rot, 240, 190, L=L, checker=sup)
    return mk('angest', grade, level, 'Circle the best estimate.', choice([f'{o}{DEG}' for o in opts], opts.index(d)), pic,
              read='Estimate the size of the angle. Circle the best estimate.',
              mistakes='Picked a number for the wrong type of angle. Name the type first: acute or obtuse.',
              say='Name the type first. Then compare with 45°, 90° and 135°.',
              stuck='Fold a paper corner (90°) and fold it again (45°). Hold them on the angle. Reteach: estimate angles.',
              ell='Say "about". Show 45°, 90° and 135° with your arms.',
              tier2='Use the dashed square corner: is the angle smaller or bigger?' if sup else 'Use a paper corner as a 90° checker.',
              calc=dict(),
              steps=[S('Name the type.', akind(d)), S('Compare with 45°, 90°, 135°.', ''), S('The best estimate is', f'{d}°')])


def protread(grade, level, rng):
    sup = level == 'Support'
    side = 'right' if sup else rng.choice(['right', 'left'])
    while True:
        d = rng.randint(2, 16) * 10 if sup else rng.randint(3, 33) * 5
        if abs(d - 90) >= 10 and (sup or d % 10 or rng.random() < .4): break
    pic = protractor(side, deg=d, scales=1 if sup else 2)
    scale = 'red' if side == 'right' else 'blue'
    return mk('protread', grade, level, 'Measure the angle.', dg(d), pic,
              read=f'One arm is on 0 on the {side}. Measure the angle.',
              mistakes=f'{180 - d}: read the other scale. Count up from the 0 on the arm. Check: is it {akind(d)}?',
              say=f'One arm is on 0 on the {side}. Use the {scale} numbers: count up from that 0.',
              stuck='Put a real protractor on a drawn angle. Center on the vertex, 0 on one arm. Count in tens. Reteach: measure angles up to 180°.',
              ell='Point: "center", "zero", "arm". Count the tens with the student.',
              tier2=f'Trace the {scale} scale from 0 to the arm with a finger.',
              calc=dict(),
              steps=[S(f'One arm is on 0 on the {side}.', '0'), S(f'Use the {scale} numbers. Count up to the other arm.', f'{d}'),
                     S(f'It is {akind(d)}, so the answer makes sense.', f'{d}°')])


# ================================================================ points, lines, line segments and rays
PNAME = {'segment': 'line segment', 'ray': 'ray', 'line': 'line'}


def plsr(grade, level, rng):
    sup = level == 'Support'
    letters = rng.choice([('A', 'B'), ('C', 'D'), ('E', 'F'), ('J', 'K'), ('P', 'Q'), ('M', 'N')])
    if sup or rng.random() < .5:
        want = rng.choice(['segment', 'ray', 'line'])
        others = [k for k in ('segment', 'ray', 'line') if k != want]
        ks = shuffled(rng, [want] + ([rng.choice(others)] if sup else others))
        opts = [plsr_pic(k, *letters, W=240, H=90) for k in ks]
        return mk('plsr', grade, level, f'Circle the {PNAME[want]}.', circle(opts, ks.index(want)),
                  mistakes={'segment': 'A ray or a line: a line segment has 2 endpoints and no arrows.', 'ray': 'A line: a ray has 1 endpoint and 1 arrow.',
                            'line': 'A ray: a line has 2 arrows. It goes on forever both ways.'}[want],
                  say='Look at the ends. No arrows: line segment. 1 arrow: ray. 2 arrows: line.',
                  stuck='Draw each one with the student and say the rule. Reteach: points, lines, line segments and rays.',
                  ell='Point to an arrow and say "it goes on". Point to an end and say "it stops".',
                  tier2='Count the arrows on each one.',
                  calc=dict(want=want),
                  steps=[S('Count the arrows.', '0, 1 or 2'), S({'segment': 'A line segment: 0 arrows.', 'ray': 'A ray: 1 arrow.', 'line': 'A line: 2 arrows.'}[want], ''),
                         S(f'Circle the {PNAME[want]}.', '')])
    kind = rng.choice(['segment', 'ray', 'ray', 'line'])
    a, b = letters
    rev = kind == 'ray' and rng.random() < .5
    rot = rng.choice([0, 8, -8])
    pic = plsr_pic(kind, b, a, W=280, H=110, rot=rot) if rev else plsr_pic(kind, a, b, W=280, H=110, rot=rot)
    e = b if rev else a                                            # the endpoint of a ray
    o = a if rev else b
    right = {'segment': f'line segment {a}{b}', 'line': f'line {a}{b}', 'ray': f'ray {e}{o}'}[kind]
    if kind == 'ray':
        opts = [right, f'ray {o}{e}', f'line {e}{o}']
    else:
        opts = [right] + [n for n in (f'ray {a}{b}', f'line {a}{b}', f'line segment {a}{b}') if n != right][:2]
    opts = shuffled(rng, opts)
    return mk('plsr', grade, level, 'Circle the name.', choice(opts, opts.index(right)), pic,
              mistakes=f'ray {o}{e}: a ray is named from its endpoint first.' if kind == 'ray' else 'Mixed up the arrows. 2 arrows: line. No arrows: line segment.',
              say='Count the arrows. A ray starts at its endpoint: name the endpoint first.',
              stuck='Draw it with the student. Trace from the endpoint toward the arrow, saying the letters. Reteach: points, lines, line segments and rays.',
              ell='Say "endpoint" (it stops) and "arrow" (it goes on).',
              tier2='Circle the endpoints. Count the arrows.',
              calc=dict(kind=kind),
              steps=[S('Count the arrows.', {'segment': 0, 'ray': 1, 'line': 2}[kind]), S('It is a ' + PNAME[kind] + '.', ''),
                     S('Name it.' + (' Endpoint first.' if kind == 'ray' else ''), right)])


# ================================================================ coordinates
def _mark_xy(p):
    return (p[0], p[1])


def coordread4(grade, level, rng):
    sup = level == 'Support'
    n = 6 if sup else 8
    W = 230 if sup else 260
    fs = 22 if sup else 20
    r = rng.random()
    if sup or r < .45:
        while True:
            p = (rng.randint(1, n), rng.randint(1, n))
            if p[0] != p[1]: break
        marks = ['star'] if sup else shuffled(rng, ['star', 'tri', 'sq'])
        others = G3._pts_distinct(rng, n, len(marks) - 1, 1, avoid=(p, (p[1], p[0])))
        pts = [(p[0], p[1], 'X', marks[0])] + [(q[0], q[1], '', m) for q, m in zip(others, marks[1:])]
        opts = G3._pair_opts(rng, p, n)
        if sup: opts = shuffled(rng, [p, (p[1], p[0])])
        pic = G3.grid(n, pts, W=W, H=W, fs=fs, guides=[p] if sup else ())
        what = G3.MARKS[marks[0]]
        return mk('coordread4', grade, level, f'Circle the coordinates of the {what}.', choice([xy(o) for o in opts], opts.index(p)), pic,
                  mistakes=f'{xy((p[1], p[0]))}: read up first. Read the x-axis first (across), then the y-axis (up).',
                  say='Start at the origin (0, 0). Go across the x-axis, then up. Write (x, y).',
                  stuck='Put a finger on the origin. Walk along the x-axis to the shape, then up. Reteach: read and plot coordinates.',
                  ell='Say "across, then up" with your hand. Use the frame: "( ___ , ___ )".',
                  tier2='Follow the dashed lines to the numbers.' if sup else 'Draw a line down and a line across to the axes.',
                  calc=dict(),
                  steps=[S('Across the x-axis:', p[0]), S('Up the y-axis:', p[1]), S(f'The {what} is at', xy(p))])
    if r < .75:
        while True:
            p = (rng.randint(1, n), rng.randint(1, n))
            if abs(p[0] - p[1]) >= 2: break
        sw = (p[1], p[0])
        third = G3._pts_distinct(rng, n, 1, 1, avoid=(p, sw))[0]
        pts = shuffled(rng, [p, sw, third])
        labs = ['P', 'Q', 'R']
        pic = G3.grid(n, [(q[0], q[1], labs[i], 'dot') for i, q in enumerate(pts)], W=W, H=W, fs=fs)
        want = labs[pts.index(p)]
        return mk('coordread4', grade, level, f'Which point is at {xy(p)}? Circle it.', circle(labs, labs.index(want)), pic,
                  mistakes=f'{labs[pts.index(sw)]}: went up {p[0]} first. Go across first, then up.',
                  say=f'Start at the origin. Go across {p[0]}, then up {p[1]}.',
                  stuck='Walk a finger along the x-axis, then up. Reteach: read and plot coordinates.',
                  ell='Say "across, then up". Student walks a finger on the grid.', tier2='Draw an arrow across, then an arrow up.',
                  calc=dict(p=list(p)),
                  steps=[S('Go across to', p[0]), S('Go up to', p[1]), S('The point is', want)])
    y = rng.randint(1, 9); x1, x2 = sorted(rng.sample(range(0, 11), 2))
    axis = rng.choice(['y', 'x'])
    if axis == 'y':
        A, B = (x1, y), (x2, y)
        k = rng.choice([v for v in range(0, 11) if v not in (x1, x2, y)])
        right = (k, y); wrong = [(y, k), (k, y + rng.choice([1, 2]))]
        what = 'horizontal'
    else:
        A, B = (y, x1), (y, x2)
        k = rng.choice([v for v in range(0, 11) if v not in (x1, x2, y)])
        right = (y, k); wrong = [(k, y), (y + rng.choice([1, 2]), k)]
        what = 'vertical'
    opts = shuffled(rng, [right] + wrong)
    same = 'second' if axis == 'y' else 'first'
    return mk('coordread4', grade, level, f'A {xy(A)} and B {xy(B)} are on a {what} line. Which point is on the line too?',
              choice([xy(o) for o in opts], opts.index(right)),
              mistakes=f'{xy(wrong[0])}: the numbers are swapped. On a {what} line the {same} number stays the same.',
              say=f'On a {what} line, the {"y" if axis == "y" else "x"}-coordinate stays the same.',
              stuck=f'Plot A and B on grid paper. Join them. Which point is on the line? Reteach: read and plot coordinates.',
              ell=f'Say "{what}" and show it with your arm. Point to the {same} number.',
              tier2='Plot all the points on grid paper.',
              calc=dict(A=list(A), B=list(B)),
              steps=[S(f'A and B have the same {"y" if axis == "y" else "x"}-coordinate.', A[1] if axis == 'y' else A[0]),
                     S('Find the point with that number in the same place.', ''), S('It is', xy(right))])


def _rect_opts(rng, ABC, Dp, n=10):
    A, B, C = ABC
    wrong = [(A[0] + B[0] - C[0], A[1] + B[1] - C[1]), (Dp[1], Dp[0]), (C[0] + B[0] - A[0], C[1] + B[1] - A[1]),
             (Dp[0] + 1, Dp[1]), (Dp[0], Dp[1] + 1), (Dp[0] - 1, Dp[1])]
    opts = [Dp]
    for q in wrong:
        if q not in opts and 0 <= q[0] <= n and 0 <= q[1] <= n: opts.append(q)
    return shuffled(rng, opts[:3])


def coordprob4(grade, level, rng):
    sup = level == 'Support'
    if sup:
        n = 6
        while True:
            x0, y0, w, h = rng.randint(0, 2), rng.randint(0, 2), rng.randint(2, 4), rng.randint(2, 3)
            if x0 + w <= n and y0 + h <= n: break
        R = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
        miss = rng.randrange(4)
        ABC = [R[(miss + 1 + j) % 4] for j in range(3)]
        Dp = R[miss]
        others = [o for o in _rect_opts(rng, ABC, Dp, n) if o != Dp]
        opts = shuffled(rng, [Dp, others[0]])
        pic = G3.grid(n, [(p[0], p[1], 'ABC'[i], 'dot') for i, p in enumerate(ABC)], W=230, H=230, fs=22, segs=[(ABC[0], ABC[1]), (ABC[1], ABC[2])])
        return mk('coordprob4', grade, level, 'ABCD is a rectangle. Circle D.', choice([xy(o) for o in opts], opts.index(Dp)), pic,
                  read='A, B and C are 3 vertices of a rectangle. Circle the coordinates of the 4th vertex, D.',
                  mistakes=f'{xy((Dp[1], Dp[0]))}: the numbers are swapped.',
                  say='Opposite sides of a rectangle are equal. D lines up with A one way and with C the other way.',
                  stuck='Draw the 2 missing sides with a ruler. Reteach: problem solving with coordinates.',
                  ell='Say "across" and "up". Use the frame: "D is at ( ___ , ___ )."',
                  tier2='Plot each choice and join it. Which one makes a rectangle?',
                  calc=dict(),
                  steps=[S('D is opposite B.', ''), S('D lines up with A and with C.', ''), S('D is at', xy(Dp))])
    r = rng.random()
    if r < .45:
        while True:
            x0, y0, w, h = rng.randint(0, 5), rng.randint(0, 5), rng.randint(2, 7), rng.randint(2, 6)
            if x0 + w <= 10 and y0 + h <= 10 and w != h: break
        R = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
        miss = rng.randrange(4)
        ABC = [R[(miss + 1 + j) % 4] for j in range(3)]
        Dp = R[miss]
        opts = _rect_opts(rng, ABC, Dp)
        txt = ', '.join(f'{l} {xy(p)}' for l, p in zip('ABC', ABC))
        return mk('coordprob4', grade, level, f'A rectangle has vertices {txt}. Find D.', choice([xy(o) for o in opts], opts.index(Dp)),
                  read=f'A rectangle ABCD has vertices {txt}. Circle the coordinates of D.',
                  mistakes=f'{xy((Dp[1], Dp[0]))}: the numbers are swapped. Others: a point that does not make right angles.',
                  say='On a horizontal side the y-coordinates are the same. On a vertical side the x-coordinates are the same.',
                  stuck='Plot A, B and C on grid paper and draw the rectangle. Reteach: problem solving with coordinates.',
                  ell='Say "same x" and "same y". Point to the numbers that match.',
                  tier2='Sketch the rectangle. Write each vertex at its corner.',
                  calc=dict(pts=[list(p) for p in ABC]),
                  steps=[S('D is next to A and next to C.', ''), S('D takes one number from A and one from C.', ''), S('D is at', xy(Dp))])
    if r < .75:
        while True:
            y = rng.randint(0, 10); x1, x2 = sorted(rng.sample(range(0, 11), 2))
            if x2 - x1 >= 3: break
        vert = rng.random() < .4
        A, B = ((y, x1), (y, x2)) if vert else ((x1, y), (x2, y))
        L = x2 - x1
        return mk('coordprob4', grade, level, f'A {xy(A)} and B {xy(B)} are vertices of a rectangle. How long is side AB?', digits(L),
                  read=f'A {xy(A)} and B {xy(B)} are 2 vertices of a rectangle. How many squares long is side AB?',
                  mistakes=f'{x1 + x2}: added the coordinates. Find the difference.',
                  say=f'A and B have the same {"x" if vert else "y"}-coordinate, so AB is {"vertical" if vert else "horizontal"}. Subtract the other numbers.',
                  stuck='Plot A and B on grid paper. Count the squares between them. Reteach: problem solving with coordinates.',
                  ell='Say "difference" and "how far". Count the squares with the student.',
                  tier2='Count on from the smaller number to the bigger one.',
                  calc=dict(A=list(A), B=list(B)),
                  steps=[S(f'The {"x" if vert else "y"}-coordinates are the same.', y), S('Subtract the other numbers.', f'{x2} − {x1} = {L}'), S('AB is', f'{L} squares')])
    while True:
        x0, y0, s = rng.randint(0, 6), rng.randint(0, 6), rng.randint(2, 5)
        if x0 + s <= 10 and y0 + s <= 10: break
    A, B = (x0, y0), (x0 + s, y0)
    C = (x0 + s, y0 + s)
    opts = [C]
    for q in [(x0 + s, y0 + s - 1), (y0 + s, x0 + s), (x0 + s + 1, y0 + s), (x0, y0 + s)]:
        if q not in opts and 0 <= q[0] <= 10 and 0 <= q[1] <= 10: opts.append(q)
    opts = shuffled(rng, opts[:3])
    return mk('coordprob4', grade, level, f'A square has vertices A {xy(A)} and B {xy(B)} at the bottom. Find the top right vertex.',
              choice([xy(o) for o in opts], opts.index(C)),
              read=f'A square has its bottom vertices at A {xy(A)} and B {xy(B)}. Circle the coordinates of the top right vertex.',
              mistakes='Did not use the side length. All the sides of a square are equal.',
              say=f'AB is {s} long. All the sides of a square are equal. Go up {s} from B.',
              stuck='Plot A and B on grid paper. Draw the square. Reteach: problem solving with coordinates.',
              ell='Say "the same length". Count the squares with the student.',
              tier2='Find the length of AB first.',
              calc=dict(A=list(A), B=list(B)),
              steps=[S('AB is', f'{B[0]} − {A[0]} = {s}'), S(f'Go up {s} from B.', f'{B[1]} + {s} = {B[1] + s}'), S('The vertex is at', xy(C))])


def reflect4(grade, level, rng):
    sup = level == 'Support'
    n = 6 if sup else 8
    W = 230 if sup else 260
    fs = 22 if sup else 20
    if not sup and rng.random() < .3:
        if rng.random() < .5:
            return G3.symfigure(grade, level, rng)
        axis = rng.choice(['v', 'h']); m = rng.randint(3, 7)
        while True:
            p = (rng.randint(0, 10), rng.randint(0, 10))
            q = (2 * m - p[0], p[1]) if axis == 'v' else (p[0], 2 * m - p[1])
            if (p[0] if axis == 'v' else p[1]) != m and 0 <= q[0] <= 12 and 0 <= q[1] <= 12: break
        dd = abs((p[0] if axis == 'v' else p[1]) - m)
        wrong = [(q[0] + (1 if q[0] < 12 else -1), q[1]) if axis == 'v' else (q[0], q[1] + (1 if q[1] < 12 else -1)),
                 (p[0], 2 * m - p[1]) if axis == 'v' else (2 * m - p[0], p[1]), (q[1], q[0])]
        opts = [q]
        for w in wrong:
            if w not in opts and min(w) >= 0: opts.append(w)
        opts = shuffled(rng, opts[:3])
        line = f'x = {m}' if axis == 'v' else f'y = {m}'
        return mk('reflect4', grade, level, f'{xy(p)} is reflected in the {"vertical" if axis == "v" else "horizontal"} line {line}. Where is the image?',
                  choice([xy(o) for o in opts], opts.index(q)),
                  mistakes=f'Changed the wrong coordinate. A {"vertical" if axis == "v" else "horizontal"} mirror changes only the {"x" if axis == "v" else "y"}-coordinate.',
                  say=f'The point is {dd} from the line. The image is {dd} from the line on the other side.',
                  stuck='Draw the grid and the line. Count the squares to the line, then the same on the other side. Reteach: reflection.',
                  ell='Say "the same distance". Count to the line and past it with the student.',
                  tier2='Sketch the line and the point on grid paper.',
                  calc=dict(axis=axis, m=m, p=list(p)),
                  steps=[S(f'Distance to the line {line}:', dd), S(f'Go {dd} past the line.', ''), S('The image is at', xy(q))])
    axis = 'v' if sup else rng.choice(['v', 'h'])
    while True:
        m = rng.randint(2, n - 2)
        p = (rng.randint(0, n), rng.randint(0, n))
        c = p[0] if axis == 'v' else p[1]
        dd = abs(c - m)
        q = (2 * m - p[0], p[1]) if axis == 'v' else (p[0], 2 * m - p[1])
        if 1 <= dd <= (2 if sup else 4) and 0 <= min(q) and max(q) <= n and p[0] != p[1] and q[0] != q[1]: break
    wrong = [((q[0] + (1 if q[0] < c else -1), q[1]) if axis == 'v' else (q[0], q[1] + (1 if q[1] < c else -1))),
             (p[0] + (q[0] - p[0]) * 2, p[1]) if axis == 'v' else (p[0], p[1] + (q[1] - p[1]) * 2),
             (q[1], q[0]), ((q[0] - (1 if q[0] < c else -1), q[1]) if axis == 'v' else (q[0], q[1] - (1 if q[1] < c else -1)))]
    opts = [q]
    for w in wrong:
        if w not in opts and w != p and 0 <= min(w) and max(w) <= n: opts.append(w)
    opts = shuffled(rng, opts[:2 if sup else 3])
    pic = grid_mirror(G3.grid(n, [(p[0], p[1], 'A', 'dot')], W=W, H=W, fs=fs), axis, m, n)
    return mk('reflect4', grade, level, 'Reflect A in the dashed line. Circle the image.', choice([xy(o) for o in opts], opts.index(q)), pic,
              read='Reflect point A in the red dashed line. Circle the coordinates of the image.',
              mistakes='One square out: the image must be the same distance from the line as A, on the other side.',
              say=f'A is {dd} square{"s" if dd > 1 else ""} from the line. Go {dd} past the line on the other side.',
              stuck='Put a mirror on the dashed line. Count the squares from A to the line, then the same past it. Reteach: reflection.',
              ell='Say "the same distance". Count with the student: to the line, then past the line.',
              tier2='Put a counter on A. Count the squares to the line and the same again.',
              calc=dict(axis=axis),
              steps=[S('A is at', xy(p)), S(f'A is {dd} from the line. Go {dd} past it.', ''), S('The image is at', xy(q))])


# ================================================================ polygons
REGSET = {3: ('triangle', ['isosceles', 'right tri']), 4: ('square', ['rhombus', 'rectangle']), 5: ('pentagon', ['house', 'arrow pentagon']),
          6: ('hexagon', ['tall hexagon', 'L hexagon']), 8: ('octagon', ['tall hexagon', 'house'])}
RPTS = {'isosceles': G3.tri_sides(1.7, 1.7, 1.2), 'right tri': [(0, 0), (1.6, 0), (0, 1.2)], 'rhombus': G3.QUAD['rhombus'],
        'rectangle': G3.QUAD['rectangle'], 'house': D.SHAPES['house'], 'arrow pentagon': D.SHAPES['arrow pentagon'],
        'tall hexagon': D.SHAPES['tall hexagon'], 'L hexagon': D.SHAPES['L hexagon']}


def regpoly4(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if sup or r < .45:
        n = rng.choice([3, 4, 5, 6] if sup else [3, 4, 5, 6, 8])
        reg, irr = REGSET[n]
        ks = [reg] + (rng.sample(irr, 1) if sup else list(irr))
        ks = shuffled(rng, ks)
        fill = rng.choice(D.FILLS)
        opts = [G3.mshape(G3.POLY.get(k) if k in G3.REGULAR else RPTS.get(k) or G3.POLY[k], 200, 170, fill=fill, ticks=True, ra=True, pad=16) for k in ks]
        return mk('regpoly4', grade, level, 'Circle the regular polygon.', circle(opts, ks.index(reg)),
                  mistakes='The rhombus or the rectangle: its sides OR its angles are equal, not both.' if n == 4 else 'A shape that looks neat: check every side AND every angle.',
                  say='A regular polygon has all its sides equal AND all its angles equal.',
                  stuck='Check the tick marks (equal sides), then the corners. Reteach: regular and irregular polygons.',
                  ell='Say "regular: same sides, same angles". Student points to the marks.',
                  tier2='Check 2 things on each shape: the sides, then the angles.',
                  calc=dict(),
                  steps=[S('Are all the sides equal?', ''), S('Are all the angles equal?', ''), S('Both yes: regular.', reg)])
    if r < .75:
        n = rng.choice([4, 5, 6, 8])
        nm = {4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 8: 'octagon'}[n]
        case = rng.choice(['sides', 'angles', 'both', 'none'])
        txt = {'sides': f'{an(nm, True)} has {n} equal sides. Its angles are not all equal.', 'angles': f'{an(nm, True)} has {n} equal angles. Its sides are not all equal.',
               'both': f'{an(nm, True)} has {n} equal sides and {n} equal angles.', 'none': f'{an(nm, True)} has no equal sides.'}[case]
        want = 'regular' if case == 'both' else 'irregular'
        opts = ['regular', 'irregular']
        return mk('regpoly4', grade, level, txt + ' Is it regular or irregular?', choice(opts, opts.index(want)),
                  mistakes='regular: equal sides alone, or equal angles alone, is not enough.' if case in ('sides', 'angles') else
                  ('irregular: equal sides AND equal angles make it regular.' if case == 'both' else 'regular: check the sides.'),
                  say='Regular needs both: all the sides equal and all the angles equal.',
                  stuck='Draw a rhombus (equal sides) and a rectangle (equal angles). Neither is regular. Reteach: regular and irregular polygons.',
                  ell='Say "both". Tick 2 boxes: sides, angles.', tier2='Tick: sides equal? angles equal? Both ticks: regular.',
                  calc=dict(case=case),
                  steps=[S('Sides all equal?', 'yes' if case in ('sides', 'both') else 'no'), S('Angles all equal?', 'yes' if case in ('angles', 'both') else 'no' if case == 'sides' else 'no need to check'),
                         S('It is', want)])
    n = rng.choice([3, 4, 5, 6, 8])
    nm = {3: 'equilateral triangle', 4: 'square', 5: 'regular pentagon', 6: 'regular hexagon', 8: 'regular octagon'}[n]
    side = rng.randint(3, 12)
    return mk('regpoly4', grade, level, f'{an(nm, True)} has sides of {side} cm. Find the perimeter.', digits(n * side, 'cm'),
              mistakes=f'{side * (n - 1)} or {side * (n + 1)}: used the wrong number of sides. {n + side}: added, did not multiply.',
              say=f'A regular polygon has all its sides equal. {an(nm, True)} has {n} sides.',
              stuck=f'Draw the shape. Write {side} on every side and add. Reteach: regular and irregular polygons.',
              ell='Say "perimeter: all the way round". Trace a shape with a finger.', tier2=f'Write {side} cm {n} times and add, or use {n} × {side}.',
              calc=dict(n=n, side=side),
              steps=[S(f'{an(nm, True)} has {n} equal sides.', n), S('Multiply the side by the number of sides.', f'{n} × {side} = {n * side}'), S('The perimeter is', f'{n * side} cm')])


# ================================================================ translation
TRI = [(0, 0), (3, 0), (0, 2)]


def _move(dx, dy):
    return G3._move_words(dx, dy)


def trans4(grade, level, rng):
    sup = level == 'Support'
    if sup:
        return G3.translate(grade, level, rng) if rng.random() < .5 else G3.transdesc(grade, level, rng)
    r = rng.random()
    if r < .35:
        return G3.transdesc(grade, level, rng)
    if r < .65:
        while True:
            m1 = (rng.randint(1, 6) * rng.choice([1, -1]), rng.randint(1, 5) * rng.choice([1, -1]))
            m2 = (rng.randint(1, 6) * rng.choice([1, -1]), rng.randint(1, 5) * rng.choice([1, -1]))
            dx, dy = m1[0] + m2[0], m1[1] + m2[1]
            if dx and dy and ((m1[0] > 0) != (m2[0] > 0) or (m1[1] > 0) != (m2[1] > 0)): break
        right = _move(dx, dy)
        cands = [_move(abs(m1[0]) + abs(m2[0]) * (1 if dx > 0 else -1), dy), _move(dx, abs(m1[1]) + abs(m2[1]) * (1 if dy > 0 else -1)),
                 _move(-dx, -dy), _move(dx, -dy), _move(dy, dx)]
        opts = [right]
        for c in cands:
            if c and c not in opts: opts.append(c)
        opts = shuffled(rng, opts[:3])
        return mk('trans4', grade, level, f'A moves {_move(*m1)}. Then it moves {_move(*m2)}. Describe the whole translation.', choice(opts, opts.index(right)),
                  read=f'A shape moves {_move(*m1)}. Then it moves {_move(*m2)}. Circle the whole translation.',
                  mistakes='Added all the squares. A move left takes away from a move right (and down from up).',
                  say='Work out across and up or down on their own. Right and left cancel out; up and down cancel out.',
                  stuck='Move a counter on grid paper: the first move, then the second. Count from the start. Reteach: translation.',
                  ell='Say "right", "left", "up", "down" with your hand. Move a counter.',
                  tier2='Write the across moves: + for right, − for left. Then the up and down moves.',
                  calc=dict(m1=list(m1), m2=list(m2)),
                  steps=[S('Across:', f'{m1[0]:+d} {m2[0]:+d} = {dx:+d}'.replace('-', '−')), S('Up or down:', f'{m1[1]:+d} {m2[1]:+d} = {dy:+d}'.replace('-', '−')),
                         S('The whole translation:', right)])
    n = 9
    quads = [[(x, y) for x in xs for y in ys] for xs in ((0, 1), (5, 6)) for ys in ((0, 1, 2), (5, 6, 7))]
    places = [rng.choice(q) for q in shuffled(rng, quads)]
    ax, ay = places[0]
    A = [(ax + x, ay + y) for x, y in TRI]
    tx, ty = places[1]
    trans = [(tx + x, ty + y) for x, y in TRI]
    fx, fy = places[2]
    flip = [(fx + 3 - x, fy + y) for x, y in TRI]                  # reflected (flipped across)
    rx, ry = places[3]
    turn = [(rx + 3 - x, ry + 2 - y) for x, y in TRI]              # a half turn
    shapes = shuffled(rng, [trans, flip, turn])
    labs = ['B', 'C', 'D']
    fills = ['#fde08a', '#b7e1a9', '#f8cfca']
    s = G3.grid(n, (), W=270, H=270, fs=18)
    pic = grid_shapes(s, [('A', A, '#9ecbe8')] + [(labs[i], P, fills[i]) for i, P in enumerate(shapes)], fs=20)
    right = labs[shapes.index(trans)]
    dx, dy = tx - ax, ty - ay
    return mk('trans4', grade, level, 'Which shape is a translation of A? Circle it.', circle(labs, labs.index(right)), pic,
              mistakes='A flipped or turned shape. A translation only slides: the shape faces the same way.',
              say='A translation slides a shape. It does not turn or flip. Find the shape that faces the same way as A.',
              stuck='Trace A on tracing paper. Slide it (do not turn it) onto each shape. Reteach: translation.',
              ell='Say "slide". Slide a paper shape on the desk. Then flip it and turn it: "not a slide".',
              tier2='Look at the right angle of each triangle. Is it in the same corner as in A?',
              calc=dict(),
              steps=[S('A translation slides the shape. It faces the same way.', ''), S('Compare the right angle and the long side.', ''),
                     S(f'{right} is A moved {_move(dx, dy)}.', right)])


def transcoord(grade, level, rng):
    sup = level == 'Support'
    if sup:
        return G3.translate(grade, level, rng)
    r = rng.random()
    big = rng.random() < .25
    lim = 30 if big else 10
    while True:
        p = (rng.randint(0, lim), rng.randint(0, lim))
        dx = rng.randint(1, 10 if big else 5) * rng.choice([1, -1]); dy = rng.randint(1, 10 if big else 5) * rng.choice([1, -1])
        q = (p[0] + dx, p[1] + dy)
        if 0 <= min(q) and max(q) <= lim and q[0] != q[1] and p != q: break
    mv = ' and '.join(f'{abs(v)} square{"s" if abs(v) > 1 else ""} {w}' for v, w in ((dx, 'right' if dx > 0 else 'left'), (dy, 'up' if dy > 0 else 'down')))
    if r < .6:
        wrong = [(p[0] - dx, p[1] + dy), (p[0] + dx, p[1] - dy), (p[0] + dy, p[1] + dx), (q[1], q[0])]
        opts = [q]
        for w in wrong:
            if w not in opts and min(w) >= 0: opts.append(w)
        opts = shuffled(rng, opts[:3])
        return mk('transcoord', grade, level, f'Translate {xy(p)} {mv}. Circle the new point.', choice([xy(o) for o in opts], opts.index(q)),
                  mistakes='Added when it should subtract: left and down make the number smaller. Or changed the wrong number.',
                  say='Left or right changes x (the first number). Up or down changes y (the second number). Right and up: add. Left and down: subtract.',
                  stuck='Plot the point on grid paper and move a counter. Reteach: translation with coordinates.',
                  ell='Say "x: across", "y: up and down". Point to each number.',
                  tier2='Write x and y. Change x first, then y.',
                  calc=dict(p=list(p), d=[dx, dy]),
                  steps=[S('x:', f'{p[0]} {"+" if dx > 0 else "−"} {abs(dx)} = {q[0]}'), S('y:', f'{p[1]} {"+" if dy > 0 else "−"} {abs(dy)} = {q[1]}'), S('The new point is', xy(q))])
    wrong = [(q[0] + dx, q[1] + dy), (q[0] - dx, q[1] + dy), (p[1], p[0]), (q[0] + dx, q[1] - dy), (p[0] + 1, p[1]), (p[0], p[1] + 1)]
    opts = [p]
    for w in wrong:
        if w not in opts and min(w) >= 0: opts.append(w)
    opts = shuffled(rng, opts[:3])
    return mk('transcoord', grade, level, f'A point is translated {mv} to {xy(q)}. Where did it start?', choice([xy(o) for o in opts], opts.index(p)),
              mistakes=f'{xy((q[0] + dx, q[1] + dy))}: moved it again. Work backward: do the opposite move.',
              say='Work backward. Undo the move: right becomes left, up becomes down.',
              stuck='Plot the end point on grid paper and move a counter back. Reteach: translation with coordinates.',
              ell='Say "backward" and "opposite". Show right then left with your hand.',
              tier2='Write the opposite move first. Then change x and y.',
              calc=dict(q=list(q), d=[dx, dy], back=True),
              steps=[S('Undo the move: do the opposite.', ''), S('x:', f'{q[0]} {"−" if dx > 0 else "+"} {abs(dx)} = {p[0]}'),
                     S('y:', f'{q[1]} {"−" if dy > 0 else "+"} {abs(dy)} = {p[1]}'), S('It started at', xy(p))])


# ================================================================ degrees
TURNS = {1: 'quarter turn', 2: 'half turn', 3: 'three-quarter turn', 4: 'full turn'}
DIRW = {'N': 'north', 'E': 'east', 'S': 'south', 'W': 'west'}


def degrees(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if sup:
        start = 'N'
        q = rng.choice([1, 2])
        end = D.DIRS[q]
        pic = G3.turn_pic(start, end, True, 200, 200)
        return mk('degrees', grade, level, 'How many degrees is the turn?', dg(90 * q), pic,
                  read='The gray arrow turns clockwise to the red arrow. How many degrees is the turn?',
                  mistakes=f'{q}: counted the quarters. Each quarter turn is 90°.' if q > 1 else '360: a full turn is 360°. A quarter turn is 90°.',
                  say='A full turn is 360°. A quarter turn is 90°. A half turn is 180°.',
                  stuck='Stand up and turn with the student, a quarter at a time, saying 90, 180. Reteach: understand and use degrees.',
                  ell='Turn your body and say "90 degrees", "180 degrees".',
                  tier2='Count the quarters. Write 90 for each one.',
                  calc=dict(),
                  steps=[S('Count the quarter turns.', q), S('Each quarter turn is 90°.', ' + '.join(['90'] * q)), S('The turn is', f'{90 * q}°')])
    if r < .3:
        q = rng.choice([1, 2, 3, 4])
        return mk('degrees', grade, level, f'How many degrees are in a {TURNS[q]}?', dg(90 * q),
                  mistakes={1: '100 or 45: a full turn is 360°; a quarter is 360 ÷ 4.', 2: '90: a half turn is 2 quarter turns.',
                            3: '180 or 300: 3 quarter turns is 3 × 90.', 4: '100 or 180: a full turn is 360°.'}[q],
                  say='A full turn is 360°. A quarter turn is 90°.',
                  stuck='Draw a circle and cut it into 4 quarters. Write 90° in each. Reteach: understand and use degrees.',
                  ell='Say "full turn: 360 degrees" and turn all the way round.',
                  tier2='Count in 90s: 90, 180, 270, 360.',
                  calc=dict(q=q),
                  steps=[S('A quarter turn is', '90°'), S(f'A {TURNS[q]} is {q} quarter{"s" if q > 1 else ""}.', f'{q} × 90'), S('', f'{90 * q}°')])
    if r < .55:
        h0 = rng.choice([12, 12, 3, 6, 9])
        q = rng.choice([1, 2, 3])
        h1 = (h0 + 3 * q - 1) % 12 + 1
        return mk('degrees', grade, level, f'The minute hand turns clockwise from {h0} to {h1}. How many degrees?', dg(90 * q),
                  mistakes=f'{3 * q}: counted the numbers. 3 numbers on the clock is a quarter turn, 90°.',
                  say='The minute hand turns clockwise. 12 to 3 is a quarter turn: 90°.',
                  stuck='Draw a clock face. Turn a pencil from one number to the other, a quarter at a time. Reteach: understand and use degrees.',
                  ell='Point at 12, 3, 6, 9 and say "90, 180, 270, 360".', tier2='Count the quarters: each is 3 numbers.',
                  calc=dict(h0=h0, h1=h1),
                  steps=[S('3 numbers on the clock is a quarter turn.', '90°'), S(f'{h0} to {h1}:', f'{q} quarter{"s" if q > 1 else ""}'), S('', f'{q} × 90 = {90 * q}°')])
    if r < .8:
        nm = rng.choice(NAMES)
        start = rng.choice(D.DIRS)
        q = rng.choice([1, 2, 3])
        cw = rng.random() < .6
        i0 = D.DIRS.index(start)
        end = D.DIRS[(i0 + (q if cw else -q)) % 4]
        wrong = D.DIRS[(i0 + (-q if cw else q)) % 4]
        opts = [end]
        for d in (wrong, D.DIRS[(i0 + 2) % 4], start, D.DIRS[(i0 + 1) % 4]):
            if d not in opts: opts.append(d)
        opts = sorted(opts[:3], key=D.DIRS.index)
        way = 'clockwise' if cw else 'counterclockwise'
        return mk('degrees', grade, level, f'{nm} faces {DIRW[start]}. {nm} turns {90 * q}{DEG} {way}. Which way does {nm} face now?',
                  choice([DIRW[o] for o in opts], opts.index(end)),
                  mistakes=f'{DIRW[wrong]}: turned the wrong way. Clockwise is the way clock hands go.' if q != 2 else 'A quarter turn: 180° is a half turn.',
                  say=f'90° is a quarter turn. {90 * q}° is {q} quarter turn{"s" if q > 1 else ""}.',
                  stuck='Stand up and face the north sign in the room. Turn a quarter at a time, saying 90, 180. Reteach: understand and use degrees.',
                  ell='Act it out: point, turn, say "90 degrees".', tier2='Draw a compass: N, E, S, W. Move a pencil a quarter at a time.',
                  calc=dict(start=start, q=q, cw=cw),
                  steps=[S(f'{90 * q}° is', f'{q} quarter turn{"s" if q > 1 else ""}'), S(f'Turn {way} from {DIRW[start]}.', ' → '.join(DIRW[D.DIRS[(i0 + (j if cw else -j)) % 4]] for j in range(q + 1))),
                         S(f'{nm} faces', DIRW[end])])
    nm = rng.choice(NAMES)
    a, b = rng.choice([(90, 180), (180, 90), (90, 90), (180, 180), (90, 270), (270, 90)])
    t = a + b
    what = {180: 'a half turn', 270: 'a three-quarter turn', 360: 'a full turn'}[t]
    return mk('degrees', grade, level, f'{nm} turns {a}{DEG} clockwise. Then {nm} turns {b}{DEG} clockwise. How many degrees in all?', dg(t),
              mistakes=f'{abs(a - b)}: subtracted. Both turns go the same way, so add them.',
              say='Both turns are clockwise. Add them.', stuck='Turn with the student: the first turn, then the second. Reteach: understand and use degrees.',
              ell='Say "then" and "in all". Turn your body twice.', tier2='Write the 2 turns and add.',
              calc=dict(a=a, b=b),
              steps=[S('Add the turns.', f'{a} + {b} = {t}'), S(f'{t}° is {what}.', ''), S('In all:', f'{t}°')])


# ================================================================ lengths and angles in shapes
def shapemiss(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if sup and r < .4:
        w, h = rng.randint(3, 9), rng.randint(2, 6)
        if w == h: w += 1
        which = rng.choice(['w', 'h'])
        labels = ['a', f'{h} cm', f'{w} cm', ''] if which == 'w' else [f'{w} cm', f'{h} cm', '', 'a']
        pic = poly_pic([(0, 0), (w, 0), (w, h), (0, h)], 280, 200, fill=rng.choice(D.FILLS), labels=labels, fs=22)
        v = w if which == 'w' else h
        return mk('shapemiss', grade, level, 'The shape is a rectangle. Find the length a.', digits(v, 'cm'), pic,
                  mistakes=f'{w + h}: added the sides. Opposite sides of a rectangle are equal.',
                  say='Opposite sides of a rectangle are the same length.',
                  stuck='Fold a paper rectangle so opposite sides meet. Reteach: lengths and angles in shapes.',
                  ell='Say "opposite" and "equal". Point to the 2 sides.', tier2='Find the side opposite a. Copy its length.',
                  calc=dict(kind='rect', w=w, h=h, which=which),
                  steps=[S('a is opposite a side we know.', ''), S('Opposite sides are equal.', ''), S('a =', f'{v} cm')])
    if r < .45 or sup:
        while True:
            W_, H_ = rng.randint(6, 14) if not sup else rng.randint(5, 9), rng.randint(5, 12) if not sup else rng.randint(4, 8)
            w1, h1 = rng.randint(2, W_ - 2), rng.randint(2, H_ - 2)
            if W_ != H_ and w1 * 2 != W_ and min(w1, W_ - w1, h1, H_ - h1) * 4 >= max(W_, H_): break
        pts = [(0, 0), (W_, 0), (W_, h1), (w1, h1), (w1, H_), (0, H_)]
        # sides: 0 bottom W, 1 right h1, 2 inner across W-w1, 3 inner up H-h1, 4 top w1, 5 left H
        which = rng.choice(['top', 'inner across', 'inner up', 'right'])
        L = {'bottom': W_, 'right': h1, 'inner across': W_ - w1, 'inner up': H_ - h1, 'top': w1, 'left': H_}
        side_of = ['bottom', 'right', 'inner across', 'inner up', 'top', 'left']
        give = {'top': ['bottom', 'inner across', 'left', 'right'], 'inner across': ['bottom', 'top', 'left', 'right'],
                'inner up': ['left', 'right', 'bottom', 'top'], 'right': ['left', 'inner up', 'bottom', 'top']}[which]
        labels = [('a' if s == which else f'{L[s]} cm' if s in give else '') for s in side_of]
        pic = poly_pic(pts, 300, 230, fill=rng.choice(D.FILLS), labels=labels, fs=20)
        v = L[which]
        how = {'top': ('bottom', 'inner across', '−'), 'inner across': ('bottom', 'top', '−'), 'inner up': ('left', 'right', '−'), 'right': ('left', 'inner up', '−')}[which]
        return mk('shapemiss', grade, level, 'All the corners are right angles. Find the length a.', digits(v, 'cm'), pic,
                  mistakes='Added the 2 lengths: a is a part, so subtract.',
                  say=f'Find 2 sides that go the same way as a. The long side is the short sides added together.',
                  stuck='Trace the shape. Color the long side and the 2 short sides that match it. Reteach: lengths and angles in shapes.',
                  ell='Say "long side", "part". Point to them.', tier2='Use a bar model: the long side on top, the 2 parts below.',
                  calc=dict(kind='L', W=W_, H=H_, w1=w1, h1=h1, which=which),
                  steps=[S(f'The {how[0]} side is', f'{L[how[0]]} cm'), S(f'Take away the {how[1]} side.', f'{L[how[0]]} − {L[how[1]]} = {v}'), S('a =', f'{v} cm')])
    if r < .65:
        s = rng.randint(3, 15)
        shp = rng.choice(['square', 'equilateral triangle', 'regular hexagon'])
        n = {'square': 4, 'equilateral triangle': 3, 'regular hexagon': 6}[shp]
        return mk('shapemiss', grade, level, f'The perimeter of {an(shp)} is {n * s} cm. Find the length of 1 side.', digits(s, 'cm'),
                  mistakes=f'{n * s // 2}: halved it. A {shp} has {n} equal sides: divide by {n}.',
                  say=f'A {shp} has {n} equal sides. Share the perimeter into {n} equal parts.',
                  stuck=f'Draw the {shp}. Write ? on every side. ? × {n} = {n * s}. Reteach: lengths and angles in shapes.',
                  ell='Say "perimeter: all the way round". Trace a shape with a finger.', tier2=f'Count in {n}s, or use the {n} times table.',
                  calc=dict(kind='perim', n=n, P=n * s),
                  steps=[S(f'A {shp} has {n} equal sides.', n), S(f'Divide the perimeter by {n}.', f'{n * s} ÷ {n} = {s}'), S('1 side is', f'{s} cm')])
    case = rng.choice(['diag', 'eq2', 'eq2narrow', 'eq3'])
    h = math.sqrt(3) / 2
    if case == 'diag':
        pts = [(0, 0), (1, 0), (1, 1), (0, 1)]
        pic = G3.mshape(pts, 240, 220, fill=rng.choice(D.FILLS), ticks=True, ra=True)
        ox, oy, P = _shape_map(pts, 240, 220)
        (x0, y0), (x2, y2) = P[0], P[2]
        pic = grid_add(pic, f'<line class="diag" x1="{x0:.1f}" y1="{y0:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{BLUE}" stroke-width="4"/>'
                       + D.text(x0 + 52, y0 - 14, 'a', fs=24, fill=RED))
        v, why = 45, 'The diagonal cuts the right angle of the square in half: 90 ÷ 2.'
        prompt = 'The diagonal cuts the corner of the square in half. Find angle a.'
        calc = dict(kind='diag', v=0)
    else:
        if case in ('eq2', 'eq2narrow'):
            pts = [(0, 0), (1, 0), (1.5, h), (0.5, h)]
            vtx = 0 if case == 'eq2narrow' else 1
            prompt = 'The shape is made of 2 equilateral triangles. Find angle a.'
        else:
            pts = [(0, 0), (2, 0), (1.5, h), (0.5, h)]
            vtx = rng.choice([2, 3])
            prompt = 'The shape is made of 3 equilateral triangles. Find angle a.'
        pic = G3.mshape(pts, 280, 200, fill=rng.choice(D.FILLS), ticks=False, ra=False)
        ox, oy, P = _shape_map(pts, 280, 200)
        inner = [((1, 0), (0.5, h))] if case != 'eq3' else [((1, 0), (0.5, h)), ((1, 0), (1.5, h))]
        Mp = lambda p: (ox[0] + p[0] * ox[1], oy[0] - p[1] * oy[1])
        for a_, b_ in inner:
            (x1, y1), (x2, y2) = Mp(a_), Mp(b_)
            pic = grid_add(pic, f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="3"/>')
        Pv = P[vtx]; nb = len(P)
        cxp, cyp = sum(p[0] for p in P) / nb, sum(p[1] for p in P) / nb
        dx, dy = cxp - Pv[0], cyp - Pv[1]; dd = math.hypot(dx, dy)
        dist = 40 if vtx in (1, 2, 3) and case != 'eq2narrow' else 52
        pic = grid_add(pic, D.text(Pv[0] + dx / dd * dist, Pv[1] + dy / dd * dist + 8, 'a', fs=24, fill=RED))
        v = 120 if (case == 'eq2' or case == 'eq3') else 60
        why = '2 angles of 60° make 120°.' if v == 120 else 'Every angle of an equilateral triangle is 60°.'
        calc = dict(kind='poly', v=vtx)
    return mk('shapemiss', grade, level, prompt, dg(v), pic,
              mistakes='90: guessed a right angle. Use what you know about the shape.' if v != 90 else '',
              say=why if case == 'diag' else 'Every angle in an equilateral triangle is 60°. Count the 60° angles that make a.',
              stuck='Cut out the shapes and fit the angles together. Reteach: lengths and angles in shapes.',
              ell='Say "equal angles". Point to each angle.', tier2='Write 60° in every corner of every triangle first.' if case != 'diag' else 'Fold a paper square on its diagonal.',
              calc=calc,
              steps=[S('Write what you know on the picture.', '90°' if case == 'diag' else '60°'), S(why, ''), S('a =', f'{v}°')])


def _shape_map(pts, W, H, pad=26):
    """The mapping G3.mshape uses (D.fit with its padding), so marks can be added to its picture."""
    P, k, m = D.fit(pts, W, H, pad)
    x0 = m((0, 0))
    return (x0[0], k), (x0[1], k), P


FN = {'solids4': solids4, 'angadd': angadd, 'angpoint': angpoint, 'angline': angline, 'angclass4': angclass4,
      'protdraw': protdraw, 'angest': angest, 'shapemiss': shapemiss, 'protread': protread, 'plsr': plsr,
      'coordprob4': coordprob4, 'coordread4': coordread4, 'reflect4': reflect4, 'regpoly4': regpoly4, 'trans4': trans4,
      'transcoord': transcoord, 'degrees': degrees}


# ================================================================ solve: the answer again, from the picture
def ray_dirs(s, cls='ar'):
    out = {}
    for e in _els(s, 'line', cls):
        x1, y1, x2, y2 = (float(_attr(e, k)) for k in ('x1', 'y1', 'x2', 'y2'))
        out[int(_attr(e, 'data-i'))] = math.degrees(math.atan2(-(y2 - y1), x2 - x1))
    return out


def sector(s, i, j):
    """The angle from ray i counterclockwise to ray j, measured on the picture."""
    d = ray_dirs(s)
    return (d[j] - d[i]) % 360


def _kind_of(d):
    return 'acute' if d < 89.5 else 'right' if d < 90.5 else 'obtuse' if d < 179.5 else 'reflex'


def _poly_angle(P, i):
    n = len(P)
    a, b, c = P[i - 1], P[i], P[(i + 1) % n]
    u, v = (a[0] - b[0], a[1] - b[1]), (c[0] - b[0], c[1] - b[1])
    return math.degrees(math.acos(max(-1, min(1, (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))))


def _xy_of(t):
    a, b = re.findall(r'−?-?\d+', t)
    return (int(a.replace('−', '-')), int(b.replace('−', '-')))


def _proto(pic):
    c = _els(pic, 'circle', 'pcen')[0]
    return float(_attr(c, 'cx')), float(_attr(c, 'cy'))


def solve(it):
    sk, c, a, pic = it['skill'], it['calc'], it['answer'], it.get('picture', '')
    opts = a.get('options', [])
    if sk in G3.FN: return G3.solve(it)
    if sk in base.SKILLS: return base.solve(it)
    if sk in ('angadd', 'angline', 'angpoint'):
        return str(round(sector(pic, c['i'], c['j'])))
    if sk == 'angclass4':
        d = c['deg'] if 'deg' in c else sector(pic, c['i'], c['j'])
        return opts.index(_kind_of(d))
    if sk == 'protread':
        return str(int(round(G3._ray_angle(pic) / 5) * 5))
    if sk == 'protdraw':
        cx, cy = _proto(pic)
        b = _els(pic, 'line', 'base')[0]
        bd = math.atan2(-(float(_attr(b, 'y2')) - cy), float(_attr(b, 'x2')) - cx)
        for e in _els(pic, 'circle', 'pdot'):
            dd = math.atan2(-(float(_attr(e, 'cy')) - cy), float(_attr(e, 'cx')) - cx)
            ang = abs(math.degrees(dd - bd)) % 360
            ang = min(ang, 360 - ang)
            if abs(ang - c['target']) < 1: return opts.index(_attr(e, 'data-l'))
        raise ValueError('no dot')
    if sk == 'angest':
        d = G3._ray_angle(pic)
        vals = [int(o.rstrip(DEG)) for o in opts]
        return min(range(len(vals)), key=lambda i: abs(vals[i] - d))
    if sk == 'plsr':
        def kind(sv):
            return {0: 'segment', 1: 'ray', 2: 'line'}[len(_els(sv, 'polygon', 'ah'))]
        if a['type'] == 'circle':
            return [kind(o) for o in opts].index(c['want'])
        k = kind(pic)
        P = {_attr(e, 'data-l'): (float(_attr(e, 'cx')), float(_attr(e, 'cy'))) for e in _els(pic, 'circle', 'lp')}
        (l1, p1), (l2, p2) = P.items()
        if k == 'ray':
            ah = _els(pic, 'polygon', 'ah')[0]
            tip = tuple(map(float, _attr(ah, 'points').split()[0].split(',')))
            e_, o_ = (l1, l2) if math.dist(p1, tip) > math.dist(p2, tip) else (l2, l1)
            return opts.index(f'ray {e_}{o_}')
        l1, l2 = sorted([l1, l2])
        return opts.index(f'{PNAME[k]} {l1}{l2}')
    if sk == 'coordread4':
        if a['type'] == 'circle':
            at = {p: l for l, p in G3._grid_pts(pic)}
            return opts.index(at[tuple(c['p'])])
        if pic:
            return [_xy_of(o) for o in opts].index(dict(G3._grid_pts(pic))['X'])
        A, B = c['A'], c['B']
        same = 1 if A[1] == B[1] else 0
        return [_xy_of(o)[same] == A[same] for o in opts].index(True)
    if sk == 'coordprob4':
        if a['type'] == 'digits':
            return str(abs(c['A'][0] - c['B'][0]) + abs(c['A'][1] - c['B'][1]))
        if pic:
            G = dict(G3._grid_pts(pic))
            A, B, C = G['A'], G['B'], G['C']
        elif 'pts' in c:
            A, B, C = (tuple(p) for p in c['pts'])
        else:
            A, B = c['A'], c['B']
            side = B[0] - A[0]
            return [_xy_of(o) for o in opts].index((B[0], B[1] + side))
        return [_xy_of(o) for o in opts].index((A[0] + C[0] - B[0], A[1] + C[1] - B[1]))
    if sk == 'reflect4':
        if not pic:
            p, m = c['p'], c['m']
            q = (2 * m - p[0], p[1]) if c['axis'] == 'v' else (p[0], 2 * m - p[1])
            return [_xy_of(o) for o in opts].index(q)
        ox, oy, u = grid_geom(pic)
        A = dict(G3._grid_pts(pic))['A']
        mr = _els(pic, 'line', 'mirror')[0]
        if abs(float(_attr(mr, 'x1')) - float(_attr(mr, 'x2'))) < .5:
            m = round((float(_attr(mr, 'x1')) - ox) / u); q = (2 * m - A[0], A[1])
        else:
            m = round((oy - float(_attr(mr, 'y1'))) / u); q = (A[0], 2 * m - A[1])
        return [_xy_of(o) for o in opts].index(q)
    if sk == 'regpoly4':
        if a['type'] == 'circle':
            return [G3._same(G3._sides(G3._poly(o))) and G3._same(G3._corner_angles(G3._poly(o))) for o in opts].index(True)
        if a['type'] == 'digits': return str(c['n'] * c['side'])
        return opts.index('regular' if c['case'] == 'both' else 'irregular')
    if sk == 'trans4':
        if a['type'] == 'circle':
            shp = {}
            for e in _els(pic, 'polygon', 'tshp'):
                shp[_attr(e, 'data-l')] = [tuple(map(float, p.split(','))) for p in _attr(e, 'points').split()]
            A = shp['A']
            def is_trans(P):
                sp, sa = sorted(P), sorted(A)
                d = (sp[0][0] - sa[0][0], sp[0][1] - sa[0][1])
                return all(abs(p[0] - d[0] - q[0]) < .5 and abs(p[1] - d[1] - q[1]) < .5 for p, q in zip(sp, sa))
            return [is_trans(shp[l]) for l in opts].index(True)
        dx, dy = c['m1'][0] + c['m2'][0], c['m1'][1] + c['m2'][1]
        w = ([f'{abs(dx)} ' + ('right' if dx > 0 else 'left')] if dx else []) + ([f'{abs(dy)} ' + ('up' if dy > 0 else 'down')] if dy else [])
        return opts.index(', '.join(w))
    if sk == 'transcoord':
        if c.get('back'):
            t = (c['q'][0] - c['d'][0], c['q'][1] - c['d'][1])
        else:
            t = (c['p'][0] + c['d'][0], c['p'][1] + c['d'][1])
        return [_xy_of(o) for o in opts].index(t)
    if sk == 'degrees':
        if pic:
            def dirn(cls):
                e = _els(pic, 'line', cls)[0]
                return math.degrees(math.atan2(-(float(_attr(e, 'y2')) - float(_attr(e, 'y1'))), float(_attr(e, 'x2')) - float(_attr(e, 'x1'))))
            return str(round((dirn('tstart') - dirn('tend')) % 360))
        if 'h0' in c: return str((c['h1'] - c['h0']) % 12 * 30)
        if 'start' in c:
            dirs = ['N', 'E', 'S', 'W']
            end = dirs[(dirs.index(c['start']) + (c['q'] if c['cw'] else -c['q'])) % 4]
            return opts.index(DIRW[end])
        if 'a' in c: return str(c['a'] + c['b'])
        return str(c['q'] * 360 // 4)
    if sk == 'solids4':
        table = {'cube': (6, {'square'}, False), 'rectangular prism': (6, {'rectangle'}, False), 'square pyramid': (5, {'square', 'triangle'}, False),
                 'triangular prism': (5, {'triangle', 'rectangle'}, False), 'triangular pyramid': (4, {'triangle'}, False),
                 'cylinder': (2, {'circle'}, True), 'cone': (1, {'circle'}, True), 'sphere': (0, set(), True)}
        want = (c['faces'], set(c['shapes']), c['curved'])
        return [table[o] == want for o in opts].index(True)
    if sk == 'shapemiss':
        k = c['kind']
        if k == 'rect': return str(c['w'] if c['which'] == 'w' else c['h'])
        if k == 'L':
            W_, H_, w1, h1 = c['W'], c['H'], c['w1'], c['h1']
            return str({'top': w1, 'inner across': W_ - w1, 'inner up': H_ - h1, 'right': h1}[c['which']])
        if k == 'perim': return str(c['P'] // c['n'])
        P = G3._poly(pic)
        if k == 'diag':
            e = _els(pic, 'line', 'diag')[0]
            d = (float(_attr(e, 'x2')) - float(_attr(e, 'x1')), float(_attr(e, 'y2')) - float(_attr(e, 'y1')))
            sd = (P[1][0] - P[0][0], P[1][1] - P[0][1])
            return str(round(math.degrees(math.acos((d[0] * sd[0] + d[1] * sd[1]) / (math.hypot(*d) * math.hypot(*sd))))))
        return str(round(_poly_angle(P, c['v'])))
    raise KeyError(sk)
