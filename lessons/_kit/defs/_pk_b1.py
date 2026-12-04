"""Shared pictures and frames for the PK4 batch 1 lessons (WRM Reception Autumn Block 1 Steps 1 to 7 and Block 2 Steps 1 to 4):
match, sort and compare; compare size, mass and capacity; simple patterns.
Not a lesson (name starts with _). New picture kinds are added to the _pk_a picture set (MORE) so every _pk_a helper
(one, choose, line_of, balance, ...) can draw them."""
import math
import re
import svg
from defs._pk_a import (apart, pkpic, MORE, one, choose, frame, side, stack, caption, line_of, grid_of, scat, match, drawbox,
                        balance, container, towers, card, INK, BLU, HEAD, _F)
from defs._k_addition import RED, YEL, GRN, BRN, ORG, K
from defs._w07_k import _place, _size, _w

PNK, PUR = "#e85d9a", "#7b4bb7"
GREY = "#9aa3ad"
V = lambda s: f'<div class="vis">{s}</div>'


# ---------- new pictures, each centered at (cx, cy) inside about [-h, h] ----------
def _sock(cx, cy, h, col):
    c = col or RED
    return (f'<path d="M{cx-h*0.35},{cy-h*0.95} L{cx+h*0.2},{cy-h*0.95} L{cx+h*0.2},{cy+h*0.25} Q{cx+h*0.2},{cy+h*0.5} {cx+h*0.45},{cy+h*0.55} '
            f'L{cx+h*0.75},{cy+h*0.62} Q{cx+h*0.95},{cy+h*0.75} {cx+h*0.75},{cy+h*0.95} L{cx-h*0.05},{cy+h*0.95} Q{cx-h*0.35},{cy+h*0.9} {cx-h*0.35},{cy+h*0.5} Z" '
            f'fill="{c}" {K}/><rect x="{cx-h*0.35}" y="{cy-h*0.95}" width="{h*0.55}" height="{h*0.25}" fill="white" {K}/>')


def _leaf(cx, cy, h, col):
    c = col or GRN
    return (f'<path d="M{cx-h*0.9},{cy+h*0.5} Q{cx-h*0.6},{cy-h*0.8} {cx+h*0.85},{cy-h*0.6} Q{cx+h*0.6},{cy+h*0.8} {cx-h*0.9},{cy+h*0.5} Z" fill="{c}" {K}/>'
            f'<path d="M{cx-h*0.9},{cy+h*0.5} L{cx+h*0.6},{cy-h*0.45}" stroke="{INK}" stroke-width="1.6"/>')


def _maple(cx, cy, h, col):
    c = col or "#d9412b"
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        r = h * (0.95 if i % 2 == 0 else 0.42)
        pts.append(f"{cx+r*math.cos(a):.1f},{cy-h*0.1+r*math.sin(a):.1f}")
    return (f'<polygon points="{" ".join(pts)}" fill="{c}" {K} stroke-linejoin="round"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy+h*0.95}" stroke="{INK}" stroke-width="2.4"/>')


def _acorn(cx, cy, h, col):
    return (f'<ellipse cx="{cx}" cy="{cy+h*0.2}" rx="{h*0.48}" ry="{h*0.62}" fill="{col or "#c8782f"}" {K}/>'
            f'<path d="M{cx-h*0.62},{cy-h*0.2} Q{cx},{cy-h*0.85} {cx+h*0.62},{cy-h*0.2} Z" fill="#7a5230" {K}/>'
            f'<line x1="{cx}" y1="{cy-h*0.55}" x2="{cx+h*0.12}" y2="{cy-h*0.85}" stroke="{INK}" stroke-width="3"/>')


def _stone(cx, cy, h, col):
    return (f'<path d="M{cx-h*0.85},{cy+h*0.2} Q{cx-h*0.8},{cy-h*0.5} {cx-h*0.1},{cy-h*0.55} Q{cx+h*0.75},{cy-h*0.55} {cx+h*0.85},{cy+h*0.1} '
            f'Q{cx+h*0.8},{cy+h*0.55} {cx},{cy+h*0.55} Q{cx-h*0.85},{cy+h*0.6} {cx-h*0.85},{cy+h*0.2} Z" fill="{col or "#b8bcc2"}" {K}/>'
            f'<path d="M{cx-h*0.4},{cy-h*0.2} Q{cx-h*0.1},{cy-h*0.35} {cx+h*0.2},{cy-h*0.25}" fill="none" stroke="white" stroke-width="2.4"/>')


