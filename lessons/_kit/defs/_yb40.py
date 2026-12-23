"""Shared helpers for year batch yb40 (K W19: count by making groups of tens, understand 17 18 19, understand 20,
describe position forwards and backwards / left and right / above and below, describe turns, ordinal numbers,
add equal groups; G1 W19: describe movement). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb38 / yb23 / yb18 note and sheet helpers and adds big, plain pictures: circled groups of ten, full ten
frames in a row, turn arrows with the turn drawn as an arc, tracks with shapes, cars and buses that face a way,
lines of things with a "front" flag (ordinal numbers), and grids with a counter (movement). Every picture uses svg._svg."""
import math
import random  # noqa: F401
import re
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb23 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, pick, choices, TF, wq, Wm, nc, W,  # noqa: F401
                        labeled, towers, plates, cards, F, INK, RED, YEL, GRN, BLU, SHADE, group, hands, calc, rect_parts)
from defs._yb18 import dice  # noqa: F401
from defs._yb01 import tens_ones, pencil_packs  # noqa: F401
from defs._cc_b3 import icon as _icon
from defs._cc_b1 import obj  # noqa: F401

# ---- copied from defs/_yb38.py (24 Nov) so this batch does not depend on a file another builder is editing
WATER = "#8cc8f0"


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


def cubes_row(cols, s=64, gap=0):
    b = "".join(f'<rect x="{4+i*(s+gap)}" y="4" width="{s}" height="{s}" fill="{c}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>' for i, c in enumerate(cols))
    return nc(svg._svg(8 + len(cols) * (s + gap) - gap, s + 8, b))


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


GREY = "#9aa3ad"


def svgw(w, h, b):
    return svg._svg(round(w), round(h), b)


