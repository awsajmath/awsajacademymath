"""Mastery Practice: coordinates, translations and reflections, Grade 3 to 5 (14 lessons). The grid is the question; on each back page
2 grids are read and 2 are drawn on. Across is blue, up (or down) is orange, the new point is green.
Gr = a grid with real squares; L = one lesson (its numbers, its letters); every kind of problem is a function of L with draw=True or False."""
import random, re
from draw import *
from content import P
from column import WHO, index
from pics import art

m = lambda v: f'−{-v}' if v < 0 else str(v)
C = lambda p: f'({m(p[0])}, {m(p[1])})'
nc = lambda p, n: f'{n} {C(p)}'
sq = lambda n, u='square': f'{abs(n)} {u}' + ('' if abs(n) == 1 else 's')
lr = lambda d: 'right' if d > 0 else 'left'
ud = lambda d: 'up' if d > 0 else 'down'
AND = lambda L: ' and '.join(L) if len(L) < 3 else ', '.join(L[:-1]) + ' and ' + L[-1]
def way(dx, dy): return AND([f'{sq(d)} {f(d)}' for d, f in ((dx, lr), (dy, ud)) if d])
def sm(a, d): return f'{m(a)} {"+" if d > 0 else "−"} {abs(d)}'
def lt(x, y, s, z=16, c='#111', a='middle'): return tx(round(x, 1), round(y, 1), s, z, c, a).replace('<text ', '<text paint-order="stroke" stroke="#fff" stroke-width="4" stroke-linejoin="round" ')

# a label that may move: at = a point's letter, mx / my = the count of a move across / up
def tag(t, k, x, y): return f'<!--{k} {x:.1f} {y:.1f}-->{t}'
TEXT, LABEL, SIZE = re.compile(r'<text .*?</text>'), re.compile(r'<!--(at|mx|my) ([\d.-]+) ([\d.-]+)-->(<text .*?</text>)'), re.compile(r'font-size="([\d.]+)"')
AT = [(9, -7), (-9, -7), (-10, 18), (9, 18), (0, -10), (0, 21), (14, 6), (-14, 6), (15, -10), (-15, -10), (15, 20), (-15, 20), (20, 6), (-20, 6)]
def box(t):
    """the ink of a <text>: left, top, right, bottom"""
    x, y, z = float(re.search(r' x="([\d.-]+)"', t)[1]), float(re.search(r' y="([\d.-]+)"', t)[1]), float(SIZE.search(t)[1]); w = z * .6 * len(re.sub('<[^>]*>', '', t)); x -= w if 'anchor="end"' in t else w / 2 if 'anchor="middle"' in t else 0
    return x, y - z * .74, x + w, y
def over(a, b): return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
DOT = lambda b: [(float(x), float(y)) for x, y in re.findall(r'<circle cx="([\d.-]+)" cy="([\d.-]+)" r="4.6"', b)]
def on(t, dots): return any(over(box(t), (x - 5, y - 5, x + 5, y + 5)) > 2 for x, y in dots)
class Gr:
    """a grid from x0 to x1 and y0 to y1. axes = numbers on the axes; without them it is squares only"""
    def __init__(g, x0, x1, y0, y1, axes=True, size=150):
        g.x0, g.x1, g.y0, g.y1, g.axes = x0, x1, y0, y1, axes; g.s = s = size / max(x1 - x0, y1 - y0); g.neg = x0 < 0 or y0 < 0
        g.l = 24 if axes and not g.neg else 18 if axes else 12; g.t = 20 if axes else 12; g.W = round(g.l + (x1 - x0) * s + (24 if axes else 12)); g.H = round(g.t + (y1 - y0) * s + (24 if axes else 12))
        g.z = min(13, round(s * .6, 1)) if g.neg else 13 if s > 14.5 else 11.5 if s > 12 else 10      # 4 quadrants: −3 −2 −1 stand apart
    def X(g, v): return g.l + (v - g.x0) * g.s
    def Y(g, v): return g.t + (g.y1 - v) * g.s
    def base(g):
        X, Y = g.X, g.Y; o = ''.join(f'<path d="M{X(i):.1f} {Y(g.y0):.1f}V{Y(g.y1):.1f}" stroke="#aab" stroke-width="1"/>' for i in range(g.x0, g.x1 + 1)) + ''.join(f'<path d="M{X(g.x0):.1f} {Y(j):.1f}H{X(g.x1):.1f}" stroke="#aab" stroke-width="1"/>' for j in range(g.y0, g.y1 + 1))
        if not g.axes: return o
        o += f'<path d="M{X(0):.1f} {Y(g.y0):.1f}V{Y(g.y1) - 5:.1f}M{X(g.x0):.1f} {Y(0):.1f}H{X(g.x1) + 5:.1f}" stroke="#111" stroke-width="2.2"/>' + tx(X(g.x1) + 11, Y(0) + 4, 'x', 14) + tx(X(0), Y(g.y1) - 8, 'y', 14)
        return o if g.neg else o + g.nums()
    def nums(g, dots=()):
        """the numbers of the axes. In a grid with 4 quadrants they stand in white next to their axis, on top of every line; one that would stand on a point goes to the other side of its axis"""
        X, Y = g.X, g.Y; o = ''
        n = (lambda x, y, t, a='middle': lt(x, y, t, g.z, '#333', a).replace('stroke-width="4"', 'stroke-width="2.5"')) if g.neg else (lambda x, y, t, a='middle': tx(round(x, 1), round(y, 1), t, g.z, '#333', a))
        for i in range(g.x0, g.x1 + 1):
            if i or not g.neg: v = n(X(i), Y(0) + g.z + (.6 if g.neg and g.s < 16 else 1.5 if g.neg else 3), m(i)); o += n(X(i), Y(0) - 4, m(i)) if g.neg and on(v, dots) and not on(n(X(i), Y(0) - 4, m(i)), dots) else v
        for j in range(g.y0, g.y1 + 1):
            if j: v = n(X(0) - (3.5 if g.neg else 5), Y(j) + g.z * .36 + (.9 if j == -1 and g.neg and g.s < 16 else 0), m(j), 'end'); w = n(X(0) + 3.5, Y(j) + g.z * .36, m(j), 'start'); o += w if g.neg and on(v, dots) and not on(w, dots) else v
        return o
    def dot(g, p, n='', c='#111', mid=None):
        """a point and its letter; mid = the middle of its shape: the letter stands outside"""
        x, y = g.X(p[0]), g.Y(p[1]); dx, dy = (9, -7)
        if mid: dx, dy = (11 if p[0] > mid[0] else -11), (-8 if p[1] > mid[1] else 18)
        elif g.neg: dx, dy = (9 if p[0] >= 0 else -10), (-7 if p[1] >= 0 else 18)      # away from the axes and their numbers
        elif p[0] == g.x1: dx = -9
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="{c}"/>' + (tag(lt(x + dx, y + dy, n, 16, c), 'at', x, y) if n else '')
    def poly(g, pts, c='#111', f='none', dash=False): return f'<path d="M' + 'L'.join(f'{g.X(x):.1f} {g.Y(y):.1f}' for x, y in pts) + f'Z" fill="{f}" stroke="{c}" stroke-width="2.6" stroke-linejoin="round"' + (' stroke-dasharray="6 4"' if dash else '') + '/>'
    def line(g, a, b, c='#111', w=2.6, dash=False): return f'<path d="M{g.X(a[0]):.1f} {g.Y(a[1]):.1f}L{g.X(b[0]):.1f} {g.Y(b[1]):.1f}" stroke="{c}" stroke-width="{w}"' + (' stroke-dasharray="7 5"' if dash else '') + '/>'
    def move(g, p, dx, dy, lab=True, only=''):
        """across in blue, then up or down in orange, from p"""
        x, y = p; o = ''; z = 15
        if dx and only != 'y': o += arr(g.X(x), g.Y(y), g.X(x + dx), g.Y(y), BL) + (tag(lt(g.X(x + dx / 2), g.Y(y) + (-5 if dy < 0 or g.Y(y) + 16 > g.H - 2 or g.axes and y == 0 else 16), abs(dx), z, BL), 'mx', g.X(x + dx / 2), g.Y(y)) if lab else '')
        if dy and only != 'x': o += arr(g.X(x + dx), g.Y(y), g.X(x + dx), g.Y(y + dy), OR) + (tag(lt(g.X(x + dx) + (9 if dx >= 0 and g.X(x + dx) + 18 < g.W else -9), g.Y(y + dy / 2) + 5, abs(dy), z, OR), 'my', g.X(x + dx), g.Y(y + dy / 2)) if lab else '')
        return o
    def svg(g, b=''): return svg(g.H, g.base() + g.clear(b) + (g.nums(DOT(b)) if g.axes and g.neg else ''), g.W)
    def clear(g, b):
        """a letter next to its point, or the count of a move, that stands on a number, a line or another letter moves to a free place beside the same point"""
        n = [(m_[0], box(m_[0])) for m_ in TEXT.finditer(g.nums(DOT(b)) if g.axes else '')]; L = list(LABEL.finditer(b)); own = LABEL.sub('', b)
        fix = [q for _, q in n] + [box(v[0]) for v in TEXT.finditer(g.base())] + [box(m_[0]) for m_ in TEXT.finditer(own)]; dots = DOT(own); seg = []
        for x1, y1, x2, y2 in re.findall(r'<line x1="([\d.-]+)" y1="([\d.-]+)" x2="([\d.-]+)" y2="([\d.-]+)"', own): seg.append((float(x1), float(y1), float(x2), float(y2)))
        for d in re.findall(r'<path d="M([^"]*L[^"]*)" (?:fill="[^"]*" )?stroke=', own):
            q = [tuple(map(float, v.split())) for v in d.strip('Z').split('L')]; q += [q[0]] if d.endswith('Z') else []; seg += [(*u, *v) for u, v in zip(q, q[1:])]
        def cost(q):
            x0, y0, x1, y1 = q
            if x0 < 1 or y0 < 1 or x1 > g.W - 1 or y1 > g.H - 1: return 1e6
            o = sum(4 * over(q, k) for k in fix) + sum(4 * over((x0 - 4, y0, x1 + 4, y1), k) for k in put) + sum(4 * over(q, (x - 4.6, y - 4.6, x + 4.6, y + 4.6)) for x, y in dots)
            return o + sum(3 for a in seg for i in range(41) if x0 < a[0] + (a[2] - a[0]) * i / 40 < x1 and y0 < a[1] + (a[3] - a[1]) * i / 40 < y1)
        put, new, had = [], {}, {}
        for k in sorted(L, key=lambda k: k[1] != 'at'):
            x, y = float(k[2]), float(k[3]); a, z = k[4], float(SIZE.search(k[4])[1]); q0 = float(re.search(r' x="([\d.-]+)"', a)[1]), float(re.search(r' y="([\d.-]+)"', a)[1])
            P_ = [(x + i, y + j) for i, j in AT] if k[1] == 'at' else [(x + i, y + j) for i in (0, -6, 6, -12, 12) for j in (-5, 15)] if k[1] == 'mx' else [(x + i, y + j) for j in (5, 0, 10, -6, 16) for i in (9, -9)]
            to = lambda p: re.sub(r' y="[\d.-]+"', f' y="{p[1]:g}"', re.sub(r' x="[\d.-]+"', f' x="{p[0]:g}"', a, count=1), count=1)
            same = (k[2], k[3], re.sub('<[^>]*>', '', a))      # the same letter once more, in green: on the same place
            if k[1] == 'at' and same in had: new[k.start()] = to(had[same]); continue
            best = a if cost(box(a)) < 4 else min([a] + [to((round(p[0], 1), round(p[1], 1))) for p in P_], key=lambda v: cost(box(v)) + (0 if v == a else .5)); put.append(box(best)); had[same] = float(re.search(r' x="([\d.-]+)"', best)[1]), float(re.search(r' y="([\d.-]+)"', best)[1]); new[k.start()] = best
        return LABEL.sub(lambda k: new[k.start()], b)
