"""Shared drawings for the PK4 (WRM Reception) lessons of weeks 7 and 8: Autumn Block 4 Steps 3 and 4
(Shapes in the environment, Describe position) and Autumn Block 5 Steps 1 to 5 (Find 4 and 5, Subitize 4 and 5,
Represent 4 and 5, 1 more, 1 less).
Not a lesson (name starts with _). Big, simple, uncluttered pictures for 4-year-olds (SPED / ELL): rows of
objects, dice faces, labeled picture panels, numeral cards, hoops, match-with-a-line layouts, a feely bag,
cube shapes and empty boxes to draw in."""
import math
import random
import re
import svg
import pictures
from defs._k_w10 import kpic, HOOP
from defs._k_addition import RED, YEL, GRN, BLU, BRN, ORG, K
from defs._w07_k import _place, _size, _w

_F = 'font-family="Andika, sans-serif"'
INK = "#222"
PNK, PUR = "#e85d9a", "#7b4bb7"
HEAD = "#dcebfa"


# ---------- pictures ----------
def pkpic(kind, cx, cy, s=50, col=None):
    """one picture centered at (cx, cy), about s wide: every kpic kind plus chick, strawberry, pencil, duck,
    fish, flower, button, dot."""
    _p = pictures.draw(kind, cx, cy, s, col)        # a clearer picture from assets/pictures, if there is one
    if _p:
        return _p
    h = s / 2
    if kind == "chick":
        c = col or "#ffd84a"
        return (f'<ellipse cx="{cx}" cy="{cy+h*0.25}" rx="{h*0.72}" ry="{h*0.6}" fill="{c}" {K}/>'
                f'<circle cx="{cx+h*0.18}" cy="{cy-h*0.42}" r="{h*0.42}" fill="{c}" {K}/>'
                f'<polygon points="{cx+h*0.55},{cy-h*0.5} {cx+h*0.92},{cy-h*0.38} {cx+h*0.55},{cy-h*0.26}" fill="{ORG}" stroke="{INK}" stroke-width="1.2"/>'
                f'<circle cx="{cx+h*0.3}" cy="{cy-h*0.52}" r="{h*0.08}" fill="{INK}"/>'
                f'<path d="M{cx-h*0.45},{cy+h*0.15} Q{cx-h*0.1},{cy+h*0.5} {cx+h*0.25},{cy+h*0.2}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
                f'<line x1="{cx-h*0.15}" y1="{cy+h*0.82}" x2="{cx-h*0.2}" y2="{cy+h*0.98}" stroke="{ORG}" stroke-width="2.4"/>'
                f'<line x1="{cx+h*0.2}" y1="{cy+h*0.82}" x2="{cx+h*0.25}" y2="{cy+h*0.98}" stroke="{ORG}" stroke-width="2.4"/>')
    if kind == "strawberry":
        c = col or RED
        seeds = "".join(f'<ellipse cx="{cx+dx*h}" cy="{cy+dy*h}" rx="{h*0.05}" ry="{h*0.08}" fill="#ffe680"/>'
                        for dx, dy in ((-0.3, -0.05), (0.3, -0.05), (0, 0.2), (-0.2, 0.45), (0.2, 0.45), (0, -0.25)))
        return (f'<path d="M{cx},{cy+h*0.95} C{cx-h*0.95},{cy+h*0.2} {cx-h*0.8},{cy-h*0.62} {cx},{cy-h*0.5} '
                f'C{cx+h*0.8},{cy-h*0.62} {cx+h*0.95},{cy+h*0.2} {cx},{cy+h*0.95} Z" fill="{c}" {K}/>' + seeds +
                f'<polygon points="{cx-h*0.5},{cy-h*0.55} {cx-h*0.15},{cy-h*0.72} {cx},{cy-h*0.95} {cx+h*0.15},{cy-h*0.72} '
                f'{cx+h*0.5},{cy-h*0.55} {cx},{cy-h*0.45}" fill="{GRN}" stroke="{INK}" stroke-width="1.2"/>')
    if kind == "pencil":                     # standing up, point at the top
        c = col or BLU
        w = h * 0.42
        return (f'<rect x="{cx-w/2}" y="{cy-h*0.45}" width="{w}" height="{h*1.25}" fill="{c}" {K}/>'
                f'<rect x="{cx-w/2}" y="{cy+h*0.8}" width="{w}" height="{h*0.2}" fill="#f4a6b8" {K}/>'
                f'<polygon points="{cx-w/2},{cy-h*0.45} {cx},{cy-h} {cx+w/2},{cy-h*0.45}" fill="#f3d9b1" {K}/>'
                f'<polygon points="{cx-w*0.17},{cy-h*0.82} {cx},{cy-h} {cx+w*0.17},{cy-h*0.82}" fill="{INK}"/>')
    if kind == "duck":
        c = col or YEL
        # the beak reached 1.2 h right of centre (cut at the picture edge): a little smaller and set left, so the duck
        # spans about the same h either side of its place
        h *= 0.92; cx -= h * 0.125
        return (f'<ellipse cx="{cx-h*0.1}" cy="{cy+h*0.3}" rx="{h*0.85}" ry="{h*0.5}" fill="{c}" {K}/>'
                f'<circle cx="{cx+h*0.45}" cy="{cy-h*0.35}" r="{h*0.38}" fill="{c}" {K}/>'
                f'<ellipse cx="{cx+h*0.95}" cy="{cy-h*0.28}" rx="{h*0.25}" ry="{h*0.12}" fill="{ORG}" stroke="{INK}" stroke-width="1.2"/>'
                f'<circle cx="{cx+h*0.55}" cy="{cy-h*0.45}" r="{h*0.08}" fill="{INK}"/>'
                f'<path d="M{cx-h*0.55},{cy+h*0.2} Q{cx-h*0.15},{cy+h*0.55} {cx+h*0.2},{cy+h*0.22}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    if kind == "fish":
        c = col or ORG
        return (f'<polygon points="{cx-h*0.55},{cy} {cx-h*0.98},{cy-h*0.45} {cx-h*0.98},{cy+h*0.45}" fill="{c}" {K}/>'
                f'<ellipse cx="{cx+h*0.1}" cy="{cy}" rx="{h*0.75}" ry="{h*0.5}" fill="{c}" {K}/>'
                f'<circle cx="{cx+h*0.45}" cy="{cy-h*0.12}" r="{h*0.09}" fill="{INK}"/>')
    if kind == "flower":
        c = col or PNK
        pet = "".join(f'<circle cx="{cx+math.cos(a)*h*0.5:.1f}" cy="{cy+math.sin(a)*h*0.5:.1f}" r="{h*0.36}" fill="{c}" {K}/>'
                      for a in [i * 2 * math.pi / 5 - math.pi / 2 for i in range(5)])
        return pet + f'<circle cx="{cx}" cy="{cy}" r="{h*0.3}" fill="{YEL}" {K}/>'
    if kind == "button":
        c = col or PUR
        holes = "".join(f'<circle cx="{cx+dx*h}" cy="{cy+dy*h}" r="{h*0.1}" fill="white" stroke="{INK}" stroke-width="1"/>'
                        for dx, dy in ((-0.22, -0.22), (0.22, -0.22), (-0.22, 0.22), (0.22, 0.22)))
        return f'<circle cx="{cx}" cy="{cy}" r="{h*0.8}" fill="{c}" {K}/>' + holes
    if kind == "dot":
        return f'<circle cx="{cx}" cy="{cy}" r="{h*0.7}" fill="{col or INK}"/>'
    if kind == "ring":                       # an empty circle to colour in
        return f'<circle cx="{cx}" cy="{cy}" r="{h*0.8}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
    if kind in MORE:
        return MORE[kind](cx, cy, h, col)
    return kpic(kind, cx, cy, s, col)


def _pics(kind, pts, s, col=None):
    """kind may be one kind or a list (one per point); col likewise."""
    out = ""
    for i, (x, y) in enumerate(pts):
        k = kind[i] if isinstance(kind, (list, tuple)) else kind
        c = col[i] if isinstance(col, (list, tuple)) else col
        out += pkpic(k, x, y, s, c)
    return out


def line_of(kind, n, s=64, gap=18, col=None, write=False):
    """n pictures in one straight line (easy to touch and count)."""
    pts = [(6 + s / 2 + i * (s + gap), 6 + s / 2) for i in range(n)]
    out = svg._svg(12 + n * (s + gap) - gap, s + 12, _pics(kind, pts, s, col))
    return _w(out) if write else out


DICE = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
        5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}


def dice_pts(n, cx, cy, step):
    return [(cx + dx * step, cy + dy * step) for dx, dy in DICE[n]]


