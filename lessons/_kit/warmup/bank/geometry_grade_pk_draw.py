"""Pictures for the Pre-K 4 geometry lessons that bank/geometry.py does not make (geometry_grade_pk.py): repeating
patterns (rows of shapes, beads on a string), simple maps with places and a path, a map and its model, shapes in a row
or a column (position words), towers of blocks and little scenes to copy. Our own SVG in the PK lessons' plain style.

Every thing the answer is read from carries a data attribute, so solve() reads the picture again:
  <g data-k="star"> one shape in a pattern row (data-blank="1": the empty box to fill)
  <g data-p="tree" data-cx= data-cy=> one place on a map, or one thing in a scene or a model (in order, left to right)
  <polyline class="route" points=...> the path on a map (from its start to its end)
  <g data-s="circle" data-cx= data-cy=> one shape in a picture of shapes (position words)
  <g data-b="square" data-lv="0"> one block in a tower (level 0 at the bottom)
Things to compare (choices) are drawn in one fixed cell size, so the paper lays them out at one scale.
"""
import math

F = 'font-family="Andika, sans-serif"'
INK = '#222'
RED, YEL, BLU, GRN, ORG, PUR, BRN = '#d62828', '#f2c300', '#2f6fd1', '#3f9a4a', '#ef8a1d', '#8e5bc5', '#8a5a2b'
GRASS, ROAD = '#cfe8c0', '#b9b9b9'
TOKENS = ['circle', 'square', 'triangle', 'star']           # each shape always has its own color too
TCOL = {'circle': RED, 'square': BLU, 'triangle': YEL, 'star': GRN}


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">{body}</svg>'


