"""Mastery Practice, Grade 5: 13 lessons on numbers to 10,000,000, negative numbers, mental calculation and number patterns. The place value and rounding types come from place.py."""
from decimal import Decimal as Dc
import place as pl_
from place import places, pl, PL, SH
from gd_base import *
from gd_measure import st
from gd_mixed import G

def rn(l, k, zeros=True): return l.R(10 ** (k - 1), 10 ** k)                    # a number with k digits
def lead(v): e = len(str(v)) - 1; return (v + 5 * 10 ** (e - 1)) // 10 ** e * 10 ** e
def stack(a, op, b, r=None):
    """a column sum: the digits under each other"""
    L = [n(a), n(b)] + ([n(r)] if r is not None else []); z = min(30, 176 / max(map(len, L)) / .6); w = z * .6; o = ''
    for j, s in enumerate(L):
        y = 38 + j * (z + 6) + (6 if j == 2 else 0)
        if j == 2: o += hl(200 - w * len(s) - 4, y - z * .9, w * len(s) + 8, z * 1.16)
        o += ''.join(tx(round(200 - w * (len(s) - i) + w / 2, 1), round(y, 1), c, round(z, 1), (BL, OR, '#111')[j]) for i, c in enumerate(s))
    return o + tx(16, round(38 + z + 6, 1), op, 26, '#111') + f'<path d="M22 {38 + z + 14:.1f}H206" stroke="#111" stroke-width="2.4"/>'

