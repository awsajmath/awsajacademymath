"""Geometry bank, Grade 5 lessons (warmups-all, phase 2): the contract and PER-GRADE MODULES are in bank/__init__.py.

The skills follow the G5 lessons' own questions (lessons/_kit/defs/g5_*.py, WRM Y6 Shape and Position and direction
blocks; CCSS 4.MD.C.5 to 4.MD.C.7, 5.G.A.1, 5.G.A.2, 5.G.B.3, 5.G.B.4, with 6.G.A.4, 6.RP.A.3 and 7.G.B.4 where the
lesson reaches them): measuring and classifying angles (reflex too), angles on a line, around a point and vertically
opposite, angles in a triangle (one step, two steps, isosceles and equilateral), in quadrilaterals and in polygons,
drawing shapes accurately, circles (radius and diameter), the quadrilateral family tree, nets of 3D shapes, similar
shapes, coordinates in the first quadrant and in all 4 quadrants, reflections in the axes and translations.
Core and Support (Support: rounder or smaller numbers, a picture that shows the numbers, fewer words, 2 choices).

Drawings are our own SVG: geometry_grade_g4.py (fan of angles, protractor, poly_pic: a polygon drawn to scale with its
angles, side labels, equal-side ticks and a side carried on past a corner), geometry_g3.py (the first-quadrant grid)
and, here, a 4-quadrant grid (qgrid), nets (net_pic, cube_net), circles (circle_pic) and rectangles at one scale
(rects_pic). Elements the answer is read from carry a class, so solve() measures the answer again from the PICTURE
where it can: polygon.shp (a shape's corners), line.ar (a fan's rays), line.ray (protractor arms), line.qaxis data-ox
data-oy data-u and circle.pt data-l (the 4-quadrant grid), rect.nc (a square of a cube net), polygon.nf (a face of a
net), circle.cir, circle.cen and line.seg (a circle and its line), line.diag (lines from one vertex).
"""
import math
import re

from . import geometry_draw as D
from . import geometry_g3 as G3
from . import geometry_grade_g4 as G4
from .geometry_g3 import S, digits, choice, circle, shuffled, xy, _pp, _attr, _els

INK, ORANGE, BLUE, RED, GREEN = D.INK, D.ORANGE, G3.BLUE, G3.RED, G3.GREEN
DEG = '°'
NAMES = G3.NAMES

SKILLS = {
    'tri180': 'angles in a triangle add to 180°: the missing angle; which 3 angles make a triangle',
    'tri2step': 'missing angles in 2 steps: a straight line, then the triangle; which fact comes first',
    'triiso': 'isosceles and equilateral triangles: equal sides face equal angles',
    'polysum': 'the sum of the angles in a polygon ((sides − 2) × 180°); one angle of a regular polygon; a missing angle',
    'quad360': 'angles in a quadrilateral add to 360°: the missing angle; parallelograms; which set of angles',
    'anglecalc': 'calculate angles with 90°, 180° and 360° (a right angle, a straight line, around a point)',
    'circles5': 'parts of a circle: radius and diameter (diameter = 2 × radius); name the part',
    'hier': 'the quadrilateral family tree: true or false, the best name, a shape\'s name',
    'drawshape': 'drawing triangles accurately: the 3rd angle, which triangle can be drawn, the protractor step',
    'measclass': 'measure an angle with a protractor; classify by degrees; a reflex angle from the angle inside it',
    'nets': 'nets of 3D shapes: which shape a net makes; circle the net of a cube',
    'quad4': 'read and plot points in 4 quadrants; the quadrant of a point',
    'reflect5': 'reflect a point in the x-axis or the y-axis: the new coordinates',
    'similar': 'similar shapes: the scale factor, a missing side, which rectangle is similar',
    'coordprob5': 'missing coordinates with negative numbers: a rectangle\'s 4th vertex, a side length, a point on a line',
    'quad1': 'the first quadrant: read and plot coordinates; points on an axis',
    'trans5': 'translate points in 4 quadrants; describe a translation',
    'vertopp': 'vertically opposite angles are equal; with angles on a straight line',
}
MIN_H = {   # mm: the smallest height each picture can print at and still be read (labels about 3 mm)
    'tri180': 30, 'tri2step': 32, 'triiso': 30, 'polysum': 28, 'quad360': 30, 'anglecalc': 30, 'circles5': 26, 'hier': 26,
    'drawshape': 42, 'measclass': 40, 'nets': 30, 'quad4': 42, 'reflect5': 42, 'similar': 28, 'coordprob5': 42, 'quad1': 40,
    'trans5': 42, 'vertopp': 28,
}


def mk(skill, grade, level, prompt, answer, picture='', min_h=None, **kw):
    return G3.mk(skill, grade, level, prompt, answer, picture, min_h=min_h or MIN_H.get(skill, 24), **kw)


dg = G4.dg


def neg(v):
    return f'−{-v}' if v < 0 else str(v)


def xyn(p):
    return f'({neg(p[0])}, {neg(p[1])})'


# ---------------------------------------------------------------- skill from the lesson title (G5)
RULES = [('missing angles', 'tri2step'), ('special cases', 'triiso'), ('angles in a triangle', 'tri180'),
         ('angles in polygons', 'polysum'), ('angles in quadrilaterals', 'quad360'), ('calculate angles', 'anglecalc'),
         ('circles', 'circles5'), ('hierarchy', 'hier'), ('draw shapes', 'drawshape'), ('measure and classify', 'measclass'),
         ('nets', 'nets'), ('four quadrants', 'quad4'), ('reflections', 'reflect5'), ('similar', 'similar'),
         ('problems with coordinates', 'coordprob5'), ('first quadrant', 'quad1'), ('translations', 'trans5'),
         ('vertically opposite', 'vertopp')]


def an(w, cap=False):
    a = 'an' if str(w)[:1].lower() in 'aeiou' else 'a'
    return f'{a.capitalize() if cap else a} {w}'


def skill_of(title, grade):
    t = title.lower()
    for k, v in RULES:
        if k in t: return v
    raise NotImplementedError(title)


def make(skill, grade, level, rng, title=''):
    return FN[skill](grade, level, rng)


# ================================================================ drawings
def poly_from_angles(angles, lens):
    """Corners of a convex polygon with these interior angles (in order, corner 0 first), the first n − 2 sides of
    these lengths; the last 2 sides close it. None when it does not close the right way."""
    n = len(angles)
    P = [(0.0, 0.0)]
    d = 0.0
    dirs = [0.0]
    for i in range(1, n):
        d += 180 - angles[i]
        dirs.append(d)
    for i in range(n - 2):
        x, y = P[-1]
        P.append((x + lens[i] * math.cos(math.radians(dirs[i])), y + lens[i] * math.sin(math.radians(dirs[i]))))
    # P[n-2] + t * dir[n-2] + v * dir[n-1] = P[0]
    ux, uy = math.cos(math.radians(dirs[n - 2])), math.sin(math.radians(dirs[n - 2]))
    wx, wy = math.cos(math.radians(dirs[n - 1])), math.sin(math.radians(dirs[n - 1]))
    bx, by = -P[n - 2][0], -P[n - 2][1]
    det = ux * wy - uy * wx
    if abs(det) < 1e-9: return None
    t = (bx * wy - by * wx) / det
    v = (ux * by - uy * bx) / det
    if t < .25 or v < .25: return None
    P.append((P[n - 2][0] + t * ux, P[n - 2][1] + t * uy))
    L = [math.hypot(P[(i + 1) % n][0] - P[i][0], P[(i + 1) % n][1] - P[i][1]) for i in range(n)]
    if max(L) / min(L) > 3.2: return None
    return P


def tri_pts(A, B, base=1.0):
    """A triangle: corner 0 at the left of the base (angle A), corner 1 at the right (angle B), corner 2 on top."""
    return poly_from_angles([A, B, 180 - A - B], [base])


def qgrid(lo, hi, pts=(), W=280, H=280, fs=17, segs=(), every=1):
    """A coordinate grid in 4 quadrants, lo..hi on both axes. The x-axis (class qaxis) carries the origin and the square
    size (data-ox, data-oy, data-u). Numbers: x (blue) under the x-axis, y (red) left of the y-axis, every `every`.
    pts: (x, y, label); each point a dot (class pt, data-l) with its letter. segs: (p, q) lines joined."""
    n = hi - lo
    pad = 14
    u = (min(W, H) - 2 * pad) / n
    ox, oy = pad + (-lo) * u, pad + hi * u
    m = lambda x, y: (ox + x * u, oy - y * u)
    body = f'<rect x="{pad}" y="{pad}" width="{n * u:.1f}" height="{n * u:.1f}" fill="#fff"/>'
    for i in range(n + 1):
        body += (f'<line x1="{pad + i * u:.1f}" y1="{pad}" x2="{pad + i * u:.1f}" y2="{pad + n * u:.1f}" stroke="#c4ccd4" stroke-width="1.4"/>'
                 f'<line x1="{pad}" y1="{pad + i * u:.1f}" x2="{pad + n * u:.1f}" y2="{pad + i * u:.1f}" stroke="#c4ccd4" stroke-width="1.4"/>')
    body += (f'<line class="qaxis" data-ox="{ox:.2f}" data-oy="{oy:.2f}" data-u="{u:.4f}" x1="{pad}" y1="{oy:.1f}" x2="{pad + n * u:.1f}" y2="{oy:.1f}" stroke="{INK}" stroke-width="3"/>'
             f'<line x1="{ox:.1f}" y1="{pad}" x2="{ox:.1f}" y2="{pad + n * u:.1f}" stroke="{INK}" stroke-width="3"/>')
    halo = 'stroke="#fff" stroke-width="5" paint-order="stroke"'
    for v in range(lo, hi + 1):
        if v == 0 or v % every: continue
        X, _ = m(v, 0)
        body += f'<text x="{X:.1f}" y="{oy + fs * 1.05:.1f}" {D.FONT} font-size="{fs}" font-weight="700" text-anchor="middle" fill="{BLUE}" {halo}>{neg(v)}</text>'
        _, Y = m(0, v)
        body += f'<text x="{ox - 5:.1f}" y="{Y + fs * .36:.1f}" {D.FONT} font-size="{fs}" font-weight="700" text-anchor="end" fill="{RED}" {halo}>{neg(v)}</text>'
    body += f'<text x="{ox - 3:.1f}" y="{oy + fs * 1.0:.1f}" {D.FONT} font-size="{fs - 3}" font-weight="700" text-anchor="end" fill="{INK}" {halo}>0</text>'
    for p, q in segs:
        (x1, y1), (x2, y2) = m(*p), m(*q)
        body += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="3.2"/>'
    for x, y, lab in pts:
        X, Y = m(x, y)
        body += f'<circle class="pt" data-l="{lab}" cx="{X:.1f}" cy="{Y:.1f}" r="5.5" fill="{INK}"/>'
        if lab:
            dx = -u * .3 if x >= hi - .5 else u * .3
            dy = u * .7 if y >= hi - .5 else -u * .25
            body += f'<text x="{X + dx:.1f}" y="{Y + dy:.1f}" {D.FONT} font-size="{fs + 3}" font-weight="700" text-anchor="{"end" if dx < 0 else "start"}" fill="{INK}" {halo}>{lab}</text>'
    return D.svg(W, H, body)


def qgrid_pts(s):
    ax = _els(s, 'line', 'qaxis')[0]
    ox, oy, u = float(_attr(ax, 'data-ox')), float(_attr(ax, 'data-oy')), float(_attr(ax, 'data-u'))
    return {_attr(e, 'data-l'): (round((float(_attr(e, 'cx')) - ox) / u), round((oy - float(_attr(e, 'cy'))) / u)) for e in _els(s, 'circle', 'pt')}


