"""Mastery Practice: Grade 3 times tables, division facts, area, × and ÷ by 1 and 0. A class = one kind of problem; LIST says each lesson's kinds."""
from ga_kit import *
CUT = {3: (2, 1), 4: (2, 2), 6: (5, 1), 7: (5, 2), 8: (5, 3), 11: (10, 1), 12: (10, 2)}
s_ = lambda k: '' if k == 1 else 's'
SEVEN = {3: 'threes', 6: 'sixes', 7: 'sevens', 9: 'nines', 11: 'elevens', 12: 'twelves'}
def fact_tools(n, k): return [dict(k='array', rows=n, cols=k)] + [dict(k='multchart', hit=[n, k])] * (n < 13) + ([dict(k='countingstick', step=k, ask=[n])] if n < 11 and k < 13 else [dict(k='equalgroups', groups=n, each=k, total='?')] if n < 13 else [])
def div_tools(t, k, n): return [dict(k='sharemat', total=t, groups=k, mode='share', answer=n), dict(k='multchart', hit=[n, k]), dict(k='barmodel', mode='share', total=t, groups=k, each='?', answer=n)]


class Tf(G):
    """n × k: k is split in 2 easy parts (9 = 10 take away 1)"""
    def __init__(s, n, k): s.n, s.k = n, k; s.t = n * k; s.a = str(s.t); s.e = f'{n} × {k}'; s.p, s.q_ = (10, 1) if k == 9 else CUT[k]; s.title = f'Multiply by {k}'
    def key(s): return 'x', s.n, s.k
    def how(s):
        a, b = s.n * s.p, s.n * s.q_
        return [f'Use × 10: {s.n} × 10 = [[{a}]]', f'Take away 1 group: {a} {M} {s.n} = [[{s.t}]]', f'Write the answer: {s.e} = [[{s.t}]]'] if s.k == 9 else [f'Split the {s.k}: {s.p} and [[{s.q_}]]', f'Find the 2 parts: [[{a}]] and [[{b}]]', f'Add the parts: {a} + {b} = [[{s.t}]]']
    def say(s): return f'9 is 1 less than 10. / I find {s.n} × 10. / Then I take away {s.n}.' if s.k == 9 else f'{s.k} is {s.p} and {s.q_}. / I multiply by {s.p} and by {s.q_}. / Then I add.'
    def cv(s): return ([f'Make {s.n} rows of 10 counters.', 'Take 1 counter away from each row.', 'Count what is left.'], [f'Draw {s.n} rows of 10 dots.', 'Cross out the last dot in each row.', f'Subtract: {s.n * 10} {M} {s.n}.']) if s.k == 9 else ([f'Make {s.n} rows of {s.k} counters.', f'Use 1 color for {s.p} in each row and a new color for {s.q_}.', 'Count each color. Add.'], [f'Draw {s.n} rows of {s.k} dots.', f'Draw a line after {s.p} dots.', 'Find the 2 parts. Add.'])
    def tools(s): return fact_tools(s.n, s.k)
    def pic(s, y=28, H=92): return rows2(s.n, 9, 1, y, H, cross=True) if s.k == 9 else rows2(s.n, s.p, s.q_, y, H)
    def pic0(s): return s.pic(24, 74)
    def last(s): return f'{s.n * 10} {M} {s.n} = {s.t}' if s.k == 9 else f'{s.n * s.p} + {s.n * s.q_} = {s.t}'
    def figs(s): return s.pic(24, 98), s.pic(24, 74) + tx(110, 124, s.last(), 20)
    def cards(s):
        a, b = s.n * s.p, s.n * s.q_
        if s.k == 9: return [('Use × 10', f'{{b:{s.n} × 10}} = {{b:{a}}}. That is easy.', rows2(s.n, 10, 0, 34, 98)), ('Take away 1 group', f'9 is 1 less than 10. Take away {{r:1 group of {s.n}}}.', rows2(s.n, 9, 1, 34, 98, cross=True)), ('Write the answer', f'{{b:{a}}} {M} {{r:{s.n}}} = {{y:{s.t}}}. {{g:✓}}', eqs((f'{a} {M} {s.n} = {s.t}', '#111'), (f'{s.e} = {s.t}', '#111', 1), y=56, g=50))], f'Do not stop at {a}. That is {s.n} × 10.', f'“{s.n} times 10 is {a}. Take away {s.n}: {s.t}.”'
        return [(f'Split the {s.k}', f'{{b:{s.p}}} and {{o:{s.q_}}} make {s.k}.', rows2(s.n, s.p, s.q_, 34, 98)), ('Find the 2 parts', f'{{b:{s.n} × {s.p} = {a}}} and {{o:{s.n} × {s.q_} = {b}}}.', eqs((f'{s.n} × {s.p} = {a}', BL), (f'{s.n} × {s.q_} = {b}', OR), y=56, g=50)), ('Add the parts', f'{{b:{a}}} + {{o:{b}}} = {{y:{s.t}}}. {{g:✓}}', eqs((f'{a} + {b} = {s.t}', '#111'), (f'{s.e} = {s.t}', '#111', 1), y=56, g=50))], f'Do not stop at {a}. That is only {s.n} × {s.p}.', f'“{s.n} times {s.p} is {a}. {s.n} times {s.q_} is {b}. Together: {s.t}.”'
    fix = 'Find both parts.'
    def wrong(s): return str(s.n * s.p), 'did not take away the last group' if s.k == 9 else f'only found {s.n} × {s.p}'


