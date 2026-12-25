"""Mastery Practice: number lines to 1,000, 10,000 and 1,000,000, halfway, and Roman numerals, Grades 3 and 4."""
from gc_base import *


def line(lo, hi, n=10, y=78, marks=(), ends=True, hop=None, q=()):
    """a number line with n parts; marks = [(part, label, color, lit)]; hop = (from part, to part, label)"""
    X = lambda k: round(26 + 168 * k / n, 1); z = 16 if len(c(hi)) < 7 else 13; w = lambda t: len(t) * z * .58 + 8
    o = f'<path d="M14 {y}H206" stroke="#222" stroke-width="2.2"/>' + ''.join(f'<path d="M{X(k)} {y - (9 if k in (0, n) else 6)}v{18 if k in (0, n) else 12}" stroke="#222" stroke-width="2"/>' for k in range(n + 1))
    if ends: o += tx(max(X(0), w(c(lo)) / 2), y + 30, c(lo), z) + tx(min(X(n), 220 - w(c(hi)) / 2), y + 30, c(hi), z)
    for k, t, k_, lit in marks:
        x = min(max(X(k), w(t) / 2 + 2), 218 - w(t) / 2); o += f'<circle cx="{X(k)}" cy="{y}" r="5.5" fill="{k_}"/>' + (hl(x - w(t) / 2, y - 34, w(t), 22) if lit else '') + tx(x, y - 17, t, z, k_)
    if hop: o += arc(X(hop[0]), X(hop[1]), y - 8, True, hop[2], OR)
    return o


class L_(K):
    def __init__(s, lo, hi, n=10): s.lo, s.hi, s.n = lo, hi, n; s.d = hi - lo; s.w = s.d // n
    def ok(s): return s.d % s.n == 0
    def cv(s): return (['Put a strip of paper on the table. This is the number line.', f'Write {c(s.lo)} and {c(s.hi)} at the ends.', f'Fold or mark {s.n} equal parts.'], ['Draw a number line.', f'Write {c(s.lo)} and {c(s.hi)} at the ends.', f'Draw {s.n} equal parts.'])
    def div(s): return [dict(k='barmodel', mode='share', total=s.d, groups=s.n, each='?', answer=s.w), dict(k='column', op='÷', a=s.d, b=s.n, layout='short') if s.n < 10 and s.d < 10 ** 6 else dict(k='pvslide', n=str(s.d), op='÷', by=10) if s.n == 10 else nl(s.lo, s.hi, s.w, labels='ends', jumps=[[s.lo, s.lo + s.w, '+' + c(s.w)]])]


class Part(L_):
    title = 'Find the value of each part'; fix = 'Subtract, then divide.'
    def __init__(s, lo, hi, n=10): L_.__init__(s, lo, hi, n); s.a = c(s.w); s.e = f'{c(lo)} to {c(hi)}, {n} equal parts'
    def text(s): return f'A number line goes from {c(s.lo)} to {c(s.hi)}. It has {s.n} equal parts. Find the size of one part.'
    def fill(s, v): return f'{s.n} equal parts from {c(s.lo)} to {c(s.hi)} are {v} each'
    def fin(s): return f'{c(s.d)} ÷ {s.n} = {s.a}'
    def right_(s): return s.fin()
    def sq(s): return f'{s.d} ÷ {s.n} = ?'
    def how(s): return [f'Find how long it is: {c(s.hi)} {M} {c(s.lo)} = [[{c(s.d)}]]', f'Count the parts: [[{s.n}]]', f'Divide: {c(s.d)} ÷ {s.n} = [[{s.a}]]']
    def say(s): return 'I find how long the line is. / I divide by the number of parts.'
    def tools(s): return s.div()
    def figs(s): return line(s.lo, s.hi, s.n), line(s.lo, s.hi, s.n, hop=(0, 1, s.a))
    def cards(s): return [('Find how long it is', f'{{b:{c(s.hi)}}} {M} {{b:{c(s.lo)}}} = {{y:{c(s.d)}}}.', line(s.lo, s.hi, s.n, 84).replace('fill="#111"', f'fill="{BL}"') + top(26, 194, 66, c(s.d), 18, q=True)), ('Count the parts', f'Count the {{o:spaces}}, not the lines: {{o:{s.n}}}.', line(s.lo, s.hi, s.n, 74) + ''.join(tx(26 + 168 * (i + .5) / s.n, 56, i + 1, 12 if s.n > 5 else 16, OR) for i in range(s.n))), ('Divide', f'{c(s.d)} ÷ {{o:{s.n}}} = {{y:{s.a}}}. {{g:✓}}', line(s.lo, s.hi, s.n, 84, hop=(0, 1, s.a)))], 'Count the spaces, not the lines.', f'“{c(s.d)} in {s.n} equal parts is {s.a} each.”'
    def wrong(s): return c(s.w * 10) if s.w < s.d // 2 else c(s.w // 10), 'did not divide by the number of parts'


