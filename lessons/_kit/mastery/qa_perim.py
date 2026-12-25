"""Mastery Practice: perimeter, Grades 2 to 4 (13 lessons): rectangles and squares, any straight-sided shape, regular shapes, shapes with square
corners, shapes on square paper, rulers. LIST = each lesson's 3 types; the numbers are picked by the lesson's own name."""
import random, re
from qa_kit import *
from qa_draw import *

EC = [BL, OR, GR, '#7B3FB5', '#0B7A75', '#A8327A', '#6B4E16', '#44546A']         # one color for each side
def ptool(sides, u, **k): return dict(k='walkedge', sides=sides, units=u, **k)
def ex(e): return dict(k='expression', expr=e)
def geo(v, show, u):
    x0, y0 = min(p[0] for p in v), min(p[1] for p in v); return dict(k='geoboard', size=max(max(p[0] - x0 for p in v), max(p[1] - y0 for p in v)) + 1, shapes=[[[a - x0, b - y0] for a, b in v]], show=[show], unit=u)
def rng(r, L): return r.randint(*L)

# ------------------------------------------------------------------ a rectangle or a square, 2 sides given
class Rect(I):
    title = 'Find the perimeter'; drawit = 'Draw it.'
    def __init__(s, C, R, u='cm', add=False): s.C, s.R, s.u, s.add = C, R, u, add; s.num = 2 * (C + R); s.a = f'{s.num} {u}'; s.k = ('r', C, R); s.eq = f'2 × ({C} + {R})' if not add else plus([C, R, C, R])
    def ok(s): return s.C >= s.R and s.C / s.R < 5
    def what(s): return f'A square has sides of {s.C} {s.u}.' if s.C == s.R else f'A rectangle is {s.C} {s.u} long and {s.R} {s.u} wide.'
    def ask(s, draw): return f'{s.what()} Draw it. Label the sides. Find the perimeter.' if draw else 'Find the perimeter.'
    def given(s): return s.what()
    def how(s): return [f'Label all 4 sides: {s.C}, {s.R}, {s.C}, [[{s.R}]]', *(['Go around: [[4]] sides', f'Add all 4 sides: {plus([s.C, s.R, s.C, s.R])} = [[{s.num} {s.u}]]'] if s.add else [f'Add 2 sides: {s.C} + {s.R} = [[{s.C + s.R}]]', f'Double it: {s.C + s.R} + {s.C + s.R} = [[{s.num} {s.u}]]'])]
    def did(s): return svg(130, rectp(s.C, s.R, s.u, True, True))
    def solve(s): return f'Solve it yourself: {plus([s.C, s.R, s.C, s.R])} = [[{s.num}]] {s.u}'
    def say(s): return f'The 4 sides are {s.C}, {s.R}, {s.C} and {s.R}. / I add them all.'
    def cv(s): return ([f'Make a rectangle with string: {s.C} long and {s.R} wide.', 'Walk your finger around it. Say each side.', 'Add the 4 sides.'], [f'Draw a rectangle. Write {s.C} on 2 sides.', f'Write {s.R} on the other 2 sides.', 'Add all 4 numbers.'])
    def tools(s): t = [ptool([s.C, s.R, s.C, s.R], s.u)]; return t + [geo(R4(s.C, s.R), 'perimeter', s.u)] * (s.C <= 10) + [ex(s.eq)]
    def plain(s): return svg(130, rectp(s.C, s.R, s.u))
    def key(s): return svg(130, rectp(s.C, s.R, s.u, True, True))
    def figs(s): return svg(150, rectp(s.C, s.R, s.u, box=(2, 6, 216, 138))), svg(150, rectp(s.C, s.R, s.u, True, True, box=(2, 2, 216, 112)) + cap(f'{plus([s.C, s.R, s.C, s.R])} = {s.num}', 142, z=18, lit=True))
    def show(s): return f'{{b:{s.C} {s.u}}} long and {{o:{s.R} {s.u}}} wide' if s.C != s.R else f'a square with sides of {{b:{s.C} {s.u}}}'
    def cards(s):
        C, R, u, h = s.C, s.R, s.u, s.C + s.R; c = [('Label all 4 sides', f'Opposite sides are the same: {{b:{C}}} and {{b:{C}}}, {{o:{R}}} and {{o:{R}}}.', rectp(C, R, '', True, True, z=18, box=(20, 8, 180, 124)))]
        if s.add: c += [('Go around', 'Put your finger on a corner. Go {r:all the way around}.', rectp(C, R, '', True, True, z=18, box=(20, 8, 180, 124), extra=lambda X, Y, k: dot(X(0), Y(0), '', GR, 6) + around(X, Y, C, R))), ('Add all 4 sides', f'{C} + {R} + {C} + {R} = {{y:{s.num} {u}}}. {{g:✓}}', big2(plus([C, R, C, R]), f'= {s.num} {u}'))]
        else: c += [('Add 2 sides', 'One {b:long} side and one {o:short} side go halfway around.', big2(f'{C} + {R}', f'= {h}')), ('Double it', f'2 long and 2 short: go all the way around. {{y:{s.num} {u}}} {{g:✓}}', big2(f'{h} + {h}', f'= {s.num} {u}'))]
        return c, f'Do not stop at {h}. That is only <b>2</b> sides.', f'“{C} and {R} make {h}. Double {h} is {s.num}. The perimeter is {s.num} {u}.”' if not s.add else f'“I go all the way around. {plus([C, R, C, R])} is {s.num}. The perimeter is {s.num} {u}.”'
    def wrong(s): return f'{s.C + s.R} {s.u}', 'added only 2 sides'
    def mine(s): return f'{{b:{s.C}}} + {{o:{s.R}}} + {{b:{s.C}}} + {{o:{s.R}}} = {{y:{s.num}}}.'
    def fix(s): return 'Add all 4 sides.'
    def fixpic(s): return poly(R4(s.C, s.R), [None, f'{s.R}', f'{s.C}', None], z=18, box=(20, 4, 180, 100), cols=[RE, OR, BL, RE]) + cap('missed the 2 red sides', 130, RE, 16)
def around(X, Y, C, R):
    d = 9; x1, x2, y1, y2 = X(0) + d, X(C) - d, Y(0) + d, Y(R) - d; return arr(x1, y1, x2, y1) + arr(x2, y1, x2, y2) + arr(x2, y2, x1, y2) + arr(x1, y2, x1, y1 + 6) if min(C, R) * 1 and y2 - y1 > 16 else arr(x1, (y1 + y2) / 2, x2, (y1 + y2) / 2)
def big2(a, b):
    if len(a) > 19: k = a.split(' + '); h = (len(k) + 1) // 2; return cap(' + '.join(k[:h]) + ' +', 40, z=24) + cap(' + '.join(k[h:]), 72, z=24) + cap(b, 116, z=30, lit=True)
    return cap(a, 56, z=32) + cap(b, 106, z=32, lit=True)
