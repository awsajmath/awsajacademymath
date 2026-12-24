"""Mastery Practice: short and long division, remainders, division with an area model, by splitting and by factors, stories that divide,
Grades 4 and 5 (13 lessons). A class = one kind of problem; lesson() at the end says each lesson's 3 kinds."""
from gb_base import *
from gb_num import First
from gb_mul import Two, T2


# ------------------------------------------------------------------ the steps and the pictures
def steps(a, b):
    """(the number we divide, its last place, the digit of the answer, what is left)"""
    o, c, on = [], 0, False
    for i, d in enumerate(str(a)):
        c = c * 10 + int(d)
        if c >= b or on or i == len(str(a)) - 1: on = True; o.append((c, i, c // b, c % b)); c %= b
    return o
def qr(q, r): return N(q) + (f' r {r}' if r else '')
def sd(a, b, k=9, lit=False):
    """short division after k steps"""
    S, A = steps(a, b), str(a); w = 34 if len(A) < 4 else 31; X = 48 if len(A) > 3 else 64; o = tx(X - 6 - 9 * len(str(b)), 92, b, 32, OR) + f'<path d="M{X} 100V56H{X + w * len(A) + 6}" fill="none" stroke="#111" stroke-width="2.6"/>'
    if lit: o += hl(X + 4, 14, w * len(A), 34)
    o += spread([X + w * (i + .5) + 4 for i in range(len(A))], 92, A, 32, BL)
    for j, (c, i, q, r) in enumerate(S[:k]):
        o += tx(X + w * (i + .5) + 4, 44, q, 32)
        if r and i < len(A) - 1: o += tx(X + w * (i + 1) + 2, 74, r, 16, RE)
        if r and i == len(A) - 1: o += tx(X + w * len(A) + 24, 44, f'r {r}', 20, RE)
    return o
def ld(a, b, k=9):
    """long division after k steps (each step: divide, multiply, subtract)"""
    S, A = steps(a, b), str(a); n = min(k, len(S)); rows = 2 + 2 * len(S); g = min(21, 128 / rows); z = min(19, g * .92); w = z * .95; X = 74; o = tx(X - 6 - z * .3 * len(str(b)), g * 2 - 2, b, z, OR) + f'<path d="M{X} {g * 2 + 3:.1f}V{g + .5:.1f}H{X + w * len(A) + 6:.1f}" fill="none" stroke="#111" stroke-width="2"/>'
    P_ = lambda i: X + 4 + w * (i + .5)
    def num(v, i, y, c='#111'): n = len(str(v)); return spread([round(P_(i - n + 1 + j), 1) for j in range(n)], round(y, 1), v, round(z, 1), c)
    o += num(a, len(A) - 1, g * 2 - 2, BL)
    for j in range(n):
        c, i, q, r = S[j]; o += tx(round(P_(i), 1), round(g - 5, 1), q, round(z, 1)); y = g * (3 + 2 * j) - 2
        o += num(c - r, i, y, OR) + f'<path d="M{P_(i) - w * len(str(c)) :.1f} {y + 4:.1f}H{P_(i) + w * .7:.1f}" stroke="#111" stroke-width="1.6"/>'
        nx = S[j + 1] if j + 1 < len(S) else None; o += num(nx[0], nx[1], y + g) if nx else num(r, i, y + g, RE if r else '#111')
    if n == len(S) and S[-1][3]: o += tx(round(P_(len(A) - 1) + w * 1.5, 1), round(g - 5, 1), f'r {S[-1][3]}', round(z, 1), RE)
    return o


# ------------------------------------------------------------------ short division and long division
class Sh(Q):
    title = 'Short division'
    lay = 'short'
    def __init__(s, a, b): s.x, s.y = a, b; s.q_, s.r = divmod(a, b); s.S = steps(a, b); s.v = qr(s.q_, s.r); s.a = s.v; s.e = f'{N(a)} ÷ {b}'; s.t = s.e + ' ='
    def key(s): return 'D', s.x
    def ok(s): return s.y > 1 and s.q_ > 10 and s.x % 10 and any(r for _, _, _, r in s.S[:-1]) and str(s.q_).count('0') < 2 and s.q_ % 111
    def draw(s, k=9, lit=False): return sd(s.x, s.y, k, lit)
    def sum(s): return [f'{s.e} = ?', s.v, s.fin()]
    def rows(s, m):
        T_ = [f'{c} ÷ {s.y} = [[{qr(q, r)}]]' for c, _, q, r in s.S]
        while len(T_) > m: j = min(range(len(T_) - 1), key=lambda j: len(T_[j]) + len(T_[j + 1])); T_[j:j + 2] = [T_[j] + ', ' + T_[j + 1]]
        return T_
    def how(s): return s.rows(3) + [f'Write: {s.e} = [[{s.v}]]']
    def say(s): return f'I start at the left. / {s.S[0][0]} divided by {s.y} is {s.S[0][2]}. / What is left goes in front of the next digit.', f'{s.e} = [{s.v}].'
    def cv(s): return ([f'Make {N(s.x)} with place value counters.', f'Share the biggest counters into {s.y} groups. Exchange what is left.', 'Go on to the ones.'], [f'Write the {s.y} times table.', 'Divide 1 digit at a time.', f'Check: multiply your answer by {s.y}.'])
    def tools(s): return [TL('column', op='÷', a=s.x, b=s.y, layout=s.lay), TL('areamodel', mode='divide', area=s.x, b=s.y, a='?', answer=s.q_)] + ([TL('barmodel', mode='share', total=s.x, groups=s.y, each='?', answer=s.q_)] if not s.r and s.y < 13 else [])
    def figs(s): return s.draw(0), s.draw()
    def cards(s):
        c, _, q, r = s.S[0]; c2, _, q2, r2 = s.S[1]; Z = '0' in str(s.q_)
        return [('Divide the first part', f'{{b:{c}}} ÷ {{o:{s.y}}} = {q}' + (f'. {{r:{r}}} is left.' if r else '. None left.'), s.draw(1)), ('Use what is left', (f'Write {{r:{r}}} in front of the next digit. ' if r and s.lay == 'short' else 'Bring down the next digit. ') + f'{{b:{c2}}} ÷ {{o:{s.y}}} = {q2}' + (f' r {r2}.' if r2 else '.'), s.draw(2)),
                ('Go on to the end', f'{s.e} = {{y:{s.v}}}. {{g:✓}}', s.draw(9)) if len(s.S) > 2 else ('Check', f'{{o:{s.y}}} × {s.q_} = {N(s.x - s.r)}. ' + (f'{N(s.x - s.r)} + {{r:{s.r}}} = {{b:{N(s.x)}}}. ' if s.r else '') + f'So {s.e} = {{y:{s.v}}}. {{g:✓}}', lines((f'{s.y} × {s.q_} = {N(s.x - s.r)}', OR), *([(f'+ {s.r} = {N(s.x)}', RE)] if s.r else []), (s.v, '#111', 1), z=25, y=40 if s.r else 56, g=42))], (f'{s.y} does not go into a small number like {next(c for c, _, q, _ in s.S if q == 0)}. Write <b>0</b> in the answer.' if Z else f'The remainder must be <b>smaller</b> than {s.y}.' if s.r else 'What is left goes with the <b>next</b> digit. Do not lose it.'), f'“{c} divided by {s.y} is {q}' + (f', {r} left over' if r else '') + '. Then I go on.”'
    def solve(s): return s.rows(2)
    def wrong(s):
        q = str(s.q_)
        if '0' in q[1:]: return qr(int(q.replace('0', '')), s.r), 'forgot the 0 in the answer'
        if s.r: return (qr(s.q_ - 1, s.r + s.y), f'left a remainder that is bigger than {s.y}') if s.x % 2 else (N(s.q_), 'forgot the remainder')
        if s.lay == 'long': return N(s.q_ // 10), 'did not divide the last part'
        v = int(''.join(str((c if i == 0 else int(str(s.x)[k])) // s.y) for i, (c, k, _, _) in enumerate(s.S))); return N(v), f'did not carry the {next(r for *_, r in s.S if r)} that was left'
    def claim(s, v): return f'{s.e} = {v}'
    def val(s): return s.v
class Lo(Sh):
    title = 'Long division'
    lay = 'long'
    def ok(s): return s.q_ > 11 and s.y % 10 and s.x % 10 and str(s.q_).count('0') < 1 and len(s.S) < 4
    def draw(s, k=9, lit=False): return ld(s.x, s.y, k)
    def say(s): return f'I write the multiples of {s.y}. / I divide, multiply and subtract. / Then I bring down the next digit.', f'{s.e} = [{s.v}].'
    def cv(s): return ([f'Write the multiples of {s.y} on cards.', 'Find the biggest one that fits.', 'Subtract. Bring down the next digit.'], [f'Write the first 9 multiples of {s.y}.', 'Divide, multiply, subtract, bring down.', f'Check: multiply your answer by {s.y}.'])
    def cards(s): c, bad, y = Sh.cards(s); q, p = s.S[0][2], s.S[0][0] - s.S[0][3]; c[0] = (c[0][0], f'{s.S[0][0]} ÷ {{o:{s.y}}} = {q}. {{o:{s.y}}} × {q} = {{o:{p}}}. {s.S[0][0]} {M} {p} = {s.S[0][3]}.', c[0][2]); return c, (bad if s.r else f'Write the multiples of {s.y} first. Then you do not have to guess.'), y
class Lst(First):
    title = 'Write the multiples you need'
    def tools(s): return [TL('hundred', multiples=s.k)] * (s.k * 5 <= 100) + [TL('countingstick', step=s.k, ask=[1, 2, 3, 4, 5]), TL('numberline', **{'from': 0}, to=5 * s.k, step=s.k, labels='all', jumps=[[v - s.k, v, f'+{s.k}'] for v in s.L])]


# ------------------------------------------------------------------ stories with no remainder
class ShS(St, Sh):
    title = 'Solve a story'
    def __init__(s, a, b, st): Sh.__init__(s, a, b); s.st = st; s.a = unit(N(s.q_), st[2]); s.nums = {'a': ('b', N(a)), 'b': ('o', str(b))}
    def key(s): return 'DS', s.x
    def sum(s): return [f'{s.e} = ?', N(s.q_), f'The answer is {s.a}.']
    def how(s): return ['Is the total known? [[Yes]]', f'Divide: {s.e} = [[{N(s.q_)}]]', f'Unit: [[{s.a}]]']
    def say(s): return 'I know the total. / I make equal groups, so I divide.', f'{s.e} = [{N(s.q_)}]. / The answer is [{s.a}].'
    def cards(s): return [('Read and color', f'The total is {{b:{N(s.x)}}}. Make equal groups with {{o:{s.y}}}.', lines((N(s.x), BL), (f'÷ {s.y}', OR), z=36, y=56, g=50)), ('Divide', f'{{b:{N(s.x)}}} ÷ {{o:{s.y}}} = {{y:{N(s.q_)}}}.', s.draw()), ('Write the unit', f'Look at the question again. The answer is {{y:{s.a}}}. {{g:✓}}', lines((s.a, '#111', 1), z=32, y=82))], f'Do not multiply. {N(s.x)} is the <b>total</b>.', f'“{N(s.x)} divided by {s.y} is {N(s.q_)}. The answer is {s.a}.”'
class LoS(ShS, Lo):
    def cards(s): return ShS.cards(s)
    say, cv = ShS.say, Lo.cv
EX = [('{b} friends share {a} beads. Each friend gets the same.', 'How many beads does each friend get?', 'beads'), ('A farm puts {a} eggs in boxes of {b}.', 'How many boxes are there?', 'boxes'), ('A shop puts {a} pens in packs of {b}.', 'How many packs are there?', 'packs'), ('{b} phones cost QR {a}. They all cost the same.', 'How much does each phone cost?', 'QR'),
      ('A truck drives {a} km in {b} days. It drives the same each day.', 'How many km does it drive each day?', 'km'), ('A school puts {a} chairs in {b} equal groups.', 'How many chairs are in each group?', 'chairs'), ('A baker puts {a} buns on trays of {b}.', 'How many trays are there?', 'trays')]
E2 = [('{b} students share a cost of QR {a}. Each student pays the same.', 'How much does each student pay?', 'QR'), ('A hall has {a} seats in {b} equal rows.', 'How many seats are in each row?', 'seats'), ('A farm puts {a} dates in bags of {b}.', 'How many bags are there?', 'bags'), ('A train has {a} seats in {b} equal cars.', 'How many seats are in each car?', 'seats'),
      ('A shop puts {a} nails in boxes of {b}.', 'How many boxes are there?', 'boxes'), ('A printer prints {a} pages in {b} minutes. It prints the same each minute.', 'How many pages does it print each minute?', 'pages'), ('A school puts {a} books on shelves of {b}.', 'How many shelves are there?', 'shelves')]


# ------------------------------------------------------------------ stories with a remainder: one more group, only full groups, what is left
class Rem(ShS):
    def __init__(s, a, b, st):
        ShS.__init__(s, a, b, st); s.w = st[3]; s.z = {'up': s.q_ + 1, 'down': s.q_, 'left': s.r}[s.w]; u = st[2]; s.a = unit(N(s.z), u[:-1] if s.z == 1 and u.endswith('s') and not u.endswith('es') else u); s.title = {'up': 'Do they need 1 more?', 'down': 'Count only full groups', 'left': 'How many are left?'}[s.w]
    def key(s): return 'DR', s.x, s.y
    def ok(s): return s.r > 1 and s.q_ > 5 and s.y > 2 and s.q_ != s.r and s.z not in (s.x, s.y)
    def sum(s): return [f'{s.e} = ?', s.v, f'The answer is {s.a}.']
    def ask(s): g, o = s.st[4]; return {'up': f'{s.r} left: 1 more {g}? [[Yes]]', 'down': f'{s.r} left: 1 more {g}? [[No]]', 'left': f'What is left over? [[{s.r}]]'}[s.w]
    def how(s): return [f'Divide: {s.e} = [[{s.v}]]', s.ask(), f'Answer: [[{s.a}]]']
    def say(s): g, o = s.st[4]; return f'{s.v}: {N(s.q_)} full, {s.r} left over. / ' + {'up': f'Nobody can be left out. / I add 1 {g}.' if o in ('people', 'children') else f'All of them need a place. / I add 1 {g}.', 'down': 'I count only the full ones.', 'left': 'The question asks for what is left.'}[s.w], f'The answer is [{s.a}].'
    def cv(s): return ([f'Take {s.x} counters or draw them.' if s.x < 60 else f'Write the {s.y} times table.', f'Make groups of {s.y}.', 'What is left? Read the question again.'], [f'Divide {N(s.x)} by {s.y}.', 'Circle the remainder.', 'Read the question again. What does it ask?'])
    def tools(s): return [TL('column', op='÷', a=s.x, b=s.y, layout='short' if s.y < 13 else 'long'), TL('areamodel', mode='divide', area=s.x, b=s.y, a='?', answer=s.q_)]
    def grp(s, two):
        g, o = s.st[4]; f = lambda x, w, c, t, z=16: rect(x, 40, w, 36, c, t, '#111', z); L = f(6, 44, LB, s.y) + f(54, 44, LB, s.y) + tx(116, 64, '...', 22) + f(134, 34, LB, s.y) + rect(174, 40, 40, 36, LO, s.r if two else '?', '#111', 18)
        return tx(86, 28, f'{N(s.q_)} full' if two else f'groups of {s.y}', 17, BL) + L + (tx(193, 28, 'left', 16, OR) if two else '') + lines((s.a if two else f'{N(s.x)} {o}', '#111', *([1] if two else [])), z=24, y=110)
    def figs(s): return s.grp(0), s.grp(1)
    def cards(s):
        g, o = s.st[4]; Y = {'up': f'The {{o:{s.r}}} {o} that are left need {{y:1 more {g}}}. {N(s.q_)} + 1 = {{y:{N(s.z)}}}. {{g:✓}}', 'down': f'The question asks for {{y:full}} ones. The {{o:{s.r}}} left do not fill 1. The answer is {{y:{s.a}}}. {{g:✓}}', 'left': f'The question asks what is {{y:left}}. The answer is {{y:{s.a}}}. {{g:✓}}'}[s.w]
        return [('Divide', f'{{b:{N(s.x)}}} ÷ {{o:{s.y}}} = {s.v}.', s.draw() if s.y < 13 else ld(s.x, s.y)), ('Say what it means', f'{N(s.q_)} are full. {{o:{s.r}}} {o} are left over.', s.grp(1).replace(lines((s.a, '#111', 1), z=24, y=110), '')), ('Answer the question', Y, lines(*({'up': [(f'{N(s.q_)} + 1', BL), (s.a, '#111', 1)]}.get(s.w) or [(s.a, '#111', 1)]), z=32, y=62 if s.w == 'up' else 84, g=50))], \
            {'up': f'The answer is not {N(s.q_)}. Then {s.r} {o} have no {g}.', 'down': f'Do not add 1 more. {s.r} {o} do not fill a {g}.', 'left': f'The answer is not {N(s.q_)}. That is how many {g}{"es" if g[-1] in "xs" else "s"}.'}[s.w], f'“{s.v}: {N(s.q_)} full and {s.r} left. The answer is {s.a}.”'
UP = [('A bus holds {b} people. {a} people go on a trip.', 'How many buses do they need?', 'buses', 'up', ('bus', 'people')), ('A table seats {b} people. {a} people come.', 'How many tables do they need?', 'tables', 'up', ('table', 'people')), ('A tent sleeps {b} children. {a} children go to camp.', 'How many tents do they need?', 'tents', 'up', ('tent', 'children')),
      ('A shelf holds {b} books. A school has {a} books.', 'How many shelves does the school need?', 'shelves', 'up', ('shelf', 'books')), ('A boat takes {b} people. {a} people wait.', 'How many trips does the boat make?', 'trips', 'up', ('trip', 'people')), ('A page holds {b} photos. Sara has {a} photos.', 'How many pages does Sara need?', 'pages', 'up', ('page', 'photos')), ('A box holds {b} jars. A shop has {a} jars.', 'How many boxes does the shop need?', 'boxes', 'up', ('box', 'jars'))]
LEFT = [('A farm puts {a} eggs in boxes of {b}.', 'How many eggs are left over?', 'eggs', 'left', ('box', 'eggs')), ('Huda plants {a} seeds in rows of {b}.', 'How many seeds are left over?', 'seeds', 'left', ('row', 'seeds')), ('A shop puts {a} pens in packs of {b}.', 'How many pens are left over?', 'pens', 'left', ('pack', 'pens')),
        ('A baker puts {a} buns in bags of {b}.', 'How many buns are left over?', 'buns', 'left', ('bag', 'buns')), ('Reem puts {a} stickers in rows of {b}.', 'How many stickers are left over?', 'stickers', 'left', ('row', 'stickers')), ('A coach makes teams of {b} from {a} players.', 'How many players are left over?', 'players', 'left', ('team', 'players')), ('A school puts {a} chairs in rows of {b}.', 'How many chairs are left over?', 'chairs', 'left', ('row', 'chairs'))]
DOWN = [('Eggs go in boxes of {b}. A farm has {a} eggs.', 'How many boxes can the farm fill?', 'boxes', 'down', ('box', 'eggs')), ('A shirt needs {b} buttons. Noor has {a} buttons.', 'How many shirts can Noor finish?', 'shirts', 'down', ('shirt', 'buttons')), ('A bag holds {b} apples. A shop has {a} apples.', 'How many bags can the shop fill?', 'bags', 'down', ('bag', 'apples')),
        ('A team has {b} players. {a} children want to play.', 'How many full teams can they make?', 'teams', 'down', ('team', 'children')), ('A cake needs {b} eggs. A baker has {a} eggs.', 'How many cakes can the baker make?', 'cakes', 'down', ('cake', 'eggs')), ('A pack has {b} pens. A shop has {a} pens.', 'How many packs can the shop fill?', 'packs', 'down', ('pack', 'pens')), ('A ribbon is {a} cm long. A bow needs {b} cm.', 'How many bows can Aisha make?', 'bows', 'down', ('bow', 'cm'))]
VAN = ('A van holds {b} people. {a} people go on a trip.', 'How many vans do they need?', 'vans', 'up', ('van', 'people'))
MIXR = [UP[0], UP[3], LEFT[2], DOWN[0], LEFT[3], UP[5], DOWN[2]]
class Rem2(Rem):
    """first + or ×, then a division with a remainder"""
    def __init__(s, c, d, b, st): s.c, s.d, s.o = c, d, st[5]; a = c + d if s.o == '+' else c * d; Rem.__init__(s, a, b, st); s.nums = {'c': ('b', N(c)), 'd': ('b', str(d)), 'b': ('o', str(b))}; s.f = f'{N(c)} {s.o} {d}'; s.title = 'Solve a story with 2 steps'
    def ok(s): return Rem.ok(s) and s.c != s.d and s.c % 10 and s.x < 900 and (s.o == '+' or s.c * s.d % 10)
    def how(s): return [f'First: {s.f} = [[{N(s.x)}]]', f'Divide: {s.e} = [[{s.v}]]', f'Answer: [[{s.a}]]']
    def say(s): return ('I add first. / ' if s.o == '+' else 'I multiply first. / ') + f'Then I divide. / {s.v}: what does {s.r} mean?', f'The answer is [{s.a}].'
    def cards(s): c, bad, sy = Rem.cards(s); return [('Find the total', f'{{b:{s.f}}} = {{b:{N(s.x)}}}.', lines((s.f, BL), (f'= {N(s.x)}', BL), z=34, y=56, g=50)), ('Divide', f'{{b:{N(s.x)}}} ÷ {{o:{s.y}}} = {s.v}.', s.draw()), c[2]], bad, sy
R2 = [('{c} boys and {d} girls go on a trip. A van holds {b} children.', 'How many vans do they need?', 'vans', 'up', ('van', 'children'), '+'), ('{c} men and {d} women come. A table seats {b} people.', 'How many tables do they need?', 'tables', 'up', ('table', 'people'), '+'), ('Ali has {d} packs of {c} pens. Ali puts them in boxes of {b}.', 'How many pens are left over?', 'pens', 'left', ('box', 'pens'), '×'),
      ('A shop has {c} red and {d} green apples. A bag holds {b} apples.', 'How many bags can the shop fill?', 'bags', 'down', ('bag', 'apples'), '+'), ('{d} classes of {c} children go to camp. A tent sleeps {b} children.', 'How many tents do they need?', 'tents', 'up', ('tent', 'children'), '×'), ('A baker makes {d} trays of {c} buns. The buns go in bags of {b}.', 'How many buns are left over?', 'buns', 'left', ('bag', 'buns'), '×'), ('A school buys {c} new books and has {d} old books. A shelf holds {b} books.', 'How many shelves does the school need?', 'shelves', 'up', ('shelf', 'books'), '+')]


# ------------------------------------------------------------------ split the total: the area model and part-whole
class Spl(Sh):
    """a = b × A + b × B"""
    def __init__(s, a, b): Sh.__init__(s, a, b); s.A = s.q_ // 100 * 100 if s.q_ > 99 else s.q_ // 10 * 10; s.B = s.q_ - s.A; s.p, s.z = s.A * b, s.B * b
    def key(s): return 'Sp', s.x
    def ok(s): return s.r == 0 and s.y > 2 and s.A and s.B > 1 and s.x % 100 and s.B < 100
    def tools(s): return [TL('areamodel', mode='divide', area=s.x, b=s.y, a='?', answer=s.q_), TL('column', op='÷', a=s.x, b=s.y, layout='short' if s.y < 13 else 'long')] + ([TL('barmodel', mode='share', total=s.x, groups=s.y, each='?', answer=s.q_)] if s.y < 13 else [])
class PW(Spl):
    title = 'Split the total'
    def how(s): return [f'Split: {N(s.x)} = {N(s.p)} + [[{N(s.z)}]]', f'{N(s.p)} ÷ {s.y} = [[{s.A}]]', f'{N(s.z)} ÷ {s.y} = [[{s.B}]]', f'Add: {s.A} + {s.B} = [[{s.a}]]']
    def say(s): return f'I split {N(s.x)} into 2 easy parts. / I divide each part by {s.y}. / Then I add.', f'{s.e} = [{s.a}].'
    def cv(s): return ([f'Write {N(s.p)} and {N(s.z)} on 2 cards.', f'Share each card into {s.y} equal parts.', 'Add the 2 answers.'], [f'Draw {N(s.x)} with 2 parts under it.', f'Divide each part by {s.y}.', 'Add.'])
    def pic(s, two): return bond(110, 30, N(s.x), N(s.p), N(s.z), d=60, r=25, z=17) .replace('', '') + (tx(50, 124, f'÷ {s.y} = {s.A}', 16, BL) + tx(170, 124, f'÷ {s.y} = {s.B}', 16, OR) if two else '')
    def figs(s): return lines((s.e, '#111'), z=32, y=76), s.pic(1)
    def cards(s): return [('Split the total', f'{N(s.x)} = {{b:{N(s.p)}}} + {{o:{N(s.z)}}}. Both parts are easy to divide by {s.y}.', s.pic(0)), ('Divide each part', f'{{b:{N(s.p)}}} ÷ {s.y} = {{b:{s.A}}}. {{o:{N(s.z)}}} ÷ {s.y} = {{o:{s.B}}}.', lines((f'{N(s.p)} ÷ {s.y} = {s.A}', BL), (f'{N(s.z)} ÷ {s.y} = {s.B}', OR), z=25, y=56, g=48)), ('Add', f'{{b:{s.A}}} + {{o:{s.B}}} = {{y:{s.a}}}. {{g:✓}}', lines((f'{s.A} + {s.B}', '#111'), (f'= {s.a}', '#111', 1), z=32, y=56, g=50))], f'Divide <b>both</b> parts. Do not stop at {s.A}.', f'“{s.A} and {s.B} make {s.a}.”'
    def solve(s): return [f'{N(s.p)} ÷ {s.y} = [[{s.A}]], {N(s.z)} ÷ {s.y} = [[{s.B}]]', f'Add: [[{s.a}]]']
    def wrong(s): return (N(s.A), f'forgot to divide {N(s.z)}') if s.x // s.y % 2 else (N(int(f'{s.A}{s.B}')), f'wrote {s.A} and {s.B} next to each other and did not add')
class AD(Spl):
    title = 'Divide with an area model'
    def box_(s, k):
        """k = 0 the box, 1 the first part, 2 both parts, 3 the answer on top"""
        W = 150; w = max(56, min(100, W * s.A / s.q_)); X = 44; o = tx(22, 78, s.y, 22, OR)
        if k == 0: return o + rect(X, 44, W, 54, LB, N(s.x), '#111', 22) + tx(X + W / 2, 34, '?', 24, RE)
        o += rect(X, 44, w, 54, LB, N(s.p), '#111', 20) + rect(X + w, 44, W - w, 54, LO if k > 1 else '#fff', N(s.z) if k > 1 else '?', '#111' if k > 1 else RE, 18)
        return o + tx(X + w / 2, 34, s.A, 20, BL) + (tx(X + w + (W - w) / 2, 34, s.B, 20, BL) if k > 1 else '') + (tx(X + w, 34, '+', 18) if k > 1 else '') + (lines((f'{s.A} + {s.B} = {s.a}', '#111', 1), z=20, y=122) if k > 2 else '')
    def how(s): return [f'{s.y} × {s.A} = [[{N(s.p)}]]', f'Left: {N(s.x)} {M} {N(s.p)} = [[{N(s.z)}]]', f'{s.y} × [[{s.B}]] = {N(s.z)}', f'Add: {s.A} + {s.B} = [[{s.a}]]']
    def say(s): return f'I fill the box with groups of {s.y}. / First {s.A} groups. Then {s.B} groups.', f'{s.e} = [{s.a}].'
    def cv(s): return ([f'Write {N(s.x)} on a strip of paper.', f'Cut off {s.y} × {s.A}. How much is left?', 'Fill the rest. Add the tops.'], ['Draw a box. ' + f'Write {s.y} at the side.', f'Write {N(s.p)} in the first part.', 'Write what is left in the next part.'])
    def figs(s): return s.box_(0), s.box_(3)
    def cards(s): return [('Draw the box', f'The side is {{o:{s.y}}}. The inside is {{b:{N(s.x)}}}. The top is {{r:?}}.', s.box_(0)), ('Fill the first part', f'{{o:{s.y}}} × {{b:{s.A}}} = {N(s.p)}. {N(s.x)} {M} {N(s.p)} = {{r:{N(s.z)}}} left.', s.box_(1)), ('Fill the rest', f'{{o:{s.y}}} × {{b:{s.B}}} = {N(s.z)}. {s.A} + {s.B} = {{y:{s.a}}}. {{g:✓}}', s.box_(3))], f'The answer is on the <b>top</b>: {s.A} + {s.B}. It is not {s.A}.', f'“{s.A} groups, then {s.B} groups. That is {s.a} groups of {s.y}.”'
    def solve(s): return [f'{s.y} × {s.A} = [[{N(s.p)}]], {s.y} × {s.B} = [[{N(s.z)}]]', f'Add: [[{s.a}]]']
    def wrong(s): return (N(s.A), f'forgot the {N(s.z)} that was left') if s.q_ % 2 else (N(int(f'{s.A}{s.B}')), f'wrote {s.A} and {s.B} next to each other and did not add')
class PtD(AD):
    """252 ÷ 6 = 40 + ___"""
    title = 'Find the missing part'
    def __init__(s, a, b): AD.__init__(s, a, b); s.a = str(s.B); s.t = f'{s.e} = {s.A} + ___'
    def key(s): return 'Sq', s.x
    def sum(s): return [f'{N(s.z)} ÷ {s.y} = ?', s.a, f'The missing number is {s.a}.']
    def how(s): return [f'{s.y} × {s.A} = [[{N(s.p)}]]', f'Left: {N(s.x)} {M} {N(s.p)} = [[{N(s.z)}]]', f'{N(s.z)} ÷ {s.y} = [[{s.B}]]']
    def say(s): return f'I find how much {s.A} groups use. / Then I divide what is left.', f'The missing number is [{s.a}].'
    def tools(s): return [TL('areamodel', mode='divide', area=s.z, b=s.y, a='?', answer=s.B), TL('column', op='÷', a=s.z, b=s.y, layout='short' if s.y < 13 else 'long')]
    def figs(s): return s.box_(1), s.box_(2)
    def cards(s): return [('Fill the part you know', f'{{o:{s.y}}} × {{b:{s.A}}} = {{b:{N(s.p)}}}.', s.box_(1)), ('Find what is left', f'{N(s.x)} {M} {{b:{N(s.p)}}} = {{o:{N(s.z)}}}.', lines((f'{N(s.x)} {M} {N(s.p)}', '#111'), (f'= {N(s.z)}', OR), z=30, y=56, g=48)), ('Divide what is left', f'{{o:{N(s.z)}}} ÷ {{o:{s.y}}} = {{y:{s.a}}}. {{g:✓}}', s.box_(2))], f'The missing number is not {N(s.q_)}. It is only the <b>second</b> part.', f'“{N(s.z)} is left. {N(s.z)} divided by {s.y} is {s.a}.”'


# ------------------------------------------------------------------ divide by factors
class DF(Sh):
    """a ÷ 24 = a ÷ 4 ÷ 6"""
    title = 'Divide by factors'
    def __init__(s, a, b, f): Sh.__init__(s, a, b); s.f, s.g = f, b // f; s.m = a // f
    def key(s): return ('Sp', s.x) if s.y < 10 else ('F', s.y, s.f)
    def ok(s): return s.r == 0 and s.f > 1 and s.g > 1 and s.f <= 10 and s.g <= 10 and s.f * s.g == s.y and s.q_ > 10 and (s.y % 10 == 0 or s.x % 10)
    def how(s): return [f'Split {s.y}: {s.f} × [[{s.g}]]', f'First: {N(s.x)} ÷ {s.f} = [[{N(s.m)}]]', f'Then: {N(s.m)} ÷ {s.g} = [[{s.a}]]']
    def say(s): return f'{s.y} is {s.f} times {s.g}. / I divide by {s.f}. / Then I divide by {s.g}.', f'{s.e} = [{s.a}].'
    def cv(s): return ([f'Write {s.y} as {s.f} × {s.g} on cards.', f'Share {N(s.x)} into {s.f} equal parts.', f'Share 1 part into {s.g} equal parts.'], [f'Draw a bar for {N(s.x)}. Cut it into {s.f} parts.', f'Cut 1 part into {s.g} parts.', 'Write the size of 1 small part.'])
    def tools(s): return [TL('functionmachine', input=s.x, rules=[f'÷ {s.f}', f'÷ {s.g}'], output='?', answer=s.q_), TL('column', op='÷', a=s.x, b=s.y, layout='short' if s.y < 13 else 'long'), TL('areamodel', mode='divide', area=s.x, b=s.y, a='?', answer=s.q_)]
    def pic(s, two): return tx(110, 28, N(s.x), 26, BL) + arr(110, 34, 110, 54) + tx(146, 50, f'÷ {s.f}', 17, OR) + tx(110, 76, N(s.m) if two else '?', 26) + arr(110, 82, 110, 102) + tx(146, 98, f'÷ {s.g}', 17, OR) + (hl(68, 103, 84, 25) if two else '') + tx(110, 122, N(s.q_) if two else '?', 21)
    def figs(s): return s.pic(0), s.pic(1)
    def cards(s): return [('Split the divisor', f'{{o:{s.y}}} = {{o:{s.f}}} × {{o:{s.g}}}. This is a factor pair.', bond(110, 42, str(s.y), str(s.f), str(s.g), d=40, r=20, z=22)), (f'Divide by {s.f}', f'{{b:{N(s.x)}}} ÷ {{o:{s.f}}} = {N(s.m)}.', lines((f'{N(s.x)} ÷ {s.f}', BL), (f'= {N(s.m)}', '#111'), z=30, y=56, g=48)), (f'Divide by {s.g}', f'{N(s.m)} ÷ {{o:{s.g}}} = {{y:{N(s.q_)}}}. {{g:✓}}', s.pic(1))], f'Split with ×, not with +. {s.y} is {s.f} <b>×</b> {s.g}.', f'“Divide by {s.f}, then by {s.g}. The answer is {N(s.q_)}.”'
    def solve(s): return [f'First: {N(s.x)} ÷ {s.f} = [[{N(s.m)}]]', f'Then: {N(s.m)} ÷ {s.g} = [[{s.a}]]']
    def wrong(s): return N(s.m), f'only divided by {s.f}'
class Know(DF):
    """840 ÷ 2 = 420. What is 840 ÷ 4?"""
    title = 'Use a fact you know'
    def __init__(s, a, b, f): DF.__init__(s, a, b, f); s.t = f'{N(a)} ÷ {f} = {N(s.m)}. Find {N(a)} ÷ {b}.'
    def key(s): return 'K', s.y, s.f
    def ok(s): return DF.ok(s) and s.f < 10 and s.g < 6
    def fin(s): return f'{s.e} = {s.a}.'
    def how(s): return [f'{s.y} is {s.f} × [[{s.g}]]', f'So divide {N(s.m)} by [[{s.g}]]', f'{N(s.m)} ÷ {s.g} = [[{s.a}]]']
    def say(s): return f'I know {N(s.x)} divided by {s.f}. / {s.y} is {s.f} times {s.g}, / so I divide by {s.g} again.' if s.f == s.g else f'I know {N(s.x)} divided by {s.f}. / {s.y} is {s.f} times {s.g}, / so I divide by {s.g} too.', f'{s.e} = [{s.a}].'
    def cards(s): c, _, sy = DF.cards(s); return [('Look at the fact', f'{{b:{N(s.x)}}} ÷ {{o:{s.f}}} = {{b:{N(s.m)}}}. This is done for you.', s.pic(0).replace('>?<', f'>{N(s.m)}<', 1)), (f'Look at {s.y}', f'{{o:{s.y}}} = {{o:{s.f}}} × {{o:{s.g}}}. So divide by {{o:{s.g}}} too.', bond(110, 42, str(s.y), str(s.f), str(s.g), d=40, r=20, z=22)), (f'Divide by {s.g}', f'{N(s.m)} ÷ {{o:{s.g}}} = {{y:{N(s.q_)}}}. {{g:✓}}', s.pic(1))], f'The answer gets <b>smaller</b>. {s.y} groups are more than {s.f} groups.', f'“{s.y} is {s.f} times {s.g}. So I divide {N(s.m)} by {s.g}.”'


# ------------------------------------------------------------------ 2 steps
class One(St, Sh):
    """8 balls cost QR 960: how much do 5 cost?"""
    title = 'Find 1 first'
    def __init__(s, a, b, c, st): Sh.__init__(s, a, b); s.c = c; s.z = s.q_ * c; s.st = st; s.a = unit(N(s.z), st[2]); s.nums = {'a': ('b', N(a)), 'b': ('b', str(b)), 'c': ('o', str(c))}
    def key(s): return 'O', s.x
    def ok(s): return s.r == 0 and s.y > 2 and s.c != s.y and s.q_ > 4 and s.c > 1 and s.c != s.q_
    def sum(s): return [f'{N(s.q_)} × {s.c} = ?', N(s.z), f'The answer is {s.a}.']
    def how(s): return [f'Find 1: {N(s.x)} ÷ {s.y} = [[{N(s.q_)}]]', f'Find {s.c}: {N(s.q_)} × {s.c} = [[{N(s.z)}]]', f'Unit: [[{s.a}]]']
    def say(s): return f'I find 1 first. I divide by {s.y}. / Then I multiply by {s.c}.', f'{N(s.q_)} × {s.c} = [{N(s.z)}]. / The answer is [{s.a}].'
    def cv(s): return ([f'Draw {s.y} boxes. Share {N(s.x)} into them.', 'Look at 1 box.', f'Now make {s.c} boxes like it.'], [f'Draw a bar with {s.y} equal parts.', 'Find 1 part.', f'Draw {s.c} parts.'])
    def tools(s): return [TL('functionmachine', input=s.x, rules=[f'÷ {s.y}', f'× {s.c}'], output='?', answer=s.z), TL('barmodel', mode='equal', groups=s.c, each=s.q_, total='?', answer=s.z)] + [TL('areamodel', a=s.q_, b=s.c, split='place')] * (s.q_ > 10)
    def pic(s, two): f = lambda n, y, c, t, l: ''.join(rect(10 + 20 * i, y, 20, 26, c) for i in range(n)) + tx(10, y - 6, l, 16, '#111', 'start'); return f(s.y, 28, B5, '', f'{s.y}: {N(s.x)}') + f(s.c, 90, O5, '', f'{s.c}: ' + (N(s.z) if two else '?')) + (tx(200, 80, f'1: {N(s.q_)}', 17, BL, 'end') if two else '')
    def figs(s): return s.pic(0), s.pic(1)
    def cards(s): return [('Read and color', f'You know {{b:{s.y}}}. The question asks for {{o:{s.c}}}.', s.pic(0)), ('Find 1', f'Divide: {{b:{N(s.x)}}} ÷ {{b:{s.y}}} = {{y:{N(s.q_)}}}.', lines((f'{N(s.x)} ÷ {s.y}', BL), (f'= {N(s.q_)}', '#111', 1), z=32, y=56, g=50)), (f'Find {s.c}', f'Multiply: {{y:{N(s.q_)}}} × {{o:{s.c}}} = {{y:{N(s.z)}}}. The answer is {{y:{s.a}}}. {{g:✓}}', s.pic(1))], f'Do not multiply {N(s.x)} by {s.c}. Find <b>1</b> first.', f'“1 is {N(s.q_)}. So {s.c} is {N(s.z)}.”'
ON = [('{b} balls cost QR {a}. A club buys {c} balls.', 'How much does the club pay?', 'QR'), ('{b} boxes hold {a} pens.', 'How many pens are in {c} boxes?', 'pens'), ('{b} buses hold {a} people.', 'How many people are on {c} full buses?', 'people'), ('A machine fills {a} bottles in {b} minutes.', 'How many bottles does it fill in {c} minutes?', 'bottles'),
      ('A car drives {a} km in {b} hours. It keeps the same speed.', 'How many km does it drive in {c} hours?', 'km'), ('{b} trays hold {a} eggs.', 'How many eggs are on {c} trays?', 'eggs'), ('{b} shirts cost QR {a}. A team buys {c} shirts.', 'How much does the team pay?', 'QR')]
class MD(St, Sh):
    """1 step: multiply or divide?"""
    title = 'Multiply or divide?'
    def __init__(s, a, b, st):
        s.st, s.d = st, st[3] == '÷'; s.g = a; T_ = a * b; Sh.__init__(s, T_, b); s.nums = {'a': ('b', N(T_ if s.d else a)), 'b': ('o', str(b))}; s.w = a if s.d else T_; s.a = unit(N(s.w), st[2]); s.e = f'{N(T_)} ÷ {b}' if s.d else f'{N(a)} × {b}'
    def key(s): return 'MD', s.g, s.y
    def ok(s): return s.g > 11 and s.g % 10 and s.y > 2
    def sum(s): return [f'{s.e} = ?', N(s.w), f'The answer is {s.a}.']
    def how(s): return [f'Do I know the total? [[{"Yes" if s.d else "No"}]]', f'So I [[w|{"divide" if s.d else "multiply"}]]', f'{s.e} = [[{N(s.w)}]]', f'Unit: [[{s.a}]]']
    def say(s): return ('I know the total. / I find 1 group or how many groups. / So I divide.' if s.d else 'I know the groups. / I do not know the total. / So I multiply.'), f'{s.e} = [{N(s.w)}]. / The answer is [{s.a}].'
    def cv(s): return (['Act it out with cards.', 'Is the total on a card?', 'Total known: divide. Total not known: multiply.'], ['Draw a bar with equal parts.', 'Write what you know. Write ? for what you do not know.', 'Choose × or ÷.'])
    def tools(s): return ([TL('column', op='÷', a=s.x, b=s.y, layout='short'), TL('barmodel', mode='share', total=s.x, groups=s.y, each='?', answer=s.g), TL('areamodel', mode='divide', area=s.x, b=s.y, a='?', answer=s.g)] if s.d else [TL('column', op='×', a=s.g, b=s.y, mode='steps'), TL('barmodel', mode='equal', groups=s.y, each=s.g, total='?', answer=s.x), TL('areamodel', a=s.g, b=s.y, split='place')])
    def pic(s, two): T_ = top(10, 210, 42, N(s.x) if s.d or two else '?', q=two and not s.d); return T_ + ''.join(rect(10 + 200 / 4 * i, 50, 50, 40, YE if two and s.d else LB, '...' if i == 2 else (N(s.g) if not s.d or two else '?'), '#111', 18) for i in range(4)) + tx(110, 116, f'{s.y} equal groups', 17, OR)
    def figs(s): return s.pic(0), s.pic(1)
    def cards(s): return [('Find the total', ('The total is {b:' + N(s.x) + '}. You {y:know} it.' if s.d else 'The total is {r:?}. You do {y:not} know it.'), s.pic(0)), ('Choose × or ÷', 'Total known: {y:divide}. Total not known: {y:multiply}.', lines(('total known: ÷', '#111', *([1] if s.d else [])), ('total ?: ×', '#111', *([1] if not s.d else [])), z=24, y=56, g=48)), ('Work it out', f'{s.e} = {{y:{N(s.w)}}}. The answer is {{y:{s.a}}}. {{g:✓}}', s.pic(1))], 'Do not look only for a word. Ask: do I know the <b>total</b>?', f'“I {"know" if s.d else "do not know"} the total. So I {"divide" if s.d else "multiply"}.”'
MDS = [('A box has {a} pens. A shop has {b} boxes.', 'How many pens are there?', 'pens', '×'), ('{b} friends share QR {a}. Each friend gets the same.', 'How much does each friend get?', 'QR', '÷'), ('A bus holds {a} people. {b} buses are full.', 'How many people are there?', 'people', '×'), ('A farm puts {a} eggs in {b} equal boxes.', 'How many eggs are in each box?', 'eggs', '÷'),
       ('A book costs QR {a}. A class buys {b} books.', 'How much does the class pay?', 'QR', '×'), ('A teacher puts {a} pencils in {b} equal packs.', 'How many pencils are in each pack?', 'pencils', '÷'), ('A hall has {a} chairs in {b} equal rows.', 'How many chairs are in each row?', 'chairs', '÷')]


# ------------------------------------------------------------------ the lessons
def lesson(slug):
    p = Pick(slug); R, r = p.R, p.r; k = slug[3:]; g5 = slug[1] == '5'; big = lambda s: s.x; no = lambda s: not s.r; yes = lambda s: s.r > 0
    sh = lambda lo, hi, m=None: lambda: (lambda b: Sh((lambda a: a - a % b)(R(lo, hi)) if m == 0 or (m is None and r.random() < .5) else R(lo, hi), b))(R(3, 10))
    ex = lambda lo, hi, S=EX: lambda t: (lambda b: ShS(R(lo // b + 1, hi // b) * b, b, t))(R(3, 10)); rm = lambda lo, hi, b0=4, b1=10: lambda t: Rem(R(lo, hi), R(b0, b1), t)
    pay = lambda s: 'QR' not in s.st[2] or s.q_ > 60
    if k == 'short-division':
        lo, hi = (1002, 9990) if g5 else (102, 990); a = p.three(sh(lo, hi, 0), lambda s: s.q_ > 60 and '0' not in str(s.q_), no, name='Short division'); f = sh(lo, hi, 1)
        if g5: return [a, p.three(f, lambda s: '0' not in str(s.q_) and s.S[0][3], yes, name='Short division with a remainder'), p.stories('Solve a story', EX, ex(lo, hi), pay)], [prob(p(sh(lo, hi, 0), no)), prob(p(f, yes))]
        return [a, p.right(sh(lo, hi), lambda s: s.x < 700, lambda s: s.q_ > 20), p.stories('Solve a story', EX, ex(lo, hi), pay)], [prob(p(sh(lo, hi, 0), no)), prob(p(lambda: ex(lo, hi)(EX[1])))]
    if k == 'divide-a-4-digit-number-by-a-1-digit-number':
        f = sh(1002, 9990); return [p.three(f, lambda s: '0' not in str(s.q_) and not s.r, lambda s: s.r or r.random() < .6, name='Divide a 4-digit number'), p.right(f, lambda s: '0' in str(s.q_)[1:3]), p.stories('Solve a story', EX, ex(1002, 9000), pay)], [prob(p(f, no)), prob(p(f, yes))]
    if k == 'divide-with-remainders':
        f = sh(102, 9990, 1); return [p.three(f, lambda s: s.x < 1000 and '0' not in str(s.q_), yes, order=big, name='Divide with a remainder'), p.right(f, lambda s: s.x % 2 and s.x < 1000 and '0' not in str(s.q_), yes), p.stories('How many are left?', LEFT, rm(50, 700, 3))], [prob(p(f, yes)), prob(p(lambda: rm(50, 700)(LEFT[2])))]
    if k == 'divide-with-an-area-model':
        f = lambda C: lambda: (lambda b: C(b * R(12, 130), b))(R(3, 10)); return [p.three(f(AD), lambda s: s.x < 400 and s.q_ < 100 and s.A > s.B * 3, order=big), p.three(f(PtD), lambda s: s.q_ < 100 and s.x < 600), p.right(f(AD), lambda s: s.q_ < 100 and s.q_ % 2)], [prob(p(f(AD))), prob(p(f(PtD)))]
    if k == 'divide-by-a-2-digit-number-with-an-area-model':
        f = lambda C: lambda: (lambda b: C(b * R(12, 70), b))(R(11, 35)); return [p.three(f(AD), lambda s: s.x < 500 and s.A > s.B * 3, lambda s: s.y % 10 and s.q_ != s.y, order=big), p.three(f(PtD), lambda s: s.x < 700, lambda s: s.y % 10), p.right(f(AD), lambda s: s.x < 700 and s.q_ % 2, lambda s: s.y % 10)], [prob(p(f(AD), lambda s: s.y % 10)), prob(p(f(PtD), lambda s: s.y % 10))]
    if k == 'efficient-division':
        d = lambda: (lambda b, f: DF(b * R(23, 140), b, f))(*r.choice([(4, 2), (6, 2), (6, 3), (8, 2), (8, 4), (9, 3)])); w = lambda: (lambda b: PW(b * R(102, 900 // b + 80), b))(R(3, 10)); g = lambda s: s.x < 1300
        a = p.three(d, lambda s: s.y == 8 and s.f == 2 and s.x < 700)
        return [a, p.three(w, lambda s: s.x < 700 and s.B < 40, g, order=big), p.right(d, lambda s: s.y == 6, lambda s: s.x > 200)], [prob(p(w, g)), prob(p(lambda: DF(8 * R(23, 90), 8, 2)))]
    if k == 'division-using-factors':
        B = [12, 14, 15, 16, 18, 20, 21, 24, 25, 27, 28, 30, 32, 35, 36, 40, 42, 45, 48, 50, 60]; mk = lambda C, lo=12, hi=70: lambda: (lambda b: C(b * R(lo, hi), b, r.choice([2, 3, 4, 5, 6, 7, 8, 10])))(r.choice(B))
        a = p.three(mk(DF), lambda s: s.y == 24 and s.f == 4); b = p.three(mk(Know), lambda s: s.g == 2 and s.y < 20); return [a, b, p.right(mk(DF), lambda s: s.y in (15, 20, 30))], [prob(p(mk(DF))), prob(p(mk(Know)))]
    if k == 'introduction-to-long-division':
        l = lambda: Lst(r.choice([13, 14, 16, 17, 18, 19, 21, 22, 23, 24, 26])); f = lambda: (lambda b: Lo(b * R(12, 90 if r.random() < .6 else 300), b))(R(12, 33)); st = lambda t: (lambda b: LoS(b * R(21, 140), b, t))(R(12, 33)); a = p.three(l, lambda s: s.k == 13, order=lambda s: s.k)
        return [a, p.three(f, lambda s: s.y == 13 and s.x < 1000, no, order=big), p.stories('Solve a story', E2, st)], [prob(p(l)), prob(p(f, no))]
    if k == 'long-division-with-remainders':
        f = lambda: Lo(R(200, 990) if r.random() < .5 else R(1002, 6000), R(12, 35)); return [p.three(f, lambda s: s.x < 1000, yes, order=big, name='Long division with a remainder'), p.right(f, lambda s: s.x < 1000 and s.x % 2, yes), p.stories('What does the remainder mean?', MIXR, rm(200, 990, 12, 45), lambda s: s.y % 10)], [prob(p(f, yes)), prob(p(lambda: rm(200, 990, 12, 45)(UP[0])))]
    if k == 'solve-problems-with-division':
        w = lambda: (lambda b: PW(b * R(102, 260), b))(R(3, 10)); B = [6, 8, 12, 15, 16, 18, 20, 24, 30, 40]; d = lambda: (lambda b: DF(b * R(12, 60), b, r.choice([2, 3, 4, 5, 10])))(r.choice(B)); o = lambda t: (lambda b: One(b * R(12, 90), b, R(3, 10), t))(R(3, 10))
        return [p.three(w, lambda s: s.x < 1000 and s.B < 40, lambda s: s.y > 3, order=big), p.three(d, lambda s: s.y == 6), p.stories('Find 1 first', ON, o)], [prob(p(w)), prob(p(lambda: o(ON[1])))]
    if k == 'multi-step-word-problems-divide-and-interpret-the-remainder':
        def t2(t): return Rem2(R(23, 150) if t[5] == '+' else R(12, 36), R(21, 120) if t[5] == '+' else R(3, 9), R(6, 10), t)
        u = lambda t: Rem(R(60, 420), R(4, 10), t); m = [LEFT[0], DOWN[1], LEFT[2], DOWN[2], LEFT[3], DOWN[4], LEFT[5]]
        return [p.stories('Do they need 1 more?', [VAN] + UP[1:], u, lambda s: s.q_ > 3), p.stories('Full or left over?', m, rm(50, 400, 4)), p.stories('Solve a story with 2 steps', R2, t2, lambda s: s.r > 1)], [prob(p(lambda: u(UP[1]))), prob(p(lambda: rm(50, 400)(DOWN[0])))]
    if k == 'solve-problems-with-multiplication-and-division':
        t2 = lambda t: Two(R(12, 60), R(4, 12), R(12, 40) if '{d}' in t[0] else R(25, 200), R(3, 10) if '{d}' in t[0] else 0, t); m = lambda t: MD(R(12, 95), R(3, 10), t); mx_ = [UP[1], UP[2], DOWN[0], LEFT[2], UP[6], DOWN[2], LEFT[3]]
        return [p.stories('Multiply or divide?', MDS, m, lambda s: s.y < 10), p.stories('Solve a story with 2 steps', T2, t2), p.stories('What does the remainder mean?', mx_, rm(50, 400))], [prob(p(lambda: m(MDS[3]))), prob(p(lambda: t2(T2[2])))]
L_ = ['g4-divide-a-4-digit-number-by-a-1-digit-number', 'g4-divide-with-an-area-model', 'g4-divide-with-remainders', 'g4-efficient-division', 'g4-short-division', 'g4-multi-step-word-problems-divide-and-interpret-the-remainder', 'g4-solve-problems-with-multiplication-and-division',
      'g5-divide-by-a-2-digit-number-with-an-area-model', 'g5-division-using-factors', 'g5-introduction-to-long-division', 'g5-long-division-with-remainders', 'g5-short-division', 'g5-solve-problems-with-division']
def lessons(): return {s: out(s, *lesson(s)) for s in L_}
