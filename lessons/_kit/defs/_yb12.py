"""Shared drawings for the year-build batch yb12 (G2 W13 and G3 W13): tenths and hundredths (decimal grids, bars of
10, labeled ten frames, a 100-bead rack, big part-whole models), and How many ways? (plain hats, scarves, fruit and
drinks, and a combination table). Not a lesson file (leading underscore). Every picture is our own plain drawing."""
import svg
from defs._g4_fractions_b import xeq, fbars, R, row, col, C1, C2, C3, C4, C5, RED
from defs._g4_fractions import _tok, _tok_w
from defs._w09_g3g4 import table, _t, _wr
from defs.g4_recognise_equivalent_fractions import _box, _frac, F

YEL, BLU, INK = "#f6c445", "#8fc3ea", "#222"
ORANGE = "#E08A1E"


# ---------------------------------------------------------------- decimal grids
def dgrid(shade=0, shade2=0, s=200, tenths=False, write=False, label=None, fs=26):
    """A square that is 1 whole. tenths=True: 10 columns (each column 1 tenth). Else 10 x 10 small squares
    (each column 1 tenth, each small square 1 hundredth). shade: hundredths shaded yellow, filling DOWN the columns
    (tenths=True: shade counts columns). shade2: the next ones in blue. label: text under the square."""
    c = s / 10
    b = ""
    if tenths:
        for i in range(10):
            fill = YEL if i < shade else (BLU if i < shade + shade2 else "white")
            b += f'<rect x="{4 + i * c:.1f}" y="4" width="{c:.1f}" height="{s}" fill="{fill}" stroke="#333" stroke-width="2"/>'
    else:
        for i in range(100):
            cx, ry = divmod(i, 10)
            fill = YEL if i < shade else (BLU if i < shade + shade2 else "white")
            b += f'<rect x="{4 + cx * c:.1f}" y="{4 + ry * c:.1f}" width="{c:.1f}" height="{c:.1f}" fill="{fill}" stroke="#777" stroke-width="1"/>'
        for i in range(11):
            b += f'<line x1="{4 + i * c:.1f}" y1="4" x2="{4 + i * c:.1f}" y2="{4 + s}" stroke="#333" stroke-width="2"/>'
    b += f'<rect x="4" y="4" width="{s}" height="{s}" fill="none" stroke="{INK}" stroke-width="3"/>'
    H = s + 8
    if label:
        b += _t(4 + s / 2, s + 12 + fs, label, fs)
        H += fs + 12
    return _wr(svg._svg(round(s + 8), round(H), b), write)


# ---------------------------------------------------------------- bars of 10 equal parts
def bar10(k=0, k2=0, w=520, h=64, ticks=False, fs=24, write=False, unequal=False, brace=False):
    """A bar that is 1 whole, cut into 10 equal parts; k parts shaded yellow, then k2 in blue.
    tick marks: label every part boundary 0/10 ... 10/10 under the bar. unequal: 10 parts of different sizes (NOT tenths).
    brace: '1 whole' written above the bar."""
    top = 40 if brace else 6
    x0 = 24 if ticks else 6
    widths = [w / 10] * 10
    if unequal:
        r = [0.06, 0.14, 0.08, 0.12, 0.05, 0.13, 0.09, 0.11, 0.07, 0.15]
        widths = [w * v for v in r]
    b, x = "", x0
    for i, ww in enumerate(widths):
        fill = YEL if i < k else (BLU if i < k + k2 else "white")
        b += f'<rect x="{x:.1f}" y="{top}" width="{ww:.1f}" height="{h}" fill="{fill}" stroke="#333" stroke-width="2"/>'
        x += ww
    b += f'<rect x="{x0}" y="{top}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="3"/>'
    if brace:
        b += (f'<path d="M{x0} {top - 6} v-12 H{x0 + w} v12" fill="none" stroke="{INK}" stroke-width="2.5"/>'
              + _t(x0 + w / 2, top - 22, "1 whole", fs))
    H = top + h + 8
    if ticks:
        for i in range(11):
            b += _frac(x0 + i * w / 10, top + h + 14 + fs * 1.15, i, 10, fs)
        H += fs * 2.6 + 14
    return _wr(svg._svg(round(w + 2 * x0), round(H), b), write)


