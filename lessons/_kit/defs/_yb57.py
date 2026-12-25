"""Shared helpers for year batch yb57 (G5 W25: the mean; K W26: make equal groups by grouping; G1 W26: recognise a
third; G2 W26: fractions and scales, recognise and describe 2D and 3D shapes; G3 W26: interpret charts, comparison sum
and difference, polygons; G4 W26: perimeter of polygons). Not a lesson (the leading underscore keeps it from
auto-loading). Big, plain pictures: groups in red rings (K), cube towers that level out to the mean (G5), shapes cut
into 3 parts (G1), 0 to 1 scales, rulers, pitchers and kg dials marked in fractions with stacked labels (G2), picture graphs
with a key and part symbols, bar graphs with a scale in 2s, 5s or 10s (G3), labeled polygons with equal-side tick marks
(G3, G4). Every picture uses svg._svg."""
import math
import re
import svg

F = 'font-family="Andika, sans-serif"'
INK = "#222"
RED, YEL, GRN, BLU = "#d62828", "#f2c300", "#3f9b3a", "#2f6fd1"
RING = "#d12f2f"
WATER = "#8cc8f0"
GRIDC = "#b9c6d3"
BARS = ["#5fb5ee", "#f6a04d", "#8fd18a", "#ffd84d", "#c59be6", "#ef7f6c"]


