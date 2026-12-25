"""Mastery Practice: multiply and divide by 10, 100 and 1,000, powers of 10 and multiples of 10, Grades 4 and 5 (9 lessons).
The place value pictures and the missing-number kinds (Pow, Start) come from decops.py; every number is a Decimal."""
from decimal import Decimal as D
import decops
from decops import n, pt
from gb_base import *
from gb_num import Pick

SUP = {1: '¹', 2: '²', 3: '³'}
W_ = {1: ('10', 'ten', 'tenth'), 2: ('100', 'hundred', 'hundredth'), 3: ('1,000', 'thousand', 'thousandth')}


def both(K): return re.sub(r'<[a-z]+ [^>]*' + OR + '[^>]*/>', '', K.table())      # the 2 numbers in the places, no arrow yet
class Ad(Q):
    """a kind of decops.py with the names that gb_base.py uses"""
    q = True
    def __init__(s, K): s.K = K; s.title = K.title; s.t = K.text(); s.a = K.a
    def key(s): return s.K.e
    def ok(s): return s.K.ok()
    def sum(s): return [s.K.sq(), s.a, s.K.fin() + '.']
    def how(s): K = s.K; return [f'Write both numbers: {n(K.x)} and {n(K.y)}', f'Count the places: [[{K.k}]] {"place" if K.k == 1 else "places"} {K.W}', f'Name the number: {K.pl} {K.W} is {K.o} [[{W_[K.k][0]}]]']
    def drawn(s): return both(s.K), 126
    def say(s): return s.K.say(), s.K.fin() + '.'
    def cv(s): return s.K.cv()
    def tools(s): return s.K.tools()
    def figs(s): return s.K.figs()
    def cards(s):
        K = s.K; c, *z = K.cards(); return [('Write both numbers', f'{{b:{n(K.x)}}} is first. {{r:{n(K.y)}}} is under it.', both(K)), ('Count the places', f'The digits moved {{o:{K.pl}}} to the {{y:{K.W}}}.', K.table()), c[2]], *z


class Ten(Q):
    q = True
    def __init__(s, x, k, o, exp=False):
        s.x, s.k, s.o = D(x), k, o; s.P = decops.Pow(x, k, o); s.y = s.P.y; s.a = n(s.y); s.p = f'10{SUP[k]}' if exp else W_[k][0]; s.exp = exp; s.X = n(s.x); s.t = f'{s.X} {o} {s.p} ='; s.W = s.P.W; s.pl = s.P.pl; s.back = '÷' if o == '×' else '×'
        s.title = ('Multiply' if o == '×' else 'Divide') + (' by a power of 10' if exp else ' by 10, 100 or 1,000')
    def key(s): return s.x, s.k, s.o
    def ok(s): return pt(s.y) < 4 and s.y < 1000000 and s.x % 10 + s.x != 0
    def sum(s): return [f'{s.X} {s.o} {W_[s.k][0]} = ?', s.a, f'{s.X} {s.o} {s.p} = {s.a}.']
    def how(s): return ([f'Read the exponent: {s.p} = [[{W_[s.k][0]}]]'] if s.exp else [f'Count the places: {s.o} {s.p} is [[{s.k}]]']) + [f'Move the digits: {s.pl} [[{s.W}]]', f'Write the answer: {s.X} {s.o} {s.p} = [[{s.a}]]']
    def say(s): return f'{s.o} {s.p}: the digits move {s.pl} to the {s.W}.', f'{s.X} {s.o} {s.p} = [{s.a}].'
    def cv(s): return ([f'Make {s.X} with number cards on a place value chart.', f'Move each card {s.pl} to the {s.W}.', 'Read the new number.'], ['Draw a place value chart.', f'Write {s.X} in it.', f'Draw arrows: {s.pl} to the {s.W}.'])
    def tools(s): return [TL('pvslide', n=s.X.replace(',', ''), op=s.o, by=10 ** s.k), s.P.ch()]
    def figs(s): return s.P.table(False), s.P.table()
    def pic0(s): return ''
    def cards(s):
        o, k = s.o, s.k; r = lambda j: (f'{o} 10{SUP[j]} : {j} place' if s.exp else f'{o} {W_[j][0]} : {j} place') + ('s' if j > 1 else '')
        zero = f'Empty places get a 0.' if (o == '×' and s.y == int(s.y) and s.y % 10 == 0) else 'The point does not move. The digits move.' if pt(s.x) or pt(s.y) else 'The digits get smaller places.'
        return [('Count the places' if not s.exp else 'Read the exponent', (f'{{o:{o} {s.p}}} moves the digits {{o:{s.pl}}} to the {{y:{s.W}}}.'), lines(*[(r(j), '#111', *([1] if j == k else [])) for j in (1, 2, 3)], z=22, y=36, g=42)), ('Move the digits', f'Every digit moves {{o:{s.pl}}} to the {{y:{s.W}}}.', s.P.table()), ('Write the answer', f'{zero} {{b:{s.X}}} {o} {{o:{s.p}}} = {{y:{s.a}}}. {{g:✓}}', lines((f'{s.X} {o} {s.p}', '#111'), (f'= {s.a}', '#111', 1), z=30, y=56, g=52))], \
            (f'10{SUP[k]} does not mean 10 × {k}. It is {" × ".join(["10"] * k)} = {W_[k][0]}.' if s.exp and k > 1 else f'{n(s.x)} and {n(s.x)}0 are the same. Move the <b>digits</b>, do not only write a 0.' if o == '×' and pt(s.x) else f'{f"Multiplying by {W_[k][0]} makes the number bigger" if o == "×" else f"Dividing by {W_[k][0]} makes the number smaller"}. The digits move <b>{s.W}</b>.'), f'“{"Times" if o == "×" else "Divided by"} {W_[k][0]}: the digits move {s.pl} {s.W}.”'
    def solve(s): return [f'Solve it yourself: {s.X} {s.o} {s.p} = [[{s.a}]]']
    def wrong(s):
        if s.o == '×' and pt(s.x) and s.k < 3: return f'{n(s.x)}{"0" * s.k}', 'only wrote ' + ('a 0' if s.k == 1 else 'two 0s') + ' at the end'
        j = s.k - 1 if s.k > 1 else 2; return n(s.x * 10 ** j if s.o == '×' else s.x / 10 ** j), f'moved the digits {j} place{"s" if j > 1 else ""}, not {s.k}'
