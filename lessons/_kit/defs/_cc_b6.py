"""Shared drawings for the custom CCSS lessons of batch 6 (G5 volume of composite solids, G5 fraction line plots,
G5 classify two-dimensional figures in a hierarchy). Not a lesson (the leading underscore keeps it from auto-loading).
Pictures: solids made of unit cubes and labelled rectangular prisms (oblique view), fraction line plots with X marks,
quadrilaterals with equal-side ticks, right-angle marks and parallel arrows, a quadrilateral family tree, a triangle with
angles. Every picture uses svg._svg (width, height, viewBox)."""
from fractions import Fraction
import svg
import lessons  # noqa: F401  (load lessons first, so the shared helper modules import cleanly)


def Fr(v, d=None):
    """a Fraction from 3, 0.25, "3/4", (3, 4) or a mixed number "1 1/2"."""
    if d is not None:
        return Fraction(v, d)
    if isinstance(v, str) and " " in v.strip():
        w, f = v.split()
        return Fraction(w) + Fraction(f)
    return Fraction(v)
from defs._cc_b2 import finish, sheet_guide, warm_guide, side, fit, WR  # noqa: F401
from defs._g2_mult import frame, vis  # noqa: F401

F = 'font-family="Andika, sans-serif"'
INK = "#222"
QRED = "#d12f2f"
BLUE = "#2a5db0"

# ---------------------------------------------------------------- 3D: oblique view (x right, y back, z up)
PALETTE = {"A": ("#8fc1ee", "#c4dff7", "#5f97c9"), "B": ("#f6c35a", "#fbe2a6", "#d39a2a"),
           "C": ("#9ad38b", "#cdeac4", "#6aa95c"), "N": ("#d9dde3", "#eef0f3", "#b3b9c2")}
DX, DY = 0.5, 0.42          # how far one unit of depth (y) moves right and up on the page


def _p(x, y, z, s, ox, oy):
    return (ox + (x + y * DX) * s, oy - (z + y * DY) * s)


def _poly(pts, fill, sw=1.6):
    d = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return f'<polygon points="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'


def _box_faces(x0, y0, z0, x1, y1, z1, col, s, ox, oy, sw=1.6):
    front, top, right = PALETTE[col][0], PALETTE[col][1], PALETTE[col][2]
    P = lambda x, y, z: _p(x, y, z, s, ox, oy)
    out = _poly([P(x0, y0, z0), P(x1, y0, z0), P(x1, y0, z1), P(x0, y0, z1)], front, sw)
    out += _poly([P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1)], top, sw)
    out += _poly([P(x1, y0, z0), P(x1, y1, z0), P(x1, y1, z1), P(x1, y0, z1)], right, sw)
    return out


def _frame(boxes, s, pad=34):
    xs, ys = [], []
    for b in boxes:
        x0, y0, z0, x1, y1, z1 = b[:6]
        for x in (x0, x1):
            for y in (y0, y1):
                for z in (z0, z1):
                    px, py = _p(x, y, z, s, 0, 0)
                    xs.append(px); ys.append(py)
    ox, oy = pad - min(xs), pad - min(ys)
    W, H = max(xs) - min(xs) + 2 * pad, max(ys) - min(ys) + 2 * pad
    return ox, oy, W, H


def cubes(blocks, s=30, pad=14, label=None):
    """a solid built from unit cubes. blocks: list of (x0, y0, z0, x1, y1, z1, color) prisms; every unit cube is drawn
    (so students can count). color: "A" blue, "B" yellow, "C" green, "N" gray. label: list of (text, x, y, z) placed at
    a 3D point (e.g. "A" on a part)."""
    cells = []
    for b in blocks:
        x0, y0, z0, x1, y1, z1, c = b
        for x in range(x0, x1):
            for y in range(y0, y1):
                for z in range(z0, z1):
                    cells.append((x, y, z, c))
    cells.sort(key=lambda t: (-t[1], t[2], t[0]))
    ox, oy, W, H = _frame([b[:6] for b in blocks], s, pad)
    body = "".join(_box_faces(x, y, z, x + 1, y + 1, z + 1, c, s, ox, oy, 1.4) for x, y, z, c in cells)
    for t, x, y, z in (label or []):
        px, py = _p(x, y, z, s, ox, oy)
        body += (f'<circle cx="{px:.1f}" cy="{py:.1f}" r="13" fill="#fefefe" stroke="{INK}" stroke-width="1.5"/>'
                 f'<text x="{px:.1f}" y="{py+6.5:.1f}" {F} font-size="18" font-weight="700" text-anchor="middle">{t}</text>')
    return svg._svg(round(W), round(H), body)


