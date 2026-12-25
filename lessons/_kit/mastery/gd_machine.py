"""Mastery Practice, Grade 5 algebra: function machines, substitution, formulas, equations, expressions, order of operations (14 lessons)."""
from gd_base import *
import gd_base as GB


class L(GB.L):
    """the steps follow the cards of the chart (Tim, 24 Dec): the ticked step of the first Finish it is drawn like card 1"""
    def T3(s, mk, name=None, exit=False):
        c = s.pick(mk, 0); a, b = s.pick(mk, 1), s.pick(mk, 2); d = getattr(a, 'drawn', None) or a.cards[0][2]; f = [prob(a, 1), prob(b)]; f[0]['pic'] = svg(140, d)
        t = dict(name=name or c.name, chart=chA(c, name), finish=f, own=[prob(s.pick(mk, i)) for i in range(3, 7)])
        if exit: s.ex.append(prob(s.pick(mk, 7)))
        return t
    def R3(s, mk, name='Is it right?', exit=False):
        t = GB.L.R3(s, mk, name, exit)
        for p in t['finish'] + t['own'] + s.ex[-1:] * exit: p['how'][0] = p['how'][0].replace('Solve: ', 'Solve it yourself: ', 1)
        return t
def run(D): I = index(); return {k: f(L(k, I[k])) for k, f in D.items()}
def back1(vals, ops, b): return re.sub(r'<path[^>]*/><path[^>]*/><text[^>]*>@@</text>', '', machine(vals, ops, 34, ['@@', b]))      # only the last rule goes back

