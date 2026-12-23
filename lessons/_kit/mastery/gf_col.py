"""Mastery Practice, Grade 2: add and subtract in columns, numbers to 1,000 (7 lessons), with the pieces of column.py.
LIST: b = how many digits the second number has; ex = the places that exchange (0 = the ones, 1 = the tens)."""
import random
from column import *
from column import pick as _pick

LIST = {
    'g2-add-two-numbers-no-exchange': dict(op='+', a=3, b=[2, 3], ex=[()]),
    'g2-add-2-digit-and-3-digit-numbers': dict(op='+', a=3, b=[2], ex=[(0,), (1,), (0, 1)]),
    'g2-add-two-numbers-across-a-100': dict(op='+', a=3, b=[3], ex=[(1,), (1,), (0, 1)]),
    'g2-subtract-two-numbers-no-exchange': dict(op='-', a=3, b=[2, 3], ex=[()]),
    'g2-subtract-two-numbers-across-a-10': dict(op='-', a=3, b=[3], ex=[(0,)]),
    'g2-subtract-two-numbers-across-a-100': dict(op='-', a=3, b=[3], ex=[(1,), (1,), (0, 1)]),
    'g2-subtract-a-2-digit-number-from-a-3-digit-number': dict(op='-', a=3, b=[2], ex=[(0,), (1,), (0, 1)]),
}
ADD = [('A school has {a} books. It buys {b} more books.', 'How many books are there now?', 'books'), ('A farm sells {a} eggs in May and {b} eggs in June.', 'How many eggs in all?', 'eggs'),
       ('{a} people visit a museum on Friday. {b} people visit on Saturday.', 'How many people in all?', 'people'), ('A bus drives {a} km. Then it drives {b} km more.', 'How far does it drive in all?', 'km'),
       ('Sara has QR {a}. Sara gets QR {b} more.', 'How much does Sara have now?', 'QR'), ('A shop sells {a} red pens and {b} blue pens.', 'How many pens in all?', 'pens'),
       ('One bag has a mass of {a} g. Another bag has a mass of {b} g.', 'What is the total mass?', 'g'), ('Team A scores {a} points. Team B scores {b} points.', 'How many points in all?', 'points')]
SUB = [('A farm has {a} eggs. It sells {b} eggs.', 'How many eggs are left?', 'eggs'), ('A school has {a} pencils. Students use {b} pencils.', 'How many pencils are left?', 'pencils'),
       ('Huda has QR {a}. Huda spends QR {b}.', 'How much is left?', 'QR'), ('A hall has {a} seats. {b} seats are full.', 'How many seats are empty?', 'seats'),
       ('Team A scores {a} points. Team B scores {b} points.', 'How many more points does Team A score?', 'points'), ('A rope is {a} cm long. Ali cuts off {b} cm.', 'How long is the rope now?', 'cm'),
       ('A library has {a} books. {b} books are taken out.', 'How many books are left?', 'books'), ('A shop has {a} dates. It sells {b} dates.', 'How many dates are left?', 'dates')]


def lesson(slug, L, info):
    r = random.Random(slug); seen = set(); turn = [0]; P_ = dict(op=L['op'], a=L['a'], b=L['b'], ex=[len(x) for x in L['ex']])
    def nx(L_=None, f=lambda a, b: True, one=False, E=L['ex']):
        want = E[turn[0] % len(E)] if not one else E[0]; L_ = L_ or dict(P_, b=[P_['b'][turn[0] % len(P_['b'])]])          # the 2 sizes of number take turns
        while True:
            o, a, b, z = _pick(r, L_, seen); W_ = work(o, a, b); ex = tuple(i for i, w in enumerate(W_[:-1]) if w['o']); s = solve(o, a, b)
            if ex == want and s > 20 and f(a, b): turn[0] += 1; return o, a, b, z
            seen.discard((a, b))
    short = dict(P_, b=[x for x in P_['b'] if x < 3] or P_['b']) if L['ex'] == [()] else P_          # no exchange: a shorter number to line up
    single = [x for x in L['ex'] if len(x) < 2] if P_['op'] == '-' else L['ex']          # Is it right?: one exchange, so the mistake is clear
    no0 = lambda a, b: '0' not in f'{a}{b}'
    def ok(a, b):
        st = r.getstate(); v, w = wrong(P_, (P_['op'], a, b, None), r); r.setstate(st); return v and 0 < v < 1000 and v != solve(P_['op'], a, b)
    rf = ok
    who = [w for w in WHO if w != 'Omar']; r.shuffle(who); pool = (ADD if P_['op'] == '+' else SUB)[:]; r.shuffle(pool); oks = [False, True] + r.sample([False, True, True, False], 4); vb = 'Add' if P_['op'] == '+' else 'Subtract'
    A, B, C = nx(one=True, f=no0), nx(short, lambda a, b: no0(a, b) and rf(a, b), True, single), nx(one=True, f=no0)
    t = [dict(name=f'{vb} in columns', chart=chartA(P_, A), finish=[calc(P_, nx(), 1, True), calc(P_, nx(), 0, True)], own=[calc(P_, nx()) for _ in range(4)]),
         dict(name='Is it right?', chart=chartB(P_, B, r), finish=[right(P_, nx(short, rf, E=single), who[i], oks[i], r, 1 - i) for i in range(2)], own=[right(P_, nx(short, rf, E=single), who[i], oks[i], r) for i in range(2, 6)]),
         dict(name='Solve a word problem', chart=chartC(P_, C, pool[6]), finish=[word(P_, nx(), pool[i], 1 - i) for i in range(2)], own=[word(P_, nx(), pool[i]) for i in range(2, 6)])]
    return dict(grade='2', cls='g2', std=info['ccss'].replace(', ', ' · '), title=info['title'], types=t, exit=[calc(P_, nx()), word(P_, nx(), pool[7])])


def lessons():
    I = index(); return {s: lesson(s, L, I[s]) for s, L in LIST.items()}