def _order(boxes):
    """painter's order for non-overlapping boxes: a box is drawn after any box it is in front of, right of or above."""
    rest, out = list(boxes), []
    def covers(a, b):            # a must be drawn after b
        return a[4] <= b[1] or a[0] >= b[3] or a[2] >= b[5]
    while rest:
        for a in rest:
            if all(a is b or not covers(a, b) for b in rest):   # nothing still left must be drawn before a
                out.append(a); rest.remove(a); break
        else:
            out += rest; break
    return out


def prisms(boxes, labels=(), s=22, pad=40, names=(), fs=22):
    """a solid made of labelled rectangular prisms (no unit cubes): boxes = (x0, y0, z0, x1, y1, z1, color).
    labels: (text, (x, y, z), (x, y, z), color or None, where): an edge label beside the edge's middle; where is
    "below", "above", "left" or "right". names: (text, x, y, z) letter tags (A, B) in a white circle."""
    ox, oy, W, H = _frame([b[:6] for b in boxes], s, pad)
    body = "".join(_box_faces(*b[:6], b[6], s, ox, oy, 2) for b in _order(list(boxes)))
    x_lo, x_hi, y_lo, y_hi = pad * 0.6, W - pad * 0.6, pad * 0.6, H - pad * 0.6
    for t, a, b, col, where in labels:
        pa, pb = _p(*a, s, ox, oy), _p(*b, s, ox, oy)
        mx, my = (pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2
        tx, ty, anc = {"below": (mx, my + 26, "middle"), "slant": (mx + 12, my + 24, "start"), "above": (mx, my - 10, "middle"),
                       "left": (min(pa[0], pb[0]) - 8, my + 7, "end"), "right": (max(pa[0], pb[0]) + 8, my + 7, "start")}[where]
        body += f'<text x="{tx:.1f}" y="{ty:.1f}" {F} font-size="{fs}" font-weight="700" fill="{col or INK}" text-anchor="{anc}">{t}</text>'
        tw = len(t) * fs * 0.56
        l0 = {"middle": tx - tw / 2, "start": tx, "end": tx - tw}[anc]
        x_lo, x_hi = min(x_lo, l0 - 4), max(x_hi, l0 + tw + 4)
        y_lo, y_hi = min(y_lo, ty - fs - 2), max(y_hi, ty + 6)
    for t, x, y, z in names:
        px, py = _p(x, y, z, s, ox, oy)
        body += (f'<circle cx="{px:.1f}" cy="{py:.1f}" r="14" fill="#fefefe" stroke="{INK}" stroke-width="1.5"/>'
                 f'<text x="{px:.1f}" y="{py+7:.1f}" {F} font-size="19" font-weight="700" text-anchor="middle">{t}</text>')
    Wv, Hv = x_hi - x_lo, y_hi - y_lo
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x_lo:.1f} {y_lo:.1f} {Wv:.1f} {Hv:.1f}" '
            f'width="{Wv:.0f}" height="{Hv:.0f}">{body}</svg>')


CA, CB = BLUE, "#8a5a00"


def L_solid(a, b, unit="cm", s=30, split=True, show=None):
    """two prisms side by side on the floor, both flush at the front: a = (l, w, h) on the left, b = (l, w, h) on the
    right (shorter). show: indexes of the labels to write (0 to 2 for A: l, h, w; 3 to 5 for B). Returns (svg, volume)."""
    (l1, w1, h1), (l2, w2, h2) = a, b
    ca, cb = ("A", "B") if split else ("N", "N")
    boxes = [(0, 0, 0, l1, w1, h1, ca), (l1, 0, 0, l1 + l2, w2, h2, cb)]
    u = f" {unit}" if unit else ""
    A_, B_ = (CA, CB) if split else (None, None)
    la = [(f"{l1}{u}", (0, 0, 0), (l1, 0, 0), A_, "below"),
          (f"{h1}{u}", (0, 0, 0), (0, 0, h1), A_, "left"),
          (f"{w1}{u}", (0, 0, h1), (0, w1, h1), A_, "left"),
          (f"{l2}{u}", (l1, 0, 0), (l1 + l2, 0, 0), B_, "below"),
          (f"{h2}{u}", (l1 + l2, w2, 0), (l1 + l2, w2, h2), B_, "right"),
          (f"{w2}{u}", (l1 + l2, 0, 0), (l1 + l2, w2, 0), B_, "slant")]
    if show is not None:
        la = [x for i, x in enumerate(la) if i in show]
    names = [_tag("A", 0, l1, 0, w1, 0, h1, s), _tag("B", l1, l1 + l2, 0, w2, 0, h2, s)] if split else []
    return prisms(boxes, la, s=s, names=names), l1 * w1 * h1 + l2 * w2 * h2


