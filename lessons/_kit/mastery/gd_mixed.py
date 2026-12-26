"""Mastery Practice, Grade 5: 6 lessons of problems with more than 1 step: fractions with 3 parts, word problems, money and measures, a garden project, reasoning and the family of 4-sided shapes."""
from decimal import Decimal as Dc
from math import gcd
from gd_base import *
from gd_measure import st, rec
from skill import again
import gd_measure

def G(*a, **k):
    """gd_measure's problem from its sums, with one step for each card: the last one writes the answer with its unit"""
    s = gd_measure.G(*a, **k); s.how = [re.sub(r'^(Unit|So it is|Write the unit):? ', 'Write the unit: ', h) for h in s.how]
    if len(s.how) < 3: s.how.append(f'Write the unit: [[{s.a}]]')
    return s

# ------------------------------------------------------------------ fractions with 3 parts
def F(t, d): return f'{t}/{d}'
def mxd(t, d): w, r = divmod(t, d); return str(w) if not r else f'{w} {r}/{d}' if w else f'{r}/{d}'
def sm(x): return len(str(x))
def feq(y, items, z=26): return eq(y, [i if isinstance(i, str) else (*i, '#111') if len(i) == 3 else i for i in items], z)
def fln(d, W, *j): return dict(k='numberline', **{'from': 0}, to=W, den=d, labels='ends', marks=[dict(at=F(j[0][0], d))], jumps=[[F(a, d), F(b, d), t] for a, b, t in j])
def fbar(d, k, W=None, cross=(), y=64): W = W or -(-k // d); return wholes(y, 38, d, [BL] * k, W, cross=cross)
def three(l):
    def mk(i):
        d = l.r.choice([5, 7, 8, 9] if i < 4 else [8, 9, 10, 12]); a, b, c = l.R(1, d), l.R(1, d), l.R(1, d); o1, o2 = [('+', M), ('+', '+'), ('+', M), (M, '+'), ('+', M), (M, '+'), ('+', '+'), ('+', M)][i]
        m = ev(o1, a, b); r = ev(o2, m, c)
        if m < 1 or r < 2 or gcd(r, d) > 1 or m % d == 0 or r > 2 * d or len({a, b, c}) < 3 or i > 2 and r < d or i in (1, 2) and r > d: return
        A = mxd(r, d); e = f'{F(a, d)} {o1} {F(b, d)} {o2} {F(c, d)}'; e2 = f'{F(m, d)} {o2} {F(c, d)}'; big = r > d; W = -(-max(a, m, r) // d); j = [(a, m, f'{o1}{F(b, d)}'), (m, r, f'{o2}{F(c, d)}')]
        how = [f'Do the first step: {F(a, d)} {o1} {F(b, d)} = [[{F(m, d)}]]', f'Do the next step: {e2} = [[{F(r, d)}]]', f'Write the answer: [[{A}]]']
        return S(name='Add and subtract 3 fractions', T=f'{e} =', how=how, a=A, sum=[f'{e2} = ?', A, f'{e} = {A}.'], tools=[fln(d, W, *j), dict(k='fractionbar', den=d, shaded=r)] if not big or d > 12 else [fln(d, W, *j), dict(k='mixedfrac', whole=r // d, num=r % d, den=d, shape='square', show='mixed')], q=False, say=('The bottom numbers are the same. / I work from left to right.', f'{e2} = [{F(r, d)}]. / The answer is [{A}].'), cv=([f'Cut paper strips into {d} equal parts.', 'Put down the first fraction.', 'Add or take away parts, 1 step at a time.'], [f'Draw a number line with {d} parts in each whole.', f'Start at {F(a, d)}.', 'Draw 2 jumps.']), figs=[feq(66, [(0, a, d, BL), o1, (0, b, d, OR), o2, (0, c, d, GR)]), feq(34, [(0, m, d, BL), o2, (0, c, d, GR), '=', (*divmod(r, d), d, RE)], 24) + fbar(d, r, y=80)],
                 cards=[('Do the first step', f'Work from left to right. {F(a, d)} {o1} {F(b, d)} = {{b:{F(m, d)}}}.', feq(66, [(0, a, d, BL), o1, (0, b, d, OR), '=', (0, m, d, BL)])), ('Do the next step', f'{e2} = {{y:{F(r, d)}}}.' + '', feq(66, [(0, m, d, BL), o2, (0, c, d, GR), '=', (0, r, d, RE)])), ('Write the answer', f'{F(d, d)} is 1 whole. {F(r, d)} = {{y:{A}}}. {{g:✓}}', fbar(d, r, y=26) + feq(100, [(0, r, d, BL), '=', (*divmod(r, d), d, RE)], 24)) if big else ('Write the answer', f'{r} of the {d} equal parts are blue. The answer is {{y:{A}}}. {{g:✓}}', fbar(d, r, y=26) + feq(100, [(0, r, d, RE)], 24))],
                 bad=f'Do not add the bottom numbers. The parts stay <b>{d}</b> in a whole.', sy=f'“{a} {"plus" if o1 == "+" else "minus"} {b} is {m}. Then {"plus" if o2 == "+" else "minus"} {c} is {r}.”')
    return mk
def missing(l):
    def mk(i):
        d = l.r.choice([5, 6, 8] if i < 3 else [8, 9, 10, 12]); w = 1; a, b = l.R(1, d), l.R(1, d); m = a + b; r = w * d - m
        if a == b or r < 1 or gcd(r, d) > 1 or w == 2 and (m <= d or r >= d): return
        A = F(r, d); L = [F(a, d), F(b, d)]; pos = 2 if i < 4 else 1; L.insert(pos, '___'); e = ' + '.join(L); T_ = w * d
        return S(name='Find the missing fraction', T=f'Find the missing number. {e} = {w}', how=[f'Add: {F(a, d)} + {F(b, d)} = [[{F(m, d)}]]', f'Change the whole: {w} = [[{F(T_, d)}]]', f'Subtract: {F(T_, d)} {M} {F(m, d)} = [[{A}]]'], a=A, sum=[f'{F(T_, d)} {M} {F(m, d)} = ?', A, f'The missing number is {A}.'], tools=[fln(d, w, (m, T_, f'+{A}')), dict(k='fractionbar', den=d, shaded=r)], say=(f'I add the 2 fractions I know. / {w} is {T_} parts of {d}.', f'{T_} {M} {m} = [{r}]. / The missing number is [{A}].'), cv=([f'Cut {w} paper strip{"s" * (w > 1)} into {d} equal parts.', f'Color {a} parts and {b} parts.', 'Count the parts that are left.'], [f'Draw {w} bar{"s" * (w > 1)} with {d} equal parts.', f'Color {m} parts.', 'Count the empty parts.']), figs=[feq(34, [x for j, x in enumerate([(0, int(x.split('/')[0]), d, c) if '/' in x else '__' for x, c in zip(L, (BL, OR, OR))]) for x in (['+'] if j else []) + [x]] + ['=', (w, 0, 1)], 24) + wholes(80, 38, d, [BL] * a + [OR] * b, w), feq(34, [(0, T_, d), M, (0, m, d, BL), '=', (0, r, d, RE)], 24) + wholes(80, 38, d, [BL] * m + [YE] * r, w)],
                 cards=[('Add', f'Add what you know. {F(a, d)} + {F(b, d)} = {{b:{F(m, d)}}}.', feq(30, [(0, a, d, BL), '+', (0, b, d, OR), '=', (0, m, d)], 22) + wholes(80, 38, d, [BL] * a + [OR] * b, w)), ('Change the whole', f'{w} is {{o:{F(T_, d)}}}. Each whole has {d} parts.', feq(66, [(w, 0, 1), '=', (0, T_, d, OR)], 32)), ('Subtract', f'{F(T_, d)} {M} {F(m, d)} = {{y:{A}}}. {{g:✓}}', feq(30, [(0, T_, d, OR), M, (0, m, d, BL), '=', (0, r, d, RE)], 22) + wholes(80, 38, d, [BL] * m + [YE] * r, w))], bad=f'{F(m, d)} is <b>not</b> the answer. It is the part we know.', sy=f'“{m} parts and {r} parts make {T_} parts.”')
    return mk
FS = [('A rope is {W} m long. {N} cuts off {b} m. Then {N} cuts off {c} m. How much rope is left?', M, 'm'), ('{N} walks {W} km. Then {N} walks {b} km and {c} km. How far does {N} walk in all?', '+', 'km'), ('A bag has {W} kg of rice. {N} uses {b} kg. Then {N} uses {c} kg. How much rice is left?', M, 'kg'), ('{N} has {W} m of ribbon. {N} buys {b} m and {c} m more. How much ribbon does {N} have now?', '+', 'm'), ('A pitcher has {W} L of juice. {N} pours out {b} L. Then {N} pours out {c} L. How much juice is left?', M, 'L'), ('A tank has {W} L of water. {N} adds {b} L. Then {N} adds {c} L. How much water is in the tank?', '+', 'L'), ('A roll of tape is {W} m long. {N} uses {b} m. Then {N} uses {c} m. How much tape is left?', M, 'm'), ('{N} runs {W} km. Then {N} runs {b} km and {c} km. How far does {N} run in all?', '+', 'km')]
def fst(l):
    def mk(i):
        q, o, u = FS[i]; d = [4, 4, 5, 8, 8, 6, 10, 8][i]; w = l.R(1, 3) if o == '+' else l.R(2, 5); a, b, c = l.R(1, d), l.R(1, d), l.R(1, d); t = w * d + a; r = ev(o, ev(o, t, b), c)
        if gcd(a, d) > 1 or gcd(b, d) > 1 or gcd(c, d) > 1 or r <= d or gcd(r, d) > 1 or b == c: return
        N = l.who[i]; s = b + c; X = mxd(t, d); A = f'{mxd(r, d)} {u}'; e = f'{F(t, d)} {o} {F(s, d)}'
        return S(name='Solve a story', T=q.replace('{W}', '{y:' + X + '}').replace('{N}', N).replace('{b}', f'{{b:{F(b, d)}}}').replace('{c}', f'{{o:{F(c, d)}}}'), how=[f'Change: {X} = [[{F(t, d)}]]', f'Solve: [[{F(r, d)}]]', f'Write: [[{A}]]'], a=A, sum=[f'{e} = ?', mxd(r, d), f'The answer is {A}.'], tools=[fln(d, -(-max(t, r) // d), (t, r, f'{o}{F(s, d)}')), dict(k='mixedfrac', whole=r // d, num=r % d, den=d, shape='square', show='mixed')], key=q + X + F(b, d) + F(c, d), say=(f'I change {X} to {F(t, d)}. / Then I do 2 steps.', f'{F(t, d)} {o} {F(b, d)} {o} {F(c, d)} = [{F(r, d)}]. / The answer is [{A}].'), cv=([f'Cut paper strips into {d} equal parts.', f'Put down {X} strips.', 'Add more parts.' if o == '+' else 'Take away the parts.'], [f'Draw a number line with {d} parts in each whole.', f'Start at {X}.', f'Draw a jump {"on" if o == "+" else "back"} for each part.']), figs=[feq(32, [(w, a, d, BL), u], 28) + wholes(76, 40, d, [BL] * t, w + 1), feq(34, [(0, t, d, BL), o, (0, s, d, OR), '=', (0, r, d)], 24) + feq(98, [(*divmod(r, d), d, RE), u], 30)],
                 cards=[('Change', f'Change the mixed number. {{y:{X}}} = {{b:{F(t, d)}}}.', wholes(24, 40, d, [BL] * t, w + 1) + feq(102, [(w, a, d), '=', (0, t, d, BL)], 24)), ('Solve', f'Do 2 steps. {F(t, d)} {o} {F(b, d)} {o} {F(c, d)} = {{o:{F(r, d)}}}.', feq(66, [(0, t, d, BL), o, (0, b, d), o, (0, c, d), '=', (0, r, d, OR)], 24)), ('Write', f'Write a mixed number. {F(r, d)} is {{y:{A}}}. {{g:✓}}', wholes(24, 40, d, [OR] * r) + feq(102, [(0, r, d, OR), '=', (*divmod(r, d), d, RE)], 24))], bad=f'There are <b>2</b> parts to {"add" if o == "+" else "take away"}. Do not stop after 1.', sy=f'“{X} is {F(t, d)}. Then I do 2 steps.”')
    return mk

# ------------------------------------------------------------------ word problems with 2 or 3 sums
CV2 = (['Act the story with counters.', 'Do the first part. Stop and count.', 'Then do the next part.'], ['Draw a bar for the first part.', 'Write its total.', 'Draw a second bar for the next part.'])
def story(l, name, D_, title2, bad):
    """D_ = [(words, picker, unit)]; the picker gives (values, op1, a, b, op2, c, first words): a op1 b, then op2 c"""
    def mk(i):
        q, pk, u = D_[i]; z = pk(l)
        if not z: return
        v, o1, a, b, o2, c, w1 = z; m = ev(o1, a, b); 
        if o2 == '÷' and m % c: return
        r = ev(o2, m, c); N = l.who[i]; T_ = q.replace('{N}', N); K = ['b', 'o', 'r', 'y']
        for j, x in enumerate(v): T_ = T_.replace('{%d}' % j, f'{{{K[j]}:{n(x)}}}')
        A = u.replace('#', n(r)); e1, e2 = f'{n(a)} {o1} {n(b)}', f'{n(m)} {o2} {n(c)}'; e = e1 + f' {o2} {n(c)}' if o1 in '×÷' or o2 in '+' + M else f'({e1}) {o2} {n(c)}'
        if r <= 0: return
        return G(name, T_, [st(w1, 'Do this first.', e1, n(m), pbar([(n(b), 1, LB, BL)] * int(a), 60, whole=n(m)) if o1 == '×' and a <= 8 else None), st(VERB[o2] if title2 is None else title2, 'Use the first answer.', e2, n(r))], A, [f'{e2} = ?', n(r), f'The answer is {A}.'], [bar1(o2, m, c), ex(e)] + ([col(o2, m, c)] if o2 != '÷' else [fm(g(m), [f'÷ {n(c)}'], '?')]), (f'I do {e1} first. / I use that answer in the next step.', f'{e1} = [{n(m)}]. / {e2} = [{n(r)}].'), CV2, [tall([(f'{e1} = ?', BL), ('Then the next step', OR)], 24, 54, 50), tall([(f'{e1} = {n(m)}', BL), (f'{e2} = {n(r)}', '#111', 1)], 25, 54, 50)], bad.replace('#', n(m)), f'“First, {e1} = {n(m)}. Then, {e2} = {n(r)}.”', unit='Look at the question.' if False else 'The answer is')
    return mk
RG = lambda l, *a: l.R(*a)
def pp(c1, c2, lo=0, lim=999):
    def f(l):
        a, b = RG(l, *c1), RG(l, *c2); t = a * b; c = l.R(max(3, t // 6), max(5, t * 2 // 3))
        if t > lim or c % 10 == 0 or a == b: return
        return (b, a, c), '×', a, b, M, c, 'Find the total'
    return f
W1 = [('{N} buys {1} packs of pens. There are {0} pens in a pack. {N} gives away {2} pens. How many pens are left?', pp((3, 7), (6, 11)), '# pens'), ('There are {1} bags of dates. There are {0} dates in a bag. The class eats {2} dates. How many dates are left?', pp((3, 9), (8, 13)), '# dates'), ('A movie theater has {1} rows. There are {0} seats in a row. {2} people come. How many seats are empty?', pp((6, 10), (11, 16)), '# seats'), ('A baker makes {1} trays of rolls. There are {0} rolls on a tray. The baker sells {2} rolls. How many rolls are left?', pp((6, 13), (12, 25)), '# rolls'), ('A book has {1} chapters. There are {0} pages in a chapter. {N} reads {2} pages. How many pages are left?', pp((8, 13), (14, 26)), '# pages'), ('A farm has {1} rows of palm trees. There are {0} trees in a row. {2} trees are cut down. How many trees are left?', pp((12, 20), (14, 30)), '# trees'), ('A stadium has {1} blocks. There are {0} seats in a block. {2} seats are full. How many seats are empty?', pp((12, 26), (24, 40)), '# seats'), ('A shop has {1} boxes of cups. There are {0} cups in a box. The shop sells {2} cups. How many cups are left?', pp((11, 19), (12, 25)), '# cups')]
def dv(c1, c2, c3, lim=9999):
    def f(l):
        a, b, c = RG(l, *c1), RG(l, *c2), RG(l, *c3); t = a * b
        if t % c or t > lim or b % c == 0 or a == c or len({a, b, c}) < 3 or t // c < 3: return
        return (b, a, c), '×', a, b, '÷', c, 'Find the total'
    return f
W3 = [('{N} has {1} bags of {0} beads. {N} shares them equally between {2} friends. How many beads does each friend get?', dv((3, 7), (8, 30), (4, 10)), '# beads'), ('There are {1} boxes of {0} dates. They go equally on {2} plates. How many dates are on each plate?', dv((3, 7), (10, 25), (4, 10)), '# dates'), ('A school buys {1} packs of {0} books. {2} classes share them equally. How many books does each class get?', dv((4, 10), (12, 32), (4, 10)), '# books'), ('A farm has {1} trays of {0} eggs. They go equally to {2} shops. How many eggs does each shop get?', dv((5, 13), (24, 37), (6, 13)), '# eggs'), ('{1} buses bring {0} students each. The students make {2} equal teams. How many students are in each team?', dv((4, 10), (24, 50), (6, 13)), '# students'), ('A farm has {1} rows of {0} trees. {2} workers water the same number of trees. How many trees does each worker water?', dv((8, 20), (15, 40), (6, 13)), '# trees'), ('There are {1} rolls of tape. Each is {0} m long. {2} rooms get the same length. How much tape does each room get?', dv((6, 20), (20, 50), (8, 13)), '# m'), ('A shop has {1} crates of {0} oranges. They go equally into {2} bags. How many oranges are in each bag?', dv((4, 10), (30, 60), (6, 13)), '# oranges')]
W2 = [('apples', 'bananas', 2, 6), ('pens', 'pencils', 1, 6), ('juices', 'cakes', 3, 9), ('kites', 'balls', 6, 20), ('books', 'games', 8, 30), ('caps', 'shirts', 12, 45), ('chairs', 'tables', 40, 160), ('lamps', 'clocks', 25, 90)]
def twop(l):
    def mk(i):
        A_, B_, lo, hi = W2[i]; p, q = l.R(lo, hi), l.R(lo, hi); a, b = l.R(2, 10), l.R(2, 10); N = l.who[i]; x, y = a * p, b * q; r = x + y; one = A_[:-1], B_[:-1]; one = tuple('box of juice' if o == 'juice' else o for o in one); nm = lambda s: 'boxes of juice' if s == 'juices' else s
        if p == q or a == b or p % 10 == 0 or len({p, q, a, b}) < 4: return
        return G('Two products, then add', f'1 {one[0]} costs {{b:QR {p}}}. 1 {one[1]} costs {{o:QR {q}}}. {N} buys {{b:{a}}} {nm(A_)} and {{o:{b}}} {nm(B_)}. How much does {N} pay?', [st('First cost', f'{a} {nm(A_)}:', f'{a} × {p}', n(x), pbar([(str(p), 1, LB, BL)] * a, 60, whole=n(x))), st('Second cost', f'{b} {nm(B_)}:', f'{b} × {q}', n(y), pbar([(str(q), 1, LO, OR)] * b, 60, whole=n(y))), st('Add', 'Put the 2 costs together.', f'{n(x)} + {n(y)}', f'QR {n(r)}')], f'QR {n(r)}', [f'{n(x)} + {n(y)} = ?', n(r), f'{N} pays QR {n(r)}.'], [badd(x, y), ex(f'{a} × {p} + {b} × {q}'), col('+', x, y)], ('I find the cost of each kind. / Then I add the 2 costs.', f'{n(x)} + {n(y)} = [{n(r)}]. / {N} pays [QR {n(r)}].'), ([f'Make {a} groups of {p} and {b} groups of {q}.', 'Count each kind.', 'Add the 2 totals.'], [f'Draw a bar with {a} parts of {p}.', f'Draw a bar with {b} parts of {q}.', 'Add the 2 bars.']), [pbar([(f'{a} × {p}', 1, LB, BL), (f'{b} × {q}', 1, LO, OR)], whole='?', wq=True), pbar([(n(x), 1, LB, BL), (n(y), 1, LO, OR)], whole=f'QR {n(r)}')], f'Do not add the prices first. The 2 kinds have <b>different</b> prices.', f'“{n(x)} riyals and {n(y)} riyals make {n(r)} riyals.”', key=(i, p, q, a, b))
    return mk

# ------------------------------------------------------------------ money, length, area
def qr(v): v = Dc(v); return 'QR ' + (n(v) if v == int(v) else f'{v:,.2f}')
TK = ['tickets', 'pens', 'notebooks', 'juices', 'cakes', 'books', 'balls', 'caps']
def change(l):
    def mk(i):
        a = l.R(2, 6) if i < 4 else l.R(3, 9); p = Dc(l.r.choice([150, 250, 350, 450, 475, 525, 550, 650, 725, 750, 825, 850] if i < 5 else [1150, 1225, 1250, 1450, 1575, 1650, 1750])) / 100; t = a * p; pay = next((x for x in (10, 20, 50, 100, 200) if x > t), 0); N = l.who[i]; r = pay - t; it = TK[i]
        if not pay or t == int(t) and i % 2 or r < 1: return
        a_ = f'{n(t)}'; it2 = 'boxes of juice' if it == 'juices' else it
        return G('Cost, then change', f'{a} {it2} cost {{b:{qr(p)}}} each. {N} pays with {{o:QR {pay}}}. How much change does {N} get?', [st('Find the cost', f'{a} {it2}:', f'{a} × {p:.2f}', f'{t:.2f}', pbar([(f'{p:.2f}', 1, LB, BL)] * a, 60, whole=f'{t:.2f}') if a < 6 else None), st('Find the change', f'{N} gives QR {pay}.', f'{pay} {M} {t:.2f}', f'{r:.2f}', pbar([(f'{t:.2f}', float(max(t, pay / 4)), LB, BL), ('?', float(max(r, pay / 5)), YE, '#111')], 60, whole=str(pay)))], qr(r), [f'{pay} {M} {n(t)} = ?', n(r), f'{N} gets {qr(r)} change.'], [bsub(pay, t), ex(f'{pay} {M} {a} × {n(p)}'), nl(float(t) // 10 * 10, pay, 5 if pay < 60 else 10, (float(t), pay, f'+{n(r)}')) if pay - t < 60 else fm(pay, [f'{M} {n(t)}'], '?')], ('I find the cost of all of them. / Then I subtract from the money.', f'The cost is [{t:.2f}]. / The change is [{qr(r)}].'), ([f'Put {a} price cards in a row.', 'Find the total.', f'Take the total from QR {pay}.'], [f'Draw a bar for QR {pay}.', f'Color the cost.', 'Find the part that is left.']), [tall([(f'{a} × {p:.2f} = ?', BL), (f'from QR {pay}', OR)], 25, 54, 50), pbar([(f'{t:.2f}', float(max(t, pay / 4)), LB, BL), (f'{r:.2f}', float(max(r, pay / 4)), YE, '#111')], whole=f'QR {pay}')], f'QR {t:.2f} is the <b>cost</b>. It is not the change.', f'“The cost is {qr(t)}. The change is {qr(r)}.”', unit='The change is', key=(a, p))
    return mk
CT = [('A rope is {0} m long. {N} cuts it into {1} equal pieces. How long is each piece in cm?', 'm', 'cm', 100, (2, 7)), ('A ribbon is {0} m long. {N} cuts it into {1} equal pieces. How long is each piece in cm?', 'm', 'cm', 100, (2, 7)), ('A bottle holds {0} L of water. {N} fills {1} cups equally. How much water does each cup hold in mL?', 'L', 'mL', 1000, (1, 4)), ('A bag has {0} kg of rice. {N} fills {1} boxes equally. How much rice does each box hold in g?', 'kg', 'g', 1000, (2, 7)), ('A path is {0} km long. {N} walks it in {1} equal parts. How long is each part in m?', 'km', 'm', 1000, (2, 8)), ('A wire is {0} m long. {N} cuts it into {1} equal pieces. How long is each piece in cm?', 'm', 'cm', 100, (3, 10)), ('A tank holds {0} L of water. {N} fills {1} pitchers equally. How much water does each pitcher hold in mL?', 'L', 'mL', 1000, (4, 13)), ('A tape is {0} m long. {N} cuts it into {1} equal pieces. How long is each piece in cm?', 'm', 'cm', 100, (3, 10))]
def cut(l):
    def mk(i):
        q, u, v, f, (lo, hi) = CT[i]; w = Dc(l.R(lo, hi)) + (Dc('.5') if i > 3 and l.r.random() < .6 else 0); k = l.R(3, 13) if i > 2 else l.R(3, 9); t = w * f; N = l.who[(i + 3) % 8]
        if t % k or w == k or t / k == f or t % 10 or (t / k) % 5: return
        t, r = int(t), int(t) // k; A = f'{n(r)} {v}'
        return G('Change the unit, then divide', q.replace('{0}', f'{{b:{n(w)}}}').replace('{1}', f'{{o:{k}}}').replace('{N}', N), [st('Change the unit', f'1 {u} = {n(f)} {v}.', f'{n(w)} × {n(f)}', n(t)), st('Divide', f'There are {k} equal parts.', f'{n(t)} ÷ {k}', n(r), pbar([('?', 1, YE, '#111')] * k, 60, whole=f'{n(t)} {v}'))], A, [f'{n(t)} ÷ {k} = ?', n(r), f'Each one is {A}.'], [bdiv(t, k), ex(f'{n(w)} × {f} ÷ {k}'), fm(t, [f'÷ {k}'], '?')], (f'The question asks for {v}. / I change {u} to {v} first.', f'{n(w)} {u} = [{n(t)} {v}]. / {n(t)} ÷ {k} = [{n(r)}].'), ([f'Take a strip of paper for {n(w)} {u}.', f'Write {n(t)} {v} on it.', f'Fold it into {k} equal parts.'], ['Draw a bar.', f'Write {n(t)} {v} over it.', f'Cut it into {k} equal parts.']), [pbar([('', 1, LB, BL)] * k, whole=f'{n(w)} {u}'), pbar([(n(r), 1, LB, BL)] * k, whole=f'{n(t)} {v}')], f'Read the unit in the question: <b>{v}</b>, not {u}.', f'“{n(w)} {u} is {n(t)} {v}. Each part is {A}.”', unit='Each part is')
    return mk
def ap(l):
    def mk(i):
        b, a = sorted((l.R(2, 9) if i < 4 else l.R(4, 13), l.R(4, 13) if i < 4 else l.R(8, 21))); u = ['cm', 'cm', 'm', 'cm', 'm', 'cm', 'm', 'cm'][i]; t = a * b; p = 2 * (a + b); s2 = f'{u}²'; ob = ['A rectangle', 'A card', 'A room', 'A photo', 'A garden', 'A tile', 'A pool', 'A screen'][i]
        if a == b or b < 3 or p == t: return
        return G('Area, then perimeter', f'{ob} has an area of {{b:{t} {s2}}}. It is {{o:{a} {u}}} long. Find its perimeter.', [st('Find the width', 'Divide the area by the length.', f'{t} ÷ {a}', b, rec(a, b, f'{a} {u}', '?', f'{t} {s2}')), st('Add 2 sides', 'Length and width:', f'{a} + {b}', a + b, rec(a, b, f'{a} {u}', f'{b}')), st('Double it', 'There are 2 of each side.', f'2 × {a + b}', f'{p} {u}')], f'{p} {u}', [f'2 × ({a} + {b}) = ?', str(p), f'The perimeter is {p} {u}.'], [ex(f'2 × ({a} + {b})'), badd(a, b, a, b), nl(0, (p // 10 + 1) * 10, 10 if p > 24 else 5, (0, a, f'+{a}'), (a, a + b, f'+{b}'), (a + b, 2 * a + b, f'+{a}'), (2 * a + b, p, f'+{b}'))], ('I use the area to find the width. / Then I add all 4 sides.', f'The width is [{b} {u}]. / The perimeter is [{p} {u}].'), ([f'Make {t} squares into rows of {a}.', 'Count the rows. That is the width.', 'Walk around the edge. Count the sides.'], ['Draw a rectangle.', f'Write {a} {u} on the long side.', 'Find the short side. Add all 4 sides.']), [rec(a, b, f'{a} {u}', '?', f'{t} {s2}'), rec(a, b, f'{a} {u}', f'{b} {u}') + tx(110, 126, f'Perimeter = {p} {u}', 17)], f'{t} is the <b>area</b>. Perimeter is the way around: all 4 sides.', f'“The width is {b}. The perimeter is {p} {u}.”', key=(a, b))
    return mk

# ------------------------------------------------------------------ the garden project
def seeds(l):
    def mk(i):
        a, b, c = l.R(4, 13), l.R(2, 10), l.R(2, 7); t = a * b; r = t // c; pl_ = ['seeds', 'mint', 'carrot seeds', 'tomato seeds', 'grass seeds', 'flower seeds', 'bean seeds', 'corn seeds'][i]
        if t % c or b >= a or c in (a, b) or r < 3 or i < 3 and t > 40 or i > 4 and t < 50: return
        pk_ = 'packet' if pl_ != 'mint' else 'tray'; A = f'{r} {pk_}s'
        return G('Area, then packets', f'A garden bed is {{b:{a} m}} long and {{b:{b} m}} wide. 1 {pk_} of {pl_} covers {{o:{c} m²}}. How many {pk_}s are needed?', [st('Find the area', 'Length × width:', f'{a} × {b}', t, rec(a, b, f'{a} m', f'{b} m')), st('Divide', f'1 {pk_} covers {c} m².', f'{t} ÷ {c}', r)], A, [f'{t} ÷ {c} = ?', str(r), f'The class needs {A}.'], [bdiv(t, c), ex(f'{a} × {b} ÷ {c}'), fm(t, [f'÷ {c}'], '?')], ('I find the area of the bed. / Then I divide.', f'The area is [{t} m²]. / {t} ÷ {c} = [{r}].'), ([f'Make a rectangle with {t} square tiles.', f'Take {c} tiles at a time.', 'Count the groups.'], [f'Draw a grid: {a} by {b}.', f'Color {c} squares at a time.', 'Count the colors.']), [rec(a, b, f'{a} m', f'{b} m'), rec(a, b, f'{a} m', f'{b} m', f'{t} m²') + tx(110, 126, f'{t} ÷ {c} = {r}', 17)], f'{t} is the area. It is <b>not</b> the number of {pk_}s.', f'“{t} square meters. {c} for each {pk_}. {r} {pk_}s.”', unit='The class needs')
    return mk
def fence(l):
    def mk(i):
        a, b, c = l.R(4, 13) if i < 4 else l.R(8, 21), l.R(2, 9) if i < 4 else l.R(5, 13), l.R(3, 13) if i < 4 else l.R(11, 26); p = 2 * (a + b); r = p * c; ob = ['garden bed', 'garden bed', 'chicken pen', 'play area', 'fish pond', 'school garden', 'parking lot', 'field'][i]; w = 'A fence goes around it.'
        if b >= a or len({a, b, c}) < 3: return
        return G('Perimeter, then cost', f'A {ob} is {{b:{a} m}} by {{b:{b} m}}. {w} 1 m of fence costs {{o:QR {c}}}. Find the cost of the fence.', [st('Find the perimeter', 'Add 2 sides. Then double.', f'2 × ({a} + {b})', p, rec(a, b, f'{a} m', f'{b} m')), st('Multiply', f'1 m costs QR {c}.', f'{p} × {c}', f'QR {n(r)}')], f'QR {n(r)}', [f'{p} × {c} = ?', n(r), f'The fence costs QR {n(r)}.'], [bmul(p, c) if p <= 20 else col('×', p, c), ex(f'2 × ({a} + {b}) × {c}'), fm(p, [f'× {c}'], '?')], ('A fence goes around. I need the perimeter. / Then I multiply by the price.', f'The perimeter is [{p} m]. / The cost is [QR {n(r)}].'), (['Make the bed with string.', 'Measure the string.', 'Multiply by the price of 1 m.'], ['Draw the rectangle.', 'Write all 4 sides. Add them.', 'Multiply by the price of 1 m.']), [rec(a, b, f'{a} m', f'{b} m'), rec(a, b, f'{a} m', f'{b} m') + tx(110, 126, f'{p} × {c} = {n(r)}', 17)], f'Do not use the area, {a} × {b}. A fence goes <b>around</b>.', f'“{p} meters of fence. {c} riyals each. {n(r)} riyals.”')
    def fix(i):
        s = mk(i)
        if s: s.how[0] = f'Find the perimeter: [[{s.how[0].split("[[")[1][:-2]} m]]'; s.how[1] = s.how[1].replace('[[QR ', '[[')
        return s
    return fix
BG = [('fence', 'seeds'), ('fence', 'plants'), ('tools', 'seeds'), ('soil', 'pots'), ('fence', 'bench'), ('paint', 'wood'), ('trees', 'soil'), ('lights', 'chairs')]
def budget(l):
    def mk(i):
        x, y = BG[i]; a, b = (l.R(12, 60) * 5, l.R(20, 99)) if i < 4 else (l.R(120, 700), l.R(110, 400)); s = a + b; m = (s // 50 + l.R(1, 4)) * 50; r = m - s; V = lambda w: f'The {w} cost{"" if w[-1] == "s" else "s"}'
        if r < 11 or b % 10 == 0 or r % 10 == 0 or a <= b: return
        return G('Spend, then see what is left', f'The class has {{y:QR {n(m)}}}. {V(x)} {{b:QR {a}}}. {V(y)} {{o:QR {b}}}. How much money is left?', [st('Add', 'Find what they spend.', f'{a} + {b}', n(s), pbar([(str(a), a, LB, BL), (str(b), max(b, a / 3), LO, OR)], 60, whole=n(s))), st('Subtract', 'Take it from the money.', f'{n(m)} {M} {n(s)}', n(r))], f'QR {n(r)}', [f'{n(m)} {M} {n(s)} = ?', n(r), f'QR {n(r)} is left.'], [bsub(m, s), col(M, m, s), ex(f'{m} {M} ({a} + {b})')], ('I add the costs. / Then I subtract from the money they have.', f'They spend [QR {n(s)}]. / [QR {n(r)}] is left.'), ([f'Start with QR {n(m)} in play money.', 'Pay for the 2 things.', 'Count the money that is left.'], [f'Draw a bar for QR {n(m)}.', 'Color the 2 costs.', 'Find the part that is left.']), [pbar([(str(a), a, LB, BL), (str(b), max(b, a / 3), LO, OR), ('?', max(r, a / 4), YE, '#111')], whole=f'QR {n(m)}'), pbar([(str(a), a, LB, BL), (str(b), max(b, a / 3), LO, OR), (str(r), max(r, a / 4), YE, '#111')], whole=f'QR {n(m)}')], f'QR {n(s)} is the money they <b>spend</b>. It is not what is left.', f'“They spend {n(s)}. {n(m)} minus {n(s)} is {n(r)}.”', unit='What is left:')
    return mk

# ------------------------------------------------------------------ reasoning
ASN = [('A multiple of 5 is even.', 's', ('2 × 5', 10, 'even'), ('3 × 5', 15, 'odd'), 'Some end in 0. Some end in 5.'), ('The sum of 2 even numbers is even.', 'a', ('4 + 6', 10, 'even'), ('12 + 8', 20, 'even'), 'Pairs and more pairs make pairs.'), ('The sum of 2 odd numbers is odd.', 'n', ('3 + 5', 8, 'even'), ('7 + 9', 16, 'even'), 'The 2 extra ones make a pair.'),
       ('An even number times an odd number is even.', 'a', ('4 × 3', 12, 'even'), ('6 × 5', 30, 'even'), 'It is groups of pairs.'), ('A multiple of 3 is a multiple of 6.', 's', ('2 × 3', 6, 'a multiple of 6'), ('3 × 3', 9, 'not a multiple of 6'), 'Only every second one is.'), ('The product of 2 odd numbers is even.', 'n', ('3 × 5', 15, 'odd'), ('7 × 3', 21, 'odd'), '1 is always left over.'), ('A number times itself is odd.', 's', ('3 × 3', 9, 'odd'), ('4 × 4', 16, 'even'), 'Odd numbers work. Even numbers do not.'), ('The sum of 3 odd numbers is odd.', 'a', ('3 + 5 + 7', 15, 'odd'), ('1 + 9 + 3', 13, 'odd'), '2 of them make pairs. 1 is left over.')]
def asn(l):
    def mk(i):
        q, c, (e1, r1, w1), (e2, r2, w2), why = ASN[i]; A = dict(a='always', s='sometimes', n='never')[c]; p = [int(x) for x in re.findall(r'\d+', e2)]
        return S(name='Always, sometimes or never', T=f'{q} Is this {{y:always, sometimes or never}} true?', how=[f'Try one: {e1} = [[{r1}]], {w1}', f'Try to break it: {e2} = [[{r2}]], {w2}', f'Decide: it is [[{A}]] true'], a=A, sum=[f'{e2} = ?', str(r2), f'{r2} is {w2}. The answer is {A}.'], tools=[badd(*p) if '+' in e2 else bmul(*p), ex(e2), dict(k='partwhole', whole='?', parts=p, answer=sum(p)) if '+' in e2 else dict(k='array', rows=p[0], cols=p[1])], say=('I try 2 examples. / I ask: is there a reason?', f'It is [{A}] true. / {why}'), cv=(['Make the first example with cubes.', 'Put the cubes in pairs.' if 'multiple of 6' not in q else 'Make groups of 6.', 'Try a second example.'], ['Write 2 examples.', 'Check each one.', 'Say why it works or does not work.']), figs=[tall([(f'{e1} = ?', BL), (f'{e2} = ?', OR)], 27, 54, 48), tall([(f'{e1} = {r1}', BL), (f'{e2} = {r2}', OR), (A, '#111', 1)], 25, 36, 40)],
                 cards=[('Try one', f'{e1} = {{b:{r1}}}. It is {w1}.', tall([(f'{e1} = {r1}', BL), (w1, '#111')], 27, 54, 48)), ('Try to break it', f'{e2} = {{o:{r2}}}. It is {w2}.', tall([(f'{e2} = {r2}', OR), (w2, '#111')], 27, 54, 48)), ('Decide', f'It is {{y:{A}}} true. {why} {{g:✓}}', tall([(A, '#111', 1)], 30, 76))], bad='1 example is <b>not</b> enough. Try to find one that does not work.', sy=f'“It is {A} true, because {why[0].lower() if why[0].isalpha() else why[0]}{why[1:]}”')
    return mk
DP = [('0.25', '0.3'), ('0.6', '0.58'), ('0.4', '0.35'), ('0.07', '0.1'), ('0.9', '0.85'), ('1.5', '1.45'), ('2.08', '2.3'), ('0.125', '0.2')]
def tf(l):
    def mk(i):
        a, b = DP[i]; big = [0, 1, 0, 1, 0, 1, 1, 1][i % 8]; x, y = Dc(a), Dc(b); W = ('less', 'greater')[big]; true = (x > y) == bool(big); A = 'True' if true else 'False'; k = max(len(a.split('.')[1]), len(b.split('.')[1])); P_ = lambda s: s + '0' * (k - len(s.split('.')[1])); sh = a if len(a) < len(b) else b; g_ = '>' if x > y else '<'; real = 'greater' if x > y else 'less'; u = {2: 'hundredths', 3: 'thousandths'}[k]; h = lambda s: str(int(Dc(P_(s)) * 10 ** k)); G_ = '&gt;' if x > y else '&lt;'
        return S(name='True or false', T=f'{{b:{a}}} is {{y:{W}}} than {{o:{b}}}. True or false?', how=[f'Write 0s at the end: {sh} = [[{P_(sh)}]]', f'Compare: {P_(a)} is [[{real}]] than {P_(b)}', f'True or false: [[{A}]]'], a=A, sum=[f'{a} ___ {b}', g_, f'{a} {g_} {b}. The answer is {A}.'], tools=[dict(k='compare', a=a, b=b, answer=g_), dict(k='pvchart', mode='rows', rows=[a, b]), dict(k='numberline', **{'from': int(x)}, to=int(x) + 1, step=.1, decimals=k, marks=[float(x), float(y)])], say=('I write 0 at the end to get the same number of digits. / Then I compare.', f'{a} is [{real}] than {b}. / The answer is [{A}].'), cv=(['Make both decimals on a place value mat.', 'Start at the ones.', 'Find the first place that is different.'], ['Draw a place value chart with 2 rows.', 'Write both numbers.', 'Fill the empty place with 0.']), figs=[tall([(f'{a} is {W}', BL), (f'than {b}?', OR)], 28, 54, 48), tall([(f'{P_(a)} {G_} {P_(b)}', BL), (A, '#111', 1)], 30, 54, 50)],
                 cards=[('Write 0s at the end', f'{sh} = {{b:{P_(sh)}}}. A 0 at the end does not change it.', tall([(P_(a), BL), (P_(b), OR)], 32, 54, 48)), ('Compare', f'{h(a)} {u} is {real} than {h(b)} {u}.', tall([(f'{P_(a)} {G_} {P_(b)}', '#111')], 30, 76)), ('True or false', f'The sentence says {W}. It is {{y:{A}}}. {{g:✓}}', tall([(f'{a} {G_} {b}', BL), (A, '#111', 1)], 30, 54, 50))], bad='More digits does <b>not</b> mean a greater decimal. Look at the tenths.', sy=f'“{a} is {real} than {b}. The answer is {A.lower()}.”')
    return mk
def spn(l):
    def mk(i):
        a, b = sorted((l.R(2, 9), l.R(4, 13))) if i < 5 else sorted((l.R(5, 13), l.R(8, 21))); s, p = a + b, a * b; O = [(c, p // c) for c in range(2, p) if p % c == 0 and c < p // c and c != a]
        if a == b or not O or i > 2 and s < 14: return
        c, d = min(O, key=lambda t: abs(t[0] - a)); an = f'{a} and {b}'
        return S(name='Find 2 numbers', T=f'2 numbers have a sum of {{b:{s}}} and a product of {{o:{p}}}. Find the 2 numbers.', how=[f'List the pairs: {c} × {d} and {a} × [[{b}]]', f'Check each sum: {c + d} and [[{s}]]', f'Write the numbers: [[{an}]]'], a=an, sum=[f'{a} × {b} = ?', str(p), f'{a} + {b} = {s} and {a} × {b} = {p}. The numbers are {an}.'], tools=[dict(k='factorpairs', n=p), bmul(a, b), ex(f'{a} × {b}')], key=(a, b), say=(f'I list pairs that multiply to {p}. / I look for a sum of {s}.', f'The numbers are [{an}].'), cv=([f'Take {p} counters.', 'Make them into equal rows.', f'Look for rows and columns that add to {s}.'], [f'List the pairs that make {p}.', 'Write the sum next to each pair.', f'Circle the pair with the sum {s}.']), figs=[tall([(f'sum {s}', BL), (f'product {p}', OR)], 28, 54, 48), tall([(f'{a} + {b} = {s}', BL), (f'{a} × {b} = {p}', OR)], 28, 54, 48)],
                 cards=[('List the pairs', f'Find numbers that multiply to {{o:{p}}}.', tall([(f'{x} × {y}', OR) for x, y in sorted([(a, b), (c, d)])], 28, 54, 48)), ('Check each sum', f'{c} + {d} = {c + d}. That is not {s}.', tall([(f'{c} + {d} = {c + d} ✗', RE), (f'{a} + {b} = {s} ✓', GR)], 25, 54, 48)), ('Write the numbers', f'The numbers are {{y:{an}}}. {{g:✓}}', tall([(an, '#111', 1)], 30, 76))], bad='The pair must work for <b>both</b>: the sum and the product.', sy=f'“{a} plus {b} is {s}. {a} times {b} is {p}.”')
    return mk

# ------------------------------------------------------------------ the family of 4-sided shapes
PT = dict(square=[(0, 0), (76, 0), (76, 76), (0, 76)], rectangle=[(0, 0), (120, 0), (120, 66), (0, 66)], rhombus=[(28, 0), (112, 0), (84, 79), (0, 79)], parallelogram=[(26, 0), (140, 0), (114, 62), (0, 62)])
FACT = dict(square=['4 equal sides', '4 right angles'], rectangle=['4 right angles', '2 long, 2 short'], rhombus=['4 equal sides', 'no right angles'], parallelogram=['2 pairs of', 'parallel sides'])
def quad(nm, y=14, c=LB, s=1.0, x=None, eqs_=False, rt=False):
    P_ = [(a * s, b * s) for a, b in PT[nm]]; W = max(a for a, _ in P_); x = 110 - W / 2 if x is None else x; Q = [(x + a, y + b) for a, b in P_]; o = '<path d="M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in Q) + f'z" fill="{c}" stroke="#222" stroke-width="2"/>'
    if rt and nm in ('square', 'rectangle'): (a, b), (c_, d) = Q[0], Q[2]; o += ''.join(f'<path d="M{u + sx * 11:.1f} {v:.1f}v{sy * 11}h{-sx * 11}" fill="none" stroke="{RE}" stroke-width="2"/>' for u, v, sx, sy in ((a, b, 1, 1), (c_, b, -1, 1), (c_, d, -1, -1), (a, d, 1, -1)))
    if eqs_ and nm in ('square', 'rhombus'):
        for j in range(4): (a, b), (c_, d) = Q[j], Q[(j + 1) % 4]; mx_, my = (a + c_) / 2, (b + d) / 2; o += f'<path d="M{mx_:.1f} {my - 7:.1f}v14" stroke="{GR}" stroke-width="3"/>' if j % 2 == 0 else f'<path d="M{mx_ - 7:.1f} {my:.1f}h14" stroke="{GR}" stroke-width="3"/>'
    return o
TFQ = [('rectangle', 'square'), ('square', 'rectangle'), ('rhombus', 'square'), ('rhombus', 'parallelogram'), ('parallelogram', 'rectangle'), ('square', 'rhombus'), ('rectangle', 'rhombus'), ('rectangle', 'parallelogram')]
SUB = {'square': {'rectangle', 'rhombus', 'parallelogram'}, 'rectangle': {'parallelogram'}, 'rhombus': {'parallelogram'}, 'parallelogram': set()}
NEED = dict(square='4 equal sides and 4 right angles', rectangle='4 right angles', rhombus='4 equal sides', parallelogram='2 pairs of parallel sides'); pls = lambda s: s + ('es' if s[-1] == 's' else 's')
def an_(s): return 'a ' + s
def fam(l):
    def mk(i):
        a, b = TFQ[i]; t = b in SUB[a]; A = 'True' if t else 'False'; nd = NEED[b]; T_ = f'All {pls(a)} are {pls(b)}. True or false?'; no = {'square': {'rectangle': 'its sides are not all equal', 'rhombus': 'it may have no right angles'}.get(a), 'rectangle': 'it may have no right angles', 'rhombus': 'its sides may not all be equal'}.get(b); F_ = nd.replace(' and ', ' and|').split('|')
        why = f'every {a} has {nd}' if t else {'square': 'the sides may not all be equal', 'rhombus': 'the corners may not be right angles'}.get({'rectangle': 'square', 'rhombus': 'rhombus'}.get(a) if b == 'square' else {'rectangle': 'rhombus', 'rhombus': 'square'}[b])
        return S(name='True or false', T=T_, how=[f'Say what it needs: {an_(b)} needs [[{nd}]]', f'Look at every shape: do all fit? [[{"yes" if t else "no"}]]', f'Decide: [[{A}]]'], a=A, sum=[T_, A, f'The answer is {A}.'], tools=[dict(k='shapes2d', shapes=[a, b]), dict(k='geoboard', shape=a)], say=(f'{cap(an_(b))} needs {nd}. / I check every {a}.', f'The answer is [{A}].'), cv=([f'Make {an_(a)} with 4 straws.', f'Check: {nd}.', 'Can you make one that does not work?'], [f'Draw 2 different {pls(a)}.', f'Look for {nd}.', 'Say yes or no.']), figs=[quad(a, 26), quad(a, 10, eqs_=b in ('rhombus', 'square'), rt=b in ('rectangle', 'square')) + tx(110, 122, A, 22, GR if t else RE)],
                 cards=[('Say what it needs', f'{cap(an_(b))} needs {{y:' + nd.replace(' and ', '} and {y:') + '}.', quad(b, 8, LO, .85, eqs_=True, rt=True) + tx(110, 112, b, 19, OR)), ('Look at every shape', f'Do <b>all</b> {pls(a)} fit? {"Yes" if t else "No"}: {why}.', quad(a, 8, s=.85, eqs_=t and b == 'rhombus', rt=a in ('rectangle', 'square')) + tx(110, 112, a, 19, BL)), ('Decide', f'All {pls(a)} are {pls(b)}: {{y:{A}}}. {{g:✓}}', tall([(A, '#111', 1)], 32, 76))], bad='“All” means <b>every one</b>. If 1 does not fit, the answer is False.', sy=f'“{A}, because {why}.”')
    return mk
BN = ['rectangle', 'square', 'rhombus', 'parallelogram', 'square', 'rectangle', 'rhombus', 'parallelogram']
def best(l):
    def mk(i):
        s = BN[i]; a, b = l.R(5, 13), l.R(3, 10); u = 'cm'
        if a <= b: return
        eq_, rt = s in ('square', 'rhombus'), s in ('square', 'rectangle'); T1 = f'All 4 sides are {{b:{a} {u}}}.' if eq_ else f'Its sides are {{b:{a} {u}, {b} {u}, {a} {u} and {b} {u}}}.' + (' It has 2 pairs of parallel sides.' if s == 'parallelogram' else ''); T2 = 'It has {o:4 right angles}.' if rt else 'It has {o:no right angles}.'; f1 = 'yes' if eq_ else 'no'; f2 = 'yes' if rt else 'no'
        return S(name='Find the best name', T=f'A shape has 4 sides. {T1} {T2} Find its best name.', how=[f'Check the sides: all equal? [[{f1}]]', f'Check the corners: all right angles? [[{f2}]]', f'Pick the best name: [[{s}]]'], a=s, sum=None, tools=[dict(k='shapes2d', shapes=[s])], key=(s, a, b if not eq_ else 0), say=('I check the sides. I check the corners. / Then I pick the best name.', f'It is a [{s}].'), cv=(['Make the shape with 4 straws.', 'Check the sides. Check the corners.', 'Find the name that says the most.'], ['Draw the shape.', 'Write the sides.', 'Mark the right angles.']), figs=[quad(s, 14) + tx(110, 122, f'{a} {u}', 18, BL), quad(s, 10, eqs_=True, rt=True) + tx(110, 122, s, 22)],
                 cards=[('Check the sides', f'All 4 sides equal? {{b:{cap(f1)}}}.', quad(s, 14, eqs_=True) + tx(110, 118, 'all equal' if eq_ else '2 long, 2 short', 18, BL)), ('Check the corners', f'4 right angles? {{o:{cap(f2)}}}.', quad(s, 14, rt=True) + tx(110, 118, '4 right angles' if rt else 'no right angles', 18, OR)), ('Pick the best name', f'It is {{y:{an_(s)}}}. {{g:✓}}', tall([(s, '#111', 1)], 28, 76))], bad={'square': 'It is a rectangle too, but “square” tells us <b>more</b>.', 'rectangle': 'It is <b>not</b> a square. The sides are not all equal.', 'rhombus': 'It is <b>not</b> a square. It has no right angles.', 'parallelogram': 'It is <b>not</b> a rectangle. It has no right angles.'}[s], sy=f'“The best name is {s}.”')
    return mk
def around(l):
    def mk(i):
        s = ['rhombus', 'square', 'rectangle', 'rhombus', 'parallelogram', 'square', 'parallelogram', 'rhombus'][i]; a, b = l.R(5, 13) if i < 4 else l.R(9, 31), l.R(3, 10) if i < 4 else l.R(6, 20); u = ['cm', 'm', 'cm', 'cm', 'm', 'm', 'cm', 'cm'][i]; eq_ = s in ('square', 'rhombus')
        if a <= b: return
        if eq_: T_ = f'A {s} has 1 side of {{b:{a} {u}}}. Find its perimeter.'; x = f'4 × {a}'; r = 4 * a; how = ['Use the fact: all 4 sides are [[equal]]', f'Add all 4 sides: {x} = [[{r}]]', f'Write the unit: [[{r} {u}]]']; tl = [bmul(4, a), ex(x), badd(a, a, a, a)]; c = [('Use the fact', f'{cap(an_(s))} has {{y:4 equal sides}}.', quad(s, 14, eqs_=True) + tx(110, 118, f'{a} {u}', 18, BL)), ('Add all 4 sides', f'4 equal sides: {x} = {{b:{r}}}.', pbar([(str(a), 1, LB, BL)] * 4, 60, whole='?', wq=True))]; bad = f'{a} {u} is only <b>1</b> side. There are 4.'; sy = f'“4 equal sides. 4 times {a} is {r}.”'
        else: T_ = f'A {s} has a side of {{b:{a} {u}}} and a side of {{o:{b} {u}}}. Find its perimeter.'; x = f'2 × ({a} + {b})'; r = 2 * (a + b); how = ['Use the fact: opposite sides are [[equal]]', f'Add all 4 sides: {x} = [[{r}]]', f'Write the unit: [[{r} {u}]]']; tl = [ex(x), badd(a, b, a, b)]; c = [('Use the fact', f'{cap(an_(s))} has {{y:2 pairs}} of equal sides.', quad(s, 14) + tx(110, 118, f'{a} {u} and {b} {u}', 18, BL)), ('Add all 4 sides', f'{x} = {{b:{r}}}.', pbar([(str(a), 3, LB, BL), (str(b), 2, LO, OR)] * 2, 60, whole='?', wq=True))]; bad = f'{a} + {b} is only <b>2</b> sides. There are 4.'; sy = f'“2 sides of {a} and 2 sides of {b} make {r}.”'
        return S(name='Use the facts', T=T_, how=how, a=f'{r} {u}', sum=[f'{x} = ?', str(r), f'The perimeter is {r} {u}.'], tools=tl, say=('I use the name of the shape. / It tells me about the sides.', f'The perimeter is [{r} {u}].'), cv=([f'Make {an_(s)} with 4 straws.', 'Write the length on each straw.', 'Add all 4 sides.'], [f'Draw {an_(s)}.', 'Write the length on all 4 sides.', 'Add them.']), figs=[quad(s, 14) + tx(110, 122, f'{a} {u}' if eq_ else f'{a} {u} and {b} {u}', 18, BL), quad(s, 10, s=.9, eqs_=True) + tx(110, 122, f'Perimeter = {r} {u}', 18)], cards=c + [('Write the unit', f'The perimeter is {{y:{r} {u}}}. {{g:✓}}', tall([(f'{r} {u}', '#111', 1)], 32, 76))], bad=bad, sy=sy)
    return mk

D = {
    'g5-multi-step-problems': lambda l: l.done(l.T3(three(l), exit=True), l.T3(missing(l)), l.T3(fst(l), exit=True)),
    'g5-solve-multi-step-problems': lambda l: l.done(l.T3(story(l, 'Multiply, then subtract', W1, None, '# is <b>not</b> the end. Read the question again.'), exit=True), l.T3(twop(l), exit=True), l.T3(story(l, 'Multiply, then divide', W3, None, '# is <b>all</b> of them. The question asks for 1 part.'))),
    'g5-problem-solving-across-strands': lambda l: l.done(l.T3(change(l), exit=True), l.T3(cut(l), exit=True), l.T3(ap(l))),
    'g5-end-of-year-investigation-projects': lambda l: l.done(l.T3(seeds(l), exit=True), l.T3(fence(l)), l.T3(budget(l), exit=True)),
    'g5-reasoning-tasks': lambda l: l.done(l.T3(asn(l), exit=True), l.T3(tf(l)), l.T3(spn(l), exit=True)),
    'g5-classify-two-dimensional-figures-in-a-hierarchy': lambda l: l.done(l.T3(fam(l), exit=True), l.T3(best(l), exit=True), l.T3(around(l))),
}
def lessons(): return run(D)


# ------------------------------------------------------------------ the skill pages (skill.py): new problems for each type
def more_(L, extra, f):
    """the problems of f for a longer list; the list of the lesson stays as it is"""
    k = len(L); L.extend(extra); T = [prob(f(None)(i)) for i in range(k, len(L))]; del L[k:]; return T
def skill_more():
    a = more_(ASN, [('A multiple of 4 is even.', 'a', ('4 × 3', 12, 'even'), ('4 × 5', 20, 'even'), 'It is groups of 2 pairs.'), ('The sum of an even number and an odd number is even.', 'n', ('4 + 3', 7, 'odd'), ('10 + 5', 15, 'odd'), '1 is always left over.'), ('A multiple of 3 is odd.', 's', ('3 × 3', 9, 'odd'), ('3 × 4', 12, 'even'), 'Some are odd. Some are even.'),
                    ('A multiple of 10 is a multiple of 5.', 'a', ('10 × 3', 30, 'a multiple of 5'), ('10 × 7', 70, 'a multiple of 5'), '10 is 2 groups of 5.'), ('The sum of 3 even numbers is odd.', 'n', ('2 + 4 + 6', 12, 'even'), ('8 + 2 + 4', 14, 'even'), 'Pairs and pairs and pairs make pairs.'), ('The product of 2 even numbers is even.', 'a', ('2 × 6', 12, 'even'), ('4 × 8', 32, 'even'), 'It is groups of pairs.'),
                    ('A multiple of 2 is a multiple of 4.', 's', ('2 × 4', 8, 'a multiple of 4'), ('2 × 5', 10, 'not a multiple of 4'), 'Only every second one is.'), ('The product of 2 odd numbers is odd.', 'a', ('5 × 3', 15, 'odd'), ('9 × 3', 27, 'odd'), '1 is always left over.')], asn)
    return {'g5-reasoning-tasks': [a, TF_MORE(), []],
            'g5-classify-two-dimensional-figures-in-a-hierarchy': [more_(TFQ, [('square', 'parallelogram'), ('parallelogram', 'rhombus'), ('parallelogram', 'square')], fam) + again([prob(fam(None)(i)) for i in (1, 6, 7, 4, 5)]), [], []]}
def TF_MORE(): return more_(DP, [('0.7', '0.65'), ('0.3', '0.42'), ('0.08', '0.2'), ('1.6', '1.58'), ('3.05', '3.4'), ('0.375', '0.4'), ('2.7', '2.69'), ('0.5', '0.505')], tf)
