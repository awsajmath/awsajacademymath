"""Mastery Practice: the Kindergarten number lessons. Each lesson = 3 types; a type = a list of all the problems that fit, and the
numbers are picked from it by the lesson's own name (no two the same). The kinds of problems are in gh_kinds.py."""
import random
from collections import Counter
from draw import *
from column import WHO, index
from gh_kinds import *

R_ = range
# ------------------------------------------------------------------ stories: (words, unit, name of the type)
MORE = 'Add more in a story'; TOG = 'Put together in a story'; LEFT = 'How many are left?'
ADD = [('{a} birds. {b} more birds come. How many birds now?', 'birds'), ('{a} cars. {b} more cars come. How many cars now?', 'cars'), ('{a} children play. {b} more children come. How many children now?', 'children'), ('Huda has {a} pens. Huda gets {b} more pens. How many pens now?', 'pens'),
       ('{a} fish. {b} more fish come. How many fish now?', 'fish'), ('Ali has {a} dates. Ali gets {b} more dates. How many dates now?', 'dates'), ('{a} cats. {b} more cats come. How many cats now?', 'cats'), ('{a} books. Put {b} more books. How many books now?', 'books')]
BOTH = [('{a} red cars. {b} blue cars. How many cars in all?', 'cars'), ('{a} boys. {b} girls. How many children in all?', 'children'), ('{a} big balls. {b} small balls. How many balls in all?', 'balls'), ('{a} cats. {b} birds. How many pets in all?', 'pets'),
        ('{a} green apples. {b} red apples. How many apples in all?', 'apples'), ('{a} blue pens. {b} red pens. How many pens in all?', 'pens'), ('{a} white eggs. {b} brown eggs. How many eggs in all?', 'eggs')]
TAKE = [('{a} birds. {b} fly away. How many birds are left?', 'birds'), ('{a} cookies. Sara eats {b}. How many cookies are left?', 'cookies'), ('{a} cars. {b} cars go. How many cars are left?', 'cars'), ('{a} balloons. {b} pop. How many balloons are left?', 'balloons'),
        ('{a} children play. {b} go home. How many children are left?', 'children'), ('{a} apples. Omar eats {b}. How many apples are left?', 'apples'), ('{a} fish. {b} swim away. How many fish are left?', 'fish'), ('Noor has {a} pens. Noor gives away {b}. How many pens are left?', 'pens')]
UP1 = [('{n} birds. 1 more bird comes. How many birds now?', 'birds'), ('{n} cars. 1 more car comes. How many cars now?', 'cars'), ('{n} children sit. 1 more child sits. How many children now?', 'children'), ('Ali has {n} dates. Ali gets 1 more. How many dates now?', 'dates'), ('{n} cats. 1 more cat comes. How many cats now?', 'cats'), ('Huda has {n} pens. Huda gets 1 more. How many pens now?', 'pens'), ('{n} books. Put 1 more book. How many books now?', 'books')]
DN1 = [('{n} birds. 1 bird flies away. How many birds are left?', 'birds'), ('{n} cars. 1 car goes. How many cars are left?', 'cars'), ('{n} cookies. Sara eats 1. How many cookies are left?', 'cookies'), ('{n} balloons. 1 balloon pops. How many are left?', 'balloons'), ('{n} children play. 1 child goes home. How many are left?', 'children'), ('{n} apples. Omar eats 1. How many apples are left?', 'apples'), ('{n} cups. 1 cup breaks. How many cups are left?', 'cups')]
PART = [('{c} balls. {a} are red. The rest are blue. How many are blue?', 'blue balls'), ('{c} children. {a} are boys. How many are girls?', 'girls'), ('{c} cups. {a} are full. How many are empty?', 'empty cups'), ('{c} pens. {a} are in the box. How many are not in the box?', 'pens'), ('{c} cats. {a} are black. The rest are white. How many are white?', 'white cats'), ('{c} eggs. {a} are brown. The rest are white. How many are white?', 'white eggs'), ('{c} cars. {a} are big. The rest are small. How many are small?', 'small cars'), ('{c} chairs. {a} are full. How many are empty?', 'empty chairs')]
GOT = [('Huda has {a} pens. Huda gets more. Now Huda has {c}. How many pens did Huda get?', 'pens'), ('{a} birds. More birds come. Now there are {c}. How many birds came?', 'birds'), ('Ali has {a} dates. Ali gets more. Now Ali has {c}. How many dates did Ali get?', 'dates'), ('{a} cars. More cars come. Now there are {c}. How many cars came?', 'cars'), ('{a} children play. More come. Now there are {c}. How many children came?', 'children'), ('{a} fish. More fish come. Now there are {c}. How many fish came?', 'fish'), ('{a} cats. More cats come. Now there are {c}. How many cats came?', 'cats')]
THAN = [('Ali has {a} cars. Sara has {b}. How many more does Ali have?', 'cars'), ('Reem has {a} pens. Omar has {b}. How many more does Reem have?', 'pens'), ('{a} cats. {b} birds. How many more cats are there?', 'cats'), ('{a} red balls. {b} blue balls. How many more red balls?', 'red balls'), ('Noor has {a} dates. Hamad has {b}. How many more does Noor have?', 'dates'), ('{a} boys. {b} girls. How many more boys?', 'boys'), ('{a} big cups. {b} small cups. How many more big cups?', 'big cups')]
FEW = [('Ali has {a} cars. Sara has {b}. How many fewer does Sara have?', 'cars'), ('Huda has {a} pens. Yusuf has {b}. How many fewer does Yusuf have?', 'pens'), ('{a} cats. {b} birds. How many fewer birds are there?', 'birds'), ('{a} red balls. {b} blue balls. How many fewer blue balls?', 'blue balls'), ('Noor has {a} books. Khalid has {b}. How many fewer does Khalid have?', 'books'), ('{a} boys. {b} girls. How many fewer girls?', 'girls'), ('{a} big cups. {b} small cups. How many fewer small cups?', 'small cups')]
BOX = [('{t} boxes of 10 pens. {o} more pens. How many pens?', 'pens'), ('{t} bags of 10 dates. {o} more dates. How many dates?', 'dates'), ('{t} rows of 10 chairs. {o} more chairs. How many chairs?', 'chairs'), ('{t} trays of 10 cookies. {o} more cookies. How many cookies?', 'cookies'), ('{t} bags of 10 balls. {o} more balls. How many balls?', 'balls'), ('{t} boxes of 10 eggs. {o} more eggs. How many eggs?', 'eggs'), ('{t} piles of 10 books. {o} more books. How many books?', 'books')]
BOX1 = [(t.replace('{t} boxes', '1 box').replace('{t} bags', '1 bag').replace('{t} rows', '1 row').replace('{t} trays', '1 tray').replace('{t} piles', '1 pile'), u) for t, u in BOX]
OUT = [('{n} pens. 10 are in the box. How many are not in the box?', 'pens'), ('{n} eggs. 10 are in the box. How many are not in the box?', 'eggs'), ('{n} balls. 10 are in the box. How many are not in the box?', 'balls'), ('{n} cars. 10 are in the box. How many are not in the box?', 'cars')]
TEN = [('{t} boxes of 10 pens. How many pens?', 'pens'), ('{t} bags of 10 dates. How many dates?', 'dates'), ('{t} rows of 10 chairs. How many chairs?', 'chairs'), ('{t} trays of 10 cookies. How many cookies?', 'cookies'), ('{t} bags of 10 balls. How many balls?', 'balls'), ('{t} boxes of 10 eggs. How many eggs?', 'eggs'), ('{t} piles of 10 books. How many books?', 'books')]
EACH = [('{g} plates. {e} dates on each plate. How many dates?', 'dates'), ('{g} bags. {e} balls in each bag. How many balls?', 'balls'), ('{g} boxes. {e} pens in each box. How many pens?', 'pens'), ('{g} trees. {e} birds in each tree. How many birds?', 'birds'), ('{g} rows. {e} chairs in each row. How many chairs?', 'chairs'), ('{g} plates. {e} cookies on each plate. How many cookies?', 'cookies'), ('{g} cars. {e} children in each car. How many children?', 'children')]
TWOS = [('{g} children. {e} shoes each. How many shoes?', 'shoes'), ('{g} birds. {e} legs each. How many legs?', 'legs'), ('{g} children. {e} hands each. How many hands?', 'hands'), ('{g} bikes. {e} wheels each. How many wheels?', 'wheels'), ('{g} cats. {e} eyes each. How many eyes?', 'eyes'), ('{g} plates. {e} dates on each plate. How many dates?', 'dates'), ('{g} children. {e} socks each. How many socks?', 'socks')]
FIVES = [('{g} hands. {e} fingers on each hand. How many fingers?', 'fingers'), ('{g} bags. {e} balls in each bag. How many balls?', 'balls'), ('{g} rows. {e} chairs in each row. How many chairs?', 'chairs'), ('{g} plates. {e} dates on each plate. How many dates?', 'dates'), ('{g} boxes. {e} pens in each box. How many pens?', 'pens'), ('{g} flowers. {e} petals each. How many petals?', 'petals'), ('{g} trees. {e} birds in each tree. How many birds?', 'birds')]
MAKE = [('{n} pens. Make groups of {e}. How many groups?', ''), ('{n} balls. Make groups of {e}. How many groups?', ''), ('{n} cups. Make groups of {e}. How many groups?', ''), ('{n} books. Make groups of {e}. How many groups?', ''), ('{n} dates. Make groups of {e}. How many groups?', ''), ('{n} eggs. Make groups of {e}. How many groups?', ''), ('{n} cars. Make groups of {e}. How many groups?', '')]
SHARE = [('Share {n} dates on {g} plates. How many on each plate?', 'dates'), ('Share {n} balls into {g} bags. How many in each bag?', 'balls'), ('Share {n} pens into {g} boxes. How many in each box?', 'pens'), ('Share {n} cookies on {g} plates. How many on each plate?', 'cookies'), ('Share {n} eggs into {g} boxes. How many in each box?', 'eggs'), ('Share {n} cars into {g} groups. How many in each group?', 'cars'), ('Share {n} books into {g} bags. How many in each bag?', 'books')]
WORTH = [('1 counter is worth {e}. There are {g} counters. What is the total?', '')]
NOTES = [('{g} notes of QR {e}. What is the total?', '', 'Add the notes', 'QR')]