class Size(Ten):
    """10 times the size, one-tenth the size"""
    q = 'm'
    def __init__(s, x, k, o): Ten.__init__(s, x, k, o); s.w = f'{W_[k][0]} times the size of' if o == '×' else f'one-{W_[k][2]} the size of'; s.t = f'What is {s.w} {s.X}?'; s.title = 'Find 10 times the size' if o == '×' else 'Find one-tenth the size'
    def key(s): return 'Z', s.x, s.k, s.o
    def sum(s): return [f'{s.X} {s.o} {s.p} = ?', s.a, f'The answer is {s.a}.']
    def how(s): return [f'Read the words: {s.w[:-12].strip()} means {s.o} [[{s.p}]]', f'Move the digits: {s.pl} [[{s.W}]]', f'Write the answer: {s.X} {s.o} {s.p} = [[{s.a}]]']
    def say(s): return f'{up(s.w[:-3])} means {"times" if s.o == "×" else "divide by"} {s.p}. / The digits move {s.pl} to the {s.W}.', f'{s.X} {s.o} {s.p} = [{s.a}].'
    def cards(s):
        c, b, y = Ten.cards(s); return [('Read the words', f'{{o:{s.w[:-3].replace("the size", "").strip()}}} the size means {{o:{s.o} {s.p}}}.', lines((s.w[:-12].strip(), OR), ('means', '#111'), (f'{s.o} {s.p}', '#111', 1), z=27, y=36, g=42)), c[1], ('Write the answer', f'{{b:{s.X}}} {s.o} {{o:{s.p}}} = {{y:{s.a}}}. {{g:✓}}', c[2][2])], (f'{W_[s.k][0]} times the size is <b>not</b> {W_[s.k][0]} more. {s.X} + {W_[s.k][0]} is not the answer.' if s.o == '×' else f'One-{W_[s.k][2]} the size is <b>smaller</b>. Divide, do not multiply.'), f'“{up(s.w)} {s.X} is {s.a}.”'
class Many(Ten):
    """How many hundreds are in 5,200?"""
    q = 'm'; title = 'How many tens or hundreds?'
    def __init__(s, x, k): Ten.__init__(s, x, k, '÷'); s.u = W_[k][1]; s.t = f'How many {s.u}s are in {s.X}?'; s.a = n(s.y); s.title = Many.title
    def key(s): return 'H', s.x, s.k
    def sum(s): return [f'{s.X} ÷ {s.p} = ?', s.a, f'There are {s.a} {s.u}s in {s.X}.']
    def how(s): return [f'Know the size: 1 {s.u} is [[{s.p}]]', f'Divide by {s.p}: {s.X} ÷ {s.p} = [[{s.a}]]', f'Check: {s.a} × {s.p} = [[{s.X}]]']
    def say(s): return f'I count by {s.u}s. / I divide by {s.p}.', f'There are [{s.a}] {s.u}s in {s.X}.'
    def figs(s): return lines((s.X, BL), (f'How many {s.p}s?', OR), z=32, y=54, g=46), s.P.table()
    def cards(s): return [('Know the size', f'1 {s.u} is {{o:{s.p}}}. How many {{o:{s.p}s}} are in {{b:{s.X}}}?', lines((s.X, BL), (f'How many {s.p}s?', OR), z=32, y=62, g=50)), (f'Divide by {s.p}', f'The digits move {{o:{s.pl}}} to the {{y:right}}.', s.P.table()), ('Check', f'{{y:{s.a}}} × {{o:{s.p}}} = {{b:{s.X}}}. So there are {{y:{s.a} {s.u}s}}. {{g:✓}}', lines((f'{s.a} {s.u}s', '#111', 1), (f'= {s.X}', BL), z=28, y=56, g=50))], f'Do not read only 1 digit. All of {s.X} is made of {s.u}s.', f'“{s.X} is {s.a} {s.u}s.”'
