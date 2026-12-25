"""Mastery Practice: multiply by a 2-digit number (column method, area model), quick ways to multiply, stories with 1 and 2 steps, Grades 4 and 5
(7 lessons). A class = one kind of problem; lesson() at the end says each lesson's 3 kinds."""
from gb_base import *
import gb_base


# ------------------------------------------------------------------ the Finish it of gb_mul, gb_div and gb_mix: the steps are the cards of the chart
def prob(s, done=0, pic=False):
    """when step 1 is done, Work here shows the picture of the first card with this problem's numbers"""
    p = gb_base.prob(s, done); p['pic'] = svg(140, s.cards()[0][0][2]) if done else ''; return p
def right(s, who, ok, done=0):
    s.solve = list; p = gb_base.right(s, who, ok, done); mine = s.mine() if hasattr(s, 'mine') else s.claim(f'[[{s.val()}]]')
    p['how'] = nb([f'Solve it yourself: {mine}']) + p['how'][-2:]; p['pic'] = svg(130, s.figs()[1]) if done else ''; return p
class Pick(gb_base.Pick):
    def three(p, mk, c=lambda s: True, f=lambda s: True, name=None, order=None):
        ch = p(mk, lambda s: c(s) and f(s)); a, b = p(mk, f), p(mk, f); own = [p(mk, f) for _ in range(4)]
        if order: own.sort(key=order); a, b = sorted((a, b), key=order)
        return dict(name=name or ch.title, chart=chA(ch, name), finish=[prob(a, 1), prob(b)], own=[prob(s) for s in own])
    def right(p, mk, c=lambda s: True, f=lambda s: True, name='Is it right?'):
        g = lambda s: s.wrong() and str(s.wrong()[0]) not in ('', '0', str(s.a)) and f(s); ch = p(mk, lambda s: g(s) and c(s)); L = [p(mk, g) for _ in range(6)]
        x = [right(s, p.who[i], p.oks[i], 1 if i == 0 else 0) for i, s in enumerate(L)]; return dict(name=name, chart=chR(ch, name), finish=x[:2], own=x[2:])
    def stories(p, name, L, mk, f=lambda s: True, c=lambda s: True):
        x = [p(lambda t=t: mk(t), lambda s, i=i: f(s) and (i or c(s))) for i, t in enumerate(L)]; return dict(name=name, chart=chA(x[0], name), finish=[prob(x[1], 1), prob(x[2])], own=[prob(s) for s in x[3:7]])


