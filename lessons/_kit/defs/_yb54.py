"""Shared helpers for year batch yb54 (G4 W23 estimate area, cubic centimetres; G5 W23 area of a parallelogram,
volume counting cubes, volume of a rectangular prism; K W24 represent objects; G2 W24 interpret bar charts, turns and angles,
compare angles, right angles). Not a lesson (the leading underscore keeps it from auto-loading).
Big, plain pictures for SPED / ELL students: curved shapes on a square grid (with their area worked out, so the
answers are right), parallelograms on a grid and with labels, isometric dot paper, bar charts (vertical and
horizontal), angles from two rays, right-angle checkers, compass turns and clocks. Every picture uses svg._svg."""
import math
import lessons  # noqa: F401  (load lessons first, so the shared helper modules import cleanly)
import svg
from defs._cc_b6 import cubes, box  # noqa: F401
from defs._yb37 import fr, frs, big, calc, Wm, vis, W, sf, choices, tf_rows, big_boxes, finish, BOX, mc  # noqa: F401
from defs._yb18 import N, attach, finish_warm, guide, gd, nc  # noqa: F401

F = 'font-family="Andika, sans-serif"'
INK = "#222"
RED, YEL, GRN, BLU, ORA, PUR = "#d62828", "#f2c300", "#3f9b3a", "#2f6fd1", "#ef8a17", "#8e5bc2"
SHADE = "#bfe0f5"
GRIDC = "#9aa5b1"


def T(x, y, t, fs=24, w="700", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


# ---------------------------------------------------------------- area: shapes on a square grid
def _cr_path(pts):
    """a closed smooth path through pts (Catmull-Rom as cubic Bezier). Returns (d, sampled points)."""
    n = len(pts)
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f} "
    samp = []
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} "
        for k in range(24):
            t = k / 24
            a, b, c, e = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3
            samp.append((a * p1[0] + b * c1[0] + c * c2[0] + e * p2[0], a * p1[1] + b * c1[1] + c * c2[1] + e * p2[1]))
    return d + "Z", samp


def _area(poly):
    return abs(sum(poly[i][0] * poly[i - 1][1] - poly[i - 1][0] * poly[i][1] for i in range(len(poly)))) / 2


def grid_shape(cols, rows, pts, cell=40, curved=True, fill=SHADE, scale="1 cm", nums=None, fs=20, write=False):
    """a shape on a square grid. pts in grid units (x right, y down). curved: a smooth closed curve through pts;
    else a polygon. scale: the label for one square side (shown on the top-left square). nums: {(c, r): n} small
    numbers in squares (counted squares). Returns (svg, area in squares)."""
    top, left = (40 if scale else 8), (74 if scale else 8)
    P = [(left + x * cell, top + y * cell) for x, y in pts]
    if curved:
        d, samp = _cr_path(P)
    else:
        d, samp = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in P) + " Z", P
    area = _area(samp) / cell / cell
    b = f'<rect x="{left}" y="{top}" width="{cols * cell}" height="{rows * cell}" fill="white"/>'
    b += f'<path d="{d}" fill="{fill}" fill-opacity="0.85" stroke="none"/>'
    for c in range(cols + 1):
        b += f'<line x1="{left + c * cell}" y1="{top}" x2="{left + c * cell}" y2="{top + rows * cell}" stroke="{GRIDC}" stroke-width="1.5"/>'
    for r in range(rows + 1):
        b += f'<line x1="{left}" y1="{top + r * cell}" x2="{left + cols * cell}" y2="{top + r * cell}" stroke="{GRIDC}" stroke-width="1.5"/>'
    b += f'<path d="{d}" fill="none" stroke="#1f4e8c" stroke-width="3.2" stroke-linejoin="round"/>'
    for (c, r), n in (nums or {}).items():
        b += T(left + c * cell + cell / 2, top + r * cell + cell / 2 + fs * 0.36, n, fs)
    if scale:
        b += (f'<path d="M{left},{top - 12} v-8 M{left},{top - 16} H{left + cell} M{left + cell},{top - 12} v-8" stroke="{INK}" stroke-width="2" fill="none"/>'
              + T(left + cell / 2, top - 22, scale, 18)
              + f'<path d="M{left - 12},{top} h-8 M{left - 16},{top} V{top + cell} M{left - 12},{top + cell} h-8" stroke="{INK}" stroke-width="2" fill="none"/>'
              + T(left - 22, top + cell / 2 + 6, scale, 18, anchor="end"))
    s = svg._svg(left + cols * cell + 8, top + rows * cell + 8, b)
    return (W(s) if write else nc(s)), area


