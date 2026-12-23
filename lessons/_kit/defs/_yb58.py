"""Shared helpers for year batch yb58 (G4 W26: perimeter of rectilinear shapes; G5 W26: calculate angles, vertically
opposite angles, angles in a triangle, angles in a triangle - missing angles; K W27: recognise and name 3D shapes;
G1 W27: choose notes and coins; G3 W27: measure to the half and quarter inch (upgrade), describe translation on a grid,
draw 2-D shapes on a grid). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb48 / yb55 note and sheet helpers and adds big, plain pictures: angle figures (rays from a point on a
straight line, angles around a point, crossing lines, triangles drawn to their true angles with arcs and right-angle
squares), a mixed row of flat (2-D) and solid (3-D) shapes to color, and first-quadrant coordinate grids with shapes.
Every picture uses svg._svg."""
import math
import svg
from lessons import BOX, SBOX, money_svg, coins_svg, notes_svg  # noqa: F401
from defs._yb48 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices, rect,  # noqa: F401
                        poly, gridshape, raw_row, lettered_row, bar_parts, place, nc, W, T, F, INK, RED, YEL, GRN, BLU,
                        tf_rows, vis, svgw, _lab, _wh, FILL, GREY, GRIDC, BLUE_L)
from defs._yb14_b import row3, _sol, _nest, _dims, solid, hstack, vstack  # noqa: F401
from defs._g5_coordinates import grid as cgrid, XC, YC  # noqa: F401

ORANGE = "#e07b00"
PURP = "#7b4bb7"


# ---------------------------------------------------------------- angle figures
def fig(segs, marks, S=1.0, fs=34, pad=26, dots=(), names=(), r=40):
    """a general angle figure. Coordinates are in px with y UP (they are flipped for svg).
    segs: [((x1, y1), (x2, y2))] straight lines (thick).
    marks: [(V, P1, P2, label, kind)] an angle at V between the rays V->P1 and V->P2 (the smaller angle).
      kind: "arc" (default), "right" (a small square, label optional), "none" (label only).
      label color: red when it is a letter or "?", ink when it has a digit.
    dots: [point] a dot at each point. names: [(point, text, dx, dy)] vertex letters."""
    P = lambda p: (p[0] * S, -p[1] * S)
    xs, ys, b = [], [], ""
    for p1, p2 in segs:
        (x1, y1), (x2, y2) = P(p1), P(p2)
        xs += [x1, x2]; ys += [y1, y2]
    labs = []
    arcs = ""
    for m in marks:
        V, P1, P2, lab = m[:4]
        kind = m[4] if len(m) > 4 else "arc"
        rr = m[5] if len(m) > 5 else r
        a1 = math.atan2(P1[1] - V[1], P1[0] - V[0])
        a2 = math.atan2(P2[1] - V[1], P2[0] - V[0])
        d = (a2 - a1) % (2 * math.pi)
        if d > math.pi:
            a1, a2, d = a2, a1, 2 * math.pi - d
        vx, vy = P(V)
        if kind == "right":
            q = rr * 0.62
            u = (math.cos(a1) * q, -math.sin(a1) * q)
            v = (math.cos(a2) * q, -math.sin(a2) * q)
            arcs += (f'<path d="M{vx + u[0]:.1f},{vy + u[1]:.1f} L{vx + u[0] + v[0]:.1f},{vy + u[1] + v[1]:.1f} L{vx + v[0]:.1f},{vy + v[1]:.1f}" '
                     f'fill="none" stroke="{BLU}" stroke-width="3.4"/>')
        elif kind == "arc":
            x0, y0 = vx + rr * math.cos(a1), vy - rr * math.sin(a1)
            x1, y1 = vx + rr * math.cos(a2), vy - rr * math.sin(a2)
            arcs += (f'<path d="M{x0:.1f},{y0:.1f} A{rr},{rr} 0 0 0 {x1:.1f},{y1:.1f}" fill="none" stroke="{BLU}" '
                     f'stroke-width="3.4"/>')
        if lab:
            mid = a1 + d / 2
            hw = len(str(lab)) * fs * 0.3
            need = (fs * 0.7 + hw * 0.6) / max(math.sin(d / 2), 0.16)
            lr = max(rr + fs * 0.6 + hw * 0.9, need)
            if len(m) > 6 and m[6]: lr = min(lr, m[6])
            lx, ly = vx + lr * math.cos(mid), vy - lr * math.sin(mid)
            labs.append((lx, ly, str(lab)))
            xs += [lx - hw - 4, lx + hw + 4]; ys += [ly - fs * 0.6, ly + fs * 0.6]
    for p, t, dx, dy in names:
        x, y = P(p)
        labs.append((x + dx, y - dy, t))
        xs += [x + dx - fs * 0.5, x + dx + fs * 0.5]; ys += [y - dy - fs * 0.6, y - dy + fs * 0.6]
    minx, miny = min(xs) - pad, min(ys) - pad
    Wd, Hd = max(xs) + pad - minx, max(ys) + pad - miny
    sh = lambda x, y: (x - minx, y - miny)
    for p1, p2 in segs:
        (x1, y1), (x2, y2) = sh(*P(p1)), sh(*P(p2))
        b += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    b += f'<g transform="translate({-minx:.1f},{-miny:.1f})">{arcs}</g>'
    for p in dots:
        x, y = sh(*P(p))
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{INK}" data-cell="0"/>'
    for lx, ly, t in labs:
        col = INK if any(c.isdigit() for c in t) else RED
        if t.isupper() and len(t) == 1: col = INK
        b += _lab(lx - minx, ly - miny, t, fs, col)
    return svgw(Wd, Hd, b)