class Sq(Rect):
    title = 'Perimeter of a square'
    def __init__(s, C, u='cm', add=False): super().__init__(C, C, u, add); s.eq = f'4 × {C}' if not add else plus([C] * 4); s.k = ('s', C)
    def ask(s, draw): return f'{s.what()} Draw it. Label the sides. Find the perimeter.' if draw else 'Find the perimeter of the square.'
    def how(s): return [f'Label all 4 sides: each side is [[{s.C} {s.u}]]', (f'Add: {plus([s.C] * 4)}' if s.add else f'Multiply: 4 × {s.C}') + f' = [[{s.num}]]', f'Write the unit: [[{s.num} {s.u}]]']
    def say(s): return 'A square has 4 equal sides. / ' + (f'I add {s.C} four times.' if s.add else f'I multiply 4 by {s.C}.')
    def plain(s): return svg(130, poly(R4(s.C, s.C), [None, None, f'{s.C} {s.u}', None], extra=marks(R4(s.C, s.C))))
    def key(s): return svg(130, rectp(s.C, s.C, s.u, True, True))
    def figs(s): return svg(150, poly(R4(s.C, s.C), [None, None, f'{s.C} {s.u}', None], box=(2, 6, 216, 138), extra=marks(R4(s.C, s.C)))), svg(150, rectp(s.C, s.C, s.u, True, True, box=(2, 2, 216, 112)) + cap(f'{s.eq} = {s.num}', 142, z=18, lit=True))
    def cards(s): return [('Label all 4 sides', f'A square has {{b:4 equal sides}}. Each side is {{b:{s.C} {s.u}}}.', poly(R4(s.C, s.C), [str(s.C)] * 4, cols=[BL] * 4, z=18)), (('Add', f'Add {{b:{s.C}}} four times.') if s.add else ('Multiply', f'4 sides of {{b:{s.C}}}: multiply 4 × {{b:{s.C}}}.')) + (big2(plus([s.C] * 4) if s.add else f'4 × {s.C}', f'= {s.num}'),), ('Write the unit', f'The perimeter is {{y:{s.num} {s.u}}}. {{g:✓}}', cap(f'{s.num} {s.u}', 84, z=38, lit=True))], f'Do not add 4 and {s.C}. We need 4 sides of {s.C}.', f'“4 sides of {s.C} make {s.num}. The perimeter is {s.num} {s.u}.”'
    def wrong(s): return f'{4 + s.C} {s.u}', f'added 4 and {s.C}'
    def mine(s): return f'{s.eq} = {{y:{s.num}}}.'
    def fix(s): return f'We need 4 sides of {s.C}.'
    def fixpic(s): return poly(R4(s.C, s.C), [str(s.C)] * 4, cols=[BL] * 4, z=18)
def marks(v, only=None):
    """a small line on each side: these sides are equal"""
    def f(X, Y, k):
        o = ''
        for i in range(len(v)):
            if only is not None and i not in only: continue
            (a, b), (c, d) = v[i], v[(i + 1) % len(v)]; L = math.dist(v[i], v[(i + 1) % len(v)]); x, y = (X(a) + X(c)) / 2, (Y(b) + Y(d)) / 2; nx, ny = (d - b) / L * 5, -(c - a) / L * 5; o += f'<path d="M{x - nx:.1f} {y - ny:.1f}L{x + nx:.1f} {y + ny:.1f}" stroke="#222" stroke-width="2"/>'
        return o
    return f