def _tag(t, x0, x1, y0, y1, z0, z1, s):
    """where to put a prism's letter: the middle of its front face, or of its top face when the front is short."""
    if (z1 - z0) * s >= 36:
        return (t, (x0 + x1) / 2, y0, (z0 + z1) / 2)
    return (t, (x0 + x1) / 2, (y0 + y1) / 2, z1)


def stack_solid(a, b, unit="cm", s=30, split=True, show=None, back=True):
    """prism b sits on top of prism a, flush with a's left face and with its back (back=True) or front face."""
    (l1, w1, h1), (l2, w2, h2) = a, b
    ca, cb = ("A", "B") if split else ("N", "N")
    y0 = w1 - w2 if back else 0
    boxes = [(0, 0, 0, l1, w1, h1, ca), (0, y0, h1, l2, y0 + w2, h1 + h2, cb)]
    u = f" {unit}" if unit else ""
    A_, B_ = (CA, CB) if split else (None, None)
    top = h1 + h2
    la = [(f"{l1}{u}", (0, 0, 0), (l1, 0, 0), A_, "below"),
          (f"{h1}{u}", (0, 0, 0), (0, 0, h1), A_, "left"),
          (f"{w1}{u}", (l1, 0, h1), (l1, w1, h1), A_, "right"),
          (f"{l2}{u}", (0, y0 + w2, top), (l2, y0 + w2, top), B_, "above"),
          (f"{h2}{u}", (0, y0, h1), (0, y0, top), B_, "left"),
          (f"{w2}{u}", (l2, y0, top), (l2, y0 + w2, top), B_, "right")]
    if show is not None:
        la = [x for i, x in enumerate(la) if i in show]
    names = [("A", l1 / 2, 0, h1 / 2), _tag("B", 0, l2, y0, y0 + w2, h1, h1 + h2, s)] if split else []
    return prisms(boxes, la, s=s, names=names), l1 * w1 * h1 + l2 * w2 * h2


def box(l, w, h, unit="cm", s=22, col="A"):
    """one labelled rectangular prism: length below, height on the left, width on the right."""
    u = f" {unit}" if unit else ""
    la = [(f"{l}{u}", (0, 0, 0), (l, 0, 0), None, "below"), (f"{h}{u}", (0, 0, 0), (0, 0, h), None, "left"),
          (f"{w}{u}", (l, 0, 0), (l, w, 0), None, "right")]
    return prisms([(0, 0, 0, l, w, h, col)], la, s=s)


# ---------------------------------------------------------------- fraction line plots
def _frac_txt(x, y, v, fs=19, col=INK, bold=False, den=None):
    """a value written as a whole number, a stacked fraction, or a mixed number, centered at x (baseline of the fraction bar y).
    den: write the fraction part in this denominator (2/8, not 1/4)."""
    v = Fr(v)
    w = int(v)
    f = v - w
    fw = ' font-weight="700"' if bold else ""
    if f == 0:
        return f'<text x="{x:.1f}" y="{y+7:.1f}" {F} font-size="{fs+2}"{fw} fill="{col}" text-anchor="middle">{w}</text>'
    n, d = f.numerator, f.denominator
    if den and den % d == 0:
        n, d = n * den // d, den
    sf = fs - 3
    out = ""
    fx = x
    if w:
        fx = x + 6
        out += f'<text x="{x-5:.1f}" y="{y+7:.1f}" {F} font-size="{fs+2}"{fw} fill="{col}" text-anchor="middle">{w}</text>'
    out += (f'<text x="{fx:.1f}" y="{y-3:.1f}" {F} font-size="{sf}"{fw} fill="{col}" text-anchor="middle">{n}</text>'
            f'<line x1="{fx-7:.1f}" y1="{y+1:.1f}" x2="{fx+7:.1f}" y2="{y+1:.1f}" stroke="{col}" stroke-width="1.4"/>'
            f'<text x="{fx:.1f}" y="{y+16:.1f}" {F} font-size="{sf}"{fw} fill="{col}" text-anchor="middle">{d}</text>')
    return out