def _stick(cx, cy, h, col):
    c = col or BRN
    return (f'<line x1="{cx-h*0.95}" y1="{cy+h*0.35}" x2="{cx+h*0.95}" y2="{cy-h*0.35}" stroke="{INK}" stroke-width="{h*0.24}" stroke-linecap="round"/>'
            f'<line x1="{cx-h*0.95}" y1="{cy+h*0.35}" x2="{cx+h*0.95}" y2="{cy-h*0.35}" stroke="{c}" stroke-width="{h*0.17}" stroke-linecap="round"/>'
            f'<line x1="{cx+h*0.1}" y1="{cy-h*0.03}" x2="{cx+h*0.35}" y2="{cy-h*0.5}" stroke="{c}" stroke-width="{h*0.1}" stroke-linecap="round"/>')


def _juice(cx, cy, h, col):
    c = col or ORG
    return (f'<rect x="{cx-h*0.45}" y="{cy-h*0.65}" width="{h*0.9}" height="{h*1.6}" rx="4" fill="{c}" {K}/>'
            f'<circle cx="{cx}" cy="{cy+h*0.2}" r="{h*0.28}" fill="{RED}" {K}/>'
            f'<line x1="{cx+h*0.2}" y1="{cy-h*0.65}" x2="{cx+h*0.45}" y2="{cy-h*1.0}" stroke="{BLU}" stroke-width="{h*0.1}" stroke-linecap="round"/>')


def _spoon(cx, cy, h, col):
    c = col or "#c9ccd1"
    return (f'<ellipse cx="{cx}" cy="{cy-h*0.55}" rx="{h*0.3}" ry="{h*0.42}" fill="{c}" {K}/>'
            f'<rect x="{cx-h*0.08}" y="{cy-h*0.15}" width="{h*0.16}" height="{h*1.1}" rx="{h*0.08}" fill="{c}" {K}/>')


def _mug(cx, cy, h, col):
    c = col or RED
    return (f'<path d="M{cx+h*0.45},{cy-h*0.35} Q{cx+h*0.95},{cy-h*0.35} {cx+h*0.9},{cy+h*0.05} Q{cx+h*0.85},{cy+h*0.4} {cx+h*0.4},{cy+h*0.35}" fill="none" stroke="{INK}" stroke-width="{h*0.14}"/>'
            f'<path d="M{cx-h*0.65},{cy-h*0.7} L{cx+h*0.55},{cy-h*0.7} L{cx+h*0.45},{cy+h*0.8} L{cx-h*0.55},{cy+h*0.8} Z" fill="{c}" {K}/>')


def _key(cx, cy, h, col):
    c = col or "#f2c300"
    return (f'<circle cx="{cx-h*0.5}" cy="{cy}" r="{h*0.4}" fill="{c}" {K}/><circle cx="{cx-h*0.5}" cy="{cy}" r="{h*0.14}" fill="white" {K}/>'
            f'<rect x="{cx-h*0.12}" y="{cy-h*0.1}" width="{h*1.05}" height="{h*0.2}" fill="{c}" {K}/>'
            f'<rect x="{cx+h*0.55}" y="{cy+h*0.1}" width="{h*0.14}" height="{h*0.25}" fill="{c}" {K}/>'
            f'<rect x="{cx+h*0.75}" y="{cy+h*0.1}" width="{h*0.14}" height="{h*0.32}" fill="{c}" {K}/>')


def _bottle(cx, cy, h, col):
    c = col or "#bfe3f7"
    return (f'<path d="M{cx-h*0.12},{cy-h*0.95} L{cx+h*0.12},{cy-h*0.95} L{cx+h*0.12},{cy-h*0.7} Q{cx+h*0.42},{cy-h*0.6} {cx+h*0.42},{cy-h*0.3} '
            f'L{cx+h*0.42},{cy+h*0.9} Q{cx+h*0.42},{cy+h*0.98} {cx+h*0.34},{cy+h*0.98} L{cx-h*0.34},{cy+h*0.98} Q{cx-h*0.42},{cy+h*0.98} {cx-h*0.42},{cy+h*0.9} '
            f'L{cx-h*0.42},{cy-h*0.3} Q{cx-h*0.42},{cy-h*0.6} {cx-h*0.12},{cy-h*0.7} Z" fill="{c}" {K}/>'
            f'<rect x="{cx-h*0.14}" y="{cy-h*1.0}" width="{h*0.28}" height="{h*0.14}" fill="{BLU}" {K}/>'
            f'<rect x="{cx-h*0.42}" y="{cy}" width="{h*0.84}" height="{h*0.35}" fill="white" {K}/>')


def _letter(cx, cy, h, col):
    c = col or "#fbeed0"
    return (f'<rect x="{cx-h*0.9}" y="{cy-h*0.55}" width="{h*1.8}" height="{h*1.1}" fill="{c}" {K}/>'
            f'<path d="M{cx-h*0.9},{cy-h*0.55} L{cx},{cy+h*0.1} L{cx+h*0.9},{cy-h*0.55}" fill="none" stroke="{INK}" stroke-width="2"/>')


