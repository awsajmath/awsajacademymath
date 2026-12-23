"""Shared helpers for year batch yb50 geometry lessons (G2 Parallel and perpendicular, G4 Classify angles).
Not a lesson (the leading underscore keeps it from auto-loading).
Big, plain pictures for SPED / ELL students: angles drawn to the true size (an arc mark, or a small square for a
right angle), pairs of lines with arrow marks for parallel and a square mark for perpendicular, plain shapes with
letters, and squared paper to draw on. Every picture uses svg._svg (width, height, viewBox)."""
import math
import re
import svg

F = 'font-family="Andika, sans-serif"'
INK = "#222"
RED, BLUE, GREEN, ORANGE = "#d62828", "#2f6fd1", "#3f9b3a", "#e07b00"
FILL = "#cfe3f5"
GRIDC = "#9fb3c8"


def W(s):
    """mark a picture students write or draw into."""
    return s if 'data-write' in s[:160] else s.replace('<svg ', '<svg data-write="1" ', 1)


def _inner(s):
    return re.sub(r'^<svg[^>]*>|</svg>$', '', s)


def _size(s):
    return float(re.search(r'width="([\d.]+)"', s).group(1)), float(re.search(r'height="([\d.]+)"', s).group(1))


def T(x, y, t, fs=28, anchor="middle", col=INK, bold=True):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" {"font-weight=\"700\"" if bold else ""} fill="{col}" text-anchor="{anchor}">{t}</text>'


# ---------------------------------------------------------------- angles
def angle(deg, rot=0, r1=120, r2=None, mark=True, col=INK, mcol=RED, pad=18, label=None, fs=30, mr=None, deg_label=False):
    """an angle of `deg` degrees: ray 1 at `rot` degrees (counterclockwise from pointing right), ray 2 at rot + deg.
    The mark is a small square for 90, else an arc (the long way around for a reflex angle)."""
    r2 = r1 if r2 is None else r2
    mr = mr or min(34, 0.3 * min(r1, r2))
    P = lambda a, r: (r * math.cos(math.radians(a)), -r * math.sin(math.radians(a)))
    a1, a2 = rot, rot + deg
    e1, e2 = P(a1, r1), P(a2, r2)
    pts = [(0, 0), e1, e2] + [P(a1 + t * deg / 24, mr) for t in range(25)]
    if label: pts += [P(a1 + deg / 2, mr + 30)]
    x0, y0 = min(p[0] for p in pts) - pad, min(p[1] for p in pts) - pad
    x1, y1 = max(p[0] for p in pts) + pad, max(p[1] for p in pts) + pad
    X = lambda p: (p[0] - x0, p[1] - y0)
    v, q1, q2 = X((0, 0)), X(e1), X(e2)
    b = ""
    if mark:
        if deg == 90:
            u = P(a1, mr * 0.7); w = P(a2, mr * 0.7)
            c = (u[0] + w[0], u[1] + w[1])
            b += (f'<polyline points="{v[0]+u[0]:.1f},{v[1]+u[1]:.1f} {v[0]+c[0]:.1f},{v[1]+c[1]:.1f} {v[0]+w[0]:.1f},{v[1]+w[1]:.1f}" '
                  f'fill="none" stroke="{mcol}" stroke-width="3"/>')
        else:
            s, e = X(P(a1, mr)), X(P(a2, mr))
            b += (f'<path d="M{s[0]:.1f},{s[1]:.1f} A{mr},{mr} 0 {1 if deg > 180 else 0} 0 {e[0]:.1f},{e[1]:.1f}" fill="none" '
                  f'stroke="{mcol}" stroke-width="3.2"/>')
    b += (f'<line x1="{v[0]:.1f}" y1="{v[1]:.1f}" x2="{q1[0]:.1f}" y2="{q1[1]:.1f}" stroke="{col}" stroke-width="4.5" stroke-linecap="round"/>'
          f'<line x1="{v[0]:.1f}" y1="{v[1]:.1f}" x2="{q2[0]:.1f}" y2="{q2[1]:.1f}" stroke="{col}" stroke-width="4.5" stroke-linecap="round"/>')
    if label:
        lp = X(P(a1 + deg / 2, mr + 30))
        b += T(lp[0], lp[1] + fs * 0.35, label, fs, col=BLUE)
    if deg_label:
        lp = X(P(a1 + deg / 2, mr + 26))
        b += T(lp[0], lp[1] + 9, f"{deg}°", 24, col=mcol)
    return svg._svg(round(x1 - x0), round(y1 - y0), b)


