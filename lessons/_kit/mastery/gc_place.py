"""Mastery Practice: whole numbers, Grades 3 and 4: make and read numbers, partition, 1 to 100,000 more or less, compare, order, words."""
from gc_base import *

COL = [RE, GR, BL, OR, RE, GR, BL]          # a color for each place (index = the place)
def bits(n): return [(e, d) for e, d in digs(n) if d]
def val(e, d=1): return c(d * 10 ** e)
def say_parts(n):
    L = [f'{d} {pn(e, d)}' for e, d in bits(n)]; return ', '.join(L[:-1]) + ' and ' + L[-1] if len(L) > 1 else L[0]
def brk(t):
    """a long sum: a new line after a plus sign near the middle"""
    if len(t) < 27: return t
    i = min((i for i in range(len(t)) if t[i] == '+'), key=lambda i: abs(i - len(t) * .55)); return t[:i + 1] + '<br>' + t[i + 2:]
def cvp(n): return ([f'Make {c(n)} with place value cards or counters.', 'Put each digit in its place.', 'Read each place.'], ['Draw a place value chart.', f'Write the digits of {c(n)}.', 'Read the name of each place.'])
def cards(n): return dict(k='arrowcards', n=n, split=True)
def few(n): return len(bits(n)) > 1
def uniq(n): L = [d for _, d in bits(n)]; return len(set(L)) == len(L)
def zero(n): return '0' in str(n)[:-1] or str(n)[-1] == '0'
def left(n): return f'{(len(str(n)) - 1)}'


class Num(K):
    e_ = None
    def __init__(s, n): s.n = n; s.a = c(n); s.e = say_parts(n)
    def key(s): return s.n
    def ok(s): return few(s.n)
    def cv(s): return cvp(s.n)


class Make(Num):
    """3 hundreds and 5 ones: write the number"""
    title = 'Write the number'; fix = 'Write 0 in an empty place.'
    def text(s): return f'Write the number: {s.e}.'
    def sq(s): return ' + '.join(str(d * 10 ** e) for e, d in bits(s.n)) + ' = ?'
    def solve(s): return f'Solve it yourself: [[{s.a}]]'
    def show(s): return s.e
    def Z(s): return [e for e, d in digs(s.n) if not d]
    def how(s): return [f'Draw the places: draw [[{len(str(s.n))}]]', f'Put the digits in: [[{len(str(s.n))}]] digits' if len(str(s.n)) > 5 else 'Put the digits in: any empty? [[' + ('Yes, the ' + ' and '.join(pn(e) for e in s.Z()) if s.Z() else 'No') + ']]', f'Write the number: [[{s.a}]]']
    def drawn(s): return row(s.n, 50, 50, blank=range(9))
    def say(s): return 'I put each digit in its place. / I write 0 in an empty place.'
    def tools(s): return [pv(s.n), pw('?', [d * 10 ** e for e, d in bits(s.n)], s.n), dict(k='base10', a=s.n) if s.n < 1000 else cards(s.n)]
    def figs(s): return row(s.n, 46, 50, blank=range(9)), row(s.n, 46, 50, {e: RE if e in s.Z() else BL for e in range(7)}, s.Z())
    def wrong(s):
        z = [e for e in s.Z() if any(d for f, d in digs(s.n) if f < e)] or s.Z()
        return (c(int(str(s.n).replace('0', '', 1) if z else 0)), f'did not write 0 {pn(z[0])}') if z else (c(int(str(s.n)[:-2] + str(s.n)[-1] + str(s.n)[-2])), 'mixed up the tens and the ones')
    def cards(s):
        Z = s.Z(); w = s.wrong()[0]
        return [('Draw the places', f'The first part is {pn(len(str(s.n)) - 1)}, so draw {{y:{len(str(s.n))} places}}.', row(s.n, 50, 50, blank=range(9))), ('Put the digits in', 'Each {b:digit} goes under its name.', row(s.n, 50, 50, {e: BL for e in range(7)}, blank=Z)),
                ('Write the number', f'No {" and no ".join(pn(e) for e in Z)}: write {{r:0}}. The number is {{y:{s.a}}}. {{g:✓}}', row(s.n, 24, 46, {e: RE if e in Z else BL for e in range(7)}, Z) + big(s.a, 124, 32))], f'It is <b>not</b> {w}. Keep the {pn(Z[0])} place.', f'“There are no {pn(Z[0])}, so I write 0.”'


class Many(Num):
    """245 = ___ hundreds, 4 tens and 5 ones"""
    title = 'Find how many in a place'
    def __init__(s, n, e): s.n = n; s.p = e; s.d = dict(digs(n))[e]; s.a = str(s.d); s.e = c(n)
    def key(s): return s.n
    def ok(s): return few(s.n) and s.d > 1 and uniq(s.n)
    def fill(s, v): L = [f'{v if e == s.p else d} {pn(e, d)}' for e, d in bits(s.n)]; return f'{c(s.n)} = ' + ', '.join(L[:-1]) + ' and ' + L[-1]
    def text(s): return s.fill('___')
    def sq(s): return f'How many {pn(s.p)} are in the {pn(s.p)} place of {c(s.n)}?'
    def how(s): return [f'Put the digits in places: {s.e}', f'Find the place: count [[{s.p + 1}]] from the right', f'Read the digit: [[{s.d}]]']
    def say(s): return 'I put each digit in its place. / I read the place.'
    def tools(s): return [pv(s.n), dict(k='base10', a=s.n) if s.n < 1000 else cards(s.n)]
    def figs(s): return row(s.n, 46, 50), row(s.n, 28, 48, {s.p: BL}, (s.p,)) + tx(110, 112, f'{s.d} {pn(s.p, s.d)}', 22, BL)
    def cards(s): return [('Put the digits in places', f'{c(s.n)} has {len(str(s.n))} digits. Write one in each place.', row(s.n, 50, 50)), ('Find the place', f'Look for the {pn(s.p)}. Look under {{y:{SH[s.p]}}}.', row(s.n, 50, 50, {s.p: BL}, (s.p,))), ('Read the digit', f'There are {{b:{s.d} {pn(s.p, s.d)}}}. {{g:✓}}', row(s.n, 24, 46, {s.p: BL}, (s.p,)) + tx(110, 122, f'{s.d} {pn(s.p, s.d)} = {val(s.p, s.d)}', 21, BL))], f'Count the places from the <b>right</b>. The ones are the last digit.', f'“The {s.d} is in the {pn(s.p)} place.”'


class Val(Num):
    title = 'Find the value of a digit'
    def __init__(s, n, e): s.n = n; s.p = e; s.d = dict(digs(n))[e]; s.a = val(e, s.d); s.e = f'the value of the {s.d} in {c(n)}'
    def key(s): return s.n
    def ok(s): return s.d and str(s.n).count(str(s.d)) == 1
    def text(s): return f'What is {s.e}?'
    def sq(s): return s.text()
    def fill(s, v): return f'the {s.d} in {c(s.n)} is worth {v}'
    def fin(s): return cap(s.fill(s.a))
    def right_(s): return f'The number is {s.a}'
    def show(s): return f'the {s.d} in {c(s.n)}'
    def how(s): return [f'Put the digits in places: {c(s.n)}', f'Name the place: [[{s.d} {pn(s.p, s.d)}]]', f'Write the value: [[{s.a}]]']
    def say(s): return 'I put each digit in its place. / I read the name of the place.'
    def tools(s): return [pv(s.n), pw(s.n, [d * 10 ** e if e != s.p else '?' for e, d in bits(s.n)], s.d * 10 ** s.p), cards(s.n)]
    def figs(s): return row(s.n, 46, 50), row(s.n, 28, 48, {s.p: BL}, (s.p,)) + tx(110, 114, f'{s.d} {pn(s.p, s.d)} = {s.a}', 18, BL)
    def cards(s): return [('Put the digits in places', 'Start with the ones on the right.', row(s.n, 50, 50, {s.p: BL})), ('Name the place', f'The {{b:{s.d}}} is in the {{y:{pn(s.p)}}} place.', row(s.n, 24, 48, {s.p: BL}, (s.p,)) + tx(110, 122, f'{s.d} {pn(s.p, s.d)}', 20, BL)), ('Write the value', f'Keep the {{b:{s.d}}}. Then write {{y:{s.p} zero{"s" if s.p > 1 else ""}}}: {s.a}. {{g:✓}}', tx(110, 50, s.d, 36, BL) + arr(110, 62, 110, 86) + big(s.a, 122, 34, BL))], f'The value of the {s.d} is <b>not</b> {s.d}. Its place is {pn(s.p)}.', f'“The {s.d} is {s.d} {pn(s.p, s.d)}. Its value is {s.a}.”'
    def wrong(s): return val(s.p - 1, s.d), 'read the wrong place'


