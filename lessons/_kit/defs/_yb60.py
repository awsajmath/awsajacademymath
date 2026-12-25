"""Shared helpers for year batch yb60 (G4 W28: lengths and angles in shapes, estimate angles, two-way tables, angles
on a straight line; G5 W28: angles in special triangles, draw shapes accurately, line graphs; G1 W29: make equal
groups; G5 W29: points in four quadrants, problems with coordinates). Not a lesson (the leading underscore keeps it
from auto-loading). Re-exports the yb56 note and sheet helpers and adds big, plain pictures: a general labeled
figure (sides, angle arcs, right-angle squares, equal-side dashes, diagonals), angles on a straight line, triangles
drawn from their angles, two-way tables with write-in cells, line graphs (one or two lines, a key, or blank axes to
draw on), four-quadrant coordinate grids and plain drawing spaces. Every picture uses svg._svg."""
import math
import svg
from lessons import BOX, SBOX, yes_no  # noqa: F401
from defs._yb56 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, choices, TF, wq, Wm, calc, mc,  # noqa: F401
                        angle, angles_row, protractor, draw_space, table, svgw, T, INK, RED, YEL, GRN, BLU, W, nc, tf_rows)
from defs._yb43 import plates, loose, labeled  # noqa: F401
from defs._yb57 import ring_rows, ring_grid  # noqa: F401
from defs._yb18 import dice  # noqa: F401

FILL = "#e3eefa"
_UQ = [0]


def uniq(out):
    """a picture whose content differs from others of the same size gets its own viewBox width (a hair wider), so the
    sheet does not print it at the size of the smallest same-shaped picture on the page."""
    import re
    _UQ[0] += 1
    m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', out)
    if not m: return out
    w = float(m.group(1)) + _UQ[0] * 0.01
    return out.replace(m.group(0), f'viewBox="0 0 {w:.2f} {m.group(2)}"', 1)
ORANGE = "#e07b00"
PURP = "#7b3fb5"


def _u(p, q):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy) or 1
    return dx / L, dy / L


def _amark(V, P1, P2, label=None, right=False, r=34, fs=28, col=BLU, lr=None, fit=False):
    """the mark for the angle at V between rays V->P1 and V->P2 (the smaller turn): a square when right, else an arc;
    the label sits on the bisector, just outside the arc. fit=True (picture fixes, G5): a narrow angle pushes its
    label further along the bisector until the label fits between the two sides (default off: unchanged)."""
    u1, u2 = _u(V, P1), _u(V, P2)
    b = ""
    if right:
        q = r * 0.62
        a = (V[0] + u1[0] * q, V[1] + u1[1] * q)
        c = (V[0] + u2[0] * q, V[1] + u2[1] * q)
        m = (a[0] + u2[0] * q, a[1] + u2[1] * q)
        b += f'<path d="M{a[0]:.1f},{a[1]:.1f} L{m[0]:.1f},{m[1]:.1f} L{c[0]:.1f},{c[1]:.1f}" fill="none" stroke="{col}" stroke-width="3"/>'
    else:
        a = (V[0] + u1[0] * r, V[1] + u1[1] * r)
        c = (V[0] + u2[0] * r, V[1] + u2[1] * r)
        cross = u1[0] * u2[1] - u1[1] * u2[0]
        sweep = 1 if cross > 0 else 0
        b += f'<path d="M{a[0]:.1f},{a[1]:.1f} A{r},{r} 0 0 {sweep} {c[0]:.1f},{c[1]:.1f}" fill="none" stroke="{col}" stroke-width="3.2"/>'
    if label:
        bx, by = u1[0] + u2[0], u1[1] + u2[1]
        L = math.hypot(bx, by) or 1
        bx, by = bx / L, by / L
        d = lr or (r + fs * 0.95)
        if fit and not lr:
            th = math.acos(max(-1.0, min(1.0, u1[0] * u2[0] + u1[1] * u2[1])))
            half = max(0.3 * fs * len(str(label)), 0.42 * fs) + 6
            d = max(d, half / max(math.sin(th / 2), 0.2))
        b += T(V[0] + bx * d, V[1] + by * d + fs * 0.35, label, fs, fill=RED if label in ("a", "b", "c", "d", "?") else col)
    return b


