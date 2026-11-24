"""Shared helpers for year batch yb57 (G5 W25: the mean; K W26: make equal groups by grouping; G1 W26: recognise a
third; G2 W26: fractions and scales, recognise and describe 2D and 3D shapes; G3 W26: interpret charts, comparison sum
and difference, polygons; G4 W26: perimeter of polygons). Not a lesson (the leading underscore keeps it from
auto-loading). Big, plain pictures: groups in red rings (K), cube towers that level out to the mean (G5), shapes cut
into 3 parts (G1), 0 to 1 scales, rulers, jugs and kg dials marked in fractions with stacked labels (G2), pictograms
with a key and part symbols, bar graphs with a scale in 2s, 5s or 10s (G3), labeled polygons with equal-side ticks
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
    """each group is one row of objects with a red ring round it; the rows stack one under another (K grouping:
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
    """n objects in groups of `size`, `per_row` groups on each row, a red ring round each group (ring=False: plain,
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
    """a measuring jug: the top line is 1 liter, d equal parts marked on the side, water up to mark k."""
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
