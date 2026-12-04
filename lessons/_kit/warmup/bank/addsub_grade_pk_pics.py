"""Pictures for the Pre-K 4 (PK) papers: big, plain objects to count, ten frames, First and Now panels and numeral
choices. Shared by addsub_grade_pk.py and muldiv_grade_pk.py (the geometry PK pictures are in geometry_grade_pk_draw.py).
Our own SVG, in the PK lessons' style (one dark outline, flat colors). Four-year-olds do not read, so a question is a
picture to count and a numeral or a picture to circle; the instructional assistant reads every prompt aloud.

Every counted thing carries data attributes, so solve() counts what the picture really shows:
  <g data-obj="apple"> one object (data-x="1" when it is crossed out: taken away)
  <g data-cell="r|y|x|e"> one ten frame cell: a red counter, a yellow (added) counter, a crossed counter, an empty
        dashed circle (taken away)
  <g data-panel="first|now"> a First or Now panel; the objects inside it follow until the panel closes
"""
import math
import re

from . import muldiv_pics as MP

F = 'font-family="Andika, sans-serif"'
INK = '#222'
RED, YEL, BLU, GRN, ORG, BRN = '#d62828', '#f2c300', '#2f6fd1', '#3f9a4a', '#ef8a1d', '#8a5a2b'
PANEL = '#fff7e0'
NOUN = {'apple': ('apple', 'apples'), 'ball': ('ball', 'balls'), 'fish': ('fish', 'fish'), 'duck': ('duck', 'ducks'),
        'star': ('star', 'stars'), 'cookie': ('cookie', 'cookies'), 'cube': ('cube', 'cubes'), 'counter': ('counter', 'counters')}
KINDS = ['apple', 'ball', 'fish', 'duck', 'star', 'cookie']


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">{body}</svg>'


def text(x, y, t, fs=26, fill=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="700" fill="{fill}" text-anchor="middle">{t}</text>'


def xmark(cx, cy, d, w=4):
    return (f'<line x1="{cx - d:.1f}" y1="{cy - d:.1f}" x2="{cx + d:.1f}" y2="{cy + d:.1f}" stroke="#111" stroke-width="{w}" stroke-linecap="round"/>'
            f'<line x1="{cx - d:.1f}" y1="{cy + d:.1f}" x2="{cx + d:.1f}" y2="{cy - d:.1f}" stroke="#111" stroke-width="{w}" stroke-linecap="round"/>')


# ---------------------------------------------------------------- objects (about s wide, centered on cx, cy)
def _ball(cx, cy, s):
    r = s * .42
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{BLU}" stroke="{INK}" stroke-width="1.8"/>'
            f'<path d="M{cx - r:.1f},{cy:.1f} Q{cx:.1f},{cy - r * .55:.1f} {cx + r:.1f},{cy:.1f}" fill="none" stroke="#fff" stroke-width="3"/>'
            f'<path d="M{cx - r * .9:.1f},{cy + r * .35:.1f} Q{cx:.1f},{cy - r * .15:.1f} {cx + r * .9:.1f},{cy + r * .35:.1f}" fill="none" stroke="#fff" stroke-width="3"/>')


def _fish(cx, cy, s):
    r = s * .3
    return (f'<polygon points="{cx + r * .7:.1f},{cy:.1f} {cx + r * 1.6:.1f},{cy - r * .75:.1f} {cx + r * 1.6:.1f},{cy + r * .75:.1f}" fill="{ORG}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<ellipse cx="{cx - r * .15:.1f}" cy="{cy:.1f}" rx="{r * 1.05:.1f}" ry="{r * .7:.1f}" fill="{ORG}" stroke="{INK}" stroke-width="1.8"/>'
            f'<circle cx="{cx - r * .6:.1f}" cy="{cy - r * .15:.1f}" r="{r * .13:.1f}" fill="{INK}"/>')