def _ticks(P, Q, n, L=13, col=INK):
    mx, my = (P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2
    ux, uy = _u(P, Q)
    nx, ny = -uy, ux
    b = ""
    for k in range(n):
        o = (k - (n - 1) / 2) * 9
        cx, cy = mx + ux * o, my + uy * o
        b += f'<line x1="{cx - nx * L:.1f}" y1="{cy - ny * L:.1f}" x2="{cx + nx * L:.1f}" y2="{cy + ny * L:.1f}" stroke="{col}" stroke-width="3"/>'
    return b


def fig(pts, sides=None, angs=None, right=(), ticks=None, lines=(), marks=(), fill=FILL, fs=28, ar=34, pad=None,
        verts=None, write=False, dashed=(), closed=True, afs=None, afit=False):
    """a labeled figure. pts: polygon corners (x, y), y down. sides: {i: "8 cm"} on side i (pts[i] to pts[i+1]),
    written outside the shape. angs: {i: "60°" or "a"} at corner i (inside, with an arc). right: corners with a
    right-angle square. tick marks: {i: n} equal-side dashes. lines: extra segments ((x, y), (x, y)) such as diagonals.
    marks: extra angle marks (V, P1, P2, label, right). verts: corner letters {i: "A"}."""
    n = len(pts)
    cx = sum(p[0] for p in pts) / n
    cy = sum(p[1] for p in pts) / n
    afs = afs or fs
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ml = max([len(str(t)) for t in (sides or {}).values()] + [2])
    pad = pad if pad is not None else max(fs * 2.6, fs * 0.6 + 0.55 * fs * ml + 16)
    ox, oy = pad - min(xs), pad - min(ys)
    P = [(x + ox, y + oy) for x, y in pts]
    C = (cx + ox, cy + oy)
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in P)
    tag = "polygon" if closed else "polyline"
    b = f'<{tag} points="{d}" fill="{fill if closed else "none"}" stroke="{INK}" stroke-width="4" stroke-linejoin="round" data-cell="0"/>'
    for (p, q) in lines:
        p2, q2 = (p[0] + ox, p[1] + oy), (q[0] + ox, q[1] + oy)
        b += f'<line x1="{p2[0]:.1f}" y1="{p2[1]:.1f}" x2="{q2[0]:.1f}" y2="{q2[1]:.1f}" stroke="{INK}" stroke-width="3.4"/>'
    for (p, q) in dashed:
        p2, q2 = (p[0] + ox, p[1] + oy), (q[0] + ox, q[1] + oy)
        b += f'<line x1="{p2[0]:.1f}" y1="{p2[1]:.1f}" x2="{q2[0]:.1f}" y2="{q2[1]:.1f}" stroke="{INK}" stroke-width="3" stroke-dasharray="9 7"/>'
    for i, nn in (ticks or {}).items():
        b += _ticks(P[i], P[(i + 1) % n], nn)
    for i in range(n):
        if not closed and i in (0, n - 1):
            continue
        V, A, B_ = P[i], P[i - 1], P[(i + 1) % n]
        lab = (angs or {}).get(i)
        if i in right:
            b += _amark(V, A, B_, None, True, ar)
            if lab:
                b += _amark(V, A, B_, lab, False, 0.01, afs, lr=ar + afs)
        elif lab:
            b += _amark(V, A, B_, lab, False, ar, afs, fit=afit)
    for m in marks:
        V, P1, P2 = [(q[0] + ox, q[1] + oy) for q in m[:3]]
        lab = m[3] if len(m) > 3 else None
        rt = m[4] if len(m) > 4 else False
        b += _amark(V, P1, P2, lab, rt, ar, afs)
    for i, t in (sides or {}).items():
        p, q = P[i], P[(i + 1) % n]
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        ux, uy = _u(p, q)
        nx, ny = uy, -ux
        if (mx - C[0]) * nx + (my - C[1]) * ny < 0:
            nx, ny = -nx, -ny
        off = fs * 0.6 + abs(nx) * fs * 0.55 * len(str(t)) / 2 + 8
        b += T(mx + nx * off, my + ny * off + fs * 0.35, t, fs)
    for i, t in (verts or {}).items():
        ux, uy = _u(C, P[i])
        b += T(P[i][0] + ux * fs * 0.9, P[i][1] + uy * fs * 0.9 + fs * 0.35, t, fs, fill=INK)
    out = uniq(tight(b))
    return W(out) if write else nc(out)


