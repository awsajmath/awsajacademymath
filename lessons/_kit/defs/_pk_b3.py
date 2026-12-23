"""Shared drawings for the PK4 (WRM Reception) lessons of weeks 9 to 12 (batch 3): Autumn Block 6 (shapes with 4 sides,
my day and night), Spring Block 1 (numbers 0 to 5: zero, find, subitise, represent, composition, conceptual subitising)
and Spring Block 2 (compare mass, find a balance).
Not a lesson (name starts with _). Big, simple, uncluttered pictures for 4-year-olds (SPED / ELL)."""
import math
import svg
from defs._w07_k import _place, _size, _w
from defs._pk_a import (lettered, pkpic, one, frame, side, stack, caption, numcard, line_of, fiveframe, hand, cake, feely,
                        drawbox, dice, INK, BLU, RED, YEL, GRN, PUR, ORG, K, _F)

V = lambda s: f'<div class="vis">{s}</div>'
SQ, RC, CI, TR = "#5b8def", "#3fae5a", "#f2c300", "#e8524a"      # square blue, rectangle green, circle yellow, triangle red
PAPER = "#fffffe"     # white to the eye; not pure white, so the sheet does not take a picture card for a write-in box
SW = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round"'


def opts(*svgs, gap=26, pad=10, write=False):
    """pictures side by side, each in its own box (to circle one)."""
    out = lettered(*[frame(s, pad=pad, fill=PAPER) for s in svgs], gap=gap)
    return _w(out) if write else out


# ---------- flat shapes ----------
SHAPES = {"square": (1, 1), "rect": (1.6, 0.9), "tall": (0.62, 1.15), "thin": (1.9, 0.42), "bigsq": (1.25, 1.25)}


def shape(kind, s=100, col=None, rot=0, dash=None, fill=True):
    """one flat shape about s across. kind: square, rect (wide), tall, thin, bigsq, circle, tri.
    rot: degrees (45 turns a square onto its corner). dash: 'v' / 'h' / 'x' fold lines."""
    if kind == "circle":
        r = s * 0.48
        body = f'<circle cx="{s/2+4}" cy="{s/2+4}" r="{r}" fill="{col or CI}" {SW}/>'
        return svg._svg(s + 8, s + 8, body)
    if kind == "tri":
        body = f'<polygon points="{4+s/2},{4} {4+s},{4+s*0.88} {4},{4+s*0.88}" fill="{col or TR}" {SW}/>'
        return svg._svg(s + 8, s * 0.88 + 8, body)
    a, b = SHAPES[kind]
    w, h = a * s * 0.8, b * s * 0.8
    c = col or (SQ if kind in ("square", "bigsq") else RC)
    f = c if fill else "white"
    if rot:
        t = math.radians(rot)
        W = abs(w * math.cos(t)) + abs(h * math.sin(t))
        H = abs(w * math.sin(t)) + abs(h * math.cos(t))
    else:
        W, H = w, h
    cx, cy = W / 2 + 4, H / 2 + 4
    body = f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" fill="{f}" {SW}/>'
    d = f'stroke="{INK}" stroke-width="3" stroke-dasharray="9 7"'
    if dash in ("v", "x"):
        body += f'<line x1="{cx}" y1="{cy-h/2}" x2="{cx}" y2="{cy+h/2}" {d}/>'
    if dash in ("h", "x"):
        body += f'<line x1="{cx-w/2}" y1="{cy}" x2="{cx+w/2}" y2="{cy}" {d}/>'
    if rot:
        body = f'<g transform="rotate({rot} {cx} {cy})">{body}</g>'
    return svg._svg(W + 8, H + 8, body)