def _duck(cx, cy, s):
    h = s * .46
    return (f'<ellipse cx="{cx - h * .15:.1f}" cy="{cy + h * .3:.1f}" rx="{h * .8:.1f}" ry="{h * .48:.1f}" fill="{YEL}" stroke="{INK}" stroke-width="1.8"/>'
            f'<circle cx="{cx + h * .35:.1f}" cy="{cy - h * .35:.1f}" r="{h * .36:.1f}" fill="{YEL}" stroke="{INK}" stroke-width="1.8"/>'
            f'<ellipse cx="{cx + h * .82:.1f}" cy="{cy - h * .28:.1f}" rx="{h * .22:.1f}" ry="{h * .11:.1f}" fill="{ORG}" stroke="{INK}" stroke-width="1.2"/>'
            f'<circle cx="{cx + h * .45:.1f}" cy="{cy - h * .45:.1f}" r="{h * .07:.1f}" fill="{INK}"/>')


def _cube(cx, cy, s, col=GRN):
    a = s * .8
    return f'<rect x="{cx - a / 2:.1f}" y="{cy - a / 2:.1f}" width="{a:.1f}" height="{a:.1f}" rx="3" fill="{col}" stroke="{INK}" stroke-width="1.8"/>'


def obj(kind, cx, cy, s, crossed=False, col=None):
    if kind == 'apple': b = MP._apple(cx, cy, s)
    elif kind == 'cookie': b = MP._cookie(cx, cy, s)
    elif kind == 'star': b = MP._star(cx, cy, s)
    elif kind == 'ball': b = _ball(cx, cy, s)
    elif kind == 'fish': b = _fish(cx, cy, s)
    elif kind == 'duck': b = _duck(cx, cy, s)
    elif kind == 'cube': b = _cube(cx, cy, s, col or GRN)
    else: b = MP._counter(cx, cy, s, col or RED)
    if crossed: b += xmark(cx, cy, s * .42)
    return f'<g data-obj="{kind}"{" data-x=\"1\"" if crossed else ""}>{b}</g>'


def group_body(kind, n, s=52, per=5, crossed=0, x0=0, y0=0, col=None):
    """n objects in rows of `per` (the last `crossed` crossed out). Returns (body, width, height)."""
    p = s * 1.18
    cols = min(n, per) if n else 1
    rows = math.ceil(n / per) if n else 1
    b = ''
    for i in range(n):
        r_, c_ = divmod(i, per)
        b += obj(kind, x0 + 6 + p / 2 + c_ * p, y0 + 6 + p / 2 + r_ * p, s, i >= n - crossed, col)
    return b, 12 + cols * p, 12 + rows * p


def group(kind, n, s=52, per=5, crossed=0):
    b, w, h = group_body(kind, n, s, per, crossed)
    return svg(w, h, b)


def two_groups(kind, a, b, s=50, gap=40):
    """a objects, a gap, then b more (the added ones in a second color for counters and cubes)."""
    per = 5
    b1, w1, h1 = group_body(kind, a, s, per)
    b2, w2, h2 = group_body(kind, b, s, per, x0=w1 + gap, y0=6, col=YEL if kind in ('counter', 'cube') else None)
    H = max(h1, h2 + 12)
    box = (f'<rect x="{w1 + gap - 8:.1f}" y="3" width="{w2 + 10:.1f}" height="{h2 + 6:.1f}" rx="14" fill="#fff7e0" '
           f'stroke="{INK}" stroke-width="2.4" stroke-dasharray="9 6"/>')                 # the "more" group, in a dashed box
    return svg(w1 + gap + w2 + 6, H, b1 + box + b2)


