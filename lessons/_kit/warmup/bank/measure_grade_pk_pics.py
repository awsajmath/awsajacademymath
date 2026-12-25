"""Pictures for the Pre-K 4 measure papers (measure_grade_pk.py). Our own SVG, in the PK lessons' style (one dark
outline, flat colors); objects from cpv_grade_pk_pics.py and measure_draw.py.

Every choice is drawn in a box of the same size as the other choices of its question, and carries a data attribute,
so solve() reads the answer again from the drawing:
  <g data-size="64">            an object drawn 64 units wide (big or small)
  <g data-len="9">              a strip (pencil, ribbon) 9 units long, from the start line
  <g data-cube="1">             one cube of a tower
  <g data-container="bucket">   a container (how much it holds)
  <g data-level="1">            a glass: 1 full, 0 empty
  <g data-stone="1">            one stone in a pitcher
  <g data-pan="L" data-thing="brick" data-low="1">   one pan of a balance (data-low: that pan is down)
  <g data-when="night">         a day or night picture
  <g data-seq="egg" data-step="0">  one picture of a sequence (0 first)
  <g data-sand="top|mid|bottom">    a sand timer;  <g data-toast="1|2|3"> toast (3: in the longest)
"""
import math
import re

from . import cpv_grade_pk_pics as P
from . import measure_draw as D

INK = P.INK
svg = P.svg
K = f'stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"'


# ---------------------------------------------------------------- big and small
def sized(kind, s, box=130, col=None):
    """one object s units wide, standing on the floor of a box x box cell (every choice the same box)."""
    return svg(box, box, f'<g data-size="{s}">' + P.obj(kind, box / 2, box - 8 - s * .5, s, col) + '</g>')


# ---------------------------------------------------------------- long and short
STRIP_KINDS = ['pencil', 'crayon', 'ribbon', 'straw', 'marker']


def strip(kind, n, total=10, W=440, h=40):
    """a strip n units long (of total), from a dashed start line: every strip the same box."""
    m = 12
    u = (W - 2 * m) / total
    b = f'<line x1="{m - 3}" y1="0" x2="{m - 3}" y2="{h + 12}" stroke="#888" stroke-width="2" stroke-dasharray="5 4"/>'
    b += f'<g data-len="{n}">' + D.obj(kind, m, m + n * u, h / 2 + 6, h) + '</g>'
    return svg(W, h + 12, b)


# ---------------------------------------------------------------- tall and short
TOWER_COLS = ['#d62828', '#2f6fd1', '#3f9a4a', '#f2c300', '#8e5bc5', '#ef8a1d']


def tower(n, col, W=100, H=280, s=30):
    """n cubes from the ground, in a fixed W x H box."""
    b = f'<line x1="4" y1="{H - 6}" x2="{W - 4}" y2="{H - 6}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n):
        b += (f'<g data-cube="1"><rect x="{W / 2 - s / 2}" y="{H - 6 - (i + 1) * s}" width="{s}" height="{s}" '
              f'fill="{col}" stroke="{INK}" stroke-width="2"/></g>')
    return svg(W, H, b)


# ---------------------------------------------------------------- capacity
HOLDS = {'spoon': 1, 'cup': 2, 'bottle': 3, 'bucket': 4, 'bath': 5}      # how much each holds, in order


def container(kind):
    s = D.container(kind)
    return s.replace('>', f'><g data-container="{kind}">', 1).replace('</svg>', '</g></svg>')


def glass(level):
    s = D.glass(level)
    return s.replace('>', f'><g data-level="{level}">', 1).replace('</svg>', '</g></svg>')


def jug(n, cap=7):
    """a pitcher with n stones in it (it holds about cap)."""
    W, H = 200, 220
    b = (f'<path d="M40,30 L160,30 L150,206 Q150,212 144,212 L56,212 Q50,212 50,206 Z" fill="#eef7fd" {K}/>'
         f'<path d="M160,48 Q196,54 190,100 Q186,128 156,130" fill="none" stroke="{INK}" stroke-width="5"/>')
    per, r = 3, 19
    for i in range(n):
        rr, cc = divmod(i, per)
        cx = 100 + (cc - 1) * 2 * r + (r * .5 if rr % 2 else 0) - (r * .25)
        cy = 206 - r - rr * 1.75 * r
        b += (f'<g data-stone="1"><ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r:.1f}" ry="{r * .82:.1f}" fill="#9e9e9e" '
              f'stroke="{INK}" stroke-width="2"/></g>')
    return svg(W, H, b)