def T(x, y, t, fs=26, w="700", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def W(s):
    """mark a picture students write into."""
    return s if 'data-write' in s[:160] else s.replace('<svg ', '<svg data-write="1" ', 1)


def nc(s):
    """a picture with no write-in cells."""
    return re.sub(r'<(rect|circle)\b(?![^>]*data-cell)', r'<\1 data-cell="0"', s)


def svgw(w, h, b, write=False):
    out = svg._svg(round(w), round(h), b)
    return W(out) if write else nc(out)


def sfrac(x, y, n, d, fs=26, fill=INK, w="700"):
    """a stacked fraction in SVG centered at x: numerator over a bar over denominator; y = the bar's y."""
    bw = fs * 0.62 * max(len(str(n)), len(str(d))) + 8
    return (T(x, y - fs * 0.18, n, fs, w, fill) + f'<line x1="{x - bw / 2:.1f}" y1="{y:.1f}" x2="{x + bw / 2:.1f}" y2="{y:.1f}" '
            f'stroke="{fill}" stroke-width="{max(2, fs / 12):.1f}"/>' + T(x, y + fs * 0.92, d, fs, w, fill))


# ---------------------------------------------------------------- K: groups
def _o(kind, cx, cy, s, col=None):
    if kind == "counter":
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{s * 0.42:.1f}" fill="{col or RED}" stroke="{INK}" stroke-width="2.2"/>'
    from defs._cc_b1 import obj
    return obj(kind, cx, cy, s * 0.9, col)


def ring_rows(groups, kind="counter", s=44, gap=8, vgap=18, ring=True, write=False, col=None):
    """each group is one row of objects with a red ring around it; the rows stack one under another (K grouping:
    "3 equal groups of 10"). ring=False: the same rows without rings (students circle each row)."""
    pad = 12
    per = max(groups)
    b = ""
    for r, n in enumerate(groups):
        y = pad + r * (s + vgap) + s / 2 + 4
        w = n * (s + gap) - gap
        x0 = pad + 8 + (per * (s + gap) - gap - w) / 2
        for i in range(n):
            b += _o(kind, x0 + s / 2 + i * (s + gap), y, s, col)
        if ring:
            b += (f'<rect x="{x0 - 8:.1f}" y="{y - s / 2 - 7:.1f}" width="{w + 16:.1f}" height="{s + 14}" rx="{(s + 14) / 2:.1f}" '
                  f'fill="none" stroke="{RING}" stroke-width="3.4"/>')
    out = svg._svg(2 * pad + 16 + per * (s + gap) - gap, 2 * pad + 8 + len(groups) * (s + vgap) - vgap, b)
    return W(out) if write else out


def ring_grid(n, size, per_row, kind="counter", s=44, gap=8, ring=True, write=False, col=None, sep=26):
    """n objects in groups of `size`, `per_row` groups on each row, a red ring around each group (ring=False: plain,
    the groups still sit apart so students can circle them)."""
    pad = 12
    k = n // size
    rows = (k + per_row - 1) // per_row
    gw = size * (s + gap) - gap
    b = ""
    for g in range(k):
        x0 = pad + 8 + (g % per_row) * (gw + sep + 16)
        y = pad + 4 + (g // per_row) * (s + 30) + s / 2
        for i in range(size):
            b += _o(kind, x0 + s / 2 + i * (s + gap), y, s, col)
        if ring:
            b += (f'<rect x="{x0 - 8:.1f}" y="{y - s / 2 - 7:.1f}" width="{gw + 16:.1f}" height="{s + 14}" rx="{(s + 14) / 2:.1f}" '
                  f'fill="none" stroke="{RING}" stroke-width="3.4"/>')
    out = svg._svg(2 * pad + 16 + min(k, per_row) * (gw + sep + 16) - sep - 16, 2 * pad + 8 + rows * (s + 30) - 30, b)
    return W(out) if write else out


# ---------------------------------------------------------------- G1: thirds
SHADE = "#9ecbe8"


def piece_and_space(pw=70, ph=90, area=250):
    """a small shaded rectangle (1 third of a shape) on the left of an empty dotted drawing area (draw the whole)."""
    b = (f'<rect x="6" y="{6 + area / 2 - ph / 2:.1f}" width="{pw}" height="{ph}" fill="{SHADE}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
         f'<rect x="{pw + 40}" y="6" width="{area * 1.3:.0f}" height="{area}" fill="white" stroke="#999" stroke-width="1.6" stroke-dasharray="6 6" data-cell="1"/>')
    return W(svg._svg(pw + 46 + area * 1.3, area + 12, b))


# ---------------------------------------------------------------- G2: fractions on scales (whole = 1)
def _sbox(x, y, bw=46, bh=40):
    """an empty stacked fraction box (box over a bar over a box) centered at x, bar at y."""
    return (f'<rect x="{x - bw / 2:.1f}" y="{y - bh - 6:.1f}" width="{bw}" height="{bh}" fill="white" stroke="{INK}" stroke-width="2.2"/>'
            f'<line x1="{x - bw / 2 - 4:.1f}" y1="{y:.1f}" x2="{x + bw / 2 + 4:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="2.6"/>'
            f'<rect x="{x - bw / 2:.1f}" y="{y + 6:.1f}" width="{bw}" height="{bh}" fill="white" stroke="{INK}" stroke-width="2.2"/>')


def _arrow_down(x, y, col=RED, L=46):
    return (f'<line x1="{x:.1f}" y1="{y - L}" x2="{x:.1f}" y2="{y - 18}" stroke="{col}" stroke-width="7"/>'
            f'<polygon points="{x:.1f},{y - 2} {x - 15:.1f},{y - 26} {x + 15:.1f},{y - 26}" fill="{col}"/>')


def fline(d, arrow=None, labels="ends", boxes=(), unit="", w=400, fs=40, hl=None):
    """a 0 to 1 scale (number line) in d equal parts. labels: 'ends' (0 and 1), 'all' (stacked fractions at every
    mark) or a list of mark indexes; boxes: marks with an empty stacked box to write in; arrow: a red arrow above
    mark k. unit: written after 0 and 1 ('m', 'kg'). hl: shade the first hl parts (the parts counted)."""
    x0, y = 50, 110
    step = w / d
    b = ""
    if hl:
        b += f'<rect x="{x0}" y="{y - 14}" width="{hl * step:.1f}" height="28" fill="#fff07a" data-cell="0"/>'
    b += f'<line x1="{x0}" y1="{y}" x2="{x0 + w}" y2="{y}" stroke="{INK}" stroke-width="5"/>'
    show = set(range(d + 1)) if labels == "all" else ({0, d} if labels == "ends" else set(labels) | {0, d})
    for k in range(d + 1):
        x = x0 + k * step
        end = k in (0, d)
        b += f'<line x1="{x:.1f}" y1="{y - (26 if end else 20)}" x2="{x:.1f}" y2="{y + (26 if end else 20)}" stroke="{INK}" stroke-width="{5 if end else 4}"/>'
        if k in boxes:
            b += _sbox(x, y + 84, 52, 46)
        elif k in show:
            if end:
                t = ("0" if k == 0 else "1") + (f" {unit}" if unit else "")
                b += T(x, y + 30 + fs, t, fs)
            else:
                b += sfrac(x, y + 30 + fs, k, d, fs)
    if arrow is not None:
        b += _arrow_down(x0 + arrow * step, y - 6, L=80)
    H = y + (146 if boxes or (labels not in ("ends",)) else 50 + fs)
    out = svg._svg(round(2 * x0 + w), round(H), b)
    return W(out) if boxes else nc(out)


def ruler1(d, upto, w=400, fs=36, ribbon="#e64b8b", labels="ends", boxes=()):
    """a 1 meter stick (0 m to 1 m) marked in d equal parts, a ribbon lying on it from 0 to mark `upto`."""
    x0, y = 50, 70
    step = w / d
    b = (f'<rect x="{x0 - 14}" y="{y}" width="{w + 28}" height="60" rx="6" fill="#f7e2a8" stroke="{INK}" stroke-width="3.4"/>'
         f'<rect x="{x0}" y="{y - 46}" width="{upto * step:.1f}" height="36" rx="6" fill="{ribbon}" stroke="{INK}" stroke-width="2.6"/>')
    for k in range(d + 1):
        x = x0 + k * step
        b += f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y + (38 if k in (0, d) else 30)}" stroke="{INK}" stroke-width="4"/>'
    b += T(x0, y + 56 + fs, "0 m", fs) + T(x0 + w, y + 56 + fs, "1 m", fs)
    for k in boxes:
        b += _sbox(x0 + k * step, y + 112)
    out = svg._svg(round(2 * x0 + w), round(y + (170 if boxes else 64 + fs)), b)
    return W(out) if boxes else nc(out)


def jug1(d, k, wd=170, ht=260, fs=28, label="1 liter", marks=True, name=None):
    """a measuring pitcher: the top line is 1 liter, d equal parts marked on the side, water up to mark k."""
    x0, y0 = 30, 70
    bot = y0 + ht
    lvl = bot - ht * k / d
    b = ""
    b += f'<rect x="{x0}" y="{lvl:.1f}" width="{wd}" height="{bot - lvl:.1f}" fill="{WATER}" data-cell="0"/>'
    b += (f'<path d="M{x0},{y0 - 20} L{x0},{bot} L{x0 + wd},{bot} L{x0 + wd},{y0 - 20}" fill="none" stroke="{INK}" stroke-width="4"/>'
          f'<path d="M{x0 + wd},{y0 + 10} C{x0 + wd + 56},{y0 + 10} {x0 + wd + 56},{y0 + ht * .55} {x0 + wd},{y0 + ht * .55}" fill="none" stroke="{INK}" stroke-width="7"/>')
    if marks:
        for i in range(1, d + 1):
            y = bot - ht * i / d
            b += f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + (wd * .42 if i == d else wd * .3):.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="3"/>'
        b += T(x0 + wd / 2 + 14, y0 - 34, label, fs, anchor="middle")
    if name:
        b += T(x0 + wd / 2, bot + fs + 10, name, fs + 4)
    return nc(svg._svg(round(x0 + wd + 70), round(bot + (fs + 22 if name else 10)), b))


def dial1(d, k, r=150, fs=28, unit="kg", needle=RED):
    """a weighing scale window: a half-circle dial from 0 kg (left) to 1 kg (right) in d equal parts, the needle on
    mark k (k may be a fraction of a part)."""
    cx, cy = r + 40, r + 30
    b = (f'<rect x="10" y="10" width="{2 * r + 60}" height="{r + 86}" rx="22" fill="#e7ebef" stroke="{INK}" stroke-width="3"/>'
         f'<path d="M{cx - r},{cy} A{r},{r} 0 0 1 {cx + r},{cy} Z" fill="white" stroke="{INK}" stroke-width="3"/>')
    for i in range(d + 1):
        a = math.pi - math.pi * i / d
        L = 28 if i in (0, d) else 22
        b += (f'<line x1="{cx + r * math.cos(a):.1f}" y1="{cy - r * math.sin(a):.1f}" x2="{cx + (r - L) * math.cos(a):.1f}" '
              f'y2="{cy - (r - L) * math.sin(a):.1f}" stroke="{INK}" stroke-width="3"/>')
    b += T(cx - r + 6, cy + fs + 8, "0", fs, anchor="start") + T(cx + r - 4, cy + fs + 8, f"1 {unit}", fs, anchor="end")
    a = math.pi - math.pi * k / d
    b += (f'<line x1="{cx}" y1="{cy}" x2="{cx + (r - 30) * math.cos(a):.1f}" y2="{cy - (r - 30) * math.sin(a):.1f}" stroke="{needle}" '
          f'stroke-width="6" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="9" fill="{INK}"/>')
    return nc(svg._svg(2 * r + 80, r + 106, b))


def row(pics, gap=40, fs=34, letters=True, valign="bottom"):
    """pictures side by side (bottoms lined up), a letter A, B, C under each."""
    sizes = []
    for p in pics:
        m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', p)
        sizes.append((float(m.group(1)), float(m.group(2))))
    H = max(h for _, h in sizes)
    b, x = "", 4
    for i, (p, (w, h)) in enumerate(zip(pics, sizes)):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p.strip())
        y = H - h if valign == "bottom" else (H - h) / 2
        b += f'<svg x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
        if letters:
            b += T(x + w / 2, H + fs + 8, chr(65 + i), fs)
        x += w + gap
    out = svg._svg(round(x - gap + 4), round(H + (fs + 14 if letters else 4)), b)
    return W(out) if any('data-write' in p[:200] for p in pics) else out


