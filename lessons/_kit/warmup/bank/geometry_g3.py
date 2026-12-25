"""Geometry bank, Grade 3 lessons (warmups-all, phase 2). The contract is in bank/__init__.py; geometry.py sends every G3
lesson here (skill_of, make, solve) and uses g3_review for G3 long-term review.

The skills follow the G3 lessons' own questions (lessons/_kit/defs/g3_*.py, WRM Y4 Summer Blocks 4 and 6 and Autumn
Block 1, CCSS 3.G.A.1 with 4.G readiness): angles as turns, acute, right and obtuse angles, comparing angles, naming
triangles and quadrilaterals by their sides and angles, regular polygons, lines of symmetry, completing a symmetric
pattern, coordinates (read, plot, draw a shape, translate, describe a translation) and the number line to 10,000.
Core and Support (Support: smaller numbers and grids, a picture that shows the numbers, fewer words).

Every picture is our own SVG (drawn here or with geometry_draw.py). Elements the answer is read from carry a class, so
solve() works the answer out again from the PICTURE where it can (the polygon's corners, the rays of an angle, the
points on the grid, the shaded squares, the number line's labels and arrow), else from item['calc'] with its own rules:
  polygon.shp (a shape's corners), line.ray (an angle's 2 lines), line.tstart / line.tend / path.tarc (a turn),
  circle.pt data-l (a point on a coordinate grid), line.xaxis data-u (the grid's origin and square size),
  rect.cell (a shaded square), line.mirror (a mirror line), line.nl, text.nlab, line.nlarrow, line.half (number line).
"""
import math
import re

from .. import items as I
from . import geometry_draw as D

INK, FONT, ORANGE = D.INK, D.FONT, D.ORANGE
BLUE, RED, GREEN = '#1F4E8C', '#C62828', '#2e8b3e'
NAMES = ['Mariam', 'Ahmed', 'Fatima', 'Khalid', 'Noor', 'Hamad', 'Aisha', 'Omar', 'Salma', 'Yousef']

SKILLS = {
    'turnangle': 'the size of a turn (quarter, half, three-quarter) from arrows, a compass or the minute hand',
    'anglename': 'acute, right or obtuse; how many acute, right or obtuse angles a shape has',
    'anglecompare': 'circle the greater (greatest) or smaller (smallest) angle; long lines do not make a big angle',
    'triangles': 'equilateral, isosceles or scalene (equal-side marks or lengths); circle the right triangle',
    'quads': 'name a quadrilateral by its sides, right angles and parallel sides; pairs of parallel sides',
    'polygons': 'name a polygon by its sides; regular or not; the perimeter of a regular polygon',
    'symline': 'is the dashed line a line of symmetry; how many lines of symmetry',
    'symfigure': 'circle the pattern that is symmetric about the mirror line (reflected, not slid)',
    'coordread': 'the coordinates of a point on a grid (across first, then up)',
    'coordplot': 'circle the point at given coordinates',
    'gridshape': 'the missing vertex of a rectangle; name the shape from its vertices on a grid',
    'translate': 'translate a point right or left, up or down: the new coordinates',
    'transdesc': 'describe the translation from A to B (squares right or left, up or down)',
    'numline10k': 'the number at the arrow on a number line to 10,000',
    'estline10k': 'estimate the number at the arrow; the number halfway along a number line',
}
MIN_H = {   # mm: the smallest height each picture can print at and still be read (labels about 3.2 mm or more)
    'turnangle': 26, 'anglename': 22, 'anglecompare': 22, 'triangles': 28, 'quads': 26, 'polygons': 24, 'symline': 24,
    'symfigure': 22, 'coordread': 36, 'coordplot': 36, 'gridshape': 36, 'translate': 36, 'transdesc': 36,
    'numline10k': 21, 'estline10k': 21,
}
COMPASS_MM = 30


# ---------------------------------------------------------------- helpers
def S(text, change=''):
    return {'text': text, 'change': str(change)}


def mk(skill, grade, level, prompt, answer, picture='', focus=True, read=None, mistakes='', say='', stuck='', ell='',
       tier2='', calc=None, steps=None, min_h=None):
    it = I.item(skill, grade, level, prompt, answer, picture, focus, read, mistakes, say, stuck, calc)
    it['teacher'].update(ell=ell, tier2=tier2)
    it['steps'] = steps or []
    if picture or any(str(o).lstrip().startswith('<svg') for o in answer.get('options', [])):
        it['min_h_mm'] = min_h or MIN_H.get(skill, 24)
    return it


def digits(v, unit=None):
    a = {'type': 'digits', 'value': str(v)}
    if unit: a['unit'] = unit
    return a


def circle(opts, right):
    return {'type': 'circle', 'options': opts, 'right': right}


def choice(opts, right):
    return {'type': 'choice', 'options': opts, 'right': right}


def shuffled(rng, xs):
    xs = list(xs); rng.shuffle(xs); return xs


def n_(v):
    return f'{v:,}'


def xy(p):
    return f'({p[0]}, {p[1]})'


