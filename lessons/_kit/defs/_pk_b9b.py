"""Shared drawings for the PK4 (WRM Reception) pattern lessons of batch 9: Summer Block 5 Steps 1 to 3
(Identify units of repeating patterns, Create own pattern rules, Explore own pattern rules).
Not a lesson (name starts with _). Big, simple pictures for 4-year-olds (SPED / ELL): a pattern line, the same line
with each repeat in its own box (pulled out), empty repeat boxes to color or draw in, a pattern round a plate,
jewels, diamond tiles, a drum and a bell, and a hand puppet with a speech bubble."""
import math
import svg
from lessons import _gd  # noqa: F401
from defs._w07_k import _w
from defs import _pk_b1  # noqa: F401  (registers acorn, stone, leaf ... in the _pk_a picture set)
from defs._pk_a import MORE, INK, BLU, _F
from defs._pk_b2 import (apic, flat, side, stack, frame, choose, V, train, beads, cards, tray, guide, attach,  # noqa: F401
                         RED, YEL, GRN, BRN, ORG, PUR, PNK, K, DASHB)

BLUE = "#2f6fd1"
LOOP = "#3f9b3a"
W0 = "#fefefe"   # near-white: empty boxes to color are not read as a number track by the sheet layout
DASH9 = f'fill="{W0}" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"'


# ---------- new picture kinds ----------
def _jewel(cx, cy, h, col):
    c = col or PUR
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{h*0.85}" ry="{h*0.62}" fill="{c}" {K}/>'
            f'<ellipse cx="{cx-h*0.25}" cy="{cy-h*0.22}" rx="{h*0.25}" ry="{h*0.13}" fill="white" opacity="0.7"/>')


def _diamond(cx, cy, h, col):
    c = col or GRN
    return f'<polygon points="{cx},{cy-h*0.8} {cx+h*0.9},{cy} {cx},{cy+h*0.8} {cx-h*0.9},{cy}" fill="{c}" {K}/>'


def _drum(cx, cy, h, col):
    c = col or RED
    return (f'<rect x="{cx-h*0.8}" y="{cy-h*0.45}" width="{h*1.6}" height="{h*0.95}" fill="{c}" {K}/>'
            f'<ellipse cx="{cx}" cy="{cy-h*0.45}" rx="{h*0.8}" ry="{h*0.25}" fill="#f6ead2" {K}/>'
            f'<path d="M{cx-h*0.8},{cy+h*0.5} L{cx-h*0.4},{cy-h*0.2} L{cx},{cy+h*0.5} L{cx+h*0.4},{cy-h*0.2} L{cx+h*0.8},{cy+h*0.5}" fill="none" stroke="#f6ead2" stroke-width="2.4"/>'
            f'<line x1="{cx+h*0.2}" y1="{cy-h*0.55}" x2="{cx+h*0.85}" y2="{cy-h*1.0}" stroke="{BRN}" stroke-width="4" stroke-linecap="round"/>')


def _bell(cx, cy, h, col):
    c = col or "#f2c300"
    return (f'<path d="M{cx-h*0.75},{cy+h*0.5} Q{cx-h*0.6},{cy+h*0.25} {cx-h*0.55},{cy-h*0.2} Q{cx-h*0.5},{cy-h*0.8} {cx},{cy-h*0.8} '
            f'Q{cx+h*0.5},{cy-h*0.8} {cx+h*0.55},{cy-h*0.2} Q{cx+h*0.6},{cy+h*0.25} {cx+h*0.75},{cy+h*0.5} Z" fill="{c}" {K}/>'
            f'<circle cx="{cx}" cy="{cy+h*0.62}" r="{h*0.15}" fill="{INK}"/>'
            f'<rect x="{cx-h*0.1}" y="{cy-h*1.0}" width="{h*0.2}" height="{h*0.22}" fill="{INK}"/>')


def _cup(cx, cy, h, col):
    c = col or "#7cc4f0"
    return (f'<path d="M{cx-h*0.6},{cy-h*0.6} L{cx+h*0.6},{cy-h*0.6} L{cx+h*0.45},{cy+h*0.7} L{cx-h*0.45},{cy+h*0.7} Z" fill="{c}" {K}/>'
            f'<path d="M{cx+h*0.55},{cy-h*0.3} Q{cx+h*1.0},{cy-h*0.2} {cx+h*0.5},{cy+h*0.3}" fill="none" stroke="{INK}" stroke-width="2.6"/>')