# ------------------------------------------------------------------ the perimeter is given: find the other side
class RectSide(I):
    title = 'Find the missing side'; noun = 'width'; drawit = 'Draw it.'
    def __init__(s, C, R, u='cm'): s.C, s.R, s.u = C, R, u; s.p = 2 * (C + R); s.d = s.p - 2 * C; s.num = R; s.a = f'{R} {u}'; s.k = ('r', C, R); s.eq = f'({s.p} {M} {2 * C}) ÷ 2'
    def ok(s): return s.C > s.R and s.C / s.R < 5
    def ask(s, draw): return f'A rectangle is {s.C} {s.u} long. Its perimeter is {s.p} {s.u}. Draw it. Label the sides. Find the width.' if draw else f'The perimeter is {s.p} {s.u}. Find the width.'
    def given(s): return f'A rectangle is {s.C} {s.u} long. Its perimeter is {s.p} {s.u}.'
    def pgiven(s): return f'The perimeter is {s.p} {s.u}.'
    def full(s, draw): return f'{s.a}. The rectangle is {s.C} {s.u} by {s.R} {s.u}.' if draw else s.a
    def how(s): return [f'Add the 2 long sides: {s.C} + {s.C} = [[{2 * s.C}]]', f'Take them away: {s.p} {M} {2 * s.C} = [[{s.d}]]', f'Share by 2: {s.d} ÷ 2 = [[{s.R}]] {s.u}']
    def solve(s): return f'Solve it yourself: ({s.p} {M} {2 * s.C}) ÷ 2 = [[{s.R}]] {s.u}'
    def say(s): return f'2 long sides make {2 * s.C}. / The 2 short sides share what is left: {s.d}.'
    def cv(s): return ([f'Cut a string {s.p} {s.u} long, or draw it.', f'Use {s.C} for the top and {s.C} for the bottom.', 'Fold what is left in half.'], [f'Draw a rectangle. Write {s.C} on 2 sides.', f'Take 2 × {s.C} away from {s.p}.', 'Share what is left between the other 2 sides.'])
    def tools(s): return [ptool([s.C, s.R, s.C, s.R], s.u, unknown=1), ex(s.eq), dict(k='barmodel', mode='partwhole', whole=s.p // 2, parts=[s.C, '?'], answer=s.R)]
    def lab(s, q): return ['', q, f'{s.C} {s.u}', '']
    def plain(s): return svg(130, poly(R4(s.C, s.R), s.lab('?')))
    def key(s): return svg(130, rectp(s.C, s.R, s.u, True, True))
    def figs(s): return svg(150, poly(R4(s.C, s.R), s.lab('?'), box=(2, 6, 216, 138), lit=(1,))), svg(150, rectp(s.C, s.R, s.u, True, True, box=(2, 2, 216, 112), lit=(1,)) + cap(f'({s.p} {M} {2 * s.C}) ÷ 2 = {s.R}', 142, z=18, lit=True))
    def show(s): return f'perimeter {{r:{s.p} {s.u}}}, length {{b:{s.C} {s.u}}}'
    def cards(s): return [('Add the 2 long sides', f'We know 2 sides: {{b:{s.C}}} + {{b:{s.C}}} = {{b:{2 * s.C}}}.', poly(R4(s.C, s.R), [str(s.C), '?', str(s.C), '?'], z=18, box=(20, 8, 180, 124), cols=[BL, None, BL, None], lit=(1, 3))), ('Take them away', f'{{r:{s.p}}} is all the way around. Take away {{b:{2 * s.C}}}.', big2(f'{s.p} {M} {2 * s.C}', f'= {s.d}')), ('Share by 2', f'{s.d} is for {{o:2 sides}}. One side is {{y:{s.a}}}. {{g:✓}}', big2(f'{s.d} ÷ 2', f'= {s.a}'))], f'{s.d} is <b>2</b> sides. Divide by 2 to find 1 side.', f'“{s.p} take away {2 * s.C} is {s.d}. Half of {s.d} is {s.R}. The width is {s.a}.”'
    def wrong(s): return f'{s.d} {s.u}', 'did not divide by 2'
    def mine(s): return f'{s.p} {M} {2 * s.C} = {s.d}. {s.d} ÷ 2 = {{y:{s.R}}}.'
    def fix(s): return f'{s.d} {s.u} is for 2 sides.'
    def fixpic(s): return poly(R4(s.C, s.R), [str(s.C), str(s.R), str(s.C), str(s.R)], z=18, box=(20, 8, 180, 124), cols=[BL, OR, BL, OR], lit=(1, 3))

# ------------------------------------------------------------------ equal sides
NG = {3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon', 8: 'octagon'}
def an(w): return ('an ' if w[0] in 'aeio' else 'a ') + w
class Reg(I):
    title = 'Multiply the equal sides'; drawit = 'Sketch it.'
    def __init__(s, n, e, u='cm'): s.n, s.e, s.u = n, e, u; s.num = n * e; s.a = f'{s.num} {u}'; s.k = ('n', n, e); s.eq = f'{n} × {e}'
    def ok(s): return s.n != s.e
    def nm(s): return 'square' if s.n == 4 else f'regular {NG[s.n]}'
    def given(s): return f'Each side of a {s.nm()} is {s.e} {s.u}.'
    def pgiven(s): return 'All the sides are equal.'
    def ask(s, draw): return f'{s.given()} Sketch it. Label the sides. Find the perimeter.' if draw else 'All the sides are equal. Find the perimeter.'
    def did(s):      # the sides are counted inside the shape; the length stays outside
        v = s.v(); cx, cy = (sum(p[i] for p in v) / s.n for i in (0, 1)); C = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(v, v[1:] + v[:1])]
        return svg(130, poly(v, [('?' if 'side' == s.noun else f'{s.e} {s.u}') if i == s.low() else None for i in range(s.n)], gap=10, extra=lambda X, Y, k: marks(v)(X, Y, k) + ''.join(tx(round(X(x + (cx - x) * .28), 1), round(Y(y + (cy - y) * .28) + 6, 1), str(i + 1), 17, BL) for i, (x, y) in enumerate(C))))
    def how(s): return [f'Count the sides: [[{s.n}]]', f'Label each side: [[{s.e}]] {s.u}', f'Multiply: {s.n} × {s.e} = [[{s.num} {s.u}]]']
    def solve(s): return f'Solve it yourself: {s.n} × {s.e} = [[{s.num}]] {s.u}'
    def say(s): return f'The shape has {s.n} equal sides. / I multiply {s.n} by {s.e}.'
    def cv(s): return ([f'Make the shape with {s.n} sticks of the same length.', f'Say {s.e} for each stick.', f'Count by {s.e}s, {s.n} times.'], [f'Draw {s.n} equal sides.', f'Write {s.e} on each side.', f'Multiply {s.n} × {s.e}.'])
    def tools(s): return [ptool([s.e] * s.n, s.u), dict(k='multchart', hit=[s.n, s.e]) if s.e < 13 else ex(s.eq), dict(k='equalgroups', groups=s.n, each=s.e, total='?') if s.e < 13 else dict(k='barmodel', mode='equal', groups=s.n, each=s.e, total='?', answer=s.num)]
    def v(s): return ngon(s.n)
    def low(s): return max(range(s.n), key=lambda i: s.v()[i][1] + s.v()[(i + 1) % s.n][1])
    def one(s, **k): return poly(s.v(), [f'{s.e} {s.u}' if i == s.low() else None for i in range(s.n)], extra=marks(s.v()), gap=10, **k)
    def every(s, un=False, **k): return poly(s.v(), [f'{s.e}'] * s.n, cols=[BL] * s.n, z=17, **k)
    def plain(s): return svg(130, s.one())
    def key(s): return svg(130, s.every())
    def figs(s): return svg(150, s.one(box=(2, 4, 216, 142))), svg(150, s.every(box=(2, 2, 216, 116)) + cap(f'{s.eq} = {s.num}', 142, z=18, lit=True))
    def show(s): return f'a {s.nm()}, each side {{o:{s.e} {s.u}}}'
    def nums(s): return ''.join(f'{i + 1} ' for i in range(s.n)).strip()
    def cards(s): return [('Count the sides', f'A {NG[s.n]} has {{b:{s.n} sides}}. They are all equal.', poly(s.v(), [str(i + 1) for i in range(s.n)], cols=[BL] * s.n, z=17)), ('Label each side', f'Each side is {{o:{s.e} {s.u}}}.', poly(s.v(), [str(s.e)] * s.n, cols=[OR] * s.n, z=17)), ('Multiply', f'{{b:{s.n}}} sides of {{o:{s.e}}}: {{b:{s.n}}} × {{o:{s.e}}} = {{y:{s.a}}}. {{g:✓}}', big2(f'{s.n} × {s.e}', f'= {s.a}'))], f'Do not add {s.n} and {s.e}. We need {s.n} sides of {s.e}.', f'“{s.n} equal sides of {s.e} make {s.num}. The perimeter is {s.a}.”'
    def wrong(s): return (f'{s.n + s.e} {s.u}', f'added {s.n} and {s.e}') if s.e % 2 else (f'{(s.n - 1) * s.e} {s.u}', 'missed 1 side')
    def mine(s): return f'{{b:{s.n}}} × {{o:{s.e}}} = {{y:{s.num}}}.'
    def fix(s): return f'We need {s.n} sides of {s.e}.'
    def fixpic(s): return s.every()
class RegSide(Reg):
    title = 'Find 1 side'; noun = 'side'
    def __init__(s, n, e, u='cm'): super().__init__(n, e, u); s.p = n * e; s.num = e; s.a = f'{e} {u}'; s.eq = f'{s.p} ÷ {n}'
    def fin(s, a=None): return f'One side is {a or s.a}'
    def claim(s, a): return f'one side is {a}'
    def given(s): return f'The perimeter of a {s.nm()} is {s.p} {s.u}.'
    def pgiven(s): return f'All the sides are equal. The perimeter is {s.p} {s.u}.'
    def ask(s, draw): return f'{s.given()} Sketch it. Label the sides. Find the length of 1 side.' if draw else f'All the sides are equal. The perimeter is {s.p} {s.u}. Find the length of 1 side.'
    def how(s): return [f'Count the sides: [[{s.n}]]', f'Divide: {s.p} ÷ {s.n} = [[{s.e}]]', f'Check: {s.n} × [[{s.a}]] = {s.p} {s.u}']
    def solve(s): return f'Solve it yourself: {s.p} ÷ {s.n} = [[{s.e}]] {s.u}'
    def say(s): return f'{s.n} equal sides share {s.p} {s.u}. / I divide by {s.n}.'
    def cv(s): return ([f'Take {s.p} cubes or draw {s.p} dots.' if s.p < 41 else f'Make the shape with {s.n} sticks of the same length.', f'Share {s.p} equally between {s.n} sides.', 'Count what 1 side gets.'], [f'Draw {s.n} equal sides.', f'Think: {s.n} × ? = {s.p}.', 'Write the answer on each side.'])
    def tools(s): return ([dict(k='multchart', hit=[s.e, s.n])] if s.e < 13 else [ex(s.eq)]) + [dict(k='barmodel', mode='share', total=s.p, groups=s.n, each='?', answer=s.e)] + [ex(s.eq)] * (s.e < 13)
    def one(s, **k): return poly(s.v(), ['?' if i == s.low() else None for i in range(s.n)], extra=marks(s.v()), gap=10, lit=(s.low(),) if k.pop('y', 0) else (), **k)
    def figs(s): return svg(150, s.one(box=(2, 4, 216, 142), y=1)), svg(150, s.every(box=(2, 2, 216, 116)) + cap(f'{s.eq} = {s.e}', 142, z=18, lit=True))
    def show(s): return f'a {s.nm()}, perimeter {{r:{s.p} {s.u}}}'
    def cards(s): return [('Count the sides', f'A {NG[s.n]} has {{b:{s.n} sides}}. They are all equal.', poly(s.v(), [str(i + 1) for i in range(s.n)], cols=[BL] * s.n, z=17)), ('Divide', f'{{b:{s.n}}} sides share {{r:{s.p}}}. Divide {{r:{s.p}}} by {{b:{s.n}}}.', big2(f'{s.p} ÷ {s.n}', f'= {s.e}')), ('Check', f'Put {{y:{s.e}}} on each side. {s.n} × {s.e} = {s.p}. {{g:✓}}', s.every())], f'Do not take away {s.n}. The {s.n} sides <b>share</b> {s.p} {s.u}.', f'“{s.p} shared by {s.n} sides is {s.e}. One side is {s.a}.”'
    def wrong(s): return f'{s.p - s.n} {s.u}', f'took away {s.n}'
    def mine(s): return f'{{r:{s.p}}} ÷ {{b:{s.n}}} = {{y:{s.e}}}.'
    def fix(s): return f'{s.n} sides share {s.p}.'

# ------------------------------------------------------------------ any shape with straight sides, all lengths given
def ring(L):
    """a real shape with the sides L, in order (its corners are on a circle); the last side is at the bottom. None if it does not work"""
    if max(L) * 1.25 >= sum(L) - max(L): return None
    a, b = max(L) / 2 + 1e-9, 1e4
    f = lambda q: sum(2 * math.asin(min(1, e / 2 / q)) for e in L) - 2 * math.pi
    if f(a) < 0: return None
    for _ in range(90): m = (a + b) / 2; a, b = (m, b) if f(m) > 0 else (a, m)
    t, v = 0, []
    for e in L: v.append(t); t += 2 * math.asin(e / 2 / a)
    d = math.pi / 2 - (v[-1] + 2 * math.pi) / 2                # the middle of the last side points down
    return [(a * math.cos(x + d), a * math.sin(x + d)) for x in v]
class Walk(I):
    title = 'Add all the sides'; drawit = 'Sketch it.'; NM = {3: 'triangle', 4: 'shape', 5: 'shape'}
    def __init__(s, L, u='cm'): s.L, s.u, s.n = list(L), u, len(L); s.num = sum(L); s.a = f'{s.num} {u}'; s.k = ('w', *sorted(L)); s.eq = plus(L); s.v = ring(L); s.i = min(range(s.n), key=lambda i: L[i])
    def ok(s): return bool(s.v) and poly(s.v, s.lab(), tight=True) is not None
    def lab(s): return [f'{e} {s.u}' for e in s.L]
    def sides(s): return lst([f'{e} {s.u}' for e in s.L])
    def given(s): return f'A triangle has sides of {s.sides()}.' if s.n == 3 else f'A shape has {s.n} sides: {s.sides()}.'
    def ask(s, draw): return f'{s.given()} Sketch it. Label the sides. Find the perimeter.' if draw else 'Find the perimeter.'
    def how(s): return [f'Start at a corner: count [[{s.n}]] sides', f'Go all the way around: {", ".join(map(str, s.L[:-1]))}, [[{s.L[-1]}]]', f'Add: {s.eq} = [[{s.num} {s.u}]]']
    def did(s): return svg(130, poly(s.v, s.lab(), extra=lambda X, Y, k: dot(X(s.v[0][0]), Y(s.v[0][1]), '', GR, 5)))
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]] {s.u}'
    def say(s): return f'The shape has {s.n} sides. / I add all {s.n} sides.'
    def cv(s): return (['Lay a string all the way around the shape.', 'Say each side as you go.', 'Add the numbers.'], ['Draw the shape. Write each side.', 'Check off each side when you add it.', f'Check: {s.n} sides, {s.n} numbers.'])
    def tools(s): return [ptool(s.L, s.u), dict(k='barmodel', mode='partwhole', whole='?', parts=s.L, answer=s.num)]
    def plain(s): return svg(130, poly(s.v, s.lab()))
    def key(s): return svg(130, poly(s.v, s.lab(), cols=EC))
    def figs(s): return svg(150, poly(s.v, s.lab(), box=(2, 4, 216, 142))), svg(150, poly(s.v, s.lab(), cols=EC, box=(2, 2, 216, 116)) + cap(f'{s.eq} = {s.num}', 142, z=18, lit=True))
    def show(s): return f'sides of {s.sides()}'
    def cards(s): x = s.L[0] + s.L[1]; return [('Start at a corner', f'Put a {{g:green dot}} on 1 corner. Count {{b:{s.n} sides}}.', poly(s.v, [str(i + 1) for i in range(s.n)], cols=EC, z=17, extra=lambda X, Y, k: dot(X(s.v[0][0]), Y(s.v[0][1]), '', GR, 6))), ('Go all the way around', f'Write each side as you go. {{y:Stop at the start.}}', poly(s.v, s.lab(), cols=EC)), ('Add', f'Add all {s.n} numbers. The perimeter is {{y:{s.a}}}. {{g:✓}}', big2(s.eq, f'= {s.a}'))], f'{s.n} sides need {s.n} numbers. Do not miss a side.', f'“I go all the way around. {s.eq} is {s.num}. The perimeter is {s.a}.”'
    def wrong(s): return f'{s.num - s.L[s.i]} {s.u}', f'missed the side of {s.L[s.i]} {s.u}'
    def mine(s): return f'{s.eq} = {{y:{s.num}}}.'
    def fix(s): return f'Add all {s.n} sides.'
    def fixpic(s): return poly(s.v, s.lab(), cols=[RE if i == s.i else None for i in range(s.n)], lit=(s.i,))