# ---------------------------------------------------------------- ten frame with labeled counters
def tframe(n=0, lab="0.1", cell=74, n2=0, lab2=None, fill=YEL, fill2=BLU, fs=24, write=False, at=None):
    """A 2 x 5 ten frame; the first n cells hold a counter labeled lab, the next n2 a blue counter labeled lab2.
    at: a list of cell numbers (0 to 9) that hold the n counters instead (a counter anywhere in the frame)."""
    b = ""
    fs = min(fs, cell * 0.3)
    if at is not None:
        for i in range(10):
            r_, c_ = divmod(i, 5)
            x, y = 4 + c_ * cell, 4 + r_ * cell
            b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#333" stroke-width="2.5"/>'
            if i in at:
                b += f'<circle cx="{x + cell / 2}" cy="{y + cell / 2}" r="{cell * 0.4:.1f}" fill="{fill}" stroke="#333" stroke-width="2"/>'
                if lab:
                    b += _t(x + cell / 2, y + cell / 2 + fs * 0.36, lab, fs)
        return _wr(svg._svg(5 * cell + 8, 2 * cell + 8, b), write)
    for i in range(10):
        r_, c_ = divmod(i, 5)
        x, y = 4 + c_ * cell, 4 + r_ * cell
        b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#333" stroke-width="2.5"/>'
        if i < n + n2:
            f_, l_ = (fill, lab) if i < n else (fill2, lab2 if lab2 is not None else lab)
            b += f'<circle cx="{x + cell / 2}" cy="{y + cell / 2}" r="{cell * 0.4:.1f}" fill="{f_}" stroke="#333" stroke-width="2"/>'
            if l_:
                b += _t(x + cell / 2, y + cell / 2 + fs * 0.36, l_, fs)
    return _wr(svg._svg(5 * cell + 8, 2 * cell + 8, b), write)


# ---------------------------------------------------------------- 100-bead rack (rekenrek)
def beads(left, per=10, rows=10, r=11, gap=4, w=None, fs=22, unit="row"):
    """A rack with `rows` wires of `per` beads. unit="row": the first `left` whole rows are slid to the left (red), the
    rest sit on the right (white). unit="bead": `left` single beads are slid left (rows filled top first)."""
    d = 2 * r + gap
    W = w or (per * d) * 2 + 60
    b = (f'<rect x="4" y="4" width="10" height="{rows * (2 * r + 8) + 16}" fill="#8a5a2b"/>'
         f'<rect x="{W - 14}" y="4" width="10" height="{rows * (2 * r + 8) + 16}" fill="#8a5a2b"/>')
    for j in range(rows):
        y = 12 + r + j * (2 * r + 8)
        b += f'<line x1="14" y1="{y}" x2="{W - 14}" y2="{y}" stroke="#555" stroke-width="2"/>'
        nl_ = per if (unit == "row" and j < left) else (min(per, max(0, left - j * per)) if unit == "bead" else 0)
        for i in range(per):
            if i < nl_:
                cx = 18 + r + i * d
                col_ = "#d6453d"
            else:
                cx = W - 18 - r - (per - 1 - i) * d
                col_ = "white"
            b += f'<circle cx="{cx}" cy="{y}" r="{r}" fill="{col_}" stroke="#333" stroke-width="1.8"/>'
    return svg._svg(W, rows * (2 * r + 8) + 24, b)


# ---------------------------------------------------------------- big part-whole model
def _val(cx, cy, v, fs):
    if v is None:
        return _box(cx - fs * 1.3, cy - fs * 0.85, fs * 2.6, fs * 1.7)
    if isinstance(v, tuple):
        return _frac(cx, cy, v[0], v[1], fs * 0.95)
    return _t(cx, cy + fs * 0.36, v, fs)


def pw(whole, parts, r=54, gap=26, fs=28, write=None):
    """Part-whole model, whole on top. Values: text ('0.3', '1 whole'), (n, d) a stacked fraction (n or d None = a
    box), or None = an empty box to write in."""
    n = len(parts)
    W = n * 2 * r + (n - 1) * gap + 8
    wx, wy = W / 2, 4 + r
    py = wy + 2.5 * r
    b = ""
    for i in range(n):
        px = 4 + r + i * (2 * r + gap)
        b += f'<line x1="{wx}" y1="{wy + r * 0.8}" x2="{px}" y2="{py - r * 0.8}" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<circle cx="{wx}" cy="{wy}" r="{r}" fill="#fff8e1" stroke="{INK}" stroke-width="2.5"/>' + _val(wx, wy, whole, fs)
    for i, p in enumerate(parts):
        px = 4 + r + i * (2 * r + gap)
        b += f'<circle cx="{px}" cy="{py}" r="{r}" fill="white" stroke="{INK}" stroke-width="2.5"/>' + _val(px, py, p, fs)
    if write is None:
        write = whole is None or any(p is None or (isinstance(p, tuple) and None in p) for p in parts) or \
            (isinstance(whole, tuple) and None in whole)
    return _wr(svg._svg(round(W), round(py + r + 4), b), write)