def ray(deg, R):
    a = math.radians(deg)
    return (R * math.cos(a), R * math.sin(a))


def on_line(dirs, labels, R=190, right=(), fs=48, r=40, rot=0):
    """a straight line (0° to 180°) with rays from the middle at the angles in dirs (between 0 and 180).
    labels: one per angle, left to right as counted from 0° (len = len(dirs) + 1). right: indexes of right angles."""
    O = (0, 0)
    ds = [0] + sorted(dirs) + [180]
    ds = [d + rot for d in ds]
    segs = [(ray(ds[0], R), ray(ds[-1], R))] + [(O, ray(d, R * 0.92)) for d in ds[1:-1]]
    marks = []
    for i in range(len(ds) - 1):
        marks.append((O, ray(ds[i], R), ray(ds[i + 1], R), labels[i], "right" if i in right else "arc", r + (i % 3) * 16))
    return fig(segs, marks, fs=fs, dots=[O])


def at_point(dirs, labels, R=170, right=(), fs=48, r=40):
    """rays from one point (angles around a point). dirs: ray directions (degrees, any order); labels: the angle
    from dirs[i] to dirs[i+1] (counterclockwise, after sorting), the last one wraps to the first."""
    O = (0, 0)
    ds = sorted(dirs)
    segs = [(O, ray(d, R)) for d in ds]
    marks = []
    for i in range(len(ds)):
        a, c = ds[i], ds[(i + 1) % len(ds)]
        span = (c - a) % 360
        if span > 180:   # reflex: label only, at the far side
            mid = a + span / 2
            if labels[i]:
                marks.append((O, ray(mid - 60, R), ray(mid + 60, R), labels[i], "none"))
            continue
        # picture fixes (G5): each angle has its own arc (a small gap at each ray, so the arcs do not join into one
        # loop around the point) and its label sits just outside its own arc, not far from the point
        rr = r + 8
        hw = len(str(labels[i] or "")) * fs * 0.3
        g = 0 if i in right else 9
        marks.append((O, ray(a + g, R), ray(c - g, R), labels[i], "right" if i in right else "arc", rr,
                      rr + fs * 0.75 + hw * 0.55))
    return fig(segs, marks, fs=fs, dots=[O])