def joined(cells, u=60, cols=None, gap=0):
    """shapes pushed together: cells = [(x, y, w, h)] in units of u; each a colored rectangle with a black edge."""
    cols = cols or [SQ, RC, ORG, PUR, YEL, RED]
    W = max(x + w for x, y, w, h in cells) * u
    H = max(y + h for x, y, w, h in cells) * u
    body = "".join(f'<rect x="{4+x*u+gap}" y="{4+y*u+gap}" width="{w*u-2*gap}" height="{h*u-2*gap}" fill="{cols[i % len(cols)]}" {SW}/>'
                   for i, (x, y, w, h) in enumerate(cells))
    return svg._svg(W + 8, H + 8, body)


def outline(w, h, u=60, write=True):
    """a big dashed outline (to fill with shapes or to draw in)."""
    out = svg._svg(w * u + 8, h * u + 8, f'<rect x="4" y="4" width="{w*u}" height="{h*u}" fill="white" stroke="{INK}" stroke-width="3" stroke-dasharray="10 7"/>')
    return _w(out) if write else out


def arrow(w=70, h=40):
    return svg._svg(w, h, f'<line x1="4" y1="{h/2}" x2="{w-16}" y2="{h/2}" stroke="{INK}" stroke-width="5"/>'
                          f'<polygon points="{w-20},{h/2-12} {w-2},{h/2} {w-20},{h/2+12}" fill="{INK}"/>')


def plus(s=40):
    return svg._svg(s, s, f'<line x1="{s/2}" y1="6" x2="{s/2}" y2="{s-6}" stroke="{INK}" stroke-width="6"/>'
                          f'<line x1="6" y1="{s/2}" x2="{s-6}" y2="{s/2}" stroke="{INK}" stroke-width="6"/>')


# ---------- day and night ----------
def _sun(cx, cy, r):
    rays = "".join(f'<line x1="{cx+math.cos(a)*r*1.25:.1f}" y1="{cy+math.sin(a)*r*1.25:.1f}" x2="{cx+math.cos(a)*r*1.65:.1f}" '
                   f'y2="{cy+math.sin(a)*r*1.65:.1f}" stroke="#f2a900" stroke-width="4" stroke-linecap="round"/>' for a in [i * math.pi / 4 for i in range(8)])
    return rays + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffd23f" stroke="#e0a000" stroke-width="2"/>'


def _moon(cx, cy, r, bg="#1f2d5c"):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff4b0"/>'
            f'<circle cx="{cx+r*0.45}" cy="{cy-r*0.3}" r="{r*0.85}" fill="{bg}"/>')


def _star(cx, cy, r, col="#fff4b0"):
    pts = " ".join(f'{cx+math.cos(math.pi/2+i*math.pi/5)*(r if i % 2 == 0 else r*0.45):.1f},{cy-math.sin(math.pi/2+i*math.pi/5)*(r if i % 2 == 0 else r*0.45):.1f}' for i in range(10))
    return f'<polygon points="{pts}" fill="{col}"/>'


def _bed(cx, cy, s, sleeper=True):
    w, h = s, s * 0.5
    x, y = cx - w / 2, cy - h / 4
    b = (f'<rect x="{x}" y="{y-h*0.55}" width="{w*0.1}" height="{h*1.25}" rx="4" fill="#b07a3a" {K}/>'
         f'<rect x="{x+w*0.9}" y="{y-h*0.2}" width="{w*0.1}" height="{h*0.9}" rx="4" fill="#b07a3a" {K}/>'
         f'<rect x="{x+w*0.05}" y="{y+h*0.1}" width="{w*0.9}" height="{h*0.4}" fill="#e8d3a8" {K}/>')
    if sleeper:
        b += (f'<circle cx="{x+w*0.24}" cy="{y}" r="{h*0.2}" fill="#d9a77a" {K}/>'
              f'<path d="M{x+w*0.17},{y-h*0.02} q{h*0.06},{h*0.05} {h*0.12},0 M{x+w*0.26},{y-h*0.02} q{h*0.06},{h*0.05} {h*0.12},0" fill="none" stroke="{INK}" stroke-width="2"/>')
    b += f'<rect x="{x+w*0.3}" y="{y-h*0.08}" width="{w*0.62}" height="{h*0.3}" rx="6" fill="#6fa8dc" {K}/>'
    return b


