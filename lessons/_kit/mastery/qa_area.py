"""Mastery Practice: area, Grades 2 to 5 (15 lessons): count squares, rectangles, shapes made of rectangles, parallelograms, triangles,
curved shapes, equal parts, sides that are fractions. LIST = each lesson's 3 types; the numbers are picked by the lesson's own name."""
import random, math
from fractions import Fraction as F
from qa_kit import *
from qa_draw import *
from qa_perim import Ell, EC, ell, tee, rl, geo, ex, big2, dirs, S, RT, marks

def bars(p, w='?', a=0): return dict(k='barmodel', mode='partwhole', whole=w, parts=p, answer=a)
def share(t, g, a): return dict(k='barmodel', mode='share', total=t, groups=g, each='?', answer=a)
def tab(a, b): return dict(k='multchart', hit=[a, b])
def dv(A, b, a): return dict(k='areamodel', mode='divide', area=A, b=b, a='?', answer=a)
def times(a, b): return ([tab(a, b)] if a < 13 and b < 13 else []) + [dict(k='areamodel', a=a, b=b, units=True) if a * b <= 225 and max(a, b) < 16 else dict(k='areamodel', a=a, b=b, split='place')]
def stripes(c, r): return LB if r % 2 == 0 else LO

# ------------------------------------------------------------------ length × width
class AR(I):
    title = 'Multiply the sides'; noun = 'area'; drawit = 'Draw it.'
    def __init__(s, C, R, u='cm', q='square '): s.C, s.R, s.u = C, R, u; s.sq_ = f'square {u}' if q == 'square ' else f'{u}²'; s.num = C * R; s.a = f'{s.num} {s.sq_}'; s.k = ('r', C, R); s.eq = f'{C} × {R}'
    def ok(s): return s.C >= s.R and s.C / s.R < 5
    def what(s): return f'A square has sides of {s.C} {s.u}.' if s.C == s.R else f'A rectangle is {s.C} {s.u} long and {s.R} {s.u} wide.'
    def given(s): return s.what()
    def ask(s, draw): return f'{s.what()} Draw it. Label the sides. Find the area.' if draw else 'Find the area.'
    def how(s): return [f'See 1 row: [[{s.C}]] squares', f'See all the rows: [[{s.R}]] rows', f'Multiply: {s.eq} = [[{s.num} {s.sq_}]]']
    def did(s): return svg(130, s.rowsp(n=1))
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]] {s.sq_}'
    def say(s): return f'There are {s.R} rows of {s.C} squares. / I multiply {s.C} by {s.R}.'
    def cv(s): return ([f'Make 1 row of {s.C} square tiles.', f'Make {s.R} equal rows.', f'Count by {s.C}s.'], [f'Draw a rectangle. Write {s.C} and {s.R} on the sides.', f'Draw {s.R} rows of {s.C} squares inside.', f'Multiply {s.eq}.'])
    def tools(s): return times(s.C, s.R) + ([dict(k='array', rows=s.R, cols=s.C)] if s.C < 13 and s.R < 13 else [ex(s.eq)])
    def plain(s): return svg(130, rectp(s.C, s.R, s.u))
    def rowsp(s, H=124, lab=True, n=None):
        def f(X, Y, k):
            q = ''.join(f'<rect x="{X(c)}" y="{Y(r)}" width="{k:.1f}" height="{k:.1f}" fill="{stripes(c, r)}" stroke="#777" stroke-width=".8"/>' for r in range(s.R if n is None else n) for c in range(s.C))
            return q + f'<path d="M{X(0)} {Y(0)}H{X(s.C)}V{Y(s.R)}H{X(0)}Z" fill="none" stroke="#222" stroke-width="2"/>'
        return poly(R4(s.C, s.R), [None, f'{s.R} {s.u}', f'{s.C} {s.u}', None], cols=[None, OR, BL, None], extra=f, box=(2, 2, 216, H))
    def key(s): return svg(130, s.rowsp())
    def figs(s): return svg(150, rectp(s.C, s.R, s.u, box=(2, 6, 216, 138))), svg(150, s.rowsp(112) + cap(f'{s.eq} = {s.num}', 142, z=18, lit=True))
    def show(s): return f'{{b:{s.C} {s.u}}} long and {{o:{s.R} {s.u}}} wide' if s.C != s.R else f'a square with sides of {{b:{s.C} {s.u}}}'
    def cards(s): return [('See 1 row', f'The length is {{b:{s.C}}}. So 1 row has {{b:{s.C} squares}}.', s.rowsp(130, n=1)), ('See all the rows', f'The width is {{o:{s.R}}}. So there are {{o:{s.R} rows}}.', s.rowsp(130)), ('Multiply', f'{{b:{s.C}}} × {{o:{s.R}}} = {{y:{s.a}}}. {{g:✓}}', big2(s.eq, f'= {s.num}') + cap(s.sq_, 134, z=17))], f'Do not add {s.C} and {s.R}. Area is rows of squares, so we multiply.', f'“{s.R} rows of {s.C} make {s.num}. The area is {s.num} square {s.u if s.u != "cm" else "centimeters"}.”'.replace('square m.', 'square meters.')
    def wrong(s): return f'{s.C + s.R} {s.sq_}', 'added the 2 sides'
    def mine(s): return f'{{b:{s.C}}} × {{o:{s.R}}} = {{y:{s.num}}}.'
    def fix(s): return 'Multiply for the area.'
    def fixpic(s): return s.rowsp(130)
class ASide(I):
    title = 'Find the missing side'; noun = 'width'; drawit = 'Draw it.'
    def __init__(s, C, R, u='cm', q='square '): s.C, s.R, s.u, s.A = C, R, u, C * R; s.sq_ = f'square {u}' if q == 'square ' else f'{u}²'; s.num = R; s.a = f'{R} {u}'; s.k = ('r', C, R); s.eq = f'{s.A} ÷ {C}'
    def ok(s): return s.C > s.R > 1 and s.C / s.R < 5
    def given(s): return f'A rectangle has an area of {s.A} {s.sq_}. It is {s.C} {s.u} long.'
    def pgiven(s): return f'The area is {s.A} {s.sq_}.'
    def ask(s, draw): return f'{s.given()} Draw it. Label the sides. Find the width.' if draw else f'The area is {s.A} {s.sq_}. Find the width.'
    def how(s): return [f'Write what we know: {s.C} × ? = [[{s.A}]]', f'Divide: {s.A} ÷ {s.C} = [[{s.R}]]', f'Check: {s.C} × [[{s.R}]] = {s.A}. Width: [[{s.a}]]']
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.R}]] {s.u}'
    def say(s): return f'The area is {s.A}. One row is {s.C}. / I divide {s.A} by {s.C}.'
    def cv(s): return ([f'Take {s.A} square tiles, or draw them.', f'Put {s.C} tiles in each row.', 'Count the rows.'], [f'Draw a rectangle. Write {s.C} on the long side.', f'Write {s.A} inside.', f'Think: {s.C} × ? = {s.A}.'])
    def tools(s): return ([tab(s.R, s.C)] if s.C < 13 and s.R < 13 else [share(s.A, s.C, s.R)]) + [dv(s.A, s.C, s.R)]
    def pc(s, q, H=126, col=False): return poly(R4(s.C, s.R), [None, q, f'{s.C} {s.u}', None], box=(2, 2, 216, H), cols=[None, OR, BL, None] if col else None, lit=(1,) if col else (), extra=lambda X, Y, k: cap(f'{s.A} {s.sq_}', (Y(0) + Y(s.R)) / 2 + 6, z=min(17, k * s.C / len(f'{s.A} {s.sq_}') / .56 * .9), x=(X(0) + X(s.C)) / 2))
    def plain(s): return svg(130, s.pc('?'))
    def key(s): return svg(130, s.pc(s.a, col=True))
    def figs(s): return svg(150, s.pc('?', 140, True)), svg(150, s.pc(s.a, 112, True) + cap(f'{s.eq} = {s.R}', 142, z=18, lit=True))
    def show(s): return f'area {{r:{s.A} {s.sq_}}}, length {{b:{s.C} {s.u}}}'
    def cards(s): return [('Write what we know', f'{{b:{s.C}}} × {{y:?}} = {{r:{s.A}}}.', s.pc('?', 130, True)), ('Divide', f'How many {{b:{s.C}s}} make {{r:{s.A}}}? Divide.', big2(s.eq, f'= {s.R}')), ('Check', f'{{b:{s.C}}} × {{y:{s.R}}} = {s.A}. The width is {{y:{s.a}}}. {{g:✓}}', AR(s.C, s.R, s.u).rowsp(130))], f'Do not take away {s.C}. Area is rows of squares, so we divide.', f'“{s.A} divided by {s.C} is {s.R}. The width is {s.a}.”'
    def wrong(s): return f'{s.A - s.C} {s.u}', f'took away {s.C}'
    def mine(s): return f'{{r:{s.A}}} ÷ {{b:{s.C}}} = {{y:{s.R}}}.'
    def fix(s): return 'Divide to find a side.'
    def fixpic(s): return AR(s.C, s.R, s.u).rowsp(130)