class At(L_):
    title = 'Find a number on the line'; fix = 'Find the value of each part first.'
    def __init__(s, lo, hi, k, n=10): L_.__init__(s, lo, hi, n); s.k = k; s.r = lo + k * s.w; s.a = c(s.r); s.e = f'{c(lo)} to {c(hi)}, part {k}'
    def key(s): return s.lo, s.hi, s.k
    def ok(s): return L_.ok(s) and 1 < s.k < s.n and s.k * 2 != s.n
    def text(s): return f'A number line goes from {c(s.lo)} to {c(s.hi)} in {s.n} equal parts. What number is {s.k} parts after {c(s.lo)}?'
    def show(s): return f'{c(s.lo)} to {c(s.hi)} in {s.n} equal parts. What number is {s.k} parts after {c(s.lo)}?'
    def fin(s): return f'{c(s.lo)} + {c(s.k * s.w)} = {s.a}' if s.lo else f'{s.k} × {c(s.w)} = {s.a}'
    def sq(s): return f'{s.lo} + {s.k * s.w} = ?' if s.lo else f'{s.k} × {s.w} = ?'
    def how(s): return [f'Find 1 part: {c(s.d)} ÷ {s.n} = [[{c(s.w)}]]', f'Count {s.k} parts: [[{c(s.k * s.w)}]]', f'Read the number: [[{s.a}]]']
    def say(s): return f'Each part is {c(s.w)}. / I count {s.k} parts from {c(s.lo)}.'
    def tools(s): return [nl(s.lo, s.hi, s.w, labels='ends', jumps=[[s.lo, s.r, '+' + c(s.k * s.w)]]), *(arith('+', s.lo, s.k * s.w) if s.lo else [dict(k='barmodel', mode='equal', groups=s.k, each=s.w, total='?', answer=s.r), dict(k='pvslide', n=str(s.k), op='×', by=s.w) if str(s.w).strip('0') == '1' else col('×', s.w, s.k)])]
    def figs(s): return line(s.lo, s.hi, s.n, marks=[(s.k, '?', BL, 1)]), line(s.lo, s.hi, s.n, marks=[(s.k, s.a, BL, 1)])
    def cards(s): return [('Find 1 part', f'The line is {c(s.d)} long. {c(s.d)} ÷ {{o:{s.n}}} = {{o:{c(s.w)}}}.', line(s.lo, s.hi, s.n, 84, hop=(0, 1, c(s.w)))), (f'Count {s.k} parts', f'{s.k} parts of {{o:{c(s.w)}}} is {{o:{c(s.k * s.w)}}}.', line(s.lo, s.hi, s.n, 84, hop=(0, s.k, '+' + c(s.k * s.w)))), ('Read the number', f'{c(s.lo)} + {{o:{c(s.k * s.w)}}} = {{y:{s.a}}}. {{g:✓}}', line(s.lo, s.hi, s.n, 84, marks=[(s.k, s.a, BL, 1)]))], f'It is <b>not</b> {c(s.lo + s.k)}. Each part is {c(s.w)}, not 1.', f'“{s.k} parts of {c(s.w)}. The number is {s.a}.”'