# ---------------------------------------------------------------- labeled pictures in a row
def labeled(items, gap=26, fs=26):
    """A row of pictures, each with a letter (A, B, C ...) above it: items = [svg, svg, ...]."""
    out = []
    for i, s in enumerate(items):
        out.append(col(svg._svg(60, round(fs * 1.5), _t(30, fs * 1.15, chr(65 + i), fs + 4)), s, gap=2))
    return row(*out, gap=gap)


def unequal_square(s=150):
    """A square cut into 10 parts that are NOT equal (2 big columns, the rest small)."""
    b = (f'<rect x="4" y="4" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="3"/>')
    xs = [0.28, 0.5]
    for x in xs:
        b += f'<line x1="{4 + s * x:.1f}" y1="4" x2="{4 + s * x:.1f}" y2="{4 + s}" stroke="#333" stroke-width="2"/>'
    for j in range(1, 4):
        b += f'<line x1="{4 + s * 0.5:.1f}" y1="{4 + s * j / 4:.1f}" x2="{4 + s:.1f}" y2="{4 + s * j / 4:.1f}" stroke="#333" stroke-width="2"/>'
    b += f'<line x1="{4 + s * 0.75:.1f}" y1="4" x2="{4 + s * 0.75:.1f}" y2="{4 + s}" stroke="#333" stroke-width="2"/>'
    b += f'<rect x="4" y="4" width="{s * 0.28:.1f}" height="{s}" fill="{YEL}" stroke="#333" stroke-width="2"/>'
    return svg._svg(s + 8, s + 8, b)


def circle10(k=0, r=74):
    """A circle cut into 10 equal parts, k shaded."""
    import math
    cx = cy = r + 4
    b = ""
    for i in range(10):
        a0, a1 = -math.pi / 2 + i * math.pi / 5, -math.pi / 2 + (i + 1) * math.pi / 5
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        fill = YEL if i < k else "white"
        b += f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f} Z" fill="{fill}" stroke="#333" stroke-width="2"/>'
    return svg._svg(2 * r + 8, 2 * r + 8, b)


# ---------------------------------------------------------------- How many ways? plain pictures
COLS = {"red": "#e05a4f", "blue": "#4f8fe0", "green": "#4fb05a", "yellow": "#f2c94c", "purple": "#9b6bd1",
        "orange": "#f0a03c", "pink": "#ef8fb8", "gray": "#9a9a9a"}


def hat(color, s=70):
    c = COLS[color]
    return (f'<rect x="{s * 0.18:.1f}" y="{s * 0.12:.1f}" width="{s * 0.64:.1f}" height="{s * 0.5:.1f}" rx="{s * 0.2:.1f}" fill="{c}" stroke="#333" stroke-width="2"/>'
            f'<rect x="{s * 0.06:.1f}" y="{s * 0.56:.1f}" width="{s * 0.88:.1f}" height="{s * 0.16:.1f}" rx="5" fill="{c}" stroke="#333" stroke-width="2"/>')


def scarf(color, s=70):
    c = COLS[color]
    return (f'<rect x="{s * 0.05:.1f}" y="{s * 0.2:.1f}" width="{s * 0.9:.1f}" height="{s * 0.2:.1f}" rx="6" fill="{c}" stroke="#333" stroke-width="2"/>'
            f'<rect x="{s * 0.6:.1f}" y="{s * 0.3:.1f}" width="{s * 0.2:.1f}" height="{s * 0.5:.1f}" rx="5" fill="{c}" stroke="#333" stroke-width="2"/>')


def shirt(color, s=70):
    c = COLS[color]
    return (f'<path d="M{s*.3:.1f},{s*.12:.1f} L{s*.08:.1f},{s*.3:.1f} L{s*.2:.1f},{s*.44:.1f} L{s*.28:.1f},{s*.38:.1f} L{s*.28:.1f},{s*.88:.1f} '
            f'L{s*.72:.1f},{s*.88:.1f} L{s*.72:.1f},{s*.38:.1f} L{s*.8:.1f},{s*.44:.1f} L{s*.92:.1f},{s*.3:.1f} L{s*.7:.1f},{s*.12:.1f} '
            f'Q{s*.5:.1f},{s*.26:.1f} {s*.3:.1f},{s*.12:.1f} Z" fill="{c}" stroke="#333" stroke-width="2"/>')