def mid(S): return sum(p[0] for p in S) / len(S), sum(p[1] for p in S) / len(S)

class L:
    """one lesson: q4 = 4 quadrants, n = the biggest number on the axes, axes = with numbers"""
    def __init__(s, slug, q4=False, n=8, axes=True):
        s.r = random.Random(slug); s.q4, s.n, s.axes = q4, n, axes; s.used = set(); s.who = WHO[1:]; s.r.shuffle(s.who); s.k = 0; s.u = 'square'
    def g(s, size=None): return Gr(-s.n, s.n, -s.n, s.n, True, size or 176) if s.q4 else Gr(0, s.n, 0, s.n, s.axes, size or 150)
    def cg(s): return Gr(-3, 4, -3, 4, True, 160) if s.q4 else Gr(0, 6, 0, 6, s.axes, 144)      # the charts: fewer, bigger squares
    def w(s): return s.who.pop()
    def ltr(s, n=1):
        A = 'ABCDEFGHJKMNPRST'; o = [A[(s.k + i) % 16] for i in range(n)]; s.k += n; return o if n > 1 else o[0]
    def rnd(s): return s.r.choice([v for v in range(-s.n + 1, s.n) if v]) if s.q4 else s.r.randint(1, s.n - 1)
    def pt(s, ok=lambda p: True):
        for _ in range(5000):
            p = s.rnd(), s.rnd()
            if abs(p[0]) != abs(p[1]) and p not in s.used and ok(p): s.used.add(p); return p
        raise SystemExit('no point left')
    def ins(s, p, e=0): lo = -s.n if s.q4 else 0; return all(lo + e <= v <= s.n - e for v in p)
    def by(s, p, both=True, k=5):
        """a move from p that stays on the grid"""
        while 1:
            d = s.r.randint(1, k) * s.r.choice([1, -1]), s.r.randint(1, k) * s.r.choice([1, -1])
            if not both: d = (d[0], 0) if s.r.random() < .5 else (0, d[1])
            q = p[0] + d[0], p[1] + d[1]
            if s.ins(q) and (not s.axes or q[0] and q[1]) and abs(d[0]) != abs(d[1]) and (d, 'by') not in s.used: s.used.add((d, 'by')); return d
    def shape(s, kinds=('triangle', 'rectangle'), ok=lambda S: True):
        """a small shape on the grid: its name, its vertices in order"""
        for _ in range(5000):
            k = s.r.choice(kinds); x, y = s.rnd(), s.rnd(); a, b = s.r.randint(2, 4), s.r.randint(2, 4)
            if k == 'square': b = a
            elif a == b: continue
            S = [(x, y), (x + a, y), (x + a, y + b), (x, y + b)] if k != 'triangle' else [(x, y), (x + a, y), (x + s.r.choice([0, a]), y + b)]
            if all(s.ins(p) and (all(p) if s.q4 else min(p) > 1 or not s.axes) for p in S) and (S[0], a, b) not in s.used and (_ > 2500 or S[0] not in s.used and (k, a, b) not in s.used) and ok(S): s.used |= {S[0], (S[0], a, b), (k, a, b)}; return k, S
        raise SystemExit('no shape left')

def mk(q, how, ans, tools, say, cv, a, key, short, done=0, before=None, st=''):          # st = the picture with step 1 done on it
    q = q.replace('-axis', '\u2011axis')      # stays on one line
    p = P(q, how, ans, tools, say, cv, q=True, done=done); p['fig'] = [before or a, key]; return art(p, done and st or a, key, short, True)
def qg(pts, **k): return dict(k='quadgrid', pts=[[*p[0], p[1]] if isinstance(p[0], tuple) else list(p) for p in pts], **k)
def cgt(s, pts): return [] if s.q4 else [dict(k='coordgrid', xmax=s.n, ymax=s.n, points=[[*p, n] for p, n in pts], plot=True)]
def go(p):
    """from 0 to a point, in words"""
    x, y = p; return AND([w for v, w in ((x, f'{abs(x)} {lr(x)}'), (y, f'{abs(y)} {ud(y)}')) if v])
def cvp(p, n): return (['Put a counter on 0.', f'Move it {abs(p[0])} {lr(p[0])}, then {abs(p[1])} {ud(p[1])}.' if p[0] and p[1] else f'Move it {go(p)}.', f'This is {nc(p, n)}.'], ['Draw the x-axis and the y-axis.', f'Go {go(p)} from 0.', f'Draw a dot. Label it {n}.'])
def fromo(g, p, only=''): return g.move((0, 0), *p, only=only)
def hx(s, x): return f'Go across: x is [[{m(x)}]]' if not s.q4 else f'Go across: {abs(x)} {lr(x)}, x is [[{m(x)}]]'
def hy(s, y): return f'Go up: y is [[{m(y)}]]' if not s.q4 else f'Go up or down: {abs(y)} {ud(y)}, y is [[{m(y)}]]'
def ring(g, p): return f'<circle cx="{g.X(0):.1f}" cy="{g.Y(0):.1f}" r="7" fill="{BL}"/>' if p == (0, 0) else f'<circle cx="{g.X(p[0]):.1f}" cy="{g.Y(p[1]):.1f}" r="13" fill="{YE}"/>'

# ---------------------------------------------------------------- read and plot
def axt(s, p, n):
    """a point on an axis, step by step on the tool's grid"""
    v = max(p); up = not p[0]; ax = 'yx'[p[1] == 0]; go_ = ['go', 'g', 0, 0, *p, 'o', 'count']
    return dict(k='coordgrid', job='grid', x1=s.n, y1=s.n, steps=[[f'Find the point {{{n}}}. It is on the {ax}-axis.', ['pt', 'p', *p, n, 'y', 'r' if up else 'u']], [f'Start at 0. Count: |{v} {"up" if up else "across"}|.', go_], [f'We do not go {"across" if up else "up"}, so {"x" if up else "y"} is 0. {n} is at [{C(p)}]. // The first number is always across. // {n} is at *{C(p)}*.', ['pt', 'p', *p, n, 'b', 'r' if up else 'u']]], eq=[f'{n} is at', C(p)])
def read(s, done=0, draw=False, p=None):
    p = p or s.pt(); n = s.ltr(); g = s.g(); key = g.svg(fromo(g, p) + g.dot(p, n, GR)); T = (cgt(s, [(p, n)]) + [qg([(p, n)], ask='plot' if draw else 'read')])
    if 0 in p and not draw and not s.q4: T = T[:-1] + [axt(s, p, n)]
    sy = (f'I start at 0. / I go {go(p)}.', f'{n} is at [{C(p)}].')
    if draw: return mk(f'Plot {nc(p, n)}.', [hx(s, p[0]).replace('[[', '').replace(']]', ''), hy(s, p[1]).replace('[[', '').replace(']]', ''), f'Draw a dot. Write [[{nc(p, n)}]]'], f'{n} is {go(p)} from 0.', T, sy, cvp(p, n), g.svg(), key, C(p), done)
    return mk(f'Write the coordinates of {n}.', [hx(s, p[0]), hy(s, p[1]), f'Write (x, y): [[w|{C(p)}]]'], C(p), T, sy, cvp(p, n), g.svg(g.dot(p, n)), key, C(p), done, st=g.svg((fromo(g, p, 'x') if p[0] else ring(g, (0, 0))) + g.dot(p, n)))