class Mid(L_):
    title = 'Find the number halfway'; fix = 'Add half to the start.'
    def __init__(s, lo, hi): L_.__init__(s, lo, hi, 2); s.r = (lo + hi) // 2; s.h = s.d // 2; s.a = c(s.r); s.e = f'{c(lo)} and {c(hi)}'
    def text(s): return f'What number is halfway between {s.e}?'
    def show(s): return f'halfway between {s.e}'
    def fin(s): return f'{c(s.lo)} + {c(s.h)} = {s.a}'
    def fill(s, v): return f'halfway between {s.e} is {v}'
    def right_(s): return s.fin()
    def sq(s): return f'{s.lo} + {s.h} = ?' if s.lo else f'{s.d} ÷ 2 = ?'
    def how(s): return [f'Find how far apart: {c(s.hi)} {M} {c(s.lo)} = [[{c(s.d)}]]', f'Find half: half of {c(s.d)} is [[{c(s.h)}]]', f'Add to the start: {c(s.lo)} + {c(s.h)} = [[{s.a}]]']
    def say(s): return 'Halfway is in the middle. / I find half and add it to the start.'
    def tools(s): return [nl(s.lo, s.hi, s.h if s.d < 11 * s.h else s.h, labels='ends', jumps=[[s.lo, s.r, '+' + c(s.h)]])] + (arith('+', s.lo, s.h) if s.lo else [dict(k='barmodel', mode='share', total=s.d, groups=2, each='?', answer=s.r), dict(k='column', op='÷', a=s.d, b=2, layout='short')][:1 if s.d >= 10 ** 6 else 2])
    def figs(s): return line(s.lo, s.hi, 2, marks=[(1, '?', BL, 1)]), line(s.lo, s.hi, 2, marks=[(1, s.a, BL, 1)])
    def cards(s): return [('Find how far apart', f'From {{b:{c(s.lo)}}} to {{b:{c(s.hi)}}} is {{y:{c(s.d)}}}.', line(s.lo, s.hi, 2, 84) + top(26, 194, 66, c(s.d), 18, q=True)), ('Find half', f'Half of {c(s.d)} is {{o:{c(s.h)}}}.', line(s.lo, s.hi, 2, 84, hop=(0, 1, c(s.h))) + arc(110, 194, 76, True, c(s.h), OR)), ('Add to the start', f'{c(s.lo)} + {{o:{c(s.h)}}} = {{y:{s.a}}}. {{g:✓}}', line(s.lo, s.hi, 2, 84, marks=[(1, s.a, BL, 1)]))], f'Do not stop at {c(s.h)}. Add it to {c(s.lo)}.' if s.lo else 'Halfway must be the same distance from both ends.', f'“Half of {c(s.d)} is {c(s.h)}. Halfway is {s.a}.”'
    def wrong(s): return c(s.lo + s.d // 10), 'did not find half'


class End(L_):
    title = 'Find the end of the line'; fix = 'Double the first half.'
    def __init__(s, lo, h): L_.__init__(s, lo, lo + 2 * h, 2); s.h = h; s.m = lo + h; s.a = c(s.hi); s.e = f'{c(lo)} to halfway {c(s.m)}'
    def text(s): return f'A number line starts at {c(s.lo)}. The number halfway is {c(s.m)}. What number is at the end?'
    def show(s): return f'The line starts at {c(s.lo)}. Halfway is {c(s.m)}.'
    def fin(s): return f'{c(s.m)} + {c(s.h)} = {s.a}'
    def sq(s): return f'{s.m} + {s.h} = ?'
    def how(s): return [f'Find the first half: {c(s.m)} {M} {c(s.lo)} = [[{c(s.h)}]]', f'Copy it: the second half is [[{c(s.h)}]]', f'Add: {c(s.m)} + {c(s.h)} = [[{s.a}]]']
    def say(s): return 'The 2 halves are the same. / I add the same number again.'
    def tools(s): return [nl(s.lo, s.hi, s.h, labels='ends', jumps=[[s.m, s.hi, '+' + c(s.h)]]), *arith('+', s.m, s.h)]
    def ln(s, q): return line(s.lo, s.hi, 2, marks=[(1, c(s.m), BL, 0)], ends=False) + tx(26, 108, c(s.lo), 16) + hl(154, 91, 62, 24) + tx(185, 108, '?' if q else s.a, 16)
    def figs(s): return s.ln(1), s.ln(0)
    def cards(s): return [('Find the first half', f'From {c(s.lo)} to {{b:{c(s.m)}}} is {{o:{c(s.h)}}}.', line(s.lo, s.hi, 2, 78, ends=False, hop=(0, 1, c(s.h))) + tx(26, 108, c(s.lo), 16) + tx(110, 108, c(s.m), 16, BL)), ('Copy it', f'The second half is {{o:{c(s.h)}}} too.', line(s.lo, s.hi, 2, 78, ends=False, hop=(0, 1, c(s.h))) + arc(110, 194, 70, True, c(s.h), OR) + tx(26, 108, c(s.lo), 16) + tx(110, 108, c(s.m), 16, BL)), ('Add', f'{{b:{c(s.m)}}} + {{o:{c(s.h)}}} = {{y:{s.a}}}. {{g:✓}}', s.ln(0))], 'Halfway is not the end. The line goes on for the same length.', f'“Half is {c(s.h)}. The end is {s.a}.”'


class Near(L_):
    title = 'Find the closer end'
    def __init__(s, x, lo, hi): L_.__init__(s, lo, hi, 2); s.x = x; s.m = (lo + hi) // 2; s.r = lo if x < s.m else hi; s.a = c(s.r); s.e = f'{c(x)}: {c(lo)} or {c(hi)}'
    def ok(s): return abs(s.x - s.m) * 12 > s.d and s.x != s.lo
    def text(s): return f'Is {c(s.x)} closer to {c(s.lo)} or {c(s.hi)}?'
    def show(s): return f'{c(s.x)} on a line from {c(s.lo)} to {c(s.hi)}'
    def fin(s): return f'{c(s.x)} is closer to {s.a}'
    def sq(s): return s.text()
    def how(s): return [f'Find halfway from {c(s.lo)} to {c(s.hi)}: [[{c(s.m)}]]', f'Put the number on the line: [[{"before" if s.x < s.m else "after"}]] halfway', f'Choose the end: [[{s.a}]]']
    def say(s): return f'Halfway is {c(s.m)}. / {c(s.x)} is {"before" if s.x < s.m else "after"} halfway.'
    def tools(s): return [nl(s.lo, s.hi, s.d // 10, labels='ends', marks=[s.x]), dict(k='rounding', n=s.x, to=s.d)]
    def ln(s, w): k = (s.x - s.lo) / s.d * 2; return line(s.lo, s.hi, 2, 84, marks=[(k, c(s.x), BL, 0)] if w else []) + f'<path d="M110 {30 if w else 50}v{24 if w else 16}" stroke="#777" stroke-dasharray="3 3"/>' + tx(110, 24 if w else 44, c(s.m), 14, '#555')
    def figs(s): return s.ln(0), s.ln(1)
    def cards(s): B = s.x < s.m; return [('Find halfway', f'Halfway between {c(s.lo)} and {c(s.hi)} is {{y:{c(s.m)}}}.', s.ln(0)), ('Put the number on the line', f'{{b:{c(s.x)}}} is {"less" if B else "more"} than {c(s.m)}. It is {{y:{"before" if B else "after"} halfway}}.', s.ln(1)), ('Choose the end', f'{{b:{c(s.x)}}} is closer to {{y:{s.a}}}. {{g:✓}}', s.ln(1) + (lambda z, w: f'<rect x="{1 if B else 219 - w:.1f}" y="97" width="{w:.1f}" height="24" rx="6" fill="none" stroke="{OR}" stroke-width="2.6"/>')(16, len(s.a) * (9.6 if len(c(s.hi)) < 7 else 8) + 8))], 'Do not guess. Find halfway first.', f'“{c(s.x)} is {"before" if B else "after"} halfway. It is closer to {s.a}.”'


class Seq(K):
    """write the next 2 numbers"""
    fix = 'Use the same jump every time.'
    def __init__(s, a, st, up, n=3): s.st = st; s.up = up; k = st if up else -st; s.t = [a + k * i for i in range(n + 2)]; s.n = n; s.S = '+' if up else M; s.a = f'{c(s.t[-2])}, {c(s.t[-1])}'; s.e = ', '.join(c(x) for x in s.t[:n]); s.title = f'Count {"on" if up else "back"} by {c(st)}s'; s.kind = 'seq'
    def text(s): return f'Write the next 2 numbers: {s.e}'
    def show(s): return s.e + ', ?, ?'
    def fill(s, v): return f'the next 2 numbers are {v}'
    def fin(s): return f'The next 2 numbers are {s.a}'
    def right_(s): return s.fin()
    def sq(s): return f'{c(s.t[-3])} {s.S} {c(s.st)} = ?'
    def sa(s): return c(s.t[-2])
    def how(s): return [f'Find the rule: [[{"add" if s.up else "subtract"} {c(s.st)}]]', f'Use the rule: {c(s.t[-3])} {s.S} {c(s.st)} = [[{c(s.t[-2])}]]', f'Use it again: {c(s.t[-2])} {s.S} {c(s.st)} = [[{c(s.t[-1])}]]']
    def say(s): return f'I count {"on" if s.up else "back"} by {c(s.st)}s.'
    def cv(s): return (['Write the numbers on cards.', 'Put them in a row.', f'Say the next number: {"add" if s.up else "take away"} {c(s.st)}.'], ['Draw a number line.', f'Jump {c(s.st)} each time.', 'Write where you land.'])
    def tools(s): lo, hi = min(s.t), max(s.t); return [nl(lo, hi, s.st, jumps=[[s.t[i], s.t[i + 1], s.S + c(s.st)] for i in range(s.n - 1, s.n + 1)]), nl(lo, hi, s.st, labels='ends', jumps=[[s.t[i], s.t[i + 1], s.S + c(s.st)] for i in range(s.n + 1)])] + ([pv(s.t[-3])] if min(s.t) > 0 else [])
    def trk(s, k, y=56):
        N = len(s.t); w = 214 / N; o = ''; z = min(17, w / (max(len(c(x)) for x in s.t) + .8) / .56)
        for i, x in enumerate(s.t):
            o += rect(3 + i * w, w, y, 40, '#fff' if i < s.n else YE, c(x) if i < k else '', '#111' if i < s.n else RE, round(z, 1))
            if i and i < k: o += f'<path d="M{3 + w * (i - .5):.1f} {y - 3} Q{3 + w * i:.1f} {y - 24} {3 + w * (i + .5):.1f} {y - 3}" fill="none" stroke="{OR}" stroke-width="2.2"/>'
        return o + tx(110, y + 66, f'{s.S} {c(s.st)} each time', 17, OR)
    def figs(s): return s.trk(s.n), s.trk(9)
    def cards(s): a, b = s.t[0], s.t[1]; return [('Find the rule', f'From {{b:{c(a)}}} to {{b:{c(b)}}}: {{o:{s.S} {c(s.st)}}}.', s.trk(s.n)), ('Use the rule', f'{c(s.t[-3])} {s.S} {{o:{c(s.st)}}} = {{r:{c(s.t[-2])}}}.', s.trk(s.n + 1)), ('Use it again', f'{c(s.t[-2])} {s.S} {{o:{c(s.st)}}} = {{r:{c(s.t[-1])}}}. {{g:✓}}', s.trk(9))], ('Look at the first 2 numbers. The numbers can go up or down.'), f'“{"Add" if s.up else "Take away"} {c(s.st)} each time.”'


# ------------------------------------------------------------------ Roman numerals
RV = [(1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')]
def rom(n):
    o = ''
    for v, t in RV:
        while n >= v: o += t; n -= v
    return o
def grp(n): return [(d * 10 ** e, rom(d * 10 ** e)) for e, d in digs(n) if d]
RC = [BL, OR, RE]
class RN(K):
    title = 'Read a Roman numeral'; fix = 'Read one part at a time.'
    def __init__(s, n): s.n = n; s.g = grp(n); s.R = rom(n); s.a = c(n); s.e = s.R
    def key(s): return s.n
    def ok(s): return len(s.g) > 1 and len(s.R) < 10
    def text(s): return f'What number is {s.R}?'
    def fill(s, v): return f'{s.R} = {v}'
    def sq(s): return f'{s.R} = ?'
    def how(s): return ['Split into parts: ' + ', '.join(r for _, r in s.g[:-1]) + f' and [[{s.g[-1][1]}]]', 'Read each part: ' + ' and '.join(f'[[{v}]]' for v, _ in s.g), 'Add the parts: ' + ' + '.join(str(v) for v, _ in s.g) + f' = [[{s.n}]]']
    def say(s): return 'I split it into parts. / I read each part and add.'
    def cv(s): return ([f'Make {s.R} with letter cards.', 'Move the cards into parts.', 'Say the value of each part and add.'], [f'Write {s.R}.', 'Draw a box around each part.', 'Write the value under each part.'])
    def tools(s): return [dict(k='roman', n=s.n, mode='read', max=100 if s.n <= 100 else 1000), pw(s.n, [v for v, _ in s.g], s.n), pv(s.n)]
    def bx(s, a=1, b=1, y=34, vals=None):
        W = [max(len(r) * 17, len(str(v)) * 13) + 18 for v, r in s.g]; k = min(1, 208 / (sum(W) + 6 * (len(W) - 1))); X = 110 - (sum(W) + 6 * (len(W) - 1)) * k / 2; o = ''
        for i, ((v, r), w) in enumerate(zip(s.g, W)):
            w *= k; o += f'<rect x="{X:.1f}" y="{y}" width="{w:.1f}" height="40" rx="7" fill="{(LB, LO, OO)[i]}" stroke="#222" stroke-width="1.6"/>' + (tx(round(X + w / 2, 1), y + 30, r, round(25 * k, 1), RC[i]) if a else '') + (tx(round(X + w / 2, 1), y + 62, v, round(20 * k, 1), RC[i]) if b else ''); X += w + 6 * k
        return o
    def figs(s): return tx(110, 80, s.R, min(38, 200 / len(s.R) / .7)), s.bx() + tx(110, 128, s.fin(), 21)
    def sm(s): return next(((v, r) for v, r in s.g if str(v)[0] in '49'), None)
    def cards(s):
        q = s.sm(); a, b = q[1] if q else (0, 0); D = dict((t, v) for v, t in RV)
        return [('Split into parts', 'Find the ' + ' and '.join(['hundreds', 'tens', 'ones'][3 - len(s.g):] if len(s.g) == 3 else ['tens', 'ones'] if s.n < 100 else ['parts']) + '.', s.bx(1, 0, 46)), ('Read each part', (f'A {{r:small}} letter first means take away: {{y:{q[1]}}} = {D[b]} {M} {D[a]} = {{y:{q[0]}}}.' if q else 'Add the letters in each part.'), s.bx(1, 1, 40)), ('Add the parts', ' + '.join(f'{{{"bor"[i]}:{v}}}' for i, (v, _) in enumerate(s.g)) + f' = {{y:{s.n}}}. {{g:✓}}', big(s.fin(), 82, 30, lit=True))], f'{q[1]} is <b>not</b> {D[a] + D[b]}. The small letter is first, so take it away.' if q else 'Add the letters in a part when the big letter is first.', '“' + ', '.join(f'{r} is {v}' for v, r in s.g) + f'. {s.R} is {s.n}.”'
    def wrong(s):
        q = s.sm(); D = dict((t, v) for v, t in RV)
        return (c(s.n - q[0] + D[q[1][0]] + D[q[1][1]]), f'did not take away in {q[1]}') if q else next(((c(s.n + d), f'read {x} as {y}, not {z}') for x, d, y, z in (('D', -400, 100, 500), ('L', 50, 100, 50), ('V', 5, 10, 5)) if x in s.R), (c(s.n + 1), 'counted one letter two times'))
class NR(RN):
    title = 'Write a Roman numeral'; fix = 'Write one part at a time.'
    def __init__(s, n): RN.__init__(s, n); s.a = s.R; s.e = str(n)
    def text(s): return f'Write {s.n} in Roman numerals.'
    def show(s): return str(s.n)
    def fill(s, v): return f'{s.n} = {v}'
    def sq(s): return f'{s.n} = ?'
    def how(s): return ['Split by place: ' + ' + '.join(f'[[{v}]]' for v, _ in s.g), 'Write each part: ' + ' and '.join(f'[[{r}]]' for _, r in s.g), f'Join the parts: [[{s.R}]]']
    def say(s): return 'I split the number by place. / I write each part, biggest first.'
    def cv(s): return ([f'Put letter cards on the table.', f'Split {s.n}: ' + ' and '.join(str(v) for v, _ in s.g) + '.', 'Make each part with cards, biggest first.'], [f'Write {s.n}. Split it by place.', 'Write the letters for each part.', 'Join the parts.'])
    def tools(s): return [dict(k='roman', n=s.n, mode='build', max=100 if s.n <= 100 else 1000), pw(s.n, [v for v, _ in s.g], s.n), pv(s.n)]
    def figs(s): return big(str(s.n), 80, 40), s.bx() + tx(110, 128, s.fin(), 21)
    def cards(s):
        q = s.sm(); D = dict((t, v) for v, t in RV)
        return [('Split by place', f'{s.n} = ' + ' + '.join(f'{{{"bor"[i]}:{v}}}' for i, (v, _) in enumerate(s.g)) + '.', s.bx(0, 1, 40)), ('Write each part', (f'{{y:{q[0]}}} is {D[q[1][0]]} less than {D[q[1][1]]}, so write {{y:{q[1]}}}.' if q else 'Write the big letter first. Then add small ones.'), s.bx(1, 1, 40)), ('Join the parts', f'Biggest part first: {{y:{s.R}}}. {{g:✓}}', big(s.R, 84, 36, lit=True))], (lambda x: f'{q[0]} is <b>not</b> {x}. Do not use the same letter 4 times.')(q[1][0] * 4 if str(q[0])[0] == '4' else dict((9, 'VIIII') for _ in '1').get(q[0], 'LXXXX' if q[0] == 90 else 'DCCCC')) if q else 'Write the biggest part first.', '“' + ', '.join(f'{v} is {r}' for v, r in s.g) + '.”'
    def wrong(s):
        q = s.sm()
        if q: bad = {4: 'IIII', 9: 'VIIII', 40: 'XXXX', 90: 'LXXXX', 400: 'CCCC', 900: 'DCCCC'}[q[0]]; return s.R.replace(q[1], bad, 1), 'wrote the same letter 4 times'
        return ''.join(r for _, r in s.g[::-1]), 'did not write the biggest part first'


def lesson(slug):
    m = Mk(slug); r, R = m.r, m.R
    if 'roman' in slug:
        g4 = '1000' in slug; num = lambda h: lambda: (R(101, 1000) if h else R(21, 100)) if g4 else (R(41, 100) if h else R(12, 41)); q = lambda C, h, k=None: lambda: C(num(h)())
        nine = lambda s: s.sm() and len(s.R) < 8 and s.R.count('I') + s.R.count('X') < 6
        L = lambda C: [q(C, 0), q(C, 0), q(C, 0), q(C, 1), q(C, 1), q(C, 1)]
        ch = lambda s: nine(s) and (len(s.g) == (3 if g4 else 2)) and str(s.sm()[0])[0] == '4'
        both = [q(NR, 0), q(RN, 0), q(NR, 1), q(RN, 1), q(NR, 1), q(RN, 1)]; m.oks = [False, True] + r.sample([False, True, True, False], 4)
        t = m.rt([q(NR, 1)] + both[1:], lambda s: ch(s) and len(s.wrong()[0]) < 8, lambda s: len(s.wrong()[0]) < 10)
        for p in t['finish'] + t['own']:      # a wrong reading: the part-whole model has no Show me
            if p['tools'][0]['mode'] == 'read' and p['ans'][:2] == 'No': p['tools'] = [z for z in p['tools'] if z['k'] != 'partwhole']
        return m.out([m.three([q(RN, 1)] + L(RN)[1:], ch), m.three([q(NR, 1)] + L(NR)[1:], ch), t], [prob(m.pick(q(RN, 1))), prob(m.pick(q(NR, 1)))])
    if 'estimate' in slug:
        md = lambda big_: lambda: Mid(0, r.choice([1000, 2000, 4000, 6000, 8000, 10000])) if not big_ else (lambda a: Mid(a, a + 1000))(1000 * R(1, 10)) if r.random() < .6 else (lambda a: Mid(a, a + 100))(100 * R(11, 99))
        nr = lambda: (lambda a, w: Near(a + r.choice([1, 2, 3, 4, 6, 7, 8, 9]) * w // 10 + (R(1, 10) * w // 100 if r.random() < .5 else 0), a, a + w))(*r.choice([(1000 * R(1, 10), 1000), (0, 10000), (0, 10000)]))
        en = lambda h: lambda: End(0, 500 * R(2, 11)) if not h else End(1000 * R(1, 5), 500 * R(1, 6))
        return m.out([m.three([md(0), md(0), md(1), md(1), md(1), md(1)]), m.three(nr, lambda s: s.lo and s.x % 100 == 0), m.three([en(0), en(0), en(0), en(1), en(1), en(1)])], [prob(m.pick(md(1))), prob(m.pick(nr))])
    T = int(slug.split('-')[-1]); W = {1000: [100, 200, 1000], 10000: [1000, 100, 10000, 5000], 1000000: [100000, 10000, 1000000]}[T]
    def ln():
        w = r.choice(W); lo = 0 if w >= T // 5 and w != 100 or r.random() < .2 else w * R(1, T // w); return lo, lo + w
    pa = lambda: (lambda x: Part(*x, r.choice([10, 10, 5, 4, 2] if x[1] - x[0] > 100 else [10, 10, 5, 2])))(ln()); at = lambda: (lambda x: At(*x, R(2, 10)))(ln()); at5 = lambda: (lambda x: At(*x, R(2, 5), 5))(ln()); md = lambda: Mid(*ln())
    return m.out([m.three([pa] * 6, lambda s: s.lo and s.n == 10), m.three([at, at, at, at, at5, at], lambda s: s.lo and s.k < 8), m.three(md, lambda s: s.lo)], [prob(m.pick(at)), prob(m.pick(md))])


LIST = ['g3-number-line-to-1000', 'g3-number-line-to-10000', 'g4-number-line-to-1000000', 'g3-estimate-on-a-number-line-to-10000', 'g3-roman-numerals', 'g4-roman-numerals-to-1000']
def lessons(): return {s: lesson(s) for s in LIST}