def shorts(color, s=70):
    c = COLS[color]
    return (f'<path d="M{s*.18:.1f},{s*.2:.1f} L{s*.82:.1f},{s*.2:.1f} L{s*.9:.1f},{s*.8:.1f} L{s*.56:.1f},{s*.8:.1f} L{s*.5:.1f},{s*.45:.1f} '
            f'L{s*.44:.1f},{s*.8:.1f} L{s*.1:.1f},{s*.8:.1f} Z" fill="{c}" stroke="#333" stroke-width="2"/>')


def fruit(kind, s=70):
    c = {"apple": "#e05a4f", "orange": "#f0a03c", "banana": "#f2d24c", "pear": "#9ccf5a", "grapes": "#9b6bd1"}[kind]
    if kind == "banana":
        return f'<path d="M{s*.15:.1f},{s*.3:.1f} Q{s*.5:.1f},{s*1.0:.1f} {s*.88:.1f},{s*.28:.1f} Q{s*.5:.1f},{s*.72:.1f} {s*.15:.1f},{s*.3:.1f} Z" fill="{c}" stroke="#333" stroke-width="2"/>'
    if kind == "grapes":
        return "".join(f'<circle cx="{s*x:.1f}" cy="{s*y:.1f}" r="{s*.11:.1f}" fill="{c}" stroke="#333" stroke-width="1.6"/>'
                       for x, y in [(.35, .3), (.55, .3), (.45, .47), (.25, .47), (.65, .47), (.35, .64), (.55, .64), (.45, .8)])
    if kind == "pear":
        return (f'<circle cx="{s*.5:.1f}" cy="{s*.66:.1f}" r="{s*.26:.1f}" fill="{c}" stroke="#333" stroke-width="2"/>'
                f'<circle cx="{s*.5:.1f}" cy="{s*.38:.1f}" r="{s*.17:.1f}" fill="{c}" stroke="#333" stroke-width="2"/>')
    return (f'<circle cx="{s*.5:.1f}" cy="{s*.56:.1f}" r="{s*.32:.1f}" fill="{c}" stroke="#333" stroke-width="2"/>'
            f'<line x1="{s*.5:.1f}" y1="{s*.24:.1f}" x2="{s*.55:.1f}" y2="{s*.1:.1f}" stroke="#5a3" stroke-width="3"/>')


def drink(kind, s=70):
    c = {"water": "#bfe3f5", "milk": "#ffffff", "juice": "#f0a03c", "laban": "#f3f0e0"}[kind]
    return (f'<path d="M{s*.25:.1f},{s*.1:.1f} L{s*.75:.1f},{s*.1:.1f} L{s*.68:.1f},{s*.92:.1f} L{s*.32:.1f},{s*.92:.1f} Z" fill="{c}" stroke="#333" stroke-width="2.2"/>'
            f'<line x1="{s*.28:.1f}" y1="{s*.3:.1f}" x2="{s*.72:.1f}" y2="{s*.3:.1f}" stroke="#333" stroke-width="1.5"/>')


DRAW = {"hat": hat, "scarf": scarf, "shirt": shirt, "shorts": shorts, "fruit": fruit, "drink": drink}


def things(kind, names, s=70, gap=14, fs=20, words=True):
    """A row of plain pictures: kind 'hat' | 'scarf' | 'shirt' | 'shorts' (names = colors), 'fruit' or 'drink'
    (names = kinds). words: the name written under each picture."""
    b, x = "", 4
    H = s + (fs + 10 if words else 4)
    for n in names:
        b += f'<g transform="translate({x},2)">{DRAW[kind](n, s)}</g>'
        if words:
            b += _t(x + s / 2, s + fs + 2, n, fs, w="400")
        x += s + gap
    return svg._svg(round(x - gap + 4), round(H), b)


def groups2(kind1, names1, kind2, names2, s=66, fs=20):
    """Two groups of pictures, one above the other, each in a light rounded box."""
    a, b = things(kind1, names1, s=s, fs=fs), things(kind2, names2, s=s, fs=fs)
    return col(a, b, gap=14)


def ctable(h1, h2, rows, fs=26, w1=170, w2=170, rh=50):
    """The combination table: 2 columns (h1, h2); rows = [(a, b), ...]; '' or None = a cell to write in."""
    return table([h1, h2], [list(r) for r in rows], [w1, w2], rh=rh, fs=fs)


def frame(s):
    return f'<p class="frame">{s}</p>'