def panels(kind, first, now, s=44, per=3):
    """Two labeled panels, First and Now, each holding its objects (the same size in both)."""
    p = s * 1.18
    cols = min(per, max(first, now))
    rows = math.ceil(max(first, now) / per)
    pw, ph = 24 + cols * p, 50 + rows * p
    out = ''
    for j, (lab, n) in enumerate((('First', first), ('Now', now))):
        x = j * (pw + 40)
        body, _, _ = group_body(kind, n, s, per, x0=x + 6, y0=40)
        out += (f'<g data-panel="{lab.lower()}"><rect x="{x + 2}" y="2" width="{pw - 4:.1f}" height="{ph - 4:.1f}" rx="12" fill="{PANEL}" stroke="{INK}" stroke-width="2.5"/>'
                + text(x + pw / 2, 30, lab, 24) + body + '</g>')
    arrow_x = pw + 6
    out += (f'<line x1="{arrow_x:.1f}" y1="{ph / 2:.1f}" x2="{arrow_x + 26:.1f}" y2="{ph / 2:.1f}" stroke="{INK}" stroke-width="4"/>'
            f'<polygon points="{arrow_x + 28:.1f},{ph / 2:.1f} {arrow_x + 18:.1f},{ph / 2 - 8:.1f} {arrow_x + 18:.1f},{ph / 2 + 8:.1f}" fill="{INK}"/>')
    return svg(2 * pw + 40, ph, out)


def ten_frame(red=0, yel=0, crossed=0, empty=0, cell=46):
    """A ten frame: `red` red counters (the last `crossed` of them crossed out), then `yel` yellow (added) counters,
    then `empty` dashed empty circles (counters taken away)."""
    cells = ['r'] * (red - crossed) + ['x'] * crossed + ['y'] * yel + ['e'] * empty
    b = ''
    for i in range(10):
        c, r_ = i % 5, i // 5
        x, y = 4 + c * cell, 4 + r_ * cell
        b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
        if i < len(cells):
            k = cells[i]
            cx, cy, rr = x + cell / 2, y + cell / 2, cell * .36
            if k == 'e':
                g = f'<circle cx="{cx}" cy="{cy}" r="{rr:.1f}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="5 4"/>'
            else:
                g = f'<circle cx="{cx}" cy="{cy}" r="{rr:.1f}" fill="{YEL if k == "y" else RED}" stroke="{INK}" stroke-width="1.8"/>'
                if k == 'x': g += xmark(cx, cy, cell * .3, 3.5)
            b += f'<g data-cell="{k}">{g}</g>'
    return svg(8 + 5 * cell, 8 + 2 * cell, b)


def num(n, size=44):
    """a numeral to circle."""
    return f'<span style="font-size:{size}px;white-space:nowrap">{n}</span>'


def num_of(opt):
    return int(re.sub(r'<[^>]+>', '', str(opt)).strip())


# ---------------------------------------------------------------- reading the pictures (for solve)
def objs(s):
    return re.findall(r'<g data-obj="([a-z]+)"( data-x="1")?>', s or '')


def n_kept(s):
    """objects that are not crossed out."""
    return sum(1 for _, x in objs(s) if not x)


def n_crossed(s):
    return sum(1 for _, x in objs(s) if x)


def cells(s):
    return re.findall(r'data-cell="([ryxe])"', s or '')


def panel_counts(s):
    """{'first': n, 'now': n}: the objects inside each panel."""
    out = {}
    for m in re.finditer(r'<g data-panel="(first|now)">', s):
        rest = s[m.end():]
        nxt = re.search(r'<g data-panel=', rest)
        part = rest[:nxt.start()] if nxt else rest
        out[m.group(1)] = len(re.findall(r'data-obj="', part))
    return out


def min_h(s, unit, mm=6.5, lo=16, hi=46):
    """mm: the smallest print height that keeps one object (`unit` drawing units tall: an object, a ten frame cell)
    at least `mm` tall on paper."""
    H = float(re.search(r'viewBox="[-0-9.]+ [-0-9.]+ [0-9.]+ ([0-9.]+)"', s).group(1))
    return int(max(lo, min(hi, math.ceil(mm * H / unit))))
