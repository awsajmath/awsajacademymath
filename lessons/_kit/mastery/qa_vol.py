"""Mastery Practice: volume, Kindergarten, Grades 4 and 5 (6 lessons): count cubes, layers, compare, estimate, length x width x height,
the water in glasses. LIST = each lesson's 3 types; the numbers are picked by the lesson's own name."""
import random, math
from qa_kit import *
from qa_draw import *
from qa_perim import ex, big2, S, RT
from qa_area import bars, tab, dv, times
from qa_tri import Est

V3 = 'cm³'
LV = lambda c, d, l: 'bogy'[l % 4]                                        # every layer has its own color
def eqs(g, e, a): return dict(k='barmodel', mode='equal', groups=g, each=e, total='?', answer=a)
def ways(a, b): return [eqs(b, a, a * b)] + times(a, b)
def paper(C, R, H=130): return svg(H, Paper(C, R, (3, 3, 214, H - 6)).lines())
def two3(p, q, H=130, col=None, labs=('A', 'B'), z=17):
    """2 solids side by side, their cubes the same size"""
    f = lambda t, c: (lambda i, d, l: c) if col is True or col == dict(b='A', o='B')[c] else None
    ext = lambda t: (len(t[0]) + len(t) * .5, max(max(r) for r in t) + len(t) * .5); (a, b), (c, d) = ext(p), ext(q); w = 206 * a / (a + c); w = min(max(w, 70), 136); k = min((w - 8) / a, (206 - w - 8) / c, (H - 34) / max(b, d), 30)
    return boxes(p, (4, 4, w, H - 30), f(p, 'b'), smax=k) + boxes(q, (12 + w, 4, 206 - w, H - 30), f(q, 'o'), smax=k) + tx(round(4 + w / 2, 1), H - 6, labs[0], z) + tx(round(12 + w + (206 - w) / 2, 1), H - 6, labs[1], z)

class Vol(I):
    noun = 'volume'; big = True; u = V3; drawit = ''
    def wrong(s): return None, ''

# ------------------------------------------------------------------ layers of cubes: l long, w wide, h layers
class Lay(Vol):
    title = 'Count 1 layer, then multiply'
    def __init__(s, l, w, h): s.l, s.w, s.h = l, w, h; s.n = l * w; s.num = s.n * h; s.a = f'{s.num} {V3}'; s.eq = f'{s.n} × {h}'; s.k = ('v', s.n, h)
    def ok(s): return s.l >= s.w and s.num > 5 and (s.n < 13 or s.h < 7)
    def given(s): return f'A solid is {s.l} cubes long, {s.w} cubes wide and {s.h} cubes tall.' if s.w > 1 else f'A solid is {s.l} cubes long, 1 cube wide and {s.h} cubes tall.'
    def dgiven(s): return s.given() + (' Draw 1 layer from above.' if s.w > 1 else ' Draw it from the front.')
    def pgiven(s): return 'Each cube is 1 cm³.'
    def ask(s, draw): return f'{s.dgiven() if draw else s.pgiven()} Find the volume.'
    def how(s): return [f'Count 1 layer: [[{s.n}]] cubes', f'Count the layers: [[{s.h}]]', f'Multiply: {s.eq} = [[{s.num} {V3}]]']
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]] {V3}'
    def say(s): return f'There are {s.n} cubes in each layer. There are {s.h} layers. / I multiply.'
    def cv(s): return ([f'Build 1 layer with cubes: {s.w} by {s.l}.', f'Build {s_(s.h, "layer")} like this.', f'Count by {s.n}s.'], [f'Draw 1 layer from above: {s.w} by {s.l} squares.', f'Write {s.n} on it. Draw it {s.h} times.', f'Add the {s.n}s.'])
    def tools(s): return [dict(k='volume', l=s.l, w=s.w, h=s.h, unit=V3)] + ways(s.n, s.h)[:2]
    def rtools(s): return ways(s.n, s.h)
    def pic(s, H=130, col=False): return boxes(block3(s.l, s.w, s.h), (4, 4, 212, H - 8), LV if col else None)
    def plain(s): return svg(130, s.pic())
    def flat(s): return (s.l, s.w) if s.w > 1 else (s.l, s.h)
    def blank(s): a, b = s.flat(); return paper(max(a + 2, 8), max(b + 2, 5))
    def key(s): return svg(130, s.pic(col=True))
    def figs(s): return svg(150, s.pic(148)), svg(150, s.pic(122, True) + cap(f'{s.eq} = {s.num}', 145, z=18, lit=True))
    def show(s): return 'Each cube is {y:1 cm³}.'
    def one(s, H=140): return boxes(block3(s.l, s.w, s.h), (4, 4, 212, H - 8), lambda c, d, l: None if l else 'b')
    def cards(s): return [('Count 1 layer', f'The bottom layer has {{b:{s.n} cubes}}.', s.one()), ('Count the layers', f'There are {{o:{s.h} layers}}. Each one is the same.', s.pic(140, True)), ('Multiply', f'{{b:{s.n}}} × {{o:{s.h}}} = {{y:{s.a}}}. {{g:✓}}', big2(s.eq, f'= {s.num}') + cap(V3, 134, z=17))], 'Some cubes can be <b>hidden</b>. Count them too.', f'“There are {s.n} cubes in each layer. There are {s.h} layers. The volume is {s.a}.”'
    def wrong(s): return f'{s.n + s.h} {V3}', f'added {s.n} and {s.h}'
    def mine(s): return f'{{b:{s.n}}} × {{o:{s.h}}} = {{y:{s.num}}}.'
    def fix(s): return 'Multiply for the layers.'
    def fixpic(s): return s.pic(140, True)

