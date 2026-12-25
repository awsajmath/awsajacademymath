"""Shared helpers for year batch yb38 (K W18: understand 10, 11 to 13, 14 to 16, heavier and lighter, a quarter of a
quantity; G1 W18: language of position, three quarters, volume and capacity; G2 W18: capacity and volume, mass).
Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb18 / yb23 note and sheet helpers and adds big, plain pictures: teen ten frames, ten rods and cubes,
bead strings, balance scales with everyday objects, glasses and containers with water, position rows, shelves, grids
and cube towers, weights in g and kg, digital scales. Every picture uses svg._svg."""
import math
import random
import re
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb23 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, pick, choices, TF, wq, Wm, nc, W,  # noqa: F401
                        labeled, towers, cbar, plates, rect_parts, circle_parts, square_grid, tri4, frac_cards, cards,
                        F, INK, RED, YEL, GRN, BLU, SHADE, FBOX, frf, tf2, tf_row, group, domino, hands, two_rows)
from defs._yb18 import dice, slots, calc  # noqa: F401
from defs._cc_b3 import icon as _icon, jug as _jug
from defs._cc_b1 import obj

WATER = "#8cc8f0"


def jug(*a, **k):
    """a measuring pitcher (defs._cc_b3.jug) marked as a plain picture (no write-in cells)."""
    return nc(_jug(*a, **k))
ICONS = set("apple clip melon book rice cup bucket bottle spoon pencil bag eraser tank dropper car chair pool can".split())


def mc(opts):
    """3 or 4 lettered options to circle (test format: a) b) c) d))."""
    return '<p class="choices">' + ''.join(f'<span class="ch">{"abcd"[i]}) {o}</span>' for i, o in enumerate(opts)) + '</p>'


def tf_rows(*eqs):
    """true / false statements (test format): one row each, True and False to circle."""
    return ''.join(f'<p class="frame">{e}&nbsp;&nbsp; <span style="white-space:nowrap"><span class="pick">True</span> <span class="pick">False</span></span></p>' for e in eqs)   # picture fixes G3: True and False never split