def _inside(pt, poly):
    x, y = pt
    c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i - 1], poly[i]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def coverage(cols, rows, pts, curved=True, n=12):
    """how much of each grid square the shape covers (0 to 1), from n x n sample points. Returns
    (whole squares, part squares at least half covered, part squares under half covered, exact area)."""
    if curved:
        _, samp = _cr_path(list(pts))
    else:
        samp = list(pts)
    whole = big_ = small = 0
    for c in range(cols):
        for r in range(rows):
            k = sum(_inside((c + (i + 0.5) / n, r + (j + 0.5) / n), samp) for i in range(n) for j in range(n)) / n / n
            if k > 0.97: whole += 1
            elif k >= 0.5: big_ += 1
            elif k > 0.03: small += 1
    return whole, big_, small, _area(samp)


def blank_grid(cols, rows, cell=34, scale="1 cm"):
    s, _ = grid_shape(cols, rows, [(0, 0), (0, 0), (0, 0)], cell=cell, curved=False, scale=scale)
    return W(s)


# ---------------------------------------------------------------- parallelograms
def para_grid(b, h, off, cols=None, rows=None, cell=40, cut=False, show_h=False, fill=SHADE, scale="1 cm", flip=False):
    """a parallelogram on a square grid: base b squares, height h squares, top edge shifted off squares to the right.
    cut: shade the left triangle in yellow and draw it dashed on the right (it moves over to make a rectangle).
    show_h: the dashed perpendicular height with a right-angle mark."""
    cols = cols or b + off + 2
    rows = rows or h + 2
    x0, y0 = 1, rows - 1
    top, left = (40 if scale else 8), (74 if scale else 8)
    X = lambda x: left + x * cell
    Y = lambda y: top + y * cell
    pts = [(x0, y0), (x0 + b, y0), (x0 + b + off, y0 - h), (x0 + off, y0 - h)]
    if flip:
        pts = [(x0 + off, y0), (x0 + b + off, y0), (x0 + b, y0 - h), (x0, y0 - h)]
    poly = lambda ps, f, extra="": (f'<polygon points="{" ".join(f"{X(a):.1f},{Y(c):.1f}" for a, c in ps)}" fill="{f}" '
                                    f'stroke="#1f4e8c" stroke-width="3.2" stroke-linejoin="round" {extra}/>')
    g = f'<rect x="{left}" y="{top}" width="{cols * cell}" height="{rows * cell}" fill="white"/>'
    g += poly(pts, fill)
    if cut and not flip:
        g += poly([(x0, y0), (x0 + off, y0), (x0 + off, y0 - h)], "#ffe08a")
        g += poly([(x0 + b, y0), (x0 + b + off, y0), (x0 + b + off, y0 - h)], "#fff3c4", 'stroke-dasharray="9 6"')
    for c in range(cols + 1):
        g += f'<line x1="{X(c)}" y1="{top}" x2="{X(c)}" y2="{Y(rows)}" stroke="{GRIDC}" stroke-width="1.3"/>'
    for r in range(rows + 1):
        g += f'<line x1="{left}" y1="{Y(r)}" x2="{X(cols)}" y2="{Y(r)}" stroke="{GRIDC}" stroke-width="1.3"/>'
    g += f'<polygon points="{" ".join(f"{X(a):.1f},{Y(c):.1f}" for a, c in pts)}" fill="none" stroke="#1f4e8c" stroke-width="3.4"/>'
    if show_h:
        hx = x0 + off if not flip else x0 + off
        g += (f'<line x1="{X(hx)}" y1="{Y(y0)}" x2="{X(hx)}" y2="{Y(y0 - h)}" stroke="{RED}" stroke-width="3.2" stroke-dasharray="9 6"/>'
              f'<path d="M{X(hx) + 14},{Y(y0)} v-14 h-14" fill="none" stroke="{RED}" stroke-width="2.4"/>')
    if scale:
        g += (f'<path d="M{left},{top - 12} v-8 M{left},{top - 16} H{left + cell} M{left + cell},{top - 12} v-8" stroke="{INK}" stroke-width="2" fill="none"/>'
              + T(left + cell / 2, top - 22, scale, 18)
              + f'<path d="M{left - 12},{top} h-8 M{left - 16},{top} V{top + cell} M{left - 12},{top + cell} h-8" stroke="{INK}" stroke-width="2" fill="none"/>'
              + T(left - 22, top + cell / 2 + 6, scale, 18, anchor="end"))
    return nc(svg._svg(X(cols) + 8, Y(rows) + 8, g))