# ------------------------------------------------------------------ towers of different heights
class Cub(Vol):
    """st[row from the front][column] = how many cubes tall; the tall towers are behind and on the left, so every top is in the picture"""
    title = 'Count layer by layer'
    def __init__(s, st, lay=None): s.st, s.lay = st, lay; H = max(max(r) for r in st); s.L = [sum(1 for r in st for x in r if x > i) for i in range(H)]; s.num = sum(s.L); s.a = f'{s.num} {V3}'; s.eq = plus(s.L); s.k = ('c', *s.L)
    def ok(s): return len(s.L) > 1 and len(set(s.L)) > 1 and s.num < 31
    def seen(s): f = s.st; return sum(sum(1 for i in range(x) if i == x - 1 or r == 0 or f[r - 1][c] <= i or c == len(f[0]) - 1 or f[r][c + 1] <= i) for r, q in enumerate(f) for c, x in enumerate(q))
    def given(s): return f'The bottom layer is {s.lay[0][0]} by {s.lay[0][1]} cubes. The top layer is {s.lay[1][0]} by {s.lay[1][1]} cubes.'
    def dgiven(s): return s.given() + ' Draw each layer from above.'
    def pgiven(s): return 'Each cube is 1 cm³.'
    def ask(s, draw): return f'{s.dgiven() if draw else s.pgiven()} Find the volume.'
    def how(s):
        return [f'Look at the layers: [[{len(s.L)}]]', f'Count each layer: {", ".join(map(str, s.L[:-1]))}, [[{s.L[-1]}]]', f'Add: {s.eq} = [[{s.num} {V3}]]']
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]] {V3}'
    def say(s): return f'I count the cubes in each layer: {lst(s.L)}. / Then I add the layers.'
    def cv(s): return (['Build the solid with cubes.', 'Take off the top layer. Count it.', 'Count each layer. Add.'], ['Draw each layer from above.', 'Write how many cubes are in each layer.', 'Add the layers.'])
    def tools(s): return [dict(k='volume', stack=s.st, unit=V3), bars(s.L, a=s.num), ex(s.eq)]
    def rtools(s): return [bars(s.L, a=s.num), ex(s.eq)]
    def pic(s, H=130, col=False): return boxes(s.st, (4, 4, 212, H - 8), LV if col else None)
    def plain(s): return svg(130, s.pic())
    def blank(s): return paper(max(sum(a for a, b in s.lay) + 3, 9), max(max(b for a, b in s.lay) + 2, 5))
    def key(s): return svg(130, s.pic(col=True))
    def figs(s): return svg(150, s.pic(148)), svg(150, s.pic(122, True) + cap(f'{s.eq} = {s.num}', 145, z=18, lit=True))
    def show(s): return 'Each cube is {y:1 cm³}.'
    def cards(s): c = 'bogy'; return [('Look at the layers', f'There are {len(s.L)} layers. Each layer has its own color. Start at the {{b:bottom}}.', s.pic(140, True)), ('Count each layer', ' '.join(f'{{{"bogg"[i]}:Layer {i + 1}: {x}.}}' for i, x in enumerate(s.L)), ''.join(tx(110, 118 - i * 34, f'Layer {i + 1}: {x}', 24, (BL, OR, GR, '#333')[i]) for i, x in enumerate(s.L))), ('Add', f'{s.eq} = {{y:{s.a}}}. {{g:✓}}', big2(s.eq, f'= {s.num}') + cap(V3, 134, z=17))], 'Some cubes can be <b>hidden</b>. A cube on top needs a cube under it.', f'“I count each layer: {lst(s.L)}. The volume is {s.a}.”'
    def wrong(s):
        n = s.seen(); return (f'{n} {V3}', 'did not count the hidden ones') if n < s.num and not s.lay else (f'{s.L[0]} {V3}', 'counted only the bottom layer')
    def mine(s): return f'{s.eq} = {{y:{s.num}}}.'
    def fix(s): return 'Count each layer.'
    def fixpic(s): return s.pic(140, True)

# ------------------------------------------------------------------ make a solid with a volume (from the front, 1 cube deep)
class Front(Vol):
    title = 'Make the volume'; small = True
    def __init__(s, l, h, n): s.l, s.h, s.n0 = l, h, l * h; s.N = n; s.num = n - s.n0; s.a = f'{s.num} more cubes'; s.eq = f'{n} − {s.n0}'; s.k = ('fr', s.n0, n)
    def ok(s): return 1 < s.num < 9 and s.N > 5
    def ask(s, draw): return f'Draw a solid from the front. Make its volume {s.N} cm³. Each square is 1 cube.' if draw else f'The volume must be {s.N} cm³. Find how many more cubes we need.'
    def full(s, draw): return f'Any shape with {s.N} squares joined side to side.' if draw else s.a
    def how(s): return [f'Count what is there: [[{s.n0}]]', f'Count on: from {s.n0} to [[{s.N}]]', f'Write how many more: {s.N} − {s.n0} = [[{s.num}]]']
    def fin(s, a=None): return f'We need {a or s.a}'
    def say(s): return f'I have {s.n0} cubes. I need {s.N}. / I subtract to find how many more.'
    def cv(s): return ([f'Build it with {s.n0} cubes.', f'Add cubes. Count on from {s.n0} to {s.N}.', 'Count the new cubes.'], [f'Draw {s.n0} squares.', f'Draw more squares. Stop at {s.N}.', 'Count the new squares.'])
    def tools(s): return [dict(k='numberline', **{'from': 0}, to=max(10, s.N + 1), step=1, jumps=[[s.n0, s.N]]), bars([s.n0, '?'], s.N, s.num), ex(s.eq)][1:]
    def pic(s, H=130, more=False):
        st = [[s.h] * s.l]; q = lambda c, d, l: 'b'
        if more: a, b = divmod(s.num, s.h); st = [[s.h] * (s.l + a) + ([b] if b else [])]; q = lambda c, d, l: 'b' if c < s.l else 'o'
        return boxes(st, (4, 4, 212, H - 8), q if more else None)
    def plain(s): return svg(130, s.pic())
    def key(s): return svg(130, s.pic(more=True))
    def figs(s): return svg(150, s.pic(148)), svg(150, s.pic(122, True) + cap(f'{s.eq} = {s.num}', 145, z=18, lit=True))
    def show(s): return f'We need {{r:{s.N} cm³}}.'
    def cards(s): return [('Count what is there', f'The solid has {{b:{s.n0} cubes}} now.', s.pic(140)), ('Count on', f'Count on from {{b:{s.n0}}} to {{r:{s.N}}}. The new cubes are {{o:orange}}.', s.pic(140, True)), ('Write how many more', f'{{r:{s.N}}} − {{b:{s.n0}}} = {{y:{s.num}}}. {{g:✓}}', big2(s.eq, f'= {s.num}'))], f'Do not add {s.N} new cubes. {s.n0} are there already.', f'“I have {s.n0} cubes. I need {s.N}. I add {s.num} more.”'
