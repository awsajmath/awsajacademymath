"""Mastery Practice, Grades 4 and 5 (11 lessons): times as many, add or multiply, counting back through zero, a mixed number times a
whole number, order of operations, fractions as division, scaling, mixed fraction problems, pie charts with percents, ratio and fractions.
One class D for all: a function makes a problem from its numbers and gives its words, steps, tools, pictures and usual mistake."""
import math
from math import gcd
from fractions import Fraction as F
from draw import *
from gb_base import *
from fracadd import mixed, S as SM
from percent import bar as pbar

def fx(v): return SM(mixed(F(v).numerator, F(v).denominator))
def it(v, *c): return (*mixed(F(v).numerator, F(v).denominator), *c)
def num(v, c='#111', y=False): v = it(v, c); return (*v, YE, YE, YE) if y else v
def names(d, n=2): x = {2: 'halves', 3: 'thirds', 4: 'fourths', 5: 'fifths', 6: 'sixths', 7: 'sevenths', 8: 'eighths', 9: 'ninths', 10: 'tenths', 12: 'twelfths'}[d]; return x if n != 1 else 'half' if d == 2 else x[:-1]
SG = {'<': '&lt;', '>': '&gt;'}


class D(Q):
    st = None; nums = {}; w = None; c0 = True
    def __init__(s, **k): s.__dict__.update(k); s.t = s.words(0)
    def words(s, c):
        if not s.st: return s.q_
        f = lambda x: re.sub(r'\{([a-z])\}', lambda m: '{' + s.nums[m[1]][0] + ':' + s.nums[m[1]][1] + '}' if c else s.nums[m[1]][1], x)
        q = re.sub(r'\{([a-z])\}', lambda m: s.nums[m[1]][1], s.st[1]); return f(s.st[0]) + ' ' + ('{y:' + q + '}' if c else q)
    def show(s): return s.words(1)
    def key(s): return s.k
    def ok(s): return s.c0
    def sum(s): return [s.b, s.v, s.f]
    def fin(s): return s.f
    def how(s): return s.h
    def solve(s): return s.h2 if 'h2' in s.__dict__ else s.h[:2]
    def say(s): return s.y
    def cv(s): return s.m
    def tools(s): return s.tl
    def figs(s): return s.g
    def pic0(s): return s.p0 if 'p0' in s.__dict__ else ''
    def cards(s): return s.cd
    def wrong(s): return s.w
    def claim(s, v): return s.cl(v)
    def val(s): return s.v

def times(k, one, top_, low, z=17, lab=None):
    """1 part over k parts: the small amount and the big one"""
    w = 196 / max(k, 4); o = tx(12, 14, top_, 15, BL, 'start') + rect(12, 20, w, 26, LB, one if w > 24 else '', '#111', fit(str(one), 17, w - 4)) + tx(12, 74, low, 15, OR, 'start')
    return o + ''.join(rect(12 + i * w, 80, w, 26, LO, (one if lab is None else lab) if w > 24 else '', '#111', fit(str(one), 17, w - 4)) for i in range(k))
NL = lambda a, b, st, j=None: TL('numberline', **{'from': a}, to=b, step=st, labels='all', **({'jumps': j} if j else {}))
EQ = lambda n, each, ans: TL('barmodel', mode='equal', groups=n, each=each, total='?', answer=ans)
PWB = lambda a, b, ans: TL('barmodel', mode='partwhole', parts=[a, b], total='?', answer=ans)
SH = lambda t, n, ans: TL('barmodel', mode='share', total=t, groups=n, each='?', answer=ans)
def sect(L, cx=66, cy=66, r=54, lab=(), z=15):
    """a pie chart: L = (percent, color)"""
    if len(L) == 1: return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{L[0][1]}" stroke="#222" stroke-width="1.6"/>'
    o, a = '', -90
    for i, (p, c) in enumerate(L):
        b = a + p * 3.6; P_ = lambda t, k=r: (cx + k * math.cos(math.radians(t)), cy + k * math.sin(math.radians(t))); (x, y), (u, v) = P_(a), P_(b); m = P_((a + b) / 2, r * .6)
        o += f'<path d="M{cx} {cy}L{x:.1f} {y:.1f}A{r} {r} 0 {int(p > 50)} 1 {u:.1f} {v:.1f}z" fill="{c}" stroke="#222" stroke-width="1.6"/>'
        if i < len(lab) and p > 9: o += tx(round(m[0], 1), round(m[1] + z * .36, 1), lab[i], z)
        a = b
    return o


# ------------------------------------------------------------------ Grade 4: times as many
def tbl(k, b): return ([TL('multchart', hit=[k, b])] if k <= 12 and b <= 12 else [TL('column', op='×', a=b, b=k)])
def Times(k, b, st=None):
    v = k * b; a = N(v); u = unit(a, st[2]) if st else a; e = f'{k} × {b}'
    big, sm = st[3] if st else ('the big number', 'the small number')
    cl = lambda x: f'{k} times as many as {b} is {x}'
    return D(k=('T', b, k), title='Find times as many' if not st else 'Solve a story', st=st, nums={'a': ('b', str(b)), 'k': ('o', f'{k} times')}, q_=f'What number is {k} times as many as {b}?', a=u, v=a, b=f'{e} = ?', f=f'{a} is {k} times as many as {b}.' if not st else f'The answer is {u}.', c0=k != b,
             h=[f'1 part is [[{b}]]', f'Make [[{k}]] equal parts', f'Multiply: {e} = [[{a}]]'] if not st else [f'1 part is [[{b}]]', f'{k} parts: {e} = [[{a}]]', f'Unit: [[{u}]]'], h2=[f'{k} times means × [[{k}]]', f'Multiply: {e} = [[{a}]]'],
             y=(f'“{k} times as many” means {k} equal parts. / 1 part is {b}. / So I multiply.', f'{e} = [{a}].' + (f' / The answer is [{u}].' if st else '')), m=([f'Make 1 bar of {b}.', f'Make {k} bars like that for the big number.', 'Count all the parts.'], [f'Draw 1 part. Write {b} in it.', f'Draw {k} parts under it.', f'Multiply {k} by {b}.']),
             tl=[EQ(k, b, v)] + tbl(k, b), p0=times(k, b, '1 part', f'{k} times'), g=(times(k, b, '1 part', f'{k} times') + tx(110, 125, '= ?', 18), times(k, b, '1 part', f'{k} times') + hl(60, 108, 100, 21) + tx(110, 125, f'{e} = {a}', 17)),
             cd=([('Find 1 part', f'The small number is {{b:{b}}}. This is 1 part.', times(k, b, '1 part', '').split('<text x="12" y="74"')[0]), ('Make the equal parts', f'{{o:{k} times}} means {{o:{k}}} equal parts of {{b:{b}}}.', times(k, b, '1 part', f'{k} times')), ('Multiply', f'{{o:{k}}} × {{b:{b}}} = {{y:{a}}}. ' + (f'The answer is {u}. ' if st else '') + '{g:✓}', lines((e, BL), (u, '#111', 1), z=34, y=56, g=50))], f'Do not add. “{k} times as many” is <b>not</b> “{k} more”.', f'“{k} times as many as {b} is {k} times {b}. That is {a}.”'),
             w=(N(k + b), 'added and did not multiply') if (k + b) % 3 else (N(v - b), f'made {k - 1} equal parts, not {k}'), cl=cl)
TS = [('A pen costs QR {a}. A book costs {k} as much.', 'How much does the book cost?', 'QR', 0), ('Ali has {a} stickers. Reem has {k} as many.', 'How many stickers does Reem have?', 'stickers', 0), ('A small box holds {a} dates. A big box holds {k} as many.', 'How many dates does the big box hold?', 'dates', 0), ('A bush is {a} cm tall. A tree is {k} as tall.', 'How tall is the tree?', 'cm', 0),
      ('Noor reads {a} pages. Hamad reads {k} as many.', 'How many pages does Hamad read?', 'pages', 0), ('A cat weighs {a} kg. A sheep weighs {k} as much.', 'How much does the sheep weigh?', 'kg', 0), ('A van carries {a} people. A bus carries {k} as many.', 'How many people does the bus carry?', 'people', 0)]
TS = [(a, b, c, ('', '')) for a, b, c, _ in TS]
TR = [(3, 7), (2, 6), (12, 30), (15, 60), (8, 25), (3, 6), (7, 12)]        # sensible sizes for the small number
def How(k, b, st=None):
    v = k * b; e = f'{v} ÷ {b}'
    cl = lambda x: f'{v} is {x} times as many as {b}'
    return D(k=('H', b, k), title='Find how many times' if not st else 'Solve a story', st=st, nums={'a': ('b', str(b)), 'b': ('o', str(v))}, q_=f'How many times as many as {b} is {v}?', a=f'{k} times' if st else str(k), v=str(k), b=f'{e} = ?', f=f'{v} is {k} times as many as {b}.' if not st else f'The answer is {k} times.', c0=k != b,
             h=[f'1 part is [[{b}]]', f'How many {b}s are in {v}? {e} = [[{k}]]'] + ([f'Check: {k} × {b} = [[{v}]]', f'Answer: [[{k}]]'] if not st else [f'Answer: [[{k} times]]']), h2=[f'How many {b}s are in {v}? {e} = [[{k}]]', f'Check: {k} × {b} = [[{v}]]'],
             y=(f'1 part is {b}. / I count how many parts make {v}. / So I divide.', f'{e} = [{k}]. / {v} is [{k} times] as many as {b}.'), m=([f'Make 1 bar of {b}.', f'Put bars of {b} in a line until you get to {v}.', 'Count the bars.'], [f'Draw 1 part. Write {b} in it.', f'Draw parts of {b} until you get to {v}.', f'Divide {v} by {b}.']),
             tl=[TL('barmodel', mode='group', total=v, each=b, groups='?', answer=k), TL('multchart', hit=[k, b]) if k < 13 and b < 13 else TL('countingstick', step=b, ask=[k])], p0=rect(12, 14, 196 / max(k, 4), 26, LB, b, '#111', 15) + rect(12, 62, 196 / max(k, 4) * k, 26, LO, v),
             g=(tx(12, 14, '1 part', 15, BL, 'start') + rect(12, 20, 196 / max(k, 4), 26, LB, b, '#111', 15) + rect(12, 80, 196 / max(k, 4) * k, 26, LO, v) + tx(110, 125, '? parts', 17), times(k, b, '1 part', f'{v} in all') + hl(60, 108, 100, 21) + tx(110, 125, f'{k} times', 17)),
             cd=([('Find 1 part', f'The small number is {{b:{b}}}. This is 1 part.', rect(12, 40, 196 / max(k, 4), 34, LB, b, '#111', 17) + tx(12, 34, '1 part', 16, BL, 'start')), ('Count the parts', f'How many parts of {{b:{b}}} make {{o:{v}}}? There are {{o:{k}}}.', times(k, b, '1 part', f'{v} in all')), ('Divide', f'{{o:{v}}} ÷ {{b:{b}}} = {{y:{k}}}. So {v} is {{y:{k} times}} as many. {{g:✓}}', lines((e, BL), (f'{k} times', '#111', 1), z=34, y=56, g=50))], f'Do not subtract. {v} {M} {b} = {v - b} tells how many <b>more</b>.', f'“{v} divided by {b} is {k}. {v} is {k} times as many as {b}.”'),
             w=(str(v - b), 'subtracted and did not divide') if (k + b) % 3 else (str(k + 1), f'counted 1 part too many'), cl=cl)
