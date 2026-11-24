"""Shared drawings and a guide builder for the PK4 (WRM Reception) lessons of batch 2: Autumn Block 2 Steps 5 and 6
(patterns), Block 3 Steps 1, 2, 3, 6 (1, 2 and 3), Block 4 Steps 1 and 2 (circles and triangles), Block 5 Steps 6 and 7
(composition of 4 and 5, composition of 1 to 5).
Not a lesson (name starts with _). Big, simple, uncluttered pictures for 4-year-olds (SPED / ELL)."""
import math
import svg
from lessons import _gd  # noqa: F401
from defs._w07_k import _place, _size, _w
import re
from defs import _pk_a as A
from defs._pk_a import (pkpic, one, caption, numcard, line_of, plate, hand, drawbox, container, balance,  # noqa: F401
                        INK, BLU, HEAD, _F)
from defs._k_addition import RED, YEL, GRN, BRN, ORG, K

_TAG = re.compile(r'<svg\b[^>]*>|</svg>')


def flat(s):
    """turn nested <svg> pictures into <g transform> groups, so the sheet sees one flat svg (no nested svgs to resize)."""
    out, pos, stack_ = [], 0, []
    for m in _TAG.finditer(s):
        out.append(s[pos:m.start()]); pos = m.end(); t = m.group(0)
        if t == '</svg>':
            out.append('</svg>' if stack_.pop() == 'root' else '</g>')
        elif not stack_:
            stack_.append('root'); out.append(t)
        else:
            g = lambda a, d=0.0: float(re.search(rf'\b{a}="([-\d.]+)"', t).group(1)) if re.search(rf'\b{a}="', t) else d
            vb = [float(v) for v in re.split(r'[ ,]+', re.search(r'viewBox="([^"]+)"', t).group(1).strip())]
            sx, sy = g('width') / vb[2], g('height') / vb[3]
            stack_.append('g'); out.append(f'<g transform="translate({g("x"):.2f},{g("y"):.2f}) scale({sx:.4f},{sy:.4f}) translate({-vb[0]},{-vb[1]})">')
    out.append(s[pos:])
    return ''.join(out)


side = lambda *a, **k: flat(A.side(*a, **k))
stack = lambda *a, **k: flat(A.stack(*a, **k))
frame = lambda *a, **k: flat(A.frame(*a, **k))
choose = lambda *a, **k: flat(A.choose(*a, **k))
V = lambda s: f'<div class="vis">{flat(s)}</div>'
PUR, PNK = "#7b4bb7", "#e85d9a"
DASHB = f'fill="white" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"'


# ---------- patterns ----------
def row(kinds, s=80, gap=18, col=None, blanks=0, q=True, write=False):
    """pictures in a line (a pattern), then `blanks` dashed boxes to draw in (with a ? when q)."""
    cols = col if isinstance(col, (list, tuple)) else [col] * len(kinds)
    body = "".join(apic(k, 4 + s / 2 + i * (s + gap), 4 + s / 2, s, c) for i, (k, c) in enumerate(zip(kinds, cols)))
    for j in range(blanks):
        x = 4 + (len(kinds) + j) * (s + gap)
        body += f'<rect x="{x}" y="4" width="{s}" height="{s}" rx="10" {DASHB}/>'
        if q:
            body += f'<text x="{x+s/2}" y="{4+s*0.72}" {_F} font-size="{s*0.6}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>'
    n = len(kinds) + blanks
    out = svg._svg(8 + n * (s + gap) - gap, s + 8, body)
    return _w(out) if write else out


def train(cols, s=60, blanks=0, vertical=False, q=False, write=False):
    """a cube train: one cube per color, then `blanks` dashed empty cubes (to color or build)."""
    n = len(cols) + blanks
    body = ""
    for i in range(n):
        x, y = (4, 4 + i * s) if vertical else (4 + i * s, 4)
        if i < len(cols):
            body += (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{cols[i]}" stroke="{INK}" stroke-width="2.4"/>'
                     f'<rect x="{x+s*0.3}" y="{y+s*0.3}" width="{s*0.4}" height="{s*0.4}" rx="4" fill="none" stroke="{INK}" stroke-width="1.4" opacity="0.5"/>')
        else:
            body += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.4" stroke-dasharray="7 5"/>'
            if q:
                body += f'<text x="{x+s/2}" y="{y+s*0.72}" {_F} font-size="{s*0.6}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>'
    out = svg._svg(s + 8, n * s + 8, body) if vertical else svg._svg(n * s + 8, s + 8, body)
    return _w(out) if write else out