def chRead(s):
    p = (-2, 3) if s.q4 else (4, 3); g = s.cg(); x, y = p
    c = [('Go across', f'Start at 0. Count {{b:{abs(x)} {lr(x)}}}. x is {{b:{m(x)}}}.', g.svg(fromo(g, p, 'x') + g.dot(p, 'A'))), ('Go up' + (' or down' if s.q4 else ''), f'Now count {{o:{y} up}}. y is {{o:{y}}}.', g.svg(fromo(g, p) + g.dot(p, 'A'))),
         ('Write (x, y)', f'Across first, then up: {{y:{C(p)}}}. {{g:✓}}', svg(120, hl(58, 38, 104, 42) + tx(110, 70, f'(<tspan fill="{BL}">{m(x)}</tspan>, <tspan fill="{OR}">{y}</tspan>)', 32)))]
    return chart('Read and plot a point', 'Where is A?', c, f'{C(p)} and {C(p[::-1])} are 2 <b>different</b> points. The first number is always across.', f'“{abs(x)} {lr(x)}, {y} up. A is at {C(p)}.”')
def axisp(s, done=0, draw=False):
    v = s.r.choice([i for i in range(1, s.n) if (i, 'ax') not in s.used]); s.used.add((v, 'ax')); s.sw = not getattr(s, 'sw', False); return read(s, done, draw, (0, v) if s.sw else (v, 0))
def chAxis(s):
    g = s.cg(); a, b = (0, 4), (5, 0)
    c = [('Go across', 'A is on the {o:y-axis}. We do not go across, so x is {b:0}.', g.svg(ring(g, (0, 0)) + g.dot(a, 'A'))), ('Go up', 'Count {o:4 up}. y is {o:4}.', g.svg(fromo(g, a) + g.dot(a, 'A'))), ('Write (x, y)', 'A is at {y:(0, 4)}. B goes {b:5 across} and does not go up: {y:(5, 0)}. {g:✓}', g.svg(fromo(g, b) + g.dot(a, 'A') + g.dot(b, 'B')))]
    return chart('Points on an axis', 'Where are A and B?', c, 'Write the 0. A point needs <b>2</b> numbers.', '“A is 0 across and 4 up. A is at (0, 4).”')

def letter(s, done=0, draw=False):
    if draw: return plot2(s, done)
    p = s.pt(); x, y = p; g = s.g(); O = [p, (y, x)]; O += [s.pt(lambda q: q != (y, x) and min(abs(q[0] - a) + abs(q[1] - b) for a, b in O) > 1)]; O += [s.pt(lambda q: min(abs(q[0] - a) + abs(q[1] - b) for a, b in O) > 1)]
    s.r.shuffle(O); N = 'ABCD'; n = N[O.index(p)]; D = ''.join(g.dot(q, N[i]) for i, q in enumerate(O))
    return mk(f'Which point is at {C(p)}?', [f'Go across: [[{m(x)}]]', f'Go up: [[{m(y)}]]', f'Read the letter: [[{n}]]'], n, [qg([(p, n)], ask='plot', fin=dict(say=f'The point at {C(p)} is [{n}].'))], (f'I start at 0. / I go {go(p)}.', f'The point is [{n}].'), cvp(p, n), g.svg(D), g.svg(D + fromo(g, p) + g.dot(p, n, GR)), n, done, st=g.svg(D + fromo(g, p, 'x')))
def plot2(s, done=0):
    p = s.pt(); q = p[::-1]; s.used.add(q); a, b = s.ltr(2); g = s.g(); k = f'{nc(p, a)} and {nc(q, b)}'
    return mk(f'Plot {k}.', [f'{a}: go {go(p)}', f'{b}: go {go(q)}', f'Label them: [[w|{k}]]'], f'{a} is {go(p)} from 0. {b} is {go(q)}.', [qg([(p, a), (q, b)], ask='plot')], (f'{a}: I go {go(p)}. / {b}: I go {go(q)}.', f'I plot [{k}].'), cvp(p, a), g.svg(), g.svg(fromo(g, p) + g.dot(p, a, GR) + g.dot(q, b, GR)), C(q), done)
def chLetter(s):
    g = s.cg(); p, q = (2, 4), (4, 2); D = g.dot(p, 'A') + g.dot(q, 'B') + g.dot((5, 5), 'C')
    c = [('Go across', 'Start at 0. The first number is {b:2}. Go {b:2 across}.', g.svg(D + fromo(g, p, 'x'))), ('Go up', 'The second number is {o:4}. Go {o:4 up}.', g.svg(D + fromo(g, p))), ('Read the letter', 'You land on {y:A}. {g:✓}', g.svg(f'<circle cx="{g.X(2)}" cy="{g.Y(4)}" r="13" fill="{YE}"/>' + D))]
    return chart('Find the point', 'Which point is at ({b:2}, {o:4})?', c, 'B is at (4, 2). The numbers are the same, but the order is <b>not</b>.', '“2 across, 4 up. The point is A.”')

def bad(s, p):
    """a real mistake: (the wrong point, why)"""
    if s.q4 and s.r.random() < .5: i = 0 if p[0] < 0 else 1 if p[1] < 0 else None
    else: i = None
    if i is not None: return ((-p[0], p[1]) if i == 0 else (p[0], -p[1])), (f'x is {m(p[0])}, so go {abs(p[0])} left, not right.' if i == 0 else f'y is {m(p[1])}, so go {abs(p[1])} down, not up.')
    return p[::-1], 'Go across first, then up.' if not s.q4 else 'Go across first, then up or down.'
def right(s, done=0, draw=False, ok=False):
    p = s.pt(); q, why = bad(s, p); n = s.ltr(); w = s.w(); g = s.g(); key = g.svg(fromo(g, p) + g.dot(p, n, GR)); T = (cgt(s, [(p, n)]) if draw else []) + [qg([(p, n)], ask='plot' if draw else 'read')]
    if draw: return mk(f'{w} plots {nc(p, n)} in the wrong place. Plot it in the right place.', [f'Across: [[{m(p[0])}]]', f'{"Up" if p[1] > 0 else "Down"}: [[{m(p[1])}]]', f'Plot [[{nc(p, n)}]]'], f'{n} is {go(p)} from 0. {why}', T, (f'I start at 0. / I go {go(p)}.', f'{n} is at [{C(p)}].'), cvp(p, n), g.svg(g.dot(q, n)), g.svg(fromo(g, p) + g.dot(q, '', '#999') + g.dot(p, n, GR)), C(p), done)
    if ok: why = f'{w} read x first, then y.'
    return mk(f'{w} says {n} is at {C(p if ok else q)}. Is {w} right?', [f'Read it yourself: [[w|{C(p)}]]', 'Compare: the same? [[' + ('Yes' if ok else 'No') + ']]', f'Say why: [[w|{why}]]'], f'{"Yes" if ok else "No"}. {n} is at {C(p)}. {why}', T, ('I read the point myself. / Then I compare.', f'{n} is at [{C(p)}]. / {w} is [{"right" if ok else "not right"}].'), cvp(p, n), g.svg(g.dot(p, n)), key, C(p), done, st=g.svg(fromo(g, p) + g.dot(p, n)))
right.pair = True
def chRight(s):
    g = s.cg(); p = (-3, 2) if s.q4 else (5, 2); q = p[::-1]
    c = [('Read it yourself', f'Start at 0. Go {{b:{abs(p[0])} {lr(p[0])}}}, then {{o:{p[1]} up}}.', g.svg(fromo(g, p) + g.dot(p, 'A'))), ('Compare', 'Look at the {y:order}. It is not the same.', svg(140, tx(34, 46, 'Omar', 17) + hl(66, 20, 100, 38) + tx(116, 48, C(q), 25, RE) + tx(34, 108, 'Me', 17) + hl(66, 82, 100, 38) + tx(116, 110, C(p), 25, BL) + tx(192, 82, '✗', 34, RE))),
         ('Say why', f'{{r:Omar went up first.}} A is at {{y:{C(p)}}}.', g.svg(g.dot(p, 'A', GR) + g.dot(q, '', RE) + tx(round(g.X(q[0]), 1), round(g.Y(q[1]) - 9, 1), '✗', 18, RE)))]
    return chart('Is it right?', f'Omar says A is at {C(q)}.', c, 'Read the point first. Then say yes or no.', f'“A is at {C(p)}. Omar is not right.”')

# ---------------------------------------------------------------- shapes on a grid
def verts(s, done=0, draw=False, kinds=('triangle', 'rectangle', 'square')):
    draw = True          # the chart is for plotting: every problem plots and joins
    k, S = s.shape(kinds); N = 'ABCD'[:len(S)]; g = s.g(); o = mid(S); D = lambda c='#111': ''.join(g.dot(p, n, c, o) for p, n in zip(S, N)); full = AND([nc(p, n) for p, n in zip(S, N)])
    t = [qg(list(zip(S, N)), ask='plot', **(dict(shape=k, fin=dict(say=f'Join the points in order. It is a [{k}].')) if draw else {}))]; cv = cvp(S[0], 'A'); key = g.svg(g.poly(S, GR, HH) + D(BL))
    if draw:
        why = '3 sides' if k == 'triangle' else '4 right angles, 4 equal sides' if k == 'square' else '4 right angles, 2 long sides'
        return mk(f'Plot {full}. Join them in order. Name the shape.', [f'Plot each point: {", ".join(N)}', f'Join in order: {", ".join(N)}, A', f'Name the shape: [[w|{k}]]'], f'It is a {k}.', t, ('I plot the points. / I join them in order.', f'It is a [{k}].'), cv, g.svg(), key, k, done, before=g.svg(D()), st=g.svg(D()))
    return mk(f'Write the coordinates of A, B and C.', [f'{n}: [[w|{C(p)}]]' for p, n in zip(S, N)], full, t, ('I start at 0 each time. / I go across, then up' + (' or down.' if s.q4 else '.'), f'{N[-1]} is at [{C(S[-1])}].'), cv, g.svg(g.poly(S) + D()), g.svg(g.poly(S) + D(GR)), C(S[-1]), done)