HS = [('Huda has {a} beads. Sara has {b} beads.', 'How many times as many beads does Sara have?'), ('A pen costs QR {a}. A bag costs QR {b}.', 'How many times as much does the bag cost?'), ('A plant is {a} cm tall. A door is {b} cm tall.', 'How many times as tall is the door?'), ('Ali scores {a} points. Yusuf scores {b} points.', 'How many times as many points does Yusuf score?'),
      ('A cup holds {a} spoons of water. A jug holds {b} spoons.', 'How many times as much does the jug hold?'), ('A stick is {a} cm long. A rope is {b} cm long.', 'How many times as long is the rope?'), ('Room A has {a} chairs. Room B has {b} chairs.', 'How many times as many chairs does Room B have?')]
HR = [((3, 12), (3, 10)), ((3, 9), (5, 11)), ((20, 25), (8, 10)), ((4, 12), (3, 9)), ((8, 12), (5, 9)), ((6, 12), (6, 12)), ((4, 9), (3, 8))]


# ------------------------------------------------------------------ Grade 4: count back through zero
def nn(v): return N(v).replace('-', M)
def Next(s_, n):
    """n on this side of 0 (n numbers, the last one is 0 or near it), then the next 3"""
    A = [s_ * i for i in range(n - 1, -1, -1)]; B = [-s_, -2 * s_, -3 * s_]; a = lst(map(nn, B)); L = A + B; line = lst(A)
    return D(k=('N', s_, n), title='Count back past 0', q_=f'Count back in {s_}s. Write the next 3 numbers: {line}.', a=a, v=a, b=f'Count back in {s_}s from 0', f=f'The next 3 numbers are {a}.',
             h=[f'Each number is [[{s_}]] less', f'0 {M} {s_} = [[{nn(-s_)}]]', f'Go on: [[{a}]]'], y=(f'I count back in {s_}s. / After 0 the numbers are negative.', f'The next numbers are [{a}].'), m=([f'Make a number line from {nn(L[-1])} to {L[0]}.', f'Jump back {s_} each time.', 'Read the numbers after 0.'], ['Draw a line. Put 0 in the middle.', f'Mark {s_}, {2 * s_}, {3 * s_} on the right.', f'Mark {nn(-s_)}, {nn(-2 * s_)}, {nn(-3 * s_)} on the left.']),
             tl=[NL(L[-1], L[0], s_, [[v, v - s_, f'{M}{s_}'] for v in (0, -s_, -2 * s_)]), TL('countingstick', step=s_, **{'from': L[-1]}, ask=[0])], p0=hops(L[::-1], only=True, y=62, show=A, every=1), g=(hops(L[::-1], only=True, y=74, show=A, ends=(0,)), hops(L[::-1], only=True, y=74, ends=(L[-1], L[-2], L[-3]))),
             cd=([('Find the step', f'{{b:{A[0]}}}, {{b:{A[1]}}}: each number is {{o:{s_}}} less.', hops(L[::-1], only=True, y=74, show=A[:2])), ('Go to 0 and past it', f'After 0 comes {{y:{nn(-s_)}}}. The minus sign {{o:{M}}} means less than 0.', hops(L[::-1], only=True, y=74, show=[0, -s_], ends=(-s_,))), ('Keep the same step', f'0, {{y:{a}}}. The numbers go on to the left. {{g:✓}}', hops(L[::-1], only=True, y=74, ends=(L[-1], L[-2], L[-3])))], f'After 0 do not write {s_} again. Write <b>{nn(-s_)}</b>.', f'“I count back in {s_}s. After 0 comes negative {s_}, then negative {2 * s_}.”'),
             w=(lst([s_, 2 * s_, 3 * s_]), 'forgot the minus sign') if s_ % 2 else (lst(map(nn, (-1, -2, -3))), f'counted back in 1s after 0, not in {s_}s'), cl=lambda x: f'the next 3 numbers after {line} are {x}')
def Miss(s_, i, up_):
    L = [s_ * k for k in (2, 1, 0, -1, -2)]; L = L[::-1] if up_ else L; v = L[i]; T_ = [nn(x) if j != i else '?' for j, x in enumerate(L)]; a = nn(v); p = L[i - 1]; o = '+' if up_ else M; w_ = 'more' if up_ else 'less'; R = sorted(L)
    known = [x for x in L if x != v]
    return D(k=('I', s_, i, up_), title='Find the missing number', q_=f'Find the missing number: {lst(T_)}.', a=a, v=a, b=f'{nn(p)} {o} {s_} = ?', f=f'The missing number is {a}.', c0=i > 1,
             h=[f'Each number is [[{s_}]] {w_}', f'Look before it: [[{nn(p)}]]', f'Next: {nn(p)} {o} {s_} = [[{a}]]'], y=(f'Each number is {s_} {w_}. / I look at the number before it.', f'The missing number is [{a}].'), m=([f'Make a number line from {nn(R[0])} to {R[-1]}.', 'Put the numbers on it.', 'Find the empty place.'], ['Draw a line. Put 0 in the middle.', f'Mark a jump of {s_} each time.', 'Write the missing number.']),
             tl=[NL(R[0], R[-1], s_, [[p, v, o + str(s_)]]), TL('countingstick', step=s_, **{'from': R[0]}, ask=[R.index(v)])], p0=hops(R, only=True, y=62, show=known), g=(hops(R, only=True, y=74, show=known), hops(R, only=True, y=74, ends=(v,))),
             cd=([('Find the step', f'{{b:{nn(L[0])}}} to {{b:{nn(L[1])}}} is a jump of {{o:{s_}}}. Each number is {{o:{s_}}} {w_}.', hops(R, only=True, y=74, show=L[:2])), ('Look before the gap', f'The number before the gap is {{b:{nn(p)}}}.', hops(R, only=True, y=74, show=known, ends=(p,))), ('Make 1 more jump', f'{{b:{nn(p)}}} {o} {{o:{s_}}} = {{y:{a}}}. {{g:✓}}', hops(R, only=True, y=74, ends=(v,)))], 'Do not jump over <b>0</b>. It is a number in the count too.' if v == 0 else 'Look at the sign. Numbers less than 0 need a <b>minus sign</b>.', f'“Each number is {s_} {w_}. The missing number is {"negative " + str(-v) if v < 0 else v}.”'),
             w=(None, ''), cl=None)


# ------------------------------------------------------------------ Grade 4: a mixed number times a whole number
def Mix(w, n, d, k, st=None):
    f = F(n, d); v = (w + f) * k; e = f'{w} {n}/{d}'; t = f * k; a = fx(v); u = f'{a} {st[2]}' if st else a; im = f'{n * k}/{d}'; big = t >= 1; W = w * k; tm = fx(t); x = [num(w + f, BL), '×', num(k, OR)]
    def rows(z, two): return eq(26, [num(w, BL), '×', num(k, OR), '=', num(W) if two else '?'], 24) + eq(70, [num(f, BL), '×', num(k, OR), '=', (0, n * k, d, '#111')] + (['=', num(t)] if big and two else []) if two else [num(f, BL), '×', num(k, OR), '=', '?'], 23) + (hl(60, 96, 100, 34) + eq(113, [num(W), '+', num(t), '=', num(v)], 17) if two else '')
    return D(k=('M', w, n, d) if not st else ('MS', w, n, d), title=('Make the extra wholes' if big else 'Multiply both parts') if not st else 'Solve a story', st=st, nums={'a': ('b', e), 'k': ('o', str(k))}, q_=f'Find {e} × {k}.', a=u, v=a, b=f'{e} × {k} = ?', f=f'{e} × {k} = {a}.' if not st else f'The answer is {u}.', big=big, c0=gcd(n, d) == 1 and t.denominator == d and W < 25,
             h=[f'Wholes: {w} × {k} = [[{W}]]'] + ([f'Fractions: {n}/{d} × {k} = [[{im}]]'] + ([f'Make wholes: {im} = [[{tm}]]'] if big else []) if not st else [f'Fractions: {n}/{d} × {k} = [[{tm}]]']) + [f'Add: {W} + {tm} = [[{u}]]'], h2=[f'Multiply: {W} and [[{im}]]', f'Add: {e} × {k} = [[{a}]]'],
             y=('I multiply the wholes. / I multiply the fraction. / Then I add.', f'{e} × {k} = [{a}].' + (f' / The answer is [{u}].' if st else '')), m=([f'Make {e} with fraction tiles.', f'Make {k} groups like that.', 'Put the wholes together. Then put the parts together.'], [f'Draw {k} groups of {e}.', f'Count the wholes: {W}.', f'Count the {names(d)}: {n * k}.']),
             tl=[EQ(k, e, a), PWB(W, im, a)] if k < 6 else [PWB(W, im, a), EQ(k, e, a)], p0=eq(50, x, 38), g=(rows(0, 0), rows(0, 1)),
             cd=([('First the wholes', f'{{b:{w}}} × {{o:{k}}} = {W}.', eq(66, [num(w, BL), '×', num(k, OR), '=', num(W)], 36)), ('Then the fraction', f'{{b:{n}/{d}}} × {{o:{k}}} = {im}. ' + (f'This is {tm}.' if big else ''), eq(66, [num(f, BL), '×', num(k, OR), '=', (0, n * k, d)] + (['=', num(t)] if big else []), 30)), ('Add the 2 parts', f'{W} + {tm} = {{y:{u}}}. {{g:✓}}', eq(66, [num(W), '+', num(t), '=', num(v, y=True)], 30))], f'Multiply the fraction by {k} too. Do not only multiply the <b>{w}</b>.' if not big else f'{im} is more than 1. Make the <b>wholes</b> and add them.', f'“{w} times {k} is {W}. {n} {names(d, n)} times {k} is {n * k} {names(d)}. I put them together.”'),
             w=(f'{W} {n}/{d}', f'did not multiply the fraction') if (n + k + w) % 2 or not big else (f'{W} {fx(t - int(t))}', 'left out the extra wholes'), cl=lambda z: f'{e} × {k} = {z}')
MS4 = [('A ribbon is {a} m long. Aisha needs {k} ribbons.', 'How many meters does Aisha need?', 'm'), ('A cake needs {a} cups of milk. Ali makes {k} cakes.', 'How much does Ali need?', 'cups'), ('A box weighs {a} kg. A van has {k} boxes.', 'How heavy is the load?', 'kg'), ('A cook uses {a} cups of rice each day. The cook works for {k} days.', 'How many cups does the cook use?', 'cups'),
       ('Omar runs {a} km each day. Omar runs for {k} days.', 'How far does Omar run?', 'km'), ('A tank gets {a} L of water each minute. The water runs for {k} minutes.', 'How much does the tank get?', 'L'), ('A shelf is {a} m long. A school puts {k} shelves in a line.', 'How long is the line?', 'm')]


