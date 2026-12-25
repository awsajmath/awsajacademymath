"""Mastery Practice, Grade 2: number lines, estimates and Roman numerals (5 lessons).
A class = one kind of problem, like in decops.py."""
import re
from gf_kit import *
from content import P


# ------------------------------------------------------------------ number lines
def xl(a, b, k, marks, y=66): return ticks(a, b, k, y, marks, range(k + 1))
class Seq(K):
    """5 numbers with equal jumps; i = the one that is missing"""
    q = True; title = 'Find the missing number'
    def __init__(s, a, st, i): s.L = [a + st * k for k in range(5)]; s.st, s.i = st, i; s.r = s.L[i]; s.a = n(s.r); s.e = ', '.join('___' if k == i else n(v) for k, v in enumerate(s.L))
    def show(s): return s.e
    def key(s): return 'seq', s.L[0], s.st
    def text(s): return f'Write the missing number: {s.e}'
    def sq(s): return s.text()
    def fin(s): return f'The missing number is {s.a}'
    def j(s): i = 0 if s.i > 1 else 2; return s.L[i], s.L[i + 1]                       # 2 numbers side by side that we can see
    def how(s): x, y = s.j(); p, q = n(s.L[s.i - 1]), n(s.L[s.i + 1]); return [f'Find the jump: {n(y)} {M} {n(x)} = [[{s.st}]]', f'Make 1 jump: {p} + {s.st} = [[{s.a}]]', f'Check: {s.a} + {s.st} = [[{q}]]']
    def say(s): return 'I find how much each jump is. / Then I make 1 jump.'
    def cv(s): return ([f'Put the numbers you know on cards, in order.', 'Leave a space for the missing card.', 'Say the numbers. What comes next?'], ['Draw a number line with 5 marks.', 'Write the numbers you know.', 'Draw the jumps. They are all equal.'])
    def tools(s): return [nl(s.L[0], s.L[-1], s.st, marks=[dict(at=s.r, show='?', answer=s.a)]), dict(k='countingstick', **{'from': s.L[0]}, step=s.st, ask=[s.i], answer=s.r)]
    def pic0(s): return ticks(s.L[0], s.L[-1], 4, 36, {}, [k for k in range(5) if k != s.i])
    def line(s, q=True, jump=()):
        X = lambda i: 24 + 172 * i / 4; return ticks(s.L[0], s.L[-1], 4, 74, {s.i: '?' if q else 'y'}, range(5)) + ''.join(arc(X(k), X(k + 1), 64, True, f'+{s.st}' if s.st < 100 or k % 2 == 0 or len(jump) == 1 else '', OR) for k in jump)
    def figs(s): return s.line(), s.line(False, range(4))
    def cards(s):
        x, y = s.j(); k = s.L.index(x); p = n(s.L[s.i - 1])
        return [('Find the jump', f'Look at 2 numbers side by side. From {{b:{n(x)}}} to {{b:{n(y)}}} is {{o:{s.st}}}.', s.line(True, [k])), ('Make 1 jump', f'{p} + {{o:{s.st}}} = {{y:{s.a}}}.', s.line(False, [s.i - 1])), ('Check', f'{{y:{s.a}}} + {{o:{s.st}}} = {n(s.L[s.i + 1])}. {{g:✓}}', s.line(False, range(4)))], (f'Do not count on by 1s. Find the jump first.' if s.st > 1 else 'Look at the number before and the number after.'), f'“Each jump is {s.st}. The missing number is {s.a}.”'