def _suitcase(cx, cy, h, col):
    c = col or "#c98b4a"
    return (f'<rect x="{cx-h*0.25}" y="{cy-h*0.8}" width="{h*0.5}" height="{h*0.3}" rx="{h*0.08}" fill="none" stroke="{INK}" stroke-width="{h*0.1}"/>'
            f'<rect x="{cx-h*0.95}" y="{cy-h*0.55}" width="{h*1.9}" height="{h*1.4}" rx="{h*0.15}" fill="{c}" {K}/>'
            f'<line x1="{cx-h*0.5}" y1="{cy-h*0.55}" x2="{cx-h*0.5}" y2="{cy+h*0.85}" stroke="{INK}" stroke-width="2"/>'
            f'<line x1="{cx+h*0.5}" y1="{cy-h*0.55}" x2="{cx+h*0.5}" y2="{cy+h*0.85}" stroke="{INK}" stroke-width="2"/>')


def _book(cx, cy, h, col):
    c = col or BLU
    return (f'<rect x="{cx-h*0.75}" y="{cy-h*0.9}" width="{h*1.5}" height="{h*1.8}" rx="4" fill="{c}" {K}/>'
            f'<rect x="{cx-h*0.75}" y="{cy-h*0.9}" width="{h*0.25}" height="{h*1.8}" fill="#1d4f9e" {K}/>'
            f'<rect x="{cx-h*0.25}" y="{cy-h*0.5}" width="{h*0.8}" height="{h*0.4}" fill="white" {K}/>')


def _box(cx, cy, h, col):
    """a closed cardboard box (3D look)."""
    c = col or "#f6c86b"
    d = h * 0.3
    return (f'<rect x="{cx-h*0.9}" y="{cy-h*0.6}" width="{h*1.5}" height="{h*1.5}" fill="{c}" {K}/>'
            f'<polygon points="{cx-h*0.9},{cy-h*0.6} {cx-h*0.9+d},{cy-h*0.6-d} {cx+h*0.6+d},{cy-h*0.6-d} {cx+h*0.6},{cy-h*0.6}" fill="#fde2a5" {K}/>'
            f'<polygon points="{cx+h*0.6},{cy-h*0.6} {cx+h*0.6+d},{cy-h*0.6-d} {cx+h*0.6+d},{cy+h*0.9-d} {cx+h*0.6},{cy+h*0.9}" fill="#d9a85b" {K}/>')


def _gift(cx, cy, h, col):
    return (_box(cx, cy, h, col or "#f2c300") +
            f'<rect x="{cx-h*0.25}" y="{cy-h*0.6}" width="{h*0.2}" height="{h*1.5}" fill="{RED}"/>'
            f'<path d="M{cx-h*0.15},{cy-h*0.75} q{-h*0.4},{-h*0.4} {-h*0.3},0 z M{cx-h*0.15},{cy-h*0.75} q{h*0.4},{-h*0.4} {h*0.3},0 z" fill="{RED}" {K}/>')


def _melon(cx, cy, h, col):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{h*0.95}" ry="{h*0.75}" fill="#3f9b3a" {K}/>' +
            "".join(f'<path d="M{cx+dx*h},{cy-h*0.72} Q{cx+dx*h*1.35},{cy} {cx+dx*h},{cy+h*0.72}" fill="none" stroke="#1f6b1f" stroke-width="3"/>'
                    for dx in (-0.45, 0, 0.45)))


def _shirt(cx, cy, h, col, pat=None):
    """a T-shirt; pat = 'spotty' | 'stripy' | 'check' | 'star' | None (plain)."""
    c = col or "#9ecbe8"
    path = (f'M{cx-h*0.35},{cy-h*0.85} Q{cx},{cy-h*0.6} {cx+h*0.35},{cy-h*0.85} L{cx+h*0.95},{cy-h*0.5} L{cx+h*0.75},{cy-h*0.1} '
            f'L{cx+h*0.55},{cy-h*0.25} L{cx+h*0.55},{cy+h*0.9} L{cx-h*0.55},{cy+h*0.9} L{cx-h*0.55},{cy-h*0.25} L{cx-h*0.75},{cy-h*0.1} L{cx-h*0.95},{cy-h*0.5} Z')
    cid = f"sh{int(cx)}{int(cy)}{int(h)}{pat or ''}"
    inner = _pattern_fill(pat, cx - h, cy - h, 2 * h, 2 * h, h * 0.22) if pat else ""
    return (f'<clipPath id="{cid}"><path d="{path}"/></clipPath><path d="{path}" fill="{c}"/>'
            f'<g clip-path="url(#{cid})">{inner}</g><path d="{path}" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')