def cube_net(cells, u=30, W=190, H=130, fill='#9ecbe8'):
    """A net of squares (class nc), cells (column, row) with rows going down, centered in a W x H box at u px a square."""
    cs = [c for c, r in cells]; rs = [r for c, r in cells]
    w, h = (max(cs) - min(cs) + 1) * u, (max(rs) - min(rs) + 1) * u
    x0, y0 = (W - w) / 2 - min(cs) * u, (H - h) / 2 - min(rs) * u
    body = ''.join(f'<rect class="nc" x="{x0 + c * u:.1f}" y="{y0 + r * u:.1f}" width="{u}" height="{u}" fill="{fill}" stroke="{INK}" stroke-width="2.6"/>'
                   for c, r in sorted(cells))
    return D.svg(W, H, body)


NETS = {   # faces in abstract units, y going down
    'cube': [[(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)] for x, y in [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)]],
    'rectangular prism': [[(x, y), (x + w, y), (x + w, y + h), (x, y + h)] for x, y, w, h in
                          [(0.9, 0, 2, 0.9), (0, 0.9, 0.9, 1.3), (0.9, 0.9, 2, 1.3), (2.9, 0.9, 0.9, 1.3), (3.8, 0.9, 2, 1.3), (0.9, 2.2, 2, 0.9)]],
    'triangular prism': ([[(0.9, y), (2.9, y), (2.9, y + 1), (0.9, y + 1)] for y in (0, 1, 2)]
                         + [[(0.9, 1), (0.9, 2), (0.9 - math.sqrt(3) / 2, 1.5)], [(2.9, 1), (2.9, 2), (2.9 + math.sqrt(3) / 2, 1.5)]]),
    'square pyramid': [[(1, 1), (2, 1), (2, 2), (1, 2)], [(1, 1), (2, 1), (1.5, 0.05)], [(2, 1), (2, 2), (2.95, 1.5)],
                       [(2, 2), (1, 2), (1.5, 2.95)], [(1, 2), (1, 1), (0.05, 1.5)]],
    'triangular pyramid': [[(0, 0), (1, 0), (0.5, math.sqrt(3) / 2)], [(1, 0), (2, 0), (1.5, math.sqrt(3) / 2)],
                           [(0.5, math.sqrt(3) / 2), (1.5, math.sqrt(3) / 2), (1, 0)], [(0.5, math.sqrt(3) / 2), (1.5, math.sqrt(3) / 2), (1, math.sqrt(3))]],
}


def net_pic(kind, W=260, H=180, fill=None):
    faces = NETS[kind]
    allp = [p for f in faces for p in f]
    allp_up = [(x, -y) for x, y in allp]
    _, k, m = D.fit(allp_up, W, H, 10)
    body = ''.join(f'<polygon class="nf" points="{_pp([m((x, -y)) for x, y in f])}" fill="{fill or D.FILLS[1]}" stroke="{INK}" stroke-width="2.8" stroke-linejoin="round"/>'
                   for f in faces)
    return D.svg(W, H, body)


def circle_pic(kind, label=None, W=200, H=200, rot=0.0, fs=22):
    """A circle (class cir) and its center (class cen). kind 'radius', 'diameter' or 'chord': a red line (class seg);
    'circ': the circumference drawn red. label: beside the line."""
    cx, cy, R = W / 2, H / 2, min(W, H) / 2 - 12
    circ = kind == 'circ'
    body = f'<circle class="cir" cx="{cx}" cy="{cy}" r="{R:.1f}" fill="#f4f8fc" stroke="{RED if circ else INK}" stroke-width="{6 if circ else 3.4}"/>'
    a = math.radians(rot)
    pt = lambda ang, r=R: (cx + r * math.cos(ang), cy - r * math.sin(ang))
    if kind == 'radius': p, q = (cx, cy), pt(a)
    elif kind == 'diameter': p, q = pt(a + math.pi), pt(a)
    elif kind == 'chord': p, q = pt(a + math.radians(200)), pt(a + math.radians(-20))
    if not circ:
        body += f'<line class="seg" x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>'
    body += f'<circle class="cen" cx="{cx}" cy="{cy}" r="5" fill="{INK}"/>'
    if label and not circ:
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        nx, ny = -(q[1] - p[1]), q[0] - p[0]; L = math.hypot(nx, ny); nx, ny = nx / L, ny / L
        if ny > 0: nx, ny = -nx, -ny
        off = fs * (1.3 if kind == 'diameter' else .9)
        body += D.text(mx + nx * off, my + ny * off + fs * .35, label, fs=fs)
    return D.svg(W, H, body)


def rects_pic(rects, cm_px, W=None, H=None, fs=20, gap=36):
    """Rectangles side by side at ONE scale (cm_px pixels a cm): rects = [(name, w, h, w_label, h_label)]. The name
    in the middle, the width label under the bottom side, the height label left of the left side."""
    padL, padB, padT = fs * 3.2, fs * 1.6, 10
    tot = sum(w * cm_px for _, w, *_ in rects) + gap * (len(rects) - 1) + padL * len(rects)
    hmax = max(h * cm_px for _, _, h, *_ in rects)
    W = W or tot + 12
    H = H or hmax + padB + padT + 6
    x = (W - tot) / 2
    body = ''
    for nm, w, h, wl, hl in rects:
        x += padL
        y0 = H - padB - 6 - h * cm_px
        body += f'<rect class="rc" data-n="{nm}" x="{x:.1f}" y="{y0:.1f}" width="{w * cm_px:.1f}" height="{h * cm_px:.1f}" fill="#cfe3f6" stroke="{INK}" stroke-width="3"/>'
        nfs = min(fs + 2, w * cm_px * .75, h * cm_px * .9)
        if nm: body += D.text(x + w * cm_px / 2, y0 + h * cm_px / 2 + nfs * .36, nm, fs=round(nfs))
        if wl: body += D.text(x + w * cm_px / 2, y0 + h * cm_px + fs * 1.15, wl, fs=fs)
        if hl: body += D.text(x - 6, y0 + h * cm_px / 2 + fs * .35, hl, fs=fs, anchor='end')
        x += w * cm_px + gap
    return D.svg(W, H, body)


# ================================================================ angles in triangles
def _tri_angles(rng, sup, lo=35):
    while True:
        if sup:
            A, B = rng.randint(4, 9) * 10, rng.randint(4, 9) * 10
        else:
            A, B = rng.randint(lo, 110), rng.randint(lo, 100)
        C = 180 - A - B
        if C >= (40 if sup else 30) and 90 not in (A, B, C) and tri_pts(A, B): return A, B, C


def tri180(grade, level, rng):
    sup = level == 'Support'
    if not sup and rng.random() < .3:
        while True:
            a, b = rng.randint(20, 100), rng.randint(20, 100)
            c = 180 - a - b
            if c >= 15: break
        good = [a, b, c]
        bad1 = [a, b, c + rng.choice([10, 20, -10])]
        bad2 = [a + rng.choice([10, 20]), b + 10, c]
        sets = [good, bad1, bad2]
        order = shuffled(rng, range(3))
        opts = [', '.join(f'{v}°' for v in sets[i]) for i in order]
        return mk('tri180', grade, level, 'Which 3 angles can be the angles of a triangle?', choice(opts, order.index(0)),
                  mistakes='Picked a set that looks right without adding. Add all 3 angles: a triangle makes exactly 180°.',
                  say='Add the 3 angles. The angles of a triangle add to exactly 180°.',
                  stuck='Tear the 3 corners off a paper triangle. Put them together: they make a straight line. Reteach: angles in a triangle.',
                  ell='Say "add to 180". Use the frame: "___ + ___ + ___ = 180."', tier2='Add 2 angles first, then the 3rd.',
                  calc=dict(sets=[sets[i] for i in order]),
                  steps=[S('Add each set.', ''), S('The angles of a triangle add to 180°.', ''), S('This set adds to 180:', f'{a} + {b} + {c} = 180')])
    right = sup and rng.random() < .5
    if right:
        A = 90; B = rng.randint(3, 6) * 10; C = 90 - B
        P = tri_pts(A, B, base=1.0)
        angs = {0: (None, False), 1: (f'{B}{DEG}', False), 2: ('x', True)}
        known = [90, B]; unk, ans = 2, C
    else:
        A, B, C = _tri_angles(rng, sup)
        P = tri_pts(A, B)
        unk = rng.randrange(3) if not sup else 2
        vals = [A, B, C]
        angs = {i: ('x' if i == unk else f'{vals[i]}{DEG}', i == unk) for i in range(3)}
        known = [v for i, v in enumerate(vals) if i != unk]; ans = vals[unk]
    pic = G4.poly_pic(P, 300, 220, fill=rng.choice(D.FILLS), ra=True, angles=angs, rot=0 if sup else rng.choice([0, 0, 15, -12]))
    return mk('tri180', grade, level, 'Find angle x.', dg(ans), pic,
              read='Find the missing angle x in the triangle.' + (' The square shows a right angle.' if right else ''),
              mistakes=f'{360 - sum(known)}: used 360°. The angles in a triangle add to 180°.',
              say='The 3 angles inside a triangle add to 180°. Add the 2 you know. Subtract from 180°.',
              stuck='Tear the corners off a paper triangle and put them on a straight line. Reteach: angles in a triangle.',
              ell='Say "triangle: 180 degrees". Use the frame: "180 − ___ = ___°."',
              tier2='The square is 90°. Write it on the picture.' if right else 'Add the 2 angles first. Then subtract from 180.',
              calc=dict(v=unk),
              steps=[S('Add the 2 angles you know.', f'{known[0]} + {known[1]} = {sum(known)}'), S('Subtract from 180.', f'180 − {sum(known)} = {ans}'), S('x =', f'{ans}°')])


def tri2step(grade, level, rng):
    sup = level == 'Support'
    while True:
        e = rng.randint(10, 15) * 10 if sup else rng.randint(100, 150)
        B = 180 - e
        A = rng.randint(4, 7) * 10 if sup else rng.randint(45, 78)
        C = 180 - A - B
        if C >= 45 and B >= 35 and tri_pts(A, B): break
    if sup or rng.random() < .25:
        P = tri_pts(A, B)
        pic = G4.poly_pic(P, 300, 220, fill=rng.choice(D.FILLS), ra=False, angles={1: ('b', True)}, ext=(1, f'{e}{DEG}'))
        if sup:
            return mk('tri2step', grade, level, 'Find angle b.', dg(B), pic,
                      read='The bottom side goes on past the triangle in a straight line. Find angle b.',
                      mistakes=f'{e}: copied the angle. b and {e}° make a straight line: they add to 180°.',
                      say='b and the angle outside are on a straight line. They add to 180°.',
                      stuck='Lay a ruler on the straight line. Put a pencil on the side and see the 2 angles. Reteach: angles on a straight line.',
                      ell='Say "straight line: 180". Use the frame: "180 − ___ = ___°."', tier2='Find the straight line first. Trace it.',
                      calc=dict(v=1),
                      steps=[S('b and the outside angle are on a straight line.', '180°'), S('Subtract.', f'180 − {e} = {B}'), S('b =', f'{B}°')])
        opts = ['angles on a straight line', 'angles in a triangle', 'angles around a point']
        return mk('tri2step', grade, level, 'Which fact do you use first to find b?', choice(opts, 0), pic,
                  mistakes='angles in a triangle: the triangle has only 1 angle we know. Start with the straight line.',
                  say='Look at what you know next to b. The angle outside is on the same straight line.',
                  stuck='Cover the triangle. What is left next to b? Reteach: missing angles.',
                  ell='Say "straight line" and trace it.', tier2='Circle the angles you know. Which fact uses them?',
                  calc=dict(ext=True),
                  steps=[S('Next to b is an angle on a straight line.', f'{e}°'), S('Use angles on a straight line.', f'b = 180 − {e} = {B}°'),
                         S('First: angles on a straight line.', '')])
    P = tri_pts(A, B)
    pic = G4.poly_pic(P, 300, 220, fill=rng.choice(D.FILLS), ra=False, angles={0: (f'{A}{DEG}', False), 1: ('b', False), 2: ('c', True)}, ext=(1, f'{e}{DEG}'))
    return mk('tri2step', grade, level, 'Find angle c.', dg(C), pic,
              read=f'Find b first. Then find c.',
              mistakes=f'{180 - A - e if 180 - A - e > 0 else e - A}: used the outside angle {e}° in the triangle. Find b first: 180 − {e}.',
              say='Step 1: b and the outside angle make a straight line. Step 2: the triangle has 2 angles you know.',
              stuck='Write b on the picture first. Then use 180° for the triangle. Reteach: angles in a triangle, missing angles.',
              ell='Say "first" and "then". Use the frames: "b = 180 − ___", "c = 180 − ___ − ___".',
              tier2='Find b and write it on the picture. Then find c.',
              calc=dict(v=2),
              steps=[S('Straight line: b =', f'180 − {e} = {B}°'), S('Triangle: add the 2 angles.', f'{A} + {B} = {A + B}'), S('c =', f'180 − {A + B} = {C}°')])


