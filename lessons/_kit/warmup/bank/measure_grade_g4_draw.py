"""Drawings for the Grade 4 and Grade 5 measurement modules (measure_grade_g4.py, measure_grade_g5.py). All our own SVG
(no White Rose, Corbett or K5 Learning art), in the style of bank/measure_draw.py.

Every drawing is to scale, and the parts solve() measures again carry a class:
  polygon.shp data-u="px per unit"       a shape drawn to scale (area, perimeter, missing sides by shoelace and side length)
  rect.ac data-c="px"                    one whole square on a grid (area by counting)
  ellipse.blob data-c="px"               a curved shape on a grid (estimate: pi * rx * ry / c^2)
  g.cu                                   one cube of a cube solid (hidden cubes are drawn too, behind)
  text.dim data-axis="l|w|h"             a labeled edge of a solid box (volume = l * w * h)
  rect.cont / rect.water                 a container's inside and its water (how full it is)
  text.inl                               the amount inside a container
"""
import math

from . import measure_draw as D

INK, RED, BLUE, GREEN = D.INK, D.RED, D.BLUE, D.GREEN
T, svg = D.T, D.svg
FILL = '#e3effa'
GRID = '#b0bec5'


def _pp(P, nd=1):
    return ' '.join(f'{x:.{nd}f},{y:.{nd}f}' for x, y in P)


def _tw(t, fs):
    return len(str(t)) * fs * .56


def _bbox_pts(pts):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


# ---------------------------------------------------------------- shapes drawn to scale, labels outside the sides
def shape(pts, u, labels=(), fs=28, fill=FILL, pad=10, dashed=(), regions=(), height=None, ra=(), ticks=(), unit='cm',
          min_w=0, min_h=0):
    """pts: corners in units (x right, y down). labels: one per side (side i runs pts[i] -> pts[i+1]); None for no label;
    a number gets the unit, text is printed as it is ('?', 'a'). dashed: [(p, q)] lines in units (a split line).
    regions: [(x, y, 'A')] in units. height: (top, foot, label) a dashed perpendicular height with a right-angle mark at
    the foot. ra: corner indexes with a right-angle mark. tick marks: side indexes with an equal-side tick mark."""
    P = [(x * u, y * u) for x, y in pts]
    n = len(P)
    area2 = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n))
    sg = 1 if area2 > 0 else -1
    texts, boxes = [], list(P)
    for i, lab in enumerate(list(labels) + [None] * (n - len(labels))):
        if lab is None: continue
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % n]
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy) or 1
        nx, ny = sg * dy / ln, -sg * dx / ln
        t = f'{lab} {unit}' if isinstance(lab, (int, float)) and not isinstance(lab, bool) else str(lab)
        tw = _tw(t, fs)
        d = 10 + abs(nx) * tw / 2 + abs(ny) * fs * .5
        x, y = cx + nx * d, cy + ny * d
        texts.append((x, y, t, RED if t in ('?', 'a', 'b') else INK))
        boxes += [(x - tw / 2, y - fs * .62), (x + tw / 2, y + fs * .45)]
    hlab = None
    if height:
        (tx, ty), (fx, fy), hl = height
        hx, ym = tx * u, (ty + fy) * u / 2
        xs = []
        for i in range(n):
            (x1, y1), (x2, y2) = P[i], P[(i + 1) % n]
            if (y1 - ym) * (y2 - ym) < 0: xs.append(x1 + (ym - y1) * (x2 - x1) / (y2 - y1))
        xr = min([x for x in xs if x > hx + 1] or [max(p[0] for p in P)])
        xl = max([x for x in xs if x < hx - 1] or [min(p[0] for p in P)])
        right = xr - hx >= hx - xl
        tw = _tw(hl, fs)
        lx = hx + 8 if right else hx - 8
        hlab = (lx, ym, 'start' if right else 'end')
        boxes += [(lx, ym - fs * .6), (lx + tw if right else lx - tw, ym + fs * .5)]
    x0, y0, x1, y1 = _bbox_pts(boxes)
    W, H = max(x1 - x0 + 2 * pad, min_w), max(y1 - y0 + 2 * pad, min_h)
    ox, oy = (W - (x1 - x0)) / 2 - x0, (H - (y1 - y0)) / 2 - y0
    Q = [(x + ox, y + oy) for x, y in P]
    b = (f'<polygon class="shp" data-u="{u:.4f}" points="{_pp(Q, 3)}" fill="{fill}" stroke="{INK}" stroke-width="3.5" '
         f'stroke-linejoin="round"/>')
    for p, q in dashed:
        b += (f'<line x1="{p[0] * u + ox:.1f}" y1="{p[1] * u + oy:.1f}" x2="{q[0] * u + ox:.1f}" y2="{q[1] * u + oy:.1f}" '
              f'stroke="{RED}" stroke-width="3" stroke-dasharray="8 6"/>')
    for x, y, t in regions:
        b += T(x * u + ox, y * u + oy + fs * .36, t, fs + 2, fill=BLUE, bold=True)
    for i in ra:
        b += _ra(Q[i - 1], Q[i], Q[(i + 1) % n])
    for i in ticks:
        (ax, ay), (bx, by) = Q[i], Q[(i + 1) % n]
        mx, my = (ax + bx) / 2, (ay + by) / 2
        ln = math.hypot(bx - ax, by - ay) or 1
        nx, ny = -(by - ay) / ln * 9, (bx - ax) / ln * 9
        b += f'<line x1="{mx - nx:.1f}" y1="{my - ny:.1f}" x2="{mx + nx:.1f}" y2="{my + ny:.1f}" stroke="{INK}" stroke-width="3"/>'
    if height:
        (tx, ty), (fx, fy), hl = height
        A, F = (tx * u + ox, ty * u + oy), (fx * u + ox, fy * u + oy)
        b += (f'<line class="hgt" x1="{A[0]:.1f}" y1="{A[1]:.1f}" x2="{F[0]:.1f}" y2="{F[1]:.1f}" stroke="{RED}" '
              f'stroke-width="3" stroke-dasharray="8 6"/>')
        s = 14 if F[0] < max(q[0] for q in Q) - 2 else -14
        b += (f'<path d="M{F[0] + s:.1f},{F[1]:.1f} L{F[0] + s:.1f},{F[1] - 14:.1f} L{F[0]:.1f},{F[1] - 14:.1f}" '
              f'fill="none" stroke="{RED}" stroke-width="2.4"/>')
        lx, ly, anc = hlab
        b += T(lx + ox, ly + oy + fs * .36, hl, fs, anchor=anc, fill=RED, bold=True).replace(
            '<text ', '<text stroke="white" stroke-width="6" paint-order="stroke" ', 1)
    for x, y, t, c in texts:
        b += T(x + ox, y + oy + fs * .36, t, fs, fill=c, bold=True)
    return svg(W, H, b)