class WalkMiss(Walk):
    title = 'Find the missing side'; noun = 'missing side'
    def __init__(s, L, u='cm'): super().__init__(L, u); s.p = s.num; s.kn = s.L[:-1]; s.t = sum(s.kn); s.num = s.L[-1]; s.a = f'{s.num} {u}'; s.eq = f'{s.p} {M} {s.t}'
    def lab(s): return [f'{e} {s.u}' for e in s.kn] + ['?']
    def given(s): return (f'A triangle has a perimeter of {s.p} {s.u}. 2 sides are ' if s.n == 3 else f'A shape with {s.n} sides has a perimeter of {s.p} {s.u}. {s.n - 1} sides are ') + lst([f'{e} {s.u}' for e in s.kn]) + '.'
    def pgiven(s): return f'The perimeter is {s.p} {s.u}.'
    def ask(s, draw): return f'{s.given()} Sketch it. Label the sides. Find the last side.' if draw else f'The perimeter is {s.p} {s.u}. Find the missing side.'
    def how(s): return [f'Add the sides we know: {plus(s.kn)} = [[{s.t}]]', f'Take them away: {s.p} {M} {s.t} = [[{s.num}]]', f'Check: {s.t} {s.u} + [[{s.a}]] = {s.p} {s.u}']
    def did(s): return I.did(s)
    def solve(s): return f'Solve it yourself: {s.p} {M} {s.t} = [[{s.num}]] {s.u}'
    def say(s): return f'The sides we know make {s.t}. / I take {s.t} away from {s.p}.'
    def cv(s): return ([f'Use a string for all of the perimeter: {s.p} {s.u}.', 'Fold off the sides we know.', 'What is left is the missing side.'], ['Draw the shape. Write the sides we know.', 'Add them.', f'Take the sum away from {s.p}.'])
    def tools(s): return [ptool(s.L, s.u, unknown=s.n - 1), dict(k='barmodel', mode='partwhole', whole=s.p, parts=[s.t, '?'], answer=s.num), dict(k='column', op='-', a=str(s.p), b=str(s.t), mode='steps')]
    def key(s): return svg(130, poly(s.v, [f'{e} {s.u}' for e in s.L], cols=[BL] * (s.n - 1) + [OR], lit=(s.n - 1,)))
    def figs(s): return svg(150, poly(s.v, s.lab(), box=(2, 4, 216, 142), lit=(s.n - 1,))), svg(150, poly(s.v, [f'{e} {s.u}' for e in s.L], cols=[BL] * (s.n - 1) + [OR], lit=(s.n - 1,), box=(2, 2, 216, 116)) + cap(f'{s.p} {M} {s.t} = {s.num}', 142, z=18, lit=True))
    def show(s): return f'perimeter {{r:{s.p} {s.u}}}. Find the {{y:last side}}.'
    def cards(s): return [('Add the sides we know', f'{plus([f"{{b:{e}}}" for e in s.kn])} = {{b:{s.t}}}.', poly(s.v, [str(e) for e in s.kn] + ['?'], cols=[BL] * (s.n - 1) + [None], z=17, lit=(s.n - 1,))), ('Take them away', f'{{r:{s.p}}} is all the way around. Take away {{b:{s.t}}}.', big2(f'{s.p} {M} {s.t}', f'= {s.num}')), ('Check', f'The missing side is {{y:{s.a}}}. All the sides make {{r:{s.p}}}. {{g:✓}}', poly(s.v, [str(e) for e in s.L], cols=[BL] * (s.n - 1) + [OR], z=17, lit=(s.n - 1,)))], f'Take away <b>all</b> the sides we know, not only 1 side.', f'“The sides we know make {s.t}. {s.p} take away {s.t} is {s.num}. The missing side is {s.a}.”'
    def wrong(s): return f'{s.p - s.kn[0]} {s.u}', 'took away only 1 side'
    def mine(s): return f'{{r:{s.p}}} {M} {{b:{s.t}}} = {{y:{s.num}}}.'
    def fix(s): return 'Take away all the sides we know.'
    def fixpic(s): return s.cards()[0][0][2]

