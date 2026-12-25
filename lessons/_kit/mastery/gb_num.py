"""Mastery Practice: factors, multiples, common factors and multiples, primes, square and cube numbers, rules of divisibility, Grades 4 and 5
(13 lessons). A class = one kind of problem; LESSONS at the end says each lesson's 3 kinds."""
from math import gcd
from gb_base import *

fac = lambda n: [i for i in range(1, n + 1) if n % i == 0]
prs = lambda n: [(i, n // i) for i in fac(n) if i * i <= n]
prime = lambda n: len(fac(n)) == 2
tri = lambda n, k: f'{n} ÷ {k} = {n // k}' + (f' r {n % k}' if n % k else '')
S2, S3 = '²', '³'
AND = lambda L: str(L[0]) if len(L) == 1 else lst(L[:-1]) + ' and ' + str(L[-1])


# ------------------------------------------------------------------ factors
def ladder(n, k=99, lit=None, y=16, H=122, x=110):
    """the factor pairs, one under another: small factors blue, big factors orange"""
    L = prs(n)[:k]; g = min(26, H / len(prs(n))); z = min(21, g * .84); o = ''
    for i, (a, b) in enumerate(L):
        Y = y + i * g + z * .5; o += (hl(x - 58, Y - z * .92, 116, z * 1.24) if lit == i else '') + tx(x - 34, Y, a, round(z, 1), BL) + tx(x, Y, '×', round(z * .85, 1)) + tx(x + 34, Y, b, round(z, 1), OR)
    return o
def row1(n): return (array(1, n, 40, 40) if n < 25 else rect(10, 44, 200, 30, LB, f'1 row of {n}', '#111', 18)) + tx(110, 116, f'1 × {n}', 24, BL)
class Fac(Q):
    title = 'Find all the factors'
    def __init__(s, n): s.n = n; s.L = fac(n); s.p = prs(n); s.a = lst(s.L); s.t = f'Write all the factors of {n}.'
    def key(s): return 'F', s.n
    def ok(s): return 2 < len(s.p) < 6 or s.n in (16, 18, 20, 28, 25, 27, 45, 50)
    def sum(s): return [f'Factors of {s.n}', s.a, s.fin()]
    def fin(s): return f'The factors of {s.n} are {s.a}.'
    def how(s):
        f = lambda p: f'{p[0]} × [[{p[1]}]]'; return [f'Start with 1: 1 × [[{s.n}]]', 'Go on in order: ' + ', '.join(f(p) for p in s.p[1:]), f'Stop and list: [[w|{s.a}]]']
    def say(s): return 'I start with 1. / I try 2, 3, 4 and go on in order. / I stop when the pairs meet.', f'The factors of {s.n} are [{s.a}].'
    def cv(s): return ([f'Take {s.n} counters.', 'Make rows of 1, then 2, then 3, and go on.', 'Full rows with none left over make a factor pair.'], ['Write the factor pairs in 2 columns.', f'Start with 1 × {s.n}.', 'Read down one side and up the other side.'])
    def tools(s): a, b = s.p[-1]; return [TL('factorpairs', n=s.n), TL('array', rows=a, cols=b)] + ([TL('multchart', hit=[a, b])] if b < 13 else [])
    def figs(s): return ladder(s.n, 1), ladder(s.n)
    def cards(s):
        a, b = s.p[1]; no = [k for k in range(2, s.p[-1][0] + 1) if s.n % k]
        return [('Start with 1', f'{{b:1}} × {{o:{s.n}}} = {s.n}. So 1 and {s.n} are factors.', row1(s.n)),
                ('Go on in order', f'{{b:{a}}} × {{o:{b}}} = {s.n}. ' + (f'{no[0]} does not work. ' if no else '') + 'Try each next number.', ladder(s.n)),
                ('Stop and list', 'The pairs meet. Write every factor one time: {y:small to big}. {g:✓}', chips(s.L, 36, s.L, 19))], f'Do not forget 1 and {s.n}.', f'“1 times {s.n}, {a} times {b}. I go on until the pairs meet.”'
    def claim(s, v): return f'the factors of {s.n} are {v}'
    def solve(s): return [f'Solve it yourself: [[w|{s.a}]]']
    def wrong(s): m = s.p[-1] if s.p[-1][0] != s.p[-1][1] else s.p[-1][:1]; return lst([x for x in s.L if x not in m]), f'forgot {AND(m)}'


class Is(Q):
    """Is 6 a factor of 54? (Is 54 a multiple of 6?)"""
    def __init__(s, k, n, w='f'): s.k, s.n, s.w = k, n, w; s.y = n % k == 0; s.c = n // k; s.title = 'Is it a factor?' if w == 'f' else 'Is it a multiple?'; s.t = f'Is {k} a factor of {n}?' if w == 'f' else f'Is {n} a multiple of {k}?'; s.a = f'Yes. {k} × {s.c} = {n}.' if s.y else f'No. {tri(n, k)}.'
    def key(s): return 'I', s.k, s.n
    def ok(s): return s.k > 1 and s.c > 1 and s.k * 13 > s.n
    def sum(s): return [f'{s.n} ÷ {s.k} = ?', tri(s.n, s.k).split(' = ')[1], s.a]
    def last(s): return (f'{s.k} is' + ('' if s.y else ' not') + f' a factor of {s.n}') if s.w == 'f' else (f'{s.n} is' + ('' if s.y else ' not') + f' a multiple of {s.k}')
    def how(s): return [f'Divide: {s.n} ÷ {s.k} = [[{tri(s.n, s.k).split(" = ")[1]}]]', f'Look for a remainder: is any left over? [[{"No" if s.y else "Yes"}]]', f'Say yes or no: [[{"Yes" if s.y else "No"}]]']
    def say(s): return f'I divide by {s.k}. / None left over means yes.', f'[{"Yes" if s.y else "No"}]. / {s.last()}.'
    def cv(s): return ([f'Take {s.n} counters.', f'Make rows of {s.k}.', 'Look: is any row not full?'], [f'Draw a number line. Jump by {s.k}s.', f'Look for {s.n}.', f'Do you land on {s.n}?'])
    def tools(s): return [TL('factorpairs', n=s.n) if s.w == 'f' else TL('hundred', multiples=s.k), TL('multchart', col=s.k), TL('column', op='÷', a=s.n, b=s.k, layout='short')]
    def line(s, two): L = [s.k * i for i in range(s.c + (1 if s.y else 2))]; return hops(L, 66, ends=(len(L) - 1,) if two and s.y else (), marks=(s.n,) if not s.y and two else (), show=[0, s.k] + ([s.c * s.k, (s.c + 1) * s.k] if two and not s.y else [s.n] if two else []), z=16)
    def figs(s): return s.line(False), s.line(True)
    def cards(s):
        N_ = 'factor' if s.w == 'f' else 'multiple'
        return [('Divide', (f'{{o:{s.n}}} ÷ {{b:{s.k}}} = {s.c}. ' if s.y else f'{{o:{s.n}}} ÷ {{b:{s.k}}} = {s.c} r {s.n % s.k}. ') + f'Count by {{b:{s.k}}}s to {{o:{s.n}}}' + ('.' if s.y else ', or stop before you pass it.'), s.line(True)), ('Look for a remainder', f'Make rows of {{b:{s.k}}}. ' + ('Every row is full. {y:None left over.}' if s.y else f'The last row is not full. {{r:{s.n % s.k} left over.}}'), array(s.c + (0 if s.y else 1), s.k, 6, 128, 200, colors=lambda i, j: '#fff' if i * s.k + j >= s.n else B5)),
                ('Say yes or no', f'None left over: {{g:yes}}. Some left over: {{r:no}}. So {{y:{s.last()}}}. {{g:✓}}', lines((tri(s.n, s.k), '#111'), ('Yes' if s.y else 'No', GR if s.y else RE, 1), z=30, y=54, g=52))], (f'A factor is not bigger than its number. {s.n} is a <b>multiple</b> of {s.k}.' if s.y else 'A remainder means it is not a factor.') if s.w == 'f' else f'The multiples of {s.k} do not stop at {s.k * 10}. You can always add {s.k} more.', f'“{s.n} divided by {s.k} is {s.c}' + ('' if s.y else f' with {s.n % s.k} left over') + f'. {up(s.last())}.”'


# ------------------------------------------------------------------ 2 numbers: common factors
def two_lists(A, B, a, b, lit=(), y=14, z=16, ring=()):
    """two lists of numbers, the ones in both lit"""
    zz = min(z, 182 / max(sum(len(str(n)) * .6 + .5 for n in L) for L in (A, B))); o = ''
    for i, (n, L, c) in enumerate(((a, A, BL), (b, B, OR))):
        Y = y + i * 56; o += tx(18, Y + 22, n, 19, c); x = 36
        for v in L:
            w = len(str(v)) * zz * .6 + zz * .34; o += (hl(x, Y + 3, w, 28) if v in lit else '') + tx(round(x + w / 2, 1), Y + 22, v, round(zz, 1)); x += w + zz * .16
    return o
def venn(a, b, A, B, big=None, y=74, r=50):
    """2 circles: only a, both, only b"""
    C = [v for v in A if v in B]; o = f'<circle cx="78" cy="{y}" r="58" fill="{LB}" fill-opacity=".75" stroke="{BL}" stroke-width="2"/><circle cx="142" cy="{y}" r="58" fill="{LO}" fill-opacity=".75" stroke="{OR}" stroke-width="2"/>'
    def col(L, x, w):
        k = len(L); c = 1 if k < 4 else 2; R = -(-k // c); g = min(24, 84 / R); z = min(18, g * .85, w / c / (max(len(str(v)) for v in L) * .6 + .45)) if L else 0; q = ''
        for i, v in enumerate(L): X = x + ((i % c) - (c - 1) / 2) * (w / c); Y = y + (i // c - (R - 1) / 2) * g + z * .36; q += (hl(X - len(str(v)) * z * .32 - 4, Y - z * .95, len(str(v)) * z * .64 + 8, z * 1.25) if v == big or (big == 'all' and x == 110) else '') + tx(round(X, 1), round(Y, 1), v, round(z, 1))
        return q
    return o + col([v for v in A if v not in C], 49, 46) + col(C, 110, 50) + col([v for v in B if v not in C], 171, 46) + tx(26, 13, a, 16, BL) + tx(194, 13, b, 16, OR) + tx(110, 13, 'both', 14)
class CF(Q):
    title = 'Find the common factors'
    def __init__(s, a, b): s.x, s.y = min(a, b), max(a, b); s.A, s.B = fac(s.x), fac(s.y); s.C = [v for v in s.A if v in s.B]; s.g = s.C[-1]; s.a = lst(s.C); s.t = f'Write all the common factors of {s.x} and {s.y}.'
    def key(s): return 'C', s.x, s.y
    def ok(s): return 2 < len(s.C) < 7 and s.y % s.x and len(s.A) > 3 and len(s.B) > 3 and len(s.B) < 10 and len(s.A) < 10
    def sum(s): return [f'Common factors of {s.x} and {s.y}', s.a, f'The common factors are {s.a}.']
    def how(s): return [f'List factors of {s.x}: [[w|{lst(s.A)}]]', f'List factors of {s.y}: [[w|{lst(s.B)}]]', f'Write the matches: [[w|{s.a}]]']
    def say(s): return 'I list the factors of both numbers. / Common means in both lists.', f'The common factors are [{s.a}].'
    def cv(s): return ([f'Write the factors of {s.x} on cards. Do the same for {s.y}.', 'Put the same numbers together.', 'Those are the common factors.'], ['Draw 2 circles that cross.', 'Write the factors in the circles.', 'Numbers in both go in the middle.'])
    def tools(s): return [TL('venn', rules=[f'factor of {s.x}', f'factor of {s.y}'], items=sorted(set(s.A + s.B))), TL('factorpairs', n=s.x)] + ([TL('multchart', row=s.g)] if s.y <= 12 * s.g and s.y <= 144 and 1 < s.g < 13 else [])
    def figs(s): return two_lists(s.A, s.B, s.x, s.y), two_lists(s.A, s.B, s.x, s.y, s.C)
    def cards(s):
        return [(f'List factors of {s.x}', f'Start with 1 × {{b:{s.x}}}. Write all the factors of {{b:{s.x}}}.', ladder(s.x)), (f'List factors of {s.y}', f'Start with 1 × {{o:{s.y}}}. Write all the factors of {{o:{s.y}}}.', ladder(s.y)), ('Write the matches', f'{{y:{s.a}}} are in {{y:both}} lists. They are the common factors. {{g:✓}}', two_lists(s.A, s.B, s.x, s.y, s.C))], '1 is a common factor of every pair of numbers. Do not forget it.', f'“{s.a} are in both lists.”'.replace(s.a, AND(s.C))
class IsCF(CF):
    title = 'Is it a common factor?'
    def __init__(s, k, a, b): CF.__init__(s, a, b); s.k = k; s.yes = s.x % k == 0 and s.y % k == 0; s.t = f'Is {k} a common factor of {s.x} and {s.y}?'; bad = s.x if s.x % k else s.y; s.a = f'Yes. {tri(s.x, k)} and {tri(s.y, k)}.' if s.yes else f'No. {tri(bad, k)}.'; s.bad = bad
    def key(s): return 'i', s.k, s.x, s.y
    def ok(s): return s.x > s.k and s.y > s.k and s.k > 2 and (s.yes or (s.x % s.k == 0) != (s.y % s.k == 0)) and s.y // s.k < 13 and s.x != s.y
    def sum(s): n = s.y if s.yes else s.bad; return [f'{n} ÷ {s.k} = ?', tri(n, s.k).split(' = ')[1], s.a]
    def how(s): r = lambda n: tri(n, s.k).split(' = ')[1]; return [f'Divide the first number: {s.x} ÷ {s.k} = [[{r(s.x)}]]', f'Divide the second number: {s.y} ÷ {s.k} = [[{r(s.y)}]]', f'Say yes or no: [[{"Yes" if s.yes else "No"}]]']
    def say(s): return f'I divide both numbers by {s.k}. / A common factor leaves none left over.', f'[{"Yes" if s.yes else "No"}]. / {s.k} is {"" if s.yes else "not "}a common factor.'
    def cv(s): return ([f'Make {s.x} with counters in rows of {s.k}.', f'Make {s.y} with counters in rows of {s.k}.', 'Are all the rows full?'], [f'Count by {s.k}s.', f'Look for {s.x} and {s.y}.', 'Both must be there.'])
    def tools(s): n = s.y if s.yes else s.bad; return [TL('multchart', col=s.k), TL('column', op='÷', a=n, b=s.k, layout='short')][0 if s.k < 13 else 1:]
    def pic(s, two): return ''.join(tx(110, 46 + 50 * i, f'{n} ÷ {s.k} = ' + (tri(n, s.k).split(' = ')[1] if two else '?'), 24, c) + (tx(206, 46 + 50 * i, '✗' if n % s.k else '✓', 22, RE if n % s.k else GR) if two else '') for i, (n, c) in enumerate(((s.x, BL), (s.y, OR))))
    def figs(s): return s.pic(0), s.pic(1)
    def cards(s):
        f = lambda n, c: array(-(-n // s.k), s.k, 8, 100, 200, fill=c, colors=lambda i, j: '#fff' if i * s.k + j >= n else c) + tx(110, 130, tri(n, s.k), 19)
        return [('Divide the first number', f'{{b:{s.x}}} ÷ {s.k} = {s.x // s.k}. ' + ('None left over.' if s.x % s.k == 0 else f'{{r:{s.x % s.k} left over.}}'), f(s.x, B5)), ('Divide the second number', f'{{o:{s.y}}} ÷ {s.k} = {s.y // s.k}. ' + ('None left over.' if s.y % s.k == 0 else f'{{r:{s.y % s.k} left over.}}'), f(s.y, O5)), ('Say yes or no', f'It must go into {{y:both}}. So {s.k} is {"" if s.yes else "not "}a common factor. {{g:✓}}', lines(('Yes' if s.yes else 'No', GR if s.yes else RE, 1), z=44, y=84))], 'Check <b>both</b> numbers. One is not enough.', f'“{s.k} goes into {s.x} and into {s.y} with none left over.”'
class GCF(CF):
    title = 'Find the greatest common factor'
    def __init__(s, a, b): CF.__init__(s, a, b); s.a = str(s.g); s.t = f'What is the greatest common factor of {s.x} and {s.y}?'
    def key(s): return 'G', s.x, s.y
    def ok(s): return CF.ok(s) and s.g > 2
    def sum(s): return [f'Greatest common factor of {s.x} and {s.y}', s.a, f'The greatest common factor is {s.a}.']
    def how(s): return [f'List factors of {s.x}: [[w|{lst(s.A)}]]', f'List factors of {s.y}: [[w|{lst(s.B)}]]', f'Take the greatest in both: [[{s.g}]]']
    def say(s): return 'I find the common factors. / Greatest means the biggest one.', f'The greatest common factor is [{s.g}].'
    def tools(s): return [TL('venn', rules=[f'factor of {s.x}', f'factor of {s.y}'], items=sorted(set(s.A + s.B))), TL('factorpairs', n=s.y)]
    def figs(s): return two_lists(s.A, s.B, s.x, s.y), two_lists(s.A, s.B, s.x, s.y, [s.g])
    def cards(s):
        return [(f'List factors of {s.x}', f'Start with 1 × {{b:{s.x}}}. Write all the factors of {{b:{s.x}}}.', ladder(s.x)), (f'List factors of {s.y}', f'Start with 1 × {{o:{s.y}}}. Write all the factors of {{o:{s.y}}}.', ladder(s.y)), ('Take the greatest', f'{AND(s.C)} are in both lists. The greatest is {{y:{s.g}}}. {{g:✓}}', two_lists(s.A, s.B, s.x, s.y, [s.g]))], f'Do not stop at {s.C[-2]}. Look for the <b>biggest</b> number in both lists.', f'“The common factors are {AND(s.C)}. The greatest is {s.g}.”'
class GCFs(St, GCF):
    """how many equal bags"""
    title = 'Solve a story'
    def __init__(s, a, b, st): GCF.__init__(s, a, b); s.st = st; s.p, s.z = (a, b); s.nums = {'a': ('b', str(a)), 'b': ('o', str(b))}; s.a = unit(s.g, st[2])
    def how(s): return [f'Read and color {s.p} and {s.z}.', f'Find the greatest: [[{s.g}]]', f'Answer the question: [[{s.a}]]']
    def say(s): return 'Equal bags with none left over: / I need a common factor. / Greatest number: the biggest one.', f'The greatest common factor is {s.g}. / The answer is [{s.a}].'
    def sum(s): return [f'Greatest common factor of {s.x} and {s.y}', str(s.g), f'The answer is {s.a}.']
    def cards(s):
        u = s.st[2]; k = s.g; w = min(44, 208 / min(k, 4) - 4); n = min(k, 4)
        return [('Read and color', 'Color the 2 {b:amo}{o:unts}. {y:None left over} means find factors.'.replace('{b:amo}{o:unts}', '{o:amounts}'), lines((str(s.p), BL), (str(s.z), OR), z=40, y=56, g=56)), ('Find the greatest', f'List the factors of both. In both lists: {lst(s.C)}. The greatest is {{y:{s.g}}}.', two_lists(s.A, s.B, s.x, s.y, [s.g])),
                ('Answer the question', f'There are {{y:{s.a}}}. Each one gets {{b:{s.p // k}}} and {{o:{s.z // k}}}. {{g:✓}}', lines((s.a, '#111', 1), (f'{s.p} ÷ {k} = {s.p // k}', BL), (f'{s.z} ÷ {k} = {s.z // k}', OR), z=24, y=34, g=42))], f'The answer is <b>not</b> how many are in each one. The question asks how many {u}.', f'“{k} goes into both amounts with none left over.”'
GS = [('Huda has {a} dates and {b} apricots. Huda makes bags that are all the same. None are left over.', 'How many bags can Huda make at most?', 'bags'), ('A teacher puts {a} pens and {b} pencils in equal packs. None are left over.', 'How many packs at most?', 'packs'),
      ('Ali puts {a} red and {b} blue beads in equal bags. None are left.', 'How many bags at most?', 'bags'), ('A class has {a} boys and {b} girls. They make teams that are all the same. Everyone is in a team.', 'How many teams can they make at most?', 'teams'),
      ('A shop has {a} apples and {b} oranges. The shop fills boxes that are all the same. None are left over.', 'How many boxes can the shop fill at most?', 'boxes'), ('Noor has {a} roses and {b} tulips. Noor makes bunches that are all the same. None are left over.', 'How many bunches can Noor make at most?', 'bunches'),
      ('A baker has {a} cookies and {b} cakes. The baker fills plates that are all the same. None are left over.', 'How many plates can the baker fill at most?', 'plates')]


# ------------------------------------------------------------------ multiples
class First(Q):
    title = 'Write multiples'
    def __init__(s, k): s.k = k; s.L = [k * i for i in range(1, 6)]; s.a = lst(s.L); s.t = f'Write the first 5 multiples of {k}.'
    def key(s): return 'M', s.k
    def sum(s): return [f'Multiples of {s.k}', s.a, f'The first 5 multiples of {s.k} are {s.a}.']
    def how(s): k = s.k; return [f'Start here: 1 × {k} = [[{k}]]', f'Add {k} each time: {k} + {k} = [[{2 * k}]]', f'Write 5 multiples: {k}, {2 * k}, [[{3 * k}]], [[{4 * k}]], [[{5 * k}]]']
    def say(s): return f'I start at {s.k}. / I add {s.k} each time.', f'The multiples are [{s.a}].'
    def cv(s): return ([f'Put {s.k} counters in a row.', f'Add a row of {s.k}. Say how many now.', 'Do it until you have 5 rows.'], [f'Draw a number line from 0.', f'Jump {s.k} each time.', 'Write each number you land on.'])
    def tools(s): return [TL('hundred', multiples=s.k)] * (s.k * 5 <= 100) + [TL('countingstick', step=s.k, ask=[1, 2, 3, 4, 5])] + ([TL('multchart', col=s.k)] if s.k < 13 else [])
    def figs(s): return hops([0] + s.L, 66, f'+{s.k}', show=[0, s.k]), hops([0] + s.L, 66, f'+{s.k}', ends=range(1, 6))
    def cards(s):
        k = s.k; return [('Start here', f'1 × {k} = {k}. The first multiple is {{b:{k}}}.', hops([0] + s.L, 72, f'+{k}', show=[0, k], ends=(1,))), (f'Add {k} each time', f'{{b:{k}}} + {{o:{k}}} = {2 * k}. Then add {{o:{k}}} again.', hops([0] + s.L, 72, f'+{k}', ends=(2,), show=[0, k, 2 * k])), ('Write 5 multiples', f'{{y:{s.a}}}. Check: 5 × {k} = {5 * k}. {{g:✓}}', hops([0] + s.L, 72, f'+{k}', ends=range(1, 6)))], f'The first multiple of {k} is {k}. It is <b>not</b> {2 * k}.', f'“Count by {k}s: {s.a}.”'
class Between(Q):
    title = 'Multiples between 2 numbers'
    def __init__(s, k, lo, hi): s.k, s.lo, s.hi = k, lo, hi; s.L = [v for v in range(lo + 1, hi) if v % k == 0]; s.a = lst(s.L); s.t = f'Write all the multiples of {k} between {lo} and {hi}.'
    def key(s): return 'B', s.k
    def ok(s): return 3 <= len(s.L) <= 4 and s.lo % s.k and s.hi % s.k
    def sum(s): return [f'Multiples of {s.k} between {s.lo} and {s.hi}', s.a, f'The multiples are {s.a}.']
    def how(s): c = s.L[0] // s.k; return [f'Find the first one: {s.k} × {c} = [[{s.L[0]}]]', f'Add {s.k} each time: ' + ', '.join(f'[[{v}]]' for v in s.L[1:]), f'Stop in time: {s.L[-1] + s.k} is past [[{s.hi}]]']
    def say(s): return f'I find the first multiple after {s.lo}. / Then I add {s.k}. / I stop before {s.hi}.', f'The multiples are [{s.a}].'
    def cv(s): return ([f'Use a hundred square or number cards.', f'Count by {s.k}s from {s.L[0]}.', f'Stop before {s.hi}.'], [f'Draw a number line from {s.lo} to {s.hi}.', f'Mark {s.L[0]}.', f'Jump {s.k} each time.'])
    def tools(s): L = [s.L[0] - s.k] + s.L; return ([TL('hundred', multiples=s.k)] if s.hi <= 100 else []) + [TL('countingstick', **{'from': s.L[0] - s.k}, step=s.k, ask=list(range(1, len(s.L) + 1))), TL('numberline', **{'from': L[0]}, to=L[-1], step=s.k, labels='all', jumps=[[u, u + s.k, f'+{s.k}'] for u in L[:-1]])]
    def line(s, two, y=70):
        X = lambda v: 16 + 188 * (v - s.lo) / (s.hi - s.lo); o = f'<path d="M6 {y}H214" stroke="#222" stroke-width="2.2"/>'
        for v in (s.lo, s.hi): o += f'<path d="M{X(v):.1f} {y - 12}v24" stroke="{RE}" stroke-width="3"/>' + tx(min(200, max(20, X(v))), y - 18, v, 16, RE)
        for i, v in enumerate(s.L if two else s.L[:1]): w = 36 if v > 99 else 28; o += hl(X(v) - w / 2, y + 12, w, 24) + f'<path d="M{X(v):.1f} {y - 6}v12" stroke="#222" stroke-width="2.2"/>' + tx(round(X(v), 1), y + 30, v, 16) + (f'<path d="M{X(s.L[i - 1]):.1f} {y - 7}Q{(X(v) + X(s.L[i - 1])) / 2:.1f} {y - 40} {X(v):.1f} {y - 7}" fill="none" stroke="{OR}" stroke-width="2.4"/>' if i else '')
        return o
    def figs(s): return s.line(0), s.line(1)
    def cards(s):
        c = s.L[0] // s.k; return [('Find the first one', f'{{b:{s.k}}} × {c} = {{y:{s.L[0]}}}. It is just past {{r:{s.lo}}}.', s.line(0)), (f'Add {s.k} each time', f'{s.L[0]} + {{o:{s.k}}} = {s.L[1]}. Then add {{o:{s.k}}} again.', s.line(1)), ('Stop in time', f'The next one is {s.L[-1] + s.k}. That is past {{r:{s.hi}}}, so stop. {{g:✓}}', chips(s.L + [s.L[-1] + s.k], 46, s.L, 20, cross=(s.L[-1] + s.k,)))], f'Do not write multiples smaller than {s.lo} or bigger than {s.hi}.', f'“The multiples are {AND(s.L)}.”'
class LCM(Q):
    title = 'Find the first common multiple'
    def __init__(s, a, b): s.x, s.y = min(a, b), max(a, b); s.g = a * b // gcd(a, b); s.A = [s.x * i for i in range(1, s.g // s.x + 1)]; s.B = [s.y * i for i in range(1, s.g // s.y + 1)]; s.a = str(s.g); s.t = f'What is the first common multiple of {s.x} and {s.y}?'
    def key(s): return 'L', s.x, s.y
    def ok(s): return s.y % s.x and len(s.A) < 9 and s.x > 1 and s.g < 121
    def sum(s): return [f'First common multiple of {s.x} and {s.y}', s.a, f'The first common multiple is {s.a}.']
    def how(s): f = lambda L: lst(L[:-1]) + f', [[{L[-1]}]]' if len(L) > 1 else f'[[{L[0]}]]'; h = lambda L: ', '.join(str(v) if i < 1 else f'[[{v}]]' for i, v in enumerate(L)) if len(L) < 5 else lst(L[:-3]) + ', ' + ', '.join(f'[[{v}]]' for v in L[-3:]); return [f'Count by {s.x}s: {h(s.A)}', f'Count by {s.y}s: {h(s.B)}', f'Find the first match: [[{s.g}]]']
    def say(s): return f'I count by {s.x}s. I count by {s.y}s. / Common means in both counts.', f'The first common multiple is [{s.g}].'
    def cv(s): return ([f'Make a tower of {s.x}s with cubes. Make a tower of {s.y}s.', 'Add to the shorter tower each time.', 'Stop when they are the same height.'], [f'Write the multiples of {s.x}.', f'Write the multiples of {s.y} under them.', 'Circle the first number in both lists.'])
    def tools(s): L = sorted(set(s.A + s.B)); o = ([TL('hundred', shade=[s.g], window=[1, -(-s.g // 10) * 10])] if s.g < 60 else []) + [TL('venn', rules=[f'multiple of {s.x}', f'multiple of {s.y}'], items=L)] + ([TL('multchart', col=s.x)] if s.y < 13 and s.g // s.x < 13 else []); return o if len(o) > 1 else o + [TL('numberline', **{'from': 0}, to=s.g, step=s.x, labels='all', jumps=[[v - s.x, v, f'+{s.x}'] for v in s.A])]
    def figs(s): return two_lists(s.A, s.B, s.x, s.y), two_lists(s.A, s.B, s.x, s.y, [s.g])
    def cards(s):
        return [(f'Count by {s.x}s', f'Write the multiples of {{b:{s.x}}}: {lst(s.A[:3])}' + (' ...' if len(s.A) > 3 else '.'), two_lists(s.A, [], s.x, '', y=40)), (f'Count by {s.y}s', f'Write the multiples of {{o:{s.y}}} under them.', two_lists(s.A, s.B, s.x, s.y)), ('Find the first match', f'{{y:{s.g}}} is the first number in both lists. {{g:✓}}', two_lists(s.A, s.B, s.x, s.y, [s.g]))], (f'Do not just multiply {s.x} × {s.y}. {s.x * s.y} is a common multiple, but it is not the first one.' if s.g != s.x * s.y else 'Do not stop at the first number in one list. It must be in <b>both</b> lists.'), f'“{s.g} is in the {s.x}s and in the {s.y}s.”'
class LCM3(LCM):
    title = 'Write common multiples'
    def __init__(s, a, b): LCM.__init__(s, a, b); s.L = [s.g, 2 * s.g, 3 * s.g]; s.A = [s.x * i for i in range(1, 3 * s.g // s.x + 1)]; s.B = [s.y * i for i in range(1, 3 * s.g // s.y + 1)]; s.a = lst(s.L); s.t = f'Write the first 3 common multiples of {s.x} and {s.y}.'
    def key(s): return 'L3', s.x, s.y
    def ok(s): return len(s.A) < 19 and s.x > 1 and s.y % s.x and s.g < 41
    def sum(s): return [f'Common multiples of {s.x} and {s.y}', s.a, f'The common multiples are {s.a}.']
    def how(s): g = s.g; return [f'Find the first one in the {s.x}s and the {s.y}s: [[{g}]]', f'Add {g} each time: {g}, [[{2 * g}]], [[{3 * g}]]', f'Check: {3 * g} ÷ {s.x} = [[{3 * g // s.x}]], {3 * g} ÷ {s.y} = [[{3 * g // s.y}]]']
    def say(s): return f'I find the first common multiple. / Then I add it each time.', f'The common multiples are [{s.a}].'
    def tools(s): return ([TL('hundred', shade=s.L, window=[1, -(-s.L[-1] // 10) * 10])] if s.L[-1] <= 100 else []) + [TL('venn', rules=[f'multiple of {s.x}', f'multiple of {s.y}'], items=sorted(set(s.A + s.B)))] + ([TL('multchart', col=s.x)] if s.y < 13 and len(s.A) < 13 else [TL('countingstick', step=s.g, ask=[1, 2, 3])])
    def fence(s, lit, y=20):
        """2 number lines, one under the other, with the numbers in both joined"""
        m = s.L[-1]; X = lambda v: 24 + 180 * v / m; o = ''
        for i, (k, L, c) in enumerate(((s.x, s.A, BL), (s.y, s.B, OR))):
            Y = y + 24 + i * 62; o += f'<path d="M24 {Y}H212" stroke="{c}" stroke-width="2.4"/>' + tx(11, Y + 6, k, 16, c) + ''.join(f'<path d="M{X(v):.1f} {Y - 6}v12" stroke="{c}" stroke-width="2.2"/>' for v in L)
        for v in lit: o += f'<path d="M{X(v):.1f} {y + 18}V{y + 92}" stroke="{RE}" stroke-width="2" stroke-dasharray="4 3"/>' + hl(X(v) - 15, y + 44, 30, 22) + tx(round(X(v), 1), y + 61, v, 16)
        return o
    def figs(s): return s.fence([]), s.fence(s.L)
    def cards(s):
        g = s.g; return [('Find the first one', f'Count by {{b:{s.x}}}s and by {{o:{s.y}}}s. {{y:{g}}} is the first number in both.', s.fence([g])), (f'Add {g} each time', f'{{y:{g}}} + {g} = {{y:{2 * g}}}. {{y:{2 * g}}} + {g} = {{y:{3 * g}}}.', s.fence(s.L)), ('Check', f'{3 * g} ÷ {{b:{s.x}}} = {3 * g // s.x} and {3 * g} ÷ {{o:{s.y}}} = {3 * g // s.y}. None left over. {{g:✓}}', lines((f'{3 * g} ÷ {s.x} = {3 * g // s.x}', BL), (f'{3 * g} ÷ {s.y} = {3 * g // s.y}', OR), z=28, y=56, g=48))], 'A common multiple is in <b>both</b> times tables, not only in one.', f'“{AND(s.L)} are in both counts.”'
class IsCM(Q):
    title = 'Is it a common multiple?'
    def __init__(s, n, a, b): s.n, s.x, s.y = n, min(a, b), max(a, b); s.yes = n % a == 0 and n % b == 0; bad = s.x if n % s.x else s.y; s.bad = bad; s.t = f'Is {n} a common multiple of {s.x} and {s.y}?'; s.a = f'Yes. {tri(n, s.x)} and {tri(n, s.y)}.' if s.yes else f'No. {tri(n, bad)}.'
    def key(s): return 'icm', s.n, s.x, s.y
    def ok(s): return 2 < s.x < s.y < 13 and s.n > 2 * s.y and s.n <= 12 * s.x and (s.yes or (s.n % s.x == 0) != (s.n % s.y == 0))
    def k(s): return s.y if s.yes else s.bad
    def sum(s): return [f'{s.n} ÷ {s.k()} = ?', tri(s.n, s.k()).split(' = ')[1], s.a]
    def how(s): r = lambda k: tri(s.n, k).split(' = ')[1]; return [f'Try the first number: {s.n} ÷ {s.x} = [[{r(s.x)}]]', f'Try the second number: {s.n} ÷ {s.y} = [[{r(s.y)}]]', f'Say yes or no: [[{"Yes" if s.yes else "No"}]]']
    def say(s): return f'I divide {s.n} by both numbers. / None left over two times means yes.', f'[{"Yes" if s.yes else "No"}]. / {s.n} is {"" if s.yes else "not "}a common multiple.'
    def cv(s): return ([f'Take {s.n} counters. Make rows of {s.x}.', f'Now make rows of {s.y}.', 'Are all the rows full both times?'], [f'Count by {s.x}s. Look for {s.n}.', f'Count by {s.y}s. Look for {s.n}.', f'{s.n} must be in both counts.'])
    def tools(s): return [TL('multchart', col=s.k()), TL('column', op='÷', a=s.n, b=s.k(), layout='short')]
    def pic(s, two): return ''.join(tx(104, 50 + 48 * i, f'{s.n} ÷ {k} = ' + (tri(s.n, k).split(' = ')[1] if two else '?'), 24, c) + (tx(206, 50 + 48 * i, '✗' if s.n % k else '✓', 22, RE if s.n % k else GR) if two else '') for i, (k, c) in enumerate(((s.x, BL), (s.y, OR))))
    def figs(s): return s.pic(0), s.pic(1)
    def cards(s):
        f = lambda k, c: hops([k * i for i in range(-(-s.n // k) + 1)], 62, show=[0, k] + ([s.n] if s.n % k == 0 else []), ends=[-(-s.n // k)] if s.n % k == 0 else (), marks=() if s.n % k == 0 else (s.n,)).replace(OR, c) + tx(110, 130, tri(s.n, k), 18, c)
        return [(f'Try the first number', f'{s.n} ÷ {{b:{s.x}}} = {s.n // s.x}. ' + ('{g:None left over.}' if s.n % s.x == 0 else '{r:Some left over.}'), f(s.x, BL)), ('Try the second number', f'{s.n} ÷ {{o:{s.y}}} = {s.n // s.y}. ' + ('{g:None left over.}' if s.n % s.y == 0 else '{r:Some left over.}'), f(s.y, OR)), ('Say yes or no', f'It must work for {{y:both}} numbers. {s.n} is {"" if s.yes else "not "}a common multiple. {{g:✓}}', lines(('Yes' if s.yes else 'No', GR if s.yes else RE, 1), z=44, y=84))], 'Try <b>both</b> numbers. One is not enough.', f'“{s.n} is in the {s.x}s and in the {s.y}s.”'
class LCMs(St, LCM):
    title = 'Solve a story'
    def __init__(s, a, b, st): LCM.__init__(s, a, b); s.st = st; s.nums = {'a': ('b', str(a)), 'b': ('o', str(b))}; s.a = unit(s.g, st[2])
    def ok(s): return s.x > 1 and s.y % s.x and len(s.A) < 6 and s.g < 121
    def how(s): return [f'Read and color {s.nums["a"][1]} and {s.nums["b"][1]}.', f'Find the first match: [[{s.g}]]', f'Write the unit: [[{s.a}]]']
    def say(s): return 'The same thing happens again and again. / I need the first common multiple.', f'The first common multiple is {s.g}. / The answer is [{s.a}].'
    def sum(s): return [f'First common multiple of {s.x} and {s.y}', str(s.g), f'The answer is {s.a}.']
    def cards(s): return [('Read and color', 'Color the 2 numbers. {y:Both} or {y:the same} means find a common multiple.', lines((f'every {s.x}', BL), (f'every {s.y}', OR), z=32, y=56, g=52) if 'very' in s.st[0] else lines((f'packs of {s.x}', BL), (f'packs of {s.y}', OR), z=30, y=56, g=52)), ('Find the first match', f'Count by {{b:{s.x}}}s and by {{o:{s.y}}}s. {{y:{s.g}}} is the first number in both.', two_lists(s.A, s.B, s.x, s.y, [s.g])), ('Write the unit', f'Look at the question again. The answer is {{y:{s.a}}}. {{g:✓}}', lines((s.a, '#111', 1), z=36, y=82))], f'Do not add {s.x} and {s.y}. Count by {s.x}s and by {s.y}s.', f'“{s.g} is in both counts. The answer is {s.a}.”'
DAY = [('Noor swims every {a} days. Ali swims every {b} days. Both swim today.', 'How many days until both swim again?', 'days'), ('A red bus comes every {a} minutes. A blue bus comes every {b} minutes. Both are here.', 'How many minutes until both come again?', 'minutes'),
       ('One light flashes every {a} seconds. Another flashes every {b} seconds. Both flash.', 'How many seconds until both flash again?', 'seconds'), ('Sara bakes every {a} days, Ali every {b} days. Both bake now.', 'How many days until both bake again?', 'days'),
       ('A cook makes soup every {a} days and fish every {b} days. The cook makes both today.', 'How many days until the cook makes both again?', 'days'), ('A bell rings every {a} minutes. Another rings every {b} minutes. Both ring.', 'How many minutes until both ring again?', 'minutes'),
       ('Hamad runs every {a} days. Yusuf runs every {b} days. Both run today.', 'How many days until both run again?', 'days')]
DAY = [DAY[i] for i in (0, 3, 6, 1, 2, 4, 5)]
PACK = [('Forks come in packs of {a}. Spoons come in packs of {b}. A cook buys the same number of each.', 'How many forks does the cook buy at least?', 'forks'), ('Cups are in packs of {a}. Plates are in packs of {b}. Ali buys the same number of each.', 'How many cups at least?', 'cups'),
        DAY[1], ('Pens come in packs of {a}. Notebooks come in packs of {b}. A teacher buys the same number of pens and notebooks.', 'How many pens does the teacher buy at least?', 'pens'), DAY[3], ('Buns come in packs of {a}. Eggs come in packs of {b}. A baker buys the same number of buns and eggs.', 'How many buns does the baker buy at least?', 'buns'), DAY[4]]


# ------------------------------------------------------------------ prime numbers
class Prime(Q):
    title = 'Prime or composite?'
    def __init__(s, n): s.n = n; s.p = prime(n); s.L = fac(n); s.a = f'{n} is {"prime" if s.p else "composite"}.'; s.t = f'Is {n} prime or composite?'; s.d = s.L[1]
    def key(s): return 'P', s.n
    def ok(s): return s.n > 1
    def sum(s): return [f'Is {s.n} prime or composite?', str(s.n), s.a]
    def tries(s): return [k for k in (2, 3, 5, 7) if k * k <= s.n]
    def how(s):
        o = [f'Write the first pair: 1 × [[{s.n}]]', (f'Try more pairs: {s.d} × [[{s.n // s.d}]]' if not s.p else f'Try more pairs: {lst(s.tries()) if s.tries() else "2"}. Any? [[No]]'), f'Count the factors: [[{len(s.L)}]]. It is [[{"prime" if s.p else "composite"}]].']
        return o
    def say(s): return 'A prime number has only 2 factors: / 1 and itself.', f'[{s.a[:-1]}].'
    def cv(s): return ([f'Take {s.n} counters.', 'Try to make rows of 2, then 3, then 5.', 'If only 1 row works, the number is prime.'], [f'Write 1 × {s.n}.', 'Look for another factor pair.', 'No other pair means prime.'])
    def tools(s): return [TL('factorpairs', n=s.n), TL('sorter', items=[s.n], groups=['prime', 'not prime'])]
    def pic(s, two):
        o = tx(110, 34, f'1 × {s.n}', 25, BL)
        if not two: return o + tx(110, 82, 'Another pair?', 21)
        return o + (''.join(tx(110 + (i - (len(s.tries()) - 1) / 2) * 44, 80, k, 24, '#111') + f'<path d="M{110 + (i - (len(s.tries()) - 1) / 2) * 44 - 13} 86l26 -24" stroke="{RE}" stroke-width="2.6"/>' for i, k in enumerate(s.tries())) if s.p else tx(110, 78, f'{s.d} × {s.n // s.d}', 25, OR)) + hl(48, 94, 124, 30) + tx(110, 116, 'prime' if s.p else 'composite', 21)
    def figs(s): return s.pic(0), s.pic(1)
    def cards(s):
        t = s.tries(); return [('Write the first pair', f'{{b:1}} × {{b:{s.n}}} = {s.n}. Every number has this pair.', row1(s.n)),
                               ('Try more pairs', (f'Try {AND(t)}. They all leave some over.' if s.p else f'{{o:{s.d}}} × {{o:{s.n // s.d}}} = {s.n}. This is another pair.'), (lines(*[(tri(s.n, k), RE) for k in t], z=25, y=40, g=38) if s.p else array(s.d, s.n // s.d, 8, 92, fill=O5) + tx(110, 128, f'{s.d} × {s.n // s.d}', 22, OR))),
                               ('Count the factors', ('Only {y:2 factors}: 1 and itself. It is prime. {g:✓}' if s.p else f'{{y:More than 2 factors}}. {s.n} is composite. {{g:✓}}'), chips(s.L, 28, s.L, 20) + tx(110, 122, 'prime' if s.p else 'composite', 26))], '1 is <b>not</b> prime. It has only 1 factor. And 2 is prime.' if s.p else 'Odd does <b>not</b> mean prime. Look for a pair first.', f'“{s.n} is {"prime: only 1 and " + str(s.n) if s.p else "composite: " + str(s.d) + " times " + str(s.n // s.d)}.”'
    def claim(s, v): return f'{s.n} is {v}' if v in ('prime', 'composite') else s.a[:-1]
    def truth(s): return s.a[:-1]
    def val(s): return 'prime' if s.p else 'composite'
    def solve(s): return ([f'Solve it yourself: {s.d} × {s.n // s.d} = [[{s.n}]]'] if not s.p else [f'Solve it yourself: only 1 × [[{s.n}]]'])
    def wrong(s): return ('prime', f'forgot that {s.d} × {s.n // s.d} = {s.n}') if not s.p else ('composite', 'did not check the factors')
class Primes(Q):
    title = 'Find the prime numbers'
    def __init__(s, lo, hi): s.lo, s.hi = lo, hi; s.R = list(range(lo + 1, hi)); s.L = [n for n in s.R if prime(n)]; s.a = lst(s.L); s.t = f'Write all the prime numbers between {lo} and {hi}.'
    def key(s): return 'Ps', s.lo, s.hi
    def ok(s): return 1 < len(s.L) < 5
    def sum(s): return [f'Prime numbers between {s.lo} and {s.hi}', s.a, f'The prime numbers are {s.a}.']
    def left(s, *k): return [n for n in s.R if n > 1 and all(n % j or n == j for j in k)]
    def how(s): A = s.left(2, 5); gone = [n for n in A if n not in s.L]; return ['Cross out easy ones: ' + ('even numbers and 5s' if s.lo > 4 else '1 and even numbers after 2'), ('Look for more pairs: ' + ', '.join(f'{n} = {fac(n)[1]} × [[{n // fac(n)[1]}]]' for n in gone) if gone else 'Look for more pairs: try 3 and 7. Any? [[No]]'), f'Write the primes: [[w|{s.a}]]']
    def drawn(s): A = s.left(2, 5); return chips(s.R, 6, (), 19, cross=[n for n in s.R if n not in A], per=5), 74 if len(s.R) > 5 else 40
    def say(s): return 'I cross out the numbers with more than 2 factors. / The ones that are left are prime.', f'The prime numbers are [{s.a}].'
    def cv(s): return ([f'Take number cards from {s.R[0]} to {s.R[-1]}.', 'Take away every number with another factor pair.', 'The cards that are left are prime.'], [f'Write the numbers from {s.R[0]} to {s.R[-1]}.', 'Cross out multiples of 2, 3, 5 and 7.', 'Circle what is left.'])
    def tools(s): return [TL('hundred', start=1, end=100, window=[s.lo // 10 * 10 + 1, -(-s.hi // 10) * 10], shade=s.L)]
    def figs(s): return chips(s.R, 24, (), 18, per=5 if len(s.R) > 6 else 9), chips(s.R, 24, s.L, 18, cross=[n for n in s.R if n not in s.L], per=5 if len(s.R) > 6 else 9)
    def cards(s):
        A = s.left(2, 5); gone = [n for n in A if n not in s.L]; pr_ = 5
        return [('Cross out easy ones', 'Cross out {r:even numbers} and numbers that end in {r:5}.' if s.lo > 4 else 'Cross out 1 and the {r:even numbers} after 2.', chips(s.R, 30, (), 20, cross=[n for n in s.R if n not in A], per=pr_)), ('Look for more pairs', (' '.join(f'{n} = {fac(n)[1]} × {n // fac(n)[1]}.' for n in gone) + ' Cross out {r:' + AND(gone) + '} too.') if gone else 'Try 3 and 7. No number has another pair.', chips(s.R, 30, (), 20, cross=[n for n in s.R if n not in s.L], per=pr_)), ('Write the primes', f'What is left is prime: {{y:{s.a}}}. {{g:✓}}', chips(s.R, 30, s.L, 20, cross=[n for n in s.R if n not in s.L], per=pr_))], f'Odd does <b>not</b> mean prime. ' + (f'{gone[0]} is odd, but {gone[0]} = {fac(gone[0])[1]} × {gone[0] // fac(gone[0])[1]}.' if gone else '9 is odd, but 9 = 3 × 3.'), f'“{AND(s.L)} have only 2 factors.”'


# ------------------------------------------------------------------ square and cube numbers
def cube(n, k=None, x=66, y=12, H=104):
    """a cube of n × n × n small cubes; the top k layers are blue"""
    u = H / n / 1.42; d = u * .42; o = ''; k = n if k is None else k; y0 = y + d * n
    for i in range(n):
        for j in range(n): o += f'<rect x="{x + j * u:.1f}" y="{y0 + i * u:.1f}" width="{u:.1f}" height="{u:.1f}" fill="{LB if i < k else "#fff"}" stroke="#222" stroke-width="1"/>'
        for j in range(n):       # the top face, back to front
            X, Y = x + j * u + i * d, y0 - i * d; o += f'<path d="M{X:.1f} {Y:.1f}h{u:.1f}l{d:.1f} {-d:.1f}h{-u:.1f}z" fill="{YE}" stroke="#222" stroke-width="1"/>'
    for i in range(n):
        for j in range(n): X, Y = x + n * u + j * d, y0 + i * u - j * d; o += f'<path d="M{X:.1f} {Y:.1f}l{d:.1f} {-d:.1f}v{u:.1f}l{-d:.1f} {d:.1f}z" fill="{B5 if i < k else "#eee"}" stroke="#222" stroke-width="1"/>'
    return o
class Sq(Q):
    title = 'Find a square number'
    def __init__(s, n): s.n = n; s.v = n * n; s.a = N(s.v); s.t = f'{n}{S2} ='
    def key(s): return 'S', s.n
    def sum(s): return [f'{s.n} × {s.n} = ?', s.a, f'{s.n}{S2} = {s.a}.']
    def how(s): n = s.n; return [f'Read the small 2: {n}{S2} is {n} × [[{n}]]', f'Make a square: {n} rows of [[{n}]]', f'Multiply: {n} × {n} = [[{s.v}]]']
    def say(s): return f'{s.n} squared means {s.n} times {s.n}. / It is not {s.n} times 2.', f'{s.n}{S2} = [{s.v}].'
    def cv(s): n = s.n; return ([f'Make {n} rows of {n} with tiles or counters.', 'Look: it is a square.', f'Count by {n}s.'], [f'Draw a square with {n} rows of {n}.', f'Count by {n}s.', f'Write {n}{S2} = {s.v}.'])
    def tools(s): n = s.n; return [TL('areatiles', cols=n, rows=n)] * (n < 13) + [TL('array', rows=n, cols=n)] + ([TL('multchart', hit=[n, n])] if n < 13 else [TL('barmodel', mode='equal', groups=n, each=n, total='?', answer=s.v)])
    def sqr(s, y=12, H=108, x=110, c=LB): return array(s.n, s.n, y, H, H, x, fill=c, shape='sq')
    def figs(s): return s.sqr(x=70) + tx(170, 74, '?', 34), s.sqr(x=66) + lines((f'{s.n} × {s.n}', '#111'), (f'= {s.v}', '#111', 1), z=24, y=58, g=36, x=170, W=84)
    def cards(s):
        n = s.n; return [('Read the small 2', f'{{b:{n}}}{S2} means {{b:{n}}} × {{b:{n}}}. We say “{n} squared”.', tx(92, 88, n, 64, BL) + hl(92 + 20 * len(str(n)), 22, 28, 34) + tx(106 + 20 * len(str(n)), 50, 2, 30, RE)), ('Make a square', f'{{b:{n} rows}} of {{o:{n}}} make a square.', s.sqr(6, 110) + tx(110, 136, f'{n} rows of {n}', 17, BL)), ('Multiply', f'{n} × {n} = {{y:{s.v}}}. So {n}{S2} = {{y:{s.v}}}. {{g:✓}}', lines((f'{n} × {n}', '#111'), (f'= {s.v}', '#111', 1), z=34, y=58, g=52))], f'{n}{S2} is <b>not</b> {n} × 2 = {2 * n}. It is {n} × {n}.' if n > 2 else f'The small 2 does not mean × 2.', f'“{n} squared is {n} times {n}. That is {s.v}.”'
    def solve(s): return [f'Solve it yourself: {s.n} × {s.n} = [[{s.v}]]']
    def wrong(s): return str(2 * s.n), f'did {s.n} × 2, not {s.n} × {s.n}'
class IsSq(Q):
    title = 'Is it a square number?'
    def __init__(s, v): s.v = v; s.n = int(v ** .5 + 1e-9); s.yes = s.n ** 2 == v; n = s.n; s.a = f'Yes. {n} × {n} = {v}.' if s.yes else f'No. {n} × {n} = {n * n} and {n + 1} × {n + 1} = {(n + 1) ** 2}.'; s.t = f'Is {v} a square number?'
    def key(s): return 'iS', s.v
    def ok(s): return s.n > 1
    def sum(s): n = s.n if s.yes else s.n + 1; return [f'{n} × {n} = ?', str(n * n), s.a]
    def how(s): n = s.n; m = n - 1 if s.yes else n; return [f'Try a number: {m} × {m} = [[{m * m}]]', f'Try the next number: {m + 1} × {m + 1} = [[{(m + 1) ** 2}]]', f'Say yes or no: [[{"Yes" if s.yes else "No"}]]']
    def say(s): return 'I look for a number times itself.', f'[{"Yes" if s.yes else "No"}]. / {s.v} is {"" if s.yes else "not "}a square number.'
    def cv(s): return ([f'Take {s.v} counters.', 'Try to make a square: the same number of rows and columns.', 'Are any counters left over?'], ['Write the square numbers: 1, 4, 9, 16, 25 and go on.', f'Look for {s.v}.', 'Is it in the list?'])
    def tools(s): n = s.n if s.yes else s.n + 1; return [TL('array', rows=n, cols=n)] + ([TL('multchart', hit=[n, n])] if n < 13 else [TL('areamodel', a=n, b=n)])
    def pic(s, n, x, H=84, y=10): return array(n, n, y, H, H, x, shape='sq', colors=lambda i, j: LB if i * n + j < s.v else '#fff')
    def figs(s): n = s.n; return lines((f'? × ? = {s.v}', '#111'), z=30, y=74), (s.pic(n, 70, 108, 12) + lines((f'{n} × {n}', '#111'), (f'= {n * n}', '#111', 1), z=24, y=58, g=36, x=170, W=84) if s.yes else s.pic(n, 56) + s.pic(n + 1, 164) + tx(56, 120, f'{n} × {n} = {n * n}', 15) + tx(164, 120, f'{n + 1} × {n + 1} = {(n + 1) ** 2}', 15))
    def cards(s):
        n = s.n; m = n - 1 if s.yes else n
        return [('Try a number', f'A square number is a number times {{y:itself}}. {{b:{m}}} × {{b:{m}}} = {m * m}. ' + ('Too small.' if m * m < s.v else ''), array(m, m, 6, 100, 100, fill=LB, shape='sq') + tx(110, 132, f'{m} × {m} = {m * m}', 21, BL)),
                ('Try the next number', f'{{b:{m + 1}}} × {{b:{m + 1}}} = {(m + 1) ** 2}. ' + (f'It is the same as {{o:{s.v}}}.' if s.yes else f'It is bigger than {{o:{s.v}}}.'), array(m + 1, m + 1, 6, 100, 100, fill=LB, shape='sq') + tx(110, 132, f'{m + 1} × {m + 1} = {(m + 1) ** 2}', 21, BL)),
                ('Say yes or no', (f'{{y:{s.v}}} = {{b:{n}}} × {{b:{n}}}. Yes, it is a square number. {{g:✓}}' if s.yes else f'{s.v} is {{r:between}} {n * n} and {(n + 1) ** 2}. No. {{g:✓}}'), lines((f'{n} × {n} = {s.v}', '#111', 1), ('Yes' if s.yes else 'No', GR if s.yes else RE), z=34, y=58, g=56))], 'Even numbers are not always square numbers. Look for a number times itself.', f'“{s.v} is {"" if s.yes else "not "}a square number.”'
class SqS(St, Sq):
    title = 'Solve a story'
    def __init__(s, n, st): s.n = n; s.v = n * n; s.st = st; s.a = unit(s.v, st[2]); s.nums = {'a': ('b', str(n))}
    def key(s): return 'SS', s.n
    def tools(s): return Sq.tools(s)[1:]
    def sum(s): return [f'{s.n} × {s.n} = ?', str(s.v), f'The answer is {s.a}.']
    def how(s): return [f'Read and draw a square: {s.n} by {s.n}', f'Multiply: {s.n} × {s.n} = [[{s.v}]]', f'Write the unit: [[{s.a}]]']
    def drawn(s): return array(s.n, s.n, 4, 100, 100, fill=LB, shape='sq') + tx(110, 124, s.n, 19, BL) + tx(110 - min(50, 12 * s.n) - 14, 60, s.n, 19, BL), 128
    def say(s): return f'It is a square: {s.n} rows of {s.n}. / I multiply {s.n} times {s.n}.', f'{s.n} × {s.n} = [{s.v}]. / The answer is [{s.a}].'
    def cards(s): n = s.n; return [('Read and draw', f'Both sides are {{b:{n}}}. Draw a square.', s.sqr(8, 104) + tx(110, 134, f'{n}', 20, BL) + tx(44, 66, f'{n}', 20, BL)), ('Multiply', f'{{b:{n}}} rows of {{b:{n}}}: {n} × {n} = {{y:{s.v}}}.', lines((f'{n} × {n}', '#111'), (f'= {s.v}', '#111', 1), z=34, y=58, g=52)), ('Write the unit', f'Look at the question again. The answer is {{y:{s.a}}}. {{g:✓}}', lines((s.a, '#111', 1), z=32, y=82))], f'Do not add {n} + {n}. That is only 2 sides.', f'“{n} times {n} is {s.v}. The answer is {s.a}.”'
SQS = [('A square garden is {a} m long and {a} m wide.', 'How many square meters does it cover?', 'square meters'), ('A square floor has {a} rows of tiles. Each row has {a} tiles.', 'How many tiles are there?', 'tiles'), ('A hall has {a} rows of chairs. Each row has {a} chairs.', 'How many chairs are there?', 'chairs'), ('A square room is {a} m long and {a} m wide.', 'How many square meters does it cover?', 'square meters'),
       ('A farmer plants {a} rows of trees. Each row has {a} trees.', 'How many trees are there?', 'trees'), ('A square box holds {a} rows of dates. Each row has {a} dates.', 'How many dates are there?', 'dates'), ('A game board has {a} rows. Each row has {a} squares.', 'How many squares are there?', 'squares')]
class Cu(Q):
    title = 'Find a cube number'
    def __init__(s, n): s.n = n; s.m = n * n; s.v = n ** 3; s.a = N(s.v); s.t = f'{n}{S3} ='
    def key(s): return 'U', s.n
    def sum(s): return [f'{s.n} × {s.n} × {s.n} = ?', s.a, f'{s.n}{S3} = {s.a}.']
    def how(s): n = s.n; return [f'Read the small 3: {n}{S3} is {n} × {n} × [[{n}]]', f'Find 1 layer: {n} × {n} = [[{s.m}]]', f'Multiply by {n} layers: {s.m} × {n} = [[{s.a}]]']
    def say(s): return f'{s.n} cubed means {s.n} times {s.n} times {s.n}. / I multiply 2 times.', f'{s.n}{S3} = [{s.a}].'
    def cv(s): n = s.n; return ([f'Make 1 layer: {n} rows of {n} cubes.', f'Put {n} layers on top of each other.', 'Count the cubes in all the layers.'], [f'Draw a cube with {n} layers.', f'1 layer has {s.m} cubes.', f'Multiply {s.m} by {n}.'])
    def tools(s): n = s.n; return ([TL('volume', l=n, w=n, h=n, unit='cubes', layers=True)] if n < 9 else []) + [TL('functionmachine', input=n, rules=[f'× {n}', f'× {n}'], output='?', answer=s.v), TL('barmodel', mode='equal', groups=n, each=s.m, total='?', answer=s.v)][:3 if n > 8 else 1 if n < 3 else 2]
    def figs(s): n = s.n; return cube(n, 1, 6, 14) + lines(('1 layer:', '#111'), (f'{s.m}', BL), z=22, y=58, g=34, x=170, W=80), cube(n, None, 6, 14) + lines((f'{n} layers', '#111'), (f'{s.m} × {n}', BL), (f'= {s.a}', '#111', 1), z=20, y=42, g=34, x=170, W=80)
    def cards(s):
        n = s.n; return [('Read the small 3', f'{{b:{n}}}{S3} means {n} × {n} × {n}. We say “{n} cubed”.', tx(92, 88, n, 64, BL) + hl(92 + 20 * len(str(n)), 22, 28, 34) + tx(106 + 20 * len(str(n)), 50, 3, 30, RE)), ('Find 1 layer', f'{{b:{n}}} × {{b:{n}}} = {{o:{s.m}}} cubes in 1 layer.', cube(n, 1, 62, 12)), (f'Multiply by {n} layers', f'{{o:{s.m}}} × {{b:{n}}} = {{y:{s.a}}}. So {n}{S3} = {{y:{s.a}}}. {{g:✓}}', cube(n, None, 62, 12))], f'{n}{S3} is <b>not</b> {n} × 3 = {3 * n}. Multiply {n} × {n} × {n}.', f'“{n} times {n} is {s.m}. {s.m} times {n} is {s.a}.”'
    def solve(s): return [f'Solve it yourself: {s.m} × {s.n} = [[{s.a}]]']
    def wrong(s): return (str(3 * s.n), f'did {s.n} × 3') if s.n % 2 else (str(s.m), f'stopped at {s.n} × {s.n}')
class CuS(St, Cu):
    title = 'Solve a story'
    def __init__(s, n, st): Cu.__init__(s, n); s.st = st; s.a = unit(N(s.v), st[2]); s.nums = {'a': ('b', str(n))}
    def key(s): return 'US', s.n
    def sum(s): return [f'{s.n} × {s.n} × {s.n} = ?', N(s.v), f'The answer is {s.a}.']
    def how(s): return [f'Find 1 layer: {s.n} × {s.n} = [[{s.m}]]', f'Multiply by {s.n} layers: {s.m} × {s.n} = [[{N(s.v)}]]', f'Write the unit: [[{s.a}]]']
    def say(s): return f'I find 1 layer first. / There are {s.n} layers.', f'{s.m} × {s.n} = [{N(s.v)}]. / The answer is [{s.a}].'
    def figs(s): n = s.n; return cube(n, 1, 6, 14) + lines(('1 layer:', '#111'), (f'{s.m}', BL), z=22, y=58, g=34, x=170, W=80), cube(n, None, 6, 14) + lines((f'{n} layers', '#111'), (f'{s.m} × {n}', BL), (f'= {N(s.v)}', '#111', 1), z=20, y=42, g=34, x=170, W=80)
    def cards(s): n = s.n; return [('Find 1 layer', f'{{b:{n}}} rows of {{b:{n}}}: {n} × {n} = {{o:{s.m}}}.', cube(n, 1, 62, 12)), (f'Multiply by {n} layers', f'There are {{b:{n}}} layers: {{o:{s.m}}} × {n} = {{y:{N(s.v)}}}.', cube(n, None, 62, 12)), ('Write the unit', f'Look at the question again. The answer is {{y:{s.a}}}. {{g:✓}}', lines((s.a, '#111', 1), z=32, y=82))], f'Do not stop at {s.m}. That is only 1 layer.', f'“1 layer is {s.m}. {n} layers are {N(s.v)}.”'
CUS = [('A box is a cube. 1 layer has {a} rows of {a} small cubes. There are {a} layers.', 'How many small cubes are in the box?', 'cubes'), ('A shop stacks boxes. 1 layer has {a} rows of {a} boxes. There are {a} layers.', 'How many boxes are there?', 'boxes'), ('A puzzle is a cube. It is {a} small cubes long, {a} wide and {a} tall.', 'How many small cubes does it have?', 'cubes'), ('A crate has {a} layers of oranges. Each layer has {a} rows of {a} oranges.', 'How many oranges are there?', 'oranges'),
       ('A building has {a} floors. Each floor has {a} rows of {a} rooms.', 'How many rooms are there?', 'rooms'), ('Reem builds a cube with blocks. It is {a} blocks long, {a} wide and {a} tall.', 'How many blocks does Reem use?', 'blocks'), ('A truck carries {a} layers of cartons. Each layer has {a} rows of {a} cartons.', 'How many cartons are there?', 'cartons')]
class Two(Q):
    """a square and a cube number: +, − or compare"""
    title = 'Use square and cube numbers'
    def __init__(s, a, b, o, c=False): s.i, s.j, s.o, s.c = a, b, o, c; s.A, s.B = (a ** 3, b ** 2) if c else (a ** 2, b ** 3); s.v = s.A + s.B if o == '+' else s.A - s.B; s.a = N(s.v); s.L, s.R = (f'{a}{S3}', f'{b}{S2}') if c else (f'{a}{S2}', f'{b}{S3}'); s.S = '+' if o == '+' else M; s.t = f'{s.L} {s.S} {s.R} ='; s.e = f'{s.A} {s.S} {s.B}'
    def key(s): return 'T', s.i, s.j, s.c
    def ok(s): return s.v > 3 and s.A < 400 and s.B < 400
    def sum(s): return [f'{s.e} = ?', s.a, f'{s.L} {s.S} {s.R} = {s.a}.']
    def ex(s, n, k): return ' × '.join([str(n)] * k)
    def how(s): k = 3 if s.c else 2; return [f'Find the first number: {s.L} = {s.ex(s.i, k)} = [[{s.A}]]', f'Find the second number: {s.R} = {s.ex(s.j, 5 - k)} = [[{s.B}]]', f'Add or subtract: {s.e} = [[{s.a}]]']
    def say(s): return 'I find the powers first. / Then I ' + ('add.' if s.o == '+' else 'subtract.'), f'{s.e} = [{s.a}].'
    def cv(s): return ([f'Make {s.L} with cubes.', f'Make {s.R} with cubes.', 'Put them together and count.' if s.o == '+' else 'Take the second amount away.'], [f'Write {s.L} as a multiplication.', f'Write {s.R} as a multiplication.', 'Write the 2 answers. Then ' + ('add.' if s.o == '+' else 'subtract.')])
    def tools(s): return [TL('column', op=s.o, a=s.A, b=s.B, mode='steps'), TL('barmodel', mode='partwhole', whole='?', parts=[s.A, s.B], answer=s.v) if s.o == '+' else TL('barmodel', mode='partwhole', whole=s.A, parts=[s.B, '?'], answer=s.v), TL('base10', a=s.A, b=s.B, op=s.o)]
    def pic(s, two): k = 3 if s.c else 2; return tx(58, 44, s.L, 32, BL) + tx(110, 44, s.S, 28) + tx(162, 44, s.R, 32, OR) + (arr(58, 52, 58, 76) + arr(162, 52, 162, 76) + tx(58, 100, s.A, 28, BL) + tx(110, 100, s.S, 26) + tx(162, 100, s.B, 28, OR) if two else '')
    def figs(s): return s.pic(0), s.pic(1).replace('<path', '<path') + tx(110, 126, f'= {s.a}', 20)
    def cards(s):
        k = 3 if s.c else 2; return [('Find the first number', f'{{b:{s.L}}} = {s.ex(s.i, k)} = {{b:{s.A}}}.', lines((s.L, BL), (s.ex(s.i, k), BL), (f'= {s.A}', BL), z=28, y=40, g=42)), ('Find the second number', f'{{o:{s.R}}} = {s.ex(s.j, 5 - k)} = {{o:{s.B}}}.', lines((s.R, OR), (s.ex(s.j, 5 - k), OR), (f'= {s.B}', OR), z=28, y=40, g=42)), ('Add or subtract', f'The sign is {s.S}, so {"add" if s.o == "+" else "subtract"}. {{b:{s.A}}} {s.S} {{o:{s.B}}} = {{y:{s.a}}}. {{g:✓}}', lines((s.e, '#111'), (f'= {s.a}', '#111', 1), z=34, y=58, g=52))], f'Do not {"add" if s.o == "+" else "subtract"} {s.i} and {s.j} first. Find {s.L} and {s.R} first.', f'“{s.L} is {s.A}. {s.R} is {s.B}. The answer is {s.a}.”'


# ------------------------------------------------------------------ rules of divisibility
RULE = {2: 'ends in 0, 2, 4, 6 or 8', 5: 'ends in 0 or 5', 10: 'ends in 0', 3: 'has a digit sum in the 3 times table', 9: 'has a digit sum in the 9 times table'}
class Div(Q):
    def __init__(s, n, d):
        s.n, s.d = n, d; s.yes = n % d == 0; s.t = f'Is {N(n)} divisible by {d}?'; s.D = [int(c) for c in str(n)]; s.s = sum(s.D); s.l = s.D[-1]; s.two = n % 100; Y = 'Yes' if s.yes else 'No'; s.Y = Y; s.add = ' + '.join(map(str, s.D))
        s.title = 'Look at the last digit' if d in (2, 5, 10, 4) else 'Add the digits' if d in (3, 9) else 'Use 2 rules for 6'
        s.a = f'{Y}. {N(n)} ends in {s.l}.' if d in (2, 5, 10) else f'{Y}. The last 2 digits are {s.two:02d}.' if d == 4 else f'{Y}. The digit sum is {s.s}.' if d in (3, 9) else (f'Yes. {N(n)} is even and the digit sum is {s.s}.' if s.yes else f'No. {N(n)} is odd.' if n % 2 else f'No. The digit sum is {s.s}.')
    def key(s): return 'D', s.n
    def ok(s): return s.d != 4 or s.two > 11
    def sum(s): return [f'{N(s.n)} ÷ {s.d} = ?', tri(s.n, s.d).split(' = ')[1], s.a]
    def how(s):
        n, d = s.n, s.d
        if d in (2, 5, 10): return [f'Look at the end: {N(n)} ends in [[{s.l}]]', 'Use the rule: it must end in ' + ('[[0, 2, 4, 6 or 8]]' if d == 2 else '[[0 or 5]]' if d == 5 else '[[0]]'), f'Say yes or no: [[{s.Y}]]']
        if d == 4: return [f'Look at the end: the last 2 digits are [[{s.two:02d}]]', f'Use the rule: {s.two} ÷ 4 = [[{tri(s.two, 4).split(" = ")[1]}]]', f'Say yes or no: [[{s.Y}]]']
        if d in (3, 9): return [f'Add the digits: {s.add} = [[{s.s}]]', f'Use the rule: is {s.s} in the {d}s? [[{s.Y}]]', f'Say yes or no: [[{s.Y}]]']
        return [f'Is it even? [[{"No" if n % 2 else "Yes"}]]', f'Add the digits: {s.add} = [[{s.s}]]. In the 3s? [[{"No" if s.s % 3 else "Yes"}]]', f'Both work? [[{s.Y}]]']
    def say(s): return ('I look at the last digit.' if s.d in (2, 5, 10) else 'I look at the last 2 digits.' if s.d == 4 else 'I add the digits.' if s.d in (3, 9) else 'Divisible by 6 means / divisible by 2 and by 3.'), f'[{s.Y}]. / {N(s.n)} is {"" if s.yes else "not "}divisible by {s.d}.'
    def cv(s): return ([f'Make {s.n} with place value cards.', 'Look at the ones card.' if s.d in (2, 5, 10) else 'Look at the tens and ones cards.' if s.d == 4 else 'Add the digits on the cards.', 'Use the rule.'], [f'Write {s.n} big.', 'Circle the digits you need.', 'Say yes or no with the rule.'])
    def tools(s): t = [TL('column', op='÷', a=s.n, b=s.d, layout='short'), TL('areamodel', mode='divide', area=s.n, b=s.d, a='?', answer=s.n // s.d)]; return t + ([TL('barmodel', mode='group', total=s.n, each=s.d, groups='?', answer=s.n // s.d)] if s.yes else [])
    def big(s, lit, y=62, z=48):
        t = str(s.n); w = z * .66; x = 110 - w * len(t) / 2; return ''.join((hl(x + i * w + 1, y - z * .85, w - 2, z * 1.1) if i in lit else '') + tx(round(x + (i + .5) * w, 1), y, c, z) for i, c in enumerate(t))
    def lit(s): k = len(str(s.n)); return [k - 1] if s.d in (2, 5, 10) else [k - 2, k - 1] if s.d == 4 else list(range(k)) if s.d != 6 else [k - 1]
    def verdict(s, y=112): return tx(110, y, ('Yes ✓' if s.yes else 'No ✗'), 26, GR if s.yes else RE)
    def figs(s): return s.big([]), s.big(s.lit(), 52) + (s.verdict() if s.d in (2, 5, 10) else tx(110, 88, tri(s.two, 4) if s.d == 4 else f'{s.add} = {s.s}', 21) + s.verdict(120))
    def cards(s):
        n, d = s.n, s.d; no = '' if s.yes else 'not '
        if d in (2, 5, 10): return [('Look at the end', f'The last digit of {n} is {{y:{s.l}}}. For 4, look at the last 2 digits.', s.big(s.lit(), 84)), ('Use the rule', {2: 'By 2: it ends in {o:0, 2, 4, 6 or 8}.', 5: 'By 5: it ends in {o:0 or 5}.', 10: 'By 10: it ends in {o:0}.'}[d], lines(('By 2: ends in 0, 2, 4, 6, 8', '#111', *([1] if d == 2 else [])), ('By 5: ends in 0 or 5', '#111', *([1] if d == 5 else [])), ('By 10: ends in 0', '#111', *([1] if d == 10 else [])), ('By 4: last 2 digits ÷ 4', '#111'), z=17, y=26, g=33)), ('Say yes or no', f'{n} is {{y:{no}divisible}} by {d}. {{g:✓}}', s.figs()[1])], 'Look at the <b>end</b> of the number, not at the first digit.', f'“{n} ends in {s.l}, so it is {no}divisible by {d}.”'
        if d in (3, 9): return [('Add the digits', f'{s.add} = {{y:{s.s}}}. This is the digit sum.', s.big(s.lit(), 60) + tx(110, 112, f'{s.add} = {s.s}', 24)), ('Use the rule', f'Is {{y:{s.s}}} in the {{o:{d}}} times table? ' + (f'Yes: {s.s // d} × {d} = {s.s}.' if s.yes else f'No: {tri(s.s, d)}.'), chips([d * i for i in range(1, 4)] if d == 9 else [3 * i for i in range(1, 10)], 24, [s.s], 21)), ('Say yes or no', f'{n} is {{y:{no}divisible}} by {d}. {{g:✓}}', s.figs()[1])], f'Do not look at the last digit for {d}. Add <b>all</b> the digits.', f'“The digit sum is {s.s}, so {n} is {no}divisible by {d}.”'
        return [('Is it even?', f'{n} ends in {{y:{s.l}}}. It is {"even" if n % 2 == 0 else "odd"}.' + (' So 2 works.' if n % 2 == 0 else ''), s.big(s.lit(), 84)), ('Add the digits', f'{s.add} = {{y:{s.s}}}. {s.s // 3} × 3 = {s.s}, so 3 works.', s.big(range(len(str(n))), 60) + tx(110, 112, f'{s.add} = {s.s}', 24)), ('Both work?', f'2 works {{y:and}} 3 works. So {n} is divisible by 6. {{g:✓}}', lines(('by 2 ✓', GR), ('by 3 ✓', GR), ('by 6 ✓', '#111', 1), z=26, y=36, g=42))], 'An even number is not always divisible by 6. It must be divisible by 3 too.', f'“{n} is divisible by 2 and by 3, so it is divisible by 6.”'


# ------------------------------------------------------------------ the lessons
class Pick(Pick):
    """the first Finish it shows its ticked drawing: s.drawn() = (picture, height)"""
    def __call__(p, *a): s = super().__call__(*a); p.log = getattr(p, 'log', []) + [s]; return s
    def pics(p, t, s):
        if hasattr(s, 'drawn'): b, h, *w = s.drawn(); t['finish'][0]['pic'] = svg(h, b, *w)
        return t
    def three(p, *a, **k): t = super().three(*a, **k); f = p.log[-6:-4]; return p.pics(t, min(f, key=k['order']) if k.get('order') else f[0])
    def stories(p, *a, **k): t = super().stories(*a, **k); return p.pics(t, p.log[-6])
def bal(p, z, w='Yes'):
    """2 to 4 of the 6 answers are yes"""
    old = set(p.seen)
    while True:
        p.seen = set(old); x = z()
        if 2 <= sum(w in y['ans'] for y in x['finish'] + x['own']) <= 4: return x
def lesson(slug):
    p = Pick(slug); R, r = p.R, p.r; k = slug[3:]; g5 = slug[1] == '5'; big = lambda s: s.x
    if k == 'factors':
        hi = 100 if g5 else 60; f = lambda: Fac(R(12, hi)); g = lambda: (lambda a: Is(a, a * R(4, 12) + (R(1, a) if r.random() < .5 else 0)))(R(3, 10)); lim = lambda s: 4 <= len(s.L) <= 10
        return [p.three(f, lambda s: s.n in (18, 20, 24, 28, 30, 32), lim, order=lambda s: s.n), bal(p, lambda: p.three(g, lambda s: s.y and s.k > 4)), p.right(f, lambda s: s.n < 40 and len(s.p) == 3, lambda s: 5 <= len(s.L) <= 8)], [prob(p(f, lim)), prob(p(g))]
    if k == 'common-factors':
        lo, hi = (12, 61) if g5 else (8, 46); c = lambda C: lambda: C(R(lo, hi), R(lo, hi)); st = lambda t: GCFs(R(12, 49), R(12, 49), t); short = lambda s: len(s.A) < 9 and len(s.B) < 9; sg = lambda s: 3 < s.g < 13 and short(s)
        a = p.three(c(CF), lambda s: s.y < 40 and 3 <= len(s.C) <= 4 and len(s.B) < 8, short, order=big)
        if g5:
            def ic(): j = R(3, 10); a, b = j * R(3, 12), j * R(3, 12); return IsCF(j, a + (R(1, j) if r.random() < .5 else 0), b)
            return [a, bal(p, lambda: p.three(ic, lambda s: s.yes and s.k > 3)), p.three(c(GCF), lambda s: s.y < 49 and len(s.C) == 4, lambda s: s.g > 5 and short(s), order=big)], [prob(p(c(CF), short)), prob(p(c(GCF), sg))]
        return [a, p.three(c(GCF), lambda s: s.y < 40 and len(s.C) == 4 and len(s.B) < 9, short, order=big), p.stories('Solve a story', GS, st, sg)], [prob(p(c(CF), short)), prob(p(c(GCF), sg))]
    if k == 'multiples':
        L = [3, 4, 6, 7, 8, 9, 11, 12, 15, 20, 25]; f = lambda: First(r.choice(L)); g = lambda: (lambda a: Is(a, a * R(4, 11) + (R(1, a) if r.random() < .5 else 0), 'm'))(R(3, 10))
        def b(): j = r.choice([6, 7, 8, 9, 11, 12, 15, 20, 25, 30]); a = r.choice([30, 40, 50, 60, 70, 100]); return Between(j, a, a + r.choice([20, 30, 40, 50, 60, 100]))
        return [p.three(f, lambda s: s.k == 6, order=lambda s: s.k), bal(p, lambda: p.three(g, lambda s: not s.y and s.k > 4 and s.c < 9)), p.three(b, lambda s: s.k == 15 and len(s.L) == 3 or s.k == 12, order=lambda s: s.lo)], [prob(p(f)), prob(p(g))]
    if k == 'common-multiples':
        h = 13 if g5 else 11; c3 = lambda: LCM3(R(2, 13), R(2, 16)); c1 = lambda: LCM(R(3, 13), R(3, 13)); q = lambda s: s.x > 2 or not g5
        st = lambda t: LCMs(R(2, 13), R(2, 13), t) if 'inutes' not in t[1] and 'econds' not in t[1] else LCMs(r.choice([4, 5, 6, 8, 10, 12, 15, 20]), r.choice([4, 6, 8, 10, 12, 15, 20, 25, 30]), t); sm = lambda s: s.g < (61 if 'ays' in s.st[1] else 121) and len(s.A) > 1 and len(s.B) > 1 and s.x > 2
        A = p.three(c3, lambda s: s.x > 3 and s.g < 25 and s.y % s.x, q, order=lambda s: s.g)
        if g5:
            def ic(): a, b = R(3, 13), R(3, 13); return IsCM(r.choice([a, b]) * R(3, 13), a, b)
            B_ = bal(p, lambda: p.three(ic, lambda s: s.yes))
            return [B_, A, p.stories('Solve a story', PACK, st, sm)], [prob(p(c3, q)), prob(p(c1))]
        return [A, p.three(c1, lambda s: s.x > 3 and s.g < 41 and s.g != s.x * s.y, order=lambda s: s.g), p.stories('Solve a story', DAY, st, sm)], [prob(p(c3)), prob(p(c1))]
    if k in ('prime-numbers', 'primes-to-100'):
        lo, hi = (30, 100) if g5 else (7, 60); hard = lambda n: n % 2 and n % 5; f = lambda: Prime(R(lo, hi)); ok = lambda s: hard(s.n) or r.random() < .12; bad = lambda: Prime(r.choice([n for n in range(9, hi) if n % 2 and not prime(n)])); good = lambda: Prime(r.choice([n for n in range(lo, hi) if prime(n)]))
        W = [(1, 10), (10, 20), (20, 30), (30, 40), (40, 50), (15, 25), (25, 35), (35, 45)] if not g5 else [(20, 30), (30, 40), (40, 50), (50, 60), (60, 70), (70, 80), (80, 90), (65, 75), (45, 55)]
        ps = lambda: Primes(*r.choice(W)); a = bal(p, lambda: p.three(f, lambda s: s.p, ok, order=lambda s: s.n), 'prime')
        b = p.three(ps, lambda s: s.lo in (20, 50, 30) and [n for n in s.left(2, 5) if n not in s.L], order=lambda s: s.lo); z = [good if o else bad for o in p.oks]
        g = lambda s: True; ch = p(bad, lambda s: s.n < 60 and s.n > 9); x = [right(p(z[i]), p.who[i], p.oks[i], 1 - min(i, 1)) for i in range(6)]
        return [a, b, dict(name='Is it right?', chart=chR(ch), finish=x[:2], own=x[2:])], [prob(p(bad)), prob(p(ps))]
    if k == 'square-numbers':
        f = lambda: Sq(R(2, 13)); g = lambda: IsSq(R(2, 13) ** 2 if r.random() < .5 else R(10, 120)); st = lambda t: SqS(R(3, 13), t)
        b = bal(p, lambda: p.three(g, lambda s: s.yes and s.n > 4))
        return [p.three(f, lambda s: s.n == 6, order=lambda s: s.n), b, p.stories('Solve a story', SQS, st)], [prob(p(f)), prob(p(g))]
    if k == 'cube-numbers':
        f = lambda: Cu(R(2, 11)); st = lambda t: CuS(R(2, 11), t); a = p.three(f, lambda s: s.n == 4, order=lambda s: s.n); e1 = prob(p(f)); p.seen = set(); b = p.right(f, lambda s: s.n == 3)
        return [a, b, p.stories('Solve a story', CUS, st, c=lambda s: 2 < s.n < 6)], [e1, prob(p(lambda: IsCu(r.choice([9, 16, 25, 27, 36, 64, 125]))))]
    if k == 'square-and-cube-numbers':
        f = lambda: Sq(R(5, 16)); g = lambda: Cu(R(2, 11)); w = lambda: Two(R(3, 11), R(2, 6), r.choice('+-')) if r.random() < .6 else Two(R(2, 7), R(2, 11), r.choice('+-'), True)
        return [p.three(f, lambda s: s.n == 7, order=lambda s: s.n), p.three(g, lambda s: s.n == 4, order=lambda s: s.n), p.three(w, lambda s: s.o == '+' and not s.c and s.j == 3)], [prob(p(f)), prob(p(w))]
    if k == 'rules-of-divisibility':
        def mk(D): return lambda: (lambda d: Div(R(12, 400 if d in (3, 9) else 990 // d) * d + (R(1, d) if r.random() < .45 else 0), d))(r.choice(D))
        c = lambda D, ch, f=lambda s: True: bal(p, lambda: p.three(mk(D), ch, lambda s: 99 < s.n < 3000 and f(s)))
        return [c([2, 5, 10, 4, 5], lambda s: s.d == 5 and s.yes), c([3, 9], lambda s: s.d == 3 and s.yes and s.s < 28 and s.n < 999), c([6], lambda s: s.yes and s.n < 999, lambda s: s.yes or s.n % 2 == 0 or r.random() < .2)], [prob(p(mk([5, 2]))), prob(p(mk([9]), lambda s: s.n < 999 and s.yes))]
class IsCu(Q):
    title = 'Is it a cube number?'
    def __init__(s, v): s.v = v; s.n = [i for i in range(1, 12) if i ** 3 <= v][-1]; n = s.n; s.yes = n ** 3 == v; s.t = f'Is {v} a cube number?'; s.a = f'Yes. {n} × {n} × {n} = {v}.' if s.yes else f'No. {n} × {n} × {n} = {n ** 3} and {n + 1} × {n + 1} × {n + 1} = {(n + 1) ** 3}.'
    def key(s): return 'iC', s.v
    def sum(s): n = s.n if s.yes else s.n + 1; return [f'{n} × {n} × {n} = ?', str(n ** 3), s.a]
    def how(s): n = s.n if s.yes else s.n + 1; return [f'Try {n - 1}: {n - 1} × {n - 1} × {n - 1} = [[{(n - 1) ** 3}]]', f'Try {n}: {n} × {n} × {n} = [[{n ** 3}]]', f'Is {s.v} a cube number? [[{"Yes" if s.yes else "No"}]]']
    def say(s): return 'I look for a number times itself times itself.', f'[{"Yes" if s.yes else "No"}]. / {s.v} is {"" if s.yes else "not "}a cube number.'
    def cv(s): return ([f'Take {s.v} small cubes.', 'Try to build a big cube.', 'Are any cubes left over?'], ['Write the cube numbers: 1, 8, 27, 64, 125.', f'Look for {s.v}.', 'Is it in the list?'])
    def tools(s): n = s.n if s.yes else s.n + 1; return [TL('volume', l=n, w=n, h=n, unit='cubes', layers=True), TL('barmodel', mode='equal', groups=n, each=n * n, total='?', answer=n ** 3)]
    def figs(s): return lines((f'? × ? × ? = {s.v}', '#111'), z=28, y=74), chips([i ** 3 for i in range(1, 6)], 30, [s.v], 21, per=3)


L_ = ['g4-common-factors', 'g4-common-multiples', 'g4-cube-numbers', 'g4-factors', 'g4-multiples', 'g4-prime-numbers', 'g4-square-numbers', 'g5-common-factors', 'g5-common-multiples', 'g5-factors', 'g5-primes-to-100', 'g5-rules-of-divisibility', 'g5-square-and-cube-numbers']
def lessons(): return {s: out(s, *lesson(s)) for s in L_}