class FrontD(Front):
    """draw it"""
    def __init__(s, n): s.N = s.num = n; s.a = f'{n} cm³'; a = min(5, max(3, round(n ** .5 + .6))); s.r = [a] * (n // a) + ([n % a] if n % a else []); s.eq = plus(s.r); s.k = ('fd', n)
    def ok(s): return 1 < len(s.r) < 5
    def how(s): return [f'We need [[{s.N}]] cubes', f'Draw rows: {s.eq} = [[{s.N}]]', 'Check: the squares touch [[side to side]]']
    def fin(s, a=None): return f'The volume is {a or s.a}'
    def say(s): return f'1 cube is 1 cm³. So I need {s.N} cubes. / I draw rows of squares.'
    def cv(s): return ([f'Take {s.N} cubes.', 'Join them side to side.', 'Draw what you see from the front.'], [f'Draw 1 row of {s.r[0]} squares.', f'Draw more squares. Stop at {s.N}.', 'Count all the squares.'])
    def tools(s): return [bars(s.r, a=s.N), ex(s.eq)]
    def blank(s): return paper(9, 6)
    def cel(s, H): P = Paper(9, 6, (3, 3, 214, H)); return ''.join(P.cell(c + 1, 4 - r, LB if r % 2 == 0 else LO) for r, n in enumerate(s.r) for c in range(n)) + P.lines() + ''.join(P.num(c + 1, 4 - r, sum(s.r[:r]) + c + 1) for r, n in enumerate(s.r) for c in range(n))
    def key(s): return svg(130, s.cel(124))
    def figs(s): return svg(150, Paper(9, 6, (3, 3, 214, 144)).lines()), svg(150, s.cel(118) + cap(f'{s.eq} = {s.N}', 145, z=18, lit=True))

# ------------------------------------------------------------------ 2 solids
class CmpV(Vol):
    title = 'Compare 2 volumes'
    def __init__(s, p, q, up): s.p, s.q, s.up = p, q, up; s.x, s.y = sum(map(sum, p)), sum(map(sum, q)); s.big_ = 'A' if s.x > s.y else 'B'; s.win = s.big_ if up else 'AB'.replace(s.big_, ''); s.num = '>' if s.x > s.y else '<'; s.wd = 'greater' if up else 'smaller'; s.a = f'{s.win} has the {s.wd} volume'; s.eq = f'{s.x} ___ {s.y}'; s.k = ('cm', *sorted((s.x, s.y)))
    def ok(s): return s.x != s.y and abs(s.x - s.y) < 6 and max(s.x, s.y) < 21 and min(s.x, s.y) > 3
    def sq(s): return s.eq
    def pgiven(s): return 'Each cube is 1 cm³.'
    def ask(s, draw): return f'Each cube is 1 cm³. Which solid has the {s.wd} volume?'
    def fin(s, a=None): return a or s.a
    def claim(s, a): return a
    def full(s, draw): return f'{s.a}. A is {s.x} {V3}. B is {s.y} {V3}.'
    def how(s): return [f'Count A: [[{s.x}]] {V3}', f'Count B: [[{s.y}]] {V3}', f'Compare: [[{s.win}]] has the {s.wd} volume']
    def solve(s): return f'Solve it yourself: A has [[{s.x}]], B has [[{s.y}]]'
    def cmp(s, ok): return f'Compare: [[{s.win}]] is {s.wd}, not [[{"AB".replace(s.win, "")}]]'
    def say(s): return f'A has {s.x} cubes. B has {s.y} cubes. / I compare {s.x} and {s.y}.'
    def cv(s): return (['Build A and B with cubes.', 'Break them up. Make 2 lines of cubes.', 'Match the cubes 1 to 1.'], ['Write how many cubes are in each layer.', 'Add the layers of A. Add the layers of B.', 'Compare the 2 numbers.'])
    def tools(s): return [dict(k='compare', a=s.x, b=s.y), dict(k='numberline', **{'from': 0}, to=max(s.x, s.y) + 2, step=1, points=[s.x, s.y])]
    def plain(s): return svg(130, two3(s.p, s.q))
    def key(s): return svg(130, two3(s.p, s.q, 108, True) + cap(f'A = {s.x}, B = {s.y}', 126, z=17, lit=True))
    def figs(s): return svg(150, two3(s.p, s.q, 148)), svg(150, two3(s.p, s.q, 122, True) + cap(f'{s.x} is {"greater" if s.x > s.y else "less"} than {s.y}', 145, z=17, lit=True))
    def show(s): return f'Which volume is {{y:{s.wd}}}?'
    def cards(s): return [('Count A', f'A has {{b:{s.x} cubes}}. That is {s.x} cm³.', two3(s.p, s.q, 140, 'A')), ('Count B', f'B has {{o:{s.y} cubes}}. That is {s.y} cm³.', two3(s.p, s.q, 140, 'B')), ('Compare', f'{s.x} is {"greater" if s.x > s.y else "less"} than {s.y}. {{y:{s.a}}}. {{g:✓}}', tx(110, 74, f'{s.x} {"&gt;" if s.x > s.y else "&lt;"} {s.y}', 34) + cap(s.win, 122, z=30, lit=True))], 'The taller solid is not always greater. Count the cubes.', f'“A has {s.x} cubes. B has {s.y} cubes. {s.a}.”'
    def wrong(s):
        o = 'AB'.replace(s.win, ''); h = lambda p: max(map(max, p)); t = h(s.p) - h(s.q); return (f'{o} has the {s.wd} volume', 'looked at the height, not the cubes' if t and ((t > 0) == (o == 'A')) == s.up else 'did not count all the cubes')
    def mine(s): return f'A has {{b:{s.x}}}. B has {{o:{s.y}}}. {{y:{s.a}}}.'
    def fix(s): return 'Count, then compare.'
    def fixpic(s): return two3(s.p, s.q, 140, True)
class CmpB(Vol):
    """draw B: some cubes more or less than A"""
    title = 'Compare 2 volumes'; pgiven = lambda s: ''
    def __init__(s, p, d): s.p, s.d = p, d; s.x = sum(map(sum, p)); s.num = s.x + d; s.a = f'{s.num} {V3}'; s.eq = f'{s.x} {"+" if d > 0 else "−"} {abs(d)}'; s.k = ('cb', s.x, d)
    def ok(s): return s.d and 3 < s.num < 15 and s.x > 3
    def dgiven(s): return f'Draw solid B from the front. Make its volume {abs(s.d)} cm³ {"greater" if s.d > 0 else "smaller"} than A.'
    def ask(s, draw): return s.dgiven() + ' Find the volume of B.'
    def full(s, draw): return f'{s.a}. Any shape with {s.num} squares.'
    def fin(s, a=None): return f'The volume of B is {a or s.a}'
    def claim(s, a): return f'the volume of B is {a}'
    def how(s): return [f'Count A: [[{s.x}]] cubes', f'{"Add" if s.d > 0 else "Subtract"}: {s.eq} = [[{s.num}]]', f'Draw B with [[{s.num}]] squares']
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]] {V3}'
    def say(s): return f'A has {s.x} cubes. / B has {abs(s.d)} {"more" if s.d > 0 else "less"}. So I {"add" if s.d > 0 else "subtract"} {abs(s.d)}.'
    def cv(s): return ([f'Build A with {s.x} cubes.', f'Build the same again. {"Add" if s.d > 0 else "Take away"} {abs(s.d)}.', 'Count the cubes in B.'], [f'Draw {s.x} squares for A.', f'Draw {s.num} squares for B.', 'Match them 1 to 1 to check.'])
    def tools(s): return ([bars([s.x, s.d], a=s.num)] if s.d > 0 else [bars([-s.d, '?'], s.x, s.num)]) + [ex(s.eq)]
    def pic(s, H=130, col=False):
        o = boxes(s.p, (2, 6, 82, H - 34), (lambda c, d, l: 'b') if col else None, smax=22) + tx(42, H - 8, 'A', 17); P = Paper(6, 5, (92, 4, 124, H - 32)); f = [(c, 4 - r) for r in range(4) for c in range(1, 5)][:s.num] if col else []
        return o + ''.join(P.cell(c, r, LO) for c, r in f) + P.lines() + ''.join(P.num(c, r, i + 1) for i, (c, r) in enumerate(f)) + tx(154, H - 8, 'B', 17)
    def blank(s): return svg(130, s.pic())
    def key(s): return svg(130, s.pic(col=True))
    def figs(s): return svg(150, s.pic(148)), svg(150, s.pic(124, True) + cap(f'{s.eq} = {s.num}', 146, z=17, lit=True))
    def wrong(s): return f'{abs(s.d)} {V3}', 'did not count the cubes in A'