def cross(t, labels, R=150, rot=0, fs=48, r=40):
    """two straight lines that cross at angle t (degrees). labels: the 4 angles counterclockwise from the right arm:
    [t, 180 - t, t, 180 - t] in size."""
    ds = [rot, rot + t, rot + 180, rot + 180 + t]
    O = (0, 0)
    segs = [(ray(ds[0], R), ray(ds[2], R)), (ray(ds[1], R), ray(ds[3], R))]
    marks = [(O, ray(ds[i], R), ray(ds[(i + 1) % 4], R), labels[i], "arc" if labels[i] is not None else "none", r + (i % 2) * 16)
             for i in range(4)]
    return fig(segs, [m for m in marks if m[3] is not None], fs=fs, dots=[O])


def tri(A, B, labels, base=560, fs=56, r=52, right=None, names=None, ext=None, ext_lab=None, topx=None):
    """a triangle drawn to its true angles: A at the bottom-left, B at the bottom-right, C = 180 - A - B at the top.
    labels: [at A, at B, at C] (None = no label). right: index of the right angle (a square).
    names: 3 vertex letters. ext: extend the base past B to the right (an angle on a straight line), ext_lab its label."""
    C = 180 - A - B
    pA = (0, 0)
    pB = (base, 0)
    # top vertex from the two base angles
    ta, tb = math.tan(math.radians(A)), math.tan(math.radians(B))
    if A == 90:
        x = 0; y = base * tb
    elif B == 90:
        x = base; y = base * ta
    else:
        x = base * tb / (ta + tb); y = x * ta
    pC = (x, y)
    segs = [(pA, pB), (pB, pC), (pC, pA)]
    la, lb, lc = math.dist(pB, pC), math.dist(pA, pC), math.dist(pA, pB)
    I = ((la * pA[0] + lb * pB[0] + lc * pC[0]) / (la + lb + lc), (la * pA[1] + lb * pB[1] + lc * pC[1]) / (la + lb + lc))
    cap = lambda V: 0.85 * math.dist(V, I)          # labels stay inside, between the corner and the middle of the triangle
    marks = [(pA, pB, pC, labels[0], "right" if right == 0 else "arc", r, cap(pA)),
             (pB, pC, pA, labels[1], "right" if right == 1 else "arc", r, cap(pB)),
             (pC, pA, pB, labels[2], "right" if right == 2 else "arc", r, cap(pC))]
    marks = [m for m in marks if m[3] is not None or m[4] == "right"]
    if ext:
        pE = (base + ext, 0)
        segs.append((pB, pE))
        marks.append((pB, pE, pC, ext_lab, "arc", r + 8))
    if topx:      # the 2 sides carry on past the top vertex: the vertically opposite angle above it
        k = 0.45
        pX1 = (pC[0] + (pC[0] - pA[0]) * k, pC[1] + (pC[1] - pA[1]) * k)
        pX2 = (pC[0] + (pC[0] - pB[0]) * k, pC[1] + (pC[1] - pB[1]) * k)
        segs += [(pC, pX1), (pC, pX2)]
        marks.append((pC, pX1, pX2, topx, "arc", r + 4))
    nm = []
    if names:
        cx, cy = (pA[0] + pB[0] + pC[0]) / 3, (pA[1] + pB[1] + pC[1]) / 3
        for p, t in zip((pA, pB, pC), names):
            dx, dy = p[0] - cx, p[1] - cy
            d = math.hypot(dx, dy) or 1
            nm.append((p, t, dx / d * fs * 0.9, dy / d * fs * 0.9))
    return fig(segs, marks, fs=fs, names=nm)


