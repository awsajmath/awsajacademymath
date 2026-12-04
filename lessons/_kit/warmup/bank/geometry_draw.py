"""Drawings for the Geometry bank (warmups-all): our own SVG, drawn the way the lessons draw them (2D shapes with a dark
outline and a light fill, 3D solids in an oblique view with hidden edges dashed, angles from 2 lines with an orange arc,
a compass with N, E, S, W, a centimeter ruler). Every picture is an SVG string with a viewBox and width/height.

Pictures that are choices of the same kind of thing (angles, pairs of lines, shapes, solids, tables) are drawn in a box
of ONE fixed size (cell W x H), so render.composite lays them out at one scale and they can be compared.
Elements the answer is read from carry a class, so bank.geometry.solve can recompute the answer from the picture:
  polygon.shp (a 2D shape's corners), polyline.open / path.curve (not polygons), line.ray (an angle's 2 lines, from the
  vertex), line.ln (a pair of lines), line.straw and circle.ball (a straw and clay ball model), polygon.cf (the front
  face of one cube), line.meas (the line to measure; data-u = units per cm, data-x0 = the ruler's 0), circle.obj and
  rect.top (the ball and the table top), line.mirror (a line of symmetry to check).
"""
import math

INK = '#222'
FONT = 'font-family="Andika, sans-serif"'
ORANGE = '#f28c28'
FILLS = ['#9ecbe8', '#fde08a', '#b7e1a9', '#f8cfca', '#d9c8f0', '#cfe3f6']
SOLID = {'blue': '#7fb3e6', 'green': '#8fd18a', 'yellow': '#f6d36b', 'red': '#f19a8f', 'purple': '#b9a3e3'}


def svg(w, h, body, extra=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}"{extra}>{body}</svg>'


def text(x, y, t, fs=24, bold=True, anchor='middle', fill=INK):
    return (f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{fs}"{" font-weight=\"700\"" if bold else ""} '
            f'text-anchor="{anchor}" fill="{fill}">{t}</text>')