# ------------------------------------------------------------------ shapes with square corners
def dirs(v, u=''):
    """the way round the shape in words"""
    return [f'{"right" if c > a else "left" if c < a else "down" if d > b else "up"}\u00a0{abs(c - a) + abs(d - b)}' for (a, b), (c, d) in zip(v, v[1:] + v[:1])]
def ell(W, H, a, b, t=0):
    """an L: a by b is cut out of the corner t (0 top right, 1 bottom right, 2 bottom left, 3 top left)"""
    return [[(0, 0), (W - a, 0), (W - a, b), (W, b), (W, H), (0, H)], [(0, 0), (W, 0), (W, H - b), (W - a, H - b), (W - a, H), (0, H)], [(0, 0), (W, 0), (W, H), (a, H), (a, H - b), (0, H - b)], [(a, 0), (W, 0), (W, H), (0, H), (0, b), (a, b)]][t]
def tee(W, H, a, c, b, t=0):
    """8 sides: a T (t = 0: wide at the top) or a hat (t = 1): the stem is c wide and starts a from the left; b = the wide part's height"""
    return [(0, 0), (W, 0), (W, b), (a + c, b), (a + c, H), (a, H), (a, b), (0, b)] if t == 0 else [(a, 0), (a + c, 0), (a + c, H - b), (W, H - b), (W, H), (0, H), (0, H - b), (a, H - b)]
class Ell(I):
    title = 'Add all the sides'; drawit = 'Draw it.'; big = True
    def __init__(s, v, u='cm'): s.v, s.u, s.n = v, u, len(v); s.L = [int(x) for x in lens(v)]; s.num = sum(s.L); s.a = f'{s.num} {u}'; s.k = ('e', *sorted(s.L)); s.eq = plus(s.L); s.i = min(range(s.n), key=lambda i: s.L[i])
    def lab(s): return [f'{e} {s.u}' for e in s.L]
    def ok(s): return s.wide() and min(s.L) > 1 and poly(s.v, s.lab(), z=15, tight=True) is not None
    def wide(s): X, Y = [p[0] for p in s.v], [p[1] for p in s.v]; x, y = max(X) - min(X), max(Y) - min(Y); return y <= x <= 2.2 * y
    def dr(s): return f'Start at the dot. Go {", ".join(dirs(s.v)[:-1])}, back to the dot.'
    def dgiven(s): return f'{s.dr()} Each square is 1 {s.u}.'
    def ask(s, draw): return f'{s.dr()} Each square is 1 {s.u}. Find the perimeter.' if draw else 'Find the perimeter.'
    def how(s): return [f'Start at a corner: count [[{s.n}]] sides', f'Go all the way around: {", ".join(map(str, s.L[:-1]))}, [[{s.L[-1]}]]', f'Add: {s.eq} = [[{s.num} {s.u}]]']
    def did(s): return svg(130, poly(s.v, s.lab(), z=15, extra=lambda X, Y, k: dot(X(s.v[0][0]), Y(s.v[0][1]), '', GR, 5)))
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]] {s.u}'
    def say(s): return f'The shape has {s.n} sides. / I add all {s.n} sides.'
    def cv(s): return (['Lay a string all the way around the shape.', 'Say each side as you go.', 'Add the numbers.'], ['Draw the shape on square paper.', 'Write the length of each side.', f'Check: {s.n} sides, {s.n} numbers.'])
    def tools(s): return [dict(k='perimeter', sides=s.L, units=s.u), ex(s.eq)]
    def plain(s): return svg(130, poly(s.v, s.lab(), z=15))
    def paper(s, **k): return svg(130, onpaper(s.v, C=max(p[0] for p in s.v) + 2, R=max(p[1] for p in s.v) + 2, **k))
    def blank(s): return s.paper(empty=True, start=0)
    def art(s, draw): return s.blank() if draw else s.plain()
    def key(s): return svg(130, poly(s.v, s.lab(), z=15, cols=EC))
    def figs(s): return svg(150, poly(s.v, s.lab(), z=15, box=(2, 4, 216, 142))), svg(150, poly(s.v, s.lab(), z=15, cols=EC, box=(2, 2, 216, 116)) + cap(f'{s.eq} = {s.num}', 142, z=17, lit=True))
    def show(s): return f'a shape with {{b:{s.n} sides}}'
    def cards(s): return [('Start at a corner', f'Put a {{g:green dot}} on 1 corner. Count {{b:{s.n} sides}}.', poly(s.v, [str(i + 1) for i in range(s.n)], cols=EC, z=16, extra=lambda X, Y, k: dot(X(s.v[0][0]), Y(s.v[0][1]), '', GR, 6))), ('Go all the way around', 'Say each side. {y:Stop at the start.}', poly(s.v, s.lab(), z=15, cols=EC)), ('Add', f'Add all {s.n} numbers. The perimeter is {{y:{s.a}}}. {{g:✓}}', big2(s.eq, f'= {s.a}'))], 'Do not miss the short sides in the corner.', f'“I go all the way around. {s.n} sides, {s.n} numbers. The perimeter is {s.a}.”'
    def wrong(s): return f'{s.num - s.L[s.i]} {s.u}', 'missed 1 side'
    def mine(s): return f'{s.eq} = {{y:{s.num}}}.'
    def fix(s): return f'Add all {s.n} sides.'
    def fixpic(s): return poly(s.v, s.lab(), z=15, cols=[RE if i == s.i else None for i in range(s.n)], lit=(s.i,))
    drawit = ''