def _bowl(cx, cy, s):
    w = s
    return (f'<path d="M{cx-w/2},{cy-w*0.05} L{cx+w/2},{cy-w*0.05} Q{cx+w/2},{cy+w*0.4} {cx},{cy+w*0.4} Q{cx-w/2},{cy+w*0.4} {cx-w/2},{cy-w*0.05} Z" fill="#f28c38" {K}/>'
            + "".join(f'<circle cx="{cx+dx*w}" cy="{cy-w*0.08}" r="{w*0.07}" fill="#e8c26a" {K}/>' for dx in (-0.3, -0.12, 0.06, 0.24))
            + f'<rect x="{cx+w*0.2}" y="{cy-w*0.45}" width="{w*0.07}" height="{w*0.4}" rx="3" fill="#bbb" {K} transform="rotate(20 {cx+w*0.23} {cy-w*0.25})"/>')


def _brush(cx, cy, s):
    return (f'<rect x="{cx-s*0.5}" y="{cy-s*0.06}" width="{s*0.72}" height="{s*0.12}" rx="{s*0.06}" fill="#3fae5a" {K}/>'
            f'<rect x="{cx+s*0.22}" y="{cy-s*0.1}" width="{s*0.28}" height="{s*0.1}" fill="white" {K}/>'
            + "".join(f'<line x1="{cx+s*0.25+i*s*0.06}" y1="{cy-s*0.1}" x2="{cx+s*0.25+i*s*0.06}" y2="{cy-s*0.24}" stroke="#7cc4f0" stroke-width="3"/>' for i in range(5)))


def _school(cx, cy, s):
    w, h = s, s * 0.62
    x, y = cx - w / 2, cy - h / 2 + s * 0.1
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e6b980" {K}/>'
            f'<polygon points="{x-6},{y} {cx},{y-s*0.3} {x+w+6},{y}" fill="#c0504d" {K}/>'
            f'<rect x="{cx-w*0.1}" y="{y+h*0.45}" width="{w*0.2}" height="{h*0.55}" fill="#7a4a24" {K}/>'
            + "".join(f'<rect x="{x+w*dx}" y="{y+h*0.18}" width="{w*0.16}" height="{h*0.24}" fill="#cfe8fb" {K}/>' for dx in (0.1, 0.74))
            + f'<line x1="{cx}" y1="{y-s*0.3}" x2="{cx}" y2="{y-s*0.48}" stroke="{INK}" stroke-width="2.4"/>'
              f'<rect x="{cx}" y="{y-s*0.48}" width="{s*0.16}" height="{s*0.1}" fill="#8a1538"/>')


def _pjs(cx, cy, s):
    c = "#9fc5e8"
    return (f'<path d="M{cx-s*0.3},{cy-s*0.42} L{cx+s*0.3},{cy-s*0.42} L{cx+s*0.48},{cy-s*0.2} L{cx+s*0.36},{cy-s*0.08} L{cx+s*0.26},{cy-s*0.18} '
            f'L{cx+s*0.26},{cy+s*0.05} L{cx-s*0.26},{cy+s*0.05} L{cx-s*0.26},{cy-s*0.18} L{cx-s*0.36},{cy-s*0.08} L{cx-s*0.48},{cy-s*0.2} Z" fill="{c}" {K}/>'
            f'<path d="M{cx-s*0.26},{cy+s*0.08} L{cx+s*0.26},{cy+s*0.08} L{cx+s*0.28},{cy+s*0.5} L{cx+s*0.04},{cy+s*0.5} L{cx},{cy+s*0.2} '
            f'L{cx-s*0.04},{cy+s*0.5} L{cx-s*0.28},{cy+s*0.5} Z" fill="{c}" {K}/>'
            + "".join(_star(cx + dx * s, cy + dy * s, s * 0.06, "#fff") for dx, dy in ((-0.12, -0.25), (0.12, -0.12), (-0.1, 0.3), (0.14, 0.38))))