class Diff(CmpV):
    """how much greater"""
    title = 'Find how much greater'; big = True
    def __init__(s, p, q, sz=None): CmpV.__init__(s, p, q, True); s.sz = sz; s.num = abs(s.x - s.y); s.a = f'{s.num} {V3}'; hi, lo = max(s.x, s.y), min(s.x, s.y); s.hi, s.lo = hi, lo; s.eq = f'{hi} − {lo}'; s.k = ('df', hi, lo)
    def ok(s): return s.x != s.y and max(s.x, s.y) < 41 and min(s.x, s.y) > 3
    def sq(s): return s.eq + ' = ?'
    def ask(s, draw):
        if not draw: return 'Each cube is 1 cm³. Find the difference between the 2 volumes.'
        (a, b), (c, d) = s.sz; return f'Solid A has {b} layers of {a} cubes. Solid B has {d} layers of {c} cubes. Draw 1 layer of each from above. Find the difference between the volumes.'
    def fin(s, a=None): return f'The difference is {a or s.a}'
    def full(s, draw): return f'{s.a}. A is {s.x} {V3}. B is {s.y} {V3}.'
    def how(s): return [f'Find each volume: A [[{s.x}]], B [[{s.y}]]', f'Subtract: {s.eq} = [[{s.num}]]', f'Say it: {s.big_} is [[{s.num}]] {V3} greater']
    def say(s): return f'The volume of A is {s.x}. The volume of B is {s.y}. / I subtract to find the difference.'
    def tools(s): return [bars([s.lo, '?'], s.hi, s.num), ex(s.eq)]
    def blank(s): return paper(11, 5)
    def key(s): return svg(130, two3(s.p, s.q, 108, True) + cap(f'{s.eq} = {s.num}', 126, z=17, lit=True))
    def figs(s): return svg(150, two3(s.p, s.q, 148)), svg(150, two3(s.p, s.q, 122, True) + cap(f'{s.eq} = {s.num}', 145, z=18, lit=True))
    def show(s): return 'Find the {y:difference}.'
    def cards(s): return [('Find each volume', f'A has {{b:{s.x} cubes}}. B has {{o:{s.y} cubes}}.', two3(s.p, s.q, 140, True)), ('Subtract', 'Take the smaller volume from the greater volume.', big2(s.eq, f'= {s.num}')), ('Say it', f'{s.big_} is {{y:{s.a} greater}}. {{g:✓}}', tx(110, 60, s.big_, 40, BL if s.big_ == 'A' else OR) + cap(f'{s.num} more', 112, z=28, lit=True))], 'Do not add the volumes. The difference is how much more.', f'“A has {s.x} cubes. B has {s.y} cubes. The difference is {s.a}.”'

# ------------------------------------------------------------------ estimate: a layer × about how many layers
class Can(Vol):
    """a tub: its bottom on square paper, and a tower of cubes next to it"""
    title = 'Estimate the volume'
    def __init__(s, e, h): s.e, s.h = e, h; s.n = e.num; s.num = s.n * h; s.a = f'{s.num} {V3}'; s.eq = f'{s.n} × {h}'; s.k = ('ca', s.n, h)
    def ok(s): return s.e.ok() and s.n < 17
    def given(s): return f'The bottom of a tub covers about {s.n} squares. The tub is about {s.h} cubes tall.'
    def dgiven(s): return s.given() + ' Draw the bottom.'
    def pgiven(s): return 'Each cube is 1 cm³.'
    def ask(s, draw): return f'{s.dgiven()} Estimate the volume.' if draw else 'Each cube is 1 cm³. Estimate the volume of the tub.'
    def fin(s, a=None): return f'The volume is about {a or s.a}'
    def claim(s, a): return f'the volume is about {a}'
    def full(s, draw): return f'About {s.a}.'
    def how(s): return [f'Count 1 layer: {s.e.x} + half of {s.e.y} = about [[{s.n}]]', f'Count the layers: about [[{s.h}]]', f'Multiply: {s.eq} = about [[{s.num}]] {V3}']
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]] {V3}'
    def say(s): return f'1 layer is about {s.n} cubes. There are about {s.h} layers. / I multiply.'
    def cv(s): return (['Put a tub on square paper. Draw around it.', 'Count the squares inside. That is 1 layer.', 'Put a tower of cubes next to the tub. Multiply.'], ['Draw the bottom on square paper.', f'Write about {s.n} for 1 layer.', f'Draw {s.h} layers. Add the {s.n}s.'])
    def tools(s): return ways(s.n, s.h)
    def pic(s, H=130, col=False):
        e = s.e; q = min(100 / (e.C + 1), (H - 28) / (e.R + 1)); W, B = q * (e.C + 1), q * (e.R + 1); P = Paper(e.C + 1, e.R + 1, (4, 4 + (H - 28 - B) / 2, W, B)); pg = f'<polygon points="{P.pts([(a + .5, b + .5) for a, b in e.v])}"'
        # the squares stay lined up with the shape: half a square of paper on each side
        P2 = Paper(e.C, e.R, (4 + q / 2, 4 + (H - 28 - B) / 2 + q / 2, q * e.C, q * e.R)); pg = f'<polygon points="{P2.pts(e.v)}"'
        o = (''.join(P2.cell(c, r, LB) for c, r in e.fl) + ''.join(P2.cell(c, r, LO) for c, r in e.pt) if col else pg + ' fill="#E4E4E4"/>') + P2.lines() + pg + ' fill="none" stroke="#111" stroke-width="2.6"/>' + (''.join(P2.num(c, r, i + 1) for i, (c, r) in enumerate(e.fl)) if col else '')
        k = min((H - 40) / s.h, 20, 62 / e.C); w = e.C * k * .96; hh = s.h * k; x = 124; y = 12 + (H - 40 - hh) / 2 + 4; ry = w * .13
        o += f'<path d="M{x} {y:.1f}v{hh:.1f}a{w / 2:.1f} {ry:.1f} 0 0 0 {w:.1f} 0v{-hh:.1f}" fill="{LB if col else "#E4E4E4"}" stroke="#222" stroke-width="2.4"/><ellipse cx="{x + w / 2:.1f}" cy="{y:.1f}" rx="{w / 2:.1f}" ry="{ry:.1f}" fill="#fff" stroke="#222" stroke-width="2.4"/>'
        tx_ = x + w + 7; o += ''.join(f'<rect x="{tx_:.1f}" y="{y + hh - (i + 1) * k:.1f}" width="{k:.1f}" height="{k:.1f}" fill="{HH if col else "#fff"}" stroke="#222" stroke-width="1.6"/>' for i in range(s.h))
        return o + tx(round(4 + W / 2, 1), H - 5, 'Bottom', 15) + tx(round(x + (w + 7 + k) / 2, 1), H - 5, 'Side', 15)
    def plain(s): return svg(130, s.pic())
    def blank(s): return paper(9, 6)
    def key(s): return svg(130, s.pic(col=True))
    def figs(s): return svg(150, s.pic(148)), svg(150, s.pic(122, True) + cap(f'{s.eq} = {s.num}', 146, z=18, lit=True))
    def show(s): return 'Each cube is {y:1 cm³}.'
    def cards(s): return [('Count 1 layer', f'The bottom has {{b:{s.e.x}}} whole and {{o:{s.e.y}}} part squares. That is {{b:about {s.n}}}.', s.pic(140, True)), ('Count the layers', f'The tub is about {{g:{s.h} cubes}} tall. So there are about {s.h} layers.', s.pic(140, True)), ('Multiply', f'{{b:{s.n}}} × {{g:{s.h}}} = about {{y:{s.a}}}. {{g:✓}}', big2(s.eq, f'= {s.num}') + cap('about', 134, z=17))], 'An estimate is not exact. Say “about”.', f'“1 layer is about {s.n} cubes. There are about {s.h} layers. The volume is about {s.a}.”'
    def wrong(s): return f'{s.n + s.h} {V3}', f'added {s.n} and {s.h}'
    def mine(s): return f'{{b:{s.n}}} × {{g:{s.h}}} = {{y:{s.num}}}.'
    def fix(s): return 'Multiply for the layers.'
    def fixpic(s): return s.pic(140, True)