class Each(K):
    """a line from a to b in k equal parts: how much is 1 part?"""
    q = True; title = 'Value of each part'
    def __init__(s, a, k, v): s.A, s.k, s.r = a, k, v; s.B = a + k * v; s.d = k * v; s.a = n(v); s.e = f'{n(a)} to {n(s.B)}, {k} equal parts'
    def show(s): return s.e
    def key(s): return 'each', s.A, s.B, s.k
    def text(s): return f'A number line goes from {n(s.A)} to {n(s.B)}. It has {s.k} equal parts. How big is each part?'
    def sq(s): return s.text()
    def fin(s): return f'Each part is worth {s.a}'
    def how(s): return [f'Look at the 2 ends: {n(s.B)} {M} {n(s.A)} = [[{n(s.d)}]]', f'Count the parts: [[{s.k}]] spaces', f'Share the line: {s.k} jumps of [[{s.a}]] make {n(s.d)}']
    def say(s): return 'I find how long the line is. / I share it into equal parts.'
    def cv(s): return ([f'Cut a paper strip into {s.k} equal parts.', f'Write {n(s.A)} at the start and {n(s.B)} at the end.', 'Count on in equal jumps. Do you land on the end?'], [f'Draw a line with {s.k} equal parts.', f'Write {n(s.A)} at the start and {n(s.B)} at the end.', 'Try a jump. Do you land on the end?'])
    def tools(s): return [nl(s.A, s.B, s.r), dict(k='barmodel', mode='share', total=s.d, groups=s.k, each='?', answer=s.r)]
    def line(s, all_=False, jumps=0):
        w = 172 / s.k; lab = range(s.k + 1) if all_ and s.k < 6 else (0, 1, s.k) if all_ else (0, s.k); f = max(9, min(17, w / 2.1)); return ticks(s.A, s.B, s.k, 74, {} if not all_ else {1: 'y'}, lab) + ''.join(arc(24 + w * i, 24 + w * (i + 1), 64, True, f'+{s.r}' if s.k < 3 or s.k < 6 and s.r < 100 or i == 0 else '', OR) for i in range(jumps))
    def pic0(s): return ticks(s.A, s.B, s.k, 36, {}, (0, s.k))
    def figs(s): return s.line(), s.line(True, s.k)
    def cards(s): return [('Look at the 2 ends', f'The line goes from {{b:{n(s.A)}}} to {{b:{n(s.B)}}}. That is {{b:{n(s.d)}}} in all.', s.line()), ('Count the parts', f'Count the spaces, not the marks. There are {{o:{s.k} equal parts}}.', ticks(s.A, s.B, s.k, 74, {}, (0, s.k)) + ''.join(tx(round(24 + 172 / s.k * (i + .5), 1), 58, i + 1, 15, OR) for i in range(s.k))), ('Share the line', f'{s.k} jumps of {{y:{s.a}}} make {n(s.d)}. {{g:✓}}', s.line(True, s.k))], f'Count the <b>spaces</b>, not the marks. This line has {s.k} spaces and {s.k + 1} marks.', f'“{s.k} equal parts make {n(s.d)}. Each part is worth {s.a}.”'

class Half(K):
    """the number halfway between a and b"""
    q = True; title = 'Find the halfway number'
    def __init__(s, a, b): s.A, s.B = a, b; s.d = b - a; s.h = s.d // 2; s.r = a + s.h; s.a = n(s.r); s.e = f'{n(a)} and {n(b)}'
    def show(s): return s.e
    def key(s): return 'half', s.A, s.B
    def text(s): return f'What number is halfway between {n(s.A)} and {n(s.B)}?'
    def sq(s): return s.text()
    def fin(s): return f'The halfway number is {s.a}'
    def how(s): return [f'Find the space: {n(s.B)} {M} {n(s.A)} = [[{s.d}]]', f'Cut it in half: half of {s.d} is [[{s.h}]]', f'Add half: {s.A} + {s.h} = [[{s.a}]]']
    def say(s): return 'Halfway is in the middle. / It is the same distance from both ends.'
    def cv(s): return ([f'Write {n(s.A)} and {n(s.B)} on the ends of a paper strip.', 'Fold the strip in half.', 'Write the number on the fold.'], [f'Draw a number line from {n(s.A)} to {n(s.B)}.', 'Make a mark in the middle.', 'Make 2 equal jumps.'])
    def tools(s): return [dict(k='estimateline', **{'from': s.A, 'to': s.B}, n=s.r, half=True), nl(s.A, s.B, s.h, marks=[s.r])]
    def line(s, q=True, j=0): return ticks(s.A, s.B, 2, 74, {1: '?' if q else 'y'}, range(3)) + ''.join(arc(24 + 86 * i, 110 + 86 * i, 64, True, f'+{s.h}', [OR, RE][i]) for i in range(j))
    def pic0(s): return ticks(s.A, s.B, 2, 36, {}, (0, 2))
    def figs(s): return s.line(), s.line(False, 2)
    def cards(s): return [('Find the space', f'From {{b:{n(s.A)}}} to {{b:{n(s.B)}}} is {{o:{s.d}}}.', s.line()), ('Cut it in half', f'Half of {{o:{s.d}}} is {{r:{s.h}}}.', bonds(s.d, [s.h, s.h], cols=(RE, RE))), ('Add half', f'{s.A} + {{r:{s.h}}} = {{y:{s.a}}}. {{g:✓}}', s.line(False, 2))], f'{s.h} is <b>not</b> the answer. Start at {s.A}, then add {s.h}.' if s.A else f'Halfway means 2 <b>equal</b> jumps.', f'“{s.a} is in the middle. It is {s.h} from both ends.”'

