"""Mastery Practice: mental work with whole numbers, Grades 3 and 4: shift a place, check, quick subtraction, estimate, compare, missing
numbers, inverse, and stories with 2 steps. Each kind of problem is a function that returns a G (gc_base) or None."""
from gc_base import *
from gc_place import More, brk

SG = {'+': '+', '-': M, '×': '×', '÷': '÷'}
def ex(a, o, b): return f'{c(a)} {SG[o]} {c(b)}'
def val(a, o, b): return {'+': lambda: a + b, '-': lambda: a - b, '×': lambda: a * b, '÷': lambda: a // b}[o]()
def cvs(a, o, b):
    return ([f'Make {c(a)} with place value counters.', f'{"Add" if o == "+" else "Take away"} {c(b)}. Exchange if you need to.', 'Read the number.'], [f'Draw a bar with 2 parts.', f'Write {c(a)} and {c(b)} on it.', 'Put ? on the part you do not know.'])
def rn(x, u): return (x + u // 2) // u * u


# ------------------------------------------------------------------ 3,825 + 400
class Sh(More):
    def __init__(s, n, k, e, up): More.__init__(s, n, e, up); s.k = k; s.t = k * 10 ** e; s.r = n + s.t if up else n - s.t; s.a = c(s.r); s.e = ex(n, '+' if up else '-', s.t); s.title = 'Add in one place' if up else 'Subtract in one place'
    q = False
    def ok(s): return s.r >= 10 ** s.p and s.r < 10000 and s.n // 10 ** s.p >= 1
    def cross(s): return s.n // 10 ** (s.p + 1) != s.r // 10 ** (s.p + 1)
    def text(s): return s.e + ' ='
    def fill(s, v): return f'{s.e} = {v}'
    def right_(s): return s.fin()
    def u_(s): return 10 ** s.p
    def how(s): N = pn(s.p); q = s.n // s.u_(); return [f'Find the place: {c(s.t)} is [[{s.k}]] {pn(s.p, s.k)}', f'{"Add" if s.up else "Subtract"} in that place: {c(q)} {s.S} {s.k} = [[{c(s.r // s.u_())}]] {N}', f'Write the number: [[{s.a}]]']
    def say(s): return f'{c(s.t)} is {s.k} {pn(s.p, s.k)}. / I count in {pn(s.p)}.'
    def cv(s): return ([f'Make {c(s.n)} with place value counters.', f'{"Add" if s.up else "Take away"} {s.k} counter{"s" * (s.k > 1)} of {c(s.u_())}.', 'Exchange if you need to. Read the number.'], ['Draw a place value chart.', f'Write {c(s.n)}.', f'Change the {pn(s.p)}.'])
    def cards(s):
        H = s.ch(); N = pn(s.p); q, w = s.n // s.u_(), s.r // s.u_()
        return [('Find the place', f'{c(s.t)} is {{o:{s.k} {pn(s.p, s.k)}}}. Look at the {{y:{N}}}.', row(s.n, 50, 50, {s.p: BL}, (s.p,))), (f'{"Add" if s.up else "Subtract"} in that place', f'{{b:{c(q)} {N}}} {s.S} {{o:{s.k}}} = {{r:{c(w)} {N}}}.', lines((f'{c(q)} {N}', BL), (f'{s.S} {s.k} {pn(s.p, s.k)}', OR), (f'{c(w)} {N}', RE), z=22, y=38, g=42)), ('Write the number', f'{s.e} = {{y:{s.a}}}. {{g:✓}}', s.figs()[1])], f'It is <b>not</b> {s.wrong()[0]}. {c(s.t)} is {s.k} {pn(s.p, s.k)}, not {s.k} {pn(s.p - 1, s.k)}.', f'“{c(q)} {N} {"and" if s.up else "take away"} {s.k} is {c(w)} {N}.”'
    def wrong(s): d = s.k * 10 ** (s.p - 1) if s.p else s.k * 10; return c(s.n + d if s.up else s.n - d), f'{"added" if s.up else "took away"} {s.k} {pn(s.p - 1 if s.p else 1, s.k)}, not {s.k} {pn(s.p, s.k)}'


# ------------------------------------------------------------------ check with the inverse
def chk(a, o, b, right=False):
    r = val(a, o, b); i = '-' if o == '+' else '+'; e = ex(a, o, b); u = 'subtract' if o == '+' else 'add'; A = c(a); B = c(b); R = c(r); ds = [x for x in zip(str(a)[::-1], str(b)[::-1])]
    f = (barn([a, b], r, None if False else 0), barn([a, b], r)) if o == '+' else (barn([r, b], a, 'w', C=(LB, LO)), barn([r, b], a))
    k = dict(title='Check an addition' if o == '+' else 'Check a subtraction', e=e, T=[bar(i, r, b), col(i, r, b), pw(max(a, r), [b, '?'] if i == '-' else ['?', b] if 0 else [r, b], a) if i == '-' else pw('?', [r, b], a), jump(i, r, b)][:3 if r < 3000 else 2] + ([] if r < 3000 else [dict(k='base10', a=r, b=b, op=i)] if max(a, r) < 10000 and 0 else []),
             y=f'{"Subtraction undoes addition" if o == "+" else "Addition undoes subtraction"}. / I {u} the same number.', v=cvs(r, i, b), f=f, Q=f'{r} {SG[i]} {b} = ?', A=A,
             C=[('Start with the answer', f'The answer is {{b:{R}}}. The inverse of {SG[o]} is {{y:{SG[i]}}}.', f[0]), ('Do the inverse', f'{u.capitalize()} the same number: {{o:{B}}}.', L3(f'{R} {SG[i]} {B}', (f'= {A}', '#111', 1))), ('Compare', f'We are back at {{y:{A}}}. So {R} is right. {{g:✓}}', L3((e, '#111'), (f'= {R} ✓', GR)))],
             bad=f'Do not do the same sum again. Use the <b>inverse</b>: {u}.', si=f'“{R} {"take away" if o == "+" else "and"} {B} is {A}. It is right.”')
    if not right:
        return G(**k, t=f'{e} = {R}<br>Check it: {u} {B}.', S=f'{e} = {R}', a=f'{R} {SG[i]} {B} = {A}', F=f'{R} {SG[i]} {B} = {A}', h=[f'Start with the answer: [[{R}]]', f'Do the inverse: {R} {SG[i]} {B} = [[{A}]]', f'Compare: is it {A} again? [[Yes]]'])
    if o == '-':
        z = int(''.join(str(abs(int(x) - int(y))) for x, y in zip(str(a), str(b).rjust(len(str(a)), '0')))); w = (c(z), 'took the smaller digit from the bigger digit') if z != r else None
        if r <= 0: return None
    else:
        cs = [i_ for i_, (x, y) in enumerate(ds) if int(x) + int(y) > 9]; w = (c(r - 10 ** (cs[0] + 1)), f'did not add the extra {pn(cs[0] + 1, 1)}') if len(cs) else None
    if not w: return None
    k['T'] = [bar(o, a, b), col(o, a, b), jump(o, a, b)]; k['Q'] = f'{a} {SG[o]} {b} = ?'; k['A'] = R; k['f'] = (f[0] if 0 else barn([a, b], r, 'w') if o == '+' else barn([b, r], a, 1), L3((f'{R} {SG[i]} {B}', BL), (f'= {A}', GR, 1)))
    k['title'] = 'Check'; k['v'] = cvs(a, o, b)
    X = c(val(int(w[0].replace(',', '')), i, b)); z = min(22, 118 / max(len(X), len(A)) / .56); vs_ = lambda y, v, cl: hl(84, y - 26, 104, 36) + tx(136, y, v, round(z, 1), cl)
    return G(**k, a=R, w=w, sv=lambda v: f'Do the inverse: {v} {SG[i]} {B} = [[{c(val(int(v.replace(",", "")), i, b))}]]', fix='Then solve it again.', cmp_=f'Compare with {A}',
             R3={0: ('Do the inverse', f'Start with Omar’s answer, {{b:{w[0]}}}. {u.capitalize()} {{o:{B}}}.', svg(140, L3(f'{w[0]} {SG[i]} {B}', (f'= {X}', RE, 1)))), 1: (f'Compare with {A}', f'We are at {{r:{X}}}, not at {{b:{A}}}. So {w[0]} is not right.', svg(140, tx(6, 52, 'We got', 16, a='start') + vs_(52, X, RE) + tx(6, 110, 'Start', 16, a='start') + vs_(110, A, BL) + tx(205, 86, '✗', 26, RE)))})


# ------------------------------------------------------------------ quick ways to subtract
def hop(L, lab=None, hi=None, y=78):
    """jumps along a line, the numbers under it"""
    X = [20 + 180 * i / (len(L) - 1) for i in range(len(L))]; o = f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>'
    for i, v in enumerate(L):
        t = c(v); z = 17 if len(t) < 5 else 14.5; o += f'<path d="M{X[i]:.1f} {y - 7}v14" stroke="#222" stroke-width="2.2"/>'; x = min(max(X[i], len(t) * z * .28 + 3), 217 - len(t) * z * .28)
        if hi == i: o += hl(x - len(t) * z * .29 - 4, y + 12, len(t) * z * .58 + 8, 25)
        o += tx(round(x, 1), y + 30, t, z)
        if i: d = v - L[i - 1]; o += arc(round(X[i - 1], 1), round(X[i], 1), y - 8, True, (lab or (('+' if d > 0 else M) + c(abs(d)))) if lab != '' else '', OR)
    return o
def count_on(r):
    m = r.choice([100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 2000, 3000, 4000, 5000]); x, y = r.randrange(2, 13), r.randrange(2, 13); b, a = m - x, m + y; e = ex(a, '-', b)
    return G(title='Count on to subtract', e=e, a=c(a - b), h=[f'Jump to {c(m)}: {c(b)} + [[{x}]]', f'Jump to the end: {c(m)} + [[{y}]]', f'Add the jumps: {x} + {y} = [[{x + y}]]'], T=[nl(b, a, 1, labels='ends', jumps=[[b, m, f'+{x}'], [m, a, f'+{y}']]), bar('-', a, b), col('-', a, b)], f=(hop([b, m, a], '?'), hop([b, m, a])),
             y='The numbers are close. / I count on.', v=([f'Write {c(b)}, {c(m)} and {c(a)} on 3 cards.', f'Count on from {c(b)} to {c(m)}.', f'Count on to {c(a)}. Add the 2 jumps.'], ['Draw a number line.', f'Mark {c(b)}, {c(m)} and {c(a)}.', 'Write the 2 jumps. Add them.']),
             C=[(f'Jump to {c(m)}', f'Start at {{b:{c(b)}}}. Jump to {{y:{c(m)}}}: {{o:{x}}}.', hop([b, m])), ('Jump to the end', f'Jump from {{y:{c(m)}}} to {{b:{c(a)}}}: {{o:{y}}}.', hop([b, m, a])), ('Add the jumps', f'{{o:{x}}} + {{o:{y}}} = {{y:{x + y}}}. {{g:✓}}', L3((f'{x} + {y}', OR), (f'= {x + y}', '#111', 1)))], bad=f'Do not stop at {x}. Add the 2 jumps.', si=f'“{x} to {c(m)}. {y} more. The answer is {x + y}.”')
def same_diff(r):
    a = r.choice([1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000]) + r.choice([0, 0, 0, 1, 2]); d = a % 1000 + 1; b = r.randrange(a // 10, a - 200); R = a - b
    if b % 10 == 0 or b % 100 < 11: return None
    e = ex(a, '-', b); A, B = a - d, b - d
    return G(title='Make both numbers smaller', e=e, a=c(R), h=[f'Take {d} from both: [[{c(A)}]] and [[{c(B)}]]', f'Subtract: {ex(A, "-", B)} = [[{c(R)}]]', f'Write the answer: {e} = [[{c(R)}]]'], T=[col('-', a, b), bar('-', a, b), jump('-', a, b)], f=(bar2(a, b, q=1), bar2(A, B)),
             y=f'I take {d} from both numbers. / The difference stays the same.', v=([f'Cut 2 strips: {c(a)} and {c(b)}.', f'Cut {d} from each strip.', 'The extra part is still the same.'], [f'Draw 2 bars: {c(a)} and {c(b)}.', f'Take {d} from both bars.', 'Subtract the new numbers.']),
             C=[(f'Take {d} from both', f'{{b:{c(a)}}} is now {{b:{c(A)}}}. {{o:{c(b)}}} is now {{o:{c(B)}}}.', ec(36, (c(a), BL), (f' {M} ', '#111'), (c(b), OR)) + arr(70, 46, 70, 86) + arr(154, 46, 154, 86) + tx(46, 72, f'{M}{d}', 18, RE) + tx(180, 72, f'{M}{d}', 18, RE) + ec(112, (c(A), BL), (f' {M} ', '#111'), (c(B), OR))), ('Subtract', 'Now there is no exchange.', L3((c(A), BL), (f'{M} {c(B)}', OR), (f'= {c(R)}', '#111', 1))), ('Write the answer', f'The difference is the same: {{y:{c(R)}}}. {{g:✓}}', L3(e, (f'= {c(R)}', '#111', 1)))], bad='Take the <b>same</b> number from both. Do not change only one.', si=f'“{d} less and {d} less. The difference is the same.”')
def near_round(r, o='-', big=False, hard=False):
    m = r.choice([1000, 2000, 3000, 4000] if big else [100, 100, 200, 300, 1000]); d = 1 if not hard else 2; b = m - d; a = r.randrange(b + 120, 9000 if m > 999 else 5000)
    if a % 100 < 5 or a % 10 == 0: return None
    if o == '+' and a % 1000 > 890: return None
    R = val(a, o, b); t = val(a, o, m); e = ex(a, o, b); w = 'add' if o == '+' else 'subtract'; W = w.capitalize(); back = '-' if o == '+' else '+'; much = f'{d} too many'
    return G(title='Round, then fix', e=e, a=c(R), h=[f'Round it: {c(b)} is about [[{c(m)}]]', f'Use {c(m)}: {ex(a, o, m)} = [[{c(t)}]]', f'Fix it: {ex(t, back, d)} = [[{c(R)}]]'], T=[jump(o, a, b), bar(o, a, b), col(o, a, b)], f=(hop([a, t] if o == '+' else [t, a], ('+' if o == '+' else M) + c(m)), L3((f'{ex(a, o, m)} = {c(t)}', BL), (f'{ex(t, back, d)} = {c(R)}', '#111', 1))),
             y=f'{c(b)} is close to {c(m)}. / I {w} {c(m)}, then I fix it.', v=([f'Make {c(a)} with place value counters.', f'{"Add" if o == "+" else "Take away"} {c(m)}.', f'{"Take away" if o == "+" else "Put back"} {d}.'], ['Draw a number line.', f'Jump {c(m)} {"on" if o == "+" else "back"} from {c(a)}.', f'Jump {d} {"back" if o == "+" else "on"}.']),
             C=[('Round it', f'{{o:{c(b)}}} is {d} less than {{y:{c(m)}}}.', L3((c(b), OR), (f'≈ {c(m)}', '#111', 1))), (f'Use {c(m)}', f'{{b:{c(a)}}} {SG[o]} {{y:{c(m)}}} = {{b:{c(t)}}}.', L3((ex(a, o, m), BL), (f'= {c(t)}', BL))), ('Fix it', (f'We added {much}. Take away {d}: ' if o == '+' else f'We took {much}. Give back {d}: ') + f'{{y:{c(R)}}}. {{g:✓}}', L3((f'{ex(t, back, d)}', '#111'), (f'= {c(R)}', '#111', 1)))], bad=(f'Do not add {d} more. We added too many.' if o == '+' else f'Do not take {d} more. We took too many.'), si=f'“{W} {c(m)}. Then {"take away" if o == "+" else "add"} {d}.”',
             w=(c(val(t, o, d)), f'{"added" if o == "+" else "took away"} {d} more, but had to {"take away" if o == "+" else "add"} {d}'), sv=lambda v: f'Solve it yourself: {ex(a, o, m)} {SG[back]} {d} = [[{c(R)}]]', fix='Think: too many or not enough?')


# ------------------------------------------------------------------ estimate
def est(a, o, b, u, story=None, right=False):
    A, B = rn(a, u), rn(b, u); E = val(A, o, B); R = val(a, o, b); e = ex(a, o, b)
    if A == a or B == b or E <= 0 or B == 0 or min(a, b) < u // 2 + 1 or R <= 0: return None
    W = 'Add' if o == '+' else 'Subtract'; f = (L3((c(a), BL), (f'{SG[o]} {c(b)}', OR)), L3((ex(A, o, B), '#111'), (f'= {c(E)}', '#111', 1)))
    k = dict(title='Estimate a sum' if o == '+' else 'Estimate a difference', e=e, h=[f'Round {c(a)}: [[{c(A)}]]', f'Round {c(b)}: [[{c(B)}]]', f'Estimate: {ex(A, o, B)} = [[{c(E)}]]'], T=[bar(o, A, B), jump(o, A, B), dict(k='rounding', n=a, to=u) if 0 else col(o, A, B)], f=f, Q=f'{A} {SG[o]} {B} = ?', A=c(E),
             y=f'I round both numbers. / Then I {W.lower()}.', v=(['Write each number on a card.', f'Find the nearest {c(u)} for each card.', f'{W} the 2 new numbers.'], ['Draw a number line for each number.', f'Circle the nearest {c(u)}.', f'{W} the 2 new numbers.']),
             C=[(f'Round {c(a)}', f'{{b:{c(a)}}} is nearest to {{y:{c(A)}}}.', L3((c(a), BL), (f'≈ {c(A)}', '#111', 1))), (f'Round {c(b)}', f'{{o:{c(b)}}} is nearest to {{y:{c(B)}}}.', L3((c(b), OR), (f'≈ {c(B)}', '#111', 1))), ('Estimate', f'{W}: {ex(A, o, B)} = {{y:{c(E)}}}. The exact answer is close. {{g:✓}}', f[1])], bad='Round first. Then ' + W.lower() + '. Do not round the answer.', si=f'“About {c(A)} {"and" if o == "+" else "take away"} about {c(B)} is about {c(E)}.”')
    if right:
        if o == '+': w = a + b * 10; why = 'did not line up the places'
        else: w = a + b; why = 'added, but had to subtract'
        return G(**k, a=c(R), w=(c(w), why), sv=lambda v: f'Estimate and solve: about [[{c(E)}]], exact [[{c(R)}]]', fix='The estimate shows it.', R3={0: ('Estimate and solve', f'About: {ex(A, o, B)} = {{y:{c(E)}}}. Exact: {{b:{c(R)}}}. They are close.', svg(140, tx(110, 28, ex(A, o, B), 21) + tx(110, 58, f'about {c(E)}', 21) + f'<path d="M20 72H200" stroke="#999"/>' + tx(110, 98, e, 21, BL) + tx(110, 128, f'= {c(R)}', 21, BL))), 1: ('Compare', f'Omar’s answer is not close to {{y:{c(E)}}}. The {{y:answers}} do not match.', None)}) if set(k.update(T=[col(o, a, b), bar(o, a, b), jump(o, a, b)], Q=f'{a} {SG[o]} {b} = ?', A=c(R)) or [1]) else None
    if story: return G(**{**k, 'title': 'Estimate in a story'}, t=story[0].replace('{a}', f'{{b:{c(a)}}}').replace('{b}', f'{{o:{c(b)}}}') + ' {y:' + story[1] + '} ' + f'Round to the nearest {c(u)}.', a=(f'QR {c(E)}' if story[2] == 'QR' else f'{c(E)} {story[2]}'), F=f'{ex(A, o, B)} = {c(E)}', u=1, q=True)
    return G(**k, t=f'Estimate {e}.<br>Round to the nearest {c(u)}.', S=f'{e}, nearest {c(u)}', a=c(E), F=f'{ex(A, o, B)} = {c(E)}')
ES = [('A school has {a} books. It buys {b} more.', 'Estimate how many books that is.', 'books', '+'), ('A shop has {a} pens. It sells {b}.', 'Estimate how many pens are left.', 'pens', '-'), ('A zoo has {a} visitors on Friday and {b} on Saturday.', 'Estimate how many visitors that is.', 'visitors', '+'), ('A phone costs QR {a}. A bag costs QR {b}.', 'Estimate the total cost.', 'QR', '+'),
      ('A farm has {a} eggs. It sells {b}.', 'Estimate how many eggs are left.', 'eggs', '-'), ('{A} walks {a} steps. {B} walks {b} steps.', 'Estimate how many steps that is together.', 'steps', '+'), ('A bakery makes {a} rolls. {b} rolls are sold.', 'Estimate how many rolls are left.', 'rolls', '-')]


# ------------------------------------------------------------------ compare 2 calculations
def cmpc(o, a, b, a2, b2):
    x, y = val(a, o, b), val(a2, o, b2)
    if (a == a2) == (b == b2) or min(x, y) <= 0: return None
    S = '<' if x < y else '>'; e1, e2 = ex(a, o, b), ex(a2, o, b2); st = a == a2; p, q = (b, b2) if st else (a, a2); lo = '<' if p < q else '>'; J = lambda v: (f'{{b:{c(v)}}}')
    how = [f'Find what is the same: [[{c(a if st else b)}]]', f'Look at the other number: {c(p)} [[{lo}]] {c(q)}', f'Write the sign: {e1} [[{S}]] {e2}']
    ln = lambda y, a_, b_, h=1: ec(y, (c(a_), BL, *[1] * (st and h)) if st else (c(a_), OR), (f' {SG[o]} ', '#111'), (c(b_), OR) if st else (c(b_), BL, *[1] * h), z=23)
    pic = lambda q_: ln(36, a, b, q_) + tx(110, 78, '○' if q_ else S.replace('<', '&lt;').replace('>', '&gt;'), 30, RE) + ln(118, a2, b2, q_)
    why = ('More is added, so the sum is {y:greater}.' if o == '+' else 'When we take away {r:less}, {y:more is left}.') if st else 'The bigger start gives the {y:greater} answer.'
    g = G(title='Compare 2 sums' if o == '+' else 'Compare 2 differences', e=f'{e1} and {e2}', t=f'Write <, > or =. <br>{e1} ___ {e2}', S=f'{e1} and {e2}', a=f'{e1} {S} {e2}', h=how, T=[dict(k='barmodel', mode='compare', a=x, b=y), nl(*nice(x, y), labels='ends', marks=[x, y])], f=(pic(1), pic(0)), Q=f'Compare {c(x)} and {c(y)}.', A=f'{c(x)} {S} {c(y)}', F=f'{e1} {S} {e2}', q=False,
             y='One number is the same. / I look at the other number.', v=(['Write each calculation on a strip.', 'Fold back the number that is the same.', 'Compare the other 2 numbers.'], ['Draw 2 bars, one under the other.', 'Color the same part blue in both.', 'Look at the parts that are different.']),
             C=[('Find what is the same', f'{{b:{c(a if st else b)}}} is in both.', pic(1)), ('Look at the other number', f'{{o:{c(p)}}} is {"less" if p < q else "more"} than {{o:{c(q)}}}.', L3((f'{c(p)} {lo.replace("<", "&lt;").replace(">", "&gt;")} {c(q)}', OR))), ('Write the sign', why + ' {g:✓}', pic(0))], bad='You do not need to work out the answers.' if o == '+' or not st else f'{c(max(p, q))} is the bigger number, but it leaves <b>less</b>.', si='“Same number in both. I look at the other number.”')
    g.sy2 = ('One number is the same. / I look at the other number.', f'{e1} is [{"less" if S == "<" else "greater"}] than {e2}.'); return g
def known(o, a, b, d, first, up):
    """a known answer: one number changes by d"""
    r = val(a, o, b); a2, b2 = (a + d if up else a - d, b) if first else (a, b + d if up else b - d); 
    if min(a2, b2) <= 0: return None
    R = val(a2, o, b2); e, e2 = ex(a, o, b), ex(a2, o, b2); m = R > r; x, y = (a, a2) if first else (b, b2)
    if R <= 0: return None
    return G(title='Use an answer you know', e=e2, k=(a, b), t=f'{e} = {c(r)}<br>Use it to find {e2}.', S=f'{e} = {c(r)}, so {e2} = ?', a=c(R), h=[f'Find the change: {c(x)} is now [[{c(y)}]]', f'Think about the answer: {c(d)} [[{"more" if m else "less"}]]', f'Write the answer: {c(r)} {"+" if m else M} {c(d)} = [[{c(R)}]]'], T=[bar(o, a2, b2), col(o, a2, b2), jump('+' if m else '-', r, d)], f=(L3((f'{e} = {c(r)}', BL), (f'{e2} = ?', OR)), L3((f'{e} = {c(r)}', BL), (f'{e2} = {c(R)}', OR, 1))), Q=f'{a2} {SG[o]} {b2} = ?',
             y='Only one number changed. / I change the answer too.', v=([f'Make {c(r)} with place value counters.', f'{"Add" if m else "Take away"} {c(d)}.', 'Read the new number.'], ['Write the 2 calculations, one under the other.', 'Circle the number that changed.', f'Change the answer by {c(d)}.']),
             C=[('Find the change', f'{{b:{c(x)}}} is now {{o:{c(y)}}}. That is {{r:{c(d)} {"more" if y > x else "less"}}}.', ec(46, (c(a), BL if first else '#111', *[1] * first), (f' {SG[o]} ', '#111'), (c(b), '#111' if first else BL, *[1] * (not first))) + ec(108, (c(a2), OR if first else '#111', *[1] * first), (f' {SG[o]} ', '#111'), (c(b2), '#111' if first else OR, *[1] * (not first)))), ('Think about the answer', (f'We {"add" if o == "+" else "take away"} {{r:{c(d)} {"more" if up else "less"}}}' if not first else f'We start with {{r:{c(d)} {"more" if up else "less"}}}') + f', so the answer is {{y:{c(d)} {"more" if m else "less"}}}.', L3((c(r), BL), (f'{"+" if m else M} {c(d)}', RE))), ('Write the answer', f'{c(r)} {"+" if m else M} {c(d)} = {{y:{c(R)}}}. {{g:✓}}', L3((e2, OR), (f'= {c(R)}', '#111', 1)))], bad='Do not start again. Only <b>one</b> number changed.', si=f'“{c(d)} {"more" if m else "less"}. The answer is {c(R)}.”')
D_ = lambda d: abs(d) == 1
def balance(o, a, b, d):
    """36 + 45 = 35 + ___"""
    a2 = a + d; x = b - d if o == '+' else b + d; r = val(a, o, b)
    if o == "-" and D_(d) or min(a2, x) <= 0 or r <= 0 or x == b or a2 == b or x == a or a % 10 == 0 and b % 10 == 0: return None
    e = ex(a, o, b); D = abs(d); up = d > 0; w = b + d if o == '+' else b - d; X = up if o == '-' else not up
    if w <= 0: return None
    pic = lambda v: tx(110, 36, e, fit(e, 200, 25), BL) + tx(110, 70, '=', 26) + (hl(116, 88, 86, 34) if v == '?' else hl(116, 88, 86, 34)) + tx(108, 114, f'{c(a2)} {SG[o]}', fit(f'{c(a2)} {SG[o]}', 96, 25), OR, 'end') + tx(159, 114, v, fit(v, 80, 25))
    return G(title='Keep the sum the same' if o == '+' else 'Keep the difference the same', e=e, k=(a, b), t=f'{e} = {c(a2)} {SG[o]} ___', S=f'{e} = {c(a2)} {SG[o]} ?', V=lambda v: f'{e} = {c(a2)} {SG[o]} {v}', a=c(x), h=[f'Look at the first numbers: {c(a)} to {c(a2)} is {c(D)} [[{"more" if up else "less"}]]', f'Keep it equal: {c(b)} must be {c(D)} [[{"more" if X else "less"}]]', f'Write the number: {c(b)} {"+" if X else M} {c(D)} = [[{c(x)}]]'], T=[pw(r, [a2, '?'], x) if o == '+' else bar('-', a2, r), jump('+' if X else '-', b, D), bar('-', r, a2) if o == '+' else pw(a2, [r, '?'], x)], f=(pic('?'), pic(c(x))), Q=f'{b} {"+" if X else M} {D} = ?', q=False,
             y='Both sides are equal. / ' + ('One number goes up, the other goes down.' if o == '+' else 'Both numbers change the same way.'), v=([f'Make {c(a)} and {c(b)} with counters.' if o == '+' else f'Cut 2 strips: {c(a)} and {c(b)}.', f'Move {c(D)} from one group to the other.' if o == '+' else f'Make both strips {c(D)} {"longer" if up else "shorter"}.', 'The total is the same.' if o == '+' else 'The difference is the same.'], ['Draw a bar for each side.' if o == '+' else 'Draw 2 bars, one under the other.', 'Make the bars the same length.' if o == '+' else f'Change both bars by {c(D)}.', 'Find the missing number.']),
             C=[('Look at the first numbers', f'{{b:{c(a)}}} to {{o:{c(a2)}}} is {{r:{c(D)} {"more" if up else "less"}}}.', pic('?') + arr(58, 46, 62, 90) + tx(50, 74, f'{"+" if up else M}{c(D)}', 17, RE, 'end')), ('Keep it equal', (f'The sum stays the same. So {{b:{c(b)}}} must be {{r:{c(D)} {"more" if X else "less"}}}.' if o == '+' else f'The difference stays the same. So {{b:{c(b)}}} must be {{r:{c(D)} {"more" if X else "less"}}} too.'), L3((c(b), BL), (f'{"+" if X else M} {c(D)}', RE))), ('Write the number', f'{c(b)} {"+" if X else M} {c(D)} = {{y:{c(x)}}}. {{g:✓}}', pic(c(x)))], bad=('The = sign does <b>not</b> mean “write the answer here”. Both sides are equal.' if o == '+' else 'With subtraction, <b>both</b> numbers go up or both go down.'), si=f'“{c(D)} {"more" if up else "less"} here, {c(D)} {"more" if X else "less"} there.”',
             w=(c(w), ('changed both numbers the same way' if o == '+' else 'made one number go up and one go down')), sv=lambda v: f'Solve it yourself: {c(b)} {"+" if X else M} {c(D)} = [[{c(x)}]]', fix='Keep both sides equal.')


# ------------------------------------------------------------------ the inverse
def miss(kind, a, b, who=''):
    """kind: start (□ − a = b), part (a + □ = b), think"""
    if kind == 'part': r = b - a; o = '-'; x, y = b, a; t = f'{c(a)} + ___ = {c(b)}'; V = lambda v: f'{c(a)} + {v} = {c(b)}'; f = (barn([a, r], b, 1), barn([a, r], b)); why = 'I know the whole and one part, / so I subtract.'; ti = 'Find a missing part'
    elif kind == 'start': r = a + b; o = '+'; x, y = b, a; t = f'___ {M} {c(a)} = {c(b)}'; V = lambda v: f'{v} {M} {c(a)} = {c(b)}'; f = (barn([a, b], r, 'w', C=(LO, LB), K_=(OR, BL)), barn([a, b], r, C=(LO, LB), K_=(OR, BL))); why = 'The missing number is the whole, / so I add the parts.'; ti = 'Find the start number'
    else:
        up = kind == 'think+'; o = '-' if up else '+'; x, y = b, a; r = val(b, o, a); V = None; ti = 'Think of a number'; why = 'I go back. / I use the inverse.'
        t = f'{who} thinks of a number and {"adds" if up else "subtracts"} {{o:{c(a)}}}. The answer is {{b:{c(b)}}}. {{y:Find the number.}}'; f = [tx(24, 74, q_, 24 if q_ == '?' else fit(q_, 62, 20)) .replace('x="24"', 'x="36"') + arr(72, 60, 142, 60, OR) + tx(107, 48, ('+' if up else M) + c(a), fit(c(a), 64, 16), OR) + arr(142, 82, 72, 82, BL) + tx(107, 104, (M if up else '+') + c(a), fit(c(a), 64, 16), BL) + tx(182, 74, c(b), fit(c(b), 66, 20), BL) for q_ in ('?', c(r))]
    if r <= 0 or r == a: return None
    e = ex(x, o, y); W = 'Add' if o == '+' else 'Subtract'; inv = {'+': M, '-': '+'}[o]
    k = dict(title=ti, e=e, k=(kind[0], a, b), t=t, a=c(r), T=[bar(o, x, y), col(o, x, y), jump(o, x, y)], f=tuple(f), Q=f'{x} {SG[o]} {y} = ?', y=why, v=([f'Make {c(x)} with place value counters.', f'{"Add" if o == "+" else "Take away"} {c(y)}.', 'Put your answer back in the problem. Check it.'], ['Draw a bar with 2 parts.', 'Put ? on the number you do not know.', f'{W} to find it.']))
    first = {'p': 'the {y:part}', 's': 'the {y:whole}', 't': 'the {y:start}'}[kind[0]]
    h = [f'What is missing? The [[{first[7:-1]}]]', f'Use the inverse: {e} = [[{c(r)}]]', ('Check: ' if V is None else 'Put it back: ') + (f'{c(a)} + {c(r)}' if kind in ('part', 'think+') else f'{c(r)} {M} {c(a)}') + f' = [[{c(b)}]]']
    C = [('What is missing?', f'We do not know {first}.', f[0]), ('Use the inverse', f'The problem has {inv}. The inverse is {{r:{SG[o]}}}.', L3(e, (f'= {c(r)}', '#111', 1))), ('Check' if V is None else 'Put it back', ('' if V is None else 'Check: ') + f'{h[2].split(": ")[1].split(" = ")[0]} = {c(b)}. The number is {{y:{c(r)}}}. {{g:✓}}', f[1])]
    z = c(val(b, '+' if o == '-' else '-', a)) if val(b, '+' if o == '-' else '-', a) > 0 else ''
    return G(**k, V=V, S=(t.replace('___', '?') if V else None), F=None if V else f'The number is {c(r)}', h=h, C=C, bad=f'It is <b>not</b> {z}. ' + ('Subtract to find a part.' if kind == 'part' else 'The start is the biggest number, so add.' if kind == 'start' else 'Go back. Use the inverse.') if z else 'The start is the biggest number, so add.' if kind == 'start' else 'Go back. Use the inverse.', si=f'“The inverse of {"minus" if inv == M else "plus"} is {"plus" if o == "+" else "minus"}. The number is {c(r)}.”', q=not V)


# ------------------------------------------------------------------ mental: a fact I know, and jumps
def fact(o, a, b, z):
    u = 10 ** z; r = val(a, o, b); 
    if r < 1: return None
    e = ex(a * u, o, b * u); N = pn(z)
    return G(title='Use a fact you know', e=e, k=(o, frozenset((a, b)) if o == '+' else (a, b)), t=f'{a} {SG[o]} {b} = {r}<br>Find {e}.', S=f'{a} {SG[o]} {b} = {r}, so {e} = ?', a=c(r * u), h=[f'Say it in units: {c(a * u)} is [[{a}]] {pn(z, a)}', f'Use the fact: {a} {SG[o]} {b} = [[{r}]]', f'Write the number: {r} {pn(z, r)} = [[{c(r * u)}]]'], T=[bar(o, a * u, b * u), jump(o, a * u, b * u), col(o, a * u, b * u)], f=(L3((f'{a} {SG[o]} {b} = {r}', BL), (e, OR)), L3((f'{r} {pn(z, r)}', BL), (f'= {c(r * u)}', '#111', 1))), Q=f'{a * u} {SG[o]} {b * u} = ?',
             y=f'I know {a} {SG[o]} {b} = {r}. / I count in {N}.', v=([f'Take {a} counters of {c(u)}.', f'{"Add" if o == "+" else "Take away"} {b} counter{"s" * (b > 1)} of {c(u)}.', f'Count the {N}.'], ['Write the fact.', f'Write “{N}” after each number.', 'Write the number with its zeros.']),
             C=[('Say it in units', f'{{b:{c(a * u)}}} is {{b:{a} {pn(z, a)}}}. {{o:{c(b * u)}}} is {{o:{b} {pn(z, b)}}}.', L3((f'{a} {pn(z, a)}', BL), (f'{SG[o]} {b} {pn(z, b)}', OR))), ('Use the fact', f'{a} {SG[o]} {b} = {r}. So it is {{y:{r} {pn(z, r)}}}.', L3(f'{a} {SG[o]} {b} = {r}', (f'{r} {pn(z, r)}', '#111', 1))), ('Write the number', f'{r} {pn(z, r)} = {{y:{c(r * u)}}}. {{g:✓}}', L3((e, OR), (f'= {c(r * u)}', '#111', 1)))], bad=f'It is <b>not</b> {c(r * u * 10)}. Count the zeros: {r} {pn(z, r)}.', si=f'“{a} {"plus" if o == "+" else "minus"} {b} is {r}. So it is {r} {pn(z, r)}.”')
def jumps(o, a, h_, t_):
    m = val(a, o, h_); r = val(m, o, t_); b = h_ + t_; e = ex(a, o, b); W = 'Add' if o == '+' else 'Subtract'
    if r <= 0: return None
    return G(title=f'{W} in 2 jumps', e=e, a=c(r), h=[f'Split the number: {c(b)} is [[{c(h_)}]] + [[{c(t_)}]]', f'First jump: {ex(a, o, h_)} = [[{c(m)}]]', f'Second jump: {ex(m, o, t_)} = [[{c(r)}]]'], T=[(lambda L: nl(*L, labels='ends', jumps=[[a, m, SG[o] + c(h_)], [m, r, SG[o] + c(t_)]]))(nice(a, r)), bar(o, a, b), col(o, a, b)], f=(hop([a, m, r] if o == '+' else [a, m, r], '?').replace(f'>{c(m)}<', '>?<').replace(f'>{c(r)}<', '>?<'), hop([a, m, r], None, 2)),
             y=f'I split {c(b)}. / I make 2 easy jumps.', v=([f'Make {c(a)} with place value counters.', f'{"Add" if o == "+" else "Take away"} {c(h_)}. Then {c(t_)}.', 'Read the number.'], ['Draw a number line.', f'Jump {c(h_)}.', f'Jump {c(t_)}. Read where you land.']),
             C=[('Split the number', f'{{o:{c(b)}}} is {{o:{c(h_)}}} and {{o:{c(t_)}}}.', bond(110, 36, c(b), c(h_), c(t_), ca=OR, d=48, r=30, z=fit(c(b), 48, 18))), ('First jump', f'{{b:{c(a)}}} {SG[o]} {{o:{c(h_)}}} = {{b:{c(m)}}}.', hop([a, m])), ('Second jump', f'{{b:{c(m)}}} {SG[o]} {{o:{c(t_)}}} = {{y:{c(r)}}}. {{g:✓}}', hop([a, m, r], None, 2))], bad=f'Do not stop at {c(m)}. There is one more jump.', si=f'“First {c(h_)}. Then {c(t_)}. The answer is {c(r)}.”',
             w=(c(m), f'did not {"add" if o == "+" else "subtract"} the {c(t_)}'))


# ------------------------------------------------------------------ stories with 2 steps
def st2(title, t, st, u, f, T, y, v, bad=None, words=None):
    """st = [(name, a, sign, b), ...]: the steps; the last one gives the answer"""
    R = [val(a, o, b) for _, a, o, b in st]; r = R[-1]
    if min(R) <= 0 or any(o == '÷' and a % b for _, a, o, b in st): return None
    U = lambda x: f'QR {c(x)}' if u == 'QR' else f'{c(x)} {u}'; E = [ex(a, o, b) for _, a, o, b in st]; Wd = {'+': 'add', '-': 'subtract', '×': 'multiply', '÷': 'divide'}
    nm = [cap(n_) if n_ in Wd.values() or ' or ' in n_ else cap(n_) for n_, *_ in st]
    cs = [('Read and draw', 'Color the numbers. Draw a bar model.', f[0])] + [(nm[i], (f'This story {"adds" if st[i][2] == "+" else "takes away"}: ' if ' or ' in nm[i] else '') + (words if words and not i else f'{E[i]} = {{y:{c(R[i])}}}.') + (f' The answer is {U(r)}. {{g:✓}}' if i else ''), L3(E[i], (f'= {c(R[i])}', '#111', 1)) if not i else f[1]) for i in (0, 1)]
    return G(title=title, e=E[-1], k=t, t=t, a=U(r), F=f'{E[-1]} = {c(r)}', A=c(r), Q=f'{st[-1][1]} {SG[st[-1][2]]} {st[-1][3]} = ?', h=['Read and draw'] + [f'{nm[i]}{"" if nm[i][-1] == "?" else ":"} {E[i]} = [[{U(r) if i else c(R[i])}]]' for i in (0, 1)], T=T, f=f, y=y, v=v, u=1, q=True, C=cs, bad=bad or f'Do not stop at {c(R[0])}. There is one more step.', si=f'“First I {Wd[st[0][2]]}. Then I {Wd[st[1][2]]}. The answer is {U(r)}.”')
def ST(t, **k):
    """the words of a story with its numbers in color"""
    for x, z in k.items(): t = t.replace('{' + x + '}', ('{' + {'a': 'b', 'b': 'o', 'd': 'r'}[x] + ':' + c(z) + '}') if x in 'abd' else str(z))
    return t
AL = [('{A} has {a} stickers. {B} has {b} more stickers than {A}.', 'How many stickers are there altogether?', 'stickers', '+'), ('{A} saves QR {a}. {B} saves QR {b} less than {A}.', 'How much do they save together?', 'QR', '-'), ('A shop sells {a} pens on Sunday. It sells {b} fewer pens on Monday.', 'How many pens does the shop sell altogether?', 'pens', '-'), ('Class 4A reads {a} pages. Class 4B reads {b} more pages than 4A.', 'How many pages do they read altogether?', 'pages', '+'),
      ('A farm has {a} hens. It has {b} fewer ducks than hens.', 'How many birds are there altogether?', 'birds', '-'), ('{A} runs {a} m. {B} runs {b} m more than {A}.', 'How far do they run altogether?', 'm', '+'), ('A bus trip costs QR {a}. A boat trip costs QR {b} more.', 'How much do both trips cost together?', 'QR', '+'), ('A box has {a} red beads. It has {b} fewer blue beads.', 'How many beads are in the box?', 'beads', '-')]
def alto(i, a, b, A, B):
    t, q, u, o = AL[i]; m = val(a, o, b)
    if m <= 0: return None
    f = (bar2(a, m).replace(f'>{c(m)}<', '>?<'), barn([a, m], a + m))
    return st2('Find the second amount first', ST(t, a=a, b=b, A=A, B=B) + ' {y:' + q + '}', [('second amount', a, o, b), ('total', a, '+', m)], u, f, [bar('+', a, m), col('+', a, m), pw('?', [a, m], a + m)], 'First I find the second amount. / Then I add the 2 amounts.', ([f'Make {c(a)} with place value counters.', f'Make the second amount: {c(b)} {"more" if o == "+" else "less"}.', 'Put them together.'], [f'Draw a bar for {c(a)}.', f'Draw a second bar. It is {c(b)} {"longer" if o == "+" else "shorter"}.', 'Add the 2 bars.']), f'Do not stop at {c(m)}. That is only the second amount.')
RS = [('A school wants {d} plastic bottles for recycling. Class A brings {a} and class B brings {b}.', 'How many more bottles does the school need?', 'bottles'), ('{A} has QR {d}. A coat costs QR {a} and shoes cost QR {b}.', 'How much money is left if {A} buys both?', 'QR'), ('A hall has {d} seats. {a} adults and {b} children sit down.', 'How many seats are empty?', 'seats'), ('A baker makes {d} rolls. {a} are sold in the morning and {b} after lunch.', 'How many rolls are left?', 'rolls'),
      ('A tank holds {d} L of water. A farmer uses {a} L, then {b} L.', 'How much water is left?', 'L'), ('A road is {d} m long. Workers fix {a} m in May and {b} m in June.', 'How many meters are left to fix?', 'm'), ('A library has {d} books. {a} are in Arabic and {b} are in English. The rest are in French.', 'How many books are in French?', 'books'), ('A shop has {d} balloons. It sells {a} on Friday and {b} on Saturday.', 'How many balloons are left?', 'balloons')]
def rest(i, a, b, d, A):
    t, q, u = RS[i]; r = d - a - b
    if r <= 0: return None
    return st2('Take away 2 parts', ST(t, a=a, b=b, d=d, A=A) + ' {y:' + ST(q, A=A) + '}', [('add', a, '+', b), ('subtract', d, '-', a + b)], u, (barn([a, b, r], d, 2), barn([a, b, r], d)), [bar('-', d, a + b), col('-', d, a + b), pw(d, [a, b, '?'], r)], 'First I add the 2 parts. / Then I subtract from the whole.', ([f'Make {c(d)} with place value counters.', f'Take away {c(a)}. Then take away {c(b)}.', 'Read what is left.'], ['Draw a bar with 3 parts.', f'Write {c(a)} and {c(b)} in 2 parts.', 'Put ? in the last part.']))
MR = [('A school has {a} students. {b} are girls. The rest are boys.', 'girls', 'boys', 'How many'), ('A concert has {a} people. {b} are adults. The rest are children.', 'adults', 'children', 'How many'), ('A shop has {a} pens. {b} are blue. The rest are black.', 'blue', 'black', 'How many'), ('A farm has {a} trees. {b} are palm trees. The rest are lemon trees.', 'palm trees', 'lemon trees', 'How many'), ('A museum has {a} visitors. {b} are men. The rest are women.', 'men', 'women', 'How many'), ('A bakery makes {a} rolls. {b} are brown. The rest are white.', 'brown rolls', 'white rolls', 'How many'), ('A parking lot has {a} cars. {b} are white. The rest are black.', 'white cars', 'black cars', 'How many')]
def more_(i, a, b):
    t, n1, n2, _ = MR[i]; m = a - b
    if m <= 0 or m == b: return None
    big_, sm = max(b, m), min(b, m); q = (f'How many more {n1 if b > m else n2} than {n2 if b > m else n1}?' if n1 else f'How many more come {"in the morning than after lunch" if b > m else "after lunch than in the morning"}?'); u = {'A school': 'students', 'A concert': 'people', 'A shop': 'pens', 'A farm': 'trees', 'A museum': 'visitors', 'A bakery': 'rolls', 'A parking': 'cars'}[' '.join(t.split()[:2])]
    if u == 'pens': q = f'How many more are {n1 if b > m else n2}?'
    if n1 and i < 2: u = n1 if b > m else n2
    return st2('Find how many more', ST(t, a=a, b=b) + ' {y:' + q + '}', [('the rest', a, '-', b), ('difference', big_, '-', sm)], u, (barn([b, m], a, 1, C=(LO, LB), K_=(OR, BL)), bar2(big_, sm)), [bar('-', big_, sm), col('-', big_, sm), jump('-', big_, sm)], 'First I find the other part. / Then I find the difference.', ([f'Make {c(a)} with place value counters.', f'Take away {c(b)}. This is the other part.', 'Put the 2 parts side by side. Compare.'], [f'Draw a bar: {c(a)}. Cut it in 2 parts.', 'Draw the 2 parts, one under the other.', 'The extra part is the difference.']), f'Do not stop at {c(m)}. That is only the other part.')
KM = [('{A} has {k} bags of {a} oranges. {d} oranges are eaten.', 'How many oranges are left?', 'oranges', '-'), ('{A} has {k} packs of {a} stickers. {A} gets {d} more stickers.', 'How many stickers are there now?', 'stickers', '+'), ('{k} boxes have {a} crayons each. {d} crayons break.', 'How many good crayons are left?', 'crayons', '-'), ('{k} plates have {a} dates each. {d} more dates are in a bowl.', 'How many dates are there in all?', 'dates', '+'),
      ('{A} plants {k} rows of {a} seeds. {d} seeds do not grow.', 'How many seeds grow?', 'seeds', '-'), ('{A} buys {k} pens for QR {a} each and a bag for QR {d}.', 'How much does {A} pay?', 'QR', '+'), ('{k} tables have {a} chairs each. {d} chairs are empty.', 'How many chairs are not empty?', 'chairs', '-'), ('{A} reads {a} pages a day for {k} days. Then {A} reads {d} more pages.', 'How many pages does {A} read altogether?', 'pages', '+')]
def groups(i, k_, a, d, A):
    t, q, u, o = KM[i]; m = k_ * a; r = val(m, o, d)
    if r <= 0 or d in (k_, a): return None
    f = (eqb(k_, a, m, 'w'), barn([r, d], m) if o == '-' else barn([m, d], r))
    return st2('Multiply, then ' + ('subtract' if o == '-' else 'add'), ST(t, a=a, d=d, k=f'{{o:{k_}}}', A=A) + ' {y:' + ST(q, A=A) + '}', [('multiply', k_, '×', a), ('+ or −?', m, o, d)], u, f, [bar(o, m, d), jump(o, m, d), col(o, m, d)], f'First I multiply to find the groups. / Then I {"subtract" if o == "-" else "add"}.', ([f'Make {k_} equal groups of {a}.', f'{"Take away" if o == "-" else "Add"} {d}.', 'Count what you have.'], [f'Draw a bar with {k_} equal parts of {a}.', f'{"Take away" if o == "-" else "Add"} {d}.', 'Find the answer.']))
QP = [('toys', 8), ('books', 15), ('pens', 4), ('juices', 6), ('tickets', 12), ('caps', 9), ('kites', 7), ('balls', 11)]
def change(i, k_, a, d, A):
    m = k_ * a
    if d - m <= 0 or m < d * .4: return None
    return st2('Multiply, then subtract', ST('{A} has QR {d}. {A} buys {k} ' + QP[i][0] + ' for QR {a} each.', a=a, d=d, k=f'{{o:{k_}}}', A=A) + ' {y:How much money is left?}', [('multiply', k_, '×', a), ('subtract', d, '-', m)], 'QR', (relab(barn([m, d - m], d, 1), c(m), f'{k_} × {a}'), barn([m, d - m], d)), [bar('-', d, m), jump('-', d, m), col('-', d, m)], 'First I find how much everything costs. / Then I subtract from the money.', ([f'Take QR {d} in play money.', f'Pay QR {a}. Do it {k_} times.', 'Count the money that is left.'], [f'Draw a bar: QR {d}.', f'Color {k_} parts of QR {a}.', 'The rest is the money left.']), f'Do not stop at QR {m}. That is the money {A} pays.')
SH2 = [('{a} boys and {d} girls make teams of {k}.', 'How many teams are there?', 'teams', '+'), ('{A} has {a} cookies and eats {d}. {A} puts the rest on {k} plates, the same on each.', 'How many cookies are on each plate?', 'cookies', '-'), ('{A} has {a} red cars and {d} blue cars. They go in {k} boxes, the same in each.', 'How many cars are in each box?', 'cars', '+'), ('A shop has {a} eggs. {d} eggs break. The rest go in boxes of {k}.', 'How many boxes are there?', 'boxes', '-'),
       ('{A} has QR {a} and gets QR {d} more. {A} spends it all on {k} kites. Each kite costs the same.', 'Find the cost of 1 kite.', 'QR', '+'), ('{A} has {a} beads and loses {d}. {A} makes {k} equal bracelets with the rest.', 'How many beads are on each bracelet?', 'beads', '-'), ('{a} adults and {d} children sit at {k} tables, the same at each table.', 'How many people are at each table?', 'people', '+')]
def share2(i, k_, a, d, A):
    t, q, u, o = SH2[i]; m = val(a, o, d)
    if m <= 0 or m % k_ or m // k_ < 4 or a == d or m // k_ == k_: return None
    r = m // k_; t1 = ST(t, a=a, d=d, k=f'{{o:{k_}}}', A=A); t1 = t1.replace('eats {r:1}.', 'eats {r:1}.'); of = u in ('teams', 'boxes')
    return st2(('Add' if o == '+' else 'Subtract') + ', then divide', t1 + ' {y:' + q + '}', [('+ or −?', a, o, d), ('divide', m, '÷', k_)], u, (barn([a, d], m, 'w') if o == '+' else barn([m, d], a, 0), eqb(r if of else k_, k_ if of else r, m, None, lab=f'{r} {u}' if of else None)), [dict(k='barmodel', mode='share', total=m, groups=k_, each='?', answer=r) if not of else dict(k='barmodel', mode='group', total=m, each=k_, groups='?', answer=r), dict(k='array', rows=k_, cols=r) if 0 else jump(o, a, d) if 0 else dict(k='column', op='÷', a=m, b=k_, layout='short')], f'First I {"add" if o == "+" else "subtract"}. / Then I share equally.', ([f'Take {a} counters.', f'{"Add" if o == "+" else "Take away"} {d}.', f'Make equal groups: {f"{k_} in each group" if of else f"{k_} groups"}.'], [f'Draw a bar: {a} {SG[o]} {d}.', f'{"Cut it in parts of" if of else "Cut it in equal parts:"} {k_}.', 'Find the answer.']))


# ------------------------------------------------------------------ the lessons
def lesson(slug):
    m = Mk(slug); r, R = m.r, m.R; A = lambda: r.choice(m.who)
    def st(f, n=8):
        """7 makers, each with its own story"""
        L = list(range(n)); r.shuffle(L); it = iter(L * 50); used = set()
        def g():
            free = [i for i in L if i not in used] or L; i = free[0]; x = f(i)
            if x is None: return None
            used.add(i); return x
        return g
    def AB(): x = r.sample(m.who, 2); return x
    if 'add-and-subtract-1s' in slug:
        E = [2, 1, 3, 2, 1, 2]
        def sh(up, e, cr): return lambda: (lambda x: x if x.ok() and x.cross() == cr and x.n % 10 and (x.p or not cr or 1) else None)(Sh(R(1000, 9999), R(2, 10), e, up))
        mk = lambda up: [sh(up, e, cr) for e, cr in zip([2, 0, 1, 3, 2, 1] if up else [1, 3, 2, 0, 1, 2], [False, False, False, False, True, True])]
        t = [m.three([sh(True, 2, False)] + mk(True)[1:], name='Add 1s, 10s, 100s or 1,000s'), m.three([sh(False, 2, False)] + mk(False)[1:], name='Subtract 1s, 10s, 100s or 1,000s')]
        t.append(m.rt([sh(True, 2, True), sh(False, 1, False), sh(False, 2, True), sh(True, 1, True), sh(False, 3, False), sh(False, 2, True)], lambda s: s.p == 2)); return m.out(t, [prob(m.pick(sh(True, 2, True))), prob(m.pick(sh(False, 1, True)))])
    if 'checking-strategies' in slug:
        n3 = lambda o, k, rt=False: lambda: (lambda a, b: chk(a, o, b, rt) if (a > b + 50 if o == '-' else a != b and a + b < 10000) and a % 10 and b % 10 else None)(R(10 ** (k - 1) * 2, 10 ** k // (2 if o == '+' else 1)), R(10 ** (k - 1), 10 ** k // 2))
        t = [m.three([n3('+', k) for k in (3, 3, 3, 4, 4, 4)]), m.three([n3('-', k) for k in (3, 3, 3, 4, 4, 4)]), m.rt([n3(o, k, True) for o, k in (('-', 3), ('+', 3), ('-', 3), ('+', 3), ('-', 4), ('+', 4))])]; return m.out(t, [prob(m.pick(n3('+', 4))), prob(m.pick(n3('-', 3)))])
    if 'efficient' in slug: t = [m.three(lambda: count_on(r), lambda s: s.e.count(',') == 0), m.three(lambda: same_diff(r), lambda s: s.e[1:5] == ',000'), m.three([lambda: near_round(r, '-', i > 1, i > 3) for i in [0, 0, 1, 2]] + [lambda: near_round(r, '-', True, False), lambda: near_round(r, '-', True, True)])]; return m.out(t, [prob(m.pick(lambda: same_diff(r))), prob(m.pick(lambda: near_round(r, '-', True)))])
    if slug in ('g3-estimate-answers', 'g4-round-to-check-answers'):
        u = 100 if slug[1] == '3' else 1000; k = 1 if u == 100 else 10
        s1 = lambda o, U=u, hi=9: lambda: est(R(U * 11 // 10, U * hi), o, R(U * 11 // 10, U * (hi if o == '+' else 5)), U); T_ = [m.three([s1('+'), s1('+'), s1('+'), s1('+'), s1('+', 1000 if u == 100 else 1000), s1('+', u, 19)]), m.three([s1('-'), s1('-'), s1('-'), s1('-'), s1('-', u, 14), s1('-', u, 19)])]
        if u == 100:
            g = st(lambda i: (lambda A, B: est(R(400, 2500), ES[i][3], R(110, 900), 100, (ES[i][0].replace('{A}', A).replace('{B}', B), *ES[i][1:])))(*AB()), 7); T_.append(m.three(g, None, None, 'Estimate in a story'))
        else: T_.append(m.rt([lambda o=o: est(R(1100, 9000), o, R(1100, 4900 if o == '-' else 4900), 1000, None, True) for o in '+-+-+-'], None, None)); T_[-1]['name'] = 'Is it right? Estimate to check'
        return m.out(T_, [prob(m.pick(s1('+'))), prob(m.pick(s1('-')))])
    if 'compare-calculations' in slug:
        def cc(o, st_, h):
            def g():
                H = 10 ** h; a = R(H * 3, H * 10); b = R(H, H * 3); d = r.choice([H // 100, H // 10, H // 10 * 3, H] if h > 2 else [1, 2, 10, 30, 100]) * r.choice([1, -1]); x = cmpc(o, a, b, a, b + d) if st_ else cmpc(o, a, b, a + d, b)
                return x if a % 100 and b % 100 and x and b + d > 0 and len(x.e) < 34 else None
            return g
        kn = lambda o, h: lambda: known(o, R(10 ** h * 3, 10 ** h * 9), R(10 ** h, 10 ** h * 3), r.choice([1, 10, 100] if h < 4 else [100, 1000]), r.random() < .5, r.random() < .6)
        t = [m.three([cc('+', 1, 2), cc('+', 0, 2), cc('+', 1, 2), cc('+', 0, 3), cc('+', 1, 3), cc('+', 0, 3)]), m.three([cc('-', 1, 2), cc('-', 0, 2), cc('-', 1, 2), cc('-', 1, 3), cc('-', 0, 3), cc('-', 1, 3)]), m.three([kn('+', 3), kn('+', 3), kn('+', 3), kn('-', 3), kn('+', 4), kn('-', 3)])]; return m.out(t, [prob(m.pick(cc('-', 1, 3))), prob(m.pick(kn('+', 3)))])
    if 'find-missing' in slug:
        def bl(o, h, D):
            def g(): H = 10 ** h; return balance(o, R(H * 2, H * 9), R(H, H * 2 if o == '-' else H * 9), r.choice([x for x in D if o == "+" or x > 1] or [2]) * r.choice([1, -1]))
            return g
        t = [m.three([bl('+', 1, [1, 2, 3])] * 2 + [bl('+', 2, [2, 3, 5]), bl('+', 2, [10, 20]), bl('+', 2, [100, 5]), bl('+', 3, [10, 200])]), m.three([bl('-', 1, [1, 2])] * 2 + [bl('-', 2, [1, 3]), bl('-', 2, [10, 20]), bl('-', 3, [1, 4]), bl('-', 3, [100, 200])]), m.rt([bl('+', 1, [1, 2]), bl('-', 1, [1, 2]), bl('+', 2, [1, 10]), bl('-', 2, [1, 10]), bl('+', 2, [2, 5]), bl('-', 3, [1, 2])])]
        for p in t[2]['finish'] + t[2]['own']:       # a wrong subtraction: the number line has no Show me
            if p['ans'].startswith('No') and M in p['prompt']: p['tools'] = [z for z in p['tools'] if z['k'] != 'numberline']
        return m.out(t, [prob(m.pick(bl('+', 2, [4, 5]))), prob(m.pick(bl('-', 3, [1])))])
    if 'inverse' in slug:
        ms = lambda k, h, z=1: lambda: miss(k, R(10 ** h, 10 ** h * 5) // z * z, R(10 ** h * (5 if k in ('part', 'think+') else 1), 10 ** h * (10 if k in ('part', 'think+') else 5)) // z * z, A())
        t = [m.three([ms('part', 3, 10), ms('part', 3, 10), ms('part', 3, 10), ms('part', 3), ms('part', 3), ms('part', 3)]), m.three([ms('start', 3, 10), ms('start', 3, 10), ms('start', 3, 10), ms('start', 3), ms('start', 3), ms('start', 3)]), m.three([ms('think+', 3, 10), ms('think-', 3, 10), ms('think+', 3, 10), ms('think-', 3, 10), ms('think+', 3), ms('think-', 3)])]; return m.out(t, [prob(m.pick(ms('part', 3))), prob(m.pick(ms('start', 3, 10)))])
    if 'mental' in slug:
        ft = lambda o, z: lambda: fact(o, R(3, 13), R(2, 10), z); fz = lambda z: ft(r.choice('+-'), z)
        jp = lambda o: lambda: jumps(o, R(1100, 8900), R(1, 9) * 100, R(1, 10) * 10); nr = lambda o, b, h: lambda: near_round(r, o, b, h)
        t = [m.three([ft('+', 3), ft('+', 2), ft('-', 3), ft('+', 4), ft('-', 2), ft('-', 4)]), m.three([nr('-', True, False), nr('+', False, False), nr('-', False, False), nr('+', True, False), nr('-', True, False), nr('+', True, True)]), m.three([jp('+'), jp('+'), jp('-'), jp('+'), jp('-'), jp('-')], lambda s: 1)]; t[2]['name'] = 'Add or subtract in 2 jumps'; return m.out(t, [prob(m.pick(ft('+', 4))), prob(m.pick(nr('-', True, False)))])
    if 'multi-step' in slug:
        al = st(lambda i: alto(i, R(200, 900), R(3, 19) * 5, *AB())); rs = st(lambda i: rest(i, R(110, 480), R(110, 480), R(10, 21) * 100, A())); mr = st(lambda i: more_(i, R(10, 40) * 100 + 50 * R(0, 2), R(300, 2000)), 7); t = [m.three(al), m.three(rs), m.three(mr)]; return m.out(t, [prob(m.pick(al)), prob(m.pick(rs))])
    if 'two-step' in slug:
        gr = st(lambda i: groups(i, R(2, 7), R(3, 11), R(2, 13), A())); ch = st(lambda i: change(i, R(2, 6), QP[i][1], r.choice([20, 30, 40, 50, 60, 70, 80, 100]), A())); sh = st(lambda i: share2(i, R(2, 7), R(8, 40), R(3, 20), A()), 7)
        t = [m.three(gr, None, None, 'Multiply, then add or subtract'), m.three(ch, None, None, 'Find the money left'), m.three(sh, None, None, 'Add or subtract, then divide')]; return m.out(t, [prob(m.pick(gr)), prob(m.pick(ch))])


LIST = ['g3-add-and-subtract-1s-10s-100s-and-1000s', 'g3-checking-strategies', 'g3-efficient-subtraction', 'g3-estimate-answers', 'g4-round-to-check-answers', 'g4-compare-calculations', 'g4-find-missing-numbers', 'g4-inverse-operations-addition-and-subtraction', 'g4-mental-strategies', 'g4-multi-step-addition-and-subtraction-problems', 'g3-two-step-word-problems-with-the-four-operations']
def lessons(): return {s: lesson(s) for s in LIST}