def bend(fs=48):
    """a non-example: a straight line crossed by a bent line (not two straight lines)."""
    O = (0, 0)
    segs = [((-180, 0), (180, 0)), (O, ray(60, 170)), (O, ray(220, 170))]
    marks = [(O, (180, 0), ray(60, 170), "", "arc", 40), (O, (-180, 0), ray(220, 170), "", "arc", 40)]
    return fig(segs, marks, fs=fs, dots=[O])


# ---------------------------------------------------------------- K: flat (2-D) and solid (3-D) shapes
def flat(kind, size=90, fill="white"):
    """one flat shape outline (white to color in)."""
    s = size
    st = f'fill="{fill}" stroke="{INK}" stroke-width="4" stroke-linejoin="round" data-cell="0"'
    if kind == "circle":
        body = f'<circle cx="{s / 2 + 6}" cy="{s / 2 + 6}" r="{s / 2}" {st}/>'
        return svg._svg(s + 12, s + 12, body)
    if kind == "square":
        body = f'<rect x="6" y="6" width="{s * 0.9:.0f}" height="{s * 0.9:.0f}" {st}/>'
        return svg._svg(s * 0.9 + 12, s * 0.9 + 12, body)
    if kind == "rectangle":
        body = f'<rect x="6" y="6" width="{s * 1.3:.0f}" height="{s * 0.7:.0f}" {st}/>'
        return svg._svg(s * 1.3 + 12, s * 0.7 + 12, body)
    if kind == "triangle":
        body = f'<polygon points="{6 + s / 2},6 {6 + s},{6 + s * 0.9:.0f} 6,{6 + s * 0.9:.0f}" {st}/>'
        return svg._svg(s + 12, s * 0.9 + 12, body)
    if kind == "hexagon":
        pts = " ".join(f"{6 + s / 2 + s / 2 * math.cos(math.radians(60 * i)):.1f},{6 + s / 2 + s / 2 * math.sin(math.radians(60 * i)):.1f}"
                       for i in range(6))
        return svg._svg(s + 12, s + 12, f'<polygon points="{pts}" {st}/>')
    raise ValueError(kind)


def mixrow(items, size=86, gap=34, letters=True, per=None):
    """a row (or rows of `per`) of flat shapes and solids, letters above. items: ("flat", kind) or ("solid", kind)
    or (kind, color) for a colored solid. Solids for coloring are drawn pale."""
    per = per or len(items)
    parts = []
    for it in items:
        if it[0] == "flat":
            parts.append(flat(it[1], size * 0.95))
        elif it[0] == "solid":
            parts.append(solid(it[1], size, "#eeeeee", pad=6))
        else:
            parts.append(_sol(it, size))
    dims = [_dims(p) for p in parts]
    cw = max(size * 1.1, max(w for w, _ in dims))
    Hm = max(h for _, h in dims)
    lab = 36 if letters else 4
    rh = lab + Hm + 8
    body = ""
    for i, (p, (w, h)) in enumerate(zip(parts, dims)):
        r, c = i // per, i % per
        x = gap / 2 + c * (cw + gap)
        y0 = r * (rh + 16)
        body += _nest(p, x + (cw - w) / 2, y0 + lab + (Hm - h) / 2)[0]
        if letters:
            body += T(x + cw / 2, y0 + 27, chr(65 + i), 27)
    cols = min(per, len(items))
    rows = (len(items) + per - 1) // per
    return W(svg._svg(round(cols * (cw + gap)), round(rows * (rh + 16) - 16), body))