def _clap(cx, cy, h):
    """two hands meeting (clap) with little motion lines."""
    out = ""
    for sgn in (-1, 1):
        x = cx + sgn * h * 0.22
        out += (f'<ellipse cx="{x}" cy="{cy+h*0.1}" rx="{h*0.26}" ry="{h*0.5}" fill="#f2c9a0" {K} transform="rotate({sgn*-18} {x} {cy})"/>')
        out += "".join(f'<line x1="{cx+sgn*h*0.62}" y1="{cy-h*0.5+i*h*0.32}" x2="{cx+sgn*h*0.9}" y2="{cy-h*0.6+i*h*0.32}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' for i in range(3))
    return out


def _jump(cx, cy, h):
    """a child jumping: arms up, a big up arrow beside."""
    c = BLU
    return (f'<circle cx="{cx-h*0.1}" cy="{cy-h*0.62}" r="{h*0.2}" fill="#f2c9a0" {K}/>'
            f'<line x1="{cx-h*0.1}" y1="{cy-h*0.42}" x2="{cx-h*0.1}" y2="{cy+h*0.2}" stroke="{c}" stroke-width="{h*0.16}" stroke-linecap="round"/>'
            f'<line x1="{cx-h*0.1}" y1="{cy-h*0.3}" x2="{cx-h*0.45}" y2="{cy-h*0.75}" stroke="{c}" stroke-width="{h*0.1}" stroke-linecap="round"/>'
            f'<line x1="{cx-h*0.1}" y1="{cy-h*0.3}" x2="{cx+h*0.25}" y2="{cy-h*0.75}" stroke="{c}" stroke-width="{h*0.1}" stroke-linecap="round"/>'
            f'<line x1="{cx-h*0.1}" y1="{cy+h*0.2}" x2="{cx-h*0.35}" y2="{cy+h*0.62}" stroke="{INK}" stroke-width="{h*0.1}" stroke-linecap="round"/>'
            f'<line x1="{cx-h*0.1}" y1="{cy+h*0.2}" x2="{cx+h*0.15}" y2="{cy+h*0.62}" stroke="{INK}" stroke-width="{h*0.1}" stroke-linecap="round"/>'
            f'<line x1="{cx-h*0.6}" y1="{cy+h*0.85}" x2="{cx+h*0.4}" y2="{cy+h*0.85}" stroke="#9aa3ad" stroke-width="3"/>'
            f'<line x1="{cx+h*0.65}" y1="{cy+h*0.5}" x2="{cx+h*0.65}" y2="{cy-h*0.45}" stroke="{GRN}" stroke-width="6"/>'
            f'<polygon points="{cx+h*0.48},{cy-h*0.35} {cx+h*0.65},{cy-h*0.75} {cx+h*0.82},{cy-h*0.35}" fill="{GRN}"/>')


def _sq(cx, cy, h, col):
    return f'<rect x="{cx-h*0.8}" y="{cy-h*0.8}" width="{h*1.6}" height="{h*1.6}" rx="4" fill="{col or "#ffd84a"}" {K}/>'


def _bowl(cx, cy, h, col):
    return (f'<path d="M{cx-h*0.95},{cy-h*0.2} L{cx+h*0.95},{cy-h*0.2} Q{cx+h*0.85},{cy+h*0.75} {cx},{cy+h*0.75} Q{cx-h*0.85},{cy+h*0.75} {cx-h*0.95},{cy-h*0.2} Z" fill="{col or "#9ecbe8"}" {K}/>'
            f'<ellipse cx="{cx}" cy="{cy-h*0.2}" rx="{h*0.95}" ry="{h*0.16}" fill="#d6ecfa" {K}/>')


def _spoon(cx, cy, h, col):
    return (f'<line x1="{cx-h*0.85}" y1="{cy+h*0.7}" x2="{cx+h*0.2}" y2="{cy-h*0.25}" stroke="#9aa3ad" stroke-width="{h*0.16}" stroke-linecap="round"/>'
            f'<ellipse cx="{cx+h*0.45}" cy="{cy-h*0.48}" rx="{h*0.42}" ry="{h*0.28}" fill="#c9ccd1" {K} transform="rotate(-45 {cx+h*0.45} {cy-h*0.48})"/>')