def dice(n, s=120, col=INK, face="white"):
    """a big dice face showing n dots."""
    body = f'<rect x="4" y="4" width="{s}" height="{s}" rx="{s*0.16}" fill="{face}" stroke="{INK}" stroke-width="3"/>'
    body += "".join(f'<circle cx="{x}" cy="{y}" r="{s*0.1}" fill="{col}"/>' for x, y in dice_pts(n, 4 + s / 2, 4 + s / 2, s * 0.28))
    return svg._svg(s + 8, s + 8, body)


def dice_of(kind, n, s=150, ps=40, col=None):
    """n pictures in a die pattern (no dice outline)."""
    return svg._svg(s, s, _pics(kind, dice_pts(n, s / 2, s / 2, s * 0.3), ps, col))


def scat(kind, n, w=320, h=200, s=56, seed=3, col=None, write=False):
    """n pictures spread out (not in a line), none touching."""
    rnd = random.Random(seed)
    for _ in range(4000):
        pts = []
        for _ in range(n):
            for _ in range(400):
                x, y = rnd.uniform(s * 0.6 + 4, w - s * 0.6 - 4), rnd.uniform(s * 0.6 + 4, h - s * 0.6 - 4)
                if all((x - a) ** 2 + (y - b) ** 2 > (s * 1.25) ** 2 for a, b in pts):
                    pts.append((x, y)); break
        if len(pts) == n: break
    out = svg._svg(w, h, _pics(kind, pts, s, col))
    return _w(out) if write else out


def pot(n, s=60, col=None):
    """a pencil pot with n tall pencils standing in it (each pencil easy to see and count)."""
    cols = col or [BLU, RED, GRN, YEL, PUR]
    pw_, step, ln = s * 0.34, s * 0.52, s * 1.35          # pencil width, gap between pencils, pencil length
    W = (n - 1) * step + pw_ + 36
    top = s * 1.0                                       # where the pot starts
    body = ""
    for i in range(n):
        x = 18 + pw_ / 2 + i * step
        y0 = 6 + (i % 2) * s * 0.12                     # tips at slightly different heights
        body += (f'<polygon points="{x-pw_/2},{y0+s*0.4} {x},{y0} {x+pw_/2},{y0+s*0.4}" fill="#f3d9b1" {K}/>'
                 f'<polygon points="{x-pw_*0.18},{y0+s*0.14} {x},{y0} {x+pw_*0.18},{y0+s*0.14}" fill="{INK}"/>'
                 f'<rect x="{x-pw_/2}" y="{y0+s*0.4}" width="{pw_}" height="{ln}" fill="{cols[i % len(cols)]}" {K}/>')
    body += f'<path d="M4,{top} L{W-4},{top} L{W-14},{top+s*1.1} L14,{top+s*1.1} Z" fill="#c8e6a0" stroke="{INK}" stroke-width="2.4"/>'
    return svg._svg(W, top + s * 1.1 + 4, body)


def card(inner, size=190, pad=10):
    """a square picture card (all cards the same size)."""
    w, h = _size(inner)
    k = min((size - 2 * pad) / w, (size - 2 * pad) / h, 1)
    vb = re.search(r'viewBox="([^"]+)"', inner).group(1)
    body = re.sub(r'^<svg[^>]*>|</svg>$', '', inner)
    return svg._svg(size + 6, size + 6, f'<rect x="3" y="3" width="{size}" height="{size}" rx="14" fill="white" stroke="#777" stroke-width="2.4"/>'
                    f'<svg x="{3+(size-w*k)/2}" y="{3+(size-h*k)/2}" width="{w*k}" height="{h*k}" viewBox="{vb}">{body}</svg>')