def _palm(cx, cy, h, col):
    lv = "".join(f'<path d="M{cx},{cy-h*0.45} Q{cx+math.cos(a)*h*0.5},{cy-h*0.45+math.sin(a)*h*0.5-h*0.2} {cx+math.cos(a)*h*0.85},{cy-h*0.45+math.sin(a)*h*0.6}" '
                 f'fill="none" stroke="#3f9b3a" stroke-width="{h*0.16}" stroke-linecap="round"/>' for a in (-2.8, -2.2, -1.57, -0.95, -0.35))
    return (f'<path d="M{cx-h*0.12},{cy+h*0.95} Q{cx-h*0.05},{cy+h*0.2} {cx},{cy-h*0.45}" fill="none" stroke="{BRN}" stroke-width="{h*0.22}" stroke-linecap="round"/>' + lv)


for _k, _f in {"jewel": _jewel, "diamond": _diamond, "drum": _drum, "bell": _bell, "cup9": _cup, "palm": _palm}.items():
    MORE.setdefault(_k, _f)


def _item(it):
    """an item is a kind, (kind, color) or (kind, color, size): size 1 = full, 0.6 = small."""
    return it[:2] if isinstance(it, tuple) else (it, None)


def _sz(it):
    return it[2] if isinstance(it, tuple) and len(it) > 2 else 1.0


# ---------- pattern lines ----------
def pline(items, s=70, gap=14, u=None, loops=0, blanks=0, q=False, write=False):
    """a pattern in one line. u = items in one repeat; loops = draw a green loop around the first `loops` repeats.
    blanks = dashed empty boxes after it (with a ? when q)."""
    body = ""
    for i, it in enumerate(items):
        k, c = _item(it)
        body += apic(k, 10 + s / 2 + i * (s + gap), 10 + s / 2 + s * (1 - _sz(it)) / 2, s * _sz(it), c)
    for j in range(blanks):
        x = 10 + (len(items) + j) * (s + gap)
        body += f'<rect x="{x}" y="10" width="{s}" height="{s}" rx="10" {DASH9}/>'
        if q:
            body += f'<text x="{x+s/2}" y="{10+s*0.72}" {_F} font-size="{s*0.6}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>'
    if u:
        for r in range(loops):
            x0 = 10 + r * u * (s + gap) - 7
            w = u * (s + gap) - gap + 14
            body += f'<rect x="{x0}" y="3" width="{w}" height="{s+14}" rx="{(s+14)/2}" fill="none" stroke="{LOOP}" stroke-width="4"/>'
    n = len(items) + blanks
    out = svg._svg(20 + n * (s + gap) - gap, s + 20, body)
    return _w(out) if write else out


def pulled(items, u, s=60, gap=10, ugap=34, drop=50):
    """the pattern line on top and, under it, each repeat pulled down into its own box (the WRM 'pull out the unit' model)."""
    n = len(items)
    top_w = n * (s + gap) - gap
    reps = n // u
    bw = u * (s + gap) - gap + 20
    bot_w = reps * bw + (reps - 1) * ugap
    W = max(top_w, bot_w) + 20
    x_top = (W - top_w) / 2
    body = ""
    for i, it in enumerate(items):
        k, c = _item(it)
        body += apic(k, x_top + s / 2 + i * (s + gap), 6 + s / 2 + s * (1 - _sz(it)) / 2, s * _sz(it), c)
    y = 6 + s + drop
    x_bot = (W - bot_w) / 2
    for r in range(reps):
        bx = x_bot + r * (bw + ugap)
        body += f'<rect x="{bx}" y="{y}" width="{bw}" height="{s+20}" rx="14" fill="#f2f8ee" stroke="{LOOP}" stroke-width="3.5"/>'
        for j in range(u):
            it = items[r * u + j]; k, c = _item(it)
            body += apic(k, bx + 10 + s / 2 + j * (s + gap), y + 10 + s / 2 + s * (1 - _sz(it)) / 2, s * _sz(it), c)
        ax = bx + bw / 2
        body += (f'<line x1="{ax}" y1="{6+s+8}" x2="{ax}" y2="{y-12}" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>'
                 f'<polygon points="{ax-8},{y-14} {ax+8},{y-14} {ax},{y-3}" fill="{INK}"/>')
    return svg._svg(W, y + s + 26, body)


