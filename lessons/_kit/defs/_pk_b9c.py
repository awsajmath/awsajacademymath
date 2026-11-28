"""Shared drawings for PK4 batch 9 (fork C): WRM Reception Summer Block 5 Steps 4, 5 and 6
(Replicate and build scenes and constructions, Visualise from different positions, Describe positions).
Not a lesson (name starts with _). Big, simple scenes for 4-year-olds (SPED / ELL): a grass mat with a tree, a house,
a school, a log, a giraffe, a playground (slide, swing), a bench, a bus, a shop shelf with fruit, block towers,
and side / top views of a cup, a ball and a box.
A scene is a list of (kind, x, base, size): x is the center, base is where the thing stands (y of its bottom).
Things are drawn in list order, so a later thing is in front of an earlier one."""
import svg
import pictures
from defs._pk_a import pkpic, frame, side, stack, caption, INK, BLU, _F
from defs._k_addition import RED, YEL, GRN, ORG, K
from defs._w07_k import _place, _size, _w

GRASS, GRASS2 = "#9fd67a", "#6fb54a"


# ---------- things (all stand on `base`, centered on x, about s tall) ----------
def _tree(x, base, s):
    w = s * 0.7
    return (f'<rect x="{x-w*0.09}" y="{base-s*0.5}" width="{w*0.18}" height="{s*0.5}" fill="#8a5a2b" {K}/>'
            f'<ellipse cx="{x}" cy="{base-s*0.66}" rx="{w*0.5}" ry="{s*0.34}" fill="#4caf50" {K}/>')


def _house(x, base, s, col="#e8833a"):
    w = s * 0.9
    return (f'<rect x="{x-w/2}" y="{base-s*0.6}" width="{w}" height="{s*0.6}" fill="{col}" {K}/>'
            f'<polygon points="{x-w*0.6},{base-s*0.6} {x},{base-s} {x+w*0.6},{base-s*0.6}" fill="#c0392b" {K}/>'
            f'<rect x="{x-w*0.12}" y="{base-s*0.34}" width="{w*0.24}" height="{s*0.34}" fill="#7a4a1f" {K}/>'
            f'<rect x="{x-w*0.4}" y="{base-s*0.5}" width="{w*0.18}" height="{s*0.14}" fill="#cfe8ff" {K}/>'
            f'<rect x="{x+w*0.22}" y="{base-s*0.5}" width="{w*0.18}" height="{s*0.14}" fill="#cfe8ff" {K}/>')


def _school(x, base, s):
    w = s * 1.6
    win = "".join(f'<rect x="{x-w*0.42+i*w*0.22}" y="{base-s*0.62}" width="{w*0.13}" height="{s*0.16}" fill="#cfe8ff" {K}/>'
                  for i in range(4) if i != 99)
    return (f'<rect x="{x-w/2}" y="{base-s*0.8}" width="{w}" height="{s*0.8}" fill="#f2d27a" {K}/>'
            f'<polygon points="{x-w*0.56},{base-s*0.8} {x},{base-s*1.02} {x+w*0.56},{base-s*0.8}" fill="#c0392b" {K}/>'
            + win +
            f'<rect x="{x-w*0.09}" y="{base-s*0.34}" width="{w*0.18}" height="{s*0.34}" fill="#2f6fd1" {K}/>'
            f'<line x1="{x+w*0.4}" y1="{base-s*1.0}" x2="{x+w*0.4}" y2="{base-s*1.3}" stroke="{INK}" stroke-width="2.5"/>'
            f'<rect x="{x+w*0.4}" y="{base-s*1.3}" width="{s*0.22}" height="{s*0.13}" fill="#8a1538" {K}/>')