def both(c, L, name):
    """a type with both ways (1 more and 1 less, come and go): its chart and its steps show both"""
    way = lambda s: s.d > 0 if isinstance(s, (Step, Seq)) else isinstance(s, Add) if getattr(s, 'way', '') == 'line' else None
    if len({way(s) for s in [c] + L}) > 1:
        for s in [c] + L: s.mix = True
        if name: c.title = name
    if name and isinstance(c, (Tens, TO)): c.title = name
    for s in [c] + L:
        if isinstance(s, Cmp): s.nearset = all(x.same() for x in [c] + L)


def lesson(slug, info, spec):
    r = random.Random(slug); keys, texts, now = Counter(), set(), set(); who = [w for w in WHO if w != 'Omar']; r.shuffle(who); wi = iter(who * 4)
    def one(pool, f=lambda s: True, tag=''):
        """a problem from the list that is not in the lesson yet: first new numbers, then the same numbers in a new kind"""
        L = [s for s in pool if (not callable(getattr(s, 'ok', None)) or s.ok()) and tag + s.text() not in texts and f(s)]; assert L, f'{slug}: no problems left ({type(pool[0]).__name__})'
        L = [s for s in L if s.key() not in now] or L; m = min(keys[s.key()] for s in L); s = r.choice([s for s in L if keys[s.key()] == m]); keys[s.key()] += 1; now.add(s.key()); texts.add(tag + s.text()); return s
    def six(pool, nice=None, name=None):
        now.clear()
        c = one(pool, nice) if nice else one(pool); texts.discard(c.text()); k0 = c.text()
        L = sorted([one(pool, lambda s: s.text() != k0) for _ in R_(6)], key=lambda s: s.size()); texts.add(k0); both(c, L, name)
        return dict(name=name or c.title, chart=c.chart(), finish=[prob(L[0], 1, True), prob(L[1])], own=[prob(s) for s in L[2:]])
    def tell(tpl, mk, nice=None, name=''):
        """stories: tpl = 7 or more stories, mk(story) = the problems it can have"""
        now.clear(); T_ = r.sample(tpl, 7) if len(tpl) > 6 else [tpl[i % len(tpl)] for i in R_(7)]; T_ = [(*t, name) if len(t) < 3 else t for t in T_]
        c = one(mk(T_[0]), nice) if nice else one(mk(T_[0])); L = sorted([one(mk(t)) for t in T_[1:]], key=lambda s: s.size()); both(c, L, name)
        return dict(name=name or c.title, chart=c.chart(), finish=[prob(L[0], 1, True), prob(L[1])], own=[prob(s) for s in L[2:]])
    def right(pool, nice=None, C=Right):
        now.clear(); g = lambda s: s.wrong()[0] != s.a and str(s.wrong()[0]) != '0'; c = one(pool, lambda s: g(s) and (not nice or nice(s)), 'right '); ch = C(c, 'Omar', False).chart()
        L = sorted([one(pool, g, 'right ') for _ in R_(6)], key=lambda s: s.size()); ok = [False, True] + r.sample([False, False, True, True], 4)
        return dict(name='Is it right?', chart=ch, finish=[prob(C(L[i], next(wi), ok[i]), 1 - i, i == 0) for i in (0, 1)], own=[prob(C(L[i], next(wi), ok[i])) for i in R_(2, 6)])
    ty, ex = spec(r, six, tell, right, one)
    ty = [t() if callable(t) else t for t in ty]; now.clear(); ex = [prob(e() if callable(e) else one(e)) for e in ex]
    for t in ty: t['name'] = t['name'].replace('&lt;', '<').replace('&gt;', '>')      # the page makes the name safe itself
    return dict(grade='K', cls='gk', std=info['ccss'].replace(', ', ' · '), title=info['title'], types=ty, exit=ex)


