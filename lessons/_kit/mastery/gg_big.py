"""Mastery Practice, Grade 2: facts with tens, 2-digit numbers times and divided by 1 digit, remainders, odd and even, multiples,
counting in 50s, choosing to add or subtract."""
from gg_core import *
from gg_times import Mul, Miss, Track, Half, Near, turn, tracks, G, J, MUL, SHARE, GROUP, WAYS

TN = {10: ('ten', 'tens'), 100: ('hundred', 'hundreds')}
def u(v, z): return f'{v} {TN[z][v != 1]}'
def Ten(n, k, op, form='a', z=10):
    """n op k is known; find it with tens (or hundreds)"""
    r = {'×': n * k, '+': n + k, '-': n - k, '÷': n // k}[op]; s = M if op == '-' else op; f = f'{n} {s} {k} = {r}'; R = r * z
    if op in '+-': A, B = n * z, k * z
    elif op == '÷': A, B = n * z, k
    else: A, B = (n, k * z) if form == 'a' else (n * z, k)
    e = f'{n_(A)} {s} {n_(B)}'; big, bn = (B, k) if op == '×' and form == 'a' else (A, n)
    mid = f'{u(n, z)} {s} {u(k, z)} = [[{r}]] {TN[z][r != 1]}' if op in '+-' else f'{u(n, z)} ÷ {k} = [[{r}]] {TN[z][r != 1]}' if op == '÷' else f'{n} × {u(k, z)} = [[{r}]] {TN[z][1]}' if form == 'a' else f'{u(n, z)} × {k} = [[{r}]] {TN[z][1]}'
    say = mid.replace('[[', '').replace(']]', ''); why = {'+': 'add', '-': 'subtract', '×': 'multiply', '÷': 'divide'}[op]
    return Q(t=f'{f}<br>Find {e}.', q='m', a=n_(R), fin=f'{e} = {n_(R)}', sm=(e, n_(R)), T=TB(op, A, B, R), st=[f'{n_(big)} is [[{bn}]] {TN[z][bn != 1]}.', mid, f'Write: {e} = [[{n_(R)}]]'], sy=f'I know {f}. / I use the same fact with {TN[z][1]}.', mk=[f'Use {TN[z][1]} blocks.', f'Show {say.split(" = ")[0]}.', f'Count the {TN[z][1]}.'], se=[f'Write the fact {f}.', f'Write {TN[z][1]} next to it.', f'Write {n_(R)}.'], title={'+': 'Use a fact to add tens', '-': 'Use a fact to subtract tens', '×': 'Use a fact to multiply tens', '÷': 'Use a fact to divide tens'}[op], ex=f'{f}. Find {e}.', key=('Ten', op, *(sorted((n, k)) if op in '×+' else (n, k)), z, form if op == '×' else ''),
             F=(lines((f, BL), (f'{e} = ?', '#111'), z=26, y=52, g=48), lines((f, BL), (say, OR), (f'{e} = {n_(R)}', '#111', 1), z=24, y=36, g=42)), w=(n_(r), f'forgot the {TN[z][1]}') if op != '÷' or 1 else None, fix=f'The answer is in {TN[z][1]}.',
             C=[(f'Say the {TN[z][1]}', f'{{o:{n_(big)}}} is {{o:{u(bn, z)}}}.' + (f' {{o:{n_(B)}}} is {{o:{u(k, z)}}}.' if op in '+-' else ''), pic_word(f'{n_(big)} = {u(bn, z)}', '', OR)), ('Use the fact', f'{{b:{f}}}. So {say}.', lines((f, BL), (say, OR), z=26, y=52, g=48)), ('Write', f'{u(r, z)} is {{y:{n_(R)}}}. {{g:✓}}', lines((u(r, z), OR), (f'= {n_(R)}', '#111', 1), z=28, y=52, g=50))], bad=f'{e} is <b>not</b> {r}. The answer is in {TN[z][1]}.', say=f'“{say}. That is {n_(R)}.”')
def TB(op, a, b, r):
    """tools for bigger numbers"""
    if op in '+-': return TO(op, a, b, r)
    if op == '×': g, e = (a, b) if a <= b else (b, a); return [dict(k='barmodel', mode='equal', groups=g, each=e, total='?', answer=r), dict(k='areamodel', a=g, b=e, split='place'), dict(k='column', op='×', a=str(e), b=str(g), mode='steps')][:3 if g < 10 else 2]
    return [dict(k='barmodel', mode='share', total=a, groups=b, each='?', answer=r), dict(k='column', op='÷', a=str(a), b=str(b), layout='short')]


# ------------------------------------------------------------------ 2 digits × 1 digit
def box(a, b, top_, l, r, side, y=40):
    """a rectangle cut in 2 parts: a, b over it, the answers inside"""
    k = 114; return tx(24 + k / 2, y - 8, a, 19, BL) + tx(24 + k + 34, y - 8, b, 19, OR) + tx(12, y + 34, side, 18) + rect(24, k, y, 54, LB, l, '#111', 22) + rect(24 + k, 68, y, 54, LO, r, '#111', 20) + (tx(110, y + 80, top_, 20, '#111') if top_ else '')
def PMul(n, k):
    t, o = n // 10 * 10, n % 10; A, B, r = t * k, o * k, n * k; e = f'{n} × {k}'; ex = B > 9
    w = (str(t + B), 'did not multiply the tens')
    if ex: w = (str(A + B % 10), f'forgot the {u(B // 10, 10)}')
    return Q(t=f'{e} =', a=r, fin=f'{e} = {r}', sm=(e, str(r)), T=TB('×', n, k, r), st=[f'Ones: {k} × {o} = [[{B}]]', f'Tens: {k} × {t} = [[{A}]]', f'Add: {A} + {B} = [[{r}]]'], sy=f'{n} is {t} and {o}. / I multiply the ones and the tens. / Then I add.', mk=[f'Make {k} rows of {n} with 10s and 1s blocks.', 'Count the ones. Exchange 10 ones for 1 ten.' if ex else 'Count the ones.', 'Count the tens.'], se=[f'Draw a box. Split {n} into {t} and {o}.', f'Multiply each part by {k}.', 'Add the 2 parts.'], title='Multiply the ones, then the tens', ex=e, key=('PMul', n, k),
             F=(box(t, o, '', '', '', k), box(t, o, f'{A} + {B} = {r}', A, B, k, 34)), w=w, fix='Multiply the ones <b>and</b> the tens.' if not ex else f'{B} is {u(B // 10, 10)} and {B % 10} ones.', C=[('Multiply the ones', f'{{o:{o}}} × {k} = {{o:{B}}}.', box(t, o, '', '', B, k)), ('Multiply the tens', f'{{b:{t}}} × {k} = {{b:{A}}}.', box(t, o, '', A, B, k)), ('Add the parts', f'{{b:{A}}} + {{o:{B}}} = {{y:{r}}}. {{g:✓}}', lines((f'{A} + {B}', '#111'), (f'= {r}', '#111', 1), z=30, y=50, g=50))], bad=f'Do not forget the {u(B // 10, 10)} in {B}.' if ex else f'Multiply the tens too. {e} is <b>not</b> {t + B}.', say=f'“{o} times {k} is {B}. {t} times {k} is {A}. {A} and {B} make {r}.”')


# ------------------------------------------------------------------ 2 digits ÷ 1 digit, in 2 parts
def PDiv(T, k, A=None):
    tens = A is None; A = T // 10 * 10 if tens else A; B = T - A
    if A % k or B % k or not B or T // k > 49: return None
    x, y = A // k, B // k; g = x + y; e = f'{T} ÷ {k}'
    return Q(t=f'{e} =', a=g, fin=f'{e} = {g}', sm=(e, str(g)), T=TB('÷', T, k, g), st=[f'Split {T}: {A} and [[{B}]]', f'{A} ÷ {k} = [[{x}]]', f'{B} ÷ {k} = [[{y}]]', f'Add: {x} + {y} = [[{g}]]'], sy=f'I split {T} into {A} and {B}. / I divide each part by {k}. / Then I add.', mk=[f'Make {T} with 10s and 1s blocks.', f'Share {A} into {k} groups. Then share {B}.', 'Count 1 group.'], se=[f'Draw a part-whole model for {T}.', f'Write {A} and {B}.', f'Divide each part by {k}. Add.'], title='Divide the tens, then the ones' if tens else 'Split the number, then divide', ex=e, key=('PDiv', T, k),
             F=(bond(110, 30, T, A, B, '#111', BL, OR, 46, 22, 18), bond(110, 24, T, A, B, '#111', BL, OR, 46, 20, 17) + tx(64, 110, f'{x}', 20, BL) + tx(156, 110, f'{y}', 20, OR) + tx(110, 112, f'+', 18)), w=(str(x), f'forgot to divide the {B}'), fix='Divide both parts. Then add.', C=[('Split the number', f'{T} is {{b:{A}}} and {{o:{B}}}.' + ('' if tens else f' Both can be shared by {k}.'), bond(110, 36, T, A, B, '#111', BL, OR, 46, 24, 20)), ('Divide each part', f'{{b:{A}}} ÷ {k} = {{b:{x}}}. {{o:{B}}} ÷ {k} = {{o:{y}}}.', lines((f'{A} ÷ {k} = {x}', BL), (f'{B} ÷ {k} = {y}', OR), z=28, y=52, g=50)), ('Add the parts', f'{{b:{x}}} + {{o:{y}}} = {{y:{g}}}. {{g:✓}}', lines((f'{x} + {y} = {g}', '#111'), (f'{e} = {g}', '#111', 1), z=27, y=52, g=50))], bad=f'Do not stop at {x}. Divide the {B} too.' if tens else f'Do not split {T} into {T // 10 * 10} and {T % 10}. {T // 10 * 10} cannot be shared by {k} with 0 left.' if T // 10 * 10 % k else f'Do not stop at {x}. Divide the {B} too.', say=f'“{A} divided by {k} is {x}. {B} divided by {k} is {y}. {x} and {y} make {g}.”')


def Rem(T, k):
    q, m = divmod(T, k); U = q * k; a = f'{q} r {m}'; e = f'{T} ÷ {k}'
    if not m or q < 2 or q > 10: return None
    grp = lambda lab: array(q, k, None, x=14, W=118, H=98 if q > 3 else 78, y=6, labels=(f'{q} groups',)) + ''.join(f'<circle cx="{20 + i * 17}" cy="117" r="6" fill="{YE}" stroke="#222" stroke-width="1.2"/>' for i in range(m)) + tx(32 + m * 17, 122, f'{m} left', 16, RE, 'start') if lab else array(q, k, None, x=14, W=118, H=98 if q > 3 else 78, y=6, labels=('? groups',))
    return Q(t=f'{e} =', a=a, fin=f'{e} = {a}', sm=(e, a), T=[dict(k='equalgroups', groups=q, each=k, total=T, remainder=m), dict(k='sharemat', total=T, each=k, mode='group'), dict(k='numberline', **{'from': 0}, to=T, step=1, labels='ends', jumps=[[i * k, i * k + k, f'+{k}'] for i in range(q)])], st=[f'Biggest number in the {k} times table, up to {T}: [[{U}]]' if False else f'Count in {k}s up to {T}: stop at [[{U}]]', f'{U} ÷ {k} = [[{q}]]', f'Left over: {T} {M} {U} = [[{m}]]', f'Write: [[{a}]]'], sy=f'I make groups of {k}. / Then I count what is left over.', mk=[f'Take {T} counters.', f'Make groups of {k}.', 'Count the groups and the counters left over.'], se=[f'Draw {T} dots.', f'Circle groups of {k}.', 'Count the dots left over.'], title='Divide with some left over', ex=e, key=('Rem', T, k), lv=T,
             F=(grp(0), grp(1)), w=(f'{q - 1} r {m + k}', 'can make 1 more group'), fix=f'The remainder is less than {k}.', C=[('Make groups', f'Count in {{o:{k}}}s. Stop before you pass {{b:{T}}}: {{y:{U}}}.', grp(0)), ('Count what is left', f'{{b:{T}}} {M} {U} = {{r:{m}}}. That is the {{r:remainder}}.', grp(1)), ('Write', f'{q} groups, remainder {{r:{m}}}: {{y:{a}}}. {{g:✓}}', pic_word(f'{e} = {a}', 'r = remainder'))], bad=f'The remainder must be less than {k}. If it is not, make 1 more group.', say=f'“{q} groups of {k} make {U}. {m} {"is" if m == 1 else "are"} left over.”')


# ------------------------------------------------------------------ odd and even, multiples
def ones(n):
    """the number with its ones digit in yellow"""
    return tx(110 - 16, 62, str(n)[:-1], 44, '#111', 'end' ) + hl(98, 24, 36, 50) + tx(116, 62, n % 10, 44, RE)
def OE(n, big=False):
    odd = n % 2; a = 'odd' if odd else 'even'; h = n // 2; U = h * 2; o = n % 10
    d = dict(t=f'Is {n} odd or even?', q=True, a=a, fin=f'{n} is {a}', sm=(f'{h} × 2', str(U)), key=('OE', n), lv=n, ex=f'Is {n} odd or even?', w=('even' if odd else 'odd', 'did not see the 1 left over' if odd and not big else f'did not look at the ones digit, {o}' if big else 'did not make pairs'), T=TO('×', h, 2, U) if h <= 12 else [dict(k='barmodel', mode='equal', groups=2, each=h, total='?', answer=U), dict(k='column', op='×', a=str(h), b='2', mode='steps')])
    pr = lambda: ''.join(f'<rect x="{12 + i * 24}" y="26" width="20" height="44" rx="6" fill="none" stroke="{BL}" stroke-width="1.8"/>' + dot(22 + i * 24, 38, '', B5, 7) + dot(22 + i * 24, 58, '', B5, 7) for i in range(min(h, 8))) if h <= 8 else ''.join(dot(18 + i * 184 / max(1, h - 1), 38, '', B5, 6) + dot(18 + i * 184 / max(1, h - 1), 54, '', B5, 6) for i in range(h))
    P_ = lambda lab: (pr() + (dot(22, 92, '', YE, 8) + tx(38, 98, '1 left over', 17, RE, 'start') if odd else tx(110, 98, '0 left over', 17, GR)) + (tx(110, 124, f'{n} is {a}', 20) if lab else ''))
    if not big: d.update(st=[f'Make pairs: {h} pairs make [[{U}]]', f'Left over: {n} {M} {U} = [[{odd}]]', f'{n} is [[{a}]].'], sy='I make pairs. / Even has 0 left over. / Odd has 1 left over.', mk=[f'Take {n} counters.', 'Put them in pairs.', 'Is 1 left over?'], se=[f'Draw {n} dots in 2 rows.', 'Circle the pairs.', 'Look for 1 left over.'], title='Make pairs', F=(pr(), P_(1)), fix='Make pairs. Is 1 left over?',
             C=[('Make pairs', f'{{b:{h} pairs}} make {U}.', pr()), ('Look for 1 left over', f'{n} {M} {U} = {{y:{odd}}}.', P_(0)), ('Say odd or even', f'{{y:{odd}}} left over, so {n} is {{y:{a}}}. {{g:✓}}', lines(('0 left over = even', GR if not odd else '#111', *([1] if not odd else [])), ('1 left over = odd', RE if odd else '#111', *([1] if odd else [])), z=21, y=54, g=46))], bad='A number with 1 left over is <b>odd</b>. Look for the 1.', say=f'“{n} makes {h} pairs with {odd} left over. {n} is {a}.”')
    else:
        F = lambda q: ones(n) + (tx(110, 112, f'{n} is {a}', 22) if not q else '')
        d.update(st=[f'Look at the ones digit: [[{o}]]', f'Is it 0, 2, 4, 6 or 8? [[{"No" if odd else "Yes"}]]', f'{n} is [[{a}]].'], sy='I only look at the ones digit. / 0, 2, 4, 6, 8: the number is even.', mk=[f'Make {n} with 10s and 1s blocks.', 'Every 10 makes pairs.', f'Make pairs with the {o} ones.'], se=[f'Write {n}.', 'Circle the ones digit.', 'Is it 0, 2, 4, 6 or 8?'], title='Look at the ones digit', F=(F(1), F(0)), fix='Look only at the ones digit.',
                 C=[('Find the ones digit', f'The ones digit of {n} is {{r:{o}}}.', F(1)), ('Use the list', f'{{r:{o}}} is in the {{y:{a}}} list.', lines(('even: 0, 2, 4, 6, 8', GR, *([1] if not odd else [])), ('odd: 1, 3, 5, 7, 9', RE, *([1] if odd else [])), z=20, y=54, g=46)), ('Say odd or even', f'{n} is {{y:{a}}}. {{g:✓}}', F(0))], bad='Do not look at the first digit. Only the <b>ones digit</b> tells you.', say=f'“The ones digit is {o}. {n} is {a}.”')
    return Q(**d)
def Pair(r):
    s = Half(r); n = r // 2; s.__dict__.update(t=f'Write {r} as a double.', q=True, a=f'{n} + {n}', fin=f'{r} = {n} + {n}', st=[f'Split {r} into [[2]] equal parts.', f'1 part is [[{n}]].', f'Write: {r} = [[{n} + {n}]]'], title='Write an even number as a double', ex=f'{r} as a double', key=('Pair', r), lv=r, say=f'“{r} is {n} and {n}. It is a double, so it is even.”')
    s.C = [s.C[0], ('Find 1 part', f'{{b:{n}}} and {{o:{n}}} make {r}.', two_bar(n, n, r, 54)), ('Write the double', f'{r} = {{y:{n} + {n}}}. {r} is {{g:even}}. {{g:✓}}', pic_word(f'{r} = {n} + {n}', 'even'))]; s.bad = 'The 2 numbers in a double are the <b>same</b>.'; return s
def Mlt(n, m):
    yes = n % m == 0; o = n % 10; E = {2: '0, 2, 4, 6 or 8', 5: '0 or 5', 10: '0'}[m]; a = 'Yes' if yes else 'No'; q = n // m; why = f'{n} ends in {o}'
    F = lambda w: ones(n) + (tx(110, 112, f'{a}: it ends in {o}', 20, GR if yes else RE) if w else '')
    e = f'{q} × {m}'; pz = [dict(k='barmodel', mode='equal', groups=m if m < q else q, each=q if m < q else m, total='?', answer=q * m)] + (TO('×', q, m, q * m)[:2] if q <= 12 else [dict(k='column', op='×', a=str(q), b=str(m), mode='steps')] if m < 10 else [dict(k='areamodel', a=m, b=q, split='place')])
    return Q(t=f'Is {n} a multiple of {m}?', q=True, a=f'{a}. {why}.', fin=f'{a}. {why}.', sm=(e, str(q * m)), T=pz, st=[f'Look at the ones digit: [[{o}]]', f'Multiples of {m} end in [[{E}]].', f'Is {n} a multiple of {m}? [[{a}]]'], sy=f'Multiples of {m} end in {E}. / I look at the ones digit.', mk=[f'Take {n} counters, or 10s and 1s blocks.', f'Make groups of {m}.', 'Is anything left over?'], se=[f'Write {n}.', 'Circle the ones digit.', f'Is it {E}?'], title=f'Is it a multiple of {m}?', ex=f'Is {n} a multiple of {m}?', F=(F(0), F(1)), key=('Mlt', n, m), lv=n, C=[('Find the ones digit', f'The ones digit of {n} is {{r:{o}}}.', F(0)), ('Use the rule', f'Multiples of {m} end in {{y:{E}}}.', lines(*[(f'{j}: ends in {t}', '#111' if j != m else BL, *([1] if j == m else [])) for j, t in ((2, '0, 2, 4, 6, 8'), (5, '0, 5'), (10, '0'))], z=20, y=38, g=42)), ('Answer', f'{{r:{o}}} is {"" if yes else "<b>not</b> "}in the list. {{y:{a}}}. {{g:✓}}', F(1))], bad='Do not look at the first digit. Look only at the <b>ones digit</b>.', say=f'“{n} ends in {o}. {a}, it is {"" if yes else "not "}a multiple of {m}.”')
def Nxt(n, m, up, more=False):
    r = n + m if up else n - m; s = '+' if up else M; w = 'after' if up else 'before'; t = f'{m} {"more" if up else "less"} than {n} =' if more else f'Write the multiple of {m} just {w} {n}.'; e = f'{n} {s} {m}'; pt = [n, r] if up else [n, r]
    return Q(t=t, q=not more, a=r, fin=f'{m} {"more" if up else "less"} than {n} = {r}' if more else f'The multiple of {m} is {r}', sm=(e, str(r)), T=TO('+' if up else '-', n, m, r), st=([f'"{"More" if up else "Less"}" means [[{"add" if up else "subtract"}]].'.replace('"', '')] if more else [f'Multiples of {m} go in jumps of [[{m}]].']) + [f'{w.capitalize()} {n}: jump {"on" if up else "back"} [[{m}]].' if not more else f'Jump {"on" if up else "back"} [[{m}]].', f'{e} = [[{r}]]'], sy=f'I start at {n}. / I jump {"on" if up else "back"} {m}.', mk=[f'Make {n} with blocks.', f'{"Add" if up else "Take away"} {m}.', 'Read the new number.'], se=['Draw a number line.', f'Start at {n}. Jump {"on" if up else "back"} {m}.', 'Write the number.'], title=f'{m} more, {m} less' if more else 'Next and before', ex=t.rstrip(' ='), key=('Nxt', n, m, up), lv=r, F=(line([n, '?'] if up else ['?', n], [f'{s} {m}']) if up else tx(30, 1, '', 1) + bk('?', n, m), line([n, r], [f'{s} {m}'], ends=(1,)) if up else bk(r, n, m)), w=(str(n + 1 if up else n - 1), 'jumped only 1'), fix=f'Jump {m}.',
             C=[('Read the word', f'{{y:{("More" if up else "Less") if more else w.capitalize()}}} means jump {{o:{"on" if up else "back"}}}.', pic_word(('more' if up else 'less') if more else w, f'jump {"on" if up else "back"}')), (f'Jump {m}', f'{{b:{n}}} {s} {{o:{m}}} = {{y:{r}}}.', line([n, r], [f'{s} {m}'], ends=(1,)) if up else bk(r, n, m)), ('Check', f'Go back: {r} {M if up else "+"} {m} = {{b:{n}}}. {{g:✓}}', lines((e, '#111'), (f'= {r}', '#111', 1), z=30, y=50, g=50))], bad=f'Do not jump 1. {f"The jump is {m}." if more else f"Multiples of {m} are {m} apart."}', say=f'“{n} {"and" if up else "take away"} {m} is {r}.”')
def bk(r, n, m): return '<path d="M8 74H212" stroke="#222" stroke-width="2.2"/><path d="M40 67v14M180 67v14" stroke="#222" stroke-width="2.2"/>' + hl(14, 85, 52, 24) + tx(40, 103, r, 17) + tx(180, 103, n, 17, BL) + arc(180, 40, 66, True, f'{M} {m}', OR)
def X10(n):
    r = n * 10; e = f'{n} × 10'; t, o = divmod(n, 10); two = t and o
    return Q(t=f'{e} =', a=n_(r), fin=f'{e} = {n_(r)}', sm=(e, n_(r)), T=[dict(k='barmodel', mode='equal', groups=10, each=n, total='?', answer=r), dict(k='areamodel', a=10, b=n, split='place')] if n > 12 else TO('×', n, 10, r), st=[f'{e} means [[{n}]] tens.', f'{t * 10} tens = [[{t * 100}]]. {o} ten{"s" if o != 1 else ""} = [[{o * 10}]]', f'Add: {t * 100} + {o * 10} = [[{r}]]'] if two else [f'{e} means [[{n}]] tens.', f'{n} tens = [[{r}]]', f'Check: {r} ÷ 10 = [[{n}]]'], sy=f'{n} × 10 is {n} tens. / {n} tens is {r}.', mk=[f'Take {n} tens blocks.', 'Put 10 tens together to make 100.' if n > 9 else 'Count in 10s.', 'Read the number.'], se=['Draw a place value chart.', f'Write {n}.', 'Move each digit 1 place to the left. Write 0 in the ones.'], title='Multiply by 10', ex=e, key=('X10', n), w=(str(n + 10), 'added 10'), fix=f'It means {n} tens.', F=(pic_word(e, f'{n} tens'), lines((f'{n} tens', OR), (f'= {n_(r)}', '#111', 1), z=30, y=50, g=50)),
             C=[('Say it in tens', f'{{b:{n}}} × {{o:10}} is {{b:{n}}} {{o:tens}}.', pic_word(e, f'{n} tens')), ('Split the tens', f'{t * 10} tens is {{b:{t * 100}}}. {o} tens is {{o:{o * 10}}}.', bond(110, 36, n, t * 10, o, '#111', BL, OR, 46, 22, 19) + tx(64, 124, t * 100, 18, BL) + tx(156, 124, o * 10, 18, OR)) if two else ('Count the tens', f'{n} tens is {{y:{r}}}.', bar(10, 10, '', foot='10 in each part')), ('Write', (f'{{b:{t * 100}}} + {{o:{o * 10}}} = ' if two else f'{e} = ') + f'{{y:{r}}}. {{g:✓}}', lines((e, '#111'), (f'= {r}', '#111', 1), z=30, y=50, g=50))], bad=f'{e} is <b>not</b> {n} + 10.', say=f'“{n} tens is {r}.”')
def MA(a, b, op):
    """a + ? = r, a − ? = r with tens or hundreds"""
    r = a + b if op == '+' else a - b; s = '+' if op == '+' else M; o = f'{a} {s} ___ = {r}'; W = max(a, r); w_ = min(a, r); e = f'{W} {M} {w_}'
    return Q(t=o, a=b, fin=f'The missing number is {b}', sm=(e, str(b)), T=TO('-', W, w_, b), st=[f'The whole is [[{W}]].', f'Subtract: {e} = [[{b}]]', f'Check: {a} {s} {b} = [[{r}]]'], sy='I know the whole and 1 part. / I subtract to find the other part.', mk=[f'Make {W} with blocks.', f'Take away {w_}.', 'Count what is left.'], se=['Draw a bar with 2 parts.', f'The whole is {W}. 1 part is {w_}.', 'Find the other part.'], title='Find the missing number', ex=o, key=('MA', a, b, op), F=(two_bar(w_, b, W, 54, 'b'), two_bar(w_, b, W, 54)), C=[('Find the whole', f'{{y:{W}}} is the whole. {{b:{w_}}} is 1 part.', two_bar(w_, b, W, 54, 'b')), ('Subtract', f'{W} {M} {{b:{w_}}} = {{o:{b}}}.', lines((e, '#111'), (f'= {b}', OR, 1), z=30, y=50, g=50)), ('Write and check', f'{a} {s} {{o:{b}}} = {r}. {{g:✓}}', two_bar(w_, b, W, 54))], bad=f'Do not add {a} and {r}. We know the whole.', say=f'“The whole is {W}. One part is {w_}. The other part is {b}.”')
def Quick(a, b, op):
    N = (b // 10 + 1) * 10; d = N - b; k = 1 if op == '+' else -1; m = a + k * N; r = a + k * b; s = '+' if k > 0 else M; v = M if k > 0 else '+'; e = f'{a} {s} {b}'
    if m <= 0: return None
    F = (lines((e, '#111'), (f'{b} is close to {N}', OR), z=26, y=50, g=46), lines((f'{a} {s} {N} = {m}', '#111'), (f'{m} {v} {d} = {r}', '#111', 1), z=26, y=50, g=48))
    return Q(t=f'{e} =', a=r, fin=f'{e} = {r}', sm=(e, str(r)), T=TO(op, a, b, r), st=[f'Round: {b} is close to [[{N}]]', f'{a} {s} {N} = [[{m}]]', f'Fix: {m} {v} {d} = [[{r}]]'], sy=f'{b} is close to {N}. / I {"add" if k > 0 else "take away"} {N}, / then I fix the {d}.', mk=[f'Make {a} with 10s and 1s blocks.', f'{"Add" if k > 0 else "Take away"} {N}.', f'{"Take away" if k > 0 else "Put back"} {d}.'], se=[f'Draw a number line. Start at {a}.', f'Jump {"on" if k > 0 else "back"} {N}.', f'Jump {"back" if k > 0 else "on"} {d}.'], title='A quick way: round, then fix', ex=e, key=('Quick', a, b, op), F=F, w=(str(m), f'did not fix the {d}'), fix='Round, then fix.', C=[('Round the hard number', f'{{o:{b}}} is close to {{y:{N}}}. It is {{r:{d}}} less.', lines((str(b), OR), (f'+ {d} = {N}', RE), z=32, y=54, g=50)), ('Use the easy number', f'{{b:{a}}} {s} {{y:{N}}} = {m}.', pic_word(f'{a} {s} {N} = {m}')), ('Fix it', f'I {"added" if k > 0 else "took away"} {{r:{d}}} too much. {"Take it away" if k > 0 else "Add it back"}: {{y:{r}}}. {{g:✓}}', lines((f'{m} {v} {d}', RE), (f'= {r}', '#111', 1), z=30, y=52, g=50))], bad=f'Do not stop at {m}. Fix the {d}.', say=f'“{b} is close to {N}. I fix the {d} at the end.”')


# ------------------------------------------------------------------ the lessons
ADD = [('Mo scores {a} points. Then Mo scores {b} more points.', 'How many points in all?', 'points'), ('A machine packs {a} boxes. Then it packs {b} more boxes.', 'How many boxes in all?', 'boxes'), ('Car A goes {a} km. Car B goes {b} km farther than car A.', 'How far does car B go?', 'km'), ('Noor has {a} stickers. Noor gets {b} more.', 'How many stickers does Noor have now?', 'stickers'), ('A shop sells {a} apples and {b} oranges.', 'How many pieces of fruit in all?', 'pieces')]
SUB = [('There are {a} cookies. {b} cookies are eaten.', 'How many cookies are left?', 'cookies'), ('Maha has QR {a}. Maha spends QR {b}.', 'How much is left?', 'QR'), ('A book has {a} pages. Ali reads {b} pages.', 'How many pages are left?', 'pages'), ('A bus has {a} seats. {b} seats are full.', 'How many seats are empty?', 'seats'), ('A rope is {a} m long. Yusuf cuts off {b} m.', 'How much rope is left?', 'm')]
MORE = [('Sara has {a} dates. Bilal has {b} dates.', 'How many more dates does Sara have?', 'dates'), ('A red rope is {a} cm long. A blue rope is {b} cm long.', 'How much longer is the red rope?', 'cm'), ('A bag costs QR {a}. A ball costs QR {b}.', 'How much more does the bag cost?', 'QR'), ('Team A scores {a} points. Team B scores {b} points.', 'How many more points does Team A score?', 'points'), ('A farm has {a} sheep and {b} goats.', 'How many more sheep than goats?', 'sheep'), ('Reem reads {a} pages. Omar reads {b} pages.', 'How many more pages does Reem read?', 'pages'), ('A shop has {a} pens and {b} rulers.', 'How many more pens than rulers?', 'pens')]


def decide(r, pick, calc, check, stories):
    R = r.randrange
    def mk(t):
        op = '+' if t in ADD else '-' if t in SUB else '>'; a, b = R(34, 90), R(15, 45)
        if op != '+' and a < b + 12 or op == '+' and a + b > 125 or not a % 10 or not b % 10: return None
        s = story(t, op, a, b); w = NM[op].lower(); s.st = [f'Add or subtract? [[{w[0].upper() + w[1:]}]]', f'Solve: {s.sm[0]} = [[{s.sm[1]}]]', s.st[2]]; s.C[0] = ('Read, then decide', s.C[0][1].split('. ')[0] + '. ' + {'+': '{y:More} or {y:in all}: add.', '-': '{y:Left} means some are taken away: subtract.', '>': '{y:How many more} means find the difference: subtract.'}[op], s.C[0][2]); s.bad = 'Do not look only at the numbers. Read the whole story, then decide.'; return s
    q = lambda: Quick(R(24, 80), r.choice([18, 19, 28, 29, 38, 39]), r.choice('+-'))
    return [stories('Add or subtract?', ADD[:4] + SUB[:3], mk), stories('Find how many more', MORE, mk), calc(q, lambda s: s.K[3] == '+')], [pick(lambda: mk(ADD[4])), pick(lambda: mk(SUB[4]))]
def connect(r, pick, calc, check, stories):
    R = r.randrange; z = lambda: r.choice([10, 10, 100]); p = lambda: Ten(R(2, 9), R(2, 9), '+', 'a', z()); m = lambda: (lambda a, b, z_: Ten(a, b, '-', 'a', z_) if a > b + 1 and (z_ < 100 or a < 11) else None)(R(6, 17), R(2, 10), z())
    def miss(): h = z(); o = r.choice('+-'); a, b = R(2, 10), R(2, 9); return MA(a * h, b * h, o) if (a + b <= 10 if o == '+' else a > b) and a != b else None
    c10 = lambda s: s.K[4] == 10 and s.K[2] + s.K[3] > 10
    return [calc(p, c10), calc(m, lambda s: s.K[4] == 10 and s.K[2] > 10), calc(miss)], [pick(p), pick(m)]
def related(r, pick, calc, check, stories):
    R = r.randrange; x = lambda: Ten(R(2, 10), R(2, 9), '×', r.choice('ab')); d = lambda: (lambda k, g: Ten(k * g, k, '÷'))(r.choice([2, 3, 4, 5, 6]), R(2, 10)); big = lambda s: s.K[2] * s.K[3] > 11
    return [calc(x, lambda s: big(s) and s.K[5] == 'a'), calc(d, lambda s: s.K[2] in (12, 15, 18)), check(lambda: r.choice([x, d])(), lambda s: s.K[1] == '×' and big(s))], [pick(x), pick(d)]
def linkmd(r, pick, calc, check, stories):
    R = r.randrange; c = []; fam = lambda: (lambda n, k: Near(n, k, r.choice('fs')) if n != k else None)(R(2, 11), R(2, 6)); te = lambda: Ten(R(2, 9), R(2, 6), '×', r.choice('ab')); mi = lambda: Miss(turn(r, 'xdyw', c), R(3, 11), R(2, 6))
    return [calc(fam, lambda s: s.K[1] < 6), calc(te, lambda s: s.K[2] * s.K[3] > 11), calc(mi, lambda s: s.K[1] == 'x' and s.K[2] != s.K[3])], [pick(fam), pick(te)]
def pmul(ex):
    def make(r, pick, calc, check, stories):
        R = r.randrange
        def ok(n, k): o, t = n % 10 * k, n // 10 * k; return n % 10 and (o > 9) == ex and (t < 10 if not ex else n * k < 200)
        def f(): n, k = R(11, 49 if ex else 45), R(2, 6 if ex else 5); return PMul(n, k) if ok(n, k) else None
        def w(t): n, k = R(11, 40), R(2, 6 if ex else 5); return story(t, '×', k, n) if ok(n, k) and n > 11 else None
        S = [t for t in MUL[:8]]; return [calc(f, lambda s: s.K[1] > 20 and s.K[2] in (3, 4)), check(f, lambda s: s.K[1] > 20 and s.K[2] > 2), stories('Solve a word problem', S, w)], [pick(f), pick(lambda: w(MUL[1]))]
    return make
def pdiv(flex):
    def make(r, pick, calc, check, stories):
        R = r.randrange
        def num(): k = R(2, 7 if flex else 5); g = R(12, 26) if flex else R(11, 45); T = k * g; return (T, k) if T < 100 and (T // 10 % k != 0) == flex and T % 10 | flex and (flex or T % 10 % k == 0) and g % 10 else None
        def f(): v = num(); return v and PDiv(*v, v[1] * 10 * (v[0] // v[1] // 10) if flex else None)
        def w(t): v = num(); return v and story(t, '÷', *v)
        return [calc(f, lambda s: s.K[2] in (3, 4)), check(f, lambda s: s.K[2] in (3, 4)), stories('Solve a word problem', SHARE, w)], [pick(f), pick(lambda: w(SHARE[1]))]
    return make
LEFT = [('A baker has {a} cakes. A box holds {b} cakes. The baker fills all the boxes possible.', 'How many cakes are left over?', 'cakes'), ('Sara puts {a} dates in bags of {b}.', 'How many dates are left over?', 'dates'), ('{a} children make teams of {b}.', 'How many children have no team?', 'children'), ('Ali puts {a} photos on pages. A page holds {b} photos.', 'How many photos are left over?', 'photos'), ('Huda has {a} beads. A ring needs {b} beads.', 'How many beads are left over?', 'beads'), ('A shop has {a} eggs. It puts them in boxes of {b}.', 'How many eggs are left over?', 'eggs'), ('A farmer has {a} plants. The farmer plants rows of {b}.', 'How many plants are left over?', 'plants')]
def rems(r, pick, calc, check, stories):
    R = r.randrange; f = lambda: Rem(R(9, 50), R(2, 6))
    def w(t):
        s = Rem(R(9, 40), R(2, 6))
        if not s: return None
        T, k = s.K[1:]; q, m = divmod(T, k); A = UQ(m, t[2]); s.__dict__.update(t=words(t, T, k, False), two=words(t, T, k, True), q=True, a=A, fin=f'The answer is {A}', sm=(f'{T} {M} {q * k}', str(m)), T=TO('-', T, q * k, m), st=['Read and color.', f'Divide: {T} ÷ {k} = [[{q} r {m}]]', f'The question asks what is left: [[{A}]]' if False else f'Left over: [[{A}]]'], key=('RW', T, k), bad=f'Read the question. It asks what is {{y:left over}}, not how many groups.', say=f'“{T} divided by {k} is {q} remainder {m}. {A} left over.”')
        s.C = [('Make groups', f'{{b:{T}}} in groups of {{o:{k}}}.', s.C[0][2]), ('Divide', f'{T} ÷ {k} = {q} r {{r:{m}}}.', s.C[1][2]), ('Read the question', f'{{y:Left over}} is the remainder: {{y:{A}}}. {{g:✓}}', pic_word(A, f'{T} ÷ {k} = {q} r {m}'))]; return s
    return [calc(f, lambda s: s.K[2] in (3, 4) and s.K[1] < 22 and s.K[1] % s.K[2] == 2), check(f, lambda s: s.K[2] in (3, 4, 5) and s.K[1] < 24), stories('What is left over?', LEFT, w)], [pick(f), pick(lambda: w(LEFT[1]))]
def oddeven(r, pick, calc, check, stories):
    R = r.randrange; c = []; al = lambda: (c.append(0) or len(c)) % 2; sm = lambda: OE(R(2, 10) * 2 + al()); bg = lambda: OE(R(12, 200) * 2 + al(), True); return [calc(sm, lambda s: s.K[1] in (9, 11, 13)), calc(bg, lambda s: s.K[1] in range(30, 99) and s.K[1] // 10 % 2 != s.K[1] % 2), calc(lambda: Pair(2 * R(2, 26)), lambda s: s.K[1] in (12, 14, 16, 18))], [pick(bg), pick(lambda: Pair(2 * R(5, 26)))]
def mults(ms, top_):
    def make(r, pick, calc, check, stories):
        R = r.randrange; c = []; yy = []; mm = lambda: ms[(c.append(0) or len(c) + (r.random() < .3)) % len(ms)]
        TR = [tracks(r, k, 3, 30, 40) for k in ms]; tr = lambda: TR[(c.append(0) or len(c)) % len(ms)]()
        def is_(): m = mm(); y = (yy.append(0) or (len(yy) + 1) // len(ms)) % 2; n = m * R(2 if m < 5 else 3, top_ // m) + (0 if y else 1 if m == 2 else r.choice([1, 2, 3, 4]) if m == 5 else r.choice([5, 5, 1, 2, 8])); return Mlt(n, m) if n > 10 else None
        nx = lambda: (lambda m: Nxt(m * R(3, top_ // m), m, r.random() < .5))(mm())
        nm = ' and '.join(str(m) for m in ms); return [calc(tr, lambda s: s.t[0] == 'W' and s.K[3], f'Count in {ms[0]}s' if len(ms) < 2 else f'Count in {ms[0]}s and {ms[1]}s'), calc(is_, name=f'Is it a multiple of {ms[0]}?' if len(ms) < 2 else 'Is it a multiple?'), calc(nx)], [pick(is_), pick(nx)]
    return make
def tens(r, pick, calc, check, stories):
    R = r.randrange; tr = tracks(r, 10, 3, 60, 70); x = lambda: X10(R(4, 60)); mi = lambda: Miss(r.choice('xy'), R(11, 60), 10)
    return [calc(tr, lambda s: s.t[0] == 'W' and s.K[3] and s.K[2] > 60, 'Count in 10s'), calc(lambda: X10(R(12, 80)) if r.random() < .8 else X10(r.choice([10, 20, 30, 40])), lambda s: s.K[1] in range(21, 40) and s.K[1] % 10 > 1), check(x, lambda s: s.K[1] in range(12, 40) and s.K[1] % 10 > 1)], [pick(x), pick(tr)]
F50 = [('A pack has 50 cards. Ali has {a} packs of {b} cards.', 'How many cards in all?', 'cards')]
def fifties(r, pick, calc, check, stories):
    R = r.randrange; tr = tracks(r, 50, 1, 14, 20); nx = lambda: Nxt(50 * R(2, 19), 50, r.random() < .5, True)
    S = [('Ali has {a} packs. Each pack has {b} cards.', 'How many cards in all?', 'cards'), ('Noor has {a} coins. Each coin is {b} dh.', 'How many dirhams in all?', 'dh'), ('A school buys {a} boxes. Each box has {b} pens.', 'How many pens in all?', 'pens'), ('There are {a} buses. Each bus has {b} seats.', 'How many seats in all?', 'seats'), ('A hall has {a} rows. Each row has {b} chairs.', 'How many chairs in all?', 'chairs'), ('Omar swims {a} times. Each time is {b} m.', 'How far does Omar swim in all?', 'm'), ('A farm fills {a} trays. Each tray has {b} dates.', 'How many dates in all?', 'dates')]
    def w(t): n = R(2, 13); s = story(t, '×', n, 50); s.st[1] = f'Count {n} fifties: {n} × 50 = [[{n * 50}]]'; s.T = TB('×', n, 50, n * 50) if n < 10 else TB('×', n, 50, n * 50)[:2]; return s
    return [calc(tr, lambda s: s.t[0] == 'W' and s.K[3], 'Count in 50s'), calc(nx, lambda s: s.K[3]), stories('Solve a word problem', S, w)], [pick(tr), pick(nx)]


LESSONS = {'g2-make-connections': connect, 'g2-make-decisions': decide, 'g2-related-calculations': related, 'g2-link-multiplication-and-division': linkmd, 'g2-multiply-a-2-digit-number-by-a-1-digit-number-no-exchange': pmul(False), 'g2-multiply-a-2-digit-number-by-a-1-digit-number-with-exchange': pmul(True), 'g2-divide-a-2-digit-number-by-a-1-digit-number-no-exchange': pdiv(False), 'g2-divide-a-2-digit-number-by-a-1-digit-number-flexible-partitioning': pdiv(True), 'g2-divide-a-2-digit-number-by-a-1-digit-number-with-remainders': rems,
           'g2-odd-and-even-numbers': oddeven, 'g2-multiples-of-2': mults([2], 200), 'g2-multiples-of-5-and-10': mults([5, 10], 150), 'g2-multiples-of-10': tens, 'g2-count-in-50s': fifties}
def lessons(): I_ = index(); return {s: lesson(s, I_[s], f) for s, f in LESSONS.items()}