def para_lab(base, height, slant=None, unit="cm", w=330, hpx=150, off=80, fs=26, ask=None, fill=SHADE):
    """a labelled parallelogram (not to scale): base under it, the dashed perpendicular height in red with a right-angle
    mark, the slant side label on the left (if given). ask: 'base' or 'height' shows a ? for that length."""
    x0, y0 = 30, 26 + hpx
    pts = [(x0, y0), (x0 + w, y0), (x0 + w + off, y0 - hpx), (x0 + off, y0 - hpx)]
    b = f'<polygon points="{" ".join(f"{a},{c}" for a, c in pts)}" fill="{fill}" stroke="#1f4e8c" stroke-width="3.4" stroke-linejoin="round"/>'
    hx = x0 + w + off - 60 if off >= 0 else x0 + 40
    hx = x0 + off + 70
    b += (f'<line x1="{hx}" y1="{y0}" x2="{hx}" y2="{y0 - hpx}" stroke="{RED}" stroke-width="3.2" stroke-dasharray="9 6"/>'
          f'<path d="M{hx + 16},{y0} v-16 h-16" fill="none" stroke="{RED}" stroke-width="2.6"/>')
    bl = "?" if ask == "base" else f"{base} {unit}"
    hl = "?" if ask == "height" else f"{height} {unit}"
    b += T(x0 + w / 2, y0 + fs + 10, bl, fs)
    b += T(hx + 12, y0 - hpx / 2 + 8, hl, fs, fill=RED, anchor="start")
    extra = 0
    if slant:
        b += T(x0 + off / 2 - 10, y0 - hpx / 2 + 8, f"{slant} {unit}", fs, anchor="end")
        extra = 0
    W_ = x0 + w + off + 20
    s = svg._svg(W_ + 10, y0 + fs + 22, b)
    if slant:   # shift right so the slant label fits on the left
        sh = 110
        s = svg._svg(W_ + 10 + sh, y0 + fs + 22, f'<g transform="translate({sh},0)">{b}</g>')
    return nc(s)


def rect_lab(base, height, unit="cm", w=300, hpx=140, fs=26):
    b = (f'<rect x="20" y="20" width="{w}" height="{hpx}" fill="{SHADE}" stroke="#1f4e8c" stroke-width="3.4"/>'
         + T(20 + w / 2, 20 + hpx + fs + 10, f"{base} {unit}", fs) + T(20 + w + 12, 20 + hpx / 2 + 8, f"{height} {unit}", fs, anchor="start"))
    return nc(svg._svg(w + 140, hpx + fs + 40, b))


# ---------------------------------------------------------------- volume: isometric dot paper, cubes
def iso_dots(cols=12, rows=9, s=36):
    """isometric dot paper (a triangle lattice): students draw solids on it."""
    dx, dy = s * math.sqrt(3) / 2, s / 2
    b = ""
    for c in range(cols):
        for r in range(rows):
            x = 16 + c * dx
            y = 16 + r * s + (dy if c % 2 else 0)
            b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="#5a6b7b"/>'
    return W(svg._svg(32 + (cols - 1) * dx, 32 + (rows - 1) * s + dy, b))


def solid(*blocks, s=34, col="A"):
    """unit cubes: each block = (x0, y0, z0, x1, y1, z1) or with a color letter. x right, y back, z up."""
    bl = [b if len(b) == 7 else (*b, col) for b in blocks]
    return nc(cubes(bl, s=s))


def cuboid(l, w, h, s=34, col="A"):
    return solid((0, 0, 0, l, w, h, col), s=s)


def layers(l, w, n, s=30, gap=18, col="A", across=False):
    """a rectangular prism shown as n separate layers, one above the other (pulled apart)."""
    pics = [solid((0, 0, 0, l, w, 1, col), s=s) for _ in range(n)]
    if across:
        return lettered(pics, letters=[f"layer {i + 1}" for i in range(n)], gap=gap, fs=22)
    return nc(svg.stack(*pics, gap=gap))