def chShape(s):
    S = [(-3, -2), (3, -2), (3, 2), (-3, 2)] if s.q4 else [(1, 2), (5, 2), (5, 5), (1, 5)]; N = 'ABCD'; g = s.cg(); o = mid(S); D = ''.join(g.dot(p, n, '#111', o) for p, n in zip(S, N))
    c = [('Plot each point', f'Start at 0 each time. A {C(S[0])}: {{b:{abs(S[0][0])} {lr(S[0][0])}}}, {{o:{abs(S[0][1])} {ud(S[0][1])}}}.', g.svg(fromo(g, S[0]) + D)), ('Join in order', 'Go A, B, C, D and {y:back to A}.', g.svg(g.poly(S, BL) + D)), ('Name the shape', '4 {b:right angles}, 2 long sides and 2 short sides: a {y:rectangle}. {g:✓}', g.svg(g.poly(S, GR, HH) + D))]
    return chart('Plot and join', AND([nc(p, n) for p, n in zip(S, N)]) + '.', c, 'Start at <b>0</b> for each point. Do not start at the last point.', '“I plot 4 points. I join them in order. It is a rectangle.”')
def rectV(s):
    """3 vertices of a rectangle: A to B goes across, B to C goes up or down"""
    k, S = s.shape(('rectangle',)); a, b, c, d = S; return s.r.choice([(a, b, c, d), (b, a, d, c), (d, c, b, a), (c, d, a, b)])
def corner(s, done=0, draw=False):
    S = rectV(s); A, B, Q, D = S; g = s.g(); o = mid(S); dt = lambda n=3, c='#111': ''.join(g.dot(p, l, c, o) for p, l in list(zip(S, 'ABCD'))[:n]); pic = g.svg(dt()); key = g.svg(g.poly(S, BL) + dt() + g.dot(D, 'D', GR, o))
    how = ['Draw the 2 sides: AB, BC', f'Look at A and C: x [[{m(D[0])}]], y [[{m(D[1])}]]', f'Write D: [[w|{C(D)}]]']; t = [qg(list(zip(S, 'ABC')), ask='corner')]
    say = ('D has the same x as A. / D has the same y as C.', f'D is at [{C(D)}].'); cv = (['Put counters on A, B and C.', 'Make the 2 sides with straws.', 'Add 2 more straws. They meet at D.'], ['Draw A, B and C on a grid.', 'Draw the 2 sides.', 'Draw the 2 missing sides.'])
    if draw: return mk(f'Plot {AND([nc(p, l) for p, l in zip(S, "ABC")])}. Plot D to make a rectangle. Write its coordinates.', how, f'D is at {C(D)}.', t, say, cv, g.svg(), key, C(D), done, before=pic)
    return mk('A, B and C are 3 vertices of a rectangle. Find D.', how, f'D {C(D)}', t, say, cv, pic, key, C(D), done, st=g.svg(g.line(A, B) + g.line(B, Q) + dt()))
def chCorner(s):
    S = [(-3, -2), (2, -2), (2, 3), (-3, 3)] if s.q4 else [(1, 2), (5, 2), (5, 5), (1, 5)]; S = S if not s.q4 else [(-3, -2), (3, -2), (3, 2), (-3, 2)]; A, B, Q, D = S; g = s.cg(); o = mid(S); d = ''.join(g.dot(p, l, '#111', o) for p, l in zip(S, 'ABC'))
    c = [('Draw the 2 sides', 'Join A to B and B to C. A rectangle needs 2 more sides.', g.svg(g.line(A, B) + g.line(B, Q) + d)), ('Look at A and C', f'D is {{b:straight above A}}: x is {{b:{m(D[0])}}}. D is {{o:level with C}}: y is {{o:{m(D[1])}}}.', g.svg(g.line(A, B) + g.line(B, Q) + g.line(A, D, BL, 3, True) + g.line(Q, D, OR, 3, True) + d)), ('Write D', f'D is at {{y:{C(D)}}}. {{g:✓}}', g.svg(g.poly(S, GR, HH) + d + g.dot(D, 'D', GR, o)))]
    return chart('Find the missing vertex', 'A, B and C are 3 vertices of a rectangle.', c, 'Do not guess. D must be in line with A <b>and</b> level with C.', f'“x is the same as A. y is the same as C. D is at {C(D)}.”')
def square(s, done=0, draw=False):
    k, S = s.shape(('square',))
    A, B, Q, D = S; a = B[0] - A[0]; g = s.g(); o = mid(S); d = ''.join(g.dot(p, l, '#111', o) for p, l in zip(S, 'AB')); base = g.svg(g.line(A, B) + d); key = g.svg(g.poly(S, BL) + d + g.dot(Q, 'C', GR, o) + g.dot(D, 'D', GR, o)); full = f'C {C(Q)} and D {C(D)}'
    how = [f'Count the side: [[{a}]] units', f'Go up the same: [[{a}]] up from A and from B', f'Write C and D: [[w|{C(Q)}]] and [[w|{C(D)}]]']; t = [qg([(A, 'A'), (B, 'B')], ask='square')]; say = (f'The side is {a} units. / I go {a} up from A and from B.', f'C is at [{C(Q)}]. / D is at [{C(D)}].'); cv = ([f'Make a side of {a} with a straw.', 'Make 3 more straws the same.', 'Put them on a grid. Read the 2 new vertices.'], ['Draw A and B on a grid.', f'Draw a side {a} up from B.', f'Draw a side {a} up from A.'])
    if draw: return mk(f'Plot {nc(A, "A")} and {nc(B, "B")}. Draw a square above AB. Write C and D.', how, full, t, say, cv, g.svg(), key, C(D), done, before=base)
    return mk('AB is the bottom side of a square. Find C and D.', how, full, t, say, cv, base, key, C(D), done, st=g.svg(g.line(A, B, BL, 4) + d + lt(g.X(o[0]), g.Y(A[1]) - 7, a, 18, BL)))
def chSquare(s):
    S = [(-2, -2), (2, -2), (2, 2), (-2, 2)] if s.q4 else [(1, 2), (4, 2), (4, 5), (1, 5)]; A, B, Q, D = S; a = B[0] - A[0]; g = s.cg(); o = mid(S); d = ''.join(g.dot(p, l, '#111', o) for p, l in zip(S, 'AB'))
    c = [('Count the side', f'From A to B is {{b:{a} units}}.', g.svg(g.line(A, B, BL, 4) + d + lt(g.X(o[0]) + 13, g.Y(A[1]) - 7, a, 18, BL))), ('Go up the same', f'All sides are equal. Go {{o:{a} up}} from B and {{o:{a} up}} from A.', g.svg(g.line(A, B, BL, 4) + arr(g.X(B[0]), g.Y(B[1]), g.X(Q[0]), g.Y(Q[1]), OR) + arr(g.X(A[0]), g.Y(A[1]), g.X(D[0]), g.Y(D[1]), OR) + d)), ('Write C and D', f'C {{y:{C(Q)}}} and D {{y:{C(D)}}}. {{g:✓}}', g.svg(g.poly(S, GR, HH) + d + g.dot(Q, 'C', GR, o) + g.dot(D, 'D', GR, o)))]
    return chart('Make a square', 'AB is the bottom side of a square.', c, f'Count the <b>spaces</b> between A and B, not the lines. The side is {a}, not {a + 1}.', f'“The side is {a} units. I go {a} up 2 times.”')
def length(s, done=0, draw=False):
    while 1:
        v = not getattr(s, 'v', False); c, a, b = s.rnd(), s.rnd(), s.rnd(); a, b = sorted((a, b))
        if not (s.q4 and a * b >= 0) and b - a > 2 and (b - a, 'len') not in s.used and (not s.q4 or -a != b) and (c, 'ln') not in s.used: break
    s.v = v; s.used |= {(b - a, 'len'), (c, 'ln')}; A, B = ((c, a), (c, b)) if v else ((a, c), (b, c)); g = s.g(); d = b - a; al = lambda q: g.dot(A, 'A', q, (A[0], A[1] - 1) if not v else (c - 1, b)) + g.dot(B, 'B', q, (A[0], A[1] - 1) if not v else (c - 1, a)); T = sq(d, 'unit')
    if s.q4: how = [f'Count to 0: [[{-a}]]', f'Count on from 0: [[{b}]]', f'Add the 2 parts: {-a} + {b} = [[{T}]]']; say = (f'From {m(a)} to 0 is {-a}. / From 0 to {b} is {b}.', f'The line is [{T}] long.')
    else: how = [f'Look at the numbers: [[{"x" if v else "y"}]] is the same', f'Find the 2 ends: [[{a}]] and [[{b}]]', f'Take away: {b} − {a} = [[{T}]]']; say = (f'The points are at {a} and {b}. / I find {b} − {a}.', f'The line is [{T}] long.')
    t = [qg([(A, 'A'), (B, 'B')], ask='length')]; cv = (['Put counters on A and B.', 'Lay a string from A to B.', 'Count the squares next to the string.'], ['Draw A and B on a grid.', 'Join them.', 'Count each square on the line.']); pic = g.svg(g.line(A, B) + al('#111')); key = g.svg(g.line(A, B, BL, 4) + al(GR) + (tag(lt(g.X(c) + (-14 if c > 0 else 14), g.Y((a + b) / 2) + 5, d, 18, RE), 'my', g.X(c), g.Y((a + b) / 2)) if v else tag(lt(g.X((a + b) / 2), g.Y(c) + 20, d, 18, RE), 'mx', g.X((a + b) / 2), g.Y(c))))
    if draw: return mk(f'Plot {nc(A, "A")} and {nc(B, "B")}. Join them. Find the length of the line.', how, f'{T}', t, say, cv, g.svg(), key, T, done, before=pic)
    return mk('Find the length of the line from A to B.', how, T, t, say, cv, pic, key, T, done, st=g.svg(g.line(A, B) + g.line(A, (c, 0) if v else (0, c), BL, 4) + al('#111') + (tag(lt(g.X(c) + (-14 if c > 0 else 14), g.Y(a / 2) + 5, -a, 18, BL), 'my', g.X(c), g.Y(a / 2)) if v else tag(lt(g.X(a / 2), g.Y(c) + 20, -a, 18, BL), 'mx', g.X(a / 2), g.Y(c)))) if s.q4 else '')