# ------------------------------------------------------------------ pictures
def lm(a, b, st=3, z=20, lab=True):
    """the column method for a 2-digit b: st = 1 the row of the ones is done, 2 the row of the tens, 3 the sum"""
    p, t = a * (b % 10), a * (b // 10) * 10; R = [(str(a), '#111'), (str(b), '#111'), (str(p), BL), (str(t), OR), (str(a * b), '#111')][:2 + st]; w = 20; g = 24.5; X = 186; o = ''
    for i, (v, c) in enumerate(R):
        Y = 20 + i * g
        if i == 4: o += hl(X - w * len(v) + 2, Y - 18, w * len(v) - 4, 23)
        for j, d in enumerate(reversed(v)): o += tx(X - w * (j + .5), Y, d, z, RE if i == 3 and j == 0 else c)
        if i in (2, 3) and lab: o += tx(30, Y, f'× {b % 10 if i == 2 else b // 10 * 10}', 16, c)
    L = X - w * max(len(str(a * b)), len(str(a)) + 1) - 6; o += tx(X - w * (len(str(a)) + .7), 20 + g, '×', 18)
    return o + ''.join(f'<path d="M{L} {20 + k * g + 6:.1f}H{X + 4}" stroke="#111" stroke-width="2"/>' for k in ([1] + [3] * (st > 2)))
def am(a, b, st=2, lit=None, q=None, y=24, H=98):
    """the area model, 2 digits × 2 digits: st = 0 only the sides, 1 + the big part, 2 all the parts; lit = the parts in yellow; q = the part that is ?"""
    A, B = (a // 10 * 10, a % 10), (b // 10 * 10, b % 10); W, HH = (112, 62), (H * .58, H * .42); o = ''; Y = y; k = 0
    for i in range(2):
        X = 42
        for j in range(2):
            c = [LB, LB, LO, LO][k]; v = A[j] * B[i]; o += rect(X, Y, W[j], HH[i], YE if lit and k in lit else c, '?' if k == q else (N(v) if st == 2 or (st == 1 and k == 0) else ''), RE if k == q else '#111', 20 if j == 0 else 18); k += 1
            if i == 0: o += tx(X + W[j] / 2, y - 6, A[j], 17, BL)
            X += W[j]
        o += tx(22, Y + HH[i] / 2 + 6, B[i], 17, OR); Y += HH[i]
    return o


# ------------------------------------------------------------------ a × 2 digits
class Mu(Q):
    title = 'Multiply by a 2-digit number'
    def __init__(s, a, b):
        s.x, s.y = a, b; s.v = a * b; s.o, s.T = b % 10, b // 10 * 10; s.p, s.q_ = a * s.o, a * s.T; s.a = N(s.v); s.e = f'{N(a)} × {b}'; s.t = s.e + ' ='
    def key(s): return 'M', s.x, s.y
    def ok(s): return s.o > 1 and s.T > 10 and s.x % 10 > 1 and str(s.x).count('0') < 2
    def sum(s): return [f'{s.e} = ?', N(s.v), s.fin()]
    def how(s): X = N(s.x); return [f'Multiply by the ones: {X} × {s.o} = [[{N(s.p)}]]', f'Multiply by the tens: {X} × {s.T} = [[{N(s.q_)}]]', f'Add: {N(s.p)} + {N(s.q_)} = [[{N(s.v)}]]']
    def say(s): return f'I multiply by {s.o}. / I multiply by {s.T}. / Then I add.', f'{s.e} = [{N(s.v)}].'
    def cv(s): return ([f'Write {s.x} with place value cards.', f'Multiply each card by {s.o}, then by {s.T}.', 'Add all the parts.'], [f'Draw a box. Split {s.y} into {s.T} and {s.o}.', 'Write a product in each part.', 'Add the parts.'])
    def tools(s): return [TL('column', op='×', a=s.x, b=s.y, mode='steps'), TL('areamodel', a=s.x, b=s.y, split='place')]
    def figs(s): return lm(s.x, s.y, 0), lm(s.x, s.y)
    def cards(s):
        X = N(s.x); return [('Multiply by the ones', f'{X} × {{b:{s.o}}} = {{b:{N(s.p)}}}.', lm(s.x, s.y, 1)), ('Multiply by the tens', f'Write {{r:0}} first. {X} × {{o:{s.T}}} = {{o:{N(s.q_)}}}.', lm(s.x, s.y, 2)), ('Add', f'{{b:{N(s.p)}}} + {{o:{N(s.q_)}}} = {{y:{N(s.v)}}}. {{g:✓}}', lm(s.x, s.y))], \
            f'The {"first " if s.y % 11 == 0 else ""}{s.y // 10} in {s.y} is {s.T}, not {s.y // 10}. Write the <b>0</b> first.', f'“{X} times {s.o}, then {X} times {s.T}. Then I add.”'
    def wrong(s): return (N(s.p + s.q_ // 10), f'multiplied by {s.y // 10}, not by {s.T}') if (s.x + s.y) % 3 else (N(s.q_), f'did not add {N(s.x)} × {s.o}')
    def claim(s, v): return f'{s.e} = {v}'
    def val(s): return N(s.v)
class MuS(St, Mu):
    title = 'Solve a story'
    def __init__(s, a, b, st): Mu.__init__(s, a, b); s.st = st; s.a = unit(N(s.v), st[2]); s.nums = {'a': ('b', N(a)), 'b': ('o', str(b))}
    def key(s): return 'MS', s.x, s.y
    def sum(s): return [f'{s.e} = ?', N(s.v), f'The answer is {s.a}.']
    def how(s): return [f'Read and color: [[{s.y}]] groups of {N(s.x)}', f'Multiply: {s.e} = [[{N(s.v)}]]', f'Write the unit: [[{s.a}]]']
    def say(s): return f'Equal groups: I multiply {N(s.x)} by {s.y}.', f'{s.e} = [{N(s.v)}]. / The answer is [{s.a}].'
    def tools(s): return Mu.tools(s) + [TL('barmodel', mode='equal', groups=s.y, each=s.x, total='?', answer=s.v)] * (s.y < 13)
    def cards(s): return [('Read and color', f'There are {{o:{s.y}}} groups of {{b:{N(s.x)}}}. Equal groups: multiply.', lines((f'{s.y} groups', OR), (f'of {N(s.x)}', BL), z=32, y=56, g=48)), ('Multiply', f'{{b:{N(s.x)}}} × {{o:{s.y}}} = {{y:{N(s.v)}}}.', lm(s.x, s.y)), ('Write the unit', f'Look at the question again. The answer is {{y:{s.a}}}. {{g:✓}}', lines((s.a, '#111', 1), z=32, y=82))], f'Do not add {N(s.x)} + {s.y}. There are {s.y} <b>equal groups</b>.', f'“{s.y} groups of {N(s.x)} is {N(s.v)}. The answer is {s.a}.”'
S22 = [('A hall has {b} rows. Each row has {a} chairs.', 'How many chairs are there?', 'chairs'), ('A box has {a} pens. A shop has {b} boxes.', 'How many pens are there?', 'pens'), ('A bus has {a} seats. A school uses {b} buses.', 'How many seats are there?', 'seats'), ('One ball costs QR {a}. A club buys {b} balls.', 'How much does the club pay?', 'QR'),
       ('A tray holds {a} eggs. A farm fills {b} trays.', 'How many eggs are there?', 'eggs'), ('Noor reads {a} pages every day.', 'How many pages does Noor read in {b} days?', 'pages'), ('A page has {a} stickers. A book has {b} pages.', 'How many stickers are there?', 'stickers')]
S32 = [('A train has {a} seats. It makes {b} trips.', 'How many people can ride?', 'people'), ('A box has {a} nails. A shop has {b} boxes.', 'How many nails are there?', 'nails'), ('A truck drives {a} km every day.', 'How many km does the truck drive in {b} days?', 'km'), ('A bike costs QR {a}. A club buys {b} bikes.', 'How much does the club pay?', 'QR'),
       ('A book has {a} pages. A teacher has {b} copies.', 'How many pages are there?', 'pages'), ('A bakery makes {a} loaves every day.', 'How many loaves does the bakery make in {b} days?', 'loaves'), ('A farm fills {b} crates. Each crate has {a} dates.', 'How many dates are there?', 'dates')]
S42 = [('A factory makes {a} cups every day.', 'How many cups does the factory make in {b} days?', 'cups'), ('A plane flies {a} km on each trip.', 'How many km does the plane fly in {b} trips?', 'km'), ('A laptop costs QR {a}. A school buys {b} laptops.', 'How much does the school pay?', 'QR'), ('A stadium has {b} blocks. Each block has {a} seats.', 'How many seats are there?', 'seats'),
       ('A tank holds {a} L. A farm has {b} tanks.', 'How many L are in the tanks?', 'L'), ('A printer prints {a} pages every hour.', 'How many pages does the printer print in {b} hours?', 'pages'), ('A ship carries {b} boxes. Each box has {a} oranges.', 'How many oranges are there?', 'oranges')]


# ------------------------------------------------------------------ the area model
class Ar(Mu):
    title = 'Use an area model'
    def __init__(s, a, b): Mu.__init__(s, a, b); A, a0 = a // 10 * 10, a % 10; s.P = [(A, s.T), (a0, s.T), (A, s.o), (a0, s.o)]; s.V = [x * y for x, y in s.P]
    def key(s): return 'A', s.x, s.y
    def ok(s): return Mu.ok(s) and s.x > 20
    def how(s): return ['Split both numbers: draw 4 parts', 'Multiply each part: ' + ', '.join(f'[[{N(v)}]]' for v in s.V), f'Add the parts: [[{N(s.v)}]]']
    def say(s): return 'I split both numbers into tens and ones. / I find 4 parts. / Then I add.', f'{s.e} = [{N(s.v)}].'
    def tools(s): return [TL('areamodel', a=s.x, b=s.y, split='place'), TL('column', op='×', a=s.x, b=s.y, mode='steps')]
    def figs(s): return am(s.x, s.y, 0), am(s.x, s.y)
    def cards(s):
        V = s.V; return [('Split both numbers', f'{{b:{s.x}}} = {s.P[0][0]} + {s.P[1][0]}. {{o:{s.y}}} = {s.T} + {s.o}. Draw 4 parts.', am(s.x, s.y, 0)), ('Multiply each part', f'Side × side. {{b:{s.P[0][0]}}} × {{o:{s.T}}} = {N(V[0])}. Do all 4.', am(s.x, s.y)), ('Add the parts', f'{N(V[0])} + {V[1]} + {V[2]} + {V[3]} = {{y:{s.a}}}. {{g:✓}}', lines(*[(N(v), c) for v, c in zip(V, (BL, BL, OR, OR))], z=19, y=22, g=24) + f'<path d="M72 102H148" stroke="#111" stroke-width="2"/>' + lines((s.a, '#111', 1), z=22, y=126))], \
            f'There are <b>4 parts</b>. {N(V[0])} + {V[3]} is not enough.', f'“{s.P[0][0]} times {s.T}, {s.P[1][0]} times {s.T}, {s.P[0][0]} times {s.o}, {s.P[1][0]} times {s.o}. Then I add.”'
    def wrong(s): V = s.V; return (N(V[0] + V[3]), 'found only 2 of the 4 parts') if (s.x + s.y) % 2 else (N(s.v - V[1]), f'forgot the part {s.P[1][0]} × {s.T}')
class Part(Ar):
    """34 × 26 = 600 + 80 + ___ + 24"""
    title = 'Find the missing part'
    def __init__(s, a, b, i): Ar.__init__(s, a, b); s.i = i; s.a = N(s.V[i]); s.m = f'{s.P[i][0]} × {s.P[i][1]}'; s.t = f'{s.e} = ' + ' + '.join('___' if j == i else N(v) for j, v in enumerate(s.V))
    def key(s): return 'Pt', s.x, s.y
    def ok(s): return Ar.ok(s) and s.v < 5000
    def sum(s): return [f'{s.m} = ?', s.a, f'The missing part is {s.a}.']
    def how(s): P_ = [j for j in range(4) if j != s.i]; return [f'Draw the box: {s.x} = {s.P[0][0]} + [[{s.P[1][0]}]], {s.y} = {s.T} + [[{s.o}]]', f'Find the empty part: [[{s.m}]]', f'Multiply its 2 sides: {s.m} = [[{s.a}]]']
    def say(s): return 'I draw the box and write the parts I know. / 1 part is empty.', f'{s.m} = [{s.a}].'
    def tools(s): x, y = s.P[s.i]; return [TL('areamodel', a=x, b=y, split='place'), TL('column', op='×', a=max(x, y), b=min(x, y), mode='steps')] + ([TL('barmodel', mode='equal', groups=min(x, y), each=max(x, y), total='?', answer=x * y)] if min(x, y) < 13 else [])
    def figs(s): return am(s.x, s.y, 2, None, s.i), am(s.x, s.y, 2, [s.i])
    def cards(s):
        x, y = s.P[s.i]; return [('Draw the box', f'{{b:{s.x}}} = {s.P[0][0]} + {s.P[1][0]}. {{o:{s.y}}} = {s.T} + {s.o}.', am(s.x, s.y, 0)), ('Find the empty part', 'Write the 3 parts you know. 1 part is {r:?}.', am(s.x, s.y, 2, None, s.i)), ('Multiply its 2 sides', f'{{b:{x}}} × {{o:{y}}} = {{y:{s.a}}}. {{g:✓}}', am(s.x, s.y, 2, [s.i]))], f'Look at the <b>sides</b> of the empty part: {x} and {y}.', f'“The empty part is {x} times {y}. That is {s.a}.”'


# ------------------------------------------------------------------ quick ways
class Adj(Mu):
    """37 × 99 = 37 × 100 − 37"""
    title = 'Multiply by 99 or 101'
    def __init__(s, a, b): s.x, s.y = a, b; s.v = a * b; s.h = 100 if b > 60 else 50 if b > 40 else 20; s.d = b - s.h; s.a = N(s.v); s.e = f'{a} × {b}'; s.t = s.e + ' ='; s.f = a * s.h; s.g = a * abs(s.d); s.O = '+' if s.d > 0 else M; s.w = f'{abs(s.d)} group' + ('s' if abs(s.d) > 1 else '')
    def key(s): return 'J', s.x, s.y
    def ok(s): return s.x % 10
    def how(s): return [f'Find a near number: {s.y} = {s.h} {s.O} [[{abs(s.d)}]]', f'Multiply by {s.h}: {s.x} × {s.h} = [[{N(s.f)}]]', f'Add or subtract: {N(s.f)} {s.O} {s.g} = [[{s.a}]]']
    def say(s): return f'{s.y} is near {s.h}. / I multiply by {s.h}. / Then I ' + ('add' if s.d > 0 else 'subtract') + f' {s.w}.', f'{s.e} = [{s.a}].'
    def cv(s): return ([f'Write {s.x} × {s.h} on a card.', f'{"Add" if s.d > 0 else "Take away"} {s.w} of {s.x}.', 'Write the answer.'], [f'Draw a bar for {s.h} groups of {s.x}.', f'{"Draw" if s.d > 0 else "Cross out"} {s.w} {"more" if s.d > 0 else ""}'.strip() + '.', 'Write the answer.'])
    def tools(s): A, B = max(s.x, s.y), min(s.x, s.y); return [TL('areamodel', a=A, b=B, split='place'), TL('column', op='×', a=A, b=B, mode='steps')]
    def pic(s, two): W = 176; w = 26; o = rect(10, 46, W, 38, LB) + tx(98 if s.d > 0 else 86, 71, f'{s.h} × {s.x}' + (f' = {N(s.f)}' if two else ''), 17); return o + (rect(10 + W, 46, w, 38, LO, '+' + str(abs(s.d)), '#111', 14) if s.d > 0 else rect(10 + W - w, 46, w, 38, '#fff') + f'<path d="M{10 + W - w} 84l{w} -38" stroke="{RE}" stroke-width="3"/>') + (tx(110, 118, f'{N(s.f)} {s.O} {s.g} = {s.a}', 19) if two else tx(110, 118, f'{s.y} groups of {s.x}', 18))
    def figs(s): return s.pic(0), s.pic(1)
    def cards(s): return [('Find a near number', f'{{b:{s.y}}} is near {{o:{s.h}}}. It is {s.h}\u00a0{s.O}\u00a0{abs(s.d)}.', lines((str(s.y), BL), (f'= {s.h} {s.O} {abs(s.d)}', OR), z=34, y=56, g=48)), (f'Multiply by {s.h}', f'{s.x} × {{o:{s.h}}} = {{o:{N(s.f)}}}.', s.pic(0)), ('Add or subtract', f'{s.y} is {"more" if s.d > 0 else "less"} than {s.h}, so {"add" if s.d > 0 else "subtract"} {s.w} of {s.x}: {N(s.f)} {s.O} {s.g} = {{y:{s.a}}}. {{g:✓}}', s.pic(1))], f'{"Add" if s.d > 0 else "Take away"} <b>{s.w} of {s.x}</b>, not {abs(s.d)}.', f'“{s.x} times {s.h} is {N(s.f)}. Then I {"add" if s.d > 0 else "subtract"} {s.g}.”'
class FP(Mu):
    """235 × 8 = 235 × 2 × 4"""
    title = 'Use a factor pair'
    def __init__(s, a, b, f): s.x, s.y, s.f = a, b, f; s.g = b // f; s.v = a * b; s.m = a * f; s.a = N(s.v); s.e = f'{N(a)} × {b}'; s.t = s.e + ' ='
    def key(s): return 'F', s.y
    def ok(s): return s.x % 10 and s.y % s.f == 0 and s.f <= s.g < 10 and s.f > 1
    def how(s): return [f'Split the number: {s.y} = {s.f} × [[{s.g}]]', f'Multiply by {s.f}: {N(s.x)} × {s.f} = [[{N(s.m)}]]', f'Multiply by {s.g}: {N(s.m)} × {s.g} = [[{s.a}]]']
    def say(s): return f'{s.y} is {s.f} times {s.g}. / I multiply by {s.f}. / Then I multiply by {s.g}.', f'{s.e} = [{s.a}].'
    def cv(s): return ([f'Write {s.y} as {s.f} × {s.g} on cards.', f'Multiply {s.x} by {s.f}.', f'Multiply the answer by {s.g}.'], [f'Draw {s.f} bars of {s.x}. Find the total.', f'Make {s.g} groups like that.', 'Write the answer.'])
    def tools(s): return [TL('functionmachine', input=s.x, rules=[f'× {s.f}', f'× {s.g}'], output='?', answer=s.v)] + Mu.tools(s)
    def pic(s, two): return tx(110, 28, N(s.x), 26, BL) + arr(110, 34, 110, 54) + tx(146, 50, f'× {s.f}', 17, OR) + tx(110, 76, N(s.m) if two else '?', 26) + arr(110, 82, 110, 102) + tx(146, 98, f'× {s.g}', 17, OR) + (hl(68, 103, 84, 25) if two else '') + tx(110, 122, s.a if two else '?', 21)
    def figs(s): return s.pic(0), s.pic(1)
    def cards(s): return [('Split the number', f'{{o:{s.y}}} = {{o:{s.f}}} × {{o:{s.g}}}. This is a factor pair.', bond(110, 42, str(s.y), str(s.f), str(s.g), d=40, r=20, z=22)), (f'Multiply by {s.f}', f'{{b:{N(s.x)}}} × {{o:{s.f}}} = {N(s.m)}.', lines((f'{N(s.x)} × {s.f}', BL), (f'= {N(s.m)}', '#111'), z=30, y=56, g=48)), (f'Multiply by {s.g}', f'{N(s.m)} × {{o:{s.g}}} = {{y:{s.a}}}. {{g:✓}}', s.pic(1))], f'Split with ×, not with +. {s.y} is {s.f} <b>×</b> {s.g}.', f'“Times {s.f}, then times {s.g}. The answer is {s.a}.”'
class Hf(Mu):
    """48 × 5 = 48 × 10 ÷ 2; 46 × 50 = 46 × 100 ÷ 2"""
    title = 'Multiply by 5 or 50'
    def __init__(s, a, b): s.x, s.y = a, b; s.h = 2 * b; s.f = a * s.h; s.v = a * b; s.a = N(s.v); s.e = f'{N(a)} × {b}'; s.t = s.e + ' ='
    def key(s): return 'H', s.x, s.y
    def ok(s): return s.x % 10
    def how(s): return [f'Think: half of [[{s.h}]] is {s.y}', f'Multiply by {s.h}: {N(s.x)} × {s.h} = [[{N(s.f)}]]', f'Take half: {N(s.f)} ÷ 2 = [[{s.a}]]']
    def say(s): return f'{s.y} is half of {s.h}. / I multiply by {s.h}. / Then I take half.', f'{s.e} = [{s.a}].'
    def cv(s): return ([f'Write {s.x} × {s.h} on a card.', 'Share the answer into 2 equal parts.', 'Take 1 part.'], [f'Draw a bar for {s.x} × {s.h}.', 'Cut it in half.', 'Write 1 half.'])
    def tools(s): return [TL('functionmachine', input=s.x, rules=[f'× {s.h}', '÷ 2'], output='?', answer=s.v)] + Mu.tools(s)[:2]
    def pic(s, two): return top(10, 210, 40, f'{N(s.x)} × {s.h} = {N(s.f)}' if two else f'{N(s.x)} × {s.h}') + rect(10, 48, 100, 40, YE if two else LB, s.a if two else '?', '#111', 20) + rect(110, 48, 100, 40, '#fff', '' if not two else s.a, '#777', 20) + tx(60, 116, f'× {s.y}', 18, OR)
    def figs(s): return s.pic(0), s.pic(1)
    def cards(s): return [('Think: half', f'{{o:{s.y}}} is half of {{o:{s.h}}}.', bond(110, 42, str(s.h), str(s.y), str(s.y), d=40, r=21, z=20)), (f'Multiply by {s.h}', f'{{b:{N(s.x)}}} × {{o:{s.h}}} = {N(s.f)}.', s.pic(0)), ('Take half', f'{N(s.f)} ÷ 2 = {{y:{s.a}}}. {{g:✓}}', s.pic(1))], f'Do not stop at {N(s.f)}. That is {s.h} groups, not {s.y}.', f'“Times {s.h}, then half. The answer is {s.a}.”'


# ------------------------------------------------------------------ stories with 2 steps: a × b ± c, a × b ± c × d
class Two(St, Q):
    title = 'Solve a story with 2 steps'
    def __init__(s, a, b, c, d, st):
        s.x, s.y, s.c, s.d, s.st, s.o = a, b, c, d, st, st[3]; s.p = a * b; s.q_ = c * d if d else c; s.v = s.p + s.q_ if s.o == '+' else s.p - s.q_; s.O = '+' if s.o == '+' else M; s.a = unit(N(s.v), st[2]); s.nums = {'a': ('b', N(a)), 'b': ('b', str(b)), 'c': ('o', N(c)), 'd': ('o', str(d))}; s.e = f'{N(s.p)} {s.O} {N(s.q_)}'
    def key(s): return 'W2', s.x, s.y
    def ok(s): return s.v > 9 and s.x != s.c and s.y != s.d and (s.o == '+' or s.p > s.q_ * 1.2) and len({s.x, s.y, s.c, s.d}) == 4 and s.x % 10 and s.p > s.q_
    def sum(s): return [f'{s.e} = ?', N(s.v), f'The answer is {s.a}.']
    def how(s): return ['Read and color: 2 steps', f'Multiply first: {N(s.x)} × {s.y} = [[{N(s.p)}]]' + (f', {N(s.c)} × {s.d} = [[{N(s.q_)}]]' if s.d else ''), f'Add or subtract: {s.e} = [[{s.a}]]']
    def say(s): return ('I multiply 2 times. / Then I ' if s.d else 'First I multiply. / Then I ') + ('add.' if s.o == '+' else 'subtract.'), f'{s.e} = [{N(s.v)}]. / The answer is [{s.a}].'
    def cv(s): return (['Act it out with cards.', f'Make {s.y} groups of {s.x}. Write the total.', 'Now do the second step.'], [f'Draw a bar for {s.y} groups of {s.x}.', f'Draw a bar for {N(s.q_)}.', 'Join them.' if s.o == '+' else 'Find the difference.'])
    def tools(s): return [TL('column', op=s.o, a=s.p, b=s.q_, mode='steps'), TL('barmodel', mode='partwhole', whole='?', parts=[s.p, s.q_], answer=s.v) if s.o == '+' else TL('barmodel', mode='partwhole', whole=s.p, parts=[s.q_, '?'], answer=s.v)]
    def pic(s, two):
        W = 200; m = s.p + s.q_ if s.o == '+' else s.p; k = max(38, min(166, W * s.q_ / m)); f = lambda x, w, c, t: rect(x, 52, w, 38, c, t, "#111", round(min(20, w / (len(t) + .9) / .56), 1)); Z = lambda t: t if two else '?'
        return (f(10, W - k, B5, Z(N(s.p))) + f(10 + W - k, k, O5, N(s.q_) if two or not s.d else '?') + top(10, 210, 44, N(s.v) if two else '?', q=two)) if s.o == '+' else (top(10, 210, 44, Z(N(s.p)), c=BL) + f(10, k, O5, N(s.q_) if two or not s.d else '?') + rect(10 + k, 52, W - k, 38, YE if two else '#fff', Z(N(s.v)), '#111', 20))
    def figs(s): return s.pic(0), s.pic(1)
    def cards(s):
        A = f'{{b:{N(s.x)}}} × {{b:{s.y}}} = {{b:{N(s.p)}}}.'; B = f' {{o:{N(s.c)}}} × {{o:{s.d}}} = {{o:{N(s.q_)}}}.' if s.d else ''
        return [('Read and color', 'Color the numbers. Look for the {y:2 steps}.', lines((f'{N(s.x)} × {s.y}', BL), ('then ' + s.O, '#111'), (f'{N(s.c)} × {s.d}' if s.d else N(s.c), OR), z=26, y=38, g=40)), ('Multiply first', A + B, lines((f'{N(s.x)} × {s.y} = {N(s.p)}', BL), *([(f'{N(s.c)} × {s.d} = {N(s.q_)}', OR)] if s.d else []), z=25, y=56 if s.d else 78, g=48)), ('Add or subtract', f'Put together: add. Take away or compare: subtract. {s.e} = {{y:{N(s.v)}}}. The answer is {{y:{s.a}}}. {{g:✓}}', s.pic(1))], f'Do not stop at {N(s.p)}. Read the question again.', f'“{"First I multiply 2 times" if s.d else "First I multiply"}. Then I {"add" if s.o == "+" else "subtract"}.”'
T2 = [('A shop has {b} boxes of {a} pens. The shop sells {c} pens.', 'How many pens are left?', 'pens', '-'), ('A school buys {b} packs of {a} pencils and {c} more pencils.', 'How many pencils are there?', 'pencils', '+'), ('A hall has {b} rows of {a} chairs. {c} chairs are empty.', 'How many chairs are full?', 'chairs', '-'),
      ('{b} children raise QR {a} each. {d} teachers raise QR {c} each.', 'How much do they raise in all?', 'QR', '+'), ('A truck drives {a} km a day for {b} days. A van drives {c} km a day for {d} days.', 'How many km farther does the truck drive?', 'km', '-'), ('A farm fills {b} trays of {a} eggs. Then {c} eggs break.', 'How many eggs are left?', 'eggs', '-'), ('A club buys {b} balls for QR {a} each and {d} nets for QR {c} each.', 'How much does the club pay?', 'QR', '+')]


# ------------------------------------------------------------------ the lessons
def lesson(slug):
    p = Pick(slug); R, r = p.R, p.r; k = slug[3:]; two = lambda: R(12, 100); big = lambda s: s.v
    if k in ('solve-problems-with-multiplication',):
        g5 = slug[1] == '5'; hi = 100 if not g5 else 300
        def w(t): a = R(12, 95) if '{d}' not in t[0] or g5 else R(12, 60); b = R(6, 30) if g5 else R(4, 15); return Two(a, b, R(12, 60) if '{d}' in t[0] else R(25, 200), R(3, 12) if '{d}' in t[0] else 0, t)
        a = p.three(lambda: Adj(R(12, 100), r.choice([99, 99, 101, 98, 21, 19, 51] if g5 else [99, 99, 101, 21, 19])), lambda s: s.y == 99, order=lambda s: s.x, name='Multiply by a number near 100 or 20')
        if g5: b = p.three(lambda: (lambda z: Hf(R(12, 400) if z == 5 else R(12, 100), z))(r.choice([5, 50])), lambda s: s.y == 5 and s.x < 100 and s.x % 2 == 0, order=big); e = Hf
        else: b = p.three(lambda: (lambda z: FP(R(13, 260), z, r.choice([2, 3, 4])))(r.choice([6, 8, 9, 12, 14, 15, 16, 18])), lambda s: s.y == 8 and s.x > 100, lambda s: s.x < 100 or s.y < 10, order=big)
        return [a, b, p.stories('Solve a story with 2 steps', T2, w)], [prob(p(lambda: Adj(R(12, 100), 99))), prob(p(lambda: w(T2[2])))]
    if k.endswith('area-model'):
        f = lambda: Ar(R(21, 100), R(12, 100)); g = lambda: Part(R(21, 100), R(12, 60), r.choice([1, 2, 2, 1, 3, 0]))
        return [p.three(f, lambda s: s.v < 2000, order=big), p.three(g, lambda s: s.i in (1, 2) and s.v < 1500), p.right(f, lambda s: s.v < 2000)], [prob(p(f)), prob(p(g))]
    D = {'multiply-a-2-digit-number-by-a-2-digit-number': ((12, 100), S22), 'multiply-a-3-digit-number-by-a-2-digit-number': ((102, 1000), S32), 'multiply-a-4-digit-number-by-a-2-digit-number': ((1002, 9999), S42), 'multiply-up-to-a-4-digit-number-by-a-2-digit-number': ((102, 6000), S42)}[k]
    (lo, hi), S = D; up5 = slug[1] == '5'
    f = lambda: Mu(R(lo, hi) if not up5 or r.random() < .6 else R(102, 1000), R(21, 100)); st = lambda t: MuS(R(lo if not up5 else 1002, min(hi, 200 if hi == 100 else 700 if hi == 1000 else 4000)), R(12, 40) if hi > 100 else R(12, 60), t)
    return [p.three(f, lambda s: s.v < hi * 45 and s.y < 50, order=big), p.right(f, lambda s: s.y < 60 and (s.x + s.y) % 3), p.stories('Solve a story', S, st)], [prob(p(f)), prob(p(lambda: st(S[2])))]
L_ = ['g4-multiply-a-2-digit-number-by-a-2-digit-number', 'g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model', 'g4-multiply-a-3-digit-number-by-a-2-digit-number', 'g4-multiply-a-4-digit-number-by-a-2-digit-number', 'g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number', 'g4-solve-problems-with-multiplication', 'g5-solve-problems-with-multiplication']
def lessons(): return {s: out(s, *lesson(s)) for s in L_}