def _mug(cx, cy, h, col):
    return (f'<path d="M{cx+h*0.45},{cy-h*0.35} Q{cx+h*1.0},{cy-h*0.35} {cx+h*0.95},{cy+h*0.05} Q{cx+h*0.9},{cy+h*0.35} {cx+h*0.42},{cy+h*0.3}" fill="none" stroke="{INK}" stroke-width="{h*0.1}"/>'
            f'<path d="M{cx-h*0.7},{cy-h*0.6} L{cx+h*0.55},{cy-h*0.6} L{cx+h*0.42},{cy+h*0.7} L{cx-h*0.57},{cy+h*0.7} Z" fill="{col or "white"}" {K}/>')


ACT = {"clap": _clap, "jump": _jump, "bowl": _bowl, "spoon": _spoon, "mug": _mug}


def apic(kind, cx, cy, s, col=None):
    """pkpic plus action pictures (clap, jump) and a square tile."""
    if kind in ("clap", "jump"): return ACT[kind](cx, cy, s / 2)
    if kind in ACT: return ACT[kind](cx, cy, s / 2, col)
    if kind == "square": return _sq(cx, cy, s / 2, col)
    return pkpic(kind, cx, cy, s, col)


def cards(kinds, s=90, gap=16, blanks=0, col=None):
    """picture cards in a row (an action or picture pattern), then dashed empty cards."""
    cols = col if isinstance(col, (list, tuple)) else [col] * len(kinds)
    c = s + 20
    body = ""
    for i, (k, cl) in enumerate(zip(kinds, cols)):
        x = 4 + i * (c + gap)
        body += f'<rect x="{x}" y="4" width="{c}" height="{c}" rx="12" fill="white" stroke="#777" stroke-width="2.4"/>' + apic(k, x + c / 2, 4 + c / 2, s, cl)
    for j in range(blanks):
        x = 4 + (len(kinds) + j) * (c + gap)
        body += f'<rect x="{x}" y="4" width="{c}" height="{c}" rx="12" {DASHB}/>'
        body += f'<text x="{x+c/2}" y="{4+c*0.7}" {_F} font-size="{c*0.55}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>'
    n = len(kinds) + blanks
    return svg._svg(8 + n * (c + gap) - gap, c + 8, body)


def mixed(kinds, s=80, gap=18, col=None):
    """a line of pictures that may include actions or squares (no blanks)."""
    cols = col if isinstance(col, (list, tuple)) else [col] * len(kinds)
    body = "".join(apic(k, 4 + s / 2 + i * (s + gap), 4 + s / 2, s, c) for i, (k, c) in enumerate(zip(kinds, cols)))
    return svg._svg(8 + len(kinds) * (s + gap) - gap, s + 8, body)


def tray(kinds, s=80, gap=26, col=None):
    """a tray holding the two things to choose from (to make a pattern)."""
    cols = col if isinstance(col, (list, tuple)) else [col] * len(kinds)
    W = len(kinds) * (s + gap) + gap
    body = f'<rect x="4" y="4" width="{W}" height="{s+36}" rx="18" fill="#f3e3c3" stroke="{INK}" stroke-width="2.6"/>'
    body += "".join(apic(k, 4 + gap + s / 2 + i * (s + gap), 22 + s / 2, s, c) for i, (k, c) in enumerate(zip(kinds, cols)))
    return svg._svg(W + 8, s + 44, body)


# ---------- numbers 1 to 5 ----------
PL = {1: [(0, 0)], 2: [(-0.6, 0), (0.6, 0)], "2up": [(0, -0.6), (0, 0.6)], "2slant": [(-0.5, -0.5), (0.5, 0.5)],
      3: [(0, -0.6), (-0.6, 0.5), (0.6, 0.5)], "3line": [(-0.8, 0), (0, 0), (0.8, 0)], "3up": [(0, -0.8), (0, 0), (0, 0.8)],
      "3diag": [(-0.7, -0.7), (0, 0), (0.7, 0.7)], "3L": [(-0.5, -0.6), (-0.5, 0.5), (0.6, 0.5)]}