def chLength(s):
    g = s.cg(); a, b, y = (-3, 2, 2) if s.q4 else (1, 5, 3); A, B = (a, y), (b, y); d = g.dot(A, 'A') + g.dot(B, 'B'); N = lambda k0, k1, c: ''.join(arc(g.X(i), g.X(i + 1), g.Y(y) - 4, True, '', c) for i in range(k0, k1))
    if s.q4: c = [('Count to 0', f'From A to the y-axis is {{b:3}} units.', g.svg(g.line(A, (0, y), BL, 4) + d + lt(g.X(-1.5), g.Y(y) - 7, 3, 18, BL))), ('Count on from 0', 'From the y-axis to B is {o:2} units.', g.svg(g.line(A, (0, y), BL, 4) + g.line((0, y), B, OR, 4) + d + lt(g.X(1), g.Y(y) - 7, 2, 18, OR))), ('Add the 2 parts', '{b:3} + {o:2} = {y:5 units}. {g:✓}', svg(110, eq(54, [('3', 0, 0, BL), '+', ('2', 0, 0, OR), '=', ('5', 0, 0, '#111', None, None, YE)], 34)))]; w, z = 'The line goes past 0. Add the 2 parts. Do <b>not</b> take away.', '“3 to 0, then 2 more. The line is 5 units long.”'
    else: c = [('Look at the numbers', 'A is at (1, 3). B is at (5, 3). y is the {y:same}.', g.svg(g.line(A, B) + d)), ('Find the 2 ends', 'x is not the same. The line goes from {b:1} to {o:5}.', g.svg(g.line(A, B, BL, 4) + g.line((a, 0), A, BL, 1.8, True) + g.line((b, 0), B, OR, 1.8, True) + d)), ('Take away', '{o:5} − {b:1} = {y:4 units}. {g:✓}', svg(110, eq(54, [('5', 0, 0, OR), '−', ('1', 0, 0, BL), '=', ('4', 0, 0, '#111', None, None, YE)], 34)))]; w, z = 'Count the <b>spaces</b>, not the points. From 1 to 5 is 4 units.', '“From 1 to 5 is 4. The line is 4 units long.”'
    return chart('How long is the line?', 'Find the line from A to B.', c, w, z)
def nextp(s, done=0, draw=False):
    while 1:
        dx, dy = s.r.choice([(1, 1), (1, 2), (2, 1), (2, 2), (1, -1), (1, -2), (2, -1), (3, 1), (1, 3), (3, 2), (2, 3), (3, -1), (2, -2)]); p = s.r.randint(0, 4), s.r.randint(0, s.n); S = [(p[0] + i * dx, p[1] + i * dy) for i in range(4)]
        if all(s.ins(q) for q in S) and ((dx, dy), 'nx') not in s.used: break
    s.used.add(((dx, dy), 'nx')); g = s.g(); D = lambda n=3: ''.join(g.dot(q, 'ABC'[i], '#111', (q[0] + 1, q[1] - .1)) if i < 3 else '' for i, q in enumerate(S[:n])); E = S[3]; pic = g.svg(D()); key = g.svg(g.line(S[0], E, '#999', 2, True) + g.move(S[2], dx, dy) + D() + g.dot(E, 'D', GR))
    how = [f'Find the move: [[{way(dx, dy).replace(" squares", "").replace(" square", "")}]]', f'Do it again: {S[2][0]} + {dx} = [[{E[0]}]], {sm(S[2][1], dy)} = [[{E[1]}]]', f'Write the point: [[w|{C(E)}]]']; t = [qg([(S[2], 'C', 'D')], mv='slide', dx=dx, dy=dy, wd='math')]; say = (f'Each point is {way(dx, dy)} from the last. / I do it one more time.', f'The next point is [{C(E)}].'); cv = (['Put counters on A, B and C.', f'Move from A to B: {way(dx, dy)}.', 'Do the same move from C.'], ['Draw A, B and C.', 'Join them with a ruler.', 'Go on with the line. Draw D.'])
    k = AND([nc(q, l) for q, l in zip(S, 'ABC')])
    if draw: return mk(f'Plot {k}. They are on a line. Plot the next point\u00a0D. Write\u00a0D.', how, f'D is at {C(E)}.', t, say, cv, g.svg(), key, C(E), done, before=pic)
    return mk('The points make a pattern on a line. Find the next point\u00a0D.', how, f'D {C(E)}', t, say, cv, pic, key, C(E), done, st=g.svg(g.move(S[0], dx, dy) + D()))
def chNext(s):
    g = s.cg(); S = [(0, 1), (1, 2), (2, 3), (3, 4)]; S = [(0, 0), (1, 2), (2, 4), (3, 6)]; g = Gr(0, 6, 0, 6, True, 144); D = ''.join(g.dot(q, l, '#111', (q[0] + 1, q[1] - .1)) for q, l in zip(S, 'ABC'))
    c = [('Find the move', 'A to B: {b:1 right}, {o:2 up}. B to C is the same.', g.svg(g.move(S[0], 1, 2) + D)), ('Do it again', 'Go {b:1 right} and {o:2 up} from C.', g.svg(g.line(S[0], S[2], '#999', 2, True) + g.move(S[2], 1, 2) + D)), ('Write the point', '2 + {b:1} = 3 and 4 + {o:2} = 6. D is at {y:(3, 6)}. {g:✓}', svg(110, hl(58, 34, 104, 42) + tx(110, 66, f'(<tspan fill="{BL}">3</tspan>, <tspan fill="{OR}">6</tspan>)', 32)))]
    return chart('What is the next point?', 'A (0, 0), B (1, 2) and C (2, 4).', c, 'Start the move at the <b>last</b> point, not at 0.', '“1 right, 2 up each time. The next point is (3, 6).”')
QN = {(1, 1): '1st', (-1, 1): '2nd', (-1, -1): '3rd', (1, -1): '4th'}
def quad(s, done=0, draw=False):
    if not hasattr(s, 'qs'): s.qs = [k for _ in range(3) for k in QN]; s.r.shuffle(s.qs[:4])
    k = s.qs.pop(); p = s.pt(lambda p: (p[0] > 0) == (k[0] > 0) and (p[1] > 0) == (k[1] > 0)); n = s.ltr(); a = f'{QN[k]} quadrant'; g = s.g(); key = g.svg(fromo(g, p) + g.dot(p, n, GR)); how = [f'Left or right? [[{lr(p[0])}]]', f'Up or down? [[{ud(p[1])}]]', f'Name the quadrant: [[{a}]]']
    q = f'Plot {nc(p, n)}. Write its quadrant.' if draw else f'Write the quadrant of {n}.'
    return mk(q, how, f'{a}', [qg([(p, n)], ask='quad')], (f'{n} is {lr(p[0])} and {ud(p[1])}.', f'It is in the [{a}].'), cvp(p, n), g.svg('' if draw else g.dot(p, n)), key, a, done, before=g.svg(g.dot(p, n)), st=g.svg(fromo(g, p, 'x') + g.dot(p, n)))
def chQuad(s):
    g = s.cg(); p = (-2, 3); Q = lambda lit=0: ''.join((f'<rect x="{g.X(min(0, 3 * a)):.1f}" y="{g.Y(max(0, 3 * b)):.1f}" width="{3 * g.s:.1f}" height="{3 * g.s:.1f}" fill="{YE}" opacity=".6"/>' if n == lit else '') + lt(g.X(a * 1.7), g.Y(b * 1.5) + 6, n, 20, BL) for (a, b), n in QN.items())
    c = [('Left or right?', '−2 is negative: go {b:2 left}.', g.svg(fromo(g, p, 'x') + g.dot(p, 'A'))), ('Up or down?', '3 is positive: go {o:3 up}.', g.svg(fromo(g, p) + g.dot(p, 'A'))), ('Name the quadrant', 'Left and up is the {y:2nd quadrant}. {g:✓}', g.svg(Q('2nd')))]
    return chart('Which quadrant?', 'A (−2, 3)', c, 'The 1st quadrant is top <b>right</b>. Then go left, the other way from a clock.', '“Left and up. A is in the 2nd quadrant.”')

# ---------------------------------------------------------------- translations
def tcv(dx, dy): return (['Put a counter on the start point.', f'Slide it {way(dx, dy)}.', 'Say where it stops.'], ['Draw the grid and the start point.', f'Draw arrows: {way(dx, dy)}.', 'Draw the new point.'])
def tpoint(s, done=0, draw=False):
    p = s.pt(); dx, dy = s.by(p, k=5 if s.axes and s.n > 6 else 4); q = p[0] + dx, p[1] + dy; a, b = s.ltr(2); g = s.g(); W = way(dx, dy); key = g.svg(g.move(p, dx, dy) + g.dot(p, a) + g.dot(q, b, GR))
    how = [f'Go left or right: {sm(p[0], dx)} = [[{m(q[0])}]]', f'Go up or down: {sm(p[1], dy)} = [[{m(q[1])}]]', f'Write the new point: {b} [[{C(q)}]]']; t = [qg([(p, a, b)], mv='slide', dx=dx, dy=dy, wd='math')]; say = (f'I start at {C(p)}. / I go {W}.', f'The new point is [{C(q)}].')
    if draw: return mk(f'Plot {nc(p, a)}. Translate it {W}. Plot the new point {b}. Write {b}.', how, f'{b} is at {C(q)}.', t, say, tcv(dx, dy), g.svg(), key, C(q), done, before=g.svg(g.dot(p, a)))
    return mk(f'Translate {a} {W}. Write the new point {b}.', how, f'{b} {C(q)}', t, say, tcv(dx, dy), g.svg(g.dot(p, a)), key, C(q), done, st=g.svg(g.move(p, dx, dy, only='x') + g.dot(p, a)))
