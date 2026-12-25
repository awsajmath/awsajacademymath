"""Shared drawings for the PK4 (WRM Reception) lessons of weeks 13 to 18: Spring Block 2 Steps 3 and 4 (Explore
capacity, Compare capacity), Spring Block 3 Steps 1, 2, 5 to 10 (Find, Represent, Composition of 6, 7 and 8, Make
pairs, Doubles to 8, Combine 2 groups, Conceptual subitising) and Spring Block 4 Step 1 (Explore length).
Not a lesson (name starts with _). Big, simple, uncluttered pictures for 4-year-olds (SPED / ELL): clear
containers with water or loose parts, cups, ten frames filled five-wise or in pairs, ladybugs, dominoes,
a doubling pot, a fish tank and a flower box with two groups, dot pictures in parts, long and short objects."""
import math
import svg
from defs._w07_k import _place, _size, _w
from defs._pk_a import pkpic, side, stack, frame, INK, BLU, PNK, PUR, numcard, hand
from defs._k_addition import RED, YEL, GRN, BRN, ORG, K

_F = 'font-family="Andika, sans-serif"'
WATER = "#7cc4f0"
GLASS = "#eef7fd"
PAPER = "#fdfdfd"      # near-white: the sheet treats pure white outlined boxes as write-in cells (number space)


def F(s, pad=10):
    """a picture card (near-white, so it is not taken for a write-in box)."""
    return frame(s, pad=pad, fill=PAPER)


# ---------- capacity ----------
def _stone(cx, cy, h, col=None):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{h*0.9}" ry="{h*0.62}" fill="{col or "#b9bec6"}" stroke="{INK}" stroke-width="2"/>'
            f'<ellipse cx="{cx-h*0.25}" cy="{cy-h*0.2}" rx="{h*0.3}" ry="{h*0.14}" fill="white" opacity="0.6"/>')


def _cone(cx, cy, h, col=None):
    """a pine cone (brown scales)."""
    c = col or "#8a5a2b"
    body = f'<ellipse cx="{cx}" cy="{cy}" rx="{h*0.62}" ry="{h*0.92}" fill="{c}" stroke="{INK}" stroke-width="2"/>'
    for r in range(4):
        y = cy - h * 0.6 + r * h * 0.4
        body += f'<path d="M{cx-h*0.5},{y} Q{cx},{y+h*0.3} {cx+h*0.5},{y}" fill="none" stroke="#5a3b1a" stroke-width="2"/>'
    return body


def _brick(cx, cy, h, col=None):
    """a toy brick (a big block with 2 studs)."""
    c = col or "#f6b8d0"
    return (f'<rect x="{cx-h*0.95}" y="{cy-h*0.55}" width="{h*1.9}" height="{h*1.15}" rx="4" fill="{c}" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{cx-h*0.65}" y="{cy-h*0.8}" width="{h*0.42}" height="{h*0.25}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
            f'<rect x="{cx+h*0.23}" y="{cy-h*0.8}" width="{h*0.42}" height="{h*0.25}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>')


UNITS = {"stone": _stone, "pinecone": _cone, "brick": _brick}


def unit(kind, cx, cy, s, col=None):
    return UNITS[kind](cx, cy, s / 2, col) if kind in UNITS else pkpic(kind, cx, cy, s, col)


def jug(n=0, kind="stone", w=170, h=210, per=None, us=None, water=0):
    """a big clear pitcher (handle on the right) filled from the bottom with n loose parts, or with water (0..1)."""
    x0, x1, top, bot = 10, w - 10, 26, h - 6
    body = f'<path d="M{x0},{top} L{x0+6},{bot} L{x1-6},{bot} L{x1},{top} Z" fill="{GLASS}"/>'
    if water:
        wy = bot - (bot - top) * water
        body += f'<polygon points="{x0+6*(wy-top)/(bot-top)},{wy} {x1-6*(wy-top)/(bot-top)},{wy} {x1-6},{bot} {x0+6},{bot}" fill="{WATER}"/>'
    if n:
        per = per or 2
        us = us or (x1 - x0 - 16) / per
        rows = math.ceil(n / per)
        rh = min(us * (0.75 if kind in ("stone", "brick") else 1.0), (bot - top - 6) / max(rows, 1))
        for i in range(n):
            r, c = i // per, i % per
            m = min(per, n - r * per)
            cx = (x0 + x1) / 2 + (c - (m - 1) / 2) * us
            cy = bot - 4 - rh / 2 - r * rh
            body += unit(kind, cx, cy, min(us, rh / 0.75 if kind in ("stone", "brick") else rh) * 0.92)
    body += (f'<path d="M{x0},{top} L{x0+6},{bot} L{x1-6},{bot} L{x1},{top}" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
             f'<path d="M{x0-4},{top} L{x1+4},{top}" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M{x1-2},{top+18} Q{w+26},{top+20} {w+22},{top+70} Q{w+18},{top+110} {x1-4},{top+112}" fill="none" stroke="{INK}" stroke-width="5"/>')
    return svg._svg(w + 30, h, body)