def ubox(reps, u, s=70, gap=12, ugap=30, fill=None, cube=False, write=True, circles=False):
    """empty repeat boxes: `reps` groups of `u` dashed boxes (to color or draw a repeat in). fill = list of items for the
    first boxes (the start already done)."""
    fill = fill or []
    bw = u * (s + gap) - gap + 20
    W = reps * bw + (reps - 1) * ugap + 8
    body = ""
    idx = 0
    for r in range(reps):
        bx = 4 + r * (bw + ugap)
        body += f'<rect x="{bx}" y="4" width="{bw}" height="{s+20}" rx="14" fill="none" stroke="{LOOP}" stroke-width="3"/>'
        for j in range(u):
            x = bx + 10 + j * (s + gap)
            if idx < len(fill):
                k, c = _item(fill[idx])
                if cube:
                    body += f'<rect x="{x}" y="14" width="{s}" height="{s}" fill="{c}" stroke="{INK}" stroke-width="2.4"/>'
                else:
                    body += apic(k, x + s / 2, 14 + s / 2, s, c)
            elif circles:
                body += f'<circle cx="{x+s/2}" cy="{14+s/2}" r="{s/2-2}" fill="{W0}" stroke="{INK}" stroke-width="2.4" stroke-dasharray="7 5"/>'
            else:
                body += f'<rect x="{x}" y="14" width="{s}" height="{s}" rx="{4 if cube else 10}" fill="{W0}" stroke="{INK}" stroke-width="2.4" stroke-dasharray="7 5"/>'
            idx += 1
    out = svg._svg(W, s + 28, body)
    return _w(out) if write else out


def plate_ring(items, n=None, R=120, s=52, inner=None, inner_R=None, write=False, necklace=False):
    """a paper plate with a pattern round the rim; items placed from the top, clockwise; n spots (empty dashed rings
    after the items). inner = a second (smaller) pattern inside the plate."""
    n = n or len(items)
    C = R + s / 2 + 14
    body = (f'<circle cx="{C}" cy="{C}" r="{R}" fill="none" stroke="{INK}" stroke-width="3"/>' if necklace else
            f'<circle cx="{C}" cy="{C}" r="{R+s/2+8}" fill="#fdfdfb" stroke="{INK}" stroke-width="2.8"/>'
            f'<circle cx="{C}" cy="{C}" r="{R-s/2-8}" fill="#f6f6f0" stroke="#c9ccd1" stroke-width="2"/>')
    for i in range(n):
        a = -math.pi / 2 + i * 2 * math.pi / n
        x, y = C + R * math.cos(a), C + R * math.sin(a)
        if i < len(items):
            k, c = _item(items[i])
            body += apic(k, x, y, s, c)
        else:
            body += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s/2-2}" fill="{W0}" stroke="{INK}" stroke-width="2.4"{"" if necklace else ' stroke-dasharray="6 5"'}/>'
    if inner:
        ir = inner_R or R * 0.45
        m = len(inner)
        for i, it in enumerate(inner):
            a = -math.pi / 2 + i * 2 * math.pi / m
            k, c = _item(it)
            body += apic(k, C + ir * math.cos(a), C + ir * math.sin(a), s * 0.85, c)
    out = svg._svg(2 * C, 2 * C, body)
    return _w(out) if write else out


def unit_card(items, s=56, gap=8):
    """one repeat on a card (for choosing which is the repeat)."""
    w = len(items) * (s + gap) - gap + 24
    body = f'<rect x="3" y="3" width="{w}" height="{s+24}" rx="14" fill="{W0}" stroke="#777" stroke-width="2.6"/>'
    for j, it in enumerate(items):
        k, c = _item(it)
        body += apic(k, 15 + s / 2 + j * (s + gap), 15 + s / 2 + s * (1 - _sz(it)) / 2, s * _sz(it), c)
    return svg._svg(w + 6, s + 30, body)


def cards_side(*cards_, gap=40):
    return side(*cards_, gap=gap)


