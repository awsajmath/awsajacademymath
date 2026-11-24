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