class Chain(Q):
    """24 × 1,000 ÷ 100"""
    q = True; title = 'Multiply, then divide'
    def __init__(s, x, j, k, o='×'): s.x, s.j, s.k = D(x), j, k; s.o = o; s.O = '÷' if o == '×' else '×'; f = lambda v, i, p: v * 10 ** i if p == '×' else v / 10 ** i; s.m = f(s.x, j, o); s.y = f(s.m, k, s.O); s.a = n(s.y); s.A, s.B = W_[j][0], W_[k][0]; s.X = n(s.x); s.t = f'{s.X} {o} {s.A} {s.O} {s.B} ='
    def key(s): return 'Ch', s.x
    def ok(s): return s.j != s.k and s.m == int(s.m) and s.y == int(s.y) and s.y < 100000 and s.m < 1000000
    def sum(s): return [f'{n(s.m)} {s.O} {s.B} = ?', s.a, f'{s.t} {s.a}.']
    def how(s): return [f'Do the first part: {s.X} {s.o} {s.A} = [[{n(s.m)}]]', f'Do the second part: {n(s.m)} {s.O} {s.B} = [[{s.a}]]', f'Check: {s.a} {s.o} {s.B} = [[{n(s.m)}]]']
    def say(s): return 'I work from left to right.', f'{n(s.m)} {s.O} {s.B} = [{s.a}].'
    def cv(s): return ([f'Make {s.X} with number cards on a place value chart.', f'Do {s.o} {s.A}. Then do {s.O} {s.B}.', 'Read the number at the end.'], [f'Write {s.X}.', f'Draw an arrow {s.o} {s.A} and an arrow {s.O} {s.B}.', 'Write the number after each arrow.'])
    def tools(s): return [TL('pvslide', n=n(s.m).replace(',', ''), op=s.O, by=10 ** s.k), TL('functionmachine', input=int(s.x), rules=[f'{s.o} {10 ** s.j}', f'{s.O} {10 ** s.k}'], output='?', answer=int(s.y))]
    def flow(s, k):
        o = lines((s.X, BL), z=26, y=30); 
        for i, (r, v) in enumerate((((s.o, s.A), s.m), ((s.O, s.B), s.y))):
            if i < k: y = 36 + i * 46; o += arr(110, y, 110, y + 20) + tx(158, y + 17, f'{r[0]} {r[1]}', 17, OR) + lines((n(v), '#111', *([1] if i else [])), z=26, y=y + 44)
        return o
    def figs(s): return s.flow(0), s.flow(2)
    def cards(s): return [('Do the first part', f'{{b:{s.X}}} {s.o} {{o:{s.A}}} = {n(s.m)}. The digits move {s.j} place{"s" * (s.j > 1)} left.' if s.o == '×' else f'{{b:{s.X}}} ÷ {{o:{s.A}}} = {n(s.m)}. The digits move {s.j} place{"s" * (s.j > 1)} right.', decops.Pow(s.x, s.j, s.o).table()), ('Do the second part', f'{n(s.m)} {s.O} {{o:{s.B}}} = {{y:{s.a}}}. The digits move {s.k} place{"s" * (s.k > 1)} ' + ('right.' if s.O == '÷' else 'left.'), decops.Pow(s.m, s.k, s.O).table()), ('Check', f'Go back: {{y:{s.a}}} {s.o} {{o:{s.B}}} = {n(s.m)}. {{g:✓}}', lines((f'{s.a} {s.o} {s.B}', '#111'), (f'= {n(s.m)}', '#111', 1), z=30, y=56, g=52))], f'Do not stop at {n(s.m)}. There are 2 steps.', f'“First {s.o} {s.A}. Then {s.O} {s.B}. The answer is {s.a}.”'
class Exp(Q):
    """4.5 × 10ⁿ = 450: the missing exponent"""
    q = True; title = 'Find the missing exponent'
    def __init__(s, x, k, o): s.x, s.k, s.o = D(x), k, o; s.P = s.K = decops.Pow(x, k, o); s.y = s.P.y; s.a = str(k); s.X, s.Y = n(s.x), n(s.y); s.W, s.pl = s.P.W, s.P.pl; s.t = f'{s.X} {o} 10ⁿ = {s.Y}. Find n.'
    def key(s): return 'E', s.x, s.k, s.o
    def ok(s): return pt(s.y) < 4 and s.y < 100000
    def sum(s): return [f'{s.X} {s.o} ? = {s.Y}', W_[s.k][0], f'{W_[s.k][0]} = 10{SUP[s.k]}, so n = {s.k}.']
    def how(s): return [f'Write both numbers: {s.X} and {s.Y}', f'Count the places: [[{s.k}]] {"place" if s.k == 1 else "places"} {s.W}', f'Write the exponent: n = [[{s.k}]]']
    drawn = Ad.drawn
    def say(s): return f'The digits moved {s.pl} to the {s.W}. / The exponent tells how many places.', f'n = [{s.k}].'
    def cv(s): return s.P.cv()
    def tools(s): return s.P.tools()
    def figs(s): return s.P.table(False), s.P.table()
    def cards(s): return [('Write both numbers', f'{{b:{s.X}}} is first. {{r:{s.Y}}} is under it.', both(s.P)), ('Count the places', f'The digits moved {{o:{s.pl}}} to the {{y:{s.W}}}.', s.P.table()), ('Write the exponent', f'{{o:{s.pl}}} means the exponent is {{y:{s.k}}}. {{g:✓}}', tx(92, 88, 10, 56) + hl(126, 26, 28, 34) + tx(140, 54, s.k, 30, RE))], 'The exponent is the number of <b>places</b>. Do not write 10, 100 or 1,000.', f'“{up(s.pl)}, so the exponent is {s.k}.”'