def dplate(key, s=170, dot=None):
    """a dot plate from PL (1, 2, 3 in several arrangements)."""
    return plate(PL[key], s=s, dot=dot or INK).replace('fill="white"', 'fill="#fffdf7"', 1)


def ff2(a, b, s=80, ca=RED, cb=YEL, write=False):
    """a five frame: a counters of one color, then b of another (two parts)."""
    body = ""
    for i in range(5):
        x = 4 + i * s
        body += f'<rect x="{x}" y="4" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        if i < a + b:
            body += f'<circle cx="{x+s/2}" cy="{4+s/2}" r="{s*0.36}" fill="{ca if i < a else cb}" stroke="{INK}" stroke-width="2"/>'
    out = svg._svg(5 * s + 8, s + 8, body)
    return _w(out) if write else out


def field(n, kind="sheep", s=64, w=230, h=120, col=None):
    """a green field with a fence, n animals standing in it."""
    body = (f'<ellipse cx="{w/2+4}" cy="{h*0.62+4}" rx="{w/2}" ry="{h*0.38}" fill="#bfe3a0" stroke="{INK}" stroke-width="2.4"/>'
            + "".join(f'<rect x="{4+w*0.08+i*w*0.105}" y="{h*0.2}" width="8" height="{h*0.38}" fill="#b07a3a" stroke="{INK}" stroke-width="1.4"/>' for i in range(9))
            + f'<rect x="{4+w*0.06}" y="{h*0.3}" width="{w*0.88}" height="7" fill="#b07a3a" stroke="{INK}" stroke-width="1.2"/>')
    for i in range(n):
        x = 4 + w / 2 + (i - (n - 1) / 2) * (s * 0.95)
        body += pkpic(kind, x, h * 0.62, s, col)
    return svg._svg(w + 8, h + 8, body)


def fields(a, b, kind="sheep", s=64, w=230, h=120):
    return side(field(a, kind, s, w, h), field(b, kind, s, w, h), gap=30)


def hoop(inside, outside=0, kind="beanbag", s=56, col=None, w=280, h=150, room=0):
    """a big hoop on the floor: `inside` things in it, `outside` things on the floor beside it (to the right)."""
    cols = col or [RED, YEL, GRN, BLU, ORG]
    body = f'<ellipse cx="{4+w/2}" cy="{4+h/2}" rx="{w/2-4}" ry="{h/2-4}" fill="white" stroke="#e8a317" stroke-width="10"/>'
    for i in range(inside):
        x = 4 + w / 2 + (i - (inside - 1) / 2) * (s * 1.05)
        body += pkpic(kind, x, 4 + h / 2, s, cols[i % len(cols)])
    W = w + 8
    for j in range(outside):
        x = w + 40 + s / 2 + j * (s * 1.1)
        body += pkpic(kind, x, 4 + h / 2 + (12 if j % 2 else -12), s, cols[(inside + j) % len(cols)])
        W = x + s / 2 + 6
    return svg._svg(W + room, h + 8, body)


def log_pond(on, inn, s=56, W=420, H=250):
    """frogs on a log (top) and in the pond (bottom)."""
    body = (f'<rect x="4" y="4" width="{W}" height="{H*0.45}" fill="#d6ecfa"/><rect x="4" y="{4+H*0.45}" width="{W}" height="{H*0.55}" fill="#bfe3a0"/>'
            f'<ellipse cx="{4+W/2}" cy="{4+H*0.76}" rx="{W*0.44}" ry="{H*0.2}" fill="#7cc4f0" stroke="{INK}" stroke-width="2.4"/>'
            f'<rect x="{4+W*0.12}" y="{4+H*0.36}" width="{W*0.76}" height="{H*0.13}" rx="{H*0.06}" fill="#a0672f" stroke="{INK}" stroke-width="2.4"/>'
            f'<ellipse cx="{4+W*0.88}" cy="{4+H*0.425}" rx="{H*0.03}" ry="{H*0.065}" fill="#d9a85b" stroke="{INK}" stroke-width="1.6"/>'
            f'<rect x="4" y="4" width="{W}" height="{H}" fill="none" stroke="{INK}" stroke-width="2.4"/>')
    for i in range(on):
        body += pkpic("frog", 4 + W / 2 + (i - (on - 1) / 2) * s * 1.1, 4 + H * 0.36 - s * 0.38, s)
    for i in range(inn):
        body += pkpic("frog", 4 + W / 2 + (i - (inn - 1) / 2) * s * 1.1, 4 + H * 0.77, s * 0.9)
    return svg._svg(W + 8, H + 8, body)


