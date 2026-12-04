"""Pictures for the Pre-K 4 Counting and Place Value papers (cpv_grade_pk.py). Our own SVG, in the PK lessons' style
(one dark outline, flat colors), reusing the PK objects of addsub_grade_pk_pics.py (apple, cookie, star, ball, fish,
duck, cube, counter) and adding a few more (car, leaf, cup, sock, banana, flower, button, dot).

Every counted or compared thing carries data attributes, so solve() reads the picture again:
  <g data-obj="apple" data-col="red"> one object (data-x="1": crossed out)
  <g data-cell="r|y|b|g"> one ten frame box: a red, yellow or blue counter, or an empty box (a gap)
  <g data-card="12"> one number card on a track (data-card="" for the empty card)
  <g data-btn="1" data-col="red" data-big="0" data-holes="2" data-round="1"> one button
"""
import math
import re

from . import addsub_grade_pk_pics as PK

INK = PK.INK
RED, YEL, BLU, GRN, ORG, BRN = PK.RED, PK.YEL, PK.BLU, PK.GRN, PK.ORG, PK.BRN
COL = {'red': '#d62828', 'blue': '#2f6fd1', 'green': '#3f9a4a', 'yellow': '#f2c300', 'purple': '#8e5bc5', 'orange': '#ef8a1d'}
NOUN = dict(PK.NOUN, car=('car', 'cars'), leaf=('leaf', 'leaves'), cup=('cup', 'cups'), sock=('sock', 'socks'),
            banana=('banana', 'bananas'), flower=('flower', 'flowers'), button=('button', 'buttons'), dot=('dot', 'dots'))
svg = PK.svg
text = PK.text


# ---------------------------------------------------------------- objects (about s wide, centered on cx, cy)
def _car(cx, cy, s, col):
    w, h = s * .9, s * .32
    return (f'<path d="M{cx - w / 2:.1f},{cy + h * .4:.1f} L{cx - w / 2:.1f},{cy - h * .2:.1f} L{cx - w * .25:.1f},{cy - h * .25:.1f} '
            f'L{cx - w * .12:.1f},{cy - h * 1.1:.1f} L{cx + w * .22:.1f},{cy - h * 1.1:.1f} L{cx + w * .34:.1f},{cy - h * .25:.1f} '
            f'L{cx + w / 2:.1f},{cy - h * .15:.1f} L{cx + w / 2:.1f},{cy + h * .4:.1f} Z" fill="{col}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<rect x="{cx - w * .06:.1f}" y="{cy - h * .95:.1f}" width="{w * .22:.1f}" height="{h * .6:.1f}" fill="#cfe8f7" stroke="{INK}" stroke-width="1.2"/>'
            + ''.join(f'<circle cx="{cx + dx * w:.1f}" cy="{cy + h * .45:.1f}" r="{h * .42:.1f}" fill="#333" stroke="{INK}" stroke-width="1.4"/>'
                      f'<circle cx="{cx + dx * w:.1f}" cy="{cy + h * .45:.1f}" r="{h * .16:.1f}" fill="#ccc"/>' for dx in (-.28, .28)))


def _leaf(cx, cy, s, col):
    r = s * .44
    return (f'<path d="M{cx - r:.1f},{cy + r * .55:.1f} C{cx - r * .6:.1f},{cy - r * .9:.1f} {cx + r * .5:.1f},{cy - r:.1f} {cx + r:.1f},{cy - r * .7:.1f} '
            f'C{cx + r * .9:.1f},{cy + r * .3:.1f} {cx:.1f},{cy + r * .9:.1f} {cx - r:.1f},{cy + r * .55:.1f} Z" fill="{col}" stroke="{INK}" stroke-width="1.8"/>'
            f'<path d="M{cx - r:.1f},{cy + r * .55:.1f} Q{cx:.1f},{cy - r * .05:.1f} {cx + r * .8:.1f},{cy - r * .55:.1f}" fill="none" stroke="{INK}" stroke-width="1.4"/>')


def _cup(cx, cy, s, col):
    w, h = s * .56, s * .62
    return (f'<path d="M{cx + w * .45:.1f},{cy - h * .25:.1f} q{w * .45:.1f},{h * .05:.1f} {w * .3:.1f},{h * .4:.1f} q{-w * .1:.1f},{h * .2:.1f} {-w * .35:.1f},{h * .15:.1f}" '
            f'fill="none" stroke="{INK}" stroke-width="{max(2.5, s * .07):.1f}"/>'
            f'<path d="M{cx - w / 2:.1f},{cy - h / 2:.1f} L{cx + w / 2:.1f},{cy - h / 2:.1f} L{cx + w * .38:.1f},{cy + h / 2:.1f} L{cx - w * .38:.1f},{cy + h / 2:.1f} Z" '
            f'fill="{col}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>')