def fplot(lo, hi, den, data=(), ppu=None, rows=None, blank=False, unit="inches", what="Length", label_all=True,
          ring=None, W=400, fixed=False):
    """a fraction line plot from lo to hi (Fractions or numbers), ticks every 1/den, each tick labelled (label_all) or
    only the whole numbers. data: values (one X each). blank: an empty plot students fill (data-write). ring: a value
    whose column gets a red dashed ring (count it). Label under the line: what (unit)."""
    lo, hi = Fr(lo), Fr(hi)
    n = int((hi - lo) * den)
    x0 = 36
    ppu = ppu or max(38, min(80, (W - 2 * x0) / n))
    cnt = {}
    for v in data:
        cnt[Fr(v)] = cnt.get(Fr(v), 0) + 1
    rows = rows or max([5] + [c + 1 for c in cnt.values()])
    xs_h = 25
    top = 8
    base = top + rows * xs_h + 12
    Wd = x0 * 2 + n * ppu
    body = f'<line x1="{x0-18}" y1="{base}" x2="{x0+n*ppu+18}" y2="{base}" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(n + 1):
        x = x0 + i * ppu
        v = lo + Fr(i, den)
        whole = v.denominator == 1
        body += f'<line x1="{x:.1f}" y1="{base-(10 if whole else 7)}" x2="{x:.1f}" y2="{base+(10 if whole else 7)}" stroke="{INK}" stroke-width="{2.4 if whole else 1.8}"/>'
        if label_all or whole:
            body += _frac_txt(x, base + 34, v, fs=22, den=den if fixed else None)
    for v, c in cnt.items():
        x = x0 + float((v - lo) * den) * ppu
        for k in range(c):
            y = base - 20 - k * xs_h
            body += f'<text x="{x:.1f}" y="{y+9:.1f}" {F} font-size="25" font-weight="700" fill="{BLUE}" text-anchor="middle">X</text>'
    if ring is not None:
        x = x0 + float((Fr(ring) - lo) * den) * ppu
        body += f'<rect x="{x-18:.1f}" y="{top-2}" width="36" height="{base-top-12}" fill="none" stroke="{QRED}" stroke-width="2.2" stroke-dasharray="5 4" rx="7"/>'
    body += f'<text x="{Wd/2:.0f}" y="{base+72}" {F} font-size="21" text-anchor="middle">{what} ({unit})</text>'
    out = svg._svg(round(Wd), base + 80, body)
    return WR(out) if blank else out


def data_list(vals, per_row=6, fs=22, title=None, den=None):
    """a data set written as fraction cards in rows (the values to plot)."""
    vals = [Fr(v) for v in vals]
    cw, ch = 62, 54
    rows = (len(vals) + per_row - 1) // per_row
    top = 30 if title else 4
    W = min(len(vals), per_row) * (cw + 10) + 6
    body = ""
    if title:
        body += f'<text x="{W/2:.0f}" y="21" {F} font-size="19" font-weight="700" text-anchor="middle">{title}</text>'
    for i, v in enumerate(vals):
        r, c = divmod(i, per_row)
        x, y = 4 + c * (cw + 10), top + r * (ch + 8)
        body += f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="7" fill="#fff8e1" stroke="#c79a1e" stroke-width="1.6"/>'
        body += _frac_txt(x + cw / 2, y + ch / 2 - 2, v, fs=fs, den=den)
    return svg._svg(W, top + rows * (ch + 8), body)


