"""Mastery Practice, group qg (2D shapes, sorting, counting, patterns): the shared drawings and the problem maker. Plain pictures are
black on white; the same drawing with colors is for the charts, the Steps and the answers. Shapes have their real proportions."""
import math, random
from draw import *
from content import P
from column import WHO, index
from pics import art

NS = dict(circle=0, oval=0, triangle=3, square=4, rectangle=4, rhombus=4, trapezoid=4, kite=4, parallelogram=4, quadrilateral=4, pentagon=5, hexagon=6, octagon=8)
NAME = {3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 8: 'octagon'}
an = lambda t: ('an ' if t[0] in 'aeiou' else 'a ') + t
cap = lambda t: t[0].upper() + t[1:]
pl = lambda n, w: f'{n} {w}' if n == 1 else f'{n} ' + {'vertex': 'vertices', 'child': 'children', 'fish': 'fish', 'box': 'boxes', 'rhombus': 'rhombuses', 'leaf': 'leaves'}.get(w, w + 's')
pls = lambda w: pl(2, w)[2:]
ands = lambda L: L[0] if len(L) < 2 else ', '.join(L[:-1]) + ' and ' + L[-1]
upto = lambda n, a=1: ', '.join(str(i) for i in range(a, n + 1))
LET = 'ABCDEFGH'
def reg(n, a=-90): return [(math.cos(math.radians(a + i * 360 / n)), math.sin(math.radians(a + i * 360 / n))) for i in range(n)]
# every name has some looks; the first is the common one
FORM = dict(
    triangle=[reg(3), [(0, 0), (0, 3), (4, 3)], [(1, 0), (2, 3.6), (0, 3.6)], [(3, 0), (5, 2), (0, 2)], [(.8, 0), (4, 2.2), (0, 3.2)]],
    square=[[(0, 0), (1, 0), (1, 1), (0, 1)]], rectangle=[[(0, 0), (2, 0), (2, 1), (0, 1)], [(0, 0), (3, 0), (3, 1), (0, 1)], [(0, 0), (1, 0), (1, 1.8), (0, 1.8)]],
    rhombus=[[(1.1, 0), (2.2, 1.6), (1.1, 3.2), (0, 1.6)]], trapezoid=[[(1, 0), (3, 0), (4, 2), (0, 2)]], kite=[[(1.2, 0), (2.4, 1.2), (1.2, 3.6), (0, 1.2)]], parallelogram=[[(1, 0), (4, 0), (3, 1.7), (0, 1.7)]],
    quadrilateral=[[(.3, .4), (3, 0), (3.6, 2.8), (0, 2.2)], [(0, 0), (2.4, .5), (3.4, 2.6), (.6, 2.2)]],
    pentagon=[reg(5), [(0, 1.2), (1.4, 0), (2.8, 1.2), (2.8, 3), (0, 3)], [(0, 0), (2.4, 0), (3.6, 1.3), (2.4, 2.6), (0, 2.6)], [(.7, 0), (3.2, .5), (3.4, 2.4), (1.6, 3.1), (0, 1.9)]],
    hexagon=[reg(6, 0), [(0, 0), (1.5, 0), (1.5, 1.5), (3, 1.5), (3, 3), (0, 3)], [(1, 0), (3, 0), (4.4, 1.1), (3.4, 2.4), (.8, 2.4), (0, 1.1)], reg(6, 30)],
    octagon=[reg(8, 22.5), [(1, 0), (3.2, 0), (4.2, 1), (4.2, 2), (3.2, 3), (1, 3), (0, 2), (0, 1)]])

def poly(n, v=0, rot=0):
    """the corners round 0, 0 in a box with its longest side 1"""
    p = FORM[n][v % len(FORM[n])]; a = math.radians(rot); q = [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in p]
    X, Y = [z[0] for z in q], [z[1] for z in q]; s = max(max(X) - min(X), max(Y) - min(Y)); mx_, my = (max(X) + min(X)) / 2, (max(Y) + min(Y)) / 2
    return [((x - mx_) / s, (y - my) / s) for x, y in q]