# ------------------------------------------------------------------ Grade 5: add or multiply
def Both(b, k):
    v = b * k; d = v - b; a = f'{d}, {k}'; pic = lambda two: lines((f'{b} + {d if two else "?"} = {v}', BL, two), (f'{b} × {k if two else "?"} = {v}', OR, two), z=30, y=54, g=52)
    return D(k=('B', b), title='Add or multiply to get there', q_=f'{b} + ? = {v} and {b} × ? = {v}. Find the 2 missing numbers.', a=a, v=a, b=f'{b} + ? = {v} and {b} × ? = {v}', f=f'The 2 missing numbers are {a}.', c0=d != k,
             h=[f'Add: {v} {M} {b} = [[{d}]]', f'Multiply: {v} ÷ {b} = [[{k}]]', f'Both: [[{a}]]'], y=('For + I find how much more. / For × I find how many times.', f'{b} plus [{d}] is {v}. / {b} times [{k}] is {v}.'), m=([f'Make a bar of {b} and a bar of {v}.', 'How much longer is the big bar?', f'How many bars of {b} fit in {v}?'], [f'Draw a number line from 0 to {v}.', f'Draw 1 jump from {b} to {v}.', f'Then draw jumps of {b} from 0 to {v}.']),
             tl=[TL('partwhole', whole=v, parts=[b, '?'], answer=d), TL('barmodel', mode='group', total=v, each=b, groups='?', answer=k)], p0=pic(0), g=(pic(0), pic(1)),
             cd=([('Find how much more', f'{{o:{v}}} {M} {{b:{b}}} = {{y:{d}}}. So {b} + {{y:{d}}} = {v}.', rect(12, 30, 196 / k, 30, LB, b, '#111', 16) + rect(12 + 196 / k, 30, 196 - 196 / k, 30, YE, f'+ {d}') + rect(12, 76, 196, 30, LO, v)), ('Find how many times', f'{{o:{v}}} ÷ {{b:{b}}} = {{y:{k}}}. So {b} × {{y:{k}}} = {v}.', ''.join(rect(12 + i * 196 / k, 30, 196 / k, 30, LB, b, '#111', 16) for i in range(k)) + rect(12, 76, 196, 30, LO, v)), ('Write both', f'Add {{y:{d}}}, or multiply by {{y:{k}}}. The end number is the same. {{g:✓}}', pic(1))], f'The 2 numbers are not the same. “{d} more” is not “{d} times”.', f'“{b} plus {d} is {v}. {b} times {k} is {v}.”'))
def Pat(o, x, s_):
    L = [x]
    for _ in range(4): L.append(L[-1] * s_ if o == '×' else L[-1] + s_)
    v = L[-1]; p = L[3]; a = N(v); T_ = lst(map(N, L[:4])); w_ = f'multiply by {s_}' if o == '×' else f'add {s_}'; d = L[1] - L[0]
    pic = lambda two, op=1: chips([N(q) for q in L[:4]] + [a if two else '?'], y=52, z=17, lit=(a,) if two else ('?',), gap=6) + (tx(110, 36, f'{o} {s_} each time', 18, OR) if op else '')
    return D(k=('P', o, s_, x), o=o, title='Find the next number', q_=f'Find the next number: {T_}.', a=a, v=a, b=f'{N(p)} {o} {s_} = ?', f=f'The next number is {a}.', c0=v < 2000 and (o == '+' or x > 1) and p != v,
             h=[f'Try +: is it + {d} each time? [[{"Yes" if o == "+" else "No"}]]', f'The rule is [[{o} {s_}]]', f'Next: {N(p)} {o} {s_} = [[{a}]]'], y=('I look at 3 numbers, not only 2. / I see if the rule is add or multiply.', f'The rule is [{w_}]. / The next number is [{a}].'), m=(['Write the numbers on cards.', 'Write the jump between each 2 cards.', 'Use the same rule 1 more time.'], ['Write the numbers in a line.', 'Write what happens from each number to the next.', 'Use the same rule 1 more time.']),
             tl=[TL('ruletable', rule=f'{o} {s_}', inputs=L[:4], outputs=L[1:4] + ['?']), TL('functionmachine', input=p, rules=[f'{o} {s_}'], output='?', answer=v)], p0=pic(0, 0), g=(pic(0, 0), pic(1)),
             cd=([('Look at the first 2', f'{{b:{L[0]}}} to {{b:{L[1]}}}: this can be + {d}' + (f' or × {L[1] // L[0]}.' if L[1] % L[0] == 0 else '.'), chips(L[:2], y=48, z=26, gap=40) + tx(110, 74, '?', 22, OR)), ('Check with the third', f'{{b:{N(L[1])}}} to {{b:{N(L[2])}}} is {{o:{o} {s_}}}. ' + (f'It is not + {d}. So the rule is {{o:{o} {s_}}}.' if o == '×' else f'The rule is {{o:{o} {s_}}}.'), chips([N(q) for q in L[:3]], y=54, z=22, gap=14) + tx(110, 36, f'{o} {s_}', 22, OR)), ('Use the rule again', f'{N(p)} {{o:{o} {s_}}} = {{y:{a}}}. {{g:✓}}', pic(1))], 'Do not look at only 2 numbers. Check the rule with the <b>third</b> number.', f'“The rule is {w_}. The next number is {a}.”'))
def Way(m, b, k, st):
    v = b * k; d = v - b; mul = m == 'x'; a = f'{k} times' if mul else unit(N(d), st[2]); x = k if mul else d; e = f'{v} ÷ {b}' if mul else f'{v} {M} {b}'; w = 196 / k
    top_ = tx(12, 18, 'start', 15, BL, 'start') + rect(12, 24, w, 28, LB, b, '#111', fit(str(b), 17, w - 3)); P0 = top_ + rect(12, 74, 196, 28, LO, v)
    P1 = tx(12, 18, 'start', 15, BL, 'start') + rect(12, 24, w, 28, LB, b, '#111', fit(str(b), 17, w - 3)) + (''.join(rect(12 + i * w, 74, w, 28, LO, b, '#111', fit(str(b), 17, w - 3)) for i in range(k)) if mul else rect(12, 74, w, 28, LB, b, '#111', fit(str(b), 17, w - 3)) + rect(12 + w, 74, 196 - w, 28, LO, f'+ {d}')) + hl(50, 106, 120, 22) + tx(110, 123, a, 18)
    return D(k=('W', b, k), title='Choose add or multiply', st=st, nums={'a': ('b', str(b)), 'b': ('o', str(v))}, a=a, v=str(x), b=f'{e} = ?', f=f'The answer is {a}.', c0=d != k,
             h=['Does it ask “how many times”? [[' + ('Yes' if mul else 'No') + ']]', ('Divide' if mul else 'Subtract') + f': {e} = [[{x}]]', f'Answer: [[{a}]]'], y=('“How many times” means multiply. / “How much more” means add.', f'The answer is [{a}].'), m=([f'Make a bar of {b} and a bar of {v}.', 'Put them side by side.', f'How many bars of {b} fit in {v}?' if mul else 'How much longer is the big bar?'], [f'Draw a bar for {b}. Draw a bar for {v}.', 'Read the question again.', f'Count the parts of {b}.' if mul else 'Shade the part that is more.']),
             tl=[TL('barmodel', mode='group', total=v, each=b, groups='?', answer=k)] + ([TL('multchart', hit=[k, b])] if b < 13 else [TL('countingstick', step=b, ask=[k])]) if mul else [TL('partwhole', whole=v, parts=[b, '?'], answer=d), TL('column', op='-', a=v, b=b)], p0=P0, g=(P0 + tx(110, 123, '? times' if mul else '? more', 18), P1),
             cd=([('Read the question', 'It asks “how many {o:times}”. So we use ×.' if mul else 'It asks how many {o:more}. So we find how much more.', P0), ('Work it out', f'{{b:{b}}} × ? = {{o:{v}}}. {v} ÷ {b} = {{y:{x}}}.' if mul else f'{{b:{b}}} + ? = {{o:{v}}}. {v} {M} {b} = {{y:{x}}}.', P1.split('<rect x="50"')[0]), ('Write the answer', f'The answer is {{y:{a}}}. {{g:✓}}', lines((e, BL), (a, '#111', 1), z=32, y=56, g=50))], f'{v} is {d} <b>more</b> than {b}, but {k} <b>times</b> the size of {b}. Read the question.', f'“It asks how many times. {v} divided by {b} is {k}.”'))
WS = [('x', 'A plant was {a} cm tall. Now it is {b} cm tall.', 'How many times as tall is it now?', 'cm', (6, 15)), ('+', 'Ali had {a} stamps. Now Ali has {b} stamps.', 'How many more stamps does Ali have now?', 'stamps', (12, 25)), ('x', 'A club had {a} members. Now it has {b} members.', 'How many times as many members does it have now?', '', (8, 20)), ('+', 'A tree was {a} m tall. Now it is {b} m tall.', 'How much taller is the tree now?', 'm', (2, 5)),
      ('x', 'A bag costs QR {a}. A bike costs QR {b}.', 'How many times as much does the bike cost?', '', (40, 60)), ('+', 'A bus had {a} people. Now it has {b} people.', 'How many more people does the bus have now?', 'people', (6, 12)), ('x', 'Noor swims {a} laps on Sunday. Noor swims {b} laps on Monday.', 'How many times as many laps does Noor swim on Monday?', '', (3, 6))]