def _ra(p0, p1, p2, s=14):
    """a right-angle mark at corner p1 (between the sides to p0 and p2)."""
    def unit(a, b):
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        return (b[0] - a[0]) / L, (b[1] - a[1]) / L
    (ax, ay), (bx, by) = unit(p1, p0), unit(p1, p2)
    q1 = (p1[0] + ax * s, p1[1] + ay * s)
    q2 = (p1[0] + ax * s + bx * s, p1[1] + ay * s + by * s)
    q3 = (p1[0] + bx * s, p1[1] + by * s)
    return f'<path d="M{q1[0]:.1f},{q1[1]:.1f} L{q2[0]:.1f},{q2[1]:.1f} L{q3[0]:.1f},{q3[1]:.1f}" fill="none" stroke="{INK}" stroke-width="2.4"/>'


# ---------------------------------------------------------------- squares on a grid
def grid(cols, rows, cells=(), poly=None, c=36, key='= 1 cm²', dashed=(), regions=(), fs=24, fill='#bbdefb', blob=None):
    """a cm grid cols x rows. cells: whole squares (col, row) filled (rect.ac). poly: corners in grid units, drawn as
    polygon.shp (data-u = c) on top (its area may include half squares). blob: (cx, cy, rx, ry) in units, an ellipse."""
    m = 8
    b = ''
    for col, row in cells:
        b += f'<rect class="ac" data-c="{c}" x="{m + col * c}" y="{m + row * c}" width="{c}" height="{c}" fill="{fill}"/>'
    if poly:
        P = [(m + x * c, m + y * c) for x, y in poly]
        b += f'<polygon class="shp" data-u="{c}" points="{_pp(P)}" fill="{fill}" fill-opacity=".85" stroke="none"/>'
    if blob:
        cx, cy, rx, ry = blob
        b += (f'<ellipse class="blob" data-c="{c}" cx="{m + cx * c:.1f}" cy="{m + cy * c:.1f}" rx="{rx * c:.1f}" ry="{ry * c:.1f}" '
              f'fill="#c8e6c9" fill-opacity=".8" stroke="none"/>')
    for i in range(cols + 1):
        b += f'<line x1="{m + i * c}" y1="{m}" x2="{m + i * c}" y2="{m + rows * c}" stroke="{GRID}" stroke-width="1.4"/>'
    for j in range(rows + 1):
        b += f'<line x1="{m}" y1="{m + j * c}" x2="{m + cols * c}" y2="{m + j * c}" stroke="{GRID}" stroke-width="1.4"/>'
    if cells:
        cs = set(cells)
        for col, row in cs:
            for dc, dr, x1, y1, x2, y2 in ((0, -1, 0, 0, 1, 0), (1, 0, 1, 0, 1, 1), (0, 1, 0, 1, 1, 1), (-1, 0, 0, 0, 0, 1)):
                if (col + dc, row + dr) not in cs:
                    b += (f'<line x1="{m + (col + x1) * c}" y1="{m + (row + y1) * c}" x2="{m + (col + x2) * c}" '
                          f'y2="{m + (row + y2) * c}" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>')
    if poly:
        P = [(m + x * c, m + y * c) for x, y in poly]
        b += f'<polygon points="{_pp(P)}" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
    if blob:
        cx, cy, rx, ry = blob
        b += f'<ellipse cx="{m + cx * c:.1f}" cy="{m + cy * c:.1f}" rx="{rx * c:.1f}" ry="{ry * c:.1f}" fill="none" stroke="{INK}" stroke-width="3.5"/>'
    for p, q in dashed:
        b += (f'<line x1="{m + p[0] * c}" y1="{m + p[1] * c}" x2="{m + q[0] * c}" y2="{m + q[1] * c}" stroke="{RED}" '
              f'stroke-width="3.5" stroke-dasharray="8 6"/>')
    for x, y, t in regions:
        b += T(m + x * c, m + y * c + fs * .36, t, fs + 4, fill=BLUE, bold=True)
    Hh = m + rows * c
    if key:
        b += f'<rect x="{m + cols * c - _tw(key, 22) - 30:.1f}" y="{Hh + 8}" width="22" height="22" fill="{fill}" stroke="{GRID}"/>'
        b += T(m + cols * c, Hh + 27, key, 22, anchor='end', fill='#555')
        Hh += 36
    return svg(2 * m + cols * c, Hh + m, b)