def lettered(pics, letters=None, fs=30, gap=34, per_row=None, cell=None):
    """pictures in a row (or rows of `per_row`), each with a big letter under it; each in an equal cell."""
    letters = letters or [chr(65 + i) for i in range(len(pics))]
    sizes = [_size(p) for p in pics]
    cw = cell or max(w for w, h in sizes)
    ch = max(h for w, h in sizes)
    per = per_row or len(pics)
    rows = (len(pics) + per - 1) // per
    b = ""
    for i, p in enumerate(pics):
        c, r = i % per, i // per
        w, h = sizes[i]
        x = c * (cw + gap) + (cw - w) / 2
        y = r * (ch + fs + 24) + (ch - h) / 2
        vb = re.search(r'viewBox="([^"]+)"', p).group(1)
        b += f'<svg x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" viewBox="{vb}">{_inner(p)}</svg>'
        b += T(c * (cw + gap) + cw / 2, r * (ch + fs + 24) + ch + fs + 6, letters[i], fs)
    return svg._svg(round(per * cw + (per - 1) * gap), round(rows * (ch + fs + 24)), b)


# ---------------------------------------------------------------- lines
def _chev(x, y, ang, s=11, col=BLUE):
    """an arrow mark (>) at x, y pointing along `ang` (radians, screen coordinates)."""
    ca, sa = math.cos(ang), math.sin(ang)
    p1 = (x - s * ca + s * 0.8 * sa, y - s * sa - s * 0.8 * ca)
    p2 = (x - s * ca - s * 0.8 * sa, y - s * sa + s * 0.8 * ca)
    return f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {x:.1f},{y:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="none" stroke="{col}" stroke-width="3.4"/>'


def lines(segs, w, h, arrows=(), right=None, cols=None, gaps=()):
    """line segments in a w x h picture (pixel coordinates). arrows: indexes of segments that get a parallel arrow
    mark at their middle. right: (x, y, ux, uy, vx, vy), a right-angle square at x, y between unit directions u and v.
    gaps: [(p, q)] small blue double arrows showing the distance between two lines."""
    cols = cols or [INK] * len(segs)
    b = ""
    for i, ((x1, y1), (x2, y2)) in enumerate(segs):
        b += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{cols[i]}" stroke-width="5" stroke-linecap="round"/>'
        if i in arrows:
            b += _chev((x1 + x2) / 2, (y1 + y2) / 2, math.atan2(y2 - y1, x2 - x1))
    if right:
        x, y, ux, uy, vx, vy = right
        s = 18
        b += (f'<polyline points="{x+s*ux:.1f},{y+s*uy:.1f} {x+s*ux+s*vx:.1f},{y+s*uy+s*vy:.1f} {x+s*vx:.1f},{y+s*vy:.1f}" '
              f'fill="none" stroke="{RED}" stroke-width="3"/>')
    for (p, q) in gaps:
        b += f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="{BLUE}" stroke-width="2.4" stroke-dasharray="5 4"/>'
    return svg._svg(w, h, b)


def sqpaper(cols=8, rows=5, cell=36, segs=(), write=True, col=INK):
    """squared paper (the squares are write-in cells, so the sheet sizes it big); segs = [((c, r), (c, r))] lines
    already drawn on the grid lines or corners."""
    m = 6
    X = lambda g: m + g * cell
    b = "".join(f'<rect x="{X(i)}" y="{X(j)}" width="{cell}" height="{cell}" fill="white" stroke="{GRIDC}" stroke-width="1.4" data-cell="1"/>'
                for i in range(cols) for j in range(rows))
    for (a, c) in segs:
        b += f'<line x1="{X(a[0])}" y1="{X(a[1])}" x2="{X(c[0])}" y2="{X(c[1])}" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'
    s = svg._svg(cols * cell + 2 * m, rows * cell + 2 * m, b)
    return W(s) if write else s


def labelled_papers(titles, cols=6, rows=5, cell=34, gap=30, fs=24):
    """2 (or more) squared papers side by side, each with a short title above (e.g. "parallel", "perpendicular")."""
    parts = []
    for t in titles:
        p = sqpaper(cols, rows, cell)
        w, h = _size(p)
        parts.append(svg._svg(w, h + fs + 12, T(w / 2, fs, t, fs) + f'<svg x="0" y="{fs+12}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{_inner(p)}</svg>'))
    return W(svg.side_by_side(*parts, gap=gap))


# ---------------------------------------------------------------- shapes
def shape(pts, s=1.0, fill=FILL, pad=8, marks=(), mr=20, letters=None, fs=26):
    """a plain polygon from points (any units, y down), scaled by s; marks = vertex indexes that get an angle mark
    (a square for a right angle, else an arc)."""
    P = [(x * s, y * s) for x, y in pts]
    if letters: pad += fs + 8
    x0, y0 = min(p[0] for p in P) - pad, min(p[1] for p in P) - pad
    x1, y1 = max(p[0] for p in P) + pad, max(p[1] for p in P) + pad
    Q = [(x - x0, y - y0) for x, y in P]
    b = f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in Q)}" fill="{fill}" stroke="{INK}" stroke-width="4" stroke-linejoin="round" data-cell="0"/>'
    n = len(Q)
    for i in marks:
        v, a, c = Q[i], Q[i - 1], Q[(i + 1) % n]
        u1 = _unit(a, v); u2 = _unit(c, v)
        dot = u1[0] * u2[0] + u1[1] * u2[1]
        if abs(dot) < 1e-3:
            k = mr * 0.75
            b += (f'<polyline points="{v[0]+k*u1[0]:.1f},{v[1]+k*u1[1]:.1f} {v[0]+k*(u1[0]+u2[0]):.1f},{v[1]+k*(u1[1]+u2[1]):.1f} '
                  f'{v[0]+k*u2[0]:.1f},{v[1]+k*u2[1]:.1f}" fill="none" stroke="{RED}" stroke-width="3"/>')
        else:
            s1 = (v[0] + mr * u1[0], v[1] + mr * u1[1]); s2 = (v[0] + mr * u2[0], v[1] + mr * u2[1])
            cross = u1[0] * u2[1] - u1[1] * u2[0]
            b += f'<path d="M{s1[0]:.1f},{s1[1]:.1f} A{mr},{mr} 0 0 {1 if cross > 0 else 0} {s2[0]:.1f},{s2[1]:.1f}" fill="none" stroke="{RED}" stroke-width="3"/>'
    if letters:
        cx, cy = sum(q[0] for q in Q) / n, sum(q[1] for q in Q) / n
        for i, t in enumerate(letters):
            u = _unit(Q[i], (cx, cy))
            b += T(Q[i][0] + u[0] * (fs * 0.9), Q[i][1] + u[1] * (fs * 0.9) + fs * 0.35, t, fs, col="#1f4e8c")
    return svg._svg(round(x1 - x0), round(y1 - y0), b)