def hv(L, v): return [i for i in range(len(v)) if v[i][1] == v[(i + 1) % len(v)][1]], [i for i in range(len(v)) if v[i][0] == v[(i + 1) % len(v)][0]]
class EllMiss(Ell):
    """an L with 2 sides not given: find them, then the perimeter"""
    title = 'Find a and b, then add'
    def __init__(s, W, H, a, b, t, big_=False, u='cm'):
        super().__init__(ell(W, H, a, b, t), u); h, w = hv(s.L, s.v); f = lambda I_, T: (max(I_, key=lambda i: s.L[i]) if big_ else min(I_, key=lambda i: (s.L[i], i)))
        s.m = [f(h, W), f(w, H)]; s.eqs = []
        for I_, T, x in ((h, W, s.m[0]), (w, H, s.m[1])):
            o = [s.L[i] for i in I_ if i != x]; s.eqs.append((f'{o[0]} + {o[1]}' if big_ else f'{max(o)} {M} {min(o)}', s.L[x]))
        s.k = ('m', W, H, a, b)
    def lab(s): return [{s.m[0]: 'a', s.m[1]: 'b'}.get(i, f'{e} {s.u}') for i, e in enumerate(s.L)]
    def how(s): return [f'Find a: {s.eqs[0][0]} = [[{s.eqs[0][1]}]]', f'Find b: {s.eqs[1][0]} = [[{s.eqs[1][1]}]]', f'Add all the sides: {s.eq} = [[{s.num}]] {s.u}']
    def did(s): h = hv(s.L, s.v)[0]; return svg(130, poly(s.v, [f'a = {s.L[i]}' if i == s.m[0] else t for i, t in enumerate(s.lab())], z=15, cols=[BL if i in h else None for i in range(s.n)], lit=[s.m[0]]))
    def ask(s, draw): return 'Find a and b. Then find the perimeter.'
    def full(s, draw): return f'{s.a}. a = {s.eqs[0][1]} {s.u}, b = {s.eqs[1][1]} {s.u}.'
    def say(s): return f'a is {s.eqs[0][1]} and b is {s.eqs[1][1]}. / Now I add all {s.n} sides.'
    def cv(s): return (['Trace the sides that go across in 1 color.', 'Trace the sides that go up and down in a new color.', 'Find the 2 missing sides. Then add.'], ['Draw the shape. Write the sides we know.', 'The 2 short sides together match the long side.', 'Write a and b. Add all the sides.'])
    def key(s): return svg(130, poly(s.v, [f'{e} {s.u}' for e in s.L], z=15, cols=[BL if i in hv(s.L, s.v)[0] else OR for i in range(s.n)], lit=s.m))
    def figs(s): return svg(150, poly(s.v, s.lab(), z=15, box=(2, 4, 216, 142), lit=s.m)), svg(150, poly(s.v, [f'{e} {s.u}' for e in s.L], z=15, cols=[BL if i in hv(s.L, s.v)[0] else OR for i in range(s.n)], lit=s.m, box=(2, 2, 216, 116)) + cap(f'{s.eq} = {s.num}', 142, z=17, lit=True))
    def show(s): return 'Find {y:a} and {y:b}. Then find the perimeter.'
    def cards(s):
        h, w = hv(s.L, s.v); q = lambda I_, c, done=(): poly(s.v, [(str(e) if i not in s.m or i in done else 'ab'[s.m.index(i)]) if i in I_ else None for i, e in enumerate(s.L)], cols=[c if i in I_ else None for i in range(s.n)], z=18, lit=[i for i in s.m if i in I_])
        return [('Find a', f'Look at the sides that go {{b:across}}. a = {s.eqs[0][0]} = {{y:{s.eqs[0][1]}}}.', q(h, BL)), ('Find b', f'Look at the sides that go {{o:up and down}}. b = {s.eqs[1][0]} = {{y:{s.eqs[1][1]}}}.', q(w, OR)), ('Add all the sides', f'{s.eq} = {{y:{s.a}}}. {{g:✓}}', poly(s.v, [str(e) for e in s.L], cols=[BL if i in h else OR for i in range(s.n)], z=18, lit=s.m))], 'Do not add only the sides with a number. Find a and b first.', f'“a is {s.eqs[0][1]} and b is {s.eqs[1][1]}. All {s.n} sides make {s.num}. The perimeter is {s.a}.”'
    def wrong(s): return f'{s.num - s.eqs[0][1] - s.eqs[1][1]} {s.u}', 'missed the 2 sides with no number'
    def fixpic(s): return poly(s.v, [f'{e}' for e in s.L], z=18, cols=[RE if i in s.m else None for i in range(s.n)], lit=s.m)
class EllSide(I):
    """only the missing side. long: the long side = 2 short ones; else a short one = long take away short. up: a side that goes up and down"""
    noun = 'missing side'; big = True; drawit = 'Draw it.'
    def __init__(s, W, H, a, b, t, long, up, u='cm', dr=False):
        s.v = ell(W, H, a, b, t); s.n, s.u, s.long, s.up = 6, u, long, up; s.L = [int(x) for x in lens(s.v)]; I_ = hv(s.L, s.v)[1 if up else 0]; s.I = I_; g = max(I_, key=lambda i: s.L[i])
        s.m = g if long else min((i for i in I_ if i != g), key=lambda i: s.L[i] if (W + H + a) % 2 else -s.L[i]); o = [s.L[i] for i in I_ if i != s.m]; s.num = s.L[s.m]; s.a = f'{s.num} {u}'; s.o = (o if long else [max(o), min(o)]); s.dr = dr; s.eq = f'{s.o[0]} + {s.o[1]}' if long else f'{s.o[0]} {M} {s.o[1]}'; s.k = ('q', long, up, *sorted(s.L)); s.title = 'The long side is missing' if long else 'A short side is missing'
        if dr: j = s.m + 1; s.v, s.L = s.v[j:] + s.v[:j], s.L[j:] + s.L[:j]; s.m = 5; s.I = hv(s.L, s.v)[1 if up else 0]      # the missing side is the last one to draw
    def lab(s, q='?'): return [q if i == s.m else f'{e} {s.u}' for i, e in enumerate(s.L)]
    def ok(s): return Ell.wide(s) and min(s.L) > 1 and s.o[0] != s.o[1] and s.o[0] - s.o[1] != s.o[1] and poly(s.v, [f'{e} {s.u}' for e in s.L], z=15, tight=True) is not None
    def dw(s): return 'up and down' if s.up else 'across'
    def gv(s): return [i for i in range(6) if i != s.m]
    def fin(s, a=None): return f'The {"last" if s.dr else "missing"} side is {a or s.a}'
    def ask(s, draw):
        return s.dask() if draw else 'Find the missing side.'
    def dask(s):
        return f'Start at the dot. Go {", ".join(dirs(s.v)[:5])}, back to the dot. Each square is 1 {s.u}. Find the last side.'
    def how(s): return [f'Color the sides: all that go {s.dw()}', f'Match the parts: {s.o[0]} and [[{s.o[1]}]] make the long side' if s.long else f'Match the parts: {s.o[1]} and ? make [[{s.o[0]}]]', ('Add: ' if s.long else 'Subtract: ') + f'{s.eq} = [[{s.num} {s.u}]]']
    def did(s): return svg(130, poly(s.v, s.lab(), z=15, cols=s.co()))
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]] {s.u}'
    def say(s): return f'I look at the sides that go {s.dw()}. / ' + ('The 2 short sides make the long side.' if s.long else 'The long side is the whole.')
    def cv(s): return ([f'Trace the sides that go {s.dw()} in 1 color.', 'Cut strips as long as the sides.', 'Put the 2 short strips on the long strip.'], ['Draw the shape on square paper.', f'Color the sides that go {s.dw()}.', 'Match the 2 short sides to the long side.'])
    def tools(s): x, y = s.o; return [dict(k='barmodel', mode='partwhole', whole='?', parts=[x, y], answer=s.num) if s.long else dict(k='barmodel', mode='partwhole', whole=x, parts=[y, '?'], answer=s.num), dict(k='partwhole', whole='?', parts=[x, y], answer=s.num) if s.long else dict(k='partwhole', whole=x, parts=[y, '?'], answer=s.num)]
    def dgiven(s): return s.dask().rsplit(' How long', 1)[0]
    def claim(s, a): return f'the missing side is {a}' if not s.dr else f'the last side is {a}'
    def plain(s): return svg(130, poly(s.v, s.lab(), z=15))
    def blank(s): return svg(130, onpaper(s.v, C=max(p[0] for p in s.v) + 2, R=max(p[1] for p in s.v) + 2, empty=True, start=0))
    def co(s): return [(YE and (GR if i == s.m else BL if s.L[i] == s.o[0] else OR)) if i in s.I else None for i in range(6)]
    def key(s): return svg(130, poly(s.v, s.lab(s.a), z=15, cols=s.co(), lit=(s.m,)))
    def figs(s): return svg(150, poly(s.v, s.lab(), z=15, box=(2, 4, 216, 142), lit=(s.m,))), svg(150, poly(s.v, s.lab(s.a), z=15, cols=s.co(), lit=(s.m,), box=(2, 2, 216, 116)) + cap(f'{s.eq} = {s.num}', 142, z=18, lit=True))
    def show(s): return 'Find the {y:missing side}.'
    def cards(s):
        x, y = s.o; q = lambda t: poly(s.v, [t if i == s.m else str(e) if i in s.I else None for i, e in enumerate(s.L)], cols=s.co(), z=18, lit=(s.m,)); f = max(x, y, s.num); W = lambda n: 190 * n / f
        g, p, r_ = (s.num, x, y) if s.long else (x, y, s.num); br = lambda q1, q2, q3: hl(15, 34, W(g), 30, YE if s.long else LB) + tx(15 + W(g) / 2, 56, q1, 20) + f'<rect x="15" y="34" width="{W(g):.1f}" height="30" fill="none" stroke="#222" stroke-width="1.6"/>' + f'<rect x="15" y="70" width="{W(p):.1f}" height="30" fill="{LB if s.long else LO}" stroke="#222" stroke-width="1.6"/><rect x="{15 + W(p):.1f}" y="70" width="{W(r_):.1f}" height="30" fill="{LO if s.long else YE}" stroke="#222" stroke-width="1.6"/>' + tx(15 + W(p) / 2, 92, q2, 20) + tx(15 + W(p) + W(r_) / 2, 92, q3, 20)
        c = [('Color the sides', f'The missing side goes {s.dw()}. Color all the sides that go {s.dw()}.', q('?')), ('Match the parts', '2 short sides are as long as {y:the long side}.' if s.long else f'The long side is {{b:{x}}}. One part is {{o:{y}}}.', br('?', str(x), str(y)) if s.long else br(str(x), str(y), '?')), ('Add' if s.long else 'Subtract', f'{{b:{x}}} {"+" if s.long else M} {{o:{y}}} = {{y:{s.a}}}. {{g:✓}}', big2(s.eq, f'= {s.a}'))]
        return c, f'Use only the sides that go <b>{s.dw()}</b>. Do not use all the numbers.', f'“The sides that go {s.dw()} are {x} and {y}. {x} {"plus" if s.long else "take away"} {y} is {s.num}. The missing side is {s.a}.”'
    def wrong(s): return (f'{s.o[0] + s.o[1]} {s.u}', 'added. We need to take away') if not s.long else (f'{abs(s.o[0] - s.o[1])} {s.u}', 'took away. We need to add the 2 parts')
    def mine(s): return f'{{b:{s.o[0]}}} {"+" if s.long else M} {{o:{s.o[1]}}} = {{y:{s.num}}}.'
    def fix(s): return ''
    def fixpic(s): return s.cards()[0][0][2]