def _log(x, base, s):
    w, h = s * 1.5, s * 0.34
    return (f'<rect x="{x-w/2}" y="{base-h}" width="{w}" height="{h}" rx="{h/2}" fill="#a0622d" {K}/>'
            f'<ellipse cx="{x+w/2-h/2}" cy="{base-h/2}" rx="{h*0.32}" ry="{h*0.42}" fill="#e2b07a" {K}/>'
            f'<line x1="{x-w*0.35}" y1="{base-h*0.55}" x2="{x+w*0.1}" y2="{base-h*0.55}" stroke="#6b3d16" stroke-width="2"/>')


def _giraffe(x, base, s, col="#f2c300"):
    b = (f'<rect x="{x-s*0.22}" y="{base-s*0.42}" width="{s*0.06}" height="{s*0.42}" fill="{col}" {K}/>'
         f'<rect x="{x+s*0.14}" y="{base-s*0.42}" width="{s*0.06}" height="{s*0.42}" fill="{col}" {K}/>'
         f'<ellipse cx="{x}" cy="{base-s*0.46}" rx="{s*0.27}" ry="{s*0.12}" fill="{col}" {K}/>'
         f'<polygon points="{x+s*0.12},{base-s*0.5} {x+s*0.2},{base-s*0.92} {x+s*0.3},{base-s*0.9} {x+s*0.26},{base-s*0.48}" fill="{col}" {K}/>'
         f'<ellipse cx="{x+s*0.3}" cy="{base-s*0.93}" rx="{s*0.13}" ry="{s*0.07}" fill="{col}" {K}/>'
         f'<circle cx="{x+s*0.32}" cy="{base-s*0.95}" r="{s*0.015}" fill="{INK}"/>'
         f'<line x1="{x+s*0.24}" y1="{base-s*0.99}" x2="{x+s*0.23}" y2="{base-s*1.04}" stroke="{INK}" stroke-width="2"/>')
    for dx, dy in ((-0.12, 0.46), (0.05, 0.43), (0.19, 0.7), (0.21, 0.58), (-0.02, 0.5)):
        b += f'<circle cx="{x+s*dx}" cy="{base-s*dy}" r="{s*0.035}" fill="#a0622d"/>'
    return b


def _slide(x, base, s):
    return (f'<line x1="{x-s*0.45}" y1="{base}" x2="{x-s*0.45}" y2="{base-s*0.85}" stroke="#2f6fd1" stroke-width="5"/>'
            f'<line x1="{x-s*0.25}" y1="{base}" x2="{x-s*0.25}" y2="{base-s*0.85}" stroke="#2f6fd1" stroke-width="5"/>'
            + "".join(f'<line x1="{x-s*0.45}" y1="{base-s*f}" x2="{x-s*0.25}" y2="{base-s*f}" stroke="#2f6fd1" stroke-width="4"/>' for f in (0.2, 0.4, 0.6))
            + f'<rect x="{x-s*0.47}" y="{base-s*0.88}" width="{s*0.26}" height="{s*0.06}" fill="#2f6fd1"/>'
            f'<path d="M{x-s*0.22},{base-s*0.86} Q{x+s*0.1},{base-s*0.5} {x+s*0.5},{base-s*0.04}" fill="none" stroke="#e8524a" stroke-width="{s*0.08}" stroke-linecap="round"/>')


def _swing(x, base, s):
    return (f'<line x1="{x-s*0.45}" y1="{base}" x2="{x-s*0.3}" y2="{base-s*0.95}" stroke="#7b4bb7" stroke-width="5"/>'
            f'<line x1="{x+s*0.45}" y1="{base}" x2="{x+s*0.3}" y2="{base-s*0.95}" stroke="#7b4bb7" stroke-width="5"/>'
            f'<line x1="{x-s*0.34}" y1="{base-s*0.95}" x2="{x+s*0.34}" y2="{base-s*0.95}" stroke="#7b4bb7" stroke-width="6"/>'
            f'<line x1="{x-s*0.12}" y1="{base-s*0.95}" x2="{x-s*0.12}" y2="{base-s*0.32}" stroke="{INK}" stroke-width="2"/>'
            f'<line x1="{x+s*0.12}" y1="{base-s*0.95}" x2="{x+s*0.12}" y2="{base-s*0.32}" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{x-s*0.17}" y="{base-s*0.33}" width="{s*0.34}" height="{s*0.06}" fill="#f2c300" {K}/>')