def _book(cx, cy, s):
    return (f'<path d="M{cx},{cy-s*0.28} Q{cx-s*0.25},{cy-s*0.38} {cx-s*0.5},{cy-s*0.3} L{cx-s*0.5},{cy+s*0.3} Q{cx-s*0.25},{cy+s*0.22} {cx},{cy+s*0.32} Z" fill="white" {K}/>'
            f'<path d="M{cx},{cy-s*0.28} Q{cx+s*0.25},{cy-s*0.38} {cx+s*0.5},{cy-s*0.3} L{cx+s*0.5},{cy+s*0.3} Q{cx+s*0.25},{cy+s*0.22} {cx},{cy+s*0.32} Z" fill="white" {K}/>'
            + "".join(f'<line x1="{cx+sg*s*0.1}" y1="{cy-s*0.15+i*s*0.12}" x2="{cx+sg*s*0.4}" y2="{cy-s*0.15+i*s*0.12}" stroke="#999" stroke-width="2"/>' for sg in (-1, 1) for i in range(4))
            + f'<path d="M{cx-s*0.56},{cy-s*0.3} L{cx-s*0.56},{cy+s*0.36} Q{cx},{cy+s*0.3} {cx+s*0.56},{cy+s*0.36} L{cx+s*0.56},{cy-s*0.3}" fill="none" stroke="#c0504d" stroke-width="4"/>')


ACTS = {"bed": lambda cx, cy, s: _bed(cx, cy, s), "wake": lambda cx, cy, s: _bed(cx, cy, s, False) + pkpic("child", cx + s * 0.05, cy - s * 0.2, s * 0.55),
        "bowl": _bowl, "brush": _brush, "school": _school, "pjs": _pjs, "book": _book,
        "play": lambda cx, cy, s: pkpic("child", cx - s * 0.2, cy, s * 0.6) + pkpic("ball", cx + s * 0.3, cy + s * 0.15, s * 0.32)}


def act(what, night=False, s=180, sky=True):
    """a picture card of one thing we do; sky=True paints a day sky (sun) or a night sky (moon and stars)."""
    W, H = s, s * 0.85
    bg = ("#1f2d5c" if night else "#d6ecfb") if sky else "white"
    body = f'<rect x="3" y="3" width="{W-6}" height="{H-6}" rx="14" fill="{bg}" stroke="#777" stroke-width="2.4"/>'
    if sky:
        body += (_moon(W * 0.82, H * 0.2, s * 0.08) + _star(W * 0.16, H * 0.16, s * 0.04) + _star(W * 0.3, H * 0.3, s * 0.03)) if night else _sun(W * 0.84, H * 0.18, s * 0.07)
    body += f'<rect x="{W*0.07}" y="{H*0.3}" width="{W*0.72}" height="{H*0.64}" rx="12" fill="white" opacity="0.94"/>' if sky else ""
    body += ACTS[what](W * 0.43, H * 0.64, s * 0.6) if sky else ACTS[what](W * 0.5, H * 0.56, s * 0.78)
    return svg._svg(W, H, body)


def skycard(night=False, s=150):
    """just the sky: a sun (day) or a moon and stars (night)."""
    W, H = s, s * 0.8
    bg = "#1f2d5c" if night else "#d6ecfb"
    body = f'<rect x="3" y="3" width="{W-6}" height="{H-6}" rx="14" fill="{bg}" stroke="#777" stroke-width="2.4"/>'
    body += (_moon(W * 0.5, H * 0.5, s * 0.2) + _star(W * 0.18, H * 0.25, s * 0.06) + _star(W * 0.8, H * 0.7, s * 0.05)) if night else _sun(W * 0.5, H * 0.5, s * 0.16)
    return svg._svg(W, H, body)