def _pp(pts):
    return ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def fit(pts, W, H, pad):
    """Scale and center abstract points (y up) into a W x H box (y down). Returns (mapped points, scale, mapper)."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    w, h = (max(xs) - min(xs)) or 1, (max(ys) - min(ys)) or 1
    k = min((W - 2 * pad) / w, (H - 2 * pad) / h)
    ox = (W - w * k) / 2 - min(xs) * k
    oy = (H - h * k) / 2 + max(ys) * k
    m = lambda p: (ox + p[0] * k, oy - p[1] * k)
    return [m(p) for p in pts], k, m


# ---------------------------------------------------------------- 2D shapes
def reg(n, rot=0.0):
    """A regular n-gon (unit circle), one side at the bottom when rot = 0."""
    a0 = -90 + 180 / n + rot
    return [(math.cos(math.radians(a0 + 360 * i / n)), math.sin(math.radians(a0 + 360 * i / n))) for i in range(n)]


SHAPES = {   # abstract corners, y up
    'triangle': reg(3), 'square': [(0, 0), (1, 0), (1, 1), (0, 1)], 'rectangle': [(0, 0), (1.8, 0), (1.8, 1), (0, 1)],
    'pentagon': reg(5), 'hexagon': reg(6), 'octagon': reg(8),
    'right triangle': [(0, 0), (1.6, 0), (0, 1.2)],
    'thin triangle': [(0, 0), (2.0, 0), (1.4, 0.9)],
    'house': [(0, 0), (1.4, 0), (1.4, 1), (0.7, 1.7), (0, 1)],                       # pentagon, 2 right angles at the bottom
    'arrow pentagon': [(0, 0.3), (1.2, 0.3), (1.9, 0.75), (1.2, 1.2), (0, 1.2)],
    'tall hexagon': [(0.4, 0), (1.2, 0), (1.6, 0.9), (1.2, 1.8), (0.4, 1.8), (0, 0.9)],
    'L hexagon': [(0, 0), (1.6, 0), (1.6, 0.7), (0.7, 0.7), (0.7, 1.6), (0, 1.6)],
    'kite': [(0.8, 0), (1.6, 1.1), (0.8, 1.6), (0, 1.1)],
    'trapezoid': [(0, 0), (2, 0), (1.5, 1), (0.5, 1)],
    'right trapezoid': [(0, 0), (1.9, 0), (1.3, 1.1), (0, 1.1)],                      # 2 right angles (on the left)
    'quad': [(0, 0), (1.7, 0.2), (1.4, 1.2), (0.3, 0.9)],
    'parallelogram': [(0, 0), (1.5, 0), (2.0, 0.9), (0.5, 0.9)],
}
NAME = {3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 8: 'octagon'}


def shape(kind, W=220, H=170, fill=None, pad=12, rot=0.0, marks=False):
    """One 2D shape filling a W x H box. kind 'circle' is a circle. marks=True draws the right-angle squares."""
    fill = fill or FILLS[0]
    if kind == 'circle':
        r = min(W, H) / 2 - pad
        return svg(W, H, f'<circle class="shp-c" cx="{W / 2}" cy="{H / 2}" r="{r:.1f}" fill="{fill}" stroke="{INK}" stroke-width="4"/>')
    pts = SHAPES[kind]
    if rot:
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        pts = [(x * c - y * s, x * s + y * c) for x, y in pts]
    P, k, _ = fit(pts, W, H, pad)
    body = f'<polygon class="shp" points="{_pp(P)}" fill="{fill}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    if marks:
        body += right_marks(P)
    return svg(W, H, body)


def right_marks(P, s=16):
    """The small square in every right-angled corner of polygon P (screen points)."""
    out, n = '', len(P)
    for i in range(n):
        a, b, c = P[i - 1], P[i], P[(i + 1) % n]
        u = (a[0] - b[0], a[1] - b[1]); v = (c[0] - b[0], c[1] - b[1])
        lu, lv = math.hypot(*u), math.hypot(*v)
        if abs((u[0] * v[0] + u[1] * v[1]) / (lu * lv)) < 1e-3:
            u = (u[0] / lu * s, u[1] / lu * s); v = (v[0] / lv * s, v[1] / lv * s)
            q = [(b[0] + u[0], b[1] + u[1]), (b[0] + u[0] + v[0], b[1] + u[1] + v[1]), (b[0] + v[0], b[1] + v[1])]
            out += f'<polyline class="ramark" points="{_pp(q)}" fill="none" stroke="{INK}" stroke-width="2.6"/>'
    return out


def not_polygon(kind, W=220, H=170, fill=None, pad=14):
    """Shapes that are NOT polygons: 'open' (a gap: one side missing), 'curved' (one curved side), 'circle'."""
    fill = fill or FILLS[1]
    if kind == 'circle':
        return shape('circle', W, H, fill, pad)
    if kind == 'open':
        P, k, _ = fit([(0, 0), (1.6, 0), (1.6, 1.1), (0.2, 1.1)], W, H, pad)
        return svg(W, H, f'<polyline class="open" points="{_pp(P)}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>')
    if kind == 'open tri':
        P, k, _ = fit([(0.15, 0.25), (0, 0), (1.6, 0), (0.8, 1.3)], W, H, pad)
        return svg(W, H, f'<polyline class="open" points="{_pp(P)}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>')
    if kind == 'curved':    # a square with the top side bent into an arc
        P, k, _ = fit([(0, 0), (1.5, 0), (1.5, 1.3), (0, 1.3)], W, H, pad + 10)
        (x0, y0), (x1, _), (_, y1) = P[0], P[1], P[2]
        d = f'M{x0:.1f},{y0:.1f} L{x1:.1f},{y0:.1f} L{x1:.1f},{y1:.1f} Q{(x0 + x1) / 2:.1f},{y1 - (y0 - y1) * .45:.1f} {x0:.1f},{y1:.1f} Z'
        return svg(W, H, f'<path class="curve" d="{d}" fill="{fill}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    if kind == 'semicircle':
        r = min(W / 2, H) - pad - 6
        cx, cy = W / 2, H / 2 + r / 2
        d = f'M{cx - r:.1f},{cy:.1f} A{r:.1f},{r:.1f} 0 0 1 {cx + r:.1f},{cy:.1f} Z'
        return svg(W, H, f'<path class="curve" d="{d}" fill="{fill}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    raise ValueError(kind)


def dot_polygon(pts, cols=7, rows=5, W=360, H=250, fill=None):
    """A polygon on dot paper: every vertex on a dot (the Draw polygons lesson)."""
    fill = fill or FILLS[2]
    pad = 18
    g = min((W - 2 * pad) / (cols - 1), (H - 2 * pad) / (rows - 1))
    ox, oy = (W - g * (cols - 1)) / 2, (H - g * (rows - 1)) / 2
    m = lambda p: (ox + p[0] * g, oy + (rows - 1 - p[1]) * g)
    body = ''.join(f'<circle cx="{ox + i * g:.1f}" cy="{oy + j * g:.1f}" r="3.6" fill="#8a96a3"/>' for i in range(cols) for j in range(rows))
    P = [m(p) for p in pts]
    body += f'<polygon class="shp" points="{_pp(P)}" fill="{fill}" fill-opacity=".75" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    return svg(W, H, body)


# ---------------------------------------------------------------- angles
def angle(deg, rot=0.0, W=200, H=160, L=(1.0, 1.0), arc=True, checker=False, pad=14):
    """2 lines (class ray) from one vertex, `deg` apart, the first at `rot` degrees (counterclockwise from the right).
    L = the 2 line lengths (relative). An orange arc (no number). checker=True: a dashed right-angle corner on the first
    line (Support: compare with a right angle)."""
    a1, a2 = math.radians(rot), math.radians(rot + deg)
    e1 = (L[0] * math.cos(a1), L[0] * math.sin(a1)); e2 = (L[1] * math.cos(a2), L[1] * math.sin(a2))
    pts = [(0, 0), e1, e2]
    if checker:
        c = .55
        pts += [(c * math.cos(a1), c * math.sin(a1)), (c * math.cos(a1 + math.pi / 2), c * math.sin(a1 + math.pi / 2))]
    P, k, m = fit(pts, W, H, pad)
    v, p1, p2 = P[0], P[1], P[2]
    body = ''
    if arc:
        r = min(34.0, .3 * k * min(L))
        q1 = (v[0] + r * math.cos(a1), v[1] - r * math.sin(a1)); q2 = (v[0] + r * math.cos(a2), v[1] - r * math.sin(a2))
        big = 1 if deg > 180 else 0
        body += f'<path d="M{q1[0]:.1f},{q1[1]:.1f} A{r:.1f},{r:.1f} 0 {big} 0 {q2[0]:.1f},{q2[1]:.1f}" fill="none" stroke="{ORANGE}" stroke-width="4"/>'
    if checker:
        c = .55 * k
        q1 = (v[0] + c * math.cos(a1), v[1] - c * math.sin(a1)); q3 = (v[0] + c * math.cos(a1 + math.pi / 2), v[1] - c * math.sin(a1 + math.pi / 2))
        q2 = (q1[0] + q3[0] - v[0], q1[1] + q3[1] - v[1])
        body += f'<polygon points="{_pp([v, q1, q2, q3])}" fill="#4fa3e0" fill-opacity=".18" stroke="#1F4E8C" stroke-width="2.4" stroke-dasharray="7 5"/>'
    for p in (p1, p2):
        body += f'<line class="ray" x1="{v[0]:.1f}" y1="{v[1]:.1f}" x2="{p[0]:.1f}" y2="{p[1]:.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    body += f'<circle cx="{v[0]:.1f}" cy="{v[1]:.1f}" r="4" fill="{INK}"/>'
    return svg(W, H, body)


def clock(h, W=240, H=240):
    """A clock at h o'clock (both hands drawn as lines, so the angle between them is clear)."""
    r = min(W, H) / 2 - 10
    cx, cy = W / 2, H / 2
    body = f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="#fff" stroke="{INK}" stroke-width="4"/>'
    for i in range(12):
        a = math.radians(90 - 30 * i)
        body += f'<line x1="{cx + .9 * r * math.cos(a):.1f}" y1="{cy - .9 * r * math.sin(a):.1f}" x2="{cx + r * math.cos(a):.1f}" y2="{cy - r * math.sin(a):.1f}" stroke="{INK}" stroke-width="3"/>'
        n = 12 if i == 0 else i
        body += text(cx + .74 * r * math.cos(a), cy - .74 * r * math.sin(a) + 8, n, fs=22, bold=False)
    am, ah = math.radians(90), math.radians(90 - 30 * (h % 12))
    body += (f'<line class="hand" data-h="{h}" x1="{cx}" y1="{cy}" x2="{cx + .45 * r * math.cos(ah):.1f}" y2="{cy - .45 * r * math.sin(ah):.1f}" stroke="#1F4E8C" stroke-width="8" stroke-linecap="round"/>'
             f'<line class="hand" x1="{cx}" y1="{cy}" x2="{cx + .68 * r * math.cos(am):.1f}" y2="{cy - .68 * r * math.sin(am):.1f}" stroke="#1F4E8C" stroke-width="5" stroke-linecap="round"/>'
             f'<circle cx="{cx}" cy="{cy}" r="6" fill="{INK}"/>')
    return svg(W, H, body)