# ------------------------------------------------------------------ the lists of problems
steps = lambda a, b, d, form='is': [Step(n, d, form) for n in R_(a, b + 1)]
stst = lambda a, b, d: lambda t: [Step(n, d, 'st', t) for n in R_(a, b + 1)]
def seqs(lo, hi, d, gaps=((3, 4),), n=5, at=None): u = abs(d); return [Seq(a, d, n, g) for g in gaps for a in R_(lo, hi + 1) if lo <= a + d * (n - 1) <= hi and lo <= a <= hi and (a % u == 0 if at is None else a % u == at)]
END, MID = ((3, 4),), ((2, 3), (1, 2))
adds = lambda m, lo=1, way='dots', st=None, bs=None, mn=2: [Add(a, b, st, way) for a in R_(lo, m + 1) for b in (bs or R_(lo, m + 1)) if mn <= a + b <= m]
subs = lambda m, way='cross', st=None, bs=None, mn=2, left=0, first=False: [Sub(a, b, st, way, first) for a in R_(mn, m + 1) for b in (bs or R_(1, m + 1)) if a - b >= left and b]
miss = lambda cs, form, lo=1, st=None: [Miss(x, c - x, form, st) for c in cs for x in R_(lo, c) if c - x >= (2 if st else 1)]
def cmps(L, form='sign', eq=False, f=lambda a, b: True): return [Cmp(a, b, form) for a in L for b in L if (eq or a != b) and f(a, b)]
tos = lambda ts, form='n', st=None, os=R_(1, 10): [TO(t, o, form, st) for t in ts for o in os]


S = {}
def L_(slug):
    def d(f): S[slug] = f; return f
    return d

@L_('k-1-more')
def _(r, six, tell, right, one): return [lambda: six(steps(0, 9, 1), lambda s: 3 < s.n < 8), lambda: tell(UP1, stst(2, 9, 1), lambda s: 3 < s.n < 8, '1 more in a story'), lambda: right(steps(1, 9, 1), lambda s: 3 < s.n < 8)], [steps(0, 9, 1, 'af'), lambda: Step(r.randrange(4, 9), 1, 'st', ('{n} balls. 1 more ball comes. How many balls now?', 'balls'))]
@L_('k-1-less')
def _(r, six, tell, right, one): return [lambda: six(steps(1, 10, -1), lambda s: 3 < s.n < 9), lambda: tell(DN1, stst(3, 10, -1), lambda s: 3 < s.n < 9, '1 less in a story'), lambda: right(steps(2, 10, -1), lambda s: 3 < s.n < 9)], [steps(1, 10, -1, 'af'), lambda: Step(r.randrange(4, 10), -1, 'st', ('{n} balls. 1 ball rolls away. How many balls are left?', 'balls'))]
@L_('k-1-more-1-less')
def _(r, six, tell, right, one): return [lambda: six(steps(11, 49, 1), lambda s: 22 < s.n < 38 and s.n % 10 in (4, 5, 6)), lambda: six(steps(12, 50, -1), lambda s: 22 < s.n < 38 and s.n % 10 in (4, 5, 6)), lambda: six([s for s in steps(11, 48, 1, 'inv') + steps(13, 50, -1, 'inv')], lambda s: 22 < s.n < 38 and s.d > 0)], [steps(20, 49, 1), steps(20, 50, -1)]
@L_('k-1-more-and-1-less')
def _(r, six, tell, right, one):
    st = lambda t: [Step(n, 1 if 'more' in t[0] else -1, 'st', t) for n in R_(8, 20)]; mix = [x for p in zip(r.sample(UP1, 4), r.sample(DN1, 4)) for x in p][:7]
    return [lambda: six(steps(5, 19, 1), lambda s: 12 < s.n < 17), lambda: six(steps(6, 20, -1), lambda s: 12 < s.n < 18), lambda: tell(mix, st, lambda s: 12 < s.n < 17, '1 more or 1 less in a story')], [steps(10, 19, 1), steps(11, 20, -1)]
@L_('k-20-30-40-and-50')
def _(r, six, tell, right, one):
    g = (((2, 3), 4), ((1, 2), 4), ((2, 3), 5), ((3, 4), 5)); q = [Seq(a, d, n, gp) for gp, n in g for d in (10, -10) for a in R_(0, 60, 10) if 0 <= a + d * (n - 1) <= 50]
    return [lambda: six([Tens(t, f) for t in (2, 3, 4, 5) for f in 'nto'], lambda s: s.form == 'n' and s.t == 3, 'Tens and the number'), lambda: six(q, lambda s: s.up and s.gap == (2, 3)), lambda: tell(TEN, lambda t: [Tens(k, 'st', t) for k in (2, 3, 4, 5)], None, 'Boxes of 10')], [[Tens(t, f) for t in (2, 3, 4, 5) for f in 'nt'], [Tens(t, 'st', ('{t} bags of 10 apples. How many apples?', 'apples')) for t in (2, 3, 4, 5)]]
@L_('k-add-and-subtract-within-5-written-vertically-column-form')
def _(r, six, tell, right, one): return [lambda: six(adds(5, 0, 'col', mn=2), lambda s: s.y > 1 and s.x > 1), lambda: six(subs(5, 'col'), lambda s: s.y == 2 and s.x > 3), lambda: right(adds(5, 1, 'col') + subs(5, 'col', left=1), lambda s: isinstance(s, Add) and s.a == 5)], [adds(5, 1, 'col'), subs(5, 'col', left=1)]
@L_('k-add-by-counting-on-within-20')
def _(r, six, tell, right, one):
    A = lambda st=None: [Add(a, b, st, 'line') for a in R_(6, 19) for b in (2, 3, 4) if 9 < a + b < 21]; n = lambda s: s.y == 3 and 10 < s.x < 16
    return [lambda: six(A(), n), lambda: tell(ADD, A, n, MORE), lambda: right(A(), n)], [A(), A()]
@L_('k-add-equal-groups')
def _(r, six, tell, right, one):
    G = [(g, e) for e, m in ((2, 6), (3, 4), (5, 5), (10, 5)) for g in R_(2, m + 1)]
    return [lambda: six([Gr(g, e, '+') for g, e in G], lambda s: (s.g, s.e) == (4, 2)), lambda: six([Gr(g, e, 'g') for g, e in G], lambda s: (s.g, s.e) == (3, 5)), lambda: tell(EACH, lambda t: [Gr(g, e, 'st', t) for g, e in G if e < 6 and ('car' not in t[0] or e < 5)], lambda s: s.g < 5, 'Equal groups in a story')], [[Gr(g, e, '+') for g, e in G], [Gr(g, e, 'g') for g, e in G]]