# ------------------------------------------------------------------ add and subtract
def cols(l, op):
    def mk(i):
        k = [4, 4, 5, 5, 6, 6, 7, 6][i]; a, b = rn(l, k), rn(l, k if i % 2 == 0 else k - 1 if k > 4 else k)
        if op == M and b > a: a, b = b, a
        if op == '+' and i == 6: b //= 4
        r = ev(op, a, b); A, B = lead(a), lead(b); e = ev(op, A, B); no = sum((a // 10 ** j % 10 + b // 10 ** j % 10 > 9) if op == '+' else (a // 10 ** j % 10 < b // 10 ** j % 10) for j in range(k))
        if not 1 <= no <= 3 or r < 10 ** (k - 2) or abs(e - r) > r * .08 or r > 9999999 or b % 10 == 0 or a % 10 == 0 or i == 0 and e == r: return
        x = f'{n(a)} {op} {n(b)}'; W = VERB[op]
        return G(f'{W} in columns', f'{x} =', [st('Estimate', 'Round each number.', f'{n(A)} {op} {n(B)}', n(e), tall([(f'{n(A)} {op} {n(B)}', '#111'), (f'about {n(e)}', '#111', 1)], 28, 54, 50)), st(f'{W} in columns', 'Start with the ones. ' + ('Carry when you make 10.' if op == '+' else 'Exchange when you need more.'), x, n(r), stack(a, op, b, r)), st('Check', f'{n(r)} is near {n(e)}. It makes sense.', '', 'yes', tall([(n(r), BL), (f'is near {n(e)}', GR)], 28, 54, 48))], n(r), [f'{x} = ?', n(r), f'{x} = {n(r)}.'], [col(op, a, b), bar1(op, a, b), ex(x)], ('I estimate first. / Then I line up the ones.', f'{x} = [{n(r)}]. / It is near [{n(e)}].'),
                 (['Write each digit on a place value mat.', 'Line up the ones.', f'{W} each place. Start with the ones.'], [f'Write {n(a)}.', f'Write {n(b)} under it. Line up the ones.', f'{W} each column.']), [stack(a, op, b), stack(a, op, b, r)], f'Line up the <b>ones</b>, not the first digits.' if len(str(a)) != len(str(b)) else ('Do not forget the 1 you carry.' if op == '+' else 'Do not take the top digit from the bottom digit. Exchange.'), f'“It is about {n(e)}. The answer is {n(r)}.”', q=False)
    def fix(i):
        s = mk(i)
        if s: s.how = [s.how[0], f'{s.cards[1][0]}: [[{s.a}]]', f'Check: is it near {re.search("= .*?([0-9,]+)", s.how[0])[1]}? [[yes]]']
        return s
    return fix
def quick(l):
    def mk(i):
        op = M if i in (2, 4, 5, 7) else '+'; k = [4, 4, 5, 4, 5, 6, 5, 5][i]; d = 1 if i < 4 else l.R(1, 4); R_ = (1 if i < 4 else l.R(1, 4)) * 10 ** k; b = R_ - d; a = l.R(12, 98) * 10 ** (k - 1) if i < 4 else l.R(120, 990) * 10 ** (k - 2)
        if op == M and a <= R_ or a % 10 ** k == 0: return
        m = ev(op, a, R_); r = ev(op, a, b); o2 = M if op == '+' else '+'; x = f'{n(a)} {op} {n(b)}'
        if r > 9999999: return
        return G('The quick way', f'{x} =', [st('Round', f'{n(b)} is only {d} less than {n(R_)}.', f'{n(b)} + {d}', n(R_), tall([(n(b), OR), (f'is near {n(R_)}', '#111', 1)], 28, 54, 50)), st('Work it out', 'Use the round number.', f'{n(a)} {op} {n(R_)}', n(m)), st('Fix it', f'We {"added" if op == "+" else "took away"} {d} too many. ' + (f'Take away {d}.' if op == '+' else f'Add {d} back.'), f'{n(m)} {o2} {d}', n(r))], n(r), [f'{x} = ?', n(r), f'{x} = {n(r)}.'], [ex(f'{n(a)} {op} {n(R_)} {o2} {d}'), col(op, a, b), bar1(op, a, b)], (f'{n(b)} is near {n(R_)}. / I use {n(R_)}, then I fix it.', f'{n(a)} {op} {n(R_)} = [{n(m)}]. / {n(m)} {o2} {d} = [{n(r)}].'),
                 ([f'Write {n(b)} on a card.', f'Change it to {n(R_)}.', f'Fix the answer at the end: {o2} {d}.'], ['Draw a number line.', f'Jump {"on" if op == "+" else "back"} {n(R_)}.', f'Jump {"back" if op == "+" else "on"} {d}.']), [tall([(x, BL), (f'{n(b)} is near {n(R_)}', OR)], 26, 54, 48), tall([(f'{n(a)} {op} {n(R_)} = {n(m)}', BL), (f'{n(m)} {o2} {d} = {n(r)}', '#111', 1)], 24, 54, 48)], f'Do not stop at {n(m)}. Fix it with {o2} {d}.', f'“{n(a)} {"plus" if op == "+" else "minus"} {n(R_)} is {n(m)}. Then {"minus" if op == "+" else "plus"} {d}.”', q=False)
    return mk

# ------------------------------------------------------------------ compare and order
def near(l, i, m):
    """m numbers which are the same up to one place, or have not the same number of digits"""
    k = [6, 6, 6, 7, 7, 7, 7, 7][i]; a = rn(l, k); e = l.R(1, k - 1); s = str(a); out = {a}
    while len(out) < m:
        t = list(s); q = l.R(0, k - 1) if m > 2 else k - 1 - e; t[q] = str(l.R(0 if q else 1, 10)); u = q + 1; r = list(t[u:]); l.r.shuffle(r); out.add(int(''.join(t[:u] + r)))
    if i in (3, 6) or m > 2 and i % 2: out.discard(a); out.add(a // 10)
    L = list(out); l.r.shuffle(L); return L if len(set(len(str(x)) for x in L)) == (2 if i in (3, 6) or m > 2 and i % 2 else 1) else None
def cmpn(l):
    def mk(i):
        L = near(l, i, 2)
        if not L or 0 in [x % 10 for x in L]: return
        a, b = L; A, B = str(a), str(b); g_ = '<' if a < b else '>'; w = 'less' if a < b else 'greater'
        if len(A) != len(B): h1, e = f'Count the digits: {len(A)} and [[{len(B)}]]', None; h2 = f'Compare: {max(len(A), len(B))} digits is [[greater]]'; c = [('Count the digits', f'{n(a)} has {{b:{len(A)}}}. {n(b)} has {{o:{len(B)}}}.', places([(a, 0), (b, 0)], 30, (), [BL, OR], 40)), ('Compare', f'More digits is greater here. {{y:{max(len(A), len(B))}}} is more than {min(len(A), len(B))}.', tall([(f'{len(A)} digits', BL), (f'{len(B)} digits', OR)], 28, 54, 48))]; bad = 'Do not look at the first digit only. <b>Count</b> the digits first.'
        else:
            j = next(j for j in range(len(A)) if A[j] != B[j]); e = len(A) - 1 - j; h1 = f'Start at the left: the [[{pl(e)}]] are different'; h2 = f'Compare the digits: {A[j]} is [[{w}]] than {B[j]}'; c = [('Start at the left', f'Look for the <b>first</b> place that is different: {{y:{pl(e)}}}.', places([(a, 0), (b, 0)], 30, (e,), [BL, OR], 40)), ('Compare the digits', f'{{b:{A[j]}}} is {w} than {{o:{B[j]}}}.', tall([(f'{A[j]} is {w}', BL), (f'than {B[j]}', OR)], 28, 54, 48))]; bad = f'Do not start at the ones. Start at the <b>left</b>.'
        G_ = g_.replace('<', '&lt;').replace('>', '&gt;'); eq = f'{n(a)} {g_} {n(b)}'
        return S(name='Compare 2 numbers', T=f'{n(a)} ___ {n(b)}', how=[h1, h2, f'Write the sign: {n(a)} [[{g_}]] {n(b)}'], a=g_, sum=[f'{n(a)} ___ {n(b)}', g_, f'{eq}.'], tools=[dict(k='compare', a=n(a), b=n(b), answer=g_), dict(k='pvchart', mode='rows', rows=[n(a), n(b)])], say=('I start at the left. / I look for the first different digit.' if e is not None else 'I count the digits first. / More digits is greater here.', f'{n(a)} is [{w}] than {n(b)}.'), cv=(['Make both numbers with place value cards.', 'Put one under the other.', 'Start at the left.'], ['Draw a place value chart with 2 rows.', 'Write both numbers.', 'Circle the first place that is different.' if e is not None else 'Count the digits.']), q=False,
                 figs=[places([(a, 0), (b, 0)], 22, (), [BL, OR], 38), places([(a, 0), (b, 0)], 18, (e,) if e is not None else (), [BL, OR], 34) + tx(110, 122, f'{n(a)} {G_} {n(b)}', 19)], cards=c + [('Write the sign', f'{n(a)} {{y:{G_}}} {n(b)}. {{g:✓}}', tall([(n(a), BL), (G_, RE), (n(b), OR)], 30, 38, 40))], bad=bad, sy=f'“{n(a)} is {w} than {n(b)}.”')
    return mk
def ordn(l, one=False):
    def mk(i):
        L = near(l, i, 3)
        if not L or 0 in [x % 10 for x in L]: return
        up = i % 2 == 0 or not one and i < 5; Z = sorted(L); Q = Z if up else Z[::-1]; an = ', '.join(map(n, Q)); w = ('smallest', 'greatest'); PC = places([(x, 0) for x in L], 14, (), [BL, OR, GR], 26) if i == 1 else None; f, t = w if up else w[::-1]; tl = [dict(k='pvchart', mode='rows', rows=[n(x) for x in L]), dict(k='numberline', **{'from': 0}, to=10 ** len(str(Z[-1])), step=10 ** (len(str(Z[-1])) - 1), marks=Z)]; P0 = places([(x, 0) for x in L], 20, (), [BL, OR, GR], 32)
        d = len(set(len(str(x)) for x in L)) > 1; s1 = 'Count the digits first. Fewer digits is smaller.' if d else 'All have the same number of digits. Start at the left.'
        if one:
            if not d and (j0 := next(j for j in range(9) if len(set(str(x)[j] for x in L)) > 1)) + 1 and [str(x)[j0] for x in L].count(str(Q[0])[j0]) > 1: return
            A = n(Q[0]); j = next((j for j in range(len(str(L[0]))) if len(set(str(x)[j] for x in L)) > 1), 0) if not d else 0
            return S(name='Find the greatest or the smallest', T=f'Which number is the {{y:{f}}}: {n(L[0])}, {n(L[1])} or {n(L[2])}?', pic=PC, how=['Line up the numbers on a chart', f'Cross out: [[{n(Q[2])}]] and [[{n(Q[1])}]]', f'Answer: the {f} is [[{A}]]'], a=A, sum=[f'The {f}: {n(L[0])}, {n(L[1])}, {n(L[2])}', A, f'{A} is the {f}.'], tools=tl, key=('one', tuple(Z)), say=('I count the digits. / Then I start at the left.', f'[{A}] is the {f}.'), cv=(['Write each number on a card.', 'Line up the ones.', f'Cross out the numbers that are not the {f}.'], ['Draw a place value chart with 3 rows.', 'Write the numbers.', f'Circle the {f}.']), figs=[P0, tall([(n(x), '#111') + ((1,) if x == Q[0] else ()) for x in Q], 27, 36, 40)],
                     cards=[('Line up the numbers', s1, places([(x, 0) for x in L], 30, (), [BL, OR, GR], 32)), ('Cross out', f'{n(Q[2])} is not the {f}. {n(Q[1])} is not the {f}.', tall([(n(Q[2]) + ' ✗', RE), (n(Q[1]) + ' ✗', RE)], 28, 54, 48)), ('Answer', f'{{y:{A}}} is the {f}. {{g:✓}}', tall([(A, '#111', 1), (f'the {f}', GR)], 28, 54, 48))], bad='Do not look at the first digit only. Look at the <b>place</b>.', sy=f'“{A} is the {f} number.”')
        if L[2] == Q[0]: return          # the first number of the answer is not the last one in the question
        return S(name='Order 3 numbers', T=f'Write in order from {f} to {t}: {n(L[0])}, {n(L[1])}, {n(L[2])}.', pic=PC, how=['Line up the numbers on a chart', f'Find the {f}: [[{n(Q[0])}]]', f'Write them in order: [[{an}]]'], a=an, sum=[f'In order: {n(L[0])}, {n(L[1])}, {n(L[2])}', an, f'In order: {an}.'], tools=tl, key=('ord', tuple(Z)), say=('I count the digits. / Then I start at the left.', f'The {f} is [{n(Q[0])}]. / The {t} is [{n(Q[2])}].'), cv=(['Write each number on a card.', 'Line up the ones.', 'Move the cards into order.'], ['Draw a place value chart with 3 rows.', 'Write the numbers.', 'Number them 1, 2 and 3.']), figs=[P0, tall([(n(x), c, 1) for x, c in zip(Q, (BL, OR, GR))], 27, 36, 40)],
                 cards=[('Line up the numbers', s1, places([(x, 0) for x in L], 30, (), [BL, OR, GR], 32)), (f'Find the {f}', f'{{y:{n(Q[0])}}} is the {f}.', tall([(n(Q[0]), '#111', 1), (f'the {f}', GR)], 28, 54, 48)), ('Write them in order', f'{n(Q[0])}, then {n(Q[1])}, then {n(Q[2])}. {{g:✓}}', tall([(n(x), c) for x, c in zip(Q, (BL, OR, GR))], 27, 38, 40))], bad=f'Read the question. Start with the <b>{f}</b>.', sy=f'“From {f} to {t}: {n(Q[0])} is first.”')
    return mk

# ------------------------------------------------------------------ number line to 10,000,000
def nline(a, b, k, lab, mark=None, y=70):
    """a line from a to b with k equal parts; lab = {mark number: label}; mark = the mark with an arrow"""
    X = lambda j: 22 + j * 176 / k; o = f'<path d="M12 {y}H208" stroke="#222" stroke-width="2.4"/>' + ''.join(f'<path d="M{X(j):.1f} {y - 8}v16" stroke="#222" stroke-width="2.2"/>' for j in range(k + 1))
    for j, t in lab.items(): z = 14 if len(t) > 6 else 15; w = len(t) * z * .56; x = min(max(X(j), w / 2 + 2), 218 - w / 2); o += tx(round(x, 1), y + 28, t, z, BL)
    return o + (arr(X(mark), y - 42, X(mark), y - 12, OR) if mark is not None else '')
NLV = [(0, 10000000, 10), (0, 10000000, 5), (0, 1000000, 10), (0, 10000000, 4), (0, 1000000, 5), (2000000, 3000000, 10), (4000000, 6000000, 5), (0, 5000000, 10)]
def nlv(l):
    def mk(i):
        a, b, k = NLV[i]; t = b - a; v = t // k; A = n(v); w = f'{n(b)} {M} {n(a)}' if a else ''
        ss = ([st('Find the length', '', w, n(t), nline(a, b, k, {0: n(a), k: n(b)}))] if a else []) + [st('Divide', f'There are {k} equal parts.', f'{n(t)} ÷ {k}', A, None if a else nline(a, b, k, {0: n(a), k: n(b)}))]
        s = G('The value of each part', f'A line goes from {n(a)} to {n(b)}. It has {k} equal parts. Find the value of each part.', ss, A, [f'{n(t)} ÷ {k} = ?', A, f'Each part is {A}.'], [bdiv(t, k), ex(f'{n(t)} ÷ {k}'), dict(k='pvslide', n=n(t), op='÷', by=10) if k == 10 else fm(t, [f'÷ {k}'], '?')], ('I find how long the line is. / I divide by the number of parts.', f'{n(t)} ÷ {k} = [{A}].'), (['Fold a paper strip into equal parts.', f'Write {n(a)} and {n(b)} at the ends.', 'Find 1 part.'], [f'Draw a line with {k} equal parts.', 'Write the 2 ends.', 'Divide to find 1 part.']), [nline(a, b, k, {0: n(a), k: n(b)}), nline(a, b, k, {0: n(a), 1 if k < 6 else 2: ('+ ' if a else '') + (A if k < 6 else n(2 * v))} if 0 else {0: n(a), k: n(b)}) + tx(110, 26, f'1 part = {A}', 20, OR)], f'Count the <b>parts</b>, not the marks. {k + 1} marks make {k} parts.', f'“{n(t)} divided by {k} is {A}.”', unit='Each part is')
        s.how = [f'Find the length: [[{n(t)}]]', f'Divide by {k}: [[{A}]]', f'Write: 1 part is [[{A}]]']
        if not a: s.cards = [('Find the length', f'The line goes from {n(a)} to {n(b)}. It is {{b:{n(t)}}} long.', nline(a, b, k, {0: n(a), k: n(b)})), (f'Divide by {k}', f'There are {k} equal parts. {n(t)} ÷ {k} = {{y:{A}}}.', tall([(f'{n(t)} ÷ {k}', '#111'), (f'= {A}', '#111', 1)], 27, 54, 50)), ('Write', f'Each part is {{y:{A}}}. {{g:✓}}', s.figs[1])]
        return s
    return mk
def nlm(l):
    Z = [(0, 10000000, 10), (0, 10000000, 10), (0, 1000000, 10), (0, 10000000, 5), (3000000, 4000000, 10), (0, 10000000, 4), (6000000, 7000000, 10), (0, 1000000, 5)]; OR_ = ['', '1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th']
    def mk(i):
        a, b, k = Z[i]; v = (b - a) // k; j = l.R(2, k); r = a + j * v; A = n(r); x = (f'{n(a)} + ' if a else '') + f'{j} × {n(v)}'
        s = G('The number at a mark', f'A line goes from {n(a)} to {n(b)}. It has {k} equal parts. Find the number {j} parts after {n(a)}.', [st('Find 1 part', f'Divide by {k}.', f'{n(b - a)} ÷ {k}', n(v), nline(a, b, k, {0: n(a), k: n(b)}, 1)), st(f'Count {j} parts', 'Multiply.', f'{j} × {n(v)}', n(j * v))] + ([st('Add the start', f'The line starts at {n(a)}.', f'{n(a)} + {n(j * v)}', A)] if a else []), A, [f'{x} = ?', A, f'The number is {A}.'], [ex(x), dict(k='numberline', **{'from': a}, to=b, step=v, marks=[r])] + ([bmul(j, v)] if not a else []), ('I find 1 part first. / Then I count the parts.', f'1 part is [{n(v)}]. / The number is [{A}].'),
                 ([f'Fold a paper strip into {k} equal parts.', f'Write {n(a)} and {n(b)} at the ends.', f'Count {j} parts.'], [f'Draw a line with {k} equal parts.', 'Find 1 part.', f'Count on {j} parts from {n(a)}.']), [nline(a, b, k, {0: n(a), k: n(b)}, j), nline(a, b, k, {j: A}, j)], f'Do not write {j}. Each part is worth <b>{n(v)}</b>.', f'“1 part is {n(v)}. The number is {A}.”', unit='The number is', key=(a, b, k, j)); s.how[0] = f'Find 1 part: [[{n(v)}]]'; s.how[-1] = f'Write the number: [[{A}]]'; s.cards[-1] = ('Write the number',) + tuple(s.cards[-1][1:]); return s
    return mk
def nlh(l):
    def mk(i):
        u = [10 ** 6, 10 ** 6, 10 ** 5, 10 ** 6, 10 ** 5, 10 ** 6, 10 ** 5, 10 ** 6][i]; w = 1 if i not in (3, 5) else l.r.choice([2, 4]); a = l.R(1, 9) * u if i in (0, 1, 3, 5, 7) else l.R(11, 98) * u; b = a + w * u; m = (a + b) // 2
        if b > 10 ** 7 or i < 5 and l.r.random() < 0: return
        d = b - a; A = n(m)
        return G('Halfway', f'What number is halfway between {{b:{n(a)}}} and {{o:{n(b)}}}?', [st('Find the distance', '', f'{n(b)} {M} {n(a)}', n(d), nline(a, b, 2, {0: n(a), 2: n(b)})), st('Find half', 'Divide by 2.', f'{n(d)} ÷ 2', n(d // 2)), st('Add half', 'Add half to the start.', f'{n(a)} + {n(d // 2)}', A, nline(a, b, 2, {1: A}, 1))], A, [f'({n(a)} + {n(b)}) ÷ 2 = ?', A, f'{A} is halfway.'], [dict(k='numberline', **{'from': a}, to=b, step=d // 10, marks=[m]), ex(f'({n(a)} + {n(b)}) ÷ 2'), badd(a, d // 2)], ('Halfway is the same distance from both ends. / I find half.', f'Half of {n(d)} is [{n(d // 2)}]. / Halfway is [{A}].'),
                 (['Fold a paper strip in half.', 'Write the 2 numbers at the ends.', 'Find the number at the fold.'], ['Draw a line. Write the 2 ends.', 'Mark the middle.', 'Add half to the start.']), [nline(a, b, 2, {0: n(a), 2: n(b)}, 1), nline(a, b, 2, {1: A}, 1)], f'{n(d // 2)} is half of the <b>distance</b>. Add it to {n(a)}.', f'“Half of {n(d)} is {n(d // 2)}. Halfway is {A}.”')
    def fix(i):
        s = mk(i)
        if s: s.how = [re.sub(r': .*(\[\[)', r': \1', h) for h in s.how]
        return s
    return fix

# ------------------------------------------------------------------ place value (place.py makes the problems)
def direct(l, name, mk, ch, exit=False):
    """a type from functions that give a whole problem: mk(i, done) and ch() with their numbers picked by the lesson"""
    def go(i, d=0):
        for _ in range(5000):
            p = mk(i, d)
            if p and p['prompt'] not in l.seen and plain(p['prompt']) not in l.seen: l.seen.add(plain(p['prompt'])); return p
        raise SystemExit('no numbers ' + name)
    t = dict(name=name, chart=ch(), finish=[go(1, 1), go(2)], own=[go(i) for i in range(3, 7)])
    if exit: l.ex.append(go(7))
    return t
def few(l, k, z):
    """k digits, z of them 0, all the other digits different"""
    while 1:
        v = rn(l, k); s = str(v); c = s.replace('0', '')
        if s.count('0') == z and len(set(c)) == len(c): return v
def pv_part(l, ks):
    """the missing part of an expanded number"""
    def mk(i):
        k = ks[i]; v = few(l, k, k - 4 if i < 5 else k - 5); s = str(v); P_ = [int(c) * 10 ** (k - 1 - j) for j, c in enumerate(s) if c != '0']; j = l.R(0 if i > 2 else 1, len(P_) - 1); h = P_[j]; e = len(str(h)) - 1; d = str(h)[0]; rest = [n(x) for x in P_]; rest[j] = '___'
        return S(name='The missing part', T=f'Find the missing part. {{b:{n(v)}}} = {" + ".join(rest)}', pic=places([(v, 0)], 24, h=50) if i == 1 else None, how=['Read each digit on a chart', f'Find the digit with no part: [[{d}]]', f'Write its value: [[{n(h)}]]'], a=n(h), sum=[f'{n(v)} {M} {n(v - h)} = ?', n(h), f'The missing part is {n(h)}.'], tools=[bsub(v, v - h), dict(k='pvchart', cols=[SH[x] for x in range(k - 1, -1, -1)], digits=v), col(M, v, v - h)], say=('I look at each digit. / I find the part that is not there.', f'The {d} is worth [{n(h)}].'), cv=([f'Make {n(v)} with place value cards.', 'Pull the cards apart.', 'Find the card that is missing.'], ['Draw a place value chart.', f'Write the digits of {n(v)}.', 'Check off each part. Circle the digit that is left.']), figs=[places([(v, 0)], 34, h=50), places([(v, 0)], 24, (e,), h=44) + tx(110, 116, n(h), 24, BL)],
                 cards=[('Read each digit', 'Match each digit with its part.', places([(v, 0)], 44, h=50)), ('Find the digit with no part', f'The {{y:{d}}} has no part. It is in the {pl(e)} place.', places([(v, 0)], 44, (e,), h=50)), ('Write its value', f'{d} {pl(e, int(d))} is {{y:{n(h)}}}. {{g:✓}}', tall([(f'{d} {pl(e, int(d))}', BL), (f'= {n(h)}', '#111', 1)], 27, 54, 50))], bad=f'The missing part is <b>not</b> {d}. Its place makes it {n(h)}.', sy=f'“The {d} is in the {pl(e)} place. It is worth {n(h)}.”')
    return mk
def pvc(k, v): return dict(k='pvchart', cols=[SH[x] for x in range(k - 1, -1, -1)], digits=v)
def bits(v): t = str(v); return [(len(t) - 1 - j, int(c)) for j, c in enumerate(t) if c != '0']
def nm(e, d): return f'{d} {pl(e, d)}'
def named(v): L = [nm(e, d) for e, d in bits(v)]; return ', '.join(L[:-1]) + ' and ' + L[-1]
def eqs(v):
    """each digit and its value, one under the other"""
    B = bits(v); h = 27 if len(B) > 3 else 33; K = [BL, OR, RE, GR, BL]; return ''.join(tx(20, 24 + i * h, f'{d} {SH[e]}', 19, K[i], 'start') + tx(96, 24 + i * h, '=', 19) + tx(212, 24 + i * h, n(d * 10 ** e), 19, K[i], 'end') for i, (e, d) in enumerate(B))
PCV = (['Make the number with place value cards.', 'Put the cards in order.', 'Read each place.'], ['Draw a place value chart.', 'Write each digit in its place.', 'Read the name of each place.'])
def pv_val(l, ks):
    def mk(i):
        k = ks[i]; v = few(l, k, 1); e = l.R(3 if i > 2 else 2, k); s = str(v); d = s[-1 - e]; P = pl(e); a = n(int(d) * 10 ** e)
        if d in '01' or i == 0 and e < 3: return
        return S(name='The value of a digit', T=f'What is the value of the {{y:{d}}} in {{b:{n(v)}}}?', pic=places([(v, 0)], 24, h=50) if i == 1 else None, how=['Put the digits in places', f'Name the place of the {d}: [[{P}]]', f'Write the value: [[{a}]]'], a=a, sum=[f'{d} × {n(10 ** e)} = ?', a, f'The {d} is worth {a}.'], tools=[pvc(k, v), ex(f'{d} × {n(10 ** e)}'), dict(k='partwhole', whole=n(v), parts=['?' if q == e else n(c * 10 ** q) for q, c in bits(v)], answer=a)], key=(v, e), say=('I find the place of the digit. / I read the name of the place.', f'The {d} is worth [{a}].'), cv=PCV, figs=[places([(v, 0)], 34, h=50), places([(v, 0)], 24, (e,), {e: BL}, 44) + tx(110, 116, f'The {d} is {a}', 20, BL)],
                 cards=[('Put the digits in places', 'Start with the ones, on the right.', places([(v, 0)], 44, C={e: BL}, h=50)), ('Name the place', f'The {{b:{d}}} is in the {{y:{P}}} place.', places([(v, 0)], 28, (e,), {e: BL}, 48) + tx(110, 126, f'{d} {P}', 19, BL)), ('Write the value', f'{d} {P} is {{y:{a}}}. {{g:✓}}', tall([(f'{d} {P}', BL), (f'= {a}', '#111', 1)], 27, 54, 50))], bad=f'The value of the {d} is <b>not</b> {d}. Its place is {P}.', sy=f'“The {d} is {d} {P}. Its value is {a}.”')
    return mk
def pv_make(l, ks):
    def mk(i):
        k = ks[i]; v = few(l, k, k - 4 + (i < 4)); B = bits(v); s = str(v); Z = [k - 1 - j for j, c in enumerate(s) if c == '0']; z = [e for e in Z if B[-1][0] < e]; a = n(v); w = named(v); x = ' + '.join(n(d * 10 ** e) for e, d in B); m = B[0]
        if not z or z[0] == 0: return
        P = pl(z[0]); q = s[:k - 1 - z[0]] + s[k - z[0]:]
        return S(name='Make the number', T=f'Write the number: {w}.', pic=places([(v, 0)], 24, h=50, blank=range(0, 7)) if i == 1 else None, how=[f'Draw the places: [[{k}]] digits', f'Put the digits in: {m[1]}, [[{", ".join(str(d) for e, d in B[1:])}]]', f'Fill the empty places with 0: [[{a}]]'], a=a, sum=[f'{x} = ?', a, f'The number is {a}.'], tools=[pvc(k, v), ex(x), badd(*[d * 10 ** e for e, d in B])], key=v, say=('I put each digit in its place. / I write 0 in an empty place.', f'The number is [{a}].'), cv=PCV, figs=[places([(v, 0)], 34, h=50, blank=range(0, 7)), places([(v, 0)], 34, Z, {e: RE for e in Z}, 50)],
                 cards=[('Draw the places', f'Start with {{y:{pl(m[0])}}}. That is {k} digits.', places([(v, 0)], 44, h=50, blank=range(0, 7))), ('Put the digits in', 'Each digit goes under its name.', places([(v, 0)], 44, C={e: BL for e, _ in B}, h=50, blank=Z)), ('Fill the empty places', f'Write {{r:0}} in each empty place: {{y:{a}}}. {{g:✓}}', places([(v, 0)], 24, Z, {e: BL for e, _ in B} | {e: RE for e in Z}, 48) + tx(110, 130, a, 30))], bad=f'Do not leave out the {P} place. It is <b>not</b> {n(int(q))}.', sy=f'“No {P}, so I write 0.”')
    return mk
def pv_exp(l, ks):
    def mk(i):
        k = ks[i]; v = few(l, k, k - 4 if i < 4 else k - 5); B = bits(v); s = str(v); z = [e for e in range(k) if s[-1 - e] == '0']; A = [n(d * 10 ** e) for e, d in B]; x = ' + '.join(A); a = f'{n(v)} = {x}'
        return S(name='Expanded form', T=f'Write {{b:{n(v)}}} in expanded form.', how=[f'Read each place: start with [[{nm(*B[0])}]]', 'Write each value: ' + ', '.join(f'[[{b}]]' for b in A), f'Add the values: [[{x}]]'], a=a, sum=[f'Write {n(v)} in expanded form.', a, f'{a}.'], tools=[pvc(k, v), dict(k='partwhole', whole=n(v), parts=A, answer=n(v))], key=v, say=('I read each digit and its place. / I write one value for each digit.', f'{n(v)} = [{x}].'), cv=PCV, figs=[places([(v, 0)], 34, h=50), places([(v, 0)], 24, [e for e, _ in B], h=44) + tx(110, 116, x, min(19, 340 / len(x)), BL)],
                 cards=[('Read each place', 'Name the place of every digit.', places([(v, 0)], 44, C={e: c for (e, _), c in zip(B, (BL, OR, RE, GR, BL))}, h=50)), ('Write each value', 'One value for each digit. {y:0 has no part.}', eqs(v)), ('Add the values', 'Put {r:+} between the values. {g:✓}', tall([(n(v), BL), (' + '.join(A[:2]), '#111'), ('+ ' + ' + '.join(A[2:]), '#111')], 25, 36, 40))], bad=f'Do not forget the 0 in {n(v)}. It keeps the {pl(z[-1])} place.' if len(z) == 1 else f'Do not forget the 0s in {n(v)}. Each 0 keeps its place.', sy='“' + ', '.join(nm(e, d) for e, d in B) + '.”')
    return mk

# ------------------------------------------------------------------ words
ON = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TE = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def w3(v): h, r = divmod(v, 100); t = (ON[r] if r < 20 else TE[r // 10] + ('-' + ON[r % 10] if r % 10 else '')) if r else ''; return ((ON[h] + ' hundred') if h else '') + (' ' if h and t else '') + t
def wd(v): a, b, c = v // 10 ** 6, v // 1000 % 1000, v % 1000; return ', '.join(x for x in (w3(a) + ' million' if a else '', w3(b) + ' thousand' if b else '', w3(c) if c else '') if x)
def wnum(l, i):
    a = l.R(1, 10); b = [l.R(101, 999), l.R(101, 999), l.R(11, 99) * 10, l.R(11, 99), l.R(101, 999), l.R(2, 10), l.R(11, 99), l.R(11, 99)][i]; c = [l.R(101, 999), l.R(1, 10) * 100, l.R(101, 999), l.R(1, 10) * 100, l.R(11, 99), l.R(101, 999), l.R(2, 10), l.R(1, 10) * 100][i]; return a, b, c
def words(l, back=False):
    def mk(i):
        a, b, c = wnum(l, i); v = a * 10 ** 6 + b * 1000 + c; W = wd(v); A = n(v); x = f'{a},000,000 + {n(b * 1000)} + {c}'; w = f'{a},{str(b) + "0" * (3 - len(str(b)))},{c:03d}' if b < 100 else f'{a},{b:03d},{str(c) + "0" * (3 - len(str(c)))}' if c < 100 else None; T3_ = [f'{a}', f'{b:03d}', f'{c:03d}']
        sp = lambda t, C: [(x + (' hundred' if j == 0 and ' hundred ' in t else ''), C) for j, x in enumerate(t.split(' hundred '))]; LL = sp(f'{ON[a]} million', BL) + sp(f'{w3(b)} thousand', OR) + sp(w3(c), GR); pic = tall(LL, 21 if len(LL) > 3 else 23, 22 if len(LL) > 4 else 30, 26 if len(LL) > 4 else 30); grp = ''.join(box(8 + j * 70, 44, 62, 46, t, cc, k, 26) + tx(39 + j * 70, 36, q, 14, '#333') for j, (t, cc, k, q) in enumerate(zip(T3_, (LB, LO, '#E3F4E3'), (BL, OR, GR), ('millions', 'thousands', 'ones'))))
        tl = [ex(x), badd(a * 10 ** 6, b * 1000, c)]; sm = [f'{x} = ?', A, f'{A} is {W}.']; cv = (['Make 3 cards: millions, thousands, ones.', 'Write 3 digits on the last 2 cards.', 'Read the cards from left to right.'], ['Draw 3 boxes: millions, thousands, ones.', 'Fill in each box.', 'Put a comma between the boxes.'])
        if back: return S(name='Digits to words', T=f'Write {{b:{A}}} in words.', pic=grp if i == 1 else None, how=['Cut at the commas: [[3]] groups', f'Read each group: [[{a} million]], [[{b} thousand]], {c}', f'Write the words: they end in [[{w3(c)}]]'], a=W, sum=sm, tools=tl, key=v, say=('I read 3 digits at a time. / The comma tells me the name.', f'It is [{W}].'), cv=cv, figs=[tx(110, 80, A, 36, BL), pic], cards=[('Cut at the commas', 'Each comma starts a new group.', grp), ('Read each group', f'{{b:{a} million}}. {{o:{b} thousand}}. {{g:{c}}}.', tall([(f'{a} million', BL), (f'{b} thousand', OR), (f'{c}', GR)], 25, 36, 40)), ('Write the words', f'{W}. {{g:✓}}', pic)], bad='Say “million” and “thousand” at the commas. Do not read digit by digit.', sy=f'“{cap(W)}.”')
        return S(name='Words to digits', T=f'Write in digits: {W}.', how=[f'Find the millions: [[{a}]]', f'Find the thousands: [[{b:03d}]]', f'Write all 3 groups: [[{A}]]'], a=A, sum=sm, tools=tl, key=v, say=('I hear “million”. I hear “thousand”. / Each group after that has 3 digits.', f'It is [{A}].'), cv=cv, figs=[pic, grp], pre='', claim=lambda z: f'{a} million, {b} thousand, {c} = {z}', note=f'It is {A}', v=A, w=w, why=(f'wrote {b}0 thousand, not {b} thousand' if b < 100 and b > 9 else f'put the {b if b < 100 else c} in the wrong place'), fix='Use 3 digits in each group.',
                 cards=[('Find the millions', f'{{b:{cap(ON[a])} million}} is {a}. Write a comma.', tall([(f'{ON[a]} million', BL), (f'{a},', '#111', 1)], 28, 54, 50)), ('Find the thousands', f'{{o:{cap(w3(b))} thousand}} is {b:03d}.', tall([(f'{b} thousand', OR), (f'{a},{b:03d},', '#111', 1)], 28, 54, 50)), ('Write all 3 groups', f'The rest is {{g:{c:03d}}}. Write {{y:{A}}}. {{g:✓}}', grp)], bad='Each group after a comma needs <b>3 digits</b>. Use 0 to fill the empty places.', sy=f'“{a} million, {b} thousand, {c}.”')
    return mk

# ------------------------------------------------------------------ rounding (place.py)
def rd(s, done=0):
    """a rounding problem of place.py, with the steps of its chart: circle the place, look at the next digit, write"""
    p = pl_.rnd(s, done); p['how'] = [f'Find the place: circle the [[{s.d}]]', f'Look at the next digit: {s.nx}, so [[{"go up" if s.up else "stay"}]]', f'Write the answer: [[{s.a}]]']
    if done: p['pic'] = svg(80, pl_.line(54, s.x, 36, {s.e: (BL, 'o'), s.e - 1: (OR, '')}, s.e - 1))
    return p
def rounding(l, slug):
    r = l.R; who = [w for w in WHO if w != 'Omar']; l.r.shuffle(who)
    def one(es, k):
        while 1:
            x = pl_.R((rn(l, k), 0), l.r.choice(es))
            if x.q not in l.seen and str(x.x[0] if hasattr(x, 'x') else x.q)[-1] != '0' and x.a != x.bad and x.bad != '0' and x.a != '0': l.seen.add(x.q); return x
    def ty(nm, ez, exit):
        c = one(*ez[0]); ch = re.sub(r'(<h4><i>1</i>).*?</h4>', r'\1Find the place</h4>', pl_.rch(c, nm)); t = dict(name=nm, chart=wide(nm, 'x' * 60, ch), finish=[rd(one(*ez[1]), 1), rd(one(*ez[2]))], own=[rd(one(*ez[i])) for i in range(3, 7)]); l.ex.append(rd(one(*ez[7]))) if exit else None; return t
    A = ty('Round to the nearest 1,000 or 10,000', [([3], 5), ([3], 5), ([4], 6), ([3], 6), ([4], 6), ([3], 7), ([4], 7), ([4], 6)], True); B = ty('Round to the nearest 100,000 or 1,000,000', [([5], 6), ([5], 6), ([6], 7), ([5], 7), ([6], 7), ([5], 7), ([6], 7), ([5], 7)], True)
    ok = [False, True] + l.r.sample([True, False, True, False], 4); ez = [([4], 6), ([3], 5), ([4], 6), ([5], 6), ([4], 7), ([5], 7), ([6], 7)]; c = one(*ez[0]); p = [pl_.rright(one(*ez[i + 1]), who[i], ok[i], int(not i)) for i in range(6)]
    return l.done(A, B, dict(name='Is it right?', chart=wide('Is it right?', 'x' * 60, pl_.rchR(c)), finish=p[:2], own=p[2:]))

# ------------------------------------------------------------------ 10 times (place.py)
def tens(l):
    def num_(k): return l.R(1, 10) * 10 ** k if l.r.random() < .5 else l.R(11, 99) * 10 ** (k - 1)
    ks = [2, 2, 3, 3, 4, 4, 5, 4]
    def same(i, d):
        k = [5, 5, 5, 6, 6, 7, 7, 6][i]; e = l.R(0, k - 1) if i > 2 else l.R(2, k - 1); s = str(rn(l, k)); s = list(s); s[-2 - e] = s[-1 - e]; v = int(''.join(s)); g_ = s[-1 - e]
        if g_ in '01' or s.count(g_) != 2 or len(str(v)) != k: return None
        p = pl_.same_(v, e, d); lo = int(g_) * 10 ** e; p['how'] = [f'Name the 2 places: [[{pl(e + 1)}]] and [[{pl(e)}]]', f'Write each value: [[{n(lo * 10)}]] and [[{n(lo)}]]', f'Compare: {n(lo * 10)} is [[10]] times {n(lo)}']; p['sum'] = [f'{n(lo)} × 10 = ?', n(lo * 10), f'The {g_}s are worth {n(lo * 10)} and {n(lo)}.']; p['tools'] += [dict(k='pvslide', n=n(lo), op='×', by=10)]; return p
    while 1:
        v = rn(l, 5); s = str(v)
        if s[1] == s[2] and s[1] not in '01' and s.count(s[1]) == 2: break
    c1, c2 = l.R(2, 10) * 100, l.R(2, 10) * 1000
    def ten(v, up, d):
        p = pl_.ten(v, up, d, d); q = int(str(v)[0]); e = len(str(v)) - 1; f = e + (1 if up else -1); b = v * 10 if up else v // 10
        p['how'] = [f'Put it on a chart: {q} [[{pl(e, q)}]]', f'Move 1 place {"left" if up else "right"}: {q} [[{pl(f, q)}]]', f'Write the number: {f"10 × {n(v)}" if up else f"{n(v)} ÷ 10"} = [[{n(b)}]]']; return p
    return l.done(direct(l, '10 times a number', lambda i, d: ten(num_(ks[i]), True, d), lambda: pl_.ch10(c1, True), True), direct(l, 'One tenth of a number', lambda i, d: ten(num_(ks[i]) * 10, False, d), lambda: pl_.ch10(c2, False)), direct(l, 'The same digit in 2 places', same, lambda: wide('The same digit in 2 places', 'x' * 60, pl_.chS(v, 2)), True))

# ------------------------------------------------------------------ negative numbers
def g_(v): return n(v) if v >= 0 else M + n(-v)
def zl(a, b, hop=None, lo=-10, hi=10, y=74, lab=()):
    """a number line across 0; hop = (from, to, label)"""
    X = lambda v: 14 + (v - lo) * 192 / (hi - lo); o = f'<path d="M6 {y}H214" stroke="#222" stroke-width="2.2"/>' + ''.join(f'<path d="M{X(v):.1f} {y - 5}v10" stroke="#222" stroke-width="1.6"/>' for v in range(lo, hi + 1))
    for v, c in {lo: '#444', 0: '#111', hi: '#444', a: BL, **({b: OR} if b is not None else {})}.items():
        if v in (lo, hi) and min(abs(v - x) for x in (a, b if b is not None else a)) in (1, 2): continue
        if v == 0 and 0 < min(abs(x) for x in (a, b if b is not None else a)) < 2: continue
        o += (hl(X(v) - 13, y + 10, 26, 22) if v in (a, b) and v != 0 and c == OR else '') + tx(round(X(v), 1), y + 27, g_(v), 16, c)
    if hop: p, q, t = hop; m = (X(p) + X(q)) / 2; o += f'<path d="M{X(p):.1f} {y - 8}Q{m:.1f} {y - 52} {X(q):.1f} {y - 10}" fill="none" stroke="{RE}" stroke-width="2.4"/>' + f'<path d="{jump_d(X(p), y - 8, m, y - 52, X(q), y - 10)}" fill="{RE}"/>' + tx(round(m, 1), y - 38, t, 18, RE)
    return o
def ln(j=None): return dict(k='numberline', **{'from': -10}, to=10, step=1, labels='all', **({'jumps': [list(x) for x in j]} if j else {}))
def cross(l):
    def mk(i):
        up = i in (2, 4, 6, 7); a = l.R(2, 8); b = l.R(a + 1, 11)
        if up: a = -a; r = a + b; op = '+'; f = -a
        else: r = a - b; op = M; f = a
        if r < -9 or r > 9: return
        x = f'{g_(a)} {op} {b}'; A = g_(r); w = 'right' if op == '+' else 'left'; J = [(a, r, f'{op} {b}')]
        mid = f'Jump {f} to 0. Then jump {b - f} more.' if f else f'Jump {b} to the left. We are below 0, so we stay below 0.'
        return S(name='Count across 0', T=f'{x} =' if a > 0 else f'Find {x}.', pic=zl(a, None, y=60) if i == 1 else None, how=[f'Find the start: [[{g_(a)}]]', f'Jump {b} to the [[{w}]]', f'Read the number: {x} = [[{A}]]'], a=A, sum=[f'{x} = ?', A, f'{x} = {A}.'], tools=[ln([(a, r, f'{op}{b}')]), ln([(a, 0, f'{op}{f}'), (0, r, f'{op}{b - f}')]) if f else fm(a, [f'{op} {b}'], '?')], q=False, say=(f'I start at {g_(a)}. / I jump {b} to the {w}.', f'I land on [{A}].'), cv=(['Put a number line on the floor.', f'Stand on {g_(a)}.', f'Take {b} steps to the {w}.'], ['Draw a number line from −10 to 10.', f'Start at {g_(a)}.', f'Draw a jump of {b} to the {w}.']), figs=[zl(a, None), zl(a, r, (a, r, f'{op} {b}'))],
                 cards=[('Find the start', f'Find {{b:{g_(a)}}} on the number line.', zl(a, None)), ('Jump', f'{op} means go {{y:{w}}}. {mid}', zl(a, None, (a, r, f'{op} {b}'))), ('Read the number', f'We land on {{y:{A}}}. {{g:✓}}', zl(a, r, (a, r, f'{op} {b}')))], bad='0 is a number too. Do not skip 0 when you count.', sy=f'“Start at {g_(a)}. Go {b} to the {w}. Land on {A}.”')
    return mk
def ncmp(l):
    def mk(i):
        a, b = -l.R(1, 10), -l.R(1, 10); tp = i in (0, 2, 4, 6)
        if i in (4, 5): b = l.R(1, 8)
        if abs(a - b) < 3: return
        if l.r.random() < .5: a, b = b, a
        hot = i % 4 < 2; W = ('warmer' if hot else 'colder') if tp else ('greater' if hot else 'less'); u = ' °C' if tp else ''; r = max(a, b) if hot else min(a, b); o = min(a, b) if hot else max(a, b); A = g_(r) + u; s = 'right' if hot else 'left'; d = abs(a - b)
        return S(name='Compare negative numbers', T=f'Which is {{y:{W}}}: {{b:{g_(a)}{u}}} or {{o:{g_(b)}{u}}}?', pic=zl(a, b, y=60) if i == 1 else None, how=['Mark both numbers on a number line', f'Look left and right: farther {s} is [[{g_(r)}]]', f'Answer: [[{A}]] is {W}'], a=A, sum=[f'{g_(o)} {"+" if hot else M} {d} = ?', g_(r), f'{g_(r)} is farther to the {s}. {A} is {W}.'], tools=[ln([(o, r, f'{"+" if hot else M}{d}')]), fm(o, [f'{"+" if hot else M} {d}'], '?') if r >= 0 else dict(k='numberline', **{'from': -10}, to=10, step=1, labels='all', marks=sorted([a, b]))], key=(W, a, b), say=('I find both numbers on the number line. / Right is greater. Left is less.', f'[{A}] is {W}.'), cv=(['Put a number line on the floor.', 'Stand 1 person on each number.', f'Look who is farther to the {s}.'], ['Draw a number line from −10 to 10.', 'Mark both numbers.', f'Circle the one farther to the {s}.']), figs=[zl(0, None), zl(a, b)],
                 cards=[('Mark both numbers', f'Mark {{b:{g_(a)}}} and {{o:{g_(b)}}}.', zl(a, b)), ('Look left and right', f'Right is {"warmer" if tp else "greater"}. Left is {"colder" if tp else "less"}.', arr(110, 60, 200, 60, GR) + arr(110, 60, 20, 60, BL) + tx(165, 44, 'warmer' if tp else 'greater', 18, GR) + tx(55, 44, 'colder' if tp else 'less', 18, BL) + tx(110, 100, f'{W}: {s}', 22)), ('Answer', f'{{y:{A}}} is {W}. {{g:✓}}', tall([(A, '#111', 1), (f'is {W}', GR)], 30, 54, 48))], bad=(f'9 is greater than 2, but −9 is <b>less</b> than −2.'), sy=f'“{g_(r)} is farther to the {s}. It is {W}.”')
    return mk
NS = [('It is {p} °C in the day. It is {q} °C at night. Find the difference.', 'd'), ('An elevator is on floor {p}. It goes down {d} floors. Which floor is it on now?', 'down'), ('It is {p} °C in the day. It is {q} °C at night. Find the difference.', 'd'), ('It is {q} °C at 6 am. It gets {d} degrees warmer. What is the temperature now?', 'up'), ('A parking garage has floors below 0. An elevator goes from floor {q} to floor {p}. How many floors does it go up?', 'f'), ('It is {p} °C in the day. At night it is {d} degrees colder. What is the temperature at night?', 'down'), ('A fish is at {q} m. A bird is at {p} m. Sea level is 0 m. Find the difference in height.', 'm'), ('It is {p} °C in Amman. It is {q} °C in Ankara. Find the difference.', 'd')]
def nst(l):
    def mk(i):
        q, t = NS[i]; p, m = l.R(2, 9), l.R(1, 9)
        if 'floor' in q: p, m = l.R(1, 6), l.R(1, 5)
        d = p + m; T = q.replace('{p}', '{b:' + str(p) + '}').replace('{q}', '{o:' + M + str(m) + '}').replace('{d}', f'{{r:{d}}}')
        if t in ('d', 'f', 'm'):
            A = f'{d} ' + {'d': 'degrees', 'f': 'floors', 'm': 'm'}[t]; how = [f'Find the start: [[{M}{m}]]', f'Go to 0 first: [[{m}]]', f'Go on: {m} + {p} = [[{A}]]']; sm = [f'{m} + {p} = ?', str(d), f'The answer is {A}.']; tl = [ln([(-m, 0, f'+{m}'), (0, p, f'+{p}')]), badd(m, p)]; J = (-m, p, f'+ {d}')
            c = [('Find the start', f'Start at {{o:{M}{m}}}. Stop at {{b:{p}}}.', zl(p, -m)), ('Go to 0 first', f'{M}{m} to 0 is {{o:{m}}}.', zl(p, -m, (-m, 0, f'+ {m}'))), ('Go on', f'0 to {p} is {{b:{p}}}. {m} + {p} = {{y:{d}}}. The answer is {{y:{A}}}. {{g:✓}}', zl(p, -m, J))]; bad = f'Do not do {max(p, m)} {M} {min(p, m)}. The numbers are on 2 <b>sides</b> of 0.'; sy = f'“{m} to get to 0. {p} more. The answer is {d}.”'; say = ('I count to 0 first. / Then I count the rest.', f'{m} + {p} = [{d}]. / The answer is [{A}].')
        else:
            up = t == 'up'; s0, r = (-m, p) if up else (p, -m); A = f'floor {g_(r)}' if 'elevator' in q else f'{g_(r)} °C'; x = f'{g_(s0)} {"+" if up else M} {d}'; f = abs(s0); how = [f'Find the start: [[{g_(s0)}]]', f'Go to 0 first: [[{f}]]', f'Go on {d - f} more: [[{A}]]']; sm = [f'{x} = ?', g_(r), f'The answer is {A}.']; o = '+' if up else M; tl = [ln([(s0, r, f'{o}{d}')]), ln([(s0, 0, f'{o}{f}'), (0, r, f'{o}{d - f}')])]; J = (s0, r, f'{o} {d}')
            c = [('Find the start', f'Start at {g_(s0)}.', zl(s0, None)), ('Go to 0 first', f'That is {f}.', zl(s0, None, (s0, 0, f'{o} {f}'))), ('Go on', f'{d} {M} {f} = {d - f} more. We land on {{y:{g_(r)}}}. {{g:✓}}', zl(s0, r, J))]; bad = f'Do not stop at 0. There are {d - f} more.'; sy = f'“Start at {g_(s0)}. Go {d}. Land on {g_(r)}.”'; say = (f'I start at {g_(s0)}. / I go to 0, then {d - f} more.', f'I land on [{g_(r)}]. / The answer is [{A}].')
        return S(name='Solve a story', T=T, how=how, pic=zl(-m if t in 'dfm' else s0, None, y=60) if i == 1 else None, a=A, sum=sm, tools=tl, say=say, cv=(['Put a number line on the floor.', 'Walk from one number to 0.', 'Walk on. Count all the steps.'], ['Draw a number line from −10 to 10.', 'Mark the start.', 'Count to 0, then count on.']), figs=[zl(p, -m) if t in 'dfm' else zl(J[0], None), zl(p, -m, J) if t in 'dfm' else zl(J[0], J[1], J)], cards=c, bad=bad, sy=sy)
    return mk

# ------------------------------------------------------------------ mental calculation and estimation
def split(l):
    def mk(i):
        a, b = (l.R(12, 90), l.R(12, 90)) if i < 4 else (l.R(110, 600), l.R(12, 90)) if i < 6 else (l.R(110, 500), l.R(110, 400)); T_ = a // 10 * 10 + b // 10 * 10; O = a % 10 + b % 10; r = a + b
        if O < 11 or a == b: return
        return G('Split the numbers', f'{a} + {b} =', [st('Add the tens', f'{a} is {a // 10 * 10} and {a % 10}. {b} is {b // 10 * 10} and {b % 10}.', f'{a // 10 * 10} + {b // 10 * 10}', T_), st('Add the ones', '', f'{a % 10} + {b % 10}', O), st('Put them together', '', f'{T_} + {O}', r)], str(r), [f'{a} + {b} = ?', str(r), f'{a} + {b} = {r}.'], [badd(a, b), nl(a // 10 * 10, r // 10 * 10 + 10 if r - a < 130 else r // 100 * 100 + 100, 10, (a, a + b // 10 * 10, f'+{b // 10 * 10}'), (a + b // 10 * 10, r, f'+{b % 10}')) if r - a < 130 else ex(f'{a} + {b}'), col('+', a, b)], ('I split each number. / I add the tens, then the ones.', f'[{T_}] and [{O}] make [{r}].'),
                 ([f'Make {a} and {b} with tens and ones.', 'Put the tens together. Put the ones together.', 'Add them.'], [f'Write {a} = {a // 10 * 10} + {a % 10}.', f'Write {b} = {b // 10 * 10} + {b % 10}.', 'Add the tens. Add the ones.']), [tall([(f'{a} = {a // 10 * 10} + {a % 10}', BL), (f'{b} = {b // 10 * 10} + {b % 10}', OR)], 27, 54, 48), tall([(f'{T_} + {O}', BL), (f'= {r}', '#111', 1)], 32, 54, 50)], f'{a % 10} + {b % 10} is {O}, not {O - 10}. Do not lose the <b>10</b>.', f'“{T_} and {O} make {r}.”', q=False)
    return mk
def adjust(l):
    def mk(i):
        a, b = l.R(1, 9) * 10 + l.R(8, 10), l.R(1, 9) * 10 + l.R(8, 10)
        if i > 4: a, b = l.R(1, 9) * 100 + l.R(98, 100), l.R(1, 6) * 100 + l.R(98, 100)
        A, B = (a + 9) // 10 * 10, (b + 9) // 10 * 10; d = A + B - a - b; r = a + b; t = ['a bag', 'a cap', 'a bike helmet', 'a kite', 'a lamp', 'a phone', 'a tablet', 'a watch'][i]; u = ['a book', 'a ball', 'a pump', 'a game', 'a clock', 'a camera', 'a printer', 'a jacket'][i]
        if a <= b: return
        return G('Round, then fix it', f'{cap(t)} costs {{b:QR {n(a)}}}. {cap(u)} costs {{o:QR {n(b)}}}. Find the total cost.', [st('Round and add', f'QR {n(a)} is near QR {n(A)}. QR {n(b)} is near QR {n(B)}.', f'{n(A)} + {n(B)}', n(A + B)), st('Find the extra', f'We added {A - a} and {B - b} too many.', f'{A - a} + {B - b}', d), st('Take it away', 'Take away the extra.', f'{n(A + B)} {M} {d}', f'QR {n(r)}')], f'QR {n(r)}', [f'{n(a)} + {n(b)} = ?', n(r), f'The total cost is QR {n(r)}.'], [ex(f'{A} + {B} {M} {d}'), badd(a, b), col('+', a, b)], (f'I use {n(A)} and {n(B)}. / Then I take away the extra {d}.', f'{n(A)} + {n(B)} = [{n(A + B)}]. / {n(A + B)} {M} {d} = [{n(r)}].'),
                 ([f'Pay with {A // 10 if A < 100 else A // 100} notes of QR {10 if A < 100 else 100}.', f'Pay with {B // 10 if B < 100 else B // 100} more.', f'Take QR {d} change.'], ['Write each price.', 'Write the round price next to it.', 'Add. Then take away the extra.']), [tall([(f'QR {n(a)} is near {n(A)}', BL), (f'QR {n(b)} is near {n(B)}', OR)], 24, 54, 48), tall([(f'{n(A)} + {n(B)} = {n(A + B)}', BL), (f'{n(A + B)} {M} {d} = {n(r)}', '#111', 1)], 25, 54, 48)], f'Do not stop at {n(A + B)}. That is <b>{d} too much</b>.', f'“{n(A)} plus {n(B)} is {n(A + B)}. Take away {d}.”')
    return mk
def est(l):
    def mk(i):
        op = ['+', '+', M, '×', M, '×', '+', '+'][i]; e = 100 if op != '×' else 10
        a, b = (l.R(210, 990), l.R(110, 890)) if op != '×' else (l.R(18, 90), l.R(3, 10)) if i < 4 else (l.R(18, 90), l.R(18, 60))
        if i == 6: a, b, e = l.R(2100, 9900), l.R(1100, 9000), 1000
        rd = lambda v: (v + e // 2) // e * e; A = rd(a); B = b if op == '×' and b < 10 else rd(b)
        if op == M and A - B < 100 or a % e < 6 or b % e < 1 or abs(a % e - e / 2) < e * .06 or abs(b % e - e / 2) < e * .06 and B != b: return
        r = ev(op, A, B); x = f'{n(a)} {op} {n(b)}'; nr = {10: '10', 100: '100', 1000: '1,000'}[e]
        return G('Estimate', f'Estimate {{b:{x}}}. Round to the nearest {nr} first.' if B != b else f'Estimate {{b:{x}}}. Round {a} to the nearest 10 first.', [st(f'Round {n(a)}', f'To the nearest {nr}:', '', n(A), tall([(n(a), BL), (f'about {n(A)}', '#111', 1)], 30, 54, 50)), st(f'Round {n(b)}', f'To the nearest {nr}:', '', n(B), tall([(n(b), OR), (f'about {n(B)}', '#111', 1)], 30, 54, 50)) if B != b else st('Keep the small number', f'{b} is easy to multiply.', '', str(b), tall([(str(b), OR), ('stays', '#111')], 30, 54, 50)), st('Work it out', 'Use the round numbers.', f'{n(A)} {op} {n(B)}', n(r))], n(r), [f'{n(A)} {op} {n(B)} = ?', n(r), f'{x} is about {n(r)}.'], [ex(f'{n(A)} {op} {n(B)}'), bar1(op, A, B) if op != '×' else bmul(B if B <= 10 else B // 10, A if B <= 10 else A * 10), fm(A, [f'{op} {n(B)}'], '?')], ('I round first. / Then I use the easy numbers.', f'{n(A)} {op} {n(B)} = [{n(r)}]. / The answer is about [{n(r)}].'),
                 ([f'Write {n(a)} and {n(b)} on cards.', 'Turn them over. Write the round numbers.', f'{VERB[op]}.'], ['Draw a number line.', 'Mark each number. Find the nearest round number.', f'{VERB[op]} the round numbers.']), [tall([(x, BL), ('about ?', OR)], 30, 54, 50), tall([(f'{n(A)} {op} {n(B)}', BL), (f'= {n(r)}', '#111', 1)], 30, 54, 50)], 'Round <b>before</b> you work it out. An estimate is quick.', f'“{n(a)} is about {n(A)}. The answer is about {n(r)}.”')
    def fix(i):
        s = mk(i)
        if s: s.cards = [(t, w + ('' if '{y:' in w or j == 2 else ' {y:' + re.search(r'\[\[(.*?)\]\]', s.how[j])[1] + '}.'), p) for j, (t, w, p) in enumerate(s.cards)]
        return s
    return fix

# ------------------------------------------------------------------ known facts
def kf(l, div):
    def mk(i):
        a, b = l.R(3, 10), l.R(3, 10); p = a * b; t = [10, 10, 100, 10, 1000, 100, Dc('.1'), 100][i]
        if a == b: return
        if div: t = [10, 10, 100, 10, 1000, 100, 10, 100][i]; k, j = (a, b) if l.r.random() < .5 else (b, a); N_ = p * t; x = f'{n(N_)} ÷ {k}'; r = j * t; f = f'{a} × {b} = {p}'; ss = [st('Find the family fact', f'{a} × {b} = {p}, so', f'{p} ÷ {k}', j), st('Find what changed', f'{p} to {n(N_)}: it is', '', f'× {n(t)}', tall([(str(p), BL), (f'× {n(t)}', RE), (n(N_), OR)], 27, 36, 40)), st('Change the answer too', '', f'{j} × {n(t)}', n(r))]; op, X, Y = '÷', N_, k; bad = f'Do not divide the answer by {n(t)}. {n(N_)} is <b>bigger</b> than {p}.'
        else:
            z = a * t if i % 2 or t == Dc('.1') else a; y = b if i % 2 or t == Dc('.1') else b * t; x = f'{n(z)} × {n(y)}'; r = p * t; f = f'{a} × {b} = {p}'; q0, q1 = (a, z) if z != a else (b, y); wt = f'× {n(t)}' if t != Dc('.1') else '÷ 10'; ss = [st('Read the fact', 'I know:', f'{a} × {b}', p), st('Find what changed', f'{q0} to {n(q1)}: it is', '', wt, tall([(str(q0), BL), (wt, RE), (n(q1), OR)], 27, 36, 40)), st('Change the answer too', '', f'{p} {wt}', n(r))]; op, X, Y = '×', z, y; bad = f'Do not change <b>both</b> numbers. Only {q0} changed.'
        A = n(r); tl = [ex(x), bdiv(X, Y) if div else bmul(X, Y) if X == int(X) and X <= 12 else bmul(Y, X) if Y <= 12 else fm(X, [f'× {n(Y)}'], '?'), fm(g(Dc(X)), [f'{op} {n(Y)}'], '?')]
        s = G('Use a × fact to divide' if div else 'Use a × fact', f'Use {{b:{f}}}. Find {{o:{x}}}.', ss, A, [f'{x} = ?', A, f'{x} = {A}.'], tl, ('I look at what changed. / I do the same to the answer.', f'{x} = [{A}].'), (['Write the fact on a card.', f'Write {x} under it.', 'Circle the number that changed.'], [f'Write {f}.', f'Write {x} under it.', 'Show what changed. Change the answer too.']), [tall([(f, BL), (f'{x} = ?', OR)], 27, 54, 50), tall([(f, BL), (f'{x} = {A}', '#111', 1)], 26, 54, 50)], bad, f'“I know {f}. So {x} = {A}.”')
        s.how[1] = s.how[1].replace('changed:', 'changed: ' + (f'{p} to {n(N_)} is' if div else f'{q0} to {n(q1)} is')); s.cards[1] = (s.cards[1][0], s.cards[1][1] + ' {y:' + re.search(r'\[\[(.*?)\]\]', s.how[1])[1] + '}.', s.cards[1][2]); return s
    return mk
def kf1(l):
    def mk(i):
        a = l.r.choice([12, 15, 25, 35, 45, 75, 85, 24, 48]) if i < 5 else l.r.choice([125, 150, 225, 250, 115]); b = l.R(4, 11); up = i % 2 == 0 or i == 3; c = b + 1 if up else b - 1; p, r = a * b, a * c; op = '+' if up else M; f = f'{a} × {b} = {n(p)}'
        return G('1 more group or 1 less', f'Use {{b:{f}}}. Find {{o:{a} × {c}}}.', [st('Find what changed', f'{b} groups to {c} groups: 1', '', 'more' if up else 'less', equal_bar(c if up else b, a, r if up else p, q='w') if max(b, c) <= 7 else tall([(f'{b} groups', BL), (f'{c} groups', OR)], 28, 54, 48)), st('Find 1 group', f'Each group is {a}.', '', str(a), tall([(f'1 group = {a}', '#111', 1)], 28, 76)), st('Change the total', 'Add 1 group.' if up else 'Take away 1 group.', f'{n(p)} {op} {a}', n(r))], n(r), [f'{a} × {c} = ?', n(r), f'{a} × {c} = {n(r)}.'], [bar1(op, p, a), ex(f'{a} × {c}'), bmul(c, a)], (f'{c} groups is 1 {"more" if up else "less"} than {b} groups. / Each group is {a}.', f'{n(p)} {op} {a} = [{n(r)}].'), ([f'Make {b} cards. Write {a} on each card.', f'{"Add" if up else "Take away"} 1 card.', 'Find the new total.'], [f'Draw a bar with {b} parts of {a}.', f'{"Draw" if up else "Cross out"} 1 part.', 'Find the new total.']), [tall([(f, BL), (f'{a} × {c} = ?', OR)], 27, 54, 50), tall([(f, BL), (f'{n(p)} {op} {a} = {n(r)}', '#111', 1)], 26, 54, 50)], f'Do not {"add" if up else "take away"} 1. One <b>group</b> is {a}.', f'“{b} groups is {n(p)}. {c} groups is {n(r)}.”')
    def fix(i):
        s = mk(i)
        if s: w = s.how[0].split('[[')[1]; s.how[0] = f'Find what changed: 1 group [[{w}'; s.cards[0] = (s.cards[0][0], s.cards[0][1] + ' {y:' + w[:-2] + '}.', s.cards[0][2])
        return s
    return fix

# ------------------------------------------------------------------ two patterns, ordered pairs
def tab(A, B, x='A', y='B', q=None, hi=None):
    """two rows of terms; q = (row, column) with a ?"""
    m = len(A); w = 178 / m; o = ''
    for j, (t, L, c, f) in enumerate(((x, A, BL, LB), (y, B, OR, LO))):
        Y = 28 + j * 44; o += tx(16, Y + 27, t, 21, c)
        for k, v in enumerate(L): u = q == (j, k); s = '?' if u else str(v); o += rect(34 + k * w, w, Y, 40, YE if u or hi == k else f, s, '#111' if u or hi == k else c, min(20, w / max(1, len(s)) * 1.5))
    return o
def sq1(l):
    def mk(i):
        d = l.R(3, 10) if i < 4 else l.R(11, 26); m = 5; s0 = 0 if i < 5 else l.R(1, 10); L = [s0 + d * k for k in range(m)]; an = ', '.join(map(str, L)); J = ''.join(box(4 + k * 43, 62, 38, 36, str(v), LB, BL, 18) + (tx(24 + k * 43, 48, f'+ {d}', 15, RE) if k else '') for k, v in enumerate(L))
        return S(name='Write a pattern', T=f'A pattern starts at {{b:{s0}}}. The rule is {{o:add {d}}}. Write the first {m} terms.', how=[f'Write the start: [[{s0}]]', f'Add the rule: {s0} + {d} = [[{L[1]}]]', f'Write {m} terms: {s0}, {L[1]}, [[{L[2]}]], [[{L[3]}]], [[{L[4]}]]'], a=an, sum=[f'{L[3]} + {d} = ?', str(L[4]), f'The first {m} terms are {an}.'], tools=[nl(s0, L[4], d, *[(L[k], L[k + 1], f'+{d}') for k in range(4)], labels='all'), badd(L[3], d)], say=(f'I start at {s0}. / I add {d} each time.', f'The terms are [{an}].'), cv=([f'Put {s0} on a card.' , f'Add {d} each time. Make a new card.', f'Stop at {m} cards.'], ['Draw a number line.', f'Start at {s0}.', f'Draw 4 jumps of {d}.']), figs=[box(4, 62, 38, 36, str(s0), LB, BL, 18) + ''.join(box(4 + k * 43, 62, 38, 36, '?', YE) + tx(24 + k * 43, 48, f'+ {d}', 15, RE) for k in range(1, 5)), J],
                 cards=[('Write the start', f'The first term is {{b:{s0}}}.', box(82, 50, 56, 46, str(s0), LB, BL, 26)), ('Add the rule', f'{s0} + {d} = {L[1]}. {L[1]} + {d} = {L[2]}.', ''.join(box(20 + k * 66, 58, 50, 42, str(v), LB, BL, 22) + (tx(45 + k * 66 - 33, 44, f'+ {d}', 17, RE) if k else '') for k, v in enumerate(L[:3]))), ('Write 5 terms', f'{{y:{an}}} {{g:✓}}', J)], bad=f'{s0} is the <b>first</b> term. Do not start with {L[1]}.', sy=f'“Start at {s0}. Add {d} each time.”')
    return mk
def two(l, given=False):
    def mk(i):
        a = l.R(2, 6) if i < 4 else l.R(3, 10); k = l.R(2, 5) if i < 4 else l.R(3, 8); b = a * k; m = 4; A, B = [a * j for j in range(m)], [b * j for j in range(m)]; H = f'Pattern A: start at 0, add {{b:{a}}}. Pattern B: start at 0, add {{o:{b}}}.'
        if b > 50: return
        if given:
            j = l.R(4, 10); t, r = a * j, b * j; an = str(r)
            s = G('Use 1 pattern to find the other', f'{H} A term in A is {{r:{t}}}. Find the term in the same place in B.', [st('Compare', f'Add {a} and add {b}.', f'{b} ÷ {a}', k, tab(A, B)), st('Multiply', f'Each B term is {k} times the A term.', f'{t} × {k}', r), st('Write the term', f'A is {t}. B is', '', an, tall([(f'A: {t}', BL), (f'× {k}', RE), (f'B: {r}', '#111', 1)], 27, 36, 40))], an, [f'{t} × {k} = ?', an, f'The term in B is {r}.'], [bmul(k, t), rtab(f'× {k}', t), col('×', t, k) if t > 9 else ex(f'{t} × {k}')], (f'{b} is {k} times {a}. / So each B term is {k} times the A term.', f'{t} × {k} = [{r}].'), ([f'Make a tower of {a} and a tower of {b}.', 'Compare the 2 towers.', f'Make the A term {k} times as big.'], ['Draw a table with rows A and B.', 'Fill in the first terms.', f'Write × {k} from A to B.']), [tab(A, B), tall([(f'A: {t}', BL), (f'× {k}', RE), (f'B: {r}', '#111', 1)], 27, 34, 40)], f'Do not add {b - a}. Each B term is {k} <b>times</b> the A term.', f'“B is {k} times A. {t} times {k} is {r}.”', key=(a, b, j)); s.how[2] = f'Write: B is [[{r}]]'; s.cards[2] = ('Write', f'A is {t}. B is {{y:{r}}}. {{g:✓}}', s.cards[2][2]); return s
        an = f'{k} times'
        return S(name='Compare 2 patterns', T=f'{H} How many times as large as the A term is the B term?', pic=tab(A, B) if i == 1 else None, how=[f'Fill in the table', f'Look at 1 column: [[{a}]], [[{b}]]', f'Compare: {b} is [[{an}]] {a}'], a=an, sum=[f'{b} ÷ {a} = ?', str(k), f'Each B term is {an} the A term.'], tools=[rtab(f'× {k}', *A[1:]) if 0 else fm(b, [f'÷ {a}'], '?'), bdiv(b, a), ex(f'{b} ÷ {a}')], key=('cmp', a, b), say=('I write both patterns. / I compare the terms in the same place.', f'Each B term is [{an}] the A term.'), cv=([f'Make towers of {a}, {2 * a} and {3 * a}.', f'Make towers of {b}, {2 * b} and {3 * b} next to them.' if b < 12 else f'Write {b}, {2 * b} and {3 * b} next to them.', 'Compare the same places.'], ['Draw a table with rows A and B.', 'Write the first 4 terms.', 'Compare each column.']), figs=[tab(A, B, q=(1, 3)), tab(A, B, hi=1)],
                 cards=[('Fill in the table', f'A: add {{b:{a}}}. B: add {{o:{b}}}. Write 4 terms.', tab(A, B)), ('Look at 1 column', f'Look at {a} and {b}. They are in the <b>same place</b>.', tab(A, B, hi=1)), ('Compare', f'{b} is {{y:{k} times}} {a}. It is true for {2 * a} and {2 * b} too. {{g:✓}}', tall([(f'{a} × {k} = {b}', BL, 1), (f'{2 * a} × {k} = {2 * b}', OR)], 27, 54, 48))], bad=f'Do not say “{b - a} more”. That is true for 1 column only.', sy=f'“Each B term is {k} times the A term.”')
    return mk
NTH = ['', '1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th']
def prs(l, nth=False):
    def mk(i):
        a, b = l.R(1, 6), l.R(2, 10) if i < 5 else l.R(6, 16); m = 4; A, B = [a * j for j in range(m)], [b * j for j in range(m)]; H = f'Pattern x: start at 0, add {{b:{a}}}. Pattern y: start at 0, add {{o:{b}}}.'
        if a == b: return
        if nth:
            j = [3, 3, 3, 4, 4, 5, 5, 4][i]; x, y = a * (j - 1), b * (j - 1); an = f'({x}, {y})'; A, B = [a * t for t in range(j)], [b * t for t in range(j)]
            return S(name='Find 1 pair', T=f'{H} Write the {NTH[j]} ordered pair.', pic=tab(A, B, 'x', 'y') if i == 1 else None, how=[f'Fill in the table: stop at column [[{j}]]', f'Look at column {j}: x is [[{x}]], y is [[{y}]]', f'Write the pair: [[{an}]]'], a=an, sum=[f'{j - 1} × {b} = ?', str(y), f'x is {x} and y is {y}. The {NTH[j]} pair is {an}.'], tools=[bmul(j - 1, b), nl(0, y, b, *[(b * t, b * t + b, f'+{b}') for t in range(j - 1)], labels='all')], key=(a, b, j), say=(f'I find the {NTH[j]} term in each pattern. / I write x first.', f'The {NTH[j]} pair is [{an}].'), cv=(['Write the 2 patterns on 2 strips.', 'Put y under x.', f'Point to column {j}.'], ['Draw a table with rows x and y.', f'Fill in {j} columns.', f'Circle column {j}.']), figs=[tab(A, B, 'x', 'y'), tab(A, B, 'x', 'y', hi=j - 1) ],
                     pre=f'Pattern x: start at 0, add {a}. Pattern y: start at 0, add {b}. ', claim=lambda z: f'the {NTH[j]} pair = {z}', v=an, w=f'({y}, {x})' if i % 2 or i == 0 else f'({x + a}, {y + b})', why='wrote y first' if i % 2 or i == 0 else f'wrote the {NTH[j + 1]} pair', fix='x comes first.' if i % 2 or i == 0 else 'The 1st pair is (0, 0).',
                     cards=[('Fill in the table', f'x: add {{b:{a}}}. y: add {{o:{b}}}. Stop at column {j}.', tab(A, B, 'x', 'y')), (f'Look at column {j}', f'x is {{b:{x}}}. y is {{o:{y}}}.', tab(A, B, 'x', 'y', hi=j - 1)), ('Write the pair', f'x first, then y: {{y:{an}}}. {{g:✓}}', tall([('(x, y)', BL), (an, '#111', 1)], 34, 54, 52))], bad=f'({y}, {x}) is <b>not</b> right. x comes first.', sy=f'“x is {x}. y is {y}. The pair is {x}, {y}.”')
        an = ', '.join(f'({x}, {y})' for x, y in zip(A, B))
        return S(name='Write the ordered pairs', T=f'{H} Write the first 4 ordered pairs.', pic=tab(A, B, 'x', 'y') if i == 1 else None, how=[f'Write both patterns: x stops at [[{A[3]}]], y at [[{B[3]}]]', f'Look at 1 column: [[({A[1]}, {B[1]})]]', f'Write every pair: (0, 0), [[({A[1]}, {B[1]})]], [[({A[2]}, {B[2]})]], [[({A[3]}, {B[3]})]]'], a=an, sum=[f'3 × {b} = ?', str(B[3]), f'The pairs are {an}.'], tools=[bmul(3, b), nl(0, B[3], b, *[(b * t, b * t + b, f'+{b}') for t in range(3)], labels='all')], key=(a, b), say=('I write the x terms. I write the y terms. / Each column makes 1 pair.', f'The last pair is [({A[3]}, {B[3]})].'), cv=(['Write the 2 patterns on 2 strips.', 'Put y under x.', 'Read each column: x, then y.'], ['Draw a table with rows x and y.', 'Fill in 4 columns.', 'Write a pair for each column.']), figs=[tab(A, ['0', '?', '?', '?'], 'x', 'y'), tab(A, B, 'x', 'y') + tx(110, 128, '', 10)],
                 cards=[('Write both patterns', f'x: add {{b:{a}}}. y: add {{o:{b}}}. Write 4 terms.', tab(A, B, 'x', 'y')), ('Look at 1 column', f'The 2nd column is {{b:{A[1]}}} and {{o:{B[1]}}}. The pair is ({A[1]}, {B[1]}).', tab(A, B, 'x', 'y', hi=1)), ('Write every pair', f'x is always first. {{g:✓}}', tall([(f'(0, 0), ({A[1]}, {B[1]}),', '#111'), (f'({A[2]}, {B[2]}), ({A[3]}, {B[3]})', '#111')], 25, 54, 44))], bad=f'Do not write ({B[1]}, {A[1]}). <b>x comes first</b>.', sy=f'“x is {A[1]} and y is {B[1]}. The pair is {A[1]}, {B[1]}.”')
    return mk

K6, K7 = [6, 5, 5, 6, 6, 6, 6, 6], [7, 6, 7, 7, 7, 7, 7, 7]
D = {
    'g5-add-and-subtract-integers': lambda l: l.done(l.T3(cols(l, '+'), exit=True), l.T3(cols(l, M), exit=True), l.T3(quick(l))),
    'g5-compare-and-order-any-integers': lambda l: l.done(l.T3(cmpn(l), exit=True), l.T3(ordn(l), exit=True), l.T3(ordn(l, True))),
    'g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left': tens,
    'g5-number-line-to-10000000': lambda l: l.done(l.T3(nlv(l), exit=True), l.T3(nlm(l), exit=True), l.T3(nlh(l))),
    'g5-numbers-to-1000000': lambda l: l.done(l.T3(pv_val(l, K6), exit=True), l.T3(pv_exp(l, K6)), l.T3(pv_make(l, K6), exit=True)),
    'g5-numbers-to-10000000': lambda l: l.done(l.T3(pv_val(l, K7), exit=True), l.T3(pv_part(l, K7), exit=True), l.T3(pv_make(l, K7))),
    'g5-read-and-write-numbers-to-10000000': lambda l: l.done(l.T3(words(l), exit=True), l.T3(words(l, True), exit=True), l.R3(lambda i, m=words(l): m([3, 3, 4, 6, 3, 6, 7, 7][i]))),
    'g5-round-any-integer': lambda l: rounding(l, 0),
    'g5-negative-numbers': lambda l: l.done(l.T3(cross(l), exit=True), l.T3(ncmp(l)), l.T3(nst(l), exit=True)),
    'g5-mental-calculations-and-estimation': lambda l: l.done(l.T3(split(l), exit=True), l.T3(adjust(l)), l.T3(est(l), exit=True)),
    'g5-reason-from-known-facts': lambda l: l.done(l.T3(kf(l, False)), l.T3(kf(l, True), exit=True), l.T3(kf1(l), exit=True)),
    'g5-generate-two-sequences-using-two-different-rules': lambda l: l.done(l.T3(sq1(l), exit=True), l.T3(two(l)), l.T3(two(l, True), exit=True)),
    'g5-form-ordered-pairs-from-corresponding-terms': lambda l: l.done(l.T3(prs(l), exit=True), l.T3(prs(l, True), exit=True), l.R3(prs(l, True))),
}
def lessons():
    out = run(D)
    for x in out.values():
        for p in [p for t in x['types'] for p in t['finish'] + t['own']] + x['exit']:
            if p['how'][0].startswith('Solve: '): p['how'][0] = p['how'][0].replace('Solve: ', 'Solve it yourself: ') if len(p['how'][0]) < 40 else 'Solve it yourself: ' + re.search(r'\[\[.*?\]\]', p['how'][0])[0]
    return out


# ------------------------------------------------------------------ the skill pages (skill.py): new problems for each type
def skill_more():
    k = len(NLV); NLV.extend([(0, 1000000, 4), (0, 2000000, 10), (0, 4000000, 5), (5000000, 6000000, 4), (0, 6000000, 10), (0, 8000000, 4), (1000000, 3000000, 10), (0, 3000000, 5), (7000000, 8000000, 5), (6000000, 10000000, 4)])
    f = nlv(None); T = [prob(f(i)) for i in range(k, len(NLV))]; del NLV[k:]
    return {'g5-number-line-to-10000000': [T, [], []]}
