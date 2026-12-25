"""Mastery Practice: Grade 3 × and ÷ by 10 and 100, 2-digit and 3-digit × and ÷, 3 factors, factor pairs, related facts, properties, patterns. A class = one kind of problem; lesson() says each lesson's kinds."""
from ga_kit import *
from ga_facts import Tf, Mi, Mul, From3, One, s_
NM_ = {3: 'thousand', 2: 'hundred', 1: 'ten', 0: 'one', -1: 'tenth', -2: 'hundredth'}
UN = {1: 'tens', 2: 'hundreds'}
two = lambda a, b, y=56, z=25: eqs(a, b, y=y, g=50, z=z)
fit = lambda t, z=25: min(z, round(200 / len(t) / .56))
def lin(*r, y=56, g=50, z=25): return eqs(*r, y=y, g=g, z=min(fit(x[0], z) for x in r))
def flow(v, ops, k, y=74):
    """3 numbers with what we do between them; k = how many we know"""
    x = [30, 112, 190]; o = ''
    for i in range(3): t = num(v[i]) if i < k else '?'; o += f'<circle cx="{x[i]}" cy="{y}" r="26" fill="{[LB, LO, YE][i] if i < k else "#fff"}" stroke="#222" stroke-width="1.8"/>' + tx(x[i], y + 7, t, 22 if len(t) < 4 else 17 if len(t) < 5 else 15)
    return o + ''.join(arr(x[i] + 28, y, x[i + 1] - 28, y) + tx(round((x[i] + x[i + 1]) / 2, 1), y - 31, ops[i], 18, RE) for i in range(2))
def tree(w, ps, d='', rs=None, y=20):
    """a number split in parts; rs = each part divided (or multiplied): d says by what"""
    k = len(ps); X = [62, 158] if k == 2 else [38, 110, 182]; C = [(BL, LB), (OR, LO), (GR, HH)]; o = ''.join(f'<path d="M110 {y + 10}L{x} {y + 36}" stroke="#222" stroke-width="2"/>' for x in X)
    b = lambda x, y, t, c, f: (lambda W: f'<rect x="{x - W / 2:.1f}" y="{y - 14}" width="{W:.1f}" height="28" rx="8" fill="{f}" stroke="#222" stroke-width="1.5"/>' + tx(x, y + 7, t, 19, c))(max(38, len(t) * 11 + 12))
    o += b(110, y, num(w), '#111', '#fff') + ''.join(b(x, y + 48, num(p) if p != '?' else '?', *C[i]) for i, (x, p) in enumerate(zip(X, ps)))
    return o + (''.join(arr(x, y + 63, x, y + 84) + tx(x + 8, y + 79, d, 15, RE, 'start') + b(x, y + 99, str(r), *C[i]) for i, (x, r) in enumerate(zip(X, rs))) if rs else '')


# ------------------------------------------------------------------ × and ÷ by 10 and 100
class Pw(G):
    def __init__(s, x, k, o): s.t_ = decops.Pow(x, k, o); s.x, s.y, s.k, s.o = s.t_.x, s.t_.y, k, o; s.p = 10 ** k; s.a = num(s.y); s.e = f'{num(s.x)} {o} {s.p}'; s.W = s.t_.W; s.pl = s.t_.pl; s.title = f'{"Multiply" if o == "×" else "Divide"} by {s.p}'
    def ok(s): return s.x > 0 and s.x != s.p
    def first(s): d = decops.dig(s.x); f = max(d); c = int(d[f]); t = f + (s.k if s.o == '×' else -s.k); return f'{c} {NM_[f]}{s_(c)}', f'{c} {NM_[t]}{s_(c)}'
    def how(s): return [f'Write the number: {num(s.x)} in a chart', f'Move the digits: [[{s.pl}]] to the {s.W}', f'Read the answer: {s.e} = [[{s.a}]]']
    def say(s): return f'I {"multiply" if s.o == "×" else "divide"} by {s.p}. / Each digit moves {s.pl} to the {s.W}.'
    def cv(s): return ([f'Make {num(s.x)} with number cards on a place value chart.', f'Move each card {s.pl} to the {s.W}.', 'Read the new number.'], ['Draw a place value chart.', f'Write {num(s.x)} in it.', f'Move each digit {s.pl} to the {s.W}. Read it.'])
    def tools(s): X = num(s.x).replace(',', ''); return [dict(k='pvslide', n=X, op=s.o, by=s.p), dict(k='pvchart', cols=[c for i, c in s.t_.span()], digits=X)]
    def pic0(s): return f'<g transform="translate(16 0) scale(.86)">{s.t_.table(False)}</g>'
    def figs(s): return s.t_.table(False), s.t_.table()
    def cards(s):
        a, b = s.first(); z = 'Write 0 in the ones place.' if s.y < 1 else 'Write 0 in each empty place.' if s.o == '×' else ''
        return [('Write the number', f'Put {{b:{num(s.x)}}} in the place value chart.', s.t_.table(False)), ('Move the digits', f'{s.o} {s.p} moves every digit {{o:{s.pl}}} to the {{r:{s.W}}}.', s.t_.table()), ('Read the answer', f'{s.e} = {{y:{s.a}}}. {z} {{g:✓}}'.replace('  ', ' '), lin((f'{s.e}', '#111'), (f'= {s.a}', '#111', 1), z=28))], f'Move {s.pl}, not {3 - s.k}. {s.e} is <b>not</b> {s.wrong()[0]}.', f'“{s.o == "×" and "Times" or "Divided by"} {s.p}: every digit moves {s.pl} {s.W}.”'
    fix = 'Move every digit.'
    def wrong(s): j = 1 if s.k == 2 else 2; v = s.x * 10 ** j if s.o == '×' else s.x / 10 ** j; return num(v), f'moved the digits {"only 1 place" if j == 1 else "2 places"}'
class St(decops.Start, G):
    title = 'Find the missing number'
    def show(s): return s.e.replace('___', '{y:?}')
    def sq(s): return f'{num(s.y)} {s.O} {s.p} = ?'
    def how(s): return [f'Think: go back with [[{s.O} {s.p_}]]', f'Move the digits: {num(s.y)} {s.O} {s.p_} = [[{s.a}]]', f'Check: [[{s.a}]] {s.o} {s.p_} = {num(s.y)}']
    def cards(s): c, b, y = decops.Start.cards(s); return [c[0], ('Move the digits', *c[1][1:]), c[2]], b, y
    def pic0(s): return f'<g transform="translate(16 0) scale(.86)">{s.back().table(False)}</g>'
    def said(s): return s.fill(f'[{s.a}]') + '.'