def chTpoint(s):
    g = s.cg(); p, d = ((-2, 3), (4, -5)) if s.q4 else ((1, 2), (4, 3)); q = p[0] + d[0], p[1] + d[1]
    c = [('Go left or right', f'Start at A {C(p)}. Go {{b:{sq(d[0])} {lr(d[0])}}}: {sm(p[0], d[0])} = {{b:{m(q[0])}}}.', g.svg(g.move(p, *d, only='x') + g.dot(p, 'A'))), ('Go up or down', f'Go {{o:{sq(d[1])} {ud(d[1])}}}: {sm(p[1], d[1])} = {{o:{m(q[1])}}}.', g.svg(g.move(p, *d) + g.dot(p, 'A'))), ('Write the new point', f'B is at {{y:{C(q)}}}. {{g:✓}}', g.svg(g.dot(p, 'A') + g.dot(q, 'B', GR)))]
    return chart('Translate a point', f'A {C(p)} moves {way(*d)}.', c, 'Right and left change <b>x</b>. Up and down change <b>y</b>.', f'“x is {m(q[0])}. y is {m(q[1])}. The new point is {C(q)}.”')
def fit(s, S, k=5):
    for _ in range(3000):
        d = s.r.randint(-k, k), s.r.randint(-k, k); T = [(x + d[0], y + d[1]) for x, y in S]
        if d[0] and d[1] and abs(d[0]) != abs(d[1]) and (d, 'by') not in s.used and all(s.ins(q) for q in T) and (max(p[0] for p in T) < min(p[0] for p in S) or min(p[0] for p in T) > max(p[0] for p in S) or max(p[1] for p in T) < min(p[1] for p in S) or min(p[1] for p in T) > max(p[1] for p in S)): s.used.add((d, 'by')); return d, T
def tshape(s, done=0, draw=False, tell=False):
    """tell: write the new vertices; else draw the new shape; on squares only, a plain picture asks for the move"""
    X = None
    while not X: k, S = s.shape(('triangle', 'rectangle')); X = fit(s, S)
    (dx, dy), T = X; g = s.g(); W = way(dx, dy); o = mid(S); N = 'ABCD'[:len(S)]; let = lambda R, c, u='': ''.join(g.dot(p, n + u, c, mid(R)) for p, n in zip(R, N)); fig = g.svg(g.poly(S, '#111', '#9993') + (let(S, '#111') if s.axes else '')); key = g.svg(g.poly(S, '#111', '#9993') + g.poly(T, GR, HH) + g.move(S[0], dx, dy) + (let(S, '#111') if s.axes else ''))
    t = [qg(list(zip(S, N)), mv='slide', dx=dx, dy=dy, **(dict(wd='math') if s.axes else dict(plain=True)))]; L3 = [nc(q, 'the new ' + n) for q, n in zip(T, N)]
    if s.axes:
        F = AND([C(q) for q in T]); how = [f'Move 1 corner: A [[w|{C(T[0])}]]', 'Move every corner: ' + ', '.join(N[1:]), 'Join them: ' + ', '.join(f'{n} [[{C(q)}]]' for q, n in zip(T[1:], N[1:]))]; say = (f'Every vertex goes {W}.', f'The new vertices are [{F}].'); st = C(T[-1]); t[0]['fin'] = dict(say=f'Join them. The new vertices are [{F}].')
        if draw: return mk(f'Translate the {k} {W}. Draw it. Write the new vertices.', how, F, t, say, tcv(dx, dy), fig, key, st, done)
        return mk(f'The {k} moves {W}. Write the new vertices.', how, F, t, say, tcv(dx, dy), fig, key, st, done, st=g.svg(g.poly(S, '#111', '#9993') + g.move(S[0], dx, dy) + let(S, '#111') + g.dot(T[0], '', GR)))
    how = [f'Pick 1 corner.', f'Go [[w|{W}]]', f'[[Every]] corner goes {W}']; t[0]['fin'] = dict(say=f'The new {k} is [{W}] from the start.')
    return mk(f'Translate the {k} {W}. Draw it.', how, f'Every corner is {W}.', t, (f'I start at 1 corner. / I go {W}.', f'Every corner goes [{W}].'), tcv(dx, dy), fig, key, W, done)
def chTshape(s):
    g = s.cg(); S = [(-3, 1), (-1, 1), (-3, 3)] if s.q4 else [(0, 1), (2, 1), (0, 3)] if not s.axes else [(1, 1), (2, 1), (1, 3)]; d = (4, -4) if s.q4 else (3, 2); T = [(x + d[0], y + d[1]) for x, y in S]; b = g.poly(S, '#111', '#9993') + (''.join(g.dot(p, n, '#111', mid(S)) for p, n in zip(S, 'ABC')) if s.axes else '')
    c = [('Move 1 corner', f'Go {{b:{sq(d[0])} {lr(d[0])}}}, then {{o:{sq(d[1])} {ud(d[1])}}}.', g.svg(b + g.move(S[0], *d))), ('Move every corner', 'Each corner makes the {y:same} move.', g.svg(b + ''.join(g.dot(q, '', GR) for q in T) + ''.join(f'<path d="M{g.X(p[0]):.1f} {g.Y(p[1]):.1f}L{g.X(q[0]):.1f} {g.Y(q[1]):.1f}" stroke="{RE}" stroke-width="1.6" stroke-dasharray="4 4"/>' for p, q in zip(S, T)))),
         ('Join them', 'Same shape, same size, same way up. ' + (f'New vertices: {{y:{AND([C(q) for q in T])}}}.' if s.axes else '{g:✓}'), g.svg(b + g.poly(T, GR, HH) + ''.join(g.dot(q, '', GR) for q in T)))]
    return chart('Translate a shape', f'Move the triangle {way(*d)}.', c, 'Count from a corner to the <b>same</b> corner, not to the gap between the shapes.', f'“Every corner goes {way(*d)}.”')
def describe(s, done=0, draw=False, both=True, shape=False):
    if shape:
        X = None
        while not X: k, S = s.shape(('triangle', 'rectangle')); X = fit(s, S)
        (dx, dy), T = X; o = lambda g, new=GR: g.poly(S, '#111', '#9993') + g.poly(T, new, HH if new == GR else '#9993') + lt(g.X(mid(S)[0]), g.Y(mid(S)[1]) + 6, 'A', 16) + lt(g.X(mid(T)[0]), g.Y(mid(T)[1]) + 6, 'B', 16)
        p = S[0]
    else: p = s.pt(); dx, dy = s.by(p, both); T = None
    q = p[0] + dx, p[1] + dy; W = way(dx, dy); g = s.g(); two = dx and dy
    if shape: a, b = 'A', 'B'; pic = g.svg(o(g, '#111')); key = g.svg(o(g) + g.move(p, dx, dy)); t = [qg([(v, '') for v in S], mv='slide', dx=dx, dy=dy, **(dict(wd='math') if s.axes else dict(plain=True)), fin=dict(say=f'A moves [{W}].'))]
    else: a, b = s.ltr(2); pic = g.svg(g.dot(p, a) + g.dot(q, b)); key = g.svg(g.move(p, dx, dy) + g.dot(p, a) + g.dot(q, b, GR)); t = [qg([(p, a, b)], mv='slide', dx=dx, dy=dy, **(dict(wd='math') if s.axes else dict(plain=True)), fin=dict(say=f'{a} moves [{W}].'))]
    hw = ['Pick 1 corner: find it on A and B' if shape else f'Find the start: point {a}', f'Left or right first: [[{sq(dx)} {lr(dx)}]]', f'Then up or down: [[{sq(dy)} {ud(dy)}]]'] if two else [f'Find the start: point {a}', f'Count the squares: [[{abs(dx or dy)}]]', f'Say the way: [[w|{W}]]']
    s1 = g.svg((o(g, '#111') + ''.join(f'<circle cx="{g.X(v[0]):.1f}" cy="{g.Y(v[1]):.1f}" r="7" fill="{YE}" stroke="{RE}" stroke-width="2"/>' for v in (S[0], T[0]))) if shape else ring(g, p) + g.dot(p, a) + g.dot(q, b))
    say = (f'I start at {a}. / I count the squares.', f'{a} to {b} is [{W}].')
    if draw: return mk(f'{b} is {W} from {a}. Plot {b}.' if s.axes else f'Move {a} {W}. Draw the new point. Label it {b}.', [f'Start at {a}.', f'Go [[w|{W}]]', f'Draw a dot: [[{b}]] is {W} from {a}'], f'{b} is {W} from {a}.', t, say, tcv(dx, dy), g.svg(g.dot(p, a)), key, W, done)
    return mk(f'Describe the translation from {a} to {b}.', hw, W, t, say, tcv(dx, dy), pic, key, W, done, st=s1)