# ------------------------------------------------------------------ shapes on square paper
class Grid(I):
    title = 'Count around the shape'; drawit = 'Draw it.'; big = True
    def __init__(s, v, u='cm', name=''):
        s.v, s.u, s.n, s.name = v, u, len(v), name; s.L = [int(x) for x in lens(v)]; s.num = sum(s.L); s.a = f'{s.num} {u}'; s.k = ('g', *sorted(s.L)); s.eq = plus(s.L); s.ar = len(inside(v))
    def ok(s): return s.ar != s.num and (not s.rec() or s.L[0] >= s.L[1])
    def rec(s): return s.n == 4
    def say_(s): return f'a rectangle {s_(s.L[0], "square")} long and {s_(s.L[1], "square")} wide' if s.L[0] != s.L[1] else f'a square with sides of {s_(s.L[0], "square")}'
    def ask(s, draw):
        if not draw: return f'Each square is 1 {s.u}. Find the perimeter.'
        return (f'Draw {s.say_()}.' if s.rec() else Ell.dr(s)) + f' Each square is 1 {s.u}. Find the perimeter.'
    def pgiven(s): return f'Each square is 1 {s.u}.'
    def dgiven(s): return s.ask(True).replace(' Find the perimeter.', '')
    def how(s): return ['Start at a corner: put a dot', f'Count along each side: {", ".join(map(str, s.L[:-1]))}, [[{s.L[-1]}]]', f'Add: {s.eq} = [[{s.num} {s.u}]]']
    def did(s): return svg(130, s.pp(start=0, edges=[None] * s.n))
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]] {s.u}'
    def say(s): return 'I count along each side. / Then I add all the sides.'
    def cv(s): return (['Walk your finger around the shape.', 'Count each small line as 1.', 'Stop when you are back at the start.'], ['Draw the shape on square paper.', 'Write how long each side is.', 'Add the sides.'])
    def tools(s): return [geo(s.v, 'perimeter', s.u) if s.rec() else dict(k='perimeter', sides=s.L, units=s.u)] + [ptool(s.L, s.u)] * s.rec() + [ex(s.eq)]
    def pp(s, H=130, **k): w = max(p[0] for p in s.v); h = max(p[1] for p in s.v); return onpaper(s.v, C=max(w + 2, 8), R=max(h + 2, 5), box=(3, 3, 214, H - 6), **k)
    def plain(s): return svg(130, s.pp())
    def blank(s): return svg(130, s.pp(empty=True, start=None if s.rec() else 0))
    def key(s): return svg(130, s.pp(f='#F4F4F4', edges=EC, labs=list(map(str, s.L))))
    def figs(s): return svg(150, onpaper(s.v, C=max(p[0] for p in s.v) + 2, box=(3, 3, 214, 144))), svg(150, s.pp(120, f='#F4F4F4', edges=EC, labs=list(map(str, s.L))) + cap(f'{s.eq} = {s.num}', 142, z=17, lit=True))
    def show(s): return f'Each square is {{y:1 {s.u}}}.'
    def cards(s): return [('Start at a corner', 'Put a {g:green dot} on a corner. Go around the {r:outside}.', s.pp(140, f='#F4F4F4', edges=[RE] * s.n, start=0)), ('Count along each side', 'Count the squares next to each side.', s.pp(140, f='#F4F4F4', edges=EC, labs=list(map(str, s.L)))), ('Add', f'Add all {s.n} sides: {{y:{s.a}}}. {{g:✓}}', big2(s.eq, f'= {s.a}'))], f'Do not count the squares <b>inside</b>. That is the area.', f'“I go around the outside. {s.eq} is {s.num}. The perimeter is {s.a}.”'
    def wrong(s): return f'{s.ar} {s.u}', 'counted the squares inside'
    def mine(s): return f'{s.eq} = {{y:{s.num}}}.'
    def fix(s): return 'Go around the outside.'
    def fixpic(s): return s.pp(140, f=OO, edges=[GR] * s.n)