def _bench(x, base, s):
    w = s * 1.4
    return (f'<rect x="{x-w/2}" y="{base-s*0.45}" width="{w}" height="{s*0.1}" fill="#b07a3a" {K}/>'
            f'<rect x="{x-w/2}" y="{base-s*0.75}" width="{w}" height="{s*0.1}" fill="#b07a3a" {K}/>'
            f'<rect x="{x-w*0.42}" y="{base-s*0.65}" width="{s*0.06}" height="{s*0.2}" fill="#b07a3a" {K}/>'
            f'<rect x="{x+w*0.38}" y="{base-s*0.65}" width="{s*0.06}" height="{s*0.2}" fill="#b07a3a" {K}/>'
            f'<rect x="{x-w*0.44}" y="{base-s*0.35}" width="{s*0.07}" height="{s*0.35}" fill="#555" {K}/>'
            f'<rect x="{x+w*0.39}" y="{base-s*0.35}" width="{s*0.07}" height="{s*0.35}" fill="#555" {K}/>')


def _bus(x, base, s):
    w = s * 1.9
    win = "".join(f'<rect x="{x-w*0.42+i*w*0.2}" y="{base-s*0.78}" width="{w*0.15}" height="{s*0.24}" rx="3" fill="#cfe8ff" {K}/>' for i in range(4))
    return (f'<rect x="{x-w/2}" y="{base-s*0.92}" width="{w}" height="{s*0.74}" rx="{s*0.1}" fill="#f2c300" {K}/>' + win +
            f'<rect x="{x+w*0.38}" y="{base-s*0.78}" width="{w*0.08}" height="{s*0.5}" fill="#cfe8ff" {K}/>'
            f'<circle cx="{x-w*0.28}" cy="{base-s*0.14}" r="{s*0.14}" fill="{INK}"/><circle cx="{x+w*0.28}" cy="{base-s*0.14}" r="{s*0.14}" fill="{INK}"/>'
            f'<circle cx="{x-w*0.28}" cy="{base-s*0.14}" r="{s*0.05}" fill="#ccc"/><circle cx="{x+w*0.28}" cy="{base-s*0.14}" r="{s*0.05}" fill="#ccc"/>')


def _table(x, base, s):
    w = s * 1.5
    return (f'<rect x="{x-w/2}" y="{base-s*0.62}" width="{w}" height="{s*0.1}" rx="3" fill="#b07a3a" {K}/>'
            f'<rect x="{x-w*0.44}" y="{base-s*0.52}" width="{s*0.08}" height="{s*0.52}" fill="#b07a3a" {K}/>'
            f'<rect x="{x+w*0.44-s*0.08}" y="{base-s*0.52}" width="{s*0.08}" height="{s*0.52}" fill="#b07a3a" {K}/>')


def _box(x, base, s, col="#d9a85b"):
    w = s * 0.9
    return (f'<rect x="{x-w/2}" y="{base-s*0.7}" width="{w}" height="{s*0.7}" fill="{col}" {K}/>'
            f'<polygon points="{x-w/2},{base-s*0.7} {x-w*0.38},{base-s*0.86} {x+w*0.62},{base-s*0.86} {x+w/2},{base-s*0.7}" fill="#e8c07a" {K}/>'
            f'<polygon points="{x+w/2},{base-s*0.7} {x+w*0.62},{base-s*0.86} {x+w*0.62},{base-s*0.16} {x+w/2},{base}" fill="#c08c45" {K}/>')