class Fill(Lay):
    """a box with 1 layer and 1 tower of cubes in it"""
    title = 'About how many cubes fill it'
    def __init__(s, *a): Lay.__init__(s, *a); s.k = ('fi', s.n, s.h)
    def ok(s): return s.l >= s.w > 1 and s.h > 2 and 11 < s.num < 101
    def given(s): return f'About {s.w} rows of {s.l} cubes fit on the bottom of a box. The box is about {s.h} cubes tall.'
    def dgiven(s): return s.given() + ' Draw 1 layer from above.'
    def ask(s, draw): return f'{s.dgiven()} Estimate the volume.' if draw else 'Each cube is 1 cm³. Estimate the volume of the box.'
    def fin(s, a=None): return f'The volume is about {a or s.a}'
    def claim(s, a): return f'the volume is about {a}'
    def full(s, draw): return f'About {s.a}.'
    def how(s): return [f'Count 1 layer: {s.w} rows of {s.l} = [[{s.n}]]', f'Count the layers: about [[{s.h}]]', f'Multiply: {s.eq} = about [[{s.num}]] {V3}']
    def tools(s): return ways(s.n, s.h)
    def pic(s, H=130, col=False):
        l, w, h = s.l, s.w, s.h; st = [[1] * l for _ in range(w)]; st[-1][0] = h; L, B, T = l + .25, w + .25, h + .25; k = min(200 / (L + B * DX), (H - 14) / (T + B * DY), 34); ox = (220 - k * (L + B * DX)) / 2; oy = H - 6
        P = lambda a, d, z: f'{ox + k * (a + d * DX):.1f} {oy - k * (z + d * DY):.1f}'; ln = lambda *q, c='#222', w=2.2, x='': f'<path d="M' + 'L'.join(P(*p) for p in q) + f'" fill="none" stroke="{c}" stroke-width="{w}"{x} stroke-linejoin="round"/>'
        xs = [0, l + w * DX]; hh = max(h + w * DY, 1 + w * DY); o = ln((0, 0, 0), (0, B, 0), (L, B, 0), c='#777', w=1.5, x=' stroke-dasharray="5 4"') + ln((0, B, 0), (0, B, T), c='#777', w=1.5, x=' stroke-dasharray="5 4"')
        o += boxes(st, (ox + k * .1, oy - k * (hh + .08), k * xs[1], k * hh), (lambda c, d, z: 'g' if z else 'b') if col else None, smax=k)
        return o + ln((0, 0, 0), (L, 0, 0), (L, 0, T), (0, 0, T), (0, 0, 0)) + ln((0, 0, T), (0, B, T), (L, B, T), (L, 0, T)) + ln((L, B, T), (L, B, 0), (L, 0, 0))
    def cards(s): return [('Count 1 layer', f'{s.w} rows of {s.l} is {{b:{s.n} cubes}}.', s.pic(140, True)), ('Count the layers', f'The tower has {{g:{s.h} cubes}}. So there are about {{g:{s.h} layers}}.', s.pic(140, True)), ('Multiply', f'{{b:{s.n}}} × {{g:{s.h}}} = about {{y:{s.a}}}. {{g:✓}}', big2(s.eq, f'= {s.num}') + cap('about', 134, z=17))], 'Do not count only the cubes in the picture. Think of the <b>full</b> box.', f'“1 layer is {s.n} cubes. There are about {s.h} layers. The volume is about {s.a}.”'