class Near(K):
    """is v closer to a or to b? w = the space between them"""
    q = True; title = 'Which number is closer?'
    def __init__(s, v, w): s.v = v; s.A = v // w * w; s.B = s.A + w; s.w = w; s.h = s.A + w // 2; s.r = s.A if v < s.h else s.B; s.a = n(s.r); s.d = abs(v - s.r); s.e = f'{v}: {n(s.A)} or {n(s.B)}?'
    def show(s): return s.e
    def key(s): return 'near', s.v
    def ok(s): return s.v not in (s.A, s.h)
    def text(s): return f'Is {s.v} closer to {n(s.A)} or {n(s.B)}?'
    def sq(s): return s.text()
    def fill(s, x): return f'{s.v} is closer to {x}'
    def fin(s): return s.fill(s.a)
    def how(s): return [f'Find halfway: [[{s.h}]]', f'Mark the number: {s.v} is [[{"less" if s.v < s.h else "more"}]] than {s.h}', f'Pick the closer end: [[{s.a}]]']
    def say(s): return 'I find the halfway number. / Is my number before it or after it?'
    def cv(s): return ([f'Write {n(s.A)} and {n(s.B)} on the ends of a paper strip.', f'Fold it in half. The fold is {s.h}.', f'Put {s.v} on the strip.'], [f'Draw a number line from {n(s.A)} to {n(s.B)}.', f'Mark {s.h} in the middle.', f'Mark {s.v}. Which end is closer?'])
    def tools(s): return [dict(k='estimateline', **{'from': s.A, 'to': s.B}, n=s.v, half=True), nl(s.A, s.B, s.w // 10, marks=[s.v]), dict(k='rounding', n=s.v, to=s.w)]
    def line(s, lab=(0, 10), hi=None, dot_=True): return ticks(s.A, s.B, 10, 74, {hi: 'y'} if hi is not None else {}, lab, s.v if dot_ else None)
    def pic0(s): return ticks(s.A, s.B, 10, 36, {}, (0, 10))
    def figs(s): e = 0 if s.r == s.A else 10; return s.line(), s.line((0, 5, 10), e)
    def cards(s): lo = s.v < s.h; return [('Find halfway', f'Halfway between {n(s.A)} and {n(s.B)} is {{y:{s.h}}}.', s.line((0, 5, 10), 5, False)), ('Mark the number', f'{{b:{s.v}}} is {"less" if lo else "more"} than {{y:{s.h}}}.', s.line((0, 5, 10), 5)), ('Pick the closer end', f'{{b:{s.v}}} is only {s.d} from {{y:{s.a}}}. {{g:✓}}', s.line((0, 5, 10), 0 if lo else 10))], (f'Do not always pick the {"greater" if lo else "smaller"} number. Look at <b>halfway</b>.'), f'“{s.v} is {"less" if lo else "more"} than {s.h}. It is closer to {s.a}.”'


# ------------------------------------------------------------------ estimate an answer
def hun(v): return (v + 50) // 100 * 100
class Est(K):
    """round to the closest hundreds, then add or subtract"""
    q = True
    def __init__(s, a, b, o): s.A, s.B, s.o = a, b, o; s.x, s.y = hun(a), hun(b); s.r = s.x + s.y if o == '+' else s.x - s.y; s.a = n(s.r); s.S = '+' if o == '+' else M; s.e = f'{a} {s.S} {b}'; s.f = f'{s.x} {s.S} {s.y}'; s.title = 'Estimate a sum' if o == '+' else 'Estimate a difference'
    def show(s): return s.e
    def key(s): return min(s.A, s.B), max(s.A, s.B)
    def ok(s): return s.A != s.x and s.B != s.y and s.r > 100 and s.r <= 1000 and s.x != s.y and s.r != s.y and abs(s.A - s.x) < 25 and abs(s.B - s.y) < 25 and s.y
    def text(s): return f'Estimate {s.e}. Use the closest hundreds.'
    def sq(s): return f'{s.f} = ?'
    def fin(s): return f'{s.e} is about {s.a}'
    def how(s): return [f'Look at each number: about [[{s.x}]] and [[{s.y}]]', f'{"Add" if s.o == "+" else "Subtract"} the hundreds: {s.f} = [[{s.a}]]', f'Say “about”: {s.e} is about [[{s.a}]]']
    def say(s): return 'I use the closest hundreds. / They are easy numbers.'
    def cv(s): return ([f'Put {s.A} and {s.B} on number cards.', 'Put a hundreds card on top of each one.', f'{"Add" if s.o == "+" else "Subtract"} the hundreds.'], [f'Draw a number line in hundreds. Mark {s.A} and {s.B}.', 'Circle the closest hundred for each one.', f'{"Add" if s.o == "+" else "Subtract"} the hundreds.'])
    def tools(s): return [dict(k='rounding', n=s.A, to=100), nl(0, max(s.x, s.r), 100, jumps=[[s.x, s.r, s.S + str(s.y)]]), bm('?', [s.x, s.y], s.r) if s.o == '+' else bm(s.x, [s.y, '?'], s.r)]
    def two(s, z=False):
        o = ''
        for i, (v, h, c) in enumerate([(s.A, s.x, BL), (s.B, s.y, OR)]): y = 44 + i * 50; o += tx(52, y, v, 28, c) + arr(86, y - 9, 126, y - 9) + (hl(134, y - 27, 62, 36) + tx(165, y, h, 28))
        return o
    def figs(s): return lines((s.e, '#111'), z=30, y=74), lines((s.e, '#111'), (s.f, OR), (f'= {s.a}', '#111', 1), z=26, y=34, g=40)
    def cards(s): return [('Look at each number', f'{{b:{s.A}}} is close to {{y:{s.x}}}. {{o:{s.B}}} is close to {{y:{s.y}}}.', s.two()), (f'{"Add" if s.o == "+" else "Subtract"} the hundreds', f'{s.f} = {{y:{s.a}}}.', lines((s.f, '#111'), (f'= {s.a}', '#111', 1), z=30, y=56, g=52)), ('Say “about”', f'{s.e} is about {{y:{s.a}}}. {{g:✓}}', lines((s.e, '#111'), (f'is about {s.a}', '#111', 1), z=26, y=56, g=50))], f'Do not find the exact answer. An estimate is <b>close</b>, and it is quick.', f'“{s.A} is about {s.x}. {s.B} is about {s.y}. The answer is about {s.a}.”'
class EstW(W):
    """a story: the numbers of the story are p and q, we add or subtract the closest hundreds"""
    def __init__(s, p, q, o, t): W.__init__(s, hun(p), hun(q), o, t); s.p, s.q_ = p, q; s.a = un_(int(s.r), t[2]); s.f = f'{hun(p)} {s.S} {hun(q)}'
    def key(s): return min(s.p, s.q_), max(s.p, s.q_)
    def ok(s): return Est(s.p, s.q_, s.o).ok()
    def words(s, c):
        f = lambda x: re.sub(r'(QR )?\{([ab])\}( (?:km|cm|m|L|g)\b)?', lambda m: (lambda v: '{' + ('b' if m[2] == 'a' else 'o') + ':' + v + '}' if c else v)((m[1] or '') + str(s.p if m[2] == 'a' else s.q_) + (m[3] or '')), x); return f(s.t[0]) + ' ' + ('{y:' + s.t[1] + '}' if c else s.t[1])
    def how(s): return [f'Read and color: about [[{n(s.A)}]] and [[{n(s.B)}]]', f'Estimate: {s.f} = [[{n(s.r)}]]', f'Write the unit: [[{s.a}]]']
    def tools(s): return [dict(k='rounding', n=s.p, to=100)] + W.tools(s)[:1]
    def cv(s): return Est(s.p, s.q_, s.o).cv()
    def chart(s, name): e = Est(s.p, s.q_, s.o); return chart(name, s.words(True), [('Read and color', f'The word “about” asks for an estimate. {{b:{s.p}}} is close to {{y:{e.x}}}. {{o:{s.q_}}} is close to {{y:{e.y}}}.', svg(130, e.two())), ('Estimate', f'{"We put 2 amounts together" if s.o == "+" else "We take a part away"}, so we {{y:{s.N.lower()}}}.', svg(130, lines((s.f, '#111'), (f'= {n(s.r)}', '#111', 1), z=28, y=50, g=50))), ('Write the unit', f'The answer is about {{y:{s.a}}}. {{g:✓}}', svg(130, s.bar(q=False)))], 'The question says <b>about</b>. Use the closest hundreds, not the exact numbers.', f'“{s.f} = {n(s.r)}. The answer is about {s.a}.”')
def un_(v, u): return f'QR {v}' if u == 'QR' else f'{v} {u}'
def eword(s, done=0):
    return fig(summed(P(s.words(bool(done)), s.how(), s.a, s.tools(), ('“About” asks for an estimate. / I use the closest hundreds.', f'{s.f} = [{n(s.r)}]. / The answer is about [{s.a}].'), s.cv(), q=True, done=done, pic=svg(130, Est(s.p, s.q_, s.o).two()) if done else ''), f'{s.f} = ?', n(s.r), f'{s.f} = {n(s.r)}. The answer is about {s.a}.'), lines((f'{s.p} {s.S} {s.q_}', '#111'), z=30, y=74), s.bar(q=False))


# ------------------------------------------------------------------ Roman numerals to 12
ROM = ' I II III IV V VI VII VIII IX X XI XII'.split(' ')
def parts(v):
    """8 -> [('V', 5), ('III', 3)]; 9 is one part"""
    return [('IV', 4)] if v == 4 else [('IX', 9)] if v == 9 else ([('X', 10)] if v > 9 else [('V', 5)] if v > 4 else []) + ([(ROM[v % 5], v % 5)] if v % 5 else [])
def tiles(v, y=40, hi=False, val=False, z=34):
    """a Roman numeral on tiles: X red, V orange, I blue; val = the value under each part"""
    t = ROM[v]; g = 4; W_ = len(t) * z + (len(t) - 1) * g; x = 110 - W_ / 2; o = ''; C = {'I': (LB, BL), 'V': (LO, OR), 'X': (OO, RE)}; X = []
    for c in t: X.append(x); o += f'<rect x="{x:.1f}" y="{y}" width="{z}" height="{z + 8}" rx="6" fill="{C[c][0]}" stroke="#222" stroke-width="1.5"/>' + tx(round(x + z / 2, 1), y + z * .87, c, 25, C[c][1]); x += z + g
    if val:
        i = 0
        for k, (p, w) in enumerate(parts(v)): a, b = X[i], X[i + len(p) - 1] + z; m_ = (a + b) / 2; o += f'<path d="M{a + 2:.1f} {y + z + 13} v6 h{b - a - 4:.1f} v-6" fill="none" stroke="#111" stroke-width="1.6"/>' + tx(round(m_, 1), y + z + 39, w, 20); i += len(p)
    return o
class Rom(K):
    """back = a number becomes a Roman numeral"""
    q = True
    def __init__(s, v, back=False): s.v, s.back = v, back; s.r = v; s.a = ROM[v] if back else str(v); s.e = str(v) if back else ROM[v]; s.title = 'Write the Roman numeral' if back else 'Read a Roman numeral'; s.p = parts(v)
    def show(s): return s.e
    def key(s): return s.back, s.v
    def ok(s): return s.v not in (1, 5, 10)
    def text(s): return f'Write {s.v} as a Roman numeral.' if s.back else f'Write {s.e} as a number.'
    def sq(s): return s.text()
    def fin(s): return f'{s.e} is {s.a}'
    def sum_(s): return (f'Write {ROM[s.v]} as a number.', str(s.v), f'{s.v} is {ROM[s.v]}.')
    def how(s):
        v = s.v; b = 0 if v < 4 else 5 if v < 9 else 10; k = v - b; one = v in (4, 9); s1 = 'Know the letters: ' + (f'{ROM[b]} is [[{b}]], ' if b else '') + 'I is [[1]]'
        if s.back: return [s1, 'Think of the parts: ' + (f'{v} is 1 less than [[{b}]]' if one else f'{v} is {b} and [[{k}]]' if b else f'{v} is [[{v}]] ones'), 'Write the letters: ' + (f'I [[w|before]] {ROM[b]}, ' if one else '') + f'[[{s.a}]]']
        return [s1, 'Find the biggest letter: ' + (f'{ROM[b]}. I is [[w|before]] it' if one else f'{ROM[b]}. After it is [[{ROM[k]}]]' if b else f'only I, [[{v}]] times'), 'Write the number: ' + (f'{b} {M} 1' if one else f'{b} + {k}' if b else ' + '.join('1' * v)) + f' = [[{s.a}]]']
    def say(s): return 'I before a bigger letter means 1 less.' if s.v in (4, 9) else 'I is 1. / I count the letters.' if s.v < 4 else 'The big letter is first. / I add the letters after it.'
    def cv(s): return (['Make I, V and X with craft sticks.', 'I is 1 stick. V is 5. X is 10.', f'Make {s.e}.' if not s.back else f'Make {s.v}.'], ['Look at a clock with Roman numerals.', f'Find {s.e if not s.back else "the place for " + str(s.v)}.', 'Say the number.'])
    def tools(s): return [dict(k='roman', n=s.v, mode='build' if s.back else 'read', max=12)] + ([dict(k='fingers', n=s.v)] if s.v < 10 and not s.back else []) + [nl(0, 12, 1, marks=[s.v])]
    def figs(s): return (tx(110, 86, s.v, 52) if s.back else tiles(s.v)), tiles(s.v, 26, val=True)
    def cards(s):
        v = s.v; b = 10 if v > 9 else 5; k = v - b
        return ([('Know the letters', '{b:I} is 1. {o:V} is 5. {r:X} is 10.', ''.join(f'<g transform="translate({d} 0)">{tiles(w, 26, val=True)}</g>' for d, w in ((-64, 1), (0, 5), (64, 10)))), ('Think of the parts', f'{v} is {b} and {{b:{k}}}.', bonds(v, [b, k], cols=(OR if b == 5 else RE, BL))), ('Write the letters', f'{b} is {ROM[b]}. {k} is {ROM[k]}. Write {{y:{s.a}}}. {{g:✓}}', tiles(v, 26, val=True))] if s.back else
                [('Know the letters', '{b:I} is 1. {o:V} is 5. {r:X} is 10.', ''.join(f'<g transform="translate({d} 0)">{tiles(w, 26, val=True)}</g>' for d, w in ((-64, 1), (0, 5), (64, 10)))), ('Find the biggest letter', f'{ROM[b]} is {b}. Then {{b:{ROM[k]}}} is {{b:{k}}}.', tiles(v, 26, val=True)), ('Write the number', f'{b} + {k} = {{y:{v}}}. {{g:✓}}', lines((f'{b} + {k}', '#111'), (f'= {v}', '#111', 1), z=30, y=56, g=52))]), ('4 is <b>IV</b>, not IIII. 9 is <b>IX</b>, not VIIII.' if s.back else 'IX is <b>not</b> 11. I before X means 1 less: 9.'), f'“{v} is {b} and {k}: {s.a}.”' if s.back else f'“{b} and {k} make {v}.”'
class RSeq(K):
    """4 Roman numerals in order; i = the one that is missing"""
    q = True; title = 'Find the missing Roman numeral'
    def __init__(s, f, i, up=True): s.L = [f + k for k in range(4)]; s.L = s.L if up else s.L[::-1]; s.up, s.i = up, i; s.r = s.L[i]; s.a = ROM[s.r]; s.e = ', '.join('___' if k == i else ROM[v] for k, v in enumerate(s.L))
    def show(s): return s.e
    def key(s): return 'seq', s.L[0], s.up
    def text(s): return f'Write the missing Roman numeral: {s.e}'
    def sq(s): return s.text()
    def fin(s): return f'The missing numeral is {s.a}'
    def sum_(s): return 'Write the missing number: ' + ', '.join('___' if v == s.r else str(v) for v in sorted(s.L)), str(s.r), f'{s.r} is {s.a}.'
    def how(s): return ['Read the numerals: ' + ', '.join('?' if k == s.i else f'[[{v}]]' for k, v in enumerate(s.L)), f'Find the missing number: [[{s.r}]]', f'Write the numeral: {s.r} is [[{s.a}]]']
    def say(s): return 'I read each numeral as a number. / Then I find what is missing.'
    def cv(s): return (['Write the numerals on cards.', 'Write the number under each card.', 'Which number is missing?'], ['Draw a number line from 1 to 12.', 'Write the numerals under the numbers.', 'Find the empty place.'])
    def tools(s): return [dict(k='roman', n=s.r, mode='build', max=12), nl(min(s.L), max(s.L), 1, marks=[dict(at=s.r, show='?', answer=s.a)])]
    def row(s, q=True, num=True):
        o = ''
        for k, v in enumerate(s.L): x = 5 + k * 53; g = k == s.i; o += f'<rect x="{x}" y="34" width="50" height="38" rx="6" fill="{YE if g else LB}" stroke="#222" stroke-width="1.5"/>' + tx(x + 25, 60, '?' if g and q else ROM[v], 19) + (tx(x + 25, 98, '?' if g and num == 'k' else v, 19, OR) if num else '')          # num = 'k': only the numbers we can read
        return o
    def pic0(s): return s.row(num=False).replace(YE, '#fff').replace('>?<', '><').replace(LB, '#fff')
    def figs(s): return s.row(num=False), s.row(False)
    def cards(s): j = 0 if s.i else 1; return [('Read the numerals', f'{ROM[s.L[j]]} is {{o:{s.L[j]}}}. Write the numbers under them.', s.row(num='k')), ('Find the missing number', f'{", ".join("{o:" + str(v) + "}" if k == s.i else str(v) for k, v in enumerate(s.L))}. It is {{o:{s.r}}}.', s.row()), ('Write the numeral', f'{s.r} is {{y:{s.a}}}. {{g:✓}}', s.row(False))], 'Do not write a number. Write a <b>Roman numeral</b>.' , f'“{s.r} is missing. {s.r} is {s.a}.”'


# ------------------------------------------------------------------ the stories
EP = [('A shop sells {a} pens in May and {b} pens in June.', 'About how many pens in all?', 'pens', '+'), ('A school has {a} books. Students take {b}.', 'About how many are left?', 'books', '-'), ('{a} people visit on Friday. {b} visit on Saturday.', 'About how many people in all?', 'people', '+'), ('A bike costs QR {a}. A helmet costs QR {b}.', 'About how much do they cost in all?', 'QR', '+'),
      ('A farm has {a} eggs. It sells {b} eggs.', 'About how many eggs are left?', 'eggs', '-'), ('A bus drives {a} km. Then it drives {b} km more.', 'About how far does it drive in all?', 'km', '+'), ('Noor has QR {a}. Noor spends QR {b}.', 'About how much is left?', 'QR', '-')]
LIST = ['g2-number-line-to-100', 'g2-number-line-to-1000', 'g2-estimate-on-a-number-line-to-1000', 'g2-estimate-answers', 'g2-roman-numerals-to-12']


def lesson(slug, info):
    m = Maker(slug, info); r = m.r; R = r.randrange
    if slug == LIST[0]:
        sq = lambda st: lambda: Seq(R(1, 60) if st == 1 else R(1, 60 // st + 1) * st, st, R(1, 4)); E = [(0, 10, 10), (0, 5, 10), (0, 5, 20), (20, 5, 10), (0, 4, 5), (30, 10, 1), (50, 5, 10), (40, 4, 5), (0, 2, 50), (60, 5, 2), (0, 10, 5), (70, 10, 1)]; ea = lambda: Each(*r.choice(E)); ne = lambda up=None: lambda: (lambda s: s if s.d > 1 and up in (None, s.r == s.B) else None)(Near(R(11, 99), 10))
        ty = [m.three([sq(10), sq(5), sq(2), sq(10), sq(5), sq(2)], lambda s: s.st == 10 and s.i == 2, lambda s: s.L[-1] < 101), m.three(ea, lambda s: s.k == 5 and s.A == 0), m.three([ne(True), ne(False), ne(False), ne(True), ne(True), ne(False)], lambda s: s.v > 40)]; ex = [m.one(sq(5), lambda s: s.L[-1] < 101), m.one(ne())]
    elif slug == LIST[1]:
        sq = lambda st: lambda: Seq(R(100 // st, (1000 - 4 * st) // st + 1) * st, st, R(1, 4)); E = [(0, 10, 100), (0, 5, 200), (300, 10, 10), (200, 5, 100), (0, 2, 500), (500, 5, 20), (400, 4, 100), (0, 5, 100), (600, 2, 100), (100, 4, 50), (700, 10, 10), (0, 10, 50)]; ea = lambda: Each(*r.choice(E))
        def ha(): a = R(0, 10) * 100; d = r.choice([100, 100, 200, 400, 20, 60]); a = a if d > 99 else R(10, 90) * 10; return Half(a, a + d) if a + d < 1001 else None
        ty = [m.three([sq(100), sq(10), sq(50), sq(10), sq(100), sq(20)], lambda s: s.st == 100 and s.i == 2), m.three(ea, lambda s: s.k == 5 and s.A == 0), m.three(ha, lambda s: s.d == 200 and s.A)]; ex = [m.one(sq(50)), m.one(ha)]
    elif 'on-a-number-line' in slug:
        def ha(): a = R(1, 10) * 100; d = r.choice([100, 100, 200, 400]); return Half(a, a + d) if a + d < 1001 else None
        ne = lambda: (lambda s: s if s.d > 5 and abs(s.v - s.h) > 5 else None)(Near(R(101, 1000), 100))
        te = lambda: (lambda s: s if s.d > 1 else None)(Near(R(101, 990), 10))
        ty = [m.three(ha, lambda s: s.d == 100), m.three(ne, name='Which hundred is closer?'), m.three(te, lambda s: s.v % 100 < 90 and s.v % 10 > 6, name='Which ten is closer?')]; ex = [m.one(ha), m.one(ne)]
    elif 'estimate-answers' in slug:
        e = lambda o: lambda: Est(R(110, 900), R(110, 700), o)
        def mk(t): return EstW(R(110, 900), R(110, 700), t[3], t) if True else None
        big = lambda t: lambda s: ('people' not in t and s.p < 700)
        ty = [m.three(e('+'), lambda s: s.A < s.x and s.B > s.y), m.three(e('-'), lambda s: s.A < s.x and s.B > s.y), m.stories('Solve a word problem', EP, mk, lambda s: s.p < s.A and s.q_ > s.B, eword)]; ex = [m.one(e('+')), eword(m.pick(lambda: mk(('A shop has {a} dates. It sells {b} dates.', 'About how many dates are left?', 'dates', '-'))))]
    else:
        rd = lambda: Rom(R(2, 13)); wr = lambda: Rom(R(2, 13), True); sq = lambda up: lambda: RSeq(R(1, 10), R(0, 4), up); f = lambda s: s.v in (7, 8, 12)
        ty = [m.three([rd] * 6, f), m.three([wr] * 6, f), m.three([sq(True), sq(True), sq(True), sq(False), sq(True), sq(False)], lambda s: 0 < s.i < 3 and s.r in (8, 9))]; ex = [m.one(rd), m.one(wr)]
    return m.lesson(ty, ex)


def lessons(): I_ = index(); return {s: lesson(s, I_[s]) for s in LIST}