# ---------------------------------------------------------------- cubes (x right, y back, z up), oblique view
CUBE = {'blue': ('#a9cdf0', '#6fa8dc', '#3d85c6'), 'orange': ('#ffd9a8', '#f6b26b', '#e69138'),
        'green': ('#c5e8b7', '#93c47d', '#6aa84f')}
KX, KY = .5, .42          # the depth axis: x and y offset per unit of depth (in units of u)


def _cube_faces(x, y, z, u, ox, oy):
    def p(a, b_, c):
        return (ox + (a + b_ * KX) * u, oy - (c + b_ * KY) * u)
    front = [p(x, y, z), p(x + 1, y, z), p(x + 1, y, z + 1), p(x, y, z + 1)]
    top = [p(x, y, z + 1), p(x + 1, y, z + 1), p(x + 1, y + 1, z + 1), p(x, y + 1, z + 1)]
    right = [p(x + 1, y, z), p(x + 1, y + 1, z), p(x + 1, y + 1, z + 1), p(x + 1, y, z + 1)]
    return top, front, right


def cube_extent(cells, u):
    pts = []
    for x, y, z in cells:
        for f in _cube_faces(x, y, z, u, 0, 0): pts += f
    return _bbox_pts(pts)


def cubes(cells, u=34, W=None, H=None, color=None, colors=None, pad=8, label=None, fs=26, key=None):
    """unit cubes at integer (x, y, z); every cube is drawn (g.cu), back to front. colors: {cell: name}. W, H: a fixed
    canvas (pictures compared in one question use the same u and canvas). label: text under the solid."""
    x0, y0, x1, y1 = cube_extent(cells, u)
    w, h = x1 - x0, y1 - y0
    lab_h = fs + 10 if label else (38 if key else 0)
    W = W or max(w + 2 * pad, (160 if key else 0))
    H = H or h + 2 * pad + lab_h
    ox, oy = (W - w) / 2 - x0, (H - lab_h - h) / 2 - y0
    order = sorted(cells, key=lambda c: (-(c[1] - KX * c[0] - KY * c[2]), c[2], c[0]))
    b = ''
    for cl in order:
        col = CUBE[(colors or {}).get(cl, color or 'blue')]
        b += '<g class="cu">' + ''.join(
            f'<polygon points="{_pp(f)}" fill="{fc}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
            for f, fc in zip(_cube_faces(*cl, u, ox, oy), col)) + '</g>'
    if label:
        b += T(W / 2, H - 8, label, fs, bold=True)
    if key:                                  # a small cube and "= 1 cm³" under the solid, at the right
        kx = W - 8 - _tw(key, 22) * 1.15 - 36
        b += '<g>' + ''.join(f'<polygon points="{_pp(f)}" fill="{fc}" stroke="{INK}" stroke-width="1.5"/>'
                             for f, fc in zip(_cube_faces(0, 0, 0, 20, kx, H - 6), CUBE['blue'])) + '</g>'
        b += T(W - 8, H - 10, key, 22, anchor='end', fill='#555')
    return svg(W, H, b)


