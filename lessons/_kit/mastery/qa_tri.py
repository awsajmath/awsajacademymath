"""Mastery Practice: triangles, parallelograms, curved shapes and sides that are fractions, Grades 4 and 5 (6 lessons)."""
import random, math
from fractions import Fraction as F
from qa_kit import *
from qa_draw import *
from qa_perim import ex, geo, big2, S, RT
from qa_area import bars, share, tab, dv, times, stripes

def rang(X, Y, x, y, k, dx=1, dy=-1): q = 9; a, b = X(x), Y(y); return f'<path d="M{a + dx * q:.1f} {b}v{dy * q}h{-dx * q}" fill="none" stroke="#222" stroke-width="1.6"/>'
# ------------------------------------------------------------------ base × height ÷ 2
class Tri(I):
    """x = how far the top corner is from the left end of the base; x = 0: a right triangle"""
    title = 'Base × height ÷ 2'; noun = 'area'; big = True; drawit = 'Draw it.'; q = 'triangle'
    def __init__(s, b, h, x, u='cm', un='square cm'):
        s.b, s.h, s.x, s.u, s.un = b, h, x, u, un.replace('cm', u); s.r2 = b * h; s.num = s.r2 // 2; s.a = f'{s.num} {s.un}'; s.eq = f'{b} × {h} ÷ 2'; s.k = ('t', b, h); s.v = [(x, 0), (b, h), (0, h)] if x < b else [(b, 0), (b, h), (0, h)]
    def ok(s): return s.r2 % 2 == 0 and s.b != s.h and s.b < 3.2 * s.h and s.h < 1.7 * s.b
    def rt(s): return s.x in (0, s.b)
    def given(s): return f'A {"right " if s.rt() else ""}triangle has a base of {s.b} {s.u} and a height of {s.h} {s.u}.'
    def ask(s, draw): return f'{s.given()} Draw it. Find the area.' if draw else 'Find the area of the triangle.'
    def pg(s): return s.b <= 12 and s.h <= 10
    def blank(s): return svg(130, Paper(max(s.b + 2, 10), max(s.h + 1, 6)).lines()) if s.pg() else ''
    def how(s): return [f'Find base and height: {s.b} and [[{s.h}]]', f'Draw the rectangle: {s.b} × {s.h} = [[{s.r2}]]', f'Take half: {s.r2} ÷ 2 = [[{s.num} {s.un}]]']
    def did(s): return svg(130, s.pc(col=True))
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]] {s.un}'
    def say(s): return f'The rectangle around the triangle is {s.r2}. / The triangle is half of it.'
    def cv(s): return (['Cut a rectangle from paper.', 'Draw the triangle in it. Cut it out.', 'The pieces that are left cover the triangle.'], ['Draw the rectangle around the triangle.', f'Find its area: {s.b} × {s.h}.', 'Take half.'])
    def tools(s): return [ex(s.eq), share(s.r2, 2, s.num)] + ([geo(s.v, 'area', s.u)] if max(s.b, s.h) < 5 else [])
    def pc(s, box=(2, 2, 216, 126), col=False, rectg=False, z=16):
        def f(X, Y, k):
            o = f'<path d="M{X(0)} {Y(s.h)}H{X(0)}V{Y(0)}H{X(s.b)}V{Y(s.h)}" fill="none" stroke="{RE}" stroke-width="2" stroke-dasharray="6 4"/>' if rectg else ''
            if not s.rt() and not rectg: o += f'<path d="M{X(s.x)} {Y(0)}V{Y(s.h)}" stroke="{OR if col else "#222"}" stroke-width="{3 if col else 1.8}" stroke-dasharray="6 4"/>' + rang(X, Y, s.x, s.h, k, 1 if s.x < s.b * .7 else -1)
            elif not rectg: o += rang(X, Y, s.x, s.h, k, 1 if s.x == 0 else -1)
            t = f'{s.h} {s.u}'; c = OR if col else '#111'
            if s.rt(): o += tx(X(s.x) - 6 if s.x == 0 else X(s.x) + 6, Y(s.h / 2) + 6, t, z, c, 'end' if s.x == 0 else 'start')
            else: X0 = X(0) - 9; o += f'<path d="M{X0} {Y(0)}V{Y(s.h)}M{X0 - 4} {Y(0)}h8M{X0 - 4} {Y(s.h)}h8" stroke="{c}" stroke-width="1.6" fill="none"/>' + tx(X0 - 6, Y(s.h / 2) + 6, t, z, c, 'end')
            if col: o += f'<path d="M{X(0)} {Y(s.h)}H{X(s.b)}" stroke="{BL}" stroke-width="4.5"/>'
            return o + tx(X(s.b / 2), Y(s.h) + z + 4, f'{s.b} {s.u}', z, BL if col else '#111')
        w = tw(f'{s.h} {s.u}', z) + 26; x, y, W, H = box; L = s.x != s.b or not s.rt()
        return poly(s.v, [None] * 3, box=(x + (w if L else 0) - (0 if L else 0), y, W - w, H - z - 8), fill=LB if col else '#fff', extra=f)
    def plain(s): return svg(130, s.pc())
    def key(s): return svg(130, s.pc(col=True))
    def figs(s): return svg(150, s.pc((2, 4, 216, 142))), svg(150, s.pc((2, 2, 216, 116), True, True) + cap(f'{s.r2} ÷ 2 = {s.num}', 143, z=18, lit=True))
    def show(s): return f'base {{b:{s.b} {s.u}}}, height {{o:{s.h} {s.u}}}'
    def cards(s): return [('Find base and height', f'The base is {{b:{s.b}}}. The height is {{o:{s.h}}}. They make a square corner.', s.pc((2, 2, 216, 134), True)), ('Draw the rectangle', f'{{b:{s.b}}} × {{o:{s.h}}} = {{r:{s.r2}}}. This is the {{r:rectangle}} around it.', s.pc((2, 2, 216, 134), True, True)), ('Take half', f'The triangle is half. {{r:{s.r2}}} ÷ 2 = {{y:{s.num}}}. {{g:✓}}', big2(f'{s.r2} ÷ 2', f'= {s.num}') + cap(s.un, 134, z=17))], f'Do not stop at {s.r2}. That is the area of the <b>rectangle</b>.', f'“The rectangle is {s.r2}. Half of {s.r2} is {s.num}. The triangle has an area of {s.a}.”'
    def wrong(s): return f'{s.r2} {s.un}', 'did not take half'
    def mine(s): return f'{{b:{s.b}}} × {{o:{s.h}}} = {s.r2}. {s.r2} ÷ 2 = {{y:{s.num}}}.'
    def fix(s): return f'{s.r2} is the rectangle.'
    def fixpic(s): return s.pc((2, 2, 216, 134), True, True)