def vessel(shape, level=0.0, s=1.0, col=None):
    """a container drawn with a water level (0 empty .. 1 full): glass, tall (thin vase), bowl, bucket, bottle,
    pitcher, mug, pot (big pan), eggcup, tub, flask (wide at the bottom)."""
    S = {"glass": (90, 120), "tall": (56, 190), "bowl": (190, 90), "bucket": (130, 140), "bottle": (80, 180),
         "jug": (120, 150), "mug": (90, 96), "pot": (200, 130), "eggcup": (54, 60), "tub": (150, 100), "flask": (140, 150)}
    W, H = S[shape]
    W, H = W * s, H * s
    pad = 6
    if shape == "bowl":
        outline = f'M{pad},{pad+H*0.1} L{W-pad},{pad+H*0.1} Q{W-pad},{H-pad} {W/2},{H-pad} Q{pad},{H-pad} {pad},{pad+H*0.1} Z'
    elif shape == "bottle":
        nx = W * 0.32
        outline = (f'M{nx},{pad} L{W-nx},{pad} L{W-nx},{H*0.2} Q{W-pad},{H*0.26} {W-pad},{H*0.36} L{W-pad},{H-pad} '
                   f'L{pad},{H-pad} L{pad},{H*0.36} Q{pad},{H*0.26} {nx},{H*0.2} Z')
    elif shape == "flask":
        nx = W * 0.36
        outline = f'M{nx},{pad} L{W-nx},{pad} L{W-nx},{H*0.35} L{W-pad},{H-pad} L{pad},{H-pad} L{nx},{H*0.35} Z'
    elif shape in ("glass", "bucket", "tub", "eggcup"):
        k = 0.12 if shape != "tub" else 0.06
        outline = f'M{pad},{pad+H*0.08} L{W-pad},{pad+H*0.08} L{W-pad-W*k},{H-pad} L{pad+W*k},{H-pad} Z'
    else:                                         # tall, pitcher, mug, pot: straight sides
        outline = f'M{pad},{pad+H*0.06} L{W-pad},{pad+H*0.06} L{W-pad},{H-pad} L{pad},{H-pad} Z'
    cid = f"v{shape}{int(level*100)}{int(W)}{int(H)}"
    body = f'<clipPath id="{cid}"><path d="{outline}"/></clipPath><path d="{outline}" fill="{GLASS}"/>'
    if level > 0:
        top = pad + H * 0.08 if shape not in ("bottle", "flask") else pad
        wy = H - pad - (H - pad - top) * level
        body += f'<rect x="0" y="{wy}" width="{W}" height="{H}" fill="{col or WATER}" clip-path="url(#{cid})"/>'
        body += f'<line x1="0" y1="{wy}" x2="{W}" y2="{wy}" stroke="#3b8fc7" stroke-width="2.4" clip-path="url(#{cid})"/>'
    body += f'<path d="{outline}" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    extra = 0
    if shape in ("jug", "mug"):
        extra = 26 * s + 4
        body += f'<path d="M{W-pad},{H*0.22} Q{W+24*s},{H*0.22} {W+22*s},{H*0.48} Q{W+20*s},{H*0.72} {W-pad},{H*0.72}" fill="none" stroke="{INK}" stroke-width="5"/>'
    if shape == "bucket":
        body += f'<path d="M{pad+4},{pad+H*0.08} Q{W/2},{-H*0.3} {W-pad-4},{pad+H*0.08}" fill="none" stroke="{INK}" stroke-width="3"/>'
    if shape == "pot":
        body += (f'<rect x="{-2}" y="{H*0.2}" width="{pad+4}" height="10" rx="4" fill="{INK}"/>'
                 f'<rect x="{W-pad-2}" y="{H*0.2}" width="{pad+8}" height="10" rx="4" fill="{INK}"/>')
    out = svg._svg(W + extra + 4, H, body)
    if shape == "bucket":          # the handle goes above the box: shift everything down
        out = svg._svg(W + 4, H + H * 0.2, _place(out, 0, H * 0.2))
    return out


def cup(level=1.0, s=1.0):
    """a small blue scoop cup (the unit for cupfuls)."""
    W, H = 64 * s, 56 * s
    o = f'M4,6 L{W-4},6 L{W-12*s},{H-4} L{12*s},{H-4} Z'
    body = f'<path d="{o}" fill="{"#a9d3f2" if level else "white"}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
    return svg._svg(W, H, body)


def cups(n, s=1.0, gap=12):
    return side(*[cup(1, s) for _ in range(n)], gap=gap)


def holds(shape, n, vs=1.0, cs=0.8, level=1.0):
    """a container with the cupfuls it holds in a column under it (slide 8 style)."""
    col = stack(*[cup(1, cs) for _ in range(n)], gap=6)
    return stack(vessel(shape, level, vs), col, gap=16)