class Dv(G):
    """n × k ÷ k: start from 2, 5 or 10 groups"""
    def __init__(s, n, k): s.n, s.k = n, k; s.t = n * k; s.a = str(n); s.e = f'{s.t} ÷ {k}'; s.b = 10 if n > 10 else 5 if n > 5 else 2; s.m = n - s.b; s.title = f'Divide by {k}'
    def key(s): return 'd', s.n, s.k
    def ok(s): return s.n > 2
    def how(s): b, k = s.b, s.k; return [f'Use a fact: {b} × {k} = [[{b * k}]]', f'Find what is left: {s.t} {M} {b * k} = [[{s.m * k}]]', f'Count the groups: {b} + [[{s.m}]] = [[{s.n}]]']
    def say(s): return f'I know {s.b} groups of {s.k}. / I see how many more groups / make {s.t}.'
    def cv(s): return ([f'Take {s.t} counters.', f'Make groups of {s.k}.', 'Count the groups.'], [f'Draw a number line from 0 to {s.t}.', f'Jump {s.b} groups of {s.k}.', f'Jump more groups of {s.k} to get to {s.t}.'])
    def tools(s): return div_tools(s.t, s.k, s.n)
    def nl(s, j, y=74): b, m = s.b, s.m; return oline([0, s.b * s.k, s.t], [f'{b} groups', f'{m} group{s_(m)}'][:j] if j else [], y) if j != 1 else oline([0, s.b * s.k, s.t], [f'{b} groups', None], y)
    def pic0(s): return oline([0, s.t], [], 54)
    def figs(s): return oline([0, s.t], ['? groups'], 74), s.nl(2, 60) + tx(110, 118, f'{s.b} + {s.m} = {s.n} groups', 20, BL)
    def cards(s):
        b, k, m = s.b, s.k, s.m
        return [('Use a fact', f'{{o:{b} groups}} of {k} make {{b:{b * k}}}.', s.nl(1, 82)), ('Find what is left', f'{s.t} {M} {{b:{b * k}}} = {{r:{m * k}}}. That is {{r:{m} more group{s_(m)}}}.', s.nl(2, 82)), ('Count the groups', f'{{o:{b}}} + {{r:{m}}} = {{y:{s.n}}}. So {s.e} = {{y:{s.n}}}. {{g:✓}}', eqs((f'{b} + {m} = {s.n}', '#111'), (f'{s.e} = {s.n}', '#111', 1), y=56, g=50))], f'Check with ×. {s.n} × {k} must make {s.t}.', f'“{b} groups make {b * k}. {m} more group{s_(m)} make{"s" if m == 1 else ""} {s.t}. That is {s.n} groups.”'
    fix = 'Count the groups again.'
    def wrong(s): return str(s.n + 1), 'counted 1 group too many'


class Mi(G):
    """a missing number in a fact: form = 0 ___ × k = t, 1 k × ___ = t, 2 ___ ÷ k = n, 3 t ÷ ___ = k"""
    title = 'Find the missing number'
    def __init__(s, n, k, f): s.n, s.k, s.f = n, k, f; s.t = n * k; s.a = str(s.t if f == 2 else n); s.F = [f'{{}} × {k} = {s.t}', f'{k} × {{}} = {s.t}', f'{{}} ÷ {k} = {n}', f'{s.t} ÷ {{}} = {k}'][f]; s.e = s.F.format('___')
    def key(s): return 'm', s.n, s.k
    def show(s): return s.F.format('{y:?}')
    def fill(s, v): return s.F.format(v)
    def text(s): return s.e
    def sq(s): return f'{s.n} × {s.k} = ?' if s.f == 2 else f'{s.t} ÷ {s.k} = ?'
    def how(s):
        n, k, t = s.n, s.k, s.t
        return [f'Find the whole: put [[{t}]] on top', f'Divide or multiply: {t} ÷ {k} = [[{n}]]', f'Check: {s.F.format(f"[[{n}]]")}'] if s.f != 2 else ['Find the whole: put [[?]] on top', f'Divide or multiply: {n} × {k} = [[{t}]]', f'Check: {t} ÷ {k} = [[{n}]]']
    def say(s): return 'The whole is missing, / so I multiply the 2 parts.' if s.f == 2 else 'I know the whole and 1 number, / so I divide.'
    def cv(s):
        if s.f == 2: return ([f'Make {s.n} groups of {s.k} counters.', 'Put them together.', 'Count the whole.'], ['Draw a triangle. The whole goes on top.', f'Write {s.n} and {s.k} under it.', 'Multiply to find the whole.'])
        return ([f'Take {s.t} counters.', f'Make groups of {s.k}.', 'Count the groups.'], ['Draw a triangle. The whole goes on top.', f'Write {s.t} on top and {s.k} under it.', 'Divide to find the missing number.'])
    def tools(s): n, k, t = s.n, s.k, s.t; return [dict(k='array', rows=n, cols=k), dict(k='equalgroups', groups=n, each=k, total=t)] + [dict(k='multchart', hit=[n, k])] * (n < 13 and k < 13)
    def T(s, q=True, y=30): return tri(s.t, s.n, s.k, (0 if s.f == 2 else 1) if q else None, y=y)
    def pic0(s): return f'<g transform="translate(22 0) scale(.8)">{s.T(y=28)}</g>'
    def figs(s): return s.T(), s.T(False)
    def cards(s):
        n, k, t = s.n, s.k, s.t; L = eqs((s.F.format('?'), '#111'), (s.fin(), '#111', 1), y=56, g=50)
        if s.f == 2: return [('Find the whole', f'In {s.F.format("?")}, the {{y:first number}} is the whole.', s.T()), ('Divide or multiply', f'The whole is missing, so multiply: {{b:{n}}} × {{o:{k}}} = {{y:{t}}}.', s.T(False)), ('Check', f'Put {{y:{t}}} in the blank. {{g:✓}}', L)], 'The whole is the biggest number here.', f'“The whole is missing, so I multiply. It is {t}.”'
        return [('Find the whole', f'{t} is the {{y:whole}}. It goes on top.', s.T()), ('Divide or multiply', f'We know the whole, so divide: {t} ÷ {{o:{k}}} = {{b:{n}}}. Is the whole missing? Multiply.', s.T(False)), ('Check', f'Put {{y:{n}}} in the blank. Is it true? {{g:✓}}', L)], f'Do not multiply {k} and {t}. {t} is the whole.' if s.f < 2 else f'Do not multiply {t} and {k}. {t} is the whole.', f'“The whole is {t}. {t} divided by {k} is {n}.”'


