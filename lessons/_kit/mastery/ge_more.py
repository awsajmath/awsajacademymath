"""Mastery Practice, Grade 1: money in riyals and dirhams, minutes, lengths, mass, volume and the first fractions. See ge_core.py."""
from ge_core import *
from ge_core import L as Les
from ge_num import Ord, X, sg, WD
from ge_ops import Bond, hops3
from ge_groups import Db
from decops import two_bar, qr as qr_

def U(v, u): return f'QR {v}' if u == 'QR' else f'{v} {u}'
UN = {'cm': 'centimeters', 'm': 'meters', 'g': 'grams', 'kg': 'kilograms', 'mL': 'milliliters', 'L': 'liters', 'dh': 'dirhams', 'QR': 'riyals'}
def ends(*v): lo = min(v) // 10 * 10; return lo, max(-(-max(v) // 10) * 10, lo + 10)
def line_(*v):
    """a number line that holds all the numbers v, with no jumps"""
    lo, hi = ends(*v); return dict(k='numberline', **{'from': lo}, to=hi, step=1 if hi - lo <= 30 else 10, jumps=[])


# ------------------------------------------------------------------ + and − with a unit
class Un(G):
    def __init__(s, a, o, b, u): s.A, s.B, s.o, s.u = a, b, o, u; s.S = '+' if o == '+' else M; s.r = a + b if o == '+' else a - b; s.a = U(s.r, u); s.e = f'{U(a, u)} {s.S} {U(b, u)}'; s.w = 'Add' if o == '+' else 'Subtract'; s.title = f'{s.w} ' + {'QR': 'money', 'dh': 'money', 'cm': 'lengths', 'm': 'lengths', 'g': 'masses', 'kg': 'masses'}.get(u, 'volumes')
    def ok(s): return s.r > 0 and s.r <= 100 and s.A != s.B
    def key(s): return (s.o, *sorted((s.A, s.B)), s.u) if s.o == '+' else (s.o, s.A, s.B, s.u)
    def lv(s): return (s.A % 10 + s.B % 10 > 9) * 200 + (s.A % 10 > 0 or s.B % 10 > 0) * 100 * (s.r > 20) + s.r
    def show(s): return s.e
    def sq(s): return f'{s.A} {s.S} {s.B} = ?'
    def parts(s): return s.B // 10 * 10, s.B % 10
    def how(s):
        return [f'Look at the unit: both are [[{s.u}]]', f'{s.w} the numbers: {s.A} {s.S} {s.B} = [[{s.r}]]', f'Write the unit: [[{s.a}]]']
    def say(s): return f'Both amounts are in {UN[s.u]}. / So I can {"add" if s.o == "+" else "subtract"} the numbers.'
    def cv(s): return ([f'Make {s.A} with base 10.', f'{"Add" if s.o == "+" else "Take away"} {s.B}.', 'Read the number. Say the unit.'], ['Draw a bar with 2 parts.', f'Write {s.A} and {s.B} on it.', 'Put ? on the part you do not know.'])
    def tools(s):
        A, B, r = s.A, s.B, s.r; t = [bar(mode='partwhole', whole='?', parts=[A, B], answer=r) if s.o == '+' else bar(mode='partwhole', whole=A, parts=[B, '?'], answer=r)]
        if max(A, r) <= 20: return t + [nl([A, r], 0, 20), pw('?', [A, B], r) if s.o == '+' else pw(A, [B, '?'], r)]
        return t + [b10(A, B, s.o)] + ([col(s.o, A, B)] if A > 9 and B > 9 and (A % 10 or B % 10) and A < 100 else [nl([A, r], 0, 100, 10)] if A % 10 == 0 and B % 10 == 0 else [])
    def bar(s, q, y=46): return two_bar(s.A, s.B, s.r, y, 'w' if q else None) if s.o == '+' else two_bar(s.B, s.r, s.A, y, 'b' if q else None).replace(LB, '@1').replace(LO, LB).replace('@1', LO).replace(f'fill="{BL}"', '@2').replace(f'fill="{OR}"', f'fill="{BL}"').replace('@2', f'fill="{OR}"')
    def figs(s): return s.bar(True) + tx(110, 118, f'in {s.u}', 18), s.bar(False) + tx(110, 118, s.fin(), min(20, 205 / len(s.fin()) / .54))
    def cards(s):
        A, B, S, r = s.A, s.B, s.S, s.r; t, u = s.parts(); f = (lambda x, y: x + y) if s.o == '+' else (lambda x, y: x - y); n_ = UN[s.u]
        two = [(f'{A} {S} {t} = {f(A, t)}', '#111'), (f'{f(A, t)} {S} {u} = {r}', '#111', 1)] if t and u and A % 10 + B % 10 else [(f'{A} {S} {B}', '#111'), (f'= {r}', '#111', 1)]
        w = f'{"Add" if s.o == "+" else "Take away"} the tens. Then {"add" if s.o == "+" else "take away"} the ones.' if len(two[0][0]) > 8 and t and u else f'{A // 10} tens {S} {s_(B // 10, "ten")} = {s_(r // 10, "ten")}.' if A % 10 == 0 == B % 10 else f'{{b:{A}}} {S} {{o:{B}}} = {{y:{r}}}.'
        return [('Look at the unit', f'Both amounts are in {{y:{n_}}}. So we can {"add" if s.o == "+" else "subtract"}.', s.bar(True, 60)), (f'{s.w} the numbers', w, lines(*two, z=26, y=56, g=50)), ('Write the unit', f'The answer is {{y:{s.a}}}. {{g:✓}}', s.bar(False, 60))], f'Do not write only {r}. Write the unit: {s.a}.', f'“{A} {n_} {"and" if s.o == "+" else "take away"} {B} {n_} {"make" if s.o == "+" else "is"} {r} {n_}.”'
    fix = 'Subtract the smaller number.'
    def wrong(s): return U(s.r + 10, s.u), 'counted 1 ten too many'
class DbU(Db):
    """double or half of a measure"""
    def __init__(s, n, half, u): Db.__init__(s, n, half); s.u = u; s.a = f'{s.r} {u}'; s.title = 'Double and halve lengths'; s.x = s.e; s.e = f'{s.w} {s.v} {u}'
    def text(s): return f'What is {s.e[0].lower() + s.e[1:]}?'
    def how(s): n = s.v; return [f'Take the number: [[{n}]]', f'Make 2 equal groups: ' + (f'[[{s.r}]] and [[{s.r}]]' if s.w == 'Half of' else f'{n} and [[{n}]]'), f'Write the answer: [[{s.a}]]']
    def cards(s): c = Db.cards(s)[0]; n, u, v = s.n, s.u, s.v; return [c[0], ('Make 2 equal groups', c[1][1], c[1][2]), ('Write the answer', (f'Half is 1 group: {{y:{s.a}}}.' if s.h else f'Double is both groups: {{y:{s.a}}}.') + ' {g:✓}', lines((f'{v} ÷ 2' if s.h else f'{n} + {n}', '#111'), (f'= {s.a}', '#111', 1), z=30, y=56, g=50))], '<b>Half</b> is 1 of the 2 groups. <b>Double</b> is both groups.', f'“{n} {UN[u]} and {n} {UN[u]} make {2 * n} {UN[u]}.”'
class Two(W2):
    """a, then b more or less, then both together: t uses {a} and {b}"""
    def __init__(s, a, o, b, t): W2.__init__(s, a, o, b, '+', a, t)
    def ok(s): return s.m > 0 and s.r <= 100 and len({s.A, s.B, s.m, s.r}) == 4


# ------------------------------------------------------------------ change
class Sub(Bond):
    """100 dh − a dh"""
    def __init__(s, a): Bond.__init__(s, a, 100, 'qr', 3); s.title = 'Subtract from 100 dh'
    def lv(s): return s.A % 10 > 0
    def tools(s): return Bond.tools(s)[1:] + [nl([100, s.r], 0, 100, 10 if s.A % 10 == 0 else 5 if s.A % 5 == 0 else 1)]
    def cards(s): c, w, y = Bond.cards(s); return c, w, f'“{s.A} and {s.r} make 100. So 100 take away {s.A} is {s.r}.”'