# ------------------------------------------------------------------ length × width × height
class Box(Vol):
    title = 'Length × width × height'
    def __init__(s, l, w, h, u='cm'): s.l, s.w, s.h, s.u1 = l, w, h, u; s.u = f'{u}³'; s.num = l * w * h; s.a = f'{s.num} {s.u}'; s.eq = f'{l} × {w} × {h}'; s.k = ('b', *sorted((l, w, h)))
    def ok(s): return s.l >= s.w and s.l * s.w < 73 and 19 < s.num < 361 and len({s.l, s.w, s.h}) > 1 and s.h < 1.6 * s.l and s.l < 4 * s.h and s.l < 3 * s.w
    def given(s): return f'A rectangular prism is {s.l} {s.u1} long, {s.w} {s.u1} wide and {s.h} {s.u1} tall.'
    def dgiven(s): return s.given() + ' Sketch it. Label the sides.'
    def ask(s, draw): return f'{s.dgiven()} Find the volume.' if draw else 'Find the volume of the rectangular prism.'
    def how(s): return [f'Find 1 layer: {s.l} × {s.w} = [[{s.l * s.w}]]', f'Times the height: {s.l * s.w} × {s.h} = [[{s.num}]]', f'Write the unit: [[{s.u}]]']
    def solve(s): return f'Solve it yourself: {s.eq} = [[{s.num}]] {s.u}'
    def say(s): return f'The length is {s.l}, the width is {s.w} and the height is {s.h}. / I multiply all 3.'
    def cv(s): return ([f'Build 1 layer with cubes: {s.w} rows of {s.l}.', f'Think of {s.h} layers.', f'Multiply {s.l * s.w} by {s.h}.'], ['Draw the prism. Write the 3 lengths.', f'Write {s.l} × {s.w} for 1 layer.', f'Multiply by the height, {s.h}.'])
    def tools(s): return [dict(k='volume', l=s.l, w=s.w, h=s.h, unit=s.u)] * (max(s.l, s.w, s.h) < 9) + [ex(s.eq), dict(k='areamodel', a=s.l * s.w, b=s.h, split='place')]
    def rtools(s): return s.tools()[-2:]
    def pic(s, H=130, col=False, **k): return prism(s.l, s.w, s.h, s.u1, (4, 4, 212, H - 8), cols=(BL, OR, GR) if col else None, **k)
    def plain(s): return svg(130, s.pic())
    def key(s): return svg(130, s.pic(col=True))
    def figs(s): return svg(150, s.pic(148)), svg(150, s.pic(122, True) + cap(f'{s.eq} = {s.num}', 145, z=18, lit=True))
    def show(s): return f'{{b:{s.l} {s.u1}}} by {{o:{s.w} {s.u1}}} by {{g:{s.h} {s.u1}}}'
    def cards(s): return [('Find 1 layer', f'Length × width: {{b:{s.l}}} × {{o:{s.w}}} = {{r:{s.l * s.w}}}.', s.pic(140, True, base=True)), ('Times the height', f'The height is {{g:{s.h}}}. That is {s.h} layers.', big2(f'{s.l * s.w} × {s.h}', f'= {s.num}')), ('Write the unit', f'The volume is {{y:{s.a}}}. {{g:✓}}', big2(s.eq, f'= {s.num}') + cap(s.u, 134, z=17))], 'Do not add the 3 lengths. Volume is layers of cubes, so we multiply.', f'“{s.l} times {s.w} is {s.l * s.w}. {s.l * s.w} times {s.h} is {s.num}. The volume is {s.a}.”'
    def wrong(s): return f'{s.l + s.w + s.h} {s.u}', 'added the 3 lengths'
    def mine(s): return f'{{b:{s.l}}} × {{o:{s.w}}} × {{g:{s.h}}} = {{y:{s.num}}}.'
    def fix(s): return 'Multiply the 3 lengths.'
    def fixpic(s): return s.pic(140, True)
class BoxM(Box):
    """the volume is given, 1 length is missing"""
    title = 'Find the missing length'
    def __init__(s, l, w, h, m, u='cm'):
        Box.__init__(s, l, w, h, u); s.V, s.m = s.num, m; t = dict(l=l, w=w, h=h); s.nm = dict(l='length', w='width', h='height')[m]; s.noun = s.nm; s.num = t.pop(m); s.o = list(t.values()); s.on = [dict(l='long', w='wide', h='tall')[q] for q in t]; s.pr = s.o[0] * s.o[1]; s.a = f'{s.num} {u}'; s.eq = f'{s.V} ÷ {s.pr}'; s.k = ('m', *sorted((l, w, h)))
    def ok(s): return s.l >= s.w and s.num > 1 and s.num < 13 and s.pr < 41 and s.V < 241 and len({s.l, s.w, s.h}) > 1 and s.h < 1.6 * s.l and s.l < 4 * s.h and s.l < 3 * s.w
    def given(s): return f'A rectangular prism has a volume of {s.V} {s.u}. It is {s.o[0]} {s.u1} {s.on[0]} and {s.o[1]} {s.u1} {s.on[1]}.'
    def ask(s, draw): return f'{s.given()} Sketch it. Find the {s.nm}.' if draw else f'The volume is {s.V} {s.u}. Find the {s.nm}.'
    def how(s): return [f'Multiply what we know: {s.o[0]} × {s.o[1]} = [[{s.pr}]]', f'Divide: {s.V} ÷ {s.pr} = [[{s.num}]]', f'Check: {s.pr} × [[{s.num}]] = {s.V}. {s.nm.capitalize()}: [[{s.a}]]']
    def say(s): return f'{s.o[0]} times {s.o[1]} is {s.pr}. / {s.pr} times what makes {s.V}? I divide.'
    def cv(s): return ([f'Take {s.V} small cubes.', f'Make layers of {s.pr} cubes.', 'Count the layers.'], ['Draw the prism. Write the numbers. Put ? on the missing side.', f'Write {s.pr} × ? = {s.V}.', f'Count by {s.pr}s to {s.V}.'])
    def tools(s): return ([tab(s.num, s.pr)] if s.pr < 13 else []) + [dv(s.V, s.pr, s.num), ex(s.eq)]
    def labs(s, v): return [v if q == s.m else f'{x} {s.u1}' for q, x in (('l', s.l), ('w', s.w), ('h', s.h))]
    def pic(s, H=130, col=False, v='?', **k): return prism(s.l, s.w, s.h, s.u1, (4, 4, 212, H - 8), labs=s.labs(v), cols=tuple(RE if q == s.m else c for q, c in (('l', BL), ('w', OR), ('h', GR))) if col else None, **k)
    def key(s): return svg(130, s.pic(col=True, v=s.a))
    def figs(s): return svg(150, s.pic(148)), svg(150, s.pic(122, True, s.a) + cap(f'{s.eq} = {s.num}', 145, z=18, lit=True))
    def show(s): return f'volume {{r:{s.V} {s.u}}}. {{y:{s.nm} = ?}}'
    def cards(s): return [('Multiply what we know', f'{s.o[0]} × {s.o[1]} = {{b:{s.pr}}}.', s.pic(140, True)), ('Divide', f'{{b:{s.pr}}} × {{y:?}} = {{r:{s.V}}}. Divide the volume.', big2(s.eq, f'= {s.num}')), ('Check', f'{s.l} × {s.w} × {s.h} = {s.V}. The {s.nm} is {{y:{s.a}}}. {{g:✓}}', s.pic(140, True, s.a))], f'Do not divide by only 1 length. Multiply the 2 lengths <b>first</b>.', f'“{s.o[0]} times {s.o[1]} is {s.pr}. {s.V} divided by {s.pr} is {s.num}. The {s.nm} is {s.a}.”'

# ------------------------------------------------------------------ Kindergarten: water in glasses with lines on them
def cup(x, w, h, f, n, name='', col=False, y=8, half=False, lit=False):
    """a glass with n lines; f = the line the water comes to"""
    t = h / n; o = f'<path d="M{x} {y + h - f * t:.1f}H{x + w}V{y + h}H{x}Z" fill="{"#8EC1F2" if col else "#BFD9EE"}"/><path d="M{x} {y + h - f * t:.1f}h{w}" stroke="{BL if col else "#222"}" stroke-width="2.6"/>' if f else ''
    o += ''.join(f'<path d="M{x} {y + h - i * t:.1f}h{w * .22:.1f}" stroke="#222" stroke-width="1.8"/>' for i in range(1, n))
    if half: o += f'<path d="M{x - 7} {y + h / 2:.1f}h{w + 14}" stroke="{RE}" stroke-width="2.6" stroke-dasharray="5 4"/>'
    o += f'<path d="M{x} {y}V{y + h}H{x + w}V{y}" fill="none" stroke="#222" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>'
    if name: o += (f'<circle cx="{x + w / 2:.1f}" cy="{y + h + 15}" r="13" fill="{YE}"/>' if lit else '') + tx(round(x + w / 2, 1), y + h + 22, name, 20)
    return o