class Fam(G):
    q = 'm'; title = 'Write the 2 division facts'
    def __init__(s, n, k): s.n, s.k = n, k; s.t = n * k; s.x, s.y = f'{s.t} ÷ {k} = {n}', f'{s.t} ÷ {n} = {k}'; s.a = f'{s.x} and {s.y}'; s.e = f'{n} × {k} = {s.t}'
    def key(s): return 'f', s.n, s.k
    def ok(s): return s.n != s.k
    def show(s): return s.e
    def text(s): return f'{s.e}<br>Write the 2 division facts.'
    def sq(s): return f'{s.t} ÷ {s.k} = ?'
    def fin(s): return s.a
    def said(s): return f'{s.t} ÷ {s.k} = [{s.n}]. / {s.t} ÷ {s.n} = [{s.k}].'
    def how(s): return [f'Find the whole: [[{s.t}]]', f'Divide by {s.k}: {s.t} ÷ {s.k} = [[{s.n}]]', f'Divide by {s.n}: {s.t} ÷ {s.n} = [[{s.k}]]']
    def say(s): return f'The whole is {s.t}. / I divide it by each number.'
    def cv(s): return ([f'Make {s.n} rows of {s.k} counters.', f'Count the rows: {s.t} ÷ {s.k}.', f'Count the counters in 1 row: {s.t} ÷ {s.n}.'], ['Draw a triangle.', f'Write {s.t} on top. Write {s.n} and {s.k} under it.', 'Start with the top number. Divide by each other number.'])
    def tools(s): return [dict(k='factfamily', whole=s.t, parts=[s.n, s.k]), dict(k='multchart', hit=[s.n, s.k]), dict(k='array', rows=s.n, cols=s.k)]
    def pic0(s): return f'<g transform="translate(22 0) scale(.8)">{tri(s.t, s.n, s.k, y=28)}</g>'
    def figs(s): return tri(s.t, s.n, s.k), eqs((s.x, '#111'), (s.y, '#111'), y=52, g=48)
    def cards(s): return [('Find the whole', f'In {s.e}, the whole is {{y:{s.t}}}. It goes on top.', tri(s.t, s.n, s.k, y=34, W=YE)), (f'Divide by {s.k}', f'{{y:{s.t}}} ÷ {{o:{s.k}}} = {{b:{s.n}}}.', tri(s.t, s.n, s.k, y=34, s='') + arr(130, 54, 150, 78, OR)), (f'Divide by {s.n}', f'{{y:{s.t}}} ÷ {{b:{s.n}}} = {{o:{s.k}}}. {{g:✓}}', eqs((s.x, '#111'), (s.y, '#111', 1), y=56, g=50))], f'Start with the whole. Do not write {s.k} ÷ {s.t}.', f'“Same 3 numbers. {s.t} divided by {s.k} is {s.n}. {s.t} divided by {s.n} is {s.k}.”'


class Mul(G):
    q = True
    def __init__(s, t, k): s.t, s.k = t, k; s.yes = t % k == 0; s.lo = (t - 1) // k; s.L, s.H = s.lo * k, (s.lo + 1) * k; s.a = 'Yes' if s.yes else 'No'; s.e = f'Is {t} a multiple of {k}?'; s.title = f'Is it a multiple of {k}?'
    def ok(s): return s.lo > 1 and s.lo < 12
    def show(s): return s.e
    def text(s): return s.e
    def sq(s): return f'{s.t} ÷ {s.k} = ?'
    def fin(s): return f'Yes. {s.lo + 1} × {s.k} = {s.t}' if s.yes else f'No. {s.t} is between {s.L} and {s.H}'
    def ans(s): return s.end()
    def said(s): return f'{s.t} is [{"" if s.yes else "not "}a multiple of {s.k}].'
    def how(s): return [f'Count by {s.k}s: {s.k}, {2 * s.k}, [[{3 * s.k}]]', f'Go near {s.t}: [[{s.L}]] and [[{s.H}]]', f'Look for {s.t}: did we say it? [[{s.a}]]']
    def say(s): return f'I count by {s.k}s. / I look for {s.t}.'
    def cv(s): return ([f'Take {s.t} counters.', f'Make groups of {s.k}.', 'Are some counters left over?'], [f'Count by {s.k}s on a number line.', f'Stop near {s.t}.', f'Did you land on {s.t}?'])
    def tools(s): return [dict(k='hundred', multiples=s.k), dict(k='multchart', col=s.k)]
    def nl(s, m=True, y=74):
        L = [s.L - s.k, s.L, s.H]; o = oline(L, [f'+{s.k}'] * 2, y)
        if s.yes: return o if not m else oline(L, [f'+{s.k}'] * 2, y, q=(2,), C={2: GR})
        x = 110 + 84 * (s.t - s.L) / s.k; return o + (f'<path d="M{x:.1f} {y - 9}v18" stroke="{RE}" stroke-width="3"/>' + tx(round(x, 1), y + 50, s.t, 19, RE) + arr(x, y + 34, x, y + 12, RE) if m else '')
    def figs(s): return s.nl(False, 60), s.nl(True, 60)
    def pic0(s): return oline([s.L - s.k, '', ''], [f'+{s.k}'] * 2, 54)
    def cards(s): return [(f'Count by {s.k}s', f'Every number you say is a {{o:multiple of {s.k}}}.', oline([0, s.k, 2 * s.k, 3 * s.k], [f'+{s.k}'] * 3, 82)), (f'Go near {s.t}', f'{s.lo} × {s.k} = {{b:{s.L}}} and {s.lo + 1} × {s.k} = {{b:{s.H}}}.', eqs((f'{s.lo} × {s.k} = {s.L}', BL), (f'{s.lo + 1} × {s.k} = {s.H}', BL), y=56, g=50)), (f'Look for {s.t}', f'We jump over {{r:{s.t}}}. {{y:No}}, it is not a multiple of {s.k}. {{g:✓}}', s.nl(True, 62))], f'Do not look only at the last digit. Count by {s.k}s.', f'“{s.L}, {s.H}. I did not say {s.t}, so it is not a multiple of {s.k}.”'