# ---------------------------------------------------------------- quadrilaterals
def _ticks(p, q, k, L=9):
    """k small tick marks across the middle of side pq (equal sides)."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    ex, ey = q[0] - p[0], q[1] - p[1]
    n = (ex * ex + ey * ey) ** 0.5
    ux, uy = ex / n, ey / n
    nx, ny = -uy, ux
    out = ""
    for i in range(k):
        o = (i - (k - 1) / 2) * 6 - 14
        cx, cy = mx + ux * o, my + uy * o
        out += f'<line x1="{cx-nx*L:.1f}" y1="{cy-ny*L:.1f}" x2="{cx+nx*L:.1f}" y2="{cy+ny*L:.1f}" stroke="{QRED}" stroke-width="2.2"/>'
    return out


def _arrows(p, q, k, L=8, off=16):
    """k small arrow heads on side pq (parallel sides)."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    ex, ey = q[0] - p[0], q[1] - p[1]
    n = (ex * ex + ey * ey) ** 0.5
    ux, uy = ex / n, ey / n
    nx, ny = -uy, ux
    out = ""
    for i in range(k):
        o = (i - (k - 1) / 2) * 8 + off
        tx, ty = mx + ux * o, my + uy * o
        a = (tx - ux * L + nx * L * 0.7, ty - uy * L + ny * L * 0.7)
        b = (tx - ux * L - nx * L * 0.7, ty - uy * L - ny * L * 0.7)
        out += f'<polyline points="{a[0]:.1f},{a[1]:.1f} {tx:.1f},{ty:.1f} {b[0]:.1f},{b[1]:.1f}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>'
    return out


def _right(p, q, r, s=13):
    """right-angle square at vertex q between sides qp and qr."""
    def u(a, b):
        ex, ey = b[0] - a[0], b[1] - a[1]
        n = (ex * ex + ey * ey) ** 0.5
        return ex / n, ey / n
    a, b = u(q, p), u(q, r)
    p1 = (q[0] + a[0] * s, q[1] + a[1] * s)
    p2 = (q[0] + a[0] * s + b[0] * s, q[1] + a[1] * s + b[1] * s)
    p3 = (q[0] + b[0] * s, q[1] + b[1] * s)
    return f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.8"/>'


QUADS = {
    # name: (points, equal-side ticks per side, parallel arrows per side, right angles at vertices)
    "square": ([(0, 0), (110, 0), (110, 110), (0, 110)], [1, 1, 1, 1], [1, 2, 1, 2], [0, 1, 2, 3]),
    "rectangle": ([(0, 0), (170, 0), (170, 96), (0, 96)], [1, 2, 1, 2], [1, 2, 1, 2], [0, 1, 2, 3]),
    "rhombus": ([(70, 0), (140, 58), (70, 116), (0, 58)], [1, 1, 1, 1], [1, 2, 1, 2], []),
    "parallelogram": ([(46, 0), (196, 0), (150, 96), (0, 96)], [1, 2, 1, 2], [1, 2, 1, 2], []),
    "trapezoid": ([(46, 0), (136, 0), (190, 96), (0, 96)], [0, 0, 0, 0], [1, 0, 1, 0], []),
    "kite": ([(60, 0), (120, 42), (60, 140), (0, 42)], [1, 2, 2, 1], [0, 0, 0, 0], []),
    "quadrilateral": ([(20, 10), (150, 0), (178, 104), (0, 80)], [0, 0, 0, 0], [0, 0, 0, 0], []),
}


def quad(kind, marks=True, fill="#cfe3f5", rot=0, scale=1.0, label=None, tag=None):
    """one quadrilateral with its marks (equal-side ticks, parallel arrows, right angles). rot: turn (degrees), so a
    square can stand on a corner. label: a name under it. tag: a letter (A, B ...) in its corner."""
    import math
    pts, ticks, arr, rights = QUADS[kind]
    cx = sum(p[0] for p in pts) / 4
    cy = sum(p[1] for p in pts) / 4
    t = math.radians(rot)
    P = [(((x - cx) * math.cos(t) - (y - cy) * math.sin(t)) * scale, ((x - cx) * math.sin(t) + (y - cy) * math.cos(t)) * scale) for x, y in pts]
    minx, miny = min(p[0] for p in P), min(p[1] for p in P)
    pad = 20
    P = [(x - minx + pad, y - miny + pad) for x, y in P]
    W = max(p[0] for p in P) + pad
    H = max(p[1] for p in P) + pad
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in P)
    body = f'<polygon points="{d}" fill="{fill}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
    mk = {"ticks", "arrows", "right"} if marks is True else set(marks or ())
    if mk:
        for i in range(4):
            p, q = P[i], P[(i + 1) % 4]
            if ticks[i] and "ticks" in mk:
                body += _ticks(p, q, ticks[i])
            if arr[i] and "arrows" in mk:
                body += _arrows(p, q, arr[i]) if i < 2 else _arrows(q, p, arr[i], off=-12)
        for i in (rights if "right" in mk else ()):
            body += _right(P[i - 1], P[i], P[(i + 1) % 4])
    if tag:
        body += (f'<circle cx="16" cy="16" r="14" fill="#fefefe" stroke="{INK}" stroke-width="1.5"/>'
                 f'<text x="16" y="23" {F} font-size="19" font-weight="700" text-anchor="middle">{tag}</text>')
    if label:
        H += 28
        body += f'<text x="{W/2:.1f}" y="{H-8:.1f}" {F} font-size="20" font-weight="700" text-anchor="middle">{label}</text>'
    return svg._svg(round(W), round(H), body)