def _star5(cx, cy, r, col):
    pts = " ".join(f'{cx + (r if i % 2 == 0 else r*0.45) * math.sin(i*math.pi/5):.1f},{cy - (r if i % 2 == 0 else r*0.45) * math.cos(i*math.pi/5):.1f}'
                   for i in range(10))
    return f'<polygon points="{pts}" fill="{col}" stroke="{INK}" stroke-width="1.2"/>'


def _pattern_fill(pat, x, y, w, h, u):
    """pattern marks filling the rectangle (x, y, w, h); u = unit size."""
    out = ""
    if pat == "spotty":
        for j in range(int(h / (2.2 * u)) + 2):
            for i in range(int(w / (2.2 * u)) + 2):
                out += f'<circle cx="{x+i*2.2*u+(j%2)*1.1*u:.1f}" cy="{y+j*2.2*u:.1f}" r="{u*0.5:.1f}" fill="{INK}"/>'
    elif pat == "stripy":
        for i in range(int(w / (2 * u)) + 2):
            out += f'<rect x="{x+i*2*u:.1f}" y="{y}" width="{u:.1f}" height="{h}" fill="{RED}"/>'
    elif pat == "check":
        for i in range(int(w / (2 * u)) + 2):
            out += f'<rect x="{x+i*2*u:.1f}" y="{y}" width="{u:.1f}" height="{h}" fill="{YEL}" opacity="0.8"/>'
        for j in range(int(h / (2 * u)) + 2):
            out += f'<rect x="{x}" y="{y+j*2*u:.1f}" width="{w}" height="{u:.1f}" fill="{YEL}" opacity="0.8"/>'
    elif pat == "star":
        cols = [RED, PUR, BLU, "#20a39e"]
        for j in range(int(h / (2.6 * u)) + 2):
            for i in range(int(w / (2.6 * u)) + 2):
                out += _star5(x + i * 2.6 * u + (j % 2) * 1.3 * u, y + j * 2.6 * u, u * 0.85, cols[(i + j) % 4])
    elif pat == "flower":
        for j in range(int(h / (2.6 * u)) + 2):
            for i in range(int(w / (2.6 * u)) + 2):
                out += pkpic("flower", x + i * 2.6 * u + (j % 2) * 1.3 * u, y + j * 2.6 * u, u * 1.8, "white")
    return out


def _btn(shape, holes, cx, cy, h, col):
    """a button: shape round | square | heart | star, with 2 or 4 holes."""
    c = col or RED
    if shape == "square":
        b = f'<rect x="{cx-h*0.78}" y="{cy-h*0.78}" width="{h*1.56}" height="{h*1.56}" rx="{h*0.2}" fill="{c}" {K}/>'
    elif shape == "heart":
        b = (f'<path d="M{cx},{cy+h*0.85} C{cx-h*1.3},{cy-h*0.05} {cx-h*0.6},{cy-h*1.05} {cx},{cy-h*0.4} '
             f'C{cx+h*0.6},{cy-h*1.05} {cx+h*1.3},{cy-h*0.05} {cx},{cy+h*0.85} Z" fill="{c}" {K}/>')
    elif shape == "star":
        b = _star5(cx, cy, h * 0.98, c).replace('stroke-width="1.2"', 'stroke-width="2.2"')
    else:
        b = f'<circle cx="{cx}" cy="{cy}" r="{h*0.82}" fill="{c}" {K}/><circle cx="{cx}" cy="{cy}" r="{h*0.6}" fill="none" stroke="{INK}" stroke-width="1.2" opacity="0.5"/>'
    pts = [(-0.2, 0), (0.2, 0)] if holes == 2 else [(-0.2, -0.2), (0.2, -0.2), (-0.2, 0.2), (0.2, 0.2)]
    if shape == "heart": pts = [(x, y - 0.05) for x, y in pts]
    # picture fixes (4 Dec): bigger holes with a firm edge, so "2 holes" and "4 holes" can be counted on paper
    return b + "".join(f'<circle cx="{cx+dx*h:.1f}" cy="{cy+dy*h:.1f}" r="{h*0.13:.1f}" fill="white" stroke="{INK}" stroke-width="1.8"/>' for dx, dy in pts)


def _shadow(kind):
    """the same picture as a dark shadow (silhouette)."""
    def f(cx, cy, h, col):
        s = pkpic(kind, cx, cy, h * 2)
        s = re.sub(r'fill="(?!none)[^"]*"', 'fill="#3b3f45"', s)
        return re.sub(r'stroke="(?!none)[^"]*"', 'stroke="#3b3f45"', s)
    return f