def _sock(cx, cy, s, col):
    u = s * .1
    return (f'<path d="M{cx - 2 * u:.1f},{cy - 4.4 * u:.1f} L{cx + 1.6 * u:.1f},{cy - 4.4 * u:.1f} L{cx + 1.6 * u:.1f},{cy + 1 * u:.1f} '
            f'L{cx + 4 * u:.1f},{cy + 2.2 * u:.1f} Q{cx + 4.6 * u:.1f},{cy + 4.4 * u:.1f} {cx + 2.4 * u:.1f},{cy + 4.4 * u:.1f} '
            f'L{cx - .8 * u:.1f},{cy + 4.4 * u:.1f} Q{cx - 2 * u:.1f},{cy + 4.4 * u:.1f} {cx - 2 * u:.1f},{cy + 3 * u:.1f} Z" '
            f'fill="{col}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<rect x="{cx - 2 * u:.1f}" y="{cy - 4.4 * u:.1f}" width="{3.6 * u:.1f}" height="{1.3 * u:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')


def _banana(cx, cy, s, col=YEL):
    r = s * .45
    return (f'<path d="M{cx - r:.1f},{cy - r * .5:.1f} Q{cx - r * .7:.1f},{cy + r * .8:.1f} {cx + r:.1f},{cy + r * .3:.1f} '
            f'Q{cx - r * .2:.1f},{cy + r * .3:.1f} {cx - r * .65:.1f},{cy - r * .55:.1f} Z" fill="{col}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<line x1="{cx - r:.1f}" y1="{cy - r * .5:.1f}" x2="{cx - r * .82:.1f}" y2="{cy - r * .78:.1f}" stroke="{BRN}" stroke-width="3" stroke-linecap="round"/>')


def _flower(cx, cy, s, col):
    r = s * .16
    pet = ''.join(f'<circle cx="{cx + 1.7 * r * math.cos(math.radians(a)):.1f}" cy="{cy - r * .4 + 1.7 * r * math.sin(math.radians(a)):.1f}" r="{r:.1f}" '
                  f'fill="{col}" stroke="{INK}" stroke-width="1.4"/>' for a in range(0, 360, 60))
    return (f'<line x1="{cx:.1f}" y1="{cy + r:.1f}" x2="{cx:.1f}" y2="{cy + s * .48:.1f}" stroke="{GRN}" stroke-width="3"/>' + pet
            + f'<circle cx="{cx:.1f}" cy="{cy - r * .4:.1f}" r="{r * .9:.1f}" fill="{YEL if col != YEL else ORG}" stroke="{INK}" stroke-width="1.4"/>')


def _apple(cx, cy, s, col):
    from . import muldiv_pics as MP
    return MP._apple(cx, cy, s).replace(f'fill="{MP.RED}"', f'fill="{col}"', 1)


def _dot(cx, cy, s, col):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{s * .36:.1f}" fill="{col}" stroke="{INK}" stroke-width="1.5"/>'


def _ball(cx, cy, s, col):
    return PK._ball(cx, cy, s).replace(f'fill="{BLU}"', f'fill="{col}"', 1)


DEFAULT = {'car': RED, 'leaf': GRN, 'cup': BLU, 'sock': RED, 'banana': YEL, 'flower': RED, 'apple': RED, 'dot': RED,
           'ball': BLU, 'counter': RED, 'cube': GRN}
OWN = {'car': _car, 'leaf': _leaf, 'cup': _cup, 'sock': _sock, 'banana': _banana, 'flower': _flower, 'apple': _apple,
       'dot': _dot, 'ball': _ball}


def colname(hexcol):
    return next((k for k, v in COL.items() if v == hexcol), hexcol)


def obj(kind, cx, cy, s, col=None, crossed=False):
    """one object, tagged with its kind and color."""
    c = COL.get(col, col) or DEFAULT.get(kind)
    if kind in OWN: b = OWN[kind](cx, cy, s, c)
    else:
        b = re.sub(r'^<g data-obj="[a-z]+">|</g>$', '', PK.obj(kind, cx, cy, s, col=c))
    if crossed: b += PK.xmark(cx, cy, s * .42)
    return f'<g data-obj="{kind}" data-col="{colname(c) if c else ""}"{" data-x=\"1\"" if crossed else ""}>{b}</g>'


def one(kind, s=90, col=None, box=None):
    """one object in its own box (box x box), for choices that are compared: every choice the same box."""
    B = box or s * 1.25
    return svg(B, B, obj(kind, B / 2, B / 2, s, col))