def minute_turn(end, W=250, H=250):
    """A clock face: the minute hand turned clockwise from 12 (dashed, where it started) to `end` (3, 6 or 9)."""
    r = min(W, H) / 2 - 10
    cx, cy = W / 2, H / 2
    body = f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="#fff" stroke="{INK}" stroke-width="4"/>'
    for i in range(12):
        a = math.radians(90 - 30 * i)
        body += f'<line x1="{cx + .9 * r * math.cos(a):.1f}" y1="{cy - .9 * r * math.sin(a):.1f}" x2="{cx + r * math.cos(a):.1f}" y2="{cy - r * math.sin(a):.1f}" stroke="{INK}" stroke-width="3"/>'
        body += text(cx + .76 * r * math.cos(a), cy - .76 * r * math.sin(a) + 8, 12 if i == 0 else i, fs=22, bold=False)
    ae = math.radians(90 - 30 * end)
    L = .62 * r
    rr = .38 * r
    big = 1 if end > 6 else 0
    p0 = (cx, cy - rr); p1 = (cx + rr * math.cos(ae), cy - rr * math.sin(ae))
    body += (f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - L:.1f}" stroke="#7d8790" stroke-width="5" stroke-dasharray="7 6" stroke-linecap="round"/>'
             f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{rr:.1f},{rr:.1f} 0 {big} 1 {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{ORANGE}" stroke-width="4"/>'
             f'<line class="minute" data-end="{end}" x1="{cx}" y1="{cy}" x2="{cx + L * math.cos(ae):.1f}" y2="{cy - L * math.sin(ae):.1f}" stroke="#1F4E8C" stroke-width="6" stroke-linecap="round"/>'
             f'<circle cx="{cx}" cy="{cy}" r="6" fill="{INK}"/>')
    tx, ty = math.sin(ae), math.cos(ae)
    px, py = -ty, tx
    body += f'<polygon points="{p1[0] + 9 * tx:.1f},{p1[1] + 9 * ty:.1f} {p1[0] - 4 * tx + 7 * px:.1f},{p1[1] - 4 * ty + 7 * py:.1f} {p1[0] - 4 * tx - 7 * px:.1f},{p1[1] - 4 * ty - 7 * py:.1f}" fill="{ORANGE}"/>'
    return svg(W, H, body)