NEW = {"sock": _sock, "leaf": _leaf, "maple": _maple, "acorn": _acorn, "stone": _stone, "stick": _stick, "juice": _juice,
       "spoon": _spoon, "mug": _mug, "key": _key, "bottle": _bottle, "letter": _letter, "suitcase": _suitcase, "book": _book,
       "box": _box, "gift": _gift, "melon": _melon,
       "shirt": lambda cx, cy, h, c: _shirt(cx, cy, h, c)}
for _p in ("spotty", "stripy", "check", "star", "flower"):
    NEW["shirt_" + _p] = (lambda p: lambda cx, cy, h, c: _shirt(cx, cy, h, c, p))(_p)
for _s in ("round", "square", "heart", "star"):
    for _n in (2, 4):
        NEW[f"btn_{_s}{_n}"] = (lambda s, n: lambda cx, cy, h, c: _btn(s, n, cx, cy, h, c))(_s, _n)
for _k in list(NEW):
    MORE.setdefault(_k, NEW[_k])
for _k in ("mug", "teddy", "ball", "apple", "pear", "duck", "fish", "cat", "car", "pencil", "frog", "sheep", "cow", "camel", "bird", "dog"):
    MORE.setdefault("shadow_" + _k, _shadow(_k))


# ---------- frames ----------
def target(kind, s=110, col=None):
    """the object to match, on a yellow card."""
    return frame(one(kind, s, col), pad=10, fill="#fff7d6", stroke="#c9a400")


def find_row(tkind, kinds, s=80, ts=100, tcol=None, cols=None):
    """a target object on top, a row of boxed objects below (circle the one that matches)."""
    return _w(stack(target(tkind, ts, tcol), choose(kinds, s=s, col=cols, write=False), gap=26))


def find_side(tkind, kinds, s=84, ts=96, tcol=None, cols=None):
    """the target on the left, the boxed choices on the right (short, for the check row).
    The choices sit together on a grey tray behind a dashed divider, so the yellow target is never read as a 4th
    choice (Tim, 27 Nov: "Identify a set" Check B)."""
    return apart(target(tkind, ts, tcol), choose(kinds, s=s, col=cols, write=False))


def shadow(kind, s=90):
    return one("shadow_" + kind, s)


def lunchbox(items, W=300, H=170, s=64, gap=None, col="#8cc63f", blank=0):
    """an open lunch box seen from the front with items standing in it; blank = dashed empty spots."""
    n = len(items) + blank
    gap = gap if gap is not None else (W - 40 - n * s) / max(n - 1, 1)
    body = ""
    x0 = 20 + s / 2
    cy = H * 0.58 - s / 2
    for i, k in enumerate(list(items) + [None] * blank):
        cx = x0 + i * (s + gap)
        if k:
            body += pkpic(k, cx, cy, s)
        else:
            body += f'<circle cx="{cx}" cy="{cy}" r="{s/2}" fill="white" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 6"/>'
    body += (f'<path d="M4,{H*0.5} L{W-4},{H*0.5} L{W-22},{H-4} L22,{H-4} Z" fill="{col}" stroke="{INK}" stroke-width="2.8"/>'
             f'<line x1="10" y1="{H*0.6}" x2="{W-10}" y2="{H*0.6}" stroke="#5d8f22" stroke-width="3"/>')
    return svg._svg(W, H, body)


def hoop(items=(), w=260, h=150, s=56, label=None, col="#2e8b3a"):
    """a hoop on the floor (seen from above) with pictures inside; label = a picture kind on a card above it."""
    top = 116 if label else 0
    body = f'<ellipse cx="{w/2+4}" cy="{top+h/2+4}" rx="{w/2}" ry="{h/2}" fill="white" stroke="{col}" stroke-width="8"/>'
    if label:
        body += (f'<rect x="{w/2+4-52}" y="4" width="104" height="104" rx="12" fill="#fde2ef" stroke="{INK}" stroke-width="2.4"/>' + pkpic(label, w / 2 + 4, 56, 80))
    n = len(items)
    if n:
        per = min(n, 3 if n > 4 else n)
        rows = (n + per - 1) // per
        for i, k in enumerate(items):
            r, c = divmod(i, per)
            inrow = min(per, n - r * per)
            cx = w / 2 + 4 + (c - (inrow - 1) / 2) * (s + 12)
            cy = top + h / 2 + 4 + (r - (rows - 1) / 2) * (s + 6)
            col_ = None
            if isinstance(k, tuple): k, col_ = k
            body += pkpic(k, cx, cy, s, col_)
    return svg._svg(w + 8, top + h + 8, body)