class From3(G):
    """n × b from n × a: b is 2 or 3 times a"""
    q = 'm'
    def __init__(s, n, a, b): s.n, s.b0, s.b = n, a, b; s.m = b // a; s.f = n * a; s.t = n * b; s.a = str(s.t); s.e = f'{n} × {b}'; s.g = f'{n} × {a} = {s.f}'; s.title = f'Use the {a}s to find the {b}s'
    def key(s): return 'x', s.n, s.b
    def show(s): return f'{s.g}. Find {s.e}.'
    def text(s): return f'{s.g}<br>Find {s.e}.'
    def sum(s): return ' + '.join([str(s.f)] * s.m)
    def how(s): return [f'Start with the fact: {s.g}', f'Make {s.b}: it is [[{s.m}]] × {s.b0}', f'{"Double it" if s.m == 2 else "Add 3 times"}: {s.sum()} = [[{s.t}]]']
    def say(s): return f'{s.b} is {"double" if s.m == 2 else "3 times"} {s.b0}. / So the answer is {"double" if s.m == 2 else "3 times"} {s.f}.'
    def cv(s): return ([f'Make {s.n} rows of {s.b0} counters.', f'Make it {s.m} times.', 'Put them side by side. Count.'], [f'Draw a box for {s.g}.', f'Draw {s.m} boxes side by side.', 'Add the boxes.'])
    def tools(s): return [dict(k='areamodel', a=s.n, b=s.b, split=[[s.n], [s.b0] * s.m]), dict(k='multchart', hit=[s.n, s.b]), dict(k='array', rows=s.n, cols=s.b)]
    def box(s, k, y=48, h=50, q=False): w = 180 / s.m; return tx(18, y + h / 2 + 7, s.n, 20, '#111') + ''.join(rect(30 + i * w, w, y, h, [LB, LO, HH][i], s.f if not q or not i else '?', '#111', 22) + tx(round(30 + (i + .5) * w, 1), y - 8, s.b0, 19, [BL, OR, GR][i]) for i in range(k))
    def pic0(s): return s.box(s.m, 34, q=True)
    def figs(s): return s.box(1), s.box(s.m, 30) + tx(110, 112, f'{s.sum()} = {s.t}', 20)
    def cards(s): return [('Start with the fact', f'You know {{b:{s.g}}}.', s.box(1)), (f'Make {s.b}', f'{s.b} is {{r:{s.m} × {s.b0}}}. So make {{r:{s.m} boxes}}.', s.box(s.m)), ('Double it' if s.m == 2 else 'Add 3 times', f'{s.sum()} = {{y:{s.t}}}. So {s.e} = {{y:{s.t}}}. {{g:✓}}', eqs((f'{s.sum()} = {s.t}', '#111'), (f'{s.e} = {s.t}', '#111', 1), y=56, g=50))], f'Do not add {s.m if s.m == 2 else 3}. Find {s.m} times {s.f}.', f'“{s.b} is {s.m} times {s.b0}, so I need {s.m} times {s.f}. That is {s.t}.”'


class Join(G):
    def __init__(s, p, q, k): s.p, s.q_, s.k = p, q, k; s.n = p + q; s.t = s.n * k; s.a = str(s.t); s.e = f'{p} × {k} + {q} × {k}'; s.title = f'Put groups of {k} together'
    def key(s): return 'j', *sorted((s.p, s.q_))
    def how(s): return [f'See the groups: draw {s.p} and {s.q_}', f'Add the groups: {s.p} + {s.q_} = [[{s.n}]]', f'Multiply by {s.k}: {s.n} × {s.k} = [[{s.t}]]']
    def say(s): return f'{s.p} groups and {s.q_} group{s_(s.q_)} make {s.n} groups. / Every group has {s.k}.'
    def cv(s): return ([f'Make {s.p} groups of {s.k} counters.', f'Make {s.q_} more group{s_(s.q_)} of {s.k}.', 'Count all the groups.'], [f'Draw {s.p} blue rows of {s.k} dots.', f'Draw {s.q_} orange row{s_(s.q_)} of {s.k} dots.', 'Count all the rows.'])
    def tools(s): return [dict(k='expression', expr=s.e), dict(k='equalgroups', groups=s.n, each=s.k, total='?'), dict(k='barmodel', mode='partwhole', whole='?', parts=[s.p * s.k, s.q_ * s.k], answer=s.t)]
    def pic(s, y=8, H=96): z = min(17, (H - 6) / s.n); x = 74; return dotsq(s.p, s.k, x, y, z, B5) + dotsq(s.q_, s.k, x, y + s.p * z + 6, z, O5) + tx(x - 8, y + s.p * z / 2 + 6, f'{s.p}', 18, BL, 'end') + tx(x - 8, y + s.p * z + 12 + s.q_ * z / 2, f'{s.q_}', 18, OR, 'end') + tx(x + s.k * z + 14, y + s.n * z / 2 + 8, 'groups', 17, '#111', 'start')
    def pic0(s): return s.pic(6, 84)
    def figs(s): return s.pic(10, 108), s.pic(4, 88) + tx(110, 120, f'{s.n} × {s.k} = {s.t}', 21)
    def cards(s): return [('See the groups', f'{{b:{s.p} groups}} of {s.k} and {{o:{s.q_} group{s_(s.q_)}}} of {s.k}.', s.pic(16, 110)), ('Add the groups', f'{{b:{s.p}}} + {{o:{s.q_}}} = {{y:{s.n} groups}}.', eqs((f'{s.p} + {s.q_} = {s.n}', '#111'), (f'{s.n} groups', '#111', 1), y=56, g=50)), (f'Multiply by {s.k}', f'{{y:{s.n}}} × {s.k} = {{y:{s.t}}}. {{g:✓}}', eqs((f'{s.p * s.k} + {s.q_ * s.k} = {s.t}', '#111'), (f'{s.n} × {s.k} = {s.t}', '#111', 1), y=56, g=50))], f'Add the groups, not the {s.k}s. It is <b>not</b> {s.n} × {2 * s.k}.', f'“{s.p} groups and {s.q_} group{s_(s.q_)} make {s.n} groups of {s.k}. That is {s.t}.”'


