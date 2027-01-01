"""Mastery Practice, Grade 5: 15 lessons on units, area, volume, recipes, proportion, ratio and the mean. See gd_base.py for what an S and a maker are."""
from decimal import Decimal as Dc
from math import gcd
from gd_base import *

def st(l, w, e, r, pic=None): return (l, w, e, r, pic)
def G(name, T, steps, a, last, tools, say, cv, figs, bad, sy, unit=None, **k):
    """a problem from its sums: steps = [(title, words before the sum, the sum, its answer, picture)]; unit = the last step writes the answer with its unit"""
    how = [f'{t}: ' + (f'{e} = [[{r}]]' if e else f'[[{r}]]') for t, w, e, r, p in steps] + ([f'Unit: [[{a}]]' if T.endswith('?') else f'So it is [[{a}]]'] if unit else [])
    cards = [(t, f'{w} {e} = {{y:{r}}}.' if e else w, p or tall([(e, '#111'), (f'= {r}', '#111', 1)], 30, 54, 50)) for t, w, e, r, p in steps][:3]
    if len(cards) < 3: cards.append(('Write the unit', f'{unit} {{y:{a}}}. {{g:✓}}' if unit else f'The answer is {{y:{a}}}. {{g:✓}}', figs[1]))
    else: t, w, p = cards[2]; cards[2] = (t, w + ' {g:✓}', p)
    return S(name=name, T=T, how=how, a=a, sum=last, tools=tools, say=say, cv=cv, figs=figs, bad=bad, sy=sy, cards=cards, **k)
def GM(*a, how=None, **k):
    """the same for the lessons of this file: one step for each card, and the last one writes the answer with its unit (gd_mixed has its own way to do this with G)"""
    s = G(*a, **k); s.how = how or [re.sub(r'^(Unit|So it is|Write the unit):? ', 'Write the unit: ', h) for h in s.how]
    if len(s.how) < 3: s.how.append(f'Write the unit: [[{s.a}]]')
    return s
def q2(a, b, z=30): return tall([(a, BL), (b, '#111', 1)], z, 54, 50)
def dl(k, a, b, qa, qb, A, B, y=40):
    """two lines, one under the other: k steps of a and of b"""
    o = ''; X = lambda j: 44 + j * 160 / k
    for t, u, v, col, q, yy in ((A, a, qa, BL, qa, y), (B, b, qb, OR, qb, y + 50)):
        o += f'<path d="M36 {yy}H212" stroke="{col}" stroke-width="2.6"/>' + tx(2, yy - 12, t, 13, col, 'start')
        for j in range(k + 1): c = '?' if j == q else n(u * j); o += f'<path d="M{X(j):.1f} {yy - 6}v12" stroke="#222" stroke-width="2"/>' + (hl(X(j) - 13, yy + 7, 26, 20) if j == k else '') + (tx(round(X(j), 1), yy + 22, c, 15) if k <= 5 or j in (0, 1, k) else '')
    return o


# ------------------------------------------------------------------ units. (big, big plural, small, small plural, how many small in 1 big)
FT, YD, YI, MI, MY = ('foot', 'feet', 'inch', 'inches', 12), ('yard', 'yards', 'foot', 'feet', 3), ('yard', 'yards', 'inch', 'inches', 36), ('mile', 'miles', 'foot', 'feet', 5280), ('mile', 'miles', 'yard', 'yards', 1760)
LBO, TON, GQ, QP, PC, GP = ('pound', 'pounds', 'ounce', 'ounces', 16), ('ton', 'tons', 'pound', 'pounds', 2000), ('gallon', 'gallons', 'quart', 'quarts', 4), ('quart', 'quarts', 'pint', 'pints', 2), ('pint', 'pints', 'cup', 'cups', 2), ('gallon', 'gallons', 'pint', 'pints', 8)
KM, MC, CMM, KG, LML, TKG = ('km', 'km', 'm', 'm', 1000), ('m', 'm', 'cm', 'cm', 100), ('cm', 'cm', 'mm', 'mm', 10), ('kg', 'kg', 'g', 'g', 1000), ('L', 'L', 'mL', 'mL', 1000), ('t', 't', 'kg', 'kg', 1000)
def mt(u): return len(u[0]) < 3
def fact(u): return f'1 {u[0]} = {n(u[4])} {u[3]}'
def am(v, u, big=True): return f'{n(v)} {(u[0] if v == 1 else u[1]) if big else (u[2] if v == 1 else u[3])}'
def tcv(u): return dict(k='convert', **{'from': u[1] if not mt(u) else u[0]}, to=u[3], factor=u[4], rows=[1, 2, 3])
def ubar(v, u, q=None): return equal_bar(v, u[4], v * u[4], q=q).split('<text x="110" y="114"')[0] + tx(110, 116, f'{am(v, u)}: each box is 1 {u[0]}', 15, OR) if v == int(v) and v <= 6 and u[4] < 100 else tall([(fact(u), OR), (f'{am(v, u)} = {n(v * u[4])} {u[3]}' if q != 'w' else f'{am(v, u)} = ?', BL)], 25, 50, 50)
def cdown(l, us, dec=False, name=None):
    def mk(i):
        u = us[i % len(us)] if i < 7 else l.r.choice(us); k = u[4]; v = l.R(2, 6) if i < 3 or k > 100 else l.R(4, 13)
        if dec and i in (0, 4, 5, 6): v = Dc(l.R(11, 99)) / 10
        r = v * k; f = '' if mt(u) else f'{fact(u)}. '
        if r % 1: return
        A = f'{n(r)} {u[3]}'; x = f'{n(v)} × {n(k)}'
        tl = [tcv(u), bmul(v, k) if v == int(v) and v <= 12 else dict(k='pvslide', n=n(v), op='×', by=k), col('×', *((k, v) if v < 10 else (v, k))) if v == int(v) and k % 10 else ex(x)]
        return GM(name or 'Big unit to small unit', f'{f}Convert {{b:{am(v, u)}}} to {{o:{u[3]}}}.', [st('Fact', 'Know the fact:', f'1 {u[0]}', f'{n(k)} {u[3]}', tall([(f'1 {u[0]}', BL), (f'= {n(k)} {u[3]}', OR, 1)], 30, 54, 50)), st('Multiply', f'We need <b>more</b> small units, so multiply.', x, n(r), ubar(v, u, 'w'))], A, [f'{x} = ?', n(r), f'{am(v, u)} = {A}.'], tl,
                 (f'1 {u[0]} is {n(k)} {u[3]}. / I multiply.', f'{x} = [{n(r)}]. / {am(v, u)} = [{A}].'), ([f'Write “{fact(u)}” on a card.', f'Make {am(v, u)} with cards.' if v == int(v) else f'Write {am(v, u)} under it.', f'Multiply by {n(k)}.'], [f'Draw 1 bar for each {u[0]}.' if v == int(v) and v <= 6 else f'Write {fact(u)}.', f'Write {n(k)} in each bar.' if v == int(v) and v <= 6 else f'Write {x}.', 'Find the total.']), [ubar(v, u, 'w'), ubar(v, u)],
                 f'Do not divide. {cap(u[3])} are smaller than {u[1]}, so we need more of them.' if not mt(u) else f'Do not divide. {u[2]} is a smaller unit, so we need more of them.', f'“1 {u[0]} is {n(k)} {u[3]}. {n(v)} times {n(k)} is {n(r)}.”', unit=f'{am(v, u)} =', claim=lambda z: f'{am(v, u)} = {z}', v=A,
                 w=f'{n(v * (k // 10 if k > 10 else k * 10))} {u[3]}' if mt(u) else None, why='did not multiply by the right number', fix='Use the right fact.', pre='')
    return mk
def cup(l, us, dec=False):
    def mk(i):
        u = us[i % len(us)] if i < 7 else l.r.choice(us); k = u[4]; v = l.R(2, 6) if i < 3 or k > 100 else l.R(3, 13)
        if dec and i in (4, 5, 6): v = Dc(l.R(11, 99)) / 10
        t = v * k; f = '' if mt(u) else f'{fact(u)}. '
        if t % 1: return
        A = am(v, u); x = f'{n(t)} ÷ {n(k)}'
        tl = [tcv(u), dict(k='pvslide', n=n(t), op='÷', by=k) if mt(u) else ex(x), fm(g(t), [f'÷ {n(k)}'], '?') if v == int(v) else ex(x)]
        return GM('Small unit to big unit', f'{f}Convert {{b:{n(t)} {u[3]}}} to {{o:{u[1]}}}.', [st('Fact', 'Know the fact:', f'1 {u[0]}', f'{n(k)} {u[3]}', tall([(f'{n(k)} {u[3]}', BL), (f'= 1 {u[0]}', OR, 1)], 30, 54, 50)), st('Divide', 'We need <b>fewer</b> big units, so divide.', x, n(v), tall([(x, '#111'), (f'= {n(v)}', '#111', 1)], 30, 54, 50))], A, [f'{x} = ?', n(v), f'{n(t)} {u[3]} = {A}.'], tl,
                 (f'{n(k)} {u[3]} make 1 {u[0]}. / I divide.', f'{x} = [{n(v)}]. / {n(t)} {u[3]} = [{A}].'), ([f'Write “{fact(u)}” on a card.', f'Make groups of {n(k)}.', 'Count the groups.'], [f'Write {n(t)} {u[3]}.', f'Write {x}.', 'Work it out. Write the unit.']), [tall([(fact(u), OR), (f'{n(t)} {u[3]} = ? {u[1]}', BL)], 25, 50, 50), tall([(fact(u), OR), (f'{n(t)} {u[3]} = {A}', BL, 1)], 25, 50, 50)],
                 (f'Do not multiply. {cap(u[1])} are bigger than {u[3]}, so we need fewer of them.' if not mt(u) else f'Do not multiply. {u[0]} is a bigger unit, so we need fewer of them.'), f'“{n(k)} {u[3]} make 1 {u[0]}. {n(t)} divided by {n(k)} is {n(v)}.”', unit=f'{n(t)} {u[3]} =', pre='')
    return mk