class Bag(Pw):
    """a story with bags of 10 or 100: t = (story, question, unit); n = how many bags (×) or things (÷)"""
    q = True; name = 'Solve a word problem'
    def __init__(s, x, k, o, t): Pw.__init__(s, x, k, o); s.t = t; s.v = s.a; s.a = one(s.y, t[2]); s.title = s.name
    def key(s): return 'bag', s.x, s.o
    def text(s, c=False): v = num(s.x); k = dict(a='{b:' + v + '}' if c else v, p='{o:' + str(s.p) + '}' if c else s.p, r=int(s.x) // 100, d=int(s.x) % 100); q = s.t[1].format(a=v); return s.t[0].format(**k) + ' ' + ('{y:' + q + '}' if c else q)
    def show(s): return s.text(True)
    def fin(s): return f'{s.e} = {s.a}'
    def said(s): return f'{s.e} = [{s.v}]. / The answer is [{s.a}].'
    def how(s): return ['Read and color: draw a bar', f'{"Multiply" if s.o == "×" else "Divide"}: {s.e} = [[{s.v}]]', f'Write the unit: [[{s.a}]]']
    def say(s): return ('Each one has the same, / so I multiply.' if s.o == '×' else f'I make groups of {s.p}, / so I divide.') + f' / Each digit moves {s.pl} {s.W}.'
    def pic0(s): return ''
    def bar(s, y=60): w = 40; return (rect(10, w, y, 38, LO, s.p, OR, 17) + rect(10 + w, 200 - w, y, 38, YE, '? groups', '#111', 18) + top(10, 210, y - 6, num(s.x), c=BL)) if s.o == '÷' else (rect(10, w, y, 38, LO, s.p, OR, 17) + rect(10 + w, w, y, 38, LO, s.p, OR, 17) + rect(90, 80, y, 38, '#fff', '. . .', '#111', 18) + rect(170, w, y, 38, LO, s.p, OR, 17) + top(10, 210, y - 6, '?', q=True) + tx(110, y + 60, f'{num(s.x)} groups', 17, BL))
    def cards(s): return [('Read and color', f'The {"whole" if s.o == "÷" else "number of groups"} is {{b:{num(s.x)}}}. Each group has {{o:{s.p}}}.', s.bar()), ('Multiply' if s.o == '×' else 'Divide', f'{s.o} {s.p} moves each digit {{o:{s.pl}}} {s.W}. {s.e} = {{y:{s.v}}}.', s.t_.table()), ('Write the unit', f'Look at the question again. The answer is {{y:{s.a}}}. {{g:✓}}', lin((f'{s.e}', '#111'), (f'= {s.a}', '#111', 1), z=28))], f'Do not stop at the number. Write the unit: {s.a}.', f'“{s.e} = {s.v}. The answer is {s.a}.”'
class Shr(Bag):
    """10 equal parts: how much is 1 part?"""
    def key(s): return 'bag', s.x, s.o
    def say(s): return f'I share into {s.p} equal parts, / so I divide. / Each digit moves {s.pl} {s.W}.'
    def bar(s, y=60): return ''.join(rect(10 + i * 20, 20, y, 38, YE if not i else LO, '?' if not i else '', '#111', 18) for i in range(10)) + top(10, 210, y - 6, num(s.x), c=BL) + tx(110, y + 60, f'{s.p} equal parts', 17, OR)
    def cards(s): c, b, y = Bag.cards(s); return [('Read and color', f'The whole is {{b:{num(s.x)}}}. We make {{o:{s.p}}} equal parts.', s.bar())] + c[1:], b, y
class Dh(Pw):
    """dirhams to riyals"""
    q = True
    def __init__(s, x): Pw.__init__(s, x, 2, '÷'); s.v = f'{s.y:.2f}'; s.a = 'QR ' + s.v; s.title = 'Change dirhams to riyals'
    def key(s): return 'dh', s.x
    def ok(s): return s.x % 10 > 0
    def text(s): return f'Change {s.x} dh to riyals.'
    def show(s): return f'Change {{b:{s.x} dh}} to riyals.'
    def sq(s): return s.e + ' = ?'
    def fin(s): return f'{s.x} dh = {s.a}'
    def said(s): return f'{s.x} dh = [{s.a}].'
    def how(s): return ['Think of 1 riyal: it is [[100]] dh', f'Move the digits: {s.x} ÷ 100 = [[{s.v}]]', f'Write QR: [[{s.a}]]']
    def say(s): return '100 dirhams make 1 riyal, / so I divide by 100.'
    def tools(s): return Pw.tools(s) + [dict(k='decimalgrid', shaded=int(s.x))]
    def cards(s): c, b, y = Pw.cards(s); return [('Think of 1 riyal', '{y:100 dh} make {y:QR 1}. So we {r:÷ 100}.', lin(('100 dh = QR 1', '#111'), (f'{s.x} ÷ 100', '#111', 1))), ('Move the digits', c[1][1], c[1][2]), ('Write QR', f'{s.x} dh = {{y:{s.a}}}. {{g:✓}}', lin((f'{s.x} dh', BL), (f'= {s.a}', '#111', 1), z=28))], f'{s.x} dh is <b>not</b> QR {s.x}. It is less than QR 1.', f'“{s.x} dirhams is {s.a}.”'


# ------------------------------------------------------------------ tens and hundreds: 30 × 6, 8 × 7 = 56 so 80 × 7, 21 ÷ 7 = 3 so 210 ÷ 7
class Tn(G):
    def __init__(s, n, k, z, o='×', back=False, fact=False):
        s.n, s.k, s.z, s.o, s.back, s.fact = n, k, z, o, back, fact; s.Z = 10 ** z; s.u = UN[z]; s.b = n if o == '×' else n * k; s.B = s.b * s.Z; s.m = n * k if o == '×' else n; s.r = s.m * s.Z; s.a = num(s.r)
        s.e = f'{num(s.B)} {o} {k}' if not back else f'{k} × {num(s.B)}'; s.g = f'{s.b} {o} {k} = {s.m}' if not back else f'{k} × {s.b} = {s.m}'; s.w = f'{s.b} {s.u} {o} {k} = {s.m} {s.u}' if not back else f'{k} × {s.b} {s.u} = {s.m} {s.u}'; s.q = 'm' if fact else False
        s.title = f'Multiply {s.u}' if not fact else 'Use a fact to multiply' if o == '×' else 'Use a fact to divide'
    def key(s): return 'tn', s.o, s.z, *(sorted((s.n, s.k)) if s.o == '×' else (s.n, s.k))
    def show(s): return f'{s.g}. Find {s.e}.' if s.fact else s.e
    def text(s): return f'{s.g}<br>Find {s.e}.' if s.fact else f'{s.e} ='
    def how(s): return [f'See the {s.u}: {num(s.B)} is [[{s.b}]] {s.u}', 'Use the fact: ' + s.w.replace(f'= {s.m} ', f'= [[{s.m}]] '), f'Write the number: {s.e} = [[{s.a}]]']
    def say(s): return f'{num(s.B)} is {s.b} {s.u}. / {s.w}.'
    def cv(s): return ([f'Make {num(s.B)} with {s.u} counters.', f'Make {s.k} groups of it.' if s.o == '×' else f'Share the {s.u} into {s.k} groups.', f'Count the {s.u}.'], [f'Write {num(s.B)} as {s.b} {s.u}.', f'Write the fact: {s.g}.', f'Write {s.u} after the numbers.'])
    def tools(s):
        if s.o == '÷': return [dict(k='column', op='÷', a=s.B, b=s.k, layout='short'), dict(k='barmodel', mode='share', total=s.B, groups=s.k, each='?', answer=s.r)]
        return ([dict(k='pvchart', cols=['Th', 'H', 'T', 'O'][1 if s.r < 1000 else 0:], digits=str(s.B))] if not s.back and not s.fact else []) + [dict(k='column', op='×', a=str(s.B), b=str(s.k), mode='steps'), dict(k='barmodel', mode='equal', groups=s.k, each=s.B, total='?', answer=s.r)]
    def pic0(s): return ''
    def W3(s, y, z=22): a, b = s.w.split(' = '); return lines((s.g, '#111'), (a, BL), ('= ' + b, OR), y=y, g=38, z=z) if z else lines((a, BL), ('= ' + b, OR), (s.fin(), '#111', 1), y=y, g=40, z=22)
    def figs(s): return lin((f'{num(s.B)} = {s.b} {s.u}', BL), (f'{s.e} = ?', '#111'), y=50), s.W3(34, 0)
    def cards(s): return [(f'See the {s.u}', f'{{b:{num(s.B)}}} is {{b:{s.b} {s.u}}}.', lin((num(s.B), BL), (f'= {s.b} {s.u}', BL), z=28)), ('Use the fact', f'{s.g}. So {s.w.replace(f"= {s.m} {s.u}", "= {o:" + f"{s.m} {s.u}" + "}")}.', s.W3(42)), ('Write the number', f'{{o:{s.m} {s.u}}} is {{y:{s.a}}}. {{g:✓}}', lin((f'{s.m} {s.u}', OR), (s.fin(), '#111', 1)))], f'Do not stop at {s.m}. It is {s.m} <b>{s.u}</b>.', f'“{s.w}. That is {s.a}.”'
    fix = f'Say the unit.'
    def wrong(s): return (str(s.m), 'forgot the tens') if s.z == 1 else (num(s.m * 10), 'wrote tens, not hundreds')


# ------------------------------------------------------------------ 2-digit × 1-digit
class Pt(G):
    title = 'Split, multiply, add'
    def __init__(s, n, k): s.n, s.k = n, k; s.T, s.O = n // 10 * 10, n % 10; s.p, s.q_ = s.T * k, s.O * k; s.r = n * k; s.a = str(s.r); s.e = f'{n} × {k}'
    def key(s): return 'pt', s.n, s.k
    def ok(s): return s.O > 0
    def how(s): return [f'Split the number: {s.T} and [[{s.O}]]', f'Multiply each part: [[{s.p}]] and [[{s.q_}]]', f'Add the parts: {s.p} + {s.q_} = [[{s.r}]]']
    def say(s): return f'{s.n} is {s.T} and {s.O}. / I multiply each part by {s.k}. / Then I add.'
    def cv(s): return ([f'Make {s.n} with tens and ones.', f'Make it {s.k} times.', 'Count the tens. Count the ones. Add.'], [f'Draw a box. Write {s.T} and {s.O} on top and {s.k} on the side.', 'Multiply each part.', 'Add the 2 parts.'])
    def tools(s): return [dict(k='areamodel', a=s.n, b=s.k, split='place'), dict(k='column', op='×', a=str(s.n), b=str(s.k), mode='steps'), dict(k='barmodel', mode='equal', groups=s.k, each=s.n, total='?', answer=s.r)]
    def pic0(s): return two_boxes(s.T, s.O, s.k, 32, 50)
    def figs(s): return two_boxes(s.T, s.O, s.k, 42, 56), two_boxes(s.T, s.O, s.k, 30, 50, q=False) + tx(110, 112, f'{s.p} + {s.q_} = {s.r}', 21)
    def cards(s): return [('Split the number', f'{s.n} is {{b:{s.T}}} and {{o:{s.O}}}.', split(s.n, s.T, s.O, 40)), ('Multiply each part', f'{{b:{s.T}}} × {s.k} = {{b:{s.p}}}. {{o:{s.O}}} × {s.k} = {{o:{s.q_}}}.', two_boxes(s.T, s.O, s.k, 50, 56, q=False)), ('Add the parts', f'{{b:{s.p}}} + {{o:{s.q_}}} = {{y:{s.r}}}. {{g:✓}}', lin((f'{s.p} + {s.q_} = {s.r}', '#111'), (s.fin(), '#111', 1)))], f'Multiply both parts by {s.k}. It is <b>not</b> {s.p} + {s.O}.', f'“{s.T} times {s.k} is {s.p}. {s.O} times {s.k} is {s.q_}. Together: {s.r}.”'
    fix = 'Multiply both parts.'
    def wrong(s): return str(s.p + s.O), f'did not multiply the {s.O}'
class H5(G):
    title = 'Multiply by 5: use 10'
    def __init__(s, n): s.n = n; s.h = n * 10; s.r = n * 5; s.a = str(s.r); s.e = f'{n} × 5'
    def ok(s): return s.n % 10 > 0
    def key(s): return 'pt', s.n, 5
    def how(s): return [f'Use × 10: {s.n} × 10 = [[{s.h}]]', f'Take half: {s.h} ÷ 2 = [[{s.r}]]', f'Write the answer: {s.e} = [[{s.r}]]']
    def say(s): return f'5 is half of 10. / I find {s.n} × 10. / Then I take half.'
    def cv(s): return ([f'Make {s.h} with hundreds and tens.', 'Share it into 2 equal parts.', 'Read 1 part.'], [f'Draw a bar for {s.h}.', 'Cut it in 2 equal parts.', 'Find 1 part.'])
    def tools(s): return [dict(k='areamodel', a=s.n, b=5, split='place'), dict(k='column', op='×', a=str(s.n), b='5', mode='steps'), dict(k='barmodel', mode='share', total=s.h, groups=2, each='?', answer=s.r)]
    def bar(s, t, y=54): return rect(10, 100, y, 40, LO if t != '?' else YE, t, '#111', 20) + rect(110, 100, y, 40, '#fff', t if t != '?' else '', '#111', 20) + top(10, 210, y - 6, s.h, c=BL)
    def pic0(s): return ''
    def figs(s): return rect(10, 200, 54, 40, LB, f'{s.n} × 10', BL, 20) + top(10, 210, 48, s.h, c=BL), s.bar(s.r, 42) + tx(110, 114, s.fin(), 21)
    def cards(s): return [('Use × 10', f'{{b:{s.n} × 10}} = {{b:{s.h}}}. That is easy.', rect(10, 200, 64, 40, LB, f'{s.n} × 10', BL, 20) + top(10, 210, 58, s.h, c=BL)), ('Take half', f'5 is half of 10. Half of {{b:{s.h}}} is {{o:{s.r}}}.', s.bar(s.r, 64)), ('Write the answer', f'{s.e} = {{y:{s.r}}}. {{g:✓}}', lin((f'{s.h} ÷ 2 = {s.r}', '#111'), (s.fin(), '#111', 1)))], f'Do not stop at {s.h}. That is {s.n} × 10.', f'“{s.n} times 10 is {s.h}. Half is {s.r}.”'


# ------------------------------------------------------------------ 2-digit and 3-digit ÷ 1-digit
class Dp(G):
    """a ÷ b: a is split in parts that are easy to divide; the last part can leave a remainder"""
    def __init__(s, a, b, ps, title='Split, divide, add'): s.A, s.b, s.ps, s.title = a, b, ps, title; s.rs = [p // b for p in ps]; s.rem = a % b; s.r = a // b; s.a = f'{s.r} r {s.rem}' if s.rem else str(s.r); s.R = [str(x) for x in s.rs]; s.R[-1] += f' r {s.rem}' if s.rem else ''; s.e = f'{a} ÷ {b}'
    def ok(s): return sum(s.ps) == s.A and all(p > 0 and p % s.b == 0 for p in s.ps[:-1]) and s.ps[-1] >= s.b and (s.rem > 0 or s.ps[-1] % s.b == 0)
    def key(s): return 'dp', s.A, s.b
    def how(s): z = lambda L: ', '.join(L[:-1]) + f' and {L[-1]}'; return ['Split the number: ' + z([str(p) for p in s.ps[:-1]] + [f'[[{s.ps[-1]}]]']), 'Divide each part: ' + z([f'[[{r}]]' for r in s.R]), f'Add: {" + ".join(s.R)} = [[{s.a}]]']
    def and_(s): return ', '.join(map(str, s.ps[:-1])) + f' and {s.ps[-1]}'
    def say(s): return f'I split {s.A} into {s.and_()}. / I divide each part by {s.b}. / Then I add.'
    def cv(s): return ([f'Make {s.A} with place value counters.', f'Share {s.ps[0]} into {s.b} groups. Then share the rest.', 'Count 1 group.'], [f'Draw a part-whole model for {s.A}.', f'Write the parts {s.and_()}.', f'Divide each part by {s.b}. Add.'])
    def tools(s): return [dict(k='column', op='÷', a=s.A, b=s.b, layout='short'), dict(k='partwhole', whole=s.A, parts=s.ps), dict(k='barmodel', mode='share', total=s.A, groups=s.b, each='?', answer=s.a if s.rem else s.r)]
    def pic0(s): return tree(s.A, s.ps if len(s.ps) > 2 else [s.ps[0], '?'], y=22)
    def figs(s): return tree(s.A, s.ps, y=30), tree(s.A, s.ps, f'÷ {s.b}', s.R, 16)
    def cards(s): c = 'bog'; w = [f'{{{c[i]}:{p}}}' for i, p in enumerate(s.ps)]; r = [f'{{{c[i]}:{x}}}' for i, x in enumerate(s.R)]; return [('Split the number', f'{s.A} is {", ".join(w[:-1])} and {w[-1]}. ' + (f'We can share {s.ps[0]} by {s.b}.' if len(w) < 3 else ''), tree(s.A, s.ps, y=36)), ('Divide each part', f'Divide each part by {{r:{s.b}}}.' + (f' {s.rem} is left over.' if s.rem else ''), tree(s.A, s.ps, f'÷ {s.b}', s.R)), ('Add', f'{" + ".join(r)} = {{y:{s.a}}}. {{g:✓}}', lin((f'{" + ".join(s.R)} = {s.a}', '#111'), (s.fin(), '#111', 1)))], (f'The remainder must be less than {s.b}. {s.rem} is less than {s.b}.' if s.rem else f'Do not stop at {s.rs[0]}. Divide every part.'), f'“{" ".join(f"{p} divided by {s.b} is {x}." for p, x in zip(s.ps, s.R[:-1]))} {s.ps[-1]} divided by {s.b} is {s.rs[-1]}{f", remainder {s.rem}" if s.rem else ""}. Together: {s.r}{f", remainder {s.rem}" if s.rem else ""}.”'
def big(a, b):
    """the biggest easy part: tens (or hundreds) that b divides"""
    z = 100 if a // 100 >= b else 10; return a // (b * z) * b * z
class Rm(G):
    title = 'Find the remainder'
    def __init__(s, a, b): s.A, s.b = a, b; s.r, s.rem = divmod(a, b); s.m = s.r * b; s.a = f'{s.r} r {s.rem}'; s.e = f'{a} ÷ {b}'
    def ok(s): return s.rem > 0 and 1 < s.r < 11
    def key(s): return 'dp', s.A, s.b
    def how(s): return [f'Make the groups: {s.r} groups make [[{s.m}]]', f'Find what is left: {s.A} {M} {s.m} = [[{s.rem}]]', f'Write it: {s.e} = [[{s.a}]]']
    def say(s): return f'I make groups of {s.b}. / I stop before {s.A}. / What is left is the remainder.'
    def cv(s): return ([f'Take {s.A} cubes.', f'Make groups of {s.b}.', 'Count the groups. Count the cubes left over.'], [f'Draw a number line from 0 to {s.A}.', f'Jump by {s.b}s. Stop at {s.m}.', 'See how many are left.'])
    def tools(s): return [dict(k='sharemat', total=s.A, groups=s.b, mode='share'), dict(k='column', op='÷', a=s.A, b=s.b, layout='short')]
    def nl(s, j, y=74): return oline([0, s.m, s.A], [f'{s.r} group{s_(s.r)}', f'{s.rem} left'][:j], y) if j else oline([0, s.b, 2 * s.b, s.A], [f'+{s.b}'] * 2, y)
    def pic0(s): return oline([0, s.A], [], 54)
    def figs(s): return s.nl(0, 74), s.nl(2, 58) + tx(110, 116, s.fin(), 21)
    def cards(s): return [('Make the groups', f'Count by {s.b}s. {{o:{s.r} groups}} of {s.b} make {{b:{s.m}}}.', s.nl(1, 82)), ('Find what is left', f'{s.A} {M} {{b:{s.m}}} = {{r:{s.rem}}}. {{r:{s.rem}}} {"is" if s.rem == 1 else "are"} left over.', s.nl(2, 82)), ('Write it', f'Write r for remainder: {{y:{s.a}}}. {{g:✓}}', lin((s.e, '#111'), (f'= {s.a}', '#111', 1), z=29))], f'The remainder must be less than {s.b}. If it is not, make 1 more group.', f'“{s.A} divided by {s.b} is {s.r}, remainder {s.rem}.”'
class Rs(Rm):
    """a story with a remainder: t = (story, question 1, question 2, groups, things)"""
    q = True; name = 'Groups and left over'
    def __init__(s, a, b, t): Rm.__init__(s, a, b); s.t = t; s.v = s.a; s.a = f'{one(s.r, t[3])} and {one(s.rem, t[4])} left'; s.title = s.name
    def text(s, c=False): return s.t[0].format(a=f'{{b:{s.A}}}' if c else s.A, b=f'{{o:{s.b}}}' if c else s.b) + ' ' + (f'{{y:{s.t[1]} {s.t[2]}}}' if c else f'{s.t[1]} {s.t[2]}')
    def show(s): return s.text(True)
    def fin(s): return f'{s.e} = {s.v}. That is {s.a}'
    def said(s): return f'{s.e} = [{s.v}]. / That is [{s.a}].'
    def how(s): return ['Read and color: draw jumps', f'Divide: {s.e} = [[{s.v}]]', f'Write 2 answers: [[{one(s.r, s.t[3])}]] and [[{one(s.rem, s.t[4])}]] left']
    def tools(s): return Rm.tools(s) + [dict(k='barmodel', mode='group', total=s.A, each=s.b, answer=s.v)]
    def pic0(s): return ''
    def figs(s): return s.nl(0, 74), s.nl(2, 58) + tx(110, 116, f'{s.e} = {s.v}', 21)
    def cards(s): return [('Read and color', f'The whole is {{b:{s.A}}}. Jump by {{o:{s.b}}} for each group.', s.nl(0, 82)), ('Divide', f'{s.r} × {s.b} = {s.m}. {s.A} {M} {s.m} = {{r:{s.rem}}} left. So {s.e} = {{y:{s.v}}}.', s.nl(2, 82)), ('Write 2 answers', f'{{y:{one(s.r, s.t[3])}}} and {{r:{one(s.rem, s.t[4])}}} left. {{g:✓}}', lin((one(s.r, s.t[3]), '#111', 1), (f'{one(s.rem, s.t[4])} left', RE), z=27))], 'There are 2 questions. Do not forget the left over part.', f'“{s.A} divided by {s.b} is {s.r}, remainder {s.rem}. That is {s.a}.”'


# ------------------------------------------------------------------ 3 factors and factor pairs
class M3(G):
    """v = 3 numbers as the problem shows them; i, j = the pair we multiply first; t = a story"""
    def __init__(s, v, i=0, j=1, t=None):
        s.v = v; s.p, s.q_ = v[i], v[j]; s.l = v[3 - i - j]; s.m = s.p * s.q_; s.r = s.m * s.l; s.t = t; s.easy = (i, j) != (0, 1); s.u = t[2] if t else ''; s.a = one(s.r, s.u) if t else num(s.r); s.e = ' × '.join(map(str, v)); s.q = bool(t); s.title = 'Solve a word problem' if t else 'Start with the easy pair' if s.easy else 'Multiply from left to right'
    def ok(s): return s.r < 601
    def key(s): return 'm3', *sorted(s.v)
    def text(s, c=False):
        if not s.t: return f'{s.e} ='
        return s.t[0].format(*[f'{{{"bor"[i]}:{x}}}' if c else x for i, x in enumerate(s.v)]) + ' ' + (f'{{y:{s.t[1]}}}' if c else s.t[1])
    def show(s): return s.text(True) if s.t else s.e
    def said(s): return f'{s.p} × {s.q_} = [{s.m}]. / {s.m} × {s.l} = [{s.a}].'
    def how(s): return [f'Find an easy pair: {s.p} × {s.q_}' if s.easy else f'Color the numbers: {s.v[0]}, {s.v[1]}, {s.v[2]}' if s.t else f'Start on the left: {s.p} × {s.q_}', f'Multiply 2 numbers: {s.p} × {s.q_} = [[{s.m}]]', f'Multiply again: {s.m} × {s.l} = [[{s.a}]]']
    def say(s): return f'I look for an easy pair. / {s.p} × {s.q_} is {s.m}. / Then I multiply by {s.l}.' if s.easy else 'I multiply 2 numbers first. / Then I multiply by the last number.'
    def cv(s): return ([f'Make {s.p} rows of {s.q_} counters.', f'Make it {s.l} times.', 'Count them all.'], ['Circle the pair you multiply first.', f'Write {s.p} × {s.q_} = {s.m}.', f'Multiply {s.m} by {s.l}.'])
    def tools(s): x = [dict(k='array', rows=s.v[0], cols=s.v[1]), dict(k='equalgroups', groups=s.v[0], each=s.v[1], total='?')]; return [dict(k='expression', expr=s.e)] + (x if s.easy else [dict(k='areamodel', a=s.m, b=s.l, split='place'), x[0]] if s.m > 10 else x)
    def fl(s, k, y=74): return flow([s.p, s.m, s.r], [f'× {s.q_}', f'× {s.l}'], k, y)
    def pic0(s): return s.fl(1, 56) if not s.t else ''
    def figs(s): return s.fl(1), s.fl(3)
    def cards(s): return [('Find an easy pair' if s.easy else 'Color the numbers' if s.t else 'Start on the left', f'{{b:{s.p}}} × {{o:{s.q_}}} makes a tens number. Start there.' if s.easy else f'We multiply {{b:{s.v[0]}}}, {{o:{s.v[1]}}} and {{r:{s.v[2]}}}.' if s.t else f'Do {{b:{s.p}}} × {{o:{s.q_}}} first.', s.fl(1, 84)), ('Multiply 2 numbers', f'{{b:{s.p}}} × {{o:{s.q_}}} = {{o:{s.m}}}.', s.fl(2, 84)), ('Multiply again', f'{{o:{s.m}}} × {{r:{s.l}}} = {{y:{s.a}}}. {{g:✓}}', s.fl(3, 84))], ('You can multiply in any order. The answer is the same.' if s.easy else f'Do not stop at {s.m}. Multiply by {s.l} too.'), f'“{s.p} times {s.q_} is {s.m}. {s.m} times {s.l} is {s.a}.”'
class Uf(G):
    """n × k with k = p × q; big: k × n, and q × n makes 10, 20 ..."""
    q = 'm'
    def __init__(s, n, p, q, bg=False): s.n, s.p, s.q_, s.bg = n, p, q, bg; s.k = p * q; s.r = n * s.k; s.a = num(s.r); s.e = f'{s.k} × {n}' if bg else f'{n} × {s.k}'; s.v = [n, q, p] if bg else [n, p, q]; s.m = n * s.v[1]; s.title = 'Split the big number' if bg else 'Split a factor'
    def ok(s): return s.r < 601 and s.n != s.k
    def key(s): return 'uf', *sorted((s.n, s.k))
    def show(s): return f'Find {s.e}. Split {s.k} into {s.p} × {s.q_}.'
    def text(s): return f'Find {s.e}.<br>Split {s.k} into {s.p} × {s.q_}.'
    def L(s): return f'{s.p} × {s.q_} × {s.n}' if s.bg else f'{s.n} × {s.p} × {s.q_}'
    def how(s): return [f'Split the factor: {s.k} = {s.p} × [[{s.q_}]]', f'Multiply 2 numbers: {s.n} × {s.v[1]} = [[{s.m}]]', f'Multiply again: {s.m} × {s.v[2]} = [[{s.a}]]']
    def say(s): return f'{s.k} is {s.p} times {s.q_}. / I multiply by {s.v[1]}. / Then I multiply by {s.v[2]}.'
    def cv(s): return ([f'Make {s.n} rows of {s.v[1]} counters.', f'Make it {s.v[2]} times.', 'Count them all.'], [f'Write {s.k} as {s.p} × {s.q_}.', f'Find {s.n} × {s.v[1]}.', f'Multiply by {s.v[2]}.'])
    def tools(s): return [dict(k='expression', expr=s.L())] + ([dict(k='areamodel', a=s.k, b=s.n, split='place'), dict(k='column', op='×', a=str(s.k), b=str(s.n), mode='steps')] if s.bg else [dict(k='array', rows=s.n, cols=s.k)] + ([dict(k='multchart', hit=[s.n, s.k])] if s.n < 13 and s.k < 13 else []))
    def fl(s, k, y=74): return flow([s.n, s.m, s.r], [f'× {s.v[1]}', f'× {s.v[2]}'], k, y)
    def pic0(s): return s.fl(1, 56)
    def figs(s): return s.fl(1), s.fl(3)
    def cards(s): return [('Split the factor', f'{{o:{s.k}}} is {{o:{s.p} × {s.q_}}}. So {s.e} = {s.L()}.', lin((s.e, '#111'), (f'= {s.L()}', OR))), ('Multiply 2 numbers', f'{s.n} × {s.v[1]} = {{o:{s.m}}}.' + (' That is easy.' if s.bg else ''), s.fl(2, 84)), ('Multiply again', f'{{o:{s.m}}} × {s.v[2]} = {{y:{s.a}}}. So {s.e} = {{y:{s.a}}}. {{g:✓}}', s.fl(3, 84))], f'Do not stop at {s.m}. Multiply by {s.v[2]} too.', f'“{s.n} times {s.v[1]} is {s.m}. {s.m} times {s.v[2]} is {s.a}.”'
    def pre(s, who): return f'{who} splits {s.k} into {s.p} × {s.q_}. '
    fix = 'Multiply by both numbers.'
    def wrong(s): return num(s.m), f'only multiplied by {s.v[1]}'
class Fp(G):
    q = True; title = 'Find all the factor pairs'
    def __init__(s, n): s.n = n; s.P = [(i, n // i) for i in range(1, n) if n % i == 0 and i * i <= n]; s.a = ', '.join(f'{a} and {b}' for a, b in s.P); s.e = f'the factor pairs of {n}'
    def ok(s): return 1 < len(s.P) < 5
    def key(s): return 'fp', s.n
    def text(s): return f'Find all the factor pairs of {s.n}.'
    def show(s): return f'the factor pairs of {s.n}'
    def sq(s): return f'Factor pairs of {s.n}'
    def fin(s): return f'The factor pairs of {s.n} are {s.a}'
    def end(s): return s.fin() + '.'
    def said(s): return ' / '.join(f'{a} × [{b}] = {s.n}.' for a, b in s.P)
    def how(s): return [f'Start with 1: 1 × [[{s.n}]]', 'Try 2, 3, 4: ' + ', '.join(f'{a} × [[{b}]]' for a, b in s.P[1:]), f'Stop and check: [[{len(s.P)}]] pairs']
    def say(s): return f'I start with 1. / I try 2, 3, 4 and so on. / I stop when a pair comes again.'
    def cv(s): return ([f'Take {s.n} counters.', 'Make equal rows. Try 1 row, 2 rows, 3 rows.', 'Write each pair that works.'], [f'Write 1 and {s.n}. Draw an arc.', 'Try 2, 3, 4 and so on.', 'Draw an arc for each pair.'])
    def tools(s): a, b = s.P[-1]; return [dict(k='factorpairs', n=s.n), dict(k='array', rows=a, cols=b)] + ([dict(k='multchart', hit=[a, b])] if b < 13 else [])
    def rb(s, k, y=100):
        F = sorted({x for p in s.P for x in p}); X = {v: 22 + 176 * i / (len(F) - 1) for i, v in enumerate(F)}; o = ''; C = [BL, OR, GR, RE]
        for i, (a, b) in enumerate(s.P[:k]): o += (f'<path d="M{X[a]:.1f} {y - 20}Q{(X[a] + X[b]) / 2:.1f} {y - 22 - (X[b] - X[a]) * .75:.1f} {X[b]:.1f} {y - 20}" fill="none" stroke="{C[i]}" stroke-width="2.6"/>' if a != b else '') + ''.join(tx(round(X[v], 1), y, v, 19, C[i]) for v in {a, b})
        return o + ''.join(tx(round(X[v], 1), y, '?', 19, '#999') for v in F if v not in {x for p in s.P[:k] for x in p})
    def pic0(s): return s.rb(0, 60) if False else ''
    def figs(s): return s.rb(1), s.rb(9)
    def cards(s): k = len(s.P); c = 'bogr'; return [('Start with 1', f'1 × {s.n} = {s.n}. So {{b:1 and {s.n}}} is a pair.', s.rb(1, 120)), ('Try 2, 3, 4', ' '.join(f'{a} × {b} = {s.n}: {{{c[i]}:{a} and {b}}}.' for i, (a, b) in list(enumerate(s.P))[1:3]), s.rb(3 if k > 3 else k, 120)), ('Stop and check', f'Stop when a pair comes again. We have {{y:{k} pairs}}. {{g:✓}}', s.rb(9, 120))], 'Do not forget 1 and the number.', f'“The factor pairs of {s.n} are {s.a}.”'
class IsF(Mul):
    title = 'Is it a factor?'
    def __init__(s, k, n): Mul.__init__(s, n, k); s.e = f'Is {k} a factor of {n}?'; s.title = IsF.title
    def key(s): return 'isf', s.k, s.t
    def said(s): return f'{s.k} is [{"" if s.yes else "not "}a factor of {s.t}].'
    def fin(s): return f'Yes. {s.k} × {s.lo + 1} = {s.t}' if s.yes else f'No. {s.k} does not make {s.t}'
    def how(s): return [f'Count by {s.k}s: {s.k}, {2 * s.k}, [[{3 * s.k}]]', f'Go near {s.t}: [[{s.L}]] and [[{s.H}]]', f'Look for {s.t}: did we make it? [[{s.a}]]']
    def tools(s): return [dict(k='factorpairs', n=s.t), dict(k='sharemat', total=s.t, groups=s.k, mode='share')]
    def cards(s): c, b, y = Mul.cards(s); return [('Count by ' + str(s.k) + 's', f'A factor of {s.t} makes {s.t} exactly.', c[0][2]), (f'Go near {s.t}', f'{s.k} × {s.lo} = {{b:{s.L}}} and {s.k} × {s.lo + 1} = {{b:{s.H}}}.', lin((f'{s.k} × {s.lo} = {s.L}', BL), (f'{s.k} × {s.lo + 1} = {s.H}', BL))), (c[2][0], f'We jump over {{r:{s.t}}}. {{y:No}}, {s.k} is not a factor. {{g:✓}}', c[2][2])], 'A factor leaves nothing left over.', f'“{s.k} makes {s.L} and {s.H}. It does not make {s.t}, so {s.k} is not a factor of {s.t}.”'


# ------------------------------------------------------------------ patterns and properties
class Nx(G):
    q = 'm'; title = 'Write the next 2 numbers'
    def __init__(s, k, i): s.k, s.i = k, i; s.L = [k * (i + j) for j in range(6)]; s.a = f'{s.L[4]} and {s.L[5]}'; s.e = ', '.join(map(str, s.L[:4]))
    def key(s): return 'nx', s.k
    def ok(s): return s.L[5] < 121 and s.i < 8
    def text(s): return f'Write the next 2 numbers:<br>{s.e}'
    def show(s): return s.e
    def sq(s): return f'{s.L[3]} + {s.k} = ?'
    def fin(s): return f'The next 2 numbers are {s.a}'
    def said(s): return f'The next 2 numbers are [{s.L[4]}] and [{s.L[5]}].'
    def how(s): return [f'Find the jump: {s.L[1]} {M} {s.L[0]} = [[{s.k}]]', f'Jump again: {s.L[3]} + {s.k} = [[{s.L[4]}]]', f'Jump 1 more time: {s.L[4]} + {s.k} = [[{s.L[5]}]]']
    def say(s): return f'The numbers go up by {s.k}. / I count on by {s.k}s.'
    def cv(s): return ([f'Make rows of {s.k} counters.', 'Count after each row.', 'Add 2 more rows.'], ['Draw a number line. Write the numbers.', f'Draw jumps of {s.k}.', 'Make 2 more jumps.'])
    def tools(s): return [dict(k='numberline', **{'from': s.L[3]}, to=s.L[5], step=s.k, jumps=[[s.L[3], s.L[4], f'+{s.k}'], [s.L[4], s.L[5], f'+{s.k}']]), dict(k='hundred', multiples=s.k)][0 if s.L[5] < 101 else 0:2 if s.L[5] < 101 else 1]
    def nl(s, m, y=74): L = s.L[:4] + (s.L[4:] if m else ['?', '?']); return oline(L, [None] * 3 + [f'+{s.k}'] * 2, y, q=(4, 5))
    def figs(s): return s.nl(0), s.nl(1)
    def pic0(s): return s.nl(0, 50)
    def cards(s): return [('Find the jump', f'{{b:{s.L[0]}}} to {{b:{s.L[1]}}} is {{o:{s.k} more}}. So this is the {{o:{s.k} column}}.', oline(s.L[:4], [f'+{s.k}'] * 3, 82)), ('Jump again', f'{s.L[3]} + {{o:{s.k}}} = {{y:{s.L[4]}}}.', lin((f'{s.L[3]} + {s.k}', '#111'), (f'= {s.L[4]}', '#111', 1))), ('Jump 1 more time', f'{s.L[4]} + {{o:{s.k}}} = {{y:{s.L[5]}}}. {{g:✓}}', oline(s.L[3:], [f'+{s.k}'] * 2, 82, q=(1, 2)))], 'Check the jump 2 times. Every jump must be the same.', f'“The numbers go up by {s.k}. Next: {s.a}.”'
class Eo(G):
    q = True; title = 'Even or odd?'
    def __init__(s, a, b): s.x, s.y = a, b; s.t = a * b; s.even = s.t % 2 == 0; s.a = 'even' if s.even else 'odd'; s.e = f'{a} × {b}'
    def key(s): return 'eo', *sorted((s.x, s.y))
    def text(s): return f'Is {s.e} even or odd?'
    def show(s): return f'Is {{b:{s.x}}} × {{o:{s.y}}} even or odd?'
    def fin(s): return f'{s.e} is {s.a}'
    def said(s): return f'{s.e} is [{s.a}].'
    def how(s): f = lambda v: 'even' if v % 2 == 0 else 'odd'; return [f'Look at number 1: {s.x} is [[{f(s.x)}]]', f'Look at number 2: {s.y} is [[{f(s.y)}]]', f'Use the rule: {s.e} is [[{s.a}]]']
    def say(s): return ('One number is even, / so the product is even.' if s.x % 2 + s.y % 2 == 1 else 'Both numbers are even, / so the product is even.') if s.even else 'Both numbers are odd, / so the product is odd.'
    def cv(s): return ([f'Make {s.x} and {s.y} with counters in pairs.', 'Look for a counter with no partner.', 'All in pairs is even.'], [f'Draw {s.x} dots and {s.y} dots in pairs.', 'Circle a dot with no partner.', 'One even number makes the product even.'])
    def tools(s): return [dict(k='array', rows=s.x, cols=s.y), dict(k='multchart', hit=[s.x, s.y])]
    def pr(s, k, y=50, z=17):
        z = min(z, 14) if max(s.x, s.y) > 8 else z
        def g(v, x, c): return ''.join(f'<circle cx="{x + (i // 2 + .5) * z:.1f}" cy="{y + (i % 2 + .5) * z:.1f}" r="{z * .37:.1f}" fill="{"#fff" if v % 2 and i == v - 1 else c}" stroke="{RE if v % 2 and i == v - 1 else "#222"}" stroke-width="{2.4 if v % 2 and i == v - 1 else 1}"/>' for i in range(v))
        w = lambda v: (v + 1) // 2 * z; f = lambda v: 'even' if v % 2 == 0 else 'odd'; o = ''
        for i, (v, c, d, x) in enumerate(((s.x, B5, BL, 57), (s.y, O5, OR, 163))): o += g(v, x - w(v) / 2, c) + tx(x, y - 10, v, 20, d) + (tx(x, y + 2 * z + 22, f(v), 18, RE if v % 2 else GR) if i < k else '')
        return o + tx(110, y + z + 6, '×', 22)
    def pic0(s): return s.pr(0, 34, 16)
    def figs(s): return s.pr(0, 48), s.pr(2, 34) + tx(110, 122, f'{s.e} = {s.t}', 20)
    def cards(s): f = lambda v: 'even' if v % 2 == 0 else 'odd'; h = lambda v: 'All are in pairs.' if v % 2 == 0 else 'One has no partner.'; return [('Look at number 1', f'{{b:{s.x}}} is {{r:{f(s.x)}}}. {h(s.x)}', s.pr(1, 54)), ('Look at number 2', f'{{o:{s.y}}} is {{g:{f(s.y)}}}. {h(s.y)}', s.pr(2, 54)), ('Use the rule', f'One number is even, so the product is {{y:even}}. {{g:✓}}', lin((f'{s.e} = {s.t}', '#111'), (f'{s.t} is even', '#111', 1)))], 'The product is odd only when <b>both</b> numbers are odd.', f'“{s.y} is even, so {s.e} is even.”'
class Cm(G):
    q = 'm'; title = 'Turn the fact around'
    def __init__(s, a, b): s.x, s.y = a, b; s.t = a * b; s.a = str(s.t); s.e = f'{b} × {a}'; s.g = f'{a} × {b} = {s.t}'
    def ok(s): return s.x != s.y
    def key(s): return 'cm', *sorted((s.x, s.y))
    def text(s): return f'{s.g}<br>Find {s.e}.'
    def show(s): return f'{s.g}. Find {s.e}.'
    def how(s): return [f'See the fact: {s.x} rows of {s.y}', f'Turn it around: {s.y} rows of [[{s.x}]]', f'Write the answer: {s.e} = [[{s.a}]]']
    def say(s): return 'The 2 numbers are the same. / Only the order changes. / So the product is the same.'
    def cv(s): return ([f'Make {s.x} rows of {s.y} counters.', 'Turn the array.', f'Now you see {s.y} rows of {s.x}.'], [f'Draw {s.x} rows of {s.y} dots.', 'Turn the paper.', 'Count the rows again. The dots are the same.'])
    def tools(s): b, a = s.x, s.y; return [dict(k='array', rows=a, cols=b)] + ([dict(k='multchart', hit=[a, b])] if a < 13 and b < 13 else [dict(k='areamodel', a=a, b=b, split='place')]) + [dict(k='factfamily', whole=s.t, parts=[s.x, s.y])]
    def one_(s, a, b, x, y, c, S): return dotsq(a, b, x - b * S / 2, y, S, c) + tx(x, y - 8, b, 17, BL if c == B5 else OR) + tx(x - b * S / 2 - 5, y + a * S / 2 + 6, a, 17, OR if c == B5 else BL, 'end')
    def S(s, H=88): return min(13, H / max(s.x, s.y), 72 / max(s.x, s.y))
    def pic(s, k, y=28): S = s.S(); return s.one_(s.x, s.y, 58, y, B5, S) + (s.one_(s.y, s.x, 164, y, O5, S) if k else '')
    def pic0(s): return ''
    def figs(s): return s.pic(0, 34), s.pic(1, 22) + tx(110, 122, f'{s.x} × {s.y} = {s.e}', 19)
    def cards(s): return [('See the fact', f'{{o:{s.x} rows}} of {{b:{s.y}}} make {s.t}.', s.pic(0, 36)), ('Turn it around', f'Turn the array. Now it is {{b:{s.y} rows}} of {{o:{s.x}}}.', s.pic(1, 36)), ('Write the answer', f'No dots were added. {s.e} = {{y:{s.t}}}. {{g:✓}}', lin((s.g, '#111'), (s.fin(), '#111', 1)))], 'You can turn × around. You <b>cannot</b> turn ÷ around.', f'“{s.x} times {s.y} is the same as {s.y} times {s.x}. The product is {s.t}.”'
class Ds(G):
    q = 'm'; title = 'Put 2 facts together'
    def __init__(s, p, q, k): s.p, s.q_, s.k = p, q, k; s.n = p + q; s.x, s.y = p * k, q * k; s.t = s.n * k; s.a = str(s.t); s.e = f'{s.n} × {k}'
    def ok(s): return s.n < 13 and s.n != s.k and s.p > s.q_
    def key(s): return 'ds', *sorted((s.n, s.k))
    def g(s): return f'{s.p} × {s.k} = {s.x} and {s.q_} × {s.k} = {s.y}'
    def text(s): return f'{s.g()}.<br>Find {s.e}.'
    def show(s): return f'{{b:{s.p} × {s.k} = {s.x}}} and {{o:{s.q_} × {s.k} = {s.y}}}. Find {s.e}.'
    def how(s): return [f'See the 2 facts: {s.p} rows and {s.q_} rows', f'Put them together: {s.p} + {s.q_} = [[{s.n}]] rows', f'Add the products: {s.x} + {s.y} = [[{s.t}]]']
    def say(s): return f'{s.n} rows are {s.p} rows and {s.q_} rows. / I add the 2 products.'
    def cv(s): return ([f'Make {s.p} blue rows of {s.k} tiles.', f'Make {s.q_} orange rows of {s.k} tiles.', 'Put them together. Count.'], [f'Draw {s.p} rows of {s.k} squares.', f'Draw {s.q_} more rows under them.', 'Add the 2 products.'])
    def tools(s): return [dict(k='areamodel', a=s.n, b=s.k, split=[[s.p, s.q_], [s.k]]), dict(k='array', rows=s.n, cols=s.k), dict(k='multchart', hit=[s.n, s.k])]
    def pic(s, gap, y=10, H=104):
        S = min(17, (H - gap) / s.n, 130 / s.k); x = 118 - s.k * S / 2; f = lambda r, y, c: ''.join(f'<rect x="{x + i * S:.1f}" y="{y + j * S:.1f}" width="{S:.1f}" height="{S:.1f}" fill="{c}" stroke="#222" stroke-width="1.1"/>' for j in range(r) for i in range(s.k))
        return f(s.p, y, LB) + f(s.q_, y + s.p * S + gap, LO) + tx(x - 8, y + s.p * S / 2 + 6, s.p, 18, BL, 'end') + tx(x - 8, y + s.p * S + gap + s.q_ * S / 2 + 6, s.q_, 18, OR, 'end') + tx(x + s.k * S + 8, y + s.n * S / 2 + 6, s.k if False else '', 16)
    def pic0(s): return s.pic(8, 6, 88)
    def figs(s): return s.pic(9), s.pic(0, 6, 92) + tx(110, 122, f'{s.x} + {s.y} = {s.t}', 20)
    def cards(s): return [('See the 2 facts', f'{{b:{s.p} rows}} of {s.k} make {{b:{s.x}}}. {{o:{s.q_} rows}} of {s.k} make {{o:{s.y}}}.', s.pic(10, 14, 112)), ('Put them together', f'{{b:{s.p}}} + {{o:{s.q_}}} = {s.n} rows of {s.k}.', s.pic(0, 18, 108)), ('Add the products', f'{{b:{s.x}}} + {{o:{s.y}}} = {{y:{s.t}}}. {{g:✓}}', lin((f'{s.x} + {s.y} = {s.t}', '#111'), (s.fin(), '#111', 1)))], f'Add the products, {s.x} + {s.y}. Do not multiply them.', f'“{s.p} rows and {s.q_} rows make {s.n} rows. {s.x} and {s.y} make {s.t}.”'


# ------------------------------------------------------------------ the stories
BAG10 = [('There are {a} boxes. Each box has {p} pens.', 'How many pens in all?', 'pens'), ('A bus trip costs QR {p}.', 'Find the cost of {a} trips.', 'QR'), ('{a} children each read {p} pages.', 'How many pages in all?', 'pages'), ('A shop has {a} bags. Each bag has {p} oranges.', 'How many oranges in all?', 'oranges'), ('Ali has {a} coins. Each coin is {p} dh.', 'How many dirhams does Ali have?', 'dh'), ('There are {a} rows of seats. Each row has {p} seats.', 'How many seats in all?', 'seats'), ('A pack has {p} stickers. Noor buys {a} packs.', 'How many stickers does Noor have?', 'stickers')]
BAG100 = [('There are {a} boxes. Each box has {p} pencils.', 'How many pencils in all?', 'pencils'), ('A bike costs QR {p}.', 'Find the cost of {a} bikes.', 'QR'), ('A roll of tape is {p} cm long.', 'Find the total length of {a} rolls.', 'cm'), ('A shop has {a} jars. Each jar has {p} beads.', 'How many beads in all?', 'beads'), ('A book has {p} pages.', 'How many pages are in {a} books?', 'pages'), ('A school buys {a} packs of paper. Each pack has {p} sheets.', 'How many sheets in all?', 'sheets'), ('A track is {p} m long. Hamad runs it {a} times.', 'How many meters does Hamad run?', 'm')]
OUT10 = [('A shop has {a} pens. Each box holds {p} pens.', 'How many boxes does it fill?', 'boxes'), ('Aisha has QR {r} and {d} dh in {p} dh coins.', 'How many coins does Aisha have?', 'coins'), ('A baker has {a} cookies. Each bag holds {p} cookies.', 'How many bags does the baker fill?', 'bags'), ('A hall needs {a} chairs. Each row has {p} chairs.', 'How many rows are there?', 'rows'), ('Khalid has QR {r} and {d} dh in {p} dh coins.', 'How many coins does Khalid have?', 'coins'), ('{p} toy cars cost QR {a}. They cost the same.', 'Find the cost of 1 toy car.', 'QR'), ('A farm has {a} eggs. Each box holds {p} eggs.', 'How many boxes does it fill?', 'boxes')]
TEN = [('Ali has {a} kg of rice. Ali puts it equally into {p} bags.', 'How much rice is in each bag?', 'kg'), ('A rope of {a} m is cut into {p} equal pieces.', 'How long is each piece?', 'm'), ('{p} bottles share {a} L of water equally.', 'How much water is in each bottle?', 'L'), ('A path of {a} km has {p} equal parts.', 'How long is each part?', 'km'), ('A baker puts {a} kg of flour equally into {p} bowls.', 'How much flour is in each bowl?', 'kg'), ('A ribbon of {a} m is cut into {p} equal pieces.', 'How long is each piece?', 'm'), ('{p} plants share {a} L of water equally.', 'How much water does each plant get?', 'L')]
LEFT = [('Sara has {a} dates. {b} dates fit in a box.', 'How many boxes can Sara fill?', 'How many dates are left?', 'boxes', 'dates'), ('Ali has {a} eggs. A box holds {b} eggs.', 'How many boxes can Ali fill?', 'How many eggs are left?', 'boxes', 'eggs'), ('A class has {a} pencils. Each cup holds {b} pencils.', 'How many cups are full?', 'How many pencils are left?', 'cups', 'pencils'), ('Huda has {a} beads. One ring needs {b} beads.', 'How many rings can Huda make?', 'How many beads are left?', 'rings', 'beads'), ('A baker has {a} rolls. {b} rolls go in each bag.', 'How many bags are full?', 'How many rolls are left?', 'bags', 'rolls'), ('Yusuf has {a} stickers. One page holds {b} stickers.', 'How many pages are full?', 'How many stickers are left?', 'pages', 'stickers'), ('A shop has {a} oranges. Each bag holds {b} oranges.', 'How many bags are full?', 'How many oranges are left?', 'bags', 'oranges')]
SH3 = [('A shop puts {a} books equally into {b} boxes.', 'How many books are in each box?', 'books'), ('A school puts {a} students in {b} equal groups.', 'How many students are in each group?', 'students'), ('{b} bikes cost QR {a}. They cost the same.', 'Find the cost of 1 bike.', 'QR'), ('A farmer plants {a} trees in {b} equal rows.', 'How many trees are in each row?', 'trees'), ('{b} jars have {a} beads. Each jar has the same number.', 'How many beads are in 1 jar?', 'beads'), ('A road of {a} m has {b} equal parts.', 'How long is each part?', 'm'), ('{b} days of work pay QR {a}. Each day pays the same.', 'Find the pay for 1 day.', 'QR')]
SH2 = SHARE + [('{b} jars have {a} beads. Each jar has the same number.', 'How many beads are in 1 jar?', 'beads'), ('A rope of {a} m is cut into {b} equal pieces.', 'How long is each piece?', 'm')]
MUL2 = [('There are {b} buses. Each bus has {a} seats.', 'How many seats in all?', 'seats'), ('A box has {a} pens.', 'How many pens are in {b} boxes?', 'pens'), ('A book has {a} pages.', 'How many pages are in {b} books?', 'pages'), ('A ticket costs QR {a}.', 'Find the cost of {b} tickets.', 'QR'), ('A school has {b} floors. Each floor has {a} desks.', 'How many desks in all?', 'desks'), ('A bag has {a} beads.', 'How many beads are in {b} bags?', 'beads'), ('A path is {a} m long. Reem walks it {b} times.', 'How many meters does Reem walk?', 'm')]
TRI = [('A library has {} bookcases. Each bookcase has {} shelves. Each shelf has {} books.', 'How many books in all?', 'books'), ('There are {} tables. Each table has {} plates. Each plate has {} dates.', 'How many dates in all?', 'dates'), ('A school has {} floors. Each floor has {} rooms. Each room has {} desks.', 'How many desks in all?', 'desks'), ('Ali has {} boxes. Each box has {} bags. Each bag has {} marbles.', 'How many marbles in all?', 'marbles'), ('A shop has {} shelves. Each shelf has {} boxes. Each box has {} toys.', 'How many toys in all?', 'toys'), ('Noor reads {} books. Each book has {} stories. Each story has {} pages.', 'How many pages does Noor read?', 'pages'), ('A farm has {} fields. Each field has {} rows. Each row has {} trees.', 'How many trees in all?', 'trees')]
TIM = [('A rope is {a} m long. A hose is {b} times as long.', 'How long is the hose?', 'm'), ('A pencil is {a} cm long. A ribbon is {b} times as long.', 'How long is the ribbon?', 'cm'), ('Hamad has {a} marbles. Omar has {b} times as many.', 'How many marbles does Omar have?', 'marbles'), ('A pen costs QR {a}. A bag costs {b} times as much.', 'How much does the bag cost?', 'QR'), ('Sara reads {a} pages. Mariam reads {b} times as many.', 'How many pages does Mariam read?', 'pages'), ('A bush is {a} m tall. A tree is {b} times as tall.', 'How tall is the tree?', 'm'), ('Khalid scores {a} points. Nasser scores {b} times as many.', 'How many points does Nasser score?', 'points')]


def lesson(slug, info):
    m = Make(slug); R, r, pick, cyc = m.R, m.r, m.pick, m.cyc; S = slug[3:]; sz = lambda x: x.x; p1 = lambda f: prob(pick(f))
    pw = lambda o, k, f: lambda: Pw(f(), k, o); st = lambda o, k, f: lambda: St(f(), k, o)
    bags = lambda L, k, o, f: m.type('Solve a word problem', *(lambda x: (chA(x[0]), lambda i: prob(x[1 + i], 1 - i), lambda i: prob(x[3 + i])))([pick(lambda: (Shr if re.search('equal|same', t[0]) else Bag)(f(t), k, o, t)) for t in L]))
    if S == 'divide-a-1-digit-number-by-10': f = lambda: R(1, 10); g = lambda: R(2, 10); ty = [m.three(pw('÷', 1, g), order=sz), m.three(st('÷', 1, g), order=sz), bags(TEN, 1, '÷', lambda t: R(2, 10))]; ex = [p1(pw('÷', 1, lambda: 1)), p1(st('÷', 1, g))]
    elif S == 'divide-a-2-digit-number-by-10': f = lambda: R(11, 100); nz = lambda x: x.x % 10; ty = [m.three(pw('÷', 1, f), c=nz, order=sz), m.three(st('÷', 1, f), nz, order=sz), m.right(pw('÷', 1, f), nz)]; ex = [p1(pw('÷', 1, f)), p1(st('÷', 1, f))]
    elif S == 'divide-a-1-or-2-digit-number-by-100': c1 = cyc([(11, 100), (2, 10), (11, 50), (2, 10), (51, 100), (51, 100), (11, 100)]); f = lambda: R(*c1()); g = lambda: R(3, 100); ty = [m.three(pw('÷', 2, f), c=lambda x: x.x % 10, order=sz), m.three(st('÷', 2, f), c=lambda x: x.x % 10, order=sz), m.three(lambda: Dh(R(11, 100)), order=sz)]; ex = [p1(pw('÷', 2, g)), p1(st('÷', 2, g))]
    elif S == 'divide-by-10': c1, c2 = [cyc([(12, 40), (3, 10), (11, 30), (31, 60), (61, 100), (12, 60), (61, 100)]) for _ in '12']; f = lambda: R(*c1()) * 10; f2 = lambda: R(*c2()) * 10; g = lambda: R(11, 99) * 10; ty = [m.three(pw('÷', 1, f), order=sz), m.three(st('÷', 1, f2), order=sz), bags(OUT10, 1, '÷', lambda t: (R(3, 9) * 100 + R(1, 9) * 10 if 'dh coins' in t[0] else R(12, 40) * 10))]; ex = [p1(pw('÷', 1, g)), p1(st('÷', 1, g))]
    elif S == 'divide-by-100': c1, c2 = [cyc([(12, 40), (3, 10), (2, 10), (11, 30), (3, 9), (31, 60), (61, 100)]) for _ in '12']; f = lambda: R(*c1()) * 100 * (1); f2 = lambda: R(*c2()) * 100; g = lambda: R(11, 99) * 100; ty = [m.three(pw('÷', 2, f), order=sz), m.three(st('÷', 2, f2), order=sz), m.right(pw('÷', 2, lambda: (R(2, 10) * 10 if r.random() < .5 else R(11, 90)) * 100))]; ex = [p1(pw('÷', 2, g)), p1(st('÷', 2, g))]
    elif S == 'multiply-by-10': c1 = cyc([(12, 40), (3, 10), (11, 30), (31, 60), (4, 10), (61, 100), (61, 100)]); f = lambda: R(*c1()); g = lambda: R(12, 99); tn = lambda: Tn(R(2, 10), R(3, 10), 1); ty = [m.three(pw('×', 1, f), lambda x: x.x != 10, order=sz), m.three(tn, order=lambda x: x.r), bags(BAG10, 1, '×', lambda t: R(3, 9) if 'QR' in t[0] or 'read' in t[0] else R(12, 40))]; ex = [p1(pw('×', 1, g)), p1(tn)]
    elif S == 'multiply-by-100': c1, c2 = [cyc([(12, 40), (3, 10), (4, 10), (11, 30), (31, 60), (61, 100), (61, 100)]) for _ in '12']; f = lambda: R(*c1()); f2 = lambda: R(*c2()); g = lambda: R(12, 99); ty = [m.three(pw('×', 2, f), order=sz), m.three(st('×', 2, f2), c=lambda x: x.x > 11, order=sz), bags(BAG100, 2, '×', lambda t: R(3, 10) if 'bike' in t[0] or 'track' in t[0] or 'tape' in t[0] else R(4, 25))]; ex = [p1(pw('×', 2, g)), p1(st('×', 2, g))]
    elif '2-digit-number-by-a-1-digit-number-1' in S:
        d1 = lambda: (lambda b, t, o: Dp(b * (t * 10 + o), b, [b * t * 10, b * o], 'Share the tens, then the ones'))(R(2, 5), R(1, 5), R(1, 5)); d2 = lambda: (lambda a, b: Dp(a, b, [b * 10 * (a // b // 10), a - b * 10 * (a // b // 10)]))(R(31, 99), R(2, 8)); ea = lambda x: x.ps[1] < 10 and x.A < 100; ha = lambda x: x.ps[1] > 9 and x.r > 11 and x.rem == 0
        w = lambda t: (lambda b, q: X(b * q, b, '÷', t) if b * q < 100 else None)(R(2, 7), R(12, 30)); ty = [m.three(d1, ea, order=lambda x: x.A), m.three(d2, ha, lambda x: x.b > 2, order=lambda x: x.A), m.words('Solve a word problem', SH2, lambda t: w(t))]; ex = [prob(pick(d1, ea)), prob(pick(d2, ha))]
    elif '2-digit-number-by-a-1-digit-number-2' in S:
        rm = lambda: Rm(R(11, 60), R(3, 9)); d2 = lambda: (lambda a, b: Dp(a, b, [b * 10 * (a // b // 10), a - b * 10 * (a // b // 10)]))(R(31, 99), R(2, 7)); ha = lambda x: x.rem and x.r > 11 and x.ps[1] >= x.b
        L = [pick(lambda: Rs(R(20, 80), R(4, 10), t)) for t in LEFT]; ty = [m.three(rm, order=lambda x: x.A), m.three(d2, ha, lambda x: x.b > 2 and x.rs[-1] > 1, order=lambda x: x.A), m.type(L[0].name, chA(L[0]), lambda i: prob(L[1 + i], 1 - i), lambda i: prob(L[3 + i]))]; ex = [prob(pick(d2, ha)), prob(pick(lambda: Rs(R(20, 80), R(4, 10), LEFT[r.randrange(7)])))]
    elif '3-digit' in S:
        d1 = lambda: (lambda b, h, t, o: Dp(b * (h * 100 + t * 10 + o), b, [b * h * 100, b * t * 10, b * o], 'Divide each place') if max(h, t, o) * b < 10 else None)(R(2, 5), R(1, 5), R(1, 5), R(1, 5)); d2 = lambda: (lambda a, b: Dp(a, b, [big(a, b), a - big(a, b)]))(R(110, 700), R(2, 10)); ha = lambda x: x.ps[1] < 10 * x.b and x.r % 10 and x.ps[1] > 9 and x.rem == 0
        w = lambda t: (lambda b, q: X(b * q, b, '÷', t) if b * q > 110 else None)(R(2, 7), R(35, 125)); ty = [m.three(d1, order=lambda x: x.A), m.three(d2, ha, order=lambda x: x.A), m.words('Solve a word problem', SH3, w)]; ex = [prob(pick(d1)), prob(pick(d2, ha))]
    elif S == 'efficient-multiplication': pt = lambda: Pt(R(13, 40), R(3, 9)); n9 = lambda: Tf(R(6, 20), 9); h5 = lambda: H5(2 * R(7, 34)); ty = [m.three(pt, lambda x: x.k != 5, order=lambda x: x.r), m.three(n9, lambda x: x.n != 10, lambda x: x.n < 13, order=lambda x: x.n), m.three(h5, order=lambda x: x.n)]; ex = [prob(pick(pt, lambda x: x.k != 5)), p1(h5)]
    elif 'informal' in S: pt = lambda: Pt(R(13, 60), R(3, 8)); w = lambda t: (lambda a, b: X(a, b, '×', t))(R(21, 47), R(3, 7)); ty = [m.three(pt, order=lambda x: x.r), m.right(pt), m.words('Solve a word problem', MUL2, w)]; ex = [p1(pt), word(pick(lambda: w(MUL2[R(7)])))]
    elif 'three-numbers' in S:
        a = lambda: M3([R(2, 7), R(2, 7), r.choice([3, 4, 5, 6, 10])])
        def b(): p = list(r.choice([(2, 5), (5, 2), (4, 5), (5, 4), (2, 10)])); return M3([p[0], R(3, 10), p[1]], 0, 2)
        L = [pick(lambda: M3([R(2, 5), R(2, 5), r.choice([5, 6, 8, 10])], 0, 1, t), lambda x: x.v[0] != x.v[1]) for t in TRI]; ty = [m.three(a, lambda x: x.m > 5 and 1 not in x.v, lambda x: x.m > 9, order=lambda x: x.r), m.three(b, lambda x: x.l not in x.v[::2], order=lambda x: x.r), m.type('Solve a word problem', chA(L[0]), lambda i: prob(L[1 + i], 1 - i), lambda i: prob(L[3 + i]))]; ex = [p1(a), p1(b)]
    elif 'use-factor' in S:
        F = [(2, 2), (2, 3), (3, 2), (2, 4), (4, 2), (3, 3), (3, 4), (2, 6)]; u = lambda: Uf(r.choice([3, 4, 5, 6, 7, 8, 9, 11, 12]), *r.choice(F)); v = lambda: (lambda n, p, q: Uf(n, p, q, True) if 11 < p * q < (37 if n == 5 else 19) else None)(r.choice([5, 5, 5, 15]), R(3, 10), r.choice([2, 4])); ty = [m.three(u, order=lambda x: x.r), m.three(v, order=lambda x: x.r), m.right(u, lambda x: x.n < 10 and x.n > 4)]; ex = [p1(u), p1(v)]
    elif S == 'factor-pairs':
        c1 = cyc([0, 0, 2, 1, 3, 2, 0]); mi = lambda: Mi(R(3, 11), R(3, 10), c1()); c2 = cyc([0, 1, 0, 0, 1, 1, 0]); isf = lambda: (lambda k: IsF(k, R(12, 50)) if not c2() else IsF(k, k * R(3, 10)))(R(3, 10)); few = lambda x: x.t < 55 and x.yes == bool(c2())
        ty = [m.three(lambda: Fp(R(6, 45)), c=lambda x: len(x.P) == 3 and x.n < 31, order=lambda x: (len(x.P), x.n)), m.three(mi, lambda x: x.n != x.k), m.three(isf, few, c=lambda x: x.lo > 2)]; ex = [prob(pick(lambda: Fp(R(12, 40)), lambda x: len(x.P) > 2)), prob(pick(isf, few))]
    elif 'related' in S:
        c1, c2 = cyc([1, 1, 1, 2, 1, 2, 2]), cyc([1, 1, 1, 2, 1, 2, 2]); a = lambda: Tn(R(3, 10), R(3, 10), c1(), '×', False, True); d = lambda: Tn(R(3, 10), R(3, 10), c2(), '÷', False, True); mixed = lambda: Tn(R(3, 10), R(3, 10), R(1, 3), r.choice('×÷'), False, False)
        ty = [m.three(a, lambda x: x.n != x.k, order=lambda x: (x.z, x.r)), m.three(d, lambda x: x.n != x.k, order=lambda x: (x.z, x.r)), m.right(mixed, lambda x: x.n != x.k)]; ex = [p1(a), p1(d)]
    elif 'one-step' in S:
        ab = lambda: (R(3, 11), R(3, 11)); w = lambda t: X(*ab(), '×', t); d = lambda t: (lambda q, b: (Gr if t in GROUP else X)(q * b, b, '÷', t))(*ab()); L = [x for p in zip(SHARE, GROUP) for x in p][:7]; tm = lambda t: Tim(R(3, 9), R(3, 7) if 'costs' not in t[0] else R(3, 6), '×', t)
        ty = [m.words('Equal groups: multiply', MUL[:3] + MUL[4:6] + MUL[7:], w), m.words('Equal groups: divide', L, d), m.words('Times as many', TIM, lambda t: (lambda x: x if x.A != x.B else None)(tm(t)))]; ex = [word(pick(lambda: w(MUL[6]))), word(pick(lambda: d(GROUP[4])))]
    elif 'patterns' in S:
        dbl = lambda: (lambda a: From3(R(4, 12), a, 2 * a))(r.choice([3, 4, 5, 6])); eo = lambda: Eo(R(3, 12), R(3, 12)); c1 = cyc([1, 1, 0, 0, 1, 0, 1])
        def eo():
            want = c1(); x = Eo(R(3, 12), R(3, 12)); return x if x.even == bool(want) and not (x.x % 2 == 0 and x.y % 2 == 0 and r.random() < .7) else None
        ty = [m.three(lambda: Nx(R(3, 13), R(1, 7)), c=lambda x: x.k == 9, order=lambda x: x.k), m.three(dbl, c=lambda x: x.b0 == 3 and x.n > 4, name='Double a column', order=lambda x: x.t), m.three(eo, c=lambda x: x.x % 2 and x.y % 2 == 0)]; ex = [p1(dbl), p1(eo)]
    elif 'properties' in S:
        c1 = cyc([(4, 10), (3, 8), (3, 8), (3, 11), (3, 11), (11, 16), (11, 16)]); cm = lambda: Cm(R(3, 10), R(*c1())); c2 = cyc([(5, 11, 0), (11, 30, 0), (11, 30, 1), (30, 99, 0), (30, 99, 1), (101, 300, 0), (301, 900, 1)]); on = lambda: (lambda t: One(R(*t[:2]), 1, t[2]))(c2()); ds = lambda: Ds(R(3, 11), R(1, 5), R(3, 10))
        ty = [m.three(cm, order=lambda x: x.t), m.three(on, order=lambda x: x.n), m.three(ds, lambda x: x.q_ > 1, order=lambda x: x.t)]; ex = [p1(cm), prob(pick(ds, lambda x: x.q_ > 1))]
    return m.out(ty, ex, info)


L1 = ['g3-divide-a-1-digit-number-by-10', 'g3-divide-a-2-digit-number-by-10', 'g3-divide-a-1-or-2-digit-number-by-100', 'g3-divide-by-10', 'g3-divide-by-100', 'g3-multiply-by-10', 'g3-multiply-by-100', 'g3-divide-a-2-digit-number-by-a-1-digit-number-1', 'g3-divide-a-2-digit-number-by-a-1-digit-number-2', 'g3-divide-a-3-digit-number-by-a-1-digit-number']
L2 = ['g3-efficient-multiplication', 'g3-informal-written-methods-for-multiplication', 'g3-multiply-three-numbers', 'g3-use-factor-pairs', 'g3-factor-pairs', 'g3-related-facts-multiplication-and-division', 'g3-one-step-multiplication-and-division-word-problems', 'g3-patterns-on-the-multiplication-table', 'g3-properties-of-multiplication-commutative-identity-and-distributive']
def lessons(): I = index(); return {s: lesson(s, I[s]) for s in L1 + L2}
