"""Shared drawings for the PK4 (WRM Reception) lessons of weeks 7 and 8: Autumn Block 4 Steps 3 and 4
(Shapes in the environment, Describe position) and Autumn Block 5 Steps 1 to 5 (Find 4 and 5, Subitise 4 and 5,
Represent 4 and 5, 1 more, 1 less).
Not a lesson (name starts with _). Big, simple, uncluttered pictures for 4-year-olds (SPED / ELL): rows of
objects, dice faces, labelled picture panels, numeral cards, hoops, match-with-a-line layouts, a feely bag,
cube shapes and empty boxes to draw in."""
import math
import random
import re
import svg
from defs._k_w10 import kpic, HOOP
from defs._k_addition import RED, YEL, GRN, BLU, BRN, ORG, K
from defs._w07_k import _place, _size, _w

_F = 'font-family="Andika, sans-serif"'
INK = "#222"
PNK, PUR = "#e85d9a", "#7b4bb7"
HEAD = "#dcebfa"


# ---------- pictures ----------
def pkpic(kind, cx, cy, s=50, col=None):
    """one picture centred at (cx, cy), about s wide: every kpic kind plus chick, strawberry, pencil, duck,
    fish, flower, button, dot."""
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
    """n pictures in a dice pattern (no dice outline)."""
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


def side(*svgs, gap=36, write=False, valign="middle"):
    """svgs side by side, centred on one middle line."""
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
    """svgs one under another, centred."""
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


def caption(inner, text, fs=26, gap=12):
    """a picture with a word under it."""
    w, h = _size(inner)
    W = max(w, len(text) * fs * 0.55)
    body = _place(inner, (W - w) / 2, 0) + f'<text x="{W/2}" y="{h+gap+fs*0.8}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{text}</text>'
    return svg._svg(W, h + gap + fs * 1.1, body)


def match(lefts, rights, gap=70, vgap=26, write=True):
    """match with a line: picture cards down the left, numeral cards down the right, a big dot beside each to join."""
    L = [frame(s, pad=10) for s in lefts]
    R = [numcard(n, w=80, h=86, fs=58) for n in rights]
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
        body += (f'<rect x="{x+w/2-36}" y="4" width="72" height="80" rx="10" fill="#fde2ef" stroke="{INK}" stroke-width="2.4"/>'
                 f'<text x="{x+w/2}" y="{4+40+fs*0.36}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{lab}</text>'
                 f'<ellipse cx="{x+w/2}" cy="{100+h/2}" rx="{w/2}" ry="{h/2}" fill="white" stroke="{HOOP}" stroke-width="8"/>')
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
    """a group with a loop drawn round it (altogether)."""
    w, h = _size(inner)
    body = _place(inner, pad, pad) + f'<rect x="4" y="4" width="{w+2*pad-8}" height="{h+2*pad-8}" rx="{(h+2*pad)/2-4}" fill="none" stroke="{col}" stroke-width="4"/>'
    return svg._svg(w + 2 * pad, h + 2 * pad, body)


def touch_count(kind, n, s=64, gap=22, col=None):
    """pictures in a line with the counting numbers 1, 2, 3 ... under them (modelling touch and count)."""
    body = _pics(kind, [(6 + s / 2 + i * (s + gap), 6 + s / 2) for i in range(n)], s, col)
    body += "".join(f'<text x="{6+s/2+i*(s+gap)}" y="{s+46}" {_F} font-size="30" font-weight="700" fill="{BLU}" text-anchor="middle">{i+1}</text>'
                    for i in range(n))
    return svg._svg(12 + n * (s + gap) - gap, s + 56, body)