def _cup(x, base, s):
    return (f'<path d="M{x-s*0.3},{base-s*0.8} L{x+s*0.3},{base-s*0.8} L{x+s*0.24},{base} L{x-s*0.24},{base} Z" fill="#7cc4f0" {K}/>'
            f'<path d="M{x+s*0.28},{base-s*0.62} q{s*0.24},{s*0.08} {-s*0.04},{s*0.36}" fill="none" stroke="{INK}" stroke-width="3"/>')


def _flower_pot(x, base, s):
    return (f'<line x1="{x}" y1="{base-s*0.35}" x2="{x}" y2="{base-s*0.78}" stroke="#3f9b3a" stroke-width="4"/>'
            + pkpic("flower", x, base - s * 0.8, s * 0.42) +
            f'<path d="M{x-s*0.22},{base-s*0.36} L{x+s*0.22},{base-s*0.36} L{x+s*0.16},{base} L{x-s*0.16},{base} Z" fill="#c8693a" {K}/>')


def _sun(x, base, s):
    r = s * 0.3
    rays = "".join(f'<line x1="{x}" y1="{base-s/2-r*1.25}" x2="{x}" y2="{base-s/2-r*1.6}" stroke="#f2a900" stroke-width="4" transform="rotate({a} {x} {base-s/2})"/>' for a in range(0, 360, 45))
    return rays + f'<circle cx="{x}" cy="{base-s/2}" r="{r}" fill="#f2c300" {K}/>'


DRAW = {"tree": _tree, "house": _house, "school": _school, "log": _log, "giraffe": _giraffe, "slide": _slide, "swing": _swing,
        "bench": _bench, "bus": _bus, "table": _table, "box": _box, "cup": _cup, "pot": _flower_pot, "sun": _sun}


def thing(kind, x, base, s, col=None):
    _p = pictures.draw(kind, x, base - s / 2, s, col)        # a clearer picture from assets/pictures, if there is one
    if _p:
        return _p
    if kind in DRAW:
        return DRAW[kind](x, base, s) if col is None or kind not in ("house", "box", "giraffe") else DRAW[kind](x, base, s, col)
    return pkpic(kind, x, base - s / 2, s, col)


def scene(spec, W=360, H=230, mat=True, sky=False, write=False):
    """a scene on a grass mat. spec = [(kind, x, base, s) or (kind, x, base, s, col)], drawn in order (later = in front)."""
    b = f'<rect x="0" y="0" width="{W}" height="{H}" fill="#eef7ff"/>' if sky else ""
    if mat:
        b += f'<ellipse cx="{W/2}" cy="{H*0.74}" rx="{W/2-4}" ry="{H*0.24}" fill="{GRASS}" stroke="{GRASS2}" stroke-width="3"/>'
    for it in spec:
        b += thing(*it)
    return _w(svg._svg(W, H, b)) if write else svg._svg(W, H, b)


def scene_card(spec, W=360, H=230, label=None, mat=True, write=False):
    return frame(scene(spec, W, H, mat=mat), pad=8, label=label, write=write)


# ---------- shop shelf ----------
def shelf(rows, W=330, s=62, n=4):
    """a shop shelf: rows = picture kinds, top row first; n of each kind on its shelf."""
    rh = s + 22
    H = rh * len(rows) + 14
    b = f'<rect x="4" y="4" width="{W-8}" height="{H-8}" rx="8" fill="#e9f4f6" stroke="{INK}" stroke-width="2.6"/>'
    for r, kind in enumerate(rows):
        y = 8 + rh * (r + 1)
        b += f'<rect x="8" y="{y-8}" width="{W-16}" height="9" fill="#9aa3ad"/>'
        for i in range(n):
            b += pkpic(kind, 8 + (W - 16) * (i + 0.5) / n, y - 10 - s / 2, s)
    return svg._svg(W, H, b)