class TriMiss(I):
    """the area and the base are given"""
    title = 'Find the height'; noun = 'height'; drawit = 'Draw it.'; big = True
    def __init__(s, b, h, x, u='cm', un='square cm', para=False): s.t = Tri(b, h, x, u, un); s.b, s.h, s.u, s.un, s.para = b, h, u, s.t.un, para; s.A = s.t.num; s.num = h; s.a = f'{h} {u}'; s.eq = f'{s.A} × 2 ÷ {b}'; s.k = ('t', b, h)
    def ok(s): return s.t.ok() and s.h % 2 == 0 and s.h > 2
    def given(s): return f'A {"right " if s.t.rt() else ""}triangle has an area of {s.A} {s.un}. Its base is {s.b} {s.u}.'
    def pgiven(s): return f'The area is {s.A} {s.un}.'
    def ask(s, draw): return f'{s.given()} Draw it. Find the height.' if draw else f'The area is {s.A} {s.un}. Find the height.'
    def how(s): return [f'Double the area: {s.A} × 2 = [[{s.A * 2}]]', f'Divide by the base: {s.A * 2} ÷ {s.b} = [[{s.h}]]', f'Check: {s.b} × [[{s.h}]] ÷ 2 = {s.A}. Height: [[{s.a}]]']
    def did(s): return svg(130, s.pc(True, rectg=True))
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.h}]] {s.u}'
    def say(s): return f'The rectangle is 2 triangles: {s.A * 2}. / I divide {s.A * 2} by the base.'
    def cv(s): return (['Take 2 triangles that are the same.', 'Put them together to make a rectangle.', 'Find the side of the rectangle.'], ['Draw the triangle and the rectangle around it.', f'Write {s.A * 2} in the rectangle.', f'Think: {s.b} × ? = {s.A * 2}.'])
    def tools(s): return [ex(s.eq), share(s.A * 2, s.b, s.h)]
    def pc(s, col=False, q=True, **k): o = s.t.pc(col=col, **k); return o.replace(f'>{s.h} {s.u}<', '>?<') if q else o
    def blank(s): return s.t.blank()
    def plain(s): return svg(130, s.pc())
    def key(s): return svg(130, s.pc(True, False))
    def figs(s): return svg(150, s.pc(True, box=(2, 4, 216, 142))), svg(150, s.pc(True, False, box=(2, 2, 216, 116), rectg=True) + cap(f'{s.A * 2} ÷ {s.b} = {s.h}', 143, z=18, lit=True))
    def show(s): return f'area {{r:{s.A} {s.un}}}, base {{b:{s.b} {s.u}}}'
    def cards(s): B = (2, 2, 216, 134); return [('Double the area', f'2 triangles make the rectangle. {{r:{s.A}}} × 2 = {{r:{s.A * 2}}}.', s.pc(True, box=B, rectg=True)), ('Divide by the base', f'{{b:{s.b}}} × {{y:?}} = {{r:{s.A * 2}}}. Divide.', big2(f'{s.A * 2} ÷ {s.b}', f'= {s.h}')), ('Check', f'{{b:{s.b}}} × {{y:{s.h}}} ÷ 2 = {s.A}. The height is {{y:{s.a}}}. {{g:✓}}', s.pc(True, False, box=B))], 'Double the area <b>first</b>. Then divide.', f'“Double {s.A} is {s.A * 2}. {s.A * 2} divided by {s.b} is {s.h}. The height is {s.a}.”'
    def wrong(s): return f'{s.h // 2} {s.u}', 'did not double the area'
    def mine(s): return f'{{r:{s.A}}} × 2 = {s.A * 2}. {s.A * 2} ÷ {{b:{s.b}}} = {{y:{s.h}}}.'
    def fix(s): return 'Double it first.'
    def fixpic(s): return s.pc(True, False, box=(2, 2, 216, 134), rectg=True)