def text(x, y, t, fs=26, fill=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="700" fill="{fill}" text-anchor="middle">{t}</text>'


def _pp(P):
    return ' '.join(f'{x:.1f},{y:.1f}' for x, y in P)


# ---------------------------------------------------------------- shapes (tokens)
def shape_body(k, cx, cy, s):
    r = s * .44
    st = f'stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"'
    if k == 'circle': return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{TCOL[k]}" {st}/>'
    if k == 'square': return f'<rect x="{cx - r * .88:.1f}" y="{cy - r * .88:.1f}" width="{r * 1.76:.1f}" height="{r * 1.76:.1f}" fill="{TCOL[k]}" {st}/>'
    if k == 'triangle': return f'<polygon points="{_pp([(cx, cy - r), (cx + r * 1.08, cy + r * .82), (cx - r * 1.08, cy + r * .82)])}" fill="{TCOL[k]}" {st}/>'
    if k == 'star':
        P = [(cx + (r * 1.08 if i % 2 == 0 else r * .46) * math.cos(math.radians(-90 + 36 * i)),
              cy + .06 * r + (r * 1.08 if i % 2 == 0 else r * .46) * math.sin(math.radians(-90 + 36 * i))) for i in range(10)]
        return f'<polygon points="{_pp(P)}" fill="{TCOL[k]}" {st}/>'
    raise ValueError(k)


def token(k, cx, cy, s):
    return f'<g data-k="{k}">{shape_body(k, cx, cy, s)}</g>'


def blank(cx, cy, s):
    a = s * .92
    return (f'<g data-blank="1"><rect x="{cx - a / 2:.1f}" y="{cy - a / 2:.1f}" width="{a:.1f}" height="{a:.1f}" rx="8" fill="#f3f6fb" '
            f'stroke="{INK}" stroke-width="2.4" stroke-dasharray="7 5"/></g>')


def row(seq, s=54, gap=12, blank_at=None, beads=False):
    """A pattern row: shapes left to right (None: an empty dashed box to fill). blank_at: one more empty box at the
    end (blank_at=len(seq)). beads=True: the shapes are beads on a string."""
    cells = list(seq) + ([None] if blank_at is not None and blank_at >= len(seq) else [])
    p = s + gap
    W, H = 8 + len(cells) * p - gap, s + 16
    b = ''
    if beads:
        b += f'<path d="M4,{H / 2 - 6:.1f} Q{W / 2:.1f},{H / 2 + 10:.1f} {W - 4:.1f},{H / 2 - 6:.1f}" fill="none" stroke="#6b3e1d" stroke-width="3"/>'
    for i, k in enumerate(cells):
        cx, cy = 4 + s / 2 + i * p, H / 2
        b += blank(cx, cy, s) if k is None else token(k, cx, cy, s)
    return svg(W, H, b)


def one(k, s=60):
    """one shape to circle (all choices the same size)."""
    return svg(s + 12, s + 12, token(k, (s + 12) / 2, (s + 12) / 2, s))


# ---------------------------------------------------------------- places (map icons), about s wide
def icon(kind, cx, cy, s):
    h = s / 2
    st = f'stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"'
    if kind == 'house':
        return (f'<rect x="{cx - h * .7:.1f}" y="{cy - h * .1:.1f}" width="{h * 1.4:.1f}" height="{h * .95:.1f}" fill="#f6d36b" {st}/>'
                f'<polygon points="{_pp([(cx - h * .9, cy - h * .1), (cx, cy - h * .9), (cx + h * .9, cy - h * .1)])}" fill="{RED}" {st}/>'
                f'<rect x="{cx - h * .17:.1f}" y="{cy + h * .3:.1f}" width="{h * .34:.1f}" height="{h * .55:.1f}" fill="{BRN}" {st}/>')
    if kind == 'tree':
        return (f'<rect x="{cx - h * .14:.1f}" y="{cy + h * .15:.1f}" width="{h * .28:.1f}" height="{h * .75:.1f}" fill="{BRN}" {st}/>'
                f'<circle cx="{cx:.1f}" cy="{cy - h * .25:.1f}" r="{h * .62:.1f}" fill="{GRN}" {st}/>')
    if kind == 'pond':
        return (f'<ellipse cx="{cx:.1f}" cy="{cy + h * .1:.1f}" rx="{h * .92:.1f}" ry="{h * .55:.1f}" fill="#8cc8f0" {st}/>'
                f'<path d="M{cx - h * .5:.1f},{cy:.1f} q{h * .12:.1f},-{h * .12:.1f} {h * .25:.1f},0 q{h * .12:.1f},{h * .12:.1f} {h * .25:.1f},0" fill="none" stroke="#2f6fd1" stroke-width="2"/>'
                f'<path d="M{cx - h * .1:.1f},{cy + h * .3:.1f} q{h * .12:.1f},-{h * .12:.1f} {h * .25:.1f},0 q{h * .12:.1f},{h * .12:.1f} {h * .25:.1f},0" fill="none" stroke="#2f6fd1" stroke-width="2"/>')
    if kind == 'car':
        return (f'<path d="M{cx - h * .9:.1f},{cy + h * .35:.1f} L{cx - h * .9:.1f},{cy:.1f} L{cx - h * .5:.1f},{cy - h * .05:.1f} L{cx - h * .3:.1f},{cy - h * .45:.1f} '
                f'L{cx + h * .35:.1f},{cy - h * .45:.1f} L{cx + h * .6:.1f},{cy - h * .05:.1f} L{cx + h * .9:.1f},{cy:.1f} L{cx + h * .9:.1f},{cy + h * .35:.1f} Z" fill="{BLU}" {st}/>'
                f'<circle cx="{cx - h * .5:.1f}" cy="{cy + h * .4:.1f}" r="{h * .2:.1f}" fill="#333" {st}/>'
                f'<circle cx="{cx + h * .5:.1f}" cy="{cy + h * .4:.1f}" r="{h * .2:.1f}" fill="#333" {st}/>')
    if kind == 'slide':
        return (f'<line x1="{cx - h * .6:.1f}" y1="{cy + h * .8:.1f}" x2="{cx - h * .6:.1f}" y2="{cy - h * .7:.1f}" stroke="{INK}" stroke-width="4"/>'
                f'<line x1="{cx - h * .25:.1f}" y1="{cy + h * .8:.1f}" x2="{cx - h * .25:.1f}" y2="{cy - h * .7:.1f}" stroke="{INK}" stroke-width="4"/>'
                + ''.join(f'<line x1="{cx - h * .6:.1f}" y1="{cy + h * y:.1f}" x2="{cx - h * .25:.1f}" y2="{cy + h * y:.1f}" stroke="{INK}" stroke-width="3"/>' for y in (.45, .1, -.25))
                + f'<path d="M{cx - h * .25:.1f},{cy - h * .7:.1f} Q{cx + h * .2:.1f},{cy - h * .5:.1f} {cx + h * .35:.1f},{cy + h * .3:.1f} L{cx + h * .9:.1f},{cy + h * .8:.1f} '
                  f'L{cx + h * .6:.1f},{cy + h * .8:.1f} L{cx + h * .1:.1f},{cy + h * .35:.1f} Q{cx - h * .05:.1f},{cy - h * .3:.1f} {cx - h * .25:.1f},{cy - h * .4:.1f} Z" fill="{ORG}" {st}/>')
    if kind == 'flower':
        pet = ''.join(f'<circle cx="{cx + h * .36 * math.cos(math.radians(a)):.1f}" cy="{cy - h * .35 + h * .36 * math.sin(math.radians(a)):.1f}" r="{h * .26:.1f}" fill="#f28cb8" {st}/>'
                      for a in range(0, 360, 72))
        return (f'<line x1="{cx:.1f}" y1="{cy - h * .2:.1f}" x2="{cx:.1f}" y2="{cy + h * .9:.1f}" stroke="{GRN}" stroke-width="5"/>'
                + pet + f'<circle cx="{cx:.1f}" cy="{cy - h * .35:.1f}" r="{h * .2:.1f}" fill="{YEL}" {st}/>')
    raise ValueError(kind)


PLACES = ['house', 'tree', 'pond', 'car', 'slide', 'flower']
PLACE_WORD = {'house': 'the house', 'tree': 'the tree', 'pond': 'the pond', 'car': 'the car', 'slide': 'the slide',
              'flower': 'the flowers'}


def place(kind, cx, cy, s):
    return f'<g data-p="{kind}" data-cx="{cx:.0f}" data-cy="{cy:.0f}">{icon(kind, cx, cy, s)}</g>'


def place_one(kind, s=80):
    """one place to circle (all choices the same size)."""
    return svg(s + 16, s + 16, place(kind, (s + 16) / 2, (s + 16) / 2, s))


def _road(x, y, w, h):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{ROAD}" stroke="{INK}" stroke-width="2"/>'
            f'<line x1="{x + 8:.1f}" y1="{y + h / 2:.1f}" x2="{x + w - 8:.1f}" y2="{y + h / 2:.1f}" stroke="#fff" stroke-width="4" stroke-dasharray="16 12"/>')