def thing3d(kind, size=120):
    """an everyday object that has a 3D shape: ball (sphere), can (cylinder), box (cuboid), dice (cube),
    party hat (cone), tent (pyramid)."""
    s = size
    st = f'stroke="{INK}" stroke-width="3" data-cell="0"'
    if kind == "ball":
        b = (f'<circle cx="{s / 2 + 6}" cy="{s / 2 + 6}" r="{s / 2}" fill="#f2c418" {st}/>'
             f'<path d="M{6},{s / 2 + 6} Q{s / 2 + 6},{s * 0.78} {s + 6},{s / 2 + 6}" fill="none" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M{s / 2 + 6},6 Q{s * 0.3},{s / 2 + 6} {s / 2 + 6},{s + 6}" fill="none" stroke="{INK}" stroke-width="3"/>')
        return nc(svg._svg(s + 12, s + 12, b))
    if kind == "can":
        w, h = s * 0.7, s
        e = w * 0.18
        b = (f'<rect x="6" y="{6 + e}" width="{w}" height="{h - 2 * e}" fill="#d9534f" {st}/>'
             f'<ellipse cx="{6 + w / 2}" cy="{6 + h - e}" rx="{w / 2}" ry="{e}" fill="#d9534f" {st}/>'
             f'<rect x="7.5" y="{6 + e}" width="{w - 3}" height="{h - 2 * e}" fill="#d9534f" stroke="none" data-cell="0"/>'
             f'<rect x="6" y="{6 + h * 0.38}" width="{w}" height="{h * 0.24}" fill="white" stroke="none" data-cell="0"/>'
             f'<line x1="6" y1="{6 + e}" x2="6" y2="{6 + h - e}" stroke="{INK}" stroke-width="3"/>'
             f'<line x1="{6 + w}" y1="{6 + e}" x2="{6 + w}" y2="{6 + h - e}" stroke="{INK}" stroke-width="3"/>'
             f'<ellipse cx="{6 + w / 2}" cy="{6 + e}" rx="{w / 2}" ry="{e}" fill="#e9e9e9" {st}/>')
        return nc(svg._svg(w + 12, h + 12, b))
    if kind == "hat":
        w, h = s * 0.8, s
        b = (f'<polygon points="{6 + w / 2},6 {6 + w},{6 + h * 0.9} 6,{6 + h * 0.9}" fill="#9473d0" {st}/>'
             f'<ellipse cx="{6 + w / 2}" cy="{6 + h * 0.9}" rx="{w / 2}" ry="{h * 0.08}" fill="#7a5bb8" {st}/>'
             f'<circle cx="{6 + w / 2}" cy="10" r="7" fill="#f2c418" {st}/>')   # the bobble inside the top edge
        return nc(svg._svg(w + 12, h + 12, b))
    kinds = {"box": ("cuboid", "orange"), "dice": ("cube", "#f4f4f4"), "tent": ("pyramid", "green")}
    k, c = kinds[kind]
    out = solid(k, s, c, pad=6)
    if kind == "dice":       # dots on the front face would clutter; a plain white cube with one dot reads as a dice
        out = out.replace('</svg>', f'<circle cx="{s * 0.42:.0f}" cy="{s * 0.62:.0f}" r="{s * 0.07:.0f}" fill="{INK}"/></svg>')
    return nc(out)


# ---------------------------------------------------------------- G3: coordinate grids with shapes
def cg(xmax=8, ymax=6, cell=40, pts=(), shapes=(), write=False, fs=None):
    """a first-quadrant grid (x across, y up). pts: (x, y, label[, color]); shapes: (list of (x, y), color) closed."""
    lines = [(list(p), True, c) for p, c in shapes]
    return cgrid(xmax, ymax, cell=cell, pts=pts, lines=lines, write=write, fs=fs, dot=8)


PAIR = f'( {BOX} , {BOX} )'


def red(s, *words):
    """color the svg text labels that read exactly one of `words` red (unknown side letters a, b)."""
    import re as _re
    for w_ in words:
        s = _re.sub(r'(<text[^>]*?fill=")[^"]*("[^>]*>)' + _re.escape(w_) + r'(</text>)', r'\g<1>' + RED + r'\g<2>' + w_ + r'\g<3>', s)
    return s