# ---------------------------------------------------------------- pairs of lines
def line_pair(kind, rot=0.0, W=200, H=160, pad=16, lens=(1.0, 1.0)):
    """Two lines (class ln). kind: 'parallel', 'perp' (cross at a right angle), 'perpT' (meet at a right angle, a T),
    'cross' (cross, not at a right angle), 'meet' (a V), 'close' (nearly parallel: they would meet)."""
    if kind == 'parallel': segs = [((0, 0), (lens[0] * 2, 0)), ((0.25, 0.9), (0.25 + lens[1] * 2, 0.9))]
    elif kind == 'perp': segs = [((0, 0.9), (2, 0.9)), ((1, -0.1), (1, 1.9))]
    elif kind == 'perpT': segs = [((0, 0), (2, 0)), ((0.9, 0), (0.9, 1.6))]
    elif kind == 'cross': segs = [((0, 0), (2, 1.4)), ((0, 1.4), (2, 0.6))]
    elif kind == 'meet': segs = [((0, 0), (2, 0)), ((0, 0), (1.8, 1.3))]
    elif kind == 'close': segs = [((0, 0), (2, 0)), ((0, 0.6), (2, 1.25))]
    else: raise ValueError(kind)
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    R = lambda p: (p[0] * c - p[1] * s, p[0] * s + p[1] * c)
    pts = [R(p) for sg in segs for p in sg]
    P, k, _ = fit(pts, W, H, pad)
    body = ''.join(f'<line class="ln" x1="{P[2 * i][0]:.1f}" y1="{P[2 * i][1]:.1f}" x2="{P[2 * i + 1][0]:.1f}" y2="{P[2 * i + 1][1]:.1f}" '
                   f'stroke="{["#1F4E8C", "#C62828"][i]}" stroke-width="5" stroke-linecap="round"/>' for i in range(2))
    return svg(W, H, body)


# ---------------------------------------------------------------- 3D solids
OBL = (0.5, 0.36)            # oblique view: depth z goes up and to the right


def _box(l, h, d):
    V = [(x, y, z) for z in (0, d) for y in (0, h) for x in (0, l)]   # index = x + 2y + 4z (0/1 each)
    F = [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)]
    return V, F


def model(kind):
    """(vertices (x, y up, z depth), faces) of a polyhedron."""
    if kind == 'cube': return _box(1, 1, 1)
    if kind == 'rectangular prism': return _box(1.8, 1, 0.9)
    if kind == 'square pyramid':
        V = [(0, 0, 0), (1.4, 0, 0), (1.4, 0, 1.4), (0, 0, 1.4), (0.7, 1.35, 0.7)]
        return V, [(0, 1, 2, 3), (0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]
    if kind == 'triangular prism':
        L = 1.9
        V = [(0, 0, 0), (0, 0, 1.1), (0, 0.95, 0.55), (L, 0, 0), (L, 0, 1.1), (L, 0.95, 0.55)]
        return V, [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (0, 2, 5, 3), (1, 2, 5, 4)]
    if kind == 'triangular pyramid':
        V = [(0, 0, 0), (1.6, 0, 0), (0.6, 0, 1.2), (0.75, 1.3, 0.45)]
        return V, [(0, 1, 2), (0, 1, 3), (1, 2, 3), (2, 0, 3)]
    raise ValueError(kind)


def _proj(v):
    return (v[0] + OBL[0] * v[2], v[1] + OBL[1] * v[2])


def _faces_seen(V, F):
    cen = [sum(v[i] for v in V) / len(V) for i in range(3)]
    view = (-OBL[0], -OBL[1], 1.0)
    seen, light = [], []
    for f in F:
        a, b, c = (V[i] for i in f[:3])
        u = [b[i] - a[i] for i in range(3)]; w = [c[i] - a[i] for i in range(3)]
        n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]
        fc = [sum(V[i][j] for i in f) / len(f) for j in range(3)]
        if sum(n[j] * (fc[j] - cen[j]) for j in range(3)) < 0: n = [-q for q in n]
        nl = math.sqrt(sum(q * q for q in n))
        n = [q / nl for q in n]
        seen.append(sum(n[j] * view[j] for j in range(3)) < -1e-6)
        light.append(.55 * n[1] - .25 * n[2] + .35 * n[0])
    return seen, light