# ------------------------------------------------------------------ a parallelogram
class Para(I):
    """d = how far it leans; sl = the slanted side when it is a whole number"""
    title = 'Base × height'; noun = 'area'; big = True; drawit = 'Draw it.'
    def __init__(s, b, h, d, u='cm'): s.b, s.h, s.d, s.u = b, h, d, u; s.un = f'{u}²'; s.num = b * h; s.a = f'{s.num} {s.un}'; s.eq = f'{b} × {h}'; s.k = ('p', b, h); s.v = [(d, 0), (d + b, 0), (b, h), (0, h)]; q = math.isqrt(h * h + d * d); s.sl = q if q * q == h * h + d * d else 0
    def ok(s): return s.b != s.h and s.d < s.b and s.b + s.d < 3 * s.h and s.h < 1.6 * s.b and (s.b - s.d / 2) * 66 / s.h > 9.2 * len(f'{s.h} {s.u}') + 10    # the height label fits inside
    def given(s): return f'A parallelogram has a base of {s.b} {s.u} and a height of {s.h} {s.u}.'
    def ask(s, draw): return f'{s.given()} Draw it. Find the area.' if draw else 'Find the area of the parallelogram.'
    def pg(s): return s.b + 2 < 11 and s.h < 9
    def blank(s): return svg(130, Paper(13, 8).lines())
    def how(s): return [f'Find base and height: {s.b} and [[{s.h}]]', 'See the rectangle: move the triangle', f'Multiply: {s.eq} = [[{s.num} {s.un}]]']
    def did(s): return svg(130, s.pc(col=True))
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]] {s.un}'
    def say(s): return f'The base is {s.b} and the height is {s.h}. / I multiply base by height.'
    def cv(s): return (['Cut a parallelogram from paper.', 'Cut along the height. Slide the triangle to the other end.', 'Now it is a rectangle.'], ['Draw the height. It makes a square corner with the base.', 'Move the triangle to the other side.', f'Multiply {s.eq}.'])
    def tools(s): return times(s.b, s.h) + [ex(s.eq)]
    def pc(s, box=(2, 2, 216, 126), col=False, move=False, q='', z=16):
        def f(X, Y, k):
            c = OR if col else '#111'; o = ''
            if move: o += f'<path d="M{X(0)} {Y(s.h)}L{X(s.d)} {Y(0)}V{Y(s.h)}Z" fill="{OO}" stroke="{RE}" stroke-width="2" stroke-dasharray="5 4"/><path d="M{X(s.b)} {Y(s.h)}L{X(s.b + s.d)} {Y(0)}V{Y(s.h)}Z" fill="{OO}" stroke="{RE}" stroke-width="2"/>' + arr(X(s.d / 2) + 4, Y(s.h) + 12, X(s.b + s.d / 2), Y(s.h) + 12)
            o += f'<path d="M{X(s.d)} {Y(0)}V{Y(s.h)}" stroke="{c}" stroke-width="{3 if col else 1.8}" stroke-dasharray="6 4"/>' + rang(X, Y, s.d, s.h, k) + tx(X(s.d) + 7, Y(s.h / 2) + 6, q if q and s.kind == 'h' else f'{s.h} {s.u}', z, c, 'start')
            if not move:
                if col: o += f'<path d="M{X(0)} {Y(s.h)}H{X(s.b)}" stroke="{BL}" stroke-width="4.5"/>'
                o += tx(X(s.b / 2), Y(s.h) + z + 4, q if q and s.kind == 'b' else f'{s.b} {s.u}', z, BL if col else '#111')
            if s.sl and not move: o += tx(X(s.b + s.d / 2) + 9, Y(s.h / 2) + 10, f'{s.sl} {s.u}', z, '#111', 'start')
            return o
        x, y, W, H = box; r = tw(f'{s.sl} {s.u}', z) - s.d * 0 if s.sl else 0; return poly(s.v, [None] * 4, box=(x, y, W - max(0, r - 6), H - z - 8), fill=LB if col else '#fff', extra=f)
    kind = ''
    def plain(s): return svg(130, s.pc())
    def key(s): return svg(130, s.pc(col=True))
    def figs(s): return svg(150, s.pc((2, 4, 216, 142))), svg(150, s.pc((2, 2, 216, 116), True) + cap(f'{s.eq} = {s.num}', 143, z=18, lit=True))
    def show(s): return f'base {{b:{s.b} {s.u}}}, height {{o:{s.h} {s.u}}}'
    def cards(s): B = (2, 2, 216, 134); return [('Find base and height', f'The base is {{b:{s.b}}}. The height is {{o:{s.h}}}. They make a square corner.', s.pc(B, True)), ('See the rectangle', f'Move the {{r:triangle}} to the other end. Now it is a rectangle.', s.pc(B, True, True)), ('Multiply', f'{{b:{s.b}}} × {{o:{s.h}}} = {{y:{s.a}}}. {{g:✓}}', big2(s.eq, f'= {s.a}'))], 'Do not use the <b>slanted</b> side. Use the height.', f'“The base is {s.b}. The height is {s.h}. {s.b} times {s.h} is {s.num}.”'
    def wrong(s): return (f'{s.b * s.sl} {s.un}', 'used the slanted side') if s.sl else (f'{s.b + s.h} {s.un}', 'added the base and the height')
    def mine(s): return f'{{b:{s.b}}} × {{o:{s.h}}} = {{y:{s.num}}}.'
    def fix(s): return 'Multiply base and height.'
    def fixpic(s): return s.pc((2, 2, 216, 134), True)
class ParaMiss(Para):
    title = 'Find the base or the height'
    def __init__(s, b, h, d, kind, u='cm'): super().__init__(b, h, d, u); s.kind = kind; s.A = s.num; s.kn = b if kind == 'h' else h; s.num = h if kind == 'h' else b; s.a = f'{s.num} {u}'; s.eq = f'{s.A} ÷ {s.kn}'; s.noun = 'height' if kind == 'h' else 'base'; s.sl = 0; s.kw = 'base' if kind == 'h' else 'height'
    def given(s): return f'A parallelogram has an area of {s.A} {s.un}. The {s.kw} is {s.kn} {s.u}.'
    def ask(s, draw): return f'{s.given()} Draw it. Find the {s.noun}.' if draw else f'The area is {s.A} {s.un}. Find the {s.noun}.'
    def how(s): return [f'Write what we know: {s.kn} × ? = [[{s.A}]]', f'Divide: {s.A} ÷ {s.kn} = [[{s.num}]]', f'Check: {s.kn} × [[{s.num}]] = {s.A}. {s.noun.capitalize()}: [[{s.a}]]']
    def did(s): return I.did(s)
    def say(s): return f'Base times height is {s.A}. / I divide {s.A} by the {s.kw}.'
    def tools(s): return ([tab(s.num, s.kn)] if max(s.num, s.kn) < 13 else []) + [dv(s.A, s.kn, s.num), ex(s.eq)]
    def plain(s): return svg(130, s.pc(q='?'))
    def figs(s): return svg(150, s.pc((2, 4, 216, 142), True, q='?')), svg(150, s.pc((2, 2, 216, 116), True) + cap(f'{s.eq} = {s.num}', 143, z=18, lit=True))
    def show(s): return f'area {{r:{s.A} {s.un}}}, {s.kw} {{b:{s.kn} {s.u}}}'
    def cards(s): B = (2, 2, 216, 134); return [('Write what we know', f'{{b:{s.kn}}} × {{y:?}} = {{r:{s.A}}}.', s.pc(B, True, q='?')), ('Divide', f'{{r:{s.A}}} ÷ {{b:{s.kn}}} = {{y:{s.num}}}.', big2(s.eq, f'= {s.num}')), ('Check', f'{s.b} × {s.h} = {s.A}. The {s.noun} is {{y:{s.a}}}. {{g:✓}}', s.pc(B, True))], f'Do not take away {s.kn}. Base <b>times</b> height is the area.', f'“{s.A} divided by {s.kn} is {s.num}. The {s.noun} is {s.a}.”'