def cuboid_cells(l, w, h, at=(0, 0, 0)):
    return [(at[0] + i, at[1] + j, at[2] + k) for i in range(l) for j in range(w) for k in range(h)]


def box(l, w, h, unit='cm', fs=28, Wmax=330, Hmax=190, color='#cfe2f3', u=None):
    """a solid box drawn to scale (oblique), its 3 edges labeled: text.dim data-axis l (front bottom), h (front left),
    w (the receding bottom right edge)."""
    u = u or min(Wmax / (l + w * KX), Hmax / (h + w * KY), 40)
    tl, th, tw_ = f'{l} {unit}', f'{h} {unit}', f'{w} {unit}'
    left = _tw(th, fs) + 14
    pad = 8
    ox = pad + left
    oy = pad + (h + w * KY) * u
    def p(a, b_, c): return (ox + (a + b_ * KX) * u, oy - (c + b_ * KY) * u)
    front = [p(0, 0, 0), p(l, 0, 0), p(l, 0, h), p(0, 0, h)]
    top = [p(0, 0, h), p(l, 0, h), p(l, w, h), p(0, w, h)]
    side = [p(l, 0, 0), p(l, w, 0), p(l, w, h), p(l, 0, h)]
    b = ''
    for f, c in ((top, '#e8f1fb'), (front, color), (side, '#9fc5e8')):
        b += f'<polygon points="{_pp(f)}" fill="{c}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    bx, by = p(l / 2, 0, 0)
    b += T(bx, by + fs + 4, tl, fs, bold=True, cls='dim').replace('class="dim"', 'class="dim" data-axis="l"')
    hx, hy = p(0, 0, h / 2)
    b += T(hx - 10, hy + fs * .36, th, fs, anchor='end', bold=True, cls='dim').replace('class="dim"', 'class="dim" data-axis="h"')
    wx, wy = p(l, w / 2, 0)
    b += T(wx + 12, wy + fs * .7, tw_, fs, anchor='start', bold=True, cls='dim').replace('class="dim"', 'class="dim" data-axis="w"')
    W = p(l, w, 0)[0] + 14 + _tw(tw_, fs) + pad
    H = oy + fs + 14
    return svg(W, H, b)