teen = lambda o, k=False, lo=2: [Teen(a, b, o, k) for a in R_(11, 20) for b in R_(lo, 9)]
@L_('k-add-ones-using-number-bonds')
def _(r, six, tell, right, one): return [lambda: six(teen('+', True), lambda s: s.i > 2 and s.y > 2), lambda: six(teen('+'), lambda s: s.i > 2 and s.y > 2), lambda: right(teen('+'), lambda s: s.i > 2)], [teen('+', True), teen('+')]
@L_('k-add-or-subtract-1-or-2')
def _(r, six, tell, right, one):
    mk = lambda t: [Add(a, 2, t, 'line') for a in R_(2, 9)] if 'more' in t[0] or 'Put' in t[0] else [Sub(a, 2, t, 'line') for a in R_(4, 11)]; mix = [x for p in zip(r.sample(ADD, 4), r.sample(TAKE, 4)) for x in p][:7]
    return [lambda: six(adds(10, 1, 'line', bs=(1, 2)), lambda s: s.y == 2 and s.x > 3), lambda: six(subs(10, 'line', bs=(1, 2)), lambda s: s.y == 2 and s.x > 5), lambda: tell(mix, mk, None, 'Add or subtract in a story')], [adds(10, 3, 'line', bs=(1, 2)), subs(10, 'line', bs=(1, 2), mn=4)]
@L_('k-addition-add-more')
def _(r, six, tell, right, one): return [lambda: six(adds(10, 2, 'line'), lambda s: 2 < s.y < 5 and s.x > 2), lambda: tell(ADD, lambda t: adds(10, 2, 'dots', t), lambda s: 2 < s.y < 5, MORE), lambda: tell(GOT, lambda t: miss(R_(5, 11), 'st', 2, t), lambda s: 1 < s.y < 5, 'How many more came?')], [adds(10, 2, 'line'), lambda: one(adds(10, 2, 'dots', ('{a} balls. {b} more balls come. How many balls now?', 'balls', MORE)))]
@L_('k-addition-problems')
def _(r, six, tell, right, one): return [lambda: tell(BOTH, lambda t: adds(10, 2, 'dots', t), lambda s: 2 < s.y < 5, TOG), lambda: tell(ADD, lambda t: adds(10, 2, 'dots', t), lambda s: 2 < s.y < 5, MORE), lambda: tell(GOT, lambda t: miss(R_(5, 11), 'st', 2, t), lambda s: 1 < s.y < 5, 'How many more came?')], [lambda: one(adds(10, 2, 'dots', ('{a} red cups. {b} blue cups. How many cups in all?', 'cups', TOG))), lambda: one(adds(10, 2, 'dots', ('{a} balls. {b} more balls come. How many balls now?', 'balls', MORE)))]

# ------------------------------------------------------------------ compare, order
BIG = R_(21, 100); SAMET = lambda a, b: a // 10 == b // 10 and a % 10 and b % 10; DIFT = lambda a, b: a // 10 != b // 10 and a % 10 != b % 10 and (a // 10 > b // 10) != (a % 10 > b % 10)
def eqs(L): return [Cmp(a, a) for a in L if a < 11 or a % 10 > 1]
@L_('k-compare-any-two-numbers')
def _(r, six, tell, right, one):
    p = lambda f: cmps(BIG, f, f=DIFT); nice = lambda s: abs(s.x - s.y) > 20 and 20 < min(s.x, s.y) and max(s.x, s.y) < 80
    return [lambda: six(p('great'), nice), lambda: six(p('sign') + eqs(BIG) * 9, lambda s: nice(s) and s.x != s.y), lambda: right(p('sign'), nice, CmpR)], [p('great'), p('sign')]
@L_('k-compare-numbers-with-the-same-number-of-tens')
def _(r, six, tell, right, one):
    p = lambda f: cmps(BIG, f, f=SAMET); return [lambda: six(p('great'), lambda s: s.y < 60), lambda: six(p('sign') + eqs(BIG), lambda s: s.x != s.y and s.y < 60), lambda: right(p('sign'), lambda s: s.y < 60, CmpR)], [p('great'), p('sign')]
@L_('k-compare-numbers')
def _(r, six, tell, right, one):
    p = lambda f, e=False: cmps(R_(0, 11), f, e); n = lambda s: 1 < abs(s.x - s.y) < 5 and min(s.x, s.y) > 2 and max(s.x, s.y) < 9
    return [lambda: six(p('great'), n), lambda: six(p('sign') + eqs(R_(2, 10)), n), lambda: right(p('sign'), n, CmpR)], [p('less'), p('sign')]
@L_('k-less-than-greater-than-equal-to')
def _(r, six, tell, right, one):
    p = lambda f, e=False: cmps(R_(0, 11), f, e); n = lambda s: 1 < abs(s.x - s.y) < 5 and min(s.x, s.y) > 2 and max(s.x, s.y) < 9
    return [lambda: six(p('sign') + eqs(R_(1, 11)), n), lambda: six(p('word'), n), lambda: right(p('sign'), n, CmpR)], [p('sign'), p('word')]
@L_('k-compare-numbers-to-20')
def _(r, six, tell, right, one):
    p = lambda f: cmps(R_(8, 21), f, f=lambda a, b: max(a, b) > 10); n = lambda s: 1 < abs(s.x - s.y) < 5 and max(s.x, s.y) < 17
    return [lambda: six(p('great'), n), lambda: six(p('less'), n), lambda: six(p('sign'), n)], [p('great'), p('sign')]
@L_('k-fewer-more-same')
def _(r, six, tell, right, one):
    U = ['cars', 'pens', 'dates', 'balls', 'books', 'cookies', 'eggs']; NM = ['Ali', 'Sara', 'Hamad', 'Noor', 'Khalid', 'Reem', 'Yusuf', 'Huda']
    def ppl(C, *a): x, y = r.sample(NM, 2); return C(*a, x, y, r.choice(U))
    P2 = [(a, b) for a in R_(2, 11) for b in R_(2, 11) if a != b]; n = lambda s: 1 < abs(s.x - s.y) < 4 and 3 < max(s.x, s.y) < 8
    return [lambda: six([ppl(Who, a, b, 'great') for a, b in P2], n), lambda: six([ppl(Who, a, b, 'less') for a, b in P2], n), lambda: six([ppl(Same, a, a) for a in R_(2, 11)] * 4 + [ppl(Same, a, b) for a, b in P2 if abs(a - b) < 3], lambda s: s.x == s.y == 5)], [[ppl(Who, a, b, 'great') for a, b in P2], [ppl(Who, a, b, 'less') for a, b in P2]]
def trip(lo, hi, form, gap=1): return [Order(t, form) for a in R_(lo, hi + 1) for b in R_(lo, hi + 1) for c in R_(lo, hi + 1) for t in [(a, b, c)] if min(abs(a - b), abs(b - c), abs(a - c)) >= gap]
@L_('k-order-numbers-to-20')
def _(r, six, tell, right, one): n = lambda s: s.L[1] == min(s.L) and max(s.L) > 12; return [lambda: six(trip(6, 20, 'up', 2), n), lambda: six(trip(6, 20, 'down', 2), n), lambda: six(trip(6, 20, 'top'), n)], [trip(6, 20, 'up'), trip(6, 20, 'down')]
@L_('k-order-objects-and-numbers')
def _(r, six, tell, right, one): n = lambda s: s.L[1] == min(s.L); return [lambda: six(trip(1, 10, 'up'), n), lambda: six(trip(1, 10, 'down'), n), lambda: six(trip(1, 10, 'top'), n)], [trip(1, 10, 'up'), trip(1, 10, 'low')]