class TenS(St, Ten):
    title = 'Solve a story'
    def __init__(s, x, k, o, st): Ten.__init__(s, x, k, o); s.st = st; s.a = unit(n(s.y), st[2]); s.nums = {'a': ('b', s.X), 'p': ('o', s.p)}; s.title = TenS.title
    def key(s): return 'St', s.x, s.k, s.o
    def sum(s): return [f'{s.X} {s.o} {s.p} = ?', n(s.y), f'The answer is {s.a}.']
    def how(s): return [f'Read and color {s.X} and {s.p}.', f'{"Multiply" if s.o == "×" else "Divide"}: {s.X} {s.o} {s.p} = [[{n(s.y)}]]', f'Write the unit: [[{s.a}]]']
    def why(s): return ('There are 10 times as many' if s.o == '×' else 'I share or change to a bigger unit')
    def say(s): return ('The groups are equal, / so I multiply.' if s.o == '×' else 'I make equal groups, / so I divide.'), f'{s.X} {s.o} {s.p} = [{n(s.y)}]. / The answer is [{s.a}].'
    def cards(s): return [('Read and color', f'Color {{b:{s.X}}} and {{o:{s.p}}}. Color the {{y:question}}.', lines((s.X, BL), (s.p, OR), z=36, y=58, g=52)), ('Multiply' if s.o == '×' else 'Divide', f'The digits move {{o:{s.pl}}} to the {{y:{s.W}}}.', s.P.table()), ('Write the unit', f'Look at the question again. The answer is {{y:{s.a}}}. {{g:✓}}', lines((s.a, '#111', 1), z=34, y=84))], f'Do not {"divide" if s.o == "×" else "multiply"}. The answer must be {"bigger" if s.o == "×" else "smaller"} than {s.X}.', f'“{s.X} {s.o} {s.p} = {n(s.y)}. The answer is {s.a}.”'
MS = [(2, ('A rope is {a} m long. 1 m is {p} cm.', 'How long is the rope in cm?', 'cm')), (3, ('A bag of rice has a mass of {a} kg. 1 kg is {p} g.', 'How many g are in the bag?', 'g')), (1, ('A box has {a} pens. A shop has {p} boxes.', 'How many pens are there?', 'pens')), (2, ('One ticket costs QR {a}. A school buys {p} tickets.', 'How much does the school pay?', 'QR')), (1, ('A pack has {a} stickers. Reem buys {p} packs.', 'How many stickers does Reem buy?', 'stickers')), (3, ('A tank holds {a} L of water. 1 L is {p} ml.', 'How many ml does it hold?', 'ml')), (2, ('A box has {a} dates. A truck carries {p} boxes.', 'How many dates are there?', 'dates'))]
DS = [(2, ('A rope is {a} cm long. {p} cm is 1 m.', 'How long is the rope in m?', 'm')), (1, ('A school puts {a} pens in boxes of {p}.', 'How many boxes are there?', 'boxes')), (3, ('A bag of flour has a mass of {a} g. {p} g is 1 kg.', 'How many kg are in the bag?', 'kg')), (2, ('{p} tickets cost QR {a}.', 'How much does each ticket cost?', 'QR')), (1, ('A farm packs {a} eggs in trays of {p}.', 'How many trays are there?', 'trays')), (3, ('A tank has {a} ml of water. {p} ml is 1 L.', 'How many L are in the tank?', 'L')), (2, ('A wall is {a} cm long. {p} cm is 1 m.', 'How long is the wall in m?', 'm'))]