def row(kinds, s=70, gap=20, cols=None):
    """pictures in a line; kinds may be (kind, color) pairs."""
    body = ""
    for i, k in enumerate(kinds):
        c = None
        if isinstance(k, tuple): k, c = k
        if cols: c = cols[i]
        body += pkpic(k, 4 + s / 2 + i * (s + gap), 4 + s / 2, s, c)
    return svg._svg(8 + len(kinds) * (s + gap) - gap, s + 8, body)


def mixed(kinds, w=440, h=230, s=64, seed=5):
    """a muddle of pictures spread out, none touching; kinds may be (kind, color) pairs."""
    import random
    rnd = random.Random(seed)
    for _ in range(3000):
        pts = []
        for _ in kinds:
            for _ in range(400):
                x, y = rnd.uniform(s * 0.6 + 4, w - s * 0.6 - 4), rnd.uniform(s * 0.6 + 4, h - s * 0.6 - 4)
                if all((x - a) ** 2 + (y - b) ** 2 > (s * 1.3) ** 2 for a, b in pts):
                    pts.append((x, y)); break
        if len(pts) == len(kinds): break
    body = ""
    for (x, y), k in zip(pts, kinds):
        c = None
        if isinstance(k, tuple): k, c = k
        body += pkpic(k, x, y, s, c)
    return svg._svg(w, h, body)


def two_sets(a, b, s=60, gap=14, per=3, line=True):
    """two sets side by side with a dashed line between (compare amounts). a, b = (kind, n) or (kind, n, col)."""
    def grp(t):
        k, n = t[0], t[1]
        c = t[2] if len(t) > 2 else None
        return grid_of(k, n, per=per, s=s, gap=gap, col=c)
    A, B = frame(grp(a), pad=14), frame(grp(b), pad=14)
    return side(A, B, gap=50)


def lined(a, b, s=60, gap=20):
    """two sets lined up, one row above the other, to match one to one. a, b = (kind, n[, col])."""
    n = max(a[1], b[1])
    body = ""
    for r, t in enumerate((a, b)):
        k, m = t[0], t[1]
        c = t[2] if len(t) > 2 else None
        for i in range(m):
            body += pkpic(k, 4 + s / 2 + i * (s + gap), 4 + s / 2 + r * (s + 30), s, c)
    return svg._svg(8 + n * (s + gap) - gap, 2 * s + 38, body)


def swatch(pat, w=150, h=110, bg=None):
    """a square of fabric with a pattern."""
    u = {"spotty": 11, "stripy": 12, "check": 12, "star": 13, "flower": 13}[pat]
    bgc = bg or {"spotty": "#f4f4f4", "stripy": "#fff6e6", "check": "white", "star": "#fbe27a", "flower": "#5b6470"}[pat]
    cid = f"sw{pat}{w}{h}"
    return svg._svg(w + 8, h + 8, f'<clipPath id="{cid}"><rect x="4" y="4" width="{w}" height="{h}" rx="8"/></clipPath>'
                                  f'<rect x="4" y="4" width="{w}" height="{h}" rx="8" fill="{bgc}"/>'
                                  f'<g clip-path="url(#{cid})">{_pattern_fill(pat, 4, 4, w, h, u)}</g>'
                                  f'<rect x="4" y="4" width="{w}" height="{h}" rx="8" fill="none" stroke="{INK}" stroke-width="2.6"/>')


def scarf(pat=None, w=360, h=90, stripes_done=0):
    """a long scarf; pat fills it; stripes_done = first stripes drawn and dashed guides for the rest (to finish)."""
    cid = f"sc{pat}{w}{stripes_done}"
    inner = _pattern_fill(pat, 4, 4, w, h, 14) if pat else ""
    guides = ""
    if stripes_done:
        u = 40
        n = max(stripes_done + 1, int((w + u) / (2 * u)))          # only whole stripes (picture fixes, Dec: no cut-off last slot)
        m = (w - (2 * n - 1) * u) / 2                                 # centered, so the white edges match the white gaps
        for i in range(n):
            x = 4 + m + i * 2 * u
            if i < stripes_done:
                guides += f'<rect x="{x}" y="4" width="{u}" height="{h}" fill="{RED}"/>'
            else:
                guides += f'<rect x="{x}" y="4" width="{u}" height="{h}" fill="#eef0f3" stroke="{GREY}" stroke-width="2.5" stroke-dasharray="6 5"/>'
    fr = "".join(f'<line x1="{x}" y1="{h+4}" x2="{x}" y2="{h+22}" stroke="{INK}" stroke-width="3"/>' for x in range(14, w, 18))
    out = svg._svg(w + 8, h + 26, f'<clipPath id="{cid}"><rect x="4" y="4" width="{w}" height="{h}" rx="10"/></clipPath>'
                                  f'<rect x="4" y="4" width="{w}" height="{h}" rx="10" fill="white"/><g clip-path="url(#{cid})">{inner}{guides}</g>'
                                  f'<rect x="4" y="4" width="{w}" height="{h}" rx="10" fill="none" stroke="{INK}" stroke-width="2.8"/>{fr}')
    return _w(out) if stripes_done or not pat else out