U = lambda op, b: f'{op} {n(b)}'
WD = {'+': ('add', 'to'), M: ('subtract', 'from'), '×': ('multiply', 'by'), '÷': ('divide', 'by')}
def nl1(op, a, b):          # a number line for a small + or −
    r = ev(op, a, b); lo = max(0, (min(a, r) // 10) * 10); hi = (max(a, r) // 10 + 1) * 10; return nl(lo, hi, 1 if hi - lo < 31 else 10, (g(a), g(r), U(op, b).replace(' ', '')))
def tl(op, a, b): return [bar1(op, a, b)] + ([nl1(op, a, b)] if op in '+' + M and b < 60 and a < 200 else [ex(f'{a} ÷ {b}')] if op == '÷' and b > 9 else [col(op, a, b)])


# ------------------------------------------------------------------ function machines
def fop(l, big=False):
    R = l.R; op = l.r.choice('+' + M + '×÷')
    b = R(2, 10) if op in '×÷' else R(6, 60)
    if big and op in '×÷' and R(2): b = l.r.choice([10, 100])
    a = R(4, 13) if op == '×' and b < 11 else R(12, 60) if op == '×' else R(3, 13) * b if op == '÷' else R(12, 90)
    return (op, b, a) if op != M or a > b + 3 else None
def mout(l):
    def mk(i):
        z = fop(l, i > 4)
        if not z or (not i and z[0] not in '×'): return
        op, b, a = z; r = ev(op, a, b); A, B, C = n(a), n(b), n(r); u = U(op, b)
        return S(name='Find the output', T=f'The input is {{b:{A}}}. The rule is {{o:{u}}}. {{y:Find the output.}}', how=[f'Read the machine: [[{A}]] goes in', f'Use the rule: {A} {u} = [[{C}]]', f'Write the output: [[{C}]]'], a=C, sum=[f'{A} {u} = ?', C, f'The output is {C}.'], tools=[fm(a, [u], '?')] + tl(op, a, b),
                 say=(f'The input goes in. / The rule is {u}.', f'{A} {u} = [{C}]. / The output is [{C}].'), cv=([f'Put {A} on a card. This is the input.', f'Do the rule: {u}.', 'Write the output on a new card.'], ['Draw a machine with 3 boxes.', f'Write {A}, then {u}.', 'Write what comes out.']),
                 figs=[machine([A, '?'], [u]), machine([A, C], [u])], claim=lambda v: f'{A} {u} = {v}', v=C, w=n(ev(INV[op], a, b)) if ev(INV[op], a, b) % 1 == 0 and ev(INV[op], a, b) > 0 else None, why=f'used {INV[op]}, not {op}',
                 cards=[('Read the machine', f'{{b:{A}}} goes in. The rule is {{o:{u}}}.', machine([A, '?'], [u], 48)), ('Use the rule', f'{{b:{A}}} {{o:{u}}} = {{y:{C}}}.', tall([(f'{A} {u}', '#111'), (f'= {C}', '#111', 1)], 30, 56, 48)), ('Write the output', f'{{y:{C}}} comes out. {{g:✓}}', machine([A, C], [u], 48))],
                 bad=f'Do not {WD[INV[op]][0]}. The rule on the machine says {op}.', sy=f'“{A} goes in. {A} {u} = {C}. {C} comes out.”')
    return mk
def minp(l):
    def mk(i):
        z = fop(l, i > 4)
        if not z or (not i and z[0] != '×'): return
        op, b, a = z; r = ev(op, a, b); A, C = n(a), n(r); u, v = U(op, b), U(INV[op], b)
        return S(name='Find the input', T=f'The rule is {{o:{u}}}. The output is {{b:{C}}}. {{y:Find the input.}}', how=[f'Start at the end: [[{C}]] came out', f'Do the opposite: {C} {v} = [[{A}]]', f'Check: {A} {u} = [[{C}]]'], a=A, sum=[f'{C} {v} = ?', A, f'The input is {A}.'], tools=[fm('?', [u], g(r), g(a))] + tl(INV[op], r, b),
                 say=(f'I know the output. / I go back with {v}.', f'{C} {v} = [{A}]. / The input is [{A}].'), cv=([f'Put {C} on a card. This is the output.', f'Do the opposite of {u}: {v}.', 'Check with the rule.'], ['Draw a machine. Put ? in the first box.', f'Draw an arrow back. Write {v}.', 'Write the input.']),
                 figs=[machine(['?', C], [u]), machine([A, C], [u], 34, [v])],
                 cards=[('Start at the end', f'{{b:{C}}} came out. We do not know {{y:the input}}.', machine(['?', C], [u], 48)), ('Do the opposite', f'The opposite of {{o:{u}}} is {{r:{v}}}. {C} {{r:{v}}} = {{y:{A}}}.', machine(['?', C], [u], 34, [v])), ('Check', f'Put {{y:{A}}} in. {A} {u} = {C}. {{g:✓}}', machine([A, C], [u], 48))],
                 bad=f'Do not use {u} again. To find the input, go back.', sy=f'“{C} came out. I go back: {C} {v} = {A}.”')
    return mk
def mrule(l):
    def mk(i):
        op = l.r.choice('×+' + M + '÷×') if i else '×'; b = l.R(3, 11) if op in '×÷' else l.R(4, 40); x = sorted(l.r.sample(range(2, 13), 2))
        if op == '÷': x = [k * b for k in x]
        if op == M: x = [k + b for k in x]
        y = [ev(op, k, b) for k in x]; u = U(op, b); (a, c), (d, e) = x, y; up = d > a; o2 = {'×': '+', '+': '×', '÷': M, M: '÷'}[op]
        if op == '+' and d % a == 0 and e == c * (d // a): return
        return S(name='Find the rule', q=True, T=f'Input {{b:{a}}} gives {{o:{d}}}. Input {{b:{c}}} gives {{o:{e}}}. {{y:Write the rule.}}', how=[f'Look at pair 1: {a} {op} [[{b}]] = {d}', f'Check pair 2: {c} {u} = [[{e}]]', f'Write the rule: [[{u}]]'], a=u, sum=[f'{a} {u} = ?', n(d), f'The rule is {u}.'], tools=[fm(a, [u], g(d)), fm(c, [u], g(e)), bar1(op, a, b)],
                 say=(f'I look at pair 1. / Then I check pair 2.', f'{c} {u} = [{e}]. / The rule is [{u}].'), cv=([f'Put {a} and {d} on cards.', f'Say how {a} changes to {d}.', f'Try the same rule on {c}.'], ['Draw a table: input and output.', f'Write {a} and {d}, then {c} and {e}.', 'Find 1 rule for both rows.']), figs=[machine([str(a), str(d)], ['?'], 22) + machine([str(c), str(e)], ['?'], 84), machine([str(a), str(d)], [u], 22) + machine([str(c), str(e)], [u], 84)],
                 cards=[('Look at pair 1', f'{{b:{a}}} gives {{o:{d}}}. It can be {op} {b} or {o2} {n(abs(d - a)) if o2 in "+" + M else ""}.' if op in '×÷' else f'{{b:{a}}} gives {{o:{d}}}.', machine([str(a), str(d)], ['?'], 48)), ('Check pair 2', f'{c} {o2} {n(abs(d - a))} is not {e}. {c} {op} {b} = {{y:{e}}}.' if op in '×÷' else '', machine([str(c), str(e)], [u], 48)), ('Write the rule', f'The rule works for {{y:both}} pairs. {{g:✓}}', tall([(f'{a} {u} = {d}', '#111'), (f'{c} {u} = {e}', '#111'), (f'Rule: {u}', '#111', 1)], 24, 38, 40))],
                 bad='Do not stop at pair 1. The rule must work for <b>both</b> pairs.', sy=f'“{a} {u} = {d} and {c} {u} = {e}. The rule is {u}.”')
    return mk

def ops2(l, i):
    a = l.R(2, 13 if i < 5 else 21); k = l.R(2, 11); op = l.r.choice('+' + M); c = l.R(2, 25); s = l.R(4) == 0 and i > 2
    if s: o1, b1, o2, b2 = op, l.R(1, 12), '×', l.R(2, 9)
    else: o1, b1, o2, b2 = '×', k, op, c
    m = ev(o1, a, b1); r = ev(o2, m, b2); return (a, o1, b1, o2, b2, m, r) if m > 0 and r > 0 and r != a and b1 > 0 else None
def m2out(l):
    def mk(i):
        z = ops2(l, i)
        if not z: return
        a, o1, b1, o2, b2, m, r = z; A, B, C = n(a), n(m), n(r); u, v = U(o1, b1), U(o2, b2); w = ev(o1, ev(o2, a, b2), b1); e = f'{A} {u} {v}' if o1 == '×' else f'({A} {u}) {v}'
        return S(name='Find the output', T=f'The input is {{b:{A}}}. The rule is {{o:{u}}}, then {{r:{v}}}. {{y:Find the output.}}', how=[f'Do the first rule: {A} {u} = [[{B}]]', f'Do the second rule: {B} {v} = [[{C}]]', f'Write the output: [[{C}]]'], a=C, sum=[f'{e} = ?', C, f'The output is {C}.'], tools=[fm(a, [u, v], '?'), ex(e), bar1(o2, m, b2)],
                 say=(f'I do the rules in order. / First {u}, then {v}.', f'{A} {u} = [{B}]. / {B} {v} = [{C}].'), cv=([f'Put {A} on a card.', f'Do {u}. Write the new number.', f'Do {v}. Write the output.'], ['Draw a machine with 2 rules.', f'Write {A} in the first box.', 'Fill in the middle box, then the last box.']), figs=[machine([A, '', '?'], [u, v]), machine([A, B, C], [u, v])],
                 pre=f'The input is {A}. The rule is {u}, then {v}. ', claim=lambda x: f'the output is {x}', v=C, w=n(w) if w > 0 and w % 1 == 0 else None, why='used the rules in the wrong order', fix='Do the first rule first.',
                 cards=[('Do the first rule', f'{{b:{A}}} {{o:{u}}} = {B}. Write {B} in the middle.', machine([A, B, '?'], [u, v], 48)), ('Do the second rule', f'Use the <b>new</b> number: {B} {{r:{v}}} = {{y:{C}}}.', tall([(f'{A} {u} = {B}', '#111'), (f'{B} {v} = {C}', '#111', 1)], 26, 54, 48)), ('Write the output', f'{{y:{C}}} comes out. {{g:✓}}', machine([A, B, C], [u, v], 48))],
                 bad=f'Go left to right. Do {u} first, not {v}.', sy=f'“First {A} {u} = {B}. Then {B} {v} = {C}.”')
    return mk
def m2in(l):
    def mk(i):
        z = ops2(l, i)
        if not z: return
        a, o1, b1, o2, b2, m, r = z; A, B, C = n(a), n(m), n(r); u, v = U(o1, b1), U(o2, b2); iu, iv = U(INV[o1], b1), U(INV[o2], b2); e = f'({C} {iv}) {iu}' if o2 in '+' + M else f'{C} {iv} {iu}'
        return S(name='Find the input', T=f'The rule is {{o:{u}}}, then {{r:{v}}}. The output is {{b:{C}}}. {{y:Find the input.}}', how=[f'Undo the last rule: {C} {iv} = [[{B}]]', f'Undo the first rule: {B} {iu} = [[{A}]]', f'Check: {A} goes in, [[{C}]] comes out'], a=A, sum=[f'{e} = ?', A, f'The input is {A}.'], tools=[fm('?', [u, v], g(r), g(a)), ex(e), bar1(INV[o1], m, b1)],
                 say=('I start at the end. / I undo the last rule first.', f'{C} {iv} = [{B}]. / {B} {iu} = [{A}].'), cv=([f'Put {C} on a card. This is the output.', f'Undo {v}. Write the new number.', f'Undo {u}. Write the input.'], ['Draw a machine with 2 rules.', f'Write {C} in the last box.', 'Draw arrows back. Write the opposite rules.']), figs=[machine(['?', '', C], [u, v]), machine([A, B, C], [u, v], 34, [iu, iv])],
                 cards=[('Undo the last rule', f'{{b:{C}}} came out. The last rule was {{o:{v}}}: {C} {{r:{iv}}} = {B}.', back1(['?', B, C], [u, v], iv)), ('Undo the first rule', f'Now go back again: {B} {{r:{iu}}} = {{y:{A}}}.', machine([A, B, C], [u, v], 34, [iu, iv])), ('Check', f'Put {{y:{A}}} in. {A} {u} = {B}. {B} {v} = {C}. {{g:✓}}', machine([A, B, C], [u, v], 48))],
                 bad=f'Do not undo {u} first. Undo the <b>last</b> rule first.', sy=f'“Go back: {C} {iv} = {B}. {B} {iu} = {A}.”')
    return mk


# ------------------------------------------------------------------ substitution. An expression = [(times, letter or '', sign)]
def sub1(l):
    def mk(i):
        k = '×+' + M + '÷'; op = ['×', '×', 'r', '÷', '+', '×', 'r', M][i]; rv = op == 'r'; op = M if rv else op; x = l.r.choice('abcdhkmnpty'); b = l.R(2, 10) if op in '×÷' else l.R(5, 40); v = l.R(3, 13)
        if op == '÷': v *= b
        if op == '+' + '' : v = l.R(6, 40)
        rev = rv
        if op == M: v = l.R(5, 20) + (0 if rev else b); b = b + v if rev else b
        E, W = (f'{b}{x}', f'{b} × {v}') if op == '×' else (f'{b} {M} {x}', f'{b} {M} {v}') if rev else (f'{x} {op} {b}', f'{v} {op} {b}'); p, q = (b, v) if rev or op == '×' else (v, b); r = ev(op, p, q); B = W.replace(str(v), f'[[{v}]]', 1) if not (op == '×' or rev) else f'{b} {op if op == "×" else M} [[{v}]]'
        return S(name='One letter, one step', T=f'{{b:{x} = {v}}}. {{y:Find the value of {E}.}}', how=[f'Read the letter: {E} means [[{b} × {x}]]' if op == '×' else f'Read the letter: {x} is [[{v}]]', f'Put in the number: {B}', f'Work it out: {W} = [[{r}]]'], a=n(r), sum=[f'{W} = ?', n(r), f'{E} = {r}.'], tools=tl(op, v if op == '×' else p, b if op == '×' else q) + [fm(v, [f'{op} {b}'], '?')] if not rev else tl(op, p, q),
                 say=(f'{x} stands for {v}. / I put {v} in the place of {x}.', f'{W} = [{r}]. / {E} = [{r}].'), cv=([f'Write {E} on paper.', f'Put a card with {v} on the {x}.', 'Work it out.'], [f'Write {E}.', f'Write {W} under it.', 'Work it out.']), figs=[tall([(E, BL), (f'{x} = {v}', OR)], 32, 52, 50), tall([(E, BL), (W, OR), (f'= {r}', '#111', 1)], 28, 34, 42)],
                 cards=[('Read the letter', f'{E} means {b} {{y:×}} {x}. The sign × is not written.', tall([(E, BL), (f'{b} × {x}', '#111', 1)], 34, 54, 54)), ('Put in the number', f'{{b:{x} = {v}}}. Write {{b:{v}}} in the place of {x}.', tx(110, 48, f'{b} × {x}', 34) + arr(136, 58, 136, 84) + tx(110, 114, f'{b} × <tspan fill="{BL}">{v}</tspan>', 34)), ('Work it out', f'{W} = {{y:{r}}}. {{g:✓}}', tall([(W, '#111'), (f'= {r}', '#111', 1)], 32, 54, 52))],
                 bad=f'{E} is <b>not</b> {b}{v}. It means {b} × {v}.', sy=f'“{x} is {v}. {b} times {v} is {r}.”', )
    return mk
def sub2(l, letters='abdhkmnptxy'):
    def mk(i):
        x = l.r.choice(letters); k, v, c, op = l.R(2, 10), l.R(2, 13), l.R(1, 21), '+' if not i else l.r.choice('+' + M); m = k * v; r = ev(op, m, c); E = f'{k}{x} {op} {c}'; W = f'{k} × {v} {op} {c}'
        if r < 1 or c == m: return
        w = ev(op, int(f'{k}{v}'), c) if i % 2 else k * ev(op, v, c); whyw = f'did not read {k}{x} as {k} × {x}' if i % 2 else f'did {op} before ×'
        return S(name='One letter, two steps', T=f'{{b:{x} = {v}}}. {{y:Find the value of {E}.}}', how=[f'Put in the number: {k} × [[{v}]] {op} {c}', f'Multiply first: {k} × {v} = [[{m}]]', f'Do the rest: {m} {op} {c} = [[{r}]]'], a=n(r), sum=[f'{W} = ?', n(r), f'{E} = {r}.'], tools=[fm(v, [f'× {k}', f'{op} {c}'], '?'), ex(W), bar1(op, m, c)],
                 say=(f'{k}{x} means {k} × {x}. / I multiply first.', f'{k} × {v} = [{m}]. / {m} {op} {c} = [{r}].'), cv=([f'Write {E} on paper.', f'Put a card with {v} on the {x}.', 'Multiply first.'], [f'Write {E}.', f'Write {W} under it.', 'Work it out in 2 lines.']), figs=[tall([(E, BL), (f'{x} = {v}', OR)], 32, 52, 50), tall([(W, OR), (f'{m} {op} {c}', '#111'), (f'= {r}', '#111', 1)], 27, 34, 42)],
                 pre=f'{x} = {v}. ', claim=lambda z: f'{E} = {z}', v=n(r), w=n(w) if w > 0 else None, why=whyw, fix=f'Multiply first.',
                 cards=[('Put in the number', f'{{b:{x} = {v}}}. {k}{x} means {k} × {{b:{v}}}.', tx(110, 48, E, 32) + arr(94, 58, 94, 84) + tx(110, 114, f'{k} × <tspan fill="{BL}">{v}</tspan> {op} {c}', 30)), ('Multiply first', f'{k} × {{b:{v}}} = {{o:{m}}}.', hl(40, 24, 82, 36, LO) + tx(110, 50, W, 28) + arr(82, 62, 82, 86) + tx(96, 114, f'<tspan fill="{OR}">{m}</tspan> {op} {c}', 30)), ('Do the rest', f'{{o:{m}}} {op} {c} = {{y:{r}}}. {{g:✓}}', tall([(f'{m} {op} {c}', '#111'), (f'= {r}', '#111', 1)], 32, 54, 52))],
                 bad=f'{k}{x} is <b>not</b> {k}{v}. It is {k} × {v} = {m}.', sy=f'“{k} times {v} is {m}. {m} {"plus" if op == "+" else "minus"} {c} is {r}.”')
    return mk
def sub3(l):
    def mk(i):
        x, y = l.r.sample('abcdhkmnpqrt', 2); x, y = sorted((x, y)); k = l.R(2, 7); p, q = l.R(2, 11), l.R(2, 13); f = 0 if not i else l.R(4); op = '+'
        if p == q: return
        if f == 1: op = M
        if f in (0, 1): E, W, m = f'{k}{x} {op} {y}', f'{k} × {p} {op} {q}', k * p; r = ev(op, m, q); st = [f'Work it out: [[{m}]] {op} {q} = [[{r}]]']; put = f'{k} × [[{p}]] {op} [[{q}]]'; T1 = [ex(W), bar1(op, m, q), fm(p, [f'× {k}', f'{op} {q}'], '?')]
        elif f == 2: E, W, m, r = f'{x}{y}', f'{p} × {q}', p * q, p * q; st = [f'Work it out: {p} × {q} = [[{r}]]']; put = f'[[{p}]] × [[{q}]]'; T1 = [bmul(q, p), dict(k='array', rows=p, cols=q)]
        else: E, W, m, r = f'{x} + {y}', f'{p} + {q}', 0, p + q; st = [f'Work it out: {p} + {q} = [[{r}]]']; put = f'[[{p}]] + [[{q}]]'; T1 = tl('+', p, q)
        if r < 1: return
        return S(name='Two letters', T=f'{{b:{x} = {p}}} and {{o:{y} = {q}}}. {{y:Find the value of {E}.}}', drawn=None if f < 2 else tall([(E, '#111'), (f'{x} = {p}', BL), (f'{y} = {q}', OR)], 28, 34, 42), how=[f'Find each letter: {x} is [[{p}]], {y} is [[{q}]]', f'Put in both numbers: {put}'] + st, a=n(r), sum=[f'{W} = ?', n(r), f'{E} = {r}.'], tools=T1, key=(E, p, q),
                 say=(f'{x} is {p} and {y} is {q}. / I put in both numbers.', f'{W} = [{r}].'), cv=([f'Write {E} on paper.', f'Put {p} on the {x} and {q} on the {y}.', 'Work it out.'], [f'Write {E}.', f'Write {W} under it.', 'Work it out.']), figs=[tall([(E, '#111'), (f'{x} = {p}', BL), (f'{y} = {q}', OR)], 28, 34, 42), tall([(E, '#111'), (W, '#111'), (f'= {r}', '#111', 1)], 28, 34, 42)],
                 cards=[('Find each letter', f'{{b:{x}}} is {{b:{p}}}. {{o:{y}}} is {{o:{q}}}.', tx(110, 44, f'{k}<tspan fill="{BL}">{x}</tspan> {op} <tspan fill="{OR}">{y}</tspan>', 34) + arr(94, 54, 80, 82, BL) + arr(134, 54, 144, 82, OR) + tx(74, 108, str(p), 32, BL) + tx(148, 108, str(q), 32, OR)), ('Put in both numbers', f'{k}{x} means {k} × {{b:{p}}}. Then {op} {{o:{q}}}.', tx(110, 78, f'{k} × <tspan fill="{BL}">{p}</tspan> {op} <tspan fill="{OR}">{q}</tspan>', 32)), ('Work it out', f'Multiply first: {m}. Then {m} {op} {q} = {{y:{r}}}. {{g:✓}}', tall([(f'{m} {op} {q}', '#111'), (f'= {r}', '#111', 1)], 32, 54, 52))],
                 bad='Do not mix up the letters. Each letter has its <b>own</b> number.', sy=f'“{x} is {p} and {y} is {q}. {k} times {p}, {"plus" if op == "+" else "minus"} {q}, is {r}.”')
    return mk


# ------------------------------------------------------------------ formulas
F1 = [('A = lw', 'l is the length and w is the width.', 'lw', 'A', 'square cm', 'cm'), ('P = 4s', 's is the side of a square in cm.', 4, 'P', 'cm', 's'), ('d = 7w', 'w is the number of weeks. d is the number of days.', 7, 'd', 'days', 'w'), ('A = lw', 'l is the length and w is the width.', 'lw', 'A', 'square m', 'm'), ('l = 6a', 'a is the number of ants. l is the number of legs.', 6, 'l', 'legs', 'a'), ('c = 15t', 't is the number of tickets. c is the cost in QR.', 15, 'c', 'QR', 't'), ('m = 60h', 'h is the number of hours. m is the number of minutes.', 60, 'm', 'minutes', 'h'), ('l = 8s', 's is the number of spiders. l is the number of legs.', 8, 'l', 'legs', 's')]
def un(v, u): return f'QR {n(v)}' if u == 'QR' else f'{n(v)} {u}'
def form1(l):
    def mk(i):
        f, wd, k, L_, u, x = F1[i]
        if k == 'lw':
            a, b = l.R(6, 15), l.R(3, 10); W = f'{a} × {b}'; r = a * b; T = f'{{b:{f}}}. {wd} l = {{b:{a} {x}}} and w = {{o:{b} {x}}}. {{y:Find A.}}'; put = f'A = [[{a}]] × [[{b}]]'; T1 = [dict(k='array', rows=b, cols=a), bmul(b, a), dict(k='areamodel', a=b, b=a, split='place')]
            if a == b: return
        else: b = l.R(3, 13) if k < 60 else l.R(2, 7); a = k; W = f'{k} × {b}'; r = k * b; T = f'{{b:{f}}}. {wd} {{y:Find {L_} when}} {{o:{x} = {b}}}.'; put = f'{L_} = {k} × [[{b}]]'; T1 = [bmul(b, k), rtab(f'× {k}', b), col('×', max(k, b), min(k, b))]
        return S(name='Use a formula', ex_=f'{{b:{f}}}. l = {{b:{a} {x}}} and w = {{o:{b} {x}}}. {{y:Find A.}}', T=T, drawn=None if k == 'lw' else tall([(f, BL), (f'{L_} = {k} × {x}', '#111', 1)], 30, 54, 50), how=[f'Read the formula: lw means [[l × w]]' if k == 'lw' else f'Read the formula: {k}{x} means [[{k} × {x}]]', f'Put in the numbers: {put}', f'Work it out: {W} = [[{un(r, u)}]]'], a=un(r, u), sum=[f'{W} = ?', n(r), f'{L_} = {un(r, u)}.'], tools=T1,
                 say=('Each letter stands for a number. / I put the numbers in.', f'{W} = [{r}]. / {L_} = [{un(r, u)}].'), cv=([f'Write {f} on paper.', 'Put number cards on the letters you know.', 'Work it out.'], [f'Write {f}.', f'Write {W} under it.', 'Work it out. Write the unit.']), figs=[tall([(f, BL), (W.replace(' × ', ' and ') if k == 'lw' else f'{x} = {b}', OR)], 32, 52, 50), tall([(f, BL), (f'{L_} = {W}', '#111'), (f'{L_} = {n(r)}', '#111', 1)], 28, 34, 42)],
                 cards=[('Read the formula', f'{{b:l}} is the length. {{o:w}} is the width. {{y:lw}} means l × w.', tx(110, 40, 'A = lw', 30) + rect(30, 96, 62, 50, LB) + tx(78, 128, f'l = {a} {x}', 15, BL) + tx(134, 92, f'w = {b} {x}', 15, OR, 'start')), ('Put in the numbers', f'Write {{b:{a}}} for l and {{o:{b}}} for w.', tx(110, 50, 'A = l × w', 28) + arr(110, 60, 110, 84) + tx(110, 114, f'A = <tspan fill="{BL}">{a}</tspan> × <tspan fill="{OR}">{b}</tspan>', 28)), ('Work it out', f'{W} = {{y:{r}}}. The unit is {{y:square {x}}}. {{g:✓}}', tall([(W, '#111'), (f'= {r}', '#111'), (f'A = {r} square {x}', '#111', 1)], 26, 38, 44))],
                 bad=f'lw does <b>not</b> mean l + w. It means l × w.', sy=f'“A is l times w. {a} times {b} is {r}.”')
    return mk
F2 = [('A school trip', 'c = {k}p + {c}', 'p is the number of students. c is the cost in QR.', 'p', (5, 16), [20, 30, 50]), ('A bike shop', 'c = {k}h + {c}', 'h is the number of hours. c is the cost in QR.', 'h', (8, 13), [10, 15, 20]), ('A taxi', 'c = {k}k + {c}', 'k is the number of km. c is the cost in QR.', 'k', (2, 4), [5, 8, 10]), ('A swim club', 'c = {k}v + {c}', 'v is the number of visits. c is the cost in QR.', 'v', (10, 26), [40, 50, 60]), ('A phone plan', 'c = {k}m + {c}', 'm is the number of months. c is the cost in QR.', 'm', (50, 81), [30, 100]), ('A print shop', 'c = {k}s + {c}', 's is the number of shirts. c is the cost in QR.', 's', (20, 36), [25, 45]), ('A party hall', 'c = {k}g + {c}', 'g is the number of guests. c is the cost in QR.', 'g', (12, 31), [200, 300]), ('A boat ride', 'c = {k}h + {c}', 'h is the number of hours. c is the cost in QR.', 'h', (30, 61), [40, 50])]
def form2(l):
    def mk(i):
        pl, f, wd, x, (a, b), C = F2[i]; k = l.R(a, b); c = l.r.choice(C); v = l.R(3, 13); m = k * v; r = m + c; f = f.format(k=k, c=c); W = f'{k} × {v} + {c}'
        return S(name='A formula with two steps', T=f'{pl} uses {{b:{f}}}. {wd} {{y:Find c when}} {{o:{x} = {v}}}.', ex_=f'{pl}: {{b:{f}}}. {{y:Find c when}} {{o:{x} = {v}}}.', how=[f'Put in the number: c = {k} × [[{v}]] + {c}', f'Multiply first: {k} × {v} = [[{m}]]', f'Then add: {m} + {c} = [[QR {n(r)}]]'], a=f'QR {n(r)}', sum=[f'{W} = ?', n(r), f'c = QR {n(r)}.'], tools=[ex(W), fm(v, [f'× {k}', f'+ {c}'], '?'), badd(m, c)],
                 say=(f'{k}{x} means {k} × {x}. / I multiply, then I add.', f'{k} × {v} = [{n(m)}]. / {n(m)} + {c} = [{n(r)}].'), cv=([f'Write {f} on paper.', f'Put a card with {v} on the {x}.', 'Multiply first. Then add.'], [f'Write {f}.', f'Write c = {W} under it.', 'Work it out in 2 lines.']), figs=[tall([(f, BL), (f'{x} = {v}', OR)], 30, 52, 50), tall([(f'c = {W}', '#111'), (f'c = {n(m)} + {c}', '#111'), (f'c = QR {n(r)}', '#111', 1)], 25, 34, 42)],
                 cards=[('Put in the number', f'{{o:{x} = {v}}}. {k}{x} means {k} × {{o:{v}}}.', tx(110, 48, f, 28) + arr(98, 58, 98, 84) + tx(110, 114, f'c = {k} × <tspan fill="{OR}">{v}</tspan> + {c}', 24)), ('Multiply first', f'{k} × {{o:{v}}} = {{b:{n(m)}}}.', tall([(f'{k} × {v} = {n(m)}', '#111', 1), (f'c = {n(m)} + {c}', '#111')], 26, 54, 50)), ('Then add', f'{{b:{n(m)}}} + {c} = {n(r)}. c is in {{y:QR}}. {{g:✓}}', tall([(f'{n(m)} + {c} = {n(r)}', '#111'), (f'c = QR {n(r)}', '#111', 1)], 26, 54, 50))],
                 bad=f'Do not add {v} + {c} first. Multiply before you add.', sy=f'“{k} times {v} is {n(m)}. Add {c}. The cost is QR {n(r)}.”')
    return mk
F3 = [('A taxi costs {b:QR {c}} to start, then {o:QR {k}} for each km (k).', 'the cost (c)', 'c', 'k', 1), ('A spider has {o:{k} legs}. s is the number of spiders.', 'the legs (l)', 'l', 's', 0, 8), ('A pen costs {o:QR {k}}. p is the number of pens.', 'the cost (c)', 'c', 'p', 0, 4), ('A bike costs {b:QR {c}} to rent, then {o:QR {k}} for each hour (h).', 'the cost (c)', 'c', 'h', 1), ('One box holds {o:{k} eggs}. b is the number of boxes.', 'the eggs (e)', 'e', 'b', 0, 12), ('A trip costs {b:QR {c}} for the bus, then {o:QR {k}} for each student (s).', 'the cost (c)', 'c', 's', 1), ('A pool has {b:{c} L} of water. A tap adds {o:{k} L} each minute (m).', 'the water (w)', 'w', 'm', 1), ('A ticket costs {o:QR {k}}. A bag costs {b:QR {c}}. t is the number of tickets. Someone buys 1 bag and t tickets.', 'the cost (c)', 'c', 't', 1)]
def form3(l):
    def mk(i):
        i = [0, 3, 5, 1, 4, 2, 6, 7][i]; st, q, L_, x, two_, *z = F3[i]; one_, many = {'k': ('km', 'km'), 'h': ('hour', 'hours'), 's': ('student', 'students')}.get(x, ('one', 'of them')); k = z[0] if z else {0: 2}.get(i, l.R(3, 13) if i != 6 else l.R(8, 21)); c = {0: 5}.get(i, l.r.choice([10, 20, 30, 50, 100]) if i != 6 else l.r.choice([100, 200])); E = f'{k}{x}' + (f' + {c}' if two_ else ''); a = f'{L_} = {E}'; T = st.replace('{k}', str(k)).replace('{c}', str(c)) + f' {{y:Write a formula for {q}.}}'; t3 = 3 * k + (c if two_ else 0); W = f'{k} × 3' + (f' + {c}' if two_ else '')
        return S(name='Write a formula', T=T, how=[f'Find “for each”: {k} × {x} is [[{k}{x}]]', f'Find what comes once: [[{c if two_ else "nothing"}]]'] + [f'Write the formula: [[{a}]]'], a=a, sum=[f'{W} = ?', n(t3), f'Try {x} = 3: {L_} = {t3}. The formula is {a}.'], tools=[fm(3, [f'× {k}'] + ([f'+ {c}'] if two_ else []), '?'), ex(W) if two_ else bmul(3, k), rtab(f'× {k}' + (f' + {c}' if two_ else ''), 3)],
                 say=(f'There {"are" if k > 1 else "is"} {k} for each one, / so I multiply by {k}.', f'The formula is / [{a}].'), cv=([f'Make a table for {x} = 1, 2 and 3.', f'Each time, use {k} more.', 'Look for the rule.'], [f'Draw a machine. {x} goes in.', f'Write × {k}' + (f', then + {c}.' if two_ else '.'), f'{L_} comes out.']), figs=[machine([x, '?'] if not two_ else [x, '', '?'], [f'× {k}'] + ([f'+ {c}'] if two_ else [])), machine([x, L_] if not two_ else [x, f'{k}{x}', L_], [f'× {k}'] + ([f'+ {c}'] if two_ else []), 24) + tx(110, 112, a, 26, BL)],
                 cards=[('Find “for each”', f'{{o:QR {k} for each}} {one_} means {k} × {x}. We write {{o:{k}{x}}}.', tall([(f'1 {one_}: {k}', '#111'), (f'2 {many}: {k} × 2', '#111'), (f'{x} {many}: {k}{x}', OR, 1)], 23, 36, 42)), ('Find what comes once', f'{{b:QR {c}}} is only at the start. We {{y:add}} it one time.', tall([(f'{k}{x}', OR), (f'{k}{x} + {c}', '#111', 1)], 32, 54, 54)), ('Write the formula', f'c is the cost. {{y:c = {E}}}. {{g:✓}}', machine([x, f'{k}{x}', 'c'], [f'× {k}', f'+ {c}'], 28) + tx(110, 122, a, 25, BL))],
                 bad=f'Do not write {k + c}{x}. We pay the {c} only <b>one</b> time.', sy=f'“{k} for each km, plus {c}. c = {E}.”')
    return mk


# ------------------------------------------------------------------ equations
def eqbar(op, x, b, c, q=True, y=54):
    X = x if q else None; t = lambda v: x if q else n(v)
    if op == '+': k = c - b; return pbar([(t(k), max(k, c * .3), YE, '#111'), (n(b), max(b, c * .3), LO, OR)], y, n(c))
    if op == M: k = c + b; return pbar([(n(c), max(c, k * .3), LB, BL), (n(b), max(b, k * .3), LO, OR)], y, t(k), q)
    if op == '×': return ''.join(rect(10 + j * 200 / b, 200 / b, y, 38, YE, t(c // b), '#111', min(20, 200 / b / len(t(c // b)) * 1.5)) for j in range(b)) + top(10, 210, y - 6, n(c)) + tx(110, y + 60, f'{b} equal parts', 16, OR)
    return ''.join(rect(10 + j * 200 / b, 200 / b, y, 38, LB, n(c), BL, min(20, 200 / b / len(n(c)) * 1.5)) for j in range(b)) + top(10, 210, y - 6, t(c * b), q=q) + tx(110, y + 60, f'{b} equal parts', 16, OR)
def eq1(l, ops, bar=False, let=None, big=False):
    """x op b = c. The steps: the inverse on both sides, or the bar"""
    def mk(i):
        op = ops[(i + (i > 4)) % len(ops)]; x = let or l.r.choice('abcdhkmnpqtxy'); v = l.R(3, 13) if op in '×÷' else l.R(6, 60 if i > 2 else 25); b = l.R(2, 10 if not bar else 9) if op in '×÷' else l.R(3, 50 if i > 2 else 15)
        if op == '÷': v = l.R(3, 13) * b
        if op == M and v <= b + 2: return
        c = ev(op, v, b); E = (f'{b}{x}' if not bar else f'{b} × {x}') if op == '×' else f'{x} {op} {b}'; flip = not bar and i > 4 and l.R(2); eqn = f'{n(c)} = {E}' if flip else f'{E} = {n(c)}'; iv = f'{INV[op]} {b}'; sm = f'{n(c)} {iv}'; ck = f'{b} × {v}' if op == '×' else f'{v} {op} {b}'
        sg = '+ or −?' if op in '+' + M else '× or ÷?'; w = ev(op, c, b); inv = {'+': 'We know the whole and 1 part', M: 'We know both parts', '×': 'The parts are equal', '÷': 'We know 1 part'}[op]
        S1 = [f'Find the inverse of {op} {b}: [[{iv}]]', f'Do it to both sides: {sm} = [[{v}]]', f'Check: {ck} = [[{n(c)}]]'] if not bar else [{'+': f'Draw the bar: the whole is [[{c}]]', M: f'Draw the bar: parts [[{c}]] and {b}', '×': f'Draw the bar: [[{b}]] equal parts', '÷': f'Draw the bar: {b} parts of [[{c}]]'}[op], f'{sg} {sm} = [[{v}]]', f'Check: {ck} = [[{n(c)}]]']
        nm = {'+': 'Equations with + and −', M: 'Equations with + and −', '×': 'Equations with × and ÷', '÷': 'Equations with × and ÷'}[op]
        both = tx(66, 40, E, 24) + tx(110, 40, '=', 24) + tx(150, 40, n(c), 24, BL) + tx(66, 74, iv, 20, RE) + tx(150, 74, iv, 20, RE) + f'<line x1="20" x2="200" y1="84" y2="84" stroke="#111" stroke-width="1.8"/>'
        return S(name=nm, q='m', T=f'Solve {{b:{eqn}}}.', how=S1, a=n(v), sum=[f'{sm} = ?', n(v), f'{x} = {n(v)}.'], tools=[bar1(INV[op], c, b), fm('?', [f'{op} {b}'], c, v)] + ([dict(k='equationbalance', left=f'? {op} {b}', right=str(c), answer=v)] if op == '+' and c < 30 else [col(INV[op], c, b)]), key=(op, v, b),
                 say=((f'The inverse of {op} {b} is {iv}. / I do it to both sides.' if not bar else f'{inv}, / so I {VERB[INV[op]].lower()}.'), f'{sm} = [{v}]. / {x} = [{v}].'), cv=([f'Put {x} on a card.', f'Build the equation with a bar or counters: {eqn}.', f'Undo {op} {b}: {iv}.'], [f'Draw a bar for {eqn}.', f'Write {x} on the part you do not know.', f'Find {x}.']), figs=[eqbar(op, x, b, c), eqbar(op, x, b, c, False)],
                 pre=f'{eqn}. ', claim=lambda z: f'{x} = {z}', v=n(v), w=n(w) if w > 0 and w % 1 == 0 else None, why=f'used {op} {b}, not {iv}', fix='Use the inverse.',
                 cards=[('Find the inverse', f'{x} has {{o:{op} {b}}}. The inverse of {{o:{op} {b}}} is {{r:{iv}}}.', eqbar(op, x, b, c, True, 50)), ('Do it to both sides', f'{{r:{iv}}} on the left and {{r:{iv}}} on the right.', both + tx(66, 114, x, 26) + tx(110, 114, '=', 24) + hl(126, 92, 48, 30) + tx(150, 114, n(v), 26)), ('Check', f'Put {{y:{v}}} in the place of {x}: {ck} = {n(c)}. {{g:✓}}', eqbar(op, x, b, c, False, 50))] if not bar else
                       [('Draw the bar', {'+': f'The {{b:whole}} is {c}. One part is {{o:{b}}}. The other part is {{y:{x}}}.', M: f'Take {{o:{b}}} from {{y:{x}}} and {{b:{c}}} is left.', '×': f'{b} {{o:equal parts}} of {{y:{x}}} make {c}.', '÷': f'{{y:{x}}} is cut into {b} equal parts of {{b:{c}}}.'}[op], eqbar(op, x, b, c, True, 50)), (sg, {'+': 'We know the whole and one part, so we {y:subtract}.', M: 'We know both parts, so we {y:add}.', '×': 'The parts are equal. We want 1 part, so we {y:divide}.', '÷': 'The parts are equal. We want the whole, so we {y:multiply}.'}[op], tall([(sm, '#111'), (f'= {v}', '#111', 1)], 30, 54, 50)), ('Check', f'Put {{y:{v}}} in the place of {x}: {ck} = {c}. {{g:✓}}', eqbar(op, x, b, c, False, 50))],
                 bad=(f'Do not use {op} {b} again. {op} and {INV[op]} are opposites.' if not bar else f'{x} is <b>not</b> {n(w)}. Look at the bar: {x} is {"smaller" if v < c else "bigger"} than {c}.'), sy=f'“{sm} = {v}. So {x} is {v}.”')
    return mk
def eq2(l, op):
    def mk(i):
        x = l.r.choice('abcdghkmnpwxy'); k, v, c = l.R(2, 10), l.R(2, 13), l.R(1, 25); m = k * v; r = ev(op, m, c)
        if r < 3 or c == m or k == 2 and not i: return
        E = f'{k}{x} {op} {c}'; iv = f'{INV[op]} {c}'; w = r / k + (-c if op == '+' else c); W = f'({r} {iv}) ÷ {k}'; kb = min(k, 9)
        def b(q, y=54):
            u = 150 if op == '+' else 200; o = ''.join(rect(10 + j * u / k, u / k, y, 38, YE if q < 2 else LB, x if q < 2 else str(v), '#111', min(19, u / k / len(str(v) if q > 1 else x) * 1.4)) for j in range(k))
            return o + (rect(160, 50, y, 38, LO, str(c), OR, 19) + top(10, 210, y - 6, str(r)) + (top(10, 160, y + 72, '') .replace('v-7', 'v7').replace('v7"', 'v-7"') if 0 else (tx(85, y + 62, str(m), 19, BL) if q else '')) if op == '+' else f'<path d="M{10 + 200 * max(.45, r / m):.1f} {y - 12}V{y + 38}" stroke="{RE}" stroke-width="2.4" stroke-dasharray="5 4"/>' + tx(10 + 100 * max(.45, r / m), y - 14, str(r), 19, BL) + tx(10 + 200 * (max(.45, r / m) + 1) / 2, y - 14, str(c), 19, OR) + (tx(110, y + 62, f'{r} + {c} = {m}', 19, BL) if q else ''))
        return S(name=f'Undo {op}, then divide', q='m', T=f'Solve {{b:{E} = {r}}}.', how=[f'Undo {op} {c} first: {r} {iv} = [[{m}]]', f'Then divide: {m} ÷ {k} = [[{v}]]', f'Check: {k} × {v} {op} {c} = [[{r}]]'], a=str(v), sum=[f'{W} = ?', str(v), f'{x} = {v}.'], tools=[fm('?', [f'× {k}', f'{op} {c}'], r, v), ex(W), bdiv(m, k)], key=(k, op, c, v),
                 say=(f'First I undo {op} {c}. / Then I undo × {k}.', f'{r} {iv} = [{m}]. / {m} ÷ {k} = [{v}].'), cv=([f'Put {r} counters on the table.' if r < 40 else f'Make {r} with place value counters.', f'{"Take away" if op == "+" else "Add"} {c}.', f'Share {m} between {k} groups.'], [f'Draw a bar with {k} equal parts of {x}.', f'Mark the {c}. The bar shows {r}.', f'Find {k}{x}. Then find {x}.']), figs=[b(0), b(2)],
                 pre=f'{E} = {r}. ', claim=lambda z: f'{x} = {z}', v=str(v), w=str(m) if i % 2 == 0 else (n(ev(op, r, c) / k) if ev(op, r, c) > 0 and ev(op, r, c) % k == 0 else str(m)), why=f'found {k}{x}, not {x}' if (i % 2 == 0 or not (ev(op, r, c) > 0 and ev(op, r, c) % k == 0)) else f'did not undo {op} {c}', fix='Undo both steps.',
                 cards=[(f'Undo {op} {c} first', f'The inverse of {{o:{op} {c}}} is {{r:{iv}}}. {r} {{r:{iv}}} = {{b:{m}}}.', b(1, 50)), ('Then divide', f'{k}{x} = {{b:{m}}}. {{b:{m}}} ÷ {k} = {{y:{v}}}.', tall([(f'{k}{x} = {m}', BL), (f'{m} ÷ {k} = {v}', '#111'), (f'{x} = {v}', '#111', 1)], 25, 36, 43)), ('Check', f'{k} × {{y:{v}}} {op} {c} = {r}. {{g:✓}}', b(2, 50))],
                 bad=f'Do not stop at {m}. {m} is {k}{x}, not {x}.', sy=f'“Undo {op} {c}: {m}. Then {m} ÷ {k} = {v}. {x} is {v}.”')
    return mk
STW = [('{who} thinks of a number, n. {who} multiplies it by {k}, then adds {c}. The answer is {r}.', '+', 'Find n.', ''), ('{who} thinks of a number, n. {who} multiplies it by {k}, then subtracts {c}. The answer is {r}.', M, 'Find n.', ''), ('{k} pens cost QR n each. A bag costs QR {c}. The total is QR {r}.', '+', 'Find the cost of 1 pen.', 'QR'), ('{k} boxes hold n eggs each. There are {c} more eggs. There are {r} eggs in all.', '+', 'How many eggs are in 1 box?', 'eggs'), ('{who} has {k} bags with n dates each. {who} eats {c} dates. {r} dates are left.', M, 'How many dates were in 1 bag?', 'dates'), ('{k} tickets cost QR n each. The bus costs QR {c}. The total is QR {r}.', '+', 'Find the cost of 1 ticket.', 'QR'), ('{who} thinks of a number, n. {who} doubles it, then adds {c}. The answer is {r}.', '+', 'Find n.', ''), ('{k} shelves have n books each. {c} books are sold. {r} books are left.', M, 'How many books were on 1 shelf?', 'books')]
def eqs(l):
    def mk(i):
        st, op, q, u = STW[i]; k = 2 if 'doubles' in st else l.R(3, 8); v = l.R(4, 16); c = l.R(3, 20); m = k * v; r = ev(op, m, c); who = l.r.choice(l.who)
        if u == 'eggs': v = 6 if v < 9 else 12; m = k * v; c = l.R(2, 6); r = m + c
        if r < 5: return
        E = f'{k}n {op} {c} = {r}'; iv = f'{INV[op]} {c}'; W = f'({r} {iv}) ÷ {k}'; a = f'QR {v}' if u == 'QR' else f'{v} {u}'.strip(); T = st.format(who=who, k=k, c=c, r=r)
        return S(name='Write it, then solve it', T=f'{T} {{y:{q}}}', how=[f'Write it: [[{E}]]', f'Undo each step: {r} {iv} = [[{m}]], {m} ÷ {k} = [[{v}]]', f'Check: {k} × {v} {op} {c} = [[{r}]]'], a=a, sum=[f'{W} = ?', str(v), f'n = {v}.' if not u else f'The answer is {a}.'], tools=[fm('?', [f'× {k}', f'{op} {c}'], r, v), ex(W), bdiv(m, k)],
                 say=('I write the story as an equation. / Then I undo each step.', f'{r} {iv} = [{m}]. / {m} ÷ {k} = [{v}].'), cv=(['Act out the story with number cards.', f'Start at the end: {r}.', 'Undo the last step first.'], ['Draw a machine for the story.', f'Write × {k}, then {op} {c}.', f'Go back from {r}.']), figs=[machine(['n', '', str(r)], [f'× {k}', f'{op} {c}']), machine([str(v), str(m), str(r)], [f'× {k}', f'{op} {c}'], 34, [f'÷ {k}', iv])],
                 cards=[('Write it', f'Times {k} is {{b:{k}n}}. Then {{o:{op} {c}}}. The answer is {r}.', machine(['n', f'{k}n', str(r)], [f'× {k}', f'{op} {c}'], 28) + tx(110, 122, E, 23, BL)), ('Undo each step', f'Undo {{o:{op} {c}}} first. Then undo {{o:× {k}}}.', tall([(f'{r} {iv} = {m}', '#111'), (f'{m} ÷ {k} = {v}', '#111', 1)], 26, 54, 50)), ('Check', f'n = {{y:{v}}}. {v} × {k} = {m}. {m} {op} {c} = {r}. {{g:✓}}', machine([str(v), str(m), str(r)], [f'× {k}', f'{op} {c}'], 48))],
                 bad='Do not work from the start. Begin with the answer and go <b>back</b>.', sy=f'“{k}n {"plus" if op == "+" else "minus"} {c} is {r}. n is {v}.”')
    return mk
BST = [('{who} has n stickers. {who} gets {b} more. Now {who} has {c}.', '+', 'Find the number of stickers at the start.', 'stickers'), ('{who} has n dates. {who} eats {b}. {c} are left.', M, 'Find the number of dates at the start.', 'dates'), ('{b} bags hold {c} oranges. Each bag holds n oranges.', '×', 'How many oranges are in 1 bag?', 'oranges'), ('{b} friends share QR n equally. Each friend gets QR {c}.', '÷', 'How much money do they share?', 'QR'), ('A shop has n pens. It gets {b} more pens. Now it has {c} pens.', '+', 'Find the number of pens at the start.', 'pens'), ('{b} boxes hold {c} books. Each box holds n books.', '×', 'How many books are in 1 box?', 'books'), ('A bus has n people. {b} people get off. {c} people are left.', M, 'How many people were on the bus?', 'people'), ('{b} tickets cost QR {c}. Each ticket costs QR n.', '×', 'How much is 1 ticket?', 'QR')]
def eqb(l):
    def mk(i):
        st, op, q, u = BST[i]; b = l.R(3, 9) if op in '×÷' else l.R(6, 25); v = l.R(6, 16) if op == '×' else b * l.R(6, 16) if op == '÷' else l.R(12, 48); who = l.r.choice(l.who)
        if op == M and v < b + 5 or (u == 'people' and v > 45): return
        c = ev(op, v, b); E = (f'{b} × n' if op == '×' else f'n {op} {b}') + f' = {c}'; sm = f'{c} {INV[op]} {b}'; a = f'QR {v}' if u == 'QR' else f'{v} {u}'
        return S(name='Solve a story', T=st.format(who=who, b=b, c=c) + f' {{y:{q.format(who=who)}}}', how=[f'Write the equation: [[{E}]]', 'Draw the bar', f'Find n: {sm} = [[{a}]]'], a=a, sum=[f'{sm} = ?', n(v), f'n = {v}. The answer is {a}.'], tools=[bar1(INV[op], c, b), fm('?', [f'{op} {b}'], c, v), col(INV[op], c, b)],
                 say=('I write the story as an equation. / Then I draw a bar.', f'{sm} = [{v}]. / The answer is [{a}].'), cv=(['Act out the story with counters or cards.', f'You know {c} and {b}.', 'Find n.'], ['Draw a bar for the story.', 'Write n on the part you do not know.', 'Find n.']), figs=[eqbar(op, 'n', b, c), eqbar(op, 'n', b, c, False)],
                 cards=[('Write the equation', f'n is what we do not know. {{o:{b} more}} is + {b}. {{b:{c}}} is the whole.', tall([(E, BL)], 30, 74)), ('Draw the bar', f'We know the whole and one part, so we {{y:subtract}}.', eqbar(op, 'n', b, c, True, 50)), ('Find n', f'{sm} = {{y:{v}}}. The answer is {a}. {{g:✓}}', eqbar(op, 'n', b, c, False, 50))],
                 bad=f'Do not add {c} + {b}. {c} is already the whole.', sy=f'“n + {b} is {c}. {sm} is {v}. n is {v}.”')
    return mk


# ------------------------------------------------------------------ write expressions and equations
WE = [('{b} more than {x}', '+'), ('{b} less than {x}', M), ('{x} multiplied by {b}', '×'), ('double {x}', '2'), ('{x} divided by {b}', '÷'), ('{b} times {x}, then add {c}', '×+'), ('{b} times {x}, then subtract {c}', '×-'), ('{b} added to {x}', '+')]
def exw(l):
    def mk(i):
        w, k = WE[{0: 5}.get(i, {5: 6, 6: 4, 7: 5}.get(i, i - 1))]; x = l.r.choice('abdhkmnpty'); b = 2 if k == '2' else l.R(3, 13); c = l.R(2, 12); w = w.format(b=b, c=c, x=x)
        if b == c: return
        E = {'+': f'{x} + {b}', M: f'{x} {M} {b}', '×': f'{b}{x}', '2': f'2{x}', '÷': f'{x} ÷ {b}', '×+': f'{b}{x} + {c}', '×-': f'{b}{x} {M} {c}'}[k]; v = 12 * b if k == '÷' else 15 if k in '+' + M else 10; ru = {'+': [f'+ {b}'], M: [f'{M} {b}'], '×': [f'× {b}'], '2': ['× 2'], '÷': [f'÷ {b}'], '×+': [f'× {b}', f'+ {c}'], '×-': [f'× {b}', f'{M} {c}']}[k]; m = ev(ru[0][0], v, b); r = ev(ru[1][0], m, c) if len(ru) > 1 else m; W = f'{v} {" ".join(ru)}'
        lp = x if k in '+' + M + '÷' else f'{b}{x}'; h = [f'Write the letter part: [[{lp}]]', f'Write the next part: [[{ru[-1] if lp == x or len(ru) > 1 else "nothing"}]]']
        return S(name='Words to an expression', T=f'Write an expression: {{b:{w}}}.', drawn=tall([(w.split(',')[0], '#111'), (lp, BL, 1)], 28, 54, 52), how=h + [f'Write and read it: [[{E}]]'], a=E, sum=[f'{W} = ?', n(r), f'Try {x} = {v}: the value is {n(r)}. The expression is {E}.'], tools=[fm(v, ru, '?'), ex(W), rtab(' '.join(ru), v)],
                 say=(f'{x} stands for a number I do not know. / I write the words with signs.', f'The expression is [{E}].'), cv=([f'Put {x} on a card.', 'Put a sign card for each word.', 'Read it back.'], [f'Draw a machine. {x} goes in.', 'Write each rule.', 'Write what comes out.']), figs=[machine([x, '?'], ru) if len(ru) < 2 else machine([x, '', '?'], ru), machine([x, E.replace(' ', '')], ru, 26) + tx(110, 112, E, 26, BL) if len(ru) < 2 else machine([x, f'{b}{x}', '?'], ru, 26).replace('>?<', '><').replace(YE, '#fff') + tx(110, 112, E, 26, BL)],
                 cards=[('Write the letter part', f'{b} times {x} is {b} × {x}. We write {{b:{b}{x}}}.', tall([(f'{b} × {x}', '#111'), (f'{b}{x}', BL, 1)], 32, 54, 52)), ('Write the next part', f'“Then add {c}” means {{o:+ {c}}}.', tx(110, 76, f'<tspan fill="{BL}">{b}{x}</tspan> <tspan fill="{OR}">+ {c}</tspan>', 34)), ('Write and read it', f'{{y:{E}}}: {w}. {{g:✓}}', machine([x, f'{b}{x}', ''], ru, 26) + tx(110, 118, E, 27, BL))],
                 bad=f'Do not write {b + c}{x}. {b}{x} and {c} are <b>not</b> the same kind.', sy=f'“{b} times {x} is {b}{x}. Then plus {c}: {E}.”')
    return mk
def exs(l):
    def mk(i):
        x = l.r.choice('abcdhkmnpty'); a, b = l.R(2, 8), l.R(1, 7); c = l.R(1, 10); d = l.R(1, 10); f = 0 if not i else i % 3; t = lambda k: x if k == 1 else f'{k}{x}'; s = a + b
        if a == b or a == c: return
        if f == 0: E, A = f'{t(a)} + {c} + {t(b)}', f'{s}{x} + {c}'; pc = [a, b, c, 0]
        elif f == 1: E, A = f'{t(a)} + {t(b)} + {c} + {d}', f'{s}{x} + {c + d}'; pc = [a, b, c, d]
        else:
            if a <= b + 1: return
            E, A, s = f'{t(a)} + {c} {M} {t(b)}', f'{a - b}{x} + {c}', a - b; pc = [a, -b, c, 0]
        cube = lambda n_, X, y, cl: ''.join(rect(X + j * 20, 17, y, 17, cl, x, '#111', 13) for j in range(n_)); one = lambda n_, X, y: ''.join(dot(X + 7 + j * 17, y, '', O5, 6.5) for j in range(n_)); W = 10
        before = cube(a, 10, 14, B5) + (cube(b, 10, 42, LB) if f < 2 else ''.join(f'<path d="M{10 + (a - 1 - j) * 20} 31l17 -17" stroke="{RE}" stroke-width="2.4"/>' for j in range(b))) + one(c, 10, 80) + one(d if f == 1 else 0, 10, 102)
        after = (cube(a, 10, 14, B5) + cube(b, 10, 42, LB) if f < 2 else cube(s, 10, 14, B5)) + one(pc[2] + pc[3], 10, 80) if pc[2] + pc[3] < 12 else before
        two_ = tx(110, 124, f'= {A}', 21, BL)
        return S(name='Make it shorter', q='m', T=f'Simplify {{b:{E}}}.', ex_=f'Simplify {E}.', how=[f'Find the letters: {t(a)} and [[{t(b)}]]', f'Put them together: {t(a)} {M if f == 2 else "+"} {t(b)} = [[{t(s)}]]', f'Write the number too: [[{A}]]'], a=A, sum=[f'{a} {M if f == 2 else "+"} {b} = ?', str(s), f'So {E} = {A}.'], tools=[bar1(M if f == 2 else '+', a, b), nl(0, 20, 1, (a, s, f'{M if f == 2 else "+"}{b}')), dict(k='partwhole', whole='?', parts=[a, b], answer=s) if f < 2 else dict(k='partwhole', whole=a, parts=[b, '?'], answer=s)],
                 say=('I put the letters together. / I put the numbers together.', f'{E} / = [{A}].'), cv=([f'Use a cube for each {x} and a counter for each 1.', 'Put the cubes together.', 'Put the counters together.'], [f'Draw a box for each {x}.', 'Draw a dot for each 1.', 'Count the boxes and the dots.']), figs=[before, after + two_],
                 cards=[('Find the letters', f'{{b:{t(a)}}} and {{b:{t(b)}}} are the same kind.', before), ('Put them together', f'{t(a)} + {t(b)} = {{b:{s}{x}}}. That is {s} boxes.', tall([(f'{t(a)} + {t(b)}', '#111'), (f'= {s}{x}', BL, 1)], 30, 54, 50)), ('Write the number too', f'{{o:{c}}} has no {x}. It stays: {{y:{A}}}. {{g:✓}}', after + two_)],
                 bad=f'{A} is <b>not</b> {s + c}{x}. {c} is a number with no {x}.', sy=f'“{t(a)} and {t(b)} make {s}{x}. The {c} stays.”')
    return mk
XS = [('A pen costs QR p. A bag costs QR {c}. {who} buys {k} pens and 1 bag.', 'Write an expression for the cost.', 'p', 2), ('{who} has s stickers. {who} buys {c} more.', 'Write an expression for all the stickers.', 's', 1), ('{who} has d dates. {who} eats {c} dates.', 'Write an expression for the dates that are left.', 'd', -1), ('A box holds e eggs. There are {k} boxes.', 'Write an expression for all the eggs.', 'e', 0), ('A ticket costs QR t. The bus costs QR {c}. {who} pays for {k} tickets and the bus.', 'Write an expression for the cost.', 't', 2), ('A rope is r m long. {who} cuts off {c} m.', 'Write an expression for the rope that is left.', 'r', -1), ('A table has b books. A shelf has {k} times as many books. Then {c} more books go on the shelf.', 'Write an expression for the books on the shelf.', 'b', 2), ('A juice costs QR j. {who} buys {k} juices and a cake for QR {c}.', 'Write an expression for the cost.', 'j', 2)]
def exst(l):
    def mk(i):
        st, q, x, f = XS[i]; k = l.R(3, 9); c = l.R(4, 16); who = l.r.choice(l.who); E = {1: f'{x} + {c}', -1: f'{x} {M} {c}', 0: f'{k}{x}', 2: f'{k}{x} + {c}'}[f]; ru = {1: [f'+ {c}'], -1: [f'{M} {c}'], 0: [f'× {k}'], 2: [f'× {k}', f'+ {c}']}[f]; v = 20; m = ev(ru[0][0], v, k if f in (0, 2) else c); r = m + c if f == 2 else m
        h = [f'Read the letter: we do not know [[{x}]]', f'Write the letter part: [[{f"{k}{x}" if f in (0, 2) else x}]]', f'Write the next part: [[{E}]]' if f else f'Write the expression: [[{E}]]']; nn = dict(p='1 pen', s='stickers', d='dates', e='1 box', t='1 ticket', r='rope', b='table', j='1 juice')[x]
        return S(name='A story as an expression', T=st.format(who=who, k=k, c=c) + f' {{y:{q}}}', how=h, a=E, sum=[f'{v} {" ".join(ru)} = ?', n(r), f'Try {x} = {v}: the value is {n(r)}. The expression is {E}.'], tools=[fm(v, ru, '?'), ex(f'{v} {" ".join(ru)}'), rtab(' '.join(ru), v)], say=(f'{x} is the number I do not know. / I write what happens to it.', f'The expression is [{E}].'), cv=([f'Put {x} on a card.', 'Act out the story.', 'Put a sign card for each part.'], [f'Draw a machine. {x} goes in.', 'Write what the story does to it.', 'Write the expression.']),
                 figs=[machine([x, '?'], ru) if len(ru) < 2 else machine([x, '', '?'], ru), (machine([x, ''], ru, 26) if len(ru) < 2 else machine([x, f'{k}{x}', ''], ru, 26)) + tx(110, 112, E, 26, BL)],
                 cards=[('Read the letter', f'1 pen costs {{b:QR {x}}}. We do not know this number.', rect(40, 140, 48, 40, LB, f'{nn}: {x}', BL, 19)), ('Write the letter part', f'{k} pens cost {k} × {x}. We write {{b:{k}{x}}}.', ''.join(rect(10 + j * 200 / k, 200 / k, 44, 38, LB, x, BL, 17) for j in range(k)) + tx(110, 112, f'{k}{x}', 26, BL)), ('Write the next part', f'The bag is {{o:QR {c}}} more: {{y:{E}}}. {{g:✓}}', pbar([(x, 1, LB, BL)] * k + [(str(c), max(1.5, k * .4), LO, OR)], 44) + tx(110, 112, E, 26))],
                 bad=f'Do not write {k + c}{x}. The bag does not cost {x}.', sy=f'“{k} pens cost {k}{x}. Add {c} for the bag: {E}.”')
    return mk
def eqb2(l):
    """a bar in words: k equal parts of x, and maybe one more part"""
    def mk(i):
        x = l.r.choice('abhkmnpwxy'); two_ = i in (0, 2, 3, 5, 6); k = 3 if not i else l.R(2, 9 if not two_ else 6); v = l.R(4, 16); c = l.R(3, 30); m = k * v; r = m + c if two_ else m
        if c == k: return
        A = f'{k}{x} + {c} = {r}' if two_ else f'{k}{x} = {r}'; q = f'({r} {M} {c}) ÷ {k}' if two_ else f'{r} ÷ {k}'; F = lambda q_: pbar([(x if q_ else str(v), 1, LB, BL)] * k + ([(str(c), max(.8, k * .3), LO, OR)] if two_ else []), 48, str(r))
        T = f'A bar has {{b:{k} equal parts}}. Each part is {{b:{x}}}. ' + (f'1 more part is {{o:{c}}}. ' if two_ else '') + f'The whole is {r}. {{y:Write the equation.}}'
        return S(name='A bar as an equation', T=T, how=['Draw the bar', f'Write the equal parts: [[{k}{x}]]', f'Write the whole: [[{A}]]'], a=A, sum=[f'{q} = ?', str(v), f'{x} = {v}. The equation is {A}.'], tools=[None if two_ else dict(k='barmodel', mode='share', total=m, groups=k, each='?', answer=v), fm('?', [f'× {k}'] + ([f'+ {c}'] if two_ else []), r, v), ex(q) if two_ else col('÷', r, k)],
                 say=('I draw the bar. / All the parts make the whole.', f'The equation is [{A}].'), cv=([f'Cut {k} strips of the same length. Write {x} on each.', f'Add a strip for {c}.' if two_ else 'Put them in a line.', f'The whole line is {r}.'], [f'Draw {k} equal parts. Write {x} in each.', f'Draw 1 more part. Write {c}.' if two_ else 'Draw a line over the bar.', f'Write {r} over the bar.']), figs=[F(True), F(True) + tx(110, 118, A, 24, BL)],
                 cards=[('Draw the bar', f'Draw {{b:{k} parts}} of {{b:{x}}}. Draw 1 part of {{o:{c}}}.', F(True)), ('Write the equal parts', f'{{b:{x} + {x} + {x}}} is written {{b:{k}{x}}}.', tall([(' + '.join([x] * k), BL), (f'{k}{x}', BL, 1)], 32, 54, 52)), ('Write the whole', f'Add {{o:{c}}}. The whole is {r}: {{y:{A}}}. {{g:✓}}', F(True) + tx(110, 122, A, 25))],
                 bad=f'Do not write {x} + {c} = {r}. There are {k} parts of {x}.', sy=f'“{k} parts of {x} and {c} make {r}.”')
    return mk
QW = [('×+', 'I think of a number, {x}. I multiply it by {k}. I add {c}. The answer is {r}.'), ('+', 'I think of a number, {x}. I add {c}. The answer is {r}.'), ('×-', 'I think of a number, {x}. I multiply it by {k}. I subtract {c}. The answer is {r}.'), ('×', 'I think of a number, {x}. I multiply it by {k}. The answer is {r}.'), ('×+', 'I think of a number, {x}. I multiply it by {k}. I add {c}. The answer is {r}.'), ('÷', 'I think of a number, {x}. I divide it by {k}. The answer is {r}.'), ('×-', 'I think of a number, {x}. I multiply it by {k}. I subtract {c}. The answer is {r}.'), ('×-', 'I think of a number, {x}. I multiply it by {k}. I subtract {c}. The answer is {r}.')]
QS = [('×+', '1 pen costs QR p. {k} pens and a QR {c} ruler cost QR {r} in all.', 'p'), ('×', '1 bag holds a apples. {k} bags hold {r} apples in all.', 'a'), ('×+', '1 ticket costs QR t. {k} tickets and a QR {c} drink cost QR {r} in all.', 't'), ('+', 'There are b boys and {c} girls. There are {r} children in all.', 'b'), ('×-', '1 box holds e eggs. {who} has {k} boxes. {who} uses {c} eggs. {r} eggs are left.', 'e'), ('÷', '{k} friends share m dates equally. Each friend gets {r} dates.', 'm'), ('×+', '1 shelf holds b books. {k} full shelves and {c} more books make {r} books.', 'b'), ('×+', '1 cake costs QR c. {k} cakes and a QR {c} juice cost QR {r} in all.', 'c')]
def eqw(l, story):
    def mk(i):
        z = (QS if story else QW)[[0, 2, 4, 3, 1, 5, 6, 7][i] if story else i]; f, st = z[0], z[1]; x = z[2] if story else l.r.choice('abhkmnpty'); k, c = l.R(2, 10) if i else l.R(3, 6), l.R(3, 20); v = l.R(3, 13) if f != '÷' else k * l.R(4, 13)
        if story and st.startswith('1 box'): v = 12; c = l.R(2, 11)
        ru = {'×+': [f'× {k}', f'+ {c}'], '×-': [f'× {k}', f'{M} {c}'], '×': [f'× {k}'], '+': [f'+ {c}'], '÷': [f'÷ {k}']}[f]; m = ev(ru[0][0], v, c if f == '+' else k); r = ev(ru[1][0], m, c) if len(ru) > 1 else m
        if r < 4 or k == c or m == c: return
        E = {'×+': f'{k}{x} + {c}', '×-': f'{k}{x} {M} {c}', '×': f'{k}{x}', '+': f'{x} + {c}', '÷': f'{x} ÷ {k}'}[f]; A = f'{E} = {r}'; q = {'×+': f'({r} {M} {c}) ÷ {k}', '×-': f'({r} + {c}) ÷ {k}', '×': f'{r} ÷ {k}', '+': f'{r} {M} {c}', '÷': f'{r} × {k}'}[f]
        lp = x if f in '+÷' else f'{k}{x}'; h = [f'Write the letter part: [[{lp}]]', f'Write the next part: [[{ru[-1] if lp == x or len(ru) > 1 else "nothing"}]]']
        return S(name='A story as an equation' if story else 'Think of a number', T=st.format(x=f'{{b:{x}}}' if 0 else x, k=k, c=c, r=r, who=l.r.choice(l.who)) + ' {y:Write the equation.}', drawn=tall([(f'{k} × {x}' if lp != x else 'a number', '#111'), (lp, BL, 1)], 32, 54, 52), how=h + [f'Write what it equals: [[{A}]]'], a=A, sum=[f'{q} = ?', n(v), f'The equation is {A}.'], tools=[fm('?', ru, r, v), ex(q) if len(ru) > 1 else bar1(INV[ru[0][0]], r, c if f == '+' else k), None if len(ru) > 1 else col(INV[ru[0][0]], r, c if f == '+' else k)],
                 say=(f'{x} is the number I do not know. / I write each part in order.', f'The equation is [{A}].'), cv=([f'Put {x} on a card.', 'Put a sign card for each part of the story.', f'Put = {r} at the end.'], [f'Draw a machine. {x} goes in.', 'Write each rule.', f'{r} comes out.']), figs=[machine([x, '?'], ru) if len(ru) < 2 else machine([x, '', '?'], ru), machine([x, str(r)], ru, 26) + tx(110, 112, A, 25, BL) if len(ru) < 2 else machine([x, f'{k}{x}', str(r)], ru, 26) + tx(110, 112, A, 25, BL)],
                 cards=[('Write the letter part', f'{k} pens at QR {x} each cost {{b:{k}{x}}}.' if story else f'{x} multiplied by {k} is {{b:{k}{x}}}.', tall([(f'{k} × {x}', '#111'), (f'{k}{x}', BL, 1)], 32, 54, 52)), ('Write the next part', f'The ruler is {{o:QR {c}}} more: {{o:+ {c}}}.' if story else f'“I add {c}” is {{o:+ {c}}}.', tx(110, 76, f'<tspan fill="{BL}">{k}{x}</tspan> <tspan fill="{OR}">+ {c}</tspan>', 34)), ('Write what it equals', (f'“In all” is {{y:= {r}}}.' if story else f'“The answer is {r}” is {{y:= {r}}}.') + ' {g:✓}', machine([x, f'{k}{x}', str(r)], ru, 26) + tx(110, 118, A, 26))],
                 bad=f'An equation needs {{y:=}}. {k}{x} + {c} by itself is an expression.', sy=f'“{k} times {x}, plus {c}, equals {r}.”')
    return mk


# ------------------------------------------------------------------ pairs of values
def pone(l):
    def mk(i):
        op = '+×+×' [i % 4] if i != 3 else M; x, y = l.r.sample('abcdmnpqxy', 2); x, y = sorted((x, y)); a, b = l.R(2, 11), l.R(2, 11)
        if op == '+': a, b = l.R(3, 30), l.R(3, 30)
        if op == M: a = b + l.R(3, 20)
        c = ev(op, a, b); E = f'{x}{y}' if op == '×' else f'{x} {op} {y}'; q = f'{c} {INV[op]} {a}' if op != M else f'{a} {M} {c}'
        if a == b: return
        return S(name='Find the second value', T=f'{{b:{E} = {c}}}. {{o:{x} = {a}}}. {{y:Find {y}.}}', how=[f'Put in the number: ' + (f'[[{a}]] × {y} = {c}' if op == '×' else f'[[{a}]] {op} {y} = {c}'), f'Find the other letter: {q} = [[{b}]]', f'Check: {a} {op} {b} = [[{c}]]'], a=str(b), sum=[f'{q} = ?', str(b), f'{y} = {b}.'], tools=[bar1(q.split()[1], int(q.split()[0]), int(q.split()[2])), dict(k='partwhole', whole=c, parts=[a, '?'], answer=b) if op == '+' and c < 21 else col(q.split()[1], int(q.split()[0]), int(q.split()[2]))] + ([dict(k='multchart', row=a, col=b)] if op == '×' else []),
                 say=(f'{x} is {a}. / I put {a} in the equation.', f'{q} = [{b}]. / {y} = [{b}].'), cv=([f'Put {x} and {y} on cards.', f'Put {a} on the {x}.', f'Find the number for {y}.'], [f'Draw a bar for {E} = {c}.', f'Write {a} on it.', f'Find {y}.']), figs=[tall([(f'{E} = {c}', BL), (f'{x} = {a}', OR)], 30, 52, 50), tall([(f'{a} {op} {y} = {c}', '#111'), (f'{a} {op} {b} = {c}', '#111'), (f'{y} = {b}', '#111', 1)], 27, 34, 42)],
                 cards=[('Put in the number', f'Write {{o:{a}}} in the place of {x}.', tx(110, 48, f'{E} = {c}', 28) + arr(62, 58, 62, 84) + tx(110, 114, f'<tspan fill="{OR}">{a}</tspan> {op} {y} = {c}', 28)), ('Find the other letter', f'{{b:{c}}} is the whole. {q} = {{y:{b}}}.', pbar([(str(a), max(a, c * .3), LO, OR), (y, max(b, c * .3), YE, '#111')], 50, str(c))), ('Check', f'{a} {op} {{y:{b}}} = {c}. {{g:✓}}', pbar([(str(a), max(a, c * .3), LO, OR), (str(b), max(b, c * .3), YE, '#111')], 50, str(c)))],
                 bad=f'{y} is <b>not</b> {a + c}. {c} is the whole, so {y} is smaller than {c}.', sy=f'“{x} is {a}. {a} and {b} make {c}. {y} is {b}.”')
    return mk
def pall(l):
    def mk(i):
        x, y = l.r.sample('abcdmnpqxy', 2); x, y = sorted((x, y)); add = i % 2
        if add: c = l.R(4, 9); L_ = [(a, c - a) for a in range(1, c) if a <= c - a]; E, o = f'{x} + {y}', '+'
        else: c = l.r.choice([12, 16, 18, 20, 24, 28, 30, 32, 36, 40, 42, 45]) if i else l.r.choice([12, 18, 20]); L_ = [(a, c // a) for a in range(1, c) if c % a == 0 and a <= c // a]; E, o = f'{x}{y}', '×'
        if not 2 <= len(L_) <= 5: return
        w = [f'{a} {o} {b}' for a, b in L_]; A = join(w); last = L_[-1]; bl_ = ', '.join(f'{a} {o} [[{b}]]' for a, b in L_[:2]); rest = ', '.join(f'[[{t}]]' for t in w[2:])
        st = [f'Start with 1: 1 {o} [[{L_[0][1]}]]'] + [f'Go in order: {L_[1][0]} {o} [[{L_[1][1]}]]' + (f', {rest}' if rest else ''), f'Know when to stop: [[{len(L_)}]] pairs']
        tb = lambda k: tx(60, 24, x, 19, BL) + tx(150, 24, y, 19, OR) + ''.join(tx(60, 24 + (j + 1) * 20, str(a), 18, BL) + tx(105, 24 + (j + 1) * 20, o, 16) + tx(150, 24 + (j + 1) * 20, str(b) if j < k else '?', 18, OR) for j, (a, b) in enumerate(L_))
        return S(name='Find every pair', T=f'{{b:{E} = {c}}}. {x} and {y} are whole numbers from 1. {x} is not greater than {y}. {{y:Find every pair.}}', key=(add, c), ex_=f'{x}{y} = {c}. {x} is not greater than {y}. {{y:Find every pair.}}', how=st, a=A, sum=[f'{last[0]} {o} {last[1]} = ?', str(c), f'The pairs are {A}.'], tools=([dict(k='factorpairs', n=c)] if not add else [dict(k='partwhole', whole='?', parts=list(last), answer=c)]) + [bar1(o, *((last[1], last[0]) if o == '×' else last)), dict(k='array', rows=last[0], cols=last[1]) if not add else nl(0, 10, 1, (last[0], c, f'+{last[1]}'))],
                 say=('I start with 1. / I go in order, so I miss no pair.', f'I found [{len(L_)}] pairs.'), cv=([f'Take {c} counters.', 'Put them in 2 groups.' if add else 'Make equal rows: 1 row, 2 rows, 3 rows.', 'Write each pair.'], [f'Draw a table for {x} and {y}.', 'Start with 1.', 'Go in order.']), figs=[tb(0), tb(9)],
                 cards=[('Start with 1', f'{{b:1}} × {{o:{c}}} = {c}. This is the first pair.', tall([(f'1 {o} {L_[0][1]} = {c}', '#111', 1)], 28, 76)), ('Go in order', f'Try {{b:2}}, then {{b:3}}, then {{b:4}}. Keep the numbers that fit.', tb(9)), ('Know when to stop', f'After {w[-1]} the pairs turn around. We have {{y:{len(L_)} pairs}}. {{g:✓}}', tall([(w[-1], '#111', 1), (f'{last[1]} × {last[0]} is the same', '#111')], 24, 54, 46))],
                 bad=f'Do not forget <b>1</b>. 1 × {c} is a pair too.', sy=f'“I start with 1. I go in order. I found {len(L_)} pairs.”')
    return mk
def pchk(l):
    def mk(i):
        x, y = sorted(l.r.sample('abcdmnpqxy', 2)); a, b = l.R(2, 10), l.R(2, 10); f = [2, 2, 3, 4, 2, 3, 4, 2][i]; k = l.R(2, 5)
        if a == b: return
        E, W, r, w, why = {2: (f'{x}{y}', f'{a} × {b}', a * b, a + b, f'added. {x}{y} means {x} × {y}'), 3: (f'{k}{x} + {y}', f'{k} × {a} + {b}', k * a + b, k + a + b, f'did not multiply {k} by {a}'), 4: (f'{x}{y} + {y}', f'{a} × {b} + {b}', a * b + b, a * b, f'forgot to add {b}')}[f]
        return S(name='Is it right?', T=f'{x} = {a}, {y} = {b}, {E}', how=[], a='', sum=[f'{W} = ?', str(r), ''], tools=([bmul(b, a), dict(k='array', rows=b, cols=a)] if f == 2 else [ex(W), badd(r - b, b)]), say=('', ''), cv=([f'Put {a} on the {x} and {b} on the {y}.', 'Work it out.', 'Compare with the number in the problem.'], [f'Write {E}.', f'Write {W} under it.', 'Work it out.']), figs=[tall([(E, BL), (f'{x} = {a}, {y} = {b}', OR)], 28, 52, 50), tall([(E, BL), (W, '#111'), (f'= {r}', '#111', 1)], 28, 34, 42)],
                 pre=f'{x} = {a} and {y} = {b}. ', claim=lambda z: f'{E} = {z}', v=str(r), w=str(w), why=why, fix='Put in both numbers.')
    return mk


# ------------------------------------------------------------------ two unknowns
def ubar(a, b, d, s, q, y=20, f='d', x='a', z='b'):
    """2 bars; f = 'd': a is d more than b; f = 'm': a is d times b"""
    big = 172; X = 30; k = big * b / a if f == 'm' else max(70, min(120, big * b / a)); u = lambda v: '?' if q else str(v); o = tx(14, y + 24, x, 19, BL) + tx(14, y + 72, z, 19, OR)
    if f == 'd': o += rect(X, k, y, 34, LB, u(b), BL, 19) + rect(X + k, big - k, y, 34, TT, str(d), RE, 19)
    else: o += ''.join(rect(X + j * big / d, big / d, y, 34, LB, u(b), BL, min(19, big / d / 2 * 1.3)) for j in range(d))
    return o + rect(X, k, y + 48, 34, LO, u(b), OR, min(19, k / 2 * 1.3)) + tx(110, y + 104, f'{s} in all', 17)
def unk(l, f):
    def mk(i):
        x, y = l.r.sample(['a', 'b', 'c', 'd', 'm', 'n', 'p', 'q', 'r', 's', 'x', 'y'], 2); x, y = sorted((x, y))
        if f == 'd': b, d = l.R(4, 12 if i < 3 else 30), l.R(3, 15); a = b + d; s = a + b; T = f'{{b:{x} + {y} = {s}}}. {x} is {{r:{d} more}} than {y}. {{y:Find {x} and {y}.}}'; h = ['Draw 2 bars', f'Take away the extra: {s} {M} {d} = [[{s - d}]]', f'Find both numbers: {s - d} ÷ 2 = [[{b}]], {b} + {d} = [[{a}]]']; q = f'({s} {M} {d}) ÷ 2'; T1 = [dict(k='barmodel', mode='compare', a=a, b=b), ex(q), bdiv(s - d, 2)]
        else: b, d = l.R(4, 13 if i < 3 else 26), l.R(2, 6) if i else 3; a = b * d; s = a + b; T = f'{{b:{x} + {y} = {s}}}. {x} is {{r:{d} times}} {y}. {{y:Find {x} and {y}.}}'; h = ['Draw 2 bars', f'Find 1 part: {s} ÷ {d + 1} = [[{b}]]', f'Find both numbers: {y} = [[{b}]], {b} × {d} = [[{a}]]']; q = f'{s} ÷ {d + 1}'; T1 = [bdiv(s, d + 1), col('÷', s, d + 1), dict(k='equalgroups', groups=d + 1, each='?', total=s, answer=b) if s < 41 else ex(q)]
        A = f'{x} = {a} and {y} = {b}'; F = lambda q_: ubar(a, b, d, s, q_, f=f, x=x, z=y)
        return S(name='A sum and a difference' if f == 'd' else 'A sum and a multiple', T=T, how=h, a=A, sum=[f'{q} = ?', str(b), f'{A}.'], tools=T1, key=(f, a, b), say=((f'I take away the extra {d}. / Now the 2 parts are equal.', f'{y} = [{b}]. / {x} = [{a}].') if f == 'd' else (f'{y} is 1 part and {x} is {d} parts. / That is {d + 1} equal parts.', f'1 part is [{b}]. / {x} = [{a}].')), cv=([f'Make {s} with counters or cards.' if s < 60 else f'Write {s} on a card.', f'Take away {d}.' if f == 'd' else f'Make {d + 1} equal groups.', f'Share the rest between 2.' if f == 'd' else f'1 group is {y}. {d} groups are {x}.'], [f'Draw a long bar for {x}. Draw a short bar for {y}.', f'Mark the extra {d}.' if f == 'd' else f'Cut the long bar into {d} parts like {y}.', 'Find 1 part.']), figs=[F(True), F(False)],
                 cards=[('Draw 2 bars', (f'{{b:{x}}} is the same as {{o:{y}}} and {{r:{d} more}}.' if f == 'd' else f'{{o:{y}}} is 1 part. {{b:{x}}} is {{r:{d} parts}}.'), F(True)), (('Take away the extra', f'{s} {M} {{r:{d}}} = {{y:{s - d}}}. Now the 2 parts are equal.') if f == 'd' else ('Find 1 part', f'There are {{r:{d + 1} equal parts}}. {s} ÷ {d + 1} = {{y:{b}}}.')) + (tall([(f'{s} {M} {d}', '#111'), (f'= {s - d}', '#111', 1)] if f == 'd' else [(f'{d} + 1 = {d + 1} parts', '#111'), (f'{s} ÷ {d + 1} = {b}', '#111', 1)], 25, 54, 48),), ('Find both numbers', (f'{s - d} ÷ 2 = {b}, so {y} = {{y:{b}}}. {x} = {b} + {d} = {{y:{a}}}.' if f == 'd' else f'{y} = {b}. {x} = {b} × {d} = {{y:{a}}}.') + f' {a} + {b} = {s}. {{g:✓}}', F(False))],
                 bad=(f'Do not halve {s} first. {x} and {y} are not equal.' if f == 'd' else f'Do not divide by {d}. There are {d + 1} parts in all.'), sy=(f'“Take away the extra {d}. Share by 2. Then add {d} back.”' if f == 'd' else f'“{d} parts and 1 part make {d + 1} parts. 1 part is {b}.”'))
    return mk
US = [('{A} and {B} have {s} stickers in all. {A} has {d} more than {B}.', 'How many stickers does {B} have?', 'stickers', 'd', 'b'), ('A bag and a pen cost QR {s}. The bag costs QR {d} more than the pen.', 'How much does the pen cost?', 'QR', 'd', 'b'), ('A farm has {s} sheep and goats. There are {d} times as many sheep as goats.', 'How many goats?', 'goats', 'm', 'b'), ('A rope is {s} m long. It is cut into 2 pieces. One piece is {d} m longer than the other.', 'Find the length of the short piece.', 'm', 'd', 'b'), ('{A} and {B} read {s} pages in all. {A} reads {d} times as many pages as {B}.', 'How many pages does {A} read?', 'pages', 'm', 'a'), ('A class has {s} children. There are {d} more girls than boys.', 'How many girls are there?', 'girls', 'd', 'a'), ('A shop sells {s} drinks. It sells {d} times as many waters as juices.', 'How many waters does it sell?', 'waters', 'm', 'a'), ('{A} and {B} save QR {s} in all. {A} saves QR {d} more than {B}.', 'How much does {B} save?', 'QR', 'd', 'b')]
def unks(l):
    def mk(i):
        st, q, u, f, w = US[i]; A, B = next(z for z in iter(lambda: l.r.sample(l.who, 2), 0) if z[0][0] != z[1][0]); LA, LB_ = [(A[0], B[0]), 'BP', 'SG', 'LS', (A[0], B[0]), 'GB', 'WJ', (A[0], B[0])][i]; b = l.R(8, 25); d = l.R(3, 12) if f == 'd' else l.R(2, 6)
        if u == 'girls': b = l.R(9, 13); d = l.R(2, 6)
        if u == 'm': b = l.R(4, 13); d = l.R(2, 6)
        a = b + d if f == 'd' else b * d; s = a + b; v = b if w == 'b' else a; t = f'QR {v}' if u == 'QR' else f'{v} {u}'; e = f'({s} {M} {d}) ÷ 2' if f == 'd' else f'{s} ÷ {d + 1}'; e2 = e if w == 'b' else e + (f' + {d}' if f == 'd' else f' × {d}'); T = st.format(A=A, B=B, s=f'{{b:{s}}}' if 0 else s, d=d)
        h = ['Draw 2 bars', f'Equal parts: {s} {M} {d} = [[{s - d}]]' if f == 'd' else f'Equal parts: {d} + 1 = [[{d + 1}]] parts', 'Answer: ' + (f'{s - d} ÷ 2' if f == 'd' else f'{s} ÷ {d + 1}') + (f' {"+" if f == "d" else "×"} {d}' if w == 'a' else '') + f' = [[{t}]]']
        F = lambda q_: ubar(a, b, d, s, q_, f=f, x=LA, z=LB_)
        return S(name='Solve a story', T=f'{T} {{y:{q.format(A=A, B=B)}}}', how=h, a=t, sum=[f'{e2} = ?', str(v), f'The answer is {t}.'], tools=[ex(e2), bdiv(s - d if f == 'd' else s, 2 if f == 'd' else d + 1)] + ([col('÷', s - d if f == 'd' else s, 2 if f == 'd' else d + 1)] if w == 'b' else [badd(b, d) if f == 'd' else bmul(d, b)]), say=(('I draw 2 bars. / I take away the extra part.' if f == 'd' else 'I draw 2 bars. / I count the equal parts.'), f'The answer is [{t}].'), cv=(['Act out the story with 2 bars of paper.', 'Make one bar longer.', 'Find the equal parts.'], ['Draw a long bar and a short bar.', 'Mark what you know.', 'Find 1 equal part.']), figs=[F(True), F(False)],
                 cards=[('Draw 2 bars', f'{LA} is {A}. {LB_} is {B}. {LA} has {{r:{d} more}}. They have {s} in all.', F(True)), ('Equal parts', f'{s} {M} {{r:{d}}} = {{y:{s - d}}}. Now the 2 parts are equal.', tall([(f'{s} {M} {d}', '#111'), (f'= {s - d}', '#111', 1)], 28, 54, 50)), ('Answer', f'{s - d} ÷ 2 = {b}. {B} has {{y:{t}}}. Check: {a} + {b} = {s}. {{g:✓}}', F(False))], bad=f'Read the question again. It asks about <b>{B}</b>, not {A}.', sy=f'“Take away {d}. Share by 2. {B} has {b}.”')
    return mk


# ------------------------------------------------------------------ order of operations and brackets
def show_steps(E, lit, m, r): z = min(27, 200 / len(E) / .54); w = z * .54; i = E.index(lit); x0 = 110 - len(E) * w / 2; return hl(x0 + i * w - 3, 34 - z * .9, len(lit) * w + 6, z * 1.25, YE) + tx(110, 34, E, round(z, 1)) + tx(110, 76, m, round(z, 1)) + tx(110, 118, f'= {r}', 27, BL)
def oo(l, kind):
    def mk(i):
        R = l.R; big = i > 4; a, b, c = R(2, 41 if big else 13), R(2, 10), R(2, 10); j = [0, 1, 2, 3, 0, 2, 1, 3][i]
        if kind == 'no':
            if j in (0, 1): op = '+' if j == 0 else M; a = a if j == 0 else b * c + R(2, 30); E = f'{a} {op} {b} × {c}'; lit, v = f'{b} × {c}', b * c; m = f'{a} {op} {v}'; r = ev(op, a, v); w = ev(op, a, b) * c
            elif j == 2: a = R(12, 40); E = f'{a} + {b * c} ÷ {c}'; lit, v = f'{b * c} ÷ {c}', b; m = f'{a} + {v}'; r = a + v; w = (a + b * c) / c
            else: a = R(4, 30); E = f'{b} × {c} + {a}' if R(2) else f'{b} × {c} {M} {a}'; lit, v = f'{b} × {c}', b * c; m = E.replace(lit, str(v)); r = v + a if '+' in E else v - a; w = b * (c + a) if '+' in E else b * (c - a)
            nm, h1, bad = 'Multiply and divide first', f'Work it out: {lit} = [[{v}]]', None
        elif kind == 'br':
            op = l.r.choice('+' + M)
            if j in (0, 1): a = R(3, 20); b = R(2, 12); op = '+' if j == 0 else M; v = ev(op, a, b); E = f'({a} {op} {b}) × {c}'; r = v * c; w = ev(op, a, b * c)
            elif j == 2: v = R(2, 10); r = R(3, 12); a = R(2, 12); E = f'{v * r} ÷ ({v + a} {M} {a})'; b, a = a, v + a; op = M; w = v * r / a - b
            else: v = R(3, 13); b = R(2, 10); r = v * c; E = f'{c} × ({v + b} {M} {b})'; a, op = v + b, M; w = c * a - b
            if v < 2: return
            lit = E[E.index('('):E.index(')') + 1]; m = E.replace(lit, str(v)); nm, h1 = 'Parentheses first', f'Work it out: {lit[1:-1]} = [[{v}]]'
        else:                                    # the same level: left to right
            v = R(5, 30); b, c = R(3, 20), R(2, 15); a = v + b; E = f'{a} {M} {b} + {c}'; lit = f'{a} {M} {b}'; m = f'{v} + {c}'; r = v + c; w = a - b - c; nm, h1 = 'Same level: go left to right', f'Work it out: {lit} = [[{v}]]'
        if r < 1 or r % 1 or r == w: return
        why = {'no': 'went left to right and did not do × or ÷ first', 'br': 'did not do the parentheses first', 'lr': 'did + before −'}[kind]; why = why if len(why) < 34 else f'did not do {"×" if "×" in lit else "÷"} first'
        T1 = [ex(E)] + ([bar1(m.split()[1], int(m.split()[0]), int(m.split()[2]))]);
        return S(name=nm, q=False, T=f'{E} =', how=[f'Find what comes first: [[{lit}]]', h1, f'Do the rest: {m} = [[{n(r)}]]'], a=n(r), sum=[f'{E} = ?', n(r), f'{E} = {n(r)}.'], tools=T1, say=({'no': f'× and ÷ come before + and {M}. / I do {lit} first.', 'br': 'I do the parentheses first. / Then I do the rest.', 'lr': f'+ and {M} are on the same level. / I go left to right.'}[kind], f'{m} = [{n(r)}].'), cv=([f'Write {E} on a strip of paper.', f'Put a yellow card under {lit}.', 'Work out the yellow part first.'], [f'Write {E}.', f'Underline {lit}.', f'Write the next line: {m}.']),
                 figs=[show_steps(E, lit, '', '?'), show_steps(E, lit, m, n(r))], claim=lambda z: f'{E} = {z}', v=n(r), w=n(w) if w > 0 and w % 1 == 0 else None, why=why, fix='Do × and ÷ before + and −.' if kind == 'no' else 'Do the parentheses first.' if kind == 'br' else 'Go left to right.',
                 cards=[('Find what comes first', {'no': f'× and ÷ come before + and {M}. Color {{y:{lit}}}.', 'br': f'The {{y:parentheses}} come first. Color {{y:{lit}}}.', 'lr': f'+ and {M} are on the same level. Start on the {{y:left}}.'}[kind], tx(110, 26, {'no': '1st: × ÷   2nd: + −', 'br': '1st: ( )   2nd: × ÷ + −', 'lr': 'left to right'}[kind], 16, OR) + f'<g transform="translate(0 46)">{show_steps(E, lit, "", "").split("</text>")[0]}</text></g>'), ('Work it out', f'{lit} = {{b:{v}}}. Now we have {m}.', show_steps(E, lit, m, '').rsplit('<text', 1)[0]), ('Do the rest', f'{m} = {{y:{n(r)}}}. {{g:✓}}', tall([(m, '#111'), (f'= {n(r)}', '#111', 1)], 32, 54, 52))],
                 bad=f'{E} is <b>not</b> {n(w)}. ' + {'no': f'Do not just go left to right.', 'br': 'Parentheses come first.', 'lr': f'{M} is on the left, so do it first.'}[kind], sy={'no': f'“{lit} is {v}. Then {m} is {n(r)}.”', 'br': f'“Parentheses first: {v}. Then {m} is {n(r)}.”', 'lr': f'“I go left to right. {v}, then {n(r)}.”'}[kind], ok=(i > 0 or w > 0 and w % 1 == 0))
    return mk
def ev_(l, dep):
    def mk(i):
        R = l.R; a, b = R(2, 15), R(1, 10); op = l.r.choice('+' + M); v1 = ev(op, a, b); c = R(2, 7); o2 = '×' if not i or R(3) else '÷'
        if v1 < 2 or op == M and a - b < 2: return
        if o2 == '÷' and v1 % c: return
        v2 = ev(o2, v1, c); A = f'({a} {op} {b})'; o3 = l.r.choice('+' + M); d = R(2, 20); v3 = ev(o3, v2, d)
        if v3 < 1 or v2 < 2: return
        if dep == 1:
            if R(2) and i: B = f'{c} × {A}'; e, st, vals = B, [A[1:-1], f'{c} × {v1}'], [v1, c * v1]
            else: B = f'{A} {o2} {c}'; e, st, vals = B, [A[1:-1], f'{v1} {o2} {c}'], [v1, v2]
        elif dep == 2: B = f'[{A} {o2} {c}]'; e, st, vals = f'{B} {o3} {d}', [A[1:-1], f'{v1} {o2} {c}', f'{v2} {o3} {d}'], [v1, v2, v3]
        else:
            o4 = '÷' if i % 2 else '×'; f = R(2, 7)
            if o4 == '÷' and v3 % f or v3 < 2 or o4 == '×' and v3 > 40: return
            e = f'{{[{A} {o2} {c}] {o3} {d}}} {o4} {f}'; v4 = ev(o4, v3, f); st, vals = [A[1:-1], f'{v1} {o2} {c}', f'{v2} {o3} {d}', f'{v3} {o4} {f}'], [v1, v2, v3, v4]
        r = vals[-1]; nm = ['', 'Parentheses ( )', 'Brackets [ ] and parentheses ( )', 'Braces { }, brackets [ ] and ( )'][dep]; lab = {1: ['Do ( )', 'Then'], 2: ['Do ( )', 'Do [ ]', 'Then'], 3: ['Do ( )', 'Do [ ]', 'Do { }', 'Then']}[dep]; E = e
        if r > 200: return
        L_ = [E]; x = E
        for s_, v in list(zip(st, vals))[:-1]:
            for o_, c_ in ('()', '[]', '{}'):
                if o_ + s_ + c_ in x: x = x.replace(o_ + s_ + c_, str(v)); break
            L_.append(x)
        L_.append(f'= {r}'); z = 26 if dep < 3 else 21; F = lambda k: ''.join((hl(110 - len(t) * z * .28 - 4, 26 + j * (120 / len(L_)) - z * .86, len(t) * z * .56 + 8, z * 1.2) if j == len(L_) - 1 else '') + tx(110, 26 + j * (120 / len(L_)), t, z, [BL, '#111', '#111', '#111', '#111'][j]) for j, t in enumerate(L_[:k]))
        cards = [('Start inside', f'Do {{y:( )}} first: {st[0]} = {{y:{v1}}}.', tx(110, 54, E.replace(A, f'<tspan fill="{OR}">{A}</tspan>'), round(min(25, 430 / len(E)), 1)) + tx(110, 98, f'{st[0]} = {v1}', 25, OR)), (('Do [ ] next' if dep > 1 else 'Write it again'), (f'{st[1]} = {{b:{v2}}}.' if dep > 1 else f'Write {{y:{v1}}} in the place of {A}.'), F(3) if dep > 1 else F(2)), ('Do the rest', (f'Do {{ }}: {st[2]} = {{b:{v3}}}. Then {st[3]} = {{y:{r}}}. {{g:✓}}' if dep > 2 else f'{st[-1]} = {{y:{r}}}. {{g:✓}}'), F(9))]
        return S(name=nm, q=False, T=f'{E} =', key=E, how=[f'Start inside: {st[0]} = [[{v1}]]', f'Write it again: {L_[1].replace(str(v1), f"[[{v1}]]", 1) if L_[1].startswith(str(v1)) else L_[1][:-len(str(v1))] + f"[[{v1}]]"}' if dep == 1 else f'Do [ ] next: {st[1]} = [[{v2}]]', 'Do the rest: ' + ', '.join(f'{s_} = [[{v}]]' for s_, v in list(zip(st, vals))[min(dep, 2):])], a=n(r), sum=[f'{E} = ?', n(r), f'The answer is {n(r)}.'], tools=[ex(E), bar1(st[-1].split()[1], *map(int, st[-1].split()[::2])), col(st[-1].split()[1], *map(int, st[-1].split()[::2]))], say=('I start inside. / I work from the inside out.', f'{st[-1]} = [{r}].'), cv=(['Write it on a strip of paper.', 'Put a card on the inside part. Write its value.', 'Go on to the next part.'], ['Write the expression.', 'Underline the inside part.', 'Write one new line for each step.']), figs=[F(1), F(9)], cards=cards,
                 bad=f'Do not start at the left. Start with the part <b>inside</b> ( ).', sy=f'“Inside first: {st[0]} = {v1}. Then I do the rest.”')
    return mk
OW = [('+', 'add {a} and {b}', '{a} + {b}'), (M, 'subtract {b} from {a}', '{a} − {b}')]
def wx(l, back):
    def mk(i):
        a, b, c = l.R(6, 40), l.R(2, 20), l.R(2, 10); j = i % 2; op, w, e = OW[1 - j if i else 0]; o2 = '÷' if i in (2, 4, 5) else '×'; v = ev(op, a, b)
        if v < 2 or a <= b or o2 == '÷' and v % c: return
        r = ev(o2, v, c); w, e = w.format(a=a, b=b), e.format(a=a, b=b); W2 = f'{"multiply" if o2 == "×" else "divide"} by {c}'; E = f'({e}) {o2} {c}'; words = f'{cap(w)}. Then {W2}.'
        if back: T, how, A = f'Write {{b:{E}}} in words.', [f'Read inside ( ): [[{w}]]', f'Read the next part: [[{W2}]]', f'Write the sentence: [[w|{words}]]'], words
        else: T, how, A = f'Write an expression: {{b:{cap(w)}}}. {{o:Then {W2}}}.', [f'Write the first part: [[{e}]]', f'Put it in ( ): [[({e})]]', f'Write the next part: [[{E}]]'], E
        return S(name='Expression to words' if back else 'Words to an expression', T=T, how=how, a=A, sum=[f'{E} = ?', n(r), f'The words are: {words}' if back else f'The expression is {E}.'], tools=[ex(E), fm(a, [f'{op} {b}', f'{o2} {c}'], '?')], key=(back, E), say=(('The part in ( ) comes first, / so I say it first.', f'[{words}]') if back else ('The first part goes in ( ). / Then I write the second part.', f'The expression is [{E}].')), cv=(['Put number cards and sign cards on the table.', 'Put ( ) around the first part.', 'Read it to a partner.'], ['Write the first part. Put ( ) around it.', 'Write the second part after it.', 'Read it back.']),
                 figs=[tall([(E, BL)], 30, 72) if back else tall([(cap(w), BL), (f'Then {W2}', OR)], 23, 54, 46), tall([(E, BL), (cap(w), '#111'), (f'Then {W2}', '#111')], 24, 36, 42) if back else tall([(cap(w), BL), (f'Then {W2}', OR), (E, '#111', 1)], 24, 34, 42)],
                 cards=[('Read inside ( )', f'({e}) comes first: {{b:{w}}}.', tx(110, 48, f'<tspan fill="{BL}">({e})</tspan> {o2} {c}', 30) + arr(76, 60, 76, 86) + tx(110, 112, cap(w), 22, BL)), ('Read the next part', f'{o2} {c} means {{o:{W2}}}.', tx(110, 48, f'({e}) <tspan fill="{OR}">{o2} {c}</tspan>', 30) + arr(160, 60, 160, 86) + tx(120, 112, cap(W2), 22, OR)), ('Write the sentence', f'Say what comes {{y:first}} and what comes {{y:next}}. {{g:✓}}', tall([(cap(w) + '.', BL), (f'Then {W2}.', OR)], 22, 54, 46))] if back else
                       [('Write the first part', f'“{cap(w)}” is {{b:{e}}}.', tall([(cap(w), '#111'), (e, BL, 1)], 26, 50, 52)), ('Put it in ( )', f'It comes first, so it goes in {{y:( )}}.', tx(110, 78, f'<tspan fill="{RE}">(</tspan><tspan fill="{BL}">{e}</tspan><tspan fill="{RE}">)</tspan>', 38)), ('Write the next part', f'“Then {W2}” is {{o:{o2} {c}}}. {{g:✓}}', hl(8, 46, 204, 48) + tx(110, 80, f'<tspan fill="{BL}">({e})</tspan> <tspan fill="{OR}">{o2} {c}</tspan>', 32))],
                 bad=(f'Do not say “{W2}” first. The ( ) comes first.' if back else f'Do not write {e} {o2} {c}. With no ( ), we do {b} {o2} {c} first.'), sy=f'“{words}”' if back else f'“First {w}. It goes in ( ). Then {o2} {c}.”')
    return mk
def wcomp(l):
    def mk(i):
        a, b, c = l.R(120, 9000), l.R(15, 900), l.R(2, 10); op = '+' if not i else l.r.choice('+' + M); v = ev(op, a, b); half = i in (2, 5)
        if v < 100 or a % 10 == 0 or b % 10 == 0 or a <= b: return
        e = f'{n(a)} {op} {n(b)}'
        if half: c = l.R(2, 13); E, A, m = f'({e}) + {c * 7}', f'{c * 7} more', c * 7; q = f'How much more is {{b:{E}}} than {{o:{e}}}? Do not work it out.'; how = [f'Same part: [[{e}]]', f'What is different? [[+ {m}]]', f'Compare: [[{A}]]']; T1 = [badd(v, m), col('+', v, m)]; sm = f'{n(v)} + {m}'; r = v + m
        else: E, A = f'{c} × ({e})', f'{c} times'; q = f'How many times as large as {{o:{e}}} is {{b:{E}}}? Do not work it out.'; how = [f'Same part: [[{e}]]', f'What is different? [[{c} ×]]', f'Compare: [[{A}]] as large']; T1 = [bmul(c, v), col('×', v, c)]; sm = f'{n(v)} × {c}'; r = v * c
        bx = lambda k, lab, y=16: rect(10, 200 / k, y, 28, LO, '', OR) + tx(18 + 200 / k, y + 20, 'the same part', 15, OR, 'start') + ''.join(rect(10 + j * 200 / k, 200 / k, y + 40, 28, LB, '', BL) for j in range(k)) + (tx(110, 116, lab, 18, BL) if lab else '')
        F = [tall([(e, OR), (E, BL)], 24, 52, 50), bx(c, f'{c} times as large') if not half else pbar([('the same', 3, LO, OR), (f'+ {m}', 1, TT, RE)], 44) + tx(110, 112, A, 20, BL)]
        return S(name='Compare, do not work it out', T=q, ex_=f'How many times as large as {{o:{e}}} is {{b:{E}}}?', how=how, a=A, sum=[f'{sm} = ?', n(r), f'It is {A}{"" if half else " as large"}.'], tools=T1, say=(f'Both have {e}. / I look at what is different.', f'It is [{A}]{"." if half else " as large."}'), cv=([f'Put {e} on a card.', 'Cover it on both lines.' if 0 else 'Find the same part in both.', 'Say what is different.'], [f'Draw a bar for {e}.', f'Draw {c} of the same bar.' if not half else f'Draw the same bar and {m} more.', 'Compare the 2 bars.']), figs=F,
                 cards=[('Same part', f'Both have {{o:{e}}}. Cover it.', tall([(e, OR), (E, '#111')], 24, 52, 50)), ('What is different?', f'One has {{b:{c} ×}} in front.', tx(110, 48, f'<tspan fill="{BL}">{c} ×</tspan> ({e})', 23) + bx(c, '', 62)), ('Compare', f'It is {{y:{c} times}} as large. {{g:✓}}', bx(c, f'{c} times as large'))],
                 bad=f'You do not need to work out {e}. It is the <b>same</b> in both.', sy=f'“{c} × ({e}) is {c} times as large as {e}.”')
    return mk


D = {
    'g5-1-step-function-machines': lambda l: l.done(l.T3(mout(l), exit=True), l.T3(minp(l), exit=True), l.T3(mrule(l))),
    'g5-2-step-function-machines': lambda l: l.done(l.T3(m2out(l), exit=True), l.T3(m2in(l), exit=True), l.R3(m2out(l))),
    'g5-substitution': lambda l: l.done(l.T3(sub1(l)), l.T3(sub2(l), exit=True), l.T3(sub3(l), exit=True)),
    'g5-formulae': lambda l: l.done(l.T3(form1(l)), l.T3(form2(l), exit=True), l.T3(form3(l), exit=True)),
    'g5-solve-1-step-equations': lambda l: l.done(l.T3(eq1(l, '+' + M), exit=True), l.T3(eq1(l, '×÷'), exit=True), l.R3(eq1(l, '+×' + M + '÷'))),
    'g5-solve-2-step-equations': lambda l: l.done(l.T3(eq2(l, '+'), exit=True), l.T3(eq2(l, M), exit=True), l.T3(eqs(l))),
    'g5-solve-one-step-equations-with-a-bar-model': lambda l: l.done(l.T3(eq1(l, '+' + M, True, 'n'), exit=True), l.T3(eq1(l, '×÷', True, 'n'), exit=True), l.T3(eqb(l))),
    'g5-form-expressions': lambda l: l.done(l.T3(exw(l), exit=True), l.T3(exs(l), exit=True), l.T3(exst(l))),
    'g5-form-equations': lambda l: l.done(l.T3(eqw(l, False), exit=True), l.T3(eqw(l, True), exit=True), l.T3(eqb2(l))),
    'g5-find-pairs-of-values': lambda l: l.done(l.T3(pone(l)), l.T3(pall(l), exit=True), l.R3(pchk(l), exit=True)),
    'g5-solve-problems-with-two-unknowns': lambda l: l.done(l.T3(unk(l, 'd'), exit=True), l.T3(unk(l, 'm'), exit=True), l.T3(unks(l))),
    'g5-order-of-operations': lambda l: l.done(l.T3(oo(l, 'no'), exit=True), l.T3(oo(l, 'br'), exit=True), l.R3(lambda i, a=oo(l, 'no'), b=oo(l, 'lr'): (b if i in (2, 3, 6) else a)(i))),
    'g5-evaluate-expressions-with-parentheses-brackets-and-braces': lambda l: l.done(l.T3(ev_(l, 1)), l.T3(ev_(l, 2), exit=True), l.T3(ev_(l, 3), exit=True)),
    'g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words': lambda l: l.done(l.T3(wx(l, False), exit=True), l.T3(wx(l, True), exit=True), l.T3(wcomp(l))),
}
def lessons(): return run(D)