def shadow(kind, s=90, box=None):
    """the object's shadow: the same drawing, every fill and line dark gray."""
    o = one(kind, s, box=box)
    o = re.sub(r'fill="(?!none)[^"]+"', 'fill="#3d3d3d"', o)
    return re.sub(r'stroke="[^"]+"', 'stroke="#3d3d3d"', o).replace('data-obj=', 'data-shadow="1" data-obj=')


def shade(g):
    """an object's shadow: the same drawing (one tagged object), every fill and line dark gray."""
    g = re.sub(r'fill="(?!none)[^"]+"', 'fill="#3d3d3d"', g)
    return re.sub(r'stroke="[^"]+"', 'stroke="#3d3d3d"', g).replace('<g data-obj=', '<g data-shadow="1" data-obj=', 1)


def bag(items, s=60, hoop=True):
    """2 or 3 objects side by side in one hoop (or card): items is [(kind, color or None, shadow?)].
    Every bag with the same number of items is the same box."""
    p = s * 1.3
    W, H = 20 + len(items) * p, 20 + p
    frame = (f'<rect x="3" y="3" width="{W - 6:.1f}" height="{H - 6:.1f}" rx="{(H - 6) / 2 if hoop else 12:.1f}" '
             f'fill="{"#fff7e0" if hoop else "#fff"}" stroke="{INK if hoop else "#9aa6b2"}" stroke-width="{2.6 if hoop else 2}"/>')
    body = ''
    for i, (kind, col, sh) in enumerate(items):
        o = obj(kind, 10 + p / 2 + i * p, H / 2, s, col)
        body += shade(o) if sh else o
    return svg(W, H, frame + body)