# ------------------------------------------------------------------ counting
@L_('k-count-backwards-within-10')
def _(r, six, tell, right, one): return [lambda: six(seqs(0, 10, -1), lambda s: s.L[0] == 8), lambda: six(steps(1, 10, -1, 'af'), lambda s: 3 < s.n < 9), lambda: six(seqs(0, 10, -1, MID), lambda s: s.gap == (2, 3))], [seqs(0, 10, -1, ((2, 3),), 4), steps(2, 10, -1, 'af')]
def cnt(lo, hi, m): return lambda r, six, tell, right, one: ([lambda: six(seqs(lo, hi, 1), lambda s: s.L[0] % 10 == 6), lambda: six(seqs(lo, hi, -1), lambda s: s.L[0] % 10 == 2), lambda: six(steps(lo, hi - 1, 1, 'af') + steps(lo + 1, hi, -1, 'af'), lambda s: s.d > 0 and s.n % 10 in (5, 6), 'Before and after')], [seqs(lo, hi, 1, MID), seqs(lo, hi, -1, MID)])
S['k-count-from-20-to-50'] = cnt(20, 50, 0); S['k-count-from-50-to-100'] = cnt(50, 100, 0); S['k-count-within-20'] = cnt(5, 20, 0)
@L_('k-count-in-10s')
def _(r, six, tell, right, one):
    q = lambda d: [s for g, n in (((2, 3), 4), ((3, 4), 5), ((1, 2), 4), ((1, 2), 5), ((2, 3), 5)) for s in seqs(0, 50, d, (g,), n)]
    return [lambda: six(q(10), lambda s: s.gap == (3, 4) and s.L[0] == 10), lambda: six(q(-10), lambda s: s.gap == (3, 4) and s.L[0] == 50), lambda: tell(TEN, lambda t: [Tens(k, 'st', t) for k in (2, 3, 4, 5)], None, 'Groups of 10')], [lambda: Seq(6, 10, 5, (3, 4)), [Tens(t, 'n') for t in (2, 3, 4, 5)]]
@L_('k-count-in-2s')
def _(r, six, tell, right, one): return [lambda: six(seqs(2, 24, 2), lambda s: s.L[0] == 4), lambda: six(seqs(0, 24, -2), lambda s: s.L[0] == 12), lambda: tell(TWOS, lambda t: [Gr(g, 2, 'st', t) for g in R_(2, 9)], lambda s: s.g == 4, 'Count by 2s in a story')], [seqs(2, 24, 2, MID), seqs(0, 24, -2, MID)]
@L_('k-count-in-5s')
def _(r, six, tell, right, one): return [lambda: six(seqs(0, 50, 5) + seqs(0, 50, 5, ((2, 3),)), lambda s: s.L[0] == 5), lambda: six(seqs(0, 50, -5) + seqs(0, 50, -5, ((2, 3),)), lambda s: s.L[0] == 30 and s.gap == (3, 4)), lambda: tell(FIVES, lambda t: [Gr(g, 5, 'st', t) for g in R_(2, 8)], lambda s: s.g == 3, 'Count by 5s in a story')], [seqs(0, 50, 5, ((1, 2), (2, 3))), seqs(0, 50, -5, ((1, 2), (2, 3)))]
@L_('k-count-on-from-any-number')
def _(r, six, tell, right, one): return [lambda: six(seqs(1, 10, 1) + seqs(1, 10, 1, ((2, 3),), 4), lambda s: s.L[0] == 4 and s.gap == (3, 4)), lambda: six([From(n, k) for n in R_(1, 9) for k in R_(2, 7) if n + k < 11], lambda s: s.k == 3 and s.n > 3), lambda: six(steps(0, 9, 1, 'af'), lambda s: 3 < s.n < 8)], [seqs(1, 10, 1, MID), [From(n, k) for n in R_(2, 9) for k in (2, 3, 4) if n + k < 11]]


# ------------------------------------------------------------------ tens and ones
@L_('k-count-by-making-groups-of-tens')
def _(r, six, tell, right, one): T3 = (2, 3, 4); return [lambda: six(tos(T3), lambda s: s.o not in (s.t, 1)), lambda: tell(BOX, lambda t: tos(T3, 'st', t, R_(2, 10)), lambda s: s.o != s.t, 'Boxes of 10 and more'), lambda: six(tos(T3, 'to'), lambda s: s.o not in (s.t, 1))], [tos(T3), tos(T3, 'to')]
@L_('k-groups-of-tens-and-ones')
def _(r, six, tell, right, one): T3 = (1, 2, 3, 4); n = lambda s: s.t > 1 and s.o not in (s.t, 1); return [lambda: six(tos(T3), n), lambda: six(tos(T3, 'to'), n), lambda: right([s for s in tos(T3) if s.o != s.t], n)], [tos(T3), tos(T3, 'to')]
@L_('k-partition-into-tens-and-ones')
def _(r, six, tell, right, one): T3 = (2, 3, 4); n = lambda s: s.t > 1 and s.o not in (s.t, 1); return [lambda: six(tos(T3, 'to'), n), lambda: six(tos(T3, '=') + tos(T3, 't'), lambda s: n(s) and s.form == '=', 'Find the missing part'), lambda: six(tos(T3, '+'), n)], [tos(T3, 'to'), tos(T3, '=')]
@L_('k-tens-to-100')
def _(r, six, tell, right, one):
    q = [s for d in (10, -10) for g, n in (((3, 4), 5), ((2, 3), 4), ((1, 2), 4)) for s in seqs(10, 100, d, (g,), n)]; T_ = R_(2, 11)
    return [lambda: six([Tens(t, f) for t in T_ for f in 'nt'], lambda s: s.form == 'n' and s.t == 6, 'Tens and the number'), lambda: six(q, lambda s: s.up and s.gap == (3, 4) and s.L[0] > 30), lambda: tell(TEN, lambda t: [Tens(k, 'st', t) for k in T_], lambda s: s.t == 5, 'Boxes of 10')], [[Tens(t, 'n') for t in R_(3, 11)], [Tens(t, 't') for t in R_(3, 11)]]
def teens(*os):
    def f(r, six, tell, right, one):
        t = lambda *f: [TO(1, o, k) for o in os for k in f]; N = lambda s: s.o == os[1]
        def st():
            L = [(t_, 'st') for t_ in r.sample(BOX1, 4)] + [(t_, 'left') for t_ in r.sample(OUT, 3)]; r.shuffle(L); o3 = list(os) * 3
            x = [TO(1, o3[i], k, (*t_, 'A box of 10 and more')) for i, (t_, k) in enumerate(L)]; c = next(s for s in x if s.form == 'st'); y = [s for s in x if s is not c]
            return dict(name=c.title, chart=c.chart(), finish=[prob(y[0], 1, True), prob(y[1])], own=[prob(s) for s in y[2:]])
        return [lambda: six(t('n', '+', 'r'), lambda s: N(s) and s.form == 'n'), lambda: six(t('o', '=', 't'), lambda s: N(s) and s.form == 'o', 'Find the missing part'), st], [t('to'), t('t', '=', 'o')]
    return f