def daynight_hoops(w=250, h=170, write=True):
    """two big sorting boxes, a sun card over one and a moon card over the other."""
    body = ""
    for i, night in enumerate((False, True)):
        x = 4 + i * (w + 40)
        body += _place(skycard(night, 90), x + w / 2 - 45, 4)
        body += f'<rect x="{x}" y="86" width="{w}" height="{h}" rx="24" fill="white" stroke="{"#1f2d5c" if night else "#f2a900"}" stroke-width="6"/>'
    out = svg._svg(2 * w + 48, h + 94, body)
    return _w(out) if write else out


# ---------- zero ----------
def dish(n, kind="date", s=70, W=300, H=170):
    """a plate (oval) with n pictures on it (n = 0: an empty plate)."""
    body = (f'<ellipse cx="{W/2}" cy="{H/2}" rx="{W/2-6}" ry="{H/2-6}" fill="white" stroke="{INK}" stroke-width="2.8"/>'
            f'<ellipse cx="{W/2}" cy="{H/2}" rx="{W/2-30}" ry="{H/2-26}" fill="none" stroke="#c9ccd1" stroke-width="2"/>')
    xs = [W / 2 + (i - (n - 1) / 2) * s * 0.95 for i in range(n)]
    body += "".join(pkpic(kind, x, H / 2, s) for x in xs)
    return svg._svg(W, H, body)


def fishbowl(n, s=170):
    """a round fish bowl with n fish (0 = water only)."""
    r = s * 0.46
    cx, cy = s / 2, s / 2 + 6
    body = (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#d8f0fb" stroke="{INK}" stroke-width="2.8"/>'
            f'<rect x="{cx-r*0.62}" y="{cy-r-4}" width="{r*1.24}" height="{r*0.3}" fill="white"/>'
            f'<ellipse cx="{cx}" cy="{cy-r*0.72}" rx="{r*0.62}" ry="{r*0.1}" fill="#bfe6f7" stroke="{INK}" stroke-width="2.4"/>')
    pts = [(cx - r * 0.3, cy - r * 0.1), (cx + r * 0.3, cy + r * 0.3), (cx + r * 0.25, cy - r * 0.25), (cx - r * 0.35, cy + r * 0.4), (cx, cy + r * 0.05)]
    body += "".join(pkpic("fish", x, y, r * 0.5) for x, y in pts[:n])
    return svg._svg(s, s + 10, body)


def tree(n, s=170):
    """a tree with n apples (0 = leaves only)."""
    body = (f'<rect x="{s*0.44}" y="{s*0.6}" width="{s*0.12}" height="{s*0.36}" fill="#8a5a2b" {K}/>'
            f'<circle cx="{s*0.5}" cy="{s*0.38}" r="{s*0.34}" fill="#5cb85c" {K}/>')
    pts = [(0.35, 0.3), (0.62, 0.25), (0.5, 0.48), (0.3, 0.5), (0.7, 0.48)]
    body += "".join(pkpic("apple", s * x, s * y, s * 0.17) for x, y in pts[:n])
    return svg._svg(s, s, body)


def blank(w=100, h=120):
    """an empty card (zero: nothing on it)."""
    return svg._svg(w + 8, h + 8, f'<rect x="4" y="4" width="{w}" height="{h}" rx="12" fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/>')


def dotcard(n, s=120, col=None):
    """a square card with n dots in a dice pattern; 0 = an empty card."""
    return dice(n, s=s, col=col or RED, face=PAPER) if n else blank(s, s)


def fist(s=150):
    """a closed hand (zero fingers)."""
    return hand(0, s=s)


# ---------- dot plates (two colors for parts) ----------
LAY = {0: [], 1: [(0, 0)], 2: [(-0.55, 0), (0.55, 0)], 3: [(0, -0.6), (-0.6, 0.45), (0.6, 0.45)],
       4: [(-0.55, -0.55), (0.55, -0.55), (-0.55, 0.55), (0.55, 0.55)], 5: [(-0.6, -0.6), (0.6, -0.6), (0, 0), (-0.6, 0.6), (0.6, 0.6)]}