class S:
    """a shape: its name, which look (v) and how far it is turned"""
    def __init__(s, n, v=0, rot=0): s.n, s.v, s.rot = n, v, rot; s.k = NS[n]
    def at(s, x, y, z): return [(x + a * z, y + b * z) for a, b in poly(s.n, s.v, s.rot)]
    def key(s): return s.n, s.v, s.rot
    def draw(s, x, y, z, fill='#fff', sides=0, corners=0, num=True, w=2.4, miss=None, ink='#111'):
        """sides, corners = how many to mark (orange lines, green dots); miss = the side left out"""
        if s.n == 'circle': return f'<circle cx="{x:g}" cy="{y:g}" r="{z / 2:g}" fill="{fill}" stroke="{ink}" stroke-width="{w}"/>'
        if s.n == 'oval': return f'<ellipse cx="{x:g}" cy="{y:g}" rx="{z / 2:g}" ry="{z * .32:g}" fill="{fill}" stroke="{ink}" stroke-width="{w}"/>'
        p = s.at(x, y, z); m = len(p); d = 'M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in p) + 'Z'
        if miss is not None: q = p[miss + 1:] + p[:miss + 1]; o = f'<path d="M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in q) + f'" fill="none" stroke="{ink}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
        else: o = f'<path d="{d}" fill="{fill}" stroke="{ink}" stroke-width="{w}" stroke-linejoin="round"/>'
        cx, cy = sum(a for a, _ in p) / m, sum(b for _, b in p) / m; ar = sum(p[i][0] * p[(i + 1) % m][1] - p[(i + 1) % m][0] * p[i][1] for i in range(m)); sg = 1 if ar > 0 else -1
        for i in range(sides):
            (a, b), (c, e) = p[i], p[(i + 1) % m]; L = math.hypot(c - a, e - b); nx, ny = (e - b) / L * sg, -(c - a) / L * sg
            o += f'<path d="M{a:.1f} {b:.1f}L{c:.1f} {e:.1f}" stroke="{OR}" stroke-width="4.5" stroke-linecap="round"/>' + (tx(round((a + c) / 2 + nx * 13, 1), round((b + e) / 2 + ny * 13 + 6, 1), i + 1, 17, OR) if num else '')
        for i in range(corners):
            a, b = p[i]; (c, e), (f, g) = p[i - 1], p[(i + 1) % m]; u = [((q[0] - a) / math.hypot(q[0] - a, q[1] - b), (q[1] - b) / math.hypot(q[0] - a, q[1] - b)) for q in ((c, e), (f, g))]; vx, vy = -(u[0][0] + u[1][0]), -(u[0][1] + u[1][1]); L = math.hypot(vx, vy) or 1
            cr = (a - c) * (g - b) - (b - e) * (f - a); k = -1 if cr * sg < 0 else 1       # a corner that points in: its number goes to the outside too
            o += f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4.6" fill="{GR}"/>' + (tx(round(a + k * vx / L * 15, 1), round(b + k * vy / L * 15 + 6, 1), i + 1, 17, GR) if num else '')
        return o
    def tool(s):
        """its set-up in 2D shapes"""
        return dict(name=s.n, **(dict(rotate=s.rot % 360) if s.rot else {}))