# ---------------------------------------------------------------- bar charts
def bar_chart(cats, vals, step, top, w=520, h=300, title=None, ylab=None, xlab=None, cols=None, horiz=False, fs=20, half=False,
              blank=False):
    """a bar chart: cats along the bottom (or the side if horiz), a scale from 0 to top going up in `step`.
    Every scale mark is labelled. half: thin gridlines halfway between the marks too. blank: no bars (to read a scale)."""
    cols = cols or [BLU, YEL, GRN, RED, PUR, ORA][:len(cats)]
    n = len(cats)
    if not horiz:
        L0, B0, R0, T0 = 70 + (24 if ylab else 0), h - 50 - (26 if xlab else 0), w - 14, 16 + (30 if title else 0)
        ph, pw = B0 - T0, R0 - L0
        b = ""
        k = 0
        while k * step <= top + 1e-9:
            y = B0 - ph * k * step / top
            b += f'<line x1="{L0}" y1="{y:.1f}" x2="{R0}" y2="{y:.1f}" stroke="#c9d1da" stroke-width="1.4"/>'
            b += f'<line x1="{L0 - 8}" y1="{y:.1f}" x2="{L0}" y2="{y:.1f}" stroke="{INK}" stroke-width="2"/>'
            b += T(L0 - 12, y + fs * 0.36, k * step, fs, anchor="end")
            if half and (k + 0.5) * step < top:
                yy = B0 - ph * (k + 0.5) * step / top
                b += f'<line x1="{L0}" y1="{yy:.1f}" x2="{R0}" y2="{yy:.1f}" stroke="#e3e8ee" stroke-width="1.2" stroke-dasharray="5 5"/>'
            k += 1
        slot = pw / n
        bw = min(slot * 0.62, 90)
        for i, (c, v) in enumerate(zip(cats, vals)):
            x = L0 + slot * i + (slot - bw) / 2
            if not blank and v is not None:
                y = B0 - ph * v / top
                b += f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{B0 - y:.1f}" fill="{cols[i % len(cols)]}" stroke="{INK}" stroke-width="2"/>'
            b += T(L0 + slot * i + slot / 2, B0 + fs + 8, c, fs)
        b += f'<path d="M{L0},{T0 - 6} V{B0} H{R0}" fill="none" stroke="{INK}" stroke-width="2.6"/>'
        if ylab:
            b += f'<text transform="translate({max(22, round(0.8 * fs + 3))},{(T0 + B0) / 2:.0f}) rotate(-90)" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{ylab}</text>'
        if xlab:
            b += T((L0 + R0) / 2, h - 10, xlab, fs)
        if title:
            b += T(w / 2, 28, title, fs + 2)
        return nc(svg._svg(w, h, b))
    # horizontal bars
    L0, R0, T0 = 130, w - 24, 16 + (30 if title else 0)
    B0 = h - 46 - (26 if xlab else 0)
    ph, pw = B0 - T0, R0 - L0
    b = ""
    k = 0
    while k * step <= top + 1e-9:
        x = L0 + pw * k * step / top
        b += f'<line x1="{x:.1f}" y1="{T0}" x2="{x:.1f}" y2="{B0}" stroke="#c9d1da" stroke-width="1.4"/>'
        b += T(x, B0 + fs + 8, k * step, fs)
        k += 1
    slot = ph / n
    bh = min(slot * 0.6, 60)
    for i, (c, v) in enumerate(zip(cats, vals)):
        y = T0 + slot * i + (slot - bh) / 2
        if not blank and v is not None:
            b += f'<rect x="{L0}" y="{y:.1f}" width="{pw * v / top:.1f}" height="{bh:.1f}" fill="{cols[i % len(cols)]}" stroke="{INK}" stroke-width="2"/>'
        b += T(L0 - 12, y + bh / 2 + fs * 0.36, c, fs, anchor="end")
    b += f'<path d="M{L0},{T0 - 6} V{B0} H{R0 + 6}" fill="none" stroke="{INK}" stroke-width="2.6"/>'
    if xlab:
        b += T((L0 + R0) / 2, h - 8, xlab, fs)
    if title:
        b += T(w / 2, 28, title, fs + 2)
    return nc(svg._svg(w, h, b))


# ---------------------------------------------------------------- angles
def _ray(x, y, deg, L):
    r = math.radians(deg)
    return x + L * math.cos(r), y - L * math.sin(r)