class Same(I):
    """rectangle B has the same area as rectangle A"""
    title = 'The same area'; noun = 'width of B'; drawit = 'Draw B.'
    def __init__(s, a, b, C, u='cm'): s.p, s.q, s.C, s.u, s.A = a, b, C, u, a * b; s.R = s.A / C; s.num = s.A // C; s.a = f'{s.num} {u}'; s.eq = f'{s.A} ÷ {C}'; s.k = ('sm', a, b, C)
    def ok(s): return s.A % s.C == 0 and s.C not in (s.p, s.q) and s.num > 1 and s.C >= s.num and s.p >= s.q and s.C < 5 * s.num
    def given(s): return f'Rectangle A is {s.p} {s.u} by {s.q} {s.u}. Rectangle B has the same area. B is {s.C} {s.u} long.'
    def pgiven(s): return 'A and B have the same area.'
    def ask(s, draw): return f'{s.given()} Draw B. Label the sides. Find the width of B.' if draw else 'A and B have the same area. Find the width of B.'
    def full(s, draw): return f'{s.a}. B is {s.C} {s.u} by {s.num} {s.u}.' if draw else s.a
    def did(s): return svg(160, s.two(H=160).replace('fill="#fff"', f'fill="{LB}"', 1))
    def how(s): return [f'Find the area of A: {s.p} × {s.q} = [[{s.A}]]', f'Use the same area for B: {s.A} ÷ {s.C} = [[{s.num}]]', f'Check: {s.C} × [[{s.num}]] = {s.A}. Width: [[{s.a}]]']
    def solve(s): return f'Solve it yourself: {s.p} × {s.q} = {s.A}, and {s.A} ÷ {s.C} = [[{s.num}]] {s.u}'
    def say(s): return f'The area of A is {s.A}. / B has the same area, so I divide {s.A} by {s.C}.'
    def cv(s): return ([f'Make A with square tiles: {s.q} rows of {s.p}.', f'Move the tiles. Put {s.C} in each row.', 'Count the new rows.'], ['Draw A on square paper. Count its squares.', f'Draw B with {s.C} squares in each row.', f'Stop at {s.A} squares.'])
    def tools(s): return ([tab(s.num, s.C)] if s.C < 13 else []) + [dv(s.A, s.C, s.num), ex(f'({s.p} × {s.q}) ÷ {s.C}')]
    def two(s, w='?', H=130, col=False):
        k = min(150 / max(s.p, s.C), (H - 58) / (s.q + s.num)); o = ''; y = 3
        for l, h, n, t in ((s.p, s.q, 'A', f'{s.q} {s.u}'), (s.C, s.num, 'B', w if w == '?' else f'{w} {s.u}')):
            m = y + h * k / 2; b = y + h * k; x = 12
            o += f'<rect x="{x}" y="{y:.1f}" width="{l * k:.1f}" height="{h * k:.1f}" fill="{(LB if n == "A" else LO) if col else "#fff"}" stroke="#222" stroke-width="2"/>' + tx(round(x + l * k / 2, 1), round(m + 6, 1), n, 17) + tx(round(x + l * k / 2, 1), round(b + 17, 1), f'{l} {s.u}', 15, BL if col else '#111') + (hl(round(x + l * k + 3, 1), round(m - 10, 1), len(t) * 9 + 4, 20) if col and n == 'B' else '') + tx(round(x + l * k + 5, 1), round(m + 5, 1), t, 15, OR if col else '#111', 'start'); y = b + 29
        return o
    def plain(s): return svg(160, s.two(H=160))
    def key(s): return svg(160, s.two(s.num, H=160, col=True))
    def figs(s): return svg(150, s.two(H=146)), svg(150, s.two(s.num, 118, True) + cap(f'{s.p} × {s.q} = {s.C} × {s.num} = {s.A}', 142, z=17, lit=True))
    def show(s): return f'A is {s.p} {s.u} by {s.q} {s.u}. B is {s.C} {s.u} long.'
    def cards(s): return [('Find the area of A', f'{s.p} × {s.q} = {{r:{s.A} {s.u}²}}.', AR(s.p, s.q, s.u).rowsp(130)), ('Use the same area for B', f'{{b:{s.C}}} × {{y:?}} = {{r:{s.A}}}. Divide: {s.A} ÷ {s.C}.', big2(s.eq, f'= {s.num}')), ('Check', f'{s.C} × {{y:{s.num}}} = {s.A}. The areas are the same. {{g:✓}}', AR(s.C, s.num, s.u).rowsp(130))], 'The same area does not mean the same sides.', f'“A is {s.A} square {s.u}. B is {s.A} square {s.u} too. {s.A} divided by {s.C} is {s.num}.”'.replace('square cm', 'square centimeters')
    def fin(s, a=None): return f'B is {a or s.a} wide'
    def claim(s, a): return f'B is {a} wide'
    def wrong(s): d = s.p + s.q - s.C; return (f'{d} {s.u}', 'made the sums the same, not the areas') if d > 0 and d != s.num else (None, '')
    def mine(s): return f'{s.p} × {s.q} = {s.A}. {s.A} ÷ {s.C} = {{y:{s.num}}}.'
    def fix(s): return 'Use the area.'
    def fixpic(s): d = s.p + s.q - s.C; return cap(f'A: {s.p} × {s.q} = {s.A}', 40, z=22) + cap(f'B: {s.C} × {d} = {s.C * d}', 82, RE, z=22) + cap(f'B: {s.C} × {s.num} = {s.A}', 124, GR, z=22, lit=True)