def _shade(hexcol, t):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    f = .72 + .28 * t
    return '#%02x%02x%02x' % tuple(min(255, int(c * f + 255 * (1 - f) * .25)) for c in (r, g, b))


def solid(kind, W=220, H=180, color='blue', pad=14):
    """A 3D solid in the oblique view: faces you can see shaded, hidden edges dashed. data-solid names it."""
    base = SOLID.get(color, color)
    if kind in ('cylinder', 'cone', 'sphere'):
        return _curved(kind, W, H, base, pad)
    V, F = model(kind)
    P2 = [_proj(v) for v in V]
    P, k, _ = fit(P2, W, H, pad)
    seen, light = _faces_seen(V, F)
    body = ''
    order = sorted([i for i in range(len(F)) if seen[i]], key=lambda i: light[i])
    for j, i in enumerate(order):
        t = j / max(1, len(order) - 1)
        body += f'<polygon class="face" points="{_pp([P[q] for q in F[i]])}" fill="{_shade(base, t)}" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"/>'
    edges = {}
    for fi, f in enumerate(F):
        for i in range(len(f)):
            edges.setdefault(tuple(sorted((f[i], f[(i + 1) % len(f)]))), []).append(fi)
    for (a, b), fs in edges.items():
        if not any(seen[fi] for fi in fs):
            body += (f'<line class="hid" x1="{P[a][0]:.1f}" y1="{P[a][1]:.1f}" x2="{P[b][0]:.1f}" y2="{P[b][1]:.1f}" '
                     f'stroke="#33414e" stroke-width="2.6" stroke-dasharray="8 6"/>')
    return svg(W, H, body, f' data-solid="{kind}"')


def _curved(kind, W, H, base, pad):
    st = f'stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"'
    dash = 'stroke="#33414e" stroke-width="2.6" stroke-dasharray="8 6" fill="none"'
    body = ''
    if kind == 'sphere':
        r = min(W, H) / 2 - pad
        cx, cy = W / 2, H / 2
        body += (f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="{base}" {st}/>'
                 f'<ellipse cx="{cx - r * .35:.1f}" cy="{cy - r * .38:.1f}" rx="{r * .26:.1f}" ry="{r * .17:.1f}" fill="#fff" opacity=".55" transform="rotate(-35 {cx - r * .35:.1f} {cy - r * .38:.1f})"/>')
    else:
        hh = H - 2 * pad
        rx = min(W / 2 - pad, hh * .5)
        ry = rx * .3
        cx = W / 2
        if kind == 'cylinder':
            top, bot = pad + ry, H - pad - ry
            body += (f'<path d="M{cx - rx:.1f},{top:.1f} L{cx - rx:.1f},{bot:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {cx + rx:.1f},{bot:.1f} L{cx + rx:.1f},{top:.1f} Z" fill="{_shade(base, .2)}" {st}/>'
                     f'<path class="flat" d="M{cx - rx:.1f},{bot:.1f} A{rx:.1f},{ry:.1f} 0 0 1 {cx + rx:.1f},{bot:.1f}" {dash}/>'
                     f'<ellipse class="flat" cx="{cx}" cy="{top:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{_shade(base, 1)}" {st}/>')
        else:
            apex, bot = pad, H - pad - ry
            body += (f'<path d="M{cx:.1f},{apex:.1f} L{cx - rx:.1f},{bot:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {cx + rx:.1f},{bot:.1f} Z" fill="{_shade(base, .4)}" {st}/>'
                     f'<path class="flat" d="M{cx - rx:.1f},{bot:.1f} A{rx:.1f},{ry:.1f} 0 0 1 {cx + rx:.1f},{bot:.1f}" {dash}/>')
    return svg(W, H, body, f' data-solid="{kind}"')