def ccmp(l, us):
    """us = [(unit, the word)]"""
    def mk(i):
        u, w = us[i % len(us)]; k = u[4]; v = l.R(2, 7) if i < 3 else l.R(4, 13); r = v * k; o = r + l.r.choice([-1, 1]) * l.R(1, max(3, k // 2 + 1))
        if u == TON: o = r + l.r.choice([-1, 1]) * 100 * l.R(1, 10)
        if o < 1: return
        a, b, c = am(v, u), f'{n(o)} {u[3]}', f'{n(r)} {u[3]}'; A = a if r > o else b; F = f'{fact(u)}. '; hi, lo = max(r, o), min(r, o)
        return S(name='Which is ' + w + '?' if w != 'more' else 'Which is more?', T=f'{F}Which is {w}: {{b:{a}}} or {{o:{b}}}?', how=[f'Change the unit: {n(v)} × {n(k)} = [[{n(r)}]]', f'Compare: [[{n(hi)}]] is greater than {n(lo)}', f'Answer: [[{A}]] is {w}'], a=A, sum=[f'{n(v)} × {n(k)} = ?', n(r), f'{a} = {c}. {A} is {w}.'], tools=[tcv(u), bmul(v, k), ex(f'{n(v)} × {n(k)}')],
                 say=(f'I change {u[1]} to {u[3]} first. / Then I compare.', f'{a} = [{c}]. / [{A}] is {w}.'), cv=([f'Write “{fact(u)}” on a card.', f'Change {a} to {u[3]}.', 'Put the greater number on top.'], [f'Write {a} = {c}.', f'Write {b} under it.', 'Circle the greater number.']), figs=[tall([(a, BL), (b, OR)], 30, 52, 50), tall([(f'{a} = {c}', BL) + ((1,) if A == a else ()), (b, OR) + ((1,) if A == b else ())], 26, 52, 50)],
                 cards=[('Change the unit', f'{fact(u)}, so multiply. {n(v)} × {n(k)} = {{b:{n(r)}}}.', tall([(a, BL), (f'= {c}', BL, 1)], 28, 54, 50)), ('Compare', f'{{y:{n(hi)}}} is greater than {n(lo)}.', tall([(c, BL) + ((1,) if r > o else ()), (b, OR) + ((1,) if o > r else ())], 28, 54, 50)), ('Answer', f'{{y:{A}}} is {w}. {{g:✓}}', tall([(A, '#111', 1), (f'is {w}', GR)], 28, 54, 48))], bad=f'Do not compare {v} and {n(o)}. The units are <b>not</b> the same.', sy=f'“{a} is {c}. {A} is {w}.”')
    return mk

# stories with customary units: change, then add or subtract
CL = [('Ali jumps {a}. Sara jumps {b}. How many inches do they jump in all?', FT, '+', 0), ('A rope is {a} long. Ali cuts off {b}. How many feet of rope are left?', YD, M, 1), ('A ribbon is {a} long. Noor cuts off {b}. How many inches of ribbon are left?', FT, M, 1), ('A garden path is {a} long. Workers add {b} more. How long is it now in feet?', YD, '+', 1), ('A shelf is {a} long. A box is {b} long. Find the difference in inches.', FT, M, 1), ('A wall is {a} long. A shelf covers {b}. How many feet of wall are left?', YD, M, 1), ('A plant is {a} tall. It grows {b}. How tall is it now in inches?', FT, '+', 1), ('A kite string is {a} long. Huda adds {b}. How long is it now in feet?', YD, '+', 1), ('A table is {a} long. A mat covers {b}. How many inches of table are left?', FT, M, 1)]
def cstory(l, S_):
    def mk(i):
        q, u, op, sm = S_[i]; k = u[4]; v = l.R(3, 9); b = l.R(3, 9) if sm else l.R(3, 7)
        if not sm and v == b: return
        A1 = v * k; B1 = b if sm else b * k; r = ev(op, A1, B1); a = f'{r} {u[3]}'; F = f'{fact(u)}. '; x = f'{A1} {op} {B1}'; T = F + q.replace('{a}', '{b:' + am(v, u) + '}').replace('{b}', '{o:' + am(b, u, not sm) + '}')
        s1 = st('Change the unit', f'{fact(u)}.', f'{v} × {k}', A1); s2 = st('Work it out', 'Now the units are the same.', x, r)
        ss = [s1, s2]; hw = None
        if not sm: ss[0] = ('Change the unit', f'{fact(u)}. {v} × {k} = {{b:{A1}}} and {b} × {k} = {{o:{B1}}}.', '', '', tall([(f'{am(v, u)} = {A1} {u[3]}', BL), (f'{am(b, u)} = {B1} {u[3]}', OR)], 25, 52, 50)); hw = [f'Change the unit: {v} × {k} = [[{A1}]], {b} × {k} = [[{B1}]]', f'Work it out: {x} = [[{r}]]', f'Write the unit: [[{a}]]']
        return GM('Solve a story', T, ss, a, [(f'{v} × {k} {op} {b}' if sm else f'({v} {op} {b}) × {k}') + ' = ?', str(r), f'The answer is {a}.'], [ex(f'{v} × {k} {op} {b}' if sm else f'({v} {op} {b}) × {k}'), bar1(op, A1, B1), col(op, A1, B1)], (f'I change {u[1]} to {u[3]} first. / Then I {VERB[op].lower()}.', f'{v} × {k} = [{A1}]. / {x} = [{r}].'),
                 ([f'Write “{fact(u)}” on a card.', f'Change {am(v, u)} to {u[3]}.', f'{VERB[op]} the 2 numbers.'], ['Draw a bar for each length.', f'Write the {u[3]} in each bar.', f'{VERB[op]}.']), [two_bar(A1, B1, r, q='w') if op == '+' else two_bar(B1, r, A1, q='b'), two_bar(A1, B1, r) if op == '+' else two_bar(B1, r, A1)], f'Do not {VERB[op].lower()} {v} and {b} first. The units are <b>not</b> the same.' if sm else f'Do not stop at {v + b} feet. The question asks for inches.', f'“{am(v, u)} is {A1} {u[3]}. {x} = {r}.”', unit=f'The question asks for {u[3]}:', how=hw)
    return mk


# ------------------------------------------------------------------ calculate with metric measures
CS = [('A bag has {a} of rice. {W} uses {b}. How much rice is left in {s}?', KG), ('A pitcher has {a} of water. {W} drinks {b}. How much water is left in {s}?', LML), ('A rope is {a} long. {W} cuts off {b}. How long is the rope now in {s}?', MC), ('A bag has {a} of flour. {W} uses {b}. How much flour is left in {s}?', KG), ('A path is {a} long. {W} walks {b}. How much of the path is left in {s}?', KM), ('A bottle has {a} of juice. {W} pours out {b}. How much juice is left in {s}?', LML), ('A box has {a} of dates. {W} eats {b}. How many {s} of dates are left?', KG), ('A ribbon is {a} long. {W} uses {b}. How long is the ribbon now in {s}?', MC)]
def csub(l):
    def mk(i):
        q, u = CS[i]; k = u[4]; v = l.R(2, 6) if i in (0, 1, 2, 3) else Dc(l.R(3, 12)) / 2; b = l.R(3, 19) * (50 if k == 1000 else 5); A1 = int(v * k); r = A1 - b; W = l.r.choice([w for w in WHO if w != 'Omar']); a = f'{n(r)} {u[2]}'
        if r < b / 4 or (i == 6 and b > 200): return
        x = f'{n(A1)} {M} {b}'; T = q.replace('{a}', '{b:' + am(v, u) + '}').replace('{b}', f'{{r:{b} {u[2]}}}').replace('{W}', W).replace('{s}', u[2])
        return GM('Change, then subtract', T, [st('Change the unit', f'{fact(u)}.', f'{n(v)} × {n(k)}', n(A1), tall([(am(v, u), BL), (f'= {n(A1)} {u[2]}', BL, 1)], 30, 54, 50)), st('Subtract', 'Now the units are the same.', x, n(r), two_bar(b, r, A1, q='b'))], a, [f'{x} = ?', n(r), f'The answer is {a}.'], [bsub(A1, b), col(M, A1, b), ex(f'{n(v)} × {n(k)} {M} {b}')], (f'I change {u[0]} to {u[2]} first. / Then I subtract.', f'{am(v, u)} = [{n(A1)} {u[2]}]. / {x} = [{n(r)}].'),
                 ([f'Write {am(v, u)} on a card.', f'Change it to {n(A1)} {u[2]}.', f'Take away {b} {u[2]}.'], [f'Draw a bar for {n(A1)} {u[2]}.', f'Cut off {b} {u[2]}.', 'Find the part that is left.']), [two_bar(b, r, A1, q='b'), two_bar(b, r, A1)], f'Do not write {n(v)} {M} {b}. {u[0]} and {u[2]} are <b>not</b> the same unit.', f'“{am(v, u)} is {n(A1)} {u[2]}. {x} = {n(r)}.”', unit='Write the answer with its unit:')
    return mk
CM_ = [('A bag of apples has a mass of {b}. A box holds {a} bags. Find the mass of the apples in {s}.', KG, 50), ('A cup holds {b}. {W} fills {a} cups. How much water is there in {s}?', LML, 50), ('1 ribbon is {b} long. {W} joins {a} ribbons. How long is it in {s}?', MC, 5), ('A book has a mass of {b}. Find the mass of {a} books in {s}.', KG, 50), ('A lap is {b} long. {W} runs {a} laps. How far is it in {s}?', KM, 50), ('A juice can holds {b}. A pack has {a} cans. How much juice is there in {s}?', LML, 10), ('A step is {b} long. {W} takes {a} steps. How far is it in {s}?', MC, 5), ('A box has a mass of {b}. Find the mass of {a} boxes in {s}.', KG, 50)]
def cmul(l):
    def mk(i):
        q, u, e = CM_[i]; k = u[4]; b = l.R(4, 16) * e if i != 6 else l.r.choice([45, 50, 55, 60, 65]); c = l.R(3, 13); t = b * c; r = Dc(t) / k; W = l.r.choice([w for w in WHO if w != 'Omar']); a = am(r, u)
        if i == 5: b = l.r.choice([250, 330]); t = b * c; r = Dc(t) / k; a = am(r, u)
        if t < k or b % 100 == 0 or i == 0 and (r % 1 == 0): return
        x = f'{c} × {b}'; T = q.replace('{a}', '{o:' + str(c) + '}').replace('{b}', f'{{b:{b} {u[2]}}}').replace('{W}', W).replace('{s}', u[0])
        return GM('Multiply, then change', T, [st('Multiply', f'There are {c} of {b} {u[2]}.', x, n(t), equal_bar(c, b, t, q='w') if c <= 6 else tall([(x, '#111'), (f'= {n(t)} {u[2]}', BL, 1)], 30, 54, 50)), st('Change the unit', f'{fact(u)}, so divide.', f'{n(t)} ÷ {n(k)}', n(r))], a, [f'{x} ÷ {n(k)} = ?', n(r), f'The answer is {a}.'], [ex(f'{c} × {b} ÷ {k}'), dict(k='pvslide', n=n(t), op='÷', by=k), col('×', b, c)], (f'I multiply first. / Then I change {u[2]} to {u[0]}.', f'{x} = [{n(t)}]. / {n(t)} {u[2]} = [{a}].'),
                 ([f'Write {b} {u[2]} on {c} cards.' if c <= 6 else f'Write {b} {u[2]} on a card.', f'Find the total in {u[2]}.', f'Change it to {u[0]}.'], [f'Draw a bar with {c} equal parts.', f'Write {b} in each part.', f'Find the total. Change it to {u[0]}.']), [equal_bar(c, b, t, q='w'), equal_bar(c, b, t) if c <= 6 else tall([(f'{x} = {n(t)} {u[2]}', BL), (f'= {a}', '#111', 1)], 26, 50, 50)], f'{n(t)} is in {u[2]}, not {u[0]}. Read the unit in the question.', f'“{x} = {n(t)}. {n(t)} {u[2]} is {a}.”', unit='Write the answer with its unit:')
    return mk
def cshare(l):
    Q = [('{W} shares {a} of water equally into {c} cups. How many {s} are in 1 cup?', LML), ('{W} cuts {a} of ribbon into {c} equal pieces. How long is each piece in {s}?', MC), ('{c} equal boxes have a mass of {a} in all. Find the mass of 1 box in {s}.', KG), ('{W} pours {a} of juice equally into {c} glasses. How many {s} are in 1 glass?', LML), ('{W} puts {a} of rice equally in {c} bags. How many {s} are in 1 bag?', KG), ('{c} equal fences are {a} long in all. How long is each fence in {s}?', MC), ('{W} walks {a} in {c} days. It is the same each day. Find how many {s} {W} walks in 1 day.', KM), ('{W} shares {a} of flour equally into {c} bowls. How many {s} are in 1 bowl?', KG)]
    def mk(i):
        q, u = Q[i]; k = u[4]; c = l.R(3, 11); v = l.R(1, 7) if i < 4 else Dc(l.R(3, 12)) / 2; t = int(v * k); W = l.r.choice([w for w in WHO if w != 'Omar'])
        if t % c or v == c or c == 10 or i == 5 and t // c < 60 or t // c % (10 if k == 1000 else 5) or not (k // 20 < t // c < (900 if i in (4, 6) else 500)): return
        r = t // c; a = f'{r} {u[2]}'; x = f'{n(t)} ÷ {c}'; T = q.replace('{a}', '{b:' + am(v, u) + '}').replace('{c}', '{o:' + str(c) + '}').replace('{W}', W).replace('{s}', u[2])
        return GM('Change, then divide', T, [st('Change the unit', f'{fact(u)}.', f'{n(v)} × {n(k)}', n(t), tall([(am(v, u), BL), (f'= {n(t)} {u[2]}', BL, 1)], 30, 54, 50)), st('Divide', f'Make {c} equal parts.', x, r, equal_bar(c, r, t, q='e'))], a, [f'{x} = ?', str(r), f'The answer is {a}.'], [bdiv(t, c), ex(f'{n(v)} × {n(k)} ÷ {c}'), fm(t, [f'÷ {c}'], '?')], (f'I change {u[0]} to {u[2]} first. / Then I divide.', f'{am(v, u)} = [{n(t)} {u[2]}]. / {x} = [{r}].'),
                 ([f'Write {am(v, u)} on a card.', f'Change it to {n(t)} {u[2]}.', f'Share it into {c} equal parts.'], [f'Draw a bar for {n(t)} {u[2]}.', f'Cut it into {c} equal parts.', 'Find 1 part.']), [equal_bar(c, r, t, q='e'), equal_bar(c, r, t)], f'Change to {u[2]} first. {n(v)} ÷ {c} is in {u[0]}, not {u[2]}.', f'“{am(v, u)} is {n(t)} {u[2]}. {x} = {r}.”', unit='Write the answer with its unit:')
    return mk

# ------------------------------------------------------------------ the best metric unit
OBJ = dict(len=[('a pencil', 15, 'cm'), ('an ant', 5, 'mm'), ('a classroom', 9, 'm'), ('a long highway', 200, 'km'), ('a spoon', 16, 'cm'), ('a grain of rice', 6, 'mm'), ('a bus', 12, 'm'), ('a river', 300, 'km')],
           mass=[('an apple', 150, 'g'), ('a child', 35, 'kg'), ('an egg', 60, 'g'), ('a big truck', 10, 't'), ('a cat', 4, 'kg'), ('a pen', 10, 'g')], cap=[('a glass', 250, 'mL'), ('a bucket', 10, 'L'), ('a spoon', 5, 'mL'), ('a bathtub', 150, 'L')])
SIZE = dict(mm='tiny', cm='small', m='big', km='very long', g='light', kg='heavy', t='very heavy', mL='a small amount', L='a big amount')
UF = dict(mm=CMM, cm=MC, m=MC, km=KM, g=KG, kg=KG, t=TKG, mL=LML, L=LML)
KD = dict(len=('length', ['mm', 'cm', 'm', 'km'], 'long'), mass=('mass', ['g', 'kg', 't'], ''), cap=('capacity', ['mL', 'L'], ''))
def utab(U, hi=None): return ''.join((hl(16, 18 + j * 30 - 4, 188, 27) if u == hi else '') + tx(34, 34 + j * 30, u, 20, BL, 'start') + tx(94, 34 + j * 30, SIZE[u], 18, '#111', 'start') for j, u in enumerate(U))
def bu(l, order):
    def mk(i):
        kd, j = order[i]; o, v, u = OBJ[kd][j]; w, U, lo = KD[kd]; F = UF[u]; say = f'{cap(o)} is about {v} {u}{" long" if lo else ""}.' if kd != 'cap' else f'{cap(o)} holds about {v} {u}.'
        return S(name=f'The best unit: {w}' if kd == 'len' else 'The best unit: mass and capacity', T=f'Find the best unit for the {{b:{w} of {o}}}: {join(U).replace(" and ", " or ")}.', how=[f'Find the units: [[{", ".join(U)}]]', f'Think of the size: {o} ' + ('is' if kd != 'cap' else 'holds') + f' [[{SIZE[u]}]]', f'Choose: [[{u}]]'], a=u, sum=[f'1 × {n(F[4])} = ?', n(F[4]), f'{fact(F)}. {say} The best unit is {u}.'], tools=[rtab(f'× {F[4]}', 1), fm(1, [f'× {n(F[4])}'], '?')],
                 say=(f'I think of {o}. / Is it {" or ".join(SIZE[x] for x in U[:2])}?' if kd != 'cap' else f'I think of {o}. / Does it hold a small amount or a big amount?', f'The best unit is [{u}]. / {say.replace(f"{v} {u}", f"{v} [{u}]")}'), cv=(['Find a real one, or a picture of it.', 'Hold a ruler, a 1 kg bag or a 1 L bottle next to it.', 'Choose the unit.'], [f'Draw {o}.', 'Write the units from small to big.', 'Circle the best one.']), figs=[utab(U), utab(U, u)],
                 cards=[('Find the units', f'{", ".join(U)} measure {{b:{w}}}.', utab(U)), ('Think of the size', f'{cap(o)} is {{o:{SIZE[u]}}}.', tall([(cap(o), '#111'), (SIZE[u], OR, 1)], 30, 54, 50)), ('Choose', f'{say.replace(f"{v} {u}", "{y:" + f"{v} {u}" + "}")} That is true. {{g:✓}}', utab(U, u))], bad=('kg measures <b>mass</b>, not length.' if kd == 'len' else 'mL and L measure <b>capacity</b>, not mass.'), sy=f'“{say} The best unit is {u}.”')
    return mk
EST = [('mass', 'an orange', 200, 'g', 'kg'), ('cap', 'a juice box', 200, 'mL', 'L'), ('len', 'a book', 25, 'cm', 'm'), ('len', 'a soccer field', 100, 'm', 'km'), ('mass', 'a bag of rice', 5, 'kg', 'g'), ('cap', 'a fish tank', 60, 'L', 'mL'), ('len', 'a finger', 7, 'cm', 'm'), ('mass', 'a chair', 6, 'kg', 't')]
def be(l):
    def mk(i):
        kd, o, v, u, bad = EST[i]; w = KD[kd][0]; big = max((u, bad), key=lambda x: KD[kd][1].index(x)); sml = u if big == bad else bad; F = {('kg', 'g'): KG, ('L', 'mL'): LML, ('m', 'cm'): MC, ('km', 'm'): KM, ('t', 'kg'): TKG}[(big, sml)]; two_ = [f'{v} {u}', f'{v} {bad}']; two_ = two_[::-1] if i % 2 else two_; A = f'{v} {u}'; much = {'len': ('long', 'short'), 'mass': ('heavy', 'light'), 'cap': ('much', 'little')}[kd][0 if bad == big else 1]
        return S(name='The best estimate', T=f'Find the best estimate for the {{b:{w} of {o}}}: {two_[0]} or {two_[1]}.', how=[f'Look at the units: 1 {big} = [[{n(F[4])}]] {sml}', f'Think of the size: {v} {bad} is too [[{much}]]', f'Choose: [[{A}]]'], a=A, sum=[f'1 × {n(F[4])} = ?', n(F[4]), f'{fact(F)}. {v} {bad} is too {much}. The best estimate is {A}.'], tools=[rtab(f'× {F[4]}', 1), fm(1, [f'× {n(F[4])}'], '?')], say=(f'I think of {o}. / {v} {bad} is too {much}.', f'The best estimate is [{A}].'),
                 cv=(['Find a real one, or a picture of it.', f'Show 1 {u} with your hands or a real thing.', 'Choose the true size.'], [f'Draw {o}.', f'Write {two_[0]} and {two_[1]}.', 'Cross out the one that is not true.']), figs=[tall([(two_[0], BL), (two_[1], OR)], 32, 54, 50), tall([(f'{v} {bad}: too {much}', RE), (f'{A}: yes', GR, 1)], 26, 54, 50)],
                 cards=[('Look at the units', f'1 {big} is {n(F[4])} {sml}. {big} is much {{o:bigger}}.', tall([(f'1 {big}', BL), (f'= {n(F[4])} {sml}', OR)], 30, 54, 50)), ('Think of the size', f'{v} {bad} is too {much} for {o}.', tall([(cap(o), '#111'), (f'{v} {bad} ✗', RE)], 28, 54, 50)), ('Choose', f'{cap(o)}: about {{y:{A}}}. {{g:✓}}', tall([(cap(o), '#111'), (A, '#111', 1)], 30, 54, 50))], bad='Do not look at the number only. Look at the <b>unit</b>.', sy=f'“{v} {bad} is too {much}. The best estimate is {A}.”')
    return mk

# ------------------------------------------------------------------ miles and kilometers: 5 miles ≈ 8 km
def mk_(l, back):
    def mk(i):
        c = [4, 3, 6, 2, 5, 8, 12, 20, 40, 80][i] if i < 3 else l.R(3, 13) if i < 6 else l.R(2, 9) * 10; a, b = (8, 5) if back else (5, 8); U, V = ('km', 'miles') if back else ('miles', 'km'); s, r = a * c, b * c; A = f'{r} {V}'
        return GM('Kilometers to miles' if back else 'Miles to kilometers', f'5 miles ≈ 8 km. Convert {{b:{s} {U}}} to {{o:{V}}}.', [st(f'Groups of {a}', f'{a} {U} is 1 group.', f'{s} ÷ {a}', c, tall([(f'{s} {U}', BL), (f'{c} groups of {a}', '#111', 1)], 28, 54, 50)), st(f'Change to {V}', f'Each group is {b} {V}.', f'{c} × {b}', r, dl(c, 5, 8, c if back else None, None if back else c, 'miles', 'km'))], A, [f'{s} ÷ {a} × {b} = ?', str(r), f'{s} {U} ≈ {A}.'], [dict(k='doublenumberline', top={'from': 0, 'to': 5 * c, 'step': 5, 'label': 'miles'}, bottom={'from': 0, 'to': 8 * c, 'step': 8, 'label': 'km'}, pairs=[[5, 8], ['?', s] if back else [s, '?']], answers=[r]), ex(f'{s} ÷ {a} × {b}'), bmul(c, b)] if c <= 12 else [ex(f'{s} ÷ {a} × {b}'), bmul(c, b) if c <= 12 else fm(s, [f'÷ {a}', f'× {b}'], '?'), col('×', c, b)],
                 (f'5 miles is about 8 km. / I find how many groups of {a}.', f'{s} ÷ {a} = [{c}]. / {c} × {b} = [{r}].'), ([f'Put {a} {U} in each group.', 'Count the groups.', f'Change each group to {b} {V}.'], ['Draw 2 lines: miles and km.', 'Count on in 5s and in 8s.', 'Stop at the same place on both lines.']), [dl(min(c, 6), 5, 8, None, None, 'miles', 'km') if c > 6 else dl(c, 5, 8, c if back else None, None if back else c, 'miles', 'km'), tall([(f'{s} ÷ {a} = {c}', BL), (f'{c} × {b} = {A}', '#111', 1)], 27, 54, 50)],
                 f'Do not add 3. We <b>multiply</b> both by the same number.', f'“{s} {U} is {c} groups of {a}. {c} times {b} is {r}.”', unit=f'{s} {U} ≈')
    return mk
def mk_c(l):
    def mk(i):
        c = [4, 2, 6, 5, 9, 10, 12, 8][i]; m, k = 5 * c, 8 * c; o = k + l.r.choice([-1, 1]) * l.R(1, 8); mi = k > o; A = f'{m} miles' if mi else f'{o} km'
        return S(name='Which is farther?', T=f'5 miles ≈ 8 km. Which is farther: {{b:{m} miles}} or {{o:{o} km}}?', how=[f'Groups of 5: {m} ÷ 5 = [[{c}]]', f'Change to km: {c} × 8 = [[{k}]]', f'Compare: [[{A}]] is farther'], a=A, sum=[f'{m} ÷ 5 × 8 = ?', str(k), f'{m} miles ≈ {k} km. {A} is farther.'], tools=[ex(f'{m} ÷ 5 × 8'), fm(m, ['÷ 5', '× 8'], '?')], say=('I change miles to km first. / Then I compare.', f'{m} miles is about [{k} km]. / [{A}] is farther.'), cv=(['Make groups of 5 miles.', 'Change each group to 8 km.', 'Compare the 2 km numbers.'], ['Draw 2 lines: miles and km.', f'Find {m} miles on the top line.', f'Compare {k} km with {o} km.']),
                 figs=[tall([(f'{m} miles', BL), (f'{o} km', OR)], 30, 54, 50), tall([(f'{m} miles ≈ {k} km', BL) + ((1,) if mi else ()), (f'{o} km', OR) + (() if mi else (1,))], 26, 54, 50)], cards=[('Groups of 5', f'{m} ÷ 5 = {{b:{c}}}. There are {c} groups.', tall([(f'{m} miles', BL), (f'{c} groups of 5', '#111', 1)], 28, 54, 50)), ('Change to km', f'{c} × 8 = {{b:{k}}}. {m} miles ≈ {k} km.', dl(min(c, 6), 5, 8, None, None, 'miles', 'km')), ('Compare', f'{max(k, o)} is greater than {min(k, o)}. {{y:{A}}} is farther. {{g:✓}}', tall([(f'{k} km', BL) + ((1,) if mi else ()), (f'{o} km', OR) + (() if mi else (1,))], 30, 54, 50))], bad=f'Do not compare {m} and {o}. A mile is <b>longer</b> than a kilometer.', sy=f'“{m} miles is about {k} km. {A} is farther.”')
    return mk

# ------------------------------------------------------------------ area and perimeter, volume
def rec(w, h, W, H, mid='', c=LB):
    s = min(150 / w, 74 / h); a, b = w * s, h * s; x, y = 112 - a / 2 + 8, 12 + (74 - b) / 2; return f'<rect x="{x:.1f}" y="{y:.1f}" width="{a:.1f}" height="{b:.1f}" fill="{c}" stroke="#222" stroke-width="2"/>' + tx(round(x + a / 2, 1), round(y + b + 22, 1), W, 17, OR) + tx(round(x - 6, 1), round(y + b / 2 + 6, 1), H, 17, OR, 'end') + (tx(round(x + a / 2, 1), round(y + b / 2 + 7, 1), mid, 16) if mid else '')
def lsh(w, h, a, b, u, split=False, mid=''):
    s = min(136 / w, 82 / h); X, Y = 46, 26; p = lambda x, y: f'{X + x * s:.1f} {Y + y * s:.1f}'
    return f'<path d="M{p(0, 0)}L{p(w - a, 0)}L{p(w - a, b)}L{p(w, b)}L{p(w, h)}L{p(0, h)}z" fill="{LB}" stroke="#222" stroke-width="2"/><path d="M{p(w - a, 0)}L{p(w, 0)}L{p(w, b)}" fill="none" stroke="{RE}" stroke-width="2" stroke-dasharray="5 4"/>' + tx(round(X + w * s / 2, 1), round(Y + h * s + 18, 1), f'{w} {u}', 16, OR) + tx(X - 5, round(Y + h * s / 2 + 5, 1), f'{h} {u}', 15, OR, 'end') + tx(round(X + (w - a / 2) * s, 1), Y - 7, f'{a} {u}', 15, RE) + tx(round(X + w * s + 4, 1), round(Y + b * s / 2 + 5, 1), f'{b} {u}', 15, RE, 'start')
def apB(l):
    def mk(i):
        a, b = l.R(4, 13), l.R(2, 10); u = ['cm', 'cm', 'm', 'cm', 'm', 'cm', 'm', 'cm'][i]
        if i in (4,): b = a
        if a < b or a == b and i != 4: return
        A, Pm = a * b, 2 * (a + b); an = f'{A} square {u} and {Pm} {u}'; T = f'A rectangle is {{b:{a} {u} long}} and {{o:{b} {u} wide}}. Find the area and the perimeter.' if a != b else f'A square has sides of {{b:{a} {u}}}. Find the area and the perimeter.'
        way = f'{a} + {b} + {a} + {b}'
        z = GM('Area and perimeter', T, [st('Area', 'Area is the space inside. Multiply.', f'{a} × {b}', f'{A} square {u}', rec(a, b, f'{a} {u}', f'{b} {u}', 'inside')), st('Perimeter', 'Perimeter is the way around. Add the 4 sides.', way, f'{Pm} {u}', rec(a, b, f'{a} {u}', f'{b} {u}', c='#fff')), st('Write both', f'Area: {{y:{A} square {u}}}. Perimeter: {{y:{Pm} {u}}}.', '', an, tall([(f'{A} square {u}', BL, 1), (f'{Pm} {u}', OR, 1)], 27, 54, 50))], an, [f'{a} × {b} = ?', str(A), f'Area = {A} square {u}. Perimeter = {Pm} {u}.'], [dict(k='areamodel', a=a, b=b, split='place') if a > 10 else dict(k='array', rows=b, cols=a), bmul(b, a), ex(f'{a} × {b}')],
                 ('Area is inside, so I multiply. / Perimeter is around, so I add the sides.', f'The area is [{A} square {u}]. / The perimeter is [{Pm} {u}].'), ([f'Make {b} rows of {a} square tiles.', 'Count the tiles inside. This is the area.', 'Walk your finger around. This is the perimeter.'], ['Draw the rectangle. Write the 2 sides.', 'Multiply for the area.', 'Add the 4 sides for the perimeter.']), [rec(a, b, f'{a} {u}', f'{b} {u}'), tall([(f'Area = {A} square {u}', BL, 1), (f'Perimeter = {Pm} {u}', OR, 1)], 23, 50, 50)], f'The perimeter is <b>not</b> {a + b} {u}. A rectangle has 4 sides.', f'“The area is {A} square {u}. The perimeter is {Pm} {u}.”', key=('r', a, b))
        z.how = [f'Area: {a} × {b} = [[{A}]]', f'Perimeter: {way} = [[{Pm}]]', f'Write both: [[{an}]]']; return z
    return mk
def apW(l):
    def mk(i):
        a, b = l.R(5, 13), l.R(3, 12); u = ['cm', 'cm', 'm'][i % 3]; per = i % 2 == 0
        if a <= b: return
        A, Pm = a * b, 2 * (a + b); T = f'A rectangle has an {{b:area of {A} square {u}}}. It is {{o:{a} {u} long}}. {{y:Find the ' + ('perimeter' if per else 'width') + '.}'
        s1 = st('Find the width', 'Area is length × width. Go back: divide.', f'{A} ÷ {a}', b, rec(a, b, f'{a} {u}', '?', str(A)))
        if per: ss, an, sm, tl = [s1, st('Use the width', 'There are 2 of each side.', f'2 × ({a} + {b})', Pm, rec(a, b, f'{a} {u}', f'{b} {u}'))], f'{Pm} {u}', [f'2 × ({a} + {b}) = ?', str(Pm), f'The width is {b} {u}. The perimeter is {Pm} {u}.'], [ex(f'2 × ({a} + {b})'), badd(a, b, a, b), bmul(2, a + b)]
        else: ss, an, sm, tl = [s1, st('Use the width', 'Check:', f'{a} × {b}', A)], f'{b} {u}', [f'{A} ÷ {a} = ?', str(b), f'The width is {b} {u}.'], [bdiv(A, a), ex(f'{A} ÷ {a}'), fm(A, [f'÷ {a}'], '?')]
        return GM('Start from the area', T, ss, an, sm, tl, ('I know the area and 1 side. / I divide to find the other side.', f'{A} ÷ {a} = [{b}].' + (f' / The perimeter is [{Pm} {u}].' if per else '')), ([f'Take {A} square tiles.', f'Make rows of {a}. Count the rows.', 'Write the width.'], ['Draw a rectangle. Write the area inside.', f'Write {a} {u} on the long side.', 'Divide to find the width.']), [rec(a, b, f'{a} {u}', '?', str(A)), rec(a, b, f'{a} {u}', f'{b} {u}', str(A))], f'{A} is the area. Do <b>not</b> use it as a side.', f'“{A} divided by {a} is {b}. The width is {b} {u}.”', unit='Write the answer with its unit:', key=('r', a, b))
    return mk
def apL(l):
    def mk(i):
        w, h, a, b = l.R(6, 13), l.R(4, 10), l.R(2, 6), l.R(2, 5); u = ['cm', 'm', 'cm', 'm', 'cm', 'm', 'cm', 'm'][i]
        if w <= h or w - a < 2 or h - b < 2 or w == 2 * a and h == 2 * b: return
        A, B = w * h, a * b; r = A - B; an = f'{r} square {u}'; q = f'A rectangle is {{b:{w} {u} by {h} {u}}}. A {{r:{a} {u} by {b} {u}}} piece is cut from a corner. {{y:Find the area that is left.}}'
        z = GM('Cut out a corner', q, [st('Whole rectangle', 'Think of the corner as full.', f'{w} × {h}', A, lsh(w, h, a, b, u)), st('The cut piece', 'Find the area of the piece.', f'{a} × {b}', B, rec(a, b, f'{a} {u}', f'{b} {u}', c='#FFCDD2')), st('Subtract', 'Take the piece away.', f'{A} {M} {B}', an)], an, [f'{w} × {h} {M} {a} × {b} = ?', str(r), f'The area is {an}.'], [ex(f'{w} × {h} {M} {a} × {b}'), bsub(A, B), col(M, A, B)], ('I find the whole rectangle. / Then I take away the cut piece.', f'{w} × {h} = [{A}]. {a} × {b} = [{B}]. / {A} {M} {B} = [{r}].'), ([f'Draw the rectangle on square paper.', f'Cut off a {a} by {b} corner.', 'Count the squares that are left.'], ['Draw the whole rectangle.', 'Draw the cut piece. Shade it.', 'Subtract the 2 areas.']), [lsh(w, h, a, b, u), tall([(f'{w} × {h} = {A}', BL), (f'{a} × {b} = {B}', RE), (f'{A} {M} {B} = {r}', '#111', 1)], 25, 34, 40)], f'Do <b>not</b> add {B}. The piece is gone, so subtract.', f'“The whole is {A}. The piece is {B}. {A} minus {B} is {r}.”')
        return z
    return mk
def pr3(x, y, w, h, d, c, t):
    """a box: front w × h, going back d"""
    z = d * .5; return f'<path d="M{x} {y}l{z} {-z}h{w}l{-z} {z}z" fill="#fff" stroke="#222" stroke-width="1.6"/><path d="M{x + w} {y}l{z} {-z}v{h}l{-z} {z}z" fill="#ddd" stroke="#222" stroke-width="1.6"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="#222" stroke-width="1.6"/>' + tx(x + w / 2, y + h / 2 + 7, t, 19)
PAB = lambda A, B: pr3(12, 40, 74, 44, 28, LB, 'A') + pr3(124, 52, 64, 32, 28, LO, 'B') + tx(52, 112, A, 14.5, BL) + tx(164, 112, B, 14.5, OR)
PST = lambda A, B: pr3(42, 72, 120, 34, 32, LB, 'A') + pr3(58, 34, 56, 34, 20, LO, 'B') + tx(180, 34, B, 14.5, OR) + tx(110, 126, A, 14.5, BL)
def vol(l, mode):
    def mk(i):
        a, b, c = l.R(3, 8), l.R(2, 6), l.R(2, 6); d, e, f = l.R(2, 7), l.R(2, 6), l.R(1, 5); u = ['cm', 'cm', 'm', 'cm', 'm', 'cm', 'cm', 'm'][i]
        if mode == 'st' and i == 1: u = 'm'
        if (a, b, c) == (d, e, f): return
        A, B = a * b * c, d * e * f; X, Y = f'{a} × {b} × {c}', f'{d} × {e} × {f}'
        if mode == 'st':
            if d > a or e > b or d * e == a * b: return
            H = c + f; q = f'A is {{b:{a} {u} by {b} {u} by {c} {u} tall}}. B is on top: {{o:{d} {u} by {e} {u}}}. The solid is {H} {u} tall. Find the volume.'; r = A + B
            ss = [st('Height of B', 'Take away the height of A.', f'{H} {M} {c}', f, PST(f'A: {c} {u} tall', '')), st('Volumes', f'A: {X} = {{b:{A}}}. B:', Y, B, tall([(f'A: {X} = {A}', BL), (f'B: {Y} = {B}', OR)], 22, 52, 50)), st('Add', '', f'{A} + {B}', f'{r} cubic {u}')]; hw = [f'Height of B: {H} {M} {c} = [[{f}]] {u}', f'Volumes: A = [[{A}]], B = [[{B}]]', f'Add: {A} + {B} = [[{r} cubic {u}]]']; nm = 'One box on top'; F0 = PST('', '')
        elif mode == 'cut':
            if d >= a or e > b or f > c or B < 4: return
            q = f'A block is {{b:{a} {u} by {b} {u} by {c} {u}}}. A {{r:{d} {u} by {e} {u} by {f} {u}}} piece is cut out. {{y:Find the volume that is left.}}'; r = A - B
            ss = [st('Whole block', 'Multiply the 3 sides.', X, A, pr3(50, 48, 100, 50, 40, LB, str(A))), st('The cut piece', 'Multiply its 3 sides.', Y, B, pr3(76, 60, 50, 34, 24, '#FFCDD2', str(B))), st('Subtract', 'The piece is gone.', f'{A} {M} {B}', f'{r} cubic {u}')]; hw = None; nm = 'Cut a piece out'; F0 = pr3(12, 40, 84, 46, 30, LB, 'block') + pr3(140, 54, 50, 32, 20, '#FFCDD2', 'cut') 
        else:
            q = f'A solid has 2 prisms. Prism A is {{b:{a} {u} by {b} {u} by {c} {u}}}. Prism B is {{o:{d} {u} by {e} {u} by {f} {u}}}. {{y:Find the total volume.}}'; r = A + B
            ss = [st('Volume of A', 'Multiply the 3 sides.', X, A, pr3(50, 48, 100, 50, 40, LB, 'A')), st('Volume of B', 'Multiply the 3 sides.', Y, B, pr3(66, 60, 70, 40, 30, LO, 'B')), st('Add', '', f'{A} + {B}', f'{r} cubic {u}')]; hw = None; nm = 'Add 2 prisms'; F0 = PAB(X, Y)
        an = f'{r} cubic {u}'; op = M if mode == 'cut' else '+'
        s = GM(nm, q, ss, an, [f'{X} {op} {Y} = ?', str(r), f'The volume is {an}.'], [ex(f'{X} {op} {Y}'), bar1(op, A, B), col(op, A, B)], ('I find each volume. / Then I ' + ('subtract.' if op == M else 'add.'), f'{X} = [{A}]. {Y} = [{B}]. / {A} {op} {B} = [{r}].'), (['Build the 2 prisms with cubes.' if op == '+' else 'Build the block with cubes.', 'Put them together.' if op == '+' else 'Take the piece out.', 'Count the cubes.'], ['Draw each prism. Write its 3 sides.', 'Find each volume.', 'Subtract.' if op == M else 'Add the volumes.']), [F0, tall([(f'{X} = {A}', BL), (f'{Y} = {B}', RE if op == M else OR), (f'{A} {op} {B} = {r}', '#111', 1)], 24, 34, 40)],
              {'st': f'{H if mode == "st" else ""} {u} is the height of the <b>whole</b> solid, not of B.', 'cut': 'Do <b>not</b> add. The piece is gone, so subtract.', 'ab': f'Do not add the sides. Volume is length <b>×</b> width <b>×</b> height.'}[mode], f'“{X} is {A}. {Y} is {B}. The volume is {r} cubic {u}.”')
        if hw: s.how = hw
        return s
    return mk

# ------------------------------------------------------------------ recipes and proportion
RC = [('Hummus', 'chickpeas', 'people', 50, 2), ('Pancakes', 'flour', 'people', 50, 2), ('Rice', 'rice', 'people', 80, 2), ('Soup', 'lentils', 'people', 60, 2), ('Bread', 'flour', 'people', 100, 2), ('Pasta', 'pasta', 'people', 90, 2), ('Salad', 'tomatoes', 'people', 75, 2), ('Oat cookies', 'oats', 'people', 40, 2)]
def rcp(l, down):
    def mk(i):
        nm, ing, pe, e, _ = RC[(i + 3 * down) % 8]; k = 2 if i == 1 else l.R(2, 6) if i < 5 else l.R(3, 8); p = l.R(2, 6) if not down else l.R(2, 5)
        a, b = (p * k, p) if down else (p, p * k); A, B = e * a, e * b; op = '÷' if down else '×'; an = f'{n(B)} g'
        if A > 2500 or B > 3000 or max(a, b) > 20: return
        return GM('Make less' if down else 'Make more', f'{nm}: {{b:{a} {pe}}} need {{b:{n(A)} g}} of {ing}. Find how much {{o:{b} {pe}}} need.', [st('People', f'{a} to {b}.', f'{max(a, b)} ÷ {min(a, b)}', k, tall([(f'{a} people', BL), (f'{b} people', OR), (f'{op} {k}', RE)], 24, 36, 40)), st('Food', 'Do the <b>same</b> to the food.', f'{n(A)} {op} {k}', n(B), tall([(f'{n(A)} g', BL), (f'{op} {k}', RE), (f'{n(B)} g', '#111', 1)], 24, 36, 40))], an, [f'{n(A)} {op} {k} = ?', n(B), f'{b} {pe} need {an}.'], [bar1(op, A, k), fm(A, [f'{op} {k}'], '?'), ex(f'{n(A)} {op} {k}') if op == '÷' else col('×', A, k)], (f'{a} people to {b} people is {op} {k}. / I do the same to the food.', f'{n(A)} {op} {k} = [{n(B)}]. / I need [{an}].'),
                 ([f'Put {a} counters for the people.', f'Make it {b} counters. What did you do?', 'Do the same to the food.'], ['Draw a table: people and food.', f'Write {op} {k} next to it.', f'Do {op} {k} to both.']), [tall([(f'{a} people: {n(A)} g', BL), (f'{b} people: ? g', OR)], 25, 52, 50), tall([(f'{a} people: {n(A)} g', BL), (f'{op} {k}', RE), (f'{b} people: {n(B)} g', OR, 1)], 24, 34, 42)], f'Do not {"subtract" if down else "add"} {abs(b - a)}. We <b>{"divide" if down else "multiply"}</b> both by {k}.', f'“{a} to {b} is {op} {k}. {n(A)} {op} {k} is {n(B)}.”', unit='Write the unit:')
    return mk
MX = [('cakes', 'sugar', 'g', 50, 4, 'make'), ('cookies', 'butter', 'g', 40, 6, 'make'), ('waffles', 'flour', 'g', 100, 8, 'make'), ('muffins', 'oats', 'g', 60, 6, 'make'), ('pancakes', 'milk', 'mL', 150, 5, 'make'), ('bread rolls', 'flour', 'g', 200, 10, 'make'), ('pizzas', 'cheese', 'g', 250, 2, 'make'), ('small cakes', 'sugar', 'g', 80, 12, 'make')]
def rmx(l):
    def mk(i):
        fo, ing, u, e, c, _ = MX[i]; k = l.R(3, 5) if i < 3 else l.R(3, 8); T = e * k; r = c * k; W = l.r.choice([w for w in WHO if w != 'Omar']); an = f'{r} {fo}'
        return GM('How many can we make?', f'{{b:{c} {fo}}} use {{b:{e} {u}}} of {ing}. {W} has {{o:{n(T)} {u}}} of {ing}. How many {fo} can {W} make?', [st('Groups', f'How many {e} {u} in {n(T)} {u}?', f'{n(T)} ÷ {e}', k, equal_bar(k, e, T)), st('Multiply', f'Each group makes {c} {fo}.', f'{k} × {c}', r, equal_bar(k, c, r, q='w'))], an, [f'{n(T)} ÷ {e} × {c} = ?', str(r), f'{W} can make {an}.'], [ex(f'{n(T)} ÷ {e} × {c}'), bmul(k, c), fm(T, [f'÷ {e}', f'× {c}'], '?')], (f'I find how many groups of {e} {u}. / Each group makes {c}.', f'{n(T)} ÷ {e} = [{k}]. / {k} × {c} = [{r}].'), ([f'Write {e} {u} on {k} cards.', f'Put {c} counters on each card.', 'Count all the counters.'], [f'Draw a bar for {n(T)} {u}.', f'Cut it into parts of {e} {u}.', f'Write {c} in each part. Find the total.']), [equal_bar(k, e, T), equal_bar(k, c, r)], f'The answer is <b>not</b> {k}. {k} is the number of groups.', f'“{n(T)} divided by {e} is {k}. {k} times {c} is {r}.”', unit='Write what we made:')
    return mk
PS = [('notebooks', 'cost', 'QR', (3, 9)), ('pens', 'cost', 'QR', (2, 7)), ('tickets', 'cost', 'QR', (10, 26)), ('juices', 'cost', 'QR', (3, 8)), ('books', 'cost', 'QR', (12, 31)), ('kites', 'cost', 'QR', (8, 20)), ('caps', 'cost', 'QR', (9, 25)), ('balls', 'cost', 'QR', (11, 30))]
def Q(v): return f'QR {n(v)}'
def ppk(l):
    def mk(i):
        o, _, _, (x, y) = PS[i]; e = l.R(x, y); a = 1 if i in (1,) else l.R(2, 6); k = l.R(2, 6) if i < 4 else l.R(3, 9); b = a * k; A, B = a * e, b * e; one = o[:-1]
        if B > 600 or b > 30: return
        w = A + b - a
        return GM('Multiply both', f'{{b:{a} {o if a > 1 else one}}} {"cost" if a > 1 else "costs"} {{b:{Q(A)}}}. Find the cost of {{o:{b} {o}}}.', [st(f'From {a} to {b}', 'Find what we multiply by.', f'{b} ÷ {a}', k, tall([(f'{a} {o if a > 1 else one}', BL), (f'× {k}', RE), (f'{b} {o}', OR)], 24, 36, 40)), st('Cost', f'Multiply the cost by {k} too.', f'{A} × {k}', B, tall([(Q(A), BL), (f'× {k}', RE), (Q(B), '#111', 1)], 24, 36, 40))], Q(B), [f'{A} × {k} = ?', n(B), f'{b} {o} cost {Q(B)}.'], [bmul(k, A), col('×', A, k), fm(A, [f'× {k}'], '?')], (f'{a} to {b} is × {k}. / I do the same to the cost.', f'{A} × {k} = [{B}]. / The cost is [{Q(B)}].'),
                 ([f'Make {k} groups of {a}.', f'Put {Q(A)} on each group.', 'Find the total.'], [f'Draw 2 lines: {o} and QR.', f'Write × {k} on both.', 'Find the cost.']), [tall([(f'{a}: {Q(A)}', BL), (f'{b}: ?', OR)], 30, 52, 50), tall([(f'{a}: {Q(A)}', BL), (f'× {k}', RE), (f'{b}: {Q(B)}', OR, 1)], 25, 34, 42)], f'Do not add {b - a}. We <b>multiply</b> both by {k}.', f'“{a} to {b} is times {k}. {A} times {k} is {B}.”', unit='The cost is in QR:',
                 pre=f'{a} {o if a > 1 else one} {"cost" if a > 1 else "costs"} {Q(A)}. ', claim=lambda z: f'the cost of {b} {o} = {z}', note=f'the cost = {Q(B)}', v=Q(B), w=Q(w) if w != B else None, why=f'added {b - a}, not × {k}', fix='Multiply both.')
    return mk
def pp1(l):
    def mk(i):
        o, _, _, (x, y) = PS[(i + 3) % 8]; e = l.R(x, y); a, b = l.R(2, 9), l.R(2, 11); one = o[:-1]
        if b == a or b % a == 0 or b == 1: return
        A, B = a * e, b * e
        return GM('Find 1 first', f'{{b:{a} {o}}} cost {{b:{Q(A)}}}. Find the cost of {{o:{b} {o}}}.', [st('Cost of 1', f'Share {Q(A)} between {a}.', f'{A} ÷ {a}', e, equal_bar(a, e, A, q='e')), st(f'Cost of {b}', f'1 {one} costs QR {e}.', f'{e} × {b}', B, equal_bar(b, e, B, q='w') if b <= 6 else None)], Q(B), [f'{A} ÷ {a} × {b} = ?', n(B), f'{b} {o} cost {Q(B)}.'], [ex(f'{A} ÷ {a} × {b}'), bmul(b, e) if b <= 12 else col('×', e, b), fm(A, [f'÷ {a}', f'× {b}'], '?')], ('I find the cost of 1 first. / Then I multiply.', f'{A} ÷ {a} = [{e}]. / {e} × {b} = [{B}].'), ([f'Share {Q(A)} into {a} equal parts.', f'Take the cost of 1 {one}.', f'Make {b} of them.'], [f'Draw a bar with {a} parts for {Q(A)}.', 'Find 1 part.', f'Draw {b} parts. Find the total.']), [equal_bar(a, e, A, q='e'), tall([(f'1: QR {e}', BL), (f'{b}: {Q(B)}', OR, 1)], 30, 52, 50)], f'{Q(e)} is the cost of <b>1</b>. The question asks about {b}.', f'“1 {one} costs {e} riyals. {b} {o} cost {B} riyals.”', unit='The cost is in QR:')
    return mk

# ------------------------------------------------------------------ ratio
RP = [('pens', 'pencils'), ('boys', 'girls'), ('juice', 'water'), ('cows', 'sheep'), ('cats', 'birds'), ('red beads', 'blue beads'), ('apples', 'oranges'), ('cars', 'buses'), ('chairs', 'desks')]
RP = [x for x in RP if x[0] != 'juice']
def rb(a, b, A, B, t=None, y=26):
    """a ratio bar: a parts over b parts; t = what is in each box"""
    c = min(26, 150 / max(a, b)); o = ''
    for k, w, col, tc, yy in ((a, A, LB, BL, y), (b, B, LO, OR, y + 48)):
        o += tx(8, yy - 5, w, 14, tc, 'start') + ''.join(rect(8 + j * c, c, yy, 24, col, '' if t is None else str(t), tc, min(15, c / max(1, len(str(t))) * 1.5)) for j in range(k))
    return o
def rat(l, mode):
    def mk(i):
        X, Y = RP[(i + {'one': 0, 'all': 3, 'dif': 5}[mode]) % 8]; a, b = l.R(1, 7), l.R(2, 8); p = l.R(2, 6) if i < 3 else l.R(3, 11)
        if a == b or gcd(a, b) > 1 or max(a, b) > 7: return
        qy = l.r.random() < .5 if i else True; RT = f'The ratio is {a} : {b} for {X} : {Y}.'
        if mode == 'one':
            k, kk, o, oo = (a, X, b, Y) if qy else (b, Y, a, X); t = k * p; r = o * p; an = f'{r} {oo}'
            if k == 1 and i != 3: return
            T = f'{{b:{RT}}} There are {{o:{t} {kk}}}. How many {oo} are there?'; s1 = st('Find 1 part', f'{k} parts are {t}.' if k > 1 else f'1 part is {t}.', f'{t} ÷ {k}', p, rb(a, b, X, Y, '?')); e = f'{t} ÷ {k} × {o}'; nm = 'Find the other amount'; bad = f'Do not add {t - k}. We <b>multiply</b> both parts by {p}.'
        elif mode == 'all':
            t = (a + b) * p; o, oo = (b, Y) if qy else (a, X); r = o * p; an = f'{r} {oo}'; T = f'{{b:{RT}}} There are {{o:{t} in all}}. How many {oo} are there?'; e = f'{t} ÷ ({a} + {b}) × {o}'; s0 = st('Parts in all', f'{cap(X)} have {a} and {Y} have {b}.', f'{a} + {b}', a + b, rb(a, b, X, Y)); s1 = st('Find 1 part', f'{a + b} parts are {t}.', f'{t} ÷ {a + b}', p, rb(a, b, X, Y, p)); nm = 'We know the total'; bad = f'Do not divide by {o}. {t} is for <b>all</b> {a + b} parts.'
        else:
            if abs(a - b) < 2 and i: return
            d = abs(a - b); t = d * p; hi, lo = (X, Y) if a > b else (Y, X); o, oo = (b, Y) if qy else (a, X); r = o * p; an = f'{r} {oo}'; T = f'{{b:{RT}}} There are {{o:{t} more}} {hi} than {lo}. How many {oo} are there?'; e = f'{t} ÷ ({max(a, b)} {M} {min(a, b)}) × {o}'; s0 = st('Extra parts', f'{cap(hi)} have {d} more part{"s" if d > 1 else ""}.', f'{max(a, b)} {M} {min(a, b)}', d, rb(a, b, X, Y)); s1 = st('Find 1 part', f'{d} part{"s are" if d > 1 else " is"} {t}.', f'{t} ÷ {d}', p, rb(a, b, X, Y, p)); nm = 'We know how many more'; bad = f'{t} is <b>not</b> all the {hi}. It is only the extra parts.'
        s2 = st(f'Find {o} parts' if o > 1 else 'Find the answer', f'{cap(oo)} have {o} part{"s" if o > 1 else ""}.', f'{p} × {o}', r, rb(a, b, X, Y, p)); sm = {'one': 'I find 1 part first.', 'all': f'There are {a + b} parts in all.', 'dif': 'I find the extra parts first.'}[mode]
        if mode != 'one': s2 = ('Multiply', f'{cap(oo)} have {o} part{"s" if o > 1 else ""}.') + s2[2:4] + (tall([(f'{p} × {o} = {r}', '#111'), (an, '#111', 1)], 27, 54, 50),)
        s = GM(nm, T, [s1, s2] if mode == 'one' else [s0, s1, s2], an, [f'{e} = ?', str(r), f'There are {an}.'], [ex(e), bmul(o, p) if o > 1 else bdiv(t, (k if mode == 'one' else a + b if mode == 'all' else d)), fm(p, [f'× {o}'], '?')], (f'{sm} / Then I multiply.', f'1 part is [{p}]. / {p} × {o} = [{r}].'), ([f'Make {a} blue parts and {b} orange parts with cubes.', 'Put the same number in each part.', f'Count the {oo}.'], [f'Draw {a} boxes for {X}. Draw {b} boxes for {Y}.', f'Find 1 box. Write {p} in each box.', f'Count the {oo}.']), [rb(a, b, X, Y), rb(a, b, X, Y, p)], bad, f'“1 part is {p}. {p} times {o} is {r}.”', unit='Write what you found:' if mode == 'one' else None)
        if mode != 'one': s.how[2] = f'Multiply: {p} × {o} = [[{an}]]'
        return s
    return mk
CO = [('red', 'blue'), ('green', 'yellow'), ('blue', 'green'), ('purple', 'red'), ('orange', 'blue'), ('yellow', 'purple'), ('green', 'red'), ('black', 'white')]
HX = dict(red='#E57373', blue='#64B5F6', green='#81C784', yellow='#FFEB3B', purple='#BA68C8', orange='#FFB74D', black='#424242', white='#FFFFFF')
def cts(a, b, A, B, y=34):
    r = lambda k: min(11, 98 / k); return tx(8, y - 18, f'{a} {A}', 15, '#111', 'start') + ''.join(dot(18 + j * 2 * r(a), y, '', HX[A], r(a) - 1) for j in range(a)) + tx(8, y + 34, f'{b} {B}', 15, '#111', 'start') + ''.join(dot(18 + j * 2 * r(b), y + 52, '', HX[B], r(b) - 1) for j in range(b))
def rsym(l, back=False):
    def mk(i):
        A, B = CO[i]; a, b = l.R(2, 10), l.R(2, 10); sw = i % 2 == 0 and i > 0
        if a == b: return
        x, y, X, Y = (b, a, B, A) if sw else (a, b, A, B); an = f'{x} : {y}'
        return S(name='Write a ratio', T=f'There are {{b:{a} {A}}} and {{o:{b} {B}}} counters. {{y:Write the ratio {X} : {Y}.}}', how=[f'First word: {X}, [[{x}]]', f'Second word: {Y}, [[{y}]]', f'Write the ratio: [[{an}]]'], a=an, sum=[f'{x} + {y} = ?', str(x + y), f'There are {x + y} counters. {X} : {Y} = {an}.'], tools=[dict(k='barmodel', mode='partwhole', whole='?', parts=[x, y], answer=x + y), dict(k='partwhole', whole='?', parts=[x, y], answer=x + y)], say=(f'The first word is {X}. / I write its number first.', f'{cap(X)} to {Y} is [{x} to {y}].'),
                 cv=([f'Put out {a} {A} counters and {b} {B} counters.', f'Point to {X} first.', f'Say “{x} to {y}”.'], [f'Draw {a} dots and {b} dots.', f'Write {X} : {Y}.', 'Write the numbers in the same order.']), figs=[cts(a, b, A, B), tall([(f'{X} : {Y}', BL), (an, '#111', 1)], 30, 52, 52)], pre=f'There are {a} {A} and {b} {B} counters. ', claim=lambda z: f'{X} to {Y} = {z}', v=f'{x}:{y}', w=f'{y}:{x}', why='wrote the numbers in the wrong order', fix='Read the words in order.',
                 cards=[('First word', f'{{b:{cap(X)}}} is first. There are {{b:{x}}}.', cts(a, b, A, B, 44)), ('Second word', f'{{o:{cap(Y)}}} is second. There are {{o:{y}}}.', tall([(X + ' : ' + Y, '#111'), (f'{x} and {y}', BL)], 30, 54, 50)), ('Write the ratio', f'Write {{y:{an}}} with the : sign. Say “{x} to {y}”. {{g:✓}}', tall([(f'{X} : {Y}', BL), (an, '#111', 1)], 32, 54, 52))], bad=f'{y} : {x} is <b>not</b> the same. The order must match the words.', sy=f'“{cap(X)} to {Y} is {x} to {y}.”')
    return mk
def req(l):
    def mk(i):
        a, b, k = l.R(1, 8), l.R(1, 8), l.R(2, 5) if i < 3 else l.R(2, 10); f = i % 2 == 0
        if a == b or gcd(a, b) > 1: return
        P_, Q_ = a * k, b * k; g_, r, e = (P_, Q_, f'{b} × {k}') if f else (Q_, P_, f'{a} × {k}'); s, o = (a, b) if f else (b, a); E = f'{a} : {b} = ' + (f'{P_} : ___' if f else f'___ : {Q_}')
        return GM('Equal ratios', f'Find the missing number. {{b:{E}}}', [st('Find the ×', 'Look at the side with 2 numbers.', f'{g_} ÷ {s}', k, tall([(f'{s} × ? = {g_}', '#111'), (f'× {k}', RE, 1)], 30, 54, 50)), st('Other side', f'Do the same: multiply by {k} too.', e, r), st('Write the ratio', '', f'{a} : {b}', f'{P_} : {Q_}', tall([(f'{a} : {b}', BL), (f'× {k}', RE), (f'{P_} : {Q_}', '#111', 1)], 27, 36, 42))], str(r), [f'{e} = ?', str(r), f'{a} : {b} = {P_} : {Q_}.'], [bmul(k, o) if o > 1 else fm(o, [f'× {k}'], '?'), ex(e)], (f'{s} × {k} = {g_}. / I do the same to the other number.', f'{e} = [{r}].'),
                 ([f'Make {a} blue cubes and {b} orange cubes.', f'Make {k} of these groups.', 'Count each color.'], [f'Write {a} : {b}.', f'Draw × {k} on both sides.', 'Write the new ratio.']), [tall([(f'{a} : {b}', BL), (E.split(' = ')[1].replace('___', '?'), OR)], 32, 52, 52), tall([(f'{a} : {b}', BL), (f'× {k}', RE), (f'{P_} : {Q_}', '#111', 1)], 27, 34, 42)], f'Do not add. {a} : {b} grows when we <b>multiply</b> both numbers.', f'“{s} times {k} is {g_}. So {o} times {k} is {r}.”')
    return mk
CB = [('red', 'yellow', 'beads'), ('purple', 'green', 'bears'), ('blue', 'red', 'cubes'), ('green', 'blue', 'pens'), ('yellow', 'orange', 'balloons'), ('red', 'green', 'apples'), ('blue', 'yellow', 'cups'), ('orange', 'green', 'counters')]
def grps(k, a, A, b=0, B='', h=124):
    """k equal groups, a dots of 1 color in each, and b dots of the other color under them"""
    w = 212 / k; o = ''; m = min(3, max(a, b, 1)); r = min(7.5, (w - 12) / m / 2 - .6); y0 = 14
    for j in range(k):
        o += f'<rect x="{4 + j * w + 2:.1f}" y="4" width="{w - 4:.1f}" height="{h - 8}" rx="10" fill="#fff" stroke="{BL}" stroke-width="2.2"/>'
        for q, c, yy in ((a, A, 18), (b, B, 18 + (h - 8) / 2)):
            for i in range(q): t = min(3, q - i // 3 * 3); o += dot(4 + (j + .5) * w + (i % 3 - (t - 1) / 2) * (2 * r + 1.5), yy + i // 3 * (2 * r + 2), '', HX[c], r)
    return o
def fsim(l):
    def mk(i):
        A, B, th = CB[i]; k = l.R(2, 6) if i < 4 else l.R(3, 8); a, b = l.R(1, 6), l.R(1, 6)
        if a == b or gcd(a, b) > 1 or max(a, b) * k > 30: return
        P_, Q_ = a * k, b * k; an = f'{a} {A}, {b} {B}'
        z = GM('The simplest sentence', f'There are {{b:{P_} {A}}} and {{o:{Q_} {B}}} {th}. Make it simple: for every ___ {A}, there are ___ {B}.', [st('Make equal groups', f'{k} goes into {P_} and {Q_}. Make {k} groups.', f'{P_} ÷ {k}', a, grps(k, a, A)), st('Do the same', f'Share the {B} ones too.', f'{Q_} ÷ {k}', b, grps(k, a, A, b, B)), st('Write the sentence', f'For every {{b:{a} {A}}}, there {"are" if b > 1 else "is"} {{o:{b} {B}}}.', '', an, tall([('For every', '#111'), (f'{a} {A},', BL), (f'{b} {B}', OR)], 24, 36, 40))], an, [f'{P_} ÷ {k} = ?', str(a), f'{P_} ÷ {k} = {a} and {Q_} ÷ {k} = {b}. For every {an}.'], [bdiv(P_, k), fm(P_, [f'÷ {k}'], '?'), ex(f'{P_} ÷ {k}')], (f'I make {k} equal groups. / I look at 1 group.', f'For every [{a}] {A}, there {"are" if b > 1 else "is"} [{b}] {B}.'),
                 ([f'Put out {P_} {A} counters and {Q_} {B} counters.', f'Share them into {k} equal groups.', 'Look at 1 group.'], ['Draw the 2 rows of dots.', f'Ring {k} equal groups.', 'Write what is in 1 group.']), [tall([(f'{P_} {A}', BL), (f'{Q_} {B}', OR)], 30, 52, 50), tall([(f'{P_} : {Q_}', '#111'), (f'÷ {k}', RE), (f'{a} : {b}', '#111', 1)], 27, 34, 42)], f'Divide <b>both</b> numbers by {k}, not only 1 of them.', f'“For every {a} {A}, there {"are" if b > 1 else "is"} {b} {B}.”')
        z.how = [f'Make equal groups: {P_} ÷ {k} = [[{a}]]', f'Do the same: {Q_} ÷ {k} = [[{b}]]', f'Write the sentence: [[{an}]]']; z.pic = grps(k, a, A, h=92) if i == 1 else None; return z
    return mk
def fev(l, big):
    def mk(i):
        A, B, th = CB[(i + 3) % 8]; a = l.R(2, 6) if big else 1; b = l.R(2, 9); k = l.R(3, 6) if i < 3 else l.R(4, 13); dn = i % 2 == 0
        if a == b or gcd(a, b) > 1: return
        kn, kc, o, oc, s = (b * k, B, a, A, b) if dn else (a * k, A, b, B, a); r = o * k; an = f'{r} {oc}'; th1 = th[:-1]
        one = f'{{b:For every {a} {A} {th if a > 1 else th1}, there are {b} {B} {th}.}}'; e = f'{kn} ÷ {s} × {o}' if big else f'{kn} ÷ {s}' if dn else f'{kn} × {o}'
        g1 = st('Groups', f'Each group has {s} {kc}.', f'{kn} ÷ {s}', k, tall([(f'{kn} {kc}', BL if kc == A else OR), (f'{k} groups', '#111', 1)], 28, 54, 50)); g2 = st('Multiply', f'Each group has {o} {oc}.', f'{k} × {o}', r)
        if not big and not dn: g1 = st('Groups', f'Each group has 1 {kc}.', f'{kn} ÷ 1', k, g1[4])
        return GM('Groups of more than 1' if big else 'For every 1', f'{one} There are {{o:{kn} {kc}}} {th}. How many {oc} {th} are there?', [g1, g2], an, [f'{e} = ?', str(r), f'There are {an} {th}.'], [ex(e), bmul(k, o) if k <= 12 else fm(k, [f'× {o}'], '?'), fm(kn, [f'÷ {s}', f'× {o}'] if big else [f'÷ {s}'] if dn else [f'× {o}'], '?')], (f'I find how many groups. / Then I count the {oc} {th}.', f'There are [{k}] groups. / {k} × {o} = [{r}].'),
                 ([f'Make 1 group: {a} {A} and {b} {B}.', f'Make groups until you have {kn} {kc}.', f'Count the {oc} ones.'], [f'Draw 1 group: {a} {A} and {b} {B}.', f'Draw more groups. Stop at {kn} {kc}.', f'Count the {oc} ones.']), [tall([(f'1 group: {a} {A}, {b} {B}', '#111'), (f'{kn} {kc}, ? {oc}', OR)], 23, 52, 50), tall([(f'{k} groups', '#111'), (f'{a * k} {A}, {b * k} {B}', OR, 1)], 25, 52, 50)], f'Do not write {kn} {M} {abs(a - b)}. Think of <b>groups</b>, not the difference.' if kn > abs(a - b) else 'Think of <b>groups</b>.', f'“There are {k} groups. {k} times {o} is {r}.”', unit='Write what you found:')
    return mk

# ------------------------------------------------------------------ the mean
def bars(v, m=None):
    """a bar for each number; m = the mean, a line across"""
    h = 74 / max(max(v), 1); w = min(34, 170 / len(v)); o = ''
    for j, x in enumerate(v): X = 18 + j * (190 / len(v)); o += f'<rect x="{X:.1f}" y="{96 - x * h:.1f}" width="{w:.1f}" height="{x * h:.1f}" fill="{LB}" stroke="#222" stroke-width="1.5"/>' + tx(round(X + w / 2, 1), 114, n(x), 15)
    return o + (f'<path d="M10 {96 - m * h:.1f}H212" stroke="{RE}" stroke-width="2.6" stroke-dasharray="6 4"/>' if m else '')
def mean(l, story=False):
    ST = [('{W} saves {L} in {k} weeks. Find the mean for 1 week.', 'QR ', '', (2, 20)), ('{k} glasses hold {L} of juice. Find the mean.', '', ' mL', 50), ('{W} reads {L} in {k} days. Find the mean for 1 day.', '', ' pages', (4, 30)), ('{k} boxes have a mass of {L}. Find the mean.', '', ' kg', (2, 16)), ('A team scores {L} in {k} games. Find the mean for 1 game.', '', ' goals', (0, 8)), ('{k} plants are {L} tall. Find the mean.', '', ' cm', (10, 40)), ('It is {L} on {k} days. Find the mean.', '', ' °C', (20, 42)), ('{W} walks {L} in {k} days. Find the mean for 1 day.', '', ' km', (2, 12))]
    def mk(i):
        k = [3, 3, 4, 4, 5, 4, 5, 4][i]
        if story: q, p, u, rg = ST[i]
        else: q, p, u, rg = 'Find the mean of {L}.', '', '', ((2, 12) if i < 3 else (5, 30))
        v = [50 * l.R(2, 9) for _ in range(k)] if rg == 50 else [l.R(*rg) for _ in range(k)]; t = sum(v)
        if t % k or len(set(v)) < k or min(v) < 1: return
        m = t // k; an = f'{p}{n(m)}{u}'; W = l.r.choice([w for w in WHO if w != 'Omar']); x = ' + '.join(map(str, v))
        if m in v and i < 3: return
        T = q.replace('{L}', '{b:' + join([f'{p}{y}' for y in v]) + u + '}').replace('{k}', str(k)).replace('{W}', W)
        z = GM('Find the mean in a story' if story else 'Find the mean', T, [st('Total', 'Add all the numbers.', x, t, bars(v)), st('Share equally', f'There are {k} numbers. Divide by {k}.', f'{n(t)} ÷ {k}', n(m), bars(v, m)), st('Write the mean', f'The mean is {{y:{an}}}.', '', an, equal_bar(k, m, t))], an, [f'({x}) ÷ {k} = ?', n(m), f'The mean is {an}.'], [ex(f'({x}) ÷ {k}'), bdiv(t, k), fm(t, [f'÷ {k}'], '?')], ('I find the total. / I share it equally.', f'The total is [{n(t)}]. / {n(t)} ÷ {k} = [{n(m)}].'), (['Make a tower of cubes for each number.' if max(v) < 20 else 'Write each number on a card.', 'Put them all together.', f'Share them into {k} equal parts.'], ['Draw a bar for each number.', 'Find the total.', f'Share it into {k} equal bars.']), [bars(v), bars(v, m)], f'Do not stop at {n(t)}. {n(t)} is the <b>total</b>, not the mean.', f'“The total is {n(t)}. {n(t)} divided by {k} is {n(m)}.”')
        z.how[-1] = f'Write the mean: [[{an}]]'; return z
    return mk
def mback(l):
    def mk(i):
        k = [3, 4, 3, 5, 4, 4, 5, 4][i]; m = l.R(5, 13) if i < 3 else l.R(8, 21); t = m * k
        if i in (3, 5):
            return GM('Go back from the mean', f'The {{b:mean of {k} numbers is {m}}}. {{y:Find the total.}}', [st('Multiply', '', f'{m} × {k}', t), st('Check', '', f'{t} ÷ {k}', m)], str(t), [f'{m} × {k} = ?', str(t), f'The total is {t}.'], [bmul(k, m), ex(f'{m} × {k}'), fm(m, [f'× {k}'], '?')], (f'The mean is {m}. / There are {k} equal shares.', f'{m} × {k} = [{t}].'),
                     ([f'Make {k} equal groups of {m}.', 'Put them together.', 'Find the total.'], [f'Draw a bar with {k} equal parts.', f'Write {m} in each part.', 'Find the total.']), [equal_bar(k, m, t, q='w'), equal_bar(k, m, t)], '', '')
        v = [l.R(max(1, m - 7), m + 8) for _ in range(k - 1)]; s = sum(v); r = t - s
        if r < 1 or r > 2 * m or len(set(v + [r])) < k or m in v: return
        x = ' + '.join(map(str, v))
        return GM('Go back from the mean', f'The {{b:mean of {k} numbers is {m}}}. {k - 1} of the numbers are {{o:{join([str(y) for y in v])}}}. {{y:Find the missing number.}}', [st('Total', f'{k} equal shares of {m}.', f'{m} × {k}', t, equal_bar(k, m, t, q='w')), st('Add', 'Add the numbers we know.', x, s, bars(v)), st('Subtract', 'Take away what we know.', f'{t} {M} {s}', r, two_bar(s, r, t, q='b'))], str(r), [f'{m} × {k} {M} ({x}) = ?', str(r), f'The missing number is {r}.'], [ex(f'{m} × {k} {M} ({x})'), bsub(t, s), col(M, t, s)], ('I find the total first. / Then I take away what I know.', f'The total is [{t}]. / {t} {M} {s} = [{r}].'), ([f'Make {k} equal groups of {m}.', f'Take away {join([str(y) for y in v])}.', 'Count what is left.'], [f'Draw a bar with {k} parts of {m}.', 'Find the total.', 'Take away the numbers we know.']), [two_bar(s, r, t, q='b'), two_bar(s, r, t)], f'The missing number is not always {m}. {m} is the <b>mean</b>.', f'“The total is {t}. {t} minus {s} is {r}.”')
    return mk

L1, L2 = [FT, YD, YI, FT, YD, FT, MI], [FT, YD, FT, YI, YD, FT, MY]
WC1, WC2 = [LBO, PC, GQ, TON, QP, LBO, GQ], [GQ, LBO, PC, QP, LBO, TON, GQ]
IM = [FT, LBO, GP, FT, GP, LBO, FT]
D = {
    'g5-area-and-perimeter': lambda l: l.done(l.T3(apB(l), exit=True), l.T3(apW(l), exit=True), l.T3(apL(l))),
    'g5-volume-of-composite-solids': lambda l: l.done(l.T3(vol(l, 'ab'), exit=True), l.T3(vol(l, 'st')), l.T3(vol(l, 'cut'), exit=True)),
    'g5-convert-metric-measures': lambda l: l.done(l.T3(cdown(l, [KG, KM, MC, LML, KM, KG, TKG], True), exit=True), l.T3(cup(l, [MC, KM, KG, CMM, LML, KG, KM], True), exit=True), l.R3(cdown(l, [KM, KG, LML, MC, KM, LML, KG], True))),
    'g5-calculate-with-metric-measures': lambda l: l.done(l.T3(csub(l), exit=True), l.T3(cmul(l), exit=True), l.T3(cshare(l))),
    'g5-metric-measures': lambda l: l.done(l.T3(bu(l, [('len', j) for j in (0, 1, 2, 3, 4, 5, 6)])), l.T3(bu(l, [('mass', 0), ('cap', 1), ('mass', 1), ('cap', 0), ('mass', 3), ('cap', 3), ('mass', 4), ('cap', 2)]), exit=True), l.T3(be(l), exit=True)),
    'g5-imperial-measures': lambda l: l.done(l.T3(cdown(l, IM), exit=True), l.T3(cup(l, IM[1:] + [LBO]), exit=True), l.T3(ccmp(l, [(FT, 'longer'), (LBO, 'heavier'), (GP, 'more'), (FT, 'longer'), (GP, 'more'), (LBO, 'heavier'), (FT, 'longer')]), name='Compare 2 measures')),
    'g5-convert-customary-units-of-length-inches-feet-yards-miles': lambda l: l.done(l.T3(cdown(l, L1), exit=True), l.T3(cup(l, L2), exit=True), l.T3(cstory(l, CL))),
    'g5-convert-customary-units-of-weight-and-capacity': lambda l: l.done(l.T3(cdown(l, WC1), exit=True), l.T3(cup(l, WC2), exit=True), l.T3(ccmp(l, [(LBO, 'heavier'), (GQ, 'more'), (LBO, 'heavier'), (PC, 'more'), (TON, 'heavier'), (QP, 'more'), (LBO, 'heavier')]), name='Compare 2 measures')),
    'g5-miles-and-kilometres': lambda l: l.done(l.T3(mk_(l, False), exit=True), l.T3(mk_(l, True), exit=True), l.T3(mk_c(l))),
    'g5-recipes': lambda l: l.done(l.T3(rcp(l, False), exit=True), l.T3(rcp(l, True), exit=True), l.T3(rmx(l))),
    'g5-proportion-problems': lambda l: l.done(l.T3(ppk(l), exit=True), l.T3(pp1(l), exit=True), l.R3(ppk(l))),
    'g5-ratio-problems': lambda l: l.done(l.T3(rat(l, 'one'), exit=True), l.T3(rat(l, 'all'), exit=True), l.T3(rat(l, 'dif'))),
    'g5-introduction-to-the-ratio-symbol': lambda l: l.done(l.T3(rsym(l), exit=True), l.T3(req(l), exit=True), l.R3(rsym(l))),
    'g5-use-ratio-language': lambda l: l.done(l.T3(fsim(l), exit=True), l.T3(fev(l, False), exit=True), l.T3(fev(l, True))),
    'g5-the-mean': lambda l: l.done(l.T3(mean(l), exit=True), l.T3(mean(l, True)), l.T3(mback(l), exit=True)),
}
def lessons():
    O = run(D)
    for l in O.values():
        for p in [p for t in l['types'] for p in t['finish'] + t['own']] + l['exit']: p['how'][0] = re.sub('^Solve: ', 'Solve it yourself: ', p['how'][0])
    return O


# ------------------------------------------------------------------ the skill pages (skill.py): new problems for each type
def skill_more():
    from gd_mixed import more_
    len_, mass, capa = OBJ['len'], OBJ['mass'], OBJ['cap']; nl, nm_, nc = len(len_), len(mass), len(capa)
    len_ += [('a door', 2, 'm'), ('a ladybug', 7, 'mm'), ('a flight to another country', 900, 'km'), ('a phone', 15, 'cm'), ('a swimming pool', 25, 'm'), ('a shoe', 24, 'cm'), ('a grain of sand', 1, 'mm')]
    mass += [('a watermelon', 6, 'kg'), ('a bus', 12, 't'), ('a tomato', 120, 'g'), ('an elephant', 5, 't')]; capa += [('a teacup', 200, 'mL'), ('a swimming pool', 50000, 'L'), ('a medicine cup', 15, 'mL')]
    a = [prob(bu(None, [('len', nl + j)])(0)) for j in range(7)]; b = [prob(bu(None, [x])(0)) for x in (('mass', nm_), ('cap', nc), ('mass', nm_ + 1), ('cap', nc + 1), ('mass', nm_ + 2), ('cap', nc + 2), ('mass', nm_ + 3))]
    del len_[nl:], mass[nm_:], capa[nc:]
    return {'g5-metric-measures': [a, b, more_(EST, [('len', 'a door', 2, 'm', 'cm'), ('mass', 'a tomato', 120, 'g', 'kg'), ('cap', 'a bucket', 10, 'L', 'mL'), ('len', 'a pencil', 15, 'cm', 'm'), ('mass', 'a dog', 20, 'kg', 'g'), ('cap', 'a spoon', 5, 'mL', 'L'), ('len', 'a drive to the next city', 40, 'km', 'm'), ('mass', 'a big truck', 10, 't', 'kg')], be)]}