# ---------------------------------------------------------------- G2 / G3 / G4: 2D shapes
PFILL = ["#cfe0f5", "#fde2c8", "#e6d6f2", "#cfe8c8", "#fff3b0", "#d8f0ee", "#fde2e2"]
PTS = {
    "triangle": [(0.8, 0), (1.6, 1.3), (0, 1.3)],
    "tri_scalene": [(0.35, 0), (1.8, 1.1), (0, 1.1)],
    "tri_right": [(0, 0), (0, 1.2), (1.5, 1.2)],
    "square": [(0, 0), (1.2, 0), (1.2, 1.2), (0, 1.2)],
    "square_turned": [(0.75, 0), (1.5, 0.75), (0.75, 1.5), (0, 0.75)],
    "rectangle": [(0, 0), (1.9, 0), (1.9, 1.0), (0, 1.0)],
    "rhombus": [(0.45, 0), (1.5466, 0), (1.0966, 1.0), (0, 1.0)],   # all 4 sides 1.0966 (picture fixes G4)
    "kite": [(0.6, 0), (1.2, 0.45), (0.6, 1.5), (0, 0.45)],
    "quad": [(0, 0.25), (1.25, 0), (1.55, 1.05), (0.2, 1.25)],
    "trapezoid": [(0.45, 0), (1.35, 0), (1.8, 1.0), (0, 1.0)],
    "pentagon": None, "hexagon": None, "octagon": None, "heptagon": None,
    "pent_irr": [(0, 0.55), (0.55, 0), (1.6, 0.2), (1.35, 1.2), (0.25, 1.25)],
    "pent_house": [(0, 0.65), (0.75, 0), (1.5, 0.65), (1.5, 1.5), (0, 1.5)],
    "hex_irr": [(0, 0.55), (0.45, 0), (1.5, 0.05), (1.9, 0.7), (1.25, 1.3), (0.3, 1.15)],
    "hex_L": [(0, 0), (0.8, 0), (0.8, 0.8), (1.7, 0.8), (1.7, 1.5), (0, 1.5)],
    "oct_irr": [(0.3, 0), (1.1, 0), (1.1, 0.35), (1.6, 0.35), (1.6, 1.2), (0.6, 1.2), (0.6, 0.8), (0, 0.8)],
    "cross": [(0.5, 0), (1, 0), (1, 0.5), (1.5, 0.5), (1.5, 1), (1, 1), (1, 1.5), (0.5, 1.5), (0.5, 1), (0, 1), (0, 0.5), (0.5, 0.5)],
}
NSIDES = {"pentagon": 5, "hexagon": 6, "heptagon": 7, "octagon": 8}


