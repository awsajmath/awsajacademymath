"""Mastery Practice: Grade 2 fractions that the Grade 3 to 5 generators can make, with Grade 2 numbers."""
import json, re
from column import index
import fracadd, fraccmp, fracmul

D8 = [3, 4, 5, 6, 7, 8, 9, 10]


class Set(fracmul.Of):
    """a/b of a set of n, Grade 2 numbers"""
    title = 'Find a fraction of a set'
    def ok(s): return super().ok() and s.a > 1 and s.n <= 40
    def neat(s): return s.b in (3, 4, 5) and s.k in range(2, 7)
    def okw(s): return s.k != s.r_
    @property
    def r_(s): return s.k * s.a


class Unit(fracmul.Of):
    """1/b of a set of n"""
    title = 'Find 1 part of a set'
    @staticmethod
    def make(r, L): b = r.choice(L['d']); return 1, b, b * r.choice(L['n'])
    def ok(s): return s.n <= 50
    def neat(s): return s.b in (3, 4, 5) and s.k in range(3, 9)
    def okw(s): return s.n - s.b != s.k
    def how(s): return [f'The bottom number is {s.b}. Make [[{s.b}]] equal parts.', f'Divide: {s.n} ÷ {s.b} = [[{s.k}]]', f'Check: {s.b} × {s.k} = [[{s.n}]]']
    def say(s): return f'I make {s.b} equal parts. / 1 part is the answer.'
    def cv(s): return ([f'Take {s.n} counters.', f'Share them into {s.b} equal groups.', 'Count 1 group.'], [f'Draw a bar with {s.b} equal parts.', f'Share {s.n} into the parts.', 'Read 1 part.'])
    def cards(s):
        c, _, _ = super().cards(); b, n, k = s.b, s.n, s.k; T = lambda i, t, w: (t, w, c[i][2])
        return ([T(0, 'Make equal parts', f'The bottom number says {{y:{b} equal parts}}. {{b:{n}}} ÷ {{y:{b}}} = {k}.'), T(1, 'Take 1 part', f'The top number says take {{o:1 part}}. 1 part is {{y:{k}}}.'),
                 T(2, 'Check', f'{{o:1 part}} and the other {b - 1} make the whole. {k} + {n - k} = {{b:{n}}}. {{g:✓}}')],
                f'Do not take away {b}. 1/{b} of {n} is <b>not</b> {n} − {b}.', f'“1/{b} of {n} means {n} divided by {b}. It is {k}.”')
    def wrong(s): return (s.n - s.b, 0, 1), f'took away {s.b}', f'Divide by {s.b}.'

Set.__name__ = Unit.__name__ = 'Of'      # the word problems and charts of fracmul go by the name


def unit_group(r, m, L, k): return [(0, 1, d) for d in r.sample([2, 3, 4, 5, 6, 7, 8, 9, 10, 12], k)]


def lessons():
    I = index(); o = {}
    o['g2-add-fractions'] = fracadd.lesson('g2-add-fractions', dict(op='+', dens='same', d=D8, form='ff', over=False), I['g2-add-fractions'])
    o['g2-add-fractions'] = json.loads(json.dumps(o['g2-add-fractions']).replace('How long are they in all?', 'Find how long they are in all.'))
    o['g2-subtract-fractions'] = fracadd.lesson('g2-subtract-fractions', dict(op='-', dens='same', d=D8, form='ff'), I['g2-subtract-fractions'])
    s = 'g2-compare-and-order-non-unit-fractions'; o[s] = fraccmp.lesson(s, dict(modes=['same', 'top'], d=D8), I[s])
    s = 'g2-compare-and-order-unit-fractions'; g = fraccmp.group
    try: fraccmp.group = unit_group; o[s] = fraccmp.lesson(s, dict(modes=['top'], d=D8), I[s])
    finally: fraccmp.group = g
    for s, C, L in [('g2-equivalent-fractions-as-bar-models', fraccmp.Eqv12, dict(way='up', a=range(1, 6), d=[2, 3, 4, 5, 6], k=range(2, 6))),
                    ('g2-equivalent-fractions-on-a-number-line', fraccmp.EqvL12, dict(way='both', a=range(1, 6), d=[2, 3, 4, 5, 6], k=range(2, 5))),
                    ('g2-unit-fractions-of-a-set-of-objects', Unit, dict(d=[2, 3, 4, 5, 6, 10], n=range(2, 11))),
                    ('g2-non-unit-fractions-of-a-set-of-objects', Set, dict(d=[3, 4, 5, 6, 8], n=range(2, 9)))]:
        o[s] = fracmul.lesson(s, C, L, I[s])
    for l in o.values():                                    # 1 part, not 1 parts
        for t in l['types']:
            t['chart'] = re.sub(r'(?<![\d ])1 (\w+th|third|part)s\b', r'1 \1', t['chart'])
            for p in t['finish'] + t['own'] + l['exit']: p['how'] = [h.replace('Look: the tops are the same. They are [[1]].', 'Look: all the tops are [[1]].') for h in p['how']]
    return o