def tower(n, s=40, col=None):
    """one cube tower of n cubes."""
    c = col or BLU
    return svg._svg(s + 8, n * s + 8, "".join(f'<rect x="4" y="{4+j*s}" width="{s}" height="{s}" fill="{c}" {K}/>' for j in range(n)))


def ribbon(L, col=RED, h=26):
    return svg._svg(L + 8, h + 8, f'<rect x="4" y="4" width="{L}" height="{h}" rx="6" fill="{col}" {K}/>')


def bal(left, right, heavy="left", s=96, empty=None):
    """a balance (heavier side down); empty='left'|'right' leaves that pan empty with a dashed space to draw."""
    if not empty:
        return balance(left, right, heavy=heavy, s=s)
    k = "ring"
    out = balance(left if empty != "left" else k, right if empty != "right" else k, heavy=heavy, s=s)
    return _w(out.replace(f'fill="white" stroke="{INK}" stroke-width="2.6"/>', f'fill="white" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 6"/>', 1))


def boxes_sizes(s=1.0):
    """3 boxes: small, long and tall (what fits inside?)."""
    def bx(w, h, col="#f6c86b"):
        d = 14
        return svg._svg(w + d + 8, h + d + 8,
                        f'<rect x="4" y="{4+d}" width="{w}" height="{h}" fill="{col}" {K}/>'
                        f'<polygon points="4,{4+d} {4+d},4 {4+w+d},4 {4+w},{4+d}" fill="#fde2a5" {K}/>'
                        f'<polygon points="{4+w},{4+d} {4+w+d},4 {4+w+d},{4+h} {4+w},{4+h+d}" fill="#d9a85b" {K}/>')
    return bx, side(bx(60 * s, 55 * s), bx(150 * s, 55 * s), bx(95 * s, 150 * s), gap=30, valign="bottom")


def bigsmall(kind, big=130, small=60, gap=40, order="bs", col=None):
    """the same picture big and small, standing on one line."""
    a, b = one(kind, big, col), one(kind, small, col)
    return side(*((a, b) if order == "bs" else (b, a)), gap=gap, valign="bottom")


def lines_note():
    return "Children draw a line from each dot to the matching dot."


def btns(spec, s=70, gap=18):
    """a row of buttons; spec = [(shape+holes, color, size factor)]."""
    body, x = "", 4
    H = s * max(f for _, _, f in spec)
    for k, c, f in spec:
        w = s * f
        body += pkpic("btn_" + k, x + w / 2, 4 + H - w / 2, w, c)
        x += w + gap
    return svg._svg(x - gap + 4, H + 8, body)


def btngrid(spec, per=3, s=92, gap=30):
    """buttons in rows of `per` (bigger and squarer than one long row)."""
    rows = [spec[i:i + per] for i in range(0, len(spec), per)]
    return stack(*[btns(r, s=s, gap=gap) for r in rows], gap=gap)


def choose_grid(kinds, per=2, s=80, gap=22, cols=None, write=True):
    """boxed pictures in rows of `per` (squarer than one long row)."""
    cols = cols or [None] * len(kinds)
    rows = [side(*[frame(one(k, s, c), pad=8) for k, c in zip(kinds[i:i + per], cols[i:i + per])], gap=gap) for i in range(0, len(kinds), per)]
    out = stack(*rows, gap=gap)
    return _w(out) if write else out


# ---------- picture fixes (4 Dec): heavier and lighter by hand ----------
SKIN = ("#f2c9a0", "#c68a5a", "#8d5a3b")          # light, brown, dark brown (mixed, as the hands set)


def _applebucket(cx, cy, h, col):
    """a bucket of apples (the apples show over the rim, so it reads as full and heavy)."""
    app = "".join(f'<circle cx="{cx+dx*h}" cy="{cy-h*0.55}" r="{h*0.24}" fill="{RED}" {K}/>'
                  f'<line x1="{cx+dx*h}" y1="{cy-h*0.78}" x2="{cx+dx*h+h*0.05}" y2="{cy-h*0.9}" stroke="#6b3f17" stroke-width="2"/>'
                  for dx in (-0.36, 0.0, 0.36))
    return (f'<path d="M{cx-h*0.6},{cy-h*0.45} Q{cx},{cy-h*1.15} {cx+h*0.6},{cy-h*0.45}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
            + app +
            f'<path d="M{cx-h*0.7},{cy-h*0.45} L{cx+h*0.7},{cy-h*0.45} L{cx+h*0.55},{cy+h*0.85} L{cx-h*0.55},{cy+h*0.85} Z" fill="{col or "#9aa3ad"}" {K}/>')