S['k-understand-11-12-and-13'] = teens(1, 2, 3); S['k-understand-14-15-and-16'] = teens(4, 5, 6); S['k-understand-17-18-and-19'] = teens(7, 8, 9)


# ------------------------------------------------------------------ doubles
@L_('k-doubles')
def _(r, six, tell, right, one): D_ = lambda f, m=6: [Dbl(n, k) for n in R_(1, m + 1) for k in f]; return [lambda: six(D_(('is', '+')), lambda s: s.form == 'is' and 2 < s.n < 5), lambda: six(D_(('inv',), 7), lambda s: 2 < s.n < 5), lambda: right(D_(('is',), 7), lambda s: s.n > 2)], [D_(('is',), 7), D_(('+',), 7)]
@L_('k-make-doubles')
def _(r, six, tell, right, one): D_ = lambda f, m=10: [Dbl(n, k) for n in R_(1, m + 1) for k in f]; return [lambda: six(D_(('is', '+')), lambda s: s.form == 'is' and 2 < s.n < 6), lambda: six(D_(('inv',)), lambda s: 2 < s.n < 6), lambda: right(D_(('is',)), lambda s: 2 < s.n < 6)], [D_(('is',)), D_(('+',))]
@L_('k-near-doubles')
def _(r, six, tell, right, one): N = lambda k: [Near(n, k, t) for n in R_(1, 10) for t in (False, True)]; return [lambda: six(N(True), lambda s: 2 < s.n < 6), lambda: six(N(False), lambda s: 2 < s.n < 7), lambda: right(N(False), lambda s: 2 < s.n < 7)], [N(True), N(False)]


# ------------------------------------------------------------------ which ten is closer, number lines
closes = lambda L, side=False: [Close(n, side) for n in L]
@L_('k-estimate-on-a-number-line-to-20')
def _(r, six, tell, right, one): N = R_(1, 20); return [lambda: six(closes(N), lambda s: s.n in (12, 13, 17, 18)), lambda: six(closes(N, True), lambda s: s.n in (13, 17)), lambda: right(closes(R_(11, 20)), lambda s: s.n > 10)], [closes(R_(11, 20)), closes(R_(11, 20), True)]
@L_('k-estimate-on-a-number-line-to-50')
def _(r, six, tell, right, one): N = R_(21, 50); return [lambda: six(closes(N), lambda s: s.n % 10 in (2, 3, 7, 8)), lambda: six(closes(N, True), lambda s: s.n % 10 in (3, 7)), lambda: right(closes(N))], [closes(N), closes(N, True)]
btw = lambda lo, hi: [Between(n) for n in R_(lo, hi - 1)]
aft = lambda lo, hi: steps(lo, hi - 1, 1, 'af') + steps(lo + 1, hi, -1, 'af')
@L_('k-the-number-line')
def _(r, six, tell, right, one): return [lambda: six(seqs(0, 10, 1, ((3, 4), (2, 3))), lambda s: s.L[0] == 4 and s.gap == (3, 4)), lambda: six([Jumps(x, y) for x in R_(11) for y in R_(11) if 1 < abs(x - y) < 7], lambda s: s.d > 0 and s.a == 4), lambda: six(btw(0, 10), lambda s: s.n == 6)], [aft(1, 9), [Jumps(x, y) for x in R_(1, 8) for y in R_(x + 3, 11)]]
@L_('k-the-number-line-to-20')
def _(r, six, tell, right, one): return [lambda: six(seqs(8, 20, 1, ((3, 4), (2, 3))), lambda s: s.L[0] == 12 and s.gap == (3, 4)), lambda: six(aft(10, 20), lambda s: s.d > 0 and 13 < s.n < 17, 'Before and after'), lambda: six(btw(9, 20), lambda s: s.n == 15)], [seqs(8, 20, 1, MID), [Jumps(x, y) for x in R_(10, 17) for y in R_(x + 3, 21)]]
@L_('k-the-number-line-to-50')
def _(r, six, tell, right, one):
    q = [s for d in (10, -10) for g, n in (((3, 4), 5), ((2, 3), 4), ((1, 2), 4)) for s in seqs(0, 50, d, (g,), n)]
    return [lambda: six(q, lambda s: s.up and s.gap == (3, 4) and s.L[0] == 10), lambda: six(btw(20, 50), lambda s: s.n % 10 == 5), lambda: six(closes(R_(21, 50)), lambda s: s.n % 10 in (2, 3, 7, 8))], [seqs(20, 50, 1, MID), aft(20, 50)]
@L_('k-the-number-line-to-100')
def _(r, six, tell, right, one):
    q = [s for d in (10, -10) for g, n in (((3, 4), 5), ((2, 3), 4), ((1, 2), 4)) for s in seqs(0, 100, d, (g,), n)]
    return [lambda: six(q, lambda s: s.up and s.gap == (3, 4) and s.L[0] == 50), lambda: six(btw(50, 100), lambda s: s.n % 10 == 5), lambda: six(closes(R_(51, 100)), lambda s: s.n % 10 in (2, 3, 7, 8))], [seqs(50, 100, 1, MID), aft(50, 100)]
@L_('k-use-a-number-line-to-20')
def _(r, six, tell, right, one): return [lambda: six(steps(10, 19, 1) + steps(11, 20, -1), lambda s: s.d > 0 and 13 < s.n < 17, '1 more and 1 less'), lambda: six(seqs(8, 20, -1, ((3, 4), (2, 3))), lambda s: s.L[0] == 18 and s.gap == (3, 4)), lambda: six(closes(R_(1, 20)), lambda s: s.n in (12, 13, 17, 18))], [steps(10, 19, 1), seqs(8, 20, 1, MID)]