def dplate(n=None, pts=None, cols=None, s=160):
    """a paper plate with dots. pts in units -1..1 (default: a dice pattern for n); cols: one color per dot."""
    pts = pts if pts is not None else LAY[n]
    cols = cols or [RED] * len(pts)
    r = s / 2
    body = (f'<circle cx="{r+4}" cy="{r+4}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/>'
            f'<circle cx="{r+4}" cy="{r+4}" r="{r*0.84}" fill="none" stroke="#c9ccd1" stroke-width="2"/>')
    body += "".join(f'<circle cx="{r+4+x*r*0.6}" cy="{r+4+y*r*0.6}" r="{r*0.13}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>' for (x, y), c in zip(pts, cols))
    return svg._svg(s + 8, s + 8, body)


def two_groups(kind, a, b, s=64, gap=70, col=(None, None), per=3):
    """two groups of pictures with a clear gap between them (to see the parts)."""
    def grp(n, c):
        if n == 0:
            return svg._svg(s, s, "")
        rows = (n + per - 1) // per
        pts = [(4 + s / 2 + (i % per) * (s + 10), 4 + s / 2 + (i // per) * (s + 10)) for i in range(n)]
        return svg._svg(8 + min(n, per) * (s + 10) - 10, 8 + rows * (s + 10) - 10, "".join(pkpic(kind, x, y, s, c) for x, y in pts))
    return side(grp(a, col[0]), grp(b, col[1]), gap=gap)


def counters2(cols, s=64, gap=16):
    """a row of counters, one color each (double-sided counters dropped on the floor)."""
    return svg._svg(8 + len(cols) * (s + gap) - gap, s + 8,
                    "".join(f'<circle cx="{4+s/2+i*(s+gap)}" cy="{4+s/2}" r="{s*0.44}" fill="{c}" stroke="{INK}" stroke-width="2.4"/>' for i, c in enumerate(cols)))


# ---------- balance scales ----------
def _items(kinds, x, y, s):
    """draw the items standing on a pan at (x, y): cubes stack in a tower beside other things; other things in a row."""
    out = ""
    cubes = sum(1 for k in kinds if k == "cube")
    other = [k for k in kinds if k != "cube"]
    cs = s * 0.42
    n_cols = 1 if cubes <= 3 else 2
    things_w = len(other) * s * 0.9
    tower_w = n_cols * cs
    total = things_w + (tower_w if cubes else 0) + (8 if cubes and other else 0)
    x0 = x - total / 2
    for i, k in enumerate(other):
        out += pkpic(k, x0 + s * 0.45 + i * s * 0.9, y - s * 0.45, s)
    tx = x0 + things_w + (8 if other else 0)
    for j in range(cubes):
        c, r = (j % n_cols, j // n_cols) if n_cols == 2 else (0, j)
        out += f'<rect x="{tx+c*cs}" y="{y-(r+1)*cs}" width="{cs}" height="{cs}" fill="{RED}" {K}/>'
    return out


def scale(left, right, tip="left", s=90, W=None):
    """a balance scale. left / right: a picture kind or a list of kinds ('cube' = 1 cube, stacked);
    tip: 'left' (left side down = heavier), 'right', or 'level' (balanced)."""
    left = [left] if isinstance(left, str) else list(left)
    right = [right] if isinstance(right, str) else list(right)
    W = W or s * 3.6
    d = {"left": s * 0.22, "right": -s * 0.22, "level": 0}[tip]
    stack_h = max(sum(1 for k in kk if k == "cube") * s * 0.42 / (2 if sum(1 for k in kk if k == "cube") > 3 else 1) for kk in (left, right))
    top = max(s, stack_h) + abs(d) + 10
    cx, cy = W / 2, top + 26
    off = W / 2 - s * 0.75 - 6
    lx, ly, rx, ry = cx - off, cy + d, cx + off, cy - d
    body = (f'<polygon points="{cx-30},{cy+s*0.8} {cx+30},{cy+s*0.8} {cx+8},{cy} {cx-8},{cy}" fill="#888" {K}/>'
            f'<line x1="{lx}" y1="{ly}" x2="{rx}" y2="{ry}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="9" fill="{INK}"/>')
    for x, y, kk in ((lx, ly, left), (rx, ry, right)):
        body += (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+16}" stroke="{INK}" stroke-width="2.4"/>'
                 f'<path d="M{x-s*0.75},{y+16} L{x+s*0.75},{y+16} Q{x},{y+42} {x-s*0.75},{y+16} Z" fill="#c9ccd1" {K}/>')
        body += _items(kk, x, y + 16, s)
    return svg._svg(W, cy + s * 0.8 + 6, body)


def hoops_txt(labels=("0", "not 0"), inside=((), ()), w=250, h=160, write=False):
    """two big sorting hoops with a word or numeral card above each; inside = two lists of small svgs."""
    body = ""
    for i, lab in enumerate(labels):
        x = 4 + i * (w + 40)
        lw = max(80, len(str(lab)) * 30 + 24)
        body += (f'<rect x="{x+w/2-lw/2}" y="4" width="{lw}" height="70" rx="10" fill="#fde2ef" stroke="{INK}" stroke-width="2.4"/>'
                 f'<text x="{x+w/2}" y="{4+52}" {_F} font-size="48" font-weight="700" text-anchor="middle">{lab}</text>'
                 f'<ellipse cx="{x+w/2}" cy="{90+h/2}" rx="{w/2}" ry="{h/2}" fill="white" stroke="#e8524a" stroke-width="7"/>')
        items = inside[i] if i < len(inside) else ()
        if items:
            sz = [_size(s) for s in items]
            tw = sum(a for a, _ in sz) + 12 * (len(items) - 1)
            xx = x + w / 2 - tw / 2
            for s, (a, b) in zip(items, sz):
                body += _place(s, xx, 90 + h / 2 - b / 2); xx += a + 12
    out = svg._svg(2 * w + 48, h + 96, body)
    return _w(out) if write else out


def sort_loose(labels, things):
    """a sorting job not done yet: 4 things in a row on top, 2 empty hoops below with a word card on each."""
    body = "".join(_place(s, 80 + 153 * i - _size(s)[0] / 2, 50 - _size(s)[1] / 2) for i, s in enumerate(things))
    for lab, cx in zip(labels, (150, 470)):
        fs = 48 if len(str(lab)) < 6 else 34
        lw = max(80, len(str(lab)) * fs * 0.56 + 28)
        body += (f'<ellipse cx="{cx}" cy="296" rx="140" ry="76" fill="white" stroke="#e8524a" stroke-width="7"/>'
                 f'<rect x="{cx-lw/2:g}" y="168" width="{lw:g}" height="62" rx="10" fill="#fde2ef" stroke="{INK}" stroke-width="2.4"/>'
                 f'<text x="{cx}" y="{199 + fs * 0.35:g}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{lab}</text>')
    return svg._svg(620, 380, body)


def bucket_in(n_in, n_out, s=60):
    """a big bucket with n_in bean bags inside (seen above the rim) and n_out bean bags on the floor beside it."""
    W = 220 + n_out * (s + 10)
    H = 210
    body = ""
    for i in range(n_in):
        body += pkpic("beanbag", 50 + (i % 3) * 50, 70 - (i // 3) * 26, s * 0.8, [RED, BLU, GRN, YEL, PUR][i % 5])
    body += (f'<path d="M20,80 L200,80 L180,200 L40,200 Z" fill="#7a4bb7" {K}/>'
             f'<ellipse cx="110" cy="80" rx="90" ry="12" fill="#9b72cf" {K}/>')
    for j in range(n_out):
        body += pkpic("beanbag", 230 + s / 2 + j * (s + 10), 175, s, [ORG, RED, BLU, GRN, YEL][j % 5])
    return svg._svg(W, H, body)