MORE["applebucket"] = _applebucket


def held(left, right, heavy="left", s=110, skin=0, shirt=None):
    """a child holding one object in each hand, arms out (a human balance): the heavier object pulls its hand down.
    The objects hang from the child's hands, so the child is never read as a third choice (Tim, 4 Dec)."""
    W = s * 4.2
    cx = W / 2
    top = 8
    hr = s * 0.32                                   # head radius
    hy = top + hr
    sy = hy + hr + s * 0.12                         # shoulders
    drop = s * 0.42
    ly = sy + (drop if heavy == "left" else -s * 0.05)
    ry = sy + (drop if heavy == "right" else -s * 0.05)
    lx, rx = cx - s * 1.25, cx + s * 1.25
    sk = SKIN[skin % 3]
    sh = shirt or "#2f6fd1"
    body = (f'<line x1="{cx-s*0.3}" y1="{sy+8}" x2="{lx}" y2="{ly}" stroke="{INK}" stroke-width="{s*0.16+3}" stroke-linecap="round"/>'
            f'<line x1="{cx-s*0.3}" y1="{sy+8}" x2="{lx}" y2="{ly}" stroke="{sk}" stroke-width="{s*0.16}" stroke-linecap="round"/>'
            f'<line x1="{cx+s*0.3}" y1="{sy+8}" x2="{rx}" y2="{ry}" stroke="{INK}" stroke-width="{s*0.16+3}" stroke-linecap="round"/>'
            f'<line x1="{cx+s*0.3}" y1="{sy+8}" x2="{rx}" y2="{ry}" stroke="{sk}" stroke-width="{s*0.16}" stroke-linecap="round"/>'
            f'<rect x="{cx-s*0.22}" y="{sy+s*0.9}" width="{s*0.16}" height="{s*0.55}" fill="#3b3f46" {K}/>'
            f'<rect x="{cx+s*0.06}" y="{sy+s*0.9}" width="{s*0.16}" height="{s*0.55}" fill="#3b3f46" {K}/>'
            f'<path d="M{cx-s*0.36},{sy} L{cx+s*0.36},{sy} L{cx+s*0.3},{sy+s*0.95} L{cx-s*0.3},{sy+s*0.95} Z" fill="{sh}" {K}/>'
            f'<circle cx="{cx}" cy="{hy}" r="{hr}" fill="{sk}" {K}/>'
            f'<path d="M{cx-hr},{hy-hr*0.1} Q{cx-hr*0.9},{hy-hr*1.25} {cx},{hy-hr} Q{cx+hr*0.9},{hy-hr*1.25} {cx+hr},{hy-hr*0.1} '
            f'Q{cx+hr*0.6},{hy-hr*0.6} {cx},{hy-hr*0.62} Q{cx-hr*0.6},{hy-hr*0.6} {cx-hr},{hy-hr*0.1} Z" fill="#2a1d14"/>'
            f'<circle cx="{cx-hr*0.36}" cy="{hy+hr*0.05}" r="{hr*0.1}" fill="{INK}"/>'
            f'<circle cx="{cx+hr*0.36}" cy="{hy+hr*0.05}" r="{hr*0.1}" fill="{INK}"/>'
            f'<path d="M{cx-hr*0.35},{hy+hr*0.45} Q{cx},{hy+hr*0.7} {cx+hr*0.35},{hy+hr*0.45}" fill="none" stroke="{INK}" stroke-width="2"/>')
    # the objects: each one hangs under (and covers) the hand that holds it
    for x, y, k in ((lx, ly, left), (rx, ry, right)):
        body += pkpic(k, x, y + s * 0.42, s * 0.95)
    # a down arrow beside the heavier hand
    ax = (lx - s * 0.72) if heavy == "left" else (rx + s * 0.72)
    ay = (ly if heavy == "left" else ry) + s * 0.05
    body += (f'<line x1="{ax}" y1="{ay}" x2="{ax}" y2="{ay+s*0.55}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>'
             f'<polygon points="{ax-11},{ay+s*0.5} {ax+11},{ay+s*0.5} {ax},{ay+s*0.72}" fill="{RED}"/>')
    H = max(ly, ry) + s * 0.95 + 8
    H = max(H, sy + s * 1.5 + 6)
    return svg._svg(W, H, body)
