"""Mastery Practice, Grade 2: equal groups, the 2, 3, 4, 5, 8 and 10 times tables, sharing and grouping, doubles, multiples."""
from gg_core import *

J = lambda L: ', '.join(str(v) for v in L)
def G(n): return f'{n} group' + ('' if n == 1 else 's')


# ------------------------------------------------------------------ n groups of k
def Mul(n, k, way=None, t=None):
    r = n * k; way = way or ('dbl' if k in (2, 4) and n > 5 else 'skip' if n <= 5 else 'five'); e = f'{n} × {k}'
    d = dict(t=t or f'{e} =', q=bool(t), a=r, fin=f'{e} = {r}', sm=(e, str(r)), T=TO('×', n, k, r), w=(str(n + k), f'added {n} and {k}'), fix=f'It means {G(n)} of {k}.', title='Multiply: equal groups' if way == 'skip' else 'Double to multiply' if way == 'dbl' else 'Use 5 groups', ex=e, key=('Mul', n, k),
             mk=[f'Make {G(n)}.', f'Put {k} counters in each group.', 'Count all the counters.'], se=[f'Draw {n} rows of {k} dots.', f'Count by {k}s.', f'Write {e}.'])
    row = lambda: array(n, k, None, labels=(f'= {r}',))
    if way == 'skip':
        L = [k * i for i in range(1, n + 1)]; h = max(1, n - 2)
        d.update(st=[f'See the groups: draw [[{n}]] groups of {k}', f'Count by {k}s: {J(L[:h])}, [[{J(L[h:])}]]', f'Write: {e} = [[{r}]]'], sy=f'I have {n} equal groups of {k}. / I count by {k}s.', F=(rings(n, k), rings(n, k, foot=f'{r} in all')), drawn=rings(n, k),
                 C=[('See the groups', f'Draw {{b:{n}}} groups. Put {{o:{k}}} in each group.', rings(n, k)), (f'Count by {k}s', f'Count 1 time for each group: {{o:{J(L)}}}.', line([0] + L, [f'+{k}'] * n, z=16)), ('Write', f'{{b:{n}}} × {{o:{k}}} = {{y:{r}}}. {{g:✓}}', pic_word(f'{e} = {r}', ' + '.join([str(k)] * n)))],
                 bad=f'{e} is <b>not</b> {n} + {k}. It means {G(n)} of {k}.' if n + k != r else f'{e} means {G(n)} of {k}. Count every group.', say=f'“{n} groups of {k} make {r}.”')
    elif way == 'five':
        A, m = 5 * k, n - 5; B = m * k
        d.update(st=[f'5 groups: 5 × {k} = [[{A}]]', f'{m} more: {m} × {k} = [[{B}]]', f'Add: {A} + {B} = [[{r}]]'], sy=f'I know 5 × {k} = {A}. / Then I add {m} more {k}{"s" if m > 1 else ""}.', F=(array(n, k), array(n, k, 5, labels=(str(A), str(B)))),
                 C=[('Start with 5 groups', f'{{b:5}} × {k} = {{b:{A}}}. I know this fact.', array(5, k, None, labels=(f'5 × {k} = {A}',))), ('Find the other groups', f'{n} is 5 and {{o:{m}}}. {{o:{m}}} × {k} = {{o:{B}}}.', array(n, k, 5, labels=(str(A), str(B)))), ('Add', f'{{b:{A}}} + {{o:{B}}} = {{y:{r}}}. {{g:✓}}', pic_word(f'{A} + {B} = {r}', f'{e} = {r}'))],
                 bad=f'Do not stop at {A}. That is only 5 groups.', say=f'“5 groups make {A}. {m} more make {r}.”', w=(str(r - k), 'counted 1 group too few'), fix=f'Count {n} groups.')
    else:
        times = {2: 1, 4: 2, 8: 3}[k]; L = [n * 2 ** i for i in range(times + 1)]
        st = [f'{"Double" if not i else "Double again"}: {L[i]} + {L[i]} = [[{L[i + 1]}]]' for i in range(times)] + ([] if times > 2 else [f'Write: {e} = [[{r}]]'])
        half = array(n, k, n // 2) if n % 2 == 0 else array(n, k)
        cards = [(f'× {k} is {["", "1 double", "2 doubles", "3 doubles"][times]}', {2: f'{e} is {n} and {n}.', 4: f'× 2 is 1 double. × 4 is {{y:2 doubles}}.', 8: '× 2 is 1 double, × 4 is 2 doubles, × 8 is {y:3 doubles}.'}[k], lines(*[(t, '#111') for t in ['× 2 = 1 double', '× 4 = 2 doubles', '× 8 = 3 doubles'][:times]], z=21, y=44, g=36)),
                 ('Double', f'Double {{b:{L[0]}}} is {{o:{L[1]}}}.' + ('' if times < 2 else f' Double {{o:{L[1]}}} is {L[2]}.'), line(L[:min(times, 2) + 1], ['× 2'] * min(times, 2))),
                 ('Double again' if times > 1 else 'Write', (f'Double {L[-2]} is {{y:{r}}}. ' if times > 1 else '') + f'{e} = {{y:{r}}}. {{g:✓}}', line(L, ['× 2'] * times, ends=(times,)))]
        d.update(st=st, sy=f'To multiply by {k}, / I double {["", "1 time", "2 times", "3 times"][times]}.', F=(line(L[:2], ['× 2']) if times > 1 else array(n, 2), line(L, ['× 2'] * times, ends=(times,))), C=cards, bad=f'Do not stop at {L[-2]}. Double {times} times.' if times > 1 else f'Double {n} is <b>not</b> {n + 2}.', say='“' + ', '.join(f'double {a} is {b}' for a, b in zip(L, L[1:])).capitalize() + '.”',
                 mk=[f'Make {G(n)} of 2.', *(['Double: make the same groups again.'] * (times - 1)), 'Count all the counters.'], se=[f'Write {n}.', f'Double it {["", "1 time", "2 times", "3 times"][times]}.', f'Write {e} = {r}.'], w=(str(L[-2]), f'doubled only {times - 1} time{"s" if times > 2 else ""}') if times > 1 else (str(n + 2), 'added 2'), fix=f'Double {times} times.' if times > 1 else 'Double it.')
    return Q(**d)


# ------------------------------------------------------------------ T ÷ k
def Div(T, k, way=None, t=None):
    g = T // k; e = f'{T} ÷ {k}'; way = way or 'fact'
    d = dict(t=t or f'{e} =', q=bool(t), a=g, fin=f'{e} = {g}', sm=(e, str(g)), T=TO('÷', T, k, g), title=f'Divide by {k}', ex=e, key=('Div', T, k), w=(str(T - k), f'took away {k}'), fix=f'How many {k}s make {T}?',
             mk=[f'Take {T} counters.', f'Make groups of {k}.', 'Count the groups.'], se=[f'Draw {T} dots in rows of {k}.', 'Count the rows.', f'Write {e} = {g}.'], F=(bar(k, g, T, 'e'), bar(k, g, T)))
    if way == 'half':
        m = {2: 1, 4: 2, 8: 3}[k]; L = [T // 2 ** i for i in range(m + 1)]
        d.update(title='Halve to divide', st=[f'{"Halve" if not i else "Halve again"}: {L[i]} ÷ 2 = [[{L[i + 1]}]]' for i in range(m)] + ([f'Check: {g} × {k} = [[{T}]]'] if m < 3 else []), sy=f'To divide by {k}, / I halve {["", "1 time", "2 times", "3 times"][m]}.', F=(line(L[:2], ['÷ 2']), line(L, ['÷ 2'] * m, ends=(m,))),
                 C=[(f'÷ {k} is {["", "1 half", "2 halves", "3 halves"][m]}', f'To divide by {k}, halve {{y:{["", "1 time", "2 times", "3 times"][m]}}}.', pic_word(e, f'halve {["", "1 time", "2 times", "3 times"][m]}')), ('Halve', f'Half of {{b:{L[0]}}} is {{o:{L[1]}}}.', line(L[:2], ['÷ 2'])), ('Halve again', f'Keep going: {{y:{g}}}. {{g:✓}}', line(L, ['÷ 2'] * m, ends=(m,)))], bad=f'Do not stop at {L[-2]}. Halve {m} times.', say=f'“Half and half again. {e} = {g}.”', w=(str(L[-2]), f'halved only {m - 1} time{"s" if m > 2 else ""}'), fix=f'Halve {m} times.')
    else:
        d.update(st=[f'Think: [[{g}]] × {k} = {T}', f'Write: {e} = [[{g}]]', f'Check: {G(g)} of {k} make{"s" if g == 1 else ""} [[{T}]]'], sy=f'How many {k}s make {T}? / I use a × fact.',
                 C=[('Make equal parts', f'{{b:{T}}} in groups of {{o:{k}}}. How many groups?', array(g, k, None, H=112)), ('Think of a × fact', f'{{y:{g}}} × {{o:{k}}} = {{b:{T}}}.', lines((f'? × {k} = {T}', '#111'), (f'{g} × {k} = {T}', BL, 1), z=28, y=52, g=52)), ('Write', f'{{b:{T}}} ÷ {{o:{k}}} = {{y:{g}}}. {{g:✓}}', bar(k, g, T))],
                 bad=f'{e} is <b>not</b> {T} {M} {k}. Do not take away.', say=f'“{G(g).capitalize()} of {k} make {T}. So {e} = {g}.”')
    return Q(**d)


# ------------------------------------------------------------------ find the missing number in a fact
def Miss(kind, n, k):
    T = n * k; o = {'x': f'___ × {k} = {T}', 'y': f'{k} × ___ = {T}', 'd': f'{T} ÷ ___ = {n}', 'w': f'___ ÷ {k} = {n}'}[kind]; a = {'x': n, 'y': n, 'd': k, 'w': T}[kind]; mul = kind == 'w'
    e = f'{n} × {k}' if mul else f'{T} ÷ {n}' if kind == 'd' else f'{T} ÷ {k}'; full = o.replace('___', str(a)); by = n if kind == 'd' else k
    F = (bar(k, n, T, 'w' if mul else 'e'), bar(k, n, T)) if kind != 'd' else (bar(n, k, T, 'e'), bar(n, k, T)) if n <= 10 else (array(k, n), array(k, n))
    return Q(t=o, a=a, fin=f'The missing number is {a}', sm=(e, str(a)), T=TO('×', n, k, T) if mul else TO('÷', T, by, a), st=[f'{"Think" if mul else "Use ÷"}: {e} = [[{a}]]', f'Write: {o.replace("___", f"[[{a}]]")}', 'Check: ' + (f'{a} ÷ {k} = [[{n}]]' if mul else f'{T} ÷ {n} = [[{k}]]' if kind == 'x' else f'{n} × {k} = [[{T}]]')], sy=('I know the groups. / I multiply to find the whole.' if mul else 'I know the whole. / I divide to find the missing number.'), F=F, title='Find the missing number', ex=o,
             mk=([f'Make {G(n)} of {k}.', 'Count all the counters.', 'Write the missing number.'] if mul else [f'Take {T} counters.', f'Make {by} equal groups.', 'Count 1 group.']), se=(['Draw a bar for the fact.', 'Put ? where the number is missing.', 'Use the other 2 numbers.']), key=('Miss', kind, n, k), w=(str(T // k if mul else T - by), f'took away {by}'),  fix='Use the other fact.',
             C=[('Find the whole', f'{{b:{T}}} is the whole. {{o:{by}}} is the number of equal parts.' if not mul else 'The first number in ÷ is the whole. We do not know {y:the whole}.', F[0]), ('Use the other sign', (f'Divide: {{b:{T}}} ÷ {{o:{by}}} = {{y:{a}}}.' if not mul else f'Multiply: {n} × {k} = {{y:{a}}}.'), lines((o.replace('___', '?'), '#111'), (f'{e} = {a}', BL, 1), z=27, y=52, g=52)), ('Write and check', f'{full}. {{g:✓}}', F[1])], bad=(f'Do not write {T - by}. The number is not found with {M}.' if not mul else f'Do not divide again. The whole is more than {n}.'), say=f'“{e} = {a}. The missing number is {a}.”')


# ------------------------------------------------------------------ count in k
def Track(k, a, up=True, mid=False):
    s = k if up else -k; L = [a + s * i for i in range(5)]; sg = '+' if up else M
    if mid: t = f'Find the missing numbers: {L[0]}, ___, {L[2]}, ___, {L[4]}'; A = f'{L[1]}, {L[3]}'; x, y, y0 = L[1], L[3], L[2]
    else: t = f'Write the next 2 numbers: {J(L[:3])}'; A = f'{L[3]}, {L[4]}'; x, y, y0 = L[3], L[4], L[3]
    x0 = x - s; pt = [n_(v) for v in L]; hid = ['?' if v in (x, y) else n_(v) for v in L]; e2 = f'{y0} {sg} {k}'
    return Q(t=t, q=True, a=A, fin=f'The numbers are {A}', sm=(e2, str(y)), T=[dict(k='numberline', **{'from': min(L)}, to=max(L), step=k, labels='all', jumps=[[y0, y, f'{sg}{k}']]), *TO('+' if up else '-', y0, k, y)][:3], st=[f'Each jump is [[{sg} {k}]]', f'{x0} {sg} {k} = [[{x}]]', f'{y0} {sg} {k} = [[{y}]]'], sy=f'Each number is {k} {"more" if up else "less"}. / I {"add" if up else "take away"} {k} each time.',
             mk=[f'Put number cards in a line: {J(L[:3]) if not mid else J([L[0], L[2], L[4]])}.', f'Count {"on" if up else "back"} {k} each time.', 'Write the numbers on new cards.'], se=['Draw a number line.', f'Draw jumps of {k}.', 'Write the numbers.'], F=(line(hid, [f'{sg}{k}'] * 4, z=16), line(pt, [f'{sg}{k}'] * 4, z=16, ends=[i for i, v in enumerate(L) if v in (x, y)])), key=('Track', k, a, up, mid),
             title=f'Count by {k}s' if up else f'Count back in {k}s', ex=', '.join(hid), w=(f'{x + 1}, {y + 1}', 'jumped 1 too many'), fix='Check each jump.', lv=0,
             C=[('Find the jump', f'Each number is {{o:{k} {"more" if up else "less"}}}.', line(hid, [f'{sg}{k}'] * 4, z=16)), ('Jump', f'{x0} {sg} {{o:{k}}} = {{y:{x}}}. {y0} {sg} {{o:{k}}} = {{y:{y}}}.', lines((f'{x0} {sg} {k} = {x}', '#111'), (f'{y0} {sg} {k} = {y}', '#111'), z=28, y=52, g=50)), ('Write and check', f'All the jumps are {{o:{k}}}. {{g:✓}}', line(pt, [f'{sg}{k}'] * 4, z=16, ends=[i for i, v in enumerate(L) if v in (x, y)]))], bad=f'Do not count by 1s. Each jump is {k}.', say='“' + ', '.join(pt) + '.”')


# ------------------------------------------------------------------ doubles and halves
def Dbl(n):
    r = 2 * n; big = n > 10; t, o = divmod(n, 10); st = [f'Tens: {t * 10} + {t * 10} = [[{t * 20}]]', f'Ones: {o} + {o} = [[{2 * o}]]', f'Add: {t * 20} + {2 * o} = [[{r}]]'] if big and o else [f'Double means [[2]] times the number.', f'Add: {n} + {n} = [[{r}]]', f'Write: {n} × 2 = [[{r}]]']
    c2 = f'{{b:{n}}} + {{o:{n}}} = {{y:{r}}}.' if not (big and o) else f'Tens: {t * 10} + {t * 10} = {t * 20}. Ones: {o} + {o} = {2 * o}. {t * 20} + {2 * o} = {{y:{r}}}.'
    return Q(t=f'Double {n}.', q=False, a=r, fin=f'Double {n} = {r}', sm=(f'{n} + {n}', str(r)), T=TO('+', n, n, r), st=st, sy='Double means 2 of the same. / I add the number to itself.', mk=[f'Make a tower of {n} cubes.' if n <= 10 else f'Make {n} with 10s and 1s blocks.', 'Make the same again.', 'Count them all.'], se=[f'Draw a bar with 2 equal parts.', f'Write {n} in each part.', 'Find the whole.'], F=(bar(2, n, r, 'w'), bar(2, n, r)), title='Double a number', ex=f'Double {n}', key=('Dbl', n), w=(str(n + 2), 'added 2'), fix='Double means 2 of the same.',
             C=[('Show 2 of the same', f'Double {{b:{n}}} means {{b:{n}}} and {{o:{n}}}.', two_bar(n, n, r, 54, 'w')), ('Add', c2, lines((f'{n} + {n}', '#111'), (f'= {r}', '#111', 1), z=30, y=52, g=52)), ('Write', f'Double {n} = {{y:{r}}}. It is also {n} × 2. {{g:✓}}', pic_word(f'{n} × 2 = {r}'))], bad=f'Double {n} is <b>not</b> {n} + 2.', say=f'“{n} and {n} make {r}. Double {n} is {r}.”')
def Half(r):
    n = r // 2; big = r > 20; t, o = divmod(r, 10); even = t % 2 == 0; A = t * 10 if even else (t - 1) * 10; B = r - A; st = [f'Split {r}: {A} and [[{B}]]', f'Halve each part: [[{A // 2}]] and [[{B // 2}]]', f'Add: {A // 2} + {B // 2} = [[{n}]]'] if big and B else [f'Share into [[2]] equal parts.', f'Halve: {r} ÷ 2 = [[{n}]]', f'Check: {n} + {n} = [[{r}]]']
    c2 = f'{{b:{n}}} and {{o:{n}}} make {r}.' if not (big and B) else f'{r} is {A} and {B}. Half of {A} is {A // 2}. Half of {B} is {B // 2}. {A // 2} + {B // 2} = {{y:{n}}}.'
    return Q(t=f'Half of {r} =', a=n, fin=f'Half of {r} = {n}', sm=(f'{r} ÷ 2', str(n)), T=TO('÷', r, 2, n), st=st, sy='Half means 2 equal parts. / I find 1 part.', mk=[f'Take {r} cubes.' if r <= 20 else f'Make {r} with 10s and 1s blocks.', 'Share them into 2 equal groups.', 'Count 1 group.'], se=['Draw a bar with 2 equal parts.', f'The whole is {r}.', 'Find 1 part.'], F=(bar(2, n, r, 'e'), bar(2, n, r)), title='Halve a number', ex=f'Half of {r}', key=('Half', r), w=(str(r - 2), 'took away 2'), fix='Half means 2 equal parts.',
             C=[('Make 2 equal parts', f'{{b:{r}}} is the whole. Half means {{y:2 equal parts}}.', bar(2, n, r, 'e')), ('Find 1 part', c2, lines((f'{r} ÷ 2', '#111'), (f'= {n}', '#111', 1), z=30, y=62, g=50)), ('Check', f'{n} + {n} = {{b:{r}}}. {{g:✓}}', bar(2, n, r))], bad=f'Half of {r} is <b>not</b> {r} {M} 2.', say=f'“2 equal parts of {r}. Each part is {n}.”')


# ------------------------------------------------------------------ use one fact to find another
def Near(n, k, kind):
    """kind d: n × 2k from n × k (double). kind f: T ÷ k from n × k = T. kind s: k × n from n × k"""
    r = n * k
    if kind == 'd':
        R = 2 * r; K2 = 2 * k; t = f'{n} × {k} = {r}<br>Find {n} × {K2}.'
        return Q(t=t, q='m', a=R, fin=f'{n} × {K2} = {R}', sm=(f'{r} + {r}', str(R)), T=TO('+', r, r, R), st=[f'{K2} is double [[{k}]].', f'Double the answer: {r} + {r} = [[{R}]]', f'Write: {n} × {K2} = [[{R}]]'], sy=f'{K2} is double {k}. / So the answer doubles too.', mk=[f'Make {G(n)} of {k}.', f'Put {k} more in each group.', 'Count all the counters.'], se=[f'Draw a bar for {n} × {k}.', 'Draw the same bar again.', 'Add the 2 bars.'], F=(array(n, K2) if n <= 7 else bar(2, r, R, 'w'), bar(2, r, R)), title='Use a double', ex=f'{n} × {k} = {r}. Find {n} × {K2}.', key=('Near', n, k), w=(str(r + 2), 'added 2'), fix='Double the answer.',
                 C=[('Look at the numbers', f'{{b:{n}}} stays the same. {{o:{k}}} doubles to {{y:{K2}}}.', lines((f'{n} × {k}', '#111'), (f'{n} × {K2}', '#111', 1), z=30, y=48, g=56) + arr(110, 60, 110, 76)), ('Double the answer', f'Double {{b:{r}}} is {{y:{R}}}.', bar(2, r, R)), ('Write', f'{n} × {K2} = {{y:{R}}}. {{g:✓}}', pic_word(f'{n} × {K2} = {R}', f'{r} + {r} = {R}'))], bad=f'Do not add 2. Double {r} is {r} + {r}.', say=f'“{K2} is double {k}. Double {r} is {R}.”')
    by, a = (k, n) if kind == 'f' else (n, k); t = f'{n} × {k} = {r}<br>Find {r} ÷ {by}.'; e = f'{r} ÷ {by}'
    return Q(t=t, q='m', a=a, fin=f'{e} = {a}', sm=(e, str(a)), T=TO('÷', r, by, a), st=[f'The whole is [[{r}]].', f'{by} is one number in the fact. The other is [[{a}]].', f'Write: {e} = [[{a}]]'], sy='The 3 numbers are a family. / I use the × fact to divide.', mk=[f'Make {n} rows of {k} counters.', 'Count all the counters.', f'Make groups of {by}. Count the groups.'], se=[f'Draw {n} rows of {k} dots.', f'Circle groups of {by}.', 'Count the groups.'], F=(array(n, k), array(n, k, None, labels=(f'{e} = {a}',))), title='Use a × fact to divide', ex=f'{n} × {k} = {r}. Find {e}.', key=('Fam', n, k, by), w=(str(r - by), f'took away {by}'), fix='Use the × fact.',
             C=[('Find the family', f'The numbers are {{b:{n}}}, {{o:{k}}} and {{y:{r}}}. {{y:{r}}} is the whole.', bond(110, 34, r, n, k, '#111', BL, OR, 46, 24, 20)), ('Start with the whole', f'{{y:{r}}} ÷ ' + (f'{{o:{k}}} is {{b:{n}}}.' if by == k and kind == 'f' else f'{{b:{n}}} is {{o:{k}}}.'), array(n, k, None, labels=(f'{r} ÷ {by}',))), ('Write', f'{e} = {{y:{a}}}. {{g:✓}}', lines((f'{n} × {k} = {r}', '#111'), (f'{e} = {a}', BL, 1), z=26, y=52, g=52))], bad='The whole comes first in ÷. Start with the biggest number.', say=f'“{n} times {k} is {r}. So {r} divided by {by} is {a}.”')


# ------------------------------------------------------------------ compare 2 sums
def Cmp(L, R, o='×'):
    f = lambda p: p[0] * p[1] if o == '×' else p[0] // p[1]; x, y = f(L), f(R); s = '<' if x < y else '>' if x > y else '='; A, B = (f'{p[0]} {o} {p[1]}' for p in (L, R)); W = {'<': 'less than', '>': 'greater than', '=': 'the same as'}[s]; g = max(x, y); br = lambda v, y0, c, C, t: rect(10, max(26, 200 * v / g), y0, 32, c, t, C, 17)
    end = lambda q: br(x, 14, LB, BL, '?' if q else x) + br(y, 78, LO, OR, '?' if q else y) + tx(12, 62, A, 14, BL, 'start') + tx(12, 126, B, 14, OR, 'start')
    big = max((x, L), (y, R)); e = f'{big[1][0]} {o} {big[1][1]}'
    return Q(t=f'Write <, > or =. {A} ___ {B}', q=True, a=f'{A} {s} {B}', fin=f'{A} {s} {B}', sm=(A, str(x)), T=TO(o, *L, x), st=[f'Left side: {A} = [[{x}]]', f'Right side: {B} = [[{y}]]', f'Write: {x} [[{s}]] {y}'], sy='I work out both sides. / Then I compare.', mk=['Make the left side with counters.', 'Make the right side with counters.', 'Which side has more?'], se=['Draw a bar for each side.', 'Write the answers.', 'Compare the bars.'], F=(end(True), end(False)), title='Compare: <, > or =', ex=f'{A} and {B}', key=('Cmp', o, tuple(sorted([tuple(sorted(L)) if o == '×' else L, tuple(sorted(R)) if o == '×' else R]))), lv=x + y,
             C=[('Work out the left', f'{{b:{A}}} = {{b:{x}}}.', pic_word(f'{A} = {x}', '', BL)), ('Work out the right', f'{{o:{B}}} = {{o:{y}}}.', pic_word(f'{B} = {y}', '', OR)), ('Compare', f'{{b:{x}}} is {{y:{W}}} {{o:{y}}}. {{g:✓}}', tx(64, 78, x, 34, BL, 'end') + hl(84, 46, 46, 44) + tx(107, 78, s, 34) + tx(150, 78, y, 34, OR, 'start'))], bad='The open side of the sign goes to the {y:bigger} number.' if s != '=' else 'Look at the answers, not only the numbers. Different sums can be the same.', say=f'“{x} is {W} {y}.”')


# ------------------------------------------------------------------ stories
MUL = [('Noor has {a} bags. Each bag has {b} dates.', 'How many dates in all?', 'dates'), ('Ali has {a} boxes. Each box has {b} pens.', 'How many pens in all?', 'pens'), ('There are {a} plates. Each plate has {b} cookies.', 'How many cookies in all?', 'cookies'), ('A shelf has {a} rows. Each row has {b} books.', 'How many books in all?', 'books'),
       ('{a} teams play. Each team has {b} players.', 'How many players in all?', 'players'), ('A farmer plants {a} rows. Each row has {b} trees.', 'How many trees in all?', 'trees'), ('Sara buys {a} packs. Each pack has {b} stickers.', 'How many stickers in all?', 'stickers'), ('A baker fills {a} trays. Each tray has {b} cakes.', 'How many cakes in all?', 'cakes'), ('{a} pens cost QR {b} each.', 'How much do they cost in all?', 'QR')]
SHARE = [('{a} pencils are shared equally into {b} pots.', 'How many pencils are in each pot?', 'pencils'), ('{b} friends share {a} dates equally.', 'How many dates does each friend get?', 'dates'), ('{a} books are put equally on {b} shelves.', 'How many books are on each shelf?', 'books'), ('{b} children share {a} stickers equally.', 'How many stickers does each child get?', 'stickers'),
         ('A teacher puts {a} chairs in {b} equal rows.', 'How many chairs are in each row?', 'chairs'), ('{a} eggs go equally into {b} boxes.', 'How many eggs are in each box?', 'eggs'), ('{b} pens cost QR {a}. All the pens cost the same.', 'How much does 1 pen cost?', 'QR'), ('{a} flowers go equally into {b} vases.', 'How many flowers are in each vase?', 'flowers')]
GROUP = [('A baker has {a} cakes. A box holds {b} cakes.', 'How many boxes does the baker fill?', 'boxes'), ('{a} children make teams of {b}.', 'How many teams are there?', 'teams'), ('Huda has {a} beads. Huda uses {b} beads for 1 ring.', 'How many rings can Huda make?', 'rings'), ('A shop has {a} oranges. A bag holds {b} oranges.', 'How many bags does the shop fill?', 'bags'),
         ('Yusuf has {a} photos. Yusuf puts {b} photos on 1 page.', 'How many pages does Yusuf fill?', 'pages'), ('{a} cups are put in stacks of {b}.', 'How many stacks are there?', 'stacks'), ('Reem has QR {a}. A pen costs QR {b}.', 'How many pens can Reem buy?', 'pens'), ('{a} people go by car. A car holds {b} people.', 'How many cars are full?', 'cars')]
WAYS = [('Ali has {a} shirts and {b} caps. Ali picks 1 shirt and 1 cap.', 'How many ways can Ali pick?', 'ways'), ('A shop has {a} kinds of bread and {b} kinds of cheese. Sara picks 1 of each.', 'How many ways can Sara pick?', 'ways'), ('There are {a} fruits and {b} drinks. Noor picks 1 fruit and 1 drink.', 'How many ways can Noor pick?', 'ways'), ('Reem has {a} pens and {b} notebooks. Reem picks 1 of each.', 'How many ways can Reem pick?', 'ways'),
        ('A cook has {a} soups and {b} salads. A meal is 1 soup and 1 salad.', 'How many meals can the cook make?', 'meals'), ('Huda has {a} scarves and {b} bags. Huda picks 1 of each.', 'How many ways can Huda pick?', 'ways'), ('Omar has {a} jackets and {b} hats. Omar picks 1 of each.', 'How many ways can Omar pick?', 'ways'), ('A game has {a} cars and {b} colors. Each player picks 1 car and 1 color.', 'How many ways can a player pick?', 'ways')]
TIMES = [('Saad has {b} dates. Noor has {a} times as many.', 'How many dates does Noor have?', 'dates'), ('A red rope is {b} m long. A blue rope is {a} times as long.', 'How long is the blue rope?', 'm'), ('Ali has {b} cards. Reem has {a} times as many.', 'How many cards does Reem have?', 'cards'), ('A pen costs QR {b}. A book costs {a} times as much.', 'How much does the book cost?', 'QR'),
         ('A small box has {b} eggs. A big box has {a} times as many.', 'How many eggs are in the big box?', 'eggs'), ('A bag has a mass of {b} kg. A box has {a} times the mass.', 'What is the mass of the box?', 'kg'), ('Huda reads {b} pages. Nasser reads {a} times as many.', 'How many pages does Nasser read?', 'pages'), ('Mariam runs {b} laps. Khalid runs {a} times as many.', 'How many laps does Khalid run?', 'laps')]


def tbl(k, div=False):
    """× or ÷ by k"""
    def make(r, pick, calc, check, stories):
        R = r.randrange
        if not div:
            ty = [calc(lambda: Mul(R(6, 13), k) if k != 4 else Mul(R(3, 13), k, 'dbl'), lambda s: int(s.a) // k in (6, 7, 8)), check(lambda: Mul(R(2, 11), k), lambda s: int(s.a) // k in (4, 5)), stories('Solve a word problem', MUL, lambda t: story(t, '×', R(2, 11), k))]
            return ty, [pick(lambda: Mul(R(2, 13), k)), pick(lambda: story(MUL[r.randrange(8)], '×', R(2, 13), k))]
        ty = [calc(lambda: Div(R(2, 13) * k, k), lambda s: int(s.a) in (4, 5, 6)), check(lambda: Div(R(2, 11) * k, k), lambda s: int(s.a) in (4, 5, 6)), stories('Solve a word problem', SHARE[:4] + GROUP[:4], lambda t: story(t, '÷', R(3, 12) * k, k))]
        return ty, [pick(lambda: Div(R(5, 13) * k, k)), pick(lambda: story(GROUP[4], '÷', R(2, 13) * k, k))]
    return make


def turn(r, L, c):
    """the kinds take turns (now and then the next one, when there are no numbers left)"""
    c.append(0); return L[(len(c) + (r.random() < .4)) % len(L)]
def tracks(r, k, lo=1, hi=7, top_=12):
    c = []
    def f(): u, m = turn(r, [(True, False), (False, False), (True, True), (True, False), (False, True)], c); return Track(k, k * r.randrange(lo, hi) if u else k * r.randrange(6, top_), u, m)
    return f
def table(k):
    def make(r, pick, calc, check, stories):
        R = r.randrange; c = []; tr = tracks(r, k); mi = lambda: Miss(turn(r, 'xdyw', c), R(2, 11), k); both = lambda t: story(t, '×', R(3, 11), k) if t in MUL else story(t, '÷', R(3, 11) * k, k)
        ty = [calc(tr, lambda s: s.t[0] == 'W' and s.key[3], f'Count by {k}s'), calc(mi, lambda s: s.K[1] in 'xy' and int(s.a) in range(3, 8) and int(s.a) != k), stories('Solve a word problem', r.sample(MUL[:8], 4) + r.sample(SHARE[:6], 2) + [GROUP[R(3)]], both)]
        return ty, [pick(lambda: Miss('x', R(3, 11), k)), pick(lambda: story(MUL[8], '×', R(3, 10), k))]
    return make


def t248(r, pick, calc, check, stories):
    R = r.randrange; d = lambda: Near(R(2, 13), r.choice([2, 4]), 'd')
    ty = [calc(d, lambda s: s.K[1] in (5, 6, 7)), calc(lambda: Mul(R(3, 13), r.choice([4, 8, 8]), 'dbl'), lambda s: s.K[2] == 8 and s.K[1] in (5, 6, 7)), stories('Solve a word problem', MUL[:8], lambda t: story(t, '×', R(3, 11), r.choice([2, 4, 8, 4, 8])))]
    return ty, [pick(d), pick(lambda: Mul(R(5, 11), 8, 'dbl'))]


def eqgroups(r, pick, calc, check, stories):
    R = r.randrange; g = lambda: (lambda n, k: Mul(n, k, 'skip', f'{n} groups of {k} =') if n != k else None)(R(2, 6), R(2, 11))
    def g2(): s = g(); s and s.__dict__.update(ex=s.t.rstrip(' =.'), fin=f'{s.t.rstrip(" =.")} = {s.a}', q=False); return s
    ty = [calc(g2, lambda s: s.K[1] == 4 and s.K[2] < 7, 'Find how many in all'), check(g2, lambda s: s.K[1] in (3, 4) and s.K[2] < 7), stories('Solve a word problem', MUL, lambda t: story(t, '×', R(2, 7), r.choice([2, 3, 4, 5, 10])))]
    return ty, [pick(g2), pick(lambda: story(MUL[2], '×', R(3, 7), r.choice([3, 4, 5])))]


def dblhalf(r, pick, calc, check, stories):
    R = r.randrange; D_ = lambda: Dbl(r.choice([*range(3, 11), 20, 30, 40, 50, 12, 14, 21, 23, 31, 32, 34, 15, 25])); H_ = lambda: Half(2 * r.choice([*range(3, 11), 20, 30, 40, 50, 12, 14, 21, 23, 32, 15, 25, 35]))
    dw = [(a, q, u) for a, q, u in [('Ali has {b} stickers. Reem has {b:double} that number.', 'How many stickers does Reem have?', 'stickers'), ('A small bag has {b} dates. A big bag has {b:double} that number.', 'How many dates are in the big bag?', 'dates'), ('A pen costs QR {b}. A book costs {b:double}.', 'How much does the book cost?', 'QR')]]
    hw = [('Huda has {a} cards. Huda gives {o:half} of them to Omar.', 'How many cards does Omar get?', 'cards'), ('A rope is {a} m long. Yusuf cuts it in {o:half}.', 'How long is 1 piece?', 'm'), ('A class has {a} children. {o:Half} of them are girls.', 'How many are girls?', 'girls'), ('A toy costs QR {a}. A ball costs {o:half} as much.', 'How much does the ball cost?', 'QR')]
    mk = lambda t: story(t, '×', 2, r.choice([6, 7, 8, 9, 12, 15, 20]), 'Color {b:double} and the {o:number}. Draw 2 equal parts.', 'Double means 2 equal parts, so we {y:multiply} by 2.') if t in dw else story(t, '÷', 2 * r.choice([6, 7, 8, 9, 10, 12, 15]), 2, 'Color the {b:whole} and {o:half}. Draw 2 equal parts.', 'Half means 2 equal parts, so we {y:divide} by 2.')
    return [calc(D_, lambda s: s.K[1] in (7, 8, 9)), calc(H_, lambda s: s.K[1] in (14, 16, 18)), stories('Solve a word problem', dw + hw, mk)], [pick(D_), pick(H_)]


def sharing(r, pick, calc, check, stories):
    R = r.randrange; f = lambda: (lambda k, g: Div(k * g, k))(r.choice([2, 3, 4, 5, 6, 10]), R(2, 11)); w = lambda t: (lambda k: story(t, '÷', k * R(3, 11), k))(r.choice([2, 3, 4, 5, 6, 10]))
    ty = [calc(f, lambda s: s.K[2] in (4, 5, 6) and 2 < int(s.a) < 7, 'Divide'), stories('Share into equal groups', SHARE, w), stories('Make groups of a size', GROUP, w)]; return ty, [pick(f), pick(lambda: w(SHARE[0]))]


def ways(r, pick, calc, check, stories):
    R = r.randrange; ab = lambda: (R(2, 8), R(2, 6))
    def bare(): a, b = ab(); x, y = r.choice([('hats', 'scarves'), ('shirts', 'caps'), ('fruits', 'drinks'), ('soups', 'salads')]); s = Mul(a, b, 'skip' if a < 6 else 'five'); s.__dict__.update(t=f'{a} {x}. {b} {y}. Pick 1 of each. How many ways?', q=True, fin=f'{a} {x} and {b} {y}: ways = {a * b}'); return s
    def ck():
        a, b = ab(); x, y = r.choice([('hats', 'scarves'), ('shirts', 'caps'), ('fruits', 'drinks'), ('soups', 'salads')]); s = Mul(a, b, 'skip'); s.__dict__.update(fin=f'{a} {x} and {b} {y} = {a * b} ways', a=f'{a * b} ways', w=(f'{a + b} ways', f'added {a} and {b}'), fix='Multiply to find all the ways.'); return s
    def miss(t):
        a, b = ab(); return story(t, '÷', a * b, a, 'Color {b:all the ways} and the {o:number we know}.', 'We know all the ways, so we {y:divide}.')
    MW = [('{b} hats and some scarves make {a} ways.', 'How many scarves are there?', 'scarves'), ('{b} soups and some salads make {a} meals.', 'How many salads are there?', 'salads'), ('{b} shirts and some caps make {a} ways.', 'How many caps are there?', 'caps'), ('{b} fruits and some drinks make {a} ways.', 'How many drinks are there?', 'drinks'), ('{b} pens and some bags make {a} ways.', 'How many bags are there?', 'bags'), ('{b} cars and some colors make {a} ways.', 'How many colors are there?', 'colors'), ('{b} cakes and some juices make {a} ways.', 'How many juices are there?', 'juices')]
    wst = lambda t: story(t, '×', *ab(), 'Color the {b:first number} and the {o:second number}.', 'Each one can go with all the others, so we {y:multiply}.'); st = stories('Find all the ways', WAYS, wst)
    m = stories('Find the missing number', MW, miss)
    return [st, check(ck, lambda s: s.K[1] < 5 and s.K[1] != s.K[2]), m], [pick(lambda: wst(WAYS[2])), pick(lambda: miss(MW[1]))]


def reason(r, pick, calc, check, stories):
    R = r.randrange
    def cx():
        z = r.random(); a, b = R(2, 10), R(2, 10)
        if a == b: return None
        if z < .3: return Cmp((a, b), (b, a))
        if z < .7: return Cmp((a, b), (a, b + r.choice([-1, 1, 2]))) if b > 2 else None
        c, d = R(2, 10), R(2, 10); return Cmp((a, b), (c, d)) if {a, b} != {c, d} and abs(a * b - c * d) < 9 else None
    def cd(): k, m = r.sample([2, 3, 4, 5, 6, 8, 10], 2); x = r.choice([12, 20, 24, 30, 40, 16, 18, 36, 60]); return Cmp((x, k), (x, m), '÷') if x % k == 0 == x % m and x // k <= 12 and x // m <= 12 else None
    WM = [('{A} has {a} bags of {b} dates. {B} has {c} bags of {d} dates.', 'Who has more dates?'), ('{A} buys {a} packs of {b} pens. {B} buys {c} packs of {d} pens.', 'Who has more pens?'), ('{A} fills {a} boxes. Each box has {b} eggs. {B} fills {c} boxes with {d} eggs in each.', 'Who has more eggs?'), ('{A} reads {a} pages a day for {b} days. {B} reads {c} pages a day for {d} days.', 'Who reads more pages?'), ('{A} has {a} rows of {b} cards. {B} has {c} rows of {d} cards.', 'Who has more cards?'), ('{A} plants {a} rows of {b} trees. {B} plants {c} rows of {d} trees.', 'Who plants more trees?'), ('{A} makes {a} towers of {b} cubes. {B} makes {c} towers of {d} cubes.', 'Who uses more cubes?')]
    who = WHO[:]; r.shuffle(who); W = iter(who * 3)
    def more(t):
        a, b, c, d = (R(2, 9) for _ in range(4))
        if {a, b} == {c, d} or a * b == c * d or abs(a * b - c * d) > 12 or a > 7 or c > 7: return None
        s = Cmp((a, b), (c, d)); A, B = who[0], who[1]; who.append(who.pop(0)); who.append(who.pop(0)); x, y = a * b, c * d; w = A if x > y else B
        T_ = (t[0] + ' ').format(A=A, B=B, a='\1', b='\2', c='\3', d='\4'); fmt_ = lambda L: ''.join(L.get(ch, ch) for ch in T_)
        two = fmt_({'\1': f'{{b:{a}}}', '\2': f'{{b:{b}}}', '\3': f'{{o:{c}}}', '\4': f'{{o:{d}}}'}) + f'{{y:{t[1]}}}'; C = s.C[2]
        s.__dict__.update(t=plain(two), two=two, a=w, fin=f'{max(x, y)} is more than {min(x, y)}. The answer is {w}', st=[f'{A}: {a} × {b} = [[{x}]]', f'{B}: {c} × {d} = [[{y}]]', f'Answer: [[{w}]]'], C=[(f'Work out for {A}', f'{{b:{a} × {b}}} = {{b:{x}}}.', s.C[0][2]), (f'Work out for {B}', f'{{o:{c} × {d}}} = {{o:{y}}}.', s.C[1][2]), ('Compare', f'{C[1].split(" {g")[0]} The answer is {{y:{w}}}. {{g:✓}}', C[2])], bad='Do not only compare the bags or rows. Find how many <b>in all</b>.', say=f'“{max(x, y)} is more than {min(x, y)}. The answer is {w}.”', key=('WM', *sorted([(a, b), (c, d)]))); return s
    ty = [calc(cx, lambda s: s.a.split()[3] == '<' or s.a.split()[3] == '>'), calc(cd, name='Compare 2 divisions'), stories('Who has more?', WM, more)]; return ty, [pick(cx), pick(cd)]


def scaling(r, pick, calc, check, stories):
    R = r.randrange; two = lambda: (R(2, 7), R(2, 11))
    def T1():
        a, b = two(); s = Mul(a, b, 'skip' if a < 6 else 'five'); e = f'{a} times as many as {b}'; x = a * b; F = (rect(10, 200 / a, 14, 32, LB, b, BL, min(19, 200 / a * .7)) + bar(a, b, x, 'w', 78, c=LO), rect(10, 200 / a, 14, 32, LB, b, BL, min(19, 200 / a * .7)) + bar(a, b, x, None, 78, c=LO))
        s.__dict__.update(t=e + ' =', fin=f'{e} = {x}', title='Times as many', ex=e, F=F, st=[f'Draw 1 part for [[{b}]].', f'Draw [[{a}]] parts of {b}.', f'Multiply: {a} × {b} = [[{x}]]'], sy=f'{a} times as many / means {a} parts of {b}.', w=(str(a + b), f'added {a} and {b}'), fix='Times means multiply.', key=('Ti', a, b),
                          C=[('Draw 1 part', f'1 part is {{b:{b}}}.', rect(10, 200 / a, 50, 40, LB, b, BL, min(20, 200 / a * .7))), ('Draw the other bar', f'{{o:{a}}} times as many. Draw {{o:{a} parts}} of {{b:{b}}}.', F[0]), ('Multiply', f'{{o:{a}}} × {{b:{b}}} = {{y:{x}}}. {{g:✓}}', F[1])], bad=f'{a} times as many is <b>not</b> {a} more.', say=f'“{a} times as many as {b} is {x}.”'); return s
    st = stories('Solve a word problem', TIMES, lambda t: story(t, '×', *two(), 'Color {b:how many times} and the {o:small amount}. Draw equal parts.', 'Times as many means equal parts, so we {y:multiply}.'))
    return [calc(T1, lambda s: s.K[1] in (3, 4) and s.K[2] < 9), check(T1, lambda s: s.K[1] in (3, 4)), st], [pick(T1), pick(lambda: story(TIMES[1], '×', *two()))]


def link(r, pick, calc, check, stories):
    from gg_big import Ten
    R = r.randrange; fam = lambda: (lambda n, k: Near(n, k, r.choice('fs')) if n != k else None)(R(2, 11), R(2, 6)); te = lambda: Ten(R(2, 7), R(2, 6), '×', r.choice('ab'))
    dv = lambda t: (lambda k, g: story(t, '÷', k * g * 10, k))(r.choice([2, 3, 4, 5]), R(2, 7))
    return [calc(fam, lambda s: s.K[1] < 6 and s.K[1] != s.K[2]), calc(te), calc(lambda: Miss(r.choice('xydw'), R(3, 11), R(2, 6)), lambda s: s.K[1] == 'x' and s.K[2] != s.K[3])], [pick(fam), pick(te)]


LESSONS = {'g2-multiplication-equal-groups': eqgroups, 'g2-multiply-by-3': tbl(3), 'g2-multiply-by-4': tbl(4), 'g2-multiply-by-8': tbl(8), 'g2-divide-by-3': tbl(3, True), 'g2-divide-by-4': tbl(4, True), 'g2-divide-by-8': tbl(8, True), 'g2-the-3-times-table': table(3), 'g2-the-4-times-table': table(4), 'g2-the-8-times-table': table(8), 'g2-the-2-4-and-8-times-tables': t248,
           'g2-doubling-and-halving': dblhalf, 'g2-sharing-and-grouping': sharing, 'g2-how-many-ways': ways, 'g2-reasoning-about-multiplication': reason, 'g2-scaling': scaling}
def lessons(): I_ = index(); return {s: lesson(s, I_[s], f) for s, f in LESSONS.items()}