# ------------------------------------------------------------------ multiples of 10: 7 × 500, 300 × 90, 4,200 ÷ 70
UN_ = {0: 'ones', 1: 'tens', 2: 'hundreds', 3: 'thousands', 4: 'ten thousands'}
def one(k, p): return f'{k} {UN_[p]}' if k != 1 else f'{k} {UN_[p][:-1]}'
class Mu(Q):
    """i × 10^p times j × 10^q. two: in 2 steps (× 9, then × 10); else with a basic fact"""
    q = True
    def __init__(s, i, p, j, q, two): s.i, s.p, s.j, s.k, s.two = i, p, j, q, two; s.A, s.B = i * 10 ** p, j * 10 ** q; s.f = i * j; s.z = p + q; s.v = s.A * s.B; s.a = N(s.v); s.e = f'{N(s.A)} × {N(s.B)}'; s.t = s.e + ' ='; s.title = 'Multiply in 2 steps' if two else 'Use a fact to multiply'
    def key(s): return 'Mu', min(s.A, s.B), max(s.A, s.B)
    def ok(s): return s.v < 100000 and s.i > 1 and s.j > 1 and (not s.two or s.k > 0) and s.z > 0 and s.z < 5
    def sum(s): return [f'{s.e} = ?', s.a, f'{s.e} = {s.a}.']
    def how(s):
        if s.two: T_ = N(10 ** s.k); return [f'Split the number: {N(s.B)} is {s.j} × [[{T_}]]', f'Multiply by {s.j}: {N(s.A)} × {s.j} = [[{N(s.A * s.j)}]]', f'Multiply by {T_}: {N(s.A * s.j)} × {T_} = [[{s.a}]]']
        return [f'Find the fact: {s.i} × {s.j} = [[{s.f}]]', f'Use place value: {one(s.i, s.p)} × {one(s.j, s.k) if s.k else s.j} = {s.f} [[{UN_[s.z]}]]', f'Write the number: {s.e} = [[{s.a}]]']
    def say(s): return (f'{N(s.B)} is {s.j} times {N(10 ** s.k)}. / I multiply by {s.j}, then by {N(10 ** s.k)}.' if s.two else f'I know {s.i} × {s.j} = {s.f}. / Here it is {s.f} {UN_[s.z]}.'), f'{s.e} = [{s.a}].'
    def cv(s): return ([f'Make {s.i} × {s.j} with counters.', 'Now each counter is worth more. Use place value counters.', f'Count {s.f} {UN_[s.z]}.'], [f'Write the fact {s.i} × {s.j} = {s.f}.', f'Write the units: {UN_[s.z]}.', f'Write {s.a}.'])
    def tools(s):
        a, b = max(s.A, s.B), min(s.A, s.B); t = [TL('areamodel', a=a, b=b, split='place')]
        if b < 10: t += [TL('barmodel', mode='equal', groups=b, each=a, total='?', answer=s.v), TL('column', op='×', a=a, b=b, mode='steps')]
        else: t += [TL('column', op='×', a=a, b=b, mode='steps')] if b < 100 else []
        return t if len(t) > 1 else t + [TL('pvslide', n=s.v // 10 ** s.z if s.z < 4 else s.v // 1000, op='×', by=10 ** min(3, s.z))]
    def step(s, k):
        if s.two: T_ = N(10 ** s.k); L = [(s.e, '#111'), (f'{N(s.A)} × {s.j} = {N(s.A * s.j)}', BL), (f'{N(s.A * s.j)} × {T_} = {s.a}', '#111', 1)]
        else: L = [(s.e, '#111'), (f'{s.i} × {s.j} = {s.f}', BL), (f'{s.f} {UN_[s.z]} = {s.a}', '#111', 1)]
        return lines(*L[:k], z=25, y=34, g=42)
    def figs(s): return s.step(1), s.step(3)
    def cards(s):
        if s.two:
            T_ = N(10 ** s.k); X = s.A * s.j
            return [('Split the number', f'{{o:{N(s.B)}}} is {{o:{s.j}}} × {{r:{T_}}}.', bond(110, 34, N(s.B), s.j, T_, OR, OR, RE, 46, 26, 16).replace(YE, LO)), (f'Multiply by {s.j}', f'{{b:{N(s.A)}}} × {{o:{s.j}}} = {N(X)}.', lines((f'{N(s.A)} × {s.j}', BL), (f'= {N(X)}', '#111'), z=30, y=58, g=48)), (f'Multiply by {T_}', f'{N(X)} × {{r:{T_}}} = {{y:{s.a}}}. The digits move {s.k} place{"s" * (s.k > 1)} left. {{g:✓}}', lines((f'{N(X)} × {T_}', '#111'), (f'= {s.a}', '#111', 1), z=30, y=58, g=52))], f'Do not stop at {N(X)}. Do <b>both</b> steps.', f'“Times {s.j}, then times {T_}. The answer is {s.a}.”'
        return [('Find the fact', f'Think {{b:{s.i}}} × {{o:{s.j}}} = {{y:{s.f}}}.', array(min(s.i, s.j), max(s.i, s.j), 6, 100) + tx(110, 130, f'{s.i} × {s.j} = {s.f}', 20)), ('Use place value', f'{{b:{one(s.i, s.p)}}} × {{o:{one(s.j, s.k) if s.k else s.j}}} = {{y:{s.f} {UN_[s.z]}}}.', lines((one(s.i, s.p), BL), (f'× {one(s.j, s.k) if s.k else s.j}', OR), (f'= {s.f} {UN_[s.z]}', '#111', 1), z=24, y=36, g=42)), ('Write the number', f'{s.f} {UN_[s.z]} is {{y:{s.a}}}. {{g:✓}}', lines((s.e, '#111'), (f'= {s.a}', '#111', 1), z=30, y=56, g=52))], f'{s.e} is <b>not</b> {N(s.v // 10)}. It is {s.f} {UN_[s.z]}.', f'“{s.i} times {s.j} is {s.f}. So it is {s.f} {UN_[s.z]}: {s.a}.”'
    def solve(s): return [f'Solve it yourself: {s.e} = [[{s.a}]]']
    def wrong(s): return N(s.v // 10), 'lost a zero'
class Dv(Q):
    """f × 10^(z) ÷ (j × 10^q)"""
    q = True
    def __init__(s, i, j, z, q, two): s.i, s.j, s.z, s.k, s.two = i, j, z, q, two; s.f = i * j; s.A, s.B = s.f * 10 ** z, j * 10 ** q; s.v = s.A // s.B; s.m = s.A // 10 ** q; s.a = N(s.v); s.e = f'{N(s.A)} ÷ {N(s.B)}'; s.t = s.e + ' ='; s.title = 'Divide in 2 steps' if two else 'Use a fact to divide'
    def key(s): return 'Dv', s.A, s.B
    def ok(s): return s.A < 100000 and s.i > 1 and s.j > 1 and s.z >= s.k and s.z > 0 and (s.k > 0 or not s.two)
    def sum(s): return [f'{s.e} = ?', s.a, f'{s.e} = {s.a}.']
    def how(s):
        T_ = N(10 ** s.k)
        if s.two: return [f'Split the number: {N(s.B)} is {s.j} × [[{T_}]]', f'Divide by {T_}: {N(s.A)} ÷ {T_} = [[{N(s.m)}]]', f'Divide by {s.j}: {N(s.m)} ÷ {s.j} = [[{s.a}]]']
        if s.k: return [f'Find the fact: {s.f} ÷ {s.j} = [[{s.i}]]', f'Use place value: {s.e} is the same as {N(s.m)} ÷ [[{s.j}]]', f'Write the number: {s.e} = [[{s.a}]]']
        return [f'Find the fact: {s.f} ÷ {s.j} = [[{s.i}]]', f'Use place value: {s.f} {UN_[s.z]} ÷ {s.j} = {s.i} [[{UN_[s.z]}]]', f'Write the number: {s.e} = [[{s.a}]]']
    def say(s): return (f'{N(s.B)} is {s.j} times {N(10 ** s.k)}. / I divide by {N(10 ** s.k)}, then by {s.j}.' if s.two else f'I know {s.f} ÷ {s.j} = {s.i}. / Then I look at the zeros.'), f'{s.e} = [{s.a}].'
    def cv(s): return ([f'Make {N(s.A)} with place value counters.', f'Make groups of {N(s.B)}.' if s.k else f'Share between {s.B} groups.', 'Count what you find.'], [f'Write the fact {s.f} ÷ {s.j} = {s.i}.', f'Write {s.e} under it.', 'Look at the zeros.'])
    def tools(s): return ([TL('column', op='÷', a=s.A, b=s.B, layout='short' if s.B < 13 else 'long')] if s.B < 100 else [TL('barmodel', mode='group', total=s.A, each=s.B, groups='?', answer=s.v)] if s.v < 13 else []) + ([TL('areamodel', mode='divide', area=s.A, b=s.B, a='?', answer=s.v)]) + ([TL('barmodel', mode='share', total=s.A, groups=s.B, each='?', answer=s.v)] if s.B < 13 else [])
    def step(s, k):
        T_ = N(10 ** s.k); L = [(s.e, '#111'), (f'{N(s.A)} ÷ {T_} = {N(s.m)}', BL), (f'{N(s.m)} ÷ {s.j} = {s.a}', '#111', 1)] if s.two or s.k else [(s.e, '#111'), (f'{s.f} ÷ {s.j} = {s.i}', BL), (f'{one(s.i, s.z)} = {s.a}', '#111', 1)]
        return lines(*L[:k], z=25, y=34, g=42)
    def figs(s): return s.step(1), s.step(3)
    def cards(s):
        T_ = N(10 ** s.k)
        if s.two: return [('Split the number', f'{{o:{N(s.B)}}} is {{o:{s.j}}} × {{r:{T_}}}.', bond(110, 34, N(s.B), s.j, T_, OR, OR, RE, 46, 26, 16).replace(YE, LO)), (f'Divide by {T_}', f'{{b:{N(s.A)}}} ÷ {{r:{T_}}} = {N(s.m)}. The digits move {s.k} place{"s" * (s.k > 1)} right.', lines((f'{N(s.A)} ÷ {T_}', BL), (f'= {N(s.m)}', '#111'), z=30, y=58, g=48)), (f'Divide by {s.j}', f'{N(s.m)} ÷ {{o:{s.j}}} = {{y:{s.a}}}. {{g:✓}}', lines((f'{N(s.m)} ÷ {s.j}', '#111'), (f'= {s.a}', '#111', 1), z=30, y=58, g=52))], f'Do not stop at {N(s.m)}. Do <b>both</b> steps.', f'“Divide by {T_}, then by {s.j}. The answer is {s.a}.”'
        return [('Find the fact', f'Think {{b:{s.f}}} ÷ {{o:{s.j}}} = {{y:{s.i}}}.', array(s.j, s.i, 6, 100) + tx(110, 130, f'{s.f} ÷ {s.j} = {s.i}', 20)), ('Use place value', f'{{b:{s.f} {UN_[s.z]}}} ÷ {{o:{s.j}}} = {{y:{one(s.i, s.z)}}}.', lines((f'{s.f} {UN_[s.z]}', BL), (f'÷ {s.j}', OR), (f'= {one(s.i, s.z)}', '#111', 1), z=24, y=36, g=42)), ('Write the number', f'{one(s.i, s.z)} is {{y:{s.a}}}. Check: {s.a} × {s.B} = {N(s.A)}. {{g:✓}}', lines((s.e, '#111'), (f'= {s.a}', '#111', 1), z=30, y=56, g=52))], f'{s.e} is <b>not</b> {s.i}. The {s.f} is {s.f} {UN_[s.z]}.', f'“{s.f} divided by {s.j} is {s.i}. So {s.f} {UN_[s.z]} divided by {s.j} is {s.i} {UN_[s.z]}.”'
class MuS(St, Mu):
    title = 'Solve a story'
    def __init__(s, i, p, j, q, st): Mu.__init__(s, i, p, j, q, False); s.st = st; s.a = unit(N(s.v), st[2]); s.nums = {'a': ('b', N(s.A)), 'b': ('o', N(s.B))}; s.title = MuS.title
    def sum(s): return [f'{s.e} = ?', N(s.v), f'The answer is {s.a}.']
    def how(s): return [f'Read and color {N(s.A)} and {N(s.B)}.', f'Use a fact: {s.i} × {s.j} = [[{s.f}]], so {s.e} = [[{N(s.v)}]]', f'Write the unit: [[{s.a}]]']
    def say(s): return 'The groups are equal, / so I multiply.', f'{s.e} = [{N(s.v)}]. / The answer is [{s.a}].'
    def figs(s): return lines((s.e, '#111'), z=30, y=70), lines((s.e, '#111'), (f'{s.i} × {s.j} = {s.f}', BL), (f'= {N(s.v)}', '#111', 1), z=25, y=34, g=42)
    def cards(s): return [('Read and color', f'Color {{b:{N(s.A)}}} and {{o:{N(s.B)}}}. Equal groups: multiply.', lines((N(s.A), BL), (f'{N(s.B)} groups', OR), z=32, y=58, g=50)), ('Use a fact', f'{{b:{s.i}}} × {{o:{s.j}}} = {s.f}. So {s.e} = {{y:{N(s.v)}}}.', lines((f'{s.i} × {s.j} = {s.f}', BL), (f'{s.e}', '#111'), (f'= {N(s.v)}', '#111', 1), z=25, y=36, g=42)), ('Write the unit', f'Look at the question again. The answer is {{y:{s.a}}}. {{g:✓}}', lines((s.a, '#111', 1), z=34, y=84))], f'Do not stop at {s.f}. The numbers have zeros.', f'“{s.i} times {s.j} is {s.f}. The answer is {s.a}.”'
ZS = [('A bus has {a} seats. A school uses {b} buses.', 'How many seats are there?', 'seats'), ('One box has {a} pencils. A shop has {b} boxes.', 'How many pencils are there?', 'pencils'), ('A hall has {b} rows. Each row has {a} chairs.', 'How many chairs are there?', 'chairs'), ('A game costs QR {a}. A school buys {b} games.', 'How much does the school pay?', 'QR'), ('A baker makes {a} loaves every day.', 'How many loaves does the baker make in {b} days?', 'loaves'), ('One page has {a} words. A book has {b} pages.', 'How many words are there?', 'words'), ('A farm packs {b} crates. Each crate has {a} eggs.', 'How many eggs are there?', 'eggs')]


def lesson(slug):
    p = Pick(slug); R, r = p.R, p.r; g5 = slug[1] == '5'; k3 = lambda: r.choice([1, 2, 2, 3]); d = lambda v, q: D(v) / 10 ** q
    w = lambda: R(3, 100) if r.random() < .75 else R(101, 700); dc = lambda: (lambda v, q: d(v, q) if v % 10 else None)(R(11, 1000), r.choice([1, 1, 2, 2, 3]))
    x_ = lambda f: (lambda v: f(v) if v is not None else None)
    if slug == 'g4-multiply-by-10-100-and-1000':
        f = lambda: Ten(w(), k3(), '×'); g = lambda: Ad(decops.Pow(w(), k3(), '×')); st = {id(t[1]): t[0] for t in MS}
        return [p.three(f, lambda s: s.k == 2 and 9 < s.x < 100 and s.x % 10), p.three(g, lambda s: s.K.k == 2 and 9 < s.K.x < 100), p.stories('Solve a story', [t[1] for t in MS], lambda t: TenS(R(3, 16) if st[id(t)] == 3 else R(12, 60), st[id(t)], '×', t), lambda s: s.x % 10 or s.x > 9)], [prob(p(f)), prob(p(g))]
    if slug == 'g4-divide-by-10-100-and-1000':
        def y(): k = k3(); return w() * 10 ** k * (10 if r.random() < .25 else 1), k
        f = lambda: (lambda a: Ten(a[0], a[1], '÷'))(y()); g = lambda: Ad((lambda a: decops.Pow(a[0], a[1], '÷'))(y())); st = {id(t[1]): t[0] for t in DS}; lim = lambda s: (s.K.x if hasattr(s, 'K') else s.x) < 100000
        return [p.three(f, lambda s: s.k == 2 and 1000 < s.x < 10000, lim), p.three(g, lambda s: s.K.k == 2 and 1000 < s.K.x < 10000, lim), p.stories('Solve a story', [t[1] for t in DS], lambda t: TenS((R(2, 10) if st[id(t)] == 3 else R(4, 60)) * 10 ** st[id(t)], st[id(t)], '÷', t))], [prob(p(f, lim)), prob(p(g, lim))]
    if slug == 'g4-powers-of-10':
        f = lambda: Size(R(12, 3000), 1 if r.random() < .7 else 2, '×'); g = lambda: Size(R(12, 900) * 10, 1, '÷'); h = lambda: Many(R(12, 99) * r.choice([10, 100, 100]) * r.choice([1, 1, 10]), r.choice([1, 2, 2])); hk = lambda s: s.y == int(s.y) and s.y < 1000 and s.x < 10000
        return [p.three(f, lambda s: s.k == 1 and 100 < s.x < 1000), p.three(g, lambda s: 1000 < s.x < 10000), p.three(h, lambda s: s.k == 2 and s.x > 999, hk)], [prob(p(f)), prob(p(g))]
    if slug == 'g5-multiply-by-10-100-and-1000':
        f = lambda: x_(lambda v: Ten(v, k3(), '×'))(dc()); g = lambda: Ad((lambda v: decops.Pow(v, k3(), '×'))(dc() or D('2.5'))); q = lambda s: s.x > D('.02')
        return [p.three(f, lambda s: s.k == 2 and pt(s.x) == 1 and s.x > 1, q), p.three(g, lambda s: s.K.k == 2 and pt(s.K.x) == 1 and s.K.x > 1), p.right(f, lambda s: s.k == 1 and pt(s.x) == 1, q)], [prob(p(f, q)), prob(p(g))]
    if slug == 'g5-divide-by-10-100-and-1000':
        z = lambda: r.choice([R(3, 100), R(101, 999), D(R(11, 99)) / 10]); f = lambda: Ten(z(), k3(), '÷'); g = lambda: Ad(decops.Pow(z(), k3(), '÷')); st = lambda s: (s.K.x if hasattr(s, 'K') else s.x) % 10 != 0
        return [p.three(f, lambda s: s.k == 2 and 100 < s.x < 1000, st), p.three(g, lambda s: s.K.k == 2 and 100 < s.K.x, st), p.right(f, lambda s: s.k == 2 and s.x > 100, st)], [prob(p(f, st)), prob(p(g, st))]
    if slug == 'g5-powers-of-10':
        f = lambda: Ten(R(12, 900), k3(), '×') if r.random() < .5 else (lambda k: Ten(R(12, 900) * 10 ** k, k, '÷'))(k3()); g = lambda: Size(R(12, 900), k3(), '×') if r.random() < .5 else (lambda k: Size(R(12, 700) * 10 ** k, k, '÷'))(k3())
        h = lambda: Chain(R(12, 99), r.choice([2, 3, 3]), r.choice([1, 2]), '×') if r.random() < .6 else Chain(R(2, 99) * 100, r.choice([1, 2]), r.choice([1, 2, 3]), '÷'); a = p.three(f, lambda s: s.o == '×' and s.k == 3 and s.x < 100, name='Multiply or divide by 10, 100 or 1,000')
        b = p.three(g, lambda s: s.o == '÷' and s.k == 2 and s.y < 100, name='Find the new size'); return [a, b, p.three(h, lambda s: s.o == '×' and s.j == 3, name='Do 2 steps')], [prob(p(f)), prob(p(g))]
    if slug.startswith('g5-multiply-and-divide-decimals-by-powers'):
        v = lambda: d(R(11, 1000), r.choice([1, 2, 2])); f = lambda: Ten(v(), k3(), '×', True); g = lambda: Ten(r.choice([R(3, 100), R(101, 999), D(R(11, 99)) / 10]), k3(), '÷', True); h = lambda: Exp(v(), k3(), '×') if r.random() < .5 else Exp(R(3, 999), k3(), '÷'); st = lambda s: s.x % 10 != 0 and s.x > 0
        return [p.three(f, lambda s: s.k == 2 and pt(s.x) == 1, st), p.three(g, lambda s: s.k == 2 and s.x > 100, st), p.three(h, lambda s: s.o == '×' and s.k == 2, st)], [prob(p(f, st)), prob(p(g, st))]
    if slug == 'g4-multiples-of-10-100-and-1000':
        f = lambda: Mu(R(2, 13) if r.random() < .8 else R(13, 40), r.choice([0, 0, 1, 2]), R(2, 10), r.choice([1, 1, 2, 2, 3]), True); g = lambda: Dv(R(2, 13), R(2, 10), r.choice([1, 2, 2, 3]), r.choice([1, 1, 2, 3]), True); st = lambda s: s.i % 10
        return [p.three(f, lambda s: s.p == 0 and s.k == 2 and s.i < 10, st), p.three(g, lambda s: s.k == 1 and s.z == 2 and s.i < 10, st), p.right(f, lambda s: s.p == 0 and s.k == 2 and s.i < 10, st)], [prob(p(f, st)), prob(p(g, st))]
    f = lambda: Mu(R(2, 10), r.choice([1, 1, 2]), R(2, 10), r.choice([0, 1, 1]), False); g = lambda: Dv(R(2, 10), R(2, 10), r.choice([1, 2, 2]), r.choice([0, 0, 1]), False)
    return [p.three(f, lambda s: s.p == 1 and s.k == 1 and s.i != s.j), p.three(g, lambda s: s.k == 0 and s.z == 2 and s.i > 2 and s.j > 2), p.stories('Solve a story', ZS, lambda t: MuS(R(2, 10), 1, R(2, 10), r.choice([0, 1, 1]), t), lambda s: s.A > 20)], [prob(p(f)), prob(p(g))]


L_ = ['g4-multiply-by-10-100-and-1000', 'g4-divide-by-10-100-and-1000', 'g4-powers-of-10', 'g5-multiply-by-10-100-and-1000', 'g5-divide-by-10-100-and-1000', 'g5-powers-of-10', 'g4-multiples-of-10-100-and-1000',
      'g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30', 'g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern']
def lessons(): return {s: out(s, *lesson(s)) for s in L_}