class Exp(Num):
    """write in expanded form"""
    title = 'Write in expanded form'; fix = 'Look at the place of each digit.'
    def __init__(s, n): s.n = n; s.a = ' + '.join(val(e, d) for e, d in bits(n)); s.e = c(n)
    def ok(s): return len(bits(s.n)) > 1
    def text(s): return f'Write {s.e} in expanded form.'
    def sq(s): return s.text()
    def Z(s): return [e for e, d in digs(s.n) if not d]
    def how(s):
        B = bits(s.n); return ['Read each place: [[w|' + (say_parts(s.n) if len(B) < 4 else ', '.join(f'{d} {SH[e]}' for e, d in B)) + ']]', 'Write each value: [[w|' + ' and '.join(val(e, d) for e, d in B) + ']]', f'Add the values: [[w|{s.a}]]']
    def say(s): return 'Each digit has its own value. / I add the values.'
    def tools(s): return [pv(s.n), pw(s.n, [d * 10 ** e for e, d in bits(s.n)], s.n), dict(k='base10', a=s.n) if s.n < 1000 else cards(s.n)]
    def two(s, y, k=1):
        B = [(val(e, d), COL[e]) for e, d in bits(s.n)]; L = [B] if sum(len(x) + 2.2 for x, _ in B) < 20 else [B[:len(B) // 2], B[len(B) // 2:]]; o = ''; z = min(21, 205 / max(sum(len(x) + 2.6 for x, _ in l) - 2 for l in L) / .54)
        for j, l in enumerate(L):
            W = sum(len(x) * z * .56 for x, _ in l) + z * 1.3 * (len(l) - (0 if j < len(L) - 1 else 1)); X = 110 - W / 2
            for i, (x, k_) in enumerate(l):
                w = len(x) * z * .56; o += tx(round(X + w / 2, 1), y + j * 30, x, round(z, 1), k_); X += w
                if i < len(l) - 1 or j < len(L) - 1: o += tx(round(X + z * .65, 1), y + j * 30, '+', round(z, 1)); X += z * 1.3
        return o
    def figs(s): return row(s.n, 46, 50), row(s.n, 22, 44, {e: COL[e] for e in range(7)}) + s.two(94)
    def cards(s):
        B = bits(s.n); h = min(33, 118 / len(B)); Z = s.Z(); C = {e: COL[e] for e in range(7)}
        return [('Read each place', 'Name the place of every digit.', row(s.n, 50, 50, C)), ('Write each value', 'One value for each digit.' + (' {y:0 has no part.}' if Z else ''), ''.join(tx(112, round(6 + h * (i + .72), 1), f'{d} {pn(e, d)}', 14 if len(B) < 6 and e < 4 else 11.5, COL[e], 'end') + tx(122, round(6 + h * (i + .72), 1), '=', 15) + tx(172, round(6 + h * (i + .72), 1), val(e, d), 18, COL[e]) for i, (e, d) in enumerate(B))),
                ('Add the values', 'Put {r:+} between the values. This is the expanded form. {g:✓}', big(c(s.n), 40, 30) + tx(110, 70, '=', 24) + s.two(100))], f'Do not forget the 0 in {c(s.n)}. There is no {pn(Z[0])} part.' if Z else f'The first {B[0][1]} is <b>not</b> worth {B[0][1]}. It is {val(*B[0])}.', f'“{c(s.n)} is ' + ', '.join(f'{d} {pn(e, d)}' for e, d in B[:-1]) + f' and {B[-1][1]} {pn(*B[-1])}.”'
    def wrong(s):
        B = bits(s.n); z = s.Z(); i = next((i for i in range(1, len(B)) if any(q > B[i][0] for q in z)), 1); e, d = B[i]
        return ' + '.join(val(f + (1 if i == j else 0), q) for j, (f, q) in enumerate(B)), f'did not write {d} {pn(e, d)}'


class Gap(Num):
    """456 = 400 + ___ + 6"""
    title = 'Find the missing part'; fix = 'Look at each digit.'
    def __init__(s, n, e): s.n = n; s.p = e; s.d = dict(digs(n))[e]; s.a = val(e, s.d); s.e = c(n)
    def ok(s): return s.d > 0 and len(bits(s.n)) > 2
    def fill(s, v): return f'{s.e} = ' + ' + '.join(v if e == s.p else val(e, d) for e, d in bits(s.n))
    def text(s): return brk(s.fill('___'))
    def show(s): return s.fill('?')
    def rest(s): return s.n - s.d * 10 ** s.p
    def sq(s): return f'{s.n} − {s.rest()} = ?'
    def how(s): return ['Match the parts and the digits.', f'Find the empty one: the [[{pn(s.p)}]]', f'Write its value: [[{s.a}]]']
    def say(s): return 'I check each place. / One place has no part yet.'
    def tools(s): return [pw(s.n, [d * 10 ** e if e != s.p else '?' for e, d in bits(s.n)], s.d * 10 ** s.p), pv(s.n), cards(s.n)]
    def figs(s): return row(s.n, 46, 50), row(s.n, 28, 48, {s.p: BL}, (s.p,)) + tx(110, 114, f'{s.d} {pn(s.p, s.d)} = {s.a}', 18, BL)
    def cards(s): return [('Match the parts', 'Match each part with its {o:digit}. Color the digit.', row(s.n, 50, 50, {e: OR for e, d in bits(s.n) if e != s.p})), ('Find the empty one', f'The {{y:{pn(s.p)}}} have no part. The digit is {{b:{s.d}}}.', row(s.n, 50, 50, {s.p: BL} | {e: OR for e, d in bits(s.n) if e != s.p}, (s.p,))), ('Write its value', f'{s.d} {pn(s.p, s.d)} is {{y:{s.a}}}. {{g:✓}}', tx(110, 50, f'{s.d} {pn(s.p, s.d)}', 22, BL) + arr(110, 60, 110, 84) + big(s.a, 120, 34, BL))], f'Do not write only {s.d}. The {s.d} is worth {s.a}.', f'“The {pn(s.p)} are missing. {s.d} {pn(s.p, s.d)} is {s.a}.”'
    def wrong(s): return (val(s.p - 1, s.d), f'did not see that the {s.d} is in the {pn(s.p)} place') if s.p else (val(1, s.d), f'did not see that the {s.d} is in the ones place')


class Add(Num):
    """add the parts, the parts can be mixed up"""
    title = 'Add the parts'; fix = 'Put each part in its place.'
    def __init__(s, L): s.L = L; s.n = sum(L); s.a = c(s.n); s.e = ' + '.join(c(x) for x in L)
    def ok(s): return len(s.L) > 1
    def text(s): return brk(s.e + ' =')
    def sq(s): return s.e + ' = ?'
    def Z(s): return [e for e, d in digs(s.n) if not d]
    def how(s): b = max(s.L); return [f'Start with the biggest: [[{c(b)}]]', 'Put them in places: any empty? [[' + ('Yes, the ' + ' and '.join(pn(e) for e in s.Z()) if s.Z() else 'No') + ']]', f'Write the number: [[{s.a}]]']
    def say(s): return 'I start with the biggest part. / I put each part in its place.'
    def tools(s): return [pw('?', s.L, s.n), pv(s.n), dict(k='base10', a=s.n) if s.n < 1000 else cards(s.n)]
    def figs(s): return row(s.n, 46, 50, blank=range(9)), row(s.n, 28, 48, {e: RE if e in s.Z() else COL[e] for e in range(7)}, s.Z()) + big(s.a, 120, 26)
    def cards(s):
        Z = s.Z(); S = sorted(s.L, reverse=True); h = min(34, 125 / len(S))
        return [('Start with the biggest', f'Put the parts in order. {{b:{c(S[0])}}} is first.', ''.join(tx(160, round(8 + h * (i + .75), 1), c(x), round(min(24, h * .8), 1), COL[len(str(x)) - 1], 'end') for i, x in enumerate(S))), ('Put them in places', 'Each part gives one {b:digit}.', row(s.n, 50, 50, {e: COL[e] for e in range(7)}, blank=Z)), ('Write the number', (f'No {" and no ".join(pn(e) for e in Z)}: write {{r:0}}. ' if Z else '') + f'The number is {{y:{s.a}}}. {{g:✓}}', row(s.n, 24, 46, {e: RE if e in Z else COL[e] for e in range(7)}, Z) + big(s.a, 122, 30))], f'It is <b>not</b> {s.wrong()[0]}. {cap(s.fix) if not Z else "Write 0 in the empty place."}', f'“Biggest part first. The number is {s.a}.”'
    def wrong(s):
        if s.Z(): t = str(s.n).replace('0', '', 1); return c(int(t)), f'did not write 0 {pn(s.Z()[0])}'
        t = ''.join(str(x)[0] for x in s.L); return (c(int(t)), 'did not look at the place of each part') if t != str(s.n) else (c(int(t[::-1])), 'mixed up the places')


class Flex(K):
    """3,472 = 2,000 + ___ + 72: a different way to split"""
    title = 'Split in a new way'; fix = 'Add the parts to check.'
    def __init__(s, n, L, i): s.n = n; s.L = L; s.i = i; s.v = L[i]; s.a = c(s.v); s.e = c(n); s.o = [x for j, x in enumerate(L) if j != i]; s.k = sum(s.o)
    def key(s): return s.n
    def ok(s): return sum(s.L) == s.n and s.v > 10 and all(s.L) and len(set(s.L)) == len(s.L)
    def fill(s, v): return f'{s.e} = ' + ' + '.join(v if j == s.i else c(x) for j, x in enumerate(s.L))
    def text(s): return s.fill('___')
    def show(s): return s.fill('?')
    def sq(s): return f'{s.n} − {s.k} = ?'
    def how(s): return ([f'Look at the parts: {" + ".join(map(c, s.o))} = [[{c(s.k)}]]'] if len(s.o) > 1 else [f'Look at the parts: we know [[{c(s.k)}]]']) + [f'Subtract what we know: {s.e} {M} {c(s.k)} = [[{s.a}]]', f'Add to check: {s.a} + {c(s.k)} = [[{s.e}]]']
    def say(s): return 'I can split a number in many ways. / The parts must add to the whole.'
    def cv(s): return ([f'Make {s.e} with base ten blocks.', f'Move {c(s.k)} away.', 'Count the blocks that are left. Exchange if you need to.'], [f'Draw a part-whole model with {s.e} on top.', f'Write {" and ".join(map(c, s.o))} in the parts.', 'Find the part that is left.'])
    def tools(s): return [pw(s.n, [x if j != s.i else '?' for j, x in enumerate(s.L)], s.v), bar('-', s.n, s.k), col('-', s.n, s.k)]
    def pic(s, q): 
        N = len(s.L); o = ''; X = [110 + (j - (N - 1) / 2) * (72 if N < 4 else 54) for j in range(N)]; z = 15 if N < 4 else 12.5
        for x in X: o += f'<line x1="110" y1="30" x2="{x}" y2="92" stroke="#222" stroke-width="2"/>'
        o += f'<rect x="68" y="12" width="84" height="34" rx="10" fill="#fff" stroke="#222" stroke-width="1.6"/>' + tx(110, 36, s.e, 21)
        for j, x in enumerate(X): w = 33 if N < 4 else 25; o += f'<rect x="{x - w}" y="80" width="{2 * w}" height="34" rx="10" fill="{YE if j == s.i else LO}" stroke="#222" stroke-width="1.6"/>' + tx(x, 103, '?' if q and j == s.i else c(s.L[j]), z + 3 if q and j == s.i else z, '#111' if j == s.i else OR)
        return o
    def figs(s): return s.pic(True), s.pic(False)
    def cards(s): return [('Look at the parts', 'One part is {y:missing}. The parts we know: ' + ' + '.join(map(c, s.o)) + (f' = {{o:{c(s.k)}}}.' if len(s.o) > 1 else '.'), s.pic(True)), ('Subtract what we know', f'{s.e} {M} {{o:{c(s.k)}}} = {{y:{s.a}}}.', lines((s.e, '#111'), (f'{M} {c(s.k)}', OR), (s.a, BL, 1), z=26, y=38, g=42)), ('Add to check', f'All the parts make {{b:{s.e}}}. {{g:✓}}', s.pic(False))], f'Do not look only at the digits. All the parts must add to {s.e}.', f'“{s.e} take away {c(s.k)} is {s.a}.”'
    def wrong(s): d = s.v; e = len(str(d)) - 1; return c(d - 10 ** e) if d - 10 ** e > 0 else c(d * 10), 'lost 1 ' + pn(e, 1)


class Units(K):
    """4,600 = ___ hundreds"""
    title = 'Rename with one unit'; fix = 'Look at the whole number, not only one digit.'
    def __init__(s, k, e): s.k = k; s.p = e; s.n = k * 10 ** e; s.a = c(k); s.e = c(s.n); s.t = 10 ** e
    def key(s): return s.n
    def ok(s): return s.k > 10 and s.k % 10 and s.p
    def fill(s, v): return f'{s.e} = {v} {pn(s.p)}'
    def text(s): return s.fill('___')
    def show(s): return s.fill('?')
    def sq(s): return f'{s.n} ÷ {s.t} = ?'
    def how(s): h, l = divmod(s.k, 10); u_ = 10 ** (s.p + 1); return [f'Split the number: {c(h * u_)} + [[{c(l * s.t)}]]', f'Change both parts: [[{h * 10}]] and [[{l}]] {pn(s.p)}', f'Add: {h * 10} + {l} = [[{s.k}]] {pn(s.p)}']
    def say(s): return f'10 {pn(s.p)} make 1 {pn(s.p + 1, 1)}. / I count all the {pn(s.p)}.'
    def cv(s): return ([f'Make {s.e} with base ten blocks.', f'Exchange each {pn(s.p + 1, 1)} for 10 {pn(s.p)}.', f'Count the {pn(s.p)}.'], ['Draw a place value chart.', f'Write {s.e}.', f'Cover the places after the {pn(s.p)}. Read what is left.'])
    def tools(s): return [pv(s.n), dict(k='barmodel', mode='group', total=s.n, each=s.t, groups='?', answer=s.k), dict(k='pvslide', n=str(s.n), op='÷', by=s.t)]
    def figs(s): return row(s.n, 46, 50), row(s.n, 28, 48, {e: BL if e >= s.p else '#999' for e in range(7)}, range(s.p, 7) if len(str(s.n)) > 6 else [e for e, _ in digs(s.n) if e >= s.p]) + tx(110, 114, f'{c(s.k)} {pn(s.p)}', 21, BL)
    def cards(s): h, l = divmod(s.k, 10); u_ = 10 ** (s.p + 1); return [('Split the number', f'{s.e} is {{b:{c(h * u_)}}} and {{o:{c(l * s.t)}}}.', bond(110, 36, s.e, c(h * u_), c(l * s.t), d=48, r=29, z=17)), ('Change both parts', f'10 {pn(s.p)} make 1 {pn(s.p + 1, 1)}. So {{b:{c(h * u_)}}} is {{b:{h * 10}}}, and {{o:{c(l * s.t)}}} is {{o:{l}}}.', lines((f'{c(h * u_)} = {h * 10} {pn(s.p)}', BL), (f'{c(l * s.t)} = {l} {pn(s.p, l)}', OR), z=22, y=54, g=48)), ('Add', f'{{b:{h * 10}}} + {{o:{l}}} = {{y:{s.k} {pn(s.p)}}}. {{g:✓}}', s.figs()[1])], f'It is <b>not</b> {l} {pn(s.p)}. The {pn(s.p + 1)} have {pn(s.p)} in them too.', f'“{s.k} {pn(s.p)} is {s.e}.”'
    def wrong(s): return str(s.k % 10), f'did not count the {pn(s.p)} in the {pn(s.p + 1)}'


class Tot(Units):
    """30 hundreds = ___"""
    title = 'Write the number from one unit'
    def __init__(s, k, e): Units.__init__(s, k, e); s.a = c(s.n); s.e = f'{k} {pn(e)}'
    def ok(s): return s.p and s.k > 9
    def fill(s, v): return f'{s.e} = {v}'
    def text(s): return s.e + ' = ___'
    def sq(s): return f'{s.k} × {s.t} = ?'
    def how(s): h, l = divmod(s.k, 10); u_ = 10 ** (s.p + 1); return [f'Think of 10: 10 {pn(s.p)} is 1 [[{pn(s.p + 1, 1)}]]', f'Change them: {s.k} {pn(s.p)} = [[{h}]] {pn(s.p + 1, h)}' + (f' and [[{l}]] {pn(s.p, l)}' if l else ''), f'Write the number: [[{s.a}]]']
    def tools(s): return [pv(s.n), dict(k='pvslide', n=str(s.k), op='×', by=s.t), dict(k='barmodel', mode='equal', groups=s.k, each=s.t, total='?', answer=s.n)]
    def cards(s): h, l = divmod(s.k, 10); u_ = 10 ** (s.p + 1); N = pn(s.p); return [('Think of 10', f'{{y:10 {N}}} make {{b:1 {pn(s.p + 1, 1)}}}.', ''.join(rect(20 + 18 * i, 18, 40, 40, LB) for i in range(10)) + top(20, 200, 36, f'1 {pn(s.p + 1, 1)}', 17, BL) + tx(110, 108, f'10 {N}', 19)), ('Change them', f'{{b:{h * 10} {N}}} is {h} {pn(s.p + 1, h)}: {{b:{c(h * u_)}}}.' + (f' {l} more is {{o:{c(l * s.t)}}}.' if l else ''), lines((f'{h * 10} {N} = {c(h * u_)}', BL), *([(f'{l} {pn(s.p, l)} = {c(l * s.t)}', OR)] if l else []), z=20, y=58 if l else 78, g=48)), ('Write the number', f'{s.e} = {{y:{s.a}}}. ' + ('' if l else f'The other way: {s.a} = {s.e}. ') + '{g:✓}', row(s.n, 34, 50, {e: BL for e in range(s.p, 7)}) + tx(110, 116, s.a, 26))], f'{s.e} is <b>not</b> {c(s.wrong_())}. Look at the unit.', f'“10 {N} make 1 {pn(s.p + 1, 1)}. {s.e} is {s.a}.”'
    def wrong_(s): return s.n // 10 if s.p > 1 or s.n % 100 == 0 else s.n * 10
    def wrong(s): w = s.wrong_(); return c(w), f'wrote {s.k} {pn(len(str(w // s.k)) - 1)}, not {s.k} {pn(s.p)}'
    def figs(s): return row(s.n, 46, 50, blank=range(9)), Units.figs(s)[1]


class Ten(Units):
    """7,000 = ___ hundreds"""
    title = 'Hundreds in a thousand'
    def ok(s): return s.k % 10 == 0 and s.p
    def how(s): h = s.k // 10; N = pn(s.p); return [f'Think of 10: 1 {pn(s.p + 1, 1)} = [[10]] {N}', f'Change them: {h} × 10 = [[{s.k}]] {N}', f'Check: {s.k} {N} = [[{s.e}]]']
    def wrong(s): return str(s.k // 10), f'counted the {pn(s.p + 1)}, not the {pn(s.p)}'


class More(K):
    """100 more than 2,942"""
    fix = 'Count in the right place.'
    def __init__(s, n, e, up): s.n, s.p, s.up = n, e, up; s.t = 10 ** e; s.r = n + s.t if up else n - s.t; s.a = c(s.r); s.w = 'more' if up else 'less'; s.e = f'{c(s.t)} {s.w} than {c(n)}'; s.S = '+' if up else M; s.q_ = n // s.t; s.title = f'Find {"more" if up else "less"}'
    def ok(s): return s.r > 0 and s.n >= s.t * (1 if s.up else 2) and (s.p < 2 or s.n % 10 ** (s.p - 1))
    def key(s): return s.n
    def cross(s): return len({x // (s.t * 10) for x in (s.n, s.r)}) > 1
    def text(s): return f'What is {s.e}?'
    def fill(s, v): return f'{s.e} is {v}'
    def right_(s): return f'The number is {s.a}'
    def sq(s): return f'{s.n} {s.S} {s.t} = ?'
    def r2(s): return s.r // s.t
    def how(s): return [f'Find the place: the [[{pn(s.p)}]]', f'Count 1 {s.w}: {c(s.q_)} {pn(s.p, s.q_)} {s.S} 1 = [[{c(s.r2())}]]', f'Write the number: [[{s.a}]]']
    def say(s): return f'{cap(s.w)} means I {"add" if s.up else "take away"} {c(s.t)}. / I look at the {pn(s.p)}.'
    def cv(s): return ([f'Make {c(s.n)} with place value counters.', f'{"Add" if s.up else "Take away"} 1 counter of {c(s.t)}.' + (' Exchange if you need to.' if s.cross() else ''), 'Read the new number.'], ['Draw a place value chart.', f'Write {c(s.n)}.', f'Change the {pn(s.p)}.'])
    def tools(s): o = '+' if s.up else '-'; return [pv(s.n), jump(o, s.n, s.t), col(o, s.n, s.t)]
    def ch(s): a, b = (str(x).rjust(7) for x in (s.n, s.r)); return [6 - i for i in range(7) if a[i] != b[i]]
    def figs(s): m = max(s.n, s.r); t = len(str(m)) - 1; H = s.ch(); return row(s.n, 46, 50, t=t), row(s.n, 22, 40, {e: BL for e in H}, t=t) + arr(110, 66, 110, 80) + row(s.r, 84, 40, {e: RE for e in H}, H, t=t, names=False)
    def cards(s):
        H = s.ch(); N = pn(s.p)
        return [('Find the place', f'{c(s.t)} is 1 {pn(s.p, 1)}. Look at the {{y:{N}}} place.', row(s.n, 50, 50, {s.p: BL}, (s.p,))), (f'Count 1 {s.w}', f'{{b:{c(s.q_)} {N}}} {"and" if s.up else "take away"} {{o:1}} is {{r:{c(s.r2())} {N}}}.', lines((f'{c(s.q_)} {N}', BL), (f'{s.S} 1 {pn(s.p, 1)}', OR), (f'{c(s.r2())} {pn(s.p, s.r2())}', RE), z=22, y=38, g=42)), ('Write the number', f'{cap(s.e)} is {{y:{s.a}}}. {{g:✓}}', s.figs()[1])], (f'It is <b>not</b> {s.wrong()[0]}. ' + ('10 of one place make 1 of the next place.' if s.cross() and s.up else 'Change only the ' + N + '.' if not s.cross() else 'Exchange 1 from the next place.')), f'“{cap(s.w)} means {"add" if s.up else "take away"}. {cap(s.e)} is {s.a}.”'
    def wrong(s):
        if s.p and s.n >= s.t * (1 if s.up else 1): v = s.n + s.t // 10 if s.up else s.n - s.t // 10; return c(v), f'changed the {pn(s.p - 1)}, not the {pn(s.p)}'
        v = s.n + 10 if s.up else s.n - 10; return c(v) if v > 0 else '', 'changed the tens, not the ones'


# ------------------------------------------------------------------ compare and order
def diff(L): m = max(len(str(x)) for x in L); A = [str(x).rjust(m, '0') for x in L]; return m - 1 - next(i for i in range(m) if len({a[i] for a in A}) > 1)
def dg(n, e): return n // 10 ** e % 10
def stack(L, hi=(), C=(BL, OR, GR, RE), rank=()):
    t = max(len(str(x)) for x in L) - 1; h = {2: 40, 3: 34, 4: 27}[len(L)]; y = {2: 34, 3: 24, 4: 22}[len(L)]; o = ''; g = lambda n, Y, k, nm: row(n, Y, h, {e: C[k] for e in range(7)}, hi, t, names=nm)
    for i, n in enumerate(L): o += g(n, y + i * (h + 2), i, not i)
    return o if not rank else f'<g transform="translate({-14 if t < 5 else -3} 14) scale({.94 if t < 5 else .9})">{o}</g>' + ''.join(dot(207, 14 + (y + i * (h + 2) + h / 2) * (.94 if t < 5 else .9), r_, YE, 11) for i, r_ in enumerate(rank))
def ctools(L): a, b, st = nice(min(L), max(L)); return [pv(L[0]) if len(L) < 4 else nl(max(0, a - st), b + st, st, labels='ends', marks=list(L)), nl(a, b, st, labels='ends', marks=list(L))] + ([dict(k='compare', a=L[0], b=L[1], towers=False)] if len(L) == 2 else [])
def ccv(L): j = ', '.join(c(x) for x in L[:-1]) + ' and ' + c(L[-1]); return ([f'Make {j} with place value counters.', 'Put the numbers one under the other.', 'Start at the left. Find the first different place.'], ['Draw a place value chart.', f'Write {j}, one under the other.', 'Circle the first different place.'])


class Cmp(K):
    title = 'Compare 2 numbers'; q = False; fix = 'Start from the left.'
    def __init__(s, a, b): s.A, s.B = a, b; s.S = '<' if a < b else '>' if a > b else '='; s.a = f'{c(a)} {s.S} {c(b)}'; s.e = f'{c(a)} and {c(b)}'; s.p = diff([a, b]) if a != b else 0; s.l = 'less' if a < b else 'greater'
    def key(s): return frozenset((s.A, s.B))
    def ok(s): return s.A != s.B
    def text(s): return f'{c(s.A)} ___ {c(s.B)}'
    def fill(s, v): return v
    def sq(s): return f'Compare {s.e}.'
    def how(s):
        if len(str(s.A)) != len(str(s.B)): return [f'Line up the places: {c(s.A)} and {c(s.B)}', f'Find the different place: only {c(max(s.A, s.B))} has [[{pn(s.p)}]]', f'Write the sign: {c(s.A)} [[{s.S}]] {c(s.B)}']
        return [f'Line up the places: {c(s.A)} and {c(s.B)}', f'Find the different place: the [[{pn(s.p)}]]', f'Write the sign: {c(s.A)} [[{s.S}]] {c(s.B)}']
    def say(s): return 'I start from the left. / I find the first different place.'
    def cv(s): return ccv([s.A, s.B])
    def tools(s): return ctools([s.A, s.B])
    def sign(s, y=80): z = min(30, 200 / (len(c(s.A)) + len(c(s.B)) + 2.6) / .56); return (lambda w1, w2, g: tx(110 - (w2 - w1) / 2 - g, y, c(s.A), round(z, 1), BL, 'end') + tx(110 - (w2 - w1) / 2, y, {'<': '&lt;', '>': '&gt;', '=': '='}[s.S], round(z, 1)) + tx(110 - (w2 - w1) / 2 + g, y, c(s.B), round(z, 1), OR, 'start'))(len(c(s.A)) * z * .56, len(c(s.B)) * z * .56, z * .62)
    def figs(s): return stack([s.A, s.B]), stack([s.A, s.B], (s.p,))
    def cards(s): x, y = dg(s.A, s.p), dg(s.B, s.p); h = max(s.A, s.B); return [('Line up the places', 'Write the numbers one under the other. {y:Ones under ones}.', stack([s.A, s.B])), ('Find the different place', f'Start from the left. Stop at the {{y:{pn(s.p)}}}: {{b:{x}}} is {"less" if x < y else "more"} than {{o:{y}}}.', stack([s.A, s.B], (s.p,))), ('Write the sign', f'The open side goes to the {{y:bigger}} number: {c(h)}. {{g:✓}}', s.sign())], 'Do not start with the ones. Start with the <b>biggest</b> place.', f'“{cap(pn(s.p))}: {x} is {"less" if x < y else "more"} than {y}. {c(s.A)} is {s.l}.”'
def cprob(s, done=0, pic=False): p = prob(s, done, pic); p['say'] = (s.say(), f'{c(s.A)} is [{s.l}] than {c(s.B)}.'); return p


class Ord(K):
    fix = 'Start from the left.'
    def __init__(s, L, up): s.L, s.up = L, up; s.R = sorted(L, reverse=not up); s.a = ', '.join(c(x) for x in s.R); s.w = 'smallest' if up else 'greatest'; s.e = ', '.join(c(x) for x in L); s.title = f'Order: {s.w} first'
    def ok(s): return len(set(s.L)) == len(s.L) and s.L != s.R and s.L != s.R[::-1]
    def key(s): return frozenset(s.L)
    def text(s): return f'Put in order, {s.w} first: {s.e}'
    def fill(s, v): return f'In order: {v}'
    def sq(s): return f'Order from {"smallest to greatest" if s.up else "greatest to smallest"}: {s.e}.'
    def how(s): return ['Line up the places: ones under ones', f'Number them: 1 is [[{c(s.R[0])}]], 2 is [[{c(s.R[1])}]]', f'Write them in order: [[{s.a}]]']
    def say(s): return 'I line up the places. / I start from the left.'
    def cv(s): return ccv(s.L)
    def tools(s): return ctools(s.L)
    def out(s): C = dict(zip(s.L, (BL, OR, GR, RE))); g = 114 / len(s.R); return ''.join(tx(118, round(10 + g * (i + .75), 1), c(x), round(min(27, g * .8), 1), C[x]) + tx(44, round(10 + g * (i + .75), 1), f'{i + 1}.', 18, RE) for i, x in enumerate(s.R))
    def figs(s): return stack(s.L), s.out()
    def cards(s): return [('Line up the places', 'Write the numbers one under the other. {y:Ones under ones}.', stack(s.L)), ('Number them', f'Start from the left. Write {{r:1}} on the {{y:{s.w}}}, then {{r:2}}, then {{r:3}}.', stack(s.L, rank=[s.R.index(x) + 1 for x in s.L])), ('Write them in order', f'Start with the {s.w}: {{y:{c(s.R[0])}}}. {{g:✓}}', s.out())], 'Read the question. Is it {y:smallest} first or {y:greatest} first?', f'“The {s.w} number is {c(s.R[0])}. It comes first.”'


CS = [('{A} walks {a} steps. {B} walks {b} steps.', 'Who walks more?', 1), ('{A} saves QR {a}. {B} saves QR {b}.', 'Who saves less?', 0), ('{A} has {a} points in a game. {B} has {b} points.', 'Who has more points?', 1), ('{A} runs {a} m. {B} runs {b} m.', 'Who runs a shorter way?', 0),
      ('{A} counts {a} beads. {B} counts {b} beads.', 'Who counts more?', 1), ('{A} types {a} words. {B} types {b} words.', 'Who types fewer words?', 0), ('{A} swims {a} m in a month. {B} swims {b} m.', 'Who swims farther?', 1)]
CB = [('Town {A} has {a} people. Town {B} has {b} people.', 'Which town has more people?', 1), ('Library {A} has {a} books. Library {B} has {b} books.', 'Which library has fewer books?', 0), ('Game {A} has {a} players. Game {B} has {b} players.', 'Which game has more players?', 1), ('Farm {A} sells {a} eggs. Farm {B} sells {b} eggs.', 'Which farm sells more?', 1),
      ('House {A} costs QR {a}. House {B} costs QR {b}.', 'Which house costs less?', 0), ('Factory {A} makes {a} pens. Factory {B} makes {b} pens.', 'Which factory makes fewer?', 0), ('Stadium {A} has {a} seats. Stadium {B} has {b} seats.', 'Which stadium has more seats?', 1)]
class Who(Cmp):
    title = 'Solve a word problem'; q = True
    def __init__(s, a, b, t, who): Cmp.__init__(s, a, b); s.t, s.who = t, who; s.cmp_ = s.a; s.w = who[0] if (a > b) == bool(t[2]) else who[1]; s.a = f'{s.w}. {s.cmp_}'
    def words(s, k): A, B = (f'{{{x}:{c(v)}}}' if k else c(v) for x, v in (('b', s.A), ('o', s.B))); t = s.t[0].replace('{A}', s.who[0]).replace('{B}', s.who[1]).replace('{a}', A).replace('{b}', B); return t + ' ' + ('{y:' + s.t[1] + '}' if k else s.t[1])
    def show(s): return s.words(True)
    def how(s): return ['Read and color: 2 numbers', f'Compare: {c(s.A)} [[{s.S}]] {c(s.B)}', f'Answer the question: [[{s.w}]]']
    def sa(s): return s.cmp_
    def cards(s): return [('Read and color', 'Color the {b:first number} and the {o:second number}. Line up the places.', stack([s.A, s.B])), ('Compare', f'Look at the {{y:{pn(s.p)}}}. That is the first different place.', s.sign()), ('Answer the question', f'The question asks for the {{y:{"bigger" if s.t[2] else "smaller"}}} number. {{g:✓}}', big(('' if len(s.w) > 1 else s.t[0].split()[0] + ' ') + s.w, 80, 34, lit=True))], 'Do not write only a number. The question asks <b>' + ('who' if s.t[1][:3] == 'Who' else 'which') + '</b>.', f'“{c(s.A)} is {s.l} than {c(s.B)}. The answer is {s.w}.”'
def wprob(s, done=0, pic=False):
    p = prob(s, done); p['prompt'] = s.words(bool(done)); p['say'] = (s.say(), f'{c(s.A)} is [{s.l}] than {c(s.B)}. / The answer is [{s.w}].'); p['sum'] = [s.sq(), s.cmp_, f'The answer is {s.w}.']; return p


# ------------------------------------------------------------------ words
ON = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TN = '0 0 twenty thirty forty fifty sixty seventy eighty ninety'.split()
def w3(n):
    h, r = divmod(n, 100); L = [f'{ON[h]} hundred'] if h else []
    if r: L.append(ON[r] if r < 20 else TN[r // 10] + (f'-{ON[r % 10]}' if r % 10 else ''))
    return ' '.join(L)
def words(n): t, r = divmod(n, 1000); return ', '.join(([w3(t) + ' thousand'] if t else []) + ([w3(r)] if r else []))
class Words(Num):
    title = 'Write the number in words'; fix = 'Read the thousands first.'
    def __init__(s, n): s.n = n; s.a = words(n); s.e = c(n); s.T, s.O = divmod(n, 1000)
    def ok(s): return s.T and s.O
    def text(s): return f'Write {s.e} in words.'
    def sq(s): return s.text()
    def how(s): return [f'Cut at the comma: {s.T} and [[{s.O:03d}]]', f'Read the thousands: [[w|{w3(s.T)} thousand]]', f'Read the rest: [[w|{w3(s.O)}]]']
    def say(s): return 'I read the thousands first. / Then I read the rest.'
    def tools(s): return [pv(s.n), cards(s.n)]
    def spl(s, q=False): return big(s.e, 46, 38).replace(f'>{s.e}<', f'><tspan fill="{BL}">{s.T}</tspan>,<tspan fill="{OR}">{s.O:03d}</tspan><') + ('' if q else ''.join(tx(110, y, t, round(min(17, 212 / len(t) / .5), 1), k) for y, t, k in ((86, w3(s.T) + ' thousand,', BL), (114, w3(s.O), OR))))
    def figs(s): return s.spl(True), s.spl()
    def cards(s): return [('Cut at the comma', f'{{b:{s.T}}} is before the comma. {{o:{s.O:03d}}} is after it.', s.spl(True)), ('Read the thousands', f'Read {{b:{s.T}}}. Then say {{y:thousand}}.', big(str(s.T), 50, 38, BL) + tx(110, 98, w3(s.T), round(min(19, 212 / len(w3(s.T)) / .5), 1), BL) + tx(110, 124, 'thousand', 19)), ('Read the rest', f'Read {{o:{s.O}}}. ' + ('Do not say the {r:0}. ' if s.O < 100 else '') + '{g:✓}', s.spl())], 'Do not say “thousand” two times. Say it at the comma.', f'“{cap(s.a)}.”'
class FromW(Words):
    title = 'Write the number from words'; fix = 'Use 3 digits after the comma.'
    def __init__(s, n): Words.__init__(s, n); s.a = c(n); s.e = words(n)
    def key(s): return s.n
    def text(s): return f'Write in numbers: {s.e}.'
    def fill(s, v): return f'{s.e} = {v}'
    def fin(s): return f'The number is {s.a}'
    def right_(s): return s.fin()
    def how(s): return ['Find “thousand”: it is the [[comma]]', f'Write the thousands: [[{s.T}]]', f'Write 3 digits after it: [[{s.O:03d}]]']
    def sq(s): return f'{s.T * 1000} + {s.O} = ?'
    def solve(s): return f'Solve it yourself: [[{s.a}]]'
    def say(s): return 'Thousand is the comma. / Then I need 3 digits.'
    def bx(s, a, b): return ''.join(f'<rect x="{12 + 33 * i + (10 if i > 2 else 0)}" y="{70}" width="31" height="42" fill="#fff" stroke="#444" stroke-width="1.6"/>' + tx(27.5 + 33 * i + (10 if i > 2 else 0), 102, t, 27, RE if i > 2 and t == '0' and int((b or '1')[:i - 2] or 0) == 0 else BL if i < 3 else OR) for i, t in enumerate((a or '').rjust(3) + (b or '').rjust(3))) + tx(115.5, 112, ',', 30) + tx(60, 58, 'thousands', 14, BL) + tx(168, 58, 'the rest', 14, OR)
    def figs(s): return s.bx('', ''), s.bx(str(s.T), f'{s.O:03d}') 
    def cards(s): return [('Find “thousand”', 'The word {y:thousand} is the comma.', tx(110, 44, w3(s.T), round(min(18, 212 / len(w3(s.T)) / .5), 1), BL) + hl(62, 58, 96, 28) + tx(110, 79, 'thousand,', 20) + tx(110, 114, w3(s.O), round(min(18, 212 / len(w3(s.O)) / .5), 1), OR)), ('Write the thousands', f'{cap(w3(s.T))} is {{b:{s.T}}}.', s.bx(str(s.T), '')), ('Write 3 digits', f'{cap(w3(s.O))} is {{o:{s.O}}}. Use 3 digits: {{y:{s.O:03d}}}. {{g:✓}}', s.bx(str(s.T), f'{s.O:03d}'))], f'It is <b>not</b> {c(int(f"{s.T}{s.O}"))}. Use 3 digits after the comma.' if s.O < 100 else 'Always write 3 digits after the comma.', '“I write a comma for thousand. Then I write 3 digits.”'
    def wrong(s): t = f'{s.T}{s.O}' if s.O < 100 else f'{s.T}{str(s.O)[0]}{str(s.O)[2]}{str(s.O)[1]}'; return c(int(t)), 'did not use 3 digits after the comma' if s.O < 100 else 'mixed up the tens and the ones'


# ------------------------------------------------------------------ the lessons
def lesson(slug):
    m = Mk(slug); r, R = m.r, m.R
    top_ = {'1000': 3, '10000': 4, '100000': 5, '1000000': 6}.get(slug.split('-to-')[-1].split('-')[0], 4)
    def n_(z=0, d=None, k=None):
        """a number with d digits; z = 1: it has a 0 that is not the last digit; z = 2: 2 zeros; None: no 0"""
        d = d or top_
        for _ in range(9999):
            x = R(10 ** (d - 1), 10 ** d); t = str(x)
            if z is None and '0' in t or z and t[:-1].count('0') != z or z == 0 and t.count('0') > (1 if d < 5 else 2) or z and t[-1] == '0' or k and not uniq(x): continue
            return x
    if 'represent' in slug:
        t = [three_make(m, n_), m.three([lambda: (lambda n: Many(n, r.choice([e for e, d in bits(n)])))(n_(None, None, 1))] * 6, lambda s: s.p == 1 or s.p == 2), m.rt([lambda: Make(n_(1)), lambda: Make(n_(0)), lambda: Make(n_(1)), lambda: Make(n_(1)), lambda: Make(n_(0)), lambda: Make(n_(1))])]
        return m.out(t, [prob(m.pick(lambda: Make(n_(1)))), prob(m.pick(lambda: (lambda n: Many(n, 1))(n_(None, None, 1))))])
    if slug.endswith('partition-numbers-to-1000') or slug.startswith('g3-partition') or slug.startswith('g4-partition'):
        big_ = top_ > 4; D = (lambda: top_) if not big_ else (lambda: r.choice([5, 6])); f = lambda s: len(bits(s.n)) > 2; gap = lambda: (lambda n: Gap(n, r.choice([e for e, d in bits(n)])))(n_(0, D()))
        def add(mixed):
            def g(): L = [d * 10 ** e for e, d in bits(n_(r.choice([0, 1]), D()))]; (r.shuffle(L) if mixed else None); return Add(L)
            return g
        t = [m.three(lambda: Exp(n_(r.choice([0, 0, 1]), D())), lambda s: 0 < len(s.Z()) < 2 and len(bits(s.n)) < 5 and str(s.n)[-1] != '0' if not big_ else len(bits(s.n)) == 5, f if not big_ else None), m.three(gap, lambda s: s.p in (1, 2) and len(bits(s.n)) < 6), m.three([add(0), add(0), add(0), add(0), add(1), add(1)], lambda s: len(s.Z()) == 1 and str(s.n)[-1] != '0' and len(s.L) < 6)]
        return m.out(t, [prob(m.pick(lambda: Exp(n_(0, D())))), prob(m.pick(add(1), lambda s: s.Z()))])
    if 'flexible' in slug:
        def fl(hard=False):
            def g():
                n = n_(0); T, H, t, o = (n // 1000 * 1000, n // 100 % 10 * 100, n // 10 % 10 * 10, n % 10); k = r.choice('hhtu' if not hard else 'htuv')
                if not (H and t and o and T > 1000): return None
                L = {'h': [T - 1000, H + 1000, t + o], 't': [T, H - 100, t + 100, o], 'u': [T, H, t - 10, o + 10], 'v': [T - 1000, H + 1000, t, o]}[k]
                i = {'h': 1, 't': 2, 'u': 3, 'v': 1}[k]; return Flex(n, L, i) if all(L) else None
            return g
        un = lambda: (lambda e: Units(R(11, 100) if e == 2 else R(11, 400), e))(r.choice([1, 2, 2])); tt = lambda: (lambda e: Tot(R(11, 90), e))(r.choice([1, 2, 2]))
        t = [m.three([fl(), fl(), fl(), fl(), fl(True), fl(True)], lambda s: len(s.L) == 3), m.three(un, lambda s: s.p == 2), m.rt(tt, lambda s: s.p == 2 and s.k % 10 and s.k < 60, lambda s: s.k % 10)]
        t[1]['name'] = 'How many hundreds or tens?'; return m.out(t, [prob(m.pick(fl())), prob(m.pick(un))])
    if 'thousands' in slug:
        from gc_line import Seq
        sq = lambda up: lambda: Seq(1000 * R(1, 6) if up else 1000 * R(7, 11), 1000, up); w = lambda: Boxes(R(2, 10), r.choice(BX))
        t = [m.three([sq(1), sq(0), sq(0), sq(1), sq(0), sq(1)] , name='Count by 1,000s'), m.three([lambda: Tot(10 * R(2, 10), 2)] * 3 + [lambda: Ten(10 * R(2, 10), 2)] * 3, lambda s: 1, name='Hundreds in a thousand'), None]
        L = BX[:]; r.shuffle(L); it = iter(L); z = [m.pick(lambda x=x: Boxes(R(2, 10), x)) for x in it]
        t[2] = dict(name='Solve a word problem', chart=chA(z[0]), finish=[bprob(z[1], 1), bprob(z[2])], own=[bprob(z[i]) for i in range(3, 7)]); return m.out(t, [prob(m.pick(sq(0))), prob(m.pick(lambda: Tot(10 * R(2, 10), 2)))])
    if slug.startswith('g4-numbers-to'):
        v = lambda: (lambda n: Val(n, r.choice([e for e, d in bits(n) if e] or [1])))(n_(0, None))
        t = [m.three(v, lambda s: s.p >= top_ - 2), m.three([lambda: Make(n_(r.choice([0, 1]))), lambda: Make(n_(1)), lambda: Make(n_(0)), lambda: Make(n_(1)), lambda: Make(n_(1)), lambda: Make(n_(2) if top_ > 4 else n_(1))], lambda s: len(s.Z()) == 1 and s.n % 10), m.three([lambda: Exp(n_(r.choice([0, 1])))] * 4 + [lambda: Exp(n_(1))] * 2, lambda s: len(s.Z()) == 1 and s.n % 10)]
        return m.out(t, [prob(m.pick(v)), prob(m.pick(lambda: Make(n_(1))))])
    if 'read-and-write' in slug:
        A = lambda lo=1: lambda: (R(11, 1000) if lo else R(101, 1000)) * 1000 + (R(1, 100) if r.random() < .4 else R(101, 1000)); f = lambda C: lambda: C(A()())
        t = [m.three(f(Words), lambda s: s.T > 100 and s.O > 100 and len(s.a) < 62), m.three(f(FromW), lambda s: 100 > s.O > 9 and s.T > 100), m.rt(f(FromW), lambda s: s.O < 100 and len(s.e) < 44, lambda s: len(s.e) < 52 and str(s.O)[-1] != str(s.O)[-2:-1])]
        return m.out(t, [prob(m.pick(f(Words))), prob(m.pick(f(FromW), lambda s: s.O < 100))])
    if 'more-or-less' in slug:
        g4 = slug[1] == '4'; E = [1, 2, 3, 4, 5] if g4 else [0, 1, 2, 3]; L = E * 3; r.shuffle(L); L = [E[2], *[x for x in L]]; k = iter(L * 3)
        def mk(up, cr=False):
            def g():
                e = s_[0]; n = n_(0, r.choice([5, 6, 6]) if g4 else 4); x = More(n, e, up)
                return x if x.ok() and len(str(x.r)) < (7 if g4 else 5) and x.cross() == cr and (up or n >= 1.1 * 10 ** e) else None
            return g
        s_ = [2]
        def one(up, i, ch=False, done=0, pic=False, rt=None):
            hard = i > 2; s_[0] = 2 if ch else E[(i * 2 + (0 if up else 1)) % 5] if g4 else [[1, 3, 2, 2, 0, 1], [0, 2, 3, 1, 2, 1]][up][i]
            if hard and s_[0] == E[-1]: s_[0] = E[-2]
            return m.pick(mk(up, hard))
        def ty(up, nm): x = one(up, 0, True); q = [one(up, i) for i in range(6)]; return dict(name=nm, chart=chA(x), finish=[prob(q[0], 1, True), prob(q[1], 0, True)], own=[prob(z) for z in q[2:]])
        t = [ty(True, 'Find more'), ty(False, 'Find less')]; q = [one(i % 2 == 0, i) for i in (1, 2, 1, 4, 2, 3)]; s_[0] = 2; x = m.pick(mk(True, True))
        t.append(dict(name='Is it right?', chart=chR(x), finish=[right(q[i], m.who[i], m.oks[i], 1 - i) for i in range(2)], own=[right(q[i], m.who[i], m.oks[i]) for i in range(2, 6)])); return m.out(t, [prob(one(True, 3)), prob(one(False, 2))])
    if 'compare' in slug or 'order' in slug:
        g3 = slug[1] == '3'; D = (lambda: 4) if g3 else (lambda: r.choice([5, 5, 6])) if top_ == 5 else (lambda: 6)
        def near(k, short=False):
            """k numbers that start the same way"""
            d = D(); a = n_(0, d); i = r.choice(range(1, d)) if k == 2 else r.choice(range(max(1, d - 3), d)); L = [a]
            for _ in range(200):
                if len(L) == k: break
                x = int(str(a)[:d - 1 - i] + ''.join(str(R(1 if j == 0 and i == d - 1 else 0, 10)) for j in range(i + 1)))
                if len(str(x)) == d and all(diff([x, y]) >= i - 1 for y in L if y != x) and x not in L: L.append(x)
            if short: L[-1] = R(10 ** (d - 2), 10 ** (d - 1))
            r.shuffle(L); return L
        def swap():                                 # 3,195 and 3,591: the same digits
            a = n_(None, D(), 1); t = list(str(a)); i, j = sorted(r.sample(range(1, len(t)), 2)); t[i], t[j] = t[j], t[i]; return [a, int(''.join(t))]
        cm = [lambda: Cmp(*near(2)), lambda: Cmp(*swap()), lambda: Cmp(*near(2)), lambda: Cmp(*swap()), lambda: Cmp(*near(2, True)), lambda: Cmp(*swap())]; od = lambda up, k=3, sh=False: lambda: Ord(near(k, sh), up)
        S = (CS if g3 else CB)[:]; st = S[:]; r.shuffle(st); wh = iter(m.who + m.who); ab = iter(r.sample([0, 1, 0, 1, 0, 1, 1], 7))
        def story(t): w = (next(wh), next(wh)) if t in CS else ('A', 'B'); L = m.pick(lambda: Who(*r.choice([near(2), swap()]), t, w)); return L if (L.w == w[0]) == next(ab) else Who(L.B, L.A, t, w)
        def cmpT(): x = m.pick(cm[1], lambda s: 0 < s.p < 5); q = [m.pick(f) for f in cm]; return dict(name=x.title, chart=chA(x), finish=[cprob(q[0], 1, True), cprob(q[1], 0, True)], own=[cprob(z) for z in q[2:]])
        def ordT(up): return m.three([od(up), od(up), od(up), od(up, 3, True), od(up), od(up, 4)] if not g3 or 'order' in slug else [od(up)] * 3 + [od(not up)] * 3, name=None if 'order' in slug else 'Put 3 numbers in order')
        def whoT(): z = [story(t) for t in st]; return dict(name='Solve a word problem', chart=chA(z[0]), finish=[wprob(z[1], 1), wprob(z[2])], own=[wprob(x) for x in z[3:7]])
        if slug.startswith('g3-order'): t = [ordT(True), ordT(False), whoT()]; ex = [prob(m.pick(od(True))), prob(m.pick(od(False)))]
        elif g3: t = [cmpT(), ordT(True), whoT()]; ex = [cprob(m.pick(cm[1])), prob(m.pick(od(True)))]
        else: t = [cmpT(), ordT(True), ordT(False) if top_ == 6 else whoT()]; ex = [cprob(m.pick(cm[1])), prob(m.pick(od(True, 3, True)))]
        return m.out(t, ex)


def three_make(m, n_): return m.three([lambda: Make(n_(0)), lambda: Make(n_(1)), lambda: Make(n_(0)), lambda: Make(n_(1)), lambda: Make(n_(0)), lambda: Make(n_(1))], lambda s: len(s.Z()) == 1 and s.n % 10)
BX = [('A box has 1,000 pins.', '{k} boxes', 'pins'), ('A jar has 1,000 beads.', '{k} jars', 'beads'), ('A bag has 1,000 dates.', '{k} bags', 'dates'), ('A pack has 1,000 sheets of paper.', '{k} packs', 'sheets'), ('A roll has 1,000 stickers.', '{k} rolls', 'stickers'), ('A can has 1,000 buttons.', '{k} cans', 'buttons'), ('A truck carries 1,000 bricks.', '{k} trucks', 'bricks')]
class Boxes(K):
    title = 'Solve a word problem'
    def __init__(s, k, t): s.k, s.t = k, t; s.r = k * 1000; s.u = t[2]; s.a = f'{c(s.r)} {s.u}'; s.e = f'{k} × 1,000'
    def key(s): return 'box', s.k
    def words(s, k): g = s.t[1].replace('{k}', f'{{b:{s.k}}}' if k else str(s.k)); a = s.t[0].replace('1,000', '{o:1,000}') if k else s.t[0]; q = f'How many {s.u} are {"on" if "truck" in g else "in"} {g}?'; return a + ' ' + q
    def text(s): return s.words(0)
    def show(s): return s.words(1)
    def fin(s): return f'{s.e} = {c(s.r)}'
    def sa(s): return c(s.r)
    def how(s): return [f'Read and draw {s.k} boxes of 1,000.', f'Count by 1,000s, {s.k} times: [[{c(s.r)}]]', f'Write the unit: [[{s.a}]]']
    def say(s): return 'Each one has 1,000. / I count by thousands.'
    def cv(s): return ([f'Put out {s.k} cards. Write 1,000 on each card.', 'Touch each card. Count by thousands.', 'Say the last number.'], [f'Draw {s.k} boxes.', 'Write 1,000 in each box.', 'Count by thousands.'])
    def tools(s): return [dict(k='barmodel', mode='equal', groups=s.k, each=1000, total='?', answer=s.r), nl(0, s.r, 1000, jumps=[[i * 1000, i * 1000 + 1000, '+1,000'] for i in range(s.k)]) if s.k < 6 else nl(0, s.r, 1000, jumps=[[0, s.r, f'{s.k} × 1,000']]), dict(k='pvslide', n=str(s.k), op='×', by=1000)]
    def pc(s, q): return equal_bar(s.k, 1000, s.r, 54, 'w' if q else None).replace('1,000<', '1,000<').replace('equal parts', 'groups of 1,000')
    def figs(s): return s.pc(True), s.pc(False)
    def cards(s): return [('Read and draw', f'Draw {{b:{s.k}}} boxes. Each one is {{o:1,000}}.', s.pc(True)), ('Count by 1,000s', 'Say one number for each box: ' + ', '.join(c(1000 * i) for i in range(1, s.k + 1)) + '.', lines((s.e, '#111'), (f'= {c(s.r)}', '#111', 1), z=28, y=54, g=52)), ('Write the unit', f'The question asks for {{y:{s.u}}}. {{g:✓}}', big(s.a, 80, 30, lit=True))], f'Do not write {s.k}00. Each one has 1,000.', f'“{s.k} thousands is {c(s.r)}.”'
def bprob(s, done=0): p = prob(s, done, True); p['prompt'] = s.words(bool(done)); p['say'] = (s.say(), f'{s.e} = [{c(s.r)}]. / The answer is [{s.a}].'); return p


LIST = ['g3-represent-numbers-to-1000', 'g3-represent-numbers-to-10000', 'g3-partition-numbers-to-1000', 'g3-partition-numbers-to-10000', 'g4-partition-numbers-to-1000000', 'g3-flexible-partitioning-of-numbers-to-10000', 'g4-numbers-to-10000', 'g4-numbers-to-100000', 'g4-numbers-to-1000000', 'g4-read-and-write-numbers-to-1000000',
        'g3-find-1-10-100-1000-more-or-less', 'g4-10-100-1000-10000-100000-more-or-less', 'g3-compare-numbers-to-10000', 'g3-order-numbers-to-10000', 'g4-compare-and-order-numbers-to-100000', 'g4-compare-and-order-numbers-to-1000000', 'g3-thousands']
def lessons(): return {s: lesson(s) for s in LIST}