def grid_of(kind, n, per=2, s=56, gap=14, col=None):
    """n pictures in rows of `per`."""
    rows = (n + per - 1) // per
    pts = [(4 + s / 2 + (i % per) * (s + gap), 4 + s / 2 + (i // per) * (s + gap)) for i in range(n)]
    return svg._svg(8 + min(n, per) * (s + gap) - gap, 8 + rows * (s + gap) - gap, _pics(kind, pts, s, col))


def frame(inner, pad=14, rx=14, stroke="#777", fill="white", label=None, write=False):
    """put an svg in a rounded box (a picture card). label = a big letter or word in the top left."""
    w, h = _size(inner)
    top = 40 if label else 0
    body = f'<rect x="3" y="3" width="{w+2*pad}" height="{h+2*pad+top}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="2.4"/>'
    if label:
        body += (f'<circle cx="{3+24}" cy="{3+22}" r="16" fill="{HEAD}" stroke="{INK}" stroke-width="1.6"/>'
                 f'<text x="{3+24}" y="{3+30}" {_F} font-size="22" font-weight="700" text-anchor="middle">{label}</text>')
    body += _place(inner, 3 + pad, 3 + pad + top)
    out = svg._svg(w + 2 * pad + 6, h + 2 * pad + top + 6, body)
    return _w(out) if write else out


def lettered(*cards, gap=30, vertical=False, first=0):
    """picture choices (Tim, 4 Dec; handoff/mockups/stacking/option-4): each boxed picture with a lettered bubble
    (A, B, C) beside it, so a child can circle or fill in the letter. vertical: one choice a line (left-aligned).
    first: the first letter's index, for choices split over two rows (A, B on one row, C on the next)."""
    out = []
    for k, c in enumerate(cards, first):
        w, h = _size(c)
        r = max(16, min(24, h * .16))
        bub = svg._svg(2 * r + 6, 2 * r + 6,
                       f'<circle data-letter="{"ABCDEFGH"[k]}" cx="{r + 3:.1f}" cy="{r + 3:.1f}" r="{r:.1f}" fill="white" stroke="#333" stroke-width="2.4"/>'
                       f'<text x="{r + 3:.1f}" y="{r + 3 + r * .38:.1f}" font-family="Lexend, Andika, sans-serif" font-size="{r * 1.05:.1f}" '
                       f'font-weight="700" fill="#8a94a0" text-anchor="middle">{"ABCDEFGH"[k]}</text>')
        out.append(side(bub, c, gap=10 if vertical else 8))
    if vertical:
        W_ = max(_size(o)[0] for o in out)
        body, y = "", 0
        for o in out:
            body += _place(o, 0, y); y += _size(o)[1] + gap
        return svg._svg(W_, y - gap, body)
    return side(*out, gap=gap)


def side(*svgs, gap=36, write=False, valign="middle"):
    """svgs side by side, centered on one middle line."""
    sz = [_size(s) for s in svgs]
    H = max(h for _, h in sz)
    body, x = "", 0
    for s, (w, h) in zip(svgs, sz):
        y = (H - h) / 2 if valign == "middle" else H - h
        body += _place(s, x, y)
        x += w + gap
    out = svg._svg(x - gap, H, body)
    return _w(out) if write else out


def stack(*svgs, gap=24, write=False):
    """svgs one under another, centered."""
    sz = [_size(s) for s in svgs]
    W = max(w for w, _ in sz)
    body, y = "", 0
    for s, (w, h) in zip(svgs, sz):
        body += _place(s, (W - w) / 2, y)
        y += h + gap
    out = svg._svg(W, y - gap, body)
    return _w(out) if write else out


def numcard(n, w=90, h=110, fs=72, fill="#fde2ef"):
    """one big numeral card."""
    return svg._svg(w + 8, h + 8, f'<rect x="4" y="4" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{INK}" stroke-width="2.6"/>'
                                   f'<text x="{4+w/2}" y="{4+h/2+fs*0.36}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{n}</text>')


def numcards(nums, gap=40, write=True, **k):
    """numeral cards in a row, to circle one."""
    return side(*[numcard(n, **k) for n in nums], gap=gap, write=write)


def samediff(gap=40, w=190, h=130):
    """a "same" card and a "different" card to circle one (picture fixes, 4 Dec): the word with the No writing card's
    picture under it (same: 2 circles; different: a circle and a triangle), so a child who cannot read can still choose."""
    out = []
    for word, diff in (("same", False), ("different", True)):
        b = f'<rect x="4" y="4" width="{w}" height="{h}" rx="14" fill="#fffffe" stroke="{INK}" stroke-width="2.6"/>'
        b += f'<text x="{4+w/2}" y="46" {_F} font-size="34" font-weight="700" text-anchor="middle">{word}</text>'
        cy, r = h - 30, 22
        b += f'<circle cx="{4+w/2-34}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
        if diff:
            x = 4 + w / 2 + 34
            b += f'<polygon points="{x},{cy-r} {x+r*1.1},{cy+r} {x-r*1.1},{cy+r}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
        else:
            b += f'<circle cx="{4+w/2+34}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
        out.append(svg._svg(w + 8, h + 8, b))
    return side(*out, gap=gap)


def caption(inner, text, fs=26, gap=12):
    """a picture with a word under it."""
    w, h = _size(inner)
    W = max(w, len(text) * fs * 0.55)
    body = _place(inner, (W - w) / 2, 0) + f'<text x="{W/2}" y="{h+gap+fs*0.8}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{text}</text>'
    return svg._svg(W, h + gap + fs * 1.1, body)


def match(lefts, rights, gap=70, vgap=26, write=True):
    """match with a line: picture cards down the left, numeral cards down the right, a big dot beside each to join."""
    L = [frame(s, pad=10) for s in lefts]
    R = [frame(n, pad=10) if isinstance(n, str) else numcard(n, w=80, h=86, fs=58) for n in rights]   # a right item can be a picture too
    lw = max(_size(s)[0] for s in L)
    rw = max(_size(s)[0] for s in R)
    rowh = max(max(_size(s)[1] for s in L), max(_size(s)[1] for s in R))
    nrows = max(len(L), len(R))
    W = lw + 2 * gap + 40 + rw
    body = ""
    for i, s in enumerate(L):
        w, h = _size(s)
        y = i * (rowh + vgap) + (rowh - h) / 2
        body += _place(s, lw - w, y)
        body += f'<circle cx="{lw+20}" cy="{i*(rowh+vgap)+rowh/2}" r="8" fill="{INK}"/>'
    off = (len(L) - len(R)) * (rowh + vgap) / 2
    for i, s in enumerate(R):
        w, h = _size(s)
        y = off + i * (rowh + vgap) + (rowh - h) / 2
        body += _place(s, W - rw + (rw - w) / 2, y)
        body += f'<circle cx="{W-rw-20}" cy="{off+i*(rowh+vgap)+rowh/2}" r="8" fill="{INK}"/>'
    out = svg._svg(W, nrows * (rowh + vgap) - vgap, body)
    return _w(out) if write else out


def hoops2(labels=(4, 5), w=230, h=150, fs=60, write=False, inside=((), ())):
    """two big empty hoops on the floor, a numeral card above each (for sorting).
    inside = two lists of small svgs to place in each hoop."""
    body = ""
    for i, lab in enumerate(labels):
        x = 4 + i * (w + 40)
        if isinstance(lab, str) and lab.startswith("<svg"):     # a picture label (e.g. a shape) instead of a numeral
            lw_, lh_ = _size(lab)
            body += f'<rect x="{x+w/2-40}" y="4" width="80" height="80" rx="10" fill="#fde2ef" stroke="{INK}" stroke-width="2.4"/>' + _place(lab, x + w / 2 - lw_ / 2, 44 - lh_ / 2)
        else:
            body += (f'<rect x="{x+w/2-36}" y="4" width="72" height="80" rx="10" fill="#fde2ef" stroke="{INK}" stroke-width="2.4"/>'
                     f'<text x="{x+w/2}" y="{4+40+fs*0.36}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{lab}</text>')
        body += (f'<ellipse cx="{x+w/2}" cy="{100+h/2}" rx="{w/2}" ry="{h/2}" fill="white" stroke="{HOOP}" stroke-width="8"/>')
        items = inside[i] if i < len(inside) else ()
        if items:
            sz = [_size(s) for s in items]
            tw = sum(a for a, _ in sz) + 12 * (len(items) - 1)
            xx = x + w / 2 - tw / 2
            for s, (a, b) in zip(items, sz):
                body += _place(s, xx, 100 + h / 2 - b / 2); xx += a + 12
    out = svg._svg(2 * w + 48, h + 108, body)
    return _w(out) if write else out


def drawbox(w=300, h=180, write=True):
    """an empty box to draw in."""
    out = svg._svg(w + 8, h + 8, f'<rect x="4" y="4" width="{w}" height="{h}" rx="14" fill="white" stroke="{INK}" stroke-width="2.6" stroke-dasharray="10 6"/>')
    return _w(out) if write else out


def cubes(cells, s=40, col=RED):
    """a multilink cube shape: cells = [(col, row)] squares."""
    mx = max(c for c, _ in cells) + 1
    my = max(r for _, r in cells) + 1
    body = "".join(f'<rect x="{4+c*s}" y="{4+r*s}" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
                   f'<circle cx="{4+c*s+s/2}" cy="{4+r*s+s/2}" r="{s*0.16}" fill="none" stroke="{INK}" stroke-width="1.4" opacity="0.6"/>'
                   for c, r in cells)
    return svg._svg(mx * s + 8, my * s + 8, body)


def feely(s=200, label="?"):
    """a closed feely bag with a drawstring."""
    body = (f'<path d="M{s*0.32},{s*0.28} Q{s*0.05},{s*0.5} {s*0.12},{s*0.85} Q{s*0.5},{s*1.02} {s*0.88},{s*0.85} '
            f'Q{s*0.95},{s*0.5} {s*0.68},{s*0.28} Z" fill="{PUR}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{s*0.32},{s*0.28} Q{s*0.5},{s*0.2} {s*0.68},{s*0.28} L{s*0.62},{s*0.12} Q{s*0.5},{s*0.06} {s*0.38},{s*0.12} Z" fill="{PUR}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{s*0.3},{s*0.26} Q{s*0.5},{s*0.34} {s*0.7},{s*0.26}" fill="none" stroke="{YEL}" stroke-width="5"/>'
            f'<text x="{s*0.5}" y="{s*0.72}" {_F} font-size="{s*0.3}" font-weight="700" fill="white" text-anchor="middle">{label}</text>')
    return svg._svg(s, s * 0.98, body)


def loop_around(inner, pad=16, col=BLU):
    """a group with a loop drawn around it (altogether)."""
    w, h = _size(inner)
    body = _place(inner, pad, pad) + f'<rect x="4" y="4" width="{w+2*pad-8}" height="{h+2*pad-8}" rx="{(h+2*pad)/2-4}" fill="none" stroke="{col}" stroke-width="4"/>'
    return svg._svg(w + 2 * pad, h + 2 * pad, body)


def touch_count(kind, n, s=64, gap=22, col=None):
    """pictures in a line with the counting numbers 1, 2, 3 ... under them (modeling touch and count)."""
    body = _pics(kind, [(6 + s / 2 + i * (s + gap), 6 + s / 2) for i in range(n)], s, col)
    body += "".join(f'<text x="{6+s/2+i*(s+gap)}" y="{s+46}" {_F} font-size="30" font-weight="700" fill="{BLU}" text-anchor="middle">{i+1}</text>'
                    for i in range(n))
    return svg._svg(12 + n * (s + gap) - gap, s + 56, body)


# ---------- more pictures (weeks 7 and 8): each draws centred at (cx, cy) inside about [-h, h] ----------
DASH = 'stroke-dasharray="9 7"'


def _teddy(cx, cy, h, col):
    c = col or "#b0743c"
    return (f'<ellipse cx="{cx}" cy="{cy+h*0.42}" rx="{h*0.5}" ry="{h*0.5}" fill="{c}" {K}/>'
            f'<ellipse cx="{cx}" cy="{cy+h*0.48}" rx="{h*0.26}" ry="{h*0.3}" fill="#e8c9a0"/>'
            f'<ellipse cx="{cx-h*0.52}" cy="{cy+h*0.3}" rx="{h*0.16}" ry="{h*0.3}" fill="{c}" {K}/>'
            f'<ellipse cx="{cx+h*0.52}" cy="{cy+h*0.3}" rx="{h*0.16}" ry="{h*0.3}" fill="{c}" {K}/>'
            f'<ellipse cx="{cx-h*0.3}" cy="{cy+h*0.88}" rx="{h*0.22}" ry="{h*0.13}" fill="{c}" {K}/>'
            f'<ellipse cx="{cx+h*0.3}" cy="{cy+h*0.88}" rx="{h*0.22}" ry="{h*0.13}" fill="{c}" {K}/>'
            f'<circle cx="{cx-h*0.36}" cy="{cy-h*0.72}" r="{h*0.18}" fill="{c}" {K}/>'
            f'<circle cx="{cx+h*0.36}" cy="{cy-h*0.72}" r="{h*0.18}" fill="{c}" {K}/>'
            f'<circle cx="{cx}" cy="{cy-h*0.4}" r="{h*0.42}" fill="{c}" {K}/>'
            f'<ellipse cx="{cx}" cy="{cy-h*0.28}" rx="{h*0.18}" ry="{h*0.13}" fill="#e8c9a0"/>'
            f'<circle cx="{cx}" cy="{cy-h*0.33}" r="{h*0.06}" fill="{INK}"/>'
            f'<circle cx="{cx-h*0.15}" cy="{cy-h*0.5}" r="{h*0.05}" fill="{INK}"/>'
            f'<circle cx="{cx+h*0.15}" cy="{cy-h*0.5}" r="{h*0.05}" fill="{INK}"/>')


def _shell(cx, cy, h, col):
    c = col or "#f7c59f"
    ridges = "".join(f'<line x1="{cx}" y1="{cy+h*0.7}" x2="{cx+h*0.8*__import__("math").sin(a)}" y2="{cy+h*0.7-h*1.3*__import__("math").cos(a)}" stroke="#b5714a" stroke-width="1.4"/>'
                     for a in (-0.9, -0.45, 0, 0.45, 0.9))
    return (f'<path d="M{cx},{cy+h*0.7} L{cx-h*0.9},{cy-h*0.1} Q{cx},{cy-h*1.15} {cx+h*0.9},{cy-h*0.1} Z" fill="{c}" {K}/>' + ridges +
            f'<rect x="{cx-h*0.25}" y="{cy+h*0.6}" width="{h*0.5}" height="{h*0.25}" rx="3" fill="{c}" {K}/>')


def _date(cx, cy, h, col):
    c = col or "#7a3e1d"
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{h*0.45}" ry="{h*0.85}" fill="{c}" {K}/>'
            f'<ellipse cx="{cx-h*0.15}" cy="{cy-h*0.3}" rx="{h*0.1}" ry="{h*0.3}" fill="#b5703f"/>'
            f'<rect x="{cx-h*0.12}" y="{cy-h*0.98}" width="{h*0.24}" height="{h*0.16}" rx="2" fill="#c9a24b" stroke="{INK}" stroke-width="1"/>')


def _camel(cx, cy, h, col):
    c = col or "#d9a85b"
    legs = "".join(f'<rect x="{cx+dx*h-h*0.07}" y="{cy+h*0.2}" width="{h*0.14}" height="{h*0.72}" fill="{c}" {K}/>' for dx in (-0.6, -0.35, 0.3, 0.55))
    return (legs + f'<ellipse cx="{cx-h*0.02}" cy="{cy+h*0.1}" rx="{h*0.75}" ry="{h*0.32}" fill="{c}" {K}/>'
            f'<ellipse cx="{cx-h*0.05}" cy="{cy-h*0.18}" rx="{h*0.38}" ry="{h*0.32}" fill="{c}" {K}/>'
            f'<path d="M{cx+h*0.6},{cy} Q{cx+h*0.82},{cy-h*0.35} {cx+h*0.72},{cy-h*0.62}" fill="none" stroke="{INK}" stroke-width="{h*0.24+1.8}" stroke-linecap="round"/>'
            f'<path d="M{cx+h*0.6},{cy} Q{cx+h*0.82},{cy-h*0.35} {cx+h*0.72},{cy-h*0.62}" fill="none" stroke="{c}" stroke-width="{h*0.24}" stroke-linecap="round"/>'
            f'<ellipse cx="{cx+h*0.82}" cy="{cy-h*0.66}" rx="{h*0.22}" ry="{h*0.13}" fill="{c}" {K}/>'
            f'<circle cx="{cx+h*0.8}" cy="{cy-h*0.7}" r="{h*0.04}" fill="{INK}"/>')


def _bun(cx, cy, h, col):
    """a currant bun with a cherry on the top ("Five Currant Buns"), redrawn in pictures2"""
    import drawn
    return drawn.bun(cx, cy, h, col or "#e3a957")


def _feather(cx, cy, h, col):
    c = col or "#9fd3f0"
    return (f'<path d="M{cx-h*0.75},{cy+h*0.75} Q{cx-h*0.6},{cy-h*0.5} {cx+h*0.75},{cy-h*0.75} Q{cx+h*0.5},{cy+h*0.55} {cx-h*0.75},{cy+h*0.75} Z" fill="{c}" {K}/>'
            f'<line x1="{cx-h*0.85}" y1="{cy+h*0.85}" x2="{cx+h*0.6}" y2="{cy-h*0.6}" stroke="{INK}" stroke-width="1.6"/>')


def _brick(cx, cy, h, col):
    c = col or "#c4552d"
    return (f'<rect x="{cx-h*0.9}" y="{cy-h*0.45}" width="{h*1.8}" height="{h*0.9}" rx="3" fill="{c}" {K}/>'
            f'<line x1="{cx-h*0.9}" y1="{cy}" x2="{cx+h*0.9}" y2="{cy}" stroke="#7a2e14" stroke-width="1.6"/>'
            f'<line x1="{cx}" y1="{cy-h*0.45}" x2="{cx}" y2="{cy}" stroke="#7a2e14" stroke-width="1.6"/>'
            f'<line x1="{cx-h*0.45}" y1="{cy}" x2="{cx-h*0.45}" y2="{cy+h*0.45}" stroke="#7a2e14" stroke-width="1.6"/>'
            f'<line x1="{cx+h*0.45}" y1="{cy}" x2="{cx+h*0.45}" y2="{cy+h*0.45}" stroke="#7a2e14" stroke-width="1.6"/>')


def _wheel(cx, cy, h, col):
    import math as m
    sp = "".join(f'<line x1="{cx}" y1="{cy}" x2="{cx+h*0.62*m.cos(a):.1f}" y2="{cy+h*0.62*m.sin(a):.1f}" stroke="#777" stroke-width="2"/>' for a in [i * m.pi / 4 for i in range(8)])
    return (f'<circle cx="{cx}" cy="{cy}" r="{h*0.9}" fill="#333" {K}/><circle cx="{cx}" cy="{cy}" r="{h*0.66}" fill="#ddd" {K}/>' + sp +
            f'<circle cx="{cx}" cy="{cy}" r="{h*0.14}" fill="#555" {K}/>')


def _clock(cx, cy, h, col):
    import math as m
    ticks = "".join(f'<line x1="{cx+h*0.7*m.cos(a):.1f}" y1="{cy+h*0.7*m.sin(a):.1f}" x2="{cx+h*0.8*m.cos(a):.1f}" y2="{cy+h*0.8*m.sin(a):.1f}" stroke="{INK}" stroke-width="2.4"/>'
                    for a in [i * m.pi / 6 for i in range(12)])
    return (f'<circle cx="{cx}" cy="{cy}" r="{h*0.92}" fill="{col or "#2f6fd1"}" {K}/><circle cx="{cx}" cy="{cy}" r="{h*0.84}" fill="white" {K}/>' + ticks +
            f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-h*0.55}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{cx+h*0.38}" y2="{cy+h*0.1}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{h*0.06}" fill="{INK}"/>')


def _tri(cx, cy, h, fill, extra=K, down=False):
    if down:
        return f'<polygon points="{cx-h*0.9},{cy-h*0.75} {cx+h*0.9},{cy-h*0.75} {cx},{cy+h*0.8}" fill="{fill}" {extra}/>'
    return f'<polygon points="{cx},{cy-h*0.85} {cx+h*0.92},{cy+h*0.75} {cx-h*0.92},{cy+h*0.75}" fill="{fill}" {extra}/>'


def _warnsign(cx, cy, h, col):
    return (f'<rect x="{cx-h*0.06}" y="{cy+h*0.5}" width="{h*0.12}" height="{h*0.5}" fill="#888" {K}/>'
            f'<polygon points="{cx},{cy-h*0.95} {cx+h*0.95},{cy+h*0.62} {cx-h*0.95},{cy+h*0.62}" fill="{RED}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
            f'<polygon points="{cx},{cy-h*0.6} {cx+h*0.68},{cy+h*0.46} {cx-h*0.68},{cy+h*0.46}" fill="white"/>'
            f'<rect x="{cx-h*0.06}" y="{cy-h*0.25}" width="{h*0.12}" height="{h*0.4}" rx="2" fill="{INK}"/><circle cx="{cx}" cy="{cy+h*0.3}" r="{h*0.07}" fill="{INK}"/>')


def _cheese(cx, cy, h, col):
    holes = "".join(f'<circle cx="{cx+dx*h}" cy="{cy+dy*h}" r="{h*r}" fill="#e0b400"/>' for dx, dy, r in ((-0.2, 0.3, 0.12), (0.3, 0.45, 0.09), (0.02, -0.15, 0.08)))
    return _tri(cx, cy, h, col or "#ffd84a") + holes


def _plate(cx, cy, h, col):
    return f'<circle cx="{cx}" cy="{cy}" r="{h*0.92}" fill="white" stroke="{INK}" stroke-width="2.4"/><circle cx="{cx}" cy="{cy}" r="{h*0.62}" fill="none" stroke="#9aa3ad" stroke-width="2"/>'


def _treeslice(cx, cy, h, col):
    import math as m
    pts = " ".join(f'{cx+h*(0.9+0.08*m.sin(3*a)+0.05*m.cos(5*a))*m.cos(a):.1f},{cy+h*(0.82+0.07*m.cos(2*a))*m.sin(a):.1f}' for a in [i * m.pi / 24 for i in range(48)])
    rings = "".join(f'<ellipse cx="{cx+h*0.05}" cy="{cy}" rx="{h*r*1.05}" ry="{h*r*0.9}" fill="none" stroke="#a0662f" stroke-width="1.5"/>' for r in (0.2, 0.4, 0.6))
    return f'<polygon points="{pts}" fill="#e7b77a" stroke="#6b3f17" stroke-width="5"/>' + rings


def _sandwich(cx, cy, h, col):
    return (_tri(cx, cy, h, "#f3d9a4", f'stroke="#b07a3a" stroke-width="5" stroke-linejoin="round"') +
            f'<line x1="{cx-h*0.55}" y1="{cy+h*0.45}" x2="{cx+h*0.55}" y2="{cy+h*0.45}" stroke="{GRN}" stroke-width="4"/>')


def _flag(cx, cy, h, col):
    return _tri(cx, cy, h, col or "#e85d9a", down=True)


def _jarlid(cx, cy, h, col):
    import math as m
    teeth = "".join(f'<line x1="{cx+h*0.8*m.cos(a):.1f}" y1="{cy+h*0.8*m.sin(a):.1f}" x2="{cx+h*0.92*m.cos(a):.1f}" y2="{cy+h*0.92*m.sin(a):.1f}" stroke="{INK}" stroke-width="1.5"/>' for a in [i * m.pi / 14 for i in range(28)])
    return f'<circle cx="{cx}" cy="{cy}" r="{h*0.92}" fill="{col or "#d9534f"}" {K}/>' + teeth + f'<circle cx="{cx}" cy="{cy}" r="{h*0.6}" fill="none" stroke="white" stroke-width="2"/>'


def _triblock(cx, cy, h, col):
    return _tri(cx, cy, h, col or ORG, f'stroke="{INK}" stroke-width="2" stroke-linejoin="round"') + _tri(cx, cy + h * 0.12, h * 0.45, "#ffb766", 'stroke="none"')


def _fork(cx, cy, h, col):
    tines = "".join(f'<rect x="{cx+dx*h-h*0.04}" y="{cy-h*0.9}" width="{h*0.08}" height="{h*0.5}" rx="2" fill="#aab" {K}/>' for dx in (-0.24, -0.08, 0.08, 0.24))
    return (tines + f'<path d="M{cx-h*0.3},{cy-h*0.42} L{cx+h*0.3},{cy-h*0.42} Q{cx+h*0.3},{cy-h*0.1} {cx+h*0.06},{cy-h*0.05} L{cx+h*0.06},{cy+h*0.9} '
            f'L{cx-h*0.06},{cy+h*0.9} L{cx-h*0.06},{cy-h*0.05} Q{cx-h*0.3},{cy-h*0.1} {cx-h*0.3},{cy-h*0.42} Z" fill="#aab" {K}/>')


def _hat(cx, cy, h, col, trace=False):
    if trace:
        return (_tri(cx, cy, h, "white", f'stroke="#888" stroke-width="4" {DASH} stroke-linejoin="round"') +
                f'<circle cx="{cx}" cy="{cy-h*0.9}" r="{h*0.12}" fill="none" stroke="#888" stroke-width="2"/>')
    stripes = "".join(f'<line x1="{cx-h*0.92*f}" y1="{cy-h*0.85+h*1.6*f}" x2="{cx+h*0.92*f}" y2="{cy-h*0.85+h*1.6*f}" stroke="white" stroke-width="3"/>' for f in (0.4, 0.7))
    return _tri(cx, cy, h, col or PUR) + stripes + f'<circle cx="{cx}" cy="{cy-h*0.9}" r="{h*0.13}" fill="{YEL}" {K}/>'


def _sailboat(cx, cy, h, col, trace=False):
    sail = (f'<polygon points="{cx},{cy-h*0.92} {cx},{cy+h*0.3} {cx-h*0.75},{cy+h*0.3}" fill="white" stroke="#888" stroke-width="4" {DASH} stroke-linejoin="round"/>' if trace else
            f'<polygon points="{cx},{cy-h*0.92} {cx},{cy+h*0.3} {cx-h*0.75},{cy+h*0.3}" fill="{col or "#f7f2d0"}" {K}/>')
    return (sail + f'<line x1="{cx+h*0.04}" y1="{cy-h*0.95}" x2="{cx+h*0.04}" y2="{cy+h*0.45}" stroke="#6b3f17" stroke-width="3"/>'
            f'<path d="M{cx-h*0.9},{cy+h*0.42} L{cx+h*0.9},{cy+h*0.42} L{cx+h*0.6},{cy+h*0.8} L{cx-h*0.6},{cy+h*0.8} Z" fill="#b5703f" {K}/>')


def _tent(cx, cy, h, col):
    return (_tri(cx, cy, h, col or GRN, f'stroke="{INK}" stroke-width="2" stroke-linejoin="round"') +
            f'<polygon points="{cx},{cy-h*0.1} {cx+h*0.3},{cy+h*0.75} {cx-h*0.3},{cy+h*0.75}" fill="#1f5f2a"/>')


def _cakeslice(cx, cy, h, col):
    return (f'<path d="M{cx-h*0.85},{cy+h*0.7} L{cx+h*0.55},{cy-h*0.85} Q{cx+h*1.15},{cy+h*0.05} {cx+h*0.75},{cy+h*0.7} Z" fill="#f6d2e0" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M{cx+h*0.55},{cy-h*0.85} Q{cx+h*1.15},{cy+h*0.05} {cx+h*0.75},{cy+h*0.7}" fill="none" stroke="#8a4b2a" stroke-width="7"/>'
            f'<circle cx="{cx+h*0.3}" cy="{cy-h*0.2}" r="{h*0.12}" fill="{RED}" {K}/>')


def _tile(cx, cy, h, col, down=False):
    return _tri(cx, cy, h, col or BLU, f'stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"', down)


def _roundsign(cx, cy, h, col):
    return (f'<rect x="{cx-h*0.06}" y="{cy+h*0.3}" width="{h*0.12}" height="{h*0.68}" fill="#888" {K}/>'
            f'<circle cx="{cx}" cy="{cy-h*0.25}" r="{h*0.68}" fill="{col or BLU}" {K}/><circle cx="{cx}" cy="{cy-h*0.25}" r="{h*0.48}" fill="none" stroke="white" stroke-width="4"/>')


def _cone(cx, cy, h, col):
    return (f'<polygon points="{cx},{cy-h*0.9} {cx+h*0.45},{cy+h*0.72} {cx-h*0.45},{cy+h*0.72}" fill="{col or ORG}" {K}/>'
            f'<polygon points="{cx-h*0.24},{cy-h*0.05} {cx+h*0.24},{cy-h*0.05} {cx+h*0.31},{cy+h*0.25} {cx-h*0.31},{cy+h*0.25}" fill="white"/>'
            f'<rect x="{cx-h*0.65}" y="{cy+h*0.72}" width="{h*1.3}" height="{h*0.18}" rx="3" fill="{col or ORG}" {K}/>')


def _plum(cx, cy, h, col):
    c = col or "#6a2c91"
    return (f'<ellipse cx="{cx}" cy="{cy+h*0.1}" rx="{h*0.78}" ry="{h*0.82}" fill="{c}" {K}/>'
            f'<path d="M{cx},{cy-h*0.6} Q{cx-h*0.12},{cy+h*0.2} {cx},{cy+h*0.85}" fill="none" stroke="#4a1d66" stroke-width="1.6"/>'
            f'<line x1="{cx}" y1="{cy-h*0.68}" x2="{cx+h*0.12}" y2="{cy-h*0.98}" stroke="#6b3f17" stroke-width="3"/>'
            f'<ellipse cx="{cx+h*0.38}" cy="{cy-h*0.86}" rx="{h*0.26}" ry="{h*0.11}" fill="{GRN}" stroke="{INK}" stroke-width="1.2"/>')


def _bucket(cx, cy, h, col):
    return (f'<path d="M{cx-h*0.6},{cy-h*0.5} Q{cx},{cy-h*1.1} {cx+h*0.6},{cy-h*0.5}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
            f'<path d="M{cx-h*0.7},{cy-h*0.5} L{cx+h*0.7},{cy-h*0.5} L{cx+h*0.55},{cy+h*0.85} L{cx-h*0.55},{cy+h*0.85} Z" fill="{col or RED}" {K}/>')


MORE = {"teddy": _teddy, "shell": _shell, "date": _date, "camel": _camel, "bun": _bun, "feather": _feather, "brick": _brick,
        "wheel": _wheel, "clock": _clock, "warnsign": _warnsign, "cheese": _cheese, "plate": _plate, "treeslice": _treeslice,
        "sandwich": _sandwich, "flag": _flag, "jarlid": _jarlid, "triblock": _triblock, "fork": _fork, "hat": _hat,
        "hat_trace": lambda cx, cy, h, c: _hat(cx, cy, h, c, True), "sailboat": _sailboat,
        "sail_trace": lambda cx, cy, h, c: _sailboat(cx, cy, h, c, True), "tent": _tent, "cakeslice": _cakeslice,
        "tile": _tile, "tile_down": lambda cx, cy, h, c: _tile(cx, cy, h, c, True), "roundsign": _roundsign, "cone": _cone,
        "bucket": _bucket, "plum": _plum,
        "circle": lambda cx, cy, h, c: f'<circle cx="{cx}" cy="{cy}" r="{h*0.85}" fill="{c or "#9ecbe8"}" stroke="{INK}" stroke-width="2.4"/>',
        "triangle": lambda cx, cy, h, c: _tri(cx, cy, h, c or "#f6b8d0", f'stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"'),
        "tri_thin": lambda cx, cy, h, c: f'<polygon points="{cx-h*0.5},{cy-h*0.85} {cx+h*0.6},{cy+h*0.8} {cx-h*0.7},{cy+h*0.55}" fill="{c or "#f6b8d0"}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>',
        }


def one(kind, s=100, col=None):
    """one picture as its own svg, s by s."""
    return svg._svg(s + 8, s + 8, pkpic(kind, 4 + s / 2, 4 + s / 2, s, col))


def apart(target_svg, choices_svg, gap=18):
    """a target card (to match) set apart from the choices: a dashed divider, then the choices together on a grey tray,
    so the target is never read as one more choice (Tim, 27 Nov: "Identify a set" Check B)."""
    cw, chh = _size(choices_svg)
    tray = svg._svg(cw + 28, chh + 28, f'<rect x="2" y="2" width="{cw + 24}" height="{chh + 24}" rx="18" fill="#eef1f5" stroke="#c3cad3" stroke-width="2"/>'
                    + _place(choices_svg, 14, 14))
    H = max(_size(target_svg)[1], chh + 28)
    div = svg._svg(14, H, f'<line data-sep="1" x1="7" y1="4" x2="7" y2="{H - 4}" stroke="#9aa3ad" stroke-width="3" stroke-dasharray="8 7" stroke-linecap="round"/>')
    return side(target_svg, div, tray, gap=gap)


def choose(kinds, s=90, gap=26, col=None, write=True):
    """pictures side by side, each in its own box (to circle or color one)."""
    cols = col if isinstance(col, (list, tuple)) else [col] * len(kinds)
    out = side(*[frame(one(k, s, c), pad=8) for k, c in zip(kinds, cols)], gap=gap)
    return _w(out) if write else out


# ---------- position scenes ----------
def _table(x, y, w, h, col="#b07a3a"):
    """a table: top at y, legs down to y+h."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h*0.14}" rx="4" fill="{col}" {K}/>'
            f'<rect x="{x+w*0.06}" y="{y+h*0.14}" width="{w*0.07}" height="{h*0.86}" fill="{col}" {K}/>'
            f'<rect x="{x+w*0.87}" y="{y+h*0.14}" width="{w*0.07}" height="{h*0.86}" fill="{col}" {K}/>')


def _chair(x, y, w, h, col="#2f6fd1"):
    """a chair seen from the side, seat at y+h*0.45, back on the left."""
    sy = y + h * 0.45
    return (f'<rect x="{x}" y="{y}" width="{w*0.1}" height="{h}" fill="{col}" {K}/>'
            f'<rect x="{x}" y="{sy}" width="{w}" height="{h*0.1}" rx="3" fill="{col}" {K}/>'
            f'<rect x="{x+w*0.9}" y="{sy}" width="{w*0.1}" height="{h*0.55}" fill="{col}" {K}/>')


def _box_back(x, y, w, h, col="#d9a85b"):
    return f'<polygon points="{x},{y} {x+w*0.12},{y-h*0.18} {x+w*1.12},{y-h*0.18} {x+w},{y}" fill="#a87a3a" {K}/>'


def _box_front(x, y, w, h, col="#d9a85b"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" {K}/>'
            f'<polygon points="{x+w},{y} {x+w*1.12},{y-h*0.18} {x+w*1.12},{y+h*0.82} {x+w},{y+h}" fill="#c08c45" {K}/>')


def _bush(x, y, w, h):
    return "".join(f'<circle cx="{x+w*fx}" cy="{y+h*fy}" r="{h*r}" fill="#4caf50" {K}/>' for fx, fy, r in ((0.25, 0.6, 0.4), (0.75, 0.6, 0.4), (0.5, 0.42, 0.45), (0.5, 0.7, 0.35)))


def _tree(x, y, w, h):
    return (f'<rect x="{x+w*0.42}" y="{y+h*0.45}" width="{w*0.16}" height="{h*0.55}" fill="#8a5a2b" {K}/>'
            f'<ellipse cx="{x+w/2}" cy="{y+h*0.3}" rx="{w*0.48}" ry="{h*0.3}" fill="#4caf50" {K}/>')


_LOW = {}


def _pos_low(kind, s):
    """how far below its center a picture reaches (about), so pos() can rest it ON a surface (picture fixes, 4 Dec)."""
    if kind not in _LOW:
        import re as _re
        try:
            m = pkpic(kind, 0, 1000, 100)
        except Exception:
            m = ""
        ys = []
        for t in _re.finditer(r'<(circle|ellipse)\b[^>]*>', m):
            a = dict(_re.findall(r'(\w+)="([-\d.]+)"', t.group(0)))
            if "cy" in a:
                ys.append(float(a["cy"]) + float(a.get("ry", a.get("r", 0))))
        for t in _re.finditer(r'<(rect|svg)\b[^>]*>', m):
            a = dict(_re.findall(r'(\w+)="([-\d.]+)"', t.group(0)))
            if "y" in a:
                ys.append(float(a["y"]) + float(a.get("height", 0)))
        for t in _re.finditer(r'(?:points|d|y1|y2)="([^"]*)"', m):
            ys += [float(v) for v in _re.findall(r'-?\d+\.?\d*', t.group(1)) if 940 <= float(v) <= 1070]
        ys = [v for v in ys if 940 <= v <= 1070]
        _LOW[kind] = (max(ys) - 1000) / 100 if ys else 0.5
    return _LOW[kind] * s


def pos(item, where, ref, W=260, H=200, s=None, icol=None):
    """one position picture: `item` (a picture kind) placed `where` (on, under, in, behind, front, between, next, beside)
    a `ref` (table, chair, box, cones, bush, tree, trees)."""
    s = s or (H * 0.45 if (ref, where) == ("box", "behind") else H * 0.36)
    gy = H - 6                                  # ground line
    body = f'<line x1="2" y1="{gy}" x2="{W-2}" y2="{gy}" stroke="#9aa3ad" stroke-width="3"/>'
    it = lambda x, y: pkpic(item, x, y, s, icol) if item else ""      # item None: the place alone (to draw in)
    # "on": the item's lowest point rests ON the surface (picture fixes, 4 Dec: it floated above the lid or seat)
    sit = lambda y: y - (_pos_low(item, s) if item else s / 2) + 2
    if ref in ("table", "chair"):
        tw, th = W * 0.62, H * 0.5
        tx, ty = (W - tw) / 2, gy - th
        draw = _table(tx, ty, tw, th) if ref == "table" else _chair(tx, gy - th * 1.5, tw, th * 1.5)
        top = ty if ref == "table" else gy - th * 1.5 + th * 1.5 * 0.45
        if where == "on":
            body += draw + it(W / 2, sit(top))
        elif where == "under":
            body += draw + it(W / 2, gy - s / 2 - 2)
        else:                                    # next to
            body += draw + it(W - s / 2 - 4, gy - s / 2 - 2)
    elif ref == "box":
        bw, bh = W * 0.45, H * 0.36
        bx, by = (W - bw * 1.12) / 2, gy - bh
        if where == "in":
            # picture fixes (4 Dec): sit lower, so the box's front rim hides more than half of it and it reads as IN the
            # box, not on top of it (was half above the rim)
            body += _box_back(bx, by, bw, bh) + it(bx + bw * 0.56, by + s * 0.0) + _box_front(bx, by, bw, bh)
        elif where == "on":
            body += _box_back(bx, by, bw, bh) + f'<polygon points="{bx},{by} {bx+bw*0.12},{by-bh*0.18} {bx+bw*1.12},{by-bh*0.18} {bx+bw},{by}" fill="#e8c07a" {K}/>' + _box_front(bx, by, bw, bh) + it(bx + bw * 0.56, sit(by - bh * 0.09))
        elif where == "behind":                  # at the back, peeking out at the side: part hidden, not in
            body += it(bx + bw * 1.1, gy - bh * 0.22 - s / 2) + _box_back(bx, by, bw, bh) + f'<polygon points="{bx},{by} {bx+bw*0.12},{by-bh*0.18} {bx+bw*1.12},{by-bh*0.18} {bx+bw},{by}" fill="#e8c07a" {K}/>' + _box_front(bx, by, bw, bh)
        elif where == "front":
            # picture fixes (4 Dec): the box stands further back on a floor, and the item stands on the floor nearer to us,
            # lower than the box and off to one side, so it is plainly in front of the box (not read as inside it)
            fy = gy - s * 0.42                          # the box's base: further back
            by = fy - bh
            body = (f'<polygon points="2,{gy} {W-2},{gy} {W-12},{fy-4} 12,{fy-4}" fill="#eef0f3"/>'
                    f'<line x1="2" y1="{gy}" x2="{W-2}" y2="{gy}" stroke="#9aa3ad" stroke-width="3"/>')
            body += _box_back(bx, by, bw, bh) + f'<polygon points="{bx},{by} {bx+bw*0.12},{by-bh*0.18} {bx+bw*1.12},{by-bh*0.18} {bx+bw},{by}" fill="#e8c07a" {K}/>' + _box_front(bx, by, bw, bh)
            ix = max(s / 2 + 4, bx + bw * 0.02)
            body += f'<ellipse cx="{ix}" cy="{gy-3}" rx="{s*0.42}" ry="{s*0.08}" fill="#c9ccd1"/>' + it(ix, gy - s / 2 - 3)
        else:                                    # next to
            bx = 8
            body += _box_back(bx, by, bw, bh) + _box_front(bx, by, bw, bh) + it(W - s / 2 - 8, gy - s / 2 - 2)
    elif ref in ("cones", "trees"):
        cw = H * 0.5 if ref == "cones" else W * 0.26
        x1, x2 = W * 0.22, W * 0.78
        draw = ""
        for x in (x1, x2):
            draw += pkpic("cone", x, gy - cw / 2, cw) if ref == "cones" else _tree(x - cw / 2, gy - H * 0.85, cw, H * 0.85)
        if where == "between":
            body += draw + it(W / 2, gy - s / 2 - 2)
        else:                                    # next to (outside, on the left)
            body += draw.replace('', '') + it(s / 2 + 2, gy - s / 2 - 2)
    elif ref in ("bush", "tree"):
        bw, bh = W * 0.55, H * 0.7
        bx, by = (W - bw) / 2, gy - bh
        draw = _bush(bx, by, bw, bh) if ref == "bush" else _tree(bx, gy - H * 0.95, bw, H * 0.95)
        if where == "behind":
            body += it(bx + bw * 0.86, by + bh * 0.18) + draw if ref == "bush" else it(bx + bw * 0.5, gy - s * 0.55) + draw
        else:                                    # in front of
            body += draw + it(bx + bw * 0.5, gy - s / 2 + 2)
    return svg._svg(W, H, body)


# ---------- capacity, mass ----------
def container(kind, level, s=120, col=None):
    """a cup, bucket, bottle or pitcher with water (level 0 = empty .. 1 = full)."""
    W, H = s * 0.8, s
    body = ""
    if kind == "bottle":
        x0, x1, top = W * 0.18, W * 0.82, H * 0.3
        wy = top + (H - 6 - top) * (1 - level)
        body += f'<clipPath id="bt{int(level*100)}{s}"><rect x="{x0}" y="{top}" width="{x1-x0}" height="{H-6-top}" rx="10"/></clipPath>'
        body += f'<rect x="{x0}" y="{wy}" width="{x1-x0}" height="{H-6-wy}" fill="#7cc4f0" clip-path="url(#bt{int(level*100)}{s})"/>' if level > 0 else ""
        body += (f'<path d="M{W*0.4},{H*0.06} L{W*0.4},{H*0.18} Q{x0},{H*0.22} {x0},{top} L{x0},{H-16} Q{x0},{H-6} {x0+10},{H-6} L{x1-10},{H-6} Q{x1},{H-6} {x1},{H-16} '
                 f'L{x1},{top} Q{x1},{H*0.22} {W*0.6},{H*0.18} L{W*0.6},{H*0.06} Z" fill="none" stroke="{INK}" stroke-width="2.6"/>'
                 f'<rect x="{W*0.37}" y="2" width="{W*0.26}" height="{H*0.07}" rx="3" fill="{col or BLU}" {K}/>')
    else:                                        # cup or bucket: wider at the top
        tl, tr, bl, br, top = W * 0.08, W * 0.92, W * 0.2, W * 0.8, H * 0.22
        bot = H - 6
        wy = top + (bot - top) * (1 - level)
        f = lambda y: (tl + (bl - tl) * (y - top) / (bot - top), tr + (br - tr) * (y - top) / (bot - top))
        if level > 0:
            a, b = f(wy)
            body += f'<polygon points="{a},{wy} {b},{wy} {br},{bot} {bl},{bot}" fill="#7cc4f0"/>'
        body += f'<polygon points="{tl},{top} {tr},{top} {br},{bot} {bl},{bot}" fill="none" stroke="{INK}" stroke-width="2.6"/>'
        if kind == "bucket":
            body += f'<path d="M{tl+4},{top} Q{W/2},{-H*0.15} {tr-4},{top}" fill="none" stroke="{INK}" stroke-width="2.6"/>'
            body += f'<line x1="{tl}" y1="{top}" x2="{tr}" y2="{top}" stroke="{col or RED}" stroke-width="7"/>'
        else:
            body += f'<path d="M{tr-4},{top+H*0.12} Q{W+8},{top+H*0.12} {W+4},{top+H*0.35} Q{W+2},{top+H*0.5} {tr-W*0.06},{top+H*0.5}" fill="none" stroke="{INK}" stroke-width="2.6"/>'
    return svg._svg(W + (14 if kind == "cup" else 4), H, body)


def balance(left, right, heavy="left", s=110, W=None, col=(None, None)):
    """a balance: two pans; the heavier side is down. Big objects (s) so it reads on a PK4 sheet; col = colors of the 2 objects."""
    W = W or s * 3.3
    tilt = s * 0.2 if heavy == "left" else -s * 0.2
    cy = s + abs(tilt) - 14                                  # room above the raised pan for its object
    off = W / 2 - s * 0.62 - 6                               # pan centres sit inside the picture
    cx = W / 2
    lx, ly = cx - off, cy + tilt
    rx, ry = cx + off, cy - tilt
    body = (f'<polygon points="{cx-26},{cy+s*0.75} {cx+26},{cy+s*0.75} {cx+7},{cy} {cx-7},{cy}" fill="#888" {K}/>'
            f'<line x1="{lx}" y1="{ly}" x2="{rx}" y2="{ry}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="8" fill="{INK}"/>')
    for x, y, k, c in ((lx, ly, left, col[0]), (rx, ry, right, col[1])):
        body += (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+18}" stroke="{INK}" stroke-width="2"/>'
                 f'<path d="M{x-s*0.62},{y+18} L{x+s*0.62},{y+18} Q{x},{y+42} {x-s*0.62},{y+18} Z" fill="#c9ccd1" {K}/>')
        # the object sits IN its pan (picture fixes, 4 Dec): its lowest point rests on the pan floor, the pan's front
        # lip is drawn again on top so the object is inside the pan, not floating above it
        b = pic_bottom(k, s)
        body += pkpic(k, x, y + 27 - b, s, c)
        body += f'<path d="M{x-s*0.62},{y+18} Q{x},{y+42} {x+s*0.62},{y+18}" fill="none" stroke="{INK}" stroke-width="2.6"/>'
    return svg._svg(W, cy + s * 0.75 + 6, body)


_BOT = {}


def pic_bottom(kind, s):
    """how far below its centre a picture reaches (about), so it can be stood on a line or in a pan."""
    if kind not in _BOT:
        try:
            m = pkpic(kind, 0, 1000, 100)
        except Exception:
            m = ""
        ys = []
        for t in re.finditer(r'<(circle|ellipse)\b[^>]*>', m):
            a = dict(re.findall(r'(\w+)="([-\d.]+)"', t.group(0)))
            if "cy" in a:
                ys.append(float(a["cy"]) + float(a.get("ry", a.get("r", 0))))
        for t in re.finditer(r'<rect\b[^>]*>', m):
            a = dict(re.findall(r'(\w+)="([-\d.]+)"', t.group(0)))
            if "y" in a:
                ys.append(float(a["y"]) + float(a.get("height", 0)))
        for t in re.finditer(r'<svg\b[^>]*>', m):
            a = dict(re.findall(r'(\w+)="([-\d.]+)"', t.group(0)))
            if "y" in a:
                ys.append(float(a["y"]) + float(a.get("height", 0)))
        for t in re.finditer(r'(?:points|d|y1|y2)="([^"]*)"', m):
            ys += [float(v) for v in re.findall(r'-?\d+\.?\d*', t.group(1)) if 940 <= float(v) <= 1070]
        ys = [v for v in ys if 940 <= v <= 1070]
        _BOT[kind] = (max(ys) - 1000) / 100 if ys else 0.5
    return _BOT[kind] * s


# ---------- numbers ----------
def plate(pts, s=170, dot=None):
    """a paper dot plate: pts are dot centers in units -1..1."""
    r = s / 2
    body = (f'<circle cx="{r+4}" cy="{r+4}" r="{r}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
            f'<circle cx="{r+4}" cy="{r+4}" r="{r*0.8}" fill="none" stroke="#c9ccd1" stroke-width="2"/>')
    body += "".join(f'<circle cx="{r+4+x*r*0.55}" cy="{r+4+y*r*0.55}" r="{r*0.12}" fill="{dot or RED}"/>' for x, y in pts)
    return svg._svg(s + 8, s + 8, body)


PLATES = {"4sq": [(-0.6, -0.6), (0.6, -0.6), (-0.6, 0.6), (0.6, 0.6)], "4line": [(-1.1, 0), (-0.37, 0), (0.37, 0), (1.1, 0)],
          "4T": [(-0.8, -0.5), (0, -0.5), (0.8, -0.5), (0, 0.55)], "4L": [(-0.5, -0.9), (-0.5, -0.1), (-0.5, 0.7), (0.4, 0.7)],
          "4diam": [(0, -0.85), (-0.8, 0), (0.8, 0), (0, 0.85)], "4zig": [(-0.9, 0.3), (-0.3, -0.4), (0.3, 0.3), (0.9, -0.4)],
          "5dice": [(-0.7, -0.7), (0.7, -0.7), (0, 0), (-0.7, 0.7), (0.7, 0.7)], "5line": [(-1.2, 0), (-0.6, 0), (0, 0), (0.6, 0), (1.2, 0)],
          "5pyr": [(0, -0.75), (-0.45, 0), (0.45, 0), (-0.9, 0.75), (0.9, 0.75)], "5W": [(-1, -0.5), (-0.5, 0.45), (0, -0.5), (0.5, 0.45), (1, -0.5)],
          "5scat": [(-0.8, -0.5), (0.2, -0.9), (0.9, -0.1), (-0.3, 0.35), (0.5, 0.8)], "5cross": [(0, -0.8), (-0.8, 0), (0, 0), (0.8, 0), (0, 0.8)],
          "3line": [(-0.8, 0), (0, 0), (0.8, 0)], "3tri": [(0, -0.6), (-0.6, 0.5), (0.6, 0.5)]}


def hand(n, s=150, col=None, tone=None, side="R"):
    """a hand with n fingers up (0 = fist), s px tall: the APPROVED hand set (Tim, 4 Dec), from the shared module
    lessons/_kit/hands.py. Tones light, brown and dark take turns, so a page shows mixed hands (DESIGN_RULES 4).
    (col is ignored: the old flat hand's color.)"""
    import hands
    return hands.hand_svg(n, tone=tone, side=side, h=s)


def np_pic(s):
    """any picture (an svg string) fitted into the 100 x 100 card the no-pencil board and cards.pdf draw
    (set_nopencil pics={name: np_pic(...)}): so a "3 balls" card shows 3 balls, as on the slide."""
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s.strip())
    return (f'<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">'
            f'<svg x="3" y="3" width="94" height="94" viewBox="{vb}">{inner}</svg></svg>')


def fiveframe(n, kind="counter", s=70, col=None, ghost=0, write=False):
    """a five frame with n pictures in the first boxes; ghost = extra dashed circles (a place to draw 1 more)."""
    body = ""
    for i in range(5):
        x = 4 + i * s
        body += f'<rect x="{x}" y="4" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        if i < n:
            body += pkpic(kind, x + s / 2, 4 + s / 2, s * 0.78, col)
    out = svg._svg(5 * s + 8, s + 8, body)
    return _w(out) if write else out


def track(lo=1, hi=5, s=70, ring=(), fill=None, write=False):
    """a big number track; numbers in ring are circled in blue; fill = {number: color}."""
    body = ""
    for i, v in enumerate(range(lo, hi + 1)):
        x = 4 + i * s
        f = (fill or {}).get(v, "white")
        body += (f'<rect x="{x}" y="4" width="{s}" height="{s}" fill="{f}" stroke="{INK}" stroke-width="2.6"/>'
                 f'<text x="{x+s/2}" y="{4+s*0.72}" {_F} font-size="{s*0.6}" font-weight="700" text-anchor="middle">{v}</text>')
        if v in ring:
            body += f'<circle cx="{x+s/2}" cy="{4+s/2}" r="{s*0.42}" fill="none" stroke="{BLU}" stroke-width="4"/>'
    out = svg._svg((hi - lo + 1) * s + 8, s + 8, body)
    return _w(out) if write else out


def trace_num(n, h=150):
    """a big dotted numeral to trace."""
    w = h * 0.7
    return svg._svg(w, h, f'<text x="{w/2}" y="{h*0.86}" {_F} font-size="{h}" font-weight="400" text-anchor="middle" fill="none" stroke="#666" stroke-width="4" stroke-dasharray="8 6">{n}</text>')


def cake(n, s=220, card=None):
    """a birthday cake with n candles (and, if card, a birthday card with that numeral beside it)."""
    W, H = s, s * 0.85
    body = (f'<rect x="{W*0.1}" y="{H*0.5}" width="{W*0.8}" height="{H*0.4}" rx="10" fill="#f6b8d0" {K}/>'
            f'<path d="M{W*0.1},{H*0.6} Q{W*0.2},{H*0.7} {W*0.3},{H*0.6} Q{W*0.4},{H*0.7} {W*0.5},{H*0.6} Q{W*0.6},{H*0.7} {W*0.7},{H*0.6} Q{W*0.8},{H*0.7} {W*0.9},{H*0.6}" fill="none" stroke="white" stroke-width="5"/>'
            f'<rect x="{W*0.04}" y="{H*0.9}" width="{W*0.92}" height="{H*0.07}" rx="4" fill="#ddd" {K}/>')
    for i in range(n):
        x = W * 0.5 + (i - (n - 1) / 2) * W * 0.15
        body += (f'<rect x="{x-W*0.025}" y="{H*0.28}" width="{W*0.05}" height="{H*0.22}" fill="{[BLU, YEL, GRN, PUR, ORG][i % 5]}" {K}/>'
                 f'<path d="M{x},{H*0.12} Q{x+W*0.04},{H*0.22} {x},{H*0.27} Q{x-W*0.04},{H*0.22} {x},{H*0.12} Z" fill="#ffb300" stroke="{ORG}" stroke-width="1.4"/>')
    out = svg._svg(W, H, body)
    if card is not None:
        out = side(numcard(card, w=90, h=110, fs=72, fill="#fff3c4"), out, gap=30)
    return out


def towers(ns, s=36, gap=26, missing=None):
    """cube towers standing on one line (a staircase); a None height leaves a dashed gap."""
    H = max(n for n in ns if n) * s
    body = ""
    for i, n in enumerate(ns):
        x = 4 + i * (s + gap)
        if n is None:
            body += f'<rect x="{x}" y="{4}" width="{s}" height="{H}" fill="none" stroke="#9aa3ad" stroke-width="2" stroke-dasharray="6 5"/>'
            body += f'<text x="{x+s/2}" y="{4+H/2+12}" {_F} font-size="34" font-weight="700" fill="#9aa3ad" text-anchor="middle">?</text>'
            continue
        for j in range(n):
            body += f'<rect x="{x}" y="{4+H-(j+1)*s}" width="{s}" height="{s}" fill="{[RED, BLU, GRN, YEL, PUR][i % 5]}" {K}/>'
    return svg._svg(8 + len(ns) * (s + gap) - gap, H + 8, body)


def pattern(kinds, s=70, gap=14, col=None):
    """a repeating pattern in a row, then an empty dashed box for what comes next."""
    cols = col if isinstance(col, (list, tuple)) else [col] * len(kinds)
    body = "".join(pkpic(k, 4 + s / 2 + i * (s + gap), 4 + s / 2, s, c) for i, (k, c) in enumerate(zip(kinds, cols)))
    x = 4 + len(kinds) * (s + gap)
    body += (f'<rect x="{x}" y="4" width="{s}" height="{s}" rx="10" fill="white" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
             f'<text x="{x+s/2}" y="{4+s*0.72}" {_F} font-size="{s*0.6}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>')
    return svg._svg(x + s + 4, s + 8, body)


def bag(n_out=0, kind="cube", s=180, col=None):
    """a cloth bag (contents hidden) with n_out pictures beside it, just taken out."""
    body = (f'<path d="M{s*0.28},{s*0.25} Q{s*0.02},{s*0.55} {s*0.1},{s*0.88} Q{s*0.5},{s*1.02} {s*0.9},{s*0.88} Q{s*0.98},{s*0.55} {s*0.72},{s*0.25} Z" fill="#e8d3a8" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{s*0.26},{s*0.24} Q{s*0.5},{s*0.32} {s*0.74},{s*0.24}" fill="none" stroke="{RED}" stroke-width="5"/>')
    W = s
    for i in range(n_out):
        body += pkpic(kind, s + 50 + i * 70, s * 0.7, 56, col)
        W = s + 90 + i * 70
    if n_out:
        body += f'<path d="M{s*0.8},{s*0.4} Q{s+20},{s*0.25} {s+36},{s*0.52}" fill="none" stroke="{BLU}" stroke-width="4" marker-end=""/><polygon points="{s+30},{s*0.5} {s+44},{s*0.5} {s+38},{s*0.6}" fill="{BLU}"/>'
    return svg._svg(W, s, body)
