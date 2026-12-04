"""Shared drawings and frames for the G1 W07 and W08 lessons (WRM Y2 Autumn Block 1 Steps 10 to 16):
10s and 1s on the number line to 100, Estimate numbers on a number line, Compare objects, Compare numbers,
Order objects and numbers, Count in 2s, 5s and 10s, Count in 3s.
Not a lesson (name starts with _). Big, organized pictures for SPED/ELL: one clean number line (from
defs/_g2_numberline.py), base 10, ten frames and bags of 10 side by side with labels, cube towers for counting in
steps, and small warm-up pictures (a clock, towers, children, a ruler, a balance, shapes and sorting sets)."""
import math
import svg
from lessons import BOX, SBOX
from defs._g2_numberline import nl, hops  # noqa: F401
from defs._k_w09 import b10, tfn, trk, bundles  # noqa: F401
from defs._k_w13 import pic
from defs._g2_mult import groups, cards, hsq  # noqa: F401
from defs.g2_reasoning_about_multiplication import label, _bottom
from defs.g2_doubling_and_halving import _h

_F = 'font-family="Andika, sans-serif"'
RED, BLUE, YEL, GRN, ORG, PUR = "#d62828", "#2f6fd1", "#f2c300", "#3f9b3a", "#f08a24", "#7b4bb7"
HEAD = "#dcebfa"


def _w(s):
    return s if 'data-write' in s[:200] else s.replace('<svg ', '<svg data-write="1" ', 1)


# ---------------------------------------------------------------- frames
def eq(text):
    """one frame line: {B} = box, {S} = small box."""
    return f'<p class="frame">{text.replace("{B}", BOX).replace("{S}", SBOX)}</p>'


def eqs(*texts):
    return "".join(eq(t) for t in texts)


def picks(*words):
    """words to circle, on one line."""
    return '<p class="choices">' + "".join(f'<span class="ch">{w}</span>' for w in words) + '</p>'


PHRASES = picks("less than", "greater than", "equal to")
TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'


# ---------------------------------------------------------------- side-by-side pictures
def row_lab(items, gap=46, size=26):
    """pictures side by side, each labeled underneath (a name or a letter), bottoms lined up."""
    labs = [label(s, t, size) for s, t in items]
    H = max(_h(x) for x in labs)
    return svg.side_by_side(*[_bottom(x, H) for x in labs], gap=gap)


def bag(tens, ones, loose="circle"):
    """bags (boxes) of 10 with loose ones beside them."""
    return svg.packs(tens, ones, loose=loose)


def paint_line(lo=41, hi=59):
    """a 0 to 100 number line marked in 10s (only 0 and 100 labeled) with a paint splash over lo..hi."""
    s = nl(0, 100, 10, labels="ends", W=700)
    X = lambda v: 34 + v / 100 * 632
    y = 22
    cx, rx = (X(lo) + X(hi)) / 2, (X(hi) - X(lo)) / 2
    blob = (f'<ellipse cx="{cx:.1f}" cy="{y}" rx="{rx:.1f}" ry="21" fill="#7fc8f8" stroke="#2f6fd1" stroke-width="2"/>'
            f'<circle cx="{cx-rx*0.75:.1f}" cy="{y-13}" r="6" fill="#7fc8f8" stroke="#2f6fd1" stroke-width="2"/>'
            f'<circle cx="{cx+rx*0.6:.1f}" cy="{y+18}" r="6" fill="#7fc8f8" stroke="#2f6fd1" stroke-width="2"/>')
    return _w(s.replace('</svg>', blob + '</svg>'))