def skeleton(kind, W=300, H=220, pad=22):
    """A straw and clay ball model: every edge a straw (class straw), every vertex a clay ball (class ball)."""
    V, F = model(kind)
    P, k, _ = fit([_proj(v) for v in V], W, H, pad)
    edges = sorted({tuple(sorted((f[i], f[(i + 1) % len(f)]))) for f in F for i in range(len(f))})
    body = ''.join(f'<line class="straw" x1="{P[a][0]:.1f}" y1="{P[a][1]:.1f}" x2="{P[b][0]:.1f}" y2="{P[b][1]:.1f}" '
                   f'stroke="#2e9e5b" stroke-width="7" stroke-linecap="round"/>' for a, b in edges)
    body += ''.join(f'<circle class="ball" cx="{x:.1f}" cy="{y:.1f}" r="11" fill="#e2574c" stroke="{INK}" stroke-width="2"/>' for x, y in P)
    return svg(W, H, body, f' data-solid="{kind}"')


def cubes(heights, W=320, H=220, pad=12):
    """Towers of cubes, one deep, so every cube shows its front face (class cf). heights = cubes in each column."""
    a, b = OBL
    cols, top = len(heights), max(heights)
    pts = [(0, 0), (cols + a, top + b)]
    _, k, m = fit(pts, W, H, pad)
    body = ''
    cells = sorted(((x, y) for x, hgt in enumerate(heights) for y in range(hgt)), key=lambda c: (c[1], c[0]))
    for x, y in cells:
        f = [m((x, y)), m((x + 1, y)), m((x + 1, y + 1)), m((x, y + 1))]
        t = [m((x, y + 1)), m((x + 1, y + 1)), m((x + 1 + a, y + 1 + b)), m((x + a, y + 1 + b))]
        r = [m((x + 1, y)), m((x + 1 + a, y + b)), m((x + 1 + a, y + 1 + b)), m((x + 1, y + 1))]
        body += (f'<polygon points="{_pp(t)}" fill="#f6a99f" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
                 f'<polygon points="{_pp(r)}" fill="#c9453a" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
                 f'<polygon class="cf" points="{_pp(f)}" fill="#e2574c" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
    return svg(W, H, body)


# ---------------------------------------------------------------- turns
DIRS = ['N', 'E', 'S', 'W']


def compass(face, W=300, H=250, turn=None, cw=True):
    """N, E, S, W around a circle; a red arrow from the center facing `face`. turn: a small curved arrow showing
    the direction of the turn (clockwise or counterclockwise), not its size."""
    cx, cy = W / 2, H / 2
    r = min(W, H) / 2 - 38
    body = f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="#f4f8fc" stroke="{INK}" stroke-width="3"/>'
    for i, d in enumerate(DIRS):
        a = math.radians(90 - 90 * i)
        body += f'<line x1="{cx + .86 * r * math.cos(a):.1f}" y1="{cy - .86 * r * math.sin(a):.1f}" x2="{cx + r * math.cos(a):.1f}" y2="{cy - r * math.sin(a):.1f}" stroke="{INK}" stroke-width="3"/>'
        body += text(cx + (r + 20) * math.cos(a), cy - (r + 20) * math.sin(a) + 10, d, fs=28)
    a = math.radians(90 - 90 * DIRS.index(face))
    tip = (cx + .78 * r * math.cos(a), cy - .78 * r * math.sin(a))
    base = (cx + .58 * r * math.cos(a), cy - .58 * r * math.sin(a))
    nx, ny = -math.sin(a), -math.cos(a)
    body += (f'<line class="arrow" data-face="{face}" x1="{cx}" y1="{cy}" x2="{base[0]:.1f}" y2="{base[1]:.1f}" stroke="#C62828" stroke-width="8" stroke-linecap="round"/>'
             f'<polygon points="{tip[0]:.1f},{tip[1]:.1f} {base[0] + 14 * nx:.1f},{base[1] + 14 * ny:.1f} {base[0] - 14 * nx:.1f},{base[1] - 14 * ny:.1f}" fill="#C62828"/>'
             f'<circle cx="{cx}" cy="{cy}" r="7" fill="{INK}"/>')
    if turn:
        rr = .34 * r
        a0 = math.radians(90 - 90 * DIRS.index(face))
        sgn = -1 if cw else 1
        a1 = a0 + sgn * math.radians(70)
        p0 = (cx + rr * math.cos(a0 + sgn * .25), cy - rr * math.sin(a0 + sgn * .25))
        p1 = (cx + rr * math.cos(a1), cy - rr * math.sin(a1))
        body += f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{rr:.1f},{rr:.1f} 0 0 {1 if cw else 0} {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="#1F4E8C" stroke-width="4"/>'
        tx, ty = -sgn * math.sin(a1), -sgn * math.cos(a1)        # the direction of travel (screen)
        px, py = -ty, tx
        body += f'<polygon points="{p1[0] + 9 * tx:.1f},{p1[1] + 9 * ty:.1f} {p1[0] - 4 * tx + 7 * px:.1f},{p1[1] - 4 * ty + 7 * py:.1f} {p1[0] - 4 * tx - 7 * px:.1f},{p1[1] - 4 * ty - 7 * py:.1f}" fill="#1F4E8C"/>'
    return svg(W, H, body)


def arrow_turn(start, end, cw=True, W=380, H=180):
    """Before and after: an arrow facing `start`, a turn arrow, the arrow facing `end` (G1 turns)."""
    def arr(cx, cy, d, r=56):
        a = math.radians(90 - 90 * DIRS.index(d))
        dx, dy = math.cos(a), -math.sin(a)
        t = (cx + r * dx, cy + r * dy); b = (cx - r * dx, cy - r * dy); h = (cx + (r - 26) * dx, cy + (r - 26) * dy)
        px, py = -dy, dx
        return (f'<circle cx="{cx}" cy="{cy}" r="{r + 10}" fill="#f4f8fc" stroke="#9aa6b2" stroke-width="2"/>'
                f'<line class="arw" data-d="{d}" x1="{b[0]:.1f}" y1="{b[1]:.1f}" x2="{h[0]:.1f}" y2="{h[1]:.1f}" stroke="#C62828" stroke-width="9" stroke-linecap="round"/>'
                f'<polygon points="{t[0]:.1f},{t[1]:.1f} {h[0] + 18 * px:.1f},{h[1] + 18 * py:.1f} {h[0] - 18 * px:.1f},{h[1] - 18 * py:.1f}" fill="#C62828"/>')
    cy = H / 2
    body = arr(78, cy, start) + arr(W - 78, cy, end)
    x0, x1 = 160, W - 160
    body += (f'<path d="M{x0},{cy + 6} Q{W / 2},{cy - 44} {x1},{cy + 6}" fill="none" stroke="#1F4E8C" stroke-width="4"/>'
             f'<polygon points="{x1 + 4},{cy + 12} {x1 - 12},{cy + 4} {x1 + 2},{cy - 6}" fill="#1F4E8C"/>')
    body += text(W / 2, cy + 40, 'clockwise' if cw else 'counter-', fs=20, bold=False)
    if not cw: body += text(W / 2, cy + 62, 'clockwise', fs=20, bold=False)
    return svg(W, H, body)


# ---------------------------------------------------------------- measuring
def ruler(start, length_mm, cm=8, W=480, H=150, mm=False):
    """A centimeter ruler (0 to cm) with a line above it from `start` cm, `length_mm` long. mm=True draws the mm marks."""
    x0 = 24
    u = (W - 2 * x0) / cm
    yl, yr = 34, 66
    body = f'<rect x="{x0 - 14}" y="{yr}" width="{u * cm + 28:.1f}" height="{H - yr - 6}" rx="6" fill="#fbe7a1" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(cm * 10 + 1):
        x = x0 + u * i / 10
        if i % 10 == 0: L, sw = 24, 2.6
        elif i % 5 == 0: L, sw = 15, 1.8
        elif mm: L, sw = 9, 1.3
        else: continue
        body += f'<line x1="{x:.1f}" y1="{yr}" x2="{x:.1f}" y2="{yr + L}" stroke="{INK}" stroke-width="{sw}"/>'
        if i % 10 == 0: body += text(x, yr + 50, i // 10, fs=22, bold=False)
    xa, xb = x0 + u * start, x0 + u * start + u * length_mm / 10
    body += (f'<line class="meas" data-u="{u:.4f}" data-x0="{x0}" x1="{xa:.2f}" y1="{yl}" x2="{xb:.2f}" y2="{yl}" stroke="#1F4E8C" stroke-width="6" stroke-linecap="butt"/>'
             f'<line x1="{xa:.2f}" y1="{yl - 12}" x2="{xa:.2f}" y2="{yr}" stroke="#1F4E8C" stroke-width="2" stroke-dasharray="4 3"/>'
             f'<line x1="{xb:.2f}" y1="{yl - 12}" x2="{xb:.2f}" y2="{yr}" stroke="#1F4E8C" stroke-width="2" stroke-dasharray="4 3"/>')
    return svg(W, H, body)


# ---------------------------------------------------------------- position
def table_ball(pos, W=220, H=170):
    """A table and a ball: pos 'on' (on top of the table), 'under', 'next to' (on the floor beside it)."""
    floor = H - 12
    tx0, tx1, ty = 34, 150, 78
    body = (f'<line x1="6" y1="{floor}" x2="{W - 6}" y2="{floor}" stroke="#9aa6b2" stroke-width="3"/>'
            f'<rect x="{tx0 + 8}" y="{ty + 12}" width="12" height="{floor - ty - 12}" fill="#a0673a" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{tx1 - 20}" y="{ty + 12}" width="12" height="{floor - ty - 12}" fill="#a0673a" stroke="{INK}" stroke-width="2"/>'
            f'<rect class="top" x="{tx0}" y="{ty}" width="{tx1 - tx0}" height="14" rx="3" fill="#c98b55" stroke="{INK}" stroke-width="2.4"/>')
    r = 22
    cx, cy = {'on': ((tx0 + tx1) / 2, ty - r - 1), 'under': ((tx0 + tx1) / 2, floor - r - 1), 'next to': (tx1 + 16 + r, floor - r - 1)}[pos]
    body += (f'<circle class="obj" cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="#e2574c" stroke="{INK}" stroke-width="2.6"/>'
             f'<path d="M{cx - r:.1f},{cy:.1f} Q{cx:.1f},{cy + 12:.1f} {cx + r:.1f},{cy:.1f}" fill="none" stroke="#fff" stroke-width="4"/>')
    return svg(W, H, body)


def star_pts(cx, cy, R, r=None):
    r = r or R * .45
    return [(cx + (R if i % 2 == 0 else r) * math.cos(math.radians(-90 + 36 * i)), cy + (R if i % 2 == 0 else r) * math.sin(math.radians(-90 + 36 * i))) for i in range(10)]


def two_shapes(rel, W=300, H=220):
    """A star and a square: the star is 'above', 'below' or 'next to' the square."""
    s = 70
    if rel == 'above': sq, st = (W / 2 - s / 2, H - 14 - s), (W / 2, 14 + 38)
    elif rel == 'below': sq, st = (W / 2 - s / 2, 14), (W / 2, H - 14 - 38)
    else: sq, st = (W / 2 - s - 28, H / 2 - s / 2), (W / 2 + 70, H / 2)
    body = (f'<rect class="sq" x="{sq[0]:.1f}" y="{sq[1]:.1f}" width="{s}" height="{s}" fill="#9ecbe8" stroke="{INK}" stroke-width="3.4"/>'
            f'<polygon class="star" points="{_pp(star_pts(st[0], st[1], 38))}" fill="#fde08a" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    return svg(W, H, body)


# ---------------------------------------------------------------- symmetry
SYM = {   # shape corners and its lines of symmetry (a, b points); wrong lines are lines that look like one but are not
    'rectangle': dict(pts=[(0, 0), (2, 0), (2, 1.2), (0, 1.2)], right=[((1, -.25), (1, 1.45)), ((-.25, .6), (2.25, .6))],
                      wrong=[((-.15, -.09), (2.15, 1.29)), ((0.7, -.25), (0.7, 1.45))]),
    'triangle': dict(pts=[(0, 0), (1.6, 0), (0.8, 1.5)], right=[((0.8, -.25), (0.8, 1.75))],
                     wrong=[((-.25, 0.55), (1.85, 0.55)), ((0.5, -.25), (0.5, 1.75))]),
    'house': dict(pts=[(0, 0), (1.4, 0), (1.4, 1), (0.7, 1.7), (0, 1)], right=[((0.7, -.25), (0.7, 1.95))],
                  wrong=[((-.25, 0.85), (1.65, 0.85)), ((0.45, -.25), (0.45, 1.95))]),
    'arrow': dict(pts=[(0.55, 0), (1.05, 0), (1.05, 1), (1.6, 1), (0.8, 1.8), (0, 1), (0.55, 1)], right=[((0.8, -.25), (0.8, 2.05))],
                  wrong=[((-.25, 1.0), (1.85, 1.0)), ((0.55, -.25), (0.55, 2.05))]),
    'kite': dict(pts=[(0.8, 0), (1.6, 1.1), (0.8, 1.6), (0, 1.1)], right=[((0.8, -.25), (0.8, 1.85))],
                 wrong=[((-.25, 1.1), (1.85, 1.1)), ((-.2, .3), (1.8, 1.4))]),
    'hexagon': dict(pts=reg(6), right=[((0, -1.25), (0, 1.25))], wrong=[((-1.2, -.5), (1.2, .5)), ((.35, -1.25), (.35, 1.25))]),
}


def sym_shape(kind, line, W=200, H=180, pad=14, fill=None):
    """A shape with a dashed line (class mirror) across it."""
    d = SYM[kind]
    a, b = line
    P, k, m = fit(d['pts'] + [a, b], W, H, pad)
    n = len(d['pts'])
    A, B = P[n], P[n + 1]
    body = (f'<polygon class="shp" points="{_pp(P[:n])}" fill="{fill or FILLS[3]}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<line class="mirror" x1="{A[0]:.1f}" y1="{A[1]:.1f}" x2="{B[0]:.1f}" y2="{B[1]:.1f}" stroke="#1F4E8C" stroke-width="4" stroke-dasharray="10 7"/>')
    return svg(W, H, body)