def describe1(s, done=0, draw=False): return describe(s, done, draw, False)
def describeS(s, done=0, draw=False): return tshape(s, done) if draw else describe(s, done, False, True, True)
def chDescribe(s, both=True, shape=False):
    g = s.cg()
    if not both:
        p, q = (1, 3), (5, 3); c = [('Find the start', 'We go {y:from A to B}. Start at A.', g.svg(f'<circle cx="{g.X(1):.1f}" cy="{g.Y(3):.1f}" r="13" fill="{YE}"/>' + g.dot(p, 'A') + g.dot(q, 'B'))), ('Count the squares', 'Count the {b:jumps}: 1, 2, 3, 4.', g.svg(''.join(arc(g.X(i), g.X(i + 1), g.Y(3) - 5, True, i, BL) for i in range(1, 5)).replace('Q', 'Q') + g.dot(p) + g.dot(q))), ('Say the way', 'B is to the {o:right} of A: {y:4 squares right}. {g:✓}', g.svg(g.move(p, 4, 0) + g.dot(p, 'A') + g.dot(q, 'B', GR)))]
        return chart('How does it move?', 'Describe the translation from A to B.', c, 'Do not count the start point. Count the <b>jumps</b>: 4, not 5.', '“From A to B is 4 squares right.”')
    d = (4, -2) if s.q4 else (3, 2); 
    if shape:
        S = [(0, 1), (2, 1), (0, 3)] if not s.q4 else [(-3, 1), (-1, 1), (-3, 3)]; T = [(x + d[0], y + d[1]) for x, y in S]; b = g.poly(S, '#111', '#9993') + g.poly(T, '#111', '#9993') + tx(round(g.X(S[0][0]) + 13, 1), round(g.Y(S[0][1]) - 8, 1), 'A', 16) + tx(round(g.X(T[0][0]) + 13, 1), round(g.Y(T[0][1]) - 8, 1), 'B', 16); p = S[0]; l = lambda x: ''; hi = ''.join(f'<circle cx="{g.X(v[0]):.1f}" cy="{g.Y(v[1]):.1f}" r="9" fill="{YE}" stroke="{RE}" stroke-width="2"/>' for v in (S[0], T[0]))
        c1 = ('Pick 1 corner', 'Find the {y:same corner} on A and on B.', g.svg(b + hi)); wo = 'Do not count the gap between the shapes. Count corner to the <b>same</b> corner.'
    else: p = (-2, 3) if s.q4 else (1, 2); b = g.dot(p, 'A') + g.dot((p[0] + d[0], p[1] + d[1]), 'B'); c1 = ('Find the start', 'We go {y:from A to B}. Start at A.', g.svg(f'<circle cx="{g.X(p[0]):.1f}" cy="{g.Y(p[1]):.1f}" r="13" fill="{YE}"/>' + b)); wo = f'Start at A. From B to A is the other way: {way(-d[0], -d[1])}.'
    c = [c1, ('Left or right first', f'Count {{b:{sq(d[0])} {lr(d[0])}}}.', g.svg(b + g.move(p, *d, only='x'))), ('Then up or down', f'Count {{o:{sq(d[1])} {ud(d[1])}}}. {{g:✓}}', g.svg(b + g.move(p, *d)))]
    return chart('Describe the translation', 'From A to B.', c, wo, f'“From A to B is {way(*d)}.”')
def tright(s, done=0, draw=False, ok=False):
    p = s.pt(); dx, dy = s.by(p); q = p[0] + dx, p[1] + dy; a, b = 'AB'; w = s.w(); g = s.g(); W = way(dx, dy); D = g.dot(p, a) + g.dot(q, b); key = g.svg(g.move(p, dx, dy) + g.dot(p, a) + g.dot(q, b, GR)); t = [qg([(p, a, b)], mv='slide', dx=dx, dy=dy, **(dict(wd='math') if s.axes else dict(plain=True)), fin=dict(say=f'{a} moves [{W}].'))]; say = ('I count it myself. / Then I compare.', f'A to B is [{W}]. / {w} is [{"right" if ok else "not right"}].')
    if not hasattr(s, 'mk'): s.mk = 0
    s.mk += 1; e = s.mk % 2; sg = lambda v: 1 if v > 0 else -1
    if draw:
        v = p[0] + dx - sg(dx), p[1] + dy - sg(dy) if abs(dy) > 1 else p[1] + dy
        if v[0] == p[0] : v = (v[0], q[1])
        return mk(f'{w} moves A {W}. {w} stops in the wrong place. Draw B in the right place.', [f'Go [[{sq(dx)} {lr(dx)}]]', f'Go [[{sq(dy)} {ud(dy)}]]', f'[[B]] is {W} from A'], f'B is {W} from A.', t, (f'I start at A. / I go {W}.', f'B is [{W}] from A.'), tcv(dx, dy), g.svg(g.dot(p, a) + g.dot(v, '✗')), g.svg(g.move(p, dx, dy) + g.dot(p, a) + g.dot(v, '', '#999') + g.dot(q, b, GR)), W, done)
    X, why = ((dx + sg(dx), dy + sg(dy)), f'{w} counted the start point.') if e else ((-dx, -dy), f'{w} went from B to A.')
    if ok: X, why = (dx, dy), 'The squares and the ways match.'
    return mk(f'{w} says: “A to B is {way(*X)}.” Is {w} right?', [f'Count it yourself: [[{abs(dx)} {lr(dx)}, {abs(dy)} {ud(dy)}]]', f'Compare: the same? [[{"Yes" if ok else "No"}]]', f'Say why: [[w|{why}]]'], f'{"Yes" if ok else "No"}. {W.replace(' squares', '').replace(' square', '')}. {why}', t, say, tcv(dx, dy), g.svg(D), key, W, done, st=g.svg(g.move(p, dx, dy) + D))
tright.pair = True
def chTright(s):
    g = s.cg(); p, q = (1, 2), (4, 4); b = g.dot(p, 'A') + g.dot(q, 'B')
    c = [('Count it yourself', 'From A: {b:3 squares right}, {o:2 squares up}.', g.svg(g.move(p, 3, 2) + b)), ('Compare', 'Look at the 2 {y:answers}. They do not match.', svg(140, tx(32, 46, 'Omar', 16) + hl(62, 20, 116, 38) + tx(120, 46, '4 right, 3 up', 17, RE) + tx(32, 108, 'Me', 16) + hl(62, 82, 116, 38) + tx(120, 108, '3 right, 2 up', 17, BL) + tx(200, 82, '✗', 30, RE))), ('Say why', '{r:Omar counted the start point.} Count the jumps, not the points.', g.svg(''.join(f'<circle cx="{g.X(i):.1f}" cy="{g.Y(2):.1f}" r="4" fill="{RE}"/>' + lt(g.X(i), g.Y(2) + 19, i, 15, RE) for i in range(1, 5)) + lt(g.X(1), g.Y(2) - 9, 'A', 16)))]
    return chart('Is it right?', 'Omar says A to B is 4 squares right and 3 squares up.', c, 'The start point is <b>0</b>. The first jump is 1.', '“A to B is 3 right and 2 up. Omar is not right.”')

# ---------------------------------------------------------------- reflections
AX = {'y': 'y-axis', 'x': 'x-axis'}
fl = lambda p, a: (-p[0], p[1]) if a == 'y' else (p[0], -p[1])
def mir(g, a): return g.line((0, g.y0), (0, g.y1), RE, 4) if a == 'y' else g.line((g.x0, 0), (g.x1, 0), RE, 4)
def hop(g, p, a):
    x, y = p; q = fl(p, a); return ''.join(arr(g.X(u[0]), g.Y(u[1]), g.X(v[0]), g.Y(v[1]), c) for u, v, c in (((x, y), (0, y) if a == 'y' else (x, 0), BL), ((0, y) if a == 'y' else (x, 0), q, OR)))
def rcv(a): return (['Draw the point on squared paper.', f'Fold the paper on the {AX[a]}.', 'Make a hole at the point. Open the paper.'], ['Draw the grid and the point.', f'Draw the {AX[a]} in red.', 'Draw the new point on the other side.'])
def rrule(a): return ('The y-axis: x changes its sign.' if a == 'y' else 'The x-axis: y changes its sign.')
def rpoint(s, done=0, draw=False):
    s.ax = 'xy'[getattr(s, 'ax', 'x') == 'x']; a = s.ax; p = s.pt(lambda p: fl(p, a) not in s.used); q = fl(p, a); s.used.add(q); n, b = s.ltr(2); g = s.g(); i = a == 'x'; d = abs(p[i])
    how = [f'Find the mirror: [[{d}]] to it', f'Go past it: [[{d}]] more', f'Write the new point: {b} [[{C(q)}]]']; t = [qg([(p, n, b)], mv='flip', line=AX[a], wd='math')]; say = (f'{n} is {sq(d)} from the {AX[a]}. / I go {d} past it.', f'The new point is [{C(q)}].'); key = g.svg(mir(g, a) + hop(g, p, a) + g.dot(p, n) + g.dot(q, b, GR))
    if draw: return mk(f'Plot {nc(p, n)}. Reflect it in the {AX[a]}. Plot the new point {b}. Write {b}.', how, f'{b} is at {C(q)}.', t, say, rcv(a), g.svg(), key, C(q), done, before=g.svg(g.dot(p, n)))
    return mk(f'Reflect {n} in the {AX[a]}. Write the new point {b}.', how, f'{b} {C(q)}', t, say, rcv(a), g.svg(g.dot(p, n)), key, C(q), done, st=g.svg(mir(g, a) + arr(g.X(p[0]), g.Y(p[1]), g.X(p[0] if i else 0), g.Y(0 if i else p[1]), BL) + g.dot(p, n)))
def chRpoint(s):
    g = s.cg(); p = (-3, 2)
    c = [('Find the mirror', 'The {r:y-axis} is the mirror. A is {b:3 squares} from it.', g.svg(mir(g, 'y') + arr(g.X(-3), g.Y(2), g.X(0), g.Y(2), BL) + g.dot(p, 'A'))), ('Go past it', 'Go {o:3 squares} past the mirror, on the other side.', g.svg(mir(g, 'y') + hop(g, p, 'y') + g.dot(p, 'A'))), ('Write the new point', 'x changes its sign: −3 is now 3. y stays 2. B is at {y:(3, 2)}. {g:✓}', g.svg(mir(g, 'y') + g.dot(p, 'A') + g.dot((3, 2), 'B', GR)))]
    return chart('Reflect a point', 'Reflect A (−3, 2) in the y-axis.', c, 'In the y-axis, <b>x</b> changes its sign. In the x-axis, <b>y</b> changes its sign.', '“3 to the mirror, 3 past it. The new point is (3, 2).”')