def map_grid(top, bottom=None, s=78, cw=130):
    """A map from above: places in a row above a road (and a second row below it). Returns the SVG."""
    n = len(top)
    W = n * cw + 20
    ph = s + 30
    H = ph + 46 + (ph if bottom else 0) + 8
    b = f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="10" fill="{GRASS}" stroke="{INK}" stroke-width="2.5"/>'
    b += _road(2, ph + 4, W - 4, 42)
    for i, k in enumerate(top):
        b += place(k, 10 + cw / 2 + i * cw, 4 + ph / 2, s)
    for i, k in enumerate(bottom or []):
        b += place(k, 10 + cw / 2 + i * cw, ph + 50 + ph / 2, s)
    return svg(W, H, b)


def kid(cx, base, h):
    """a child (the start of a path), standing on base, h tall."""
    r = h * .16
    return (f'<g data-start="1"><circle cx="{cx:.1f}" cy="{base - h + r:.1f}" r="{r:.1f}" fill="#e9b98f" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M{cx - h * .2:.1f},{base - h * .25:.1f} L{cx - h * .17:.1f},{base - h + 2.2 * r:.1f} L{cx + h * .17:.1f},{base - h + 2.2 * r:.1f} L{cx + h * .2:.1f},{base - h * .25:.1f} Z" fill="{PUR}" stroke="{INK}" stroke-width="2"/>'
            f'<line x1="{cx - h * .08:.1f}" y1="{base - h * .25:.1f}" x2="{cx - h * .1:.1f}" y2="{base:.1f}" stroke="{INK}" stroke-width="4"/>'
            f'<line x1="{cx + h * .08:.1f}" y1="{base - h * .25:.1f}" x2="{cx + h * .1:.1f}" y2="{base:.1f}" stroke="{INK}" stroke-width="4"/></g>')