# ---------------------------------------------------------------- balances
def balance(left, right, tip, W=400, nl=0, nr=0):
    """a pan balance; left / right is a thing (measure_draw.thing) or 'cubes' (nl / nr of them). tip: the low side
    ('L' or 'R') or 'level'."""
    d = {'L': 22, 'R': -22, 'level': 0}[tip]
    cx, cy = W / 2, 120
    off = W / 2 - 96
    lx, ly, rx, ry = cx - off, cy + d, cx + off, cy - d
    b = (f'<polygon points="{cx - 40},{cy + 96} {cx + 40},{cy + 96} {cx + 10},{cy} {cx - 10},{cy}" fill="#9aa3ad" stroke="{INK}" stroke-width="2"/>'
         f'<line x1="{lx}" y1="{ly}" x2="{rx}" y2="{ry}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="{cx}" cy="{cy}" r="9" fill="{INK}"/>')
    for side, x, y, what, n in (('L', lx, ly, left, nl), ('R', rx, ry, right, nr)):
        pw = 84
        b += (f'<g data-pan="{side}" data-thing="{what}" data-low="{int(tip == side)}">'
              f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 12}" stroke="{INK}" stroke-width="3"/>'
              f'<path d="M{x - pw},{y + 12} L{x + pw},{y + 12} Q{x},{y + 38} {x - pw},{y + 12} Z" fill="#c9ccd1" stroke="{INK}" stroke-width="2"/>')
        if what == 'cubes':
            per = min(n, 5)
            for i in range(n):
                r_, c_ = divmod(i, per)
                inrow = min(per, n - r_ * per)
                b += '<g data-cube="1">' + D.thing('cube', x + (c_ - (inrow - 1) / 2) * 28, y + 12 - r_ * 27) + '</g>'
        else:
            b += D.thing(what, x, y + 12)
        b += '</g>'
    return svg(W, cy + 100, b)


HEAVY = ['brick', 'melon', 'book']
LIGHT = ['feather', 'leaf']


def thing(kind, box=150):
    """one thing (measure_draw.thing) standing in a box x box cell, for heavy or light."""
    s = 1.35
    return svg(box, box, f'<g data-thing="{kind}">' + D.thing(kind, box / 2, box * .72, s) + '</g>')