def puppet(s=150, col="#3fae5a"):
    """a sock puppet (the class puppet)."""
    h = s
    body = (f'<path d="M{h*0.3},{h*1.3} L{h*0.3},{h*0.45} Q{h*0.3},{h*0.08} {h*0.6},{h*0.08} Q{h*0.92},{h*0.08} {h*0.92},{h*0.42} '
            f'L{h*0.92},{h*1.3} Z" fill="{col}" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="{h*0.5}" cy="{h*0.3}" r="{h*0.1}" fill="white" stroke="{INK}" stroke-width="2"/><circle cx="{h*0.52}" cy="{h*0.31}" r="{h*0.045}" fill="{INK}"/>'
            f'<circle cx="{h*0.74}" cy="{h*0.3}" r="{h*0.1}" fill="white" stroke="{INK}" stroke-width="2"/><circle cx="{h*0.76}" cy="{h*0.31}" r="{h*0.045}" fill="{INK}"/>'
            f'<path d="M{h*0.45},{h*0.52} Q{h*0.62},{h*0.66} {h*0.8},{h*0.52}" fill="#c0392b" stroke="{INK}" stroke-width="2.4"/>'
            + "".join(f'<circle cx="{h*x}" cy="{h*y}" r="{h*0.035}" fill="#fff5a8"/>' for x, y in ((0.45, 0.8), (0.75, 0.9), (0.55, 1.05), (0.8, 1.15), (0.4, 1.2))))
    return svg._svg(h * 1.0, h * 1.32, body)


def says(text, s=130, fs=26, w=None):
    """the puppet with a speech bubble saying `text`."""
    w = w or max(200, len(text) * fs * 0.52 + 40)
    b = (f'<rect x="4" y="4" width="{w}" height="{fs*2.4}" rx="18" fill="white" stroke="{INK}" stroke-width="2.6"/>'
         f'<polygon points="{w-50},{fs*2.4+2} {w-20},{fs*2.4+2} {w+10},{fs*2.4+34}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
         f'<rect x="{w-52}" y="{fs*2.4-4}" width="36" height="8" fill="white"/>'
         f'<text x="{4+w/2}" y="{4+fs*1.55}" {_F} font-size="{fs}" font-weight="700" fill="{INK}" text-anchor="middle">{text}</text>')
    bub = svg._svg(w + 14, fs * 2.4 + 40, b)
    return side(bub, puppet(s), gap=0, valign="top")


def sand(items, s=54, W=None):
    """a pile of sand with items lying on it (found in the sand)."""
    n = len(items)
    W = W or n * (s + 10) + 80
    H = s * 2.2
    body = f'<path d="M6,{H-6} Q{W*0.2},{H*0.25} {W/2},{H*0.12} Q{W*0.8},{H*0.25} {W-6},{H-6} Z" fill="#f2d27a" stroke="#c9a24a" stroke-width="2.6"/>'
    for i, it in enumerate(items):
        k, c = _item(it)
        x = 40 + s / 2 + i * (W - 80 - s) / max(1, n - 1)
        y = H * 0.62 + (12 if i % 2 else -6)
        body += apic(k, x, y, s * 0.9, c)
    return svg._svg(W, H, body)


def fit(s, maxw=300, maxh=None):
    """shrink the outer svg's width/height (viewBox kept) so its natural size is at most maxw (x maxh) px: the sheet
    then keeps it in a half-width cell and scales it up to fill the cell."""
    import re
    m = re.search(r'<svg\b[^>]*>', s)
    tag = m.group(0)
    w = float(re.search(r'\bwidth="([\d.]+)"', tag).group(1)); h = float(re.search(r'\bheight="([\d.]+)"', tag).group(1))
    k = min(1.0, maxw / w, (maxh / h) if maxh else 1.0)
    t2 = re.sub(r'\bwidth="[\d.]+"', f'width="{w*k:.1f}"', tag, count=1)
    t2 = re.sub(r'\bheight="[\d.]+"', f'height="{h*k:.1f}"', t2, count=1)
    return s.replace(tag, t2, 1)


def vline(items, s=90, gap=14):
    """a pattern going down in one column (items may have a size)."""
    body, y = "", 4
    for it in items:
        k, c = _item(it)
        body += apic(k, 4 + s / 2, y + s / 2, s * _sz(it), c)
        y += s + gap
    return svg._svg(s + 8, y - gap + 4, body)


def dbox(s=120):
    """one dashed empty box to draw in."""
    return svg._svg(s + 8, s + 8, f'<rect x="4" y="4" width="{s}" height="{s}" rx="12" fill="{W0}" stroke="{INK}" stroke-width="2.6" stroke-dasharray="8 6"/>')