# ------------------------------------------------------------------ read the ruler, Grade 2
def rule(x, y, n, k, up=False):
    """a ruler from 0 to n + 1 with k units for 1 cm, along the bottom (its top edge at y) or up the right side (its left edge at x)"""
    L = (n + .6) * k; o = f'<rect x="{x - 5:.1f}" y="{y}" width="{L + 5:.1f}" height="27" fill="#FFF6D9" stroke="#8A6D1B" stroke-width="1.4"/>' if not up else f'<rect x="{x}" y="{y - L:.1f}" width="27" height="{L + 5:.1f}" fill="#FFF6D9" stroke="#8A6D1B" stroke-width="1.4"/>'
    for i in range(2 * n + 2):
        q = k * i / 2; e = 9 if i % 2 == 0 else 5
        if q > L - 1: continue
        o += (f'<path d="M{x + q:.1f} {y}v{e}" stroke="#222" stroke-width="1.4"/>' if not up else f'<path d="M{x} {y - q:.1f}h{e}" stroke="#222" stroke-width="1.4"/>')
        if i % 2 == 0: o += tx(round(x + q, 1), y + 22, i // 2, 14) if not up else tx(x + 17, round(y - q + 5, 1), i // 2, 14)
    return o
class Ruled(Rect):
    title = 'Measure, then add'; big = True; drawit = 'Use a ruler. Draw it.'
    def ok(s): return s.C >= s.R
    def ask(s, draw): return f'{s.what()} Use a ruler. Draw it. Find the perimeter.' if draw else ('This is a square.' if s.C == s.R else 'Opposite sides are equal.') + ' Read the rulers. Find the perimeter.'
    def ru(s, H=150, col=False):
        k = min(170 / (s.C + .6), (H - 40) / (s.R + .6)); w = (s.C + .6) * k + 34; x, y = (220 - w) / 2 + 3, H - 32
        return f'<rect x="{x:.1f}" y="{y - s.R * k:.1f}" width="{s.C * k:.1f}" height="{s.R * k:.1f}" fill="#fff" stroke="#222" stroke-width="2.4"/>' + (f'<path d="M{x:.1f} {y}h{s.C * k:.1f}M{x:.1f} {y - s.R * k:.1f}h{s.C * k:.1f}" stroke="{BL}" stroke-width="4.5"/><path d="M{x:.1f} {y}v{-s.R * k:.1f}M{x + s.C * k:.1f} {y}v{-s.R * k:.1f}" stroke="{OR}" stroke-width="4.5"/>' if col else '') + rule(x, y + 2, s.C, k) + rule(x + s.C * k + 2, y, s.R, k, True)
    def plain(s): return svg(150, s.ru())
    def figs(s): return svg(150, s.ru()), super().figs()[1]
    def how(s): return [f'Read the rulers: {s.C} {s.u} and [[{s.R}]] {s.u}', f'Label all 4 sides: {s.C}, {s.R}, {s.C}, [[{s.R}]]', f'Add all 4 sides: {plus([s.C, s.R, s.C, s.R])} = [[{s.num} {s.u}]]']
    def did(s): return I.did(s)
    def cards(s):
        a, b = f'{s.C} {s.u}', f'{s.R} {s.u}'; return [('Read the rulers', f'Start at 0. The sides are {{b:{a}}} and {{o:{b}}}.', s.ru(140, True)), ('Label all 4 sides', 'Opposite sides are the same.', rectp(s.C, s.R, s.u, True, True, box=(6, 6, 208, 128))), ('Add all 4 sides', f'The perimeter is {{y:{s.a}}}. {{g:✓}}', big2(s.eq, f'= {s.a}'))], 'Do not stop at 2 sides. Add <b>all 4</b> sides.', f'“The sides are {s.C}, {s.R}, {s.C} and {s.R}. The perimeter is {s.a}.”'

# ------------------------------------------------------------------ which lesson has what
S, RT = 'solve', 'right'
def rect(a, b, us=('cm',), K=Rect, **k): return lambda r, i: K(r.randint(*a), r.randint(*b), r.choice(us), **k) if K in (Rect, RectSide, Ruled) else K(r.randint(*a), r.choice(us), **k)
def reg(N, e, K=Reg, us=('cm',)): return lambda r, i: K(r.choice([n for n in N if n < 7]) if i in (5, 6) else r.choice(N), r.randint(*e), r.choice(us))
def walk(N, e, K=Walk, us=('cm',)):
    def f(r, i): n = r.choice(N); L = [r.randint(*e) for _ in range(n)]; j = L.index(max(L)); L = L[j + 1:] + L[:j + 1]; return K(L, r.choice(us)) if len(set(L)) > 1 else None
    return f
def rl(r, i, W, H, n8=False):
    """a new shape with square corners; to draw (5, 6) it starts at the top left and fits the paper"""
    w, h = r.randint(*W), r.randint(*H); a, b = r.randint(2, w - 2), r.randint(2, h - 2)
    if n8 and r.random() < .5: c = r.randint(2, max(2, w - 5)); a = r.randint(2, max(2, w - c - 2)); return tee(w, h, a, c, b, 0 if i in (5, 6) else r.randint(0, 1)) if a + c <= w - 2 else ell(w, h, 2, b, 0)
    return ell(w, h, a, b, r.randint(0, 2) if i in (5, 6) else r.randint(0, 3))
def L6(W, H, K=Ell, us=('cm',), n8=False): return lambda r, i: K(rl(r, i, (W[0], min(W[1], 10)) if i in (5, 6) else W, (H[0], min(H[1], 7)) if i in (5, 6) else H, n8), 'cm' if i in (5, 6) else r.choice(us))
def miss(W, H, us=('cm',), big_=None):
    def f(r, i):
        if i in (5, 6): return L6(W, H)(r, i)               # to draw: all the sides are given
        w, h = r.randint(*W), r.randint(*H); return EllMiss(w, h, r.randint(2, w - 2), r.randint(2, h - 2), r.randint(0, 3), r.random() < .4 if big_ is None else big_, r.choice(us))
    return f
def side(W, H, long, us=('cm',)):
    def f(r, i):
        d = i in (5, 6); w, h = r.randint(W[0], min(W[1], 10) if d else W[1]), r.randint(H[0], min(H[1], 7) if d else H[1]); a, b = r.randint(2, w - 2), r.randint(2, h - 2)
        s = EllSide(w, h, a, b, r.randint(0, 3), long, i % 2 == 1, 'cm' if d else r.choice(us), d); return s
    return f
def grd(W, H, u='cm', shapes=False): return lambda r, i: Grid(R4(r.randint(*W), r.randint(*H)) if not shapes else rl(r, i, W, H, True), u)

LIST = {
    'g3-perimeter-of-a-rectangle': [(rect((4, 12), (2, 7)), S), (rect((5, 12), (2, 8), K=RectSide), S), (rect((5, 14), (2, 9), ('cm', 'm')), RT)],
    'g4-perimeter-of-rectangles': [(rect((6, 18), (3, 12), ('cm', 'm')), S), (lambda r, i: Sq(r.randint(5, 20), r.choice(('cm', 'm'))), S), (rect((6, 18), (3, 12), ('cm', 'm')), RT)],
    'g2-measure-perimeter': [(rect((3, 7), (1, 4), K=Ruled, add=True), S), (lambda r, i: Sq(r.randint(2, 10), add=True), S), (rect((3, 9), (2, 6), add=True), RT)],
    'g2-what-is-perimeter': [(walk((3, 4), (2, 6)), S), (grd((2, 6), (1, 4)), S), (grd((2, 6), (1, 4)), RT)],
    'g3-perimeter-on-a-grid': [(grd((2, 9), (2, 5)), S), (grd((4, 9), (4, 6), shapes=True), S), (grd((3, 9), (2, 5)), RT)],
    'g3-perimeter-of-polygons': [(walk((3, 4, 5), (4, 12)), S), (walk((3, 4, 5), (4, 12), WalkMiss), S), (walk((3, 4, 5), (4, 12)), RT)],
    'g3-perimeter-of-regular-polygons': [(reg((3, 4, 5, 6, 8), (3, 10)), S), (reg((3, 4, 5, 6, 8), (3, 10), RegSide), S), (reg((3, 4, 5, 6, 8), (3, 10)), RT)],
    'g4-perimeter-of-polygons': [(walk((3, 4, 5), (5, 18)), S), (reg((3, 5, 6, 8), (4, 12), Reg, ('cm', 'm')), S), (reg((3, 4, 5, 6, 8), (4, 12), RegSide), S)],
    'g3-perimeter-of-rectilinear-shapes': [(grd((4, 8), (4, 6), shapes=True), S), (L6((6, 11), (5, 9), us=('cm', 'm'), n8=True), S), (L6((6, 11), (5, 9), us=('cm', 'm')), RT)],
    'g3-calculate-the-perimeter-of-rectilinear-shapes': [(L6((6, 11), (5, 9), n8=True), S), (miss((6, 12), (5, 10), big_=True), S), (L6((6, 12), (5, 9)), RT)],
    'g4-perimeter-of-rectilinear-shapes': [(L6((6, 12), (5, 10), us=('cm', 'm'), n8=True), S), (miss((6, 14), (5, 11), ('cm', 'm')), S), (miss((6, 14), (5, 11)), RT)],
    'g3-find-missing-lengths-in-rectilinear-shapes': [(side((6, 16), (5, 12), True, ('cm', 'm')), S), (side((6, 16), (5, 12), False, ('cm', 'm')), S), (side((6, 16), (5, 12), False), RT)],
}
def lessons(): I_ = index(); return {s: lesson(s, L, I_[s]) for s, L in LIST.items()}