# ---------------------------------------------------------------- day and night
def sky(when, box=150):
    if when == 'night':
        b = (f'<rect x="4" y="4" width="{box - 8}" height="{box - 8}" rx="14" fill="#1f2a5a" stroke="{INK}" stroke-width="2.4"/>'
             f'<circle cx="{box * .62}" cy="{box * .38}" r="{box * .2}" fill="#f6e27a"/>'
             f'<circle cx="{box * .7}" cy="{box * .32}" r="{box * .18}" fill="#1f2a5a"/>')
        b += ''.join(re_star(x * box, y * box, box * .09) for x, y in ((.22, .26), (.3, .66), (.68, .74)))
    else:
        b = (f'<rect x="4" y="4" width="{box - 8}" height="{box - 8}" rx="14" fill="#bfe6ff" stroke="{INK}" stroke-width="2.4"/>'
             f'<circle cx="{box * .36}" cy="{box * .38}" r="{box * .14}" fill="#f9c80e" stroke="{INK}" stroke-width="2"/>')
        b += ''.join(f'<line x1="{box * .36 + math.cos(a) * box * .19:.1f}" y1="{box * .38 + math.sin(a) * box * .19:.1f}" '
                     f'x2="{box * .36 + math.cos(a) * box * .26:.1f}" y2="{box * .38 + math.sin(a) * box * .26:.1f}" stroke="#f0a500" stroke-width="4" stroke-linecap="round"/>'
                     for a in [i * math.pi / 4 for i in range(8)])
        b += (f'<ellipse cx="{box * .68}" cy="{box * .72}" rx="{box * .2}" ry="{box * .08}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
              f'<circle cx="{box * .62}" cy="{box * .66}" r="{box * .08}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    return svg(box, box, f'<g data-when="{when}">{b}</g>')


def re_star(cx, cy, r):
    pts = ' '.join(f'{cx + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5):.1f},{cy - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5):.1f}'
                   for i in range(10))
    return f'<polygon points="{pts}" fill="#f6e27a"/>'


def _bed(b):
    return (f'<rect x="{b * .12}" y="{b * .3}" width="{b * .1}" height="{b * .5}" fill="#a0703c" {K}/>'
            f'<rect x="{b * .12}" y="{b * .56}" width="{b * .76}" height="{b * .16}" fill="#a0703c" {K}/>'
            f'<rect x="{b * .78}" y="{b * .48}" width="{b * .1}" height="{b * .32}" fill="#a0703c" {K}/>'
            f'<ellipse cx="{b * .32}" cy="{b * .5}" rx="{b * .1}" ry="{b * .06}" fill="#fff" {K}/>'
            f'<rect x="{b * .4}" y="{b * .44}" width="{b * .4}" height="{b * .14}" rx="6" fill="#5c8fd6" {K}/>')


def _toothbrush(b):
    return (f'<rect x="{b * .16}" y="{b * .54}" width="{b * .58}" height="{b * .08}" rx="5" fill="#4fb3a9" {K}/>'
            f'<rect x="{b * .62}" y="{b * .4}" width="{b * .2}" height="{b * .14}" fill="#fff" {K}/>'
            + ''.join(f'<line x1="{b * (.64 + i * .04):.1f}" y1="{b * .4}" x2="{b * (.64 + i * .04):.1f}" y2="{b * .54}" stroke="#9ad" stroke-width="2"/>' for i in range(4)))


def _bowl(b):
    return (f'<path d="M{b * .16},{b * .5} L{b * .84},{b * .5} Q{b * .8},{b * .78} {b * .5},{b * .78} Q{b * .2},{b * .78} {b * .16},{b * .5} Z" fill="#f4a261" {K}/>'
            f'<ellipse cx="{b * .5}" cy="{b * .5}" rx="{b * .34}" ry="{b * .06}" fill="#fff8e1" {K}/>'
            f'<line x1="{b * .56}" y1="{b * .48}" x2="{b * .82}" y2="{b * .24}" stroke="#9aa3ad" stroke-width="6" stroke-linecap="round"/>')


def _ball(b):
    return P.obj('ball', b / 2, b * .55, b * .52, 'red')


WHEN = {'bed': 'night', 'toothbrush': 'night', 'ball': 'day', 'bowl': 'day'}
_ACT = {'bed': _bed, 'toothbrush': _toothbrush, 'bowl': _bowl, 'ball': _ball}


def act(kind, box=150):
    """something we do in the day (ball, breakfast bowl) or at night (bed, brushing teeth)."""
    return svg(box, box, f'<g data-when="{WHEN[kind]}" data-act="{kind}">{_ACT[kind](box)}</g>')


# ---------------------------------------------------------------- first, then, finally
def _egg(b, step):
    if step == 2:
        return (f'<ellipse cx="{b * .5}" cy="{b * .58}" rx="{b * .22}" ry="{b * .2}" fill="#f9d649" {K}/>'
                f'<circle cx="{b * .5}" cy="{b * .34}" r="{b * .14}" fill="#f9d649" {K}/>'
                f'<circle cx="{b * .45}" cy="{b * .31}" r="{b * .025}" fill="{INK}"/>'
                f'<polygon points="{b * .56},{b * .34} {b * .66},{b * .37} {b * .56},{b * .4}" fill="#f08a24" {K}/>'
                f'<path d="M{b * .28},{b * .8} L{b * .36},{b * .7} L{b * .44},{b * .8} L{b * .5},{b * .72} L{b * .56},{b * .8} L{b * .64},{b * .7} L{b * .72},{b * .8} Z" fill="#fff" {K}/>')
    s = f'<ellipse cx="{b * .5}" cy="{b * .54}" rx="{b * .22}" ry="{b * .3}" fill="#fff" {K}/>'
    if step == 1:
        s += f'<polyline points="{b * .3},{b * .46} {b * .38},{b * .4} {b * .44},{b * .48} {b * .52},{b * .38} {b * .58},{b * .48} {b * .66},{b * .4} {b * .7},{b * .46}" fill="none" {K}/>'
    return s


def _plant(b, step):
    soil = f'<rect x="{b * .18}" y="{b * .74}" width="{b * .64}" height="{b * .12}" rx="4" fill="#8d5a2b" {K}/>'
    if step == 0:
        return soil + f'<ellipse cx="{b * .5}" cy="{b * .7}" rx="{b * .07}" ry="{b * .045}" fill="#c69c6d" {K}/>'
    stem = f'<line x1="{b * .5}" y1="{b * .74}" x2="{b * .5}" y2="{b * (.5 if step == 1 else .3)}" stroke="#3f9a4a" stroke-width="4"/>'
    leaves = (f'<ellipse cx="{b * .42}" cy="{b * .56}" rx="{b * .08}" ry="{b * .04}" fill="#3f9a4a" {K}/>'
              f'<ellipse cx="{b * .58}" cy="{b * .52}" rx="{b * .08}" ry="{b * .04}" fill="#3f9a4a" {K}/>')
    if step == 1: return soil + stem + leaves
    return soil + stem + leaves + re.sub(r'<line[^>]*/>', '', P._flower(b * .5, b * .3, b * .4, P.COL['red']), count=1)


def _bread(b, step):
    sl = lambda y, f='#f1cf8b': (f'<rect x="{b * .2}" y="{b * y}" width="{b * .6}" height="{b * .12}" rx="6" fill="{f}" {K}/>')
    if step == 0: return sl(.56)
    if step == 1: return sl(.56) + f'<rect x="{b * .24}" y="{b * .5}" width="{b * .52}" height="{b * .07}" fill="#f7d33a" {K}/>'
    return sl(.56) + f'<rect x="{b * .24}" y="{b * .5}" width="{b * .52}" height="{b * .07}" fill="#f7d33a" {K}/>' + sl(.38)


SEQ = {'egg': _egg, 'plant': _plant, 'bread': _bread}
SEQ_WORDS = {'egg': ('the egg', 'the crack', 'the chick'), 'plant': ('the seed', 'the sprout', 'the flower'),
             'bread': ('the bread', 'the cheese', 'the sandwich')}


def seq(name, step, box=150):
    return svg(box, box, f'<g data-seq="{name}" data-step="{step}">{SEQ[name](box, step)}</g>')


# ---------------------------------------------------------------- timers and toast
def timer(state, box=150):
    """a sand timer: all the sand at the top (just started), some in each half, or all at the bottom (finished)."""
    b = box
    x0, x1, yt, ym, yb = b * .3, b * .7, b * .14, b * .5, b * .86
    s = (f'<rect x="{b * .24}" y="{b * .08}" width="{b * .52}" height="{b * .06}" rx="3" fill="#a0703c" {K}/>'
         f'<rect x="{b * .24}" y="{b * .86}" width="{b * .52}" height="{b * .06}" rx="3" fill="#a0703c" {K}/>')
    top = {'top': .9, 'mid': .45, 'bottom': 0}[state]
    bot = {'top': 0, 'mid': .45, 'bottom': .9}[state]
    if top:
        yy = ym - (ym - yt) * top
        hw = (b * .2) * (ym - yy) / (ym - yt)
        s += f'<polygon points="{b * .5 - hw:.1f},{yy:.1f} {b * .5 + hw:.1f},{yy:.1f} {b * .5},{ym - 2:.1f}" fill="#e9c46a"/>'
    if bot:
        yy = yb - (yb - ym) * bot
        hw = (b * .2) * (yy - ym) / (yb - ym)
        s += f'<polygon points="{b * .5 - hw:.1f},{yy:.1f} {b * .5 + hw:.1f},{yy:.1f} {x1:.1f},{yb:.1f} {x0:.1f},{yb:.1f}" fill="#e9c46a"/>'
    s += f'<path d="M{x0},{yt} L{x1},{yt} L{b * .52},{ym} L{x1},{yb} L{x0},{yb} L{b * .48},{ym} Z" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    return svg(b, b, f'<g data-sand="{state}">{s}</g>')


TOAST = {1: '#f6e2b3', 2: '#d9a05b', 3: '#7a4a22'}


def toast(k, box=150):
    b = box
    s = (f'<path d="M{b * .24},{b * .84} L{b * .24},{b * .38} Q{b * .16},{b * .2} {b * .36},{b * .18} Q{b * .5},{b * .1} {b * .64},{b * .18} '
         f'Q{b * .84},{b * .2} {b * .76},{b * .38} L{b * .76},{b * .84} Z" fill="{TOAST[k]}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    return svg(b, b, f'<g data-toast="{k}">{s}</g>')