def triiso(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if (sup and r < .3) or (not sup and r < .15):
        P = tri_pts(60, 60)
        pic = G4.poly_pic(P, 280, 220, fill=rng.choice(D.FILLS), ra=False, ticks=True, angles={2: ('a', True)}, rot=0 if sup else rng.choice([0, 180, 90]))
        return mk('triiso', grade, level, 'The triangle is equilateral. Find a.', dg(60), pic,
                  mistakes='90 or 180: an equilateral triangle has 3 equal angles. 180 ÷ 3.',
                  say='All 3 sides are equal, so all 3 angles are equal. 180 ÷ 3.',
                  stuck='Fold a paper equilateral triangle: the corners match. Reteach: angles in a triangle, special cases.',
                  ell='Say "equal sides, equal angles".', tier2='Share 180 into 3 equal parts.',
                  calc=dict(v=2),
                  steps=[S('3 equal angles.', ''), S('180 ÷ 3', '60'), S('a =', '60°')])
    rot = 0 if sup else rng.choice([0, 0, 180, 25, -20])
    if sup or r < .55:                                       # the base angle given: the other base angle, or the top
        while True:
            b = rng.randint(4, 8) * 10 if sup else rng.randint(30, 80)
            if b != 60 and b != 45: break
        top = 180 - 2 * b
        ask = 'base' if sup or rng.random() < .4 else 'top'
        P = tri_pts(b, b)
        if ask == 'base':
            angs = {0: (f'{b}{DEG}', False), 1: ('a', True)}; ans, v = b, 1
            steps = [S('The 2 equal sides face 2 equal angles.', ''), S('a is the same as', f'{b}°'), S('a =', f'{b}°')]
        else:
            angs = {0: (f'{b}{DEG}', False), 2: ('a', True)}; ans, v = top, 2
            steps = [S('The other bottom angle is also', f'{b}°'), S('Add them.', f'{b} + {b} = {2 * b}'), S('a =', f'180 − {2 * b} = {top}°')]
        pic = G4.poly_pic(P, 280, 220, fill=rng.choice(D.FILLS), ra=False, ticks=True, angles=angs, rot=rot)
        return mk('triiso', grade, level, 'The triangle is isosceles. Find a.', dg(ans), pic,
                  mistakes=f'{180 - b}: subtracted only one angle. The 2 bottom angles are equal.' if ask == 'top' else f'{top}: found the top angle. a faces an equal side, so it equals {b}°.',
                  say='The dashes show the 2 equal sides. The angles opposite them are equal.',
                  stuck='Fold a paper isosceles triangle in half: the 2 equal angles match. Reteach: angles in a triangle, special cases.',
                  ell='Say "equal sides, equal angles". Point to the dashes.', tier2='Write the equal angle on the picture first.',
                  calc=dict(v=v), steps=steps)
    while True:
        top = rng.randrange(30, 141, 2)
        if top not in (60, 90): break
    b = (180 - top) // 2
    right = rng.random() < .25
    if right: top, b = 90, 45
    P = tri_pts(b, b)
    angs = {2: (None if right else f'{top}{DEG}', False), rng.choice([0, 1]): ('a', True)}
    v = [k for k, t in angs.items() if t[0] == 'a'][0]
    pic = G4.poly_pic(P, 280, 220, fill=rng.choice(D.FILLS), ra=right, ticks=True, angles=angs, rot=rot)
    return mk('triiso', grade, level, 'The triangle is isosceles. Find a.', dg(b), pic,
              read='The triangle is isosceles.' + (' It has a right angle.' if right else '') + ' Find angle a.',
              mistakes=f'{180 - top}: did not halve. The 2 bottom angles share {180 - top}° equally.',
              say='The 2 equal angles share what is left of 180°.',
              stuck='Write 180 − the top angle. Then share it into 2 equal angles. Reteach: angles in a triangle, special cases.',
              ell='Say "share equally". Use the frame: "(180 − ___) ÷ 2 = ___°."', tier2='Use a bar model: 180 on top, the top angle and 2 equal parts below.',
              calc=dict(v=v),
              steps=[S('Subtract the top angle from 180.', f'180 − {top} = {180 - top}'), S('Share it into 2 equal angles.', f'{180 - top} ÷ 2 = {b}'), S('a =', f'{b}°')])


# ================================================================ angles in quadrilaterals and polygons
PN = {3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 7: 'heptagon', 8: 'octagon', 9: 'nonagon', 10: 'decagon'}


def _irregular(rng, n):
    """A convex polygon with n corners, a little irregular (a regular one with jittered corners)."""
    while True:
        R = [1 + rng.uniform(-.12, .12) for _ in range(n)]
        a0 = rng.uniform(0, 360 / n)
        P = [(R[i] * math.cos(math.radians(a0 + 360 * i / n + rng.uniform(-8, 8))), R[i] * math.sin(math.radians(a0 + 360 * i / n + rng.uniform(-8, 8)))) for i in range(n)]
        A = [G4._poly_angle(P, i) for i in range(n)]
        if abs(sum(A) - (n - 2) * 180) < .5: return P


def polysum(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if sup or r < .35:
        n = rng.choice([4, 5, 6] if sup else [5, 6, 7, 8])
        P = _irregular(rng, n)
        segs = [(P[0], P[i]) for i in range(2, n - 1)]
        pic = G4.poly_pic(P, 260, 220, fill=rng.choice(D.FILLS), ra=False, segs=segs)
        t = n - 2
        return mk('polysum', grade, level, f'The lines split the {PN[n]} into triangles. Find the sum of its angles.', dg(t * 180), pic,
                  mistakes=f'{n * 180}: one triangle for each side. Count the triangles: {t}.',
                  say='Each triangle has 180°. Count the triangles. Multiply by 180.',
                  stuck='Color each triangle a different color and count them. Reteach: angles in polygons.',
                  ell='Say "triangles × 180".', tier2='Count the triangles, then count in 180s.',
                  calc=dict(),
                  steps=[S('Count the triangles.', t), S('Each triangle is 180°.', f'{t} × 180 = {t * 180}'), S('The sum is', f'{t * 180}°')])
    if r < .6:
        n = rng.choice([5, 6, 8, 9, 10, 12])
        nm = 'regular 12-sided shape' if n == 12 else f'regular {PN[n]}'
        tot = (n - 2) * 180
        return mk('polysum', grade, level, f'{an(nm, True)} has angles that add to {tot}{DEG}. Find one angle.', dg(tot // n),
                  mistakes=f'{tot // (n - 2)}: divided by the triangles. Divide by the number of angles: {n}.',
                  say=f'A regular polygon has {n} equal angles. Share the sum into {n} equal parts.',
                  stuck=f'Write {tot} ÷ {n}. Use a times table or a bar model. Reteach: angles in polygons.',
                  ell='Say "regular: all the angles are equal".', tier2=f'Divide {tot} by {n}.',
                  calc=dict(n=n, tot=tot),
                  steps=[S('The angles add to', f'{tot}°'), S(f'{n} equal angles.', f'{tot} ÷ {n} = {tot // n}'), S('One angle is', f'{tot // n}°')])
    if r < .8:
        n = rng.choice([5, 6, 7, 8, 10])
        return mk('polysum', grade, level, f'Find the sum of the angles in {an(PN[n])} ({n} sides).', dg((n - 2) * 180),
                  mistakes=f'{n * 180}: used {n} triangles. A {PN[n]} splits into {n} − 2 triangles from one vertex.',
                  say='Draw lines from one vertex. The number of triangles is the number of sides − 2.',
                  stuck=f'Draw a {PN[n]}. Draw lines from one corner and count the triangles. Reteach: angles in polygons.',
                  ell='Say "sides − 2, then × 180".', tier2='Make a table: sides, triangles, sum.',
                  calc=dict(n=n),
                  steps=[S('Triangles = sides − 2.', f'{n} − 2 = {n - 2}'), S('Multiply by 180.', f'{n - 2} × 180 = {(n - 2) * 180}'), S('The sum is', f'{(n - 2) * 180}°')])
    while True:
        a = [rng.randint(85, 140) for _ in range(4)]
        p = 540 - sum(a)
        if 70 <= p <= 160: break
    txt = ', '.join(f'{v}°' for v in a)
    return mk('polysum', grade, level, f'A pentagon has angles {txt} and p. Find p.', dg(p),
              mistakes=f'{360 - sum(a) if sum(a) < 360 else 180}: used the wrong sum. The angles of a pentagon add to 540°.',
              say='A pentagon splits into 3 triangles: its angles add to 3 × 180 = 540°.',
              stuck='Add the 4 angles with a column addition. Then subtract from 540. Reteach: angles in polygons.',
              ell='Say "pentagon: 540 degrees".', tier2='Add 2 angles at a time.',
              calc=dict(known=a, n=5),
              steps=[S('A pentagon: 3 triangles.', '3 × 180 = 540'), S('Add the 4 angles.', ' + '.join(map(str, a)) + f' = {sum(a)}'), S('p =', f'540 − {sum(a)} = {p}°')])


def quad360(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if not sup and r < .2:
        while True:
            a = [rng.randint(50, 150) for _ in range(3)]
            d = 360 - sum(a)
            if 40 <= d <= 160: break
        good = a + [d]
        bad = [a + [d + rng.choice([10, 20, -10])], a[:2] + [a[2] - 20, d - 20]]
        sets = [good] + bad
        order = shuffled(rng, range(3))
        opts = [', '.join(f'{v}°' for v in sets[i]) for i in order]
        return mk('quad360', grade, level, 'Which set can be the angles of a quadrilateral?', choice(opts, order.index(0)),
                  mistakes='Picked a set without adding. The 4 angles of a quadrilateral add to exactly 360°.',
                  say='Add the 4 angles. A quadrilateral makes exactly 360°.',
                  stuck='Split a paper quadrilateral into 2 triangles: 2 × 180 = 360. Reteach: angles in quadrilaterals.',
                  ell='Say "quadrilateral: 360 degrees".', tier2='Add 2 angles, then the other 2, then both.',
                  calc=dict(sets=[sets[i] for i in order]),
                  steps=[S('Add each set.', ''), S('The angles of a quadrilateral add to 360°.', ''), S('This set adds to 360.', '')])
    if sup and r < .5:                                     # 2 right angles
        while True:
            c = rng.randint(6, 14) * 10
            P = poly_from_angles([90, 90, c, 180 - c], [rng.uniform(1.1, 1.8), rng.uniform(.9, 1.5)])
            if P: break
        angs = {0: (None, False), 1: (None, False), 2: (f'{c}{DEG}', False), 3: ('x', True)}
        ans, known, v = 180 - c, [90, 90, c], 3
    elif not sup and r < .45:                              # a parallelogram
        a = rng.randint(45, 80)
        P = poly_from_angles([a, 180 - a, a, 180 - a], [1.6, 1.0])
        opp = rng.random() < .5
        angs = {0: (f'{a}{DEG}', False), (2 if opp else 1): ('x', True)}
        ans = a if opp else 180 - a
        v = 2 if opp else 1
        pic = G4.poly_pic(P, 300, 210, fill=rng.choice(D.FILLS), ra=False, angles=angs)
        return mk('quad360', grade, level, 'This is a parallelogram. Find angle x.', dg(ans), pic,
                  mistakes=f'{180 - a if opp else a}: opposite angles of a parallelogram are equal; angles next to each other add to 180°.',
                  say='In a parallelogram, opposite angles are equal. Angles next to each other add to 180°.',
                  stuck='Cut out a paper parallelogram. Lay the opposite corners on each other. Reteach: angles in quadrilaterals.',
                  ell='Say "opposite: the same", "next to: add to 180".', tier2='Is x opposite the angle we know, or next to it?',
                  calc=dict(v=v),
                  steps=[S('x is opposite the known angle.' if opp else 'x is next to the known angle.', ''),
                         S('Opposite angles are equal.' if opp else 'Next to each other: they add to 180°.', f'x = {a}' if opp else f'180 − {a} = {180 - a}'), S('x =', f'{ans}°')])
    else:
        while True:
            a = [rng.randint(6, 13) * 10 if sup else rng.randint(60, 130) for _ in range(3)]
            d = 360 - sum(a)
            if 60 <= d <= 135 and 90 not in a + [d]:
                P = poly_from_angles(a + [d], [1.6, rng.uniform(.9, 1.3)])
                if P: break
        v = 3 if sup else rng.randrange(4)
        vals = a + [d]
        angs = {i: ('x' if i == v else f'{vals[i]}{DEG}', i == v) for i in range(4)}
        ans = vals[v]; known = [x for i, x in enumerate(vals) if i != v]
    pic = G4.poly_pic(P, 300, 220, fill=rng.choice(D.FILLS), ra=True, angles=angs)
    return mk('quad360', grade, level, 'Find angle x.', dg(ans), pic,
              read='The angles of a quadrilateral add to 360°. Find angle x.' if sup else 'Find angle x in the quadrilateral.',
              mistakes=f'{180 - sum(known) if sum(known) < 180 else 360 - sum(known) + 180}: used 180°. A quadrilateral is 2 triangles: 360°.',
              say='The 4 angles of a quadrilateral add to 360°. Add the 3 you know. Subtract from 360°.',
              stuck='Draw a line corner to corner: 2 triangles, 2 × 180 = 360. Reteach: angles in quadrilaterals.',
              ell='Say "quadrilateral: 360 degrees". Use the frame: "360 − ___ = ___°."', tier2='The squares are 90° each. Write 90 on them.' if sup else 'Add the 3 angles first.',
              calc=dict(v=v),
              steps=[S('Add the 3 angles you know.', ' + '.join(map(str, known)) + f' = {sum(known)}'), S('Subtract from 360.', f'360 − {sum(known)} = {ans}'), S('x =', f'{ans}°')])


# ================================================================ calculate angles; vertically opposite
def anglecalc(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if sup and r < .4:
        kind = rng.choice(['right', 'line', 'point'])
        tot = {'right': 90, 'line': 180, 'point': 360}[kind]
        n = 2 if kind != 'point' else 3
        while True:                                       # around a point: no 2 parts that look like 90° or 180°
            xs = G4._parts(rng, tot, n, 30 if kind == 'right' else 50, 10, 30 if kind == 'right' else 50)
            if kind != 'point' or (max(xs) < 170 and xs[0] + xs[1] not in range(80, 101) and xs[0] + xs[1] not in range(170, 191)): break
        rays = [0]
        for x in xs[:(n if kind != 'point' else n - 1)]: rays.append(rays[-1] + x)
        secs = [(i, (i + 1) % len(rays) if kind == 'point' else i + 1, f'{xs[i]}{DEG}' if i < n - 1 else 'a', i == n - 1) for i in range(n)]
        pic = G4.fan(rays, secs, 280, 220)
        opts = ['90°', '180°', '360°']
        return mk('anglecalc', grade, level, 'Which fact do you use to find a?', choice(opts, opts.index(f'{tot}{DEG}')), pic,
                  read={'right': 'The 2 angles make a right angle.', 'line': 'The angles are on a straight line.', 'point': 'The angles go around a point.'}[kind] + ' Which fact do you use?',
                  mistakes='Mixed up the facts: a right angle is 90°, a straight line 180°, a full turn 360°.',
                  say='Look at the whole: a right angle (90°), a straight line (180°) or all the way round (360°).',
                  stuck='Show 90°, 180° and 360° with a paper fan. Reteach: calculate angles.', ell='Show each with your arms: 90, 180, 360.',
                  tier2='Trace the outside rays. Do they make a square corner, a line or a full turn?',
                  calc=dict(kind='fact', rays=len(rays)),
                  steps=[S('Look at the whole angle.', {'right': 'a right angle', 'line': 'a straight line', 'point': 'a full turn'}[kind]), S('Use', f'{tot}°'),
                         S('a =', f'{tot} − {sum(xs[:-1])} = {xs[-1]}°')])
    f = rng.random()
    if f < .3:
        while True:
            p = rng.randint(2, 7) * 10 if sup else rng.randint(20, 70)
            if p != 45: break
        rays = [0, p, 90]
        pic = G4.fan(rays, [(0, 1, f'{p}{DEG}', False), (1, 2, 'a', True)], 260, 220)
        return mk('anglecalc', grade, level, 'The whole angle is a right angle. Find a.', dg(90 - p), pic,
                  mistakes=f'{180 - p}: used 180°. A right angle is 90°.', say='A right angle is 90°. Subtract the part you know.',
                  stuck='Fold a paper corner (90°). Draw the line in it. Reteach: calculate angles.', ell='Say "right angle: 90".',
                  tier2='Write 90 − ___ = a.', calc=dict(i=1, j=2),
                  steps=[S('A right angle is', '90°'), S('Subtract.', f'90 − {p} = {90 - p}'), S('a =', f'{90 - p}°')])
    if f < .6:
        it = G4.angline(grade, level, rng)
    elif f < .85:
        it = G4.angpoint(grade, level, rng)
    else:
        it = vertopp(grade, level, rng)
    return it


def vertopp(grade, level, rng):
    sup = level == 'Support'
    rot = rng.randint(-20, 20)
    while True:
        t = rng.randint(4, 8) * 10 if sup else rng.randint(35, 80)
        if t != 90: break
    rays = [rot, rot + t, rot + 180, rot + 180 + t]
    give = rng.randrange(4)
    r = rng.random()
    if not sup and r < .25:
        i, j = rng.sample(range(4), 2)
        opp = (i - j) % 4 == 2
        if rng.random() < .5 and not opp: j = (i + 2) % 4; opp = True
        secs = [(k, (k + 1) % 4, 'a' if k == i else 'b' if k == j else None, k in (i, j)) for k in range(4)]
        secs = [s_ for s_ in secs if s_[2]]
        pic = G4.fan(rays, secs, 260, 220)
        opts = ['Yes', 'No']
        return mk('vertopp', grade, level, 'Are angles a and b vertically opposite?', choice(opts, 0 if opp else 1), pic,
                  mistakes='Yes: a and b are next to each other on a straight line. Vertically opposite angles face each other across the point.' if not opp else
                  'No: a and b face each other across the crossing point, so they are vertically opposite.',
                  say='Vertically opposite angles face each other across the point where 2 straight lines cross.',
                  stuck='Cross 2 pencils. Point to the angles that face each other. Reteach: vertically opposite angles.',
                  ell='Say "opposite: across from each other".', tier2='Put a finger on a. Go straight across the point. Do you land on b?',
                  calc=dict(i=i, j=j),
                  steps=[S('Find the crossing point.', ''), S('Go straight across the point from a.', ''), S('Yes, they face each other.' if opp else 'No, they are next to each other.', 'Yes' if opp else 'No')])
    size = [t, 180 - t, t, 180 - t]
    opp = sup or rng.random() < .5
    ask = (give + 2) % 4 if opp else (give + rng.choice([1, 3])) % 4
    secs = [(give, (give + 1) % 4, f'{size[give]}{DEG}', False), (ask, (ask + 1) % 4, 'a', True)]
    pic = G4.fan(rays, secs, 260, 220)
    ans = size[ask]
    return mk('vertopp', grade, level, 'Find angle a.', dg(ans), pic,
              read='2 straight lines cross. Find angle a.',
              mistakes=(f'{180 - size[give]}: a is opposite the {size[give]}° angle, so it is equal.' if opp else
                        f'{size[give]}: a is next to the {size[give]}° angle on a straight line. They add to 180°.'),
              say='Vertically opposite angles are equal. Angles next to each other on a straight line add to 180°.',
              stuck='Cross 2 pencils and look at the angles that face each other. Reteach: vertically opposite angles.',
              ell='Say "opposite: equal". Point across the crossing.', tier2='Is a across from the angle, or next to it?',
              calc=dict(i=ask, j=(ask + 1) % 4),
              steps=[S('a is opposite the angle we know.' if opp else 'a is on a straight line with the angle we know.', ''),
                     S('Opposite angles are equal.' if opp else 'Angles on a straight line add to 180°.', f'{size[give]}' if opp else f'180 − {size[give]} = {ans}'), S('a =', f'{ans}°')])


# ================================================================ measuring, classifying, drawing
def measclass(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if sup:
        return G4.protread(grade, level, rng) if r < .55 else G4.angclass4(grade, level, rng)
    if r < .4:
        return G4.protread(grade, level, rng)
    if r < .7:
        s_ = rng.randint(25, 170)
        rot = rng.randint(0, 80)
        pic = G4.fan([rot, rot + s_], [(0, 1, f'{s_}{DEG}', False), (1, 0, 'a', True)], 260, 220)
        return mk('measclass', grade, level, f'The small angle is {s_}{DEG}. Find the reflex angle a.', dg(360 - s_), pic,
                  mistakes=f'{180 - s_}: used 180°. The 2 angles go all the way round: 360°.',
                  say='The small angle and the reflex angle make a full turn: 360°.',
                  stuck='Turn a pencil all the way round the point: 360°. Reteach: measure and classify angles.',
                  ell='Say "reflex: more than 180". Use the frame: "360 − ___ = ___°."', tier2='Write 360 − the small angle.',
                  calc=dict(i=1, j=0),
                  steps=[S('A full turn is', '360°'), S('Subtract the small angle.', f'360 − {s_} = {360 - s_}'), S('a =', f'{360 - s_}°')])
    it = G4.angclass4(grade, level, rng)
    return it


def drawshape(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if sup and r < .5:
        return G4.protdraw(grade, level, rng)
    if not sup and r < .3:
        return G4.protdraw(grade, level, rng)
    if not sup and r < .6:
        while True:
            a, b = rng.randint(30, 100), rng.randint(30, 100)
            if a + b <= 150: break
        good = (a, b)
        bad = [(rng.randint(90, 120), rng.randint(70, 100)), (rng.randint(100, 130), rng.randint(60, 90))]
        bad = [x for x in bad if sum(x) >= 180]
        while len(bad) < 2:
            bad.append((rng.randint(95, 120), rng.randint(85, 110)))
        sets = [good] + bad[:2]
        order = shuffled(rng, range(3))
        opts = [f'base angles {sets[i][0]}° and {sets[i][1]}°' for i in order]
        if len(set(opts)) < 3: return drawshape(grade, level, rng)
        return mk('drawshape', grade, level, 'Which triangle can you draw? Circle it.', choice(opts, order.index(0)),
                  mistakes='Picked angles that add to 180° or more. The 2 sides would never meet.',
                  say='The 2 base angles must add to less than 180°, so there is room for the 3rd angle.',
                  stuck='Draw a base and try each pair with a protractor. Do the sides meet? Reteach: draw shapes accurately.',
                  ell='Say "less than 180". Add each pair with the student.', tier2='Add each pair of angles first.',
                  calc=dict(sets=[list(sets[i]) for i in order]),
                  steps=[S('Add the 2 base angles in each.', ''), S('They must add to less than 180°.', f'{a} + {b} = {a + b}'), S('Circle', f'{a}° and {b}°')])
    while True:
        a = rng.randint(3, 8) * 10 if sup else rng.randint(30, 95)
        b = 90 if sup and rng.random() < .5 else (rng.randint(3, 8) * 10 if sup else rng.randint(30, 95))
        if 30 <= 180 - a - b and a != b and (not sup or tri_pts(a, b)): break
    c = 180 - a - b
    pic = G4.poly_pic(tri_pts(a, b), 300, 220, fill=rng.choice(D.FILLS), ra=True,
                      angles={0: (f'{a}{DEG}', False), 1: (f'{b}{DEG}', False), 2: ('?', True)}) if sup else ''
    return mk('drawshape', grade, level, f'You draw a triangle. The angles at the base are {a}{DEG} and {b}{DEG}. What is the 3rd angle?', dg(c), pic,
              read=f'You draw a triangle with a protractor. The 2 angles at the base are {a}° and {b}°. You measure the 3rd angle. What should it be?',
              mistakes=f'{360 - a - b}: used 360°. The angles in a triangle add to 180°.',
              say='The 3 angles of a triangle add to 180°. Use it to check your drawing.',
              stuck='Draw the triangle with a protractor and measure the 3rd angle. Reteach: draw shapes accurately.',
              ell='Say "check: 180".', tier2='Add the 2 base angles. Subtract from 180.',
              calc=dict(a=a, b=b),
              steps=[S('Add the 2 base angles.', f'{a} + {b} = {a + b}'), S('Subtract from 180.', f'180 − {a + b} = {c}'), S('The 3rd angle is', f'{c}°')])


# ================================================================ circles
def circles5(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if sup or r < .45:
        to_d = sup or rng.random() < .55
        if to_d:
            rad = rng.randint(2, 9) if sup else rng.randint(3, 25)
            pic = circle_pic('radius', f'{rad} cm', 220, 220, rot=rng.choice([0, 30, 140, -30]))
            return mk('circles5', grade, level, f'The radius is {rad} cm. Find the diameter.', digits(2 * rad, 'cm'), pic,
                      mistakes=f'{rad // 2 if rad % 2 == 0 else rad}: halved it. The diameter is 2 radii.',
                      say='The diameter goes right across the circle through the center. It is 2 radii: 2 × the radius.',
                      stuck='Draw the radius, then carry it on through the center to the other side. Reteach: circles.',
                      ell='Point: "radius" (center to edge), "diameter" (edge to edge through the center).', tier2='Draw a 2nd radius on the other side.',
                      calc=dict(r=rad),
                      steps=[S('The diameter is 2 radii.', ''), S('2 × radius', f'2 × {rad} = {2 * rad}'), S('The diameter is', f'{2 * rad} cm')])
        dia = rng.randint(2, 15) * 2 if rng.random() < .8 else rng.choice([30, 40, 50, 100])
        pic = circle_pic('diameter', f'{dia} cm', 220, 220, rot=rng.choice([0, 20, 150, -25]))
        return mk('circles5', grade, level, f'The diameter is {dia} cm. Find the radius.', digits(dia // 2, 'cm'), pic,
                  mistakes=f'{dia * 2}: doubled it. The radius is half the diameter.',
                  say='The radius goes from the center to the edge: half the diameter.',
                  stuck='Fold a paper circle in half: the fold is a diameter. Fold again: a radius. Reteach: circles.',
                  ell='Say "half". Point to the center.', tier2='Halve the diameter.',
                  calc=dict(d=dia),
                  steps=[S('The radius is half the diameter.', ''), S('diameter ÷ 2', f'{dia} ÷ 2 = {dia // 2}'), S('The radius is', f'{dia // 2} cm')])
    if r < .75:
        want = rng.choice(['radius', 'diameter', 'circumference'])
        kind = 'circ' if want == 'circumference' else want
        pic = circle_pic(kind, None, 200, 200, rot=rng.choice([0, 35, 120, -40]))
        opts = ['radius', 'diameter', 'circumference']
        return mk('circles5', grade, level, 'What is the red part of the circle?', choice(opts, opts.index(want)), pic,
                  mistakes={'radius': 'diameter: a diameter goes all the way across. This line stops at the center.',
                            'diameter': 'radius: this line goes all the way across, through the center.',
                            'circumference': 'diameter: the red part goes all the way round, not across.'}[want],
                  say='Radius: center to the edge. Diameter: edge to edge through the center. Circumference: the distance all the way round.',
                  stuck='Use a paper plate: run a finger round the edge, across, and from the center out. Reteach: circles.',
                  ell='Point and say each word with the student.', tier2='Does the red part touch the center? Does it go round?',
                  calc=dict(),
                  steps=[S('Look where the red part goes.', ''), S({'radius': 'From the center to the edge.', 'diameter': 'Across, through the center.', 'circumference': 'All the way round.'}[want], ''),
                         S('It is the', want)])
    want = rng.choice(['radius', 'diameter'])
    ks = shuffled(rng, ['radius', 'diameter', 'chord'])
    rot = rng.choice([0, 30, -20])
    opts = [circle_pic(k, None, 170, 170, rot=rot) for k in ks]
    return mk('circles5', grade, level, f'Which circle shows a {want}? Circle it.', circle(opts, ks.index(want)),
              mistakes='The line that goes across but misses the center: it is not a diameter.' if want == 'diameter' else 'The diameter: it goes past the center to the other side.',
              say='A radius goes from the center to the edge. A diameter goes through the center, edge to edge.',
              stuck='Put a finger on the center dot. Which line touches it? Reteach: circles.', ell='Say "center" and point to the dot.',
              tier2='Find the center dot first.', calc=dict(want=want),
              steps=[S('Find the center.', ''), S(f'A {want} ' + ('goes from the center to the edge.' if want == 'radius' else 'goes through the center.'), ''), S('Circle it.', '')])


# ================================================================ the quadrilateral family tree
QPROPS = {   # solve's own table: the properties each name promises
    'quadrilateral': {'4 sides'},
    'parallelogram': {'4 sides', '2 pairs of parallel sides', 'opposite sides equal'},
    'rectangle': {'4 sides', '2 pairs of parallel sides', 'opposite sides equal', '4 right angles'},
    'rhombus': {'4 sides', '2 pairs of parallel sides', 'opposite sides equal', '4 equal sides'},
    'square': {'4 sides', '2 pairs of parallel sides', 'opposite sides equal', '4 right angles', '4 equal sides'},
}
PARENT = {'square': ['rectangle', 'rhombus'], 'rectangle': ['parallelogram'], 'rhombus': ['parallelogram'], 'parallelogram': ['quadrilateral'], 'quadrilateral': []}
PL = {'square': 'squares', 'rectangle': 'rectangles', 'rhombus': 'rhombuses', 'parallelogram': 'parallelograms', 'quadrilateral': 'quadrilaterals'}
RIDDLE5 = {'square': '4 equal sides and 4 right angles', 'rectangle': '4 right angles. My sides are not all equal',
           'rhombus': '4 equal sides. I have no right angles', 'parallelogram': '2 pairs of parallel sides. No right angles and not all sides equal'}


def _ancestors(k):
    out = set()
    for p in PARENT[k]:
        out |= {p} | _ancestors(p)
    return out


def _named_pair(names, fill, W=210, H=150):
    """two quadrilaterals with their marks, each in the same box with its name under it."""
    b = ''
    for i, k in enumerate(names):
        s = G3.mshape(G3.QUAD[k], W, H, fill=fill, par=k in ('parallelogram', 'rhombus'))
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        vb = re.search(r'viewBox="([^"]+)"', s).group(1)
        x = i * (W + 30)
        b += f'<svg x="{x}" y="0" width="{W}" height="{H}" viewBox="{vb}">{inner}</svg>' + D.text(x + W / 2, H + 24, k, 22)
    return D.svg(2 * W + 30, H + 34, b)


def hier(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if sup or r < .45:
        pairs = [('square', 'rectangle'), ('square', 'rhombus'), ('rectangle', 'square'), ('rhombus', 'square'), ('rectangle', 'parallelogram'),
                 ('rhombus', 'parallelogram'), ('parallelogram', 'rectangle'), ('square', 'parallelogram'), ('parallelogram', 'quadrilateral'),
                 ('rhombus', 'rectangle'), ('rectangle', 'rhombus'), ('square', 'quadrilateral')]
        if sup: pairs = pairs[:4]
        x, y = rng.choice(pairs)
        true = y in _ancestors(x)
        opts = ['True', 'False']
        return mk('hier', grade, level, f'True or false? All {PL[x]} are {PL[y]}.', choice(opts, 0 if true else 1),
                  _named_pair([x, y], rng.choice(D.FILLS)) if sup else '',
                  mistakes=('False: a ' + x + ' has everything a ' + y + ' must have.') if true else ('True: some ' + PL[x] + ' are ' + PL[y] + ', but not all.'),
                  say=f'Check: does every {x} have all the properties of a {y}?',
                  stuck='Use the family tree: a shape has all the properties of the shapes above it. Reteach: classify two-dimensional figures.',
                  ell='Say "all" and "some". Point to the shapes on the family tree.', tier2=f'List what a {y} must have. Does a {x} always have it?',
                  calc=dict(x=x, y=y),
                  steps=[S(f'A {y} must have:', ', '.join(sorted(QPROPS[y] - {'4 sides'})) or '4 sides'), S(f'Does every {x} have it?', 'yes' if true else 'no'), S('', 'True' if true else 'False')])
    if r < .75:
        k = rng.choice(list(RIDDLE5))
        names = shuffled(rng, [k] + [n for n in ('square', 'rectangle', 'rhombus', 'parallelogram') if n != k][:2] if k != 'square' else ['square', 'rectangle', 'rhombus'])
        if k not in names: names[0] = k
        names = list(dict.fromkeys(names))
        return mk('hier', grade, level, f'I have {RIDDLE5[k]}. Circle my best name.', choice(names, names.index(k)),
                  mistakes='A true name, but not the best one. The best name tells the most about the shape.',
                  say='The best name is the one lowest in the family tree that still fits.',
                  stuck='Draw the shape. Check the sides and the angles. Reteach: classify two-dimensional figures.',
                  ell='Say "best name". Point to the family tree.', tier2='Tick the properties: equal sides? right angles?',
                  calc=dict(props=RIDDLE5[k]),
                  steps=[S('Read the clues.', RIDDLE5[k]), S('Find the shape lowest in the tree that fits.', ''), S('My best name:', k)])
    k = rng.choice(['square', 'rectangle', 'rhombus', 'parallelogram'])
    names = ['parallelogram', 'rectangle', 'rhombus', 'square']
    names = shuffled(rng, [k] + rng.sample([n for n in names if n != k], 2))
    pic = G3.mshape(G3.QUAD[k], 260, 200, fill=rng.choice(D.FILLS), rot=rng.choice([0, 0, 15]), par=k in ('parallelogram', 'rhombus'))
    return mk('hier', grade, level, 'Circle the best name for the shape.', choice(names, names.index(k)), pic,
              mistakes='A true name, but not the best one: look at all the marks.',
              say='Check the marks: equal sides (ticks), right angles (squares), parallel sides (arrows). The best name tells the most.',
              stuck='Check each mark on the shape. Use the family tree. Reteach: classify two-dimensional figures.',
              ell=f'Use the frame: "It is a {k} because it has ___."', tier2='Count the ticks and the square corners.',
              calc=dict(),
              steps=[S('Look at the marks.', ''), S('Find the name lowest in the tree that fits.', ''), S('It is a', k)])


# ================================================================ nets
CUBE_OK = ([[(0, 1), (1, 1), (2, 1), (3, 1), (a, 0), (b, 2)] for a in range(4) for b in range(4)]
           + [[(0, 0), (1, 0), (1, 1), (2, 1), (3, 1), (3, 2)], [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)],
              [(0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1)]])
CUBE_BAD = [[(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)], [(0, 1), (1, 1), (2, 1), (3, 1), (1, 0), (2, 0)],
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (2, 0)], [(0, 2), (1, 2), (2, 2), (3, 2), (0, 1), (0, 0)],
            [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (2, 2)],
            [(0, 0), (1, 0), (1, 1), (2, 1), (2, 0), (3, 1)]]
SOLIDN = ['cube', 'rectangular prism', 'triangular prism', 'square pyramid', 'triangular pyramid']
NCONF = {'cube': ['rectangular prism', 'square pyramid'], 'rectangular prism': ['cube', 'triangular prism'],
         'triangular prism': ['rectangular prism', 'triangular pyramid'], 'square pyramid': ['triangular pyramid', 'cube'],
         'triangular pyramid': ['square pyramid', 'triangular prism']}


def nets(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if sup or r < .45:
        k = rng.choice(['cube', 'square pyramid', 'triangular prism'] if sup else SOLIDN)
        names = shuffled(rng, [k] + (NCONF[k][:1] if sup else NCONF[k]))
        pic = net_pic(k, 280, 190, fill=rng.choice(D.FILLS))
        nf = len(NETS[k])
        return mk('nets', grade, level, 'Which 3D shape does this net make?', choice(names, names.index(k)), pic,
                  mistakes=f'{NCONF[k][0]}: count the faces and look at their shapes again.',
                  say='Count the faces. Name the face shapes. Fold the net in your head.',
                  stuck=f'Cut out the net and fold it. Reteach: nets of 3D shapes.',
                  ell='Say "net", "fold", "face". Point to each face.', tier2='Count the faces. Count the triangles.',
                  calc=dict(),
                  steps=[S('Count the faces.', nf), S('Name the face shapes.', ''), S('It makes a', k)])
    if r < .8:
        ok = rng.choice(CUBE_OK)
        bad = rng.sample(CUBE_BAD, 2)
        cand = shuffled(rng, [ok] + bad)
        fill = rng.choice(D.FILLS)
        opts = [cube_net(c, 28, 170, 120, fill) for c in cand]
        return mk('nets', grade, level, 'Circle the net that folds to make a cube.', circle(opts, cand.index(ok)),
                  mistakes='A net with 6 squares where 2 faces land on top of each other when you fold.',
                  say='Fold it in your head: pick a bottom face, fold up the sides. No 2 faces may land in the same place.',
                  stuck='Draw the nets on squared paper, cut them out and fold them. Reteach: nets of 3D shapes.',
                  ell='Say "fold" and "overlap". Fold paper with the student.', tier2='Mark the bottom face. Fold each square up.',
                  calc=dict(),
                  steps=[S('Each net has 6 squares.', 6), S('Fold each one in your head.', ''), S('Only one makes a cube with no overlap.', '')])
    k = rng.choice(['cube', 'rectangular prism', 'triangular prism', 'square pyramid', 'triangular pyramid'])
    words = {'cube': '6 squares', 'rectangular prism': '4 rectangles and 2 squares', 'triangular prism': '3 rectangles and 2 triangles',
             'square pyramid': '1 square and 4 triangles', 'triangular pyramid': '4 triangles'}[k]
    names = shuffled(rng, [k] + NCONF[k])
    return mk('nets', grade, level, f'A net has {words}. Which 3D shape does it make?', choice(names, names.index(k)),
              mistakes=f'{NCONF[k][0]}: check the number of faces and their shapes.',
              say='Count the faces. The triangles and the squares tell you the shape.',
              stuck='Sketch the net and fold it in your head. Reteach: nets of 3D shapes.', ell='Say each face shape and count.',
              tier2='How many faces? How many triangles?', calc=dict(words=words),
              steps=[S('Count the faces.', ''), S('Look at the face shapes.', words), S('It makes a', k)])


# ================================================================ similar shapes
def similar(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if sup or r < .35:
        w, h = rng.randint(2, 5), rng.randint(1, 4)
        if w == h: w += 1
        k = 2 if sup else rng.randint(2, 4)
        cm = 12 if k <= 3 else 9
        pic = rects_pic([('A', w, h, f'{w} cm', f'{h} cm'), ('B', w * k, h * k, f'{w * k} cm', f'{h * k} cm')], cm)
        return mk('similar', grade, level, 'A and B are similar. Find the scale factor.', digits(k), pic,
                  read='A and B are similar. Find the scale factor from A to B.',
                  mistakes=f'{w * k - w}: subtracted. A scale factor multiplies: {w} × ? = {w * k}.',
                  say=f'Every side of A is multiplied by the same number to make B. {w} × ? = {w * k}.',
                  stuck='Build A with squares. How many copies of each side make B? Reteach: similar shapes.',
                  ell='Say "times". Use the frame: "___ × ___ = ___."', tier2='Divide a side of B by the same side of A.',
                  calc=dict(a=[w, h], b=[w * k, h * k]),
                  steps=[S('Compare the long sides.', f'{w} → {w * k}'), S(f'{w} × {k} = {w * k}', ''), S('The scale factor is', k)])
    if r < .7:
        w, h = rng.randint(2, 6), rng.randint(2, 5)
        if w == h: h += 1
        k = rng.randint(2, 4)
        which = rng.choice(['w', 'h'])
        cm = 10 if k <= 3 else 7
        pic = rects_pic([('A', w, h, f'{w} cm', f'{h} cm'), ('B', w * k, h * k, 'x' if which == 'w' else f'{w * k} cm', f'{h * k} cm' if which == 'w' else 'x')], cm)
        ans = w * k if which == 'w' else h * k
        return mk('similar', grade, level, 'B is similar to A. Find x.', digits(ans, 'cm'), pic,
                  mistakes=f'{(w if which == "w" else h) + (h * k - h if which == "w" else w * k - w)}: added the difference. Similar shapes multiply every side by the same number.',
                  say='Find the scale factor from the sides you know. Multiply the other side by it.',
                  stuck='Write A\'s sides and B\'s sides in a table. Reteach: similar shapes.', ell='Say "scale factor: times".',
                  tier2='Find the scale factor first.',
                  calc=dict(a=[w, h], b=[w * k if which == 'h' else None, h * k if which == 'w' else None], which=which),
                  steps=[S('The scale factor:', f'{h} → {h * k}: × {k}' if which == 'w' else f'{w} → {w * k}: × {k}'),
                         S('Multiply the other side.', f'{w} × {k} = {w * k}' if which == 'w' else f'{h} × {k} = {h * k}'), S('x =', f'{ans} cm')])
    w, h = rng.choice([(2, 1), (3, 2), (2, 3), (3, 1), (1, 2)])
    k = rng.choice([2, 3]) if max(w, h) <= 2 else 2
    good = (w * k, h * k)
    bad = [(w * k, h * k + rng.choice([1, 2])), (w + k, h + k), (w * k + 1, h * k)]
    bad = [b for b in bad if b[0] * h != b[1] * w and b != good]
    cand = shuffled(rng, [good] + list(dict.fromkeys(bad))[:2])
    big = max(max(c) for c in cand)
    cm = 96 / big                                          # A and the 3 rectangles: one scale
    H = round(max(max(c[1] for c in cand), h) * cm + 16 * 1.6 + 18)
    pic = rects_pic([('A', w, h, f'{w} cm', f'{h} cm')], cm, H=H, fs=16)
    Wo = round(max(c[0] for c in cand) * cm + 16 * 3.2 + 12)   # every choice the same size, so the scale is the same too
    opts = [rects_pic([('', c[0], c[1], f'{c[0]} cm', f'{c[1]} cm')], cm, W=Wo, H=H, fs=16) for c in cand]
    return mk('similar', grade, level, 'Which rectangle is similar to A? Circle it.', circle(opts, cand.index(good)), pic,
              mistakes='The one with the same difference added. Similar: both sides are multiplied by the same number.',
              say='Similar shapes: every side is multiplied by the same scale factor.',
              stuck='Divide each long side by A\'s long side, and each short side by A\'s short side. Reteach: similar shapes.',
              ell='Say "the same times".', tier2='Check each rectangle: width ÷ ' + str(w) + ' and height ÷ ' + str(h) + '.',
              calc=dict(a=[w, h], cands=[list(c) for c in cand]),
              steps=[S('A is', f'{w} cm by {h} cm'), S('Find the rectangle with both sides × the same number.', f'× {k}'), S('It is', f'{good[0]} cm by {good[1]} cm')])


# ================================================================ coordinates in 4 quadrants
QN = {1: '1st quadrant', 2: '2nd quadrant', 3: '3rd quadrant', 4: '4th quadrant'}


def _quadrant(p):
    return 1 if p[0] > 0 and p[1] > 0 else 2 if p[0] < 0 < p[1] else 3 if p[0] < 0 and p[1] < 0 else 4


PV = [v for v in range(-4, 5) if abs(v) >= 2]   # points on the 4-quadrant grid (−5 to 5): not on its edge, not next to the axis numbers


def _qpoint(rng, lim=None, nonzero=True):
    """A point with x and y of different sizes: on the grid (lim None) from PV, else anywhere from −lim to lim."""
    while True:
        p = (rng.choice(PV), rng.choice(PV)) if lim is None else (rng.randint(-lim, lim), rng.randint(-lim, lim))
        if (not nonzero or (p[0] and p[1])) and abs(p[0]) != abs(p[1]): return p


def quad4(grade, level, rng):
    sup = level == 'Support'
    lim, W, fs = 5, 300, 17 if sup else 16
    r = rng.random()
    if sup or r < .45:
        p = _qpoint(rng)
        if sup and (p[0] > 0 and p[1] > 0): p = (-p[0], p[1])
        others = []
        while len(others) < 2:
            q = _qpoint(rng)
            if q != p and all(max(abs(q[0] - o[0]), abs(q[1] - o[1])) >= 2 for o in others + [p]): others.append(q)
        labs = ['A', 'B', 'C']
        pts = [(p[0], p[1], 'A')] + [(o[0], o[1], labs[i + 1]) for i, o in enumerate(others)]
        pic = qgrid(-lim, lim, pts, W, W, fs)
        cands = [p, (p[1], p[0]), (-p[0], p[1]), (p[0], -p[1])]
        opts = [p]
        for c in cands[1:]:
            if c not in opts: opts.append(c)
        opts = shuffled(rng, opts[:2 if sup else 3])
        return mk('quad4', grade, level, 'Circle the coordinates of A.', choice([xyn(o) for o in opts], opts.index(p)), pic,
                  mistakes='Lost a minus sign, or read up first. Across first (x), then up or down (y). Left of 0 and below 0 are negative.',
                  say='Start at 0. Go across to A: that is x. Then up or down: that is y. Keep the minus sign.',
                  stuck='Put a finger on 0. Walk across, then up or down, saying the numbers. Reteach: read and plot points in four quadrants.',
                  ell='Say "left: minus", "down: minus".', tier2='Write the x first. Is A left of the y-axis? Then x is negative.',
                  calc=dict(),
                  steps=[S('Across to A: x =', neg(p[0])), S('Up or down to A: y =', neg(p[1])), S('A is at', xyn(p))])
    if r < .75:
        p = _qpoint(rng)
        sw = (-p[0], p[1]) if rng.random() < .5 else (p[1], p[0])
        third = (p[0], -p[1])
        pts = shuffled(rng, [p, sw, third])
        labs = ['P', 'Q', 'R']
        pic = qgrid(-lim, lim, [(q[0], q[1], labs[i]) for i, q in enumerate(pts)], W, W, fs)
        want = labs[pts.index(p)]
        return mk('quad4', grade, level, f'Which point is at {xyn(p)}? Circle it.', circle(labs, labs.index(want)), pic,
                  mistakes=f'{labs[pts.index(sw)]}: a sign or the order is wrong. Across first, then up or down.',
                  say=f'Start at 0. Go {"left" if p[0] < 0 else "right"} {abs(p[0])}, then {"down" if p[1] < 0 else "up"} {abs(p[1])}.',
                  stuck='Walk a finger from 0 along the x-axis, then up or down. Reteach: read and plot points in four quadrants.',
                  ell='Say "left", "right", "up", "down".', tier2='Draw an arrow across, then an arrow up or down.',
                  calc=dict(p=list(p)),
                  steps=[S('Across:', f'{"left" if p[0] < 0 else "right"} {abs(p[0])}'), S('Then:', f'{"down" if p[1] < 0 else "up"} {abs(p[1])}'), S('The point is', want)])
    p = _qpoint(rng, 9)
    q = _quadrant(p)
    opts = sorted({q, {1: 2, 2: 1, 3: 4, 4: 3}[q], {1: 4, 4: 1, 2: 3, 3: 2}[q]})
    return mk('quad4', grade, level, f'Which quadrant is the point {xyn(p)} in?', choice([QN[o] for o in opts], opts.index(q)),
              mistakes='Mixed up the signs. x negative: left of the y-axis. y negative: below the x-axis.',
              say='The quadrants go counterclockwise from the top right: 1st (+, +), 2nd (−, +), 3rd (−, −), 4th (+, −).',
              stuck='Draw the 2 axes and number the quadrants. Where is the point? Reteach: read and plot points in four quadrants.',
              ell='Say "plus, plus: 1st".', tier2='Write the sign of x and the sign of y first.',
              calc=dict(p=list(p)),
              steps=[S('x is', 'negative' if p[0] < 0 else 'positive'), S('y is', 'negative' if p[1] < 0 else 'positive'), S('It is in the', QN[q])])


def reflect5(grade, level, rng):
    sup = level == 'Support'
    axis = 'y' if sup else rng.choice(['x', 'y'])
    if sup or rng.random() < .6:
        while True:
            p = _qpoint(rng)
            if not sup or p[0] > 0: break
        q = (-p[0], p[1]) if axis == 'y' else (p[0], -p[1])
        wrong = [(p[0], -p[1]) if axis == 'y' else (-p[0], p[1]), (-p[0], -p[1]), (q[1], q[0])]
        opts = [q]
        for w in wrong:
            if w not in opts and w != p: opts.append(w)
        opts = shuffled(rng, opts[:2 if sup else 3])
        pic = qgrid(-5, 5, [(p[0], p[1], 'A')], 300, 300, 17 if sup else 16)
        return mk('reflect5', grade, level, f'Reflect A in the {axis}-axis. Circle the new point.', choice([xyn(o) for o in opts], opts.index(q)), pic,
                  mistakes=f'Reflected in the other axis. In the {axis}-axis, the {"x" if axis == "y" else "y"}-coordinate changes sign; the other stays the same.',
                  say=f'The image is the same distance from the {axis}-axis, on the other side.',
                  stuck=f'Fold the grid on the {axis}-axis. Where does A land? Reteach: reflections.',
                  ell='Say "the same distance, the other side".', tier2='Count the squares from A to the axis, then the same past it.',
                  calc=dict(axis=axis),
                  steps=[S('A is at', xyn(p)), S(f'Reflect in the {axis}-axis: the {"x" if axis == "y" else "y"} changes sign.', ''), S('The new point is', xyn(q))])
    p = _qpoint(rng, 9)
    q = (-p[0], p[1]) if axis == 'y' else (p[0], -p[1])
    wrong = [(p[0], -p[1]) if axis == 'y' else (-p[0], p[1]), (-p[0], -p[1]), (q[1], q[0])]
    opts = [q]
    for w in wrong:
        if w not in opts and w != p: opts.append(w)
    opts = shuffled(rng, opts[:3])
    return mk('reflect5', grade, level, f'Reflect {xyn(p)} in the {axis}-axis. Circle the new point.', choice([xyn(o) for o in opts], opts.index(q)),
              mistakes=f'Changed the wrong coordinate. In the {axis}-axis, only the {"x" if axis == "y" else "y"}-coordinate changes sign.',
              say=f'A reflection in the {axis}-axis keeps the {"y" if axis == "y" else "x"}-coordinate and changes the sign of the other.',
              stuck='Sketch the axes and plot the point. Fold on the axis. Reteach: reflections.', ell='Say "the same distance, the other side".',
              tier2='Plot the point on a 4-quadrant grid first.', calc=dict(axis=axis, p=list(p)),
              steps=[S(f'In the {axis}-axis, the {"x" if axis == "y" else "y"} changes sign.', ''), S('', f'{xyn(p)} → {xyn(q)}'), S('The new point is', xyn(q))])


def coordprob5(grade, level, rng):
    sup = level == 'Support'
    if sup:
        return G4.coordprob4(grade, level, rng)
    r = rng.random()
    if r < .3:
        lim = 5
        while True:
            x0, x1 = sorted(rng.sample(PV, 2)); y0, y1 = sorted(rng.sample(PV, 2))
            if x1 - x0 >= 3 and y1 - y0 >= 2 and (x0 < 0 < x1 or y0 < 0 < y1): break
        R = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        miss = rng.randrange(4)
        ABC = [R[(miss + 1 + j) % 4] for j in range(3)]
        Dp = R[miss]
        A, B, C = ABC
        cands = [(A[0] + B[0] - C[0], A[1] + B[1] - C[1]), (Dp[1], Dp[0]), (-Dp[0], Dp[1]), (Dp[0], -Dp[1])]
        opts = [Dp]
        for c in cands:
            if c not in opts: opts.append(c)
        opts = shuffled(rng, opts[:3])
        pic = qgrid(-lim, lim, [(p[0], p[1], 'ABC'[i]) for i, p in enumerate(ABC)], 300, 300, 16, segs=[(A, B), (B, C)])
        return mk('coordprob5', grade, level, 'ABCD is a rectangle. Circle D.', choice([xyn(o) for o in opts], opts.index(Dp)), pic,
                  read='A, B and C are 3 vertices of the rectangle ABCD. Circle the coordinates of D.',
                  mistakes='A sign or the order is wrong. D shares its x with one vertex and its y with another.',
                  say='On a horizontal side, y stays the same. On a vertical side, x stays the same.',
                  stuck='Draw the 2 missing sides with a ruler. Read D. Reteach: solve problems with coordinates.',
                  ell='Say "same x", "same y".', tier2='Which vertex has the same x as D? Which has the same y?',
                  calc=dict(),
                  steps=[S('D is next to A and next to C.', ''), S('D takes x from one and y from the other.', ''), S('D is at', xyn(Dp))])
    if r < .55:
        while True:
            x0, x1 = sorted(rng.sample(range(-15, 16), 2)); y0, y1 = sorted(rng.sample(range(-12, 13), 2))
            if x0 < 0 < x1 and x1 - x0 >= 3 and y1 - y0 >= 2: break
        R = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]
        A, B, C, Dp = R
        cands = [(Dp[1], Dp[0]), (-Dp[0], Dp[1]), (Dp[0], -Dp[1]), (A[0], C[0])]
        opts = [Dp]
        for c in cands:
            if c not in opts: opts.append(c)
        opts = shuffled(rng, opts[:3])
        return mk('coordprob5', grade, level, f'ABCD is a rectangle. A is {xyn(A)}. B is {xyn(B)}. C is {xyn(C)}. Find D.', choice([xyn(o) for o in opts], opts.index(Dp)),
                  mistakes='A sign or the order is wrong. D lines up with A (same x) and with C (same y).',
                  say='On a horizontal side, y stays the same. On a vertical side, x stays the same.',
                  stuck='Sketch the rectangle with the points at its corners. Reteach: solve problems with coordinates.',
                  ell='Say "same x", "same y".', tier2='Sketch the rectangle. Write each point at its corner.',
                  calc=dict(pts=[list(A), list(B), list(C)]),
                  steps=[S('D has the same x as A.', neg(A[0])), S('D has the same y as C.', neg(C[1])), S('D is at', xyn(Dp))])
    if r < .8:
        while True:
            y = rng.randint(-9, 9); a, b = sorted(rng.sample(range(-9, 10), 2))
            if a < 0 < b: break
        vert = rng.random() < .4
        A, B = ((y, a), (y, b)) if vert else ((a, y), (b, y))
        L = b - a
        return mk('coordprob5', grade, level, f'A {xyn(A)} and B {xyn(B)} are 2 vertices of a square. Find the length of 1 side.', digits(L),
                  mistakes=f'{abs(b) - abs(a) if abs(b) != abs(a) else b + a}: subtracted the numbers without the sign. Count across 0: {abs(a)} + {b}.',
                  say=f'A and B have the same {"x" if vert else "y"}. Count from {neg(a)} to 0, then from 0 to {b}.',
                  stuck='Draw a number line from −10 to 10. Count the jumps from one point to the other. Reteach: solve problems with coordinates.',
                  ell='Say "from minus ___ to 0, then to ___".', tier2=f'{abs(a)} to 0, then 0 to {b}: add them.',
                  calc=dict(A=list(A), B=list(B)),
                  steps=[S(f'The {"x" if vert else "y"}-coordinates are the same.', neg(y)), S('Count across 0.', f'{abs(a)} + {b} = {L}'), S('1 side is', f'{L} units')])
    while True:
        y = rng.randint(-8, 8); a, b = sorted(rng.sample(range(-9, 10), 2))
        if a < 0 and y != 0: break
    vert = rng.random() < .4
    A, B = ((y, a), (y, b)) if vert else ((a, y), (b, y))
    k = rng.choice([v for v in range(-9, 10) if v not in (a, b, y, -y)])
    right = (y, k) if vert else (k, y)
    wrong = [(k, y) if vert else (y, k), (y, -k if k else 1) if not vert else (-y, k)]
    wrong = [(right[0], -right[1]) if not vert else (-right[0], right[1]), (right[1], right[0])]
    opts = [right]
    for w in wrong:
        if w not in opts: opts.append(w)
    opts = shuffled(rng, opts)
    what = 'vertical' if vert else 'horizontal'
    return mk('coordprob5', grade, level, f'A line goes through {xyn(A)} and {xyn(B)}. Which point is on the line?', choice([xyn(o) for o in opts], opts.index(right)),
              mistakes=f'A sign or the order is wrong. On a {what} line the {"x" if vert else "y"}-coordinate is the same for every point.',
              say=f'The line is {what}: every point on it has {"x" if vert else "y"} = {neg(y)}.',
              stuck='Sketch the 2 points and join them. Reteach: solve problems with coordinates.', ell=f'Say "{what}" and show it with your arm.',
              tier2=f'Look for {"x" if vert else "y"} = {neg(y)} in each point.', calc=dict(A=list(A), B=list(B)),
              steps=[S(f'The line is {what}.', ''), S(f'Every point has {"x" if vert else "y"} =', neg(y)), S('This point:', xyn(right))])


def quad1(grade, level, rng):
    sup = level == 'Support'
    if sup or rng.random() < .7:
        it = G4.coordread4(grade, level, rng)
        return it
    n = 8
    ax = rng.choice(['x', 'y'])
    v = rng.randint(1, n)
    p = (v, 0) if ax == 'x' else (0, v)
    pic = G3.grid(n, [(p[0], p[1], 'B', 'dot')], W=260, H=260, fs=20)
    opts = shuffled(rng, [p, (p[1], p[0]), (v, v)])
    return mk('quad1', grade, level, f'B is on the {ax}-axis. Circle the coordinates of B.', choice([xy(o) for o in opts], opts.index(p)), pic,
              mistakes=f'{xy((p[1], p[0]))}: swapped. On the {ax}-axis, the {"y" if ax == "x" else "x"}-coordinate is 0.',
              say=f'B is on the {ax}-axis, so its {"y" if ax == "x" else "x"}-coordinate is 0. Across first, then up.',
              stuck='Walk a finger from the origin to B: across, then up. Reteach: the first quadrant.', ell='Say "zero: no steps".',
              tier2='How many steps across? How many steps up?', calc=dict(),
              steps=[S('Across:', p[0]), S('Up:', p[1]), S('B is at', xy(p))])


def trans5(grade, level, rng):
    sup = level == 'Support'
    if sup:
        return G3.translate(grade, level, rng)
    r = rng.random()
    if r < .4:
        while True:
            p = _qpoint(rng, 6, nonzero=False)
            dx = rng.randint(1, 6) * rng.choice([1, -1]); dy = rng.randint(1, 6) * rng.choice([1, -1])
            q = (p[0] + dx, p[1] + dy)
            if (q[0] < 0 or q[1] < 0 or p[0] < 0 or p[1] < 0) and abs(q[0]) != abs(q[1]) and max(map(abs, q)) <= 10: break
        mv = ' and '.join(f'{abs(v)} square{"s" if abs(v) > 1 else ""} {w}' for v, w in ((dx, 'right' if dx > 0 else 'left'), (dy, 'up' if dy > 0 else 'down')))
        wrong = [(p[0] - dx, p[1] + dy), (p[0] + dx, p[1] - dy), (q[1], q[0]), (p[0] + dy, p[1] + dx)]
        opts = [q]
        for w in wrong:
            if w not in opts: opts.append(w)
        opts = shuffled(rng, opts[:3])
        return mk('trans5', grade, level, f'Translate {xyn(p)} {mv}. Circle the new point.', choice([xyn(o) for o in opts], opts.index(q)),
                  mistakes='Moved the wrong way, or lost a minus sign. Right and up add; left and down subtract.',
                  say='Right and left change x. Up and down change y. Count through 0 when you cross it.',
                  stuck='Plot the point on a 4-quadrant grid and slide a counter. Reteach: translations.', ell='Say "right: add", "left: subtract".',
                  tier2='Use the axes as number lines: count the jumps.', calc=dict(p=list(p), d=[dx, dy]),
                  steps=[S('x:', f'{neg(p[0])} {"+" if dx > 0 else "−"} {abs(dx)} = {neg(q[0])}'), S('y:', f'{neg(p[1])} {"+" if dy > 0 else "−"} {abs(dy)} = {neg(q[1])}'), S('The new point is', xyn(q))])
    lim = 5
    while True:
        a, b = _qpoint(rng), _qpoint(rng)
        if a[0] != b[0] and a[1] != b[1] and max(abs(a[0] - b[0]), abs(a[1] - b[1])) >= 2 and (a[0] > 0) != (b[0] > 0): break
    dx, dy = b[0] - a[0], b[1] - a[1]
    right = G3._move_words(dx, dy)
    cands = [G3._move_words(-dx, -dy), G3._move_words(dy, dx), G3._move_words(dx, -dy), G3._move_words(-dx, dy)]
    opts = [right]
    for c in cands:
        if c and c not in opts: opts.append(c)
    opts = shuffled(rng, opts[:3])
    pic = qgrid(-lim, lim, [(a[0], a[1], 'A'), (b[0], b[1], 'B')], 300, 300, 16)
    return mk('trans5', grade, level, 'Describe the translation from A to B.', choice(opts, opts.index(right)), pic,
              mistakes='The opposite way: that is from B back to A. Or the across and up numbers swapped.',
              say='Start at A. Count the squares across to B (right or left), then up or down.',
              stuck='Put a counter on A and slide it to B, counting. Reteach: translations.', ell='Use the frame: "___ right, ___ up."',
              tier2='Draw the arrows: across, then up or down. Count the squares on each.', calc=dict(),
              steps=[S('Start at A.', xyn(a)), S('Count across, then up or down.', ''), S('A to B:', right)])


FN = {'tri180': tri180, 'tri2step': tri2step, 'triiso': triiso, 'polysum': polysum, 'quad360': quad360, 'anglecalc': anglecalc,
      'circles5': circles5, 'hier': hier, 'drawshape': drawshape, 'measclass': measclass, 'nets': nets, 'quad4': quad4,
      'reflect5': reflect5, 'similar': similar, 'coordprob5': coordprob5, 'quad1': quad1, 'trans5': trans5, 'vertopp': vertopp}


# ================================================================ solve: the answer again, from the picture
def _xy(t):
    a, b = re.findall(r'[−-]?\d+', t)
    return (int(a.replace('−', '-')), int(b.replace('−', '-')))


def _roll_ok(cells):
    """True when the squares fold to a cube: roll a cube across the net; every square must get its own face."""
    cells = set(map(tuple, cells))
    start = min(cells)
    state = {start: ('D', 'U', 'N', 'S', 'E', 'W')}      # (down, up, north, south, east, west) face names
    todo = [start]
    while todo:
        c = todo.pop()
        dn, up, no, so, ea, we = state[c]
        for d, nb, st in (((1, 0), None, (ea, we, no, so, up, dn)), ((-1, 0), None, (we, ea, no, so, dn, up)),
                          ((0, 1), None, (so, no, dn, up, ea, we)), ((0, -1), None, (no, so, up, dn, ea, we))):
            n2 = (c[0] + d[0], c[1] + d[1])
            if n2 in cells and n2 not in state:
                state[n2] = st; todo.append(n2)
    downs = [s[0] for s in state.values()]
    return len(state) == len(cells) == 6 and len(set(downs)) == 6


def _net_cells(s):
    out = []
    for e in _els(s, 'rect', 'nc'):
        u = float(_attr(e, 'width'))
        out.append((round(float(_attr(e, 'x')) / u), round(float(_attr(e, 'y')) / u)))
    return out


def _net_kind(s):
    faces = [[tuple(map(float, p.split(','))) for p in _attr(e, 'points').split()] for e in _els(s, 'polygon', 'nf')]
    tri = sum(len(f) == 3 for f in faces)
    quads = [f for f in faces if len(f) == 4]
    sq = sum(G3._same(G3._sides(f)) for f in quads)
    if len(faces) == 4 and tri == 4: return 'triangular pyramid'
    if len(faces) == 5 and tri == 4: return 'square pyramid'
    if len(faces) == 5 and tri == 2: return 'triangular prism'
    if len(faces) == 6 and sq == 6: return 'cube'
    if len(faces) == 6: return 'rectangular prism'
    raise ValueError('net')


def _circle_kind(s):
    if not _els(s, 'line', 'seg'): return 'circumference'
    c = _els(s, 'circle', 'cir')[0]
    cx, cy, R = float(_attr(c, 'cx')), float(_attr(c, 'cy')), float(_attr(c, 'r'))
    e = _els(s, 'line', 'seg')[0]
    p, q = (float(_attr(e, 'x1')), float(_attr(e, 'y1'))), (float(_attr(e, 'x2')), float(_attr(e, 'y2')))
    dp, dq = math.hypot(p[0] - cx, p[1] - cy), math.hypot(q[0] - cx, q[1] - cy)
    if min(dp, dq) < 1: return 'radius'
    mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    return 'diameter' if math.hypot(mid[0] - cx, mid[1] - cy) < 1 else 'chord'


def solve(it):
    sk, c, a, pic = it['skill'], it['calc'], it['answer'], it.get('picture', '')
    opts = a.get('options', [])
    if sk not in SKILLS: return G4.solve(it)
    if sk in ('tri180', 'tri2step', 'triiso', 'quad360'):
        if 'sets' in c:
            tot = 180 if sk == 'tri180' else 360
            return [sum(x) == tot for x in c['sets']].index(True)
        if c.get('ext'): return opts.index('angles on a straight line')
        return str(round(G4._poly_angle(G3._poly(pic), c['v'])))
    if sk == 'polysum':
        if pic:
            n = len(G3._poly(pic))
            return str((len(_els(pic, 'line', 'diag')) + 1) * 180) if len(_els(pic, 'line', 'diag')) == n - 3 else 'bad'
        if 'tot' in c: return str(c['tot'] // c['n'])
        if 'known' in c: return str((c['n'] - 2) * 180 - sum(c['known']))
        return str((c['n'] - 2) * 180)
    if sk == 'anglecalc':
        if c.get('kind') == 'fact':
            d = G4.ray_dirs(pic)
            n = len(d)
            if n >= 3 and abs((d[n - 1] - d[0]) % 360 - 90) > .5 and abs((d[n - 1] - d[0]) % 360 - 180) > .5:
                tot = 360
            else:
                tot = round((d[n - 1] - d[0]) % 360)
            return opts.index(f'{tot}{DEG}')
        return str(round(G4.sector(pic, c['i'], c['j'])))
    if sk == 'vertopp':
        if a['type'] == 'choice':
            return 0 if (c['i'] - c['j']) % 4 == 2 else 1
        return str(round(G4.sector(pic, c['i'], c['j'])))
    if sk == 'measclass':
        return str(round(G4.sector(pic, c['i'], c['j'])))
    if sk == 'drawshape':
        if 'sets' in c: return [sum(x) < 180 for x in c['sets']].index(True)
        return str(180 - c['a'] - c['b'])
    if sk == 'circles5':
        if a['type'] == 'circle': return [_circle_kind(o) for o in opts].index(c['want'])
        if a['type'] == 'choice': return opts.index(_circle_kind(pic))
        return str(c['r'] * 2) if 'r' in c else str(c['d'] // 2)
    if sk == 'hier':
        if 'x' in c: return opts.index('True' if QPROPS[c['y']] <= QPROPS[c['x']] else 'False')
        if 'props' in c:
            t = c['props']
            has = set()
            if '4 equal sides' in t: has.add('4 equal sides')
            if '4 right angles' in t: has.add('4 right angles')
            fit = [o for o in opts if (('4 equal sides' in QPROPS[o]) == ('4 equal sides' in has)) and (('4 right angles' in QPROPS[o]) == ('4 right angles' in has))]
            return opts.index(fit[0])
        return opts.index(G3._quad_name(G3._poly(pic)))
    if sk == 'nets':
        if a['type'] == 'circle': return [_roll_ok(_net_cells(o)) for o in opts].index(True)
        if pic: return opts.index(_net_kind(pic))
        w = c['words']
        nt, nsq, nr = (int(m.group(1)) if m else 0 for m in (re.search(r'(\d+) triangles', w), re.search(r'(\d+) squares?', w), re.search(r'(\d+) rectangles', w)))
        if w.startswith('1 square'): nsq = 1
        kind = {(0, 6, 0): 'cube', (0, 2, 4): 'rectangular prism', (2, 0, 3): 'triangular prism', (4, 1, 0): 'square pyramid', (4, 0, 0): 'triangular pyramid'}[(nt, nsq, nr)]
        return opts.index(kind)
    if sk == 'similar':
        A = c['a']
        if a['type'] == 'circle':
            return [B[0] * A[1] == B[1] * A[0] and B[0] % A[0] == 0 for B in c['cands']].index(True)
        if 'which' in c:
            k = c['b'][1] // A[1] if c['which'] == 'w' else c['b'][0] // A[0]
            return str(A[0] * k if c['which'] == 'w' else A[1] * k)
        return str(c['b'][0] // A[0])
    if sk == 'quad4':
        if 'p' in c and a['type'] == 'choice':
            p = c['p']
            q = 1 if p[0] > 0 and p[1] > 0 else 2 if p[0] < 0 and p[1] > 0 else 3 if p[0] < 0 else 4
            return opts.index(QN[q])
        P = qgrid_pts(pic)
        if a['type'] == 'circle':
            return opts.index({v: k for k, v in P.items()}[tuple(c['p'])])
        return [_xy(o) for o in opts].index(P['A'])
    if sk == 'reflect5':
        p = tuple(c['p']) if 'p' in c else qgrid_pts(pic)['A']
        q = (-p[0], p[1]) if c['axis'] == 'y' else (p[0], -p[1])
        return [_xy(o) for o in opts].index(q)
    if sk == 'coordprob5':
        if a['type'] == 'digits':
            A, B = c['A'], c['B']
            return str(abs(A[0] - B[0]) + abs(A[1] - B[1]))
        if pic:
            P = qgrid_pts(pic); A, B, C = P['A'], P['B'], P['C']
            return [_xy(o) for o in opts].index((A[0] + C[0] - B[0], A[1] + C[1] - B[1]))
        if 'pts' in c:
            A, B, C = (tuple(p) for p in c['pts'])
            return [_xy(o) for o in opts].index((A[0] + C[0] - B[0], A[1] + C[1] - B[1]))
        A, B = c['A'], c['B']
        same = 0 if A[0] == B[0] else 1
        return [_xy(o)[same] == A[same] for o in opts].index(True)
    if sk == 'quad1':
        pts = dict(G3._grid_pts(pic))
        return [_xy(o) for o in opts].index(pts['B'])
    if sk == 'trans5':
        if pic:
            P = qgrid_pts(pic)
            dx, dy = P['B'][0] - P['A'][0], P['B'][1] - P['A'][1]
            w = ([f'{abs(dx)} ' + ('right' if dx > 0 else 'left')] if dx else []) + ([f'{abs(dy)} ' + ('up' if dy > 0 else 'down')] if dy else [])
            return opts.index(', '.join(w))
        return [_xy(o) for o in opts].index((c['p'][0] + c['d'][0], c['p'][1] + c['d'][1]))
    raise KeyError(sk)