def map_path(places, end, from_left=True, s=78, cw=130):
    """A map: places in a row above a road, a child at one end of the road and a dashed path along the road that
    turns up into place `end` (an index)."""
    n = len(places)
    kidw = 56
    W = n * cw + 20 + kidw
    ph = s + 30
    H = ph + 46 + 8
    x0 = 10 + (kidw if from_left else 0)
    b = f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="10" fill="{GRASS}" stroke="{INK}" stroke-width="2.5"/>'
    b += _road(2, ph + 4, W - 4, 42)
    for i, k in enumerate(places):
        b += place(k, x0 + cw / 2 + i * cw, 4 + ph / 2, s)
    ry = ph + 25
    sx = 30 if from_left else W - 30
    tx = x0 + cw / 2 + end * cw
    pts = [(sx, ry), (tx, ry), (tx, 4 + ph / 2 + s * .5)]
    b += f'<polyline class="route" points="{_pp(pts)}" fill="none" stroke="{ORG}" stroke-width="7" stroke-dasharray="14 9" stroke-linejoin="round"/>'
    ex, ey = pts[-1]
    b += f'<polygon points="{_pp([(ex, ey - 12), (ex - 12, ey + 8), (ex + 12, ey + 8)])}" fill="{ORG}" stroke="{INK}" stroke-width="1.5"/>'
    b += kid(sx, ph + 2, 66)
    return svg(W, H, b)


def board(places, s=70, cw=104, model=False):
    """places in a row on a flat map (model=False: green, from above) or on a model (a wooden board with an edge)."""
    n = len(places)
    W = n * cw + 16
    H = s + 30 + (22 if model else 0)
    b = ''
    if model:
        b += (f'<polygon points="{_pp([(14, 4), (W - 2, 4), (W - 14, s + 28), (2, s + 28)])}" fill="#a8d79a" stroke="{INK}" stroke-width="2.4"/>'
              f'<rect x="2" y="{s + 28}" width="{W - 16}" height="20" fill="#b07a45" stroke="{INK}" stroke-width="2.4"/>'
              f'<polygon points="{_pp([(W - 14, s + 28), (W - 2, 4), (W - 2, 24), (W - 14, s + 48)])}" fill="#8a5a2b" stroke="{INK}" stroke-width="2.4"/>')
    else:
        b += f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="8" fill="{GRASS}" stroke="{INK}" stroke-width="2.4"/>'
    for i, k in enumerate(places):
        b += place(k, 8 + cw / 2 + i * cw, 4 + (s + 24) / 2, s)
    return svg(W, H, b)


def scene(places, s=70, cw=96):
    """things in a row on the ground (a scene to copy)."""
    n = len(places)
    W, H = n * cw + 16, s + 34
    b = (f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="10" fill="#eef6ff" stroke="#8a8a8a" stroke-width="2"/>'
         f'<line x1="6" y1="{s + 20}" x2="{W - 6}" y2="{s + 20}" stroke="{BRN}" stroke-width="4"/>')
    for i, k in enumerate(places):
        b += place(k, 8 + cw / 2 + i * cw, 6 + s / 2 + 4, s)
    return svg(W, H, b)


# ---------------------------------------------------------------- shapes in a row or a column (position words)
def arrangement(cells, vertical=False, s=64, gap=26):
    """shapes in a row (left to right) or a column (top to bottom)."""
    p = s + gap
    n = len(cells)
    W, H = (s + 24, 12 + n * p - gap) if vertical else (12 + n * p - gap, s + 24)
    b = f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="10" fill="#fffdf4" stroke="#8a8a8a" stroke-width="2"/>'
    for i, k in enumerate(cells):
        cx, cy = (W / 2, 6 + s / 2 + i * p) if vertical else (6 + s / 2 + i * p, H / 2)
        b += f'<g data-s="{k}" data-cx="{cx:.0f}" data-cy="{cy:.0f}">{shape_body(k, cx, cy, s)}</g>'
    return svg(W, H, b)


# ---------------------------------------------------------------- towers of blocks
def tower(blocks, s=56, W=110):
    """a tower of blocks (blocks[0] at the bottom) on the floor; every tower is drawn in the same W x H cell."""
    H = 3 * s + 24
    b = f'<line x1="4" y1="{H - 8}" x2="{W - 4}" y2="{H - 8}" stroke="{BRN}" stroke-width="5"/>'
    for i, k in enumerate(blocks):
        cy = H - 8 - s / 2 - i * s
        b += f'<g data-b="{k}" data-lv="{i}">{shape_body(k, W / 2, cy + (s * .08 if k == "triangle" else 0), s * 1.06)}</g>'
    return svg(W, H, b)