def two_plates(a, b, kind="apple", s=60, col=None, pw=180):
    """two paper plates side by side, a things on one and b on the other."""
    def pl(n):
        body = (f'<ellipse cx="{4+pw/2}" cy="{4+pw*0.32}" rx="{pw/2}" ry="{pw*0.32}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
                f'<ellipse cx="{4+pw/2}" cy="{4+pw*0.32}" rx="{pw*0.38}" ry="{pw*0.22}" fill="none" stroke="#c9ccd1" stroke-width="2"/>')
        for i in range(n):
            body += pkpic(kind, 4 + pw / 2 + (i - (n - 1) / 2) * s * 0.95, 4 + pw * 0.32, s, col)
        return svg._svg(pw + 8, pw * 0.64 + 8, body)
    return side(pl(a), pl(b), gap=34)


# ---------- shapes ----------
def shp(kind, s=150, col=None, rot=0, write=False):
    """one big flat shape: circle, triangle, or a triangle turned (rot degrees), long, thin or with the point down."""
    c = col or {"circle": "#9ecbe8"}.get(kind, "#f6b8d0")
    W = s + 12
    cx = cy = W / 2
    if kind == "circle":
        body = f'<circle cx="{cx}" cy="{cy}" r="{s/2}" fill="{c}" stroke="{INK}" stroke-width="3"/>'
    elif kind == "oval":
        body = f'<ellipse cx="{cx}" cy="{cy}" rx="{s/2}" ry="{s*0.3}" fill="{c}" stroke="{INK}" stroke-width="3"/>'
    elif kind == "square":
        body = f'<rect x="{cx-s*0.42}" y="{cy-s*0.42}" width="{s*0.84}" height="{s*0.84}" fill="{c}" stroke="{INK}" stroke-width="3" transform="rotate({rot} {cx} {cy})"/>'
    else:
        pts = {"triangle": [(0, -0.5), (0.5, 0.42), (-0.5, 0.42)], "tri_long": [(-0.5, 0.3), (0.5, 0.3), (-0.2, -0.3)],
               "tri_right": [(-0.42, -0.5), (-0.42, 0.45), (0.45, 0.45)], "tri_thin": [(0, -0.5), (0.2, 0.48), (-0.2, 0.48)]}[kind]
        p = " ".join(f"{cx+x*s:.1f},{cy+y*s:.1f}" for x, y in pts)
        body = f'<polygon points="{p}" fill="{c}" stroke="{INK}" stroke-width="3" stroke-linejoin="round" transform="rotate({rot} {cx} {cy})"/>'
    out = svg._svg(W, W, body)
    return _w(out) if write else out


def corners(s=200, col="#f6b8d0"):
    """a big triangle with its 3 corners dotted and numbered 1, 2, 3."""
    W = s + 40
    pts = [(W / 2, 22), (W - 20, s * 0.9 + 14), (20, s * 0.9 + 14)]
    body = f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{col}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
    for i, (x, y) in enumerate(pts):
        body += f'<circle cx="{x}" cy="{y}" r="11" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>'
    return svg._svg(W, s * 0.9 + 34, body)


def mouse(col="#4a78c8"):
    """a mouse made of shapes: a triangle face (point down), 2 circle ears, a circle nose."""
    return svg._svg(260, 230, f'<circle cx="62" cy="52" r="34" fill="{col}" stroke="{INK}" stroke-width="3"/>'
                              f'<circle cx="198" cy="52" r="34" fill="{col}" stroke="{INK}" stroke-width="3"/>'
                              f'<polygon points="40,62 220,62 130,200" fill="{col}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
                              f'<circle cx="105" cy="98" r="10" fill="{YEL}" stroke="{INK}" stroke-width="2"/><circle cx="155" cy="98" r="10" fill="{YEL}" stroke="{INK}" stroke-width="2"/>'
                              f'<circle cx="130" cy="206" r="18" fill="{ORG}" stroke="{INK}" stroke-width="3"/>')