def angle(deg, rot=0, L=150, arc=True, right_mark=None, fs=30, label=None, col=INK, pad=24, thick=5):
    """an angle: two rays from a vertex. One ray at `rot` degrees, the other at rot + deg (counterclockwise, 0 = right).
    right_mark: draw the square corner mark (default: when deg is 90). label: a letter beside the vertex."""
    rm = (deg == 90) if right_mark is None else right_mark
    pts = [(0, 0), _ray(0, 0, rot, L), _ray(0, 0, rot + deg, L)]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    ox, oy = pad - min(xs) + (30 if label else 0), pad - min(ys)
    Wd, Hd = max(xs) - min(xs) + 2 * pad + (30 if label else 0), max(ys) - min(ys) + 2 * pad
    vx, vy = ox, oy
    a1, a2 = _ray(vx, vy, rot, L), _ray(vx, vy, rot + deg, L)
    b = (f'<line x1="{vx:.1f}" y1="{vy:.1f}" x2="{a1[0]:.1f}" y2="{a1[1]:.1f}" stroke="{col}" stroke-width="{thick}" stroke-linecap="round"/>'
         f'<line x1="{vx:.1f}" y1="{vy:.1f}" x2="{a2[0]:.1f}" y2="{a2[1]:.1f}" stroke="{col}" stroke-width="{thick}" stroke-linecap="round"/>')
    if rm:
        k = 24
        p1, p2 = _ray(vx, vy, rot, k), _ray(vx, vy, rot + 90, k)
        p3 = (p1[0] + p2[0] - vx, p1[1] + p2[1] - vy)
        b += f'<path d="M{p1[0]:.1f},{p1[1]:.1f} L{p3[0]:.1f},{p3[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f}" fill="none" stroke="{RED}" stroke-width="3"/>'
    elif arc:
        r = 38
        s1, s2 = _ray(vx, vy, rot, r), _ray(vx, vy, rot + deg, r)
        big_ = 1 if deg > 180 else 0
        b += f'<path d="M{s1[0]:.1f},{s1[1]:.1f} A{r},{r} 0 {big_} 0 {s2[0]:.1f},{s2[1]:.1f}" fill="none" stroke="{ORA}" stroke-width="4"/>'
    b += f'<circle cx="{vx:.1f}" cy="{vy:.1f}" r="5" fill="{col}"/>'
    if label:
        b += T(vx - 22, vy + 10, label, fs)
    return nc(svg._svg(Wd, Hd, b))


def lettered(pics, letters=None, gap=34, fs=30):
    """pictures in a row, each with a letter (A, B, C ...) under it."""
    import re
    letters = letters or "ABCDEFGH"
    dims = []
    for s in pics:
        m = re.search(r'width="([\d.]+)" height="([\d.]+)"', s)
        dims.append((float(m.group(1)), float(m.group(2))))
    H = max(h for _, h in dims) + fs + 14
    Wd = sum(w for w, _ in dims) + gap * (len(pics) - 1)
    b, x = "", 0
    for (w, h), s, l in zip(dims, pics, letters):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s.strip())
        b += f'<g transform="translate({x:.1f},{(H - fs - 14 - h) / 2:.1f})">{inner}</g>' + T(x + w / 2, H - 6, l, fs)
        x += w + gap
    return nc(svg._svg(Wd, H, b))


def checker(s=90):
    """a right-angle checker: a paper square folded into a corner (a quarter circle cut off), the square corner marked."""
    b = (f'<path d="M10,{s + 10} V10 H{s + 10} A{s},{s} 0 0 1 10,{s + 10} Z" fill="#fff3c4" stroke="{INK}" stroke-width="3"/>'
         f'<path d="M10,40 H40 V10" fill="none" stroke="{RED}" stroke-width="3"/>')
    return nc(svg._svg(s + 20, s + 20, b))