def quads_row(kinds, tags=True, labels=None, gap=26, **kw):
    pics = [quad(k, tag=(chr(65 + i) if tags else None), label=(labels[i] if labels else None), **kw) for i, k in enumerate(kinds)]
    return side(*pics, gap=gap)


def tree(blanks=(), W=430, highlight=None):
    """the quadrilateral family tree: quadrilateral, then parallelogram, then rectangle and rhombus, then square (each box
    holds every shape under it). blanks: names left as empty write-in boxes (data-write). highlight: a name drawn in yellow."""
    nodes = {"quadrilateral": (W / 2, 32), "parallelogram": (W / 2, 114), "rectangle": (W / 2 - 112, 196),
             "rhombus": (W / 2 + 112, 196), "square": (W / 2, 278)}
    edges = [("quadrilateral", "parallelogram"), ("parallelogram", "rectangle"), ("parallelogram", "rhombus"),
             ("rectangle", "square"), ("rhombus", "square")]
    bw, bh = 200, 54
    body = ""
    for a, b in edges:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        body += f'<line x1="{x1:.0f}" y1="{y1+bh/2:.0f}" x2="{x2:.0f}" y2="{y2-bh/2:.0f}" stroke="#7a8794" stroke-width="2.4"/>'
    for name, (x, y) in nodes.items():
        blank = name in blanks
        fill = "#fff" if blank else ("#fff1a8" if name == highlight else "#e8f1fb")
        body += f'<rect x="{x-bw/2:.0f}" y="{y-bh/2:.0f}" width="{bw}" height="{bh}" rx="10" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
        if not blank:
            body += f'<text x="{x:.0f}" y="{y+9:.0f}" {F} font-size="27" font-weight="700" text-anchor="middle">{name}</text>'
    out = svg._svg(W, 310, body)
    return WR(out) if blanks else out


def triangle_angles(a, b, unknown="?", W=260, H=170):
    """a triangle with two angles written in and the third shown as ? (for a warm-up)."""
    import math
    A = (20, H - 20)
    B = (W - 20, H - 20)
    ta, tb = math.radians(a), math.radians(b)
    base = B[0] - A[0]
    # apex from the two base angles
    x = base * math.tan(tb) / (math.tan(ta) + math.tan(tb))
    y = x * math.tan(ta)
    C = (A[0] + x, A[1] - y)
    sc = min(1.0, (H - 40) / y)
    C = (A[0] + x, A[1] - y * sc)
    d = f"{A[0]},{A[1]} {B[0]},{B[1]} {C[0]:.1f},{C[1]:.1f}"
    body = f'<polygon points="{d}" fill="#fde7cf" stroke="{INK}" stroke-width="2.4"/>'
    body += f'<text x="{A[0]+34}" y="{A[1]-8}" {F} font-size="20" font-weight="700">{a}°</text>'
    body += f'<text x="{B[0]-34}" y="{B[1]-8}" {F} font-size="20" font-weight="700" text-anchor="end">{b}°</text>'
    body += f'<text x="{C[0]:.1f}" y="{C[1]+34:.1f}" {F} font-size="22" font-weight="700" fill="{QRED}" text-anchor="middle">{unknown}</text>'
    return svg._svg(W, H, body)