def sun(n=8, R=70, col="#ffd84a", tri_col="#f6a21a"):
    """a sun: one big circle with n triangle rays."""
    W = 2 * R + 120
    c = W / 2
    body = ""
    for i in range(n):
        a = i * 2 * math.pi / n
        tip = (c + math.cos(a) * (R + 52), c + math.sin(a) * (R + 52))
        b1 = (c + math.cos(a - 0.25) * (R + 6), c + math.sin(a - 0.25) * (R + 6))
        b2 = (c + math.cos(a + 0.25) * (R + 6), c + math.sin(a + 0.25) * (R + 6))
        body += f'<polygon points="{tip[0]:.1f},{tip[1]:.1f} {b1[0]:.1f},{b1[1]:.1f} {b2[0]:.1f},{b2[1]:.1f}" fill="{tri_col}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
    body += f'<circle cx="{c}" cy="{c}" r="{R}" fill="{col}" stroke="{INK}" stroke-width="3"/>'
    return svg._svg(W, W, body)


def boxshapes(items, s=110, gap=26, write=False):
    """shapes side by side, each in its own card (to circle or color some)."""
    out = side(*[frame(shp(k, s, c, r), pad=8, fill="#fffdf7") for k, c, r in items], gap=gap)
    return _w(out) if write else out


def trace(kind, s=200):
    """a big dashed outline of a circle or triangle to trace with a finger or crayon."""
    W = s + 16
    c = W / 2
    st = f'fill="none" stroke="#666" stroke-width="5" stroke-dasharray="12 9" stroke-linejoin="round"'
    if kind == "circle":
        body = f'<circle cx="{c}" cy="{c}" r="{s/2}" {st}/><circle cx="{c}" cy="{c-s/2}" r="8" fill="{GRN}"/>'
    else:
        body = f'<polygon points="{c},{c-s/2} {c+s/2},{c+s*0.42} {c-s/2},{c+s*0.42}" {st}/><circle cx="{c}" cy="{c-s/2}" r="8" fill="{GRN}"/>'
    return _w(svg._svg(W, W, body))


# ---------- guide (one call builds the standard Guide D sections) ----------
def guide(one_line, dnm, model, avoid, rotate, check, gate, words, tw, routine, ido_route, ido_watch, wedo, wedo_watch,
          youdo, skip, exit_items, showcall, sheet, stems, support, resources):
    li = lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
    return {
        "Title": f"<h4>Lesson in one sentence</h4><p>{one_line}</p><div class=\"dnm\"><b>Do not miss:</b> {dnm}</div>"
                 f"<h4>Key model</h4><p>{model}</p><h4>Avoid</h4><p>{avoid}</p>",
        "Warm-up": f"<h4>Warm-up</h4><p>2 boxes, easy then harder. 3 minutes. Read each question aloud; children point first, then circle. Rotate: {rotate}.</p>",
        "Check": f"<h4>Prerequisite check</h4>{li(check)}<div class=\"dnm\"><b>Gate:</b> {gate}</div>",
        "Learn": f"<h4>Teach 3 words only</h4>{li(words)}<h4>Teacher words</h4>{li(tw)}<h4>Routine</h4><p>{routine}</p>"
                 f"<h4>Resources</h4><p>{resources}</p>",
        "I Do": f"<h4>Teaching route</h4><ol>{''.join(f'<li>{x}</li>' for x in ido_route)}</ol><h4>Watch for</h4>{li(ido_watch)}",
        "We Do": f"<h4>Whole-class activities</h4><p>{wedo}</p><h4>Watch for</h4>{li(wedo_watch)}",
        "You Do": f"<h4>Independent work</h4><p>{youdo}</p><h4>Skip if overloaded</h4><p>{skip}</p>",
        "Exit": f"<h4>Exit ticket (about 3 minutes, one child at a time)</h4>{li(exit_items)}<h4>Show call</h4><p>{showcall}</p>",
        "Sheet": f"<h4>Student sheet</h4><p>{sheet}</p><h4>Sentence stems</h4><p>{stems}</p><h4>Support</h4><p>{support}</p>",
    }


WARM_GUIDE = _gd(point="Warm-up is review, not new learning: 2 boxes, easy then harder.",
                 tier2="Read each question aloud. Let children point before they circle.")