def tight(b, m=8):
    """an svg cropped to what is drawn (lines, shapes and text), with a small margin."""
    import re
    X, Y = [], []
    for t in re.finditer(r'<line [^>]*>', b):
        a = dict(re.findall(r'(x1|y1|x2|y2)="([-0-9.]+)"', t.group(0)))
        X += [float(a["x1"]), float(a["x2"])]; Y += [float(a["y1"]), float(a["y2"])]
    for t in re.finditer(r'points="([^"]+)"', b):
        for q in t.group(1).split():
            x, y = q.split(","); X.append(float(x)); Y.append(float(y))
    for t in re.finditer(r' d="([^"]+)"', b):
        nums = [float(v) for v in re.findall(r'-?[0-9.]+', re.sub(r'A[-0-9., ]+? [01] [01] ', 'L', t.group(1)))]
        X += nums[0::2]; Y += nums[1::2]
    for t in re.finditer(r'<text x="([-0-9.]+)" y="([-0-9.]+)"[^>]*font-size="([0-9.]+)"[^>]*text-anchor="(\w+)"[^>]*>([^<]*)</text>', b):
        x, y, f, an, txt = float(t.group(1)), float(t.group(2)), float(t.group(3)), t.group(4), t.group(5)
        w = 0.58 * f * len(txt)
        x0 = x - w / 2 if an == "middle" else (x - w if an == "end" else x)
        X += [x0, x0 + w]; Y += [y - f * 0.8, y + f * 0.25]
    x0, y0 = min(X) - m, min(Y) - m
    return svg._svg(round(max(X) - x0 + m), round(max(Y) - y0 + m), f'<g transform="translate({-x0:.1f},{-y0:.1f})">{b}</g>')