def clock(h, m, r=90, fs=22):
    """a clock face with hands (the angle between the hands)."""
    from clock import clock_svg                         # the one shared clock (Tim, 4 Dec)
    s = clock_svg(h, m, size=max(200, 2 * r + 16)).replace('px" height=', '" height=', 1).replace('px" role=', '" role=', 1)
    return nc(s)
    c = r + 10
    b = f'<circle cx="{c}" cy="{c}" r="{r}" fill="white" stroke="{INK}" stroke-width="4"/>'
    for k in range(1, 13):
        a = math.radians(90 - k * 30)
        b += T(c + (r - 22) * math.cos(a), c - (r - 22) * math.sin(a) + fs * 0.36, k, fs)
    am = math.radians(90 - m * 6)
    ah = math.radians(90 - (h % 12) * 30 - m * 0.5)
    b += f'<line x1="{c}" y1="{c}" x2="{c + (r - 30) * math.cos(am):.1f}" y2="{c - (r - 30) * math.sin(am):.1f}" stroke="{BLU}" stroke-width="6" stroke-linecap="round"/>'
    b += f'<line x1="{c}" y1="{c}" x2="{c + (r - 50) * math.cos(ah):.1f}" y2="{c - (r - 50) * math.sin(ah):.1f}" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>'
    b += f'<circle cx="{c}" cy="{c}" r="6" fill="{INK}"/>'
    return nc(svg._svg(2 * c, 2 * c, svg.lift_numbers(b)))


def shape_angles(kind, s=150):
    """a plain shape (to find its right angles): 'square', 'rect', 'tri' (right triangle), 'para', 'pent', 'trap', 'kite'."""
    P = {"square": [(0, 0), (1, 0), (1, 1), (0, 1)], "rect": [(0, 0.2), (1.5, 0.2), (1.5, 0.9), (0, 0.9)],
         "tri": [(0, 1), (0, 0), (1.2, 1)], "para": [(0.3, 0.2), (1.5, 0.2), (1.2, 0.9), (0, 0.9)],
         "pent": [(0.6, 0), (1.2, 0.45), (1.0, 1.1), (0.2, 1.1), (0, 0.45)], "trap": [(0.3, 0.2), (1.1, 0.2), (1.4, 0.9), (0, 0.9)],
         "house": [(0, 0.5), (0.6, 0), (1.2, 0.5), (1.2, 1.2), (0, 1.2)], "kite": [(0.5, 0), (1, 0.4), (0.5, 1.2), (0, 0.4)],
         "lshape": [(0, 0), (0.5, 0), (0.5, 0.6), (1.1, 0.6), (1.1, 1.1), (0, 1.1)]}[kind]
    pts = [(14 + x * s, 14 + y * s) for x, y in P]
    w = max(p[0] for p in pts) + 14
    h = max(p[1] for p in pts) + 14
    b = f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="#e6f1fb" stroke="#1f4e8c" stroke-width="4" stroke-linejoin="round"/>'
    return W(svg._svg(w, h, b))


# ---------------------------------------------------------------- turns (compass)
def _arrow_up(s, col=RED):
    h = s / 2
    return (f'<polygon points="0,{-h} {h * 0.62},{-h * 0.12} {h * 0.22},{-h * 0.12} {h * 0.22},{h} {-h * 0.22},{h} {-h * 0.22},{-h * 0.12} {-h * 0.62},{-h * 0.12}" '
            f'fill="{col}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')


DIRS = {"N": 0, "E": 90, "S": 180, "W": 270, "up": 0, "right": 90, "down": 180, "left": 270}