def attach(L, notes):
    """notes = {"prereq": [...], "ido": [...], ...}: put each _gd note on its problem (counts must match)."""
    for k, gs in notes.items():
        assert len(gs) == len(L[k]), (k, len(gs), len(L[k]))
        for p, g in zip(L[k], gs): p["guide"] = g


def beads(n=6, s=70, cols=None, write=True):
    """a string of n big beads (white to color, or colored)."""
    W = n * (s + 10) + 40
    body = f'<path d="M6,{s/2+6} L{W-6},{s/2+6}" stroke="{INK}" stroke-width="3"/><circle cx="8" cy="{s/2+6}" r="6" fill="{INK}"/>'
    for i in range(n):
        c = (cols[i] if cols and i < len(cols) else "white")
        body += f'<circle cx="{26+s/2+i*(s+10)}" cy="{s/2+6}" r="{s/2}" fill="{c}" stroke="{INK}" stroke-width="2.6"/>'
    out = svg._svg(W, s + 12, body)
    return _w(out) if write else out


def kebab(kinds, s=80):
    """a fruit kebab: a stick with fruit pieces on it."""
    W = len(kinds) * (s + 6) + 60
    body = (f'<line x1="6" y1="{s/2+6}" x2="{W-4}" y2="{s/2+6}" stroke="#b07a3a" stroke-width="7" stroke-linecap="round"/>'
            f'<polygon points="{W-4},{s/2+6} {W-22},{s/2} {W-22},{s/2+12}" fill="#b07a3a"/>')
    body += "".join(pkpic(k, 30 + s / 2 + i * (s + 6), s / 2 + 6, s) for i, k in enumerate(kinds))
    return svg._svg(W, s + 12, body)


def pcard(inner, size=150):
    """a square picture card (all cards the same size), flat."""
    return flat(A.card(inner, size=size)).replace('fill="white" stroke="#777"', 'fill="#fffdf7" stroke="#777"', 1)


def dice(n, s=110):
    return A.dice(n, s=s)


def numcards(nums, gap=30, **k):
    return flat(A.numcards(nums, gap=gap, write=False, **k))


def ff(n, s=70, kind="counter", col=None):
    return A.fiveframe(n, kind=kind, s=s, col=col)


def match(lefts, rights, write=True, **k):
    return flat(A.match(lefts, rights, write=write, **k))


def hmatch(tops, nums, size=120, gap=40, vgap=90, write=True):
    """match with a line, across: picture cards in a top row, numeral cards (or pictures) in a bottom row, a dot under
    each top card and above each bottom card."""
    T = [pcard(t, size=size) for t in tops]
    B = [numcard(n, w=80, h=90, fs=62) if not isinstance(n, str) else pcard(n, size=size) for n in nums]
    cw = size + 6
    W = max(len(T), len(B)) * (cw + gap) - gap
    bh = max(_size(b)[1] for b in B)
    body = ""
    for i, t in enumerate(T):
        x = (W - (len(T) * (cw + gap) - gap)) / 2 + i * (cw + gap)
        body += _place(t, x, 0) + f'<circle cx="{x+cw/2}" cy="{cw+16}" r="8" fill="{INK}"/>'
    for i, b in enumerate(B):
        bw = _size(b)[0]
        x = (W - (len(B) * (cw + gap) - gap)) / 2 + i * (cw + gap) + (cw - bw) / 2
        body += _place(b, x, cw + vgap) + f'<circle cx="{x+bw/2}" cy="{cw+vgap-16}" r="8" fill="{INK}"/>'
    out = flat(svg._svg(W, cw + vgap + bh, body))
    return _w(out) if write else out


def blanket(out=3, under=2, s=80):
    """teddies sitting out, and a blanket with a lump (teddies hidden under it)."""
    W = out * (s + 14) + 260
    body = "".join(pkpic("teddy", 10 + s / 2 + i * (s + 14), 30 + s / 2, s) for i in range(out))
    x0 = out * (s + 14) + 30
    body += (f'<path d="M{x0},{s+40} Q{x0+20},{10} {x0+110},{18} Q{x0+200},{10} {x0+220},{s+40} Z" fill="#9ecbe8" stroke="{INK}" stroke-width="2.6"/>'
             + "".join(f'<circle cx="{x0+40+j*40}" cy="{s*0.6+j%2*10}" r="5" fill="white"/>' for j in range(4)))
    return svg._svg(W, s + 48, body)