def parts_at(dirs, labels, R=200, right=(), whole=None, whole_right=False, fs=48, r=46):
    """rays from one point at the directions in dirs (degrees, sorted); an angle mark between each pair of next rays
    (no wrap). whole: a label for the whole angle (a big outer arc). whole_right: the whole is a right angle (a square)."""
    O = (0, 0)
    ds = sorted(dirs)
    segs = [(O, ray(d, R)) for d in ds]
    marks = []
    for i in range(len(ds) - 1):
        # picture fixes (G5): each label is held near its own arc; a narrow sliver's label sits just past the ray ends,
        # between the 2 rays (it floated far above both rays before)
        rr = r + (i % 2) * 16
        hw = len(str(labels[i] or "")) * fs * 0.3
        cap = min(rr + fs * 0.8 + hw * 0.6, R * 1.12) if (ds[i + 1] - ds[i]) >= 35 else R * 1.12
        marks.append((O, ray(ds[i], R), ray(ds[i + 1], R), labels[i], "right" if i in right else "arc", rr, cap))
    if whole_right:
        marks.append((O, ray(ds[0], R), ray(ds[-1], R), None, "right", 34))
    if whole:
        marks.append((O, ray(ds[0], R), ray(ds[-1], R), None, "arc", R * 0.72))
        mid = math.radians((ds[0] + ds[-1]) / 2)
        lab_pt = (R * 1.12 * math.cos(mid), R * 1.12 * math.sin(mid))
        return fig(segs, marks, fs=fs, dots=[O], names=[(lab_pt, whole, 0, 0)]).replace(f'fill="{RED}">{whole}<', f'fill="{PURP}">{whole}<')
    return fig(segs, marks, fs=fs, dots=[O])


def named(items, size=96, gap=30, fs=26, per=None):
    """solids in a row with their NAME under each (Learn picture). items: (kind, color, name)."""
    per = per or len(items)
    parts = [solid(k, size, c, pad=6) for k, c, _ in items]
    dims = [_dims(p) for p in parts]
    cw = max(size * 1.15, max(w for w, _ in dims))
    Hm = max(h for _, h in dims)
    rh = Hm + fs * 1.6
    body = ""
    for i, ((p, (w, h)), it) in enumerate(zip(zip(parts, dims), items)):
        r, c = i // per, i % per
        x = gap / 2 + c * (cw + gap)
        y0 = r * (rh + 14)
        body += _nest(p, x + (cw - w) / 2, y0 + Hm - h)[0]
        body += T(x + cw / 2, y0 + Hm + fs * 1.2, it[2], fs)
    cols = min(per, len(items))
    rows = (len(items) + per - 1) // per
    return nc(svg._svg(round(cols * (cw + gap)), round(rows * (rh + 14) - 14), body))


def match3(solids_, things, size=92, gap=40):
    """a row of solids on top and a row of everyday objects under it, a dot under / over each to join with a line."""
    top = [_sol(s, size) for s in solids_]
    bot = [thing3d(t, size) for t in things]
    n = len(top)
    cw = max(max(_dims(p)[0] for p in top + bot), size * 1.1)
    Ht = max(_dims(p)[1] for p in top)
    Hb = max(_dims(p)[1] for p in bot)
    gapv = 120
    body = ""
    for i in range(n):
        x = gap / 2 + i * (cw + gap)
        w, h = _dims(top[i]); body += _nest(top[i], x + (cw - w) / 2, Ht - h)[0]
        body += f'<circle cx="{x + cw / 2:.1f}" cy="{Ht + 16}" r="8" fill="{INK}"/>'
        w, h = _dims(bot[i]); body += _nest(bot[i], x + (cw - w) / 2, Ht + gapv)[0]
        body += f'<circle cx="{x + cw / 2:.1f}" cy="{Ht + gapv - 16}" r="8" fill="{INK}"/>'
    return W(svg._svg(round(n * (cw + gap)), round(Ht + gapv + Hb + 4), body))