def compass(face=None, r=96, fs=30, words=("N", "E", "S", "W"), ghost=None, turn=None, cw=True):
    """a child's-eye compass: N, E, S, W round a circle; an arrow in the middle facing `face` (None = no arrow).
    ghost: a gray arrow showing where it started. turn: quarters to draw as an orange curved arrow from the ghost."""
    c = r + 46
    b = f'<circle cx="{c}" cy="{c}" r="{r}" fill="#f4f8fc" stroke="#9fb3c8" stroke-width="3" stroke-dasharray="10 8"/>'
    for i, wd in enumerate(words):
        a = math.radians(90 - i * 90)
        b += T(c + (r + 26) * math.cos(a), c - (r + 26) * math.sin(a) + fs * 0.36, wd, fs)
    if ghost is not None:
        b += f'<g transform="translate({c},{c}) rotate({DIRS.get(ghost, ghost)})" opacity="0.35">{_arrow_up(r * 1.1, "#888")}</g>'
    if turn:
        g0 = DIRS.get(ghost, 0) if ghost is not None else 0
        a0 = g0
        a1 = g0 + (90 * turn if cw else -90 * turn)
        rr = r * 0.78
        p = lambda d: (c + rr * math.sin(math.radians(d)), c - rr * math.cos(math.radians(d)))
        s0, s1 = p(a0 + (12 if cw else -12)), p(a1 - (10 if cw else -10))
        large = 1 if turn * 90 > 180 else 0
        sweep = 1 if cw else 0
        if turn == 4:
            mid = p(a0 + 180)
            b += (f'<path d="M{s0[0]:.1f},{s0[1]:.1f} A{rr},{rr} 0 0 {sweep} {mid[0]:.1f},{mid[1]:.1f} A{rr},{rr} 0 0 {sweep} {s1[0]:.1f},{s1[1]:.1f}" '
                  f'fill="none" stroke="{ORA}" stroke-width="6"/>')
        else:
            b += f'<path d="M{s0[0]:.1f},{s0[1]:.1f} A{rr},{rr} 0 {large} {sweep} {s1[0]:.1f},{s1[1]:.1f}" fill="none" stroke="{ORA}" stroke-width="6"/>'
        dd = a1 - (10 if cw else -10)
        tx, ty = math.cos(math.radians(dd)) * (1 if cw else -1), math.sin(math.radians(dd)) * (1 if cw else -1)
        hx, hy = s1
        b += (f'<polygon points="{hx + tx * 14:.1f},{hy + ty * 14:.1f} {hx - ty * 10:.1f},{hy + tx * 10:.1f} {hx + ty * 10:.1f},{hy - tx * 10:.1f}" '
              f'fill="{ORA}"/>')
    if face is not None:
        b += f'<g transform="translate({c},{c}) rotate({DIRS.get(face, face)})">{_arrow_up(r * 1.1)}</g>'
    return nc(svg._svg(2 * c, 2 * c, b))


def turn_sym(quarters, cw=True, r=60, fs=22, label=True):
    """a turn as a part of a circle: a dot at the center, a start line up, an orange arc of `quarters` quarter turns."""
    c = r + 20
    b = f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="#c9d6e3" stroke-width="3"/>'
    b += f'<line x1="{c}" y1="{c}" x2="{c}" y2="{c - r}" stroke="{INK}" stroke-width="4"/>'
    end = math.radians(90 - quarters * 90 * (1 if cw else -1))
    ex, ey = c + r * math.cos(end), c - r * math.sin(end)
    b += f'<line x1="{c}" y1="{c}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{INK}" stroke-width="4"/>'
    if quarters < 4:
        large = 1 if quarters > 2 else 0
        b += f'<path d="M{c},{c - r} A{r},{r} 0 {large} {1 if cw else 0} {ex:.1f},{ey:.1f} L{c},{c} Z" fill="#ffd9a8" stroke="{ORA}" stroke-width="3"/>'
    else:
        b += f'<circle cx="{c}" cy="{c}" r="{r}" fill="#ffd9a8" stroke="{ORA}" stroke-width="3"/>'
    b += f'<line x1="{c}" y1="{c}" x2="{c}" y2="{c - r}" stroke="{INK}" stroke-width="4"/>'
    b += f'<circle cx="{c}" cy="{c}" r="6" fill="{INK}"/>'
    return nc(svg._svg(2 * c, 2 * c, b))


def row(*pics, gap=40):
    return nc(svg.side_by_side(*pics, gap=gap)) if len(pics) == 2 else nc(lettered(list(pics), letters=[""] * len(pics), gap=gap, fs=2))


_UQ = [0]


def uniq(s):
    """make a picture's size unique (1 px wider each time), so the sheet does not shrink repeated pictures on one page
    to the size of the smallest copy: each one fills its own cell."""
    import re
    _UQ[0] += 1
    k = _UQ[0]
    m = re.search(r'width="([\d.]+)" height="([\d.]+)" viewBox="([-\d.]+) ([-\d.]+) ([\d.]+) ([\d.]+)"', s)
    if m:
        w, h, x, y, vw, vh = (float(v) for v in m.groups())
        return s.replace(m.group(0), f'width="{w + k:.1f}" height="{h}" viewBox="{x - k / 2:.1f} {y} {vw + k:.1f} {vh}"', 1)
    m = re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([\d.]+) ([\d.]+)"', s)
    if m:
        x, y, vw, vh = (float(v) for v in m.groups())
        s = s.replace(m.group(0), f'viewBox="{x - k / 2:.1f} {y} {vw + k:.1f} {vh}"', 1)
        s = re.sub(r'width="([\d.]+)"', lambda mm: f'width="{float(mm.group(1)) + k:.1f}"', s, count=1)
    return s