def one(s, h=130, z=None, **k): return svg(h, s.draw(110, h / 2, z or (h - 30 - (26 if k.get('sides') or k.get('corners') else 0)), **k))
def grid_(L, letters=True, col=None, h=None, per=None, ring=(), z0=62):
    """shapes in 1 or 2 rows with their letters; col = {number: color}; ring = these get a ring"""
    n = len(L); per = per or (n if n < 5 else -(-n // 2)); rows = -(-n // per); cw = 220 / per; z = min(z0, cw - 12); rh = z + (24 if letters else 10); H = h or rows * rh + 8; o = ''
    for i, s in enumerate(L):
        r = i // per; m = min(per, n - r * per); x = 110 + (i % per - (m - 1) / 2) * cw; y = 4 + r * rh + z / 2 + (H - rows * rh - 8) / 2
        o += s.draw(round(x, 1), round(y, 1), z - 4, fill=(col or {}).get(i, '#fff')) + (tx(round(x, 1), round(y + z / 2 + 17, 1), LET[i], 17, RE if i in ring else '#111') if letters else '')
    return svg(H, o)
def boxes(L, titles, col=None, letters=None, h=130, start=0, c=(BL, OR)):
    """2 boxes with a title (or none: '?') and shapes in them"""
    o = ''; k = start
    for j, (G, t) in enumerate(zip(L, titles)):
        x = 4 + j * 108; o += f'<rect x="{x}" y="4" width="104" height="{h - 8}" rx="10" fill="#fff" stroke="#222" stroke-width="1.8"/>' + (tx(x + 52, 24, t, 15 if len(t) < 13 else 13, c[j] if col else '#111') if t else '')
        n = len(G); per = 1 if n == 1 else 2; rows = -(-n // 2) or 1; top = 28 if t else 8; rh = (h - 12 - top) / rows; z = min(41, rh - (20 if letters else 6))
        for i, s in enumerate(G):
            m = min(per, n - i // per * per); X = x + 52 + (i % per - (m - 1) / 2) * 50; Y = top + (i // per) * rh + (z + 4) / 2 + (rh - z - (20 if letters else 6)) / 2 + 2
            o += s.draw(round(X, 1), round(Y, 1), z, fill=(col or {}).get(k, '#fff')) + (tx(round(X, 1), round(Y + z / 2 + 15, 1), LET[k], 15) if letters else ''); k += 1
    return svg(h, o)
def big(t, h=90, z=30, c='#111', sub=''): t = str(t); z = min(z, 200 / max(1, len(t)) / .55); return svg(h, hl(110 - len(t) * z * .3 - 8, h / 2 - z * .85 - (10 if sub else 0), len(t) * z * .6 + 16, z * 1.5) + tx(110, h / 2 + z * .27 - (10 if sub else 0), t, round(z, 1), c) + (tx(110, h - 8, sub, 17) if sub else ''))

def mk(q, how, ans, tools, say, cv, fig, a='', key='', short='', tall=True, sum_=None, done=0):
    """a problem with its pictures. sum_ = the bare question for tools that cannot see the picture"""
    p = P(q, how, ans, tools, say, cv, q=True, done=done); p['fig'] = list(fig)
    if sum_: p['sum'] = [sum_[0], sum_[1], sum_[2] if len(sum_) > 2 else '']
    return art(p, a, key, short, tall)
def boxtool(items, bx, ask, fin, why, echo, eq, **k):
    """the Sorter with the problem's own cards. items: (picture, box, why, name)"""
    if len(items) > 4: items = [(i[0], i[1], 'These fit' if i[1] == 0 else 'These are next', i[3]) for i in sorted(items, key=lambda i: i[1])]      # the Sorter takes them box by box
    w = dict(do='boxes', items=[list(i[:3]) for i in items], boxes=list(bx), ask=ask, fin=fin, why=why, echo=echo, eq=list(eq), names=[i[3] for i in items], **k)
    return dict(k='sorter', items=[i[3] for i in items], groups=list(bx), answers=[i[1] for i in items], work=w)
def asktool(q, of, yes, bx, fin, wh, echo, eq, **k):
    """Match lines with 1 yes or no question for each thing"""
    return dict(k='matchline', a=2, b=2, kind_a='counter', kind_b='counter', work=dict(do='ask', q=q, of=of, yes=yes, boxes=list(bx), fin=fin, wh=wh, echo=echo, eq=list(eq), **k))
def tabtool(head, rows, say, eq, why, echo):
    """a table that is filled in step by step. A cell 'x@2' comes in at step 2. The last sentence holds the answer in [ ]"""
    s = list(say); s[-1] += f' // {why} // {echo}'
    return dict(k='datatable', work=dict(do='table', head=list(head), rows=[list(map(str, r)) for r in rows], say=s, eq=list(eq)))
def ktalk(o):
    """Kindergarten: the player turns a See it line that starts with "Draw" into "Point to the ...". Our pictures do not show the drawing yet, so the line starts another way"""
    if isinstance(o, (list, tuple)):
        for x in o: ktalk(x)
    elif isinstance(o, dict):
        if isinstance(o.get('see'), list): o['see'] = [('Now draw' if i == 0 else 'Then draw') + s[4:] if s.startswith('Draw ') else s for i, s in enumerate(o['see'])]
        else:
            for x in o.values(): ktalk(x)
def lesson(slug, types, ex):
    x = index()[slug]; g = slug[0].upper() if slug[0] == 'k' else slug[1]
    if g == 'K': ktalk(types); ktalk(ex)
    return dict(grade=g, cls='gk' if g == 'K' else 'g' + g, std=x['ccss'].replace(', ', ' · '), title=x['title'].replace('Recognise', 'Recognize'), types=types, exit=ex)
def who(r):
    """names one after the other; a name comes back only when all were used"""
    W = WHO[:]; r.shuffle(W); I = iter(W * 3); return lambda: next(I)

def lessons(): return {}