def flowers(colors, s=56, gap=10):
    """A row of plain flowers; colors = list of 'blue' / 'orange' / ..."""
    b, x = "", 4
    for c in colors:
        f_ = COLS.get(c, c)
        cx, cy = x + s / 2, s * 0.42
        b += f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{s * 1.3:.1f}" stroke="#4a9a3a" stroke-width="4"/>'
        for k in range(5):
            import math
            a = k * 2 * math.pi / 5 - math.pi / 2
            b += f'<circle cx="{cx + s * 0.2 * math.cos(a):.1f}" cy="{cy + s * 0.2 * math.sin(a):.1f}" r="{s * 0.17:.1f}" fill="{f_}" stroke="#333" stroke-width="1.5"/>'
        b += f'<circle cx="{cx}" cy="{cy}" r="{s * 0.12:.1f}" fill="#f6d55c" stroke="#333" stroke-width="1.5"/>'
        x += s + gap
    return svg._svg(round(x - gap + 4), round(s * 1.36), b)


def straws(n=10, gone=0, h=150, gap=22, given=(), pencil=False):
    """n plain straws standing in a row. gone: the last `gone` straws are crossed out (given away).
    given: optional list of (count, color) groups drawn faded after the kept straws, instead of gone."""
    b, x = "", 14
    cols_ = []
    for c, col_ in given:
        cols_ += [col_] * c
    keep = n - (gone if gone else len(cols_))
    for i in range(n):
        fill = "#f2c94c"
        if pencil:
            b += (f'<rect x="{x - 6}" y="22" width="12" height="{h - 14}" fill="#4f8fe0" stroke="#333" stroke-width="1.6"/>'
                  f'<polygon points="{x - 6},22 {x + 6},22 {x},6" fill="#f3d9a4" stroke="#333" stroke-width="1.4"/>')
        else:
            b += f'<rect x="{x - 5}" y="8" width="10" height="{h}" rx="4" fill="{fill}" stroke="#333" stroke-width="1.6"/>'
        if i >= keep:
            b += (f'<line x1="{x - 12}" y1="{h / 2 - 10}" x2="{x + 12}" y2="{h / 2 + 30}" stroke="{RED}" stroke-width="4"/>'
                  f'<line x1="{x + 12}" y1="{h / 2 - 10}" x2="{x - 12}" y2="{h / 2 + 30}" stroke="{RED}" stroke-width="4"/>')
        x += gap
    return svg._svg(round(x - gap + 18), round(h + 16), b)


def polygon(n, r=60, fill="#cfe3f7"):
    """A plain regular polygon with n sides."""
    import math
    pts = " ".join(f"{r + 6 + r * math.cos(-math.pi / 2 + 2 * math.pi * i / n):.1f},{r + 6 + r * math.sin(-math.pi / 2 + 2 * math.pi * i / n):.1f}" for i in range(n))
    return svg._svg(2 * r + 12, 2 * r + 12, f'<polygon points="{pts}" fill="{fill}" stroke="#222" stroke-width="3"/>')


# ---------------------------------------------------------------- upgrade an older lesson's notes in place
def upgrade(p, intro, steps=None, tools=None):
    """Add the new note parts to a problem whose p['guide'] was made by lessons._gd: a Tools row first, then
    Introduce (the student-facing line), then How to do it after the Teaching point (only if the note has none).
    The result has the same order and HTML as _gd(intro=..., tools=..., steps=..., point=..., ...)."""
    import json as _j, html as _h, re as _re
    g = p.get('guide', '')
    g = _re.sub(r'^<div class="gtools"[^>]*></div>', '', g)
    g = _re.sub(r'^<h4>Introduce</h4><p>.*?</p>', '', g)
    if steps and '<h4>How to do it</h4>' not in g:
        body = ('<ol>' + ''.join(f'<li>{s}</li>' for s in steps) + '</ol>') if isinstance(steps, (list, tuple)) else f'<p>{steps}</p>'
        m = _re.match(r'(<h4>Teaching point</h4><p>.*?</p>)', g)
        g = (m.group(1) + '<h4>How to do it</h4>' + body + g[m.end():]) if m else ('<h4>How to do it</h4>' + body + g)
    top = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>' if tools else ''
    p['guide'] = top + f'<h4>Introduce</h4><p>{intro}</p>' + g


def upgrade_all(L, part, rows):
    """rows: one (intro, steps, tools) per problem in L[part], in order."""
    assert len(rows) == len(L[part]), (part, len(rows), len(L[part]))
    for p, r in zip(L[part], rows):
        upgrade(p, *r)