def _unit(p, v):
    dx, dy = p[0] - v[0], p[1] - v[1]
    L = math.hypot(dx, dy)
    return dx / L, dy / L


def interior_angles(pts):
    """interior angles in degrees of a simple polygon (points y down), to check answers."""
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    out = []
    for i in range(n):
        a, v, c = pts[i - 1], pts[i], pts[(i + 1) % n]
        a1 = math.atan2(a[1] - v[1], a[0] - v[0]); a2 = math.atan2(c[1] - v[1], c[0] - v[0])
        d = math.degrees(a1 - a2) % 360
        out.append(round(d if area > 0 else 360 - d, 1))
    return out


def reg(n, r=50, start=-90):
    return [(r * math.cos(math.radians(start + i * 360 / n)), r * math.sin(math.radians(start + i * 360 / n))) for i in range(n)]


SHAPES = {
    "square": [(0, 0), (90, 0), (90, 90), (0, 90)],
    "rectangle": [(0, 0), (130, 0), (130, 76), (0, 76)],
    "right triangle": [(0, 0), (0, 96), (110, 96)],
    "equilateral triangle": [(55, 0), (110, 95.3), (0, 95.3)],
    "parallelogram": [(36, 0), (140, 0), (104, 80), (0, 80)],
    "trapezoid": [(32, 0), (98, 0), (130, 80), (0, 80)],
    "obtuse triangle": [(0, 55), (55, 0), (175, 55)],
    "hexagon": reg(6, 55, 0),
    "pentagon": reg(5, 56),
    "kite": [(50, 0), (100, 40), (50, 120), (0, 40)],
}


def shapes_lettered(names, per_row=4, cell=150, s=1.0, **kw):
    return lettered([shape(SHAPES[n], s=s) for n in names], per_row=per_row, cell=cell, **kw)