# ------------------------------------------------------------------ count the squares
class Cnt(I):
    title = 'Count the squares'; noun = 'area'; big = True; drawit = 'Draw it.'
    def __init__(s, v, u='squares', one=''):
        s.v, s.u, s.n, s.one = v, u, len(v), one; s.c = inside(v); s.num = len(s.c); s.a = f'{s.num} {u}'; h = max(p[1] for p in v); s.r = [sum(1 for c, r in s.c if r == j) for j in range(h)]; s.k = ('c', *sorted(s.r)); s.rec = s.n == 4; s.eq = f'{h} × {s.r[0]}' if s.rec else plus(s.r)
    def ok(s): return max(s.r) < 11 and (not s.rec or s.r[0] >= len(s.r) > 1)
    def ask(s, draw): return (s.dr() if draw else s.one) + ' Find the area.' if draw or s.one else 'Find the area.'
    def dr(s): return (f'Draw a rectangle. Make {s_(len(s.r), "row")} of {s.r[0]} squares.' if s.rec else f'Start at the dot. Go {", ".join(dirs(s.v)[:-1])}, back to the dot.') + (f' {s.one}' if s.one else '')
    def pgiven(s): return s.one
    def dgiven(s): return s.dr()
    def how(s): return ['Color inside: all the squares', *([f'Count the rows: [[{len(s.r)}]] rows of [[{s.r[0]}]]', f'Multiply: {s.eq} = [[{s.num}]] {s.u}'] if s.like.rec else [f'Count each row: {", ".join(map(str, s.r[:-1]))}, [[{s.r[-1]}]]', f'Add: {plus(s.r)} = [[{s.num}]] {s.u}'])]
    def did(s): return svg(130, s.pp(f=YE))
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]] {s.u}'
    def say(s): return f'I count {len(s.r)} rows of {s.r[0]}. / I multiply.' if s.rec else 'I count the squares in each row. / Then I add the rows.'
    def cv(s): return (['Put 1 counter on each square.', 'Count the counters row by row.', 'Say the total and the unit.'], ['Write a number in each square.', 'Or write how many squares are in each row.', 'Add the rows.'])
    def tools(s): return ([geo(s.v, 'area', s.u.replace('square ', '') if s.u.startswith('square ') and s.u != 'square units' else ''), dict(k='array', rows=len(s.r), cols=s.r[0]), dict(k='equalgroups', groups=len(s.r), each=s.r[0], total=s.num)] if s.rec else [ex(s.eq)] + ([bars(s.r, a=s.num)] if len(s.r) < 5 else []))
    def pp(s, H=130, **k): w = max(p[0] for p in s.v); h = max(p[1] for p in s.v); return onpaper(s.v, C=max(w + 2, 8), R=max(h + 2, 5), box=(3, 3, 214, H - 6), **k)
    def plain(s): return svg(130, s.pp())
    def blank(s): return svg(130, s.pp(empty=True, start=None if s.rec else 0))
    def key(s): return svg(130, s.pp(color=stripes, nums=True))
    def figs(s): return svg(150, onpaper(s.v, box=(3, 3, 214, 144))), svg(150, s.pp(120, color=stripes) + cap(f'{s.eq} = {s.num}', 142, z=17, lit=True))
    def show(s): return 'How many {y:squares} are inside?'
    def cards(s):
        t = len(s.r); c = [('Color inside', 'Color all the {y:squares} inside. They are the area.', s.pp(140, f=YE)), ('Count the rows' if s.rec else 'Count each row', f'There are {{b:{t} rows}} of {{o:{s.r[0]}}}.' if s.rec else f'The rows have {lst(s.r)} squares.', s.pp(140, color=stripes)), ('Multiply' if s.rec else 'Add', f'{s.eq} = {{y:{s.a}}}. {{g:✓}}', big2(s.eq, f'= {s.num}') + cap(s.u, 136, z=16))]
        return c, 'Count every square 1 time. Do not count the lines around the shape.', (f'“{t} rows of {s.r[0]} make {s.num}. The area is {s.a}.”' if s.rec else f'“I count each row. {s.eq} is {s.num}. The area is {s.a}.”')
    def wrong(s): p = int(sum(lens(s.v))); return (f'{p} {s.u}', 'counted around the outside') if p != s.num and (s.num % 2) else (f'{s.num - s.r[-1]} {s.u}', 'missed the last row')
    def mine(s): return f'{s.eq} = {{y:{s.num}}}.'
    def fix(s): return 'Count every square inside.'
    def fixpic(s): return s.pp(140, color=stripes, nums=True)
class MoreA(I):
    """shade more squares until the area is N"""
    title = 'Make the area'; noun = 'area'; big = True
    def __init__(s, v, N, u='squares'): s.v, s.N, s.u = v, N, u; s.c = inside(v); s.h = len(s.c); s.num = N - s.h; s.a = f'{s.num} more squares'; s.eq = f'{N} {M} {s.h}'; s.k = ('mo', s.h, N)
    def ok(s): return 1 < s.num < 8 and s.h > 2 and max(p[0] for p in s.v) < 8 and len(s.extra()) == s.num
    def ask(s, draw): return f'Shade more squares to make an area of {s.N} {s.u}. Find how many more squares to shade.'
    def fin(s, a=None): return f'We need {a or s.a}'
    def claim(s, a): return f'we need {a}'
    def extra(s):
        w = max(p[0] for p in s.v); o = sorted([(c, r) for r in range(4) for c in range(w + 1) if (c, r) not in s.c], key=lambda q: (q[1], q[0])); L = set(s.c); out = []
        while len(out) < s.num:
            x = next((q for q in o if q not in L and any((q[0] + i, q[1] + j) in L for i, j in ((0, 1), (1, 0), (0, -1), (-1, 0)))), None)
            if not x: break
            L.add(x); out.append(x)
        return out
    def how(s): return [f'Count what is there: [[{s.h}]]', f'Count on: shade to [[{s.N}]]', f'Write how many more: [[{s.num}]]']
    def did(s): return svg(130, s.pp(new=None))
    def say(s): return f'The shape has {s.h} squares now. / I count on to {s.N}.'
    def cv(s): return ([f'Put {s.h} square tiles in the shape.', f'Add tiles. Count on to {s.N}.', 'Count the new tiles.'], ['Number the shaded squares.', f'Go on numbering to {s.N}.', 'Color the new squares.'])
    def tools(s): return [bars([s.h, '?'], s.N, s.num), dict(k='partwhole', whole=s.N, parts=[s.h, '?'], answer=s.num)]
    def pp(s, H=130, new=False):
        P = Paper(9, 5, (3, 3, 214, H - 6)); q = [(c + 1, r + 1 if max(r for _, r in s.c) < 3 else r) for c, r in s.c]; d = 1 if max(r for _, r in s.c) < 3 else 0; e = [(c + 1, r + d) for c, r in s.extra()]
        return ''.join(P.cell(*x, LB if new is not False else '#CFCFCF') for x in q) + (''.join(P.cell(*x, LO) for x in e) if new else '') + P.lines() + (''.join(P.num(*x, i + 1) for i, x in enumerate(sorted(q, key=lambda x: (x[1], x[0])))) if new is not False else '') + (''.join(P.num(*x, s.h + i + 1, col=OR) for i, x in enumerate(e)) if new else '')
    def art(s, draw): return svg(130, s.pp())
    def key(s): return svg(130, s.pp(new=True))
    def figs(s): return svg(150, s.pp(146)), svg(150, s.pp(118, True) + cap(f'{s.h} + {s.num} = {s.N}', 142, z=18, lit=True))
    def show(s): return f'Make an area of {{r:{s.N} {s.u}}}.'
    def cards(s): return [('Count what is there', f'The shape has {{b:{s.h} squares}} now.', s.pp(140, None)), ('Count on', f'Count on from {{b:{s.h}}} to {{r:{s.N}}}. Shade each new square.', s.pp(140, True)), ('Write how many more', f'{{r:{s.N}}} {M} {{b:{s.h}}} = {{o:{s.num}}}. {{g:✓}}', big2(s.eq, f'= {s.num}'))], f'Do not shade {s.N} new squares. {s.h} are there already.', f'“I have {s.h} squares. I need {s.N}. I shade {s.num} more.”'