# ------------------------------------------------------------------ Grade 5: order of operations
def Ord(m, x, y, z):
    """b: x × (y + z); s: x − y × z; d: x + y ÷ z; e: (x − y) ÷ z"""
    f1, i1, s2, v = {'b': (f'{y} + {z}', y + z, f'{x} × {y + z}', x * (y + z)), 's': (f'{y} × {z}', y * z, f'{x} {M} {y * z}', x - y * z), 'd': (f'{y} ÷ {z}', y // z, f'{x} + {y // z}', x + y // z), 'e': (f'{x} {M} {y}', x - y, f'{x - y} ÷ {z}', (x - y) // z)}[m]
    e = {'b': f'{x} × ({y} + {z})', 's': f'{x} {M} {y} × {z}', 'd': f'{x} + {y} ÷ {z}', 'e': f'({x} {M} {y}) ÷ {z}'}[m]; a = N(v); br = m in 'be'; why = 'the part in the brackets' if br else 'the ' + ('×' if m == 's' else '÷')
    bad = {'b': (x * y + z, f'did not multiply the {z}'), 's': ((x - y) * z, 'did the − first'), 'd': (F(x + y, z), 'did the + first'), 'e': (F(x) - F(y, z), 'did the ÷ first')}[m]
    if m == 'e': tl = [SH(x - y, z, v), TL('column', op='÷', a=x - y, b=z, layout='short')]
    elif m == 'b': tl = [EQ(x, y + z, v), TL('column', op='×', a=y + z, b=x)]
    elif m == 's': tl = [TL('partwhole', whole=x, parts=[y * z, '?'], answer=v), TL('column', op='-', a=x, b=y * z)]
    else: tl = [TL('column', op='+', a=x, b=y // z), PWB(x, y // z, v)]
    k = fit(e, 32, 204); c = k * .56; pre = e.index(f1); X0 = 110 - len(e) * c / 2; hx = X0 + (pre - .4) * c
    pic = lambda two: (hl(hx, 10, (len(f1) + .8) * c, k * 1.3) if two < 3 else '') + tx(110, round(10 + k * .97, 1), e, k) + (tx(110, 80, f'{s2}' if two else 'What is first?', 24, BL if two else '#111')) + (hl(72, 94, 76, 34) + tx(110, 120, a, 26) if two > 1 else '')
    return D(k=('O', m, x, y), m_=m, title='Do the brackets first' if br else 'Do × and ÷ first', q_=f'{e} =', a=a, v=a, b=f'{s2} = ?', f=f'{e} = {a}.', c0=v > 5 and i1 > 1 and (m != 'd' or y % z == 0) and (m != 'e' or (x - y) % z == 0) and v == int(v) and len({x, y, z}) == 3,
             h=[f'First: {f1} = [[{i1}]]', f'Then: {s2} = [[{a}]]'], h2=[f'First: {f1} = [[{i1}]]', f'Then: {s2} = [[{a}]]'], y=(f'I look for the first step. / I do {why} first.', f'First I get [{i1}]. / The answer is [{a}].'), m=([f'Write {e} on a strip of paper.', f'Cover all but {f1}. Work it out.', 'Put the answer in its place. Then do the last step.'], [f'Draw a line under {f1}.', f'Write {i1} under it.', f'Write the new sum: {s2}.']),
             tl=tl, p0=lines((e, '#111'), z=34, y=62), g=(pic(0), pic(2)),
             cd=([('Find the first step', (f'There are {{o:brackets}}. Do {{y:{f1}}} first.' if br else f'There are no brackets. Do {{o:× and ÷}} before + and {M}. Do {{y:{f1}}} first.'), pic(0).split('<text x="110" y="80"')[0]), ('Work it out', f'{{y:{f1}}} = {{b:{i1}}}. Now the sum is {s2}.', pic(1)), ('Do the last step', f'{s2} = {{y:{a}}}. {{g:✓}}', pic(2))], 'Do not just go from left to right. Do the <b>brackets</b> first.' if br else f'Do not just go from left to right. Do <b>× and ÷</b> before + and {M}.', f'“First I do {why}. I get {i1}. Then I do {s2.replace(M, "minus").replace("×", "times").replace("÷", "divided by").replace("+", "plus")}.”'),
             w=(N(int(bad[0])) if F(bad[0]).denominator == 1 and bad[0] > 0 else '', bad[1]), cl=lambda z_: f'{e} = {z_}')
def Two(m, x, y, z, st):
    """m: x × y − z, x × y + z, (x − y) ÷ z, x ÷ y × z"""
    i1, e1, op2, v = {'-': (x * y, f'{x} × {y}', M, x * y - z), '+': (x * y, f'{x} × {y}', '+', x * y + z), '/': (x - y, f'{N(x)} {M} {y}', '÷', (x - y) // z), '*': (x // y, f'{x} ÷ {y}', '×', x // y * z)}[m]
    e2 = f'{N(i1)} {op2} {z}'; a = unit(N(v), st[2]); pic = lambda two: lines((f'{e1} = {N(i1) if two else "?"}', BL), (f'{e2} = {N(v)}' if two > 1 else 'then?' , OR), z=27, y=40, g=38) + (hl(50, 98, 120, 28) + tx(110, 119, a, fit(a, 22, 112)) if two > 1 else '')
    tl = {'-': [TL('column', op='-', a=i1, b=z), TL('partwhole', whole=i1, parts=[z, '?'], answer=v)], '+': [TL('column', op='+', a=i1, b=z), PWB(i1, z, v)], '/': [TL('column', op='÷', a=i1, b=z, layout='short' if z < 13 else 'long'), SH(i1, z, v)], '*': [TL('column', op='×', a=i1, b=z), EQ(z, i1, v)]}[m]
    A = {M: 'Subtract', '+': 'Add', '×': 'Multiply', '÷': 'Divide'}; o1 = '×' if m in '-+' else M if m == '/' else '÷'
    return D(k=('2', x, y, z), title='Solve a 2-step story', st=st, nums={'a': ('b', N(x)), 'b': ('o', str(y)), 'c': ('r', str(z))}, a=a, v=N(v), b=f'{e2} = ?', f=f'The answer is {a}.', c0=v > 9 and (m != '/' or (x - y) % z == 0) and (m != '*' or x % y == 0) and len({x, y, z}) == 3,
             h=[f'{A[o1]}: {e1} = [[{N(i1)}]]', f'{A[op2]}: {e2} = [[{N(v)}]]', f'Unit: [[{a}]]'], y=(f'There are 2 steps. / First I {A[o1].lower()}. / Then I {A[op2].lower()}.', f'{e2} = [{N(v)}]. / The answer is [{a}].'), m=(['Read the story. Act it out.', f'First: {e1}.', f'Then: {op2} {z}.'], ['Draw a bar for the first step.', f'Work out {e1}.', f'Then {A[op2].lower()}: {e2}.']),
             tl=tl, p0=lines((st[4], BL), (st[5], OR), z=20, y=42, g=36), g=(pic(0), pic(2)),
             cd=([('Find the first step', f'{{b:{N(x)}}} {o1} {{o:{y}}} = {N(i1)}. This is {st[4]}.', lines((e1, BL), (f'= {N(i1)}', '#111'), z=32, y=56, g=48)), ('Do the next step', f'{N(i1)} {op2} {{r:{z}}} = {{y:{N(v)}}}.', lines((f'{N(i1)} {op2} {z}', OR), (f'= {N(v)}', '#111', 1), z=32, y=56, g=48)), ('Read the question again', f'It asks for {st[5]}. The answer is {{y:{a}}}. {{g:✓}}', lines((a, '#111', 1), z=32, y=80))], f'Do not stop at {N(i1)}. The question asks for <b>{st[5]}</b>.', f'“First I {A[o1].lower()}. I get {N(i1)}. Then I {A[op2].lower()}. The answer is {a}.”'))
S2 = [('-', 'A school buys {a} boxes of {b} pens. It uses {c} pens.', 'How many pens are left?', 'pens', 'all the pens', 'the pens that are left', (12, 30), (15, 36), (100, 170)), ('+', 'A hall has {a} rows of {b} seats. It gets {c} more seats.', 'How many seats are there now?', 'seats', 'the first seats', 'all the seats', (12, 28), (14, 32), (24, 90)), ('/', 'A farm has {a} eggs. {b} eggs break. The rest go in boxes of {c}.', 'How many boxes does the farm fill?', 'boxes', 'the good eggs', 'the full boxes', (300, 700), (11, 40), (6, 12)),
      ('*', '{b} shirts cost QR {a}. All the shirts cost the same.', 'How much do they pay for {c} shirts?', 'QR', 'the cost of 1 shirt', 'the total cost', (90, 360), (3, 6), (7, 9)), ('-', 'A shop has {a} trays of {b} buns. It sells {c} buns.', 'How many buns are left?', 'buns', 'all the buns', 'the buns that are left', (11, 24), (12, 24), (60, 120)), ('/', 'Mariam saves QR {a}. Mariam spends QR {b}. The rest is shared by {c} children.', 'How much does each child get?', 'QR', 'the money that is left', 'the money for 1 child', (200, 600), (25, 90), (3, 8)),
      ('+', 'A club sells {a} tickets for QR {b} each. A family gives QR {c} more.', 'How much does the club have?', 'QR', 'the money from tickets', 'all the money', (24, 60), (15, 35), (150, 500))]


# ------------------------------------------------------------------ Grade 5: a fraction is a division
def FD(a_, b_, st=None):
    v = F(a_, b_); a = fx(v); w = a_ // b_; r = a_ - w * b_; big = a_ > b_; im = f'{a_}/{b_}'; u = f'{a} {st[2]}' if st else a; e = f'{a_} ÷ {b_}'
    W = -(-a_ // b_); G = lambda col: wholes(40, 40, b_, [B5] * a_ if col else [], W) if W < 7 else ''
    if big: g0, g1 = (eq(52, [num(a_, BL), '÷', num(b_, OR), '=', '?'], 40), wholes(14, 34, b_, [B5] * a_, W) + eq(90, [(0, a_, b_, BL), '=', num(v, y=True)], 30))
    else: g0, g1 = (wholes(20, 34, 1, [B5] * a_, a_) + tx(110, 96, f'share by {b_}', 22, OR), wholes(8, 30, b_, sum([[OR] + ['#fff'] * (b_ - 1) for _ in range(a_)], []), a_) + tx(110, 62, '1 part from each', 17, OR) + parts(30, 74, 160, 30, b_, [O5] * a_) + tx(110, 125, f'{im} of 1 whole', 17))
    return D(k=('FD', a_, b_, bool(st)) if st else ('FD', a_, b_), title=('Write a mixed number' if big else 'Write a division as a fraction') if not st else 'Share equally', st=st, nums={'a': ('b', str(a_)), 'b': ('o', str(b_))}, q_=f'{e} =', a=u, v=a, b=f'{e} = ?', f=f'{e} = {a}.' if not st else f'The answer is {u}.', big=big, c0=gcd(a_, b_) == 1 and a_ > 1,
             h=([f'Write the fraction: {e} = [[{im}]]', f'Wholes: {a_} ÷ {b_} = [[{w}]], {r} left', f'{"Unit" if st else "Answer"}: [[{u}]]'] if big else [f'Share: [[{a_}]] goes on top', f'Parts: [[{b_}]] goes under it', f'{"Unit" if st else "Answer"}: [[{u}]]']), h2=[f'Write the fraction: [[{im}]]'] + ([f'Make wholes: [[{a}]]'] if big else [f'Is it less than 1? [[Yes]]']),
             y=(f'The number I share goes on top. / The number of groups goes under it.', f'{e} = [{a}].' + (f' / The answer is [{u}].' if st else '')), m=([f'Take {a_} strips.', f'Fold each strip into {b_} equal parts.', f'Give 1 part of each strip to each group.'], [f'Draw {a_} bars.', f'Cut each bar into {b_} equal parts.', 'Color 1 part of each bar. Count them.']),
             tl=[TL('mixedfrac', num=a_, den=b_), PWB(w, f'{r}/{b_}', a)] if big else [TL('fractionbar', den=b_, shaded=a_), TL('fractionstrips', dens=[1, b_], shade={str(b_): a_})], p0=eq(50, [num(a_, BL), '÷', num(b_, OR)], 38), g=(g0, g1),
             cd=([('Write the fraction', f'{{b:{a_}}} ÷ {{o:{b_}}} = {{b:{a_}}} over {{o:{b_}}}. The {{b:{a_}}} goes on top.', eq(66, [num(a_, BL), '÷', num(b_, OR), '=', (0, a_, b_, BL)], 34)), (('Make the wholes', f'{b_}/{b_} is 1 whole. {a_} ÷ {b_} = {w} wholes and {r} left.' if w > 1 else f'{b_}/{b_} is 1 whole. {a_} ÷ {b_} = 1 whole and {r} left.', wholes(44, 40, b_, [B5] * (a_ - r) + [O5] * r, W)) if big else ('See the shares', f'Cut each whole into {{o:{b_}}} parts. Each group gets 1 part from each whole.', g1.split('<rect x="30')[0])),
                  ('Write the mixed number' if big else 'Count the parts', f'{im} = {{y:{u}}}. {{g:✓}}' if big else f'Each group gets {a_} parts. The answer is {{y:{u}}}. {{g:✓}}', eq(66, [(0, a_, b_), '=', num(v, y=True)], 36) if big else parts(10, 48, 200, 40, b_, [O5] * a_))], f'The number you share goes on <b>top</b>. {e} is not {b_}/{a_}.', f'“{a_} divided by {b_} is {a_} over {b_}.' + (f' That is {w} and {r} {names(b_, r)}.”' if big else f' Each group gets {a_} {names(b_)}.”')),
             w=(fx(F(b_, a_)), 'put the numbers the wrong way around') if not big or a_ % 2 else (f'{w} {r}/10' if b_ != 10 else f'{w} {r}/{a_}', f'put the wrong number under the {r}'), cl=lambda z: f'{e} = {z}')
FS = [('{b} friends share {a} L of juice equally.', 'How much does each friend get?', 'L', 0), ('A baker cuts {a} m of ribbon into {b} equal pieces.', 'How long is each piece?', 'm', 0), ('{b} bags hold {a} kg of rice. Each bag holds the same.', 'How much does each bag hold?', 'kg', 1), ('A team of {b} shares a run of {a} km equally.', 'How far does each runner run?', 'km', 1), ('{b} cakes need {a} cups of milk. Each cake needs the same.', 'How many cups does each cake need?', 'cups', 0),
      ('A farmer puts {a} L of water in {b} equal tanks.', 'How much does each tank get?', 'L', 1), ('{b} students share {a} kg of clay equally.', 'How much does each student get?', 'kg', 0)]


# ------------------------------------------------------------------ Grade 5: scaling
def sbar(p, q, n, two=1, y=20, h=26):
    """n in q parts, over p parts of the same size"""
    w = 200 / max(p, q); return tx(10, y - 5, f'{n}', 15, BL, 'start') + ''.join(rect(10 + i * w, y, w, h, LB) for i in range(q)) + (tx(10, y + h + 21, f'{p}/{q} of {n}', 15, OR, 'start') + ''.join(rect(10 + i * w, y + h + 26, w, h, LO) for i in range(p)) if two else '')
def Big(p, q, n, r=None):
    """p/q × n beside n, or beside r × n"""
    f = F(p, q); v = f * n; e = f'{p}/{q} × {n}'; g = F(r[0], r[1]) if r else F(1); e2 = f'{r[0]}/{r[1]} × {n}' if r else str(n); hi = f > g; a = e if hi else e2; W = lambda z: 'less' if z < 1 else 'more'; lo_ = e2 if hi else e
    t2 = lambda two: sbar(p, q, n, two)
    best = (p, q) if hi else (r or (1, 1)); V = max(f, g) * n
    tl = [EQ(p, F(n, q).numerator, int(v)), TL('fracamount', total=n, num=p, den=q, answer=int(v))] if p < q else [EQ(p, n // q, int(v)), TL('countingstick', step=n // q, ask=[p])]
    return D(k=('G', p, q, n) if not r else ('G', p, q, r), title='Compare with 1', q_=f'Which is greater: {e} or {e2}?', a=a, v=str(int(v)), b=f'{p} × {n // q} = ?', f=f'{a} is greater.', c0=f != g and f != 1 and g != f and (not r or g != 1) and gcd(p, q) == 1 and n % q == 0 and (not r or (gcd(*r) == 1 and n % r[1] == 0)) and n // q > 1,
             h=[f'{p}/{q} is [[{W(f)}]] than 1', f'So {e} is [[{W(f)}]] than {n}'] + ([f'{r[0]}/{r[1]} is [[{W(g)}]] than 1'] if r else []) + [f'Greater: [[{a}]]'], y=('I look at the fraction, not at the answer. / Less than 1 makes it smaller. / More than 1 makes it bigger.', f'[{a}] is greater.'), m=([f'Make a strip for {n}. Fold it into {q} equal parts.', f'Take {p} of these parts' + (' (you need a second strip).' if p > q else '.'), f'Is it longer or shorter than {n}?'], [f'Draw a bar for {n} with {q} equal parts.', f'Draw {p} parts of the same size under it.', 'See which bar is longer.']),
             tl=tl, p0=lines((e, BL), (e2, OR), z=26, y=38, g=38), g=(lines((e, BL), (e2, OR), z=32, y=50, g=50), t2(1) + tx(110, 122, f'{a} is greater', 17)),
             cd=([('Look at the fraction', f'{{b:{p}/{q}}} is {{o:{W(f)} than 1}}.', eq(62, [(0, p, q, BL), SG['<' if f < 1 else '>'], num(1, OR)], 40)), ('Think of the size', f'So {{b:{p}/{q}}} × {n} is {{o:{W(f)} than}} {n}.', t2(1)), ('Choose', (f'{r[0]}/{r[1]} is {W(g)} than 1. ' if r else '') + f'{{y:{a}}} is greater. {{g:✓}}', lines((a, '#111', 1), z=32, y=80))], 'Multiplying does <b>not</b> always make a number bigger. A fraction less than 1 makes it smaller.', f'“{p} {names(q, p)} is {W(f)} than 1. So the answer is {W(f)} than {n}.”'))
def Claim(p, q, n):
    f = F(p, q); v = int(f * n) if (f * n).denominator == 1 else 0; less = f < 1; e = f'{p}/{q} × {n}'; g = '<' if less else '>'; b_ = '>' if less else '<'
    tl = [TL('fracamount', total=n, num=p, den=q, answer=v), EQ(p, n // q, v)] if less else [EQ(p, n // q, v), TL('countingstick', step=n // q, ask=[p])]
    return D(k=('C', p, q, n), title='Is it right?', q_=f'{e} is more or less than {n}?', a=g, v=g, b=f'{p} × {n // q} = ?', f=f'{e} {g} {n}.', c0=gcd(p, q) == 1 and n % q == 0 and p != q and n // q > 1, h=[], h2=[f'{p}/{q} is [[{"less" if less else "more"}]] than 1', f'So {e} is [[{"less" if less else "more"}]] than {n}'],
             y=('', ''), m=([f'Make a strip for {n}. Fold it into {q} equal parts.', f'Take {p} of these parts' + (' (you need a second strip).' if p > q else '.'), f'Is it longer or shorter than {n}?'], [f'Draw a bar for {n} with {q} equal parts.', f'Draw {p} parts of the same size under it.', 'See which bar is longer.']),
             tl=tl, g=(sbar(p, q, n, 0) + tx(110, 100, f'{p}/{q} of it?', 22, OR), sbar(p, q, n) + tx(110, 122, f'{v} {SG[g]} {n}', 19)), w=(b_, 'thinks that × always makes a number bigger' if less else f'thinks that a fraction is always less than 1'), cl=lambda z: f'{e} {z} {n}')
def Scale(p, q, n, st):
    v = n * p // q; one = n // q; a = f'{v} {st[2]}'; e = f'{p}/{q} × {n}'
    return D(k=('SC', p, q), title='Solve a scaling story', st=st, nums={'a': ('b', str(n)), 'k': ('o', f'{p}/{q}')}, a=a, v=str(v), b=f'{e} = ?', f=f'The answer is {a}.', c0=gcd(p, q) == 1 and n % q == 0 and p != q and one > 1 and p > 1,
             h=[f'1 part: {n} ÷ {q} = [[{one}]]', f'{p} parts: {p} × {one} = [[{v}]]', f'Unit: [[{a}]]'], y=(f'{p}/{q} is {"less" if p < q else "more"} than 1. / So the answer is {"less" if p < q else "more"} than {n}.', f'{e} = [{v}]. / The answer is [{a}].'), m=([f'Make a strip for {n}. Fold it into {q} equal parts.', f'1 part is {one}.', f'Take {p} parts.'], [f'Draw a bar for {n} with {q} equal parts.', f'Write {one} in each part.', f'Draw {p} parts under it. Add them.']),
             tl=[EQ(p, one, v), TL('fracamount', total=n, num=p, den=q, answer=v)] if p < q else [EQ(p, one, v), SH(n, q, one)], p0=sbar(p, q, n, 0, y=40, h=30), g=(sbar(p, q, n, 0) + tx(110, 100, f'{p}/{q} of it?', 22, OR), sbar(p, q, n) + hl(60, 104, 100, 24) + tx(110, 122, a, 19)),
             cd=([('Is it bigger or smaller?', f'{{o:{p}/{q}}} is {"less" if p < q else "more"} than 1. So the answer is {"less" if p < q else "more"} than {{b:{n}}}.', sbar(p, q, n)), ('Find 1 part', f'{{b:{n}}} ÷ {q} = {one}.', ''.join(rect(10 + i * 200 / q, 50, 200 / q, 36, LB, one, '#111', fit(str(one), 18, 200 / q - 4)) for i in range(q)) + tx(110, 40, n, 20, BL)), (f'Take {p} parts', f'{{o:{p}}} × {one} = {{y:{v}}}. The answer is {{y:{a}}}. {{g:✓}}', ''.join(rect(10 + i * 200 / p, 50, 200 / p, 36, LO, one, '#111', fit(str(one), 18, 200 / p - 4)) for i in range(p)) + tx(110, 40, a, 20))], f'Do not add {p}/{q}. “{p}/{q} times” means <b>multiply</b>.', f'“{n} divided by {q} is {one}. {p} times {one} is {v}.”'))
SS = [('A tree is {a} m tall. A house is {k} times as tall.', 'How tall is the house?', 'm'), ('A rope is {a} m long. A fence is {k} times as long.', 'How long is the fence?', 'm'), ('A box weighs {a} kg. A bag weighs {k} times as much.', 'How much does the bag weigh?', 'kg'), ('Ali walks {a} minutes. Huda walks {k} times as long.', 'How long does Huda walk?', 'minutes'), ('A tank holds {a} L. A barrel holds {k} times as much.', 'How much does the barrel hold?', 'L'), ('Khalid reads {a} pages. Aisha reads {k} times as many.', 'How many pages does Aisha read?', 'pages'), ('A path is {a} km long. A road is {k} times as long.', 'How long is the road?', 'km')]


# ------------------------------------------------------------------ Grade 5: mixed questions with fractions
def Fr(o, p, q, n, st=None):
    f = F(p, q); v = f * n if o == '×' else f / n; a = fx(v); u = f'{a} {st[2]}' if st else a; e = f'{p}/{q} {o} {n}'; im = f'{p * n}/{q}'; easy = p % n == 0
    if o == '×': tl = [TL('fractionbar', den=q, shaded=p * n, bars=-(-p * n // q)), EQ(n, f'{p}/{q}', a)]; h = [f'Top: {p} × {n} = [[{p * n}]]', f'The {names(q)} stay: [[{im}]]', (f'Make wholes: [[{u}]]' if v >= 1 else f'{"Unit" if st else "Answer"}: [[{u}]]')]
    else: tl = [SH(f'{p}/{q}', n, a), TL('fractionbar', den=q, shaded=p)]; h = [f'Share the top: {p} ÷ {n} = [[{p // n if easy else 0}]]', f'The parts are still [[{names(q)}]]', f'{"Unit" if st else "Answer"}: [[{u}]]']
    W = max(1, -(-p * n // q)) if o == '×' else 1; tp = p * n if o == '×' else p; C = [(B5, O5)[(i // p) % 2] for i in range(tp)] if o == '×' else [B5] * p
    end = wholes(14, 36, q, C if o == '×' else [O5] * (p // n) + [B5] * (p - p // n), W) + eq(90, [(0, p, q, BL), o, num(n, OR), '=', num(v, y=True)], 27)
    return D(k=('FR', o, p, q), o=o, title=('Multiply or divide a fraction') if not st else 'Solve a story', st=st, nums={'a': ('b', f'{p}/{q}'), 'k': ('o', str(n))}, q_=f'Find {e}.', a=u, v=a, b=f'{e} = ?', f=f'{e} = {a}.' if not st else f'The answer is {u}.', c0=gcd(p, q) == 1 and p > 1 and v.denominator == q and (o == '×' or easy) and v < 6,
             h=h, y=('The size of the parts stays the same. / I ' + ('multiply' if o == '×' else 'share') + ' only the top number.', f'{e} = [{a}].' + (f' / The answer is [{u}].' if st else '')), m=([f'Make {p}/{q} with fraction tiles.', f'Make {n} groups like that.' if o == '×' else f'Share the tiles into {n} equal groups.', f'Count the {names(q)}.'], [f'Draw a bar with {q} equal parts. Shade {p}.', f'Do this {n} times.' if o == '×' else f'Circle {n} equal groups in the shaded parts.', f'Count the {names(q)}.']),
             tl=tl, p0=wholes(36, 40, q, [B5] * p, 1), g=(wholes(14, 36, q, [B5] * p, 1) + eq(90, [(0, p, q, BL), o, num(n, OR), '=', '?'], 28), end),
             cd=([('Read the sign' if not st else 'Choose × or ÷', (f'There are {{o:{n}}} equal groups of {{b:{p}/{q}}}. So we multiply.' if o == '×' else f'Share {{b:{p}/{q}}} into {{o:{n}}} equal groups. So we divide.'), wholes(48, 40, q, [B5] * p, 1)), ('Work with the top', f'{{b:{p}}} {o} {{o:{n}}} = {p * n if o == "×" else p // n}. The parts are still {names(q)}.', wholes(48, 40, q, C if o == '×' else [O5] * (p // n) + [B5] * (p - p // n), W)), ('Write the answer', (f'{im} = ' if o == '×' and v >= 1 else 'The answer is ') + f'{{y:{u}}}. {{g:✓}}', eq(66, ([(0, p * n, q), '='] if o == '×' and v >= 1 else []) + [num(v, y=True)], 36))], f'Do not change the bottom number. The parts are <b>still {names(q)}</b>.', f'“{p} {names(q)} ' + (f'times {n} is {p * n} {names(q)}.”' if o == '×' else f'shared by {n} is {p // n} {names(q, p // n)}.”')))
FRS = [('×', 'A cake needs {a} cup of sugar. A baker makes {k} cakes.', 'How many cups does the baker need?', 'cups'), ('÷', 'Reem has {a} m of ribbon. Reem cuts it into {k} equal pieces.', 'How long is each piece?', 'm'), ('×', 'Each side of a square tile is {a} m. A line has {k} tiles.', 'How long is the line?', 'm'), ('÷', '{k} friends share {a} L of juice equally.', 'How much does each friend get?', 'L'), ('×', 'Nasser walks {a} km each day. Nasser walks for {k} days.', 'How far does Nasser walk?', 'km'), ('÷', 'A farmer puts {a} kg of seeds in {k} equal bags.', 'How much does each bag hold?', 'kg'), ('×', 'A cup holds {a} L. Sara fills {k} cups.', 'How much does Sara use?', 'L')]
def Frof(n, p, q, r, t, st):
    a1 = F(n * p, q); v = a1 * r / t; i1 = int(a1); a = f'{int(v)} {st[2]}'
    bx = lambda two: tx(10, 16, n, 15, BL, 'start') + ''.join(rect(10 + i * 200 / q, 20, 200 / q, 26, B5 if i < p else '#fff') for i in range(q)) + (tx(10, 72, i1, 15, OR, 'start') + ''.join(rect(10 + i * 200 / t, 76, 200 / t, 26, O5 if i < r else '#fff', i1 // t if two > 1 else '', '#111', 16) for i in range(t)) if two else tx(110, 90, f'{r}/{t} of these?', 20, OR)) + (tx(110, 124, a, 18) if two > 1 else '')
    return D(k=('FF', n, p, q), title='Do 2 fractions in a row', st=st, nums={'a': ('b', str(n)), 'b': ('b', f'{p}/{q}'), 'c': ('o', f'{r}/{t}')}, a=a, v=str(int(v)), b=f'{r}/{t} × {i1} = ?', f=f'The answer is {a}.', c0=gcd(p, q) == 1 and gcd(r, t) == 1 and n % q == 0 and i1 % t == 0 and v > 1 and (p, q) != (r, t) and i1 != t and p < q and r < t and int(v) < i1 and i1 // t > 1,
             h=[f'First: {p}/{q} of {n} = [[{i1}]]', f'Then: {r}/{t} of {i1} = [[{a}]]'], y=(f'First I find {p}/{q} of {n}. / Then I find {r}/{t} of that answer.', f'First I get [{i1}]. / Then I get [{a}].'), m=([f'Take {n} counters. Make {q} equal groups.', f'Keep {p} group' + 's' * (p > 1) + '.', f'Share what you have into {t} equal groups. Keep {r}.'], [f'Draw a bar for {n} with {q} equal parts. Shade {p}.', f'Draw a new bar for {i1} with {t} equal parts.', f'Shade {r}. Count.']),
             tl=[TL('fracamount', total=i1, num=r, den=t, answer=int(v)), EQ(r, i1 // t, int(v)) if r > 1 else SH(i1, t, int(v))], p0=bx(0).split('<text x="110"')[0], g=(bx(0), bx(2)),
             cd=([('Find the first part', f'{{b:{p}/{q}}} of {{b:{n}}}: {n} ÷ {q} × {p} = {i1}.', bx(0).split('<text x="110"')[0]), ('Use the new number', f'Now take {{o:{r}/{t}}} of {{o:{i1}}}, not of {n}.', bx(1)), ('Find the last part', f'{i1} ÷ {t}' + (f' × {r}' if r > 1 else '') + f' = {{y:{int(v)}}}. The answer is {{y:{a}}}. {{g:✓}}', bx(2))], f'The second fraction is of <b>{i1}</b>, not of {n}.', f'“{p}/{q} of {n} is {i1}. {r}/{t} of {i1} is {int(v)}.”'.replace(f'{p}/{q}', f'{p} {names(q, p)}').replace(f'{r}/{t}', f'{r} {names(t, r)}')))
FF = [('Sara has {a} beads. {b} of the beads are red. {c} of the red beads are big.', 'How many red beads are big?', 'beads'), ('Ali has {a} pens. {b} are blue. {c} of the blue pens are new.', 'How many blue pens are new?', 'pens'), ('A park has {a} birds. {b} are ducks. {c} of the ducks are white.', 'How many ducks are white?', 'ducks'), ('A farm has {a} trees. {b} of them are palms. {c} of the palms are tall.', 'How many palms are tall?', 'palms'),
      ('A club has {a} players. {b} of them are children. {c} of the children are new.', 'How many children are new?', 'children'), ('A box has {a} dates. Ali takes {b} of them. Ali eats {c} of the dates in the bag.', 'How many dates does Ali eat?', 'dates'), ('A bus has {a} seats. {b} of them are full. {c} of the full seats have children.', 'How many seats have children?', 'seats')]
FF[5] = ('A baker has {a} eggs. The baker uses {b} of them. {c} of the used eggs go in cakes.', 'How many eggs go in cakes?', 'eggs')


# ------------------------------------------------------------------ Grade 5: pie charts with percents
def pbars(p):
    d = 100 // gcd(p, 100); return (4, 25) if d in (2, 4) else (5, 20) if d == 5 else (10, 10) if d == 10 else (20, 5)
def ctop(L, W=208): return ''.join(tx(172, 34 + i * 24, t, fit(t, 17, 84), c) for i, (t, c) in enumerate(L))
def Pof(p, n, st):
    d, k = pbars(p); one = F(n, d); m = p // k; v = one * m; a = f'{fx(v)} {st[2]}'
    pic = lambda two: sect([(p, B5), (100 - p, '#fff')], lab=(f'{p}%',)) + ctop([(f'{n} in all', '#111'), (f'{p}%', BL)] + ([(f'= {fx(v)}', RE)] if two else [('= ?', '#111')])); B = pbar(52, d, m, top={d: str(n)}, low_={0: '0%', d: '100%'})
    return D(k=('PO', p, n), title='Find the number for a percent', st=st, nums={'a': ('b', str(n)), 'b': ('o', f'{p}%')}, a=a, v=fx(v), b=f'{p}% of {n} = ?', f=f'The answer is {a}.', c0=v.denominator == 1 and one.denominator == 1 and one > 2,
             h=[f'{k}% is 1 of [[{d}]] equal parts', f'{k}% of {n} = [[{one}]]'] + ([f'{p}%: {m} × {one} = [[{fx(v)}]]'] if m > 1 else []) + [f'Unit: [[{a}]]'], y=(f'The whole pie is 100%. / 100% is {n} here. / I find {k}% first.', f'{p}% of {n} is [{fx(v)}]. / The answer is [{a}].'), m=([f'Make a bar for {n}. Fold it into {d} equal parts.', f'1 part is {k}%.', f'Take {m} part' + 's' * (m > 1) + '.'], [f'Draw a bar with {d} equal parts.', f'Write {one} in each part. That is {k}%.', f'Shade {m} part' + 's' * (m > 1) + '.']),
             tl=([SH(n, d, int(one))] if m == 1 else [EQ(m, int(one), int(v))]) + [TL('doublenumberline', top={'from': 0, 'to': 100, 'step': 25 if k == 25 else 10, 'label': '%'}, bottom={'from': 0, 'to': n, 'step': n // (4 if k == 25 else 10), 'label': st[2]}, pairs=[[p, '?']])], p0=B, g=(pic(0), pic(1)),
             cd=([('Know the whole', f'The whole pie is {{y:100%}}. It is {{b:{n}}} {st[2]}.', sect([(p, B5), (100 - p, '#fff')], lab=(f'{p}%',)) + ctop([('100%', '#111'), (f'= {n}', BL)])), (f'Find {k}%', f'{k}% is 1 of {d} equal parts. {{b:{n}}} ÷ {d} = {one}.', pbar(52, d, 1, top={d: str(n)}, low_={1: f'{k}%', d: '100%'} if d < 6 else {0: f'{k}%', d: '100%'})), (f'Find {p}%', (f'{m} × {one} = {{y:{fx(v)}}}. ' if m > 1 else '') + f'{{o:{p}%}} is {{y:{a}}}. {{g:✓}}', pic(1))], f'{p}% does not mean {p} {st[2]}. It means {p} <b>out of 100</b>.', f'“The whole pie is {n}. {k} percent is {one}. {p} percent is {fx(v)}.”'))
POS = [('A pie chart shows {a} children. {b} of them walk to school.', 'How many children walk to school?', 'children'), ('A pie chart shows {a} books. {b} of them are stories.', 'How many books are stories?', 'books'), ('A pie chart shows {a} children. {b} of them like red.', 'How many children like red?', 'children'), ('A pie chart shows {a} cars. {b} of them are white.', 'How many cars are white?', 'cars'), ('A pie chart shows {a} students. {b} of them play tennis.', 'How many students play tennis?', 'students'), ('A pie chart shows {a} trees. {b} of them are palms.', 'How many trees are palms?', 'trees'), ('A pie chart shows {a} drinks. {b} of them are juice.', 'How many drinks are juice?', 'drinks')]
def Prest(p, q, st):
    v = 100 - p - q; a = f'{v}%'; t = p + q; C = [(p, B5), (q, O5), (v, '#fff')]
    return D(k=('PR', p, q), title='Find the missing percent', st=st, nums={'a': ('b', f'{p}%'), 'b': ('o', f'{q}%')}, a=a, v=a, b=f'100 {M} {t} = ?', f=f'The answer is {a}.', c0=v > 9 and p != q and v not in (p, q),
             h=[f'Add: {p}% + {q}% = [[{t}%]]', 'The whole pie is [[100%]]', f'Subtract: 100% {M} {t}% = [[{a}]]'], y=('All the parts make 100%. / I add the parts I know. / Then I subtract from 100%.', f'The missing part is [{a}].'), m=(['Use a hundred square.', f'Cover {p} squares. Cover {q} more in a new color.', 'Count the squares that are left.'], ['Draw a circle. This is 100%.', f'Mark {p}% and {q}%.', 'Work out the part that is left.']),
             tl=[TL('partwhole', whole=100, parts=[t, '?'], answer=v), TL('column', op='-', a=100, b=t)], p0=sect(C, cx=110, cy=50, r=46, lab=(f'{p}%', f'{q}%', '?')), g=(sect(C, lab=(f'{p}%', f'{q}%', '?')) + ctop([('100%', '#111'), ('in all', '#111')]), sect(C[:2] + [(v, YE)], lab=(f'{p}%', f'{q}%', a)) + ctop([(f'{t}%', '#111'), (f'+ {v}%', RE), ('= 100%', '#111')])),
             cd=([('Add the parts you know', f'{{b:{p}%}} + {{o:{q}%}} = {t}%.', sect(C, lab=(f'{p}%', f'{q}%', '')) + ctop([(f'{p}%', BL), (f'+ {q}%', OR), (f'= {t}%', '#111')])), ('Know the whole', 'The whole pie is {y:100%}.', sect([(100, YE)], lab=()) + tx(66, 74, '100%', 24)), ('Subtract', f'100% {M} {t}% = {{y:{a}}}. {{g:✓}}', sect(C[:2] + [(v, YE)], lab=(f'{p}%', f'{q}%', a)) + ctop([(f'100 {M} {t}', '#111'), (f'= {v}', RE)]))], f'Do not stop at {t}%. That is the part you <b>know</b>.', f'“{p} percent and {q} percent make {t} percent. 100 minus {t} is {v}.”'))
PRS = [('In a pie chart, {a} of the children take the bus and {b} go by car. The rest walk.', 'What percent of the children walk?'), ('In a pie chart, {a} of the pens are blue and {b} are red. The rest are green.', 'What percent of the pens are green?'), ('In a pie chart, {a} of the books are stories and {b} are about animals. The rest are about space.', 'What percent of the books are about space?'), ('In a pie chart, {a} of the shirts are white and {b} are black. The rest are gray.', 'What percent of the shirts are gray?'), ('In a pie chart, {a} of the children like tennis and {b} like football. The rest like chess.', 'What percent of the children like chess?'), ('In a pie chart, {a} of the drinks are water and {b} are juice. The rest are milk.', 'What percent of the drinks are milk?'), ('In a pie chart, {a} of the trees are palms and {b} are fig trees. The rest are lemon trees.', 'What percent of the trees are lemon trees?')]
def Pall(p, one, st):
    d, k = pbars(p); m = p // k; x = one * m; v = one * d; a = f'{v} {st[2]}'
    B = lambda two: pbar(50, d, m, top={d: str(v) if two else '?'}, low_={d: '100%'} | ({m: (f'{p}%', 15)} if 1 < m < d - 1 or d < 6 else {0: f'{p}%'})) + tx(12, 43, f'{x}', 17, BL, 'start')
    return D(k=('PA', p, one), title='Find the whole', st=st, nums={'a': ('b', str(x)), 'b': ('o', f'{p}%')}, a=a, v=str(v), b=f'{p}% is {x}. 100% = ?', f=f'The answer is {a}.', c0=d < 20 and v <= 400 and x != p,
             h=([f'{k}% is {x} ÷ {m} = [[{one}]]'] if m > 1 else []) + [f'100% is [[{d}]] parts of {k}%', f'Multiply: {d} × {one} = [[{a}]]'], y=(f'I know {p}%. / The whole pie is 100%. / {d} parts of {k}% make 100%.', f'{d} × {one} = [{v}]. / The answer is [{a}].'), m=([f'Make {d} equal parts. Each part is {k}%.', f'Put {one} in each part.', 'Count all the parts.'], [f'Draw a bar with {d} equal parts.', f'Shade {p}%. Write {x} on it.', f'Find 1 part. Then find all {d} parts.']),
             tl=[EQ(d, one, v), TL('fractionofset', total='?', num=m, den=d, unknown='whole', answer=v)], p0=B(0), g=(B(0) + tx(110, 122, 'the whole = ?', 18), B(1) + hl(40, 104, 140, 24) + tx(110, 122, f'{d} × {one} = {v}', 18)),
             cd=([('Read what you know', f'{{o:{p}%}} is {{b:{x}}} {st[2]}. The whole is 100%.', B(0)), (f'Find {k}%', (f'{{b:{x}}} ÷ {m} = {one}. ' if m > 1 else '') + f'So {k}% is {{b:{one}}}.', pbar(50, d, 1, top={d: '?'}, low_={d: '100%'} | ({1: (f'{k}%', 15)} if d < 6 else {0: f'{k}%'})) + tx(12, 43, one, 17, BL, 'start')), ('Find 100%', f'{d} parts of {k}% make 100%. {d} × {one} = {{y:{v}}}. {{g:✓}}', B(1))], f'{x} is only a <b>part</b> of the pie. The whole must be more than {x}.', f'“{k} percent is {one}. The whole pie is {d} times {one}. That is {v}.”'))
PAS = [('In a pie chart, {b} of the children walk to school. That is {a} children.', 'How many children are in the whole chart?', 'children'), ('In a pie chart, {b} of the books are stories. That is {a} books.', 'How many books are in the whole chart?', 'books'), ('In a pie chart, {b} of the cars are red. That is {a} cars.', 'How many cars are in the whole chart?', 'cars'), ('In a pie chart, {b} of the students like art. That is {a} students.', 'How many students are in the whole chart?', 'students'), ('In a pie chart, {b} of the drinks are milk. That is {a} drinks.', 'How many drinks are in the whole chart?', 'drinks'), ('In a pie chart, {b} of the trees are palms. That is {a} trees.', 'How many trees are in the whole chart?', 'trees'), ('In a pie chart, {b} of the shirts are blue. That is {a} shirts.', 'How many shirts are in the whole chart?', 'shirts')]


# ------------------------------------------------------------------ Grade 5: ratio and fractions
TH = [('box', 'pens', 'red', 'blue'), ('bag', 'beads', 'green', 'yellow'), ('team', 'players', 'boys', 'girls'), ('garage', 'cars', 'white', 'black'), ('garden', 'flowers', 'pink', 'white'), ('drawer', 'socks', 'gray', 'black'), ('shop', 'balloons', 'blue', 'orange'), ('jar', 'buttons', 'black', 'red'), ('class', 'students', 'boys', 'girls'), ('tray', 'cakes', 'big', 'small')]
def pb(a, b, y=44, h=36, c2=O5): return parts(10, y, 200, h, a + b, [B5] * a + [c2] * b)
def RF(a, b, T_, sec=0):
    t = a + b; o, u, x, y = T_; x_ = (x, y)[sec]; n = (a, b)[sec]; r = f'{n}/{t}'; col = 'bo'[sec]; R_ = f'The ratio of {x} to {y}' + (f' {u}' if u not in ('players', 'students') else '')
    pics = lambda two: tx(10, 36, f'{x}: {a}', 15, BL, 'start') + tx(210, 36, f'{y}: {b}', 15, OR, 'end') + pb(a, b) + (tx(110, 116, f'{t} parts in all', 18) if two else '')
    return D(k=('RF', a, b), title='Write a fraction from a ratio', q_=f'{R_} is {a}\u00a0:\u00a0{b} in a {o}. Write the fraction of the {u} that are {x_}.', a=r, v=r, b=f'{a} + {b} = {t} parts. {x_.capitalize()} = ?', f=f'{r} of the {u} are {x_}.', c0=gcd(a, b) == 1 and a != b and gcd(n, t) == 1,
             h=[f'All the parts: {a} + {b} = [[{t}]]', f'Parts that are {x_}: [[{n}]]', f'Fraction: [[{r}]]'], h2=[f'All the parts: {a} + {b} = [[{t}]]', f'Fraction that is {x_}: [[{r}]]'], y=('I add the parts of the ratio. / All the parts go on the bottom.', f'There are [{t}] parts. / The fraction is [{r}].'), m=([f'Take {a} blue cubes and {b} orange cubes.', 'Put them in 1 line. Count them all.', f'Say how many of them are for {x_}.'], [f'Draw a bar with {t} equal parts.', f'Color {a} blue and {b} orange.', f'Write the {x_} parts over all the parts.']),
             tl=[TL('fractionbar', den=t, shaded=n), TL('fractioncircles', den=t, shaded=n)], p0=pics(0), g=(pics(0), pics(0) + eq(106, [(0, n, t, '#111', YE, YE)], 19)),
             cd=([('Read the ratio', f'{{b:{a}}} parts are {x}. {{o:{b}}} parts are {y}.', pics(0)), ('Count all the parts', f'{{b:{a}}} + {{o:{b}}} = {{y:{t}}} parts in all.', pics(1)), ('Write the fraction', f'{{{col}:{n}}} of the {{y:{t}}} parts are {x_}. The fraction is {{y:{r}}}. {{g:✓}}', eq(66, [(0, n, t, BL if not sec else OR, None, YE)], 40))], f'The fraction is not {a}/{b}. The bottom number is <b>all</b> the parts.', f'“{a} parts and {b} parts make {t} parts. {n} out of {t} are {x_}.”'),
             w=(f'{n}/{(b, a)[sec]}', f'used {(b, a)[sec]}, not {t}'), cl=lambda z: f'the fraction for {x_} is {z}', truth=lambda: f'{r} are {x_}', lead=f'{a}\u00a0:\u00a0{b} is {R_[0].lower() + R_[1:]}. ')
def pp(n): return '1 part is' if n == 1 else f'{n} parts are'
def FR_(a, t, T_):
    b = t - a; o, u, x, y = T_; r = f'{a} : {b}'; W = f'{a}/{t} of the {u} in a {o} are {x}. The rest are {y}.'
    pics = lambda two: tx(10, 36, f'{x}: {a}', 15, BL, 'start') + (tx(210, 36, f'{y}: {b}', 15, OR, 'end') if two else '') + pb(a, b, c2=O5 if two else '#fff')
    return D(k=('FR_', a, t), title='Write a ratio from a fraction', q_=f'{W} Write the ratio of {x} to {y}.', a=r, v=r, b=f'{t} {M} {a} = {b} parts are {y}', f=f'The ratio of {x} to {y} is {r}.', c0=gcd(a, t) == 1 and a != b and a > 0 and b > 0,
             h=[f'Parts that are {x}: [[{a}]]', f'Parts that are {y}: {t} {M} {a} = [[{b}]]', f'Ratio: [[{r}]]'], y=(f'The bottom number is all the parts. / I take away the {x} parts.', f'{pp(b)} {y}. / The ratio is [{r}].'), m=([f'Take {t} cubes in 1 line.', f'Make {a} of them blue. Make the rest orange.', 'Count each color.'], [f'Draw a bar with {t} equal parts.', f'Color {a} blue and the rest orange.', 'Write the 2 numbers with : between them.']),
             tl=[TL('fractionbar', den=t, shaded=a), TL('partwhole', whole=t, parts=[a, '?'], answer=b)], p0=pics(0), g=(pics(0), pics(1) + hl(60, 94, 100, 30) + tx(110, 117, r, 24)),
             cd=([('Read the fraction', f'{{y:{t}}} parts in all. {{b:{a}}} parts are {x}.', pics(0)), ('Find the other part', f'{t} {M} {{b:{a}}} = {{o:{b}}}. So {{o:{b}}} {pp(b)[2:]} {y}.', pics(1)), ('Write the ratio', f'{x.capitalize()} to {y} is {{y:{r}}}. {x.capitalize()} comes first. {{g:✓}}'.replace('Boys comes', 'Boys come'), lines((r, '#111', 1), z=44, y=84))], f'The ratio is not {a} : {t}. {t} is <b>all</b> the parts, not the {y} parts.', f'“{t} minus {a} is {b}. The ratio of {x} to {y} is {a} to {b}.”'))


# ------------------------------------------------------------------ the lessons
def exits(*L): return [prob(s) for s in L]
def L_times(p):
    R = p.R; mk = lambda: Times(R(3, 10), R(4, 13)); st = lambda i: lambda t: Times(R(3, 7), R(*(TR[i][0], TR[i][1] + 1)), TS[i])
    def story(i, f=lambda s: True): return p(lambda: st(i)(0), f)
    a = p.three(mk, lambda s: s.k[2] < 7); x = [story(i) for i in range(7)]; b = dict(name='Solve a story', chart=chA(x[0], 'Solve a story'), finish=[prob(x[1], 1), prob(x[2])], own=[prob(s) for s in x[3:]]); c = p.right(mk)
    return [a, b, c], exits(p(mk), p(lambda: Times(R(3, 7), R(12, 26), ('A chair costs QR {a}. A table costs {k} as much.', 'How much does the table cost?', 'QR', ('', '')))))
def many(p, name, L, mk, f=lambda s: True):
    x = [p(lambda i=i: mk(i), f) for i in range(7)]; return dict(name=name, chart=chA(x[0], name), finish=[prob(x[1], 1), prob(x[2])], own=[prob(s) for s in x[3:]])
def L_how(p):
    R = p.R; mk = lambda: How(R(3, 11), R(3, 13)); return [p.three(mk, lambda s: s.k[2] < 7), many(p, 'Solve a story', HS, lambda i: How(R(HR[i][1][0], HR[i][1][1] + 1), R(HR[i][0][0], HR[i][0][1] + 1), HS[i])), p.right(mk)], exits(p(mk), p(lambda: How(R(3, 10), R(6, 13), ('Khalid has {a} cards. Mariam has {b} cards.', 'How many times as many cards does Mariam have?'))))
def L_zero(p):
    R = p.R; S_ = [2, 3, 4, 5, 6, 7, 8, 9, 10]; mk = lambda: Next(p.r.choice(S_), R(3, 5)); ms = lambda: Miss(p.r.choice(S_ + [20, 25, 50]), R(2, 5), R(2)); return [p.three(mk, lambda s: s.k[1] in (3, 5) and s.k[2] == 3), p.three(ms, lambda s: s.k[2] == 3 and not s.k[3]), p.right(lambda: Next(p.r.choice(S_ + [20, 25]), R(3, 5)))], exits(p(mk), p(ms))
def L_mixed(p):
    R = p.R; mk = lambda: Mix(R(1, 6), R(1, 6), p.r.choice([3, 4, 5, 6, 8]), R(2, 6)); pf = lambda s: s.k[2] < s.k[3]; big = lambda s: pf(s) and s.big
    ms = lambda i, t=None: Mix(R(1, 4), R(1, 4), p.r.choice([2, 3, 4, 5]), R(3, 6), t or MS4[i]); a = p.three(mk, lambda s: s.k[1] in (2, 3), big, order=lambda s: float(F(s.v.split()[0])))
    return [a, many(p, 'Solve a story', MS4, ms, pf), p.right(mk, f=pf)], exits(p(mk, big), p(lambda: ms(0, ('A plank is {a} m long. A worker uses {k} planks.', 'How many meters does the worker use?', 'm')), pf))
def L_addmul(p):
    R = p.R; b = lambda: Both(R(4, 13), R(3, 9)); pm = lambda: Pat('×', R(2, 7), p.r.choice([2, 2, 3, 3, 4, 5])) if R(2) else Pat('+', R(3, 30), R(4, 26)); x = []
    ch = p(pm, lambda s: s.o == '×' and s.k[2] == 2); x = [p(pm, lambda s, o=o: s.o == o) for o in '+××+×+']; t2 = dict(name='Find the next number', chart=chA(ch), finish=[prob(x[0], 1, True), prob(x[1], 0, True)], own=[prob(s) for s in x[2:]])
    return [p.three(b, lambda s: int(s.v.split(', ')[1]) < 6), t2, many(p, 'Choose add or multiply', WS, lambda i: Way(WS[i][0], R(WS[i][4][0], WS[i][4][1] + 1), R(3, 6), (WS[i][1], WS[i][2], WS[i][3])))], exits(p(pm, lambda s: s.o == '×'), p(lambda: Way('x', R(4, 9), R(3, 7), ('A cat had {a} toys. Now it has {b} toys.', 'How many times as many toys does it have now?', '')), lambda s: 1))
def L_order(p):
    R = p.R
    def mk(m): return Ord(*{'b': (m, R(3, 10), R(4, 16), R(3, 13)), 's': (m, R(40, 121), R(4, 13), R(3, 10)), 'd': (m, R(12, 70), R(24, 97), R(3, 9)), 'e': (m, R(50, 130), R(6, 30), R(3, 9))}[m])
    P_ = lambda m, f=lambda s: True: p(lambda: mk(m), f); ch = P_('s'); x = [P_(m) for m in 'bdeseb'][:6]; t1 = dict(name='Find the first step', chart=chA(ch, 'Find the first step'), finish=[prob(x[0], 1, True), prob(x[1], 0, True)], own=[prob(s) for s in x[2:]])
    W = lambda s: s.w[0] not in ('', s.v); g = P_('b', W); y = [P_(m, W) for m in 'sbdsbs']; t3 = dict(name='Is it right?', chart=chR(P_('s', W), 'Is it right?'), finish=[right(y[0], p.who[0], False, 1), right(y[1], p.who[1], True)], own=[right(s, p.who[i + 2], p.oks[i + 2]) for i, s in enumerate(y[2:])])
    st = lambda i: Two(S2[i][0], R(*S2[i][6]), R(*S2[i][7]), R(*S2[i][8]), S2[i][1:4] + ('',) + S2[i][4:6]); return [t1, many(p, 'Solve a 2-step story', S2, st), t3], exits(P_('s'), p(lambda: Two('-', R(14, 30), R(15, 30), R(60, 200), ('A farm fills {a} bags with {b} oranges each. It sells {c} oranges.', 'How many oranges are left?', 'oranges', '', 'all the oranges', 'the oranges that are left'))))
def L_div(p):
    R = p.R; D_ = [3, 4, 5, 6, 7, 8, 9]; a = lambda: FD(R(2, 9), p.r.choice(D_)); b = lambda: FD(R(5, 36), p.r.choice(D_)); lo = lambda s: not s.big; hi = lambda s: s.big and F(s.k[1], s.k[2]) < 6
    return [p.three(a, lambda s: s.k[1] in (2, 3) and s.k[2] < 6, lo), p.three(b, lambda s: s.k[1] < 18 and F(s.k[1], s.k[2]) > 2, hi), many(p, 'Share equally', FS, lambda i: FD(R(2, 6) if not FS[i][3] else R(7, 24), p.r.choice([3, 4, 5, 6, 8]), FS[i]), lambda s: s.k[1] < 24 and F(s.k[1], s.k[2]) < 6)], exits(p(b, hi), p(lambda: FD(R(3, 8), p.r.choice([5, 6, 8]), ('{b} children share {a} loaves of bread equally.', 'How much bread does each child get?', 'loaf')), lo))
def L_scale(p):
    R = p.R; N_ = [12, 18, 20, 24, 30, 36, 40, 48, 60]
    def b(): q = R(3, 9); r = R(3, 9); return Big(R(2, q + 4), q, p.r.choice(N_), (R(2, r + 4), r) if R(3) == 0 else None)
    x = p(b, lambda s: len(s.k) == 4 and s.k[1] < s.k[2] and len(str(s.k[3])) and isinstance(s.k[3], int)); one = lambda s: isinstance(s.k[3], int); two = lambda s: not one(s) and (F(s.k[1], s.k[2]) < 1) != (F(*s.k[3]) < 1)
    y = [p(b, lambda s: one(s) and s.k[1] > s.k[2]), p(b, lambda s: one(s) and s.k[1] < s.k[2]), p(b, lambda s: one(s) and s.k[1] > s.k[2]), p(b, lambda s: one(s) and s.k[1] < s.k[2]), p(b, two), p(b, two)]; t1 = dict(name='Compare with 1', chart=chA(x), finish=[prob(y[0], 1, True), prob(y[1], 0, True)], own=[prob(s) for s in y[2:]])
    sc = lambda i, t=None: (lambda q: Scale(R(2, q + 4), q, q * R(3, 13), t or SS[i]))(R(3, 7)); c = lambda: (lambda q: Claim(R(2, q + 4), q, p.r.choice(N_)))(R(3, 9)); return [t1, many(p, 'Solve a scaling story', SS, sc), p.right(c, lambda s: s.k[1] < s.k[2])], exits(p(b, two), p(lambda: sc(0, ('A boat is {a} m long. A ship is {k} times as long.', 'How long is the ship?', 'm')), lambda s: s.k[1] > s.k[2]))
def L_frac(p):
    R = p.R; mk = lambda o=None: Fr(o or '×÷'[R(2)], R(2, 9), p.r.choice([3, 4, 5, 6, 7, 8, 9, 10]), R(2, 6)); pf = lambda s: s.k[2] < s.k[3]; ch = p(lambda: mk('×'), pf); x = [p(lambda o=o: mk(o), pf) for o in '×÷÷×÷×']
    t1 = dict(name='Multiply or divide a fraction', chart=chA(ch), finish=[prob(x[0], 1, True), prob(x[1], 0, True)], own=[prob(s) for s in x[2:]]); fr2 = lambda i, t=None: Frof(p.r.choice([24, 30, 36, 40, 48, 60, 72, 80]), R(1, 5), R(2, 7), R(1, 4), R(2, 6), t or FF[i])
    return [t1, many(p, 'Solve a story', FRS, lambda i: Fr(FRS[i][0], R(2, 9), p.r.choice([3, 4, 5, 8, 10]), R(2, 6), FRS[i][1:]), pf), many(p, 'Do 2 fractions in a row', FF, fr2)], exits(p(lambda: mk('÷'), pf), p(lambda: fr2(0, ('A school has {a} balls. {b} of the balls are footballs. {c} of the footballs are old.', 'How many footballs are old?', 'footballs'))))
def L_pie(p):
    R = p.R; po = lambda i, t=None: Pof(p.r.choice([10, 15, 20, 25, 30, 35, 40, 45, 60, 70, 75]), p.r.choice([40, 60, 80, 120, 160, 200, 240, 300]), t or POS[i]); q5 = lambda: 5 * R(3, 11); pa = lambda i, t=None: Pall(p.r.choice([10, 20, 25, 30, 40, 60]), R(3, 31), t or PAS[i])
    return [many(p, 'Find the number for a percent', POS, po), many(p, 'Find the missing percent', PRS, lambda i: Prest(q5(), q5(), PRS[i])), many(p, 'Find the whole', PAS, pa)], exits(p(lambda: po(0, ('A pie chart shows {a} birds. {b} of them are gray.', 'How many birds are gray?', 'birds'))), p(lambda: pa(0, ('In a pie chart, {b} of the boats are big. That is {a} boats.', 'How many boats are in the whole chart?', 'boats'))))
def shaded(t):
    """right claims: the tools shade the fraction. Wrong claims: the tools put all the parts together (a fraction tool would read the wrong fraction)"""
    for x in t['finish'] + t['own']:
        if x['sum'][2][0] == 'Y': x['sum'][0] = 'What fraction is shaded?'; continue
        a, b = map(int, re.match(r'(\d+)\s:\s(\d+)', x['prompt']).groups()); x['sum'][0] = f'{a} + {b} = ?'
        x['tools'] = [TL('barmodel', mode='partwhole', parts=[a, b], total='?', answer=a + b), TL('partwhole', whole='?', parts=[a, b], answer=a + b)]
    return t
def L_ratio(p):
    R = p.R; T_ = TH[:]; p.r.shuffle(T_); n = [0]
    def nx(): n[0] += 1; return T_[n[0] % len(T_)]
    a = lambda: RF(R(1, 9), R(1, 9), nx(), R(2)); b = lambda: (lambda t: FR_(R(1, t), t, nx()))(R(3, 13)); f = lambda s: s.k[1] + s.k[2] < 13; return [p.three(a, lambda s: s.k[1] > 1 and s.k[2] > 1, f), p.three(b, lambda s: s.k[2] < 10 and s.k[1] > 1), shaded(p.right(a, f=f))], exits(p(a, f), p(b))
L_ = {'g4-multiplicative-comparison-times-as-many': L_times, 'g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier': L_how, 'g4-count-through-zero-in-multiples': L_zero, 'g4-multiply-a-mixed-number-by-an-integer': L_mixed, 'g5-add-or-multiply': L_addmul, 'g5-consolidation-of-arithmetic': L_order, 'g5-fractions-as-division': L_div, 'g5-multiplication-as-scaling': L_scale, 'g5-mixed-questions-with-fractions': L_frac, 'g5-pie-charts-with-percentages': L_pie, 'g5-ratio-and-fractions': L_ratio}
def lessons(): return {s: out(s, *f(Pick(s))) for s, f in L_.items()}