def rot_pts(pts, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [(x * c - y * s, x * s + y * c) for x, y in pts]


def _pp(P):
    return ' '.join(f'{x:.1f},{y:.1f}' for x, y in P)


# ---------------------------------------------------------------- skill from the lesson title (G3)
def skill_of(title):
    t = title.lower()
    rules = [('estimate on a number line', 'estline10k'), ('number line', 'numline10k'), ('describe translation', 'transdesc'),
             ('translat', 'translate'), ('describe position', 'coordread'), ('plot', 'coordplot'), ('on a grid', 'gridshape'),
             ('complete a symmetric', 'symfigure'), ('symmetr', 'symline'), ('compare and order angles', 'anglecompare'),
             ('compare angles', 'anglecompare'), ('turn', 'turnangle'), ('angle', 'anglename'), ('triangle', 'triangles'),
             ('quadrilateral', 'quads'), ('polygon', 'polygons'), ('coordinat', 'coordread')]
    for k, v in rules:
        if k in t: return v
    raise NotImplementedError


def make(skill, grade, level, rng, title=''):
    return FN[skill](grade, level, rng)


# ================================================================ drawings
def mshape(pts, W=240, H=190, fill=None, pad=26, rot=0.0, ticks=True, ra=True, par=False, labels=None, fs=26):
    """A polygon (class shp) with the lessons' marks: tick marks on equal sides, a small square in each right angle, arrows
    on parallel sides (par=True), side labels (labels: one text per side, side i from corner i to corner i + 1)."""
    if rot: pts = rot_pts(pts, rot)
    P, k, _ = D.fit(pts, W, H, pad + (fs * 2.1 if labels else 0))
    n = len(P)
    body = f'<polygon class="shp" points="{_pp(P)}" fill="{fill or D.FILLS[0]}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    L = [math.hypot(P[(i + 1) % n][0] - P[i][0], P[(i + 1) % n][1] - P[i][1]) for i in range(n)]
    cx, cy = sum(p[0] for p in P) / n, sum(p[1] for p in P) / n
    if ticks:
        groups = []
        for i in range(n):
            for g in groups:
                if abs(L[g[0]] - L[i]) < .01 * max(L): g.append(i); break
            else: groups.append([i])
        mark = 0
        for g in groups:
            if len(g) < 2: continue
            mark += 1
            for i in g: body += _ticks(P[i], P[(i + 1) % n], mark)
    if ra: body += D.right_marks(P, s=14)
    if par:
        mark = 0
        done = set()
        for i in range(n):
            if i in done: continue
            same = [j for j in range(n) if j != i and j not in done and _parallel(P[i], P[(i + 1) % n], P[j], P[(j + 1) % n])]
            if not same: continue
            mark += 1
            for j in [i] + same[:1]:
                done.add(j); body += _chevrons(P[j], P[(j + 1) % n], mark, (cx, cy))
    if labels:
        for i, t in enumerate(labels):
            a, b = P[i], P[(i + 1) % n]
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            nx, ny = -(b[1] - a[1]), b[0] - a[0]                       # the side's normal, pointing away from the middle
            d = math.hypot(nx, ny) or 1; nx, ny = nx / d, ny / d
            if nx * (mx - cx) + ny * (my - cy) < 0: nx, ny = -nx, -ny
            half_w = len(str(t)) * fs * .3
            off = fs * .55 + abs(nx) * half_w
            body += D.text(mx + nx * off, my + ny * off + fs * .35, t, fs=fs)
    return D.svg(W, H, body)


def _ticks(a, b, k, s=9):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    ux, uy = b[0] - a[0], b[1] - a[1]; L = math.hypot(ux, uy); ux, uy = ux / L, uy / L
    nx, ny = -uy, ux
    out = ''
    for j in range(k):
        o = (j - (k - 1) / 2) * 7
        px, py = mx + ux * o, my + uy * o
        out += f'<line x1="{px - nx * s:.1f}" y1="{py - ny * s:.1f}" x2="{px + nx * s:.1f}" y2="{py + ny * s:.1f}" stroke="{INK}" stroke-width="2.6"/>'
    return out


def _parallel(a, b, c, d):
    u, v = (b[0] - a[0], b[1] - a[1]), (d[0] - c[0], d[1] - c[1])
    return abs(u[0] * v[1] - u[1] * v[0]) < .01 * math.hypot(*u) * math.hypot(*v)


def _chevrons(a, b, k, cen, s=8):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    ux, uy = b[0] - a[0], b[1] - a[1]; L = math.hypot(ux, uy); ux, uy = ux / L, uy / L
    if ux < -1e-6 or (abs(ux) < 1e-6 and uy < 0): ux, uy = -ux, -uy      # both arrows of a pair point the same way
    nx, ny = -uy, ux
    out = ''
    for j in range(k):
        o = (j - (k - 1) / 2) * 9
        tx, ty = mx + ux * (o + s / 2), my + uy * (o + s / 2)
        p1 = (tx - ux * s + nx * s * .8, ty - uy * s + ny * s * .8); p2 = (tx - ux * s - nx * s * .8, ty - uy * s - ny * s * .8)
        out += f'<polyline points="{_pp([p1, (tx, ty), p2])}" fill="none" stroke="{INK}" stroke-width="2.6"/>'
    return out


def turn_pic(start, end, cw, W=200, H=200):
    """A turn: the start arrow (gray, dashed, class tstart), the end arrow (red, class tend) and a curved orange arrow
    (class tarc) that goes round the way of the turn (clockwise or counterclockwise)."""
    cx, cy = W / 2, H / 2
    R = min(W, H) / 2 - 12
    ang = lambda d: math.radians(90 - 90 * D.DIRS.index(d))
    body = f'<circle cx="{cx}" cy="{cy}" r="{R:.1f}" fill="#f4f8fc" stroke="#9aa6b2" stroke-width="2.4"/>'
    for cls, d, col, dash in (('tstart', start, '#7d8996', ' stroke-dasharray="10 7"'), ('tend', end, RED, '')):
        a = ang(d)
        tx, ty = cx + (R - 6) * math.cos(a), cy - (R - 6) * math.sin(a)
        hx, hy = cx + (R - 30) * math.cos(a), cy - (R - 30) * math.sin(a)
        px, py = math.sin(a), math.cos(a)
        body += (f'<line class="{cls}" x1="{cx}" y1="{cy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{col}" stroke-width="10" stroke-linecap="round"{dash}/>'
                 f'<polygon points="{tx:.1f},{ty:.1f} {hx + 15 * px:.1f},{hy + 15 * py:.1f} {hx - 15 * px:.1f},{hy - 15 * py:.1f}" fill="{col}"/>')
    q = (D.DIRS.index(end) - D.DIRS.index(start)) % 4 if cw else (D.DIRS.index(start) - D.DIRS.index(end)) % 4
    r = R * .42
    a0 = ang(start); sweep = -math.pi / 2 * q if cw else math.pi / 2 * q    # math angles: clockwise is negative
    a1 = a0 + sweep * .86
    p0 = (cx + r * math.cos(a0), cy - r * math.sin(a0)); p1 = (cx + r * math.cos(a1), cy - r * math.sin(a1))
    big = 1 if abs(sweep * .86) > math.pi else 0
    body += f'<path class="tarc" d="M{p0[0]:.1f},{p0[1]:.1f} A{r:.1f},{r:.1f} 0 {big} {1 if cw else 0} {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{ORANGE}" stroke-width="5"/>'
    tdir = (math.sin(a1), math.cos(a1)) if cw else (-math.sin(a1), -math.cos(a1))            # screen tangent, way of the turn
    nx, ny = -tdir[1], tdir[0]
    tip = (p1[0] + tdir[0] * 13, p1[1] + tdir[1] * 13)
    body += f'<polygon points="{_pp([tip, (p1[0] + nx * 9, p1[1] + ny * 9), (p1[0] - nx * 9, p1[1] - ny * 9)])}" fill="{ORANGE}"/>'
    body += f'<circle cx="{cx}" cy="{cy}" r="6" fill="{INK}"/>'
    return D.svg(W, H, body)


def grid(n, pts=(), polys=(), W=250, H=250, fs=22, guides=(), segs=()):
    """A first-quadrant grid 0..n (x numbers blue, y numbers red). pts: (x, y, label, mark) with mark 'dot', 'star',
    'tri' or 'sq'; every point has a black dot (class pt, data-l). polys: (points, fill) drawn as polygon.gshp.
    guides: points that get dashed read-off lines to both axes (Support). segs: (p, q) lines joined on the grid."""
    pl, pb = fs * 1.6, fs * 1.6
    u = min((W - pl - 16) / n, (H - pb - 16) / n)
    ox, oy = pl, H - pb
    m = lambda x, y: (ox + x * u, oy - y * u)
    body = ''
    for i in range(n + 1):
        body += (f'<line x1="{ox + i * u:.1f}" y1="{oy:.1f}" x2="{ox + i * u:.1f}" y2="{oy - n * u:.1f}" stroke="#c4ccd4" stroke-width="1.6"/>'
                 f'<line x1="{ox:.1f}" y1="{oy - i * u:.1f}" x2="{ox + n * u:.1f}" y2="{oy - i * u:.1f}" stroke="#c4ccd4" stroke-width="1.6"/>')
        body += D.text(ox + i * u, oy + fs * 1.15, i, fs=fs, fill=BLUE)
        if i: body += D.text(ox - fs * .55, oy - i * u + fs * .36, i, fs=fs, fill=RED)
    body += (f'<line class="xaxis" data-u="{u:.4f}" x1="{ox:.1f}" y1="{oy:.1f}" x2="{ox + n * u:.1f}" y2="{oy:.1f}" stroke="{INK}" stroke-width="3"/>'
             f'<line x1="{ox:.1f}" y1="{oy:.1f}" x2="{ox:.1f}" y2="{oy - n * u:.1f}" stroke="{INK}" stroke-width="3"/>')
    for P, fill in polys:
        body += f'<polygon class="gshp" points="{_pp([m(*p) for p in P])}" fill="{fill}" fill-opacity=".8" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"/>'
    for p, q in segs:
        (x1, y1), (x2, y2) = m(*p), m(*q)
        body += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="3.4"/>'
    for x, y in guides:
        X, Y = m(x, y)
        body += (f'<line x1="{X:.1f}" y1="{Y:.1f}" x2="{X:.1f}" y2="{oy:.1f}" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="7 5"/>'
                 f'<line x1="{X:.1f}" y1="{Y:.1f}" x2="{ox:.1f}" y2="{Y:.1f}" stroke="{GREEN}" stroke-width="3" stroke-dasharray="7 5"/>')
    r = u * .38
    for x, y, lab, mark in pts:
        X, Y = m(x, y)
        if mark == 'star':
            body += f'<polygon points="{_pp(D.star_pts(X, Y, r * 1.15))}" fill="#fde08a" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
        elif mark == 'tri':
            body += f'<polygon points="{_pp([(X, Y - r), (X + r * .95, Y + r * .65), (X - r * .95, Y + r * .65)])}" fill="#b7e1a9" stroke="{INK}" stroke-width="2.2"/>'
        elif mark == 'sq':
            body += f'<rect x="{X - r * .75:.1f}" y="{Y - r * .75:.1f}" width="{r * 1.5:.1f}" height="{r * 1.5:.1f}" fill="#9ecbe8" stroke="{INK}" stroke-width="2.2"/>'
        body += f'<circle class="pt" data-l="{lab}" cx="{X:.1f}" cy="{Y:.1f}" r="{4.2 if mark != "dot" else 6}" fill="{INK}"/>'
        if lab and mark == 'dot':                    # beside the point, kept inside the grid at its top and right edges
            left = x >= n - .5
            ly = Y + u * .62 if y >= n - .5 else Y - u * .22
            body += D.text(X - u * .3 if left else X + u * .3, ly, lab, fs=fs, anchor='end' if left else 'start')
    return D.svg(W, H, body)


def numline(lo, hi, ticks, labels, arrow=None, half=False, W=380, H=150, fs=24):
    """A number line lo..hi (class nl) with `ticks` equal parts, labels (class nlab) under the given values, a red
    arrow (class nlarrow) down to `arrow`, or a red halfway mark with a ? box (half=True, class half)."""
    x0, x1, yl = 46, W - 46, 78
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    body = f'<line class="nl" x1="{x0}" y1="{yl}" x2="{x1}" y2="{yl}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    for i in range(ticks + 1):
        x = x0 + i * (x1 - x0) / ticks
        L = 16 if i in (0, ticks) else 11
        body += f'<line x1="{x:.1f}" y1="{yl - L}" x2="{x:.1f}" y2="{yl + L}" stroke="{INK}" stroke-width="{3 if L > 11 else 2.2}"/>'
    for v in labels:
        body += f'<text class="nlab" data-v="{v}" x="{X(v):.1f}" y="{yl + 22 + fs * .8:.1f}" {FONT} font-size="{fs}" font-weight="700" text-anchor="middle" fill="{INK}">{n_(v)}</text>'
    if arrow is not None:
        x = X(arrow)
        body += (f'<line class="nlarrow" x1="{x:.1f}" y1="10" x2="{x:.1f}" y2="{yl - 28}" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
                 f'<polygon points="{x:.1f},{yl - 6} {x - 11:.1f},{yl - 30} {x + 11:.1f},{yl - 30}" fill="{RED}"/>')
    if half:
        x = (x0 + x1) / 2
        body += (f'<line class="half" x1="{x:.1f}" y1="{yl - 26}" x2="{x:.1f}" y2="{yl + 26}" stroke="{RED}" stroke-width="5"/>'
                 f'<rect x="{x - 22:.1f}" y="{yl - 66}" width="44" height="36" rx="6" fill="#fff" stroke="{RED}" stroke-width="3"/>'
                 + D.text(x, yl - 39, '?', fs=fs, fill=RED))
    return D.svg(W, H, body)


def sym_grid(cols, rows, cells, axis, W=200, H=150, fill='#4fa3e0'):
    """Squares (class cell) on a cols x rows grid and a thick dashed mirror line (class mirror) down the middle
    (axis 'v') or across it (axis 'h')."""
    u = min((W - 12) / cols, (H - 12) / rows)
    ox, oy = (W - u * cols) / 2, (H - u * rows) / 2
    body = ''.join(f'<rect class="cell" x="{ox + c * u:.1f}" y="{oy + r * u:.1f}" width="{u:.1f}" height="{u:.1f}" fill="{fill}"/>' for c, r in sorted(cells))
    for i in range(cols + 1):
        body += f'<line x1="{ox + i * u:.1f}" y1="{oy:.1f}" x2="{ox + i * u:.1f}" y2="{oy + rows * u:.1f}" stroke="#7d8996" stroke-width="1.6"/>'
    for j in range(rows + 1):
        body += f'<line x1="{ox:.1f}" y1="{oy + j * u:.1f}" x2="{ox + cols * u:.1f}" y2="{oy + j * u:.1f}" stroke="#7d8996" stroke-width="1.6"/>'
    if axis == 'v':
        x = ox + cols / 2 * u
        body += f'<line class="mirror" x1="{x:.1f}" y1="{oy - 5:.1f}" x2="{x:.1f}" y2="{oy + rows * u + 5:.1f}" stroke="{RED}" stroke-width="5" stroke-dasharray="9 6"/>'
    else:
        y = oy + rows / 2 * u
        body += f'<line class="mirror" x1="{ox - 5:.1f}" y1="{y:.1f}" x2="{ox + cols * u + 5:.1f}" y2="{y:.1f}" stroke="{RED}" stroke-width="5" stroke-dasharray="9 6"/>'
    return D.svg(W, H, body)


def shape_line(pts, ang, off, W=220, H=190, fill=None, pad=14):
    """A shape (class shp) and a dashed line (class mirror) at `ang` degrees through the middle of its corners, moved
    off the middle by `off` (a fraction of the shape's size). All lines on a shape are drawn at one scale."""
    cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    R = max(math.hypot(x - cx, y - cy) for x, y in pts) * 1.18
    a = math.radians(ang)
    ox, oy = -math.sin(a) * off * R, math.cos(a) * off * R
    A = (cx + ox - R * math.cos(a), cy + oy - R * math.sin(a)); B = (cx + ox + R * math.cos(a), cy + oy + R * math.sin(a))
    box = [(cx + R * math.cos(t * math.pi / 8), cy + R * math.sin(t * math.pi / 8)) for t in range(16)]
    P, k, m = D.fit(list(pts) + box, W, H, pad)
    n = len(pts)
    (a1, a2), (b1, b2) = m(A), m(B)
    return D.svg(W, H, f'<polygon class="shp" points="{_pp(P[:n])}" fill="{fill or D.FILLS[3]}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
                       f'<line class="mirror" x1="{a1:.1f}" y1="{a2:.1f}" x2="{b1:.1f}" y2="{b2:.1f}" stroke="{BLUE}" stroke-width="4" stroke-dasharray="10 7"/>')


# ================================================================ shapes (abstract corners, y up)
def tri_sides(a, b, c):
    """A triangle with sides a (corner 1 to 2), b (corner 2 to 0) and base c (corner 0 to 1)."""
    x = (c * c + b * b - a * a) / (2 * c)
    return [(0, 0), (c, 0), (x, math.sqrt(b * b - x * x))]


QUAD = {
    'square': [(0, 0), (1, 0), (1, 1), (0, 1)],
    'rectangle': [(0, 0), (1.8, 0), (1.8, 1), (0, 1)],
    'tall rectangle': [(0, 0), (1, 0), (1, 1.6), (0, 1.6)],
    'rhombus': [(0, 0), (1.2, 0), (1.8, 1.2 * math.sin(math.radians(60))), (0.6, 1.2 * math.sin(math.radians(60)))],
    'parallelogram': [(0, 0), (1.6, 0), (2.1, 0.9), (0.5, 0.9)],
    'trapezoid': [(0, 0), (2, 0), (1.5, 1), (0.5, 1)],
    'right trapezoid': [(0, 0), (1.9, 0), (1.3, 1.1), (0, 1.1)],
    'kite': [(0.8, 0), (1.5, 1.0), (0.8, 1.6), (0.1, 1.0)],
}
QNAME = {'tall rectangle': 'rectangle', 'right trapezoid': 'trapezoid'}
QCONF = {'square': ['rectangle', 'rhombus'], 'rectangle': ['square', 'parallelogram'], 'rhombus': ['square', 'kite'],
         'parallelogram': ['rectangle', 'trapezoid'], 'trapezoid': ['parallelogram', 'kite'], 'kite': ['rhombus', 'trapezoid']}
POLY = {   # name -> corners
    'triangle': D.reg(3), 'square': D.SHAPES['square'], 'pentagon': D.reg(5), 'hexagon': D.reg(6), 'octagon': D.reg(8),
    'house': D.SHAPES['house'], 'arrow pentagon': D.SHAPES['arrow pentagon'], 'L hexagon': D.SHAPES['L hexagon'],
    'tall hexagon': D.SHAPES['tall hexagon'], 'kite': QUAD['kite'], 'trapezoid': QUAD['trapezoid'], 'thin triangle': D.SHAPES['thin triangle'],
    'rhombus': QUAD['rhombus'], 'rectangle': QUAD['rectangle'],
}
PNAME = {3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 8: 'octagon'}
REGULAR = ['triangle', 'square', 'pentagon', 'hexagon', 'octagon']
SYMS = {   # shape corners, its lines of symmetry (angles through the middle) and lines that are not
    'square': (D.SHAPES['square'], [0, 90, 45, 135], [(30, 0), (90, .3)]),
    'rectangle': (QUAD['rectangle'], [0, 90], [(math.degrees(math.atan2(1, 1.8)), 0), (90, .3)]),
    'isosceles triangle': (tri_sides(1.7, 1.7, 1.4), [90], [(0, 0), (90, .28)]),
    'kite': (QUAD['kite'], [90], [(0, 0), (90, .28)]),
    'house': (D.SHAPES['house'], [90], [(0, 0), (90, .3)]),
    'rhombus': ([(0, 0.8), (0.65, 0), (1.3, 0.8), (0.65, 1.6)], [0, 90], [(45, 0), (90, .3)]),
    'parallelogram': (QUAD['parallelogram'], [], [(90, 0), (0, 0), (math.degrees(math.atan2(0.9, 2.1)), 0)]),
    'hexagon': (D.reg(6), [0, 90, 30, 60, 120, 150], [(90, .3), (0, .3)]),
    'pentagon': (D.reg(5), [90, 18, 54, 126, 162], [(0, 0), (90, .3)]),
    'triangle': (D.reg(3), [90, 30, 150], [(0, 0), (90, .3)]),
}


# ================================================================ angles and turns
TURN = {1: 'quarter turn', 2: 'half turn', 3: 'three-quarter turn'}
WORD = {'N': 'north', 'E': 'east', 'S': 'south', 'W': 'west'}


def turnangle(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    opts3 = ['quarter turn', 'half turn', 'three-quarter turn']
    if sup or r < .45:
        start = 'N' if sup else rng.choice(D.DIRS)
        q = rng.choice([1, 2]) if sup else rng.choice([1, 2, 3, 3])
        cw = True if sup else rng.random() < .55
        i0 = D.DIRS.index(start)
        end = D.DIRS[(i0 + (q if cw else -q)) % 4]
        way = 'clockwise' if cw else 'counterclockwise'
        return mk('turnangle', grade, level, 'Circle the size of the turn.', choice(opts3, q - 1), turn_pic(start, end, cw),
                  read=f'The gray arrow turns to the red arrow. The orange arrow shows the way: {way}. Circle the size of the turn.',
                  mistakes=('quarter turn: looked only at where the arrow ends. Follow the orange arrow: it goes the long way round.'
                            if q == 3 else 'Mixed up quarter and half: a half turn faces the opposite way.'),
                  say='Follow the orange arrow from the gray arrow to the red arrow. Count the quarters.',
                  stuck='Stand up and face the gray arrow. Turn the way of the orange arrow, one quarter at a time. Reteach: angles as turns.',
                  ell='Turn your body and say "quarter turn", "half turn". Student copies and says the words.',
                  tier2='Put a pencil on the gray arrow. Turn it one quarter at a time to the red arrow. Count.',
                  calc=dict(),
                  steps=[S('Start at the gray arrow.', UPW[start]), S(f'Turn {way}. Count the quarters.', ' → '.join(UPW[D.DIRS[(i0 + (j if cw else -j)) % 4]] for j in range(q + 1))),
                         S(f'{q} quarter{"s" if q > 1 else ""}: a {TURN[q]}.', TURN[q])])
    if r < .75:
        nm = rng.choice(NAMES)
        start = rng.choice(D.DIRS); q = rng.choice([1, 2, 3]); cw = rng.random() < .6
        i0 = D.DIRS.index(start)
        right = D.DIRS[(i0 + (q if cw else -q)) % 4]
        wrong = []
        for d in (D.DIRS[(i0 + (-q if cw else q)) % 4], D.DIRS[(i0 + 1) % 4], D.DIRS[(i0 - 1) % 4], start):
            if d != right and d not in wrong: wrong.append(d)
        opts = sorted([right] + wrong[:2], key=D.DIRS.index)
        way = 'clockwise' if cw else 'counterclockwise'
        return mk('turnangle', grade, level, f'Face {WORD[start]}. Make a {TURN[q]} {way}.',
                  circle([D.compass(o, 200, 200) for o in opts], opts.index(right)), '', focus=False,
                  read=f'{nm} faces {WORD[start]}. {nm} makes a {TURN[q]} {way}. Circle where {nm} faces now.',
                  mistakes=f'{WORD[wrong[0]]}: turned the wrong way. Clockwise is the way the clock hands go.' if q != 2
                  else f'East or west: made a quarter turn, not a half turn.',
                  say=f'Start at {WORD[start]}. Turn {way}, one quarter at a time: {q}.',
                  stuck='Stand up and face the N sign in the room. Turn with the student, one quarter at a time. Reteach: angles as turns.',
                  ell='Act it out: point, turn your body, say "quarter turn", "clockwise".',
                  tier2='Put a pencil on the compass. Turn it one quarter at a time.',
                  calc=dict(start=start, q=q, cw=cw), min_h=COMPASS_MM,
                  steps=[S(f'Start facing {WORD[start]}.', start), S(f'Turn {way}, {q} quarter{"s" if q > 1 else ""}.',
                                                                    ' → '.join(D.DIRS[(i0 + (j if cw else -j)) % 4] for j in range(q + 1))),
                         S(f'You face {WORD[right]} now.', right)])
    h0 = rng.choice([12, 12, 3, 6, 9])
    q = rng.choice([1, 2, 3])
    h1 = (h0 + 3 * q - 1) % 12 + 1
    return mk('turnangle', grade, level, f'The minute hand turns clockwise from {h0} to {h1}. Circle the turn.', choice(opts3, q - 1),
              mistakes=f'{TURN[4 - q] if q != 2 else "quarter turn"}: counted the wrong way round, or counted the numbers, not the quarters.',
              say='A quarter turn of the minute hand is 3 numbers: 12 to 3, 3 to 6, 6 to 9, 9 to 12.',
              stuck='Draw a clock face. Put a pencil on the start number and turn it clockwise to the end number. Reteach: angles as turns.',
              ell='Point at 12, 3, 6, 9 and say "a quarter, a half, three quarters".',
              tier2='Count the jumps of 3 numbers on a clock face.',
              calc=dict(h0=h0, h1=h1),
              steps=[S('One quarter turn is 3 numbers on the clock.', '3'), S(f'Count from {h0} to {h1} clockwise.', f'{3 * q} numbers'),
                     S(f'{3 * q} ÷ 3 = {q} quarters: a {TURN[q]}.', TURN[q])])


UPW = {'N': 'up', 'E': 'right', 'S': 'down', 'W': 'left'}


def _kind(d): return 'acute' if d < 89.5 else 'obtuse' if d > 90.5 else 'right'


def anglename(grade, level, rng):
    sup = level == 'Support'
    if sup or rng.random() < .65:
        want = rng.choice(['acute', 'right', 'obtuse'])
        deg = {'acute': rng.randint(30, 60) if sup else rng.randint(25, 75), 'right': 90,
               'obtuse': rng.randint(120, 150) if sup else rng.randint(105, 160)}[want]
        rot = 0 if sup else rng.randint(0, 80)
        L = (1, 1) if sup else rng.choice([(1, 1), (1, .6), (.6, 1)])
        pic = D.angle(deg, rot, 220, 170, L=L, checker=sup)
        return mk('anglename', grade, level, 'Circle the name of the angle.', choice(['acute', 'right', 'obtuse'], ['acute', 'right', 'obtuse'].index(want)), pic,
                  mistakes={'acute': 'obtuse: mixed up the words. Acute is less than a right angle.',
                            'right': 'acute or obtuse: a turned right angle is still a right angle.',
                            'obtuse': 'acute: mixed up the words. Obtuse is greater than a right angle.'}[want],
                  say='Compare the angle with a right angle (a square corner). Less: acute. Greater: obtuse.',
                  stuck='Put a paper corner on the angle. Inside the corner: acute. It fits: right. Outside: obtuse. Reteach: identify angles.',
                  ell='Show with your arms: a small angle "acute", a square corner "right", a wide angle "obtuse".',
                  tier2='Look at the dashed square corner: does the line go inside it, on it or outside it?' if sup else 'Use a paper corner as a right-angle checker.',
                  calc=dict(),
                  steps=[S('Put a right angle on the angle.', '90°'), S({'acute': 'It is less than a right angle.', 'right': 'It fits the square corner.',
                                                                      'obtuse': 'It is greater than a right angle.'}[want], ''), S(f'It is {"an" if want != "right" else "a"} {want} angle.', want)])
    k = rng.choice(['house', 'trapezoid', 'parallelogram', 'right trapezoid', 'hexagon', 'pentagon'])
    pts = POLY.get(k) or QUAD[k]
    P, _, _ = D.fit(pts, 100, 100, 0)
    kinds = [_kind(a) for a in _corner_angles(P)]
    want = rng.choice(sorted({x for x in kinds}))
    n = kinds.count(want)
    pic = mshape(pts, 260, 200, fill=rng.choice(D.FILLS), rot=rng.choice([0, 0, 10, -12]), ticks=False, ra=True)
    return mk('anglename', grade, level, f'How many {want} angles does the shape have?', digits(n), pic,
              mistakes=f'{len(kinds)}: counted every corner. Check each one with a right angle.',
              say=f'Check each corner with a right angle. Count the {want} ones.',
              stuck=f'Put a paper corner in each corner of the shape. Mark the {want} ones. Reteach: identify angles.',
              ell=f'Say "{want}" and point to one. Student taps each corner and says acute, right or obtuse.',
              tier2=f'Write a, r or o in each corner, then count the {want[0]}.',
              calc=dict(want=want),
              steps=[S('Check each corner with a right angle.', f'{len(kinds)} corners'), S(f'Mark the {want} angles.', ''),
                     S(f'The shape has {n} {want} angle{"s" if n != 1 else ""}.', n)])


def anglecompare(grade, level, rng):
    sup = level == 'Support'
    big = rng.random() < .5
    if sup:
        a = rng.randint(30, 60); b = rng.randint(115, 150)
        degs = shuffled(rng, [a, b]); lens = [(1, 1)] * 2; rots = [0, 0]
        word = 'greater' if big else 'smaller'
    else:
        while True:
            degs = [rng.randint(25, 160) for _ in range(3)]
            s = sorted(degs)
            if s[1] - s[0] >= 18 and s[2] - s[1] >= 18 and not any(80 <= d <= 100 and d != 90 for d in degs): break
        tgt = max(degs) if big else min(degs)
        trap = rng.random() < .6                       # the classic mistake: the target has the shortest lines
        if trap and big: lens = [(.5, .55) if d == tgt else (1, 1) for d in degs]
        elif trap: lens = [(1, 1) if d == tgt else (.55, .55) for d in degs]
        else: lens = [(1, 1)] * 3
        rots = [rng.randint(0, 50) for _ in degs]
        word = 'greatest' if big else 'smallest'
    tgt = max(degs) if big else min(degs)
    opts = [D.angle(d, r, 200, 170, L=l) for d, r, l in zip(degs, rots, lens)]
    return mk('anglecompare', grade, level, f'Circle the {word} angle.', circle(opts, degs.index(tgt)), '', focus=False,
              mistakes='Picked the angle with the longest lines. The length of the lines does not change the angle.' if not sup
              else 'Mixed up greater and smaller. Look at the turn between the 2 lines.',
              say='An angle is the amount of turn between 2 lines. Look at the opening, not the length of the lines.',
              stuck='Copy each angle with 2 pencils or a paper fan. Lay them on top of each other. Reteach: compare and order angles.',
              ell=f'Open your arms a little and a lot: "small angle", "big angle". Say "{word}". Student points.',
              tier2='Put a paper corner on each angle: acute, right or obtuse first, then compare.',
              calc=dict(big=big),
              steps=[S('Look at the turn between the 2 lines.', ''), S('The length of the lines does not matter.', ''),
                     S(f'Circle the {word} angle.', word)])


# ================================================================ triangles, quadrilaterals, polygons
TRI = {'equilateral': [(4, 4, 4), (5, 5, 5), (6, 6, 6)], 'isosceles': [(6, 6, 4), (5, 5, 3), (4, 4, 6), (7, 7, 5), (5, 5, 8)],
       'scalene': [(4, 5, 6), (5, 6, 8), (3, 5, 6), (4, 6, 7), (3, 4, 5)]}
TRIDESC = {'equilateral': 'all 3 sides equal', 'isosceles': '2 sides equal', 'scalene': 'no sides equal'}


def triangles(grade, level, rng):
    sup = level == 'Support'
    names = ['equilateral', 'isosceles', 'scalene']
    r = rng.random()
    if sup or r < .4:
        want = rng.choice(names)
        a, b, c = rng.choice([s for s in TRI[want] if max(s) <= 6] if sup else TRI[want])
        pts = tri_sides(a, b, c)
        if not sup and rng.random() < .5: pts = [pts[1], pts[2], pts[0]]          # an equal pair not always the legs
        sides = [c, a, b] if pts[0] == (0, 0) else [a, b, c]
        lab = [f'{s} cm' for s in sides] if sup or rng.random() < .5 else None
        pic = mshape(pts, 280, 220, fill=rng.choice(D.FILLS), rot=0 if sup else rng.choice([0, 15, -20, 180]), ticks=lab is None, ra=False, labels=lab, fs=24)
        return mk('triangles', grade, level, 'Circle the name of the triangle.', choice(names, names.index(want)), pic,
                  mistakes=('isosceles: an equilateral triangle has all 3 sides equal.' if want == 'equilateral' else
                            'scalene or equilateral: count the equal sides again.' if want == 'isosceles' else 'isosceles: no 2 sides are equal here.'),
                  say='Count the equal sides. 3 equal: equilateral. 2 equal: isosceles. None: scalene.',
                  stuck='Measure or compare the sides with a strip of paper. Mark the equal ones. Reteach: triangles.',
                  ell='Point and say: "equal sides". Use the frame: "It has ___ equal sides, so it is ___."',
                  tier2='Color the equal sides the same color, then count.',
                  calc=dict(),
                  steps=[S('Look at the side lengths or the marks.', ', '.join(lab) if lab else 'marks'),
                         S('Count the equal sides.', {'equilateral': 3, 'isosceles': 2, 'scalene': 0}[want]),
                         S(f'{TRIDESC[want].capitalize()}: {want}.', want)])
    if r < .65:
        want = rng.choice(names)
        s = list(rng.choice(TRI[want])); rng.shuffle(s)
        return mk('triangles', grade, level, f'A triangle has sides of {s[0]} cm, {s[1]} cm and {s[2]} cm. What type is it?',
                  choice(names, names.index(want)),
                  mistakes='Named it by the biggest number, not by the equal sides.',
                  say='Find the equal side lengths. Count them.',
                  stuck='Draw the triangle roughly. Write the lengths on it. Circle the equal ones. Reteach: triangles.',
                  ell='Read each length with the student. Say "the same" for equal lengths.',
                  tier2='Underline the lengths that are the same.',
                  calc=dict(sides=s),
                  steps=[S('Look at the 3 lengths.', ', '.join(f'{x} cm' for x in s)), S('Count the equal lengths.', {'equilateral': 3, 'isosceles': 2, 'scalene': 0}[want]),
                         S(f'{TRIDESC[want].capitalize()}: {want}.', want)])
    legs = rng.choice([(1.6, 1.2), (1.2, 1.6), (1.8, 1.0)])
    kinds = ['right', 'acute', 'obtuse']
    shapes = {'right': [(0, 0), (legs[0], 0), (0, legs[1])], 'acute': tri_sides(1.6, 1.6, 1.3),
              'obtuse': [(0, 0), (2.0, 0), (2.5, 0.9)]}
    ks = shuffled(rng, kinds)
    fill = rng.choice(D.FILLS)
    opts = [mshape(shapes[k], 200, 170, fill=fill, rot=rng.choice([0, 20, -25, 90]), ticks=False, ra=False, pad=14) for k in ks]
    return mk('triangles', grade, level, 'Circle the right triangle.', circle(opts, ks.index('right')), '', focus=False,
              mistakes='A triangle with a corner close to a square corner: check it with a right angle.',
              say='A right triangle has one right angle: a square corner.',
              stuck='Put a paper corner in each corner of each triangle. Reteach: triangles and right angles.',
              ell='Show a square corner (a book). Say "right angle". Student finds one.',
              tier2='Use a paper corner as a checker on every corner.',
              calc=dict(),
              steps=[S('Check each corner with a right angle.', ''), S('Find the triangle with a square corner.', ''), S('Circle the right triangle.', '')])


def quads(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if sup and r < .35:
        others = [rng.choice(['triangle', 'thin triangle']), rng.choice(['pentagon', 'house', 'hexagon'])]
        q = rng.choice(['kite', 'trapezoid', 'parallelogram', 'right trapezoid'])
        ks = shuffled(rng, [q] + others)
        fill = rng.choice(D.FILLS)
        opts = [mshape(QUAD.get(k) or POLY[k], 200, 170, fill=fill, ticks=False, ra=False, pad=14) for k in ks]
        return mk('quads', grade, level, 'Circle the quadrilateral.', circle(opts, ks.index(q)), '', focus=False,
                  mistakes='Picked a shape that looks like a square. A quadrilateral is any shape with 4 straight sides.',
                  say='A quadrilateral has 4 straight sides and 4 vertices. Count the sides.',
                  stuck='Number the sides of each shape with a pencil. Reteach: quadrilaterals.',
                  ell='Say "quad" means 4. Hold up 4 fingers. Student counts the sides.',
                  tier2='Trace each side with a finger and count.',
                  calc=dict(),
                  steps=[S('A quadrilateral has 4 sides.', 4), S('Count the sides of each shape.', ''), S('Circle the shape with 4 sides.', '')])
    if not sup and r < .3:
        k = rng.choice(['parallelogram', 'trapezoid', 'kite', 'rectangle', 'rhombus', 'right trapezoid'])
        n = {'parallelogram': 2, 'trapezoid': 1, 'kite': 0, 'rectangle': 2, 'rhombus': 2, 'right trapezoid': 1}[k]
        pic = mshape(QUAD[k], 270, 200, fill=rng.choice(D.FILLS), rot=rng.choice([0, 0, 12, -15]), ticks=False, ra=False, par=False)
        return mk('quads', grade, level, 'How many pairs of parallel sides?', digits(n), pic,
                  mistakes='Counted the sides, not the pairs. A pair is 2 sides.' if n else 'Counted 2 sides that nearly match: they would meet if they were longer.',
                  say='Parallel sides go the same way and never meet. Find each pair.',
                  stuck='Lay 2 pencils on 2 opposite sides. Slide one: does the gap stay the same? Reteach: quadrilaterals.',
                  ell='Show parallel with 2 arms (like train tracks). Student points to the sides.',
                  tier2='Color each pair of parallel sides with one color.',
                  calc=dict(),
                  steps=[S('Look at each pair of opposite sides.', ''), S('Do they go the same way and never meet?', ''),
                         S(f'{n} pair{"s" if n != 1 else ""} of parallel sides.', n)])
    k = rng.choice(['square', 'rectangle', 'rhombus', 'tall rectangle'] if sup else list(QUAD))
    want = QNAME.get(k, k)
    names = shuffled(rng, [want] + QCONF[want])
    pic = mshape(QUAD[k], 270, 200, fill=rng.choice(D.FILLS), rot=0 if sup else rng.choice([0, 0, 15, -20]),
                 par=want in ('parallelogram', 'trapezoid'))
    return mk('quads', grade, level, 'Circle the best name for the shape.', choice(names, names.index(want)), pic,
              mistakes={'square': 'rectangle or rhombus: a square is both, but it has 4 equal sides AND 4 right angles.',
                        'rectangle': 'square: the sides are not all equal.', 'rhombus': 'square: a rhombus has no right angles.',
                        'parallelogram': 'rectangle: there are no right angles.', 'trapezoid': 'parallelogram: only 1 pair of sides is parallel.',
                        'kite': 'rhombus: only the sides next to each other are equal.'}[want],
              say='Check the marks: equal sides (ticks), right angles (squares), parallel sides (arrows). Then name it.',
              stuck='Make the shape on a geoboard or with straws. Check the sides and corners. Reteach: quadrilaterals.',
              ell=f'Use the frame: "This is a {want} because it has ___."', tier2='Use the marks: count the ticks and the square corners.',
              calc=dict(),
              steps=[S('Count the equal sides (ticks).', ''), S('Look for right angles and parallel sides.', ''), S(f'It is a {want}.', want)])


def polygons(grade, level, rng):
    sup = level == 'Support'
    r = rng.random()
    if sup or r < .35:
        k = rng.choice(['triangle', 'square', 'pentagon', 'hexagon', 'house', 'trapezoid'] if sup else
                       ['pentagon', 'hexagon', 'octagon', 'house', 'arrow pentagon', 'L hexagon', 'tall hexagon', 'kite', 'thin triangle'])
        n = len(POLY[k])
        want = PNAME[n]
        pool = ['triangle', 'quadrilateral', 'pentagon', 'hexagon'] + ([] if sup else ['octagon'])
        near = sorted(pool, key=lambda x: abs(pool.index(x) - pool.index(want)))
        names = shuffled(rng, near[:3])
        pic = mshape(POLY[k], 260, 200, fill=rng.choice(D.FILLS), rot=0 if sup else rng.choice([0, 10, -15]), ticks=False, ra=False)
        return mk('polygons', grade, level, 'Count the sides. Circle the name.', choice(names, names.index(want)), pic,
                  mistakes=f'Counted a side twice or missed one. A {want} has {n} sides.',
                  say='Count the straight sides. Mark the first one so you know where you started.',
                  stuck='Number the sides with a pencil. Reteach: polygons.',
                  ell=f'Say the names with the numbers: "tri 3, quad 4, penta 5, hexa 6, octa 8".',
                  tier2='Make a tally mark for each side.',
                  calc=dict(),
                  steps=[S('Mark one side. Count round the shape.', f'1 … {n}'), S(f'{n} sides.', n), S(f'It is a {want}.', want)])
    if r < .7:
        k = rng.choice(['triangle', 'square', 'pentagon', 'hexagon', 'octagon', 'rhombus', 'rectangle', 'L hexagon', 'house'])
        reg = k in REGULAR
        pic = mshape(POLY[k], 260, 200, fill=rng.choice(D.FILLS), rot=rng.choice([0, 0, 20]), ticks=True, ra=True)
        return mk('polygons', grade, level, 'Is this polygon regular?', choice(['Yes', 'No'], 0 if reg else 1), pic,
                  mistakes=('Yes: the sides are all equal, but the angles are not.' if k == 'rhombus' else
                            'Yes: the angles are all equal, but the sides are not.' if k == 'rectangle' else
                            'No: a regular polygon can be turned. Check the sides and the angles.' if reg else 'Yes: check every side and every angle.'),
                  say='Regular: ALL the sides are equal AND all the angles are equal.',
                  stuck='Check the tick marks on every side, then compare the corners. Reteach: polygons.',
                  ell='Say "regular: same sides, same angles". Student points to the marks.',
                  tier2='Check 2 things: the sides (ticks), then the corners.',
                  calc=dict(),
                  steps=[S('Are all the sides equal?', ''), S('Are all the angles equal?', ''), S('Both yes: regular.', 'Yes' if reg else 'No')])
    k = rng.choice(['triangle', 'square', 'pentagon', 'hexagon', 'octagon'])
    s = rng.randint(3, 9)
    n = {'triangle': 3, 'square': 4, 'pentagon': 5, 'hexagon': 6, 'octagon': 8}[k]
    what = 'A square' if k == 'square' else f'A regular {k}'
    return mk('polygons', grade, level, f'{what} has sides of {s} cm. What is the perimeter?', digits(n * s, 'cm'),
              mistakes=f'{s * (n - 1)} or {s * (n + 1)}: used the wrong number of sides. {n + s}: added, did not multiply.',
              say=f'Perimeter is the distance all the way round. A {k} has {n} equal sides.',
              stuck=f'Draw the {k}. Write {s} on every side. Add them. Reteach: polygons and perimeter.',
              ell='Say "perimeter: all the way round". Trace round a book with a finger.',
              tier2=f'Write {s} cm {n} times and add, or use {n} × {s}.',
              calc=dict(kind=k, side=s),
              steps=[S(f'A {k} has {n} sides.', n), S(f'Every side is {s} cm.', f'{s} cm'), S(f'{n} × {s} = {n * s}.', f'{n * s} cm')])


# ================================================================ symmetry
def symline(grade, level, rng):
    sup = level == 'Support'
    if sup or rng.random() < .55:
        k = rng.choice(['isosceles triangle', 'rectangle', 'house', 'kite', 'square'] if sup else list(SYMS))
        pts, right, wrong = SYMS[k]
        yes = bool(right) and rng.random() < .5
        if yes:
            ang, off = rng.choice([a for a in right if a in (0, 90)] if sup else right), 0
        else:
            ang, off = rng.choice(([w for w in wrong if w[0] in (0, 90)] if sup else wrong) or wrong)
        pic = shape_line(pts, ang, off, 240, 200, fill=rng.choice(D.FILLS))
        return mk('symline', grade, level, 'Is the dashed line a line of symmetry?', choice(['Yes', 'No'], 0 if yes else 1), pic,
                  mistakes=('No: the halves match when you fold on it.' if yes else
                            'Yes: the line cuts the shape in 2 parts, but they do not match when you fold.'),
                  say='Fold on the dashed line. Do the 2 halves match exactly?',
                  stuck='Trace the shape, cut it out and fold it on the line. Or use a mirror on the line. Reteach: lines of symmetry.',
                  ell='Say "match" and "fold". Fold a paper with the student.',
                  tier2='Put a mirror on the dashed line. Does the shape look the same?',
                  calc=dict(),
                  steps=[S('Imagine folding on the dashed line.', ''), S('Do the 2 halves match exactly?', 'Yes' if yes else 'No'),
                         S('Yes, it is a line of symmetry.' if yes else 'No, it is not a line of symmetry.', 'Yes' if yes else 'No')])
    k = rng.choice(['square', 'rectangle', 'isosceles triangle', 'triangle', 'pentagon', 'hexagon', 'kite', 'parallelogram', 'rhombus'])
    pts, right, wrong = SYMS[k]
    n = len(right)
    pic = mshape(pts, 240, 200, fill=rng.choice(D.FILLS), ticks=True, ra=True, pad=18)
    return mk('symline', grade, level, 'How many lines of symmetry does the shape have?', digits(n), pic,
              mistakes={'square': '2: forgot the 2 diagonal lines.', 'rectangle': '4: the diagonals of a rectangle are not lines of symmetry.',
                        'parallelogram': '2: the halves do not match when you fold, so it has 0.', 'rhombus': '4: only the 2 lines through the corners work.'}.get(k, f'{n - 1}: missed a line.'),
              say='Try every fold: across, up and down, and corner to corner. Count the folds where the halves match.',
              stuck='Cut out the shape and fold it every way. Draw each fold line that works. Reteach: lines of symmetry.',
              ell='Say "line of symmetry: a fold line". Student draws each one.',
              tier2='Use a mirror. Turn it slowly round the shape.',
              calc=dict(kind=k),
              steps=[S('Try a vertical and a horizontal fold.', ''), S('Try the diagonal folds.', ''), S(f'{n} lines of symmetry.', n)])


def symfigure(grade, level, rng):
    """Circle the pattern that is symmetric about the red dashed line: the reflection, a slid copy (not flipped), a
    reflection that is one square out."""
    sup = level == 'Support'
    axis = 'v' if sup or rng.random() < .6 else 'h'
    cols, rows = (6, 4) if sup else (8, 5)
    if axis == 'h': cols, rows = (5, 6) if not sup else (4, 6)
    half = (cols // 2, rows) if axis == 'v' else (cols, rows // 2)
    refl = (lambda c, r: (cols - 1 - c, r)) if axis == 'v' else (lambda c, r: (c, rows - 1 - r))
    slide = (lambda c, r: (c + cols // 2, r)) if axis == 'v' else (lambda c, r: (c, r + rows // 2))
    while True:
        k = rng.randint(2, 3) if sup else rng.randint(4, 5)
        side = set()
        while len(side) < k:
            side.add((rng.randrange(half[0]), rng.randrange(half[1])))
        good = side | {refl(*p) for p in side}
        slid = side | {slide(*p) for p in side}
        mov = sorted(side)[rng.randrange(len(side))]
        off = refl(*mov)
        shift = [(off[0] + d[0], off[1] + d[1]) for d in ((0, 1), (0, -1), (1, 0), (-1, 0))]
        shift = [q for q in shift if 0 <= q[0] < cols and 0 <= q[1] < rows and q not in side and refl(*q) not in side and q not in good]
        if not shift: continue
        near = (good - {off}) | {shift[0]}
        cand = [good, slid, near] if not sup else [good, slid]
        sym = lambda cs: all(refl(*p) in cs for p in cs)
        if not sym(slid) and not sym(near) and len({frozenset(c) for c in cand}) == len(cand): break
    order = shuffled(rng, range(len(cand)))
    opts = [sym_grid(cols, rows, cand[i], axis, 200, 160) for i in order]
    return mk('symfigure', grade, level, 'Circle the pattern that is symmetric.', circle(opts, order.index(0)), '', focus=False,
              read='The red dashed line is the mirror line. Circle the pattern that is symmetric about it.',
              mistakes='The slid copy: it is moved across, not flipped. A reflection is the same distance from the line on the other side.',
              say='Each square has a partner on the other side of the mirror line, the same number of squares away.',
              stuck='Put a mirror on the red line. Count each square to the line, then count the same on the other side. Reteach: complete a symmetric figure.',
              ell='Say "the same distance". Point to a square, count to the line, count the same on the other side.',
              tier2='Fold the paper on the red line and hold it to the window.',
              calc=dict(axis=axis),
              steps=[S('Pick a shaded square. Count the squares to the mirror line.', ''), S('Its partner is the same number of squares on the other side.', ''),
                     S('Circle the pattern where every square has its partner.', '')])


# ================================================================ coordinates
MARKS = {'star': 'star', 'tri': 'triangle', 'sq': 'square'}


def _far(p, q):
    return max(abs(p[0] - q[0]), abs(p[1] - q[1])) >= 2         # 2 squares apart, so the labels do not touch


def _pts_distinct(rng, n, k, lo=0, avoid=()):
    out = []
    while len(out) < k:
        p = (rng.randint(lo, n), rng.randint(lo, n))
        if all(_far(p, q) for q in out + list(avoid)): out.append(p)
    return out


def _pair_opts(rng, p, n, extra=()):
    """3 coordinate pairs: the right one, the numbers swapped, one more (one square out)."""
    x, y = p
    opts = [p, (y, x)]
    for q in list(extra) + [(x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1)]:
        if q not in opts and 0 <= q[0] <= n and 0 <= q[1] <= n: opts.append(q); break
    return shuffled(rng, opts[:3])


def coordread(grade, level, rng):
    sup = level == 'Support'
    n = 5 if sup else 7
    if sup or rng.random() < .7:
        while True:
            p = (rng.randint(1, n), rng.randint(1, n))
            if p[0] != p[1]: break
        marks = ['star'] if sup else shuffled(rng, ['star', 'tri', 'sq'])
        others = _pts_distinct(rng, n, len(marks) - 1, 1, avoid=(p, (p[1], p[0])))
        pts = [(p[0], p[1], 'X', marks[0])] + [(q[0], q[1], '', m) for q, m in zip(others, marks[1:])]
        opts = _pair_opts(rng, p, n)
        pic = grid(n, pts, W=250 if not sup else 230, H=250 if not sup else 230, fs=22 if not sup else 24, guides=[p] if sup else ())
        what = MARKS[marks[0]]
        return mk('coordread', grade, level, f'Circle the coordinates of the {what}.', choice([xy(o) for o in opts], opts.index(p)), pic,
                  mistakes=f'{xy((p[1], p[0]))}: read up first, then across. Across first, then up.',
                  say='Across first, then up. The first number is on the blue line, the second on the red line.',
                  stuck='Put a finger on 0. Walk along the bottom to the shape, then up. Reteach: describe position using coordinates.',
                  ell='Say "across, then up" with your hand. Use the frame: "The star is at ( ___ , ___ )."',
                  tier2='Follow the dashed lines to the numbers.' if sup else 'Draw a line down and a line across from the shape to the numbers.',
                  calc=dict(),
                  steps=[S('Go across to the shape. Read the blue number.', p[0]), S('Go up to the shape. Read the red number.', p[1]),
                         S(f'The {what} is at {xy(p)}.', xy(p))])
    p = (rng.randint(1, n), rng.randint(1, n))
    q = _pts_distinct(rng, n, 1, 1, avoid=(p,))[0]
    which = rng.choice(['x', 'y'])
    v = p[0] if which == 'x' else p[1]
    pic = grid(n, [(p[0], p[1], 'A', 'dot'), (q[0], q[1], 'B', 'dot')])
    return mk('coordread', grade, level, f'What is the {which}-coordinate of A?', digits(v), pic,
              mistakes=f'{p[1] if which == "x" else p[0]}: gave the other coordinate. x goes across, y goes up.' if p[0] != p[1] else 'Read the coordinate of B.',
              say='The x-coordinate is how far across (the first number). The y-coordinate is how far up (the second number).',
              stuck='Write A as ( ___ , ___ ) first. Then point to the number asked for. Reteach: describe position using coordinates.',
              ell='Point: "x: across", "y: up".', tier2='Write both coordinates, then circle the one asked for.',
              calc=dict(which=which),
              steps=[S('Find A.', ''), S('A is at', xy(p)), S(f'The {which}-coordinate is {"the first" if which == "x" else "the second"} number.', v)])


def coordplot(grade, level, rng):
    sup = level == 'Support'
    n = 5 if sup else 7
    while True:
        p = (rng.randint(1, n), rng.randint(1, n))
        if abs(p[0] - p[1]) >= 2: break
    sw = (p[1], p[0])
    third = _pts_distinct(rng, n, 1, 1, avoid=(p, sw))[0]
    pts = shuffled(rng, [p, sw, third])
    labs = ['P', 'Q', 'R']
    want = labs[pts.index(p)]
    pic = grid(n, [(q[0], q[1], labs[i], 'dot') for i, q in enumerate(pts)], W=250 if not sup else 230, H=250 if not sup else 230,
               fs=22 if not sup else 24)
    return mk('coordplot', grade, level, f'Which point is at {xy(p)}? Circle it.', circle(labs, labs.index(want)), pic,
              mistakes=f'{labs[pts.index(sw)]}: went up {p[0]} first, then across {p[1]}. Across first, then up.',
              say=f'Start at 0. Go across {p[0]}, then up {p[1]}.',
              stuck='Put a finger on 0. Walk across the blue numbers, then up the red numbers. Reteach: plot coordinates.',
              ell='Say "across, then up" with your hand. Student walks a finger on the grid.',
              tier2='Draw an arrow across, then an arrow up, with a pencil.',
              calc=dict(p=list(p)),
              steps=[S(f'Go across to {p[0]}.', p[0]), S(f'Go up to {p[1]}.', p[1]), S(f'The point there is {want}.', want)])


def gridshape(grade, level, rng):
    sup = level == 'Support'
    n = 5 if sup else 7
    if sup:
        k = rng.choice(['triangle', 'rectangle', 'pentagon'])
        x0, y0 = rng.randint(0, 1), rng.randint(0, 1)
        P = {'triangle': [(x0, y0), (x0 + 4, y0), (x0 + 2, y0 + 3)], 'rectangle': [(x0, y0), (x0 + 4, y0), (x0 + 4, y0 + 2), (x0, y0 + 2)],
             'pentagon': [(x0, y0), (x0 + 4, y0), (x0 + 4, y0 + 2), (x0 + 2, y0 + 4), (x0, y0 + 2)]}[k]
        names = shuffled(rng, ['triangle', 'rectangle', 'pentagon'])
        pic = grid(n, [(x, y, '', 'dot') for x, y in P], polys=[(P, '#cfe3f6')], W=230, H=230, fs=24)
        return mk('gridshape', grade, level, 'Count the vertices. Circle the name.', choice(names, names.index(k)), pic,
                  mistakes='Counted the squares inside, not the vertices (the dots).',
                  say='A vertex is a corner. Count the dots at the corners.',
                  stuck='Put a counter on each corner and count. Reteach: draw 2D shapes on a grid.',
                  ell='Say "vertex: a corner". Student taps each dot and counts.',
                  tier2='Tick each corner as you count it.',
                  calc=dict(),
                  steps=[S('Count the vertices.', len(P)), S(f'{len(P)} vertices.', len(P)), S(f'It is a {k}.', k)])
    if rng.random() < .65:
        while True:
            x0, y0 = rng.randint(1, 3), rng.randint(1, 3)
            w, h = rng.randint(2, 4), rng.randint(2, 4)
            if x0 + w <= n and y0 + h <= n: break
        R = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
        miss = rng.randrange(4)
        ABC = [R[(miss + 1 + j) % 4] for j in range(3)]          # consecutive corners A, B, C; D is the missing one
        Dp = R[miss]
        wrong = [(ABC[0][0] + ABC[1][0] - ABC[2][0], ABC[0][1] + ABC[1][1] - ABC[2][1]), (Dp[1], Dp[0]),
                 (ABC[2][0] + ABC[1][0] - ABC[0][0], ABC[2][1] + ABC[1][1] - ABC[0][1])]
        opts = [Dp]
        for q in wrong:
            if q not in opts and 0 <= q[0] <= n and 0 <= q[1] <= n: opts.append(q)
        for q in [(Dp[0] + 1, Dp[1]), (Dp[0], Dp[1] + 1), (Dp[0] - 1, Dp[1])]:
            if len(opts) < 3 and q not in opts and 0 <= q[0] <= n and 0 <= q[1] <= n: opts.append(q)
        opts = shuffled(rng, opts[:3])
        pic = grid(n, [(p[0], p[1], 'ABC'[i], 'dot') for i, p in enumerate(ABC)], segs=[(ABC[0], ABC[1]), (ABC[1], ABC[2])])
        return mk('gridshape', grade, level, 'A, B and C are corners of a rectangle. Circle D.', choice([xy(o) for o in opts], opts.index(Dp)), pic,
                  read='A, B and C are 3 vertices of a rectangle. Circle the coordinates of the 4th vertex, D.',
                  mistakes=f'{xy((Dp[1], Dp[0]))}: the numbers swapped. Other wrong answers: a vertex that does not make right angles.',
                  say='A rectangle has opposite sides equal and 4 right angles. D lines up with A and with C.',
                  stuck='Draw the missing 2 sides with a ruler: across from one point, up from the other. Reteach: draw 2D shapes on a grid.',
                  ell='Say "across" and "up". Use the frame: "D is at ( ___ , ___ )."',
                  tier2='Plot each choice and join it. Which one makes a rectangle?',
                  calc=dict(),
                  steps=[S('D is opposite B.', ''), S('D lines up with A one way and with C the other way.', ''), S(f'D is at {xy(Dp)}.', xy(Dp))])
    k = rng.choice(['triangle', 'square', 'rectangle'])
    x0, y0 = rng.randint(0, 2), rng.randint(0, 2)
    if k == 'triangle':
        w = rng.choice([2, 4]); h = rng.randint(2, 4)
        P = [(x0, y0), (x0 + w, y0), (x0 + w // 2, y0 + h)]
    elif k == 'square':
        s = rng.randint(2, 4); P = [(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)]
    else:
        w, h = rng.choice([(4, 2), (2, 3), (4, 3), (3, 1)]); P = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
    txt = ', '.join(f'{"ABCD"[i]} {xy(p)}' for i, p in enumerate(P))
    names = ['triangle', 'square', 'rectangle']
    return mk('gridshape', grade, level, f'Join {txt} in order. What is the best name for the shape?', choice(names, names.index(k)),
              mistakes='square: 4 vertices, but the sides are not all the same length.' if k == 'rectangle'
              else 'rectangle: count the squares along each side. All 4 are equal.' if k == 'square' else 'Counted the numbers, not the vertices.',
              say='Plot each vertex: across, then up. Join them in order. Count the vertices and the squares along each side.',
              stuck='Plot the points on grid paper and join them with a ruler. Reteach: draw 2D shapes on a grid.',
              ell='Say "plot", "join", "vertex". Student points to each vertex.',
              tier2='Use grid paper. Plot one point at a time.',
              calc=dict(pts=[list(p) for p in P]),
              steps=[S('Plot each vertex: across, then up.', txt), S('Join them in order.', f'{len(P)} vertices'), S(f'It is a {k}.', k)])


DIRW = {'right': (1, 0), 'left': (-1, 0), 'up': (0, 1), 'down': (0, -1)}


def _move_words(dx, dy):
    out = []
    if dx: out.append(f'{abs(dx)} {"right" if dx > 0 else "left"}')
    if dy: out.append(f'{abs(dy)} {"up" if dy > 0 else "down"}')
    return ', '.join(out)


def translate(grade, level, rng):
    sup = level == 'Support'
    n = 5 if sup else 7
    while True:
        p = (rng.randint(0, n), rng.randint(0, n))
        if sup:
            d = rng.choice(['right', 'left', 'up', 'down']); k = rng.randint(1, 3)
            moves = [(k, d)]
        else:
            moves = [(rng.randint(1, 4), rng.choice(['right', 'left'])), (rng.randint(1, 4), rng.choice(['up', 'down']))]
        dx = sum(k * DIRW[d][0] for k, d in moves); dy = sum(k * DIRW[d][1] for k, d in moves)
        q = (p[0] + dx, p[1] + dy)
        if 0 <= q[0] <= n and 0 <= q[1] <= n and q[0] != q[1]: break
    wrong = [(p[0] + dy, p[1] + dx), (p[0] - dx, p[1] + dy) if dx else (p[0], p[1] - dy), (p[0] + dx, p[1] - dy), (q[1], q[0])]
    opts = [q]
    for w in wrong:
        if w not in opts and 0 <= w[0] <= n and 0 <= w[1] <= n: opts.append(w)
    for w in [(q[0] + 1, q[1]), (q[0], q[1] + 1), (q[0] - 1, q[1]), (q[0], q[1] - 1)]:
        if len(opts) < 3 and w not in opts and 0 <= w[0] <= n and 0 <= w[1] <= n: opts.append(w)
    opts = shuffled(rng, opts[:3])
    mv = ' and '.join(f'{k} square{"s" if k > 1 else ""} {d}' for k, d in moves)
    pic = grid(n, [(p[0], p[1], 'A', 'dot')], W=250 if not sup else 230, H=250 if not sup else 230, fs=22 if not sup else 24)
    return mk('translate', grade, level, f'Translate A {mv}.', choice([xy(o) for o in opts], opts.index(q)), pic,
              read=f'A is at {xy(p)}. Translate A {mv}. Circle the new coordinates.',
              mistakes='Changed the wrong number: left and right change the first number, up and down change the second.',
              say='Right: the first number gets bigger. Left: smaller. Up: the second number gets bigger. Down: smaller.',
              stuck='Put a counter on A. Slide it square by square, counting aloud. Then read where it is. Reteach: translate on a grid.',
              ell='Say "right", "left", "up", "down" with your hand. Student slides a counter.',
              tier2='Slide a counter on the grid, one square at a time.',
              calc=dict(moves=[[k, d] for k, d in moves]),
              steps=[S('A is at', xy(p))] + [S(f'Move {k} {d}.', f'{"x" if d in ("right", "left") else "y"} {"+" if d in ("right", "up") else "−"} {k}') for k, d in moves]
              + [S('The new point is at', xy(q))])


def transdesc(grade, level, rng):
    sup = level == 'Support'
    n = 5 if sup else 7
    shapes = not sup and rng.random() < .35
    while True:
        a = (rng.randint(0, n), rng.randint(0, n))
        if sup:
            if rng.random() < .5: b = (rng.randint(0, n), a[1])
            else: b = (a[0], rng.randint(0, n))
        else:
            b = (rng.randint(0, n), rng.randint(0, n))
            if a[0] == b[0] or a[1] == b[1]: continue
        if a == b or not _far(a, b): continue
        if shapes and (max(a[0], b[0]) > n - 2 or max(a[1], b[1]) > n - 2 or max(abs(b[0] - a[0]), abs(b[1] - a[1])) < 3): continue
        break
    dx, dy = b[0] - a[0], b[1] - a[1]
    right = _move_words(dx, dy)
    cands = [_move_words(-dx, -dy), _move_words(dy, dx) if (dx and dy) else _move_words(dy, dx) or _move_words(dx + 1, dy),
             _move_words(dx, -dy), _move_words(-dx, dy), _move_words(dx + (1 if dx >= 0 else -1), dy)]
    opts = [right]
    for c in cands:
        if c and c not in opts: opts.append(c)
    opts = shuffled(rng, opts[:3])
    if shapes:
        T = [(0, 0), (2, 0), (0, 2)]
        polys = [([(a[0] + x, a[1] + y) for x, y in T], '#9ecbe8'), ([(b[0] + x, b[1] + y) for x, y in T], '#fde08a')]
        pic = grid(n, [(a[0], a[1], 'A', 'dot'), (b[0], b[1], 'B', 'dot')], polys=polys)
        prompt = 'Describe the translation from A to B.'
    else:
        pic = grid(n, [(a[0], a[1], 'A', 'dot'), (b[0], b[1], 'B', 'dot')], W=250 if not sup else 230, H=250 if not sup else 230, fs=22 if not sup else 24)
        prompt = 'Describe the translation from A to B.'
    return mk('transdesc', grade, level, prompt, choice(opts, opts.index(right)), pic,
              read=('Describe the translation from triangle A to triangle B.' if shapes else prompt) + ' Count the squares across, then up or down.',
              mistakes='The opposite way: that is from B back to A. Or the up and across numbers swapped.',
              say='Start at A. Count the squares across to B (right or left), then up or down.' + (' Use the same corner on both shapes.' if shapes else ''),
              stuck='Put a counter on A and slide it to B, counting the squares. Reteach: describe translation on a grid.',
              ell='Use the frame: "___ squares right, ___ squares up."', tier2='Draw the arrows: one across, one up or down. Count the squares on each.',
              calc=dict(),
              steps=[S('Start at A.', xy(a)), S('Count across to B, then up or down.', f'{abs(dx)} across, {abs(dy)} up or down'), S(f'A to B: {right}.', right)])


# ================================================================ number lines to 10,000
def numline10k(grade, level, rng):
    sup = level == 'Support'
    if sup:
        lo, hi, t = rng.choice([(0, 10000, 10), (0, 1000, 10)])
        labels = [lo, (lo + hi) // 2, hi]
    else:
        lo, hi, t = rng.choice([(0, 10000, 10), (0, 5000, 10), (1000 * rng.randint(1, 8), None, 10), (1000 * rng.randint(0, 6), None, 4)])
        if hi is None: hi = lo + (1000 if t == 10 else 2000)
        labels = [lo, hi]
    step = (hi - lo) // t
    while True:
        k = rng.randint(1, t - 1)
        if not sup or k != t // 2: break
    v = lo + k * step
    pic = numline(lo, hi, t, labels, arrow=v)
    return mk('numline10k', grade, level, 'What number is the arrow pointing to?', digits(n_(v)), pic,
              mistakes=f'{n_(v - step)} or {n_(v + step)}: miscounted the marks. Counted in 1s or 10s: each mark is {n_(step)}.',
              say=f'Find what each mark is worth: {n_(hi - lo)} shared into {t} equal parts is {n_(step)}. Count on from {n_(lo)}.',
              stuck=f'Write the numbers under every mark, counting in {n_(step)}s from {n_(lo)}. Reteach: number line to 10,000.',
              ell=f'Count the marks aloud with the student: "{n_(lo)}, {n_(lo + step)}, {n_(lo + 2 * step)} …".',
              tier2=f'Count the jumps from {n_(lo)} to the arrow, saying the number at each mark.',
              calc=dict(step=step),
              steps=[S(f'{n_(hi - lo)} in {t} equal parts.', f'each mark is {n_(step)}'), S(f'Count {k} marks from {n_(lo)}.', f'{n_(lo)} + {k} × {n_(step)}'),
                     S(f'The arrow points to {n_(v)}.', n_(v))])


def estline10k(grade, level, rng):
    sup = level == 'Support'
    lo, hi = rng.choice([(0, 10000), (0, 1000)] if sup else [(0, 10000), (0, 10000), (1000 * rng.randint(1, 8), None), (0, 5000)])
    if hi is None: hi = lo + 1000
    span = hi - lo
    if rng.random() < (.4 if sup else .3):
        mid = lo + span // 2
        pic = numline(lo, hi, 2 if sup else 1, [lo, hi], half=True)
        return mk('estline10k', grade, level, 'What number is halfway?', digits(n_(mid)), pic,
                  mistakes=f'{n_(mid + span // 4)} or {n_(lo + span // 4)}: guessed. Halfway is the middle of the two end numbers.',
                  say=f'Halfway between {n_(lo)} and {n_(hi)}: {n_(span)} ÷ 2 = {n_(span // 2)} from {n_(lo)}.',
                  stuck=f'Count in {n_(span // 10)}s from {n_(lo)} to {n_(hi)} on your fingers. Stop at the 5th finger. Reteach: estimate on a number line.',
                  ell='Say "halfway: the middle". Fold a strip of paper in half.', tier2='Fold a paper strip in half to find the middle.',
                  calc=dict(),
                  steps=[S('The ends are', f'{n_(lo)} and {n_(hi)}'), S('Half of the gap.', f'{n_(span)} ÷ 2 = {n_(span // 2)}'),
                         S('Add it to the start.', f'{n_(lo)} + {n_(span // 2)} = {n_(mid)}')])
    unit = span // 100
    while True:
        v = lo + rng.randint(8, 92) * unit
        ws = [w for w in (lo + span + lo - v, v + span * 4 // 10, v - span * 4 // 10, v + span * 3 // 10, v - span * 3 // 10)
              if lo + span * 5 // 100 <= w <= hi - span * 5 // 100]
        opts = [v]
        for w in ws:
            w = round(w / unit) * unit
            if all(abs(w - o) >= span // 4 for o in opts): opts.append(w)
        if len(opts) >= 3: break
    opts = shuffled(rng, opts[:3])
    pic = numline(lo, hi, 2 if sup else 1, [lo, (lo + hi) // 2, hi] if sup else [lo, hi], arrow=v)
    return mk('estline10k', grade, level, 'Estimate the number at the arrow.', choice([n_(o) for o in opts], opts.index(v)), pic,
              read='Estimate the number the arrow is pointing to. Circle the best estimate.',
              mistakes='Picked a number on the wrong side of halfway. Find the middle first.',
              say=f'Find halfway first: {n_(lo + span // 2)}. Is the arrow before or after halfway? Near an end or near the middle?',
              stuck=f'Mark halfway, then the quarters. Which mark is the arrow close to? Reteach: estimate on a number line to 10,000.',
              ell='Say "halfway", "close to", "before", "after". Point with the student.', tier2='Fold a paper strip like the line to see halfway and quarters.',
              calc=dict(),
              steps=[S('Halfway is', n_(lo + span // 2)), S('The arrow is ' + ('before' if v < lo + span // 2 else 'after') + ' halfway.', ''),
                     S(f'The best estimate is {n_(v)}.', n_(v))])


FN = {'turnangle': turnangle, 'anglename': anglename, 'anglecompare': anglecompare, 'triangles': triangles, 'quads': quads,
      'polygons': polygons, 'symline': symline, 'symfigure': symfigure, 'coordread': coordread, 'coordplot': coordplot,
      'gridshape': gridshape, 'translate': translate, 'transdesc': transdesc, 'numline10k': numline10k, 'estline10k': estline10k}


def g3_review(domain, level, rng):
    """Long-term review on Grade 3 content (the G3 lessons' own skills)."""
    sk = {'shape2d': ['quads', 'polygons', 'triangles'], 'shape3d': None, 'position': ['coordread', 'translate', 'turnangle'],
          'symmetry': ['symline', 'symfigure']}[domain]
    if not sk: return None
    return FN[rng.choice(sk)]('G3', level, rng)


# ================================================================ solve: the answer again, from the picture
def _attr(el, name):
    m = re.search(rf'\b{name}="([^"]*)"', el)
    return m.group(1) if m else None


def _els(s, tag, cls):
    return [m.group(0) for m in re.finditer(rf'<{tag}\b[^>]*class="{cls}"[^>]*>', s or '')]


def _poly(s, cls='shp'):
    e = _els(s, 'polygon', cls)
    return [tuple(map(float, p.split(','))) for p in _attr(e[0], 'points').split()]


def _corner_angles(P):
    out, n = [], len(P)
    for i in range(n):
        a, b, c = P[i - 1], P[i], P[(i + 1) % n]
        u, v = (a[0] - b[0], a[1] - b[1]), (c[0] - b[0], c[1] - b[1])
        out.append(math.degrees(math.acos(max(-1, min(1, (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v)))))))
    return out


def _sides(P):
    return [math.hypot(P[(i + 1) % len(P)][0] - P[i][0], P[(i + 1) % len(P)][1] - P[i][1]) for i in range(len(P))]


def _same(xs, tol=.01):
    return max(xs) - min(xs) < tol * max(xs)


def _par_pairs(P):
    n = len(P)
    E = [(P[(i + 1) % n][0] - P[i][0], P[(i + 1) % n][1] - P[i][1]) for i in range(n)]
    par = lambda u, v: abs(u[0] * v[1] - u[1] * v[0]) < .01 * math.hypot(*u) * math.hypot(*v)
    return sum(par(E[i], E[j]) for i in range(n) for j in range(i + 1, n))


def _quad_name(P):
    L, A = _sides(P), _corner_angles(P)
    right = all(abs(a - 90) < 1 for a in A)
    eq = _same(L)
    if right and eq: return 'square'
    if right: return 'rectangle'
    if eq: return 'rhombus'
    pp = _par_pairs(P)
    if pp == 2: return 'parallelogram'
    if pp == 1: return 'trapezoid'
    if (_same([L[0], L[1]]) and _same([L[2], L[3]])) or (_same([L[1], L[2]]) and _same([L[3], L[0]])): return 'kite'
    return 'quadrilateral'


def _tri_name(P):
    L = sorted(_sides(P))
    eq = sum(abs(L[i] - L[j]) < .01 * L[2] for i in range(3) for j in range(i + 1, 3))
    return 'equilateral' if eq == 3 else 'isosceles' if eq == 1 else 'scalene'


def _ray_angle(s):
    (x1, y1, x2, y2), (u1, v1, u2, v2) = [tuple(float(_attr(e, k)) for k in ('x1', 'y1', 'x2', 'y2')) for e in _els(s, 'line', 'ray')]
    a, b = (x2 - x1, y2 - y1), (u2 - u1, v2 - v1)
    return math.degrees(math.acos((a[0] * b[0] + a[1] * b[1]) / (math.hypot(*a) * math.hypot(*b))))


def _reflects(P, A, B, tol=1.0):
    dx, dy = B[0] - A[0], B[1] - A[1]
    L2 = dx * dx + dy * dy
    def refl(p):
        t = ((p[0] - A[0]) * dx + (p[1] - A[1]) * dy) / L2
        fx, fy = A[0] + t * dx, A[1] + t * dy
        return (2 * fx - p[0], 2 * fy - p[1])
    return all(min(math.hypot(q[0] - r[0], q[1] - r[1]) for r in P) < tol for q in map(refl, P))


def _count_axes(P):
    """Lines of symmetry of polygon P: try every line through the middle of its corners and a corner or a side's middle."""
    n = len(P)
    c = (sum(p[0] for p in P) / n, sum(p[1] for p in P) / n)
    cand = list(P) + [((P[i][0] + P[(i + 1) % n][0]) / 2, (P[i][1] + P[(i + 1) % n][1]) / 2) for i in range(n)]
    found = []
    for q in cand:
        if math.hypot(q[0] - c[0], q[1] - c[1]) < 1e-6: continue
        ang = round(math.degrees(math.atan2(q[1] - c[1], q[0] - c[0]))) % 180
        if any(min(abs(ang - f), 180 - abs(ang - f)) < 2 for f in found): continue
        if _reflects(P, c, q): found.append(ang)
    return len(found)


def _grid_pts(s):
    ax = _els(s, 'line', 'xaxis')[0]
    ox, oy, u = float(_attr(ax, 'x1')), float(_attr(ax, 'y1')), float(_attr(ax, 'data-u'))
    out = []
    for e in _els(s, 'circle', 'pt'):
        out.append((_attr(e, 'data-l'), (round((float(_attr(e, 'cx')) - ox) / u), round((oy - float(_attr(e, 'cy'))) / u))))
    return out


def _pair(t):
    a, b = re.findall(r'\d+', t)
    return (int(a), int(b))


def _nl_value(s, which):
    """The number at an x on the line, from 2 labels (text.nlab) and their positions."""
    labs = [(float(_attr(e, 'x')), int(re.sub(r'\D', '', re.search(r'>([^<]*)<', s[s.index(e):]).group(1)))) for e in _els(s, 'text', 'nlab')]
    (xa, va), (xb, vb) = labs[0], labs[-1]
    x = float(_attr(_els(s, 'line', which)[0], 'x1'))
    return va + (x - xa) / (xb - xa) * (vb - va)


def solve(it):
    sk, c, a, pic = it['skill'], it['calc'], it['answer'], it.get('picture', '')
    opts = a.get('options', [])
    if sk == 'turnangle':
        if a['type'] == 'circle':
            dirs = ['N', 'E', 'S', 'W']
            end = dirs[(dirs.index(c['start']) + (c['q'] if c['cw'] else -c['q'])) % 4]
            return [_attr(_els(o, 'line', 'arrow')[0], 'data-face') for o in opts].index(end)
        if 'h0' in c:
            q = ((c['h1'] - c['h0']) % 12) // 3
        else:
            def dirn(cls):
                e = _els(pic, 'line', cls)[0]
                return math.degrees(math.atan2(-(float(_attr(e, 'y2')) - float(_attr(e, 'y1'))), float(_attr(e, 'x2')) - float(_attr(e, 'x1'))))
            d = (dirn('tstart') - dirn('tend')) % 360                     # clockwise degrees from start to end
            cw = re.search(r'A[\d.]+,[\d.]+ 0 [01] ([01])', _attr(_els(pic, 'path', 'tarc')[0], 'd')).group(1) == '1'
            q = round((d if cw else 360 - d) / 90) % 4
        return opts.index({1: 'quarter turn', 2: 'half turn', 3: 'three-quarter turn'}[q])
    if sk == 'anglename':
        if a['type'] == 'digits':
            return str(sum(_kind(x) == c['want'] for x in _corner_angles(_poly(pic))))
        return opts.index(_kind(_ray_angle(pic)))
    if sk == 'anglecompare':
        degs = [_ray_angle(o) for o in opts]
        return degs.index(max(degs) if c['big'] else min(degs))
    if sk == 'triangles':
        if a['type'] == 'circle':
            return [any(abs(x - 90) < 1 for x in _corner_angles(_poly(o))) for o in opts].index(True)
        if 'sides' in c:
            k = len(set(c['sides']))
            return opts.index({1: 'equilateral', 2: 'isosceles', 3: 'scalene'}[k])
        return opts.index(_tri_name(_poly(pic)))
    if sk == 'quads':
        if a['type'] == 'circle': return [len(_poly(o)) for o in opts].index(4)
        if a['type'] == 'digits': return str(_par_pairs(_poly(pic)))
        return opts.index(_quad_name(_poly(pic)))
    if sk == 'polygons':
        if a['type'] == 'digits':
            sides = {'triangle': 3, 'square': 4, 'pentagon': 5, 'hexagon': 6, 'octagon': 8}[c['kind']]
            return str(sides * c['side'])
        P = _poly(pic)
        if opts == ['Yes', 'No']:
            return 0 if _same(_sides(P)) and _same(_corner_angles(P)) else 1
        return opts.index({3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 8: 'octagon'}[len(P)])
    if sk == 'symline':
        P = _poly(pic)
        if a['type'] == 'digits': return str(_count_axes(P))
        x1, y1, x2, y2 = (float(_attr(_els(pic, 'line', 'mirror')[0], k)) for k in ('x1', 'y1', 'x2', 'y2'))
        return 0 if _reflects(P, (x1, y1), (x2, y2)) else 1
    if sk == 'symfigure':
        def ok(o):
            cells = [(float(_attr(e, 'x')) + float(_attr(e, 'width')) / 2, float(_attr(e, 'y')) + float(_attr(e, 'height')) / 2) for e in _els(o, 'rect', 'cell')]
            m = _els(o, 'line', 'mirror')[0]
            A, B = (float(_attr(m, 'x1')), float(_attr(m, 'y1'))), (float(_attr(m, 'x2')), float(_attr(m, 'y2')))
            return _reflects(cells, A, B)
        return [ok(o) for o in opts].index(True)
    if sk == 'coordread':
        P = dict(_grid_pts(pic))
        if a['type'] == 'digits':
            x, y = P['A']; return str(x if c['which'] == 'x' else y)
        return [_pair(o) for o in opts].index(P['X'])
    if sk == 'coordplot':
        at = {p: l for l, p in _grid_pts(pic)}
        return opts.index(at[tuple(c['p'])])
    if sk == 'gridshape':
        if a['type'] == 'choice' and 'pts' in c:
            P = [tuple(p) for p in c['pts']]
            if len(P) == 3: return opts.index('triangle')
            L = _sides(P)
            return opts.index('square' if _same(L) else 'rectangle')
        G = _grid_pts(pic)
        if 'A' in dict(G):
            A, B, C = (dict(G)[k] for k in 'ABC')
            Dp = (A[0] + C[0] - B[0], A[1] + C[1] - B[1])
            return [_pair(o) for o in opts].index(Dp)
        return opts.index({3: 'triangle', 4: 'rectangle', 5: 'pentagon'}[len(G)])
    if sk == 'translate':
        x, y = dict(_grid_pts(pic))['A']
        for k, d in c['moves']:
            x += k if d == 'right' else -k if d == 'left' else 0
            y += k if d == 'up' else -k if d == 'down' else 0
        return [_pair(o) for o in opts].index((x, y))
    if sk == 'transdesc':
        P = dict(_grid_pts(pic))
        dx, dy = P['B'][0] - P['A'][0], P['B'][1] - P['A'][1]
        words = ([f'{abs(dx)} ' + ('right' if dx > 0 else 'left')] if dx else []) + ([f'{abs(dy)} ' + ('up' if dy > 0 else 'down')] if dy else [])
        return opts.index(', '.join(words))
    if sk == 'numline10k':
        v = _nl_value(pic, 'nlarrow')
        return n_(int(round(v / c['step'])) * c['step'])
    if sk == 'estline10k':
        if a['type'] == 'digits':
            return n_(int(round(_nl_value(pic, 'half'))))
        v = _nl_value(pic, 'nlarrow')
        vals = [int(o.replace(',', '')) for o in opts]
        return min(range(len(vals)), key=lambda i: abs(vals[i] - v))
    raise KeyError(sk)