N_ = 6
class K2(Vol):
    big = True; NM = 'ABC'; n = 6
    def g(s, F, H=130, col=False, lit='', half=False):
        k = len(F); w = 50 if k == 3 else 62; gap = (220 - k * w) / (k + 1); return ''.join(cup(round(gap + i * (w + gap), 1), w, H - 40, f, s.n, s.NM[i], col, half=half, lit=s.NM[i] == lit) for i, f in enumerate(F))
    def plain(s): return svg(130, s.g(s.F))
    def sq(s): return s.eq
    def fin(s, a=None): return a or s.a
    def claim(s, a): return a
class More(K2):
    """which glass has more (less, the most, the least) water?"""
    def __init__(s, F, wd): s.F, s.wd = F, wd; up = wd in ('more', 'most'); q = (max if up else min)(F); s.win = s.NM[F.index(q)]; s.w1 = f'the {wd}' if wd[-2:] == 'st' else wd; s.a = f'{s.win} has {s.w1} water'; o = sorted(F, reverse=up); s.q, s.o = o[0], o[1]; s.num = '>' if up else '<'; s.eq = f'{o[0]} ___ {o[1]}'; s.k = ('mo', wd, *F); s.title = 'More or less water' if len(F) == 2 else 'Most or least'
    def ok(s): return len(set(s.F)) == len(s.F) and min(s.F) > 0 and max(s.F) <= s.n
    def ask(s, draw): return f'Circle the glass with {s.w1} water.'
    def full(s, draw): return f'{s.a}.'
    def how(s): return ['Look at the water: find the top', 'Count the lines: ' + ', '.join(f'{s.NM[i]} [[{f}]]' for i, f in enumerate(s.F)), f'Compare: [[{s.win}]] has {s.w1} water']
    def did(s): return svg(130, s.g(s.F, 130, True))
    def solve(s): return f'Count the lines: {", ".join(f"{s.NM[i]} is {f}" for i, f in enumerate(s.F[:-1]))}, {s.NM[len(s.F) - 1]} is [[{s.F[-1]}]]'
    def say(s): return f'I look at the water. {" ".join(f"{s.NM[i]} is at line {f}." for i, f in enumerate(s.F))} / I compare the lines.'
    def cv(s): return (['Fill the glasses with water.', 'Put them side by side.', 'Look at the top of the water.'], ['Put a finger on the top of the water in A.', 'Go across to the next glass.', 'Is the water up or down?'])
    def tools(s): return [dict(k='compare', a=s.q, b=s.o), dict(k='numberline', **{'from': 0}, to=10, step=1, points=sorted(s.F))]
    def key(s): return svg(130, s.g(s.F, 130, True, s.win))
    def figs(s): return svg(150, s.g(s.F, 150)), svg(150, s.g(s.F, 150, True, s.win))
    def show(s): return f'Which glass has {{y:{s.w1}}} water?'
    def cards(s):
        F = s.F; t = ' '.join(f'{{{"bog"[i]}:{s.NM[i]} is at {f}.}}' for i, f in enumerate(F))
        return [('Look at the water', 'Look at the top of the water.', s.g(F, 140, True)), ('Count the lines', t, ''.join(tx(110, 44 + i * 38, f'{s.NM[i]}: {f}', 30, (BL, OR, GR)[i]) for i, f in enumerate(F))), ('Compare', f'{{y:{s.a}.}} {{g:✓}}', s.g(F, 140, True, s.win))], 'Look at the <b>water</b>, not at the glass.', f'“{s.a}.”'
    def wrong(s): o = [x for x in s.NM[:len(s.F)] if x != s.win][0]; return f'{o} has {s.w1} water', 'mixed up more and less'
    def mine(s): return ' '.join(f'{s.NM[i]} is at {f}.' for i, f in enumerate(s.F))
    def fix(s): return 'Look at the water.'
    def fixpic(s): return s.g(s.F, 140, True, s.win)
class MoreD(More):
    """draw the water in the last glass"""
    small = False
    def __init__(s, F, wd): More.__init__(s, F, wd); s.L = s.NM[len(F) - 1]; s.k = ('md', wd, *F[:-1])
    def ok(s): return More.ok(s) and s.win == s.L
    def dgiven(s): return f'Draw water in {s.L}. {s.a}.' if len(s.F) == 3 else f'Draw water in B. Give B {s.wd} water than A.'
    def ask(s, draw): return s.dgiven()
    def full(s, draw): return f'The water in {s.L} is {"above" if s.num == ">" else "below"} line {s.o}.'
    def fin(s, a=None): return s.a
    def how(s): return [f'{s.NM[i]} is at line [[{f}]]' for i, f in enumerate(s.F[:-1])] + [f'Draw the water [[{"above" if s.num == ">" else "below"}]] line {s.o}', f'Now {s.a}']
    def blank(s): return svg(130, s.g(s.F[:-1] + [0]))
    def key(s): return svg(130, s.g(s.F, 130, True, s.L))
    def figs(s): return svg(150, s.g(s.F[:-1] + [0], 150)), svg(150, s.g(s.F, 150, True, s.L))