class Ch(G):
    """change from QR 1"""
    q = True; title = 'Find change from QR 1'
    def __init__(s, a, w, t): s.A, s.w, s.t = a, w, t; s.r = 100 - a; s.a = f'{s.r} dh'; s.e = ''
    def ok(s): return 0 < s.r < 100
    def key(s): return s.A
    def lv(s): return s.A % 10 > 0
    def words(s, c): f = lambda k, v: '{' + k + ':' + v + '}' if c else v; Q = f'How much change does {s.w} get?'; return f'{s.t} costs {f("o", str(s.A))} dh. {s.w} pays with {f("b", "QR 1")}. ' + f('y', Q)
    def text(s): return s.words(False)
    def show(s): return s.words(True)
    def sq(s): return f'100 {M} {s.A} = ?'
    def fin(s): return f'{s.w} gets {s.a}'
    def how(s): return ['Change QR 1: [[100]] dh', f'Count on to 100: {s.A} + [[{s.r}]] = 100', f'Write the change: [[{s.a}]]']
    def say(s): return f'QR 1 is 100 dh. / Change is the money that comes back, so I subtract {s.A}.'
    def cv(s): return (['Change QR 1 for coins that make 100 dh.', f'Take away {s.A} dh.', 'Count the coins that are left.'], [f'Draw a number line from {s.A} to 100.', 'Jump to the next 10.' if s.A % 10 else 'Jump on by tens.', 'Add the jumps.'])
    def tools(s): t = -(-s.A // 10) * 10; return [bar(mode='partwhole', whole=100, parts=[s.A, '?'], answer=s.r), pw(100, [s.A, '?'], s.r), nl([100, s.r], 0, 100, 10 if s.A % 10 == 0 else 5 if s.A % 5 == 0 else 1)]
    def b(s, q, y=54): return Un(100, '-', s.A, 'dh').bar(q, y)
    def figs(s): return s.b(True), s.b(False) + tx(110, 122, f'change: {s.a}', 20)
    def cards(s):
        A = s.A; t = -(-A // 10) * 10; return [('Change QR 1', f'{{b:QR 1}} = 100 dh. The price is {{o:{A} dh}}.', s.b(True, 60)), ('Count on to 100', f'Start at {{o:{A}}}. ' + (f'Jump to {t}. Then jump to 100.' if A % 10 else 'Jump to 100.'), hops3([A, t, 100], 2) if A % 10 else hop2(A, 100)), ('Write the change', (f'{t - A} + {100 - t} = {{y:{s.r}}}. ' if A % 10 else '') + f'The change is {{y:{s.a}}}. {{g:✓}}', s.b(False, 60))], f'Do not write 1 {M} {A}. QR 1 is <b>100 dh</b>.', f'“{A} dh and {s.r} dh make QR 1. The change is {s.r} dh.”'
def hop2(a, b, y=74): return f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>' + ''.join(f'<path d="M{x} {y - 7}v14" stroke="#222" stroke-width="2.2"/>' + tx(x, y + 31, v, 20) for x, v in ((40, a), (180, b))) + arc(43, 177, y - 9, True, f'+{b - a}', RE)


# ------------------------------------------------------------------ coins
def cst(L): return ' and '.join([', '.join(f'{v} dh' for v in L[:-1])] * (len(L) > 1) + [f'{L[-1]} dh'])
class Fill(G):
    """some coins, how much more makes QR 1"""
    q = True; title = 'Find how much more'
    def __init__(s, L_, w): s.L, s.w = L_, w; s.t = sum(L_); s.r = 100 - s.t; s.a = f'{s.r} dh'; s.e = ''
    def ok(s): return 0 < s.r
    def key(s): return s.t
    def lv(s): return len(s.L) * 200 + (s.t % 10 > 0) * 100 - s.t
    def text(s): return f'{s.w} has {cst(s.L)}. How much more makes QR 1?'
    def show(s): return f'{{b:{cst(s.L)}}}. {{y:How much more makes QR 1?}}'
    def sq(s): return f'100 {M} {s.t} = ?'
    def fin(s): return f'{s.w} needs {s.a}'
    def how(s): return [f'Add the coins: {" + ".join(map(str, s.L))} = [[{s.t}]]', f'Count on to 100: {s.t} + [[{s.r}]] = 100', f'Write the unit: [[{s.a}]]']
    def say(s): return f'First I add the coins. That is {s.t} dh. / QR 1 is 100 dh, so I count on from {s.t} to 100.'
    def cv(s): return ([f'Put out the coins: {cst(s.L)}.', f'Count them. You have {s.t} dh.', 'Add coins until you have 100 dh.'], [f'Draw a number line. Mark {s.t}.', 'Jump on to 100.', 'Write how far you jump.'])
    def tools(s): return [bar(mode='partwhole', whole=100, parts=[s.t, '?'], answer=s.r), pw(100, [s.t, '?'], s.r), nl([s.t, 100], 0, 100, 10 if s.t % 10 == 0 else 5)]
    def figs(s): return coins(s.L, 58, 26), coins(s.L, 40, 22) + tx(110, 96, f'{s.t} dh + {s.r} dh', 20) + tx(110, 122, '= QR 1', 20)
    def cards(s): return [('Add the coins', f'{" + ".join(map(str, s.L))} = {{b:{s.t}}}.', coins(s.L, 72, 28)), ('Count on to 100', f'QR 1 is 100 dh. {{b:{s.t}}} + {{o:{s.r}}} = 100.', hop2(s.t, 100)), ('Write the unit', f'We need {{y:{s.a}}} more. {{g:✓}}', Un(s.t, '+', s.r, 'dh').bar(False, 60))], f'The answer is <b>not</b> {s.t} dh. That is the money we have.', f'“{s.t} dh and {s.r} dh make QR 1.”'
class Mk(G):
    """how many coins of c make t"""
    title = 'Change a coin or an amount'; q = True
    def __init__(s, c, t): s.c, s.t = c, t; s.r = t // c; s.a = f'{s.r} coins'; s.e = ''
    def ok(s): return s.t % s.c == 0 and 1 < s.r < 11
    def key(s): return s.c, s.t
    def lv(s): return s.r
    def text(s): return f'How many {s.c} dh coins make ' + (f'{s.t} dh?' if s.t < 100 else 'QR 1?')
    def show(s): return s.text()
    def sq(s): return f'{s.t} ÷ {s.c} = ?'
    def fin(s): return f'{s.a} make {s.t} dh'
    def how(s): return [f'Look at the coin: 1 coin is [[{s.c}]] dh', f'Count by {s.c}s: stop at [[{s.t}]]', f'Count the coins: [[{s.a}]]']
    def say(s): return f'Each coin is {s.c} dh. / So I count by {s.c}s to {s.t}.'
    def cv(s): return ([f'Take {s.c} dh coins.', f'Count by {s.c}s. Stop at {s.t}.', 'Count the coins.'], [f'Draw a coin. Write {s.c} on it.', f'Draw more coins. Stop at {s.t} dh.', 'Count the coins.'])
    def tools(s): return [bar(mode='group', total=s.t, each=s.c, groups='?', answer=s.r), eg('?', s.c, total=s.t, answer=s.r), dict(k='sharemat', mode='group', total=s.t, each=s.c)]
    def row(s, y=60): return coins([s.c] * s.r, y, 24 if s.r < 5 else 18) if s.r < 6 else coins([s.c] * 5, y - 20, 18) + coins([s.c] * (s.r - 5), y + 24, 18)
    def figs(s): return coin(110, 56, s.t, 34) if s.t in (10, 25, 50) else big(f'{s.t} dh', 66, 36), s.row(48) + tx(110, 124, s.fin(), 19)
    def cards(s): return [('Look at the coin', f'1 coin is {{b:{s.c} dh}}. We want {{y:{s.t} dh}}.' + (' That is QR 1.' if s.t == 100 else ''), coin(110, 74, s.c, 34)), (f'Count by {s.c}s', ', '.join(str(s.c * i) for i in range(1, s.r)) + f', {{y:{s.t}}}.', s.row(74)), ('Count the coins', f'We need {{y:{s.a}}}. {{g:✓}}', lines((f'{s.a}', '#111', 1), (f'= {s.t} dh', '#111'), z=28, y=56, g=48))], f'The answer is <b>not</b> {s.c} coins. {s.c} dh is what 1 coin is worth.' if s.c != s.r else 'Stop when you get to the amount.', f'“{s.a} of {s.c} dh make {s.t} dh.”'
class Miss(G):
    """a coin + ? = t"""
    title = 'Find the missing coin'; q = 'm'; blank = True
    def __init__(s, a, c): s.A, s.r = a, c; s.t = a + c; s.a = f'{c} dh'; s.e = ''
    def key(s): return tuple(sorted((s.A, s.r)))
    def lv(s): return s.t
    def fill(s, v): return f'{s.A} dh + {v} = {s.t} dh'
    def text(s): return f'Find the missing coin: <br>{s.fill("___")}'
    def show(s): return s.fill('?')
    def sq(s): return f'{s.A} + ? = {s.t}'
    def fin(s): return s.fill(s.a)
    def how(s): return [f'Look at the coin: we have [[{s.A}]] dh', f'Count on: {s.A} + [[{s.r}]] = {s.t}', f'Write the coin: [[{s.a}]]']
    def say(s): return f'I start at {s.A}. / I count on to {s.t}.'
    def cv(s): return ([f'Put out a {s.A} dh coin.', 'Try a coin next to it.', f'Stop when you have {s.t} dh.'], [f'Draw a bar for {s.t} dh.', f'Mark a part for {s.A} dh.', 'Write the other part.'])
    def tools(s): return [bar(mode='partwhole', whole=s.t, parts=[s.A, '?'], answer=s.r), pw(s.t, [s.A, '?'], s.r), nl([s.A, s.t], 0, None, 5 if s.t > 20 else 1)]
    def pc(s, q, y=48): return coin(56, y, s.A, 28) + tx(110, y + 9, '+', 26) + (coin(164, y, s.r, 28, YE) if not q else f'<circle cx="164" cy="{y}" r="28" fill="#fff" stroke="#222" stroke-width="1.8" stroke-dasharray="5 4"/>' + tx(164, y + 9, '?', 26))
    def figs(s): return s.pc(True) + tx(110, 114, f'= {s.t} dh', 22), s.pc(False) + tx(110, 114, f'= {s.t} dh', 22)
    def cards(s): return [('Look at the coin', f'We have {{b:{s.A} dh}}. We want {{y:{s.t} dh}}.', s.pc(True, 72)), ('Count on', f'Start at {{b:{s.A}}}. Count on to {s.t}. That is {{o:{s.r}}} more.', hop2(s.A, s.t)), ('Write the coin', f'The missing coin is {{y:{s.a}}}. {{g:✓}}', s.pc(False, 72))], f'The missing coin is <b>not</b> {s.t} dh. {s.t} dh is both coins together.', f'“{s.A} dh and {s.r} dh make {s.t} dh.”'
class Mix(G):
    """k coins of a and m coins of b"""
    title = 'Find how much money'; q = True
    def __init__(s, k, a, m, b, w): s.k, s.A, s.m, s.b, s.w = k, a, m, b, w; s.x, s.y = k * a, m * b; s.r = s.x + s.y; s.a = f'{s.r} dh'; s.e = ''
    def ok(s): return s.A != s.b and s.r <= 100 and s.x != s.y and s.k + s.m < 7
    def key(s): return s.k, s.A, s.m, s.b
    def lv(s): return s.r
    def text(s): return f'{s.w} has {s.k} coins of {s.A} dh and {s_(s.m, "coin")} of {s.b} dh. How much money does {s.w} have?'
    def show(s): return f'{{b:{s.k} coins of {s.A} dh}} and {{o:{s_(s.m, "coin")} of {s.b} dh}}. {{y:How much money?}}'
    def sq(s): return f'{s.x} + {s.y} = ?'
    def fin(s): return f'{s.w} has {s.a}'
    def how(s): return [f'Count the {s.A} dh coins: [[{s.x}]]', f'Count the {s.b} dh coins: [[{s.y}]]', f'Add: {s.x} + {s.y} = [[{s.a}]]']
    def say(s): return f'I count the {s.A} dh coins first. That is {s.x}. / Then I count on with the {s.b} dh {"coin" if s.m == 1 else "coins"}.'
    def cv(s): return (['Put the same coins together.', f'Count the {s.A} dh coins.', f'Count on with the {s.b} dh coins.'], ['Draw each coin.', f'Count by {s.A}s. Write the number.', f'Count on by {s.b}s.'])
    def tools(s): return [bar(mode='partwhole', whole='?', parts=[s.x, s.y], answer=s.r), pw('?', [s.x, s.y], s.r), nl([s.x, s.r], 0, None, 5)]
    def rows(s, tot=False, y=30): return coins([s.A] * s.k, y, 19) + ''.join(coin(110 + (i - (s.m - 1) / 2) * 44, y + 46, s.b, 19, '#D9D9D9') for i in range(s.m)) + (tx(110, y + 94, f'{s.x} + {s.y} = {s.r} dh', 20) if tot else '')
    def figs(s): return s.rows(), s.rows(True)
    def cards(s): return [(f'Count the {s.A} dh coins', f'{", ".join(str(s.A * i) for i in range(1, s.k + 1))}. That is {{b:{s.x} dh}}.', coins([s.A] * s.k, 72, 24)), (f'Count the {s.b} dh coins', f'{", ".join(str(s.b * i) for i in range(1, s.m + 1))}. That is {{o:{s.y} dh}}.', ''.join(coin(110 + (i - (s.m - 1) / 2) * 52, 72, s.b, 24, '#D9D9D9') for i in range(s.m))), ('Add', f'{{b:{s.x}}} + {{o:{s.y}}} = {{y:{s.r}}}. We have {s.a}. {{g:✓}}', Un(s.x, '+', s.y, 'dh').bar(False, 60))], f'Do not count {s.k + s.m} coins and write {s.k + s.m} dh. Look at what each coin is worth.', f'“{s.x} dh and {s.y} dh make {s.a}.”'


# ------------------------------------------------------------------ compare amounts and times
class CM(G):
    """l ___ r: amounts of money. m = 'dh' or 'qr' (riyals and dirhams: (q, d))"""
    q = 'm'
    def __init__(s, l, r): f = lambda t: f'{t} dh' if isinstance(t, int) else f'QR {t[0]} and {t[1]} dh'; s.l, s.m = f(l), f(r); s.L, s.R = l, r; s.Q = not isinstance(l, int); s.x, s.y = [t[0] * 100 + t[1] if s.Q else t for t in (l, r)]; s.g = sg(s.x, s.y); s.a = f'{s.l} {s.g} {s.m}'; s.e = ''; s.title = 'Compare riyals and dirhams' if s.Q else 'Compare dirhams'
    def key(s): return min(s.x, s.y), max(s.x, s.y)
    def lv(s): return s.Q and s.L[0] == s.R[0]
    def text(s): return f'Write <, > or =. <br>{s.l} ___ {s.m}'
    def show(s): return f'{s.l} ? {s.m}'
    def sq(s): return f'{s.x} ___ {s.y}'
    sa = property(lambda s: f'{s.x} {s.g} {s.y}' if s.Q else s.a)
    def fin(s): return s.a
    def how(s):
        if not s.Q: a, b = s.x, s.y; t = a // 10 == b // 10; return ['Look at the unit: both are [[dh]]', 'Compare: ' + (f'{s_(a % 10, "one")} [[{s.g}]] {s_(b % 10, "one")}' if t else f'{s_(a // 10, "ten")} [[{s.g}]] {s_(b // 10, "ten")}'), f'Write the sign: [[{s.g}]]']
        a, b = s.L, s.R; return [f'Compare riyals: {a[0]} [[{sg(a[0], b[0])}]] {b[0]}'] + [f'Compare dirhams: {a[1]} [[{s.g}]] {b[1]}'] * (a[0] == b[0]) + [f'Write the sign: [[{s.g}]]']
    def say(s): return ('I look at the riyals first. / ' + (f'They are the same, so I look at the dirhams.' if s.L[0] == s.R[0] else f'QR {s.L[0]} is {WD[s.g]} QR {s.R[0]}.')) if s.Q else f'Both amounts are in dirhams. / {s.x} is {WD[s.g]} {s.y}.'
    def cv(s): return (['Make each amount with play money.', 'Compare the riyals first.' if s.Q else 'Compare the tens first.', 'If they are the same, compare the ' + ('dirhams.' if s.Q else 'ones.')], ['Write one amount under the other.', 'Circle the ' + ('riyals.' if s.Q else 'tens.'), 'See which is greater.'])
    def tools(s): return [dict(k='compare', a=s.x, b=s.y), bar(mode='compare', a=s.x, b=s.y)] + ([] if s.Q else [line_(s.x, s.y)])
    def tab(s, lit=None, y=14):
        o = ''
        for i, t in enumerate((s.L, s.R)):
            Y = y + i * 48; c = [LB, LO][i]
            o += (rect(20, 84, Y, 40, YE if lit == 0 else c, f'QR {t[0]}', '#111', 21) + rect(104, 96, Y, 40, YE if lit == 1 else c, f'{t[1]} dh', '#111', 21)) if s.Q else rect(50, 120, Y, 40, c, f'{t} dh', '#111', 22)
        return o
    def figs(s): return s.tab(), s.tab() + tx(110, 126, X(s.a), min(20, 208 / len(s.a) / .54))
    def cards(s):
        a, b = s.L, s.R; end = lambda: ('Write the sign', f'{s.l} {{y:{s.g}}} {s.m}. {{g:✓}}', lines((X(s.l), BL), (X(f'{s.g} {s.m}'), '#111', 1), z=24, y=56, g=50)); sign = 'The open side of the sign goes to the greater amount.'
        if not s.Q: t = a // 10 == b // 10; return [('Look at the unit', 'Both amounts are in {y:dirhams}.', s.tab(y=20)), ('Compare', (f'The tens are the same. {a % 10} ones is {WD[s.g]} {b % 10} ones.' if t else f'{{b:{s_(a // 10, "ten")}}} is {WD[s.g]} {{o:{s_(b // 10, "ten")}}}.'), big(f'{a} {X(s.g)} {b}', 76, 38)), end()], sign, f'“{s.l} is {WD[s.g]} {s.m}.”'
        return [('Compare riyals', f'{{b:QR {a[0]}}} and {{o:QR {b[0]}}} are the same.' if a[0] == b[0] else f'{{b:QR {a[0]}}} is {WD[s.g]} {{o:QR {b[0]}}}.', s.tab(0, 20)), ('Compare dirhams', f'{{b:{a[1]} dh}} is {WD[s.g]} {{o:{b[1]} dh}}.', s.tab(1, 20)), end()], 'Look at the riyals first. If they are different, do not look at the dirhams.', f'“The riyals are the same. {a[1]} dh is {WD[s.g]} {b[1]} dh.”'
class WhoC(G):
    """two children with coins: who has more money?"""
    q = True; title = 'Who has more money?'
    def __init__(s, A, B, N): s.L = (A, B); s.N = N; s.v = [sum(A), sum(B)]; s.w = N[0] if s.v[0] > s.v[1] else N[1]; s.a = s.w; s.e = ''; s.g = sg(*s.v)
    def ok(s): return s.v[0] != s.v[1] and max(s.v) <= 100 and len(s.L[0]) != len(s.L[1])
    def key(s): return tuple(tuple(sorted(x)) for x in s.L)
    def lv(s): return len(s.L[0]) + len(s.L[1])
    def text(s): return ' '.join(f'{n} has {cst(sorted(c, reverse=True))}.' for n, c in zip(s.N, s.L)) + ' Who has more money?'
    def show(s): return ' '.join(f'{n} has {{{k}:{cst(sorted(c, reverse=True))}}}.' for n, c, k in zip(s.N, s.L, 'bo')) + ' {y:Who has more money?}'
    def sq(s): return f'{s.v[0]} ___ {s.v[1]}'
    sa = property(lambda s: f'{s.v[0]} {sg(*s.v)} {s.v[1]}')
    def fin(s): return f'So {s.a} has more money'
    def how(s): return ['Make 2 rows of coins.', f'Add each row: [[{s.v[0]}]] and [[{s.v[1]}]]', f'Write the name: [[{s.a}]]']
    def say(s): return f'I add the coins for each name. / {max(s.v)} dh is more than {min(s.v)} dh.'
    def cv(s): return (['Make 2 rows of coins.', 'Count each row.', 'Say the name with the greater amount.'], ['Write the 2 names.', 'Draw the coins next to each name.', 'Write how much each row is.'])
    def tools(s): return [dict(k='compare', a=s.v[0], b=s.v[1]), bar(mode='compare', a=s.v[0], b=s.v[1])]
    def rows(s, tot=False, y=30):
        o = ''
        for i, (n, c) in enumerate(zip(s.N, s.L)):
            Y = y + i * 52; o += tx(36, Y + 6, n, 17, [BL, OR][i])
            for j, v in enumerate(sorted(c, reverse=True)): o += coin(88 + j * 34, Y, v, 16)
            if tot: o += (hl(184, Y - 13, 34, 26) if n == s.w else '') + tx(201, Y + 6, s.v[i], 18)
        return o
    def figs(s): return s.rows(), s.rows(True)
    def cards(s): return [('Make 2 rows', 'Put the coins in a row for each name.', s.rows(y=46)), ('Add each row', f'{{b:{s.v[0]} dh}} and {{o:{s.v[1]} dh}}.', s.rows(True, 46)), ('Write the name', f'{max(s.v)} is greater than {min(s.v)}. So {{y:{s.a}}} has more money. {{g:✓}}', lines((X(f'{s.v[0]} {s.g} {s.v[1]}'), '#111'), (s.a, '#111', 1), z=32, y=54, g=50))], 'More coins does not always mean more money. Add the coins.', f'“{max(s.v)} dh is more than {min(s.v)} dh. {s.a} has more money.”'
def clock(m, x=110, y=62, r=50):
    """a clock face with the first m minutes in color"""
    import math; p = lambda t, k=r: (x + k * math.sin(t * math.pi / 30), y - k * math.cos(t * math.pi / 30)); a, b = p(m % 60 or 60)
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{YE if m >= 60 else "#fff"}" stroke="#222" stroke-width="2.2"/>' + (f'<path d="M{x} {y}V{y - r}A{r} {r} 0 {int(m > 30)} 1 {a:.1f} {b:.1f}Z" fill="{YE}" stroke="#222" stroke-width="1.6"/>' if m < 60 else '')
    return o + ''.join(f'<path d="M{p(t)[0]:.1f} {p(t)[1]:.1f}L{p(t, r - 7)[0]:.1f} {p(t, r - 7)[1]:.1f}" stroke="#222" stroke-width="1.8"/>' for t in range(0, 60, 5))
class Hr(G):
    """to: 1 hour and m minutes = ___ minutes; fr: n minutes = 1 hour and ___ minutes"""
    q = 'm'
    def __init__(s, m, f): s.m, s.f = m, f; s.n = 60 + m; s.r = s.n if f == 'to' else m; s.a = str(s.r); s.e = ''; s.blank = True; s.title = 'Hours to minutes' if f == 'to' else 'Minutes to hours and minutes'
    def ok(s): return 0 < s.m < 60
    def key(s): return s.m, s.f
    def lv(s): return s.m
    def fill(s, v): return f'1 hour and {s.m} minutes = {v} minutes' if s.f == 'to' else f'{s.n} minutes = 1 hour and {v} minutes'
    def text(s): return s.fill('___')
    def show(s): return s.fill('?')
    def sq(s): return f'60 + {s.m} = ?' if s.f == 'to' else f'{s.n} {M} 60 = ?'
    def fin(s): return s.fill(s.a)
    def how(s): return ['Change the hour: 1 hour = [[60]] minutes', f'Add the minutes: 60 + {s.m} = [[{s.n}]]', f'Write the minutes: [[{s.a}]] minutes'] if s.f == 'to' else ['Find 1 hour: [[60]] minutes', f'Subtract 60: {s.n} {M} 60 = [[{s.m}]]', f'Write the minutes: 1 hour and [[{s.a}]] minutes']
    def say(s): return '1 hour is 60 minutes. / ' + (f'Then I add the other {s.m} minutes.' if s.f == 'to' else f'I take 1 hour out of {s.n} minutes.')
    def cv(s): return (['Turn the hands of a clock all the way around. That is 60 minutes.', f'Turn {s.m} minutes more.', 'Say all the minutes.'], ['Draw a bar for 60 minutes.', f'Draw a part for {s.m} minutes next to it.', 'Write the total.'])
    def tools(s): return [bar(mode='partwhole', whole='?', parts=[60, s.m], answer=s.n), nl([60, s.n], 0, 120, 10 if s.m % 10 == 0 else 5), pw('?', [60, s.m], s.n)] if s.f == 'to' else [bar(mode='partwhole', whole=s.n, parts=[60, '?'], answer=s.m), pw(s.n, [60, '?'], s.m), nl([s.n, s.m], 0, 120, 10 if s.m % 10 == 0 else 5)]
    def ck(s, y=60, q=False): return clock(60, 60, y, 40) + clock(s.m, 160, y, 40) + tx(60, y + 62, '60', 19) + tx(160, y + 62, '?' if q else s.m, 19)
    def figs(s): return s.ck(52, s.f == 'fr'), s.ck(46) + tx(110, 128, f'{s.n} minutes', 19)
    def cards(s):
        n, m = s.n, s.m
        if s.f == 'to': return [('Change the hour', f'1 hour = {{b:60 minutes}}.', clock(60, 110, 70, 46)), ('Add the minutes', f'{{b:60}} + {{o:{m}}} = {{y:{n}}}.', s.ck(62)), ('Write the minutes', f'1 hour and {m} minutes = {{y:{n}}} minutes. {{g:✓}}', lines((f'60 + {m}', '#111'), (f'= {n}', '#111', 1), z=30, y=56, g=50))], f'1 hour and {m} minutes is <b>not</b> {100 + m} minutes. 1 hour is 60 minutes.', f'“60 minutes and {m} minutes make {n} minutes.”'
        return [('Find 1 hour', f'1 hour = {{b:60 minutes}}. {n} is more than 60.', clock(60, 110, 70, 46)), ('Subtract 60', f'{n} {M} {{b:60}} = {{y:{m}}}.', Un(n, '-', 60, 'm').bar(False, 60)), ('Write the minutes', f'{n} minutes = 1 hour and {{y:{m}}} minutes. {{g:✓}}', s.ck(62))], '1 hour is <b>60</b> minutes, not 100 minutes.', f'“{n} minutes is 1 hour and {m} minutes.”'
HRS = {60: '1 hour', 30: 'half an hour', 15: 'a quarter of an hour'}
class HC(G):
    """1 hour, half an hour or a quarter of an hour compared with minutes"""
    title = 'Compare with minutes'; q = 'm'
    def __init__(s, h, m, back=False): s.h, s.m, s.b = h, m, back; l, r = (HRS[h], h), (f'{m} minutes', m); (s.l, s.x), (s.k, s.y) = (r, l) if back else (l, r); s.g = sg(s.x, s.y); s.a = f'{s.l} {s.g} {s.k}'; s.e = ''
    def key(s): return s.h, s.m
    def lv(s): return -s.h
    def text(s): return f'Write <, > or =. <br>{s.l} ___ {s.k}'
    def show(s): return f'{s.l} ? {s.k}'
    def sq(s): return f'{s.x} ___ {s.y}'
    sa = property(lambda s: f'{s.x} {s.g} {s.y}')
    def fin(s): return s.a
    def how(s): return [f'Change to minutes: [[{s.h}]]', f'Compare: {s.x} [[{s.g}]] {s.y}', f'Write the sign: [[{s.g}]]']
    def say(s): h = HRS[s.h]; return f'{h[0].upper() + h[1:]} is {s.h} minutes. / Then I compare {s.x} and {s.y}.'
    def cv(s): return (['Use a clock with hands.', f'Turn the long hand {s.h} minutes.', f'Then turn it {s.m} minutes. See which is longer.'], ['Draw a number line from 0 to 60.' if s.m <= 60 else 'Draw a number line from 0 to 90.', f'Mark {s.h} and {s.m}.' if s.h != s.m else f'Mark {s.h}.', 'See which is farther to the right.'])
    def tools(s): return [dict(k='compare', a=s.x, b=s.y), bar(mode='compare', a=s.x, b=s.y) if s.h == 60 or s.x == s.y else line_(s.x, s.y)]
    def figs(s): return clock(s.h, 110, 58, 48), clock(s.h, 110, 50, 42) + tx(110, 122, X(f'{s.x} {s.g} {s.y}'), 24)
    def cards(s): h = HRS[s.h]; H = h[0].upper() + h[1:]; return [('Change to minutes', f'{H} = {{b:{s.h} minutes}}.', clock(s.h, 110, 70, 48)), ('Compare', f'{s.x} is {WD[s.g]} {s.y}.', big(f'{s.x} {X(s.g)} {s.y}', 78, 38)), ('Write the sign', f'{s.l} {{y:{s.g}}} {s.k}. {{g:✓}}', lines((s.l, BL), (X(f'{s.g} {s.k}'), '#111', 1), z=26, y=56, g=50))], 'Look at the units. Change to minutes first. Then compare.', f'“{H} is {s.h} minutes. {s.x} is {WD[s.g]} {s.y}.”'


# ------------------------------------------------------------------ which is the longest?
class Most(G):
    """3 things with a length: which is the longest or the shortest? T = (name, unit, long word)"""
    q = True
    def __init__(s, L_, T, few): s.L, s.T, s.f = L_, T, few; s.v = (min if few else max)(L_); s.i = L_.index(s.v); s.a = f'{T[0]} {"ABC"[s.i]}'; s.m = 'shortest' if few else {'tall': 'tallest', 'long': 'longest'}[T[2]]; s.e = ''; s.title = 'Find the longest or shortest'
    def ok(s): return len(set(s.L)) == 3 and len(set(v // 10 for v in s.L)) == 2
    def key(s): return tuple(sorted(s.L))
    def lv(s): return max(s.L)
    def words(s, c): return ' '.join(f'{s.T[0]} {"ABC"[i]} is ' + (f'{{{"bor"[i]}:{v}}}' if c else str(v)) + f' {s.T[1]}.' for i, v in enumerate(s.L)) + ' ' + (f'{{y:Which is the {s.m}?}}' if c else f'Which is the {s.m}?')
    def text(s): return s.words(False)
    def show(s): return s.words(True)
    def sq(s): return 'Put the numbers in order from smallest to greatest: ' + ', '.join(map(str, s.L))
    def fin(s): return f'{s.a} is the {s.m}'
    sa = property(lambda s: ', '.join(map(str, sorted(s.L))))
    def how(s): return ['Write each name.', f'Compare: [[{s.v}]] is {"smallest" if s.f else "greatest"}', f'Write the name: [[{s.a}]]']
    def say(s): return f'I put the 3 numbers in order. / {s.v} is the {"smallest" if s.f else "greatest"}, so {s.a} is the {s.m}.'
    def cv(s): return (['Make each number with base 10.', 'Compare the tens, then the ones.', 'Say the name.'], ['Draw 3 bars. Start them on the same line.', 'Write the number on each bar.', f'Find the {"shortest" if s.f else "longest"} bar.'])
    def tools(s): return [dict(HU), (lambda A: dict(k='compare', a=A[0], b=A[1]))(sorted(s.L)[:2] if s.f else sorted(s.L)[-2:])]
    def bars(s, lit=False, y=14):
        k = 150 / max(s.L); return ''.join(tx(18, y + 23 + i * 36, 'ABC'[i], 19) + rect(34, max(44, v * k), y + i * 36, 30, YE if lit and i == s.i else [LB, LO, '#FBD9D3'][i], f'{v} {s.T[1]}', '#111', 16) for i, v in enumerate(s.L))
    def figs(s): return s.bars(), s.bars(True)
    def cards(s): return [('Write each name', 'Put each name with its number.', s.bars(y=18)), ('Compare', f'Tens first, then ones. The {"smallest" if s.f else "greatest"} is {{y:{s.v}}}.', big(', '.join(map(str, sorted(s.L))), 76, 30)), ('Write the name', f'{s.v} {s.T[1]} goes with {{y:{s.a}}}. {{g:✓}}', s.bars(True, 18))], f'The question asks <b>which</b>. Write the name, not the number.', f'“{s.v} is the {"smallest" if s.f else "greatest"} number. So {s.a} is the {s.m}.”'


# ------------------------------------------------------------------ fractions
FR = {2: ('half', 'halves'), 3: ('third', 'thirds'), 4: ('fourth', 'fourths'), 5: ('fifth', 'fifths'), 6: ('sixth', 'sixths'), 7: ('seventh', 'sevenths'), 8: ('eighth', 'eighths'), 9: ('ninth', 'ninths'), 10: ('tenth', 'tenths'), 12: ('twelfth', 'twelfths')}
def fw(k, d): return f'{k} {FR[d][k != 1]}'
def fbar(d, k, y=40, h=40, c=B5, x=10, w=200, last=None): return ''.join(f'<rect x="{x + w / d * i:.1f}" y="{y}" width="{w / d:.1f}" height="{h}" fill="{(last if last and i >= k else c) if i < k or last else "#fff"}" stroke="#222" stroke-width="1.6"/>' for i in range(d))
def fpie(d, k, x=110, y=60, r=48, c=B5, c2='#fff'):
    import math; p = lambda i: (x + r * math.sin(2 * math.pi * i / d), y - r * math.cos(2 * math.pi * i / d)); o = ''
    for i in range(d): a, b = p(i), p(i + 1); o += f'<path d="M{x} {y}L{a[0]:.1f} {a[1]:.1f}A{r} {r} 0 0 1 {b[0]:.1f} {b[1]:.1f}Z" fill="{c if i < k else c2}" stroke="#222" stroke-width="1.6"/>'
    return o
def fbars(d): return [dict(k='fractionstrips', dens=[1, d])]
CAKE = [('A pizza', 'slices', 'eats'), ('A cake', 'pieces', 'eats'), ('A bread roll', 'pieces', 'eats'), ('A ribbon', 'parts', 'uses'), ('A pie', 'pieces', 'eats'), ('A strip of paper', 'parts', 'uses'), ('A sandwich', 'pieces', 'eats'), ('A chocolate bar', 'pieces', 'eats')]
class Fr(G):
    """k of d equal parts. f: 'bar' shaded, 'part' a story, 'left' what is left, 'share' 1 thing for d friends"""
    q = True
    def __init__(s, k, d, f, t=None, w=None): s.k, s.d, s.f, s.t, s.w = k, d, f, t, w; s.n = d - k if f == 'left' else k; s.a = f'{s.n}/{d}'; s.e = ''; s.title = {'bar': 'Write the fraction that is shaded', 'part': 'Find the fraction in a story', 'left': 'Find the fraction that is left', 'share': 'Share 1 thing equally'}[f]; s.pie = bool(t) and t[0] in ('A pizza', 'A cake', 'A pie')
    def ok(s): return s.d in FR and 0 < s.k < s.d
    def key(s): return s.n, s.d, s.f
    def lv(s): return s.d
    def words(s, c):
        f = lambda k, v: '{' + k + ':' + str(v) + '}' if c else str(v); k, d = s.k, s.d
        if s.f == 'bar': return f'{s.t[0]} has {f("o", d)} equal parts. {f("b", k)} {"part is" if k == 1 else "parts are"} shaded. ' + f('y', 'What fraction is shaded?')
        if s.f == 'share': return f'{f("o", d)} friends share {f("b", 1)} {s.t[0].split(" ", 1)[1]} equally. ' + f('y', 'Write the fraction for each friend.')
        n_, v = s.t[1], s.t[2]; return f'{s.t[0]} has {f("o", d)} equal {n_}. {s.w} {v} {f("b", k)} {n_ if k > 1 else n_[:-1]}. ' + f('y', 'What fraction is left?' if s.f == 'left' else 'What fraction is that?')
    def text(s): return s.words(False)
    def show(s): return s.words(True)
    def sq(s): return f'{s.d}/{s.d} {M} {s.k}/{s.d} = ?' if s.f == 'left' else 'fraction = ?'
    def fin(s): return {'bar': f'{s.a} is shaded', 'left': f'{s.a} is left', 'share': f'Each friend gets {s.a}'}.get(s.f) or f'{s.w} {s.t[2]} {s.a}'
    def how(s):
        k, d = s.k, s.d
        end = f'Write the fraction: [[{s.a}]]'
        if s.f == 'share': return [f'Cut equal parts: [[{d}]] parts', 'Give 1 part to each.', end]
        return [f'Count all the parts: [[{d}]]', f'Count what is left: {d} {M} {k} = [[{d - k}]]' if s.f == 'left' else f'Count shaded parts: [[{k}]]' if s.f == 'bar' else f'Count what is used: [[{k}]]', end]
    def say(s): return f'The bottom number is all the equal parts, {s.d}. / The top number is ' + ({'bar': 'the shaded parts', 'left': 'the parts that are left', 'share': 'the part for 1 friend'}.get(s.f) or 'the parts in the question') + f', {s.n}.'
    def cv(s): return ([f'Fold a strip of paper into {s.d} equal parts.', f'Color {s_(s.n, "part")}.', 'Say the fraction.'], [f'Draw a bar with {s.d} equal parts.', f'Shade {s_(s.n, "part")}.', 'Write the fraction.'])
    def tools(s): return [dict(k='fractionbar', den=s.d, shaded=s.n), dict(k='fractionstrips', dens=[1, s.d]), dict(k='paperfold', shape='strip', parts=s.d, shade=s.n)]
    def pc(s, k=None, y=8, c=B5):
        k = s.k if k is None else k; c2 = '#fff'
        if s.f == 'left': c, c2 = '#fff', (YE if k else B5)
        return (fpie(s.d, k, 110, y + 46, 45, c, c2) if s.pie else fbar(s.d, k, y + 24, 44, c, last=c2)) 
    def figs(s): return (s.pc(0 if s.f == 'share' else None), (s.pc() + fr(196, 64, s.n, s.d, 24)) if s.pie else s.pc(y=-14) + fr(110, 98, s.n, s.d, 24))
    def cards(s):
        k, d, n_ = s.k, s.d, s.n; big_ = fr(110, 74, n_, d, 40, '#111', YE, None); p = s.t[1] if s.f in ('part', 'left') else 'parts'
        end = ('Write the fraction', f'{{b:{n_}}} on top. {{o:{d}}} on the bottom. {{g:✓}}', fr(110, 72, n_, d, 38, '#111', LB, LO))
        if s.f == 'share': return [('Cut equal parts', f'There are {{o:{d} friends}}. Cut 1 whole into {{o:{d} equal parts}}.', s.pc(0, 24)), ('Give 1 part', f'Each friend gets {{b:1 part}}.', s.pc(1, 24)), end], f'Do not write {d}/1. The bottom number is <b>all</b> the equal parts.', f'“Each friend gets 1 {FR[d][0]}.”'
        a = ('Count all the parts', f'There are {{o:{d}}} equal {p}. This is the bottom number.', s.pc(0 if s.f != 'left' else 0, 24))
        if s.f == 'left': return [a, ('Count what is left', f'{d} {M} {k} = {{b:{n_}}}. This is the top number.', s.pc(None, 24)), end], f'Do not write {k}/{d}. The question asks what is <b>left</b>.' if k != n_ else 'Read the question. It asks what is <b>left</b>.', f'“{n_} of {d} equal {p} {"is" if n_ == 1 else "are"} left.”'
        return [a, ('Count shaded parts' if s.f == 'bar' else 'Count what is used', (f'{{b:{k}}} {"is" if k == 1 else "are"} shaded.' if s.f == 'bar' else f'{s.w} {s.t[2]} {{b:{k}}}.') + ' This is the top number.', s.pc(None, 24)), end], (f'Do not write {k}/{d - k}. The bottom number is <b>all</b> the parts.' if d - k != d and d - k > 1 else 'The bottom number is <b>all</b> the parts, not only the white parts.'), f'“{k} of {d} equal {p} is {fw(k, d)}.”'
class Seq(G):
    """count in fractions of d. h = the place of the missing fraction (0 = the next 2 fractions)"""
    q = 'm'
    def __init__(s, d, a, h): s.d, s.b, s.h = d, a, h; s.e = ''; s.L = [f'{a + i}/{d}' for i in range(4 if h else 5)]; s.a = s.L[h] if h else ', '.join(s.L[3:]); s.title = 'Find the missing fraction' if h else 'Count on with fractions'
    def ok(s): return s.b + len(s.L) - 1 <= s.d
    def key(s): return s.d, s.b, s.h
    def lv(s): return s.d
    def row(s): return ', '.join('___' if i == s.h else v for i, v in enumerate(s.L)) if s.h else ', '.join(s.L[:3])
    def text(s): return ('Write the missing fraction: <br>' if s.h else 'Write the next 2 fractions: <br>') + s.row()
    def show(s): return s.row().replace('___', '?')
    def sq(s): return s.row().replace('___', '?')
    def fin(s): return ('The missing fraction is ' if s.h else 'The next 2 fractions are ') + s.a
    def how(s): t = [s.b + i for i in range(len(s.L))]; return [f'Look at the bottom number: it stays [[{s.d}]]', 'Count the top numbers: ' + (', '.join(f'[[{v}]]' if i == s.h else str(v) for i, v in enumerate(t)) if s.h else ', '.join(map(str, t[:3])) + f', [[{t[3]}, {t[4]}]]'), 'Write the fraction' + ('' if s.h else 's') + f': [[{s.a}]]']
    def say(s): return f'I count by {FR[s.d][1]}. / Only the top number changes.'
    def cv(s): return ([f'Fold a strip into {s.d} equal parts.', 'Touch 1 part at a time.', f'Count: 1 {FR[s.d][0]}, 2 {FR[s.d][1]}, and so on.'], [f'Draw a bar with {s.d} equal parts.', 'Shade 1 part at a time.', 'Write the fraction each time.'])
    def tools(s): n = s.b + (s.h or 4); return [dict(k='fractionbar', den=s.d, shaded=n), dict(k='fractionstrips', dens=[1, s.d]), dict(k='fractionlines', dens=[s.d])]
    def ln(s, q=False, y=60):
        g = 184 / (len(s.L) - 1); o = f'<path d="M6 {y}H214" stroke="#222" stroke-width="2.2"/>'; hid = [s.h] if s.h else [3, 4]
        for i, v in enumerate(s.L): x = round(18 + g * i, 1); o += f'<path d="M{x} {y - 8}v16" stroke="#222" stroke-width="2.2"/>' + (hl(x - 14, y + 13, 28, 46) if i in hid else '') + (tx(x, y + 44, '?', 24) if q and i in hid else fr(x, y + 36, s.b + i, s.d, 19))
        return o
    def figs(s): return s.ln(True, 40), s.ln(False, 40)
    def cards(s):
        t = [s.b + i for i in range(len(s.L))]; m = t[s.h] if s.h else t[3]
        return [('Look at the bottom number', f'It is {{o:{s.d}}} each time. We count by {FR[s.d][1]}.', s.ln(True, 44)), ('Count the top numbers', ', '.join(str(v) if v != m and (s.h or v != t[4]) else f'{{y:{v}}}' for v in t) + '. Add 1 part each time.', fbar(s.d, m, 50, 44)), ('Write the fraction' + ('' if s.h else 's'), (f'The missing fraction is {{y:{s.a}}}. ' if s.h else f'Next: {{y:{s.a}}}. ') + '{g:✓}', s.ln(False, 44))], 'Only the top number changes. The bottom number stays the same.', '“' + ', '.join(fw(v, s.d) for v in t) + '.”'
class Wh(G):
    """k/d + ? = 1"""
    title = 'Make 1 whole'; blank = True
    def __init__(s, k, d): s.k, s.d = k, d; s.r = d - k; s.a = f'{s.r}/{d}'; s.e = ''
    def ok(s): return s.d in FR and 0 < s.k < s.d
    def key(s): return s.k, s.d
    def lv(s): return s.d
    def fill(s, v): return f'{s.k}/{s.d} + {v} = 1'
    def text(s): return s.fill('___')
    def show(s): return s.fill('?')
    def sq(s): return s.fill('?')
    def fin(s): return s.fill(s.a)
    def how(s): return [f'Think of 1 whole: [[{fw(s.d, s.d)}]]', f'See what is missing: {s.k} + [[{s.r}]] = {s.d}', f'Write the fraction: [[{s.a}]]']
    def say(s): return f'1 whole has {fw(s.d, s.d)}. / I have {s.k}, so I need {s.r} more.'
    def cv(s): return ([f'Fold a strip into {s.d} equal parts.', f'Color {s_(s.k, "part")}.', 'Count the parts with no color.'], [f'Draw a bar with {s.d} equal parts.', f'Shade {s_(s.k, "part")}.', 'Count the white parts.'])
    def tools(s): return [dict(k='fractionbar', den=s.d, shaded=s.k), dict(k='fractionstrips', dens=[1, s.d])]
    def figs(s): return fbar(s.d, s.k, 40, 44), fbar(s.d, s.k, 14, 40, B5, last=O5) + eq(96, [(0, s.k, s.d, BL), '+', (0, s.r, s.d, OR), '=', (1, 0, 1)], 24)
    def cards(s): k, d, r = s.k, s.d, s.r; return [('Think of 1 whole', f'1 whole has {{y:{d}}} equal parts. That is {fw(d, d)}.', fbar(d, d, 50, 44, YE)), ('See what is missing', f'We have {{b:{k}}}. {{b:{k}}} + {{o:{r}}} = {d}.', fbar(d, k, 50, 44, B5, last=O5)), ('Write the fraction', f'{{b:{k}/{d}}} + {{o:{r}/{d}}} = 1. {{g:✓}}', eq(72, [(0, k, d, BL), '+', (0, r, d, OR), '=', (1, 0, 1)], 28))], f'The bottom number stays {d}. Do not write only {r}.', f'“{fw(k, d)} and {fw(r, d)} make 1 whole.”'
class Big(G):
    """which is bigger or smaller, 1/a or 1/b?"""
    title = 'Compare unit fractions'; q = 'm'
    def __init__(s, a, b, small=False): s.A, s.B, s.sm = a, b, small; s.v = max(a, b) if small else min(a, b); s.o = min(a, b) if small else max(a, b); s.w = 'smaller' if small else 'bigger'; s.a = f'1/{s.v}'; s.e = ''
    def ok(s): return s.A != s.B
    def key(s): return min(s.A, s.B), max(s.A, s.B)
    def lv(s): return -abs(s.A - s.B)
    def text(s): return f'Which is {s.w}, 1/{s.A} or 1/{s.B}?'
    def show(s): return s.text()
    def sq(s): return f'1/{s.A} or 1/{s.B}'
    def fin(s): return f'{s.a} is {s.w}'
    def how(s): return [f'Draw 2 bars: {s.A} parts and [[{s.B}]] parts', f'Shade 1 part of each: {"more" if s.sm else "fewer"} parts are [[{s.w}]]', f'Write the fraction: [[{s.a}]]']
    def say(s): return f'{"More" if s.sm else "Fewer"} equal parts means each part is {s.w}. / {s.v} is {"more" if s.sm else "fewer"} parts than {s.o}.'
    def cv(s): return (['Take 2 strips of paper. They are the same size.', f'Fold 1 strip into {s.A} equal parts and 1 strip into {s.B}.', 'Put 1 part of each side by side.'], ['Draw 2 bars that are the same size.', f'Cut them into {s.A} and {s.B} equal parts.', 'Shade 1 part of each. Compare.'])
    def tools(s): return [dict(k='fractionstrips', dens=[1, *sorted((s.A, s.B))]), dict(k='fractionlines', dens=sorted((s.A, s.B))), dict(k='fractionbar', den=s.v, shaded=1)]
    def two(s, k=1, lit=False, y=16): return ''.join(fbar(d, k, y + i * 52, 38, YE if lit and d == s.v else [B5, O5][i], x=6, w=170) + fr(200, y + 18 + i * 52, 1, d, 18) for i, d in enumerate((s.A, s.B)))
    def figs(s): return s.two(0), s.two(1, True)
    def cards(s): return [('Draw 2 bars', f'Make them the same size. Cut them into {{b:{s.A}}} and {{o:{s.B}}} equal parts.', s.two(0, y=24)), ('Shade 1 part of each', f'{"More" if s.sm else "Fewer"} parts means each part is {{y:{s.w}}}.', s.two(1, y=24)), ('Write the fraction', f'{{y:{s.a}}} is {s.w}. {{g:✓}}', s.two(1, True, 24))], f'{max(s.A, s.B)} is greater than {min(s.A, s.B)}, but 1/{max(s.A, s.B)} is <b>smaller</b> than 1/{min(s.A, s.B)}.', f'“{"More" if s.sm else "Fewer"} parts, {s.w} parts. 1 {FR[s.v][0]} is {s.w} than 1 {FR[s.o][0]}.”'
class Of(G):
    """h: 1/2 of n; else 2/4 of n"""
    def __init__(s, n, h): s.n, s.h = n, h; s.d, s.k = (2, 1) if h else (4, 2); s.p = n // s.d; s.r = n // 2; s.a = str(s.r); s.f = f'{s.k}/{s.d}'; s.e = ''; s.title = f'Find {s.f} of a number'
    def ok(s): return s.n % s.d == 0
    def key(s): return s.n, s.h
    def lv(s): return s.n
    def fill(s, v): return f'{s.f} of {s.n} = {v}'
    def text(s): return f'Find {s.f} of {s.n}.'
    def show(s): return f'{s.f} of {s.n}'
    def sq(s): return s.fill('?')
    def fin(s): return s.fill(s.a)
    def how(s): return [f'Make {s.d} equal groups.', f'Find 1 group: {s.n} ÷ {s.d} = [[{s.p}]]', f'Take 1 group: [[{s.r}]]' if s.h else f'Take 2 groups: {s.p} + {s.p} = [[{s.r}]]']
    def say(s): return f'1 half means 1 of 2 equal groups. / {s.p} and {s.p} make {s.n}.' if s.h else f'2 fourths means 2 of 4 equal groups. / Each group has {s.p}, so 2 groups have {s.r}.'
    def cv(s): return ([f'Take {s.n} counters.', f'Share them into {s.d} equal groups.', f'Count {s_(s.k, "group")}.'], [f'Draw a bar with {s.d} equal parts.', f'Share {s.n} into the parts.', f'Shade {s_(s.k, "part")}. Count.'])
    def tools(s): return [dict(k='fractionofset', total=s.n, den=s.d, num=s.k), bar(mode='share', total=s.n, groups=s.d, each='?', answer=s.p), dict(k='sharemat', total=s.n, groups=s.d)]
    def pc(s, lit=True, y=46, q=False): c = 200 / s.d; return top(10, 210, y - 4, str(s.n)) + ''.join(rect(10 + i * c, c, y, 40, (YE if lit else LB) if i < s.k and lit else LB, '?' if q else s.p, '#111' if i < s.k and lit else BL, 21) for i in range(s.d))
    def figs(s): return s.pc(False, q=True), s.pc() + tx(110, 122, s.fin(), 21)
    def cards(s): return [(f'Make {s.d} equal groups', f'{s.f} has {{o:{s.d}}} on the bottom. Share {{b:{s.n}}} into {{o:{s.d} equal groups}}.', s.pc(False, 60, True)), ('Find 1 group', f'Each group has {{b:{s.p}}}.', s.pc(False, 60)), ('Take 1 group' if s.h else 'Take 2 groups', ('1 group is ' if s.h else f'{s.p} + {s.p} = ') + f'{{y:{s.r}}}. So {s.fin()}. {{g:✓}}', s.pc(True, 60))], (f'Do not stop at {s.p}. That is only 1/4 of {s.n}.' if not s.h else 'The 2 groups must be equal.'), f'“{"1 half" if s.h else "2 fourths"} of {s.n} is {s.r}.”'
class Same2(G):
    """is 1/2 of n the same as 2/4 of n? c = how the claim compares them"""
    q = True
    def __init__(s, n, c, sw): s.n, s.c, s.sw = n, c, sw; s.r = n // 2; s.y = c == 'the same as'
    def ok(s): return s.n % 4 == 0
    def key(s): return s.n
    def lv(s): return s.n
    def claim(s, w): a, b = ('2/4', '1/2') if s.sw else ('1/2', '2/4'); return f'{w} says {a} of {s.n} is {s.c} {b} of {s.n}.'
    def bars(s, lit=True, y=12):
        n = s.n; return ''.join(rect(6 + i * 200 / d, 200 / d, y + j * 48, 38, (YE if lit else LB) if i < d // 2 else '#fff', n // d, '#111', 19) for j, d in enumerate((2, 4)) for i in range(d)) 
    def figs(s): return s.bars(False), s.bars() + tx(106, 126, f'{s.r} and {s.r}', 20)
    def prob(s, w, done=0):
        t = 'Both are the same amount.'; Y = 'Yes' if s.y else 'No'
        p = P(f'{s.claim(w)} Is {w} right?', [f'Find 1/2 of {s.n}: [[{s.r}]]', f'Find 2/4 of {s.n}: [[{s.r}]]', f'Compare: [[w|{t}]]'], f'{Y}. The number is {s.r}. {t}', [dict(k='fractionofset', total=s.n, den=4, num=2), dict(k='fractionstrips', dens=[1, 2, 4]), bar(mode='share', total=s.n, groups=4, each='?', answer=s.n // 4)], (f'I find 1/2 of {s.n} and 2/4 of {s.n}. / Then I compare.', f'Both are {s.r}. / {w} is [{"right" if s.y else "not right"}].'), ([f'Share {s.n} counters into 2 equal groups. Count 1 group.', f'Share {s.n} counters into 4 equal groups. Count 2 groups.', 'Compare the numbers.'], ['Draw 2 bars that are the same size.', 'Cut 1 bar into halves and 1 bar into fourths.', 'Shade 1 half and 2 fourths. Compare.']), q=True, done=done)
        return fig(summed(p, f'2/4 of {s.n} = ?', str(s.r), f'1/2 of {s.n} = {s.r} and 2/4 of {s.n} = {s.r}. {w} is {"right" if s.y else "not right"}.'), *s.figs())
    def chart(s):
        n, r = s.n, s.r; return chart('Is it right?', s.claim('Omar'), [('Find 1/2', f'Share {n} into 2 equal groups. Take 1 group. 1/2 of {n} = {{b:{r}}}.', svg(130, Of(n, True).pc(True, 54))), ('Find 2/4', f'Share {n} into 4 equal groups. Take 2 groups. 2/4 of {n} = {{o:{r}}}.', svg(130, Of(n, False).pc(True, 54))), ('Compare', f'Both are {{y:{r}}}. So 1/2 and 2/4 are the {{y:same amount}}. {{r:Omar is not right.}}', svg(130, s.bars()))], '4 is greater than 2, but 2/4 is <b>not</b> more than 1/2.', '“1 half and 2 fourths are the same amount.”')


# ------------------------------------------------------------------ stories
THING = ['A pencil', 'An eraser', 'A sticker', 'A balloon', 'A bead', 'A cookie', 'A paper boat', 'A stamp', 'A ruler']
PAY = [('A ball costs QR {b}. Sara pays with QR {a}.', 'How much change does Sara get?', 'QR'), ('A book costs QR {b}. Hamad pays with QR {a}.', 'How much change does Hamad get?', 'QR'), ('A kite costs QR {b}. Reem pays with QR {a}.', 'How much change does Reem get?', 'QR'), ('A juice costs QR {b}. Ali pays with QR {a}.', 'How much change does Ali get?', 'QR'), ('A toy car costs QR {b}. Noor pays with QR {a}.', 'How much change does Noor get?', 'QR'), ('A cap costs QR {b}. Yusuf pays with QR {a}.', 'How much change does Yusuf get?', 'QR'), ('A box of crayons costs QR {b}. Aisha pays with QR {a}.', 'How much change does Aisha get?', 'QR'), ('A puzzle costs QR {b}. Khalid pays with QR {a}.', 'How much change does Khalid get?', 'QR')]
MOREQ = [('Ali has QR {a}. Lina has QR {b}.', 'How much more money does Ali have?', 'QR'), ('A bag costs QR {a}. A cap costs QR {b}.', 'How much more does the bag cost?', 'QR'), ('Hamad saves QR {a}. Reem saves QR {b}.', 'How much more does Hamad save?', 'QR'), ('A ball costs QR {a}. A kite costs QR {b}.', 'How much more does the ball cost?', 'QR'), ('Sara has QR {a}. Yusuf has QR {b}.', 'How much more money does Sara have?', 'QR'), ('A puzzle costs QR {a}. A book costs QR {b}.', 'How much more does the puzzle cost?', 'QR'), ('Noor spends QR {a}. Khalid spends QR {b}.', 'How much more does Noor spend?', 'QR')]
_b = lambda w, x, y: (f'{w} has {{a}} dh. {w} buys {x} for {{b}} dh and {y} for {{c}} dh.', 'How much money is left?', 'dh')
BUYD = [_b('Huda', 'a juice', 'an apple'), _b('Ali', 'a pencil', 'an eraser'), _b('Sara', 'a sticker', 'a bead'), _b('Hamad', 'a cookie', 'a banana'), _b('Reem', 'a balloon', 'a stamp'), _b('Yusuf', 'a ruler', 'a pencil'), _b('Noor', 'a date bar', 'a juice')]
BUYQ = [(t.replace(' dh', '@').replace('{a}@', 'QR {a}').replace('{b}@', 'QR {b}').replace('{c}@', 'QR {c}'), q, 'QR') for t, q, _ in (_b('Bilal', 'a ball', 'a kite'), _b('Lina', 'a book', 'a pen'), _b('Nasser', 'a cap', 'a bag'), _b('Mariam', 'a puzzle', 'a toy car'), _b('Khalid', 'a lamp', 'a box'), _b('Aisha', 'a scarf', 'a ribbon'), _b('Sara', 'a drum', 'a ball'))]
_g = lambda w, f, x: (f'{w} has QR {{a}}. {f} gives {w} QR {{b}}. {w} buys {x} for QR {{c}}.', 'How much money is left?', 'QR')
GET = [_g('Lina', 'Dad', 'a book'), _g('Hamad', 'Mom', 'a ball'), _g('Reem', 'Grandma', 'a puzzle'), _g('Ali', 'Grandpa', 'a kite'), _g('Noor', 'Dad', 'a cap'), _g('Yusuf', 'Mom', 'a toy car'), _g('Aisha', 'Grandma', 'a bag')]
_c = lambda x, y, w: (f'{x} costs QR {{a}}. {y} costs QR {{b}} {w}.', 'What is the total cost?', 'QR')
BOTH = [('+', _c('A ball', 'A kite', 'more')), ('+', _c('A book', 'A bag', 'more')), ('-', _c('A cap', 'A pen', 'less')), ('+', _c('A puzzle', 'A drum', 'more')), ('-', _c('A lamp', 'A cup', 'less')), ('+', _c('A toy car', 'A toy bus', 'more')), ('-', _c('A scarf', 'A ribbon', 'less'))]
LEN = [('+', ('A red ribbon is {a} cm. A blue ribbon is {b} cm.', 'How long are they altogether?', 'cm')), ('-', ('A rope is {a} m. Ali cuts off {b} m.', 'How much rope is left?', 'm')), ('-', ('A tree is {a} m tall. A house is {b} m tall.', 'What is the difference in height?', 'm')), ('+', ('A plant is {a} cm tall. It grows {b} cm.', 'How tall is it now?', 'cm')), ('-', ('A pencil is {a} cm. A crayon is {b} cm.', 'What is the difference in length?', 'cm')), ('+', ('Sara walks {a} m. Then Sara walks {b} m more.', 'How far in all?', 'm')), ('-', ('A strip is {a} cm. Reem cuts off {b} cm.', 'How much is left?', 'cm'))]
MAS = [('+', ('A bag has {a} kg of rice. Another bag has {b} kg of dates.', 'Find the total mass.', 'kg')), ('-', ('A bag has {a} kg of flour. A baker uses {b} kg.', 'How much flour is left?', 'kg')), ('+', ('A toy car is {a} g. A toy bus is {b} g.', 'Find the total mass.', 'g')), ('-', ('A melon is {a} kg. A pumpkin is {b} kg.', 'What is the difference in mass?', 'kg')), ('+', ('A box is {a} kg. A bag is {b} kg.', 'Find the total mass.', 'kg')), ('-', ('A toy boat is {a} g. A pen is {b} g.', 'What is the difference in mass?', 'g')), ('-', ('A sack has {a} kg of sand. Ali takes out {b} kg.', 'How much sand is left?', 'kg'))]
HEAVY = [('-', ('A bag of apples is {a} kg. A bag of oranges is {b} kg lighter.', 'Find the total mass.', 'kg')), ('+', ('A box of books is {a} kg. A box of toys is {b} kg heavier.', 'Find the total mass.', 'kg')), ('-', ('A red ball is {a} g. A blue ball is {b} g lighter.', 'Find the total mass.', 'g')), ('+', ('A lamb is {a} kg. A goat is {b} kg heavier.', 'Find the total mass.', 'kg')), ('+', ('A cup is {a} g. A bowl is {b} g heavier.', 'Find the total mass.', 'g')), ('-', ('A chair is {a} kg. A stool is {b} kg lighter.', 'Find the total mass.', 'kg')), ('+', ('A small bag of rice is {a} kg. A big bag is {b} kg heavier.', 'Find the total mass.', 'kg'))]
VOL = [('×', ('There are {b} pitchers. Each pitcher has {a} L of water.', 'How much water in all?', 'L')), ('÷', ('{b} families share {a} L of water equally.', 'How much water does each family get?', 'L')), ('×', ('There are {b} spoons. Each spoon has {a} mL of milk.', 'How much milk in all?', 'mL')), ('÷', ('{a} mL of honey goes equally onto {b} spoons.', 'How much honey is on each spoon?', 'mL')), ('×', ('There are {b} bottles. Each bottle has {a} L of juice.', 'How much juice in all?', 'L')), ('÷', ('{a} L of water goes equally into {b} buckets.', 'How much water is in each bucket?', 'L')), ('×', ('There are {b} cans. Each can has {a} L of oil.', 'How much oil in all?', 'L'))]
_m = lambda w, x, y: (f'{w} mixes {{a}} mL of {x} and {{b}} mL of {y}. {w} drinks {{c}} mL.', 'How much is left?', 'mL')
_j = lambda w, x: (f'A cup has {{a}} mL of {x}. {w} pours out {{b}} mL. Then {w} adds {{c}} mL.', 'How much is in the cup now?', 'mL')
MIX = [('+', '-', _m('Majid', 'juice', 'water')), ('-', '+', _j('Sara', 'milk')), ('+', '-', _m('Reem', 'milk', 'water')), ('-', '+', _j('Hamad', 'water')), ('+', '-', _m('Ali', 'orange juice', 'mango juice')), ('-', '+', _j('Noor', 'juice')), ('+', '-', _m('Yusuf', 'lemon juice', 'water'))]
SHAPE = [('A bar',), ('A strip',), ('A rectangle',), ('A bar',), ('A strip',), ('A rectangle',), ('A bar',), ('A strip',)]
TALL = [('Building', 'm', 'tall'), ('Ribbon', 'cm', 'long'), ('Tree', 'm', 'tall'), ('Rope', 'm', 'long'), ('Plant', 'cm', 'tall'), ('Stick', 'cm', 'long'), ('Tower', 'm', 'tall'), ('Scarf', 'cm', 'long')]

def lesson(slug):
    L = Les(slug); R = L.r.randrange; C = L.r.choice; t = slug[3:]; ten = lambda a, b: R(a, b) * 10; W_ = [w for w in WHO if w != 'Omar']
    def order(mk, n): v = list(mk); L.r.shuffle(v); return [lambda x=x: x for x in v][:n]
    wd2 = lambda lo, hi: lambda S_: (lambda a, b: Wd(a, b, S_[0], S_[1]) if a != b and (S_[0] == '+' and a + b <= 100 or S_[0] == '-' and a - b > 1) else None)(R(lo, hi), R(3, hi))
    def two(o1, o2, a, b, c): return lambda S_: (lambda T: W2(a(), o1, b(), o2, c(), T))(S_)
    if t == 'calculate-with-money':
        m = lambda: Un(R(2, 20), '+', R(2, 20), 'QR') if C((0, 1)) else Un(ten(1, 9), '+', ten(1, 9), 'dh')
        ty = [L.three(m, lambda s: s.o == '+' and s.u == 'dh', 'Add money', like=lambda s: s.o == '+'), L.words(MOREQ, lambda S_: (lambda b, d: Wd(b + d, b, '-', S_))(R(5, 40), R(2, 20)), 'Find how much more'), L.words(BUYD, two('-', '-', lambda: C((50, 60, 70, 80, 90, 100)), lambda: C((10, 15, 20, 25, 30, 35)), lambda: C((5, 10, 15, 20, 25))))]; ex = [prob(L.pick(m)), prob(L.pick(lambda: Un(ten(1, 6), '+', ten(1, 5), 'dh')))]
    elif t == 'compare-amounts-of-money':
        a = lambda: (lambda x, y: CM(x, y) if x != y else None)(R(11, 100), R(11, 100)); b = lambda: (lambda q, p, x, y: CM((q, x), (p, y)) if x != y and (q == p or (x > y) != (q > p)) else None)(R(1, 9), C((0, 0, 1)) or R(1, 9), C(range(5, 100, 5)), C(range(5, 100, 5)))
        bb = lambda: (lambda q, p, x, y: CM((q, x), (p, y)) if x != y and (q == p or (x > y) != (q > p)) else None)(*((lambda q: (q, q if C((1, 0)) else R(1, 9)))(R(1, 9))), R(5, 100), R(5, 100)); K_ = (5, 10, 25, 50)
        w = lambda: WhoC([C(K_) for _ in range(R(1, 4))], [C(K_) for _ in range(R(1, 4))], L.r.sample([x for x in W_ if len(x) < 6], 2))
        ty = [L.three(a, lambda s: s.x // 10 != s.y // 10), L.three(bb, lambda s: s.L[0] == s.R[0], like=lambda s: s.L[0] == s.R[0]), L.three(w, lambda s: len(s.L[0]) + len(s.L[1]) == 5 and (len(s.L[0]) > len(s.L[1])) == (s.v[0] < s.v[1]))]; ex = [prob(L.pick(a)), prob(L.pick(bb))]
    elif t == 'find-change-us-dollars-cents':
        a = lambda: Sub(C((ten(1, 10), 5 * R(3, 19), R(12, 95)))); q = L.r.sample(THING, 9); i_ = iter(range(10 ** 6)); mk = lambda n: [lambda n=n, j=j: Ch(C((ten(2, 10), 5 * R(5, 19), R(21, 96))), (W_ * 2)[j + 3], q[j]) for j in range(n)]; h = mk(8)
        ty = [L.three(a, lambda s: s.A % 10 and s.A > 40, like=lambda s: s.A % 10), L.three(h[:7], lambda s: s.A % 10 and s.A > 40), L.words(PAY, lambda S_: (lambda a: Wd(a, R(3, a - 1), '-', S_))(C((10, 20, 20, 50))), 'Find change from riyals')]; ex = [prob(L.pick(a)), prob(L.pick(h[7]))]
    elif t == 'make-a-pound':
        a = [lambda f=f: Bond(ten(1, 10), 100, 'qr', f) for f in (0, 1, 0, 1, 2, 0, 1)]; b = lambda: Bond(C((5 * R(2, 19), R(11, 95))), 100, 'qr', C((0, 1, 2))); g = lambda s: s.A % 10; co = [[50, 10], [50, 25], [25, 25], [25, 10], [10, 5], [10, 10], [50, 10, 10], [50, 10, 5], [25, 25, 5], [50, 25, 10], [25, 10, 5], [50, 25, 5]]; L.r.shuffle(co); co.remove([50, 10]); co = [[50, 10]] + co
        f = [lambda x=x, w=w: Fill(x, w) for x, w in zip(co, (W_ * 3)[1:])]; ty = [L.three(a, name='Use tens to make QR 1'), L.three(b, lambda s: s.f == 0 and s.A < 60, 'Count on to QR 1', g), L.three([f[0]] + [f_ for f_ in f[1:7]])]; ex = [prob(L.pick(b, g)), prob(L.pick(lambda: C(f)()))]
    elif t == 'make-the-same-amount-us-dollars-cents':
        a = lambda: Mk(C((5, 10, 25, 50)), C((10, 15, 20, 25, 30, 40, 50, 60, 75, 100))); K_ = (5, 10, 25, 50); b = lambda: Miss(C(K_), C(K_)); c = lambda: Mix(R(2, 4), C(K_), R(1, 4), C(K_), C(W_))
        ty = [L.three(a, lambda s: s.t == 50 and s.c == 10), L.three(b, lambda s: s.A != s.r and s.t > 30), L.three(c, lambda s: s.A == 25 and s.b < 25 and s.m > 1)]; ex = [prob(L.pick(a)), prob(L.pick(c))]
    elif t == 'two-step-problems-us-dollars-cents':
        ty = [L.words(GET, two('+', '-', lambda: ten(1, 6), lambda: 5 * R(1, 8), lambda: C((5 * R(1, 9), R(4, 30)))), 'Add, then subtract'), L.words(BUYQ, two('-', '-', lambda: C((20, 30, 40, 50, 60, 80, 100)), lambda: R(4, 30), lambda: R(4, 25)), 'Subtract 2 times'), L.words(BOTH, lambda S_: Two(R(6, 40), S_[0], R(2, 15), S_[1]), 'Find the cost of both')]
        left = [x for x in GET]; ex = [word2(L.pick(lambda: W2(ten(2, 6), '+', 5 * R(1, 6), '-', R(4, 30), _g('Mariam', 'Grandpa', 'a lamp')))), word2(L.pick(lambda: Two(R(6, 30), '+', R(2, 12), _c('A pen', 'A brush', 'more'))))]
    elif t == 'minutes-in-an-hour':
        k = order(range(5, 60, 5), 11); a = [lambda m=m: Hr(m(), 'to') for m in k]; k2 = order(range(5, 60, 5), 11); b = [lambda m=m: Hr(m(), 'fr') for m in k2]
        P_ = [(60, m) for m in (50, 45, 70, 80, 60, 55)] + [(30, m) for m in (25, 40, 45, 20, 30)] + [(15, m) for m in (20, 10, 25, 5)]; L.r.shuffle(P_); h = [lambda x=x: HC(*x, C((False, False, True))) for x in P_]
        hh = [next(f for f, x in zip(h, P_) if x[0] == d and x[1] != d) for d in (30, 60, 15)]; hh += [f for f in h if f not in hh][:4]
        ty = [L.three(a[:7]), L.three(b[:7]), L.three(hh)]; ex = [prob(L.pick(a[7])), prob(L.pick(b[7]))]
    elif t == 'four-operations-with-lengths-and-heights':
        a = lambda: (lambda u, z: Un(ten(1, 9), C('+-'), ten(1, 9), u) if z else Un(R(11, 70), C('+-'), R(11, 50), u))(C(('cm', 'm')), C((0, 1))); g = lambda s: s.A % 10 + s.B % 10 < 10 if s.o == '+' else s.A % 10 >= s.B % 10; d = [lambda n=n, h=h, u=u: DbU(n, h, u) for n, h, u in zip(L.r.sample(range(3, 11), 8), (True, False, True, False, True, False, True, True), ('cm', 'cm', 'm', 'cm', 'cm', 'm', 'cm', 'cm'))]
        ty = [L.three(a, lambda s: s.o == '+' and s.A % 10 and s.B % 10, 'Add or subtract lengths', g, like=lambda s: s.o == '+'), L.three(d[:7]), L.words(LEN, lambda S_: (lambda x, y: Wd(x, y, S_[0], S_[1]) if (S_[0] == '+' and x + y <= 60 or S_[0] == '-' and x - y > 1) and not (('pencil' in S_[1][0] or 'tree' in S_[1][0]) and x > 20) else None)(R(8, 40), R(3, 25)))]; ex = [prob(L.pick(a, g)), prob(L.pick(d[7]))]
    elif t == 'four-operations-with-mass':
        a = lambda: (lambda u, z: Un(ten(1, 9), C('+-'), ten(1, 9), u) if z else Un(R(11, 70), C('+-'), R(11, 50), u))(C(('g', 'kg')), C((0, 1))); g = lambda s: s.A % 10 + s.B % 10 < 10 if s.o == '+' else s.A % 10 >= s.B % 10
        def ms(S_):
            x, y = (R(3, 40), R(3, 30)) if S_[1][2] == 'kg' else (ten(2, 7), ten(1, 5)); x = R(6, 13) if 'melon' in S_[1][0] else x
            return Wd(x, y, S_[0], S_[1]) if x != y and (S_[0] == '+' or x - y > 1) and not ('melon' in S_[1][0] and y > 6) else None
        def hv(S_): z = S_[1][2] == 'g'; x, y = (ten(2, 6), ten(1, 3)) if z else (R(4, 13), R(2, 6)); return Two(x, S_[0], y, S_[1])
        ty = [L.three(a, lambda s: s.o == '+' and s.A % 10 and s.B % 10, 'Add or subtract masses', g, like=lambda s: s.o == '+'), L.words(MAS, ms), L.words(HEAVY, hv, 'Solve in 2 steps')]; ex = [prob(L.pick(a, g)), word(L.pick(lambda: Wd(2, R(3, 9), '×', ('There are {b} bags of flour. Each bag is {a} kg.', 'Find the total mass.', 'kg'))))]
    elif t == 'four-operations-with-volume-and-capacity':
        a = lambda: (lambda u, z: Un(ten(1, 9), C('+-'), ten(1, 9), u) if z or u == 'L' else Un(R(11, 70), C('+-'), R(11, 50), u))(C(('mL', 'mL', 'L')), C((0, 1))); g = lambda s: s.A % 10 + s.B % 10 < 10 if s.o == '+' else s.A % 10 >= s.B % 10
        def vo(S_): b, e = R(2, 6), C((2, 3, 5, 10)) if S_[1][2] == 'L' else C((5, 10)); return Wd(e, b, '×', S_[1]) if S_[0] == '×' and b != e else Wd(b * e, b, '÷', S_[1]) if b != e else None
        ty = [L.three(a, lambda s: s.o == '+' and s.A % 10 and s.B % 10, 'Add or subtract volumes', g, like=lambda s: s.o == '+'), L.words(VOL, vo, 'Multiply or divide', cf=lambda w: w.o == '×'), L.words(MIX, lambda S_: W2(5 * R(4, 13), S_[0], 5 * R(1, 9), S_[1], 5 * R(1, 9), S_[2]), 'Solve in 2 steps', cf=lambda w: w.o1 == '+')]; ex = [prob(L.pick(a, g)), word(L.pick(lambda: Wd(R(2, 6), 5, '×', ('There are {b} pots. Each pot has {a} L of soup.', 'How much soup in all?', 'L'))))]
    elif t == 'order-lengths-and-heights':
        u = lambda: C(('cm', 'm')); a = lambda: Ord([R(11, 60) for _ in range(3)], False, u(), ('shortest', 'longest')); b = lambda: Ord([R(11, 60) for _ in range(3)], True, u(), ('shortest', 'longest')); q = TALL[:]; L.r.shuffle(q); m = [lambda T=T, f=f: Most([R(11, 60) for _ in range(3)], T, f) for T, f in zip(q, (False, True, False, True, False, True, False, False))]; g = lambda s: len(set(v // 10 for v in s.L)) == 3
        ty = [L.three(a, lambda s: g(s) and s.u == ' cm'), L.three(m[:7]), L.three(b, lambda s: g(s) and s.u == ' m')]; ex = [prob(L.pick(a)), prob(L.pick(m[7]))]
    elif t == 'count-in-fractions-up-to-a-whole':
        a = lambda: Seq(C((4, 5, 6, 8, 10)), R(1, 7), R(1, 4)); b = lambda: Seq(C((5, 6, 7, 8, 9, 10)), R(1, 7), 0); c = lambda: (lambda d: Wh(R(1, d), d))(C((2, 3, 4, 5, 6, 8, 10)))
        ty = [L.three(a, lambda s: s.d == 5 and s.h == 2), L.three(b, lambda s: s.d == 6), L.three(c, lambda s: s.d == 4 and s.k == 3)]; ex = [prob(L.pick(a)), prob(L.pick(c))]
    elif t in ('unit-fractions', 'non-unit-fractions'):
        un_ = t[0] == 'u'; q = CAKE[:]; L.r.shuffle(q); ds = [3, 4, 5, 6, 8, 10, 2, 7, 9]; kk = lambda d: 1 if un_ else R(2, d)
        def dens(first): v = [d for d in ds if d != first and (un_ or d > 2)]; L.r.shuffle(v); return ([first] + v + v)
        def mk(f, first, pool): return [lambda d=d, T=T, w=w: Fr(kk(d) if f != 'left' else R(1, d - 1), d, f, T, w) for d, T, w in zip(dens(first), pool, W_[2:] + W_)]
        A_ = mk('bar', 5 if not un_ else 4, SHAPE)
        if un_:
            B_ = mk('share', 3, q); pr = [(2, 4), (3, 5), (2, 3), (4, 8), (3, 6), (5, 10), (2, 8), (4, 5), (3, 10), (6, 8)]; r0 = pr[0]; pr = pr[1:]; L.r.shuffle(pr); c = [lambda x=x, k=k, z=z: Big(*(x if k else x[::-1]), z) for x, k, z in zip([r0] + pr, (1, 0, 1, 0, 1, 1, 0), (0, 1, 0, 1, 0, 1, 0))]
            ty = [L.three(A_[:7]), L.three(B_[:7]), L.three(c)]; ex = [prob(L.pick(A_[7])), prob(L.pick(B_[7]))]
        else: B_ = mk('part', 6, q); C_ = mk('left', 4, q[4:] + q[:4]); ty = [L.three(A_[:7]), L.three(B_[:7]), L.three(C_[:7])]; ex = [prob(L.pick(A_[7])), prob(L.pick(B_[7]))]
    elif t == 'recognise-the-equivalence-of-a-half-and-two-quarters':
        a = order([Of(n, True) for n in range(4, 25, 2)], 11); b = [f for f in order([Of(n, False) for n in range(4, 45, 4)], 11)]; b = [lambda: Of(12, False)] + [f for f in b if f().n != 12]; v = [16, 24, 36, 40, 28, 32, 44]; v = [8] + L.r.sample([x for x in range(12, 45, 4)], 6); cl = ['more than', 'less than', 'the same as', 'less than', 'the same as', 'the same as', 'more than']
        s7 = [Same2(n, c, i % 3 == 1) for i, (n, c) in enumerate(zip([v[0]] + v[1:3] + sorted(v[3:]), cl))]; s7[0].sw = True
        ty = [L.three(a[:7]), L.three(b[:7]), L.type('Is it right?', s7[0].chart(), [s7[1].prob(L.who[0], 1), s7[2].prob(L.who[1])], [x.prob(w) for x, w in zip(s7[3:], L.who[2:])])]; ex = [prob(L.pick(a[7])), prob(L.pick(b[7]))]
    return L.done(ty, ex)

LIST = ['calculate-with-money', 'compare-amounts-of-money', 'find-change-us-dollars-cents', 'make-a-pound', 'make-the-same-amount-us-dollars-cents', 'two-step-problems-us-dollars-cents', 'minutes-in-an-hour', 'four-operations-with-lengths-and-heights', 'four-operations-with-mass', 'four-operations-with-volume-and-capacity', 'order-lengths-and-heights', 'count-in-fractions-up-to-a-whole', 'non-unit-fractions', 'unit-fractions', 'recognise-the-equivalence-of-a-half-and-two-quarters']
def lessons(): return {'g1-' + t: lesson('g1-' + t) for t in LIST}