# ---------------------------------------------------------------- containers, number lines, polygons
def ubars(k, big, small, W=380):
    """k bars, each labeled `big` inside and `small` under it (1 gallon / 4 quarts); the text shrinks to fit a bar."""
    m = 8
    bw = min(200, (W - 2 * m - (k - 1) * 10) / k)
    Wd = 2 * m + k * bw + (k - 1) * 10
    f1 = min(30, (bw - 12) / (len(big) * .58))
    f2 = min(26, (bw - 4) / (len(small) * .58))
    b = ''
    for i in range(k):
        x = m + i * (bw + 10)
        b += (f'<rect x="{x:.1f}" y="10" width="{bw:.1f}" height="56" rx="4" fill="#fdeebd" stroke="{INK}" stroke-width="2.4"/>'
              + T(x + bw / 2, 38 + f1 * .36, big, f1, bold=True) + T(x + bw / 2, 100, small, f2, fill=BLUE, bold=True))
    return svg(max(Wd, 220), 112, b)


def container(frac_n, frac_d, inside, unit='mL', w=150, h=170, fs=26):
    """a glass with frac_d - 1 equal marks, water up to frac_n of them (rect.water inside rect.cont) and the amount
    inside written in the water (text.inl)."""
    x0, y0 = 16, 12
    lv = y0 + h - h * frac_n / frac_d
    b = (f'<rect class="cont" x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#f7fbff"/>'
         f'<rect class="water" x="{x0}" y="{lv:.2f}" width="{w}" height="{y0 + h - lv:.2f}" fill="{D.WATER}"/>')
    for k in range(1, frac_d):
        y = y0 + h - h * k / frac_d
        b += f'<line x1="{x0 + w - 30}" y1="{y:.1f}" x2="{x0 + w}" y2="{y:.1f}" stroke="{INK}" stroke-width="2.4"/>'
    b += f'<path d="M{x0},{y0 - 6} L{x0},{y0 + h} L{x0 + w},{y0 + h} L{x0 + w},{y0 - 6}" fill="none" stroke="{INK}" stroke-width="4"/>'
    t = f'{inside:,} {unit}'
    b += T(x0 + (w - 30) / 2, y0 + h - (y0 + h - lv) / 2 + fs * .36, t, fs if (y0 + h - lv) >= fs + 6 else fs - 4, bold=True, cls='inl')
    return svg(x0 * 2 + w, y0 + h + 12, b)


def dnl(top_u, bot_u, top_vals, bot_vals, W=380, fs=24):
    """a double number line: top_vals over bot_vals at the same places (any value may be '?'); the units at the right."""
    m = 30
    n = len(top_vals)
    X = lambda i: m + (W - 2 * m) * i / (n - 1)
    b = ''
    for y in (44, 104):
        b += f'<line x1="{m - 12}" y1="{y}" x2="{W - m + 12}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n):
        for y in (44, 104):
            b += f'<line x1="{X(i):.1f}" y1="{y - 9}" x2="{X(i):.1f}" y2="{y + 9}" stroke="{INK}" stroke-width="2.6"/>'
        for v, y in ((top_vals[i], 28), (bot_vals[i], 140)):
            b += T(X(i), y, str(v), fs + (4 if v == '?' else 0), fill=RED if v == '?' else INK, bold=True)
    ul = max(_tw(top_u, fs), _tw(bot_u, fs))
    b += T(W - m + 20, 52, top_u, fs, anchor='start', fill=BLUE, bold=True) + T(W - m + 20, 112, bot_u, fs, anchor='start', fill=BLUE, bold=True)
    return svg(W - m + 26 + ul, 152, b)


def regular(n, side, u, fs=28, unit='cm', show='side'):
    """a regular polygon with sides of `side` units drawn to scale, a tick mark on every side; show 'side' labels one side."""
    R = side / (2 * math.sin(math.pi / n))
    rot = math.pi / 2 + math.pi / n
    pts = [(R * math.cos(rot + 2 * math.pi * k / n), R * math.sin(rot + 2 * math.pi * k / n)) for k in range(n)]
    mx, my = min(p[0] for p in pts), min(p[1] for p in pts)
    pts = [(x - mx, y - my) for x, y in pts]
    labs = [side if show == 'side' else None] + [None] * (n - 1)
    return shape(pts, u, labs, fs=fs, ticks=range(n), unit=unit)