def right_tri(b, h, unit="cm", s=22):
    """a right triangle with base b and height h labelled (warm-up: area)."""
    pad = 34
    W, H = b * s + 2 * pad + 20, h * s + 2 * pad
    A = (pad + 20, pad + h * s)
    B = (pad + 20 + b * s, pad + h * s)
    C = (pad + 20, pad)
    body = f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="#d8efd2" stroke="{INK}" stroke-width="2.4"/>'
    body += _right(B, A, C)
    body += f'<text x="{(A[0]+B[0])/2}" y="{A[1]+26}" {F} font-size="20" font-weight="700" text-anchor="middle">{b} {unit}</text>'
    body += f'<text x="{A[0]-8}" y="{(A[1]+C[1])/2+7}" {F} font-size="20" font-weight="700" text-anchor="end">{h} {unit}</text>'
    return svg._svg(W + 10, H, body)


def parallelogram_bh(b, h, unit="cm", s=22):
    """a parallelogram with base b and a dashed perpendicular height h (warm-up: area)."""
    pad = 34
    off = 2 * s
    W, H = b * s + off + 2 * pad + 20, h * s + 2 * pad
    x0 = pad + 20
    A = (x0, pad + h * s); B = (x0 + b * s, pad + h * s); C = (x0 + b * s + off, pad); D = (x0 + off, pad)
    body = f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]} {D[0]},{D[1]}" fill="#e6dcf5" stroke="{INK}" stroke-width="2.4"/>'
    body += f'<line x1="{D[0]}" y1="{D[1]}" x2="{D[0]}" y2="{A[1]}" stroke="{INK}" stroke-width="1.8" stroke-dasharray="6 4"/>'
    body += _right((D[0], D[1]), (D[0], A[1]), B)
    body += f'<text x="{(A[0]+B[0])/2}" y="{A[1]+26}" {F} font-size="20" font-weight="700" text-anchor="middle">{b} {unit}</text>'
    body += f'<text x="{D[0]+8}" y="{(A[1]+D[1])/2+7}" {F} font-size="20" font-weight="700">{h} {unit}</text>'
    return svg._svg(W + 10, H, body)


# ---------------------------------------------------------------- picture + write-in line
def _dims(s):
    import re
    vb = re.search(r'viewBox="([-0-9. ]+)"', s).group(1).split()
    return [float(v) for v in vb]


def vstack(*pics, gap=10, align="center"):
    """pictures one under the other (each keeps its own view box), centered."""
    import re
    ds = [_dims(p) for p in pics]
    W = max(d[2] for d in ds)
    y, body = 0, ""
    for p, (x0, y0, w, h) in zip(pics, ds):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p)
        x = (W - w) / 2 if align == "center" else 0
        body += f'<svg x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}">{inner}</svg>'
        y += h + gap
    out = svg._svg(round(W), round(y - gap), body)
    return WR(out) if any('data-write' in p[:150] for p in pics) else out


def eq_row(parts, bw=66, bh=50, fs=26):
    """a write-in number sentence: parts are strings (written) or None (an empty white box). e.g.
    ["A", None, "+ B", None, "=", None, "cm³"]."""
    x, body = 4, ""
    for t in parts:
        if t is None:
            body += f'<rect x="{x}" y="4" width="{bw}" height="{bh}" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            x += bw + 10
        else:
            w = max(14, len(t) * fs * 0.55)
            body += f'<text x="{x + w/2:.1f}" y="{4 + bh/2 + fs*0.36:.1f}" {F} font-size="{fs}" text-anchor="middle">{t}</text>'
            x += w + 10
    return WR(svg._svg(round(x - 6), bh + 8, body))




def hstack(*pics, gap=16):
    """pictures side by side (each keeps its own view box), centered vertically."""
    import re
    ds = [_dims(p) for p in pics]
    H = max(d[3] for d in ds)
    x, body = 0, ""
    for p, (x0, y0, w, h) in zip(pics, ds):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p)
        body += f'<svg x="{x:.1f}" y="{(H - h) / 2:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}">{inner}</svg>'
        x += w + gap
    out = svg._svg(round(x - gap), round(H), body)
    return WR(out) if any('data-write' in p[:150] for p in pics) else out