# ---------- block towers and models ----------
def tower(cols, s=56, outline=False):
    """a block tower; cols bottom block first. outline=True: empty blocks to color."""
    H = s * len(cols) + 8
    b = ""
    for i, c in enumerate(cols):
        y = H - 4 - s * (i + 1)
        b += f'<rect x="4" y="{y}" width="{s}" height="{s}" rx="4" fill="{"white" if outline else c}" stroke="{INK}" stroke-width="2.6"/>'
    return _w(svg._svg(s + 8, H, b)) if outline else svg._svg(s + 8, H, b)


def blocks_house(s=56, outline=False, cols=("#e8524a", "#2f6fd1", "#f2c300")):
    """a little model: 2 blocks side by side and a triangle roof on top."""
    W, H = 2 * s + 8, s * 2 + 8
    c1, c2, c3 = ("white",) * 3 if outline else cols
    b = (f'<rect x="4" y="{H-4-s}" width="{s}" height="{s}" rx="4" fill="{c1}" stroke="{INK}" stroke-width="2.6"/>'
         f'<rect x="{4+s}" y="{H-4-s}" width="{s}" height="{s}" rx="4" fill="{c2}" stroke="{INK}" stroke-width="2.6"/>'
         f'<polygon points="4,{H-4-s} {4+s},{4} {4+2*s},{H-4-s}" fill="{c3}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
    return _w(svg._svg(W, H, b)) if outline else svg._svg(W, H, b)


# ---------- side and top views ----------
def top_view(kind, s=110):
    """what a thing looks like from the top: cup and ball = circle, box = square."""
    b = ""
    c = s / 2
    if kind == "cup":
        b = f'<circle cx="{c}" cy="{c}" r="{s*0.38}" fill="#7cc4f0" {K}/><circle cx="{c}" cy="{c}" r="{s*0.3}" fill="#dff2ff" {K}/>'
    elif kind == "ball":
        b = f'<circle cx="{c}" cy="{c}" r="{s*0.38}" fill="{YEL}" {K}/>'
    elif kind == "box":
        b = f'<rect x="{s*0.14}" y="{s*0.14}" width="{s*0.72}" height="{s*0.72}" fill="#e8c07a" {K}/>'
    elif kind == "can":
        b = f'<circle cx="{c}" cy="{c}" r="{s*0.38}" fill="#bbb" {K}/><circle cx="{c}" cy="{c}" r="{s*0.3}" fill="#ddd" {K}/>'
    return svg._svg(s, s, b)


def side_view(kind, s=110):
    return svg._svg(s, s, thing(kind, s / 2, s - 6, s * 0.8))


def eye_marker(label, s=70, col=BLU):
    """a child's face looking (a 'you sit here' marker) with a word under it."""
    return caption(svg._svg(s, s, pkpic("child", s / 2, s / 2, s * 0.9)), label, fs=22)


def match2(lefts, rights, gap=90, vgap=22, write=True):
    """match with a line: picture svgs down the left, picture svgs down the right, a big dot beside each to join."""
    lw = max(_size(x)[0] for x in lefts); rw = max(_size(x)[0] for x in rights)
    rowh = max(_size(x)[1] for x in lefts + rights)
    n = max(len(lefts), len(rights))
    W = lw + rw + gap * 2 + 40
    H = n * rowh + (n - 1) * vgap + 8
    x0 = lw + 2 * gap + 40
    b = ""
    for i, sv in enumerate(lefts):
        y = 4 + i * (rowh + vgap); w, h = _size(sv)
        b += _place(sv, (lw - w) / 2, y + (rowh - h) / 2) + f'<circle cx="{lw+18}" cy="{y+rowh/2}" r="10" fill="{INK}"/>'
    for i, sv in enumerate(rights):
        y = 4 + i * (rowh + vgap); w, h = _size(sv)
        b += _place(sv, x0 + (rw - w) / 2, y + (rowh - h) / 2) + f'<circle cx="{x0-18}" cy="{y+rowh/2}" r="10" fill="{INK}"/>'
    return _w(svg._svg(W, H, b)) if write else svg._svg(W, H, b)