class MakeA(Cnt):
    """draw a shape with a given area"""
    title = 'Make the area'
    def __init__(s, n, u='squares'): w = max(3, -(-n // 2) if n < 11 else -(-n // 3)); s.w = w; v = outline({(i % w, i // w) for i in range(n)}); super().__init__(v, u); s.N = n; s.k = ('mk', n); s.rec = False; s.eq = plus(s.r) if len(s.r) > 1 else f'{n} × 1'
    def ok(s): return len(s.r) > 1
    def ask(s, draw): return f'Draw a shape with an area of {s.N} {s.u}. Use whole squares.'
    def full(s, draw): return f'Any shape with {s.N} whole squares joined side to side. Its area is {s.a}.'
    def how(s): return [f'We need [[{s.N}]] squares', f'Draw rows: {s.eq} = [[{s.N}]]', 'Check: the squares touch [[side to side]]']
    def fin(s, a=None): return f'The area is {a or s.a}'
    def say(s): return f'I need {s.N} squares. / I draw rows until I have {s.N}.'
    def tools(s): return [bars(s.r, a=s.num), ex(s.eq)]
    def blank(s): return svg(130, Paper(9, 5).lines())
class Cmp(I):
    """2 shapes on square paper: which one has the greater area?"""
    title = 'Compare 2 areas'; big = True; noun = 'area'
    def __init__(s, v, w, up, u='squares'): s.v, s.w, s.up, s.u = v, w, up, u; s.x, s.y = len(inside(v)), len(inside(w)); s.big_ = 'A' if s.x > s.y else 'B'; s.win = s.big_ if up else 'AB'.replace(s.big_, ''); s.num = '>' if s.x > s.y else '<'; s.a = f'{s.win} has the {s.wd()} area'; s.eq = f'{s.x} ___ {s.y}'; s.k = ('cm', *sorted((s.x, s.y)))
    def wd(s): return 'greater' if s.up else 'smaller'
    def sq(s): return s.eq
    def ok(s): return s.x != s.y and abs(s.x - s.y) < 5 and max(s.x, s.y) < 21
    def ask(s, draw): return f'Which shape has the {s.wd()} area?'
    def fin(s, a=None): return a or s.a
    def full(s, draw): return f'{s.a}. A has {s.x} {s.u}. B has {s.y} {s.u}.'
    def claim(s, a): return a
    def how(s): return [f'Count A: [[{s.x}]] squares', f'Count B: [[{s.y}]] squares', f'Compare: [[{s.win}]] has the {s.wd()} area']
    def did(s): return svg(130, s.two(col='A'))
    def solve(s): return f'Solve it yourself: A has [[{s.x}]] squares, B has [[{s.y}]]'
    def cmp(s, ok): return s.how()[2] + ", not [[" + "AB".replace(s.win, "") + "]]"
    def say(s): return f'A has {s.x} squares. B has {s.y} squares. / I compare {s.x} and {s.y}.'
    def cv(s): return (['Put a counter on each square of A. Count them.', 'Do the same for B.', 'Match the counters 1 to 1.'], ['Number the squares in A.', 'Number the squares in B.', 'Compare the 2 last numbers.'])
    def tools(s): return [dict(k='compare', a=s.x, b=s.y), dict(k='numberline', **{'from': 0}, to=max(s.x, s.y) + 2, step=1, points=[s.x, s.y])]
    def two(s, H=130, col=False):
        g = lambda v: (max(p[0] for p in v), max(p[1] for p in v)); (a, b), (c, d) = g(s.v), g(s.w); C = a + c + 3; R_ = max(b, d) + 1; P = Paper(C, R_, (3, 3, 214, H - 26)); o = ''; L = ''
        for v, dx, n, f in ((s.v, 1, 'A', LB), (s.w, a + 2, 'B', LO)):
            h = g(v)[1]; dy = R_ - h; q = [(x + dx, y + dy - 0) for x, y in v]; on = col is True or col == n; f1, f2 = P.shape(q, f if on else '#E4E4E4'); o += f1; L += f2 + tx(round((P.X(dx) + P.X(dx + g(v)[0])) / 2, 1), round(P.Y(R_) + 18, 1), n, 17)
            if on: L += ''.join(P.num(x + dx, y + dy, i + 1) for i, (x, y) in enumerate(sorted(inside(v), key=lambda p: (p[1], p[0]))))
        return o + P.lines() + L
    def plain(s): return svg(130, s.two())
    def key(s): return svg(130, s.two(col=True))
    def figs(s): return svg(150, s.two(148)), svg(150, s.two(124, True) + cap(f'{s.x} is {"greater" if s.x > s.y else "less"} than {s.y}', 145, z=17, lit=True))
    def show(s): return f'Which area is {{y:{s.wd()}}}?'
    def cards(s): return [('Count A', f'A has {{b:{s.x} squares}}.', s.two(140, 'A')), ('Count B', f'B has {{o:{s.y} squares}}.', s.two(140, 'B')), ('Compare', f'{s.x} is {"greater" if s.x > s.y else "less"} than {s.y}. {{y:{s.a}}}. {{g:✓}}', tx(110, 74, f'{s.x} {"&gt;" if s.x > s.y else "&lt;"} {s.y}', 34) + cap(s.win, 122, z=30, lit=True))], 'Do not look only at how long or how tall it is. Count the squares.', f'“A has {s.x} squares. B has {s.y} squares. {s.a}.”'
    def wrong(s): l = lambda v: max(max(p) for p in v); o = 'AB'.replace(s.win, ''); return (f'{o} has the {s.wd()} area', 'looked at the longer shape, not the squares' if (l(s.v if o == 'A' else s.w) > l(s.v if o == 'B' else s.w)) == s.up else 'did not count the squares')
    def mine(s): return f'A has {{b:{s.x}}}. B has {{o:{s.y}}}. {{y:{s.a}}}.'
    def fix(s): return 'Count, then compare.'
    def fixpic(s): return s.two(140, True)
class CmpDraw(I):
    """draw a shape that is some squares greater or smaller than A"""
    title = 'Compare 2 areas'; big = True; noun = 'area'; small = True
    def __init__(s, v, d, u='squares'): s.v, s.d, s.u = v, d, u; s.x = len(inside(v)); s.num = s.x + d; s.a = f'{s.num} {u}'; s.eq = f'{s.x} {"+" if d > 0 else M} {abs(d)}'; s.k = ('cd', s.x, d)
    def ok(s): return s.d and 3 < s.num < 13 and max(p[0] for p in s.v) < 5 and max(p[1] for p in s.v) < 5
    def ask(s, draw): return f'Draw shape B. Make its area {s_(abs(s.d), "square")} {"greater" if s.d > 0 else "smaller"} than A. What is the area of B?'
    def fin(s, a=None): return f'The area of B is {a or s.a}'
    def claim(s, a): return f'the area of B is {a}'
    def dgiven(s): return s.ask(1).replace(' What is the area of B?', '')
    def how(s): return [f'Count A: [[{s.x}]] squares', f'{"Add" if s.d > 0 else "Subtract"}: {s.eq} = [[{s.num}]]', f'Draw B with [[{s.num}]] squares']
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]] {s.u}'
    def say(s): return f'A has {s.x} squares. / I find {abs(s.d)} {"more" if s.d > 0 else "less"}.'
    cv = Cnt.cv
    def tools(s): return [bars([s.x, s.d], a=s.num) if s.d > 0 else bars([-s.d, '?'], s.x, s.num), ex(s.eq)]
    def pp(s, H=130, new=False):
        P = Paper(11, 5, (3, 3, 214, H - 26)); h = max(p[1] for p in s.v); w = max(p[0] for p in s.v); v = [(x, y + 5 - h) for x, y in s.v]; f1, f2 = P.shape(v, LB if new else '#E4E4E4'); o, L = f1, f2 + tx(P.X(w / 2), P.Y(5) + 18, 'A', 17)
        if new:
            k = 3 if s.num < 10 else 4; q = outline({(i % k + 6, 4 - i // k) for i in range(s.num)}); g1, g2 = P.shape(q, LO); o += g1; L += g2 + tx(P.X(6 + k / 2), P.Y(5) + 18, 'B', 17)
        return o + P.lines() + L
    def art(s, draw): return svg(130, s.pp())
    def key(s): return svg(130, s.pp(new=True))
    def figs(s): return svg(150, s.pp(148)), svg(150, s.pp(124, True) + cap(f'{s.eq} = {s.num}', 145, z=17, lit=True))
    def wrong(s): return f'{abs(s.d)} {s.u}', 'did not count the squares in A' 

# ------------------------------------------------------------------ rows and columns of squares, Grade 2
class Part(I):
    title = 'Rows and columns'; noun = 'total'; big = True; tray = False; drawit = ''
    def __init__(s, R, C, hide=False): s.R, s.C, s.hide = R, C, hide; s.num = R * C; s.a = f'{s.num} squares'; s.eq = plus([C] * R); s.k = ('p', R, C); s.title = 'Some lines are missing' if hide else 'Rows and columns'
    def ok(s): return s.R != s.C or s.R > 2
    def fin(s, a=None): return f'There are {a or s.a}'
    def claim(s, a): return f'there are {a}'
    def dgiven(s): return f'Draw lines to make {s.R} rows and {s.C} columns of squares.'
    def ask(s, draw):
        if draw: return f'{s.dgiven()} How many squares are there?' if not s.hide else f'A tray has {s.R} rows of {s.C} square tiles. Draw all the tiles. How many tiles are there?'
        return 'The first row and the first column are drawn. How many squares fill the rectangle?' if s.hide else 'How many squares are there in all?'
    def how(s): return [f'Make the rows: draw lines to make [[{s.R}]] rows' if s.hide else f'See the rows: [[{s.R}]] rows', f'Make the columns: draw lines to make [[{s.C}]] columns' if s.hide else f'See the columns: [[{s.C}]] columns', f'Count the squares: {", ".join(str(s.C * (i + 1)) for i in range(s.R - 1))}, [[{s.num}]]']
    def did(s): return svg(130, s.g(mode='rows' if s.hide else 'lit'))
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]]'
    def say(s): return f'There are {s.R} rows of {s.C}. / I add {s.C} for each row.'
    def cv(s): return ([f'Take square tiles. Make 1 row of {s.C}.', f'Make {s.R} rows. Leave no gaps.', 'Count all the tiles.'], [f'Draw a rectangle. Draw lines across to make {s.R} rows.', f'Draw lines down to make {s.C} columns.', 'Count the squares row by row.'])
    def tools(s): return [dict(k='array', rows=s.R, cols=s.C), dict(k='equalgroups', groups=s.R, each=s.C, total=s.R * s.C)]
    def g(s, H=130, mode='all', col=None, nums=False, sk=0):
        P = Paper(s.C, s.R, (6, 5, 208 - sk, H - 10)); o = ''.join(P.cell(c, r, col(c, r)) for r in range(s.R) for c in range(s.C)) if col else f'<rect x="{P.X(0)}" y="{P.Y(0)}" width="{s.C * P.s:.1f}" height="{s.R * P.s:.1f}" fill="#fff"/>'
        if mode == 'all': o += P.lines('#222', 1.6)
        if mode == 'some' or s.hide and mode in ('rows', 'cols'): o += f'<path d="M{P.X(0)} {P.Y(1)}H{P.X(s.C)}M{P.X(1)} {P.Y(0)}V{P.Y(s.R)}' + ''.join(f'M{P.X(c)} {P.Y(0)}V{P.Y(1)}' for c in range(1, s.C)) + ''.join(f'M{P.X(0)} {P.Y(r)}H{P.X(1)}' for r in range(1, s.R)) + '" stroke="#222" stroke-width="1.8"/>'
        if mode == 'lit': o += P.lines('#222', 1.6)
        if mode in ('rows', 'lit'): o += f'<path d="' + ''.join(f'M{P.X(0)} {P.Y(r)}H{P.X(s.C)}' for r in range(1, s.R)) + f'" stroke="{RE}" stroke-width="3"/>'
        if mode == 'cols': o += f'<path d="' + ''.join(f'M{P.X(0)} {P.Y(r)}H{P.X(s.C)}' for r in range(1, s.R)) + f'" stroke="#222" stroke-width="1.6"/><path d="' + ''.join(f'M{P.X(c)} {P.Y(0)}V{P.Y(s.R)}' for c in range(1, s.C)) + f'" stroke="{RE}" stroke-width="3"/>'
        o += f'<rect x="{P.X(0)}" y="{P.Y(0)}" width="{s.C * P.s:.1f}" height="{s.R * P.s:.1f}" fill="none" stroke="#222" stroke-width="2.8"/>'
        if nums: o += ''.join(P.num(c, r, r * s.C + c + 1, z=min(20, P.s * .5)) for r in range(s.R) for c in range(s.C))
        if sk: o += ''.join(tx(round(P.X(s.C) + 8, 1), round(P.Y(r) + P.s / 2 + 6, 1), (r + 1) * s.C, 18, RE, 'start') for r in range(s.R))
        return o
    def plain(s): return svg(130, s.g(mode='some' if s.hide else 'all'))
    def blank(s): return svg(130, s.g(mode='none'))
    def key(s): return svg(130, s.g(col=stripes, nums=True))
    def figs(s): return svg(150, s.g(150, 'some' if s.hide else 'none')), svg(150, s.g(120, col=stripes, sk=30) + cap(f'{s.eq} = {s.num}', 143, z=18, lit=True))
    def show(s): return f'{{b:{s.R} rows}} and {{o:{s.C} columns}}'
    def cards(s): return [('Make the rows' if s.hide else 'See the rows', f'Draw lines {{r:across}}. Make {{b:{s.R} equal rows}}.' if s.hide else f'The {{r:red}} lines go across. They make {{b:{s.R} equal rows}}.', s.g(140, 'rows')), ('Make the columns' if s.hide else 'See the columns', f'Draw lines {{r:down}}. Make {{o:{s.C} equal columns}}.' if s.hide else f'The {{r:red}} lines go down. They make {{o:{s.C} equal columns}}.', s.g(140, 'cols')), ('Count the squares', f'Count by {s.C}s: {", ".join(str(s.C * (i + 1)) for i in range(s.R - 1))}, {{y:{s.num}}}. {{g:✓}}', s.g(140, col=stripes, sk=30))], f'Do not add {s.R} and {s.C}. Count the squares in <b>every</b> row.', f'“{s.R} rows of {s.C} make {s.num}. There are {s.num} squares.”'
    def wrong(s): return f'{s.R + s.C} squares', f'added {s.R} and {s.C}'
    def mine(s): return f'{s.eq} = {{y:{s.num}}}.'
    def fix(s): return 'Count every square.'
    def fixpic(s): return s.g(140, col=stripes, nums=True)

# ------------------------------------------------------------------ equal parts of a shape, Grade 3
WAYS = {2: (2, 1), 3: (3, 1), 4: (2, 2), 6: (3, 2), 8: (4, 2)}
class Unit(I):
    """n equal parts, 1 shaded"""
    title = 'Name 1 part'; noun = 'shaded part'; big = True
    def __init__(s, n, sh='rect', k=0): s.n, s.sh, s.j = n, sh, k % n; s.num = f'1/{n}'; s.a = f'1/{n}'; s.eq = f'1 ÷ {n}'; s.k = ('u', n, sh)
    def ok(s): return s.sh != 'square' or s.n in (2, 4, 8)
    def sq(s): return f'What fraction of the area is shaded? 1 of {s.n} equal parts'
    def ask(s, draw): return f'Split the {dict(rect="rectangle", circle="circle", square="square")[s.sh]} into {s.n} equal parts. Shade 1 part. What fraction of the area is shaded?' if draw else 'What fraction of the area is shaded?'
    def fin(s, a=None): return f'{a or s.a} of the area is shaded'
    def claim(s, a): return f'{a} of the area is shaded'
    def did(s): return ''
    def how(s): return ['Check the parts: are they equal? [[Yes]]', f'Count the parts: [[{s.n}]]', f'Count the shaded part: write [[{s.a}]]']
    def say(s): return f'There are {s.n} equal parts. / 1 part is shaded.'
    def cv(s): return (['Take a sheet of paper.', f'Fold it into {s.n} equal parts.', 'Color 1 part.'], [f'Draw the shape. Split it into {s.n} equal parts.', 'Shade 1 part.', f'Write 1 on top and {s.n} at the bottom.'])
    def tools(s): return [dict(k='partition', shape={'rect': 'rectangle'}.get(s.sh, s.sh), parts=s.n, shade=1), dict(k='fractionbar', den=s.n, shaded=1)]
    def pic(s, H=130, split=True, col='#BDBDBD', nums=False):
        cy = H / 2; o = ''
        if s.sh == 'circle':
            r = H / 2 - 6; p = lambda a: (round(110 + r * math.sin(a), 1), round(cy - r * math.cos(a), 1)); o = f'<circle cx="110" cy="{cy}" r="{r}" fill="#fff" stroke="#222" stroke-width="2.4"/>'
            if split:
                for i in range(s.n):
                    a, b = p(2 * math.pi * i / s.n), p(2 * math.pi * (i + 1) / s.n); o += f'<path d="M110 {cy}L{a[0]} {a[1]}A{r} {r} 0 {1 if s.n < 2 else 0} 1 {b[0]} {b[1]}Z" fill="{col if i == s.j else "#fff"}" stroke="#222" stroke-width="2"/>'
                    if nums: m = 2 * math.pi * (i + .5) / s.n; o += tx(round(110 + r * .62 * math.sin(m), 1), round(cy - r * .62 * math.cos(m) + 6, 1), i + 1, 18)
            return o
        W = 190 if s.sh == 'rect' else H - 12; h = 90 if s.sh == 'rect' else H - 12; a, b = WAYS[s.n] if s.sh == 'square' or s.j % 2 == 0 and s.n > 3 else (s.n, 1); x, y = 110 - W / 2, cy - h / 2; o = ''
        if split:
            for i in range(s.n): c, r = i % a, i // a; o += f'<rect x="{x + c * W / a:.1f}" y="{y + r * h / b:.1f}" width="{W / a:.1f}" height="{h / b:.1f}" fill="{col if i == s.j else "#fff"}" stroke="#222" stroke-width="2"/>' + (tx(round(x + (c + .5) * W / a, 1), round(y + (r + .5) * h / b + 7, 1), i + 1, 19) if nums else '')
        return o + f'<rect x="{x}" y="{y}" width="{W}" height="{h}" fill="{"none" if split else "#fff"}" stroke="#222" stroke-width="2.6"/>'
    def plain(s): return svg(130, s.pic())
    def blank(s): return svg(130, s.pic(split=False))
    def key(s): return svg(130, s.pic(col=YE))
    def figs(s): return svg(150, s.pic(150, split=False)), svg(150, '<g transform="translate(-44 0)">' + s.pic(136, col=YE, nums=True) + '</g>' + fr(196, 72, 1, s.n, 28) if s.sh != 'rect' else '<g transform="translate(0 -24)">' + s.pic(136, col=YE, nums=True) + '</g>' + cap(f'1 of {s.n} equal parts', 138, z=18))
    def show(s): return 'What fraction of the area is {y:shaded}?'
    def cards(s): return [('Check the parts', 'Are all the parts {b:equal}? Yes.', s.pic(140, col='#fff')), ('Count the parts', f'There are {{b:{s.n} equal parts}}. This is the bottom number.', s.pic(140, col='#fff', nums=True)), ('Count the shaded part', f'{{y:1 part}} is shaded. The fraction is 1/{s.n}. {{g:✓}}', f'<g transform="translate({-30 if s.sh != "rect" else -14} 0) scale({1 if s.sh != "rect" else .8} 1)">' + s.pic(140, col=YE) + '</g>' + fr(198, 72, 1, s.n, 26))], f'Do not write 1/{s.n - 1}. Count <b>all</b> the parts, also the shaded one.', f'“There are {s.n} equal parts. 1 part is shaded. It is 1 out of {s.n}.”'
class Each(I):
    """a rectangle of squares in n equal parts: how many squares are in each part?"""
    title = 'Split it into equal parts'; noun = 'each part'; big = True
    def __init__(s, R, C, n): s.R, s.C, s.n = R, C, n; s.T = R * C; s.num = s.T // n; s.a = f'{s.num} squares'; s.eq = f'{s.T} ÷ {n}'; s.k = ('ea', s.T, n)
    def ok(s): return s.T % s.n == 0 and s.C % s.n == 0 and s.C >= s.R and s.num > 1 and s.C > s.n
    def ask(s, draw): return f'Split the rectangle into {s.n} equal parts. Find the number of squares in each part.' if draw else f'We split this rectangle into {s.n} equal parts. Find the number of squares in each part.'
    def fin(s, a=None): return f'Each part has {a or s.a}'
    def claim(s, a): return f'each part has {a}'
    def full(s, draw): return f'{s.a}. Each part is 1/{s.n} of the area.'
    def how(s): return [f'Count the squares: [[{s.T}]]', f'Divide: {s.T} ÷ {s.n} = [[{s.num}]]', f'Draw the lines: 1 part is [[1/{s.n}]] of the area']
    def say(s): return f'The rectangle has {s.T} squares. / I share {s.T} into {s.n} equal parts.'
    def cv(s): return ([f'Take {s.T} square tiles.', f'Share them equally into {s.n} groups.', 'Count 1 group.'], [f'Draw {s.R} rows of {s.C} squares.', f'Draw lines to make {s.n} equal parts.', 'Count the squares in 1 part.'])
    def tools(s): return [share(s.T, s.n, s.num), dict(k='array', rows=s.n, cols=s.num) if s.num < 13 else ex(s.eq)]
    def g(s, H=130, on=False, nums=False):
        P = Paper(s.C, s.R, (6, 5, 208, H - 10)); w = s.C // s.n; q = [LB, LO, HH, YE, '#E3D7F3', '#D9D9D9', '#CFEFEF', '#F8CFCA']; o = ''.join(P.cell(c, r, q[c // w] if on else '#fff') for r in range(s.R) for c in range(s.C)) + P.lines('#777', 1.2)
        if on: o += f'<path d="' + ''.join(f'M{P.X(i * w)} {P.Y(0)}V{P.Y(s.R)}' for i in range(1, s.n)) + f'" stroke="{RE}" stroke-width="4"/>'
        if nums: o += ''.join(P.num(c, r, r * w + c + 1) for r in range(s.R) for c in range(w))
        return o + f'<rect x="{P.X(0)}" y="{P.Y(0)}" width="{s.C * P.s:.1f}" height="{s.R * P.s:.1f}" fill="none" stroke="#222" stroke-width="2.6"/>'
    def art(s, draw): return svg(130, s.g())
    def key(s): return svg(130, s.g(on=True))
    def figs(s): return svg(150, s.g(150)), svg(150, s.g(120, True, True) + cap(f'{s.eq} = {s.num}', 143, z=18, lit=True))
    def show(s): return f'Split it into {{y:{s.n} equal parts}}.'
    def cards(s): return [('Count the squares', f'{s.R} rows of {s.C} make {{b:{s.T} squares}}.', s.g(140)), ('Divide', f'Share {{b:{s.T}}} squares into {{r:{s.n}}} equal parts.', big2(s.eq, f'= {s.num}')), ('Draw the lines', f'Each part has {{y:{s.num} squares}}. Each part is 1/{s.n} of the area. {{g:✓}}', s.g(140, True, True))], 'Equal parts must have the <b>same number</b> of squares.', f'“{s.T} shared into {s.n} equal parts is {s.num}. Each part has {s.num} squares.”'
class Eq(I):
    """is each part 1/n of the area? parts = the squares in each part"""
    title = 'Are the parts equal?'; noun = 'part'; big = True
    def __init__(s, R, L): s.R, s.L, s.n = R, L, len(L); s.C = sum(L); s.q = [R * x for x in L]; s.T = sum(s.q); s.ok_ = len(set(L)) == 1; s.k = ('eq', *sorted(s.q)); s.num = s.T // s.n; s.eq = f'{s.T} ÷ {s.n}'
    def g(s, H=130, on=True, col=False):
        P = Paper(s.C, s.R, (6, 5, 208, H - 10)); q = [LB, LO, HH, YE]; x = 0; o = L = ''
        for i, w in enumerate(s.L):
            if on: o += ''.join(P.cell(c, r, q[i] if col else ('#fff', '#D9D9D9')[i % 2]) for r in range(s.R) for c in range(x, x + w)); L += f'<path d="M{P.X(x)} {P.Y(0)}V{P.Y(s.R)}" stroke="#111" stroke-width="3.6"/>'
            if col: L += hl(P.X(x + w / 2) - 14, P.Y(s.R / 2) - 13, 28, 26, '#fff') + tx(P.X(x + w / 2), P.Y(s.R / 2) + 7, s.q[i], 20)
            x += w
        return o + P.lines('#777', 1.2) + L + f'<rect x="{P.X(0)}" y="{P.Y(0)}" width="{s.C * P.s:.1f}" height="{s.R * P.s:.1f}" fill="none" stroke="#222" stroke-width="2.6"/>'
def eqp(s, who, draw=False, done=0):
    """right() for Eq: "each part is 1/3 of the area" """
    c = ', '.join(map(str, s.q)); a = 'Yes' if s.ok_ else 'No'; y = f'{"Both" if s.n == 2 else "All " + str(s.n)} parts have {s.q[0]} squares.' if s.ok_ else 'The parts are not equal.'
    q = f'{who} splits this rectangle into {s.n} parts. {who} says each part is 1/{s.n} of the area. Is {who} right?' if not draw else f'{who} makes {s.n} parts: {lst(s.q)} squares. Draw the parts. {who} says each part is 1/{s.n} of the area. Is {who} right?'
    p = P(q, [f'Count each part: {", ".join(map(str, s.q[:-1]))}, [[{s.q[-1]}]]', f'Compare: equal? [[{a}]]', f'Say why: [[w|{y}]]'], (f'Yes. Each 1/{s.n} of the area has {s.num} squares.' if s.ok_ else f'No. {y} Equal parts have {s.num} squares.'), [share(s.T, s.n, s.num), ex(s.eq)], ('I count the squares in each part. / I check if they are the same.', f'Equal parts have [{s.num} squares]. / {who} is [{"right" if s.ok_ else "not right"}].'), (['Put counters on the squares of each part.', 'Count each part.', 'Compare the numbers.'], ['Write the number of squares in each part.', 'Compare the numbers.', 'Say equal or not equal.']), q=True, done=done)
    p['sum'] = [f'{s.eq} = ?', str(s.num), f'{s.n} equal parts have {s.num} squares each. {who} is {"right" if s.ok_ else "not right"}.']; p['fig'] = [svg(150, s.g(150, not draw)), svg(150, s.g(120, col=True) + cap(f'{c}: {"equal" if s.ok_ else "not equal"}', 143, z=17, lit=True))]
    return art(p, svg(130, s.g(on=not draw)), svg(130, s.g(col=True)), f'{s.num} squares', not draw)
def chE(s):
    c = [('Count each part', f'The parts have {lst(s.q)} squares.', svg(140, s.g(140, col=True))), ('Compare', 'Look at the {y:numbers}. They are not the same.', svg(140, cap(', '.join(map(str, s.q)), 60, z=30) + cap('not equal', 108, RE, 24, True))), ('Say why', f'{{r:The parts are not equal.}} 1/{s.n} needs {s.num} squares in each part.', svg(140, Eq(s.R, [s.C // s.n] * s.n).g(140, col=True)))]
    return chart('Is it right?', f'Omar says each part is 1/{s.n} of the area.', c, f'{s.n} parts are not always <b>equal</b> parts. Count the squares.', f'“The parts are not equal. So they are not all 1 out of {s.n}. Omar is not right.”')

# ------------------------------------------------------------------ shapes made of rectangles
class Comp(I):
    """an L split into A (left or top) and B"""
    title = 'Split it into 2 rectangles'; noun = 'area'; big = True; drawit = ''
    def __init__(s, W, H, a, b, t, u='cm'):
        s.v = ell(W, H, a, b, t); s.W, s.H, s.x, s.y, s.t, s.u = W, H, a, b, t, u; s.L = [int(x) for x in lens(s.v)]; w = W - a; s.w = w
        s.A, s.B = (w, H), (a, H - b); s.pa, s.pb = s.A[0] * s.A[1], s.B[0] * s.B[1]; s.num = s.pa + s.pb; s.a = f'{s.num} {u}²'; s.eq = f'{w} × {H} + {a} × {H - b}'; s.k = ('co', W, H, a, b)
        x = 0 if t in (0, 1) else a; s.ra = (x, 0, w, H); s.rb = ({0: w, 1: w, 2: 0, 3: 0}[t], b if t in (0, 3) else 0, a, H - b)
    def lab(s): return [f'{e} {s.u}' for e in s.L]
    wide = Ell.wide
    def ok(s): return s.wide() and min(s.L) > 1 and poly(s.v, s.lab(), z=15, tight=True) is not None
    def ask(s, draw): return f'{s.dgiven()} Find the area.' if draw else 'Find the area.'
    def dgiven(s): return f'Start at the dot. Go {", ".join(dirs(s.v)[:-1])}, back to the dot. Each square is 1 {s.u}².'
    def how(s): return ['Split the shape: draw 1 line down. Write A and B', f'Find each area: A = {s.A[0]} × {s.A[1]} = [[{s.pa}]], B = {s.B[0]} × {s.B[1]} = [[{s.pb}]]', f'Add: {s.pa} + {s.pb} = [[{s.num}]] {s.u}²']
    def did(s): return s.key()
    def solve(s): return f'Solve it yourself: {s.pa} + {s.pb} = [[{s.num}]] {s.u}²'
    def say(s): return f'A is {s.pa} and B is {s.pb}. / I add the 2 areas.'
    def cv(s): return (['Cut the shape from square paper.', 'Cut it into 2 rectangles.', 'Find each area. Add them.'], ['Draw 1 line to split the shape.', 'Write A and B. Find the sides of each one.', 'Multiply 2 times. Then add.'])
    def tools(s): return [ex(s.eq)] + [bars([s.pa, s.pb], a=s.num)]
    def pc(s, H=126, col=False, z=15, y=2):
        def f(X, Y, k):
            o = ''
            for (x, q, w, h), c, n, n2 in ((s.ra, LB, 'A', s.pa), (s.rb, LO, 'B', s.pb)): o += f'<rect x="{X(x)}" y="{Y(q)}" width="{w * k:.1f}" height="{h * k:.1f}" fill="{c}" stroke="#222" stroke-width="2"/>' + tx(round((X(x) + X(x + w)) / 2, 1), round((Y(q) + Y(q + h)) / 2 + 6, 1), n, 17, BL if n == 'A' else OR)
            return o
        return poly(s.v, s.lab(), z=z, box=(2, y, 216, H), extra=f if col else None)
    def plain(s): return svg(130, s.pc())
    def blank(s): return svg(130, onpaper(s.v, C=s.W + 2, R=s.H + 2, empty=True, start=0))
    def key(s): return svg(130, s.pc(col=True))
    def figs(s): return svg(150, s.pc(144)), svg(150, s.pc(118, True) + cap(f'{s.pa} + {s.pb} = {s.num}', 143, z=18, lit=True))
    def show(s): return f'{s.W} {s.u} long and {s.H} {s.u} tall, with 1 corner missing'
    def cards(s): return [('Split the shape', 'Draw 1 line down. Now there are 2 rectangles: {b:A} and {o:B}.', s.pc(136, True)), ('Find each area', f'{{b:A}}: {s.A[0]} × {s.A[1]} = {{b:{s.pa}}}. {{o:B}}: {s.B[0]} × {s.B[1]} = {{o:{s.pb}}}.', cap(f'A = {s.pa}', 56, BL, 28) + cap(f'B = {s.pb}', 104, OR, 28)), ('Add', f'{{b:{s.pa}}} + {{o:{s.pb}}} = {{y:{s.a}}}. {{g:✓}}', big2(f'{s.pa} + {s.pb}', f'= {s.a}'))], f'Do not multiply {s.W} × {s.H}. A corner is missing.', f'“I split the shape. A is {s.pa}. B is {s.pb}. In all, the area is {s.num} square {"centimeters" if s.u == "cm" else "meters"}.”'
    def wrong(s): return f'{s.W * s.H} {s.u}²', 'forgot that a corner is missing'
    def mine(s): return f'{{b:{s.pa}}} + {{o:{s.pb}}} = {{y:{s.num}}}.'
    def fix(s): return 'Split it into 2 rectangles.'
    def fixpic(s): x, y = s.cor(); return poly(s.v, [None] * 6, box=(8, 6, 204, 128), extra=lambda X, Y, k: f'<rect x="{X(x)}" y="{Y(y)}" width="{s.x * k:.1f}" height="{s.y * k:.1f}" fill="{OO}" stroke="{RE}" stroke-width="2" stroke-dasharray="6 4"/>')
    def cor(s): return {0: (s.w, 0), 1: (s.w, s.H - s.y), 2: (0, s.H - s.y), 3: (0, 0)}[s.t]
class Cut(Comp):
    """the whole rectangle take away the corner"""
    title = 'Whole take away the corner'
    def __init__(s, *a, **k): super().__init__(*a, **k); s.wh, s.ct = s.W * s.H, s.x * s.y; s.eq = f'{s.W} × {s.H} {M} {s.x} × {s.y}'
    def ask(s, draw): return f'{s.dgiven()} Label the sides. Find the area that is left.' if draw else 'A corner is cut out. Find the area.'
    def dgiven(s): return f'A rectangle is {s.W} {s.u} by {s.H} {s.u}. {"An" if s.x in (8, 11) else "A"} {s.x} {s.u} by {s.y} {s.u} corner is cut out. Draw it.'
    def pgiven(s): return 'A corner is cut out.'
    def blank(s): return ''
    def how(s): return [f'Find the whole: {s.W} × {s.H} = [[{s.wh}]]', f'Find the corner: {s.x} × {s.y} = [[{s.ct}]]', f'Take it away: {s.wh} {M} {s.ct} = [[{s.num}]] {s.u}²']
    def did(s): return svg(130, s.pc(col=True))
    def solve(s): return f'Solve it yourself: {s.wh} {M} {s.ct} = [[{s.num}]] {s.u}²'
    def say(s): return f'The whole is {s.wh}. The corner is {s.ct}. / I take the corner away.'
    def cv(s): return (['Cut a rectangle from square paper.', 'Cut out the corner.', 'Take the corner squares away from the whole.'], ['Draw the whole rectangle.', 'Draw the corner. Shade it.', 'Whole take away corner.'])
    def tools(s): return [ex(s.eq), bars([s.ct, '?'], s.wh, s.num)]
    def pc(s, H=126, col=False, z=15, y=2):
        x, q = s.cor(); return poly(s.v, s.lab(), z=z, box=(2, y, 216, H), fill=LB if col else '#fff', extra=(lambda X, Y, k: f'<rect x="{X(x)}" y="{Y(q)}" width="{s.x * k:.1f}" height="{s.y * k:.1f}" fill="none" stroke="{RE}" stroke-width="2" stroke-dasharray="6 4"/>') if col else None)
    def figs(s): return svg(150, s.pc(144)), svg(150, s.pc(118, True) + cap(f'{s.wh} {M} {s.ct} = {s.num}', 143, z=18, lit=True))
    def show(s): return f'{{b:{s.W} {s.u} by {s.H} {s.u}}}, with a {{o:{s.x} {s.u} by {s.y} {s.u}}} corner cut out'
    def cards(s): return [('Find the whole', f'Think of the full rectangle: {s.W} × {s.H} = {{b:{s.wh}}}.', AR(s.W, s.H, s.u).rowsp(130)), ('Find the corner', f'The corner is {s.x} × {s.y} = {{r:{s.ct}}}.', s.fixpic()), ('Take it away', f'{{b:{s.wh}}} {M} {{r:{s.ct}}} = {{y:{s.a}}}. {{g:✓}}', big2(f'{s.wh} {M} {s.ct}', f'= {s.a}'))], 'Do not add the corner. It is cut out.', f'“The whole is {s.wh}. The corner is {s.ct}. {s.wh} take away {s.ct} is {s.num}.”'
    def wrong(s): return f'{s.wh} {s.u}²', 'forgot to take the corner away'
    def mine(s): return f'{{b:{s.wh}}} {M} {{r:{s.ct}}} = {{y:{s.num}}}.'
    def fix(s): return 'Take the corner away.'


# ------------------------------------------------------------------ which lesson has what (triangles and curves: qa_tri.py)
UN = 'square units'
def ar(a, b, us=('cm',), q='square ', K=AR): return lambda r, i: K(r.randint(*a), r.randint(*b), r.choice(us), q)
def cnt(W, H, shape=0, u='squares', one=''):
    """shape = 0: a rectangle, 1: other shapes, 2: both"""
    def f(r, i): return Cnt(R4(r.randint(*W), r.randint(*H)) if shape == 0 or shape == 2 and i % 2 else rl(r, i, (max(4, W[0]), W[1]), (max(4, H[0]), max(5, H[1])), True), u, one)
    return f
def make(u): return lambda r, i: MakeA(r.randint(5, 14), u) if i in (5, 6) else (lambda v: MoreA(v, len(inside(v)) + r.randint(2, 7), u))(small_(r))
def small_(r): return R4(r.randint(2, 5), r.randint(1, 3)) if r.random() < .4 else rl(r, 1, (4, 6), (4, 4)) if r.random() < .6 else whole(r)
def whole(r):
    while True:
        S = blob(r, r.randint(4, 9)); v = outline(S)
        if inside(v) == S: return v
def blob(r, n):
    """n joined squares with no hole"""
    S = {(0, 0)}
    while len(S) < n: c, q = r.choice(sorted(S)); a, b = r.choice(((1, 0), (0, 1), (-1, 0), (0, -1))); S.add((c + a, q + b))
    x, y = min(c for c, _ in S), min(q for _, q in S); return {(c - x, q - y) for c, q in S}
def shp(r, m=(5, 13)):
    for _ in range(999):
        S_ = blob(r, r.randint(*m)); w, h = max(c for c, _ in S_) + 1, max(q for _, q in S_) + 1; v = outline(S_)
        if w <= 5 and h <= 4 and inside(v) == S_ and len(v) < 11: return v
def cmp_(u, up=None): return lambda r, i: CmpDraw(shp(r, (4, 9)), r.choice((-3, -2, 2, 3, 4)), u) if i in (5, 6) else Cmp(shp(r), shp(r), (i % 2 == 0) if up is None else up, u)
def comp(W, H, K, us=('cm',)):
    def f(r, i): d = i in (5, 6); w, h = r.randint(W[0], min(W[1], 10) if d else W[1]), r.randint(H[0], min(H[1], 7) if d else H[1]); return K(w, h, r.randint(2, w - 2), r.randint(2, h - 2), r.randint(0, 2 if d else 3), 'cm' if d else r.choice(us))
    return f
def part(hide=False): return lambda r, i: Part(r.randint(2, 5), r.randint(2, 8), hide)
def unit(r, i): return Unit(r.choice((2, 3, 4, 6, 8)), r.choice(('rect', 'rect', 'circle', 'square')), r.randint(0, 7))
def each(r, i): return Each(r.randint(2, 4), r.randint(4, 12), r.choice((2, 3, 4, 6)))
def same(us=('cm',)): return lambda r, i: Same(r.randint(4, 12), r.randint(2, 8), r.randint(4, 12), r.choice(us))

LIST = {
    'g4-area-of-rectangles': [(ar((4, 12), (2, 9), ('cm', 'm')), S), (ar((4, 12), (2, 9), ('cm', 'm'), K=ASide), S), (ar((4, 12), (3, 9), ('cm', 'm')), RT)],
    'g3-what-is-area': [(cnt((3, 8), (2, 6), 2, UN), S), (make(UN), S), (cnt((3, 8), (2, 6), 2, UN), RT)],
    'g3-count-squares': [(cnt((3, 8), (2, 5), 0), S), (cnt((4, 8), (4, 6), 1), S), (cnt((3, 8), (3, 6), 2), RT)],
    'g3-compare-areas': [(cmp_('squares'), S), (cnt((3, 9), (3, 6), 2, UN), S), (cmp_('squares'), RT)],
    'g5-shapes-same-area': [(cnt((4, 9), (3, 6), 2, 'cm²', 'Each square is 1 cm².'), S), (same(), S), (same(), RT)],
    'g4-area-of-compound-shapes': [(comp((6, 12), (5, 9), Comp, ('cm', 'm')), S), (comp((6, 12), (5, 9), Cut, ('cm', 'm')), S), (comp((6, 12), (5, 9), Comp), RT)],
    'g2-partition-a-rectangle-into-rows-and-columns-of-squares': [(part(), S), (part(True), S), (part(), RT)],
}
def equal(slug, info):
    """partition shapes into equal areas: its third type is "is each part 1/3 of the area?" """
    r = random.Random(slug); o = lesson(slug, [(unit, S), (each, S)], info); used = set(); who = WHO[1:]; r.shuffle(who)
    def g(ok):
        while True:
            n = r.choice((2, 3, 4)); w = r.randint(2, 4); L = [w] * n
            if not ok: L[r.randrange(n)] += 1; j = r.randrange(n); L[j] -= 1
            s = Eq(r.randint(2, 4), L)
            if s.C > 12 or s.ok_ != ok or min(L) < 1 or s.k in used or s.T > 36: continue
            used.add(s.k); return s
    o['types'].append(dict(name='Is it right?', chart=chE(g(False)), finish=[eqp(g(False), who.pop(), done=1), eqp(g(True), who.pop())], own=[eqp(g(True), who.pop()), eqp(g(False), who.pop()), eqp(g(False), who.pop(), True), eqp(g(True), who.pop(), True)])); return o
def lessons(): I_ = index(); return {**{s: lesson(s, L, I_[s]) for s, L in LIST.items()}, **{s: equal(s, I_[s]) for s in ('g3-partition-shapes-into-equal-areas',)}}