def to_tab(n, cw=64, h=50):
    """a small Tens | Ones table with the digits of n."""
    t, o = n // 10, n % 10
    body = ""
    for i, (lab, v, col) in enumerate((("Tens", t, "#fdeebd"), ("Ones", o, "#f8cfca"))):
        x = 4 + i * cw
        body += (f'<rect x="{x}" y="4" width="{cw}" height="32" fill="{col}" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+cw/2}" y="27" {_F} font-size="18" font-weight="700" text-anchor="middle">{lab}</text>'
                 f'<rect x="{x}" y="36" width="{cw}" height="{h}" fill="white" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+cw/2}" y="{36+h/2+12}" {_F} font-size="34" text-anchor="middle">{v}</text>')
    return svg._svg(8 + 2 * cw, 40 + h, body)


def cube_towers(step, k, s=18, nums=True, col=BLUE):
    """k towers of cubes: tower i has step*(i+1) cubes. nums=True writes the total under each tower."""
    gap = s + 16
    H = step * k * s
    body = ""
    for i in range(k):
        n = step * (i + 1)
        x = 4 + i * gap
        for j in range(n):
            y = 4 + H - (j + 1) * s
            fill = col if (j // step) % 2 == 0 else "#9ecbe8"
            body += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{fill}" stroke="#222" stroke-width="1.3"/>'
        if nums:
            body += f'<text x="{x+s/2}" y="{4+H+24}" {_F} font-size="20" text-anchor="middle">{n}</text>'
    return svg._svg(8 + k * gap - 16, H + (34 if nums else 8), body)


# ---------------------------------------------------------------- warm-up pictures
def clock(h, m=0, r=54):
    """an analog clock showing h:m (m = 0 or 30)."""
    from clock import clock_svg                           # the one shared clock (Tim, 4 Dec)
    return (clock_svg(h, m, size=max(200, 2 * r + 16)).replace('px" height=', '" height=', 1).replace('px" role=', '" role=', 1))
    c = r + 6
    body = (f'<circle cx="{c}" cy="{c}" r="{r}" fill="white" stroke="#222" stroke-width="3"/>')
    for k in range(1, 13):
        a = math.radians(k * 30)
        body += (f'<text x="{c + (r-13)*math.sin(a):.1f}" y="{c - (r-13)*math.cos(a) + 5:.1f}" {_F} font-size="14" '
                 f'text-anchor="middle">{k}</text>')
    ah = math.radians(((h % 12) + m / 60) * 30)
    am = math.radians(m * 6)
    body += (f'<line x1="{c}" y1="{c}" x2="{c + r*0.48*math.sin(ah):.1f}" y2="{c - r*0.48*math.cos(ah):.1f}" stroke="#222" stroke-width="5" stroke-linecap="round"/>'
             f'<line x1="{c}" y1="{c}" x2="{c + r*0.74*math.sin(am):.1f}" y2="{c - r*0.74*math.cos(am):.1f}" stroke="#1f4e8c" stroke-width="3.4" stroke-linecap="round"/>'
             f'<circle cx="{c}" cy="{c}" r="4" fill="#222"/>')
    return svg._svg(2 * c, 2 * c, svg.lift_numbers(body))


def towers(heights, labels=("A", "B", "C"), unit=12, w=40, gap=34):
    """towers of bricks standing on one ground line, each labeled under it."""
    H = max(heights) * unit
    body = ""
    for i, n in enumerate(heights):
        x = 10 + i * (w + gap)
        for j in range(n):
            y = 4 + H - (j + 1) * unit
            body += f'<rect x="{x}" y="{y}" width="{w}" height="{unit}" fill="{"#e07b54" if j % 2 else "#f0a070"}" stroke="#7a3a1a" stroke-width="1.2"/>'
        body += f'<text x="{x+w/2}" y="{4+H+24}" {_F} font-size="20" font-weight="700" text-anchor="middle">{labels[i]}</text>'
    W = 20 + len(heights) * (w + gap) - gap
    body += f'<line x1="2" y1="{4+H}" x2="{W-2}" y2="{4+H}" stroke="#222" stroke-width="2.5"/>'
    return svg._svg(W, H + 32, body)


def kids(heights, names, gap=30):
    """children of different heights on one ground line, named underneath."""
    H = max(heights)
    cols = [BLUE, GRN, PUR]
    body, x = "", 10
    for i, (h, nm) in enumerate(zip(heights, names)):
        cx = x + 30
        top = 4 + H - h
        hr = h * 0.13
        body += (f'<circle cx="{cx}" cy="{top+hr}" r="{hr}" fill="#f2c9a0" stroke="#222" stroke-width="1.6"/>'
                 f'<rect x="{cx-h*0.12}" y="{top+2*hr}" width="{h*0.24}" height="{h*0.42}" rx="5" fill="{cols[i % 3]}" stroke="#222" stroke-width="1.6"/>'
                 f'<line x1="{cx-h*0.06}" y1="{top+2*hr+h*0.42}" x2="{cx-h*0.07}" y2="{4+H}" stroke="#222" stroke-width="4"/>'
                 f'<line x1="{cx+h*0.06}" y1="{top+2*hr+h*0.42}" x2="{cx+h*0.07}" y2="{4+H}" stroke="#222" stroke-width="4"/>'
                 f'<text x="{cx}" y="{4+H+24}" {_F} font-size="19" font-weight="700" text-anchor="middle">{nm}</text>')
        x += 60 + gap
    W = x - gap + 10
    body += f'<line x1="2" y1="{4+H}" x2="{W-2}" y2="{4+H}" stroke="#222" stroke-width="2.5"/>'
    return svg._svg(W, H + 32, body)


def ruler(cm, length, u=34, col=RED, labels=None):
    """a ribbon of `length` cm lying on a ruler from 0, numbered every 1 cm up to `cm` (or only at `labels`)."""
    W = cm * u + 40
    x0 = 20
    body = f'<rect x="{x0}" y="10" width="{length*u}" height="18" rx="4" fill="{col}" stroke="#222" stroke-width="1.6"/>'
    body += f'<rect x="{x0-12}" y="34" width="{cm*u+24}" height="44" rx="4" fill="#fdf2c4" stroke="#222" stroke-width="2"/>'
    for k in range(cm + 1):
        x = x0 + k * u
        body += f'<line x1="{x}" y1="34" x2="{x}" y2="50" stroke="#222" stroke-width="2"/>'
        if labels is None or k in labels:
            body += f'<text x="{x}" y="70" {_F} font-size="16" text-anchor="middle">{k}</text>'
        if k < cm:
            body += f'<line x1="{x+u/2}" y1="34" x2="{x+u/2}" y2="42" stroke="#222" stroke-width="1.2"/>'
    body += f'<text x="{x0+cm*u-4}" y="48" {_F} font-size="11" text-anchor="end"></text>'
    return svg._svg(W, 84, body)


def balance(left, right, tilt=0, s=34):
    """a balance scale. left / right: a list of picture kinds on each pan ('cube' draws a small cube).
    tilt: +1 = left pan down, -1 = right pan down, 0 = level."""
    W, cx, by = 300, 150, 58
    d = 16 * tilt
    lx, rx = 60, 240
    ly, ry = by + d, by - d
    body = (f'<polygon points="{cx-24},150 {cx+24},150 {cx},{by+6}" fill="#9aa3ad" stroke="#222" stroke-width="2"/>'
            f'<line x1="{lx}" y1="{ly}" x2="{rx}" y2="{ry}" stroke="#222" stroke-width="5" stroke-linecap="round"/>')
    for x, y, items in ((lx, ly, left), (rx, ry, right)):
        body += (f'<line x1="{x}" y1="{y}" x2="{x-34}" y2="{y+40}" stroke="#555" stroke-width="1.6"/>'
                 f'<line x1="{x}" y1="{y}" x2="{x+34}" y2="{y+40}" stroke="#555" stroke-width="1.6"/>'
                 f'<path d="M{x-44},{y+40} Q{x},{y+62} {x+44},{y+40} Z" fill="#cfd6de" stroke="#222" stroke-width="2"/>')
        cubes = [k for k in items if k == "cube"]
        other = [k for k in items if k != "cube"]
        for i, k in enumerate(other):
            body += pic(k, x + (i - (len(other) - 1) / 2) * s, y + 40 - s * 0.5, s)
        for i in range(len(cubes)):
            c, r_ = i % 3, i // 3
            body += f'<rect x="{x-27+c*18}" y="{y+22-r_*18}" width="16" height="16" fill="{BLUE}" stroke="#222" stroke-width="1.2"/>'
    return svg._svg(W, 154, body)


def _shape(kind, cx, cy, s, col="none"):
    h = s / 2
    st = 'stroke="#222" stroke-width="3.5"'
    if kind == "circle":
        return f'<circle cx="{cx}" cy="{cy}" r="{h}" fill="{col}" {st}/>'
    if kind == "square":
        return f'<rect x="{cx-h*0.9}" y="{cy-h*0.9}" width="{1.8*h}" height="{1.8*h}" fill="{col}" {st}/>'
    if kind == "triangle":
        return f'<polygon points="{cx},{cy-h} {cx+h*1.05},{cy+h*0.85} {cx-h*1.05},{cy+h*0.85}" fill="{col}" {st}/>'
    if kind == "rectangle":
        return f'<rect x="{cx-h*1.2}" y="{cy-h*0.6}" width="{2.4*h}" height="{1.2*h}" fill="{col}" {st}/>'
    if kind == "hexagon":
        pts = " ".join(f'{cx + h*math.cos(math.radians(60*i)):.1f},{cy + h*math.sin(math.radians(60*i)):.1f}' for i in range(6))
        return f'<polygon points="{pts}" fill="{col}" {st}/>'
    raise ValueError(kind)


def shape_row(kinds, s=58, gap=30):
    """2D shapes in a row, left to right."""
    body = "".join(_shape(k, 8 + s / 2 + i * (s + gap) + (8 if k == "rectangle" else 0), 6 + s / 2, s) for i, k in enumerate(kinds))
    return svg._svg(16 + len(kinds) * (s + gap) - gap + 16, s + 14, body)


def shape_mix(kinds, s=40, gap=14, per=5):
    """a jumble of small colored shapes to sort and count (kinds in the given order, wrapped)."""
    cols = {"circle": "#9ecbe8", "triangle": "#f7c873", "square": "#b5e0a8"}
    body = ""
    for i, k in enumerate(kinds):
        cx = 6 + s / 2 + (i % per) * (s + gap)
        cy = 6 + s / 2 + (i // per) * (s + gap)
        body += _shape(k, cx, cy, s, cols.get(k, "none")).replace('stroke-width="3.5"', 'stroke-width="2.2"')
    rows = (len(kinds) + per - 1) // per
    return svg._svg(12 + min(per, len(kinds)) * (s + gap) - gap, 12 + rows * (s + gap) - gap, body)


def dot_mix(colours, r=17, gap=12, per=5):
    """a jumble of counters (a list of colors) to sort and count."""
    body = ""
    for i, c in enumerate(colours):
        cx = 6 + r + (i % per) * (2 * r + gap)
        cy = 6 + r + (i // per) * (2 * r + gap)
        body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" stroke="#222" stroke-width="1.6"/>'
    rows = (len(colours) + per - 1) // per
    return svg._svg(12 + min(per, len(colours)) * (2 * r + gap) - gap, 12 + rows * (2 * r + gap) - gap, body)


def pic_mix(kinds, s=40, gap=10, per=5):
    """a jumble of pictures (apple, banana, ...) to sort and count."""
    body = ""
    for i, k in enumerate(kinds):
        cx = 6 + s / 2 + (i % per) * (s + gap)
        cy = 6 + s / 2 + (i // per) * (s + gap)
        body += pic(k, cx, cy, s)
    rows = (len(kinds) + per - 1) // per
    return svg._svg(12 + min(per, len(kinds)) * (s + gap) - gap, 12 + rows * (s + gap) - gap, body)