def sum_col(unit="cm³", bw=66, bh=50, fs=26):
    """the write-in steps in a column: A [ ], B [ ], Total [ ] unit."""
    rows = [("A", ""), ("B", ""), ("Total", unit)]
    lw = 78
    body = ""
    for i, (t, u) in enumerate(rows):
        y = 4 + i * (bh + 16)
        body += f'<text x="{lw - 8}" y="{y + bh/2 + fs*0.36:.1f}" {F} font-size="{fs}" text-anchor="end">{t}</text>'
        body += f'<rect x="{lw}" y="{y}" width="{bw}" height="{bh}" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        if u:
            body += f'<text x="{lw + bw + 8}" y="{y + bh/2 + fs*0.36:.1f}" {F} font-size="{fs}">{u}</text>'
    W = lw + bw + 8 + len(unit) * fs * 0.62 + 6
    return WR(svg._svg(round(W), 3 * bh + 2 * 16 + 8, body))


def with_sum(pic, unit="cm³", gap=26):
    """the solid, with the write-in steps A [ ], B [ ], Total [ ] beside it."""
    return hstack(pic, sum_col(unit), gap=gap)


def sum_grid(unit="cm³", bw=66, bh=50, fs=26):
    """the write-in steps in 2 rows: A [ ]  B [ ] / Total [ ] unit."""
    body = ""
    def cell(x, y, t):
        return (f'<text x="{x - 8}" y="{y + bh/2 + fs*0.36:.1f}" {F} font-size="{fs}" text-anchor="end">{t}</text>'
                f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    body += cell(40, 4, "A") + cell(160, 4, "B")
    y2 = bh + 20
    body += cell(110, y2, "Total") + f'<text x="{110 + bw + 8}" y="{y2 + bh/2 + fs*0.36:.1f}" {F} font-size="{fs}">{unit}</text>'
    W = max(160 + bw + 4, 110 + bw + 8 + len(unit) * fs * 0.62 + 6)
    return WR(svg._svg(round(W), y2 + bh + 4, body))


def with_sum2(pic, unit="cm³", gap=12):
    return vstack(pic, sum_grid(unit), gap=gap)


def work_lines(unit="cm³", L=470, row=112, fs=30, bw=84, bh=62):
    """3 writing rows for the working: A: ________ = [ ] unit / B: ________ = [ ] unit / Total: ________ = [ ] unit.
    The line holds the calculation (2 × 5 × 3, 2 × 3 × 1, 30 + 6), the box holds the result (30, 6, 36)."""
    lw = 104
    body = ""
    for i, (t, c) in enumerate([("A:", CA), ("B:", CB), ("Total:", INK)]):
        top = 6 + i * row
        y = top + bh - 6                      # writing line level with the bottom of the box
        tx = top + bh / 2 + fs * 0.36
        body += f'<text x="{lw - 12}" y="{tx:.1f}" {F} font-size="{fs}" font-weight="700" fill="{c}" text-anchor="end">{t}</text>'
        body += f'<line x1="{lw}" y1="{y}" x2="{lw + L}" y2="{y}" stroke="{INK}" stroke-width="2"/>'
        bx = lw + L + 46
        body += f'<text x="{lw + L + 23}" y="{tx:.1f}" {F} font-size="{fs}" text-anchor="middle">=</text>'
        body += f'<rect x="{bx}" y="{top}" width="{bw}" height="{bh}" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        body += f'<text x="{bx + bw + 10}" y="{tx:.1f}" {F} font-size="{fs}">{unit}</text>'
    W = lw + L + 46 + bw + 10 + len(unit) * fs * 0.62 + 6
    return WR(svg._svg(round(W), 2 * row + bh + 12, body))


def with_lines(pic, unit="cm³", gap=40):
    """the solid on the left, scaled up to the height of the 3 writing rows on the right (a full-width problem)."""
    import re
    lines = work_lines(unit)
    x0, y0, w, h = _dims(pic)
    H = _dims(lines)[3]
    k = min(H / h, 1.9)
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', pic)
    big = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}" '
           f'width="{w * k:.0f}" height="{h * k:.0f}">{inner}</svg>')
    big = re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"', lambda m: m.group(0), big)
    # restate the view box in the scaled size so hstack places it at k times
    big = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w * k:.1f} {h * k:.1f}" width="{w * k:.0f}" height="{h * k:.0f}">'
           f'<svg x="0" y="0" width="{w * k:.1f}" height="{h * k:.1f}" viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}">{inner}</svg></svg>')
    return hstack(big, lines, gap=gap)