def rshape(s, done=0, draw=False):
    s.ax = 'xy'[getattr(s, 'ax', 'x') == 'x']; a = s.ax; i = a == 'x'; k, S = s.shape(('triangle', 'rectangle'), lambda S: all(p[i] * S[0][i] > 0 for p in S) and all(p[1 - i] for p in S)); T = [fl(p, a) for p in S]; N = 'ABCD'[:len(S)]; g = s.g(); F = AND([C(q) for q in T]); D = g.poly(S, '#111', '#9993') + ''.join(g.dot(p, n, '#111', mid(S)) for p, n in zip(S, N)); key = g.svg(mir(g, a) + D + g.poly(T, GR, HH) + ''.join(g.dot(q, '', GR) for q in T))
    how = [f'Reflect 1 vertex: A [[w|{C(T[0])}]]', 'Do every vertex: ' + ', '.join(N[1:]), 'Join them: ' + ', '.join(f'{n} [[{C(q)}]]' for q, n in zip(T[1:], N[1:]))]; t = [qg(list(zip(S, N)), mv='flip', line=AX[a], wd='math')]; say = (f'Every vertex goes to the other side of the {AX[a]}. / It is the same distance away.', f'The new vertices are [{F}].')
    return mk(f'Reflect the {k} in the {AX[a]}. ' + ('Draw it. ' if draw else '') + 'Write the new vertices.', how, F, t, say, rcv(a), g.svg(D), key, C(T[-1]), done, st=g.svg(mir(g, a) + D + hop(g, S[0], a) + g.dot(T[0], '', GR)))
def chRshape(s):
    g = s.cg(); S = [(1, 1), (3, 1), (1, 3)]; T = [fl(p, 'x') for p in S]; b = mir(g, 'x') + g.poly(S, '#111', '#9993') + ''.join(g.dot(p, n, '#111', mid(S)) for p, n in zip(S, 'ABC'))
    c = [('Reflect 1 vertex', 'The {r:x-axis} is the mirror. A is {b:1} from it. Go {o:1} past it.', g.svg(b + hop(g, S[0], 'x'))), ('Do every vertex', 'C is {b:3} from the mirror. Go {o:3} past it.', g.svg(b + hop(g, S[2], 'x') + ''.join(g.dot(q, '', GR) for q in T))), ('Join them', 'New vertices: {y:(1, −1), (3, −1) and (1, −3)}. {g:✓}', g.svg(b + g.poly(T, GR, HH)))]
    return chart('Reflect a shape', 'Reflect the triangle in the x-axis.', c, 'The new shape faces the <b>other</b> way. It is a flip, not a slide.', '“Every vertex is the same distance from the mirror.”')
def raxis(s, done=0, draw=False):
    s.ax = 'xy'[getattr(s, 'ax', 'x') == 'x']; a = s.ax; p = s.pt(lambda p: fl(p, a) not in s.used); q = fl(p, a); s.used.add(q); g = s.g(); i = a == 'x'; no = 'x' if a == 'y' else 'y'; t = [qg([(p, 'A', 'B')], mv='flip', line=AX[a], wd='math', fin=dict(say=f'A reflects to B in the [{AX[a]}].'))]
    how = [f'Read the points: A {C(p)}, B {C(q)}', f'What changed? The sign of [[{"y" if i else "x"}]]', f'Find the middle: the [[{AX[a]}]]']; say = (f'{"y" if i else "x"} changed its sign. / {"x" if i else "y"} stayed the same.', f'The mirror is the [{AX[a]}].'); D = g.dot(p, 'A') + g.dot(q, 'B')
    if draw: return mk(f'Plot {nc(p, "A")} and {nc(q, "B")}. Draw over the mirror line. Name the axis.', how, f'the {AX[a]}', t, say, rcv(a), g.svg(), g.svg(mir(g, a) + hop(g, p, a) + D), AX[a], done, before=g.svg(D))
    return mk('A is reflected to B. Which axis is the mirror line?', how, f'the {AX[a]}', t, say, rcv(a), g.svg(D), g.svg(mir(g, a) + hop(g, p, a) + D), AX[a], done)
def chRaxis(s):
    g = s.cg(); p, q = (2, 3), (2, -3); D = g.dot(p, 'A') + g.dot(q, 'B')
    c = [('Read the points', 'A is at (2, 3). B is at {y:(2, −3)}.', g.svg(D)), ('What changed?', 'x is 2 and 2. It is the {b:same}. {o:y} changed its sign.', svg(120, tx(60, 44, 'A (2, ', 24) + tx(112, 44, '3', 24, OR) + tx(126, 44, ')', 24) + tx(60, 92, 'B (2, ', 24) + tx(117, 92, '−3', 24, OR) + tx(142, 92, ')', 24) + arr(176, 34, 176, 84, OR))), ('Find the middle', 'A and B are the same distance from the {r:x-axis}. It is the {y:mirror}. {g:✓}', g.svg(mir(g, 'x') + hop(g, p, 'x') + D))]
    return chart('Which mirror line?', 'A (2, 3) is reflected to B (2, −3).', c, 'When <b>y</b> changes, the mirror is the <b>x</b>-axis. Do not mix them up.', '“y changed its sign. The mirror is the x-axis.”')

# ---------------------------------------------------------------- the lessons
D1 = lambda s: chDescribe(s, False)
DS = lambda s: chDescribe(s, True, True)
LIST = {
    'g3-describe-position-using-coordinates': (dict(n=8), [('Read and plot a point', chRead, read), ('Find the point', chLetter, letter), ('Is it right?', chRight, right)]),
    'g3-plot-coordinates': (dict(n=8), [('Find and plot points', chLetter, letter), ('Plot and join', chShape, verts), ('Is it right?', chRight, right)]),
    'g3-draw-2-d-shapes-on-a-grid': (dict(n=8), [('Plot and join', chShape, verts), ('Find the missing vertex', chCorner, corner), ('Make a square', chSquare, square)]),
    'g4-read-and-plot-coordinates': (dict(n=10), [('Read and plot a point', chRead, read), ('What is the next point?', chNext, nextp), ('Find the missing vertex', chCorner, corner)]),
    'g4-problem-solving-with-coordinates': (dict(n=10), [('Find the missing vertex', chCorner, corner), ('Make a square', chSquare, square), ('How long is the line?', chLength, length)]),
    'g5-the-first-quadrant': (dict(n=10), [('Read and plot a point', chRead, read), ('Points on an axis', chAxis, axisp), ('Make a square', chSquare, square)]),
    'g5-read-and-plot-points-in-four-quadrants': (dict(q4=True, n=5), [('Read and plot a point', chRead, read), ('Which quadrant?', chQuad, quad), ('Plot and join', chShape, verts)]),
    'g5-solve-problems-with-coordinates': (dict(q4=True, n=6), [('Find the missing vertex', chCorner, corner), ('How long is the line?', chLength, length), ('Make a square', chSquare, square)]),
    'g3-describe-translation-on-a-grid': (dict(n=8, axes=False), [('How does it move?', D1, describe1), ('Describe the translation', chDescribe, describe), ('Is it right?', chTright, tright)]),
    'g3-translate-on-a-grid': (dict(n=8), [('Translate a point', chTpoint, tpoint), ('Translate a shape', chTshape, tshape), ('Describe the translation', chDescribe, describe)]),
    'g4-translation': (dict(n=9, axes=False), [('Describe the translation', chDescribe, describe), ('Translate a shape', DS, describeS), ('Is it right?', chTright, tright)]),
    'g4-translation-with-coordinates': (dict(n=10), [('Translate a point', chTpoint, tpoint), ('Translate a shape', chTshape, tshape), ('Describe the translation', chDescribe, describe)]),
    'g5-translations': (dict(q4=True, n=5), [('Translate a point', chTpoint, tpoint), ('Translate a shape', chTshape, tshape), ('Describe the translation', chDescribe, describe)]),
    'g5-reflections': (dict(q4=True, n=5), [('Reflect a point', chRpoint, rpoint), ('Reflect a shape', chRshape, rshape), ('Which mirror line?', chRaxis, raxis)]),
}
def make(slug, s, T, info):
    B = []
    for name, ch, f in T:
        k = (lambda i, done=0, draw=False: f(s, done, draw, ok=i in (1, 2))) if hasattr(f, 'pair') else (lambda i, done=0, draw=False: f(s, done, draw))
        s.used = {u for u in s.used if u[-1] not in ('by', 'ln')}
        F = [k(0, 1), k(1)]
        for p in F: p['prompt'] = re.sub(r' Write the new (point \w|vertices)\.$', '', p['prompt']); p['prompt'] = re.sub(r'^The (\w+) moves ', r'Move the \1 ', p['prompt'])          # step 3 says it
        B.append(dict(name=name, chart=ch(s), finish=F, own=[k(2), k(3), k(4, 0, True), k(5, 0, True)]))
    a, b = T[0][2], T[1][2]; g = slug[0].upper() if slug[0] == 'k' else slug[1]
    return dict(grade=g, cls='gk' if g == 'K' else 'g' + g, std=info['ccss'].replace(', ', ' · '), title=info['title'], types=B, exit=[a(s, 0, False), b(s, 0, True)])
def lessons(): I = index(); return {q: make(q, L(q, **o), T, I[q]) for q, (o, T) in LIST.items()}