# ------------------------------------------------------------------ whole squares and half squares
class Half(I):
    """a shape with corners on the paper and only straight or corner-to-corner lines"""
    title = 'Whole squares and half squares'; noun = 'area'; big = True; drawit = 'Draw it.'
    def __init__(s, v, u='square cm', words=''):
        s.v, s.u, s.words = v, u, words; W, H = max(p[0] for p in v), max(p[1] for p in v); s.f, s.hf = [], []
        for r in range(H):
            for c in range(W):
                n = sum(pin(v, c + a, r + b) for a, b in ((.5, .2), (.8, .5), (.5, .8), (.2, .5)))
                if n == 4: s.f.append((c, r))
                elif n == 2: s.hf.append((c, r))
        s.x, s.y = len(s.f), len(s.hf); s.num = s.x + s.y // 2; s.a = f'{s.num} {u}'; s.eq = f'{s.x} + {s.y // 2}'; s.k = ('h', s.x, s.y)
    def ok(s): return s.y % 2 == 0 and s.y > 0 and s.x > 0
    def ask(s, draw): return f'{s.words} Count the squares. Find the area.' if draw else 'Each square is 1 ' + s.u + '. Find the area.'
    def dgiven(s): return s.words
    def how(s): return [f'Count whole squares: [[{s.x}]]', f'Count half squares: {s.y} halves make [[{s.y // 2}]]', f'Add: {s.eq} = [[{s.num}]] {s.u}']
    def solve(s): return f'Solve it yourself: {s.x} + {s.y // 2} = [[{s.num}]] {s.u}'
    def say(s): return f'There are {s.x} whole squares and {s.y} half squares. / 2 halves make 1 whole.'
    def cv(s): return (['Cut the shape from square paper.', 'Cut off the half squares.', 'Put 2 halves together to make 1 whole.'], ['Number the whole squares.', 'Mark each half square with a dot.', 'Join the halves in pairs.'])
    def tools(s): return [ex(f'{s.x} + {s.y} ÷ 2'), bars([s.x, s.y // 2], a=s.num)]
    def did(s): return svg(130, s.pp(nums=True))
    def pp(s, H=130, col=False, nums=False, empty=False, dots=False):
        W = max(p[0] for p in s.v); h = max(p[1] for p in s.v); P = Paper(max(W + 2, 8), max(h + 2, 5), (3, 3, 214, H - 6)); v = [(a + 1, b + 1) for a, b in s.v]
        if empty: return P.lines()
        a, b = P.shape(v, LO if col else '#E4E4E4'); o = a + (''.join(P.cell(c + 1, r + 1, LB) for c, r in s.f) if col else '') + P.lines() + b
        if nums: o += ''.join(P.num(c + 1, r + 1, i + 1) for i, (c, r) in enumerate(s.f))
        return o
    def plain(s): return svg(130, s.pp())
    def blank(s): return svg(130, s.pp(empty=True))
    def key(s): return svg(130, s.pp(col=True, nums=True))
    def figs(s): return svg(150, s.pp(150)), svg(150, s.pp(120, True, True) + cap(f'{s.x} + {s.y // 2} = {s.num}', 143, z=18, lit=True))
    def show(s): return 'Count {b:whole squares} and {o:half squares}.'
    def cards(s): return [('Count whole squares', f'There are {{b:{s.x} whole squares}}.', s.pp(140, True, True)), ('Count half squares', f'There are {{o:{s.y} half squares}}. 2 halves make 1 whole: {{o:{s.y}}} ÷ 2 = {{o:{s.y // 2}}}.', '<g transform="translate(0 8)">' + halves() + '</g>'), ('Add', f'{{b:{s.x}}} + {{o:{s.y // 2}}} = {{y:{s.a}}}. {{g:✓}}', big2(s.eq, f'= {s.num}') + cap(s.u, 134, z=17))], 'A half square is <b>not</b> 1 whole square.', f'“{s.x} whole squares and {s.y} half squares. {s.y} halves make {s.y // 2}. The area is {s.a}.”'
    def wrong(s): return f'{s.x + s.y} {s.u}', 'counted the half squares as whole squares'
    def mine(s): return f'{{b:{s.x}}} + {{o:{s.y // 2}}} = {{y:{s.num}}}.'
    def fix(s): return '2 halves make 1 whole.'
    def fixpic(s): return '<g transform="translate(0 8)">' + halves() + '</g>'
def halves():
    q = 46; f = lambda x, a: f'<rect x="{x}" y="40" width="{q}" height="{q}" fill="#fff" stroke="#777" stroke-width="1.2"/><path d="{a}" fill="{LO}" stroke="#222" stroke-width="2"/>'
    return f(8, f'M8 86H54L54 40Z') + tx(68, 70, '+', 24) + f(82, 'M82 86V40H128Z') + tx(142, 70, '=', 24) + f'<rect x="158" y="40" width="{q}" height="{q}" fill="{LO}" stroke="#222" stroke-width="2"/><path d="M158 86L204 40" stroke="#777" stroke-width="1.4" stroke-dasharray="4 3"/>' + tx(31, 108, 'half', 15) + tx(105, 108, 'half', 15) + tx(181, 108, '1 whole', 15)
def pin(v, x, y):
    c = False
    for i in range(len(v)):
        (a, b), (d, e) = v[i], v[i - 1]
        if (b > y) != (e > y) and x < (d - a) * (y - b) / (e - b) + a: c = not c
    return c
class HalfRect(Tri):
    """a triangle on square paper that is half of its rectangle"""
    title = 'Half of the rectangle'
    def ask(s, draw): return f'{s.given()} Draw it on the squares. Find the area.' if draw else 'Each square is 1 square cm. Find the area of the triangle.'
    def pgiven(s): return 'Each square is 1 square cm.'
    def how(s): return ['Draw the rectangle around the triangle', f'Count its squares: {s.h} rows of {s.b} = [[{s.r2}]]', f'Take half: {s.r2} ÷ 2 = [[{s.num} {s.un}]]']
    def did(s): return svg(130, s.pp(col='r'))
    def pp(s, H=130, col=False):
        P = Paper(max(s.b + 2, 8), max(s.h + 2, 5), (3, 3, 214, H - 6)); a, b = P.shape([(x + 1, y + 1) for x, y in s.v], LB if col is True else '#E4E4E4'); return a + P.lines() + b + (f'<rect x="{P.X(1)}" y="{P.Y(1)}" width="{s.b * P.s:.1f}" height="{s.h * P.s:.1f}" fill="none" stroke="{RE}" stroke-width="2.6" stroke-dasharray="6 4"/>' if col else '')
    def plain(s): return svg(130, s.pp())
    def blank(s): return svg(130, Paper(max(s.b + 2, 8), max(s.h + 2, 5)).lines())
    def key(s): return svg(130, s.pp(col=True))
    def figs(s): return svg(150, s.pp(150)), svg(150, s.pp(120, True) + cap(f'{s.r2} ÷ 2 = {s.num}', 143, z=18, lit=True))
    def show(s): return 'Each square is {y:1 square cm}.'
    def cards(s): return [('Draw the rectangle', 'Draw a {r:rectangle} around the triangle.', s.pp(140, True)), ('Count its squares', f'{s.h} rows of {s.b} squares: {s.h} × {s.b} = {{r:{s.r2}}}.', big2(f'{s.h} × {s.b}', f'= {s.r2}')), ('Take half', f'The triangle is half. {{r:{s.r2}}} ÷ 2 = {{y:{s.num}}}. {{g:✓}}', big2(f'{s.r2} ÷ 2', f'= {s.num}') + cap(s.un, 134, z=17))], f'Do not stop at {s.r2}. That is the area of the <b>rectangle</b>.', f'“The rectangle has {s.r2} squares. The triangle is half: {s.num}. The area is {s.a}.”'
    def fixpic(s): return s.pp(140, True)

# ------------------------------------------------------------------ about how big is a curved shape?
class Est(I):
    """a closed curve on square paper; part squares count as about half"""
    title = 'Estimate the area'; noun = 'area'; big = True; drawit = ''
    def __init__(s, C, R, f, n, ph, make=0):
        s.C, s.R = C, R; a, b = C / 2, R / 2; pts = []
        for i in range(72):
            t = 2 * math.pi * i / 72; q = 1 + f * math.cos(n * t + ph); pts.append((q * math.cos(t), q * math.sin(t)))
        w = max(abs(x) for x, _ in pts); h = max(abs(y) for _, y in pts); s.v = [(a + x / w * (a - .12), b + y / h * (b - .12)) for x, y in pts]; s.fl, s.pt = [], []
        G = [[0] * C for _ in range(R)]
        for j in range(R * 8):                              # 8 lines in each row of squares, 8 places in each square
            y = (j + .5) / 8; q = sorted((d - a) * (y - b) / (e - b) + a for (a, b), (d, e) in zip(s.v, s.v[1:] + s.v[:1]) if (b > y) != (e > y))
            for i in range(C * 8):
                if sum(z < (i + .5) / 8 for z in q) % 2: G[j // 8][i // 8] += 1
        for r in range(R):
            for c in range(C):
                k = G[r][c] / 64
                if k == 1: s.fl.append((c, r))
                elif .06 < k < .94: s.pt.append((c, r))
                elif k: s.bad = True                             # too close to call by eye
        s.x, s.y = len(s.fl), len(s.pt); s.num = s.x + s.y // 2; s.real = abs(area2(s.v)) / 2; s.a = f'{s.num} cm²'; s.eq = f'{s.x} + {s.y // 2}'; s.make = make; s.k = ('e', s.x, s.y) if not make else ('em', s.num)
    bad = False
    def ok(s): return not s.bad and s.y % 2 == 0 and s.x > 1 and abs(s.real - s.x - s.y // 2) < 1.4
    def full(s, draw): return f'About {s.a}. {s.num - 2} to {s.num + 2} cm² is a good estimate.' if not draw else f'For example: {s.x} whole squares and {s.y} part squares.'
    def ask(s, draw): return f'Draw a curved shape with an area of about {s.a}. Count the whole squares and the part squares to check.' if draw else 'Each square is 1 cm². Estimate the area.'
    def fin(s, a=None): return f'The area is about {a or s.a}'
    def claim(s, a): return f'the area is about {a}'
    def pgiven(s): return 'Each square is 1 cm².'
    def dgiven(s): return f'Draw a curved shape with {s.x} whole squares and {s.y} part squares.'
    def how(s): return [f'Count whole squares: [[{s.x}]]', f'Count part squares: half of {s.y} is [[{s.y // 2}]]', f'Add: {s.eq} = about [[{s.num}]] cm²']
    def solve(s): return f'Solve it yourself: {s.x} + half of {s.y} = [[{s.num}]] cm²'
    def say(s): return f'I count {s.x} whole squares and {s.y} part squares. / 2 part squares make about 1 whole.'
    def cv(s): return (['Put 1 counter on each whole square.', 'Use a new color for the part squares.', 'Take away half of the new counters. Count what is left.'], ['Number the whole squares.', 'Put a dot in each part square.', 'Count 2 dots as 1.'])
    def tools(s): return [ex(f'{s.x} + {s.y} ÷ 2'), dict(k='partwhole', whole='?', parts=[s.x, s.y // 2], answer=s.num)]
    def did(s): return svg(130, s.pp(pts=True))
    def pp(s, H=130, col=False, pts=False, empty=False):
        P = Paper(s.C + 2, s.R + 2, (3, 3, 214, H - 6)); q = f'<polygon points="{P.pts([(a + 1, b + 1) for a, b in s.v])}"'
        if empty: return P.lines()
        o = (''.join(P.cell(c + 1, r + 1, LB) for c, r in s.fl) + ''.join(P.cell(c + 1, r + 1, LO) for c, r in s.pt)) if col else q + ' fill="#E4E4E4"/>'
        return o + P.lines() + q + ' fill="none" stroke="#111" stroke-width="2.8" stroke-linejoin="round"/>' + (''.join(P.num(c + 1, r + 1, i + 1) for i, (c, r) in enumerate(s.fl)) if pts else '')
    def plain(s): return svg(130, s.pp())
    def blank(s): return svg(130, Paper(9, 6).lines())
    def key(s): return svg(112, s.pp(112, col=True, pts=True))
    def figs(s): return svg(150, s.pp(150)), svg(150, s.pp(120, True, True) + cap(f'{s.eq} = {s.num}', 143, z=18, lit=True))
    def show(s): return 'Each square is {y:1 cm²}.'
    def cards(s): return [('Count whole squares', f'There are {{b:{s.x} whole squares}} inside.', s.pp(140, True, True)), ('Count part squares', f'There are {{o:{s.y} part squares}}. 2 parts make about 1 whole. Half of {s.y} is {{o:{s.y // 2}}}.', big2(f'{s.y} ÷ 2', f'= {s.y // 2}')), ('Add', f'{{b:{s.x}}} + {{o:{s.y // 2}}} = about {{y:{s.a}}}. {{g:✓}}', big2(s.eq, f'= {s.num}') + cap('about', 134, z=17))], 'Do not count each part square as 1. That is too many.', f'“{s.x} whole squares. {s.y} parts make about {s.y // 2}. The area is about {s.num} square centimeters.”'
    def wrong(s): return f'{s.x + s.y} cm²', 'counted each part square as 1'
    def mine(s): return f'{{b:{s.x}}} + {{o:{s.y // 2}}} = {{y:{s.num}}}.'
    def fix(s): return '2 parts make about 1.'
    def fixpic(s): return s.pp(140, True, True)
class EstM(Est):
    """1 square on a map is 100 m²"""
    title = 'Estimate on a map'; U = 100
    def __init__(s, *a): super().__init__(*a); s.n = s.num; s.num = s.n * 100; s.a = f'{s.num:,} m²'; s.k = ('e', s.x, s.y); s.eq = f'{s.n} × 100'
    def full(s, draw): return f'About {s.a}.'
    def ask(s, draw): return f'Draw a lake that covers about {s.n} squares on this map. Each square is 100 m². Estimate the area of the lake.' if draw else 'This is a lake on a map. Each square is 100 m². Estimate the area of the lake.'
    def fin(s, a=None): return f'The lake is about {a or s.a}'
    def how(s): return [f'Count whole squares: [[{s.x}]]', f'Add half of the parts: {s.x} + [[{s.y // 2}]] = [[{s.n}]]', f'Multiply: {s.n} × 100 = [[{s.num:,}]] m²']
    def say(s): return f'The lake covers about {s.n} squares. / Each square is 100, so I multiply by 100.'
    def sq(s): return f'{s.n} × 100 = ?'
    def tools(s): return [ex(s.eq), dict(k='pvchart', num=str(s.n), op='×', by=100), dict(k='barmodel', mode='equal', groups=s.n, each=100, total='?', answer=s.num)][:1] + [dict(k='column', op='×', a='100', b=str(s.n), mode='steps')]
    def figs(s): return svg(150, s.pp(150)), svg(150, s.pp(120, True, True) + cap(f'{s.n} × 100 = {s.num:,}', 143, z=18, lit=True))
    def show(s): return 'Each square is {y:100 m²}.'
    def cards(s): return [('Count whole squares', f'There are {{b:{s.x} whole squares}}.', s.pp(140, True, True)), ('Add half of the parts', f'Half of {{o:{s.y}}} is {{o:{s.y // 2}}}. {s.x} + {s.y // 2} = {{r:{s.n} squares}}.', big2(f'{s.x} + {s.y // 2}', f'= {s.n}')), ('Multiply', f'Each square is 100 m². {{r:{s.n}}} × 100 = {{y:{s.num:,} m²}}. {{g:✓}}', big2(f'{s.n} × 100', f'= {s.num:,}'))], f'{s.n} is the number of squares. It is not the size of the lake.', f'“The lake covers about {s.n} squares. {s.n} times 100 is {s.num:,}. It is about {s.num:,} square meters.”'

# ------------------------------------------------------------------ sides that are fractions
def fl(f): f = F(f); w, r = divmod(f.numerator, f.denominator); return str(w) if not r else f'{w} {r}/{f.denominator}' if w else f'{r}/{f.denominator}'
def mix(f, d): w, r = divmod(f * d, d); return int(w), int(r), d
class Sq1(I):
    """part of a square that is 1 unit by 1 unit: a/b by c/d"""
    title = 'Shade part of 1 square unit'; noun = 'shaded area'; big = long = True; un = 'square unit'; after = ' square unit'; yes = 'They match.'; drawit = ''
    def __init__(s, a, b, c, d): s.a_, s.b, s.c, s.d = a, b, c, d; s.n, s.m = a * c, b * d; s.num = f'{s.n}/{s.m}'; s.a = s.num; s.eq = f'{a}/{b} × {c}/{d}'; s.k = ('f', *sorted(((a, b), (c, d))))
    def ok(s): return s.a_ < s.b and s.c < s.d and math.gcd(s.a_, s.b) == 1 and math.gcd(s.c, s.d) == 1 and s.b * s.d < 31
    def low(s): f = F(s.n, s.m); return '' if f.denominator == s.m else f' It is the same as {f.numerator}/{f.denominator} square unit.'
    def full(s, draw): return f'{s.a} square unit.{s.low()}'
    def fin(s, a=None): return f'The shaded area is {a or s.a} square unit'
    def claim(s, a): return f'the shaded area is {a} square unit'
    def pgiven(s): return 'This is 1 square unit.'
    def dgiven(s): return f'This is 1 square unit. Shade a rectangle {s.a_}/{s.b} unit by {s.c}/{s.d} unit.'
    def ask(s, draw): return f'{s.dgiven() if draw else s.pgiven()} Find the shaded area.'
    def did(s): return ''
    def how(s): return [f'Look at the parts: {s.b} × {s.d} = [[{s.m}]] parts', f'Count the shaded parts: {s.a_} × {s.c} = [[{s.n}]]', f'Multiply: {s.eq} = [[{s.a}]]']
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.a}]]'
    def say(s): return f'{s.n} parts are shaded. There are {s.m} parts in all. / I multiply the tops and the bottoms.'
    def cv(s): return ([f'Take a square of paper. Fold it into {s.b} equal parts one way.', f'Fold it into {s.d} equal parts the other way.', 'Color the rectangle. Count the parts.'], [f'Draw a square. Draw lines down: {s.b} equal parts.', f'Draw lines across: {s.d} equal parts.', f'Shade {s.a_} by {s.c} parts.'])
    def tools(s): return [dict(k='areamodel', mode='fraction', a=f'{s.a_}/{s.b}', b=f'{s.c}/{s.d}'), dict(k='paperfold', shape='square', cols=s.b, shadeCols=s.a_, rows=s.d, shadeRows=s.c)]
    def pc(s, H=130, grid=True, shade=True, col=False, lab=False):
        q = H - 14 - (26 if lab else 0); x, y = 110 - q / 2, 7; w, h = q / s.b, q / s.d; o = f'<rect x="{x}" y="{y}" width="{q}" height="{q}" fill="#fff"/>'
        if col: o += f'<rect x="{x}" y="{y}" width="{s.a_ * w:.1f}" height="{q}" fill="{LB}"/><rect x="{x}" y="{y + (s.d - s.c) * h:.1f}" width="{q}" height="{s.c * h:.1f}" fill="{LO}"/>'
        if shade: o += f'<rect x="{x}" y="{y + (s.d - s.c) * h:.1f}" width="{s.a_ * w:.1f}" height="{s.c * h:.1f}" fill="{YE if col else "#BDBDBD"}"/>'
        if grid: o += '<path d="' + ''.join(f'M{x + i * w:.1f} {y}v{q}' for i in range(1, s.b)) + ''.join(f'M{x} {y + i * h:.1f}h{q}' for i in range(1, s.d)) + '" stroke="#555" stroke-width="1.5" fill="none"/>'
        o += f'<rect x="{x}" y="{y}" width="{q}" height="{q}" fill="none" stroke="#222" stroke-width="2.6"/>'
        return o
    def plain(s): return svg(130, s.pc())
    def blank(s): return svg(130, s.pc(grid=False, shade=False))
    def key(s): return svg(84, s.pc(84, col=True))
    def side(s): return '<g transform="translate(-42 0)">' + s.pc(140, col=True) + '</g>' + fr(190, 70, s.n, s.m, 26, '#0D47A1', YE, YE)
    def figs(s): return svg(140, s.pc(140)), svg(140, s.side())
    def show(s): return f'{{b:{s.a_}/{s.b} unit}} by {{o:{s.c}/{s.d} unit}}'
    def cards(s):
        E = eq(66, [(0, s.a_, s.b, BL), '×', (0, s.c, s.d, OR), '=', (0, s.n, s.m, '#111', YE, YE)], 25)
        return [('Look at the parts', f'The square is cut into {s.b} by {s.d} parts. That is {{r:{s.m} parts}}.', s.pc(140, shade=False)), ('Count the shaded parts', f'{{b:{s.a_}}} by {{o:{s.c}}} parts are shaded. That is {{y:{s.n} parts}}.', s.pc(140).replace('#BDBDBD', YE)), ('Multiply', f'Multiply the tops. Multiply the bottoms. {{g:✓}}', E)], 'Do not add the fractions. For area we multiply.', f'“{s.n} out of {s.m} parts are shaded. The area is {s.n} over {s.m} of a square unit.”'
    def wrong(s): return f'{s.a_ + s.c}/{s.b + s.d}', 'added the fractions'
    def mine(s): return f'{s.eq} = {s.a}.'
    def fix(s): return 'Multiply for the area.'
    def fixpic(s): return s.side()
class FR(I):
    """a rectangle with fraction sides, x = c/d by y"""
    title = 'Multiply the 2 sides'; noun = 'area'; drawit = 'Draw it.'
    def __init__(s, x, y, u='m'):
        s.x, s.y, s.u = F(x), F(y), u; s.n, s.m = s.x.numerator * s.y.numerator, s.x.denominator * s.y.denominator; s.num = f'{s.n}/{s.m}'; f = F(s.n, s.m); s.f = f; s.a = f'{s.num} {u}²'; s.i = lambda z: f'{z.numerator}/{z.denominator}'; s.eq = f'{s.i(s.x)} × {s.i(s.y)}'; s.k = ('f', *sorted(((s.x.numerator, s.x.denominator), (s.y.numerator, s.y.denominator))))
    def ok(s): return s.x > s.y and s.x < 5 * s.y and s.x.denominator > 1 and s.y.denominator > 1 and s.m < 37 and s.f.denominator > 1
    def tail(s): return '' if s.f.denominator == s.m and s.n < s.m else f' It is the same as {fl(s.f)} {s.u}².'
    def full(s, draw): return f'{s.a}.{s.tail()}'
    def given(s): return f'A rectangle is {fl(s.x)} {s.u} long and {fl(s.y)} {s.u} wide.'
    def ask(s, draw): return f'{s.given()} Draw it. Label the sides. Find the area.' if draw else 'Find the area.'
    def how(s): return ([f'Write the sides: [[{s.i(s.x)}]] and {s.i(s.y)}'] if s.x > 1 else [f'Write the sides: {s.i(s.x)} and [[{s.i(s.y)}]]']) + [f'Multiply: {s.eq} = [[{s.num}]]', f'Write the unit: [[{s.u}²]]']
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]] {s.u}²'
    def say(s): return 'Area is length times width. / I multiply the tops and the bottoms.'
    def cv(s): return (['Draw a big square on paper. It is 1 by 1.', 'Fold it to make the 2 sides.', 'Color the rectangle. Count the parts.'], ['Draw the rectangle. Write the 2 sides.', 'Write a multiplication.', 'Multiply the tops. Multiply the bottoms.'])
    def tools(s): return [dict(k='areamodel', mode='fraction', a=fl(s.x), b=fl(s.y))] + ([dict(k='paperfold', shape='square', cols=s.x.denominator, shadeCols=s.x.numerator, rows=s.y.denominator, shadeRows=s.y.numerator)] if s.x < 1 else [])
    def pc(s, H=130, col=False):
        z = 17; g = lambda f: mix(f, f.denominator); wx, wy = mxw(*g(s.x), z) + 26, mxw(*g(s.y), z) + 26; k = min((206 - wy) / float(s.x), (H - 56) / float(s.y)); a, b = float(s.x) * k, float(s.y) * k; x, y = (220 - wy - a) / 2, 6 + (H - 56 - b) / 2
        o = f'<rect x="{x:.1f}" y="{y:.1f}" width="{a:.1f}" height="{b:.1f}" fill="{HH if col else "#fff"}" stroke="#222" stroke-width="2"/>'
        if col: o += f'<path d="M{x:.1f} {y + b:.1f}h{a:.1f}" stroke="{BL}" stroke-width="4.5"/><path d="M{x + a:.1f} {y:.1f}v{b:.1f}" stroke="{OR}" stroke-width="4.5"/>'
        c1, c2 = (BL, OR) if col else ('#111', '#111'); q = mxw(*g(s.x), z); o += mx(x + a / 2 - 8, y + b + 27, *g(s.x), z, c1) + tx(x + a / 2 - 4 + q / 2, y + b + 33, s.u, z, c1, 'start'); q = mxw(*g(s.y), z)
        return o + mx(x + a + 8 + q / 2, y + b / 2, *g(s.y), z, c2) + tx(x + a + 12 + q, y + b / 2 + 6, s.u, z, c2, 'start')
    def plain(s): return svg(130, s.pc())
    def key(s): return svg(130, s.pc(col=True))
    def E(s, y=70, z=25): return eq(y, [(0, s.x.numerator, s.x.denominator, BL), '×', (0, s.y.numerator, s.y.denominator, OR), '=', (0, s.n, s.m, '#111', YE, YE)], z)
    def figs(s): return svg(130, s.pc()), svg(166, s.pc(112, True) + s.E(138, 20))
    def show(s): return f'{{b:{fl(s.x)} {s.u}}} long and {{o:{fl(s.y)} {s.u}}} wide'
    def cards(s): return [('Write the sides', f'Length is {{b:{fl(s.x)}}}. Width is {{o:{fl(s.y)}}}.' + (f' {fl(s.x)} is {s.i(s.x)}.' if s.x > 1 else ''), s.pc(140, True)), ('Multiply', 'Multiply the tops. Multiply the bottoms.', s.E()), ('Write the unit', f'The area is {s.num} {s.u}².' + (f' It is the same as {fl(s.f)} {s.u}².' if s.tail() else '') + ' {g:✓}', fr(92, 68, s.n, s.m, 34, '#0D47A1', YE, YE) + tx(122, 80, f'{s.u}²', 30, '#0D47A1', 'start'))], 'Do not add the 2 sides. For area we multiply.', f'“I multiply the 2 sides. {s.n} over {s.m}. The unit is square {"meters" if s.u == "m" else "feet"}.”'

# ------------------------------------------------------------------ which lesson has what
def tri(b, h, K=Tri, right=False, us=('cm',), top=11):
    def f(r, i): d = i in (5, 6); x = r.randint(*b); y = r.randint(h[0], min(h[1], 7) if d else h[1]); x = min(x, 10) if d else x; return K(x, y, r.choice((0, x)) if right else r.randint(1, x - 1), 'cm' if d else r.choice(us))
    return f
def para(b, h, us=('cm',), miss=False, sl=False):
    def f(r, i):
        d = i in (5, 6); x, y = r.randint(*b), r.randint(*h); k = r.randint(1, 5)
        if d: x, y, k = r.randint(3, 9), r.randint(2, 6), r.randint(1, 3)
        elif sl: y, k = r.choice(((4, 3), (3, 4), (8, 6), (6, 8), (12, 5)))
        elif math.isqrt(y * y + k * k) ** 2 == y * y + k * k and miss: return None
        u = 'cm' if d else r.choice(us); s = ParaMiss(x, y, k, 'hb'[i % 2], u) if miss else Para(x, y, k, u)
        if d: s.sl = 0
        return s
    return f
def tris(r, i):
    """whole and half squares: a right triangle (n even) or one with 2 equal sides"""
    n = r.choice((2, 4, 6, 8)); m = r.choice((2, 3, 4, 5, 6)); w = r.random() < .45
    if i in (5, 6): return Half([(0, 0), (n, n), (0, n)], words=f'Draw a right triangle. Its base is {n} squares. Its height is {n} squares.') if w and 2 < n < 8 else Half([(m, 0), (2 * m, m), (0, m)], words=f'Draw a triangle with a base of {2 * m} squares. Put the top corner {m} squares above the middle.')
    v = [(0, 0), (n, n), (0, n)] if w else [(m, 0), (2 * m, m), (0, m)]
    if r.random() < .5: H = max(p[1] for p in v); v = [(a, H - b) for a, b in v][::-1]
    s = Half(v); return s if i or s.x < 13 else None
def poly8(r, i):
    """a shape with some half squares: a rectangle with corners cut off"""
    W, H = r.randint(3, 7), r.randint(2, 5); c = [r.choice((0, 0, 1, 2)) for _ in range(4)]; a, b, d, e = c
    if a + b > W or d + e > W or a + e > H or b + d > H or not any(c): return None
    v = [(a, 0), (W - b, 0), (W, b), (W, H - d), (W - d, H), (e, H), (0, H - e), (0, a)]; v = [p for i_, p in enumerate(v) if p != v[i_ - 1]]; s = Half(v, 'cm²')
    s.words = f'Draw a shape with {s.x} whole squares and {s.y} half squares.'; return s if s.x < 25 else None
def est(K=Est):
    def f(r, i): s = K(r.randint(3, 7), r.randint(3, 5), r.uniform(0, .16), r.choice((2, 3)), r.uniform(0, 6.2), 1 if i in (5, 6) else 0); return s if not s.bad else None
    return f
FS = [F(a, b) for b in (2, 3, 4, 5, 6) for a in range(1, b) if math.gcd(a, b) == 1]
def sq1(r, i): x, y = r.choice(FS), r.choice(FS); return Sq1(x.numerator, x.denominator, y.numerator, y.denominator)
def frr(r, i): x = r.choice(FS) + (1 if i in (2, 4, 6) else 0); return FR(x, r.choice(FS), r.choice(('m', 'ft')))
LIST = {
    'g5-area-of-a-parallelogram': [(para((4, 12), (3, 9), ('cm', 'm')), S), (para((4, 12), (3, 9), ('cm', 'm'), miss=True), S), (para((4, 14), (3, 9), sl=True), RT)],
    'g5-area-of-a-right-angled-triangle': [(tri((3, 14), (3, 12), right=True, us=('cm', 'm')), S), (tri((3, 12), (4, 12), TriMiss, right=True), S), (tri((3, 14), (3, 12), right=True, us=('cm', 'm')), RT)],
    'g5-area-of-any-triangle': [(tri((4, 14), (3, 12), us=('cm', 'm')), S), (tri((3, 12), (4, 12), TriMiss), S), (tri((4, 14), (3, 12), us=('cm', 'm')), RT)],
    'g5-area-of-a-triangle-counting-squares': [(tris, S), (tri((3, 10), (3, 7), HalfRect), S), (tri((3, 10), (3, 7), HalfRect), RT)],
    'g4-estimate-area': [(est(), S), (est(EstM), S), (est(), RT)],
    'g5-find-the-area-of-a-rectangle-with-fractional-side-lengths': [(sq1, S), (frr, S), (sq1, RT)],
}
def lessons(): I_ = index(); return {s: lesson(s, L, I_[s]) for s, L in LIST.items()}