# ---------------------------------------------------------------- groups of ten
def loops(kind, tens, ones, s=34, gap=6, col=None, circled=True, per=5, sizes=None, gpr=None):
    """`tens` groups of 10 pictures (2 rows of 5), each with a loop around it when circled=True, then `ones` loose ones.
    sizes = [10, 9]: the groups hold these many (a group of 9 shows a counting mistake). gpr = groups per row
    (default all in one row); the loose ones follow in the next free place."""
    d = s + gap
    gw, gh = per * d - gap, 2 * d - gap
    sizes = sizes or [10] * tens
    gpr = gpr or (len(sizes) + 1)
    b = ""
    slots = len(sizes) + (1 if ones else 0)
    for t in range(slots):
        x = 8 + (t % gpr) * (gw + 30)
        y = 8 + (t // gpr) * (gh + 30)
        if t < len(sizes):
            if circled:
                b += (f'<rect x="{x-6}" y="{y-6}" width="{gw+12}" height="{gh+12}" rx="22" fill="none" stroke="{BLU}" '
                      f'stroke-width="3.2" data-cell="0"/>')
            for i in range(sizes[t]):
                b += obj(kind, x + s / 2 + (i % per) * d, y + s / 2 + (i // per) * d, s * 0.92, col)
        else:
            for i in range(ones):
                b += obj(kind, x + s / 2 + (i // 2) * d, y + s / 2 + (i % 2) * d, s * 0.92, col)
    ncol = min(slots, gpr)
    nrow = (slots + gpr - 1) // gpr
    last_w = ((ones + 1) // 2) * d - gap if ones and slots <= gpr else gw
    w = 8 + (ncol - 1) * (gw + 30) + (last_w if ones and slots <= gpr else gw) + 10
    return nc(svgw(w, 8 + nrow * (gh + 30) - 30 + 10, b))


def rows10(kind, n, s=36, gap=8, col=None, split=True, per=10):
    """n pictures in rows of `per` (10: a small gap after 5), not circled: students circle groups of ten."""
    d = s + gap
    b = ""
    split = split and per == 10
    for i in range(n):
        c, r = i % per, i // per
        x = 6 + c * d + (12 if split and c >= 5 else 0)
        b += obj(kind, x + s / 2, 6 + s / 2 + r * d, s * 0.92, col)
    rows = (n + per - 1) // per
    return nc(svgw(12 + min(n, per) * d - gap + (12 if split else 0), 12 + rows * d - gap, b))


def frames(counts, cell=34, gap=22, col=RED):
    """ten frames in a row; counts[i] counters in frame i (10 = full)."""
    return nc(svg.side_by_side(*[tf1(c, cell, col=col) for c in counts], gap=gap))


def rods(tens, ones=0, s=26):
    """base ten: ten rods standing up, then loose ones cubes."""
    return nc(tens_ones(tens, ones, s=s, gap=14))


def cubes(n, s=28, per=10, gap=6):
    """n single cubes (ones) in rows of `per`."""
    d = s + gap
    b = "".join(f'<rect x="{4+(i % per)*d}" y="{4+(i//per)*d}" width="{s}" height="{s}" fill="#e04a3a" stroke="{INK}" '
                f'stroke-width="1.8" data-cell="0"/>' for i in range(n))
    r = (n + per - 1) // per
    return nc(svgw(8 + min(n, per) * d - gap, 8 + r * d - gap, b))


# ---------------------------------------------------------------- turns
_DIR = {"up": 0, "right": 90, "down": 180, "left": 270}


def _arrow(cx, cy, deg, L=70, col=RED, w=16):
    """a fat arrow centered at (cx, cy), pointing at `deg` (0 = up, clockwise)."""
    hw, hh = w * 1.9, L * 0.42
    pts = [(-w / 2, L / 2), (-w / 2, -L / 2 + hh), (-hw / 2, -L / 2 + hh), (0, -L / 2), (hw / 2, -L / 2 + hh),
           (w / 2, -L / 2 + hh), (w / 2, L / 2)]
    a = math.radians(deg)
    P = " ".join(f"{cx + x*math.cos(a) - y*math.sin(a):.1f},{cy + x*math.sin(a) + y*math.cos(a):.1f}" for x, y in pts)
    return f'<polygon points="{P}" fill="{col}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'


def arrow(d="up", s=110, col=RED):
    """one arrow in a square (d: up, right, down, left or degrees)."""
    deg = _DIR.get(d, d) if isinstance(d, str) else d
    b = f'<rect x="3" y="3" width="{s}" height="{s}" rx="12" fill="white" stroke="{GREY}" stroke-width="2" data-cell="0"/>'
    return nc(svgw(s + 6, s + 6, b + _arrow(3 + s / 2, 3 + s / 2, deg, L=s * 0.66, col=col, w=s * 0.15)))


def turn(start="up", amount=0.25, cw=True, s=200, show_end=True, label=True):
    """a turn: the start arrow (gray), the turn drawn as a blue arc with an arrow head, and the end arrow (red).
    amount 0.25, 0.5, 0.75 or 1 of a full turn. show_end=False leaves the end arrow off (students draw it)."""
    c = s / 2 + 4
    a0 = _DIR[start]
    a1 = a0 + (360 * amount if cw else -360 * amount)
    R = s * 0.44
    b = f'<circle cx="{c}" cy="{c}" r="{s*0.48}" fill="white" stroke="{GREY}" stroke-width="2" data-cell="0"/>'
    b += f'<circle cx="{c}" cy="{c}" r="6" fill="{INK}" data-cell="0"/>'
    ae = a1                          # the arc stops one head length early, so the arrow TIP lands on the end (picture audit
    if amount != 1:                  # G1: a half turn's head reached about 7 o'clock)
        ae = a1 - math.degrees(16 / R) * (1 if cw else -1)
    # arc from a0 to ae just outside the arrows
    steps = max(8, int(abs(ae - a0) / 6))
    pts = []
    for i in range(steps + 1):
        t = math.radians(a0 + (ae - a0) * i / steps - (2 if amount == 1 else 0) * i / steps)
        pts.append((c + R * math.sin(t), c - R * math.cos(t)))
    if amount == 1:
        pts = pts[:-2]
    b += '<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="none" stroke="{BLU}" stroke-width="5"/>'
    # arrow head at the end of the arc
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    ang = math.atan2(y2 - y1, x2 - x1)
    hl = 16
    p1 = (x2 + hl * math.cos(ang), y2 + hl * math.sin(ang))
    p2 = (x2 + hl * 0.7 * math.cos(ang + 2.2), y2 + hl * 0.7 * math.sin(ang + 2.2))
    p3 = (x2 + hl * 0.7 * math.cos(ang - 2.2), y2 + hl * 0.7 * math.sin(ang - 2.2))
    b += f'<polygon points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" fill="{BLU}" data-cell="0"/>'
    L = s * 0.34
    pos = lambda deg: (c + L / 2 * math.sin(math.radians(deg)), c - L / 2 * math.cos(math.radians(deg)))
    sx, sy = pos(a0)
    b += _arrow(sx, sy, a0, L=L, col="#d9dde2", w=s * 0.075).replace(f'stroke="{INK}"', 'stroke="#8a929b"')
    if show_end and amount != 1:
        ex, ey = pos(a1)
        b += _arrow(ex, ey, a1, L=L, col=RED, w=s * 0.075)
    elif show_end:
        b += _arrow(sx, sy, a0, L=L, col=RED, w=s * 0.075)
    return nc(svgw(s + 8, s + 8, b))


def before_after(start, end, s=110, write=False, vertical=False):
    """two arrows: Start and End (write=True: an empty End square to draw in)."""
    a = arrow(start, s, col="#c9ced4")
    b_ = arrow(end, s) if not write else W(svgw(s + 6, s + 6, f'<rect x="3" y="3" width="{s}" height="{s}" rx="12" fill="white" stroke="{GREY}" stroke-width="2"/>'))
    if vertical:
        out = svg.stack(a, b_, gap=40)
        m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', out)
        w, h = float(m.group(1)), float(m.group(2))
        inner = out[out.index('>') + 1:out.rindex('</svg>')]
        txt = (T(w + 50, (s + 6) / 2 + 10, "Start", 28, anchor="start") + T(w + 50, h - (s + 6) / 2 + 10, "End", 28, anchor="start")
               + f'<text x="{w/2:.1f}" y="{(s+6)+32:.1f}" {F} font-size="40" text-anchor="middle" fill="{INK}">↓</text>')
        res = svgw(w + 140, h, inner + txt)
        return W(res) if write else nc(res)
    return _lab2(a, b_, s)


def _lab2(a, b_, s, words=("Start", "End")):
    out = svg.side_by_side(a, b_, gap=70)
    import re
    m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', out)
    w, h = float(m.group(1)), float(m.group(2))
    inner = out[out.index('>') + 1:out.rindex('</svg>')]
    txt = (T((s + 6) / 2, h + 34, words[0], 28, w="700") + T(w - (s + 6) / 2, h + 34, words[1], 28, w="700")
           + f'<text x="{w/2:.1f}" y="{h/2+14:.1f}" {F} font-size="44" text-anchor="middle" fill="{INK}">→</text>')
    res = svgw(w, h + 44, inner + txt)
    return W(res) if 'data-write' in b_[:120] else nc(res)


# ---------------------------------------------------------------- tracks: left / right, forwards / backwards
def car(cx, by, s=70, face="right", col=RED, kind="car", arrow=False):
    """a side view car (or bus) standing on y = by, facing left or right (headlight and arrow at the front)."""
    w, h = s * (1.5 if kind == "bus" else 1.0), s * 0.62
    x0 = cx - w / 2
    body = col if kind == "car" else "#f2c300"
    if kind == "car":
        g = (f'<path d="M{x0},{by-h*0.25} L{x0},{by-h*0.6} L{x0+w*0.22},{by-h*0.62} L{x0+w*0.36},{by-h} L{x0+w*0.72},{by-h} '
             f'L{x0+w*0.86},{by-h*0.62} L{x0+w},{by-h*0.55} L{x0+w},{by-h*0.25} Z" fill="{body}" stroke="{INK}" stroke-width="2.4"/>'
             f'<polygon points="{x0+w*0.4},{by-h*0.92} {x0+w*0.68},{by-h*0.92} {x0+w*0.78},{by-h*0.64} {x0+w*0.33},{by-h*0.64}" fill="#cfe8fb" stroke="{INK}" stroke-width="1.6"/>')
    else:
        g = (f'<rect x="{x0}" y="{by-h*1.05}" width="{w}" height="{h*0.82}" rx="8" fill="{body}" stroke="{INK}" stroke-width="2.4"/>'
             + "".join(f'<rect x="{x0+w*(0.06+i*0.2)}" y="{by-h*0.95}" width="{w*0.14}" height="{h*0.3}" fill="#cfe8fb" stroke="{INK}" stroke-width="1.4"/>' for i in range(4)))
    g += f'<circle cx="{x0+w*0.97}" cy="{by-h*0.42}" r="{s*0.06}" fill="#fff6a0" stroke="{INK}" stroke-width="1.4"/>'
    for wx in (0.24, 0.76):
        g += f'<circle cx="{x0+w*wx}" cy="{by-h*0.2}" r="{s*0.14}" fill="#333" stroke="{INK}" stroke-width="1.6"/>'
    if face == "left":
        g = f'<g transform="translate({2*cx},0) scale(-1,1)">{g}</g>'
    if arrow:
        ay = by - h * (1.12 if kind == "car" else 1.2) - s * 0.12
        g += _arrow(cx, ay, 90 if face == "right" else 270, L=s * 0.5, col=GRN, w=s * 0.1)
    return g


def track(n=8, items=(), cell=64, labels=False, lr=False, write=False, marks=(), start_arrow=None, fs=24):
    """a row of n squares. items = [(square index from 0, kind, extra)] where kind is a shape name, "car-r", "car-l",
    "bus-r", "bus-l". lr=True writes "left" and "right" under the ends. marks = squares with a dot."""
    b = ""
    for i in range(n):
        b += f'<rect x="{4+i*cell}" y="4" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2.4" data-cell="{0 if not write else 1}"/>'
        if labels:
            b += T(4 + i * cell + cell / 2, cell + 4 + fs + 4, str(i + 1), fs, w="400")
    for it in items:
        i, k = it[0], it[1]
        cx, cy = 4 + i * cell + cell / 2, 4 + cell / 2
        if k.startswith(("car", "bus")):
            kind, face = k.split("-")
            b += car(cx, 4 + cell - 6, s=cell * (0.84 if kind == "car" else 0.6), face="right" if face == "r" else "left", kind=kind,
                     arrow=True)
        else:
            b += shape(k, cx, cy, cell * 0.62)
    for i in marks:
        b += f'<circle cx="{4+i*cell+cell/2}" cy="{4+cell/2}" r="{cell*0.16}" fill="{INK}" data-cell="0"/>'
    H = cell + 8 + (fs + 10 if labels else 0)
    if lr:
        b += (T(4, H + fs, "← left", fs, w="700", anchor="start") + T(4 + n * cell, H + fs, "right →", fs, w="700", anchor="end"))
        H += fs + 10
    out = svgw(8 + n * cell, H, b)
    return W(out) if write else nc(out)


# ---------------------------------------------------------------- lines of things (ordinal numbers)
def line_up(kinds, s=78, gap=18, front="left", flag=True, fs=24, cols=None):
    """things in a line with a "front" flag at one end; kinds are shape names, icon names or "cube:<color>"."""
    b = ""
    off = 70 if flag and front == "left" else 6
    for i, k in enumerate(kinds):
        cx = off + s / 2 + i * (s + gap)
        if k.startswith("cube:"):
            c = k.split(":")[1]
            b += f'<rect x="{cx-s*0.42}" y="{6+s*0.08}" width="{s*0.84}" height="{s*0.84}" fill="{c}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        elif k.startswith("car"):
            b += car(cx, 6 + s * 0.9, s=s * 0.95, face="left" if front == "left" else "right", col=(cols[i] if cols else RED))
        else:
            b += draw(k, cx, 6 + s / 2, s)
    Wd = off + len(kinds) * (s + gap) - gap + (70 if flag and front == "right" else 6)
    if flag:
        fx = 30 if front == "left" else Wd - 30
        b += (f'<line x1="{fx}" y1="{6}" x2="{fx}" y2="{s+6}" stroke="{INK}" stroke-width="3"/>'
              f'<polygon points="{fx},6 {fx+(28 if front == "left" else -28)},16 {fx},26" fill="{GRN}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
              + T(fx, s + 6 + fs + 4, "front", fs, w="700"))
    return nc(svgw(Wd, s + 16 + (fs + 4 if flag else 0), b))


def podium(s=90):
    """3 steps: 2nd, 1st, 3rd (a race podium)."""
    hs = {1: 1.6, 2: 1.1, 3: 0.75}
    b = ""
    for j, p in enumerate((2, 1, 3)):
        h = s * hs[p]
        x = 4 + j * (s + 4)
        b += f'<rect x="{x}" y="{4+s*1.6-h}" width="{s}" height="{h}" fill="#e8eef6" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        b += T(x + s / 2, 4 + s * 1.6 - h + 40, {1: "1st", 2: "2nd", 3: "3rd"}[p], 32)
    return nc(svgw(12 + 3 * (s + 4), 8 + s * 1.6, b))


# ---------------------------------------------------------------- grids (movement, G1)
def grid(cols=6, rows=5, items=None, cell=60, write=False, marks=(), path=None):
    """a grid; items = {(col, row): kind}, kinds: shape names, "dot", "car-r/l/u/d", "arrow-<dir>" (a counter with a
    facing arrow), icon names. marks = cells with a dot. Columns count from the left, rows from the top (from 0)."""
    items = items or {}
    b = ""
    for r in range(rows):
        for c in range(cols):
            b += f'<rect x="{4+c*cell}" y="{4+r*cell}" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2.2" data-cell="{1 if write else 0}"/>'
    for (c, r), k in items.items():
        cx, cy = 4 + c * cell + cell / 2, 4 + r * cell + cell / 2
        if k == "dot":
            b += f'<circle cx="{cx}" cy="{cy}" r="{cell*0.3}" fill="{RED}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
        elif k.startswith("arrow-"):
            d = k.split("-")[1]
            b += f'<circle cx="{cx}" cy="{cy}" r="{cell*0.4}" fill="#fde7a8" stroke="{INK}" stroke-width="2" data-cell="0"/>'
            b += _arrow(cx, cy, _DIR[d], L=cell * 0.62, col=RED, w=cell * 0.13)
        elif k.startswith("car-"):
            d = k.split("-")[1]
            b += car(cx, cy + cell * 0.28, s=cell * 0.78, face="right" if d == "r" else "left")
        elif k in SHAPE_COL:
            b += shape(k, cx, cy, cell * 0.66)
        else:
            b += thing(k, cx, cy + cell * 0.36, cell * 0.74)
    for (c, r) in marks:
        b += f'<circle cx="{4+c*cell+cell/2}" cy="{4+r*cell+cell/2}" r="{cell*0.14}" fill="{INK}" data-cell="0"/>'
    out = svgw(8 + cols * cell, 8 + rows * cell, b).replace('<svg ', '<svg data-track="0" ', 1)
    return W(out) if write else nc(out)


def compass(fs=24):
    """a small key: up, down, left, right arrows."""
    b = (_arrow(60, 40, 0, L=40, col=GRN, w=10) + _arrow(60, 110, 180, L=40, col=GRN, w=10)
         + _arrow(25, 75, 270, L=40, col=GRN, w=10) + _arrow(95, 75, 90, L=40, col=GRN, w=10))
    return nc(svgw(120, 150, b))


def teen_v(n, cell=46, gap=22, write=False):
    """a teen number on two ten frames stacked: the full red ten on top, n - 10 yellow ones below (fits a half cell)."""
    a = tf1(10, cell)
    b_ = tf1(0 if write else n - 10, cell, col=YEL)
    out = svg.stack(a, b_, gap=gap)
    return W(out) if write else nc(out)


def frames_v(counts, cell=46, gap=22, col=RED):
    return nc(svg.stack(*[tf1(c, cell, col=col) for c in counts], gap=gap))


def named(items, names, gap=40, fs=26):
    """pictures side by side with a word (a name or a letter) under each."""
    sizes = []
    for p in items:
        m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', p)
        sizes.append((float(m.group(1)), float(m.group(2))))
    H = max(h for _, h in sizes)
    b, x = "", 4
    for i, (p, (w, h)) in enumerate(zip(items, sizes)):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p.strip())
        b += f'<g transform="translate({x:.1f},{(H-h)/2:.1f})">{inner}</g>'
        b += T(x + w / 2, H + fs + 8, names[i], fs)
        x += w + gap
    return nc(svgw(x - gap + 4, H + fs + 14, b))


def frames_grid(counts, cell=40, gap=20, per=2, col=RED):
    """ten frames in rows of `per` (2 by 2 for 4 frames)."""
    rows = [svg.side_by_side(*[tf1(c, cell, col=col) for c in counts[i:i + per]], gap=gap) for i in range(0, len(counts), per)]
    return nc(svg.stack(*rows, gap=gap))