# ------------------------------------------------------------------ parts and wholes
B10 = R_(4, 11)
twins = lambda o, one=False: [Twin(x, c - x, o, one) for c in B10 for x in R_(1, c)]
big2 = lambda s: s.c > 6 and s.x > s.y > 1 and s.c < 10
@L_('k-fact-families-addition-facts')
def _(r, six, tell, right, one): return [lambda: six(twins('+', True), big2), lambda: six(miss(B10, 'c='), big2), lambda: six(twins('+'), big2)], [twins('+', True), miss(B10, 'a+?')]
@L_('k-fact-families-the-eight-facts')
def _(r, six, tell, right, one): return [lambda: six(twins('+'), big2), lambda: six(twins(M), big2), lambda: six(miss(B10, 'c='), big2)], [twins('+', True), twins(M, True)]
@L_('k-find-a-part')
def _(r, six, tell, right, one): return [lambda: six(miss(B10, 'part'), big2), lambda: six(miss(B10, 'a+?') + miss(B10, '?+'), lambda s: big2(s) and s.form == 'a+?'), lambda: tell(PART, lambda t: miss(B10, 'st', 2, t), big2, 'Find a part in a story')], [miss(B10, 'part'), miss(B10, 'c=')]
@L_('k-find-and-make-number-bonds-to-20')
def _(r, six, tell, right, one): T = lambda f, st=None: miss([20], f, 10, st); n = lambda s: 11 < s.x < 18; return [lambda: six(T('and'), n), lambda: six(T('a+?') + T('?+'), lambda s: n(s) and s.form == 'a+?'), lambda: tell(PART, lambda t: T('st', t), n, 'Find a part of 20')], [T('a+?'), T('c=')]
@L_('k-missing-number-problems')
def _(r, six, tell, right, one): return [lambda: six(miss(B10, 'a+?'), big2), lambda: six(miss(B10, 'c-?'), big2), lambda: six(miss(B10, '?-'), big2)], [miss(B10, '?+'), miss(B10, 'c-?')]
@L_('k-number-bonds-to-10')
def _(r, six, tell, right, one): T = lambda f, st=None: miss([10], f, 1, st); n = lambda s: 5 < s.x < 9; return [lambda: six(T('and'), n), lambda: tell(PART, lambda t: T('st', t), n, 'Find a part of 10'), lambda: right(T('a+?'), n)], [T('?+'), T('c=')]
@L_('k-number-bonds-within-10')
def _(r, six, tell, right, one): c = R_(4, 10); return [lambda: six(miss(c, 'part'), big2), lambda: six(miss(c, 'c='), big2), lambda: right(miss(c, 'a+?'), big2)], [miss(c, 'and'), miss(c, '?+')]
wholes = lambda sent=False: [Whole(a, b, sent) for a in R_(1, 9) for b in R_(1, 9) if 4 < a + b < 11]
@L_('k-part-whole-model')
def _(r, six, tell, right, one): return [lambda: six(wholes(), lambda s: 1 < s.y < s.x and s.a < 10), lambda: six(miss(B10, 'part'), big2), lambda: right(miss(B10, 'a+?'), big2)], [wholes(), miss(B10, 'part')]
@L_('k-write-number-sentences')
def _(r, six, tell, right, one): return [lambda: six(wholes(True), lambda s: 1 < s.y < s.x and s.a < 10), lambda: six(miss(B10, 'c='), big2), lambda: right(adds(10, 2), lambda s: 1 < s.y < s.x)], [wholes(True), miss(B10, 'a+?')]
@L_('k-systematic-number-bonds-within-10')
def _(r, six, tell, right, one): X = [Next(c, i, u) for c in R_(4, 11) for i in R_(2, c + 1) for u in (False, True)]; return [lambda: six(X, lambda s: s.c in (6, 7) and s.i == 3 and not s.up), lambda: six(miss(B10, 'c='), big2), lambda: right(miss(B10, 'a+?'), big2)], [X, miss(B10, 'and')]
@L_('k-understand-10')
def _(r, six, tell, right, one):
    T = lambda f, st=None: miss([10], f, 1, st); n = lambda s: 5 < s.x < 9
    return [lambda: six(T('and'), n), lambda: six(T('st', ('A ten frame has {a} dots. How many boxes are empty?', 'empty boxes', 'Look at a ten frame')), n), lambda: right(T('a+?'), n)], [T('?+'), T('c=')]
@L_('k-understand-20')
def _(r, six, tell, right, one):
    T = lambda f, st=None: miss([20], f, 10, st); n = lambda s: 11 < s.x < 18
    def two():
        L = [Tens(2, 't'), Add(10, 10), Miss(10, 10, 'a+?'), Miss(10, 10, 'c='), Tens(2, 'st', r.choice(TEN)), Miss(10, 10, 'st', ('{c} balls. {a} are in the bag. How many are not in the bag?', 'balls'))]; [one([s]) for s in L]
        f = [prob(L[0], 1, True), prob(L[1])]; f[1]['how'] = ['Count by 10s: [[10, 20]]', 'Count the tens: [[2]]', 'Write it: 10 + 10 = [[20]]']      # the 10 + 10 follows the same chart
        return dict(name='20 is 2 tens', chart=Tens(2, 'n').chart().replace('Write the number<', '20 is 2 tens<'), finish=f, own=[prob(s) for s in L[2:]])
    return [two, lambda: six([s for s in T('and') if s.x > 10], n), lambda: right([s for s in T('a+?') if s.x > 10], n)], [[s for s in T('?+') if s.x > 10], [s for s in T('c=') if s.x > 10]]


# ------------------------------------------------------------------ equal groups
grs = lambda form, st, G: [Gr(g, e, form, st) for g, e in G]; GE = lambda es, g1=5, m=20: [(g, e) for e in es for g in R_(2, g1 + 1) if g * e <= m]
@L_('k-make-equal-groups-grouping')
def _(r, six, tell, right, one):
    A, B = GE((2, 3)), GE((4, 5), 4) + [(2, 10), (3, 10)]; m = ('Make groups', '')
    return [lambda: tell(MAKE, lambda t: grs('gr', t, A), lambda s: s.g > 2, 'Make groups of 2 or 3'), lambda: tell(MAKE, lambda t: grs('gr', t, B), lambda s: s.g == 3 and s.e < 10, 'Make groups of 4, 5 or 10'), lambda: right(grs('gr', MAKE[0], A + B), lambda s: s.g > 2 and s.n < 16)], [grs('gr', ('{n} apples. Make groups of {e}. How many groups?', ''), A), grs('gr', ('{n} cards. Make groups of {e}. How many groups?', ''), B)]
@L_('k-make-equal-groups-sharing')
def _(r, six, tell, right, one):
    A, B = [(2, e) for e in R_(2, 9)], [(g, e) for g in (3, 4, 5) for e in R_(2, 6) if g * e < 21]
    return [lambda: tell(SHARE, lambda t: grs('sh', t, A), lambda s: 2 < s.e < 6, 'Share into 2 groups'), lambda: tell(SHARE, lambda t: grs('sh', t, B), lambda s: s.g == 3 and s.e > 2, 'Share into 3, 4 or 5 groups'), lambda: right(grs('sh', SHARE[5], A + B), lambda s: s.g == 3 and s.e > 2)], [grs('sh', ('Share {n} apples into {g} bags. How many in each bag?', 'apples'), A), grs('sh', ('Share {n} cards into {g} groups. How many in each group?', 'cards'), B)]
@L_('k-recognise-equal-groups')
def _(r, six, tell, right, one):
    def un(): return [Eq(L, f) for a in R_(2, 7) for b in R_(1, 7) if a > b for g in (2, 3) for L in ([a] * g + [b], [b] + [a] * g, [a] + [b] + [a] * (g - 1)) for f in 'q']
    ev = [Eq([e] * g, f) for g in (2, 3, 4) for e in R_(2, 7) for f in 'qn']; U = un(); mo = [Eq(s.L, 'm') for s in U]; Q_ = [s for s in ev if s.form == 'q']; n_ = [s for s in ev if s.form == 'n']
    def yn():
        c = one(U, lambda s: len(s.L) == 3 and s.e == 4 and min(s.L) == 3); L = [one(U), one(Q_), one(U), one(Q_), one(U), one(Q_)]; L = L[:2] + r.sample(L[2:], 4)
        return dict(name=c.title, chart=c.chart(), finish=[prob(L[0], 1, True), prob(L[1])], own=[prob(s) for s in L[2:]])
    return [yn, lambda: six(n_, lambda s: len(s.L) == 3 and s.e == 4), lambda: six(mo, lambda s: len(s.L) == 3 and s.e == 5 and min(s.L) < 4)], [n_, mo]