def T(x, y, t, fs=26, w="700", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def _size(s):
    m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', s)
    return float(m.group(1)), float(m.group(2))


def place(s, x, y, w=None):
    """put a whole svg string at (x, y), scaled to width w (keeps its aspect)."""
    vw, vh = _size(s)
    w = w or vw
    h = w * vh / vw
    inner = s[s.index('>') + 1:s.rindex('</svg>')]
    return f'<svg x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="0 0 {vw} {vh}">{inner}</svg>', h


def thing(kind, cx, by, s):
    """an everyday object about s wide standing on the line y = by, centered on cx."""
    if kind == "parcel":                         # Fluent Emoji package (G2 picture fixes: "the box" was drawn as a book)
        import pictures as _pics
        return _pics.draw("parcel", cx, by - s * 0.45, s * 0.9)
    if kind == "cube":
        c = s * 0.6
        return f'<rect x="{cx-c/2:.1f}" y="{by-c:.1f}" width="{c:.1f}" height="{c:.1f}" fill="{RED}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    if kind in ICONS:
        body, h = place(_icon(kind, s=100), cx - s / 2, 0, s)
        # icon pictures fill about the lower 85 % of their square
        return body.replace(f'y="0.0"', f'y="{by - h * 0.92:.1f}"', 1)
    return obj(kind, cx, by - s * 0.45, s * 0.9)


def balance(left, right, tip="left", s=92, W=360):
    """a balance scale. left / right: an object kind or a list of kinds ('cube' stacks); tip 'left' / 'right' (that side
    is down: heavier) or 'level'. Big items so it reads on a sheet."""
    left = [left] if isinstance(left, str) else list(left)
    right = [right] if isinstance(right, str) else list(right)
    d = {"left": 22, "right": -22, "level": 0}[tip]
    top = s * 1.05 + 26
    cx, cy = W / 2, top + 30
    off = W / 2 - s * 0.82
    lx, ly, rx, ry = cx - off, cy + d, cx + off, cy - d
    b = (f'<polygon points="{cx-34},{cy+92} {cx+34},{cy+92} {cx+9},{cy} {cx-9},{cy}" fill="#9aa3ad" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         f'<line x1="{lx}" y1="{ly}" x2="{rx}" y2="{ry}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="{cx}" cy="{cy}" r="9" fill="{INK}" data-cell="0"/>')
    for x, y, kk in ((lx, ly, left), (rx, ry, right)):
        pw = s * 0.8
        b += (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+12}" stroke="{INK}" stroke-width="3"/>'
              f'<path d="M{x-pw},{y+12} L{x+pw},{y+12} Q{x},{y+36} {x-pw},{y+12} Z" fill="#c9ccd1" stroke="{INK}" stroke-width="2"/>')
        cubes = [k for k in kk if k == "cube"]
        other = [k for k in kk if k != "cube"]
        if other:
            n = len(other)
            ss = s if n == 1 else s * 0.62
            for i, k in enumerate(other):
                b += thing(k, x + (i - (n - 1) / 2) * ss * 0.95, y + 12, ss)
        if cubes:
            c = s * 0.34
            per = 3
            for j in range(len(cubes)):
                col, row = j % per, j // per
                nn = min(len(cubes), per)
                bx = x - nn * c / 2 + col * c
                b += f'<rect x="{bx:.1f}" y="{y+12-(row+1)*c:.1f}" width="{c:.1f}" height="{c:.1f}" fill="{RED}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    return nc(svg._svg(W, cy + 98, b))


def scale_pair(a, b, lab=("A", "B")):
    return labeled([a, b], gap=40)


def pics(kinds, s=110, gap=40, letters=True, fs=28):
    """objects side by side in rounded boxes (to circle one), a letter under each."""
    b, x = "", 4
    for i, k in enumerate(kinds):
        b += f'<rect x="{x}" y="4" width="{s+20}" height="{s+20}" rx="16" fill="white" stroke="#888" stroke-width="2" data-cell="0"/>'
        b += thing(k, x + (s + 20) / 2, s + 14, s)
        if letters:
            b += T(x + (s + 20) / 2, s + 24 + fs + 6, "ABCD"[i], fs)
        x += s + 20 + gap
    return nc(svg._svg(x - gap + 4, s + 30 + (fs + 12 if letters else 0), b))


# ---------------------------------------------------------------- teen numbers (K)
def tf1(n, cell=54, col=RED, col2=None, n2=0, empty_write=False):
    """one ten frame: n counters (col), then n2 counters (col2)."""
    b = ""
    for i in range(10):
        x, y = 4 + (i % 5) * cell, 4 + (i // 5) * cell
        b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        c = col if i < n else (col2 if i < n + n2 else None)
        if c:
            b += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*0.37}" fill="{c}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    out = svg._svg(8 + 5 * cell, 8 + 2 * cell, b)
    return W(out) if empty_write else out


def teen(n, cell=50, gap=34, write=False):
    """a teen number on two ten frames: a full red frame (1 ten) and n - 10 yellow ones in the second frame.
    write=True: the second frame is empty (draw the ones)."""
    a = tf1(10, cell)
    b_ = tf1(0 if write else n - 10, cell, col=YEL)
    out = svg.side_by_side(a, b_, gap=gap)
    return W(out) if write else nc(out)


def scatter(n, r=24, w=330, h=200, seed=4, col=BLU):
    """n counters scattered (no pattern), not touching."""
    rnd = random.Random(seed * 100 + n)
    pts = []
    tries = 0
    while len(pts) < n and tries < 5000:
        tries += 1
        x, y = rnd.uniform(r + 6, w - r - 6), rnd.uniform(r + 6, h - r - 6)
        if all((x - p) ** 2 + (y - q) ** 2 > (2.5 * r) ** 2 for p, q in pts):
            pts.append((x, y))
    b = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="2" data-cell="0"/>' for x, y in pts)
    return nc(svg._svg(w, h, b))


def rod_cubes(n, s=34, gap=40):
    """1 ten rod (10 cubes joined, standing up) and n - 10 single cubes (base ten)."""
    b = ""
    for j in range(10):
        b += f'<rect x="6" y="{6+j*s}" width="{s}" height="{s}" fill="#f2c300" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    ones = n - 10
    for j in range(ones):
        x = 6 + s + gap + (j % 2) * (s + 10)
        y = 6 + 10 * s - (j // 2 + 1) * (s + 10) + 10
        b += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#d62828" stroke="{INK}" stroke-width="2" data-cell="0"/>'   # a one: red, as the player's cubes
    wide = 12 + s + (gap + 2 * s + 10 if ones > 1 else gap + s if ones else 0)
    return nc(svg._svg(wide, 12 + 10 * s, b))


def beadstring(n, r=17, gap=4):
    """a bead string: the first 10 beads red, the rest white, a small gap after the 10th."""
    d = 2 * r + gap
    W_ = 16 + n * d + (14 if n > 10 else 0)
    y = r + 8
    b = f'<line x1="2" y1="{y}" x2="{W_-2}" y2="{y}" stroke="#555" stroke-width="3"/>'
    for i in range(n):
        x = 8 + r + i * d + (14 if i >= 10 else 0)
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RED if i < 10 else "white"}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    return nc(svg._svg(W_, 2 * r + 16, b))


def pw(whole, parts, r=46):
    """a big part-whole model (None = an empty circle to write in)."""
    s = svg.part_whole(whole, parts, r=r, gap=40)
    return W(s) if None in [whole, *parts] else nc(s)


def numword(t, w=210, h=76, fs=40):
    return nc(cards([t], w=w, h=h, fs=fs))


# ---------------------------------------------------------------- sharing (K quarter)
def groups4(counts, kind="counter", s=40, per=2, empty=False):
    """4 plates in a row, each with counts[i] pictures (empty=True: 4 empty plates to draw on)."""
    if empty:
        out = plates([0, 0, 0, 0], kind=kind, s=s, per=per)
        return W(out)
    return nc(plates(counts, kind=kind, s=s, per=per))


# ---------------------------------------------------------------- containers (G1, G2)
def glass(level, kind="glass", s=1.0, label=None, fs=30, liquid=WATER):
    """a container with water. level 0 (empty) to 1 (full). kind: glass, tall, wide, tank, bottle, pitcher, cup, bucket,
    bath, spoon, kettle, mug. Returns an svg."""
    dims = {"glass": (90, 140), "tall": (60, 190), "wide": (150, 100), "tank": (200, 130), "bottle": (80, 180),
            "jug": (110, 150), "cup": (80, 80), "bucket": (130, 130), "bath": (260, 110), "spoon": (120, 40),
            "mug": (80, 90), "pot": (150, 110)}
    w, h = (v * s for v in dims[kind])
    x0, y0 = 10, 10
    b = ""
    bot = y0 + h
    if kind in ("glass", "tall", "wide", "tank", "mug", "pot", "cup"):
        top = y0
        if level > 0:
            wy = bot - (bot - top - 6) * level
            b += f'<rect x="{x0+2}" y="{wy:.1f}" width="{w-4:.1f}" height="{bot-wy-2:.1f}" fill="{liquid}" data-cell="0"/>'
        b += f'<path d="M{x0},{top} L{x0},{bot} L{x0+w:.1f},{bot} L{x0+w:.1f},{top}" fill="none" stroke="{INK}" stroke-width="3.4"/>'
        if kind == "mug" or kind == "cup":
            b += f'<path d="M{x0+w:.1f},{top+h*0.25:.1f} Q{x0+w+h*0.4:.1f},{top+h*0.25:.1f} {x0+w+h*0.35:.1f},{top+h*0.5:.1f} Q{x0+w+h*0.3:.1f},{top+h*0.72:.1f} {x0+w:.1f},{top+h*0.7:.1f}" fill="none" stroke="{INK}" stroke-width="3.4"/>'
        if kind == "pot":
            b += (f'<line x1="{x0-16}" y1="{top+12}" x2="{x0}" y2="{top+12}" stroke="{INK}" stroke-width="6"/>'
                  f'<line x1="{x0+w:.1f}" y1="{top+12}" x2="{x0+w+16:.1f}" y2="{top+12}" stroke="{INK}" stroke-width="6"/>')
    elif kind == "bucket":
        tl, tr, bl, br_ = x0, x0 + w, x0 + w * 0.15, x0 + w * 0.85
        top = y0 + h * 0.12
        if level > 0:
            wy = bot - (bot - top) * level
            f = lambda yy: (tl + (bl - tl) * (yy - top) / (bot - top), tr + (br_ - tr) * (yy - top) / (bot - top))
            a, c = f(wy)
            b += f'<polygon points="{a:.1f},{wy:.1f} {c:.1f},{wy:.1f} {br_:.1f},{bot} {bl:.1f},{bot}" fill="{liquid}" data-cell="0"/>'
        b += f'<polygon points="{tl},{top:.1f} {tr:.1f},{top:.1f} {br_:.1f},{bot} {bl:.1f},{bot}" fill="none" stroke="{INK}" stroke-width="3.4" data-cell="0"/>'
        b += f'<path d="M{tl+6},{top:.1f} Q{x0+w/2:.1f},{y0-h*0.25:.1f} {tr-6:.1f},{top:.1f}" fill="none" stroke="{INK}" stroke-width="3"/>'
    elif kind == "bath":
        top = y0 + h * 0.15
        if level > 0:
            wy = bot - (bot - top) * level
            b += f'<rect x="{x0+3}" y="{wy:.1f}" width="{w-6:.1f}" height="{bot-wy-3:.1f}" rx="10" fill="{liquid}" data-cell="0"/>'
        b += (f'<path d="M{x0},{top:.1f} L{x0},{bot-20:.1f} Q{x0},{bot} {x0+20},{bot} L{x0+w-20:.1f},{bot} Q{x0+w:.1f},{bot} {x0+w:.1f},{bot-20:.1f} L{x0+w:.1f},{top:.1f}" fill="none" stroke="{INK}" stroke-width="3.4"/>'
              f'<line x1="{x0+20}" y1="{bot}" x2="{x0+14}" y2="{bot+12}" stroke="{INK}" stroke-width="4"/>'
              f'<line x1="{x0+w-20:.1f}" y1="{bot}" x2="{x0+w-14:.1f}" y2="{bot+12}" stroke="{INK}" stroke-width="4"/>')
        bot += 12
    elif kind == "spoon":
        b += (f'<ellipse cx="{x0+w*0.2:.1f}" cy="{y0+h/2:.1f}" rx="{w*0.2:.1f}" ry="{h*0.45:.1f}" fill="{liquid if level else "white"}" stroke="{INK}" stroke-width="3"/>'
              f'<rect x="{x0+w*0.4:.1f}" y="{y0+h*0.4:.1f}" width="{w*0.6:.1f}" height="{h*0.2:.1f}" rx="4" fill="#ccc" stroke="{INK}" stroke-width="2"/>')
    elif kind in ("bottle", "jug"):
        sh = y0 + h * (0.3 if kind == "bottle" else 0.1)
        if level > 0:
            wy = bot - (bot - sh) * level
            b += f'<rect x="{x0+2}" y="{wy:.1f}" width="{w-4:.1f}" height="{bot-wy-2:.1f}" fill="{liquid}" data-cell="0"/>'
        if kind == "bottle":
            nx1, nx2 = x0 + w * 0.35, x0 + w * 0.65
            b += (f'<path d="M{nx1:.1f},{y0} L{nx1:.1f},{y0+h*0.15:.1f} Q{x0},{y0+h*0.2:.1f} {x0},{sh:.1f} L{x0},{bot} L{x0+w:.1f},{bot} '
                  f'L{x0+w:.1f},{sh:.1f} Q{x0+w:.1f},{y0+h*0.2:.1f} {nx2:.1f},{y0+h*0.15:.1f} L{nx2:.1f},{y0}" fill="none" stroke="{INK}" stroke-width="3.4"/>')
        else:
            b += (f'<path d="M{x0-10},{y0} L{x0},{sh:.1f} L{x0},{bot} L{x0+w:.1f},{bot} L{x0+w:.1f},{y0}" fill="none" stroke="{INK}" stroke-width="3.4"/>'
                  f'<path d="M{x0+w:.1f},{y0+h*0.2:.1f} Q{x0+w+h*0.35:.1f},{y0+h*0.2:.1f} {x0+w+h*0.3:.1f},{y0+h*0.5:.1f} Q{x0+w+h*0.25:.1f},{y0+h*0.7:.1f} {x0+w:.1f},{y0+h*0.68:.1f}" fill="none" stroke="{INK}" stroke-width="3.4"/>')
    extra = 0
    if label:
        b += T(x0 + w / 2, bot + fs + 8, label, fs)
        extra = fs + 12
    ww = w + 20 + (h * 0.4 if kind in ("mug", "cup", "jug") else 0) + (16 if kind == "pot" else 0)
    if kind == "pot":
        b = b.replace(f'x1="{x0-16}"', f'x1="{x0-6}"')
    return nc(svg._svg(round(ww + 4), round(bot + 8 + extra), b))


def glasses(levels, kinds=None, labels="ABCD", s=1.0, gap=36):
    """containers side by side on one base line, a letter under each."""
    kinds = kinds or ["glass"] * len(levels)
    items = [glass(l, k, s) for l, k in zip(levels, kinds)]
    if labels:
        return labeled(items, gap=gap)
    return nc(svg.side_by_side(*items, gap=gap))


# ---------------------------------------------------------------- position (G1)
SHAPE_COL = {"circle": "#f2c300", "triangle": GRN, "square": BLU, "rectangle": "#c8a2d6", "star": "#f28c28",
             "heart": RED}


def shape(kind, cx, cy, s, col=None, fill=True):
    h = s / 2
    c = col or SHAPE_COL.get(kind, "#ddd")
    f = c if fill else "white"
    st = f'stroke="{INK}" stroke-width="2.6" data-cell="0"'
    if kind == "circle":
        return f'<circle cx="{cx}" cy="{cy}" r="{h*0.9}" fill="{f}" {st}/>'
    if kind == "square":
        return f'<rect x="{cx-h*0.85}" y="{cy-h*0.85}" width="{s*0.85}" height="{s*0.85}" fill="{f}" {st}/>'
    if kind == "rectangle":
        return f'<rect x="{cx-h*1.3}" y="{cy-h*0.6}" width="{s*1.3}" height="{s*0.6}" fill="{f}" {st}/>'
    if kind == "triangle":
        return f'<polygon points="{cx},{cy-h*0.9} {cx+h},{cy+h*0.8} {cx-h},{cy+h*0.8}" fill="{f}" {st}/>'
    if kind == "star":
        pts = []
        for i in range(10):
            a = math.radians(-90 + i * 36)
            r = h if i % 2 == 0 else h * 0.45
            pts.append(f"{cx + r*math.cos(a):.1f},{cy + r*math.sin(a):.1f}")
        return f'<polygon points="{" ".join(pts)}" fill="{f}" {st}/>'
    if kind == "heart":
        return (f'<path d="M{cx},{cy+h*0.85} C{cx-h*1.4},{cy-h*0.1} {cx-h*0.7},{cy-h*1.1} {cx},{cy-h*0.45} '
                f'C{cx+h*0.7},{cy-h*1.1} {cx+h*1.4},{cy-h*0.1} {cx},{cy+h*0.85} Z" fill="{f}" {st}/>')
    raise ValueError(kind)


def draw(kind, cx, cy, s):
    """a shape or an object, centered at (cx, cy)."""
    if kind in SHAPE_COL:
        return shape(kind, cx, cy, s)
    return thing(kind, cx, cy + s * 0.48, s)


def row(kinds, s=90, gap=30, labels=None, fs=26, ground=False):
    """things in a row, left to right (labels: a word under each)."""
    b = ""
    cw = s * (1.35 if "rectangle" in kinds else 1.0)
    for i, k in enumerate(kinds):
        cx = 6 + cw / 2 + i * (cw + gap)
        b += draw(k, cx, 6 + s / 2, s)
        if labels:
            b += T(cx, s + 12 + fs, labels[i], fs, w="400")
    if ground:
        b += f'<line x1="2" y1="{s+10}" x2="{12+len(kinds)*(cw+gap)-gap}" y2="{s+10}" stroke="#9aa3ad" stroke-width="3"/>'
    return nc(svg._svg(round(12 + len(kinds) * (cw + gap) - gap), round(s + 14 + (fs + 10 if labels else 0)), b))


def shelf(top, bottom, s=86, w=320):
    """a bookcase with 2 shelves: `top` things on the upper shelf, `bottom` on the lower shelf."""
    top = [top] if isinstance(top, str) else top
    bottom = [bottom] if isinstance(bottom, str) else bottom
    H = 2 * (s + 30) + 20
    b = f'<rect x="4" y="4" width="{w}" height="{H}" fill="#f6e7cf" stroke="#8a5a2b" stroke-width="5" data-cell="0"/>'
    for j, items in enumerate((top, bottom)):
        by = 4 + (j + 1) * (s + 30) + (10 if j else 0)
        b += f'<line x1="4" y1="{by}" x2="{4+w}" y2="{by}" stroke="#8a5a2b" stroke-width="7"/>'
        n = len(items)
        for i, k in enumerate(items):
            cx = 4 + w * (i + 1) / (n + 1)
            b += draw(k, cx, by - s / 2 - 4, s) if k in SHAPE_COL else thing(k, cx, by - 3, s)
    return nc(svg._svg(w + 8, H + 8, b))


def stack_v(kinds, s=90, gap=14):
    """things in a column, top to bottom (above / below)."""
    b = ""
    for i, k in enumerate(kinds):
        b += draw(k, 6 + s * 0.7, 6 + s / 2 + i * (s + gap), s)
    return nc(svg._svg(round(12 + s * 1.4), round(12 + len(kinds) * (s + gap) - gap), b))


def grid3(cells, cell=110, write=True, n=3):
    """a 3 by 3 grid; cells = {(row, col): kind}; empty cells are write-in spaces."""
    b = ""
    for r in range(n):
        for c in range(n):
            x, y = 4 + c * cell, 4 + r * cell
            b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
            k = cells.get((r, c))
            if k:
                b += draw(k, x + cell / 2, y + cell / 2, cell * 0.66)
    out = svg._svg(8 + n * cell, 8 + n * cell, b)
    return W(out) if write else nc(out)


def tower(cols, s=64, write=False):
    """a cube tower, top to bottom; cols = list of colors or None (an empty cube to color)."""
    b = ""
    for i, c in enumerate(cols):
        y = 4 + i * s
        b += f'<rect x="30" y="{y}" width="{s}" height="{s}" fill="{c or "white"}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
    out = svg._svg(60 + s, 8 + len(cols) * s, b)
    return W(out) if write else nc(out)


def table_scene(item, where="under", s=80, W_=320, H=210):
    """an object on, under or next to a table."""
    gy = H - 6
    tw, th = W_ * 0.6, H * 0.5
    tx, ty = (W_ - tw) / 2, gy - th
    b = (f'<line x1="2" y1="{gy}" x2="{W_-2}" y2="{gy}" stroke="#9aa3ad" stroke-width="3"/>'
         f'<rect x="{tx}" y="{ty}" width="{tw}" height="16" fill="#b07a3a" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         f'<rect x="{tx+10}" y="{ty+16}" width="14" height="{th-16}" fill="#b07a3a" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         f'<rect x="{tx+tw-24}" y="{ty+16}" width="14" height="{th-16}" fill="#b07a3a" stroke="{INK}" stroke-width="2" data-cell="0"/>')
    if where == "under":
        b += thing(item, W_ / 2, gy - 2, s)
    elif where == "on":
        b += thing(item, W_ / 2, ty, s)
    else:
        b += thing(item, W_ - s / 2 - 4, gy - 2, s)
    return nc(svg._svg(W_, H, b))


# ---------------------------------------------------------------- fractions (G1)
def bar4(shaded=(), widths=(1, 1, 1, 1), w=300, h=90, write=False):
    return rect_parts(list(widths), shaded=shaded, w=w, h=h, write=write)


def cubes_row(cols, s=64, gap=0):
    b = "".join(f'<rect x="{4+i*(s+gap)}" y="4" width="{s}" height="{s}" fill="{c}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>' for i, c in enumerate(cols))
    return nc(svg._svg(8 + len(cols) * (s + gap) - gap, s + 8, b))


def dots_row(n, r=24, gap=14, col=RED):
    d = 2 * r + gap
    b = "".join(f'<circle cx="{6+r+i*d}" cy="{6+r}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="2" data-cell="0"/>' for i in range(n))
    return W(svg._svg(12 + n * d - gap, 12 + 2 * r, b))


# ---------------------------------------------------------------- mass (G2)
def weight(txt, s=1.0, fill="#4a4f57"):
    """a plain weight (trapezoid with a handle) labeled with its mass."""
    w, h = 120 * s, 100 * s
    b = (f'<path d="M{10+w*0.35:.1f},{30} Q{10+w/2:.1f},{4} {10+w*0.65:.1f},{30}" fill="none" stroke="{INK}" stroke-width="6"/>'
         f'<polygon points="{10+w*0.2:.1f},30 {10+w*0.8:.1f},30 {10+w:.1f},{30+h:.1f} 10,{30+h:.1f}" fill="{fill}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
         + T(10 + w / 2, 30 + h * 0.66, txt, 30 * s, fill="white"))
    return nc(svg._svg(round(w + 20), round(h + 36), b))


def weights(txts, gap=40):
    return nc(svg.side_by_side(*[weight(t) for t in txts], gap=gap))


def digital(txt, w=250, h=110, fs=36):
    """a kitchen scale with a digital display."""
    b = (f'<rect x="4" y="{h*0.25}" width="{w}" height="{h*0.75}" rx="12" fill="#d7dde3" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
         f'<rect x="{w*0.1}" y="4" width="{w*0.85}" height="{h*0.2}" rx="6" fill="#aeb6bf" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         f'<rect x="{w*0.12}" y="{h*0.42}" width="{w*0.8}" height="{h*0.45}" rx="6" fill="#1f2d3a" data-cell="0"/>'
         + T(4 + w / 2, h * 0.42 + h * 0.45 / 2 + fs * 0.36, txt, fs, fill="#9ef0a0"))
    return nc(svg._svg(w + 8, h + 6, b))


def boxes_on_balance(tip="left"):
    return balance(["book"], ["can"], tip)


def dial2(value, maxv=1000, major=100, minor=50, unit="g", r=120, label_every=None, fs=22, item=None):
    """a kitchen scale with a round dial: 0 at the top, clockwise; a red pointer at value; numbers inside the marks.
    item: a picture kind (defs/_pk_a.pkpic, e.g. "apple") drawn on the pan, so the scale shows what it weighs."""
    if item:
        from defs._pk_a import pkpic
        top = r * 0.9
        inner = dial2(value, maxv, major, minor, unit, r, label_every, fs)
        w = float(re.search(r'width="([0-9.]+)"', inner).group(1)); h = float(re.search(r'height="([0-9.]+)"', inner).group(1))
        body = inner[inner.index('>') + 1:inner.rindex('</svg>')]
        pic = pkpic(item, w / 2, top / 2 + 4, top * 0.95)
        return nc(svg._svg(w, h + top, f'{pic}<g transform="translate(0,{top:.1f})">{body}</g>'))
    cx, cy = r + 24, r + 44
    b = (f'<rect x="{cx-r*.8:.1f}" y="4" width="{r*1.6:.1f}" height="16" rx="8" fill="#c9d3de" stroke="{INK}" stroke-width="2.5" data-cell="0"/>'
         f'<rect x="{cx-12}" y="20" width="24" height="{cy-r-30}" fill="#c9d3de" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         f'<circle cx="{cx}" cy="{cy}" r="{r+16}" fill="#dfe6ee" stroke="{INK}" stroke-width="3" data-cell="0"/>'
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="{INK}" stroke-width="2" data-cell="0"/>')
    le = label_every or major
    n = int(round(maxv / minor))
    nums = ""                    # the numbers go over the pointer with a white edge, so the pointer never hides one
    for i in range(n):
        v = i * minor
        a = math.radians(360 * v / maxv - 90)
        bigm = abs(v / major - round(v / major)) < 1e-9
        r1 = r - (18 if bigm else 10)
        b += (f'<line x1="{cx+r*math.cos(a):.1f}" y1="{cy+r*math.sin(a):.1f}" x2="{cx+r1*math.cos(a):.1f}" '
              f'y2="{cy+r1*math.sin(a):.1f}" stroke="{INK}" stroke-width="{3 if bigm else 1.6}"/>')
        if abs(v / le - round(v / le)) < 1e-9:
            nums += T(cx + (r - 38) * math.cos(a), cy + (r - 38) * math.sin(a) + fs * 0.36, f"{v:,g}".replace(",", ","), fs)
    b += T(cx, cy + r * 0.45, unit, 26, fill="#555")
    if value is not None:
        a = math.radians(360 * value / maxv - 90)
        b += (f'<line x1="{cx}" y1="{cy}" x2="{cx+(r-14)*math.cos(a):.1f}" y2="{cy+(r-14)*math.sin(a):.1f}" '
              f'stroke="{RED}" stroke-width="5" stroke-linecap="round"/>')
    b += f'<circle cx="{cx}" cy="{cy}" r="8" fill="{INK}" data-cell="0"/>'
    b += nums.replace('<text ', f'<text stroke="white" stroke-width="{fs * .22:.1f}" stroke-linejoin="round" paint-order="stroke" ')
    return nc(svg._svg(2 * cx, cy + r + 22, b))


def plates4(counts, kind="counter", r=62, s=34, gap=18, empty=False, ghost=None):
    """4 big round plates in a row, counts[i] pictures on each. empty=True: plates to draw on.
    ghost = index of a plate drawn dashed with '?' (the rest of the whole, not shown)."""
    b = ""
    for i in range(4):
        cx, cy = 6 + r + i * (2 * r + gap), 6 + r
        dash = ' stroke-dasharray="8 6"' if ghost is not None and i != ghost else ""
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="#888" stroke-width="3"{dash} data-cell="0"/>'
        if empty:
            continue
        if ghost is not None and i != ghost:
            b += T(cx, cy + 14, "?", 40, fill="#888")
            continue
        n = counts[i]
        per = 2 if n <= 4 else 3
        rows = (n + per - 1) // per
        for j in range(n):
            rr, cc = j // per, j % per
            inrow = min(per, n - rr * per)
            x = cx + (cc - (inrow - 1) / 2) * (s + 4)
            y = cy + (rr - (rows - 1) / 2) * (s + 4)
            b += draw(kind, x, y, s) if kind in SHAPE_COL else (
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s*0.45:.1f}" fill="{RED}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
                if kind == "counter" else thing(kind, x, y + s * 0.48, s))
    out = svg._svg(12 + 4 * 2 * r + 3 * gap, 12 + 2 * r, b)
    return W(out) if empty else nc(out)


def loose(n, kind="counter", s=40, per=6, gap=10):
    """n pictures in rows (the whole, before sharing)."""
    b = ""
    for j in range(n):
        x, y = 6 + s / 2 + (j % per) * (s + gap), 6 + s / 2 + (j // per) * (s + gap)
        b += (f'<circle cx="{x}" cy="{y}" r="{s*0.45}" fill="{RED}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              if kind == "counter" else thing(kind, x, y + s * 0.48, s))
    rows = (n + per - 1) // per
    return nc(svg._svg(12 + min(n, per) * (s + gap) - gap, 12 + rows * (s + gap) - gap, b))


def lettered_v(items, fs=40, gap=22, lw=60):
    """pictures one under another, a big letter (A, B, C) to the left of each (to circle)."""
    sizes = [_size(p) for p in items]
    Wd = max(w for w, _ in sizes)
    b, y = "", 4
    for i, (p, (w, h)) in enumerate(zip(items, sizes)):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p.strip())
        b += f'<g transform="translate({lw:.1f},{y:.1f})">{inner}</g>'
        b += T(lw / 2 - 4, y + h / 2 + fs * 0.36, chr(65 + i), fs)
        y += h + gap
    return nc(svg._svg(lw + Wd + 6, y - gap + 4, b))


def teen_v(n, cell=34, gap=14):
    """a teen number on two ten frames, one under the other (full frame on top)."""
    return nc(svg.stack(tf1(10, cell), tf1(n - 10, cell, col=YEL), gap=gap))


def bignum(t, fs=72):
    return nc(svg._svg(round(fs * 0.62 * len(str(t)) + 20), round(fs * 1.1), T(round(fs * 0.62 * len(str(t)) + 20) / 2, fs * 0.9, t, fs)))