def reg_pts(n, rot=None):
    rot = (-90 if n % 2 else -90 + 180 / n) if rot is None else rot
    P = [(math.cos(math.radians(rot + 360 * i / n)), math.sin(math.radians(rot + 360 * i / n))) for i in range(n)]
    mx, my = min(p[0] for p in P), min(p[1] for p in P)
    return [(x - mx, y - my) for x, y in P]


def _tick(x1, y1, x2, y2, k=1, L=11):
    """k small equal-side marks across the middle of a side."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    d = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    b = ""
    for t in range(k):
        o = (t - (k - 1) / 2) * 8
        cx, cy = mx + ux * o, my + uy * o
        b += f'<line x1="{cx - uy * L:.1f}" y1="{cy + ux * L:.1f}" x2="{cx + uy * L:.1f}" y2="{cy - ux * L:.1f}" stroke="{INK}" stroke-width="3"/>'
    return b


def pshape(kind, s=110, fill=None, ticks=False, labels=None, unit="cm", fs=30, sw=4, write=False, i=0, pad=None, out=None, inner=()):
    """one polygon: kind = a PTS name, 'pentagon' / 'hexagon' / 'heptagon' / 'octagon' (regular), 'curved_tri'
    (2 straight sides and 1 curved side), 'open' (not closed) or a list of points. s = pixels per unit.
    tick marks: equal-side marks on every side (regular shapes). labels: one length per side (None = no label) written
    outside the side with the unit ('7 cm'); out: point the labels away from this center (default the middle)."""
    fill = fill or PFILL[i % len(PFILL)]
    if kind == "curved_tri":
        b = (f'<path d="M14,{14 + s * 1.2:.1f} L{14 + s * 1.5:.1f},{14 + s * 1.2:.1f} L{14 + s * 0.75:.1f},14 '
             f'Q{14 - s * 0.35:.1f},{14 + s * 0.45:.1f} 14,{14 + s * 1.2:.1f} Z" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>')
        return svgw(28 + s * 1.5, 28 + s * 1.2, b, write)
    if kind == "open":
        b = (f'<polyline points="14,{14 + s * .25:.1f} 14,{14 + s * 1.2:.1f} {14 + s * 1.4:.1f},{14 + s * 1.2:.1f} {14 + s * 0.9:.1f},14" '
             f'fill="none" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>')
        return svgw(28 + s * 1.4, 28 + s * 1.2, b, write)
    if kind == "circle":
        b = f'<circle cx="{14 + s * .65:.1f}" cy="{14 + s * .65:.1f}" r="{s * .65:.1f}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
        return svgw(28 + s * 1.3, 28 + s * 1.3, b, write)
    pts = kind if isinstance(kind, list) else (reg_pts(NSIDES[kind]) if kind in NSIDES else PTS[kind])
    mlen = max((len(f"{l} {unit}") for l in (labels or []) if l is not None), default=0)
    lab_pad = (fs * 0.62 * mlen + fs * 0.9 if labels else 0)
    pady = 14 + (fs * 1.7 if labels else 0)
    pad = pad if pad is not None else 14 + lab_pad
    P = [(pad + x * s, pady + y * s) for x, y in pts]
    n = len(P)
    b = (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" '
         f'stroke-linejoin="round"/>')
    for (ax, ay), (bx, by) in inner:
        b += (f'<line x1="{pad + ax * s:.1f}" y1="{pady + ay * s:.1f}" x2="{pad + bx * s:.1f}" y2="{pady + by * s:.1f}" stroke="{INK}" '
              f'stroke-width="3" stroke-dasharray="9 7"/>')
    box = []
    cx = sum(p[0] for p in P) / n if out is None else pad + out[0] * s
    cy = sum(p[1] for p in P) / n if out is None else pady + out[1] * s
    # picture fixes (G4): equal-side marks only on sides that really are equal (1 mark for one set of equal sides,
    # 2 marks for the next set); a side with no equal partner gets none. Regular shapes still get 1 mark on every side.
    tk = [0] * n
    if ticks:
        ln = [math.hypot(P[(j + 1) % n][0] - P[j][0], P[(j + 1) % n][1] - P[j][1]) for j in range(n)]
        cls = []
        for j in range(n):
            if tk[j]: continue
            same = [k for k in range(n) if abs(ln[k] - ln[j]) <= 0.005 * max(ln[j], 1e-9)]
            if len(same) > 1:
                cls.append(same)
                for k in same: tk[k] = len(cls)
    for j in range(n):
        (x1, y1), (x2, y2) = P[j], P[(j + 1) % n]
        if tk[j]:
            b += _tick(x1, y1, x2, y2, tk[j])
        if labels and labels[j] is not None:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            d = math.hypot(x2 - x1, y2 - y1) or 1
            nx, ny = -(y2 - y1) / d, (x2 - x1) / d
            if (mx - cx) * nx + (my - cy) * ny < 0: nx, ny = -nx, -ny
            t = f"{labels[j]} {unit}" if unit and not str(labels[j]).endswith(unit) else str(labels[j])
            off = fs * 0.45 + 16 + abs(nx) * fs * 0.62 * len(t) / 2
            tx, ty = mx + nx * off, my + ny * (fs * 0.62 + 14) + fs * 0.36
            b += T(tx, ty, t, fs)
            tw = fs * 0.6 * len(t) / 2
            box.append((tx - tw, ty - fs * 0.9, tx + tw, ty + fs * 0.25))
    x0 = min([p[0] for p in P] + [q[0] for q in box]) - 18
    y0 = min([p[1] for p in P] + [q[1] for q in box]) - 18
    x1 = max([p[0] for p in P] + [q[2] for q in box]) + 18
    y1 = max([p[1] for p in P] + [q[3] for q in box]) + 18
    return svgw(x1 - x0, y1 - y0, f'<g transform="translate({-x0:.1f},{-y0:.1f})">{b}</g>', write)


def shape_row(kinds, s=70, gap=30, fs=34, letters=True, ticks=False):
    """shapes side by side (bottoms lined up), letters A, B, C under them."""
    return row([pshape(k, s, i=j, ticks=ticks) for j, k in enumerate(kinds)], gap=gap, fs=fs, letters=letters)


def shape_grid(kinds, per=3, s=64, cw=200, ch=190, fs=32, ticks=False):
    """shapes in a grid of equal cells (for "circle all"), a letter under each."""
    b = ""
    for j, k in enumerate(kinds):
        p = pshape(k, s, i=j, ticks=ticks)
        m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', p)
        w, h = float(m.group(1)), float(m.group(2))
        sc = min(1, (cw - 16) / w, (ch - 46) / h)
        x = (j % per) * cw + (cw - w * sc) / 2
        y = (j // per) * ch + (ch - 40 - h * sc) / 2
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p)
        b += f'<svg x="{x:.1f}" y="{y:.1f}" width="{w * sc:.1f}" height="{h * sc:.1f}" viewBox="0 0 {w} {h}">{inner}</svg>'
        b += T((j % per) * cw + cw / 2, (j // per) * ch + ch - 8, chr(65 + j), fs)
    rows = (len(kinds) + per - 1) // per
    return nc(svg._svg(per * cw, rows * ch, b))


# ---------------------------------------------------------------- G3: picture graphs with a key
def _sym(cx, cy, r, part=1.0, col="#f6a04d"):
    """a circle symbol; part 0.5 = the left half, 0.25 = a quarter, 0.75 = three quarters (pie cut from the top)."""
    if part >= 1:
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="2.2"/>'
    a = 360 * part
    x1, y1 = cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))
    return (f'<path d="M{cx:.1f},{cy:.1f} L{cx:.1f},{cy - r:.1f} A{r},{r} 0 {1 if a > 180 else 0} 1 {x1:.1f},{y1:.1f} Z" '
            f'fill="{col}" stroke="{INK}" stroke-width="2.2"/>')


def picgraph(cats, vals, key=4, what="child", r=30, gap=12, lab_w=170, fs=34, per=None, title=None, col="#f6a04d", write=False):
    """a picture graph: one row per category; vals are the real amounts, drawn as vals/key symbols (part symbols for
    halves and quarters of the key). A row value None = an empty row to draw in. Key under the graph: ● = key ___."""
    per = per or max(int(math.ceil((v or 0) / key)) for v in vals) + 1
    rh = 2 * r + 20
    Wd = lab_w + per * (2 * r + gap) + 24
    top = (fs + 18) if title else 0
    b = T(Wd / 2, fs + 4, title, fs) if title else ""
    for i, (c, v) in enumerate(zip(cats, vals)):
        y = top + 6 + i * rh
        b += (f'<rect x="4" y="{y}" width="{Wd - 8}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              f'<line x1="{lab_w}" y1="{y}" x2="{lab_w}" y2="{y + rh}" stroke="{INK}" stroke-width="2"/>' + T(lab_w / 2, y + rh / 2 + fs * .36, c, fs))
        if v is None:
            write = True
            continue
        n, left = 0, v / key
        while left > 1e-9:
            b += _sym(lab_w + 14 + r + n * (2 * r + gap), y + rh / 2, r, min(1, left), col)
            left -= 1
            n += 1
    ky = top + 6 + len(cats) * rh + 40
    b += (T(lab_w - 14, ky + fs * .36, "Key:", fs, anchor="end") + _sym(lab_w + 14 + r, ky, r, 1, col)
          + T(lab_w + 30 + 2 * r, ky + fs * .36, f"= {key} {what if key == 1 else what + ('ren' if what == 'child' else 's')}", fs, anchor="start"))
    return svgw(Wd, ky + r + 12, b, write)


# ---------------------------------------------------------------- G5: cube towers (the mean)
TCOL = ["#5fb5ee", "#f6a04d", "#8fd18a", "#ffd84d", "#c59be6", "#ef7f6c"]


def towers(vals, s=34, gap=40, fs=30, mean=None, nums=True, labels=None, level=False):
    """cube towers side by side (one color each) with the number under each. mean: a red dashed line at that height.
    level=True draws every tower at the mean height (cubes keep their colors moved across)."""
    n = len(vals)
    H = max(vals) * s
    pad = 16
    b = ""
    if level:
        m = sum(vals) // n
        pool = [TCOL[i % 6] for i, v in enumerate(vals) for _ in range(v)]
        cols = [pool[i * m:(i + 1) * m] for i in range(n)]
        vals = [m] * n
        H = max(H, m * s)
    else:
        cols = [[TCOL[i % 6]] * v for i, v in enumerate(vals)]
    for i, v in enumerate(vals):
        x = pad + i * (s + gap)
        for j in range(v):
            y = pad + H - (j + 1) * s
            b += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{cols[i][j]}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
        if nums:
            b += T(x + s / 2, pad + H + fs + 8, labels[i] if labels else v, fs)
    Wd = 2 * pad + n * (s + gap) - gap
    if mean is not None:
        y = pad + H - mean * s
        b += f'<line x1="6" y1="{y}" x2="{Wd - 6}" y2="{y}" stroke="{RED}" stroke-width="3.5" stroke-dasharray="10 7"/>'
    return svgw(Wd, pad + H + (fs + 16 if nums else 8), b)


def arrow_between(a, c, gap=26, fs=30):
    """picture a, a right arrow, picture c (towers before and after levelling)."""
    def wh(p):
        m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', p)
        return float(m.group(1)), float(m.group(2))
    (wa, ha), (wc, hc) = wh(a), wh(c)
    H = max(ha, hc)
    ar = f'<line x1="{wa + gap}" y1="{H / 2}" x2="{wa + gap + 50}" y2="{H / 2}" stroke="{INK}" stroke-width="5"/><polygon points="{wa + gap + 66},{H / 2} {wa + gap + 48},{H / 2 - 12} {wa + gap + 48},{H / 2 + 12}" fill="{INK}"/>'
    ia = re.sub(r'^<svg[^>]*>|</svg>$', '', a)
    ic = re.sub(r'^<svg[^>]*>|</svg>$', '', c)
    x2 = wa + 2 * gap + 66
    b = (f'<svg x="0" y="{H - ha}" width="{wa}" height="{ha}" viewBox="0 0 {wa} {ha}">{ia}</svg>' + ar
         + f'<svg x="{x2}" y="{H - hc}" width="{wc}" height="{hc}" viewBox="0 0 {wc} {hc}">{ic}</svg>')
    return nc(svg._svg(round(x2 + wc), round(H), b))