# ---------------------------------------------------------------- angles on a straight line
def sline(degs, labels, R=200, fs=42, right=(), letters=None):
    """a straight line with a point on it and rays: the angles (degrees, left to right as drawn from the right arm
    counterclockwise) sum to 180. labels: one per angle ("70°", "a", "" ). right: angle indexes that are 90°."""
    assert abs(sum(degs) - 180) < 0.01, degs
    O = (R + 30, R * 0.92 + 26)
    b = (f'<line x1="{O[0] - R - 10:.1f}" y1="{O[1]:.1f}" x2="{O[0] + R + 10:.1f}" y2="{O[1]:.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    cum = 0
    rays = [0]
    for d in degs[:-1]:
        cum += d
        rays.append(cum)
    rays.append(180)
    pts = [(O[0] + R * math.cos(math.radians(a)), O[1] - R * math.sin(math.radians(a))) for a in rays]
    for a, p in zip(rays[1:-1], pts[1:-1]):
        b += f'<line x1="{O[0]:.1f}" y1="{O[1]:.1f}" x2="{p[0]:.1f}" y2="{p[1]:.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    for i, d in enumerate(degs):
        small = d < 35
        r = (46 if not small else 70) + (14 if i % 2 else 0)
        lab = labels[i] if i < len(labels) else ""
        if i in right:
            b += _amark(O, pts[i], pts[i + 1], None, True, 44)
            if lab:
                b += _amark(O, pts[i], pts[i + 1], lab, False, 0.01, fs, lr=44 + fs * 1.1)
        else:
            b += _amark(O, pts[i], pts[i + 1], lab or None, False, r, fs, lr=r + fs * (1.25 if small else 1.0))
    b += f'<circle cx="{O[0]:.1f}" cy="{O[1]:.1f}" r="6" fill="{INK}" data-cell="0"/>'
    return nc(uniq(svg._svg(round(2 * R + 60), round(O[1] + 20), b)))


def tri(A, B, base=320, labels=("", "", ""), ticks=None, right=(), sides=None, fs=32, verts=None, flip=False, afit=False):
    """a triangle drawn from its base angles A (left) and B (right), base horizontal at the bottom. labels: at
    (left, right, top). tick marks: {side: n} with sides 0 = base, 1 = right side, 2 = left side."""
    A, B = min(max(A, 33), 62), min(max(B, 33), 62)       # drawn not to scale: no very thin triangles
    C = 180 - A - B
    a, bb = math.radians(A), math.radians(B)
    # top vertex from the left corner: distance along the left side
    ls = base * math.sin(bb) / math.sin(math.radians(C))
    top = (ls * math.cos(a), -ls * math.sin(a))
    pts = [(0, 0), (base, 0), top]
    if flip:
        pts = [(x, -y) for x, y in pts]
    angs = {i: t for i, t in enumerate(labels) if t}
    return fig(pts, angs=angs, ticks=ticks, right=right, sides=sides, fs=fs, verts=verts, ar=40, afit=afit)


# ---------------------------------------------------------------- tables
def ttable(head, rows, cw=None, rh=64, fs=40, hfill="#dcebfa", lfill="#eef5ec"):
    """a two-way table. head: column titles (first is the corner, often ""). rows: [[label, cells...]]. A cell that
    is None is an empty write-in box; "a", "b"... are red letters to find. The first column is shaded."""
    nc_ = len(head)
    cw = cw or [165] + [110] * (nc_ - 1)
    Wd, Hd = sum(cw) + 8, rh * (len(rows) + 1) + 8
    b = ""
    write = False
    y = 4
    for r, cells in enumerate([head] + rows):
        x = 4
        for c, t in enumerate(cells):
            f = hfill if r == 0 else (lfill if c == 0 else "white")
            if t is None:
                write = True
                b += f'<rect x="{x}" y="{y}" width="{cw[c]}" height="{rh}" fill="#fffbe0" stroke="{INK}" stroke-width="2.4" data-cell="1"/>'
            else:
                b += f'<rect x="{x}" y="{y}" width="{cw[c]}" height="{rh}" fill="{f}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
                red = str(t) in ("a", "b", "c", "d", "?")
                f0 = fs if r and c else (fs - 6 if c else fs - 8)
                f0 = min(f0, (cw[c] - 12) / (0.56 * max(1, len(str(t)))))
                b += T(x + cw[c] / 2, y + rh / 2 + f0 * 0.35, t, round(f0, 1), fill=RED if red else INK,
                       w="700" if (r == 0 or c == 0 or red) else "400")
            x += cw[c]
        y += rh
    out = svg._svg(Wd, Hd, b)
    return W(out) if write else nc(out)


# ---------------------------------------------------------------- line graphs
def lgraph(xs, series, ymax, ystep, xtitle="", ytitle="", title=None, cw=None, ph=300, fs=24, minor=None, key=None,
           pts_only=False, blank=False, title_boxes=False, ymin=0, hl=None):
    """a line graph on squared paper. xs: x labels. series: [(ys, color), ...]; None in ys = no point. ystep: the y
    label step; minor: grid lines every `minor` (default ystep). key: names for the series (a key box).
    blank=True: axes and grid only, students plot. title_boxes=True: empty boxes where the axis titles go.
    hl: (i, color) a dashed guide from x i up to the line and across to the y axis (read a point)."""
    minor = minor or ystep
    n = len(xs)
    cw = cw or max(56, min(90, 560 // max(1, n - 1 if n > 1 else 1)))
    ylw = fs * 0.62 * len(str(ymax)) + 14
    x0 = ylw + (fs + 22 if (ytitle or title_boxes) else 10)
    y0 = 14 + (fs + 18 if title else 0) + (fs + 22 if key else 0)
    Wd = cw * (n - 1) + 30
    rm = max(14, fs * 0.3 * max(len(str(x)) for x in xs) - 15)
    sc = ph / (ymax - ymin)
    Y = lambda v: y0 + ph - (v - ymin) * sc
    X = lambda i: x0 + 15 + i * cw
    b = f'<rect x="{x0}" y="{y0}" width="{Wd}" height="{ph}" fill="white" data-cell="0"/>'
    v = ymin
    k = 0
    while v <= ymax + 1e-9:
        major = abs(((v - ymin) / ystep) - round((v - ymin) / ystep)) < 1e-9
        b += f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x0 + Wd}" y2="{Y(v):.1f}" stroke="#b9c6d3" stroke-width="{1.6 if major else 0.9}"/>'
        if major:
            lab = f"{v:g}"
            b += T(x0 - 8, Y(v) + fs * 0.35, lab, fs, w="400", anchor="end")
        k += 1
        v = ymin + k * minor
    for i in range(n):
        b += f'<line x1="{X(i):.1f}" y1="{y0}" x2="{X(i):.1f}" y2="{y0 + ph}" stroke="#b9c6d3" stroke-width="1.2"/>'
        b += T(X(i), y0 + ph + fs + 6, xs[i], fs, w="400")
    b += (f'<line x1="{x0}" y1="{y0 + ph}" x2="{x0 + Wd}" y2="{y0 + ph}" stroke="{INK}" stroke-width="3"/>'
          f'<line x1="{x0}" y1="{y0 - 4}" x2="{x0}" y2="{y0 + ph}" stroke="{INK}" stroke-width="3"/>')
    if hl is not None:
        i, ys_ = hl[0], series[hl[1] if len(hl) > 1 else 0][0]
        b += (f'<path d="M{X(i):.1f},{y0 + ph} L{X(i):.1f},{Y(ys_[i]):.1f} L{x0},{Y(ys_[i]):.1f}" fill="none" stroke="{RED}" '
              f'stroke-width="3" stroke-dasharray="8 6"/>')
    if not blank:
        for ys, col in series:
            p = [(X(i), Y(v)) for i, v in enumerate(ys) if v is not None]
            if not pts_only:
                b += f'<polyline points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in p)}" fill="none" stroke="{col}" stroke-width="4.5"/>'
            for a, c in p:
                b += (f'<line x1="{a - 7:.1f}" y1="{c - 7:.1f}" x2="{a + 7:.1f}" y2="{c + 7:.1f}" stroke="{col}" stroke-width="3.4"/>'
                      f'<line x1="{a - 7:.1f}" y1="{c + 7:.1f}" x2="{a + 7:.1f}" y2="{c - 7:.1f}" stroke="{col}" stroke-width="3.4"/>')
    H = y0 + ph + fs + 14
    if xtitle:
        b += T(x0 + Wd / 2, H + fs, xtitle, fs, w="700")
        H += fs + 12
    elif title_boxes:
        b += f'<rect x="{x0 + Wd / 2 - 130:.1f}" y="{H + 2}" width="260" height="{fs + 22}" fill="white" stroke="{INK}" stroke-width="2.2" data-cell="1"/>'
        H += fs + 30
    if ytitle:
        b += (f'<text x="{fs * 0.9:.1f}" y="{y0 + ph / 2:.1f}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="{INK}" '
              f'text-anchor="middle" transform="rotate(-90 {fs * 0.9:.1f} {y0 + ph / 2:.1f})">{ytitle}</text>')
    elif title_boxes:
        b += f'<rect x="4" y="{y0 + ph / 2 - 110:.1f}" width="{fs + 18}" height="220" fill="white" stroke="{INK}" stroke-width="2.2" data-cell="1"/>'
    if title:
        b += T(x0 + Wd / 2, 14 + fs, title, fs + 2, w="700")
    if key:
        kx = x0 + 10
        ky = y0 - fs - 14
        for (ys, col), name in zip(series, key):
            b += f'<line x1="{kx}" y1="{ky + 2}" x2="{kx + 34}" y2="{ky + 2}" stroke="{col}" stroke-width="5"/>'
            b += T(kx + 42, ky + fs * 0.35 + 2, name, fs - 2, w="700", anchor="start")
            kx += 60 + len(name) * fs * 0.55
    out = uniq(svg._svg(round(x0 + Wd + rm), round(H + 4), b))
    return W(out) if (blank or title_boxes) else nc(out)


# ---------------------------------------------------------------- coordinate grids
MARK = "#333333"          # grid marks: neutral dark (Tim, 5 Dec evening)


def _neutral(c):
    """a red or blue mark colour -> MARK (the slides' axes are blue x, red y); any other colour stays."""
    import re
    m = re.fullmatch(r"#([0-9a-fA-F]{2})([0-9a-fA-F]{2})([0-9a-fA-F]{2})", c or "")
    if not m:
        return MARK if c in ("red", "blue") else c
    r, g, b_ = (int(x, 16) for x in m.groups())
    return MARK if (r > 150 and g < 110 and b_ < 110) or (b_ > 150 and r < 110 and g < 170) else c


def qgrid(n=6, cell=34, pts=None, polys=(), lines=(), fs=19, write=False, quads=False, m=None, step=1, plot=(),
          ny=None):
    """a four-quadrant coordinate grid from -n to n on x (and -ny to ny on y). pts: {"A": (x, y)} crosses with
    letters. polys: [[(x, y), ...]] shapes. lines: [((x, y), (x, y), color)]. quads: write the quadrant names.
    plot: points already marked as dots (no letter). Marks (points, letters, shapes, lines) are a neutral dark
    colour (Tim, 5 Dec evening): on the slides the axes are blue (x) and red (y), so nothing else is red or blue;
    a red or blue colour asked for is drawn in MARK."""
    ny = ny or n
    pad = fs * 2 + 8
    Wd, Hd = 2 * n * cell, 2 * ny * cell
    X = lambda x: pad + (x + n) * cell
    Y = lambda y: pad + (ny - y) * cell
    b = f'<rect x="{pad}" y="{pad}" width="{Wd}" height="{Hd}" fill="white" data-cell="0"/>'
    for i in range(-n, n + 1):
        b += f'<line x1="{X(i)}" y1="{pad}" x2="{X(i)}" y2="{pad + Hd}" stroke="#b9c6d3" stroke-width="1.3"/>'
    for j in range(-ny, ny + 1):
        b += f'<line x1="{pad}" y1="{Y(j)}" x2="{pad + Wd}" y2="{Y(j)}" stroke="#b9c6d3" stroke-width="1.3"/>'
    b += (f'<line x1="{pad - 6}" y1="{Y(0)}" x2="{pad + Wd + 6}" y2="{Y(0)}" stroke="{INK}" stroke-width="3"/>'
          f'<line x1="{X(0)}" y1="{pad - 6}" x2="{X(0)}" y2="{pad + Hd + 6}" stroke="{INK}" stroke-width="3"/>')
    for i in range(-n, n + 1):
        if i and i % step == 0:
            b += T(X(i), Y(0) + fs + 4, f"{i}".replace("-", "−"), fs, w="400")
    for j in range(-ny, ny + 1):
        if j and j % step == 0:
            b += T(X(0) - 6, Y(j) + fs * 0.35, f"{j}".replace("-", "−"), fs, w="400", anchor="end")
    b += T(X(0) - 5, Y(0) + fs + 2, "0", fs - 2, w="400", anchor="end")
    b += T(pad + Wd + 2, Y(0) - 8, "x", fs + 4, anchor="end", fill=BLU)
    b += T(X(0) + 14, pad + fs * 0.3, "y", fs + 4, fill=BLU)
    if quads:
        q = [("1st", 1, 1), ("2nd", -1, 1), ("3rd", -1, -1), ("4th", 1, -1)]
        for t, sx, sy in q:
            b += (f'<rect x="{X(sx * n / 2) - 34:.1f}" y="{Y(sy * ny / 2) - 20:.1f}" width="68" height="36" rx="8" fill="#fff3c4" stroke="{ORANGE}" stroke-width="2" data-cell="0"/>'
                  + T(X(sx * n / 2), Y(sy * ny / 2) + 7, t, fs, fill=ORANGE))
    for poly in polys:
        col = MARK
        if isinstance(poly, tuple) and len(poly) == 2 and isinstance(poly[1], str):
            poly, col = poly
        col = _neutral(col)
        d = " ".join(f"{X(x)},{Y(y)}" for x, y in poly)
        b += f'<polygon points="{d}" fill="{col}" fill-opacity="0.18" stroke="{col}" stroke-width="3.4" data-cell="0"/>'
    for ln in lines:
        p, q_ = ln[0], ln[1]
        col = _neutral(ln[2] if len(ln) > 2 else MARK)
        b += f'<line x1="{X(p[0])}" y1="{Y(p[1])}" x2="{X(q_[0])}" y2="{Y(q_[1])}" stroke="{col}" stroke-width="3.6"/>'
    for x, y in plot:
        b += f'<circle cx="{X(x)}" cy="{Y(y)}" r="5.5" fill="{INK}" data-cell="0"/>'
    for name, (x, y) in (pts or {}).items():
        cx, cy = X(x), Y(y)
        b += (f'<line x1="{cx - 7}" y1="{cy - 7}" x2="{cx + 7}" y2="{cy + 7}" stroke="{MARK}" stroke-width="3.6"/>'
              f'<line x1="{cx - 7}" y1="{cy + 7}" x2="{cx + 7}" y2="{cy - 7}" stroke="{MARK}" stroke-width="3.6"/>')
        dx = 14 if x >= 0 else -14
        b += T(cx + dx, cy - 10, name, fs + 6, fill=MARK, anchor="start" if x >= 0 else "end")
    out = uniq(svg._svg(Wd + 2 * pad, Hd + 2 * pad, b))
    return W(out) if write else nc(out)


def qgrid1(n=8, cell=34, pts=None, polys=(), fs=19):
    """a first-quadrant grid 0 to n (recap)."""
    pad = fs * 2 + 8
    X = lambda x: pad + x * cell
    Y = lambda y: pad + (n - y) * cell
    b = ""
    for i in range(n + 1):
        b += (f'<line x1="{X(i)}" y1="{pad}" x2="{X(i)}" y2="{Y(0)}" stroke="#b9c6d3" stroke-width="1.3"/>'
              f'<line x1="{pad}" y1="{Y(i)}" x2="{X(n)}" y2="{Y(i)}" stroke="#b9c6d3" stroke-width="1.3"/>')
        b += T(X(i), Y(0) + fs + 4, i, fs, w="400") + (T(pad - 6, Y(i) + fs * .35, i, fs, w="400", anchor="end") if i else "")
    b += (f'<line x1="{pad}" y1="{Y(0)}" x2="{X(n) + 6}" y2="{Y(0)}" stroke="{INK}" stroke-width="3"/>'
          f'<line x1="{pad}" y1="{pad - 6}" x2="{pad}" y2="{Y(0)}" stroke="{INK}" stroke-width="3"/>')
    for poly in polys:
        b += f'<polygon points="{" ".join(f"{X(x)},{Y(y)}" for x, y in poly)}" fill="{MARK}" fill-opacity="0.18" stroke="{MARK}" stroke-width="3.4" data-cell="0"/>'
    for name, (x, y) in (pts or {}).items():
        cx, cy = X(x), Y(y)
        b += (f'<line x1="{cx - 7}" y1="{cy - 7}" x2="{cx + 7}" y2="{cy + 7}" stroke="{MARK}" stroke-width="3.6"/>'
              f'<line x1="{cx - 7}" y1="{cy + 7}" x2="{cx + 7}" y2="{cy - 7}" stroke="{MARK}" stroke-width="3.6"/>'
              + T(cx + 12, cy - 10, name, fs + 6, fill=MARK, anchor="start"))
    return nc(svg._svg(X(n) + pad, Y(0) + pad, b))


def nline(lo=-6, hi=6, unit=46, fs=26, arrow=None, boxes=()):
    """a number line with negative numbers (recap)."""
    x0, y = 26, 50
    n = hi - lo
    b = f'<line x1="{x0 - 10}" y1="{y}" x2="{x0 + n * unit + 10}" y2="{y}" stroke="{INK}" stroke-width="3.4"/>'
    for i in range(n + 1):
        v = lo + i
        x = x0 + i * unit
        b += f'<line x1="{x}" y1="{y - 12}" x2="{x}" y2="{y + 12}" stroke="{INK}" stroke-width="2.6"/>'
        if v in boxes:
            b += f'<rect x="{x - 20}" y="{y + 16}" width="40" height="{fs + 12}" fill="white" stroke="{INK}" stroke-width="2.2" data-cell="1"/>'
        else:
            b += T(x, y + 18 + fs, f"{v}".replace("-", "−"), fs, w="700" if v == 0 else "400")
    if arrow is not None:
        ax = x0 + (arrow - lo) * unit
        b += (f'<line x1="{ax}" y1="2" x2="{ax}" y2="{y - 18}" stroke="{RED}" stroke-width="4"/>'
              f'<polygon points="{ax},{y - 12} {ax - 8},{y - 26} {ax + 8},{y - 26}" fill="{RED}"/>')
    out = svg._svg(2 * x0 + n * unit, y + fs + 34, b)
    return W(out) if boxes else nc(out)


# ---------------------------------------------------------------- drawing spaces
def space(w=520, h=300):
    """a plain white space with a dashed border to draw in (with a ruler and a protractor)."""
    return W(svg._svg(w, h, f'<rect x="3" y="3" width="{w - 6}" height="{h - 6}" fill="white" stroke="#9aa6b2" stroke-width="2" stroke-dasharray="8 6" data-cell="1"/>'))


def sqgrid(cols=12, rows=8, cell=36, segs=(), pts=()):
    """squared paper (students draw on it). segs: [((c, r), (c, r))] lines already drawn, in grid units."""
    o = 6
    b = ""
    for c in range(cols + 1):
        b += f'<line x1="{o + c * cell}" y1="{o}" x2="{o + c * cell}" y2="{o + rows * cell}" stroke="#9fb4c8" stroke-width="1.5"/>'
    for r in range(rows + 1):
        b += f'<line x1="{o}" y1="{o + r * cell}" x2="{o + cols * cell}" y2="{o + r * cell}" stroke="#9fb4c8" stroke-width="1.5"/>'
    for (p, q) in segs:
        b += f'<line x1="{o + p[0] * cell}" y1="{o + p[1] * cell}" x2="{o + q[0] * cell}" y2="{o + q[1] * cell}" stroke="{BLU}" stroke-width="5" stroke-linecap="round"/>'
    for (c, r) in pts:
        b += f'<circle cx="{o + c * cell}" cy="{o + r * cell}" r="6" fill="{RED}"/>'
    return W(svg._svg(2 * o + cols * cell, 2 * o + rows * cell, b))


def bench(R=90, fs=28):
    """the benchmark angles 45°, 90°, 135°, 180° in a row, each labeled (estimate angles)."""
    pics = [angle(d, R=R) for d in (45, 90, 135, 180)]
    return _row(pics, gap=30, letters=["45°", "90°", "135°", "180°"], fs=fs)


def _wh(s):
    import re
    m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', s)
    return float(m.group(1)), float(m.group(2))


def _row(pics, gap=30, letters=None, fs=34):
    """pictures side by side, bottoms aligned; optional big letters under them."""
    import re
    ws = [_wh(p) for p in pics]
    H = max(h for _, h in ws)
    b = ""
    x = 0
    for p, (w, h) in zip(pics, ws):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p.strip())
        b += f'<g transform="translate({x:.1f},{H - h:.1f})">{inner}</g>'
        x += w + gap
    if letters:
        x = 0
        for (w, h), t in zip(ws, letters):
            b += T(x + w / 2, H + fs + 6, t, fs)
            x += w + gap
    out = svg._svg(round(x - gap), round(H + (fs + 14 if letters else 0)), b)
    return W(out) if any('data-write' in p[:200] for p in pics) else nc(out)


def row(pics, gap=30, letters=None, fs=34):
    return _row(pics, gap, letters, fs)
