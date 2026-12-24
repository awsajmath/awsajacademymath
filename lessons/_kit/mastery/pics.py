"""Pictures that ARE the question (Mastery Practice, "Two of each", Tim 24 Dec): plain, black on white, no hints. The same drawing
with colors is for the charts and the Steps. art(p, picture, key) puts one in a problem: art = the question's picture (or the empty
one to draw on), key = the picture of the answer, short = the answer the Steps and tools end on, big = a tall picture on paper."""
import math
from draw import *

def art(p, a='', key='', short='', big=False):
    for k, v in (('art', a), ('key', key), ('short', short), ('big', big)):
        if v: p[k] = v
    return p
def side(a, b, w=220, h=130): return svg(h, f'<g transform="translate({-w / 4 + 4:.0f} 0)">{a}</g><g transform="translate({w / 4 - 4:.0f} 0)">{b}</g>', w)

def clock(t=None, cx=75, cy=75, r=68, col=False, fives=0, only='', lit=()):
    """t = minutes after 12:00, or None for an empty clock. col = blue short hand, orange long hand; fives = 5, 10, 15 ... outside, up to that number;
    only = 'h' or 'm': one hand; lit = numbers in yellow. The hands never cover the numbers."""
    p = lambda d, a: (cx + d * math.sin(math.radians(a)), cy - d * math.cos(math.radians(a))); k = r / 68
    o = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#222" stroke-width="{3 * k:.1f}"/>'
    for i in range(60):
        a, b = p(r - 2, i * 6), p(r - (8 if i % 5 == 0 else 5) * k, i * 6); o += f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="#222" stroke-width="{2.2 * k if i % 5 == 0 else k:.1f}"/>'
    for i in range(1, 13):
        x, y = p(r - 18 * k, i * 30)
        if i in lit: o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{10.5 * k:.1f}" fill="{YE}"/>'
        o += tx(round(x, 1), round(y + 5.5 * k, 1), str(i), round(15 * k, 1))
    if t is not None:
        for n, d, a, w, c in (('h', r * .4, t / 2, 6, BL if col else '#111'), ('m', r * .6, t % 60 * 6, 3.5, OR if col else '#111')):
            if only in ('', n): x, y = p(d, a); o += f'<path d="M{cx} {cy}L{x:.1f} {y:.1f}" stroke="{c}" stroke-width="{w * k:.1f}" stroke-linecap="round"/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="{4 * k:.1f}" fill="#111"/>'
    for i in range(1, fives + 1): x, y = p(r + 13, i * 30); o += tx(round(x, 1), round(y + 5, 1), str(i * 5), 13, RE)
    return o

def rect(l, w, u='cm', lab=2, W=220, H=130, s=None, cols=None, fill='#fff'):
    """a rectangle with its real shape; lab = 2 sides or 4 sides with their length, 0 = none, or a dict {side: text} of b, r, t, l"""
    s = s or min(120 / l, 78 / w); a, b = l * s, w * s; x, y = (W - a) / 2, (H - b) / 2; cl, cw = cols or ('#111', '#111')
    o = f'<rect x="{x:.1f}" y="{y:.1f}" width="{a:.1f}" height="{b:.1f}" fill="{fill}" stroke="#222" stroke-width="2"/>'
    if cols: o += f'<path d="M{x:.1f} {y:.1f}h{a:.1f}M{x:.1f} {y + b:.1f}h{a:.1f}" stroke="{cl}" stroke-width="4"/><path d="M{x:.1f} {y:.1f}v{b:.1f}M{x + a:.1f} {y:.1f}v{b:.1f}" stroke="{cw}" stroke-width="4"/>'
    L = lab if isinstance(lab, dict) else dict(b=f'{l} {u}', r=f'{w} {u}', **(dict(t=f'{l} {u}', l=f'{w} {u}') if lab == 4 else {})) if lab else {}
    for k, t in L.items():
        q = t.startswith('?'); X, Y, A = dict(b=(110, y + b + 19, 'middle'), t=(110, y - 7, 'middle'), r=(x + a + 6, y + b / 2 + 6, 'start'), l=(x - 6, y + b / 2 + 6, 'end'))[k]
        o += tx(round(X, 1), round(Y, 1), t.strip(), 16, RE if q else cl if k in 'bt' else cw, A)
    return o
def squares(cols, rows, W=220, H=130, s=None, shade=(), c=B5):
    """an empty square grid (to draw on), or with some squares in color: shade = {(column, row)} from the top left"""
    s = s or min(200 / cols, 122 / rows); x, y = (W - cols * s) / 2, (H - rows * s) / 2
    return ''.join(f'<rect x="{x + i * s:.1f}" y="{y + j * s:.1f}" width="{s:.1f}" height="{s:.1f}" fill="{c if (i, j) in shade else "#fff"}" stroke="#777" stroke-width="1"/>' for j in range(rows) for i in range(cols))

def lessons(): return {}          # drawings only