# ------------------------------------------------------------------ × 1, × 0, ÷ 1, ÷ itself
class One(G):
    """n × z or z × n, z = 1 or 0"""
    def __init__(s, n, z, back=False): s.n, s.z, s.back = n, z, back; s.g, s.h = (z, n) if back else (n, z); s.t = n * z; s.a = str(s.t); s.e = f'{s.g} × {s.h}'; s.title = f'Multiply by {z}'
    def key(s): return 'o', s.n, s.z
    def show(s): return s.e
    def how(s): return [f'Make the groups: [[{s.g}]] group{s_(s.g)}', f'Look in the groups: [[{s.h}]] in each', f'Write the answer: {s.e} = [[{s.t}]]']
    def card1(s): return s.plates(22, 100) if s.n < 22 else eqs((f'{s.g} group{s_(s.g)}', BL), (f'{s.h} in each', OR), y=56)
    def say(s): return ('1 group stays the same.' if s.back else 'There is 1 in each group.') + f' / {s.n} times 1 is {s.n}.' if s.z else ('There are no groups.' if s.back else 'Every group is empty.') + ' / So the answer is 0.'
    def cv(s): p = f'Put {s.h} counter{s_(s.h)} on each plate.' if s.h else 'Put nothing on the plates.'; return ([f'Take {s.g} plate{s_(s.g)}.' if s.g else 'Take no plates.', p, 'Count all the counters.'], [f'Draw {s.g} circle{s_(s.g)}.' if s.g else 'Draw no circles.', f'Draw {s.h} dot{s_(s.h)} in each circle.' if s.h else 'Leave the circles empty.', 'Count all the dots.'])
    def tools(s):
        eg = [dict(k='equalgroups', groups=s.g, each=s.h, total='?')] if 0 < s.g < 13 else []
        return ([dict(k='array', rows=s.g, cols=s.h)] if s.z and s.n < 41 else []) + eg + [dict(k='column', op='×', a=str(s.n), b=str(s.z), mode='steps')]
    def plates(s, y=24, H=84, dots=True):
        g, h = s.g, s.h
        if not g: return tx(110, y + H / 2, 'no groups', 24, RE)
        if g == 1: w = 150; c = min(10, h); z = min(14, (w - 20) / c); r = -(-h // c); return f'<rect x="35" y="{y}" width="{w}" height="{H}" rx="26" fill="{LB}" stroke="#222" stroke-width="1.8"/>' + ''.join(dotsq(1, min(c, h - i * c), 110 - c * z / 2, y + H / 2 - r * z / 2 + i * z, z, B5) for i in range(r))
        c = min(g, 7 if g > 10 else 5); r = -(-g // c); s_z = min(200 / c, H / r); x0 = 110 - c * s_z / 2; return ''.join(f'<circle cx="{x0 + (i % c + .5) * s_z:.1f}" cy="{y + (i // c + .5) * s_z:.1f}" r="{s_z * .43:.1f}" fill="{LB if h else "#fff"}" stroke="#222" stroke-width="1.6"/>' + (f'<circle cx="{x0 + (i % c + .5) * s_z:.1f}" cy="{y + (i // c + .5) * s_z:.1f}" r="{s_z * .15:.1f}" fill="{B5}" stroke="#222"/>' if h else '') for i in range(g))
    def pic0(s): return s.plates(8, 84) if s.n < 22 else ''
    def figs(s): return (s.plates(12, 104), s.plates(4, 88) + tx(110, 122, s.fin(), 22)) if s.n < 22 else (eqs((f'{s.g} group{s_(s.g)}', BL), (f'{s.h} in each', OR), y=50), eqs((f'{s.g} group{s_(s.g)}, {s.h} in each', '#111'), (s.fin(), '#111', 1), y=50))
    def cards(s):
        g, h = s.g, s.h; c = [('Make the groups', f'{s.e} means {{b:{g} groups}} of {{o:{h}}}.', s.plates(22, 100)), ('Look in the groups', 'There is {o:1} in every group.' if s.z else '{o:Nothing} is in the groups.', eqs((f'{g} groups', BL), (f'{h} in each', OR), y=56, g=50)), ('Write the answer', f'{s.e} = {{y:{s.a}}}. ' + (f'The number stays the same. {{g:✓}}' if s.z else 'Any number times 0 is 0. {g:✓}'), eqs((s.fin(), '#111', 1), (f'{h} × {g} = {s.t}', '#111'), y=56, g=50))]
        return (c, f'Do not add. {s.e} is <b>not</b> {s.n + 1}.', f'“{g} groups of 1 make {s.t}. Times 1 stays the same.”') if s.z else (c, f'{s.e} is <b>not</b> {s.n}. Every group is empty.', f'“{g} groups of nothing is nothing. Times 0 is 0.”')
class OneMi(G):
    """37 × ___ = 0, 25 × ___ = 25, ___ × 14 = 14"""
    title = 'Is the missing number 0 or 1?'
    def __init__(s, n, z, back): s.n, s.z, s.bk = n, z, back; s.a = str(z); s.t = n * z; s.F = f'{{}} × {n} = {s.t}' if back else f'{n} × {{}} = {s.t}'; s.e = s.F.format('___')
    def key(s): return 'om', s.n, s.z
    def ok(s): return s.n % 10 and (s.z or not s.bk)   # the column tool cannot read ___ × 33
    def text(s): return s.e
    def show(s): return s.F.format('{y:?}')
    def fill(s, v): return s.F.format(v)
    def sq(s): return f'{s.n} × {s.z} = ?'
    def how(s): return [f'Look at the answer: it is [[{s.t}]]', f'Ask: 0 or 1? [[{s.z}]]', 'Write it: ' + s.fill(f'[[{s.z}]]')]
    def say(s): return f'The answer is {"still " + str(s.n) if s.z else "0"}. / So I multiply by {s.z}.'
    def cv(s): return ([f'Think of {s.n} plates.', f'The answer is {s.t} in all.', f'What is on each plate? {s.z}.'], [f'Write {s.show().replace("{y:?}", "?")}.', 'Look at the answer first.', 'Try 0. Try 1.'])
    def tools(s): return [dict(k='column', op='×', a=str(s.n), b=str(s.z), mode='steps')] * (not s.bk) + [dict(k='areamodel', a=s.n, b=s.z)] * s.z
    def figs(s): return eqs((s.F.format('?'), '#111'), y=74, z=32), eqs((s.F.format('?'), '#111'), (s.fin(), '#111', 1), y=50, g=52, z=28)
    def pic0(s): return ''
    def cards(s): return [('Look at the answer', f'The answer is {{y:{s.t}}}. The first number is {{b:{s.n}}}.', eqs((s.F.format('?'), '#111'), y=80, z=32)), ('Ask: 0 or 1?', '× {r:0} makes 0. × {g:1} stays the same.', eqs((f'{s.n} × 0 = 0', RE), (f'{s.n} × 1 = {s.n}', GR), y=56, g=50)), ('Write it', f'The answer is {"0" if not s.z else "the same"}, so write {{y:{s.z}}}. {{g:✓}}', eqs((s.fin(), '#111', 1), y=80, z=30))], 'Look at the answer first. You do not need to work it out.', f'“The answer is {s.t}, so I multiply by {s.z}.”'
class By1(G):
    """n ÷ 1 or n ÷ n"""
    def __init__(s, n, self_): s.n, s.self = n, self_; s.d = n if self_ else 1; s.r = 1 if self_ else n; s.a = str(s.r); s.e = f'{n} ÷ {s.d}'; s.title = 'Divide a number by itself' if self_ else 'Divide by 1'
    def key(s): return 'b1', s.n, s.d
    def how(s): return [f'See the whole: [[{s.n}]] in {s.d} group{s_(s.d)}', f'Share: [[{s.r}]] in ' + ('each group' if s.self else 'the 1 group'), f'Write and check: {s.e} = [[{s.r}]]']
    def say(s): return f'Every group gets 1. / A number divided by itself is 1.' if s.self else 'There is only 1 group. / It gets all of them.'
    def cv(s): return ([f'Take {s.n} counters.', f'Share them between {s.d} plate{s_(s.d)}.', 'Count the counters on 1 plate.'], [f'Draw {s.d} circle{s_(s.d)}.', f'Share {s.n} dots.', 'Count the dots in 1 circle.'])
    def tools(s): return [dict(k='sharemat', total=s.n, groups=s.d, mode='share', answer=s.r)] * (s.n < 21) + [dict(k='barmodel', mode='share', total=s.n, groups=s.d, each='?', answer=s.r)] * (s.d < 25) + [dict(k='column', op='÷', a=s.n, b=s.d, layout='short')]
    def g(s, y, H): return One(s.n, 1, not s.self).plates(y, H)
    def pic0(s): return ''
    def dots(s, y): z = 19; w = min(10, s.n) * z; return ''.join(dotsq(1, min(10, s.n - i * 10), 110 - w / 2, y + i * z, z, B5) for i in range(-(-s.n // 10)))
    def figs(s): return s.dots(46), s.g(4, 88) + tx(110, 122, s.fin(), 22)
    def cards(s):
        n = s.n
        return [('See the whole', f'We have {{b:{n}}}. We make {{o:{s.d} group{s_(s.d)}}}.', s.dots(62)), ('Share', f'Each group gets {{y:1}}.' if s.self else f'The 1 group gets {{y:all {n}}}.', s.g(24, 96)), ('Write and check', f'{s.e} = {{y:{s.a}}}. Check with ×. {{g:✓}}', eqs((s.fin(), '#111', 1), (f'{s.r} × {s.d} = {n}', GR), y=56, g=50))], (f'{s.e} is <b>not</b> 0. Every group gets 1.' if s.self else f'{s.e} is <b>not</b> 1. The 1 group gets all {n}.'), (f'“{n} shared by {n} is 1 each.”' if s.self else f'“{n} in 1 group is still {n}.”')
class By2(G):
    title = 'Divide 2 times'
    def __init__(s, t, d, first): s.t, s.d, s.first = t, d, first; s.r = t // d; s.x, s.y = (1, d) if first else (d, 1); s.m = t // s.x; s.a = str(s.r); s.e = f'{t} ÷ {s.x} ÷ {s.y}'
    def key(s): return 'b2', s.t, s.d
    def how(s): return [f'Start on the left: {s.t} ÷ {s.x}', f'Write what you get: [[{s.m}]]', f'Divide again: {s.m} ÷ {s.y} = [[{s.r}]]']
    def say(s): return 'I go from left to right. / Dividing by 1 changes nothing.'
    def cv(s): return ([f'Take {s.t} counters.', f'Share them between {s.x}.', f'Share 1 group between {s.y}.'], ['Go from left to right.', f'Write the answer to {s.t} ÷ {s.x}.', f'Divide that by {s.y}.'])
    def tools(s): return [dict(k='expression', expr=s.e), dict(k='barmodel', mode='share', total=s.t, groups=s.d, each='?', answer=s.r)]
    def fl(s, k, y=74, big=26):
        x = [28, 112, 192]; v = [s.t, s.m, s.r]; o = ''
        for i in range(3): t = v[i] if i <= k else '?'; o += f'<circle cx="{x[i]}" cy="{y}" r="25" fill="{[LB, LO, YE][i] if i <= k else "#fff"}" stroke="#222" stroke-width="1.8"/>' + tx(x[i], y + 8, t, 23)
        return o + ''.join(arr(x[i] + 27, y, x[i + 1] - 27, y) + tx((x[i] + x[i + 1]) / 2, y - 12, f'÷ {(s.x, s.y)[i]}', 17, RE) for i in range(2))
    def pic0(s): return s.fl(0, 54)
    def figs(s): return s.fl(0), s.fl(2)
    def cards(s): return [('Start on the left', f'Do {{b:{s.t} ÷ {s.x}}} first.', s.fl(0, 80)), ('Write what you get', f'{s.t} ÷ {s.x} = {{o:{s.m}}}.' + (' ÷ 1 changes nothing.' if s.first else ''), s.fl(1, 80)), ('Divide again', f'{{o:{s.m}}} ÷ {s.y} = {{y:{s.r}}}. {{g:✓}}', s.fl(2, 80))], 'Go from left to right. Do one division at a time.', f'“{s.t} divided by {s.x} is {s.m}. {s.m} divided by {s.y} is {s.r}.”'


# ------------------------------------------------------------------ area
class Ar(G):
    q = True
    def __init__(s, a, b, u, t): s.x, s.y, s.u, s.t_ = a, b, u, t; s.t = a * b; s.S = 'square ' + u; s.a = f'{s.t} {s.S}'; s.e = f'{a} × {b}'; s.title = 'Rows of squares' if u == 'units' else 'Multiply the side lengths'
    def key(s): return 'ar', *sorted((s.x, s.y))
    def words(s): return s.t_.format(a=s.x, b=s.y)
    def text(s): return s.words() + (' Find the area.')
    def show(s): return s.t_.format(a=f'{{o:{s.x}', b=f'{{b:{s.y}').replace(' rows', ' rows}').replace(' squares', ' squares}') + ' {y:Find the area.}' if s.u == 'units' else s.t_.format(a=f'{{o:{s.x}', b=f'{{b:{s.y}').replace(f' {s.u} ', f' {s.u}}} ') + ' {y:Find the area.}'
    def fin(s): return f'{s.e} = {s.a}'
    def sq(s): return f'{s.e} = ?'
    def said(s): return f'{s.e} = [{s.t}]. / The area is [{s.a}].'
    def how(s): return [f'Find the 2 numbers: ' + (f'[[{s.x}]] rows of [[{s.y}]]' if s.u == 'units' else f'[[{s.x} {s.u}]] and [[{s.y} {s.u}]]'), f'Multiply: {s.e} = [[{s.t}]]', f'Write the unit: [[{s.a}]]']
    def say(s): return 'The rows are equal, / so I multiply.' if s.u == 'units' else 'Area is the squares inside. / I multiply the 2 sides.'
    def cv(s): return ([f'Make {s.x} rows of {s.y} square tiles.', 'Leave no gaps.', 'Count the tiles.'], [f'Draw a rectangle. Label the sides {s.x} and {s.y}.', f'Draw {s.x} rows of {s.y} squares.', 'Multiply.'])
    def tools(s): return [dict(k='grid', cols=s.y, rows=s.x), dict(k='areamodel', a=s.x, b=s.y, units=True), dict(k='multchart', hit=[s.x, s.y])]
    def pic(s, y=30, H=84, empty=False): u = '' if s.u == 'units' else ' ' + s.u; o = cells(s.x, s.y, y, H, a=f'{s.x}{u}', b=f'{s.y}{u}', W=150); return o
    def pic0(s): return ''
    def figs(s): return s.pic(26, 98), s.pic(24, 76) + tx(110, 124, s.fin(), 17 if len(s.fin()) > 18 else 19)
    def cards(s): return [('Find the 2 numbers', (f'{{o:{s.x} rows}}. {{b:{s.y} squares}} in each row.' if s.u == 'units' else f'One side is {{o:{s.x} {s.u}}}. The other is {{b:{s.y} {s.u}}}.'), s.pic(34, 98)), ('Multiply', f'{{o:{s.x}}} rows of {{b:{s.y}}} is {{o:{s.x}}} × {{b:{s.y}}} = {{y:{s.t}}}.', eqs((s.e, '#111'), (f'= {s.t}', '#111', 1), y=56, g=50, z=30)), ('Write the unit', f'We count squares, so write {{y:{s.S}}}. {{g:✓}}', eqs((f'{s.t}', '#111'), (s.S, '#111', 1), y=56, g=50, z=28))], f'Do not add {s.x} + {s.y}. Area is all the squares inside.', f'“{s.x} rows of {s.y} is {s.t}. The area is {s.a}.”'
class ArM(G):
    q = True; title = 'Find the missing side'
    def __init__(s, a, b, u, t): s.x, s.y, s.u, s.t_ = a, b, u, t; s.t = a * b; s.a = f'{b} {u}'; s.e = f'{s.t} ÷ {a}'
    def key(s): return 'am', *sorted((s.x, s.y))
    def text(s): return s.t_.format(t=s.t, a=s.x, u=s.u)
    def show(s): i = s.t_.index('Find'); return s.t_[:i].format(t=f'{{b:{s.t}', a=f'{{o:{s.x}', u=s.u).replace(f'square {s.u}', f'square {s.u}}}').replace(f'{{o:{s.x} {s.u}', f'{{o:{s.x} {s.u}}}') + '{y:' + s.t_[i:] + '}'
    def fin(s): return f'{s.e} = {s.a}'
    def said(s): return f'{s.x} × [{s.y}] = {s.t}. / The side is [{s.a}].'
    def how(s): return [f'Draw and label: {s.x} × ? = [[{s.t}]]', f'Divide: {s.e} = [[{s.y}]]', f'Write the unit: [[{s.a}]]']
    def say(s): return 'I know the area and 1 side, / so I divide.'
    def cv(s): return ([f'Take {s.t} square tiles.', f'Make rows. Put {s.x} tiles in each row.', 'Count the rows.'], [f'Draw a rectangle. Write {s.t} inside.', f'Label one side {s.x}.', 'Divide to find the other side.'])
    def tools(s): return [dict(k='areamodel', a=s.x, b=s.y), dict(k='array', rows=s.y, cols=s.x), dict(k='multchart', hit=[s.y, s.x])]
    def pic(s, q=True, y=36, h=66): return rect(56, 130, y, h, LB, f'{s.t} square {s.u}', BL, 15) + tx(50, y + h / 2 + 6, f'{s.x} {s.u}', 17, OR, 'end') + (hl(104, y - 28, 34, 24) if q else hl(94, y - 28, 54, 24)) + tx(121, y - 9, '?' if q else s.a, 18)
    def pic0(s): return s.pic(True, 32, 60)
    def figs(s): return s.pic(), s.pic(False)
    def cards(s): return [('Draw and label', f'The area is {{b:{s.t}}}. One side is {{o:{s.x}}}. We want {{y:the other side}}.', s.pic(True, 44)), ('Divide', f'{{o:{s.x}}} × ? = {{b:{s.t}}}, so {{b:{s.t}}} ÷ {{o:{s.x}}} = {{y:{s.y}}}.', eqs((f'{s.x} × ? = {s.t}', '#111'), (f'{s.e} = {s.y}', '#111', 1), y=56, g=50)), ('Write the unit', f'A side is a length, so write {{y:{s.u}}}. {{g:✓}}', s.pic(False, 44))], f'A side is in {s.u}, <b>not</b> square {s.u}.', f'“{s.x} times what makes {s.t}? It is {s.y}, so the side is {s.a}.”'
ROWS = ['A rectangle has {a} rows of {b} squares.', 'A game board has {a} rows of {b} squares.', 'A window has {a} rows of {b} squares.', 'A tile floor has {a} rows of {b} squares.']
SIDES = [('A rug is {b} m long and {a} m wide.', 'm'), ('A card is {b} cm long and {a} cm wide.', 'cm'), ('A garden is {b} m long and {a} m wide.', 'm'), ('A sticker is {b} cm long and {a} cm wide.', 'cm'), ('A classroom is {b} m long and {a} m wide.', 'm'), ('A photo is {b} cm long and {a} cm wide.', 'cm'), ('A tent is {b} m long and {a} m wide.', 'm'), ('A stamp is {b} cm long and {a} cm wide.', 'cm')]
MISS = [(f'{x} has an area of {{t}} square {{u}}. One side is {{a}} {{u}}. Find the other side.', u) for x, u in (('A rectangle', 'cm'), ('A garden', 'm'), ('A card', 'cm'), ('A floor', 'm'), ('A photo', 'cm'), ('A room', 'm'), ('A sticker', 'cm'))]


def lesson(slug, info):
    m = Make(slug); R, r, pick = m.R, m.r, m.pick; big = lambda x: x.n
    tf = lambda k: lambda: Tf(R(3, 13), k); dv = lambda k: lambda: Dv(R(3, 13), k)
    def miss(k): f = m.cyc([0, 0, 2, 1, 3, 2, 0]); return m.three(lambda: Mi(R(3, 13), k, f()), lambda x: x.n != x.k)
    fam = lambda k: m.three(lambda: Fam(R(3, 13), k), order=big); mul = lambda k: m.three(lambda: Mul(R(3 * k, 11 * k) if r.random() < .55 else k * R(4, 12), k), c=lambda x: not x.yes and x.t < 60)
    ab = lambda k: (lambda n: (n, k) if r.random() < .5 else (k, n))(R(3, 11))
    def two(k): L = TWO[:]; r.shuffle(L); return m.words('Solve in 2 steps', L[:7], lambda t: Two(*ab(k), R(3, 13), t))
    xw = lambda k: lambda t: X(*ab(k), '×', t); sw = lambda k: lambda t: (lambda n: X(n * k, *([k] if r.random() < .5 else [n]), '÷', t))(R(3, 11)); gw = lambda k: lambda t: (lambda n: Gr(n * k, *([k] if r.random() < .5 else [n]), '÷', t))(R(3, 11))
    def mixw(k, name='Solve a word problem'):
        L = [(MUL[0], xw), (MUL[1], xw), (GROUP[0], gw), (MUL[2], xw), (SHARE[0], sw), (MUL[6], xw), (GROUP[1], gw)]; q = [pick(lambda: f(k)(t)) for t, f in L]; [setattr(x, 'mixed', True) for x in q]; return m.type(name, q[0].chart(name), lambda i: word(q[1 + i], 1 - i), lambda i: word(q[3 + i]))
    if slug == 'g3-the-3-6-and-9-times-tables':
        d3 = lambda b: m.three(lambda: From3(R(3, 13), 3, b), c=lambda x: 3 < x.n < 9, order=big); ty = [d3(6), d3(9), m.three(lambda: Dv(R(3, 11), r.choice([3, 6, 9])), c=lambda x: x.n > 5, name='Divide by 3, 6 or 9', order=lambda x: x.t)]
        ex = [prob(pick(lambda: From3(R(3, 11), 3, 9))), prob(pick(lambda: Dv(R(3, 11), r.choice([6, 9]))))]
    elif slug == 'g3-multiples-of-3':
        ty = [m.three(tf(3), c=lambda x: 5 < x.n < 10, order=big), m.three(lambda: Join(R(2, 8), R(1, 5), 3), lambda x: x.n < 11 and x.p != x.q_, lambda x: x.q_ > 1, order=big), mul(3)]; ex = [prob(pick(lambda: Join(R(3, 8), R(1, 5), 3), lambda x: x.n < 11 and x.p != x.q_)), prob(pick(lambda: Mul(R(13, 35), 3)))]
    elif 'area' in slug:
        q = lambda: (R(2, 8), R(3, 11)); L = [pick(lambda: Ar(*q(), 'units', ROWS[i % 4])) for i in range(7)]; S = [pick(lambda: (lambda a, b: Ar(min(a, b), max(a, b), u, t))(R(2, 10), R(4, 13)), lambda x: x.x < x.y and (x.y < 8 if 'tent' in t or 'rug' in t or 'stamp' in t or 'sticker' in t else True)) for t, u in SIDES]
        Q = [pick(lambda: ArM(R(3, 10), R(3, 11), u, t), lambda x: x.x != x.y) for t, u in MISS]; ty3 = lambda L: m.type(L[0].title, chA(L[0]), lambda i: prob(L[1 + i], 1 - i, True), lambda i: prob(L[3 + i]))
        ty = [ty3(L), ty3(S[:7]), ty3(Q)]; ex = [prob(pick(lambda: Ar(*q(), 'units', ROWS[0]))), prob(S[7])]
    elif 'by-1-and-0' in slug:
        f = lambda z: (lambda c: lambda: (lambda t: One(R(*t[:2]), z, t[2]))(c()))(m.cyc([(5, 11, 0), (3, 8, 0), (3, 13, 0), (3, 13, 0), (13, 30, 1), (30, 60, 0), (60, 100, 1)])); c = lambda x: not x.back and 4 < x.n < 11
        ty = [m.three(f(1), c=c, order=big), m.three(f(0), c=c, order=big), (lambda c: m.three(lambda: OneMi(R(12, 100), c(), r.random() < .4)))(m.cyc([1, 0, 1, 1, 0, 1, 0]))]; ex = [prob(pick(f(0))), prob(pick(f(1)))]
    elif 'by-1-and-itself' in slug:
        f = lambda z: (lambda c: lambda: By1(R(*c()), z))(m.cyc([(6, 11), (3, 10), (3, 10), (3, 13), (3, 13), (13, 21), (13, 21)])); c = lambda x: 5 < x.n < 11
        ty = [m.three(f(False), c=c, order=big), m.three(f(True), c=c, order=big), m.three(lambda: (lambda d, q: By2(d * q, d, r.random() < .6))(R(2, 11), R(2, 11)), lambda x: x.t > 11, c=lambda x: x.first, order=lambda x: x.t)]; ex = [prob(pick(f(True))), prob(pick(lambda: (lambda d, q: By2(d * q, d, True))(R(3, 10), R(3, 10))))]
    else:
        k = int(re.search(r'\d+', slug[2:])[0]); tt = 'times-table' in slug
        T = {(6, 1): lambda: [miss(6), fam(6), mul(6)], (7, 1): lambda: [m.three(tf(7), c=lambda x: 5 < x.n < 10, order=big), fam(7), two(7)], (9, 1): lambda: [m.three(tf(9), c=lambda x: 5 < x.n < 9, order=big), m.three(dv(9), c=lambda x: 5 < x.n < 9, order=big), two(9)], (11, 1): lambda: [m.three(tf(11), c=lambda x: 5 < x.n < 9, order=big), miss(11), two(11)], (12, 1): lambda: [m.three(tf(12), c=lambda x: 5 < x.n < 9, order=big), m.three(dv(12), c=lambda x: 5 < x.n < 9, order=big), mixw(12)],
             (6, 0): lambda: [m.three(tf(6), c=lambda x: 6 < x.n < 10, order=big), m.three(dv(6), c=lambda x: 6 < x.n < 10, order=big), mixw(6)], (7, 0): lambda: [m.three(tf(7), c=lambda x: 5 < x.n < 10, order=big), m.three(dv(7), c=lambda x: 5 < x.n < 10, order=big), mixw(7)], (9, 0): lambda: [m.words('Equal groups: multiply', MUL[:7], xw(9)), m.words('Equal groups: divide', [x for p in zip(GROUP, SHARE) for x in p][:7], lambda t: (gw if t in GROUP else sw)(9)(t)), miss(9)]}
        ty = T[k, int(tt)](); ex = [prob(pick(tf(k)) if (k, tt) not in ((6, True), (9, False)) else pick(tf(k))), prob(pick(dv(k)))]
    return m.out(ty, ex, info)


LIST = ['g3-6-times-table-and-division-facts', 'g3-7-times-table-and-division-facts', 'g3-9-times-table-and-division-facts', 'g3-11-times-table-and-division-facts', 'g3-12-times-table-and-division-facts', 'g3-multiply-and-divide-by-6', 'g3-multiply-and-divide-by-7', 'g3-multiply-and-divide-by-9', 'g3-the-3-6-and-9-times-tables', 'g3-multiples-of-3', 'g3-area-as-multiplication', 'g3-multiply-by-1-and-0', 'g3-divide-a-number-by-1-and-itself']
def lessons(): I = index(); return {s: lesson(s, I[s]) for s in LIST}