# ---------- numbers 6, 7, 8 ----------
def tenframe(n, kind="counter", s=70, col=None, col2=None, order="five", ghost=(), write=False, k2=None):
    """a ten frame with n pictures. order "five": top row first (five-wise); "pair": fill in columns (pairs).
    col2: the color of the pictures after the first 5 (five-wise) or of the bottom row (pairs); k2: their kind."""
    body = ""
    cells = [(i % 5, i // 5) for i in range(10)] if order == "five" else [(i // 2, i % 2) for i in range(10)]
    for c in range(5):
        for r in range(2):
            body += f'<rect x="{4+c*s}" y="{4+r*s}" width="{s}" height="{s}" fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/>'
    for i in range(n):
        c, r = cells[i]
        second = (i >= 5) if order == "five" else (r == 1)
        cc = (col2 if (col2 and second) else col)
        kk = (k2 if (k2 and second) else kind)
        body += pkpic(kk, 4 + c * s + s / 2, 4 + r * s + s / 2, s * 0.78, cc)
    for i in ghost:
        c, r = cells[i]
        body += f'<circle cx="{4+c*s+s/2}" cy="{4+r*s+s/2}" r="{s*0.36}" fill="none" stroke="#9aa3ad" stroke-width="3" stroke-dasharray="7 5"/>'
    out = svg._svg(5 * s + 8, 2 * s + 8, body)
    return _w(out) if write else out


def dotplate(pts, s=170, col=INK, fill=PAPER):
    """a round paper plate with dots; pts in units -1..1."""
    r = s / 2
    body = (f'<circle cx="{r+4}" cy="{r+4}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2.6"/>'
            f'<circle cx="{r+4}" cy="{r+4}" r="{r*0.84}" fill="none" stroke="#c9ccd1" stroke-width="2"/>')
    body += "".join(f'<circle cx="{r+4+x*r*0.6}" cy="{r+4+y*r*0.6}" r="{r*0.12}" fill="{col if isinstance(col, str) else col[i]}"/>'
                    for i, (x, y) in enumerate(pts))
    return svg._svg(s + 8, s + 8, body)


P6 = {"dice": [(-0.6, -0.8), (0.6, -0.8), (-0.6, 0), (0.6, 0), (-0.6, 0.8), (0.6, 0.8)],
      "ring": [(math.cos(a) * 0.95, math.sin(a) * 0.95) for a in [i * math.pi / 3 for i in range(6)]],
      "4and2": [(-0.9, -0.45), (-0.3, -0.45), (-0.9, 0.35), (-0.3, 0.35), (0.6, -0.6), (0.6, 0.6)]}
P7 = {"7col": [(-0.5, -1), (0.5, -1), (-0.5, -0.2), (0.5, -0.2), (-0.5, 0.6), (0.5, 0.6), (0, 1.2)],
      "flower": [(0, 0)] + [(math.cos(a) * 0.95, math.sin(a) * 0.95) for a in [i * math.pi / 3 for i in range(6)]],
      "5and2": [(-1, -0.7), (-0.2, -0.7), (-0.6, -0.1), (-1, 0.5), (-0.2, 0.5), (0.7, -0.5), (0.7, 0.5)]}
P8 = {"ring": [(math.cos(a) * 0.95, math.sin(a) * 0.95) for a in [i * math.pi / 4 for i in range(8)]],
      "2x4": [(-0.45, -1.05), (0.45, -1.05), (-0.45, -0.35), (0.45, -0.35), (-0.45, 0.35), (0.45, 0.35), (-0.45, 1.05), (0.45, 1.05)],
      "4and4": [(-1, -0.5), (-0.4, -0.5), (-1, 0.3), (-0.4, 0.3), (0.4, -0.5), (1, -0.5), (0.4, 0.3), (1, 0.3)]}


def dots_box(pts, step=40, r=15, col=INK, pad=22, box=True, stroke="#3f9b3a"):
    """dots at grid points pts=[(x, y)] (in steps), in a rounded green box (a part)."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    w = (max(xs) - min(xs)) * step + 2 * pad
    h = (max(ys) - min(ys)) * step + 2 * pad
    body = f'<rect x="3" y="3" width="{w}" height="{h}" rx="16" fill="{PAPER}" stroke="{stroke}" stroke-width="3"/>' if box else ""
    body += "".join(f'<circle cx="{3+pad+(x-min(xs))*step}" cy="{3+pad+(y-min(ys))*step}" r="{r}" fill="{col}"/>' for x, y in pts)
    return svg._svg(w + 6, h + 6, body)


DP = {1: [(0, 0)], 2: [(0, 0), (1, 1)], 3: [(0, 0), (1, 1), (2, 2)], 4: [(0, 0), (1, 0), (0, 1), (1, 1)],
      5: [(0, 0), (2, 0), (1, 1), (0, 2), (2, 2)], 6: [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (1, 2)],
      "2row": [(0, 0), (1, 0)], "3row": [(0, 0), (1, 0), (2, 0)], "2col": [(0, 0), (0, 1)], "3tri": [(1, 0), (0, 1), (2, 1)]}


def parts(*keys, gap=26, step=40, r=15, box=True, cols=None):
    """dot groups side by side, each in a box: parts(4, 2) shows 6 as 4 and 2."""
    cols = cols or [INK] * len(keys)
    return side(*[dots_box(DP[k], step=step, r=r, col=c, box=box) for k, c in zip(keys, cols)], gap=gap)


WING = {0: [], 1: [(-0.5, 0.05)], 2: [(-0.5, -0.3), (-0.5, 0.35)], 3: [(-0.5, -0.45), (-0.5, 0.05), (-0.5, 0.55)],
        4: [(-0.32, -0.45), (-0.7, -0.12), (-0.32, 0.22), (-0.62, 0.6)],
        5: [(-0.3, -0.55), (-0.68, -0.3), (-0.3, -0.02), (-0.7, 0.28), (-0.35, 0.58)],
        6: [(-0.3, -0.6), (-0.68, -0.36), (-0.3, -0.1), (-0.72, 0.16), (-0.3, 0.38), (-0.6, 0.66)]}


def ladybug(left, right, s=200, blank=False, write=False):
    """a big ladybug seen from above: a black head, a line down the middle, `left` spots on the left wing and
    `right` spots on the right wing (blank wing = no spots, to draw)."""
    W, H = s * 1.25, s * 1.15
    cx, cy, rx, ry = W / 2, H * 0.58, s * 0.42, s * 0.5
    body = ""
    for k in (-1, 1):                              # 3 legs a side
        for j, dy in enumerate((-0.25, 0.1, 0.45)):
            y = cy + ry * dy
            body += f'<line x1="{cx+k*rx*0.8}" y1="{y}" x2="{cx+k*(rx+s*0.16)}" y2="{y+(j-1)*s*0.05}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    body += f'<path d="M{cx-rx*0.5},{cy-ry*0.86} Q{cx},{cy-ry*1.45} {cx+rx*0.5},{cy-ry*0.86} Z" fill="{INK}"/>'
    body += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{"#e53935"}" stroke="{INK}" stroke-width="3"/>'
    body += f'<line x1="{cx}" y1="{cy-ry}" x2="{cx}" y2="{cy+ry}" stroke="{INK}" stroke-width="3"/>'
    sr = s * 0.06
    for k, n in ((-1, left), (1, right)):
        for dx, dy in WING.get(n or 0, []):
            body += f'<circle cx="{cx+k*abs(dx)*rx}" cy="{cy+dy*ry}" r="{sr}" fill="{INK}"/>'
    out = svg._svg(W, H, body)
    return _w(out) if write else out


def domino(a, b, s=110, col=INK, vertical=False):
    """a domino: a dots on one half, b on the other."""
    from defs._pk_a import dice_pts
    W, H = (2 * s, s) if not vertical else (s, 2 * s)
    body = f'<rect x="4" y="4" width="{W}" height="{H}" rx="{s*0.14}" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>'
    body += (f'<line x1="{4+s}" y1="{4+s*0.12}" x2="{4+s}" y2="{4+s*0.88}" stroke="{INK}" stroke-width="3"/>' if not vertical else
             f'<line x1="{4+s*0.12}" y1="{4+s}" x2="{4+s*0.88}" y2="{4+s}" stroke="{INK}" stroke-width="3"/>')
    for k, n in enumerate((a, b)):
        cx = 4 + s / 2 + (k * s if not vertical else 0)
        cy = 4 + s / 2 + (k * s if vertical else 0)
        if n:
            body += "".join(f'<circle cx="{x}" cy="{y}" r="{s*0.09}" fill="{col}"/>' for x, y in dice_pts(n, cx, cy, s * 0.26))
    return svg._svg(W + 8, H + 8, body)


def hands(n, s=130):
    """fingers for n (6 to 10): a hand of 5 and a hand of n - 5; n up to 5: one hand."""
    return side(hand(5, s), hand(n - 5, s), gap=10) if n > 5 else hand(n, s)


def magic_pot(s=220, stars=True):
    """the doubling pot: a big black pot with stars above it."""
    W, H = s * 1.15, s
    body = ""
    if stars:
        for x, y, r in ((0.3, 0.12, 0.07), (0.5, 0.05, 0.09), (0.7, 0.12, 0.07), (0.18, 0.26, 0.05), (0.82, 0.26, 0.05)):
            pts = " ".join(f"{W*x+math.cos(a)*(s*r if i%2==0 else s*r*0.45):.1f},{H*y+math.sin(a)*(s*r if i%2==0 else s*r*0.45):.1f}"
                           for i, a in enumerate([-math.pi / 2 + j * math.pi / 5 for j in range(10)]))
            body += f'<polygon points="{pts}" fill="{YEL}" stroke="{INK}" stroke-width="1.6"/>'
    body += (f'<path d="M{W*0.16},{H*0.42} L{W*0.84},{H*0.42} Q{W*0.92},{H*0.92} {W*0.5},{H*0.97} Q{W*0.08},{H*0.92} {W*0.16},{H*0.42} Z" fill="#555" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="{W*0.1}" y="{H*0.36}" width="{W*0.8}" height="{H*0.09}" rx="{H*0.04}" fill="#333" stroke="{INK}" stroke-width="2"/>'
             f'<path d="M{W*0.12},{H*0.5} Q{W*0.0},{H*0.5} {W*0.04},{H*0.62}" fill="none" stroke="#333" stroke-width="7"/>'
             f'<path d="M{W*0.88},{H*0.5} Q{W*1.0},{H*0.5} {W*0.96},{H*0.62}" fill="none" stroke="#333" stroke-width="7"/>')
    return svg._svg(W, H, body)


def arrow(w=90, h=40, col=INK):
    return svg._svg(w, h, f'<line x1="4" y1="{h/2}" x2="{w-18}" y2="{h/2}" stroke="{col}" stroke-width="5"/>'
                          f'<polygon points="{w-22},{h/2-13} {w-2},{h/2} {w-22},{h/2+13}" fill="{col}"/>')


def thumbs(up=True, s=70):
    """a thumb up (yes) or down (no) in a circle, to circle."""
    c = "#3f9b3a" if up else "#d33"
    t = (f'<rect x="{s*0.3}" y="{s*0.45}" width="{s*0.42}" height="{s*0.36}" rx="6" fill="#f2c9a0" stroke="{INK}" stroke-width="2"/>'
         f'<rect x="{s*0.38}" y="{s*0.18}" width="{s*0.14}" height="{s*0.34}" rx="6" fill="#f2c9a0" stroke="{INK}" stroke-width="2"/>')
    g = f'<g transform="rotate(180 {s/2} {s/2})">{t}</g>' if not up else t
    return svg._svg(s, s, f'<circle cx="{s/2}" cy="{s/2}" r="{s/2-3}" fill="{PAPER}" stroke="{c}" stroke-width="4"/>' + g)


def sock(cx, cy, h, col):
    """a sock (pairs)."""
    return (f'<path d="M{cx-h*0.35},{cy-h*0.9} L{cx+h*0.2},{cy-h*0.9} L{cx+h*0.2},{cy+h*0.25} L{cx+h*0.75},{cy+h*0.45} '
            f'Q{cx+h*0.95},{cy+h*0.9} {cx+h*0.5},{cy+h*0.9} L{cx-h*0.15},{cy+h*0.75} Q{cx-h*0.4},{cy+h*0.65} {cx-h*0.35},{cy+h*0.3} Z" '
            f'fill="{col}" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{cx-h*0.35}" y="{cy-h*0.9}" width="{h*0.55}" height="{h*0.22}" fill="white" stroke="{INK}" stroke-width="1.6"/>')


def shoe(cx, cy, h, col):
    return (f'<path d="M{cx-h*0.9},{cy+h*0.4} L{cx-h*0.9},{cy-h*0.35} Q{cx-h*0.5},{cy-h*0.45} {cx-h*0.2},{cy-h*0.2} '
            f'Q{cx+h*0.3},{cy+h*0.05} {cx+h*0.8},{cy+h*0.1} Q{cx+h*0.95},{cy+h*0.4} {cx+h*0.8},{cy+h*0.45} Z" fill="{col}" stroke="{INK}" stroke-width="2"/>'
            f'<line x1="{cx-h*0.92}" y1="{cy+h*0.42}" x2="{cx+h*0.85}" y2="{cy+h*0.42}" stroke="{INK}" stroke-width="4"/>')


def pairs_row(n, kind="sock", s=80, gap=26, pgap=60, cols=None, loops=True):
    """n things set out in pairs (2, 2, 2 ...) with a loop around each pair; an odd one sits alone."""
    cols = cols or [RED, BLU, GRN, ORG, PUR]
    f = {"sock": sock, "shoe": shoe}.get(kind)
    body, x = "", 4
    np_ = (n + 1) // 2
    for p in range(np_):
        m = 2 if 2 * p + 1 < n else 1
        x0 = x
        for j in range(m):
            cx, cy = x + s / 2, 14 + s / 2
            c = cols[p % len(cols)]
            body += f(cx, cy, s / 2, c) if f else pkpic(kind, cx, cy, s, c)
            x += s + (8 if j == 0 else 0)
        if loops and m == 2:
            body += f'<rect x="{x0-8}" y="2" width="{x-x0-8+16}" height="{s+24}" rx="20" fill="none" stroke="{BLU}" stroke-width="3"/>'
        x += pgap - 8
    return svg._svg(x - pgap + 12, s + 30, body)


def scene_pairs(kind, n, s=74, per=4, gap=20, cols=None):
    """n pictures in 2 rows in a loose grid (to pair by drawing loops)."""
    cols = cols or [None] * n
    body = ""
    for i in range(n):
        r, c = i // per, i % per
        body += pkpic(kind, 4 + s / 2 + c * (s + gap) + (r % 2) * s * 0.3, 4 + s / 2 + r * (s + gap), s, cols[i % len(cols)])
    rows = math.ceil(n / per)
    return svg._svg(8 + per * (s + gap) + s * 0.3, 8 + rows * (s + gap) - gap, body)


# ---------- combine two groups ----------
def tank(a, ka="fish", b=0, kb="fish", W=420, H=230, ca=None, cb=None, sa=46, sb=46, write=False, blank=False):
    """a fish tank: a group of a on the left, a group of b on the right, a gap between them.
    blank: (with no b) a dashed box on the right, the place to draw the second group."""
    body = (f'<rect x="8" y="18" width="{W-16}" height="{H-26}" rx="8" fill="#d6efff" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="8" y="18" width="{W-16}" height="26" fill="#a9d8f5"/>'
            f'<rect x="2" y="6" width="{W-4}" height="16" rx="4" fill="#555" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="10" y="{H-30}" width="{W-20}" height="20" fill="#f1dca7"/>')

    def grp(n, k, x0, x1, s, c):
        per = 2 if n <= 4 else 3
        rows = math.ceil(n / per)
        out = ""
        for i in range(n):
            r, cc = i // per, i % per
            m = min(per, n - r * per)
            cx = (x0 + x1) / 2 + (cc - (m - 1) / 2) * s * 1.35
            cy = 60 + (H - 110) / 2 + (r - (rows - 1) / 2) * s * 1.15
            out += pkpic(k, cx, cy, s, c)
        return out
    body += grp(a, ka, 20, W * 0.45, sa, ca)
    if b: body += grp(b, kb, W * 0.55, W - 20, sb, cb)
    elif blank:
        body += (f'<rect x="{W*0.56}" y="56" width="{W*0.4}" height="{H-96}" rx="10" fill="white" fill-opacity="0.75" '
                 f'stroke="#2f6fd1" stroke-width="3" stroke-dasharray="9 7"/>')
    out = svg._svg(W, H, body)
    return _w(out) if write else out


def flowerbox(a, b, ca=ORG, cb=PUR, s=58, W=None):
    """a window box of soil with a flowers of one color then b of another."""
    n = a + b
    W = W or max(300, n * (s * 0.95) + 80)
    H = s * 2.6
    body = ""
    xs = [40 + i * (W - 80) / max(n - 1, 1) for i in range(n)]
    for i, x in enumerate(xs):
        top = H * (0.18 if i % 2 == 0 else 0.3)
        body += f'<line x1="{x}" y1="{top}" x2="{x}" y2="{H*0.66}" stroke="#3f9b3a" stroke-width="5"/>'
        body += pkpic("flower", x, top, s * 0.9, ca if i < a else cb)
    body += (f'<rect x="10" y="{H*0.62}" width="{W-20}" height="{H*0.36}" rx="6" fill="#a0522d" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="10" y="{H*0.62}" width="{W-20}" height="10" fill="#5a3b1a"/>')
    return svg._svg(W, H, body)


def two_mats(a, b, kind="counter", ca=RED, cb=YEL, s=54, w=190, h=150):
    """two mats (rugs) side by side with a group on each."""
    from defs._pk_a import dice_pts

    def mat(n, c):
        body = f'<rect x="4" y="4" width="{w}" height="{h}" rx="16" fill="#fff7d6" stroke="{INK}" stroke-width="2.6"/>'
        if n in (1, 2, 3, 4, 5, 6):
            pts = dice_pts(n, 4 + w / 2, 4 + h / 2, s * 0.62) if n != 6 else [(4 + w / 2 + dx * s * 1.05, 4 + h / 2 + dy * s * 0.6) for dx, dy in [(-1, -1), (0, -1), (1, -1), (-1, 1), (0, 1), (1, 1)]]
        else:
            pts = []
        body += "".join(pkpic(kind, x, y, s * 0.82 if n < 6 else s * 0.7, c) for x, y in pts)
        return svg._svg(w + 8, h + 8, body)
    return side(mat(a, ca), mat(b, cb), gap=30)


# ---------- length ----------
def thing(kind, L=300, t=None, col=None):
    """a long or short object lying flat, about L long: ribbon, stick, pencil, rope, snake, ruler, clip, spoon,
    crayon, train (cubes), scarf, worm, straw, key."""
    t = t or {"ribbon": 26, "stick": 22, "pencil": 26, "rope": 16, "snake": 40, "ruler": 44, "clip": 22, "spoon": 34,
              "crayon": 24, "train": 40, "scarf": 34, "worm": 22, "straw": 16, "key": 34}.get(kind, 26)
    H = t + 16
    y = H / 2
    b = ""
    if kind == "ribbon":
        c = col or BLU
        b = f'<rect x="10" y="{y-t/2}" width="{L-20}" height="{t}" fill="{c}" stroke="{INK}" stroke-width="2"/>'
        b += f'<polygon points="4,{y-t/2} 16,{y} 4,{y+t/2}" fill="white"/><polygon points="{L-4},{y-t/2} {L-16},{y} {L-4},{y+t/2}" fill="white"/>'
    elif kind == "stick":
        c = col or "#9b6a3a"
        b = (f'<path d="M6,{y} Q{L*0.3},{y-t*0.4} {L*0.55},{y+t*0.1} T{L-6},{y-t*0.1}" fill="none" stroke="{INK}" stroke-width="{t*0.75}" stroke-linecap="round"/>'
             f'<path d="M6,{y} Q{L*0.3},{y-t*0.4} {L*0.55},{y+t*0.1} T{L-6},{y-t*0.1}" fill="none" stroke="{c}" stroke-width="{t*0.6}" stroke-linecap="round"/>')
    elif kind in ("pencil", "crayon"):
        c = col or (YEL if kind == "pencil" else RED)
        tip = t * 1.3
        b = (f'<rect x="8" y="{y-t/2}" width="{L-tip-8}" height="{t}" fill="{c}" stroke="{INK}" stroke-width="2"/>'
             f'<polygon points="{L-tip},{y-t/2} {L-4},{y} {L-tip},{y+t/2}" fill="{"#f3d9b1" if kind == "pencil" else c}" stroke="{INK}" stroke-width="2"/>')
        if kind == "pencil":
            b += f'<rect x="4" y="{y-t/2}" width="{t*0.5}" height="{t}" fill="#f4a6b8" stroke="{INK}" stroke-width="2"/>'
            b += f'<polygon points="{L-tip*0.3},{y-t*0.15} {L-4},{y} {L-tip*0.3},{y+t*0.15}" fill="{INK}"/>'
    elif kind == "rope":
        c = col or "#c9a36b"
        b = f'<path d="M8,{y} C{L*0.25},{y-t} {L*0.5},{y+t} {L-8},{y}" fill="none" stroke="{c}" stroke-width="{t*0.8}" stroke-linecap="round"/>'
    elif kind == "snake" or kind == "worm":
        c = col or ("#3f9b3a" if kind == "snake" else "#e8a0a0")
        w_ = t * 0.6
        b = (f'<path d="M{8+w_/2},{y} Q{L*0.2},{y-t*0.35} {L*0.4},{y} T{L*0.8},{y} T{L-8-w_/2},{y}" fill="none" stroke="{INK}" stroke-width="{w_+4}" stroke-linecap="round"/>'
             f'<path d="M{8+w_/2},{y} Q{L*0.2},{y-t*0.35} {L*0.4},{y} T{L*0.8},{y} T{L-8-w_/2},{y}" fill="none" stroke="{c}" stroke-width="{w_}" stroke-linecap="round"/>'
             f'<circle cx="{L-8-w_*0.6}" cy="{y-w_*0.12}" r="{w_*0.12}" fill="{INK}"/>')
    elif kind == "ruler":
        c = col or "#ffe58a"
        b = f'<rect x="4" y="{y-t/2}" width="{L-8}" height="{t}" rx="3" fill="{c}" stroke="{INK}" stroke-width="2"/>'
        n = int((L - 20) / 16)
        b += "".join(f'<line x1="{12+i*16}" y1="{y-t/2}" x2="{12+i*16}" y2="{y-t/2+(t*0.45 if i % 5 == 0 else t*0.25)}" stroke="{INK}" stroke-width="1.6"/>' for i in range(n + 1))
    elif kind == "clip":
        c = col or "#888"
        b = (f'<path d="M{L-6},{y+t*0.3} L10,{y+t*0.3} Q4,{y+t*0.3} 4,{y} Q4,{y-t*0.3} 10,{y-t*0.3} L{L-10},{y-t*0.3} '
             f'Q{L-4},{y-t*0.3} {L-4},{y-t*0.05} Q{L-4},{y+t*0.15} {L-10},{y+t*0.15} L18,{y+t*0.15}" fill="none" stroke="{c}" stroke-width="3"/>')
    elif kind == "spoon":
        c = col or "#9aa3ad"
        b = (f'<ellipse cx="{L-t*0.9}" cy="{y}" rx="{t*0.85}" ry="{t*0.5}" fill="{c}" stroke="{INK}" stroke-width="2"/>'
             f'<rect x="6" y="{y-t*0.12}" width="{L-t*1.7-6}" height="{t*0.24}" rx="{t*0.12}" fill="{c}" stroke="{INK}" stroke-width="2"/>')
    elif kind == "train":
        s = t
        n = max(1, int((L - 8) // s))
        cs = [RED, BLU, GRN, YEL, ORG]
        b = "".join(f'<rect x="{4+i*s}" y="{y-s/2}" width="{s}" height="{s}" fill="{cs[i % 5]}" stroke="{INK}" stroke-width="2"/>' for i in range(n))
        L = n * s + 8
    elif kind == "scarf":
        c = col or PUR
        b = f'<rect x="12" y="{y-t/2}" width="{L-24}" height="{t}" rx="4" fill="{c}" stroke="{INK}" stroke-width="2"/>'
        b += "".join(f'<line x1="{12-k*0+0}" y1="{y-t/2+4+k*(t-8)/4}" x2="2" y2="{y-t/2+4+k*(t-8)/4}" stroke="{c}" stroke-width="3"/>'
                     f'<line x1="{L-12}" y1="{y-t/2+4+k*(t-8)/4}" x2="{L-2}" y2="{y-t/2+4+k*(t-8)/4}" stroke="{c}" stroke-width="3"/>' for k in range(5))
        b += "".join(f'<rect x="{12+k*(L-24)/6}" y="{y-t/2}" width="{(L-24)/12}" height="{t}" fill="white" opacity="0.45"/>' for k in range(6))
    elif kind == "straw":
        c = col or "#e85d9a"
        b = f'<rect x="4" y="{y-t/2}" width="{L-8}" height="{t}" rx="{t/2}" fill="{c}" stroke="{INK}" stroke-width="2"/>'
    elif kind == "key":
        c = col or "#e0b23a"
        b = (f'<circle cx="{t*0.6+4}" cy="{y}" r="{t*0.55}" fill="{c}" stroke="{INK}" stroke-width="2"/><circle cx="{t*0.6+4}" cy="{y}" r="{t*0.2}" fill="white" stroke="{INK}" stroke-width="1.5"/>'
             f'<rect x="{t*1.1}" y="{y-t*0.12}" width="{L-t*1.1-6}" height="{t*0.24}" fill="{c}" stroke="{INK}" stroke-width="2"/>'
             f'<rect x="{L-t*0.6}" y="{y}" width="{t*0.16}" height="{t*0.35}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
             f'<rect x="{L-t*0.95}" y="{y}" width="{t*0.16}" height="{t*0.28}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>')
    return svg._svg(L, H, b)


def sort_boxes(left_items=(), right_items=(), labels=("long", "short"), w=280, h=170, write=True):
    """two big labeled boxes (to sort into) with optional pictures already inside."""
    body = ""
    for i, (lab, items) in enumerate(zip(labels, (left_items, right_items))):
        x = 4 + i * (w + 30)
        body += (f'<text x="{x+w/2}" y="34" {_F} font-size="32" font-weight="700" fill="{BLU}" text-anchor="middle">{lab}</text>'
                 f'<rect x="{x}" y="46" width="{w}" height="{h}" rx="18" fill="{PAPER}" stroke="{BLU}" stroke-width="3"/>')
        yy = 60
        for s in items:
            a, b = _size(s)
            body += _place(s, x + (w - a) / 2, yy); yy += b + 8
    out = svg._svg(2 * w + 38, h + 52, body)
    return _w(out) if write else out


# ---------- warm-up pictures ----------
def sky(day=True, s=170):
    """a window picture: day (blue sky, sun) or night (dark sky, moon, stars)."""
    W, H = s * 1.2, s
    if day:
        body = (f'<rect x="4" y="4" width="{W-8}" height="{H-8}" rx="12" fill="#bfe4ff" stroke="{INK}" stroke-width="3"/>'
                f'<circle cx="{W*0.65}" cy="{H*0.38}" r="{s*0.16}" fill="#ffd400" stroke="{ORG}" stroke-width="3"/>'
                + "".join(f'<line x1="{W*0.65+math.cos(a)*s*0.21}" y1="{H*0.38+math.sin(a)*s*0.21}" x2="{W*0.65+math.cos(a)*s*0.29}" '
                          f'y2="{H*0.38+math.sin(a)*s*0.29}" stroke="{ORG}" stroke-width="4" stroke-linecap="round"/>' for a in [i * math.pi / 4 for i in range(8)])
                + f'<rect x="4" y="{H*0.78}" width="{W-8}" height="{H*0.22-4}" fill="#8bc34a"/>')
    else:
        body = (f'<rect x="4" y="4" width="{W-8}" height="{H-8}" rx="12" fill="#1f2a5a" stroke="{INK}" stroke-width="3"/>'
                f'<circle cx="{W*0.6}" cy="{H*0.36}" r="{s*0.15}" fill="#fff3a8"/><circle cx="{W*0.66}" cy="{H*0.32}" r="{s*0.14}" fill="#1f2a5a"/>'
                + "".join(f'<circle cx="{W*x}" cy="{H*y}" r="4" fill="#fff3a8"/>' for x, y in ((0.2, 0.2), (0.32, 0.45), (0.85, 0.2), (0.8, 0.55), (0.15, 0.6)))
                + f'<rect x="4" y="{H*0.78}" width="{W-8}" height="{H*0.22-4}" fill="#2e4d2e"/>')
    return svg._svg(W, H, body)


def shape(kind, s=90, col=None):
    """a flat shape: square, rectangle, circle, triangle."""
    c = col or {"square": "#9ecbe8", "rectangle": "#f6b8d0", "circle": "#ffe58a", "triangle": "#b6e3a8"}[kind]
    st = f'fill="{c}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"'
    if kind == "square":
        return svg._svg(s + 8, s + 8, f'<rect x="4" y="4" width="{s}" height="{s}" {st}/>')
    if kind == "rectangle":
        return svg._svg(s * 1.5 + 8, s * 0.7 + 8, f'<rect x="4" y="4" width="{s*1.5}" height="{s*0.7}" {st}/>')
    if kind == "circle":
        return svg._svg(s + 8, s + 8, f'<circle cx="{4+s/2}" cy="{4+s/2}" r="{s/2}" {st}/>')
    return svg._svg(s + 8, s * 0.9 + 8, f'<polygon points="{4+s/2},4 {4+s},{4+s*0.9} 4,{4+s*0.9}" {st}/>')


def qbox(s=80):
    """an empty dashed box with a ? (what comes next / what is missing)."""
    return svg._svg(s + 8, s + 8, f'<rect x="4" y="4" width="{s}" height="{s}" rx="10" fill="white" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
                                  f'<text x="{4+s/2}" y="{4+s*0.72}" {_F} font-size="{s*0.6}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>')


# ---------- lesson plumbing ----------
def V(s):
    return f'<div class="vis">{s}</div>'


def W(q, svg_, a, slide, strand, when):
    """one warm-up box (PK4: 2 boxes, picture-led, never a bare calculation)."""
    return dict(q=f'{q}{V(svg_)}', a=a, slide=slide, strand=strand, when=when, calc=False)


def attach(L, **notes):
    """put the Guide D notes on the problems: attach(L, prereq=[...], ido=[...], ...)."""
    for k, gs in notes.items():
        assert len(gs) == len(L[k]), (L["id"], k, len(gs), len(L[k]))
        for p, g in zip(L[k], gs):
            p["guide"] = g


def plate_of(n, kind="cookie", s=150, ps=40):
    """a round plate with n things on it (0 = an empty plate)."""
    from defs._pk_a import dice_pts
    r = s / 2
    body = (f'<ellipse cx="{r+4}" cy="{r*0.7+4}" rx="{r}" ry="{r*0.7}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
            f'<ellipse cx="{r+4}" cy="{r*0.7+4}" rx="{r*0.75}" ry="{r*0.5}" fill="none" stroke="#c9ccd1" stroke-width="2"/>')
    if n:
        body += "".join(pkpic(kind, x, y, ps) for x, y in dice_pts(n, r + 4, r * 0.7 + 4, ps * 0.55))
    return svg._svg(s + 8, s * 0.7 + 8 + 4, body)


def ring(cx, cy, s):
    """an empty ball outline to color in."""
    return f'<circle cx="{cx}" cy="{cy}" r="{s*0.4}" fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/>'


def rings(n, per=5, s=60, gap=16):
    rows = (n + per - 1) // per
    body = "".join(ring(4 + s / 2 + (i % per) * (s + gap), 4 + s / 2 + (i // per) * (s + gap), s) for i in range(n))
    return svg._svg(8 + min(n, per) * (s + gap) - gap, 8 + rows * (s + gap) - gap, body)


def die(n, s=120):
    """a die face (near-white, not a write-in box)."""
    from defs._pk_a import dice
    return dice(n, s=s, face=PAPER)


def pick(kinds, s=60, gap=22, col=None):
    """pictures side by side, each on its own card, to circle one."""
    from defs._pk_a import one
    cols = col if isinstance(col, (list, tuple)) else [col] * len(kinds)
    return side(*[F(one(k, s, c), pad=8) for k, c in zip(kinds, cols)], gap=gap)


def sock_rows(rows, s=64, gap=18, pgap=40, vgap=26, loops=True):
    """socks in rows; each row is a list of groups, each group a list of colors (a group of 2 gets a loop)."""
    body, W_, y = "", 0, 4
    for row in rows:
        x = 4
        for g in row:
            x0 = x
            for j, c in enumerate(g):
                body += sock(x + s / 2, y + 12 + s / 2, s / 2, c)
                x += s + (gap if j < len(g) - 1 else 0)
            if loops and len(g) == 2:
                body += f'<rect x="{x0-8}" y="{y}" width="{x-x0+16}" height="{s+24}" rx="20" fill="none" stroke="{BLU}" stroke-width="3"/>'
            x += pgap
        W_ = max(W_, x - pgap + 12)
        y += s + 24 + vgap
    return svg._svg(W_, y - vgap + 4, body)
