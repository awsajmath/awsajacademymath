"""Mastery Practice, Grade 2: add and subtract in your head (13 lessons): 1s, 10s and 100s, across a 10 or a 100, jumps on a number
line, 100 as a whole, number bonds, inverse operations and 3 or 4 numbers. A class = one kind of problem, like in decops.py."""
from gf_kit import *

HOPS = {0: 'ten', 1: 'hundred'}
sg = lambda o: '+' if o == '+' else M


# ------------------------------------------------------------------ across a 10 or a 100: 2 jumps
class Br(K):
    """a + b or a - b across the next 10 (k = 0) or 100 (k = 1); the first jump goes to that number, or just past it"""
    def __init__(s, a, b, o, k):
        s.A, s.B, s.o, s.k = a, b, o, k; w = 10 ** k; d = a // w % 10; s.d = d; s.f = 1 if o == '+' else -1; s.x = (10 - d) * w if o == '+' else d * w; s.y = b - s.x; s.m = a + s.f * s.x; s.r = a + s.f * b; s.a = n(s.r); s.S = sg(o); s.e = f'{n(a)} {s.S} {n(b)}'
        s.title = f'{"Add" if o == "+" else "Subtract"} with 2 jumps'; s.to = f'{"next" if o == "+" else "last"} {HOPS[k]}'; s.nice = s.m % (w * 10) == 0
    def show(s): return s.e
    def ok(s): return s.x > 0 and s.y > 0 and 0 < s.r < 1000 and s.d
    def j(s): return ('Jump to the next ten' if s.f > 0 else 'Jump back to the ten') if not s.k else 'Jump into the next hundred' if s.f > 0 else 'Jump back to 0 tens'
    def how(s): return [f'{s.j()}: {n(s.A)} {s.S} [[{n(s.x)}]] = {n(s.m)}', f'Split the second number: {s.B} is {s.x} and [[{s.y}]]', f'Jump the rest: {n(s.m)} {s.S} {s.y} = [[{s.a}]]']
    def say(s): return f'I jump {"" if s.f > 0 else "back "}{s.x} to {n(s.m)}. / Then I jump {"" if s.f > 0 else "back "}{s.y} more.'
    def cv(s): b = '' if s.f > 0 else 'back '; return ([f'Build {n(s.A)} with base 10 blocks.', f'{"Add" if s.f > 0 else "Take away"} {s.x}. Now you have {n(s.m)}.', f'{"Add" if s.f > 0 else "Take away"} {s.y} more.'], [f'Draw a number line. Start at {n(s.A)}.', f'Jump {b}{s.x} to {n(s.m)}.', f'Jump {b}{s.y} more.'])
    def tools(s): w = 10 ** (s.k + 1); lo, hi = min(s.A, s.r) // w * w, -(-max(s.A, s.r) // w) * w; return [nl(lo, hi, 10 ** s.k, jumps=[[s.A, s.m, s.S + str(s.x)], [s.m, s.r, s.S + str(s.y)]]), b10(s.A, s.B, s.o), pv(s.A)]
    def pic0(s): return oline([s.A], [None, None], 50, up=s.f > 0)
    def figs(s): return oline([s.A, s.m], [s.S + str(s.x), None], up=s.f > 0), oline([s.A, s.m, s.r], [s.S + str(s.x), s.S + str(s.y)], hit=2)
    def cards(s):
        return [(s.j(), f'{{b:{n(s.A)}}} {s.S} {{y:{s.x}}} = {n(s.m)}.', oline([s.A, s.m], [s.S + str(s.x), None], hit=1, up=s.f > 0)), ('Split the second number', f'{{o:{s.B}}} is {{y:{s.x}}} and {{r:{s.y}}}.', bond(110, 34, s.B, s.x, s.y, OR, BL, RE, 46, 20, 18)), ('Jump the rest', f'{n(s.m)} {s.S} {{r:{s.y}}} = {{y:{s.a}}}. {{g:✓}}', oline([s.A, s.m, s.r], [s.S + str(s.x), s.S + str(s.y)], hit=2))], f'{s.e} is <b>not</b> {s.wrong()[0]}. ' + (f'You go past the {s.to}.' if s.f > 0 else 'Do not turn the digits around.'), f'“{s.S == "+" and "Add" or "Take away"} {s.x} first. Then {s.y} more: {s.a}.”'
    fix = 'Use 2 jumps.'
    def wrong(s):
        if s.f > 0: return n(s.r - 10 ** (s.k + 1)), f'forgot the new {HOPS[s.k]}'
        w = 10 ** s.k; return n(s.A - s.d * w + abs(s.d - s.B // w) * w), 'turned the digits around'


# ------------------------------------------------------------------ only one digit changes
class Pl(K):
    def __init__(s, a, d, k, o): s.A, s.d, s.k, s.o = a, d, k, o; s.f = 1 if o == '+' else -1; s.B = d * 10 ** k; s.r = a + s.f * s.B; s.a = n(s.r); s.S = sg(o); s.e = f'{n(a)} {s.S} {n(s.B)}'; s.c = a // 10 ** k % 10; s.t = s.c + s.f * d; s.title = f'{"Add" if o == "+" else "Subtract"} {10 ** k}s'
    def show(s): return s.e
    def ok(s): return 0 <= s.t < 10 and s.r > 0 and s.d
    def how(s): return [f'Find the place: {n(s.B)} is [[{s.d}]] {pn(s.k, s.d)}', f'{"Add" if s.f > 0 else "Subtract"} the {pn(s.k)}: {s.c} {s.S} {s.d} = [[{s.t}]]', f'Keep the other digits: [[{s.a}]]']
    def say(s): return f'Only the {pn(s.k)} digit changes. / The other digits stay the same.'
    def cv(s): W = 'Add' if s.f > 0 else 'Take away'; return ([f'Build {n(s.A)} with base 10 blocks.', f'{W} {u(s.d, s.k)}.', 'Read the new number.'], [f'Draw a place value chart. Write {n(s.A)}.', f'{W} {u(s.d, s.k)}.', 'Copy the digits that stay the same.'])
    def tools(s): return [pv(s.A), b10(s.A, s.B, s.o), nl(min(s.A, s.r) // 10 * 10, -(-max(s.A, s.r) // 10) * 10, 1 if s.k == 0 else 10, jumps=[[s.A, s.r, s.S + str(s.B)]])]
    def pic0(s): return pc(s.A, 22, h=44)
    def two(s, done=True):
        o = pc(s.A, 16, (s.k,), {s.k: BL}, 40); N = max(3 if s.A > 99 or s.r > 99 else 2, 1); w = 44; x = 110 - w * N / 2 + (N - 1 - s.k + .5) * w; o += arr(x, 66, x, 84, RE) + tx(x + (30 if s.k < 2 else 34), 80, s.S + str(s.d), 16, RE)
        q = {s.k: RE} if done else {}; t = f'{s.r:0{N}d}' if done else ' ' * N
        for i, c in enumerate(t):
            if done and s.r < 100 and N == 3 and i == 0: c = ''
            o += f'<rect x="{110 - w * N / 2 + i * w}" y="88" width="{w}" height="40" fill="{YE if N - 1 - i == s.k else "#fff"}" stroke="#444" stroke-width="1.6"/>' + tx(110 - w * N / 2 + (i + .5) * w, 118, c.strip(), 28, q.get(N - 1 - i, '#111'))
        return o
    def figs(s): return s.two(False), s.two()
    def cards(s):
        P_ = pn(s.k); return [('Find the place', (f'{{o:{n(s.B)}}} is {{o:{u(s.d, s.k)}}}. ' if s.k else f'{{o:{s.B}}} is {{o:{s.B} ones}}. ') + f'Look at the {{y:{P_}}}.', pc(s.A, 40, (s.k,), {s.k: BL})), (f'{"Add" if s.f > 0 else "Subtract"} the {P_}', f'{{b:{s.c}}} {s.S} {{o:{s.d}}} = {{r:{s.t}}} {pn(s.k, s.t)}.', lines((f'{s.c} {s.S} {s.d} = {s.t}', '#111', 1), z=34, y=84)), ('Keep the other digits', f'{s.e} = {{y:{s.a}}}. {{g:✓}}', s.two())], f'{s.e} is <b>not</b> {s.wrong()[0]}. {n(s.B)} is {u(s.d, s.k)}.', f'“Only the {P_} digit changes. {s.a}.”'
    fix = 'Find the place first.'
    def wrong(s):
        for j in ([1] if s.k == 0 else [s.k - 1]):
            c = s.A // 10 ** j % 10 + s.f * s.d
            if 0 <= c < 10: return n(s.A + s.f * s.d * 10 ** j), f'changed the {pn(j)}, not the {pn(s.k)}'
        return '', ''


class Miss(K):
    """a + ___ = r or a - ___ = r: one digit changed"""
    title = 'Find the missing number'
    def __init__(s, a, d, k, o): s.P = Pl(a, d, k, o); s.A, s.d, s.k, s.o, s.S, s.r, s.B = a, d, k, o, sg(o), s.P.r, s.P.B; s.a = n(s.B); s.e = s.fill('___')
    def show(s): return s.e
    def key(s): return s.P.e
    def ok(s): return s.P.ok()
    def text(s): return s.e
    def fill(s, v): return f'{n(s.A)} {s.S} {v} = {n(s.r)}'
    def fin(s): return s.fill(s.a)
    def sq(s): return s.fill('?')
    def how(s): c, t = s.P.c, s.P.t; return [f'Compare the numbers: from {n(s.A)} to [[{n(s.r)}]]', f'Find the digit that changes: [[{pn(s.k)}]], {c} to {t}', f'Write the number: [[{s.d}]] {pn(s.k, s.d)} is [[{s.a}]]']
    def say(s): return f'I see which digit changes. / It goes {"up" if s.o == "+" else "down"} by {s.d}.'
    def cv(s): return ([f'Build {n(s.A)} and {n(s.r)}.', 'Put one under the other.', f'Count the {pn(s.k)} that are different.'], ['Draw a place value chart.', f'Write {n(s.A)}. Write {n(s.r)} under it.', 'Circle the digit that changes.'])
    def tools(s): return [pw(s.r, [s.A, '?'], s.B), bm(s.r, [s.A, '?'], s.B), pv(s.A)] if s.o == '+' else [pw(s.A, ['?', s.r], s.B), bm(s.A, ['?', s.r], s.B), nl(min(s.A, s.r) // 100 * 100, (max(s.A, s.r) // 100 + 1) * 100, 10 ** max(s.k, 1), jumps=[[s.A, s.r, s.S + s.a]])]
    def pic0(s): return pc(s.A, 22, h=44)
    def figs(s): return s.P.two(False), s.P.two()
    def cards(s):
        c, t = s.P.c, s.P.t; return [('Compare the numbers', f'{{b:{n(s.A)}}} is first. {{r:{n(s.r)}}} is the end.', lines((n(s.A), BL), (n(s.r), RE), z=34, y=54, g=54)), ('Find the digit that changes', f'The {{y:{pn(s.k)}}} go from {{b:{c}}} to {{r:{t}}}. That is {{o:{s.d}}}.', s.P.two()), ('Write the number', f'{{o:{u(s.d, s.k)}}} is {{y:{s.a}}}. {{g:✓}}', lines((s.fin(), '#111', 1), z=26, y=82))], f'Do not write {s.d if s.k else s.d * 10}. The {pn(s.k)} changed, so it is {s.a}.', f'“The {pn(s.k)} go {"up" if s.o == "+" else "down"} by {s.d}. The missing number is {s.a}.”'


# ------------------------------------------------------------------ jumps of tens and ones
class Tj(Br):
    """tens first, then ones"""
    def __init__(s, a, b, o): s.A, s.B, s.o = a, b, o; s.f = 1 if o == '+' else -1; s.x = b // 10 * 10; s.y = b % 10; s.m = a + s.f * s.x; s.r = a + s.f * b; s.a = n(s.r); s.S = sg(o); s.e = f'{a} {s.S} {b}'; s.k = 0; s.title = f'{"Add" if o == "+" else "Subtract"} with jumps of tens and ones'
    def ok(s): return s.x and s.y and 0 < s.r < 100 and (s.A % 10 + s.y < 10 if s.f > 0 else s.A % 10 >= s.y)
    def how(s): return [f'Split the second number: {s.B} is [[{s.x}]] and [[{s.y}]]', f'Jump the tens: {s.A} {s.S} {s.x} = [[{s.m}]]', f'Jump the ones: {s.m} {s.S} {s.y} = [[{s.a}]]']
    def say(s): b = '' if s.f > 0 else 'back '; return f'{s.B} is {s.x} and {s.y}. / I jump {b}the tens first, then the ones.'
    def tools(s): lo, hi = min(s.A, s.r) // 10 * 10, -(-max(s.A, s.r) // 10) * 10; return [nl(lo, hi, 1, jumps=[[s.A, s.m, s.S + str(s.x)], [s.m, s.r, s.S + str(s.y)]]), b10(s.A, s.B, s.o), dict(k='hundred', shade=[s.A])]
    def cards(s): L = [s.S + str(s.x), s.S + str(s.y)]; return [('Split the second number', f'{{o:{s.B}}} is {{o:{s.x}}} and {{r:{s.y}}}.', bond(110, 34, s.B, s.x, s.y, OR, OR, RE, 46, 20, 18).replace(YE, LO)), ('Jump the tens', f'{{b:{s.A}}} {s.S} {{o:{s.x}}} = {{y:{s.m}}}.', oline([s.A, s.m], [L[0], None], hit=1, up=s.f > 0)), ('Jump the ones', f'{s.m} {s.S} {{r:{s.y}}} = {{y:{s.a}}}. {{g:✓}}', oline([s.A, s.m, s.r], L, hit=2))], f'Do not stop at {s.m}. Jump the {s.y} too.', f'“Jump {"" if s.f > 0 else "back "}{s.x}, then {s.y}. {s.e} = {s.a}.”'
    def wrong(s): return n(s.m), f'forgot the {s.y} ones'


# ------------------------------------------------------------------ make 100
class C100(K):
    title = 'Find the other part of 100'; fix = 'Make the next 10 first.'
    def __init__(s, a, back=False): s.A, s.back = a, back; s.x = -a % 10; s.m = a + s.x; s.y = 100 - s.m; s.r = 100 - a; s.a = n(s.r); s.e = s.fill('___')
    def fill(s, v): return f'{v} + {s.A} = 100' if s.back else f'{s.A} + {v} = 100'
    def show(s): return s.e
    def key(s): return min(s.A, s.r)
    def ok(s): return s.x and s.y
    def text(s): return s.e
    def sq(s): return s.fill('?')
    def fin(s): return s.fill(s.a)
    def how(s): return [f'Jump to the next ten: {s.A} + [[{s.x}]] = {s.m}', f'Jump to 100: {s.m} + [[{s.y}]] = 100', f'Add the 2 jumps: {s.x} + {s.y} = [[{s.a}]]']
    def say(s): return f'I jump to {s.m} first. / Then I jump to 100. / I add the 2 jumps.'
    def cv(s): return ([f'Shade {s.A} on a hundred square.', f'Count {s.x} to finish the row.', f'Count the full rows left: {s.y}.'], [f'Draw a number line from {s.A} to 100.', f'Jump {s.x} to {s.m}.', f'Jump {s.y} to 100.'])
    def tools(s): return [nl(s.A // 10 * 10, 100, 10, jumps=[[s.A, s.m, f'+{s.x}'], [s.m, 100, f'+{s.y}']])] + ([] if s.back else [dict(k='hundred', shade=[s.A])]) + [pw(100, [s.A, '?'], s.r)]
    def pic0(s): return oline([s.A, None, 100], [None, None], 50)
    def figs(s): return oline([s.A, s.m], [f'+{s.x}', None], up=True), oline([s.A, s.m, 100], [f'+{s.x}', f'+{s.y}'], y=60) + tx(110, 118, f'{s.x} + {s.y} = {s.a}', 20, BL)
    def cards(s): return [('Jump to the next ten', f'{{b:{s.A}}} + {{o:{s.x}}} = {s.m}.', oline([s.A, s.m], [f'+{s.x}', None], hit=1)), ('Jump to 100', f'{s.m} + {{r:{s.y}}} = 100.', oline([s.A, s.m, 100], [f'+{s.x}', f'+{s.y}'], hit=2)), ('Add the 2 jumps', f'{{o:{s.x}}} + {{r:{s.y}}} = {{y:{s.a}}}. {{g:✓}}', lines((f'{s.x} + {s.y} = {s.a}', '#111', 1), (f'{s.A} + {s.a} = 100', BL), z=25, y=58, g=50))], f'It is <b>not</b> {s.r + 10}. {s.A} + {s.r + 10} is 110.', f'“{s.A} and {s.a} make 100.”'
    def wrong(s): return n(s.r + 10), 'has 1 ten too many'

class W100(W):
    """a story with a whole of 100"""
    def __init__(s, b, t): W.__init__(s, 100, b, '-', t); s.b = b
    def ok(s): return s.b % 10 and s.b < 95
    def key(s): return min(s.b, 100 - s.b)
    def how(s): return ['Read and color: draw a bar', f'Make 100: {s.b} + [[{n(s.r)}]] = 100', f'Write the unit: [[{s.a}]]']
    def why(s): return f'The whole is 100. One part is {s.b}. / I find the other part.'
    def chart(s, name):
        c = C100(s.b); return chart(name, s.words(True), [('Read and color', 'Color the {b:whole amount} and the {o:part} we know. Draw a bar.', svg(130, s.bar())), ('Make 100', f'{{o:{s.b}}} + {{o:{c.x}}} = {c.m}. {c.m} + {{r:{c.y}}} = 100.', svg(130, oline([s.b, c.m, 100], [f'+{c.x}', f'+{c.y}']))), ('Write the unit', f'{c.x} + {c.y} = {c.a}. The answer is {{y:{s.a}}}. {{g:✓}}', svg(130, s.bar(q=False)))], f'Do not stop at the number. Write the unit: {s.a}.', f'“{s.b} and {c.a} make 100. The answer is {s.a}.”')


# ------------------------------------------------------------------ 1, 10 or 100 more or less
class Ml(K):
    q = 'm'
    def __init__(s, a, k, o): s.A, s.k, s.o = a, k, o; s.w = 10 ** k; s.f = 1 if o == '+' else -1; s.r = a + s.f * s.w; s.a = n(s.r); s.S = sg(o); s.N = 'more' if o == '+' else 'less'; s.e = f'{s.w} {s.N} than {n(a)}'; s.title = f'1, 10 or 100 {s.N}'
    def show(s): return s.e
    def key(s): return s.e
    def ok(s): return 0 < s.r < 1001 and s.A < 1000
    def text(s): return f'What is {s.e}?'
    def sq(s): return f'{n(s.A)} {s.S} {s.w} = ?'
    def fin(s): return f'{s.e} is {s.a}'
    def fill(s, v): return f'{s.e} is {v}'
    def how(s): return [f'Read the word: {s.N} means [[w|{"add" if s.f > 0 else "subtract"}]]', f'Find the place: look at the [[{pn(s.k)}]]', f'{"Add" if s.f > 0 else "Subtract"}: {n(s.A)} {s.S} {s.w} = [[{s.a}]]']
    def say(s): return f'{s.w} is 1 {pn(s.k, 1)}. / {s.N.capitalize()} means {"add" if s.f > 0 else "subtract"}.'
    def cv(s): W_ = 'Add' if s.f > 0 else 'Take away'; return ([f'Build {n(s.A)} with base 10 blocks.', f'{W_} 1 {pn(s.k, 1)}.', 'Read the new number.'], [f'Draw a place value chart. Write {n(s.A)}.', f'{W_} 1 in the {pn(s.k)} place.', 'Read the new number.'])
    def tools(s): return [pv(s.A), b10(s.A, s.w, s.o), nl(min(s.A, s.r) // 10 * 10, -(-max(s.A, s.r) // 10) * 10, 1 if s.k < 1 else 10, jumps=[[s.A, s.r, s.S + str(s.w)]])]
    def P(s): return Pl(s.A, 1, s.k, s.o)
    def easy(s): return s.P().ok() and s.r > 99
    def pic0(s): return pc(s.A, 22, h=44)
    def figs(s): return (s.P().two(False), s.P().two()) if s.easy() else (oline([s.A], [None], y=70, up=s.f > 0), oline([s.A, s.r], [s.S + str(s.w)], hit=1))
    def cards(s): return [('Read the word', f'{{y:{s.N.capitalize()}}} means {"add" if s.f > 0 else "subtract"}. {{o:{s.w}}} is 1 {pn(s.k, 1)}.', oline([s.A, None], [s.S + str(s.w)], up=s.f > 0)), ('Find the place', f'{{b:{s.P().c}}} is in the {{y:{pn(s.k)}}} place.', pc(s.A, 40, (s.k,), {s.k: BL})), ('Add' if s.f > 0 else 'Subtract', f'{{b:{s.P().c}}} {s.S} 1 = {{r:{s.P().t}}}. The answer is {{y:{s.a}}}. {{g:✓}}', s.P().two())], f'{s.w} is 1 {pn(s.k, 1)}. So look at the <b>{pn(s.k)}</b>, not at the other digits.', f'“{s.fin()}.”'

class Bk(Ml):
    """w more than ___ is t: go the other way"""
    title = 'Find the start number'
    def __init__(s, t, k, o): s.t, s.k, s.o = t, k, o; s.w = 10 ** k; s.f = 1 if o == '+' else -1; s.r = t - s.f * s.w; s.a = n(s.r); s.S, s.V = sg(o), M if o == '+' else '+'; s.N = 'more' if o == '+' else 'less'; s.e = s.fill('___'); s.A = t
    def fill(s, v): return f'{s.w} {s.N} than {v} is {n(s.t)}'
    def ok(s): return 0 < s.r < 1000 and s.t < 1000
    def text(s): return s.e + '.'
    def sq(s): return f'{n(s.t)} {s.V} {s.w} = ?'
    def fin(s): return s.fill(s.a)
    def how(s): return [f'Mark what you know: [[{n(s.t)}]] is the end', f'Go the other way: {n(s.t)} {s.V} {s.w} = [[{s.a}]]', f'Write and check: {s.a} {s.S} {s.w} = [[{n(s.t)}]]']
    def say(s): return f'I know the end, not the start. / I go the other way.'
    def cv(s): W_ = 'Take away' if s.f > 0 else 'Add'; return ([f'Build {n(s.t)} with base 10 blocks.', f'{W_} 1 {pn(s.k, 1)}.', 'Read the start number.'], [f'Draw a number line. Mark {n(s.t)}.', f'Jump {"back" if s.f > 0 else "on"} {s.w}.', 'Read where you land.'])
    def tools(s): return [nl(min(s.t, s.r) // 10 * 10, -(-max(s.t, s.r) // 10) * 10, 1 if s.k < 1 else 10, jumps=[[s.t, s.r, s.V + str(s.w)]]), b10(s.t, s.w, '-' if s.f > 0 else '+')]
    def way(s, done): x, y = (50, 170) if s.f > 0 else (170, 50); return f'<path d="M6 70H214" stroke="#222" stroke-width="2.2"/>' + ''.join(f'<path d="M{v} 63v14" stroke="#222" stroke-width="2.2"/>' for v in (x, y)) + tx(y, 100, n(s.t), 20, BL) + hl(x - 26, 82, 52, 25) + tx(x, 101, s.a if done else '?', 20) + arc(y, x, 62, True, s.V + str(s.w), RE)
    def pic0(s): return ''
    def P(s): return Pl(s.t, 1, s.k, '-' if s.f > 0 else '+')
    def figs(s): return s.way(False).split('<path d="M170 62')[0].split('<path d="M50 62')[0], s.way(True)
    def cards(s): return [('Mark what you know', f'{{b:{n(s.t)}}} is the end. We do not know the {{y:start}}.', s.figs()[0]), ('Go the other way', f'The start is {s.w} {"less" if s.f > 0 else "more"}. So {{r:{"subtract" if s.f > 0 else "add"} {s.w}}}.', s.way(True)), ('Write and check', f'{{y:{s.a}}} {s.S} {s.w} = {{b:{n(s.t)}}}. {{g:✓}}', lines((f'{n(s.t)} {s.V} {s.w} = {s.a}', '#111', 1), (f'{s.a} {s.S} {s.w} = {n(s.t)}', BL), z=22, y=58, g=50))], f'Do not {"add" if s.f > 0 else "subtract"} {s.w}. {n(s.t)} is the end, not the start.', f'“I know the end, so I go the other way: {s.a}.”'


# ------------------------------------------------------------------ number bonds for tens and hundreds
class Bo(K):
    def __init__(s, a, b, k, o, miss=False):
        s.i, s.j, s.k, s.o, s.miss = a, b, k, o, miss; w = 10 ** k; s.c = a + b if o == '+' else a - b; s.S = sg(o); s.A, s.B, s.r = a * w, b * w, s.c * w; s.a = n(s.B if miss else s.r); s.f = f'{a} {s.S} {b} = {s.c}'; s.e = f'{s.A} {s.S} {"___" if miss else s.B}' + (f' = {s.r}' if miss else ''); s.title = 'Find the missing part' if miss else f'{"Add" if o == "+" else "Subtract"} tens or hundreds'
    def show(s): return s.e
    def key(s): return (s.k, min(s.i, s.j), max(s.i, s.j), s.o) if s.o == '+' else (s.k, s.i, s.j, s.o)
    def ok(s): return 0 < s.c < 10 and s.i != s.j
    def text(s): return s.e + ('' if s.miss else ' =')
    def fill(s, v): return f'{s.A} {s.S} {v} = {s.r}' if s.miss else f'{s.A} {s.S} {s.B} = {v}'
    def sq(s): return s.fill('?')
    def fin(s): return s.fill(s.a)
    def how(s): v = s.j if s.miss else s.c; return ['Use the bond you know: ' + (f'{s.i} {s.S} [[{s.j}]] = {s.c}' if s.miss else f'{s.i} {s.S} {s.j} = [[{s.c}]]'), f'Say the place: [[{v}]] {pn(s.k, v)}', f'Write the number: {u(v, s.k)} is [[{s.a}]]']
    def say(s): return f'I use a bond I know: {s.f}. / The {pn(s.k)} work the same way.'
    def cv(s): B = 'rods' if s.k == 1 else 'flats'; return ([f'Take {s.i} {B[:-1] if s.i == 1 else B}: {s.A}.', f'{"Add" if s.o == "+" else "Take away"} {s.j}{" more" if s.o == "+" else ""}.' if not s.miss else f'Make {s.c}. What did you change?', f'Count the {pn(s.k)}.'], ['Draw a part-whole model for ' + s.f + '.', f'Write {pn(s.k)} after each number.', 'Write the numbers with zeros.'])
    def tools(s):
        w, p, q = (s.r, s.A, s.B) if s.o == '+' else (s.A, s.B, s.r)
        if not s.miss: x = [pv(s.A), b10(s.A, s.B, s.o)]; P_ = ('?', [p, q]) if s.o == '+' else (w, [p, '?'])
        else: x = []; P_ = (w, [s.A, '?']) if s.o == '+' else (w, ['?', s.r])
        v = s.B if s.miss else s.r; return [pw(*P_, v), bm(*P_, v)] + x[:1]
    def bd(s, big=True, q=True):
        m = 10 ** s.k if big else 1; w, p, r_ = (s.c, s.i, s.j) if s.o == '+' else (s.i, s.j, s.c); t = s.j if s.miss else s.c; hid = q and ('p' if s.o == '-' and s.miss else 'r' if s.miss or s.o == '-' else 'w'); v = [w * m, p * m, r_ * m]; i = {'w': 0, 'p': 1, 'r': 2}.get(hid)
        if i is not None: v[i] = '?'
        return bonds(v[0], v[1:], cols=(BL, OR) if s.o == '+' else (OR, BL), y=28) if v[0] != '?' else bonds('?', v[1:], y=28).replace('fill="#fff"', f'fill="{YE}"')
    def pic0(s): return ''
    def figs(s): return s.bd(q=True), s.bd(q=False)
    def cards(s):
        N = pn(s.k); return [('Use the bond you know', f'{{b:{s.i}}} {s.S} {{o:{s.j}}} = {{y:{s.c}}}.', s.bd(False, False)), ('Say the place', f'{{b:{u(s.i, s.k)}}} {"and" if s.o == "+" else "take away"} {{o:{u(s.j, s.k)}}} is {{y:{u(s.c, s.k)}}}.', s.bd(q=False)), ('Write the number', f'{{y:{u(s.j if s.miss else s.c, s.k)}}} is {{y:{s.a}}}. {{g:✓}}', lines((s.f, BL), (s.fin(), '#111', 1), z=22, y=56, g=52))], f'The answer is <b>not</b> {s.j if s.miss else s.c}. These are {N}.', f'“{s.f}, so {s.fin()}.”'


# ------------------------------------------------------------------ inverse operations
class Inv(K):
    q = 'm'
    """a fact with + ; find the subtraction (or the other way round)"""
    def __init__(s, a, b, o, sw=False): s.A, s.B, s.o = a, b, o; s.w = a + b; s.sw = sw; s.S = sg(o); s.known = f'{a} + {b} = {s.w}' if o == '-' else f'{s.w} {M} {b} = {a}'; s.e = f'{s.w} {M} {a if sw else b}' if o == '-' else f'{a} + {b}'; s.r = (b if sw else a) if o == '-' else s.w; s.a = n(s.r); s.title = 'Use a fact to subtract' if o == '-' else 'Use a fact to add'
    def show(s): return f'{s.known}. Find {s.e}.'
    def key(s): return min(s.A, s.B), max(s.A, s.B)
    def ok(s): return s.A > 5 and s.B > 5 and s.A != s.B and s.w < 100
    def text(s): return f'{s.known}<br>Find {s.e}.'
    def sq(s): return f'{s.e} = ?'
    def how(s): return [f'Draw the bar: the whole is [[{s.w}]]', f'Mark what you want: the [[w|{"other part" if s.o == "-" else "whole"}]]', f'Write the answer: {s.e} = [[{s.a}]]']
    def say(s): return f'The same 3 numbers make a fact family. / {"Subtract" if s.o == "-" else "Add"} is the opposite of {"add" if s.o == "-" else "subtract"}.'
    def cv(s): return ([f'Make {s.A} and {s.B} with cubes.', f'Put them together: {s.w}.', 'Take one part away. The other part is left.'], ['Draw a bar with 2 parts.', f'Write {s.A} and {s.B}. The whole is {s.w}.', 'Cover the number you want to find.'])
    def tools(s): t = s.A if s.sw else s.B; return [bm(s.w, [t, '?'], s.r), pw(s.w, [t, '?'], s.r), b10(s.w, t, '-')] if s.o == '-' else [bm('?', [s.A, s.B], s.w), pw('?', [s.A, s.B], s.w), b10(s.A, s.B, '+')]
    def bar(s, q, y=54): return two_bar(s.A, s.B, s.w, y, ('w' if s.o == '+' else 'b' if s.sw else 'a') if q else None)
    def figs(s): return s.bar(True), s.bar(False)
    def cards(s): return [('Draw the bar', f'The parts are {{b:{s.A}}} and {{o:{s.B}}}. The whole is {s.w}.', s.bar(False)), ('Mark what you want', f'We want {s.e}. ' + (f'Cover the {{y:{"second" if s.sw else "first"} part}}.' if s.o == '-' else 'Cover the {y:whole}.'), s.bar(True)), ('Write the answer', f'{s.e} = {{y:{s.a}}}. {{g:✓}}', lines((s.known, BL), (f'{s.e} = {s.a}', '#111', 1), z=24, y=56, g=52))], (f'When you subtract, start with the <b>whole</b>: {s.w}.' if s.o == '-' else f'Do not subtract again. The parts together make {s.w}.'), f'“The same 3 numbers make both facts. {s.e} = {s.a}.”'

class Chk(K):
    """a - b = c: check with an addition. Is it right?"""
    title = 'Check'; fix = 'Add back to check.'; swhy = 'I add back to check. / Then I compare.'
    def __init__(s, a, b): s.A, s.B = a, b; s.r = a - b; s.a = n(s.r); s.e = f'{a} {M} {b}'
    def show(s): return s.e
    def ok(s): return s.A % 10 != s.B % 10 and s.r > 10 and s.B > 10
    def cv(s): return ([f'Build {s.A} with base 10 blocks.', f'Take away {s.B}.', f'Put {s.B} back. Do you have {s.A}?'], [f'Draw a bar. The whole is {s.A}.', f'One part is {s.B}.', 'Add the 2 parts to check.'])
    def tools(s): return [bm(s.A, [s.B, '?'], s.r), col(s.A, s.B, '-'), b10(s.A, s.B, '-')]
    def figs(s): return two_bar(s.B, s.r, s.A, q='b'), two_bar(s.B, s.r, s.A, y=44) + tx(110, 116, f'{s.r} + {s.B} = {s.A}', 20, BL)
    def wrong(s): return n(s.r + 10), 'has 1 ten too many'

def backed(t):
    """the steps check with an addition too"""
    import re
    for p in t['finish'] + t['own']:
        a, b, c = map(int, re.search(r'says (\d+) − (\d+) = (\d+)', p['prompt']).groups()); p['how'] = [f'Solve it yourself: {a} {M} {b} = [[{a - b}]]', f'Compare: {c} + {b} = [[{b + c}]]. Is it {a}? [[{"Yes" if b + c == a else "No"}]]', p['how'][2]]
    return t

class St(K):
    """___ - b = c or ___ + b = c"""
    title = 'Find the first number'
    def __init__(s, x, b, o): s.x, s.B, s.o = x, b, o; s.f = 1 if o == '+' else -1; s.c = x + s.f * b; s.a = n(x); s.r = x; s.S, s.V = sg(o), M if o == '+' else '+'; s.e = s.fill('___')
    def show(s): return s.e
    def ok(s): return 10 < s.c < 100 and 10 < s.x < 100 and s.B > 5 and s.c != s.B
    def fill(s, v): return f'{v} {s.S} {s.B} = {s.c}'
    def text(s): return s.e
    def sq(s): return s.fill('?')
    def fin(s): return s.fill(s.a)
    def how(s): return [f'Mark what you know: the end is [[{s.c}]]', f'Go back: {s.c} {s.V} {s.B} = [[{s.a}]]', f'Write and check: {s.a} {s.S} {s.B} = [[{s.c}]]']
    def say(s): return f'I know the end, not the start. / I use the opposite: {s.V} {s.B}.'
    def cv(s): return ([f'Build {s.c} with base 10 blocks.', f'{"Take away" if s.f > 0 else "Put back"} {s.B}.', 'Read the start number.'], ['Draw a bar with 2 parts.', f'Write {s.B} and {s.c} on it.', 'Put ? on the number you do not know.'])
    def tools(s): return ([bm(s.c, ['?', s.B], s.x), pw(s.c, ['?', s.B], s.x), b10(s.c, s.B, '-')] if s.f > 0 else [bm('?', [s.B, s.c], s.x), pw('?', [s.B, s.c], s.x), b10(s.c, s.B, '+')])[:2]
    def loop(s, done, y=62): a = s.a if done else '?'; return hl(18, y, 52, 32) + tx(44, y + 24, a, 24) + hl(150, y, 52, 32, LB) + tx(176, y + 24, s.c, 24, BL) + arc(50, 170, y - 4, True, f'{s.S} {s.B}', OR) + (arc(170, 50, y + 36, False, f'{s.V} {s.B}', RE) if done else '')
    def figs(s): return s.loop(False, 48), s.loop(True, 48)
    def cards(s): return [('Mark what you know', f'The end is {{b:{s.c}}}. We do not know the {{y:start}}.', s.loop(False, 54)), ('Go back', f'The opposite of {{o:{s.S} {s.B}}} is {{r:{s.V} {s.B}}}.', s.loop(True, 54)), ('Write and check', f'{{y:{s.a}}} {s.S} {s.B} = {{b:{s.c}}}. {{g:✓}}', lines((f'{s.c} {s.V} {s.B} = {s.a}', '#111', 1), (s.fin(), BL), z=24, y=56, g=52))], f'Do not {"add" if s.f > 0 else "subtract"} {s.B} again. Use the opposite.', f'“I go back. {s.c} {s.V} {s.B} = {s.a}.”'


# ------------------------------------------------------------------ 3 or 4 numbers
class Many(K):
    def __init__(s, L): s.L = L; s.t = sum(v // 10 for v in L); s.o = sum(v % 10 for v in L); s.r = sum(L); s.a = n(s.r); s.e = ' + '.join(map(str, L)); s.title = f'Add {len(L)} numbers'
    def show(s): return s.e
    def key(s): return tuple(sorted(s.L))
    def ok(s): return s.r < 100 and len(set(s.L)) == len(s.L) and all(v % 10 for v in s.L)
    def how(s): return [f'Add the tens: {" + ".join(str(v // 10) for v in s.L)} = [[{s.t}]] tens', f'Add the ones: {" + ".join(str(v % 10) for v in s.L)} = [[{s.o}]]', f'Put them together: {s.t * 10} + {s.o} = [[{s.a}]]']
    def say(s): return 'I add all the tens. / Then I add all the ones. / I put them together.'
    def cv(s): return (['Build each number with base 10 blocks.', 'Put all the tens together. Put all the ones together.', 'Exchange 10 ones for 1 ten.' if s.o > 9 else 'Count the tens and the ones.'], [f'Draw a bar with {len(s.L)} parts.', 'Write a number in each part.', 'Add the tens, then the ones.'])
    def tools(s): return [bm('?', s.L, s.r), dict(k='column', op='+', rows=s.L, mode='steps'), pw('?', s.L, s.r)]
    def bar(s, q, y=54):
        o, x = '', 10; k = sum(max(v, 14) for v in s.L)
        for i, v in enumerate(s.L): w = 200 * max(v, 14) / k; o += rect(x, w, y, 38, [LB, LO, HH, '#E3D7F3'][i], str(v), [BL, OR, GR, '#6A3FA0'][i], 18); x += w
        return o + top(10, 210, y - 6, '?' if q else s.a, q=q)
    def figs(s): return s.bar(True), s.bar(False)
    def grid(s, tens, ones):
        k = len(s.L); g = 21 if k == 4 else 25; o = tx(74, 16, 'tens', 13, BL) + tx(146, 16, 'ones', 13, OR); 
        if tens: o += hl(56, 20, 36, g * k + 2, LB)
        if ones: o += hl(128, 20, 36, g * k + 2, LO)
        for i, v in enumerate(s.L): o += tx(74, 20 + g * (i + .8), v // 10, 19, BL) + tx(146, 20 + g * (i + .8), v % 10, 19, OR)
        y = 24 + g * k; o += f'<path d="M50 {y}H170" stroke="#111" stroke-width="2"/>' + (tx(74, y + 19, s.t, 19) if tens else '') + (tx(146, y + 19, s.o, 19) if ones else ''); return o
    def cards(s): return [('Add the tens', f'{{b:{" + ".join(str(v // 10) for v in s.L)}}} = {{y:{s.t} tens}}. That is {s.t * 10}.', s.grid(1, 0)), ('Add the ones', f'{{o:{" + ".join(str(v % 10) for v in s.L)}}} = {{y:{s.o} ones}}.', s.grid(1, 1)), ('Put them together', f'{s.t * 10} + {s.o} = {{y:{s.a}}}. {{g:✓}}', lines((f'{s.t * 10} + {s.o}', '#111'), (f'= {s.a}', '#111', 1), z=30, y=56, g=50))], (f'{s.o} ones is 1 ten and {s.o - 10} ones. Do <b>not</b> write {s.t}{s.o}.' if s.o > 9 else 'Do not leave a number out. Add <b>all</b> of them.'), f'“{s.t} tens and {s.o} ones make {s.a}.”'

class ManyW(Many):
    """a story with 3 amounts"""
    q = True
    def __init__(s, L, t): Many.__init__(s, L); s.st = t; s.un = t[1]; s.num = s.a; s.a = f'QR {s.r}' if s.un == 'QR' else f'{s.r} {s.un}'
    def words(s, c):
        t = s.st[0]
        for k, v, w in zip('abc', s.L, 'bog'): t = t.replace('QR {' + k + '}', '{' + w + f':QR {v}' + '}' if c else f'QR {v}').replace('{' + k + '}', '{' + w + f':{v}' + '}' if c else str(v))
        return t + ' ' + ('{y:' + s.st[2] + '}' if c else s.st[2])
    def how(s): return ['Read and color: draw a bar', f'Add: {s.e} = [[{s.num}]]', f'Write the unit: [[{s.a}]]']
    def chart(s, name): return chart(name, s.words(True), [('Read and color', 'Color the {b:first}, the {o:second} and the {g:third} amount.', svg(130, s.bar(True))), ('Add', f'Tens: {s.t}. Ones: {s.o}. {s.t * 10} + {s.o} = {{y:{s.num}}}.', svg(130, s.grid(1, 1))), ('Write the unit', f'Look at the question again. The answer is {{y:{s.a}}}. {{g:✓}}', svg(130, s.bar(False)))], 'Do not leave a number out. The story has <b>3 amounts</b>.', f'“{s.e} = {s.num}. The answer is {s.a}.”')
def wordM(s, done=0):
    p = P_(s.words(bool(done)), s.how(), s.a, s.tools(), ('I put 3 amounts together, / so I add.', f'{s.e} = [{s.num}]. / The answer is [{s.a}].'), s.cv(), q=True, done=done, pic=svg(130, s.bar(True)) if done else ''); return fig(summed(p, f'{s.e} = ?', s.num, f'{s.e} = {s.num}.'), *s.figs())
from content import P as P_


# ------------------------------------------------------------------ the stories
ONE_P = [('Amna has {a} dh. Amna gets {b} dh more.', 'How much does Amna have now?', 'dh'), ('A bus has {a} people. {b} more people get on.', 'How many people are there now?', 'people'), ('Ali has {a} stickers. Ali gets {b} more.', 'How many stickers does Ali have now?', 'stickers'), ('A farm has {a} sheep. It buys {b} more sheep.', 'How many sheep are there now?', 'sheep'),
         ('Noor reads {a} pages. Then Noor reads {b} more pages.', 'How many pages in all?', 'pages'), ('A box has {a} red pens and {b} blue pens.', 'How many pens in all?', 'pens'), ('A plant is {a} cm tall. It grows {b} cm.', 'How tall is it now?', 'cm')]
ONE_M = [('Omar has {a} dh. Omar buys a sticker for {b} dh.', 'How much is left?', 'dh'), ('A shop has {a} dates. It sells {b} dates.', 'How many dates are left?', 'dates'), ('A bus has {a} people. {b} people get off.', 'How many people are left?', 'people'), ('A ribbon is {a} cm long. Sara cuts off {b} cm.', 'How long is it now?', 'cm'),
         ('A class has {a} books. Students take {b} books.', 'How many books are left?', 'books'), ('A tree has {a} birds. {b} birds fly away.', 'How many birds are left?', 'birds'), ('Reem has {a} beads. Reem uses {b} beads.', 'How many beads are left?', 'beads')]
TEN_P = [('Huda has QR {a}. Huda gets QR {b} more.', 'How much does Huda have now?', 'QR'), ('A school has {a} chairs. It buys {b} more chairs.', 'How many chairs are there now?', 'chairs'), ('A farm sells {a} eggs on Sunday and {b} eggs on Monday.', 'How many eggs in all?', 'eggs'), ('A shop has {a} red balls and {b} blue balls.', 'How many balls in all?', 'balls'),
         ('Hamad scores {a} points. Then Hamad scores {b} more points.', 'How many points in all?', 'points'), ('A bus drives {a} km. Then it drives {b} km more.', 'How far does it drive in all?', 'km'), ('A library has {a} books. It gets {b} more books.', 'How many books are there now?', 'books')]
TEN_M = [('Huda has QR {a}. Huda spends QR {b}.', 'How much is left?', 'QR'), ('A shop has {a} dates. It sells {b} dates.', 'How many dates are left?', 'dates'), ('A hall has {a} seats. {b} seats are full.', 'How many seats are empty?', 'seats'), ('A rope is {a} cm long. Yusuf cuts off {b} cm.', 'How long is it now?', 'cm'),
         ('A school has {a} pencils. Students use {b} pencils.', 'How many pencils are left?', 'pencils'), ('A book has {a} pages. Mariam reads {b} pages.', 'How many pages are left?', 'pages'), ('A tank has {a} L of water. {b} L are used.', 'How much water is left?', 'L')]
HUN = [('A bus has {a} seats. {b} seats are full.', 'How many seats are empty?', 'seats'), ('Sara has QR {a}. Sara spends QR {b}.', 'How much is left?', 'QR'), ('A book has {a} pages. Ali reads {b} pages.', 'How many pages are left?', 'pages'), ('A ribbon is {a} cm long. Reem cuts off {b} cm.', 'How long is it now?', 'cm'),
       ('A box has {a} beads. {b} beads are red. The rest are blue.', 'How many beads are blue?', 'beads'), ('A farm has {a} eggs. It sells {b} eggs.', 'How many eggs are left?', 'eggs'), ('A race is {a} m long. Hamad runs {b} m.', 'How many meters are left?', 'm')]
THREE = [('Noor plants {a} roses, {b} tulips and {c} lilies.', 'flowers', 'How many flowers in all?'), ('A shop sells {a} apples, {b} oranges and {c} bananas.', 'pieces', 'How many pieces of fruit in all?'), ('A cap costs QR {a}. A book costs QR {b}. A bag costs QR {c}.', 'QR', 'How much do they cost in all?'), ('Class A has {a} students. Class B has {b}. Class C has {c}.', 'students', 'How many students in all?'),
         ('Ali scores {a} points, then {b} points, then {c} points.', 'points', 'How many points in all?'), ('A farm has {a} sheep, {b} goats and {c} camels.', 'animals', 'How many animals in all?'), ('Sara reads {a} pages, then {b} pages, then {c} pages.', 'pages', 'How many pages in all?')]
half = lambda A, B: [B[0], A[0], B[1], A[2], B[3], A[4], B[5]]

LIST = ['g2-add-1s-across-a-10', 'g2-add-10s-across-a-100', 'g2-subtract-1s-across-a-10', 'g2-subtract-10s-across-a-100', 'g2-add-and-subtract-1s', 'g2-add-and-subtract-10s', 'g2-add-and-subtract-100s',
        'g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones', 'g2-complements-to-100', 'g2-find-1-10-or-100-more-or-less', 'g2-apply-number-bonds-within-10', 'g2-inverse-operations', 'g2-add-up-to-four-two-digit-numbers']


def lesson(slug, info):
    m = Maker(slug, info); R = m.r.randrange; pm = lambda: m.r.choice('+-')
    if 'across' in slug:
        o = '+' if '-add-' in slug else '-'; k = 0 if '1s' in slug else 1
        sm = lambda: Br(R(24, 99), R(3, 10), o, 0); bg = lambda: Br(R(121, 990), R(3, 10), o, 0); tn = lambda: Br(R(12, 96) * 10 if m.r.random() < .4 else R(121, 970), R(3, 10) * 10, o, 1)
        ways = [sm, sm, bg, sm, bg, bg] if k == 0 else [tn] * 6; f = lambda s: s.y > 0 and s.r > 10; nice = lambda s: s.x != s.y and s.x // 10 ** k > 1 and s.y // 10 ** k > 1
        def mk(t): b = m.pick(sm if k == 0 and m.r.random() < .6 else bg if k == 0 else tn); m.seen.discard(b.key()); return W(b.A, b.B, o, t) if (t[2], b.A > 99) != ('dh', True) and not ((t[2] in ('people', 'birds', 'sheep', 'cm') or 'class' in t[0]) and k == 0 and b.A > 99) else None
        c = m.three(ways, lambda s: nice(s) and s.nice, f); st = {('+', 0): ONE_P, ('-', 0): ONE_M, ('+', 1): TEN_P, ('-', 1): TEN_M}[o, k]
        ty = [c, m.rt(bg if k == 0 else tn, nice), m.stories('Solve a word problem', st, mk)]; ex = [m.one(bg if k == 0 else tn), word(m.pick(lambda: mk(st[2 if k else 4])))]
    elif slug in ('g2-add-and-subtract-1s', 'g2-add-and-subtract-10s', 'g2-add-and-subtract-100s'):
        k = {'-1s': 0, '10s': 1, '00s': 2}[slug[-3:]]
        def g(C, o, big=1): return lambda: C(R(111, 990), R(2, 9 if k < 2 else 8), k, o)
        clear = lambda s: s.A // 10 ** k % 10 and len(set(str(s.A))) == 3 and '0' not in str(s.A) and s.wrong()[0]; ro = lambda s: s.r > 99 or k == 2
        ty = [m.three(g(Pl, '+'), clear), m.three(g(Pl, '-'), lambda s: clear(s) and s.r > 99, ro)]
        if k == 1: ty.append(m.rt(lambda: g(Pl, pm())(), lambda s: clear(s) and s.r > 99, ro))
        else: ty.append(m.three(lambda: g(Miss, pm())(), lambda s: s.o == '+' and '0' not in str(s.r), lambda s: s.r > 99 and s.P.t))
        ex = [m.one(g(Pl, '+')), m.one(g(Pl, '-') if k == 1 else g(Miss, '-'), ro if k == 1 else lambda s: s.r > 99)]
    elif 'jumps' in slug:
        g = lambda o: lambda: Tj(R(12, 99), R(11, 60), o); nice = lambda s: s.x // 10 != s.y and s.x > 10 and s.y > 1
        def mk(t): o = '+' if t in ONE_P + TEN_P else '-'; b = m.pick(g(o)); m.seen.discard(b.key()); w = W(b.A, b.B, o, t); w.mixed = True; return w
        st = half(ONE_P, TEN_M); ty = [m.three(g('+'), nice), m.three(g('-'), nice, lambda s: s.r > 9), m.stories('Solve a word problem', st, mk)]; ex = [m.one(g('+')), m.one(g('-'))]
    elif 'complements' in slug:
        g = lambda: C100(R(11, 90), m.r.random() < .3); f0 = lambda s: not s.back
        ty = [m.three(g, lambda s: f0(s) and s.x > 1 and s.y > 10 and s.A > 20), m.rt(lambda: C100(R(11, 90))), m.stories('Solve a word problem', HUN, lambda t: W100(R(12, 95), t))]; ex = [m.one(g), word(m.pick(lambda: W100(R(12, 95), ('A bus has {a} seats. {b} people sit down.', 'How many seats are empty?', 'seats'))))]
    elif 'more-or-less' in slug:
        turn = []
        def g(C, o):
            def f():
                k = [1, 0, 2, 1, 0, 2, 1][len(m.seen) % 7]; a = R(101, 990); hard = len(m.seen) % 3 == 2
                if hard and k < 2: w = 10 ** (k + 1); a = a // w * w + (w - 10 ** k if (o == '+') == (C is Ml) else 0) + (R(0, 10) if k else 0)
                return C(a, k, o)
            return f
        c = lambda s: s.k == 1 and len(set(str(s.A))) == 3 and '0' not in str(s.A) + s.a and s.P().ok()
        ty = [m.three(g(Ml, '+'), c), m.three(g(Ml, '-'), c), None]; q = [0]
        def bk(): return g(Bk, '+-'[len(m.seen) % 2])()
        s = m.pick(lambda: Bk(R(120, 990), 1, '+'), c); ty[2] = m.T(s.title, chA(s), lambda i: prob(m.pick(bk), 1 - i, True), lambda i: prob(m.pick(bk))); ex = [m.one(g(Ml, '-')), m.one(bk)]
    elif 'bonds' in slug:
        def g(o, miss=False): return lambda: (lambda a, b, k: Bo(a, b, k, o, miss))(R(1, 10), R(1, 9), 1 + len(m.seen) % 2)
        ty = [m.three(g('+'), lambda s: s.i > 1 and s.j > 1), m.three(g('-'), lambda s: s.j > 1 and s.c > 1 and s.j != s.c, lambda s: s.j > 1), m.three(lambda: g(pm(), True)(), lambda s: s.o == '+', lambda s: s.i > 1 and s.j > 1)]; ex = [m.one(g('+')), m.one(g('-'))]
    elif 'inverse' in slug:
        g = lambda o: lambda: Inv(R(6, 60), R(6, 50), o, m.r.random() < .5); two_o = [g('-'), g('-'), g('-'), g('+'), g('-'), g('+')]; c = m.pick(g('-'), lambda s: not s.sw and s.A > 20 and 10 < s.B < s.A)
        ty = [m.T('Use a fact you know', chA(c).replace(c.title, 'Use a fact you know'), lambda i: prob(m.pick(two_o[i]), 1 - i), lambda i: prob(m.pick(two_o[i + 2]))), backed(m.rt(lambda: Chk(R(41, 99), R(12, 60)))), m.three(lambda: St(R(15, 95), R(7, 50), pm()), lambda s: s.o == '-')]
        ex = [m.one(g('-')), m.one(lambda: St(R(15, 95), R(7, 50), '-'))]
    else:
        g = lambda k: lambda: Many([R(11, 45 if k == 3 else 36) for _ in range(k)]); ten = lambda s: s.o > 9; small = lambda s: s.o < 10; ways = []
        x3 = [small, small, ten, small, ten, ten]; x4 = [small, ten, small, ten, ten, ten]; T4 = lambda k, x, c: (lambda s: m.T(s.title, chA(s), lambda i: prob(m.pick(g(k), x[i]), 1 - i, True), lambda i: prob(m.pick(g(k), x[i + 2]))))(m.pick(g(k), c))
        ty = [T4(3, x3, small), T4(4, x4, lambda s: 10 < s.o < 20), m.stories('Solve a word problem', THREE, lambda t: ManyW([R(11, 45) for _ in range(3)], t), lambda s: s.o < 10, wordM)]
        ex = [m.one(g(4), ten), wordM(m.pick(lambda: ManyW([R(11, 45) for _ in range(3)], ('A box has {a} red pens, {b} blue pens and {c} black pens.', 'pens', 'How many pens in all?'))))]
    return m.lesson(ty, ex)


def lessons(): I_ = index(); return {s: lesson(s, I_[s]) for s in LIST}