# ---------------------------------------------------------------- groups of objects
def body_rows(kind, n, s=50, per=5, x0=0, y0=0, crossed=0, col=None):
    """n objects in rows of per (the last `crossed` crossed out). Returns (body, width, height)."""
    p = s * 1.18
    cols = min(n, per) if n else 1
    rows = math.ceil(n / per) if n else 1
    b = ''.join(obj(kind, x0 + 6 + p / 2 + (i % per) * p, y0 + 6 + p / 2 + (i // per) * p, s, col, i >= n - crossed) for i in range(n))
    return b, 12 + cols * p, 12 + rows * p


def rows(kind, n, s=50, per=5, crossed=0, col=None):
    b, w, h = body_rows(kind, n, s, per, crossed=crossed, col=col)
    return svg(w, h, b)


SCATTER = {   # loose places in a 5 x 3 grid (no two touching), for counting objects that are not in a line
    1: [(2, 1)], 2: [(1, 0), (3, 2)], 3: [(0, 0), (2, 1), (4, 0)], 4: [(0, 0), (3, 0), (1, 2), (4, 2)],
    5: [(0, 0), (2, 0), (4, 1), (1, 2), (3, 2)], 6: [(0, 0), (2, 0), (4, 0), (1, 2), (3, 1), (4, 2)],
    7: [(0, 0), (2, 0), (4, 0), (1, 1), (3, 1), (0, 2), (2, 2)], 8: [(0, 0), (2, 0), (4, 0), (1, 1), (3, 1), (0, 2), (2, 2), (4, 2)],
    9: [(0, 0), (1, 1), (2, 0), (3, 1), (4, 0), (0, 2), (2, 2), (4, 2), (1, 0)],
    10: [(0, 0), (1, 1), (2, 0), (3, 1), (4, 0), (0, 2), (2, 2), (4, 2), (1, 0), (3, 2)],
}


ROWS5 = {n: [(i % 5, 0 if i < 5 else 2) for i in range(n)] for n in range(1, 11)}      # rows of 5, in the same box


def scatter(kind, n, s=50, places=None):
    """n objects in loose places (not in a line), or at `places` (a 5 x 3 grid): the same box for every n."""
    p = s * 1.25
    places = places or SCATTER[n]
    b = ''.join(obj(kind, 8 + p / 2 + c * p, 8 + p / 2 + r_ * p, s) for c, r_ in places)
    return svg(16 + 5 * p, 16 + 3 * p, b)


def plate_dots(n, col=RED, R=78, two=None):
    """dots on a round plate, in a dice pattern (0 to 6), or a 2-color plate: two=(a, b) as 2 dice patterns side by side."""
    P = {1: [(1, 1)], 2: [(0, 0), (2, 2)], 3: [(0, 0), (1, 1), (2, 2)], 4: [(0, 0), (2, 0), (0, 2), (2, 2)],
         5: [(0, 0), (2, 0), (1, 1), (0, 2), (2, 2)], 6: [(0, 0), (2, 0), (0, 1), (2, 1), (0, 2), (2, 2)]}
    if two:
        a, b_ = two
        W, H = 2 * R * 1.55, R * 1.45
        body = f'<ellipse cx="{W / 2:.1f}" cy="{H / 2:.1f}" rx="{W / 2 - 4:.1f}" ry="{H / 2 - 4:.1f}" fill="#fff" stroke="{INK}" stroke-width="3"/>'
        g = R * .36
        for j, (k, c) in enumerate(((a, RED), (b_, BLU))):
            ox = W / 2 + (-1 if j == 0 else 1) * (W * .22) - g
            oy = H / 2 - g
            body += ''.join(obj('dot', ox + x * g, oy + y * g, g * 1.0, c) for x, y in P[k])
        return svg(W, H, body)
    W = 2 * R + 8
    body = f'<circle cx="{W / 2}" cy="{W / 2}" r="{R}" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    if n:
        g = R * .5
        body += ''.join(obj('dot', W / 2 + (x - 1) * g, W / 2 + (y - 1) * g, g * .8, col) for x, y in P[n])
    return svg(W, W, body)


def plate(kind, n, R=70, s=34):
    """a plate with n objects on it (0 to 3): every plate the same size."""
    W = 2 * R + 8
    pos = {0: [], 1: [(0, 0)], 2: [(-.5, 0), (.5, 0)], 3: [(-.55, .3), (.55, .3), (0, -.5)]}[n]
    body = (f'<ellipse cx="{W / 2}" cy="{W / 2}" rx="{R}" ry="{R * .8:.1f}" fill="#eef3fa" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="{W / 2}" cy="{W / 2}" rx="{R * .72:.1f}" ry="{R * .56:.1f}" fill="none" stroke="#b8c4d4" stroke-width="2"/>')
    body += ''.join(obj(kind, W / 2 + dx * s * 1.3, W / 2 + dy * s * 1.1, s) for dx, dy in pos)
    return svg(W, W * .86, body)


def hoops(kind, parts, s=42):
    """parts of a whole: parts[0] objects in one hoop, parts[1] in the next ... (the same size hoops)."""
    per = 3 if max(parts) <= 6 else 4
    rows_ = max(1, math.ceil(max(parts) / per))
    p = s * 1.2
    hw, hh = per * p + 24, rows_ * p + 28
    out = ''
    for j, n in enumerate(parts):
        x = 4 + j * (hw + 26)
        out += f'<rect x="{x}" y="4" width="{hw:.1f}" height="{hh:.1f}" rx="{min(hw, hh) / 2:.1f}" fill="#fff7e0" stroke="{INK}" stroke-width="2.6"/>'
        for i in range(n):
            r_, c_ = divmod(i, per)
            in_row = min(per, n - r_ * per)
            cx = x + hw / 2 - (in_row - 1) * p / 2 + c_ * p
            cy = 4 + hh / 2 - (rows_ - 1) * p / 2 + r_ * p
            out += obj(kind, cx, cy, s)
    return svg(len(parts) * (hw + 26) - 18, hh + 8, out)


def pairs(kind, n, s=46, cols=None):
    """n objects in pairs: 2 rows, partners in the same column (an odd one has no partner). cols: one color per pair.
    The same box for every n up to 10."""
    p = s * 1.22
    b = ''
    for i in range(n):
        c_, r_ = divmod(i, 2)
        b += obj(kind, 8 + p / 2 + c_ * p, 8 + p / 2 + r_ * (p + 10), s, cols[c_] if cols else None)
    return svg(16 + 5 * p, 26 + 2 * p, b)


def group_box(kind, n, s=40, per=5, W=None):
    """n objects in rows of `per` inside a fixed box (every group the same box), for groups that are compared."""
    p = s * 1.2
    W = W or 16 + per * p
    H = 16 + 2 * p
    b = ''.join(obj(kind, 8 + p / 2 + (i % per) * p, 8 + p / 2 + (i // per) * p, s) for i in range(n))
    return svg(W, H, f'<rect x="2" y="2" width="{W - 4:.1f}" height="{H - 4:.1f}" rx="12" fill="#fff" stroke="#9aa6b2" stroke-width="2"/>' + b)


# ---------------------------------------------------------------- ten frames and number tracks
def ten_frame(cells, cell=46):
    """a ten frame: cells is a list of up to 10 of 'r', 'y', 'b' (a counter) or 'g' (an empty box)."""
    b = ''
    cols = {'r': RED, 'y': YEL, 'b': BLU}
    for i in range(10):
        c, r_ = i % 5, i // 5
        x, y = 4 + c * cell, 4 + r_ * cell
        b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
        k = cells[i] if i < len(cells) else 'g'
        g = '' if k == 'g' else f'<circle cx="{x + cell / 2}" cy="{y + cell / 2}" r="{cell * .36:.1f}" fill="{cols[k]}" stroke="{INK}" stroke-width="1.8"/>'
        b += f'<g data-cell="{k}">{g}</g>'
    return svg(8 + 5 * cell, 8 + 2 * cell, b)


def frames(n, cell=40):
    """n red counters in ten frames side by side (a full frame first)."""
    k = max(1, math.ceil(n / 10))
    W1 = 8 + 5 * cell
    out = ''
    for j in range(k):
        f = ten_frame(['r'] * min(10, n - 10 * j), cell)
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', f)
        out += f'<g transform="translate({j * (W1 + 18)},0)">{inner}</g>'
    return svg(k * W1 + (k - 1) * 18, 8 + 2 * cell, out)


def track(vals, w=78, h=74, fs=36):
    """number cards in a row; None is the empty card (dashed)."""
    b = ''
    for i, v in enumerate(vals):
        x = 4 + i * (w + 10)
        dash = '' if v is not None else ' stroke-dasharray="7 5"'
        b += (f'<g data-card="{"" if v is None else v}"><rect x="{x}" y="4" width="{w}" height="{h}" rx="8" fill="{"#fff" if v is not None else "#f3f6fb"}" '
              f'stroke="{INK}" stroke-width="2.5"{dash}/>' + (text(x + w / 2, 4 + h / 2 + fs * .36, v, fs) if v is not None else '') + '</g>')
    return svg(8 + len(vals) * (w + 10) - 10, h + 8, b)


# ---------------------------------------------------------------- buttons (sorting)
def button(col='red', big=True, holes=2, round_=True, box=120):
    """one button in a box x box cell: big (r 44) or small (r 26), round or square, 2 or 4 holes."""
    c = COL[col]
    r = 44 if big else 26
    cx = cy = box / 2
    body = (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="2.6"/>' if round_ else
            f'<rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" rx="{r * .22:.1f}" fill="{c}" stroke="{INK}" stroke-width="2.6"/>')
    hr, d = r * .14, r * .3
    pts = [(-d, 0), (d, 0)] if holes == 2 else [(-d, -d), (d, -d), (-d, d), (d, d)]
    body += ''.join(f'<circle cx="{cx + x:.1f}" cy="{cy + y:.1f}" r="{hr:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.4"/>' for x, y in pts)
    return svg(box, box, f'<g data-btn="1" data-col="{col}" data-big="{int(big)}" data-holes="{holes}" data-round="{int(round_)}">{body}</g>')


# ---------------------------------------------------------------- reading the pictures (for solve)
def tags(s):
    """[(kind, color, shadow?)] of every object in a picture, shadows included."""
    return [(m.group(2), m.group(3), bool(m.group(1))) for m in
            re.finditer(r'<g( data-shadow="1")? data-obj="([a-z]+)" data-col="([a-z#0-9]*)"', s or '')]


def objs(s):
    """[(kind, color, crossed)] of every object in a picture."""
    return [(m.group(1), m.group(2), bool(m.group(3))) for m in re.finditer(r'<g data-obj="([a-z]+)" data-col="([a-z#0-9]*)"( data-x="1")?>', s or '')]


def n_obj(s, kept=True):
    return sum(1 for k, c, x in objs(s) if not (kept and x))


def cells(s):
    return re.findall(r'data-cell="([rybg])"', s or '')


def cards(s):
    return [None if v == '' else int(v) for v in re.findall(r'data-card="(\d*)"', s or '')]


def btn(s):
    m = re.search(r'data-btn="1" data-col="([a-z]+)" data-big="(\d)" data-holes="(\d)" data-round="(\d)"', s)
    return dict(col=m.group(1), big=m.group(2) == '1', holes=int(m.group(3)), round=m.group(4) == '1')


def num_of(o):
    return re.sub(r'<[^>]+>', '', str(o)).strip()


def vb_h(s):
    return float(re.search(r'viewBox="[-0-9.]+ [-0-9.]+ [0-9.]+ ([0-9.]+)"', s).group(1))


def min_h(s, unit, mm=6.5, lo=16, hi=44):
    """the smallest print height (mm) that keeps one object (unit drawing units tall) at least mm tall."""
    return int(max(lo, min(hi, math.ceil(mm * vb_h(s) / unit))))