@L_('k-unitising')
def _(r, six, tell, right, one):
    W1 = [(g, e) for e in (2, 5, 10) for g in R_(2, 6)]; N_ = [(g, e) for e in (5, 10) for g in R_(2, 7)]; H = [(g, e) for e in (5, 10) for g in R_(2, 7) if g * e < 41]
    return [lambda: six(grs('st', (*WORTH[0], 'What is the total worth?'), W1), lambda s: s.g == 4 and s.e < 10), lambda: six(grs('st', NOTES[0], N_), lambda s: s.g in (3, 4) and s.e == 5), lambda: six(grs('gr', ('1 note is QR {e}. How many notes make QR {n}?', 'notes', 'How many notes?'), H), lambda s: s.g == 3)], [grs('st', WORTH[0], W1), grs('st', NOTES[0], N_)]


# ------------------------------------------------------------------ words, places in a line
@L_('k-recognise-numbers-as-words')
def _(r, six, tell, right, one): N = R_(1, 11); return [lambda: six([Word(n) for n in N], lambda s: s.n in (6, 7, 8)), lambda: six([Word(n, 'w') for n in N], lambda s: s.n in (4, 5, 6, 7)), lambda: six([Word(a, 'g', b) for a in N for b in N if a != b], lambda s: 1 < abs(s.n - s.m) < 4 and max(s.n, s.m) < 9 and min(s.n, s.m) > 2)], [[Word(n) for n in N], [Word(a, 'g', b) for a in N for b in N if a != b]]
@L_('k-ordinal-numbers')
def _(r, six, tell, right, one):
    let = lambda: ''.join(r.sample('ABCDEFGHKLMNPRSTZ', 5)); P_ = lambda f: [Place(k, f, let()) for k in (2, 3, 4, 5) for _ in R_(4)]; nm = r.sample([w for w in WHO if w != 'Omar'], 8)
    ln = lambda: [Place(k, 'line', name=nm[i]) for i, k in enumerate((2, 3, 4, 5, 6, 7, 8, 9)[:8])] + [Place(4, 'line', name='Omar')]
    return [lambda: six(P_('who'), lambda s: s.k == 3), lambda: six(P_('pos'), lambda s: s.k == 4), lambda: six(ln(), lambda s: s.name == 'Omar')], [P_('who'), P_('pos')]


# ------------------------------------------------------------------ take away, the difference, related facts
@L_('k-related-facts')
def _(r, six, tell, right, one): return [lambda: six(teen('+', True), lambda s: s.i > 2 and s.y > 2), lambda: six([Inv(x, y) for x in R_(1, 10) for y in R_(1, 10) if 4 < x + y < 11 and x != y], lambda s: s.p > s.o2 > 1), lambda: six(twins(M, True), big2)], [teen('+', True), [Inv(x, y) for x in R_(1, 10) for y in R_(1, 10) if 4 < x + y < 11 and x != y]]
@L_('k-subtract-ones-using-number-bonds')
def _(r, six, tell, right, one): n = lambda s: s.i > 5 and s.y > 2 and s.j > 1; J = lambda k: [s for s in teen(M, k) if s.i > s.y]; return [lambda: six(J(True), n), lambda: six(J(False), n), lambda: right(J(False), n)], [J(True), J(False)]
back = lambda st=None: subs(10, 'line', st, bs=(1, 2, 3, 4), mn=4)
@L_('k-subtraction-counting-back')
def _(r, six, tell, right, one): n = lambda s: s.y == 3 and 6 < s.x < 10; return [lambda: six(back(), n), lambda: six([From(n_, -k) for n_ in R_(4, 11) for k in (2, 3, 4)], lambda s: s.u == 3 and s.n > 6), lambda: six([Jumps(x, y) for x in R_(3, 11) for y in R_(0, x - 1) if x - y < 6], lambda s: s.a == 3 and s.x > 6)], [back(), lambda: one(back(('{a} birds. {b} fly away. How many birds are left?', 'birds', LEFT)))]
@L_('k-subtraction-find-a-part')
def _(r, six, tell, right, one): return [lambda: six(miss(B10, 'part'), big2), lambda: tell(PART, lambda t: miss(B10, 'st', 2, t), big2, 'Find a part in a story'), lambda: six(twins(M), big2)], [miss(B10, 'c-?'), miss(B10, 'part')]
dif = lambda st=None: [Diff(a, b, st) for a in R_(3, 11) for b in R_(1, a - 1)]
@L_('k-subtraction-finding-the-difference')
def _(r, six, tell, right, one): n = lambda s: 2 < s.y and 1 < s.a < 5 and s.x < 10; return [lambda: six(dif(), n), lambda: tell(THAN, dif, n, 'How many more?'), lambda: tell(FEW, dif, n, 'How many fewer?')], [dif(), lambda: one(dif(('Ali has {a} books. Reem has {b}. How many more does Ali have?', 'books')))]
@L_('k-subtraction-on-a-number-line')
def _(r, six, tell, right, one): n = lambda s: s.y == 3 and 6 < s.x < 10; return [lambda: six(back(), n), lambda: tell(TAKE, lambda t: back(t), n, LEFT), lambda: right(back(), n)], [back(), [Jumps(x, y) for x in R_(5, 11) for y in R_(1, x - 1) if x - y < 6]]
cro = lambda st=None, first=False: subs(10, 'cross', st, mn=4, left=1, first=first); cn = lambda s: 2 < s.y < 5 and s.a > 2 and s.x < 10
@L_('k-subtraction-take-away-cross-out-how-many-left')
def _(r, six, tell, right, one): return [lambda: six(cro(), cn), lambda: tell(TAKE, lambda t: cro(t), cn, LEFT), lambda: right(cro(), cn)], [cro(), lambda: one(cro(('{a} balls. {b} roll away. How many balls are left?', 'balls', LEFT)))]
@L_('k-subtraction-take-away-how-many-left')
def _(r, six, tell, right, one): return [lambda: six(cro(), cn), lambda: tell(TAKE, lambda t: cro(t), cn, LEFT), lambda: six(cro(None, True), cn, 'The answer comes first')], [cro(), lambda: one(cro(('{a} eggs. {b} break. How many eggs are left?', 'eggs', LEFT)))]


def lessons():
    I_ = index(); return {s: lesson(s, I_[s], f) for s, f in S.items()}


# ------------------------------------------------------------------ the skill pages (skill.py): new problems for each type
def skill_more():
    return {'k-count-backwards-within-10': [[prob(Seq(a, -1, n, g)) for a, n, g in ((9, 5, (1, 2)), (7, 4, (2, 3)), (10, 5, (2, 4)), (6, 5, (1, 3)), (8, 5, (3, 4)), (5, 4, (1, 3)), (10, 6, (3, 4, 5)), (6, 4, (2, 3)))], [], []]}