class HalfG(K2):
    """which glass is half full?"""
    title = 'Half full'
    def __init__(s, F, n): s.F, s.n = F, n; s.win = s.NM[F.index(n // 2)] if n // 2 in F else ''; s.a = f'{s.win} is half full'; s.num = n; s.eq = f'{n // 2} + {n // 2} = ?'; s.k = ('ha', n, *F)
    def ok(s): return sum(f == s.n // 2 for f in s.F) == 1
    def ask(s, draw): return 'Circle the glass that is half full.'
    def full(s, draw): return f'{s.a}.'
    def how(s): return [f'Look at the glass: [[{s.n}]] spaces', f'Find the middle: half of {s.n} is [[{s.n // 2}]]', f'Look at the water: [[{s.win}]] is half full']
    def say(s): return f'The glass has {s.n} spaces. Half is {s.n // 2}. / I look for the water at line {s.n // 2}.'
    def cv(s): return (['Fill a glass with water.', 'Pour out half of the water.', 'Now the water is in the middle.'], ['Find the middle of the glass.', 'Draw a line there.', 'Is the water at your line?'])
    def tools(s): return [dict(k='partwhole', whole='?', parts=[s.n // 2, s.n // 2], answer=s.n), ex(f'{s.n // 2} + {s.n // 2}')]
    def key(s): return svg(130, s.g(s.F, 130, True, s.win, half=True))
    def figs(s): return svg(150, s.g(s.F, 150)), svg(150, s.g(s.F, 150, True, s.win, half=True))
    def show(s): return 'Which glass is {y:half full}?'
    def cards(s): m = s.n // 2; return [('Look at the glass', f'The glass has {{b:{s.n}}} spaces.', s.g(s.F, 140, True)), ('Find the middle', f'Half of {{b:{s.n}}} is {{r:{m}}}.', s.g(s.F, 140, True, half=True)), ('Look at the water', f'{{y:{s.a}.}} {{g:✓}}', s.g(s.F, 140, True, s.win, half=True))], 'Half full is water up to the <b>middle</b>. It is not full.', f'“Half of {s.n} is {m}. {s.a}.”'
class HalfD(HalfG):
    small = False
    def __init__(s, n, wd): HalfG.__init__(s, [n // 2], n); s.wd = wd; s.a = f'The glass is {wd}'; s.f = n // 2; s.k = ('hd', n); s.NM = ' '
    def ok(s): return True
    def ask(s, draw): return 'Draw the water. Make the glass half full.'
    def full(s, draw): return f'The water is at line {s.f}, in the middle.'
    def fin(s, a=None): return s.a
    def how(s): return [f'Count the spaces: [[{s.n}]]', f'Half of {s.n} is [[{s.f}]]', f'Draw the water at line [[{s.f}]]', f'Look. {s.a}']
    def one(s, H, f, col=False): return cup(75, 70, H - 20, f, s.n, '', col, half=col)
    def blank(s): return svg(130, s.one(130, 0))
    def key(s): return svg(130, s.one(130, s.f, True))
    def figs(s): return svg(150, s.one(150, 0)), svg(150, s.one(150, s.f, True))

# ------------------------------------------------------------------ which lesson has what
def lay(L, W, H, K=Lay, front=False): return lambda r, i: K(r.randint(*L), 1 if front and i in (5, 6) else r.randint(*W), r.randint(*H))
def stair(r, W, D, H):
    """towers that go down to the front and to the right"""
    st = [[0] * W for _ in range(D)]
    for d in reversed(range(D)):
        for c in range(W): st[d][c] = r.randint(1 if (d or W < 3) else 0, min(H, st[d + 1][c] if d + 1 < D else H, st[d][c - 1] if c else H) if min(H, st[d + 1][c] if d + 1 < D else H, st[d][c - 1] if c else H) >= 1 else 0) if min(st[d + 1][c] if d + 1 < D else H, st[d][c - 1] if c else H) > 0 else 0
    return st if all(map(any, st)) and all(any(st[d][c] for d in range(D)) for c in range(W)) else None
def cub(W, D, H):
    def f(r, i):
        if i in (5, 6): a, b = r.randint(3, 5), r.randint(2, 4); c, d = r.randint(1, a), r.randint(1, b); st = [[1 + (x < c and b - 1 - y < d) for x in range(a)] for y in range(b)]; return Cub(st, ((a, b), (c, d))) if a >= b and (c, d) != (a, b) and c * d > 1 else None
        st = stair(r, r.randint(*W), r.randint(*D), r.randint(*H)); return Cub(st) if st else None
    return f
def cubR(W, D, H): g = cub(W, D, H); return lambda r, i: (lambda s: s if s and (i > 4 or i == 0 and s.seen() < s.num or i and s.seen() < s.num) else None)(g(r, i))
def front(r, i): return FrontD(r.randint(6, 14)) if i in (5, 6) else Front(r.randint(2, 5), r.randint(1, 3), r.randint(6, 16))
def solid(r):
    if r.random() < .45: a, b, c = r.randint(1, 4), r.randint(1, 2), r.randint(1, 5); return block3(a, b, c) if a * b * c < 21 else None
    return stair(r, r.randint(2, 4), r.randint(1, 2), r.randint(2, 4))
def cmpv(r, i):
    if i in (5, 6): p = stair(r, r.randint(2, 3), r.randint(1, 2), r.randint(1, 3)); return CmpB(p, r.choice((-4, -3, -2, 2, 3, 4, 5))) if p else None
    p, q = solid(r), solid(r); return CmpV(p, q, (r.random() < .6) if i else True) if p and q else None
def diff(r, i):
    if i in (5, 6):
        n = [r.choice(((2, 2), (3, 2), (4, 2), (3, 3), (5, 2), (4, 3))) for _ in 'ab']; h = [r.randint(2, 4) for _ in 'ab']; p, q = (block3(*a, b) for a, b in zip(n, h)); return Diff(p, q, [(a[0] * a[1], b) for a, b in zip(n, h)]) if n[0] != n[1] and h[0] != h[1] else None
    p, q = (block3(r.randint(2, 4), r.randint(1, 3), r.randint(1, 4)) for _ in 'ab'); return Diff(p, q) if p != q else None
def can(r, i): C, R = r.choice(((4, 3), (4, 4), (5, 3), (5, 4), (6, 4))); return Can(Est(C, R, 0, 2, 0), r.randint(2, 6))
def box(L, W, H, us=('cm',)): return lambda r, i: Box(r.randint(*L), r.randint(*W), r.randint(*H), r.choice(us))
def boxm(r, i): return BoxM(r.randint(3, 10), r.randint(2, 6), r.randint(2, 9), 'hlw'[i % 3], r.choice(('cm', 'm')))
def more(k):
    def f(r, i): F = [r.randint(1, 6) for _ in range(k)]; w = r.choice(('more', 'less') if k == 2 else ('most', 'least')) if i else ('more', 0, 'most')[k - 2 if k == 2 else 2]; return (MoreD if i in (5, 6) else More)(F, w)
    return f
def halfg(r, i): n = r.choice((4, 6, 8)) if i in (5, 6, 7) else r.choice((4, 6)); return HalfD(n, 'half full') if i in (5, 6) else HalfG([r.randint(1, n) for _ in range(2)], n)
LIST = {
    'g4-cubic-centimetres': [(front, S), (cub((2, 4), (1, 2), (2, 3)), S), (lay((2, 5), (1, 3), (2, 4), front=True), RT)],
    'g4-compare-volume': [(cmpv, S), (diff, S), (cmpv, RT)],
    'g4-estimate-volume': [(can, S), (lay((3, 5), (2, 4), (3, 6), Fill), S), (can, RT)],
    'g5-volume-counting-cubes': [(lay((3, 6), (2, 4), (2, 5)), S), (cub((3, 4), (2, 3), (2, 4)), S), (cubR((3, 4), (2, 3), (2, 4)), RT)],
    'g5-volume-of-a-cuboid': [(box((3, 10), (2, 6), (2, 8), ('cm', 'm')), S), (boxm, S), (box((3, 10), (2, 6), (2, 8), ('cm', 'm')), RT)],
    'k-compare-volume': [(more(2), S), (halfg, S), (more(3), S)],
}
def lessons(): I_ = index(); return {s: lesson(s, L, I_[s]) for s, L in LIST.items()}
