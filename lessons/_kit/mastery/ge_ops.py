"""Mastery Practice, Grade 1: add and subtract within 100, bonds, related facts and missing numbers. See ge_core.py."""
from ge_core import *
from ge_core import L as Les
from skill import again

S = lambda o: '+' if o == '+' else M


# ------------------------------------------------------------------ across a 10: go to the 10 first
class Jmp(G):
    def __init__(s, a, b, o='+'):
        s.A, s.B, s.o = a, b, o; s.T = (a // 10 + (o == '+')) * 10; s.x = abs(s.T - a); s.y = b - s.x; s.r = a + b if o == '+' else a - b; s.a = str(s.r); s.e = f'{a} {S(o)} {b}'; s.title = f'Get to {"the next" if o == "+" else "a"} 10 first'
    def ok(s): return 0 < s.x < s.B < 10 and s.y > 0 and s.r > 0 and s.r != s.x and (s.A > 9 or s.A >= s.B)
    def lv(s): return s.A
    def key(s): return (min(s.A, s.B), max(s.A, s.B)) if s.o == '+' else (s.A, s.B)
    def show(s): return s.e
    def how(s): return ([f'Make {s.T}: {s.A} + [[{s.x}]] = {s.T}', f'Split the {s.B}: [[{s.x}]] and [[{s.y}]]', f'Add what is left: {s.T} + {s.y} = [[{s.a}]]'] if s.o == '+' else [f'Get to {s.T}: {s.A} {M} [[{s.x}]] = {s.T}', f'Split the {s.B}: [[{s.x}]] and [[{s.y}]]', f'Take away what is left: {s.T} {M} {s.y} = [[{s.a}]]'])
    def say(s): return f'{s.A} needs {s.x} to make {s.T}. / Then I add the other {s.y}.' if s.o == '+' else f'I take away {s.x} to get to {s.T}. / Then I take away {s.y} more.'
    def cv(s):
        w = ('Add', 'Jump') if s.o == '+' else ('Take away', 'Jump back'); return ([f'Make {s.A} with counters or base 10.', f'{w[0]} {s.x} to get to {s.T}.', f'{w[0]} {s.y} more.'], [f'Draw a number line. Start at {s.A}.', f'{w[1]} {s.x} to {s.T}.', f'{w[1]} {s.y} more.'])
    def tools(s):
        n = nl([s.A, s.T, s.r]); b = b10(s.A, s.B, s.o)
        if s.A < 20: return [dict(k='tenframe', count=s.A, count2=s.B), nl([s.A, s.T, s.r], 0, 20), pw('?', [s.A, s.B], s.r)] if s.o == '+' and s.A < 10 else [nl([s.A, s.T, s.r], 0, max(20, s.r)), b, bar(mode='partwhole', whole='?', parts=[s.A, s.B], answer=s.r) if s.o == '+' else bar(mode='partwhole', whole=s.A, parts=[s.B, '?'], answer=s.r)]
        return [n, b, col(s.o, s.A, s.B)]
    def line(s, j, y=72):
        x = [34, 112, 186] if s.o == '+' else [186, 112, 34]; v = [s.A, s.T, s.r]; k = 1 if s.o == '+' else -1; o = f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>'
        for i in range(j + 1): o += f'<path d="M{x[i]} {y - 7}v14" stroke="#222" stroke-width="2.2"/>' + (hl(x[i] - 18, y + 11, 36, 25) if i == j and i else '') + tx(x[i], y + 31, v[i], 20, BL if not i else '#111') + (arc(x[i - 1] + 4 * k, x[i] - 2 * k, y - 9, True, S(s.o) + str([0, s.x, s.y][i]), RE if i == 1 else OR) if i else '')
        return o
    def figs(s): return s.line(0), s.line(2)
    def cards(s):
        A, B, x, y, T_ = s.A, s.B, s.x, s.y, s.T; p = s.o == '+'
        return [(f'{"Make" if p else "Get to"} {T_}', f'{{b:{A}}} needs {{r:{x}}} more to make {T_}.' if p else f'{{b:{A}}} take away {{r:{x}}} is {T_}.', s.line(1)), (f'Split the {B}', f'You used {{r:{x}}}. So {{o:{B}}} is {{r:{x}}} and {{o:{y}}}.', bond(110, 34, B, x, y, OR, RE, OR, 44, 22, 22)), (f'{"Add" if p else "Take away"} what is left', f'{T_} {S(s.o)} {{o:{y}}} = {{y:{s.a}}}. {{g:✓}}', s.line(2))], f'Do not {"add" if p else "take away"} the whole {B} again at {T_}. You already used {x}.', f'“{A} {"and" if p else "take away"} {x} is {T_}. Then {y} more is {s.a}.”'
    fix = 'Go to the 10 first.'
    def wrong(s):
        if s.o == '+': return str(s.r - 1), 'counted the first number too'
        u, v = s.A % 10, s.B; return (str(s.A // 10 * 10 + v - u), 'turned the ones around') if s.A > 20 and s.A // 10 * 10 + v - u not in (s.r, s.A) else (str(s.r + 1), 'counted the first number too')


# ------------------------------------------------------------------ tens or ones only
class Ten(G):
    """a + or − tens (u = 10) or ones (u = 1); no exchange"""
    def __init__(s, a, b, o, u): s.A, s.B, s.o, s.u = a, b, o, u; s.r = a + b if o == '+' else a - b; s.a = str(s.r); s.e = f'{a} {S(o)} {b}'; s.t, s.n = divmod(a, 10); s.title = f'{"Add" if o == "+" else "Subtract"} {"10s" if u == 10 else "1s"}'; s.k = b // u
    def ok(s): return s.k > 0 and s.B % s.u == 0 and 0 < s.r <= 100 and s.r != s.B and (s.A % 10 if s.u == 10 else (s.n + s.B < 10 if s.o == '+' else s.n > s.B) and s.t and s.n)
    def key(s): return s.A, s.B
    def lv(s): return s.A
    def show(s): return s.e
    def res(s): return divmod(s.r, 10)
    def how(s):
        t, n = s.res(); f = '+' if s.o == '+' else M
        w = 'Add' if s.o == '+' else 'Subtract'; look = f'Look at the numbers: {s.B} is [[{s.k}]] ' + ('ten' if s.u == 10 else 'one') + 's' * (s.k > 1)
        return [look, f'{w} the tens: {s.t} {f} {s.k} = [[{t}]]', f'Keep the ones: {s.e} = [[{s.a}]]'] if s.u == 10 else [look, f'{w} the ones: {s.n} {f} {s.B} = [[{n}]]', f'Keep the tens: {s.e} = [[{s.a}]]']
    def say(s): return (f'{s.B} is {s_(s.k, "ten")}. / Only the tens change.') if s.u == 10 else f'{s.B} is {s_(s.B, "one")}. / Only the ones change.'
    def cv(s): w = 'Add' if s.o == '+' else 'Take away'; n = s_(s.k, 'ten' if s.u == 10 else 'one'); return ([f'Make {s.A} with base 10.', f'{w} {n}.', 'Count the tens and the ones.'], [f'Draw {s_(s.t, "ten")} and {s_(s.n, "one")}.', f'{"Draw" if s.o == "+" else "Cross out"} {n}{" more" if s.o == "+" else ""}.', 'Count the tens and the ones.'])
    def tools(s): return [b10(s.A, s.B, s.o), nl([s.A] + [s.A + (10 if s.o == '+' else -10) * i for i in range(1, s.k + 1)]) if s.u == 10 else nl([s.A, s.r]), dict(k='pvchart', cols=['T', 'O'], digits=str(s.A)) if s.k == 1 and s.u == 10 else col(s.o, s.A, s.B)]
    def pic(s, two=True, y=24):
        if s.o == '-': return blocks(y, [(s.t, s.n, B5, s.k if two and s.u == 10 else 0, s.B if two and s.u == 1 else 0)], lab=not two) + (tx(110, y + 93, f'{s.A} {M} {s.B} = {s.r}', 20) if two else '')
        return blocks(y, [(s.t, s.n, B5)] + ([(s.k, 0, O5) if s.u == 10 else (0, s.B, O5)] if two else []))
    def figs(s): return s.pic(False, 16), s.pic(True, 16)
    def cards(s):
        t, n = s.res(); f = '+' if s.o == '+' else M; T_ = s.u == 10
        return [('Look at the numbers', f'{{b:{s.A}}} is {s_(s.t, "ten")} and {s_(s.n, "one")}. {{o:{s.B}}} is {s_(s.k, "ten" if T_ else "one")}.', s.pic(s.o == '+')), (f'{"Add" if s.o == "+" else "Subtract"} the {"tens" if T_ else "ones"}', (f'{{b:{s_(s.t, "ten")}}} {f} {{o:{s_(s.k, "ten")}}} = {{y:{s_(t, "ten")}}}.' if T_ else f'{{b:{s.n}}} {f} {{o:{s.B}}} = {{y:{n}}}.'), cols([str(s.A), f'{s.B:>2}', f'{t} ' if T_ else f' {n}'], f, names='TO', x=76, lit=(0,) if T_ else (1,)) if s.o == '+' else s.pic()),
                (f'Keep the {"ones" if T_ else "tens"}', f'The {"ones" if T_ else "tens"} stay the same: {{y:{n if T_ else t}}}. The answer is {{y:{s.a}}}. {{g:✓}}', cols([str(s.A), f'{s.B:>2}', f'{s.r:>2}'], f, names='TO', x=76, lit=(1,) if T_ else (0,)))], f'{s.B} is {s_(s.k, "ten" if T_ else "one")}. Do not change the {"ones" if T_ else "tens"}.', f'“The {"ones" if T_ else "tens"} stay the same. {s.e} = {s.a}.”'
    fix = 'Look at the places.'
    def wrong(s):
        v = s.A + (s.k if s.u == 10 else s.B * 10) * (1 if s.o == '+' else -1); return (str(v), f'changed the {"ones, not the tens" if s.u == 10 else "tens, not the ones"}') if 0 < v < 100 and v // 10 != s.r // 10 and (s.u == 1 or (s.n + s.k < 10 if s.o == '+' else s.n >= s.k)) else ('', '')
class More10(Ten):
    q = True
    def __init__(s, a, o): Ten.__init__(s, a, 10, o, 10); s.w = 'more' if o == '+' else 'less'; s.title = f'Find 10 {s.w}'
    def show(s): return f'10 {s.w} than {s.A}'
    def text(s): return f'10 {s.w} than {s.A} is ___.'
    def fin(s): return f'10 {s.w} than {s.A} is {s.a}'
    def fill(s, v): return f'10 {s.w} than {s.A} is {v}'
    def key(s): return s.A
    def tools(s): return [b10(s.A, 10, s.o), HU, dict(k='pvchart', cols=['T', 'O'], digits=str(s.A))]
    def wrong(s): v = s.A + (1 if s.o == '+' else -1); return str(v), 'changed the ones, not the tens'


# ------------------------------------------------------------------ two 2-digit numbers in columns
class Col(G):
    def __init__(s, a, b, o): s.A, s.B, s.o = a, b, o; s.t, s.n = divmod(a, 10); s.u, s.m = divmod(b, 10); s.x = s.n + s.m > 9 if o == '+' else s.n < s.m; s.r = a + b if o == '+' else a - b; s.a = str(s.r); s.e = f'{a} {S(o)} {b}'; s.title = ('Add' if o == '+' else 'Subtract') + ' in columns'
    def ok(s): return s.A > 10 and s.B > 10 and s.n and s.m and 9 < s.r < 100 and s.r not in (s.A, s.B)
    def key(s): return (min(s.A, s.B), max(s.A, s.B)) if s.o == '+' else (s.A, s.B)
    def lv(s): return s.A + s.B
    def show(s): return s.e
    def how(s):
        t, n = divmod(s.r, 10)
        if s.o == '+': return [f'Make both numbers: {s.A} and {s.B}', f'Add the ones: {s.n} + {s.m} = [[{s.n + s.m}]]', f'Add the tens: {s.t} + {s.u}' + (' + {r:1}' if s.x else '') + f' = [[{t}]], so [[{s.a}]]']
        return ([f'Exchange 1 ten: [[{s.n + 10}]] ones', f'Subtract the ones: {s.n + 10} {M} {s.m} = [[{n}]]', f'Subtract the tens: {{r:{s.t - 1}}} {M} {s.u} = [[{t}]], so [[{s.a}]]'] if s.x else [f'Make the first number: [[{s.A}]]', f'Subtract the ones: {s.n} {M} {s.m} = [[{n}]]', f'Subtract the tens: {s.t} {M} {s.u} = [[{t}]], so [[{s.a}]]'])
    def say(s): return ('I add the ones first.' + (' / 10 ones make 1 ten.' if s.x else ' / Then I add the tens.')) if s.o == '+' else (f'{s.n} is not enough to take away {s.m}. / I exchange 1 ten for 10 ones.' if s.x else 'I subtract the ones first. / Then I subtract the tens.')
    def cv(s):
        f = lambda v: f'{s_(v // 10, "ten")} and {s_(v % 10, "one")}'; X = ['Exchange 10 ones for 1 ten.'] if s.x and s.o == '+' else ['Exchange 1 ten for 10 ones.'] if s.x else []
        return ([f'Make {s.A}: {f(s.A)}.', *([f'Make {s.B}: {f(s.B)}.'] + X if s.o == '+' else X + [f'Take away {f(s.B)}.']), 'Count the tens and the ones.'], ['Draw a T O chart.', f'Write {s.A} and {s.B} in the chart.', f'{"Add" if s.o == "+" else "Subtract"} the ones, then the tens.'])
    def tools(s): return [b10(s.A, s.B, s.o), col(s.o, s.A, s.B), bar(mode='partwhole', whole='?', parts=[s.A, s.B], answer=s.r) if s.o == '+' else bar(mode='partwhole', whole=s.A, parts=[s.B, '?'], answer=s.r)]
    def figs(s): return colm(s.o, s.A, s.B), colm(s.o, s.A, s.B, 2, s.x)
    def bl(s):
        if s.o == '+': return blocks(26, [(s.t, s.n, B5), (s.u, s.m, O5)], gap=20)
        return blocks(26, [(s.t - 1, s.n + 10, B5, 0, 0, f'{s.t - 1} tens, {s.n + 10} ones')] if s.x else [(s.t, s.n, B5)])
    def cards(s):
        t, n = divmod(s.r, 10); A, B = s.A, s.B; dn = n if s.n + s.m > 9 else s.n + s.m
        if s.o == '+' and s.x: return [('Make both numbers', f'{{b:{A}}} and {{o:{B}}}. Put {{y:ones under ones}}.', s.bl()), ('Add the ones', f'{s.n} + {s.m} = {s.n + s.m}. That is {{r:1 ten}} and {s_(n, "one")}. Write {{y:{n}}}.', colm('+', A, B, 1, True)), ('Add the tens', f'{s.t} + {s.u} + {{r:1}} = {{y:{t}}}. The answer is {s.a}. {{g:✓}}', colm('+', A, B, 2, True))], f'Do not write {s.n + s.m} in the ones. One box holds one digit.', f'“{s.n + s.m} ones make 1 ten and {s_(n, "one")}.”'
        if s.o == '+': return [('Make both numbers', f'{{b:{A}}} and {{o:{B}}}. Put {{y:ones under ones}}.', s.bl()), ('Add the ones', f'{s.n} + {s.m} = {{y:{n}}}. Write it under the ones.', colm('+', A, B, 1)), ('Add the tens', f'{s.t} + {s.u} = {{y:{t}}}. The answer is {s.a}. {{g:✓}}', colm('+', A, B, 2))], 'Add ones with ones. Add tens with tens.', f'“Ones first, then tens. {s.e} = {s.a}.”'
        if s.x: return [('Exchange 1 ten', f'{{b:{s.n}}} is not enough to take away {{o:{s.m}}}. Exchange {{r:1 ten for 10 ones}}.', s.bl()), ('Subtract the ones', f'Now there are {{r:{s.n + 10} ones}}. {s.n + 10} {M} {s.m} = {{y:{n}}}.', colm('-', A, B, 1, True)), ('Subtract the tens', f'{{r:{s.t - 1}}} {M} {s.u} = {{y:{t}}}. The answer is {s.a}. {{g:✓}}', colm('-', A, B, 2, True))], f'Do not turn it around: {s.m} {M} {s.n}. The top number is what we have.', f'“{s.n} is not enough. I exchange 1 ten.”'
        return [('Make the first number', f'Make {{b:{A}}}. We take {{o:{B}}} out of it.', s.bl()), ('Subtract the ones', f'{s.n} {M} {s.m} = {{y:{n}}}. Write it under the ones.', colm('-', A, B, 1)), ('Subtract the tens', f'{s.t} {M} {s.u} = {{y:{t}}}. The answer is {s.a}. {{g:✓}}', colm('-', A, B, 2))], f'Do not make {B} too. We take {B} out of {A}.', f'“Ones first, then tens. {s.e} = {s.a}.”'
    fix = 'Do the ones first, then the tens.'
    def wrong(s):
        if s.x: return (str(s.r - 10), 'forgot the 1 ten') if s.o == '+' else (str((s.t - s.u) * 10 + s.m - s.n), 'turned the ones around')
        v = s.t * 10 + s.n + s.m if s.o == '+' else s.t * 10 + s.n - s.m; return str(v), f'forgot to {"add" if s.o == "+" else "subtract"} the tens'


# ------------------------------------------------------------------ bonds and missing parts
class Bond(G):
    """a + ? = w. k: 'ten' (10), 'tens' (100 in tens), 'next' (the next 10), 'qr' (100 dh). f: how it is written 0 a + _, 1 _ + a, 2 w = a + _, 3 w − a"""
    def __init__(s, a, w, k, f=0): s.A, s.w, s.k, s.f = a, w, k, f; s.r = w - a; s.a = str(s.r); s.d = ' dh' if k == 'qr' else ''; s.title = {'ten': 'Make 10', 'tens': 'Make 100', 'next': 'Make the next 10', 'qr': 'Make QR 1'}[k] if f != 3 else f'Subtract from {w}' if k != 'next' else 'Subtract from a 10'; s.a += s.d; s.blank = f < 3
    def ok(s): return 0 < s.r and s.A > 0
    def key(s): return s.A, s.w, s.f == 3
    def lv(s): return s.w if s.k == 'next' else s.f
    def fill(s, v): d = s.d; v = str(v).replace(' dh', '') + d; return [f'{s.A}{d} + {v} = {s.w}{d}', f'{v} + {s.A}{d} = {s.w}{d}', f'{s.w}{d} = {s.A}{d} + {v}', f'{s.w}{d} {M} {s.A}{d} = {v}'][s.f]
    def text(s): t = s.fill('___').replace('___ dh', '___'); return t if s.f < 3 else t.replace(' ___', '')
    def show(s): return s.fill('?').replace('? dh', '?')
    def fin(s): return s.fill(s.r)
    def sq(s): return s.fill('?').replace(' dh', '')
    def how(s):
        A, w, r = s.A, s.w, s.r
        if s.k == 'ten': return [f'Draw what you have: {s_(A, "dot")}', f'Count the empty boxes: [[{r}]]', f'Write the bond: {A} + [[{r}]] = 10'] if s.f < 3 else ['Draw 10 dots.', f'Take away {A}: [[{r}]] left', f'Think of the bond: {A} and [[{r}]] make 10']
        if s.k == 'tens': return [f'Think in tens: {A} is [[{A // 10}]] {"ten" if A == 10 else "tens"}', f'Use a bond to 10: {A // 10} + [[{r // 10}]] = 10', f'Write the tens: {A} + [[{r}]] = 100']
        if s.k == 'next': return [f'Look at the ones: {A} has [[{A % 10}]]', f'Use a bond to 10: {A % 10} + [[{r}]] = 10', f'Make {w}: {A} + [[{r}]] = {w}'] if s.f < 3 else [f'Use a bond to 10: 10 {M} {A} = [[{10 - A}]]', f'Take it from 1 ten: {w} is {w - 10} and [[10]]', f'Put it together: {w - 10} + {10 - A} = [[{r}]]']
        t = -(-A // 10) * 10; return [f'Go to the next 10: {A} + [[{t - A}]] = {t}', f'Go to 100: {t} + [[{100 - t}]] = 100', f'Add the jumps: {t - A} + {100 - t} = [[{r} dh]]'] if A % 10 else [f'Think in tens: {A} is [[{A // 10}]] {"ten" if A == 10 else "tens"}', f'Use a bond to 10: {A // 10} + [[{r // 10}]] = 10', f'Write the tens: {A} dh + [[{r}]] dh = 100 dh']
    def say(s):
        if s.k == 'qr': return f'QR 1 is 100 dh. / I start at {s.A}. I count on to 100.'
        if s.f == 3: return f'{s.A} and {10 - s.A if s.k == "next" else s.r} make 10. / So I can subtract from {"10" if s.k == "ten" else str(s.w)}.'
        return {'ten': f'I start at {s.A}. / I count on to 10.', 'tens': f'{s.A // 10} and {s.r // 10} make 10. / So {s.A} and {s.r} make 100.', 'next': f'{s.A % 10} and {s.r} make 10. / So {s.A} and {s.r} make {s.w}.'}[s.k]
    def cv(s):
        if s.k == 'ten': return ([f'Put {s.A} counters on a ten frame.' if s.f < 3 else 'Fill a ten frame.', 'Count the empty boxes.' if s.f < 3 else f'Take away {s.A}.', f'Write {s.r}.'], ['Draw a ten frame.', f'Draw {s.A} dots.' if s.f < 3 else f'Draw 10 dots. Cross out {s.A}.', 'Count what is ' + ('empty.' if s.f < 3 else 'left.')])
        if s.f == 3: return ([f'Make {s.w} with tens rods.', 'Exchange 1 ten for 10 ones.', f'Take away {s.A} ones.'], [f'Draw a number line. Start at {s.w}.', f'Jump back {s.A}.', 'Read the number.'])
        return ([f'Make {s.A} with ' + ('coins.' if s.d else 'base 10.'), f'Add more until you have {s.w}.', 'Count what you added.'], [f'Draw a number line from {s.A} to {s.w}.', 'Jump to the next 10.' if s.d and s.A % 10 else 'Jump on.', 'Count the jumps.'])
    def tools(s):
        A, w, r = s.A, s.w, s.r; t = -(-A // 10) * 10
        if s.f == 3: return [nl([w, r], 0 if w == 10 else None, 10 if w == 10 else None), pw(w, [A, '?'], r), bar(mode='partwhole', whole=w, parts=[A, '?'], answer=r)]
        return [pw(w, [A, '?'], r), bar(mode='partwhole', whole=w, parts=[A, '?'], answer=r), nl([A, w], 0, 10) if s.k == 'ten' else nl([A, w]) if s.k == 'next' else nl([A, t, w] if A % 10 else [A, w], 0 if s.k == 'tens' else A // 10 * 10, 100, 10 if A % 10 == 0 else 5 if A % 5 == 0 else 1)]
    def pc(s, two, y=30):
        A, w, r = s.A, s.w, s.r
        if s.k == 'ten': return frame(35, y, ([B5] * A + ([O5] * r if two else ['y'] * r)) if s.f < 3 else [B5] * 10, 30) + ('' if s.f < 3 or not two else ''.join(f'<path d="M{38 + (i % 5) * 30} {y + 27 + i // 5 * 30}l24 -24" stroke="{RE}" stroke-width="3"/>' for i in range(r, 10))) + tx(110, y + 88, s.fin() if two else s.sq(), 20)
        if s.k == 'next' and s.f == 3: return blocks(y - 12, [((w - 10) // 10, 10, B5, 0, A if two else 0, s.fin() if two else f'{w - 10} and 10')], h=70)
        if s.k == 'next': return blocks(y - 12, [(A // 10, A % 10, B5), (0, r, O5)] if two else [(A // 10, A % 10, B5)])
        k = max(56, min(144, 2 * A)); return rect(10, k, y + 18, 40, LB, f'{A}{s.d}' if k > 60 or not s.d else A, BL) + rect(10 + k, 200 - k, y + 18, 40, LO if two else YE, r if two else '?', OR if two else '#111') + top(10, 210, y + 12, f'{w}{s.d}')
    def figs(s): return s.pc(False), s.pc(True)
    def cards(s):
        A, w, r = s.A, s.w, s.r
        if s.k == 'ten' and s.f < 3: return [('Draw what you have', f'Draw {{b:{A}}} dots on a ten frame.', frame(35, 36, [B5] * A)), ('Count the empty boxes', f'{{y:{s_(r, "box").replace("boxs", "boxes")}}} {"is" if r == 1 else "are"} empty.', frame(35, 36, [B5] * A + ['y'] * r)), ('Write the bond', f'{{b:{A}}} and {{o:{r}}} make 10. {{g:✓}}', bond(110, 34, 10, A, r, '#111', BL, OR, 44, 22, 22))], 'Count only the <b>empty</b> boxes.', f'“{A} and {r} make 10.”'
        if s.k == 'ten': return [('Draw 10', 'Start with the {b:whole}. Draw 10 dots.', frame(35, 36, [B5] * 10)), (f'Take away {A}', f'Cross out {{r:{A}}} dots.', s.pc(True)), ('Think of the bond', f'{{r:{A}}} and {{y:{r}}} make 10. So 10 {M} {A} = {r}. {{g:✓}}', bond(110, 34, 10, A, r, BL, RE, '#111', 44, 22, 22))], f'Do not add {A}. When we take away, the answer is less than 10.', f'“{A} and {r} make 10. So 10 take away {A} is {r}.”'
        if s.k == 'tens' or s.k == 'qr' and A % 10 == 0:
            d = s.d; return [('Think in tens', f'{{b:{A}{d}}} is {s_(A // 10, "ten")}. 100{d} is 10 tens.', blocks(24, [(A // 10, 0, B5, 0, 0, s_(A // 10, 'ten')), (0, 0, B5)][:1])), ('Use a bond to 10', f'{{b:{A // 10}}} + {{o:{r // 10}}} = 10.', bond(110, 34, 10, A // 10, r // 10, '#111', BL, OR, 44, 22, 22)), ('Write the tens', f'{{b:{A}{d}}} + {{y:{r}{d}}} = 100{d}. {{g:✓}}', bond(110, 34, 100, A, r, '#111', BL, OR, 44, 22, 20))], f'{r // 10} tens is {r}. Do not write {r // 10}.', f'“{A // 10} and {r // 10} make 10. So {A} and {r} make 100.”'
        if s.k == 'qr':
            t = -(-A // 10) * 10; H = lambda L, e: hops3(L, e); return [('Go to the next 10', f'QR 1 = 100 dh. {{b:{A}}} + {{r:{t - A}}} = {t}.', H([A, t], 1)), ('Go to 100', f'{t} + {{o:{100 - t}}} = {{y:100}}.', H([A, t, 100], 2)), ('Add the jumps', f'{{r:{t - A}}} + {{o:{100 - t}}} = {{y:{r} dh}}. {{g:✓}}', lines((f'{t - A} + {100 - t} = {r}', '#111'), (f'{A} dh + {r} dh', '#111'), ('= QR 1', '#111', 1), z=22, y=36, g=40))], f'{A} + {r + 10} is <b>not</b> 100. Go to the next 10 first.', f'“{A} dh and {r} dh make QR 1.”'
        if s.f == 3: b = 10 - A; return [('Use a bond to 10', f'{{r:{A}}} and {{y:{b}}} make 10. So 10 {M} {A} = {b}.', bond(110, 34, 10, A, b, '#111', RE, '#111', 44, 22, 22)), ('Take it from 1 ten', f'{{b:{w}}} is {w - 10} and 10. Take {{r:{A}}} from the 10.', s.pc(True, 32)), ('Put it together', f'{w - 10} + {{y:{b}}} = {{y:{r}}}. {{g:✓}}', lines((f'{w - 10} + {b}', '#111'), (f'= {r}', '#111', 1), z=30, y=56, g=52))], f'{w} {M} {A} is <b>not</b> {w + b}. When we take away, the answer is less than {w}.', f'“10 take away {A} is {b}. So {w} take away {A} is {r}.”'
        return [('Look at the ones', f'{{b:{A}}} has {{b:{s_(A % 10, "one")}}}.', blocks(26, [(A // 10, A % 10, B5)])), ('Use a bond to 10', f'{{b:{A % 10}}} + {{o:{r}}} = 10.', bond(110, 34, 10, A % 10, r, '#111', BL, OR, 44, 22, 22)), (f'Make {w}', f'{{b:{A}}} + {{o:{r}}} = {{y:{w}}}. {{g:✓}}', blocks(26, [(A // 10, A % 10, B5), (0, r, O5)]))], f'The next 10 after {A} is {w}. Only the ones make a new ten.', f'“{A % 10} and {r} make 10. So {A} and {r} make {w}.”'
    fix = 'Use a bond.'
    def wrong(s):
        if s.k == 'tens': return str(s.r // 10), 'wrote the tens digit only'
        if s.k == 'qr': return (f'{s.r + 10} dh', 'counted 1 ten too many') if s.A % 10 else (f'{s.r - 10} dh', 'counted 1 ten too few')
        if s.f == 3 and s.k == 'next': return str(s.r + 10), 'did not use 1 ten'
        return str(s.r + 1), 'counted 1 too many'
def hops3(L, e, y=74):
    X = {v: x for v, x in zip(L, (30, 94, 188))}; o = f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>'
    for i, v in enumerate(L): o += f'<path d="M{X[v]} {y - 7}v14" stroke="#222" stroke-width="2.2"/>' + (hl(X[v] - 19, y + 11, 38, 25) if i == e else '') + tx(X[v], y + 31, v, 20, BL if not i else '#111') + (arc(X[L[i - 1]] + 3, X[v] - 2, y - 9, True, f'+{v - L[i - 1]}', RE if i == 1 else OR) if i else '')
    return o


# ------------------------------------------------------------------ three numbers
class Add3(G):
    title = 'Find a 10 first'
    def __init__(s, a, b, c, miss=False):
        s.L = [a, b, c]; s.p = next(((i, j) for i, j in ((0, 1), (1, 2), (0, 2)) if s.L[i] + s.L[j] == 10), None); s.miss = miss
        if s.p: s.z = next(i for i in range(3) if i not in s.p); s.r = a + b + c
        else: s.r = 0
        s.a = str(c if miss else s.r); s.e = f'{a} + {b} + {c}'
        if miss: s.title = 'Find the missing number'
    def ok(s): return bool(s.p) and (not s.miss or s.p == (0, 1)) and len(set(s.L)) > 1 and s.L[s.z] not in (s.L[s.p[0]], s.L[s.p[1]], 10) and s.L[s.z] < 10
    def key(s): return tuple(sorted(s.L))
    def fill(s, v): return f'{s.L[0]} + {s.L[1]} + {v} = {s.r}' if s.miss else f'{s.e} = {v}'
    def fin(s): return s.fill(s.a)
    def text(s): return s.fill('___') if s.miss else f'{s.e} ='
    def sq(s): return f'10 + ? = {s.r}' if s.miss else f'{s.e} = ?'
    def show(s): return s.fill('?') if s.miss else s.e
    def how(s): x, y = s.L[s.p[0]], s.L[s.p[1]]; z = s.L[s.z]; return [f'Look for a 10: {x} + {y} = [[10]]', f'Use the 10: 10 + ? = {s.r}', f'Find the missing number: 10 + [[{z}]] = {s.r}'] if s.miss else [f'Look for a 10: {x} + [[{y}]] = 10', f'Use the 10: write 10 + [[{z}]]', f'Add the other number: 10 + {z} = [[{s.r}]]']
    def say(s): x, y = s.L[s.p[0]], s.L[s.p[1]]; return f'{x} and {y} make 10. / Then I ' + ('find what is missing.' if s.miss else 'add the other number.')
    def cv(s): x, y = s.L[s.p[0]], s.L[s.p[1]]; z = s.L[s.z]; return ([f'Put {x} and {y} counters on a ten frame.', 'The frame is full: 10.', f'Add {z} more counters.' if not s.miss else f'Add counters until you have {s.r}.'], [f'Draw a ring around {x} and {y}.', 'Write 10.', f'Add {z}.' if not s.miss else f'Count on from 10 to {s.r}.'])
    def tools(s):
        x, y = s.L[s.p[0]], s.L[s.p[1]]; z = s.L[s.z]
        if s.miss: return [pw(s.r, [10, '?'], z), dict(k='tenframe', count=10, count2=z), nl([10, s.r], 0, 20)]
        return [pw('?', s.L, s.r), nl([0, x, 10, s.r], 0, 20), bar(mode='partwhole', whole='?', parts=s.L, answer=s.r)]
    def ring(s, y=60, ans=False, q=False):
        X = [38, 100, 162] if not s.miss else [30, 86, 142]; i, j = s.p; o = ''
        for k in range(3): o += (hl(X[k] - 19, y - 28, 38, 38) if k in s.p else '') + tx(X[k], y, '?' if s.miss and k == 2 and not ans else s.L[k], 32, OR if k == s.z else BL) + (tx((X[k] + X[k + 1]) / 2, y - 2, '+', 24) if k < 2 else '')
        if s.miss: o += tx(186, y, f'= {s.r}', 24)
        return o + f'<path d="M{X[i]} {y + 14}v12H{X[j]}v-12" fill="none" stroke="{RE}" stroke-width="2.4"/>' + tx((X[i] + X[j]) / 2, y + 48, '10', 24, RE)
    def two(s, y=24): x, w = s.L[s.p[0]], s.L[s.p[1]]; z = s.L[s.z]; return frame(8, y, [B5] * x + ['#90CAF9'] * w, 24) + ''.join(dot(146 + (i % 5) * 17, y + 12 + i // 5 * 22, '', O5, 7.5) for i in range(z)) + tx(68, y + 72, '10', 20, BL) + tx(176, y + 72, z, 20, OR)
    def figs(s): return s.ring(56), s.two(16) + tx(110, 124, s.fin(), 20)
    def cards(s):
        x, y, z = s.L[s.p[0]], s.L[s.p[1]], s.L[s.z]
        return [('Look for a 10', f'{{b:{x}}} and {{b:{y}}} make {{r:10}}.', s.ring(60)), ('Use the 10', f'Now it is 10 + {{o:{"?" if s.miss else z}}}' + (f' = {s.r}.' if s.miss else '.'), s.two(30) if not s.miss else rect(10, 110, 56, 40, LB, '10', BL) + rect(120, 90, 56, 40, YE, '?') + top(10, 210, 50, s.r)), ('Find the missing number' if s.miss else 'Add the other number', f'10 + {{o:{z}}} = {{y:{s.r}}}. {{g:✓}}' if not s.miss else f'10 + {{y:{z}}} = {s.r}. {{g:✓}}', lines((f'10 + {z} = {s.r}', '#111', 1), z=30, y=78))], ('The missing number is not the total. Look for the part.' if s.miss else 'Use each number one time. Do not leave one out.'), f'“{x} and {y} make 10. 10 and {z} make {s.r}.”'


# ------------------------------------------------------------------ fact families and related facts
class Fam(G):
    """a + b = w. f: 0 = the other addition, 1 = w − a, 2 = w − b, 3 = a + ? = w"""
    title = 'Use the fact family'; q = 'm'
    def __init__(s, a, b, f): s.A, s.B, s.f = a, b, f; s.w = a + b; s.r = [s.w, b, a, b][f]; s.a = str(s.r); s.e = [f'{b} + {a}', f'{s.w} {M} {a}', f'{s.w} {M} {b}', f'{a} + ? = {s.w}'][f]; s.g = f'{a} + {b} = {s.w}'
    def ok(s): return s.A != s.B and min(s.A, s.B) > 1 and s.w <= 20
    def key(s): return (min(s.A, s.B), max(s.A, s.B))
    def lv(s): return s.w
    def fill(s, v): return f'{s.e} = {v}'
    def text(s): return f'{s.g}<br>{s.e} ='
    def show(s): return f'{s.g}. Find {s.e}.'
    def how(s): return [f'Find the 3 numbers: {s.A}, {s.B} and [[{s.w}]]', f'Add in any order: {s.B} + {s.A} = [[{s.w}]]', f'Take away 1 part: {s.w} {M} {s.B if s.f == 2 else s.A} = [[{s.A if s.f == 2 else s.B}]]']
    def say(s): return f'The family has {s.A}, {s.B} and {s.w}. / ' + ('I can add in any order.' if not s.f else f'The whole is {s.w}. I take away 1 part.')
    def cv(s): return ([f'Make a tower with {s.A} blue cubes and {s.B} orange cubes.', 'Turn it around.' if not s.f else f'Break off {s.A if s.f == 1 else s.B} cubes.', 'Count.'], [f'Draw a number bond. Write {s.w} at the top.', f'Write {s.A} and {s.B} under it.', 'Cover the number you want to find.'])
    def tools(s): return [pw('?', [s.B, s.A], s.w) if not s.f else pw(s.w, [s.A if s.f == 1 else s.B, '?'], s.r), bar(mode='partwhole', whole='?', parts=[s.B, s.A], answer=s.w) if not s.f else bar(mode='partwhole', whole=s.w, parts=[s.A if s.f == 1 else s.B, '?'], answer=s.r), nl([s.B, s.w] if not s.f else [s.w, s.r], 0, 20)]
    def figs(s): return bond(110, 30, s.w, s.A, s.B, '#111', BL, OR, 46, 22, 22), bond(60, 30, s.w, s.A, s.B, '#111', BL, OR, 34, 19, 19) + ''.join(tx(168, 28 + 27 * i, t, 17, RE if t.startswith(s.e + ' =') else '#111') for i, t in enumerate(s.four()))
    def four(s): a, b, w = s.A, s.B, s.w; return [f'{a} + {b} = {w}', f'{b} + {a} = {w}', f'{w} {M} {a} = {b}', f'{w} {M} {b} = {a}']
    def cards(s):
        a, b, w = s.A, s.B, s.w; return [('Find the 3 numbers', f'The {{y:whole}} is {w}. The parts are {{b:{a}}} and {{o:{b}}}.', bond(110, 34, w, a, b, '#111', BL, OR, 44, 22, 22).replace('fill="#fff"', f'fill="{YE}"')), ('Add in any order', f'{{b:{a}}} + {{o:{b}}} and {{o:{b}}} + {{b:{a}}} both make {{y:{w}}}.', lines(*((t, '#111') for t in s.four()[:2]), z=28, y=54, g=50)), ('Take away 1 part', f'Start with the {{y:whole}}. Take away one part. The other part is left. {{g:✓}}', lines(*((t, '#111') for t in s.four()[2:]), z=28, y=54, g=50))], f'Start with the whole when you subtract. {a} {M} {w} is <b>not</b> in this family.', f'“{a} and {b} make {w}. So {w} take away {a} is {b}.”'
    fix = 'Use the 3 numbers.'
    def wrong(s): return (str(s.w + (s.A if s.f == 1 else s.B)), 'added, but the sign is ' + M) if s.f else (str(s.w - 1), 'counted 1 too few')
    def sq(s): return f'{s.e} = ?'
class Fam4(Fam):
    """write the 2 subtractions, or the whole"""
    title = 'Write the subtractions'; q = True
    def __init__(s, a, b): Fam.__init__(s, a, b, 1); s.a = f'{s.w} {M} {a} = {b} and {s.w} {M} {b} = {a}'
    def text(s): return f'Write 2 subtractions for {s.g}.'
    def show(s): return s.g
    def fin(s): return s.a
    def how(s): return [f'Find the 3 numbers: {s.A}, {s.B} and [[{s.w}]]', f'Take away 1 part: {s.w} {M} {s.A} = [[{s.B}]]', f'Take away the other part: {s.w} {M} {s.B} = [[{s.A}]]']
    def cards(s):
        c, bad, sy = Fam.cards(s); a, b, w = s.A, s.B, s.w; f = lambda x, y: lines((f'{w} {M} {x}', '#111'), (f'= {y}', '#111', 1), z=30, y=56, g=50)
        return [c[0], ('Take away 1 part', f'Start with the {{y:whole}}. {w} {M} {{b:{a}}} = {{o:{b}}}.', f(a, b)), ('Take away the other part', f'Start with the {{y:whole}} again. {w} {M} {{o:{b}}} = {{b:{a}}}. {{g:✓}}', f(b, a))], bad, f'“{w} take away {a} is {b}. {w} take away {b} is {a}.”'
    def say(s): return f'I start with the whole, {s.w}. / I take away one part, then the other part.'
    def figs(s): return Fam.figs(s)[0], Fam.figs(s)[1].replace(RE, '#111')

class Rel(G):
    """a fact with ones, then with tens"""
    title = 'Use a fact with tens'; q = 'm'
    def __init__(s, a, b, o): s.A, s.B, s.o = a, b, o; s.k = a + b if o == '+' else a - b; s.r = s.k * 10; s.a = str(s.r); s.g = f'{a} {S(o)} {b} = {s.k}'; s.e = f'{a}0 {S(o)} {b}0'; s.title = f'{"Add" if o == "+" else "Subtract"} tens with a fact'
    def ok(s): return 0 < s.k <= 10 and s.B > 0 and s.A != s.B and s.k != s.B
    def key(s): return (s.o, min(s.A, s.B), max(s.A, s.B))
    def lv(s): return s.A
    def text(s): return f'{s.g}<br>{s.e} ='
    def show(s): return f'{s.g}. Find {s.e}.'
    def how(s): return [f'Use the fact you know: {s.A} {S(s.o)} {s.B} = [[{s.k}]]', f'Now think of tens: {s_(s.A, "ten")} {S(s.o)} {s_(s.B, "ten")} = [[{s.k}]] {"ten" if s.k == 1 else "tens"}', f'Write the number: {s.e} = [[{s.a}]]']
    def say(s): return f'{s.g}. / So {s_(s.A, "ten")} {"and" if s.o == "+" else "take away"} {s_(s.B, "ten")} is {s_(s.k, "ten")}.'
    def cv(s): return ([f'Take {s_(s.A, "tens rod")}.', f'{"Add" if s.o == "+" else "Take away"} {s_(s.B, "tens rod")}.', 'Count the tens.'], [f'Draw {s_(s.A, "ten")}.', f'{"Draw" if s.o == "+" else "Cross out"} {s_(s.B, "ten")}{" more" if s.o == "+" else ""}.', 'Count the tens.'])
    def tools(s): a, b = s.A * 10, s.B * 10; return [b10(a, b, s.o), nl([a, s.r], 0, 100, 10), pw('?', [a, b], s.r) if s.o == '+' else pw(a, [b, '?'], s.r)]
    def pc(s, two, y=18):
        if s.o == '+': return blocks(y, [(s.A, 0, B5, 0, 0, s.A * 10)] + ([(s.B, 0, O5, 0, 0, s.B * 10)] if two else []), gap=22)
        return blocks(y, [(s.A, 0, B5, s.B if two else 0, 0, f'{s.e} = {s.r}' if two else s.A * 10)])
    def figs(s): return s.pc(False), s.pc(True)
    def cards(s):
        a, b, k = s.A, s.B, s.k; f = S(s.o); d = lambda n, c, x, m: ''.join(dot(x + i % 5 * 19, 50 + i // 5 * 19, '', c, 8) for i in range(n))
        return [('Use the fact you know', f'{{b:{a}}} {f} {{o:{b}}} = {{y:{k}}}.', lines((f'{a} {f} {b} = {k}', '#111'), z=34, y=80)), ('Now think of tens', f'{{b:{s_(a, "ten")}}} {f} {{o:{s_(b, "ten")}}} = {{y:{s_(k, "ten")}}}.', s.pc(True, 28)), ('Write the number', f'{s_(k, "ten")} is {{y:{s.a}}}. {{g:✓}}', lines((f'{a} {f} {b} = {k}', '#111'), (f'{s.e} = {s.a}', '#111', 1), z=27, y=52, g=50))], f'{s.e} is <b>not</b> {k}. We have tens.' + ('' if k > 9 else f' Write only one 0: {s.a}.'), f'“{a} {"and" if s.o == "+" else "take away"} {b} is {k}. So {a}0 {"and" if s.o == "+" else "take away"} {b}0 is {s.a}.”'
    fix = 'Count the tens.'
    def wrong(s): return (str(s.k), 'forgot that the numbers are tens') if (s.A + s.B) % 2 else (str(s.k * 100), 'wrote one 0 too many') if s.k < 10 else ('', '')


# ------------------------------------------------------------------ both sides are the same
class Bal(G):
    rt_skip = "numberline"      # with a wrong claim in the prompt the number line has no Show me
    blank = True
    """a + b = c + ? ; a − b = c − ? ; a − ? = c + d"""
    title = 'Make both sides the same'
    def __init__(s, a, b, c, o, p): s.A, s.B, s.C, s.o, s.p = a, b, c, o, p; s.t = a + b if o == '+' else a - b; s.r = s.t - c if p == '+' else c - s.t; s.a = str(s.r); s.l = f'{a} {S(o)} {b}'; s.e = s.l; s.title = {'++': 'Both sides add', '--': 'Both sides subtract', '-+': 'Subtract, then add', '+-': 'Add, then subtract'}[o + p]
    def ok(s): return 0 < s.r < 30 and s.t > 0 and s.r != s.B and s.C != s.A and s.C != s.B
    def key(s): return s.A, s.B, s.C
    def lv(s): return s.t
    def fill(s, v): return f'{s.l} = {s.C} {S(s.p)} {v}'
    def text(s): return s.fill('___')
    def show(s): return s.fill('?')
    def sq(s): return s.fill('?')
    def fin(s): return s.fill(s.a)
    def how(s): return [f'Find the side you know: {s.l} = [[{s.t}]]', f'Match the other side: {s.C} {S(s.p)} [[{s.r}]] = {s.t}', f'Check both sides: {s.t} = [[{s.t}]]']
    def say(s): return f'= means both sides are the same. / {s.l} is {s.t}, so the other side is {s.t} too.'
    def cv(s): return ([f'Find {s.l} with counters or base 10.', f'Start the other side at {s.C}.', f'{"Add" if s.p == "+" else "Take away"} until it is {s.t}.'], [f'Draw a number line. Mark {s.t}.', f'Start at {s.C}.', f'Jump to {s.t}. Count the jump.'])
    def tools(s): return [bar(mode='partwhole', whole=s.t, parts=[s.C, '?'], answer=s.r), pw(s.t, [s.C, '?'], s.r), nl([s.C, s.t])] if s.p == '+' else [bar(mode='partwhole', whole=s.C, parts=[s.t, '?'], answer=s.r), pw(s.C, [s.t, '?'], s.r), nl([s.C, s.t])]
    def scale(s, j, y=50):
        R = f'{s.C} {S(s.p)} {s.r if j > 1 else "?"}'; b = lambda x, t, c, l: f'<rect x="{x}" y="{y - 34}" width="92" height="38" rx="6" fill="{c}" stroke="#222" stroke-width="1.8"/>' + tx(x + 46, y - 8, t, 20) + (tx(x + 46, y + 62, l, 20, BL) if l else '')
        return b(10, s.l, LB, f'{s.t}' if j else '') + b(118, R, YE if j < 2 else LO, f'{s.t}' if j > 1 else '') + f'<path d="M8 {y + 10}H212M110 {y + 10}L94 {y + 40}H126Z" fill="#EEE" stroke="#222" stroke-width="2.4"/>' + tx(110, y - 6, '=', 20)
    def figs(s): return s.scale(0), s.scale(2)
    def cards(s): return [('Find the side you know', f'{{b:{s.l}}} = {{b:{s.t}}}.', s.scale(1, 60)), ('Match the other side', f'Start at {s.C}. {"Add" if s.p == "+" else "Take away"} {{y:?}} to get {{b:{s.t}}}.', two_bar(s.C, s.r, s.t, 62, 'b') if s.p == '+' else two_bar(s.t, s.r, s.C, 62, 'b')), ('Check both sides', f'{s.C} {S(s.p)} {{o:{s.r}}} = {{b:{s.t}}}. {{g:✓}}', s.scale(2, 60))], f'The missing number is <b>not</b> {s.t}. {s.t} is the answer to {s.l}.', f'“{s.l} is {s.t}. {s.C} {"and" if s.p == "+" else "take away"} {s.r} is {s.t} too.”'
    fix = 'Make both sides the same.'
    def wrong(s): return str(s.t), f'wrote the answer to {s.l}'


# ------------------------------------------------------------------ the lessons
def lesson(slug):
    L = Les(slug); R = L.r.randrange; C = L.r.choice; t = slug[3:]; w = lambda o, A, B, f=lambda s: True: lambda S_: (lambda s: s if s.r > 0 and s.A != s.B and s.r != s.B and f(s) else None)(Wd(R(*A), R(*B), o, S_)); U = lambda v: int(v) % 10
    jp = lambda lo, hi, o='+': lambda: Jmp(R(lo, hi), R(2, 10), o)
    if t == '10-more-10-less':
        a, b = (lambda: More10(R(12, 90), '+')), (lambda: More10(R(21, 99), '-')); st = [('Ali has QR {a}. Sara has QR 10 more than Ali.', 'How much does Sara have?', 'QR'), ('Omar has {a} stickers. Huda has 10 more than Omar.', 'How many stickers does Huda have?', 'stickers'), ('A red rope is {a} cm long. A blue rope is 10 cm longer.', 'How long is the blue rope?', 'cm'), ('Reem reads {a} pages. Yusuf reads 10 more pages than Reem.', 'How many pages does Yusuf read?', 'pages'), ('There are {a} hens on a farm. 10 more hens come.', 'How many hens are there now?', 'hens'), ('Noor has {a} beads. Nasser has 10 more than Noor.', 'How many beads does Nasser have?', 'beads'), ('A shop has {a} pens. 10 more pens come in a box.', 'How many pens are there now?', 'pens')]
        ty = [L.three(a), L.three(b), L.rt(lambda: C([a, b])(), lambda s: s.o == '+')]; ex = [prob(L.pick(a)), prob(L.pick(b))]
    elif t == 'add-across-a-10':
        ty = [L.three(jp(5, 10), lambda s: s.y > 1), L.three(jp(15, 90), lambda s: s.y > 1 and s.A < 60, 'Bigger numbers'), L.rt(jp(6, 70), lambda s: s.A > 20 and s.y > 1)]; ex = [prob(L.pick(jp(5, 10))), prob(L.pick(jp(25, 90)))]
    elif t == 'add-and-subtract-10s':
        p = lambda: Ten(R(11, 70), R(2, 7) * 10, '+', 10); m = lambda: Ten(R(41, 99), R(2, 8) * 10, '-', 10)
        ty = [L.three(p, lambda s: s.r < 80), L.three(m, lambda s: s.r > 20), L.words(mix(L, 4, 3), lambda S_: (lambda o: (lambda s: s if 9 < s.r < 100 and s.r != s.B and U(s.A) else None)(Wd(R(12, 60) if o == '+' else R(41, 99), R(2, 6) * 10, o, S_[1])))(S_[0]), keep=True)]; ex = [prob(L.pick(p)), prob(L.pick(m))]
    elif t == 'add-and-subtract-1s':
        p = lambda: Ten(R(21, 98), R(2, 8), '+', 1); m = lambda: Ten(R(22, 99), R(2, 8), '-', 1)
        ty = [L.three(p, lambda s: s.t < 7), L.three(m, lambda s: s.t < 7), L.rt(lambda: C([p, m])(), lambda s: s.o == '+')]; ex = [prob(L.pick(p)), prob(L.pick(m))]
    elif t == 'add-three-1-digit-numbers':
        f = lambda: Add3(R(1, 10), R(1, 10), R(1, 10)); g = lambda: Add3(R(1, 10), R(1, 10), R(2, 10), True)
        st = [('Ali has {a} red pens, {b} blue pens and {c} green pens.', 'How many pens in all?', 'pens'), ('{a} cats, {b} hens and {c} goats are on a farm.', 'How many animals in all?', 'animals'), ('Sara has {a} dates. Sara gets {b} more. Then Sara gets {c} more.', 'How many dates now?', 'dates'), ('A box has {a} cars, {b} buses and {c} trucks.', 'How many toys in all?', 'toys'), ('{a} birds are in a tree. {b} birds come. Then {c} birds come.', 'How many birds now?', 'birds'), ('Omar reads {a} pages, then {b} pages, then {c} pages.', 'How many pages in all?', 'pages'), ('A vase has {a} red, {b} white and {c} pink flowers.', 'How many flowers in all?', 'flowers')]
        ty = [L.three(f, lambda s: s.p == (0, 2) and len(set(s.key())) == 3), L.three(g), L.words(st, mk3(L, R), 'Solve a word problem')]; ex = [prob(L.pick(f)), prob(L.pick(g))]
    elif t == 'add-to-the-next-10':
        f = lambda k: lambda: (lambda a: Bond(a, (a // 10 + 1) * 10, 'next', k) if a % 10 not in (0, 5) else None)(R(12, 99))
        def f1(): a = R(12, 95); return Bond(a, (a // 10 + 1) * 10, 'next', C([0, 0, 1])) if a % 10 else None
        ty = [L.three(f(0), lambda s: s.A < 60), L.three(f(1), lambda s: s.A < 60, 'The missing number is first'), L.rt(f1, lambda s: s.A < 60)]; ex = [prob(L.pick(f(0))), prob(L.pick(f(1)))]
    elif t in ('add-two-2-digit-numbers-across-a-10', 'add-two-2-digit-numbers-not-across-a-10', 'subtract-two-2-digit-numbers-across-a-10', 'subtract-two-2-digit-numbers-not-across-a-10'):
        o = '+' if t[0] == 'a' else '-'; X = 'not' not in t; f = lambda: (lambda s: s if s.x == X and (o == '+' or s.r > 9) else None)(Col(R(12, 90), R(12, 60), o)); 
        def mk(S_): c = f(); return Wd(c.A, c.B, o, S_) if c and c.ok() and (o == '+' or c.r > 9) else None
        pool = ADD if o == '+' else SUB[:5] + SUB[5:8] + MORE[:3]
        ty = [L.three(f, lambda s: (s.A + s.B < 80 or o == '-') and len({s.t, s.u, s.n, s.m}) == 4 and s.r % 10), L.rt(f, lambda s: s.A < 60), L.words(pool, mk)]; ex = [prob(L.pick(f)), prob(L.pick(f))]
    elif t == 'bonds-to-10':
        e, g = ([v for v in range(1, 10) if v not in (5, x)] for x in (6, 3)); L.r.shuffle(e); L.r.shuffle(g); f = lambda v, k: lambda: Bond(v, 10, 'ten', k)
        a = [f(6, 0)] + [f(v, k) for v, k in zip(e, [0, 0, 1, 0, 2, 1])]; b = [f(3, 3)] + [f(v, 3) for v in g[:6]]
        st = [('Omar has 10 dates. Omar eats {b} dates.', 'How many dates are left?', 'dates'), ('There are 10 birds. {b} birds fly away.', 'How many birds are left?', 'birds'), ('Sara needs 10 beads. Sara has {b} beads.', 'How many more beads does Sara need?', 'beads'), ('10 children are in a park. {b} are boys.', 'How many are girls?', 'girls'), ('A box holds 10 eggs. There are {b} eggs in it.', 'How many more eggs fit?', 'eggs'), ('Huda has 10 pens. {b} pens are red. The other pens are blue.', 'How many pens are blue?', 'pens'), ('Ali needs QR 10. Ali has QR {b}.', 'How much more does Ali need?', 'QR')]
        ty = [L.three(a, sort=False), L.three(b), L.words(st, lambda S_: (lambda b: Wd(10, b, '-', S_))(R(2, 9)))]; ex = [prob(Bond(e[6], 10, 'ten', 0)), prob(Bond(g[6], 10, 'ten', 3))]
    elif t == 'bonds-to-100-tens':
        e = [v for v in range(1, 10) if v != 5 and v != 7]; L.r.shuffle(e); f = lambda k, v: lambda: Bond(v * 10, 100, 'tens', k); g = [v for v in range(1, 10) if v not in (5, 4)]; L.r.shuffle(g)
        st = [('Reem has 100 beads. Reem uses {b} beads.', 'How many beads are left?', 'beads'), ('A book has 100 pages. Ali reads {b} pages.', 'How many pages are left?', 'pages'), ('Sara needs QR 100. Sara has QR {b}.', 'How much more does Sara need?', 'QR'), ('A hall has 100 chairs. {b} chairs are full.', 'How many chairs are empty?', 'chairs'), ('A rope is 100 cm long. Omar cuts off {b} cm.', 'How much rope is left?', 'cm'), ('A shop has 100 eggs. It sells {b} eggs.', 'How many eggs are left?', 'eggs'), ('There are 100 children. {b} are boys.', 'How many are girls?', 'girls')]
        x = [f(0, 7)] + [f(k, v) for k, v in zip([0, 0, 0, 1, 2, 1], e)]
        ty = [L.three(x, sort=False), L.type('Is it right?', chRt(Bond(40, 100, 'tens', 0)), [right(Bond(g[i] * 10, 100, 'tens', [0, 1][i]), L.who[i], L.oks[i], 1 - i) for i in range(2)], [right(Bond(g[i] * 10, 100, 'tens', [0, 2, 1, 0][i - 2]), L.who[i], L.oks[i]) for i in range(2, 6)]), L.words(st, lambda S_: (lambda b: Wd(100, b * 10, '-', S_) if b != 5 else None)(R(1, 10)))]; ex = [prob(Bond(e[6] * 10, 100, 'tens', 0)), prob(Bond(50, 100, 'tens', 1))]
    elif t == 'fact-families-addition-and-subtraction-bonds-within-20':
        f = lambda k: lambda: Fam(R(2, 17), R(2, 13), k); big_ = lambda s: s.w > 10
        ty = [L.three([f(1), f(1), f(2), f(0), f(1), f(2), f(1)], f=big_), L.three(lambda: Fam4(R(2, 16), R(2, 10)), f=big_), L.rt(lambda: f(C([1, 2, 2]))(), f=lambda s: big_(s) and s.w + max(s.A, s.B) < 40)]; ex = [prob(L.pick(f(1), big_)), prob(L.pick(lambda: Fam4(R(2, 16), R(2, 10)), big_))]
    elif t == 'missing-number-problems':
        a = lambda: Bal(R(11, 45), R(2, 10), R(11, 50), '+', '+'); b = lambda: Bal(R(21, 60), R(3, 10), R(2, 6) * 10, '-', '-'); c = lambda: Bal(R(3, 10) + R(1, 3) * 10, R(2, 9), R(1, 3) * 10, '-', '+'); near = lambda s: abs(s.A - s.C) < 7 and s.r < 13
        ty = [L.three(a, f=near), L.three(b, f=lambda s: 0 < s.A - s.C < 8), L.rt(lambda: C([a, c])(), lambda s: s.p == '+' and s.o == '+', f=lambda s: s.r < 13 and s.t < 60)]; ex = [prob(L.pick(a, near)), prob(L.pick(b, lambda s: 0 < s.A - s.C < 8))]
    elif t == 'mixed-addition-and-subtraction':
        f = lambda o, X=None: lambda: (lambda s: s if X is None or s.x == X else None)(Sg(R(21, 90), R(12, 60), o))
        pairs = [f('+', False), f('+', False), f('-', False), f('-', False), f('+', False), f('-', True), f('+', True)]
        P7 = [('+', ADD[0]), ('-', MORE[0]), ('+', ADD[4]), ('-', SUB[4]), ('+', ('Yusuf has {a} blue beads. Yusuf has {b} more green beads than blue beads.', 'How many green beads?', 'beads')), ('-', ('Noor has {a} shells. Aisha has {b} fewer shells than Noor.', 'How many shells does Aisha have?', 'shells')), ('-', SUB[6])]
        def mk(S_): s = f(S_[0])(); return Wd(s.A, s.B, S_[0], S_[1]) if s and s.ok() else None
        ty = [L.three(pairs, lambda s: s.A > s.B + 9 and len({s.t, s.u, s.n, s.m}) == 4, name='Look at the sign', sort=False), L.words(P7, mk, 'Add or subtract?', True), L.rt(lambda: Sgn(R(21, 60), R(12, 39), C('+-')), lambda s: s.o == '-')]; ex = [prob(L.pick(f('+', False))), prob(L.pick(f('-', False)))]
    elif t == 'related-facts':
        a, b = (lambda: Rel(R(1, 9), R(1, 9), '+')), (lambda: Rel(R(3, 11), R(1, 9), '-')); big_ = lambda s: min(s.A, s.B, s.k) > 0 and s.A < 10
        ty = [L.three(a, lambda s: s.k < 9 and min(s.A, s.B) > 1, f=lambda s: s.A < 10), L.three(b, lambda s: s.k > 1, f=lambda s: s.A > 3), L.rt(lambda: C([a, b])(), lambda s: s.o == '+' and s.wrong()[1].startswith('wrote'))]; ex = [prob(L.pick(a, lambda s: s.A < 10)), prob(L.pick(b))]
    elif t == 'solve-one-step-word-problems-within-20-using-bar-models':
        ty = [L.words(ADD, w('+', (4, 13), (3, 10), lambda s: 10 < s.r <= 20), 'Find the total'), L.words(SUB, w('-', (11, 21), (3, 13), lambda s: s.r > 2), 'Find the part that is left'), L.words(MORE, w('-', (11, 21), (3, 13), lambda s: s.r > 1), 'Find how many more')]
        ex = [word(L.pick(lambda: w('+', (4, 13), (3, 10), lambda s: 10 < s.r <= 20)(('Mariam makes {a} big cakes and {b} small cakes.', 'How many cakes in all?', 'cakes')))), word(L.pick(lambda: w('-', (11, 21), (3, 13))(('A shelf has {a} books. Khalid takes {b} books.', 'How many books are left?', 'books'))))]
    elif t == 'subtract-a-1-digit-number-from-a-2-digit-number-across-a-10':
        f = jp(21, 99, '-'); ty = [L.three(f, lambda s: s.y > 1 and s.A < 60), L.rt(f, lambda s: s.A < 60 and s.wrong()[1].startswith('turned')), L.words(SUB, lambda S_: (lambda s: Wd(s.A, s.B, '-', S_) if s.ok() else None)(jp(21, 70, '-')()))]; ex = [prob(L.pick(f)), prob(L.pick(f))]
    elif t == 'subtract-across-10':
        f = jp(11, 19, '-'); ty = [L.three(f, lambda s: s.y > 1 and s.x > 1), L.rt(f, lambda s: s.x > 1), L.words(SUB, lambda S_: (lambda s: Wd(s.A, s.B, '-', S_) if s.ok() else None)(f()))]; ex = [prob(L.pick(f)), prob(L.pick(f))]
    elif t == 'subtract-from-a-10':
        f = lambda: Bond(R(1, 10), R(2, 11) * 10, 'next', 3); g = lambda s: s.w > 10 and s.A != 5; h = lambda S_: (lambda w_, b: Wd(w_, b, '-', S_))(R(2, 9) * 10, R(2, 10))
        ty = [L.three(f, lambda s: s.w in (30, 40), f=g), L.rt(f, lambda s: s.w in (40, 50, 60), f=g), L.words(SUB, h)]; ex = [prob(L.pick(f, g)), prob(L.pick(f, g))]
    return L.done(ty, ex)
class Sgn(Col):
    """the wrong sign"""
    def wrong(s): v = s.A - s.B if s.o == '+' else s.A + s.B; return (str(v), f'{"subtracted" if s.o == "+" else "added"}, but the sign is {S(s.o)}') if not s.x and 0 < v < 100 else ('', '')
    fix = 'Look at the sign first.'
class Sg(Col):
    """+ and − mixed: read the sign first"""
    def how(s): h = Col.how(s); t = lambda v: 'Do the' + v[v.index(' the ') + 4:]; o = t(h[1]); return [f'Look at the sign: I [[{"add" if s.o == "+" else "subtract"}]]', o.replace('ones: ', 'ones: exchange, ') if s.x and s.o == '-' else o, t(h[2])]
    def cards(s):
        p = s.o == '+'; c = Col.cards(s)[0]; w = 'add' if p else 'subtract'
        return [('Look at the sign', f'The sign is {{r:{S(s.o)}}}. So I {{y:{w}}}.', lines((s.e, '#111'), ('+ add', RE if p else '#888', 1) if p else ('+ add', '#888'), (f'{M} subtract', RE, 1) if not p else (f'{M} subtract', '#888'), z=25, y=38, g=42)), ('Do the ones', *c[1][1:]), ('Do the tens', *c[2][1:])], f'Look at the sign each time. {s.e} is <b>not</b> {s.A - s.B if p else s.A + s.B}.', f'“The sign is {S(s.o)}, so I {w}. {s.e} = {s.a}.”'
def mix(L, a, b):
    p, q = ADD[:], SUB[:5]; L.r.shuffle(p); L.r.shuffle(q); x = [('+', v) for v in p[:a]] + [('-', v) for v in q[:b]]; return [x[i] for i in (0, a, 1, a + 1, 2, a + 2, 3)]
def mk3(L, R): return lambda S_: W3([R(2, 10), R(2, 10), R(2, 10)], S_)

LIST = ['10-more-10-less', 'add-across-a-10', 'add-and-subtract-10s', 'add-and-subtract-1s', 'add-three-1-digit-numbers', 'add-to-the-next-10', 'add-two-2-digit-numbers-across-a-10', 'add-two-2-digit-numbers-not-across-a-10', 'bonds-to-10', 'bonds-to-100-tens', 'fact-families-addition-and-subtraction-bonds-within-20', 'missing-number-problems', 'mixed-addition-and-subtraction', 'related-facts',
        'solve-one-step-word-problems-within-20-using-bar-models', 'subtract-a-1-digit-number-from-a-2-digit-number-across-a-10', 'subtract-across-10', 'subtract-from-a-10', 'subtract-two-2-digit-numbers-across-a-10', 'subtract-two-2-digit-numbers-not-across-a-10']
def lessons(): return {'g1-' + t: lesson('g1-' + t) for t in LIST}


# ------------------------------------------------------------------ the skill pages (skill.py): new problems for each type
def skill_more():
    return {'g1-bonds-to-10': [[], again([prob(Bond(v, 10, 'ten', 3)) for v in (5, 2, 8, 6, 1, 7, 9, 4, 3)]), []]}      # all the facts there are
