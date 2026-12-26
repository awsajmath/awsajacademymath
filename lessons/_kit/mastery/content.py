"""Mastery Practice content: 6 sample lessons, one per grade K to 5 (Tim, 23 Dec). Every number is worked out here, never typed.
A problem = {prompt, q (a story: small words), how (its steps, [[...]] = a blank with its answer), ans, tools, say, pic}.
A type = {name, sub, chart, finish: 2 problems (the first `done` steps are ticked), own: 4 problems}."""
import re
from fractions import Fraction as F
from draw import *

M = '−'
def bl(n): return [B5] * n
def og(n): return [O5] * n


def P(prompt, how, ans, tools, say, cv, q=False, done=0, pic=''):
    """cv = (Make it lines, See it lines), for the Steps window and the Support tab"""
    return dict(prompt=prompt, how=how, ans=str(ans), tools=tools, say=say, q=q, done=done, pic=pic, make=cv[0], see=cv[1])


def nb(x):
    """a short sum in a step stays on one line: 8 + 3 = ___"""
    def f(m): return m[0].replace(' ', '\u00a0') if len(re.sub(r'\{\w:([^{}]*)\}', r'\1', re.sub(r'\[\[.*?\]\]', '_____', m[0]))) < 25 and not re.search(r'\d+ \d+/', m[0]) else m[0]
    N = r'(?:\[\[(?!w\|)[^\]]*\]\]|\{\w:[^{}]*\}|\d[\d,.]*(?:/\d+)?)'
    return re.sub(N + r'(?: [×+−=÷] ' + N + ')+', f, x)


def Pn(prompt, how, *a, **k): return P(prompt, [nb(x) for x in how], *a, **k)


def ones(n, w): return f'{n} {w}' + ('' if n == 1 else 's')


def wbar(A, B, whole=None, a=1, b=1, z=20):
    """the bar of a word problem as step 1 draws it: the first amount blue, the second orange, ? over the whole (whole = ?), or, with
    a whole, the whole over it, the part we know orange and ? in the rest. a : b = how long the parts are"""
    k = max(62, min(138, 200 * a / (a + b))); q = lambda t, w: min(z, w / max(1, len(t)) * 1.5)
    l, m = ((A, BL, LB), (B, OR, LO)) if whole is None else ((A, OR, LO), (B, '#111', YE))
    o = ''.join(f'<rect x="{x:.1f}" y="50" width="{w:.1f}" height="38" fill="{c}" stroke="#222" stroke-width="1.6"/>' + tx(x + w / 2, 76, t, round(q(t, w), 1), i) for x, w, (t, i, c) in ((10, k, l), (10 + k, 200 - k, m)))
    return svg(96, o + (brace(10, 210, 44) if whole is None else '<path d="M10 44 v-7 h200 v7" fill="none" stroke="#111" stroke-width="1.8"/>' + tx(110, 30, whole, 20, BL)))


def gbar(n, each, foot, z=19):
    """n equal parts, each blue number in its part, ? over the whole, the groups orange under it"""
    c = 200 / n; f = min(z, c / len(each) * 1.5); big = f >= 11
    return svg(108, ''.join(f'<rect x="{10 + i * c:.1f}" y="46" width="{c:.1f}" height="34" fill="{LB}" stroke="#222" stroke-width="1.6"/>' + (tx(10 + (i + .5) * c, 70, each, round(f, 1), BL) if big else '') for i in range(n)) + brace(10, 210, 40) + (tx(110, 102, foot, 17, OR) if big else tx(52, 102, foot, 17, OR) + tx(150, 102, f'of {each}', 17, BL)))


def words(s): return '{b:' + s + '}'


# ------------------------------------------------------------------ Kindergarten: add together (within 10)
def dots(a, b=0, y=60, x0=14, r=13):
    return ''.join(dot(x0 + r + i * (2 * r + 4), y, '', B5, r) for i in range(a)) + ''.join(dot(x0 + r + (a + i) * (2 * r + 4) + 12, y, '', O5, r) for i in range(b))


def k_tools(a, b): return [dict(k='tenframe', count=a, count2=b), dict(k='partwhole', whole='?', parts=[a, b], answer=a + b), dict(k='cube', towers=[a, b])]
def k_cv(a, b): return ([f'Put {a} counters of one color.', f'Put {b} counters of another color.', f'Count on from {a}.'], [f'Draw {a} dots.', f'Draw {b} more dots.', f'Count on from {a}.'])
def on(a, b): return ', '.join(str(a + i + 1) for i in range(b))


def k_add(a, b, done=0, pic=False):
    assert a + b <= 10
    return Pn(f'{a} + {b} =', [f'Draw the parts: {a} dots and {b} dots', f'Count on: {a}, [[{on(a, b)}]]', f'Write the whole: {a} + {b} = [[{a + b}]]'], a + b, k_tools(a, b),
             (f'I draw {a} and {b}. / I count on.', f'{a} + {b} = [{a + b}].'), k_cv(a, b), done=done, pic=svg(60, dots(a, b, 30, 4), (a + b) * 30 + 18) if pic else '')


def k_word(s, a, b, unit, done=0, pic=False):
    return Pn(s.format(a=a, b=b), [f'Read and draw: {a} dots and {b} dots', f'Count on: {a}, [[{on(a, b)}]]', f'Write: {a} + {b} = [[{a + b}]] {unit}'], f'{a + b} {unit}', k_tools(a, b),
             (f'The parts are {a} and {b}. / In all means together.', f'{a} + {b} = [{a + b}]. / [{a + b}] {unit} in all.'), k_cv(a, b), q=True, done=done, pic=svg(60, dots(a, b, 30, 4), (a + b) * 30 + 18) if pic else '')


def numdots(a, b, y, lab, x0=8, s=35):
    o = ''
    for i in range(a + b):
        x = x0 + 15 + i * s + (4 if i >= a else 0)
        o += dot(x, y, '', B5 if i < a else O5, 14)
        if lab(i): o += tx(x, y + 38, lab(i), 21, BL if i < a else OR)
    return o


KA = chart('Add 2 parts', '4 + 2', [
    ('Draw the parts', 'Draw {b:4 blue} dots. Draw {o:2 orange} dots.', svg(118, tx(76, 32, '4', 28, BL) + tx(185, 32, '2', 28, OR) + numdots(4, 2, 62, lambda i: ''))),
    ('Count on', 'Say {b:4}. Then count the orange dots: {o:5, 6}.', svg(118, arc(118, 151, 38, True, '') + arc(153, 187, 38, True, '') + numdots(4, 2, 62, lambda i: '' if i < 3 else str(i + 1)))),
    ('Write the whole', 'The last number is the {y:whole}.', svg(118, hl(166, 34, 36, 48) + tx(24, 72, '4', 40, BL) + tx(58, 72, '+', 34) + tx(94, 72, '2', 40, OR) + tx(134, 72, '=', 34) + tx(184, 72, '6', 40)))],
    'Say 4 one time. The next dot is <b>5</b>.', '“4 and 2 make 6.”')
KB = chart('Solve a story', '{b:3 cats}. {o:4 birds}. {y:How many pets in all?}', [
    ('Read and draw', 'Draw {b:3 dots} for the cats. Draw {o:4 dots} for the birds.', svg(118, tx(48, 30, '3 cats', 20, BL) + tx(162, 30, '4 birds', 20, OR) + numdots(3, 4, 62, lambda i: '', 4, 29.5))),
    ('Count on', '{y:In all} means put them together. Say {b:3}. Count {o:4, 5, 6, 7}.', svg(118, numdots(3, 4, 46, lambda i: '' if i < 2 else str(i + 1), 4, 29.5))),
    ('Write', 'Write the number sentence. Say {y:pets}.', svg(118, tx(18, 52, '3', 34, BL) + tx(48, 52, '+', 28) + tx(78, 52, '4', 34, OR) + tx(110, 52, '=', 28) + tx(142, 52, '7', 34) + hl(56, 72, 108, 34) + tx(110, 98, '7 pets', 26)))],
    'Do not stop at 4 birds. Count <b>all</b> the pets.', '“3 cats and 4 birds make 7 pets in all.”')

K = dict(grade='K', cls='gk', std='K.OA.A.1', title='Add together', types=[
    dict(name='Add 2 parts', chart=KA, finish=[k_add(6, 3, 1, True), k_add(3, 5)], own=[k_add(4, 4), k_add(7, 2), k_add(2, 5), k_add(8, 2)]),
    dict(name='Solve a story', chart=KB, finish=[
        k_word('{{b:{a} red cars}}. {{o:{b} blue cars}}. {{y:How many cars in all?}}', 5, 2, 'cars', 1, True),
        k_word('{a} big fish. {b} small fish. How many fish in all?', 4, 5, 'fish')],
        own=[k_word('{a} green apples. {b} red apples. How many apples in all?', 6, 2, 'apples'), k_word('{a} boys. {b} girls. How many children in all?', 3, 5, 'children'),
             k_word('{a} big balls. {b} small balls. How many balls in all?', 7, 3, 'balls'), k_word('{a} white birds. {b} black birds. How many birds in all?', 2, 7, 'birds')])],
    exit=[k_add(5, 4), k_word('{a} blue pens. {b} red pens. How many pens in all?', 2, 6, 'pens')])


# ------------------------------------------------------------------ Grade 1: add by making 10
def g1_tools(a, b, same=False):
    n = 10 - a
    if same:     # a + b = 10 + ?
        return [dict(k='equationbalance', left=f'{a} + {b}', right='10 + ?'), dict(k='partwhole', whole=b, parts=[n, b - n]), dict(k='barmodel', mode='partwhole', whole=a + b, parts=[10, '?'], answer=b - n)]
    j = [[a, 10, f'+{n}'], [10, a + b, f'+{b - n}']]
    return [dict(k='tenframe', count=a, count2=b), dict(k='numberline', **{'from': 0}, to=20, step=1, jumps=j), dict(k='partwhole', whole='?', parts=[a, b], answer=a + b)]


def g1_cv(a, b):
    n = 10 - a
    return ([f'Put {a} counters on a ten frame.', f'Take {n} from the {b} to fill the frame.', f'Count 10 and {b - n} more.'], [f'Draw a number line. Start at {a}.', f'Jump {n} to 10.', f'Jump {b - n} more.'])


def g1_add(a, b, done=0, pic=False):
    n, r = 10 - a, a + b - 10
    assert 0 < n < b and r > 0
    return Pn(f'{a} + {b} =', [f'Make 10: {a} needs [[{n}]]', f'Split {b}: [[{n}]] and [[{r}]]', f'Add the rest: 10 + [[{r}]] = [[{a + b}]]'], a + b, g1_tools(a, b),
             (f'{a} needs {n} / to make 10. / Then I add the rest.', f'10 + [{r}] = [{a + b}].'), g1_cv(a, b), done=done,
             pic=svg(120, frame(75, 26, bl(a) + ['y'] * n, 34), 320) if pic else '')


def g1_same(a, b, done=0):
    n, r = 10 - a, a + b - 10
    return Pn(f'{a} + {b} = 10 + ___', [f'What does {a} need? [[{n}]] to make 10', f'Take it away: {b} {M} {n} = [[{r}]]', f'Write and check: both sides make [[{a + b}]]'], r, g1_tools(a, b, True),
             (f'I move {n} from {b} to {a}. / {a} is now 10.', f'{a} + {b} is the same as / 10 + [{r}].'), g1_cv(a, b), done=done, pic=svg(120, frame(75, 26, bl(a) + ['y'] * n, 34), 320) if done else '')


def g1_word(s, a, b, unit, done=0):
    n, r = 10 - a, a + b - 10
    assert 0 < n < b
    return Pn(s.format(a=a, b=b), ['Read and color: draw a bar', f'Make 10 and add: 10 + [[{r}]] = [[{a + b}]]', f'Write the unit: [[{a + b} {unit}]]'], f'{a + b} {unit}', g1_tools(a, b),
             ('I put 2 amounts together, / so I add.', f'{a} + {b} = [{a + b}]. / [{a + b}] {unit}.'), g1_cv(a, b), q=True, done=done, pic=wbar(str(a), str(b), a=a, b=b) if done else '')


GA = chart('Make 10 to add', '8 + 5', [
    ('Make 10', '{b:8} needs {y:2 more} to make 10.', svg(128, frame(35, 34, bl(8) + ['y', 'y']) + tx(110, 24, '8 + 2 = 10', 20))),
    ('Split', 'Split {o:5} into {y:2} and {o:3}. Give the 2 to the 8.', svg(128, tx(36, 48, '8 +', 28) + bond(110, 38, 5, 2, 3, cw=OR, ca='#111') + arr(58, 84, 36, 58) + tx(182, 60, '2 + 3 = 5', 15))),
    ('Add the rest', '{b:10} and {o:3} more make {y:13}.', svg(128, frame(6, 34, bl(8) + og(2), 26) + frame(150, 34, og(3), 0) + ''.join(dot(152 + i * 24, 60, '', O5, 10) for i in range(3)) + hl(134, 97, 32, 26) + tx(126, 118, '10 + 3 =', 21, a='end') + tx(150, 118, '13', 21)))],
    'Do not add the whole 5 to 10. You already used 2.', '“8 needs 2. 10 and 3 more make 13.”')
GB = chart('Same as 10 + ?', '9 + 4 = 10 + {y:?}', [
    ('What does 9 need?', '{b:9} needs {y:1} to make 10.', svg(118, frame(35, 34, bl(9) + ['y']) + tx(110, 24, '9 + 1 = 10', 20))),
    ('Take it away', 'Take {y:1} from {o:4}. {o:3} are left.', svg(118, dot(30, 46, '', YE, 15) + ''.join(dot(76 + i * 38, 46, '', O5, 15) for i in range(3)) + arr(30, 66, 30, 90) + tx(46, 108, 'to the 9', 15, RE) + tx(140, 98, f'4 {M} 1 = 3', 22, OR))),
    ('Write and check', 'Both sides make {y:13}. {g:✓}', svg(118, tx(110, 48, '9 + 4 = 13', 27) + tx(110, 92, '10 + 3 = 13', 27, BL)))],
    'Do not write 10 + 4. The 4 gave 1 to the 9.', '“9 + 4 is the same as 10 + 3.”')
GC = chart('Solve a word problem', 'Reem has {b:9 red beads}. Reem gets {o:6 blue beads}. {y:How many beads now?}', [
    ('Read and color', 'Color the {b:first amount} and the {o:second amount}. Draw a bar. Put {y:?} over the whole.', svg(118, '<rect x="10" y="50" width="120" height="36" fill="#CFE3FA" stroke="#222" stroke-width="1.6"/><rect x="130" y="50" width="80" height="36" fill="#FFDDBD" stroke="#222" stroke-width="1.6"/>' + tx(70, 76, '9', 24, BL) + tx(170, 76, '6', 24, OR) + brace(10, 210, 42))),
    ('Make 10 and add', '9 needs {y:1}. Split {o:6} into {y:1} and {o:5}.', svg(118, tx(46, 40, '9 +', 28) + bond(110, 30, 6, 1, 5, cw=OR, ca='#111', d=30, r=15, z=18) + tx(110, 112, '10 + 5 = 15', 20, BL))),
    ('Write the unit', 'The question asks for {y:beads}. {g:✓}', svg(118, hl(106, 40, 84, 38) + tx(76, 70, '15', 34) + tx(148, 69, 'beads', 26)))],
    'Do not stop at the number. Write 15 <b>beads</b>.', '“9 beads and 6 beads make 15 beads.”')

G1 = dict(grade='1', cls='g1', std='1.OA.C.6', title='Add by making 10', types=[
    dict(name='Make 10 to add', chart=GA, finish=[g1_add(9, 5, 1, True), g1_add(8, 4)], own=[g1_add(9, 7), g1_add(8, 6), g1_add(7, 4), g1_add(6, 7)]),
    dict(name='Same as 10 + ?', chart=GB, finish=[g1_same(8, 7, 1), g1_same(9, 6)], own=[g1_same(7, 8), g1_same(9, 3), g1_same(8, 3), g1_same(6, 5)]),
    dict(name='Solve a word problem', chart=GC, finish=[
        g1_word('There are {{b:{a} boys}} and {{o:{b} girls}} in the park. {{y:How many children in all?}}', 8, 7, 'children', 1),
        g1_word('Ali reads {a} pages. Then Ali reads {b} more pages. How many pages in all?', 9, 8, 'pages')],
        own=[g1_word('{a} cars are in the parking lot. {b} more cars come. How many cars are there now?', 7, 5, 'cars'), g1_word('Huda has {a} stickers. Huda gets {b} more stickers. How many stickers now?', 6, 8, 'stickers'),
             g1_word('{a} birds are in a tree. {b} more birds come. How many birds are there now?', 9, 9, 'birds'), g1_word('A bowl has {a} red apples and {b} green apples. How many apples in all?', 8, 3, 'apples')])],
    exit=[g1_add(8, 9), g1_word('Omar has {a} dates. Omar gets {b} more dates. How many dates now?', 9, 4, 'dates')])


# ------------------------------------------------------------------ Grade 2: add two numbers across a 10
def dg(n): return [n // 100, n // 10 % 10, n % 10]


def g2_tools(a, b): return [dict(k='column', op='+', a=a, b=b, mode='steps'), dict(k='base10', a=a, b=b, op='+'), dict(k='barmodel', mode='partwhole', whole='?', parts=[a, b], answer=a + b)]


def g2_cv(a, b):
    f = lambda n: f'{ones(n // 100, "hundred")}, {ones(n // 10 % 10, "ten")} and {ones(n % 10, "one")}'
    return ([f'Build {a}: {f(a)}.', f'Build {b}: {f(b)}.', 'Exchange 10 ones for 1 ten.', 'Count the hundreds, tens and ones.'], ['Draw an H T O chart.', f'Write {a} and {b} in the chart.', 'Add the ones, then the tens, then the hundreds.'])


def g2_how(a, b):
    (h, t, o), (h2, t2, o2) = dg(a), dg(b)
    assert o + o2 >= 10 and t + t2 + 1 < 10
    return [f'Add the ones: {o} + {o2} = [[{o + o2}]]', f'Add the tens: {t} + {t2} + {{r:1}} = [[{t + t2 + 1}]]', f'Add the hundreds: {h} + {h2} = [[{h + h2}]]']


def g2_say(a, b): return ('I add the ones first. / 10 ones make 1 ten.', f'{a} + {b} = [{a + b}].')


def g2_pic(a, b, first): 
    s = str((a + b) % 10)
    return svg(126, cols([str(a), str(b), '  ' + (s if first else ' ')], '+', x=60, under={1: '1'} if first else {}), 200)


def g2_add(a, b, done=0, pic=False):
    return Pn(f'{a} + {b} =', g2_how(a, b), a + b, g2_tools(a, b), g2_say(a, b), g2_cv(a, b), done=done, pic=g2_pic(a, b, done > 0) if pic else '')


def g2_right(who, a, b, c, done=0):
    ok = c == a + b
    assert ok or c == a + b - 10
    d = dg(a + b)
    return Pn(f'{who} says {a} + {b} = {c}. Is {who} right?', [f'Solve it yourself: {a} + {b} = [[{a + b}]]', 'Compare: the tens [[' + ('match' if ok else 'do not match') + ']].', 'Say why: [[w|' + ('My answer is the same.' if ok else f'{who} forgot the 1 ten.') + ']]'],
             (f'Yes. {a} + {b} = {a + b}.' if ok else f'No. {a} + {b} = {a + b}. {who} forgot to add the 1 ten.'), g2_tools(a, b),
             ('I solve it myself. / Then I compare.', f'{a} + {b} = [{a + b}]. / {who} is [{"right" if ok else "not right"}].'), g2_cv(a, b), q=True, done=done, pic=svg(126, cols([str(a), str(b), str(a + b)], '+', x=60, under={1: '1'}), 200) if done else '')


def g2_word(s, a, b, unit, done=0, pre=''):
    ans = f'{pre} {a + b}' if pre else f'{a + b} {unit}'
    return Pn(s.format(a=a, b=b), ['Read and color: draw a bar', f'Add: {a} + {b} = [[{a + b}]]', f'Write the unit: [[{ans}]]'], ans, g2_tools(a, b),
             ('I put 2 amounts together, / so I add.', f'{a} + {b} = [{a + b}]. / The answer is [{ans}].'), g2_cv(a, b), q=True, done=done, pic=wbar(str(a), str(b), a=a, b=b) if done else '')


HA = chart('Add in columns', '248 + 135', [
    ('Add the ones', '8 + 5 = 13. 13 is {r:1 ten} and 3 ones. Write {y:3}. Put the {r:1 ten} under the tens.', svg(126, cols(['248', '135', '  3'], '+', lit=(2,), under={1: '1'}) + tx(186, 98, '<tspan fill="#C0392B">1</tspan>3', 20) + arr(170, 98, 156, 98))),
    ('Add the tens', '4 + 3 = 7 tens. Add the {r:1 ten}: 7 + 1 = {y:8 tens}.', svg(126, cols(['248', '135', ' 83'], '+', lit=(1,), under={1: '1'}) + tx(186, 56, '4 + 3', 17) + tx(186, 78, '+ <tspan fill="#C0392B">1</tspan> = 8', 17))),
    ('Add the hundreds', '2 + 1 = {y:3 hundreds}. The answer is <b>383</b>. {g:✓}', svg(126, cols(['248', '135', '383'], '+', lit=(0,), under={1: '1'})))],
    'Do not write 13 in the ones. One box holds one digit.', '“13 ones make 1 ten and 3 ones.”')
HB = chart('Is it right?', 'Omar says 236 + 147 = 373.', [
    ('Solve it yourself', '6 + 7 = 13. Write 3. Put {r:1 ten} under the tens. 3 + 4 + {r:1} = 8.', svg(126, cols(['236', '147', '383'], '+', under={1: '1'}))),
    ('Compare', 'Look at each digit. The {y:tens} do not match.', svg(122, hl(116, 12, 30, 96, TT) + tx(44, 48, 'Omar', 18) + tx(44, 94, 'Me', 18) + tx(98, 50, '3', 28) + tx(131, 50, '7', 28, RE) + tx(164, 50, '3', 28) + tx(98, 96, '3', 28) + tx(131, 96, '8', 28, BL) + tx(164, 96, '3', 28) + tx(200, 74, '✗', 26, RE))),
    ('Say why', 'Find the step that went wrong. Omar did not add the {r:1 ten}.', svg(122, '<rect x="6" y="16" width="208" height="92" rx="8" fill="#FFF8DC" stroke="#999"/>' + tx(110, 42, 'No. 236 + 147 = 383.', 17, '#0D47A1') + tx(110, 68, 'Omar forgot to add', 17, '#0D47A1') + tx(110, 93, 'the 1 ten.', 17, '#0D47A1')))],
    'Do not only write “no”. Show the right answer and say why.', '“Omar is not right. Omar forgot the 1 ten.”')
HC = chart('Solve a word problem', 'A shop sells {b:126 pens} on Monday and {o:158 pens} on Tuesday. {y:How many in all?}', [
    ('Read and color', 'Color the {b:first amount} and the {o:second amount}. Draw a bar.', svg(122, '<rect x="10" y="54" width="88" height="38" fill="#CFE3FA" stroke="#222" stroke-width="1.6"/><rect x="98" y="54" width="112" height="38" fill="#FFDDBD" stroke="#222" stroke-width="1.6"/>' + tx(54, 81, '126', 22, BL) + tx(154, 81, '158', 22, OR) + brace(10, 210, 46))),
    ('Add', '{y:In all} means together, so we add. 6 + 8 = 14: {r:1 ten} and 4 ones.', svg(126, cols(['126', '158', '284'], '+', under={1: '1'}))),
    ('Write the unit', 'The question asks for {y:pens}. 130 + 160 = 290, and 284 is close. {g:✓}', svg(122, hl(112, 42, 66, 36) + tx(74, 71, '284', 32) + tx(145, 70, 'pens', 26)))],
    'Do not stop at the number. Write 284 <b>pens</b>.', '“126 pens and 158 pens make 284 pens.”')

G2 = dict(grade='2', cls='g2', std='2.NBT.B.7', title='Add two numbers (across a 10)', types=[
    dict(name='Add in columns', chart=HA, finish=[g2_add(327, 145, 1, True), g2_add(436, 218, 0, True)], own=[g2_add(154, 238), g2_add(509, 263), g2_add(627, 156), g2_add(345, 246)]),
    dict(name='Is it right?', chart=HB, finish=[g2_right('Nora', 418, 235, 643, 1), g2_right('Ali', 159, 326, 485)],
         own=[g2_right('Reem', 364, 217, 571), g2_right('Hamad', 245, 338, 583), g2_right('Sara', 506, 287, 783), g2_right('Yusuf', 428, 154, 582)]),
    dict(name='Solve a word problem', chart=HC, finish=[
        g2_word('A school has {{b:{a} boys}} and {{o:{b} girls}}. {{y:How many students in all?}}', 214, 238, 'students', 1),
        g2_word('Omar saves QR {a}. Then Omar saves QR {b} more. How much does Omar save in all?', 165, 127, '', 0, 'QR')],
        own=[g2_word('One book has {a} pages. Another book has {b} pages. How many pages in all?', 346, 129, 'pages'), g2_word('Rice has a mass of {a} g. Dates have a mass of {b} g. What is the total mass?', 525, 248, 'g'),
             g2_word('A bus travels {a} km. Then it travels {b} km. How far does it travel in all?', 317, 156, 'km'), g2_word('A farm has {a} brown hens and {b} white hens. How many hens in all?', 239, 224, 'hens')])],
    exit=[g2_add(273, 418), g2_word('A farm has {a} sheep and {b} goats. How many animals in all?', 135, 147, 'animals')])


# ------------------------------------------------------------------ Grade 3: a 2-digit number times a 1-digit number
def g3_tools(a, b, groups=None):
    return [dict(k='column', op='×', a=str(a), b=str(b), mode='steps'), dict(k='areamodel', a=b, b=a, split='place'), dict(k='barmodel', mode='equal', groups=b, each=a, total='?', answer=a * b)]


def g3_cv(a, b):
    t, o = divmod(a, 10)
    return ([f'Make {b} groups of {a}: {ones(t, "ten")} and {ones(o, "one")} in each.', 'Count the ones. Exchange 10 ones for 1 ten.', 'Count the tens.'], [f'Draw a box. Split {a} into {t * 10} and {o}.', f'Find {b} × {t * 10} and {b} × {o}.', 'Add the 2 parts.'])


def g3_how(a, b):
    t, o = divmod(a, 10); c = o * b // 10
    e = (a + 5) // 10 * 10
    return [f'Multiply the ones: {b} × {o} = [[{b * o}]]', f'Multiply the tens: {b} × {t} + {{r:{c}}} = [[{b * t + c}]]', f'Check: estimate {e} × {b} = [[{e * b}]]']


def g3_say(a, b): return ('I multiply the ones, / then the tens. / I add the extra tens.', f'{a} × {b} = [{a * b}].')


def g3_mul(a, b, done=0, pic=False):
    c, o = divmod(a % 10 * b, 10); assert c
    p = svg(126, cols([f' {a}', f'  {b}', '  ' + (str(o) if done else ' ')], under={1: str(c)} if done else {}, x=60), 200) if pic else ''
    return Pn(f'{a} × {b} =', g3_how(a, b), a * b, g3_tools(a, b), g3_say(a, b), g3_cv(a, b), done=done, pic=p)


def g3_right(who, a, b, c, done=0):
    ok = c == a * b; k = a % 10 * b // 10
    assert ok or (a * b - c) % 10 == 0
    lost = (a * b - c) // 10
    why = 'My answer is the same.' if ok else (f'{who} forgot the {k} ten{"s" if k > 1 else ""}.' if lost == k else f'{who} did not add all {k} tens.' if k > 1 else f'{who} forgot the 1 ten.')
    return Pn(f'{who} says {a} × {b} = {c}. Is {who} right?', [f'Solve it yourself: {a} × {b} = [[{a * b}]]', 'Compare each digit: they [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{why}]]'],
             f'Yes. {a} × {b} = {a * b}.' if ok else f'No. {a} × {b} = {a * b}. {why}', g3_tools(a, b), ('I solve it myself. / Then I compare.', f'{a} × {b} = [{a * b}]. / {who} is [{"right" if ok else "not right"}].'), g3_cv(a, b), q=True, done=done, pic=svg(126, cols([f' {a}', f'  {b}', f'{a * b:3d}'], under={1: str(k)} if k else {}, x=60), 200) if done else '')


def g3_word(s, each, n, unit, done=0, pre=''):
    ans = f'{pre} {each * n}' if pre else f'{each * n} {unit}'
    return Pn(s.format(e=each, n=n), ['Read and color: draw a bar', f'Multiply: {each} × {n} = [[{each * n}]]', f'Write the unit: [[{ans}]]'], ans, g3_tools(each, n),
             ('The groups are equal, / so I multiply.', f'{each} × {n} = [{each * n}]. / The answer is [{ans}].'), g3_cv(each, n), q=True, done=done, pic=gbar(n, str(each), f'{n} ' + s.split('{n} ')[1].split('}')[0]) if done else '')


IA = chart('Multiply with the short method', '43 × 7', [
    ('Multiply the ones', '7 × 3 = 21. 21 is {r:2 tens} and 1 one. Write {y:1}. Put the {r:2 tens} under the tens.', svg(128, cols([' 43', '  7', '  1'], lit=(2,), under={1: '2'}) + '<path d="M146 70 Q176 58 148 40" fill="none" stroke="#C0392B" stroke-width="2.4"/><path d="M145 38 l11 1 l-6 8 z" fill="#C0392B"/>' + tx(184, 98, '<tspan fill="#C0392B">2</tspan>1', 20) + arr(168, 98, 155, 98))),
    ('Multiply the tens', '7 × 4 tens = 28 tens. Add the {r:2 tens}: 28 + 2 = {y:30 tens}. Write 30.', svg(128, cols([' 43', '  7', '301'], lit=(1,), under={1: '2'}) + arr(124, 60, 108, 47) + tx(186, 58, '28 + <tspan fill="#C0392B">2</tspan>', 17) + tx(186, 79, '= 30', 17))),
    ('Check: estimate', '43 is close to {y:40}. 301 is close to 280, so it makes sense. {g:✓}', svg(128, tx(110, 48, '40 × 7 = 280', 25, '#0D47A1') + tx(110, 92, '43 × 7 = 301', 25)))],
    'Do not forget the 2 tens. 28 + <b>2</b> = 30.', '“7 × 3 = 21. 7 × 4 tens = 28 tens. Add 2 tens.”')
IB = chart('Is it right?', 'Omar says 26 × 4 = 84.', [
    ('Solve it yourself', '4 × 6 = 24. Write 4. Put {r:2 tens} under the tens. 4 × 2 tens = 8 tens. 8 + {r:2} = 10 tens.', svg(128, cols([' 26', '  4', '104'], under={1: '2'}))),
    ('Compare each digit', 'The ones match. The {y:colored digits} do not match.', svg(128, hl(64, 14, 62, 96, TT) + tx(46, 48, 'Omar', 18) + tx(46, 96, 'Me', 18) + tx(111, 50, '8', 28, RE) + tx(142, 50, '4', 28) + tx(80, 98, '1', 28, BL) + tx(111, 98, '0', 28, BL) + tx(142, 98, '4', 28) + tx(180, 74, '✗', 26, RE))),
    ('Say why', 'Find the step that went wrong. Omar wrote 8 tens and did not add the {r:2 tens}.', svg(128, '<rect x="6" y="20" width="208" height="92" rx="8" fill="#FFF8DC" stroke="#999"/>' + tx(110, 46, 'No. 26 × 4 = 104.', 18, '#0D47A1') + tx(110, 72, 'Omar forgot to add', 18, '#0D47A1') + tx(110, 97, 'the 2 tens.', 18, '#0D47A1')))],
    'Do not only write “no”. Show the right answer and say why.', '“Omar is not right. Omar forgot the 2 tens.”')
IC = chart('Solve a word problem', 'There are {o:5 bags}. Each bag has {b:23 dates}. {y:How many dates in all?}', [
    ('Read and color', 'Color the {o:groups} and {b:how many in each group}. Draw a bar with 5 equal parts.', svg(128, ''.join(f'<rect x="{10 + i * 40}" y="52" width="40" height="34" fill="#CFE3FA" stroke="#222" stroke-width="1.6"/>' + tx(30 + i * 40, 76, '23', 19, BL) for i in range(5)) + brace(10, 210, 44) + tx(110, 112, '5 bags', 17, OR))),
    ('Multiply', 'The groups are equal, so we multiply. 5 × 3 = 15. 5 × 2 tens = 10 tens. 10 + {r:1} = 11 tens.', svg(128, cols([' 23', '  5', '115'], under={1: '1'}))),
    ('Write the unit', 'The question asks for {y:dates}. 20 × 5 = 100, and 115 is close. {g:✓}', svg(128, hl(108, 42, 76, 34) + tx(70, 70, '115', 30) + tx(146, 69, 'dates', 26)))],
    'Do not add 23 + 5. There are 5 <b>groups</b> of 23.', '“5 bags of 23 dates make 115 dates in all.”')

G3 = dict(grade='3', cls='g3', std='3.NBT.A.3 · 4.NBT.B.5', title='Multiply a 2-digit number by a 1-digit number', types=[
    dict(name='Multiply', chart=IA, finish=[g3_mul(27, 5, 1, True), g3_mul(46, 3, 0, True)], own=[g3_mul(63, 4), g3_mul(38, 7), g3_mul(79, 8), g3_mul(96, 9)]),
    dict(name='Is it right?', chart=IB, finish=[g3_right('Ali', 37, 6, 182, 1), g3_right('Huda', 45, 3, 135)],
         own=[g3_right('Noor', 52, 6, 302), g3_right('Hamad', 64, 3, 192), g3_right('Ali', 58, 4, 232), g3_right('Mariam', 73, 5, 355)]),
    dict(name='Solve a word problem', chart=IC, finish=[
        g3_word('A school buys {{o:{n} boxes}}. Each box holds {{b:{e} pens}}. {{y:How many pens in all?}}', 36, 7, 'pens', 1),
        g3_word('There are {n} buses. Each bus has {e} seats. How many seats in all?', 48, 4, 'seats')],
        own=[g3_word('A ticket costs QR {e}. Yusuf buys {n} tickets. How much does Yusuf pay?', 35, 6, '', 0, 'QR'), g3_word('Sara reads {e} pages every day. How many pages does Sara read in {n} days?', 28, 8, 'pages'),
             g3_word('One shelf holds {e} books. There are {n} shelves. How many books are there in all?', 24, 6, 'books'), g3_word('One box has {e} eggs. How many eggs are in {n} boxes?', 45, 3, 'eggs')])],
    exit=[g3_mul(58, 4), g3_mul(74, 6)])


# ------------------------------------------------------------------ Grade 4: add fractions (one denominator is a multiple of the other)
def fp(s): n, d = s.split('/'); return int(n), int(d)


def g4_tools(s, t, miss=False):
    (a, b), (c, d) = fp(s), fp(t)
    D = max(b, d); x, y = a * D // b, c * D // d
    lines = sorted({b, d})
    return [dict(k='numberline', **{'from': 0}, to=1, den=D, labels='ends', marks=[dict(at=f'{x}/{D}')], jumps=[[f'{x}/{D}', f'{x + y}/{D}', f'+{y}/{D}']]),
            dict(k='fractionlines', dens=lines, to=1), dict(k='fractionbar', den=D, shaded=x + y)]


def g4_parts(s, t):
    (a, b), (c, d) = fp(s), fp(t)
    D = max(b, d); k = D // min(b, d); assert D % b == 0 and D % d == 0 and k > 1
    x, y = a * D // b, c * D // d
    assert F(a, b) + F(c, d) == F(x + y, D) < 1
    small = (s, f'{x}/{D}', b) if b < d else (t, f'{y}/{D}', d)
    return D, k, x, y, small


def g4_cv(s, t):
    D, k, x, y, _ = g4_parts(s, t)
    return ([f'Make a bar with {D} equal parts.', f'Color {x} parts for {s}.', f'Color {y} more parts for {t}. Count all the colored parts.'], [f'Draw a bar with {D} equal parts.', f'Shade {x} parts blue and {y} parts orange.', 'Count the shaded parts.'])


def g4_add(s, t, done=0):
    D, k, x, y, (f, g, b) = g4_parts(s, t)
    return Pn(f'{s} + {t} =', [f'Look: {b} × [[{k}]] = {D}', f'Change: {f} = [[{g}]]', f'Add: [[{x}/{D}]] + [[{y}/{D}]] = [[{x + y}/{D}]]' if not done else f'Add: {x}/{D} + {y}/{D} = [[{x + y}/{D}]]'], f'{x + y}/{D}', g4_tools(s, t),
             ('I make the denominators the same. / Then I add the numerators.', f'{x}/{D} + {y}/{D} = [{x + y}/{D}].'), g4_cv(s, t), done=done)


def g4_miss(known, tot, first=True, done=0):
    (a, b), (c, D) = fp(known), fp(tot); x = a * D // b; r = c - x
    assert F(a, b) + F(r, D) == F(c, D) and D > b
    ans = f'{r}/{D}'
    pr = f'{known} + ___ = {tot}' if first else f'___ + {known} = {tot}'
    return Pn(pr, [f'Change: {known} = [[{x}/{D}]]', f'Find the rest: {tot} {M} {x}/{D} = [[{ans}]]', f'Check: {x}/{D} + [[{ans}]] = {tot}'], ans,
             [dict(k='numberline', **{'from': 0}, to=1, den=D, labels='ends', marks=[dict(at=f'{x}/{D}'), dict(at=tot)], jumps=[[f'{x}/{D}', tot, f'+{ans}']]), dict(k='fractionlines', dens=[b, D], to=1), dict(k='fractionbar', den=D, shaded=c)],
             ('I change to the same denominator. / Then I find the part that is missing.', f'{x}/{D} + [{ans}] = {tot}.'), ([f'Make a bar with {D} equal parts.', f'Color {c} parts: the whole, {tot}.', f'Cover {x} of them: {known}. Count the parts that are left.'], [f'Draw a bar with {D} equal parts.', f'Shade {x} parts for {known}.', f'Shade more parts until you have {c}. Count them.']), done=done)


def fbar(f, t):
    (a, b), (c, d) = fp(f), fp(t); k = max(62, min(138, 200 * F(a, b) / (F(a, b) + F(c, d)))); k = float(k)
    return svg(92, f'<rect x="10" y="40" width="{k:.1f}" height="46" fill="{LB}" stroke="#222" stroke-width="1.6"/><rect x="{10 + k:.1f}" y="40" width="{200 - k:.1f}" height="46" fill="{LO}" stroke="#222" stroke-width="1.6"/>' + fr(10 + k / 2, 63, a, b, 18, BL) + fr(110 + k / 2, 63, c, d, 18, OR) + brace(10, 210, 36))


def g4_word(s, f, t, unit, done=0):
    D, k, x, y, (sm, g, b) = g4_parts(f, t); ans = f'{x + y}/{D} {unit}'
    return Pn(s.replace('{f}', f).replace('{t}', t), ['Read and color: draw a bar', f'Add: {x}/{D} + {y}/{D} = [[{x + y}/{D}]]' if done else f'Add: [[w|{x}/{D} + {y}/{D} = {x + y}/{D}]]', f'Write the unit: [[{ans}]]'], ans, g4_tools(f, t),
             ('I put 2 amounts together, / so I add.', f'{x}/{D} + {y}/{D} = [{x + y}/{D}]. / The answer is [{ans}].'), g4_cv(f, t), q=True, done=done, pic=fbar(f, t) if done else '')


b_ = parts
JA = chart('Add fractions', '1/2 + 1/6', [
    ('Look', 'The denominators must be {y:the same}. 2 {r:× 3} = 6, so change 1/2.', svg(150, fr(70, 34, 1, 2, 28, BL, None, YE) + tx(110, 44, '+', 26) + fr(150, 34, 1, 6, 28, OR, None, YE) + b_(20, 80, 180, 24, 2, bl(1)) + b_(20, 112, 180, 24, 6, og(1)))),
    ('Change', 'Multiply top <b>and</b> bottom by {r:3}. The blue amount stays the same.', svg(164, '<g transform="translate(0 14)">' + fr(58, 52, 1, 2, 26, BL) + tx(110, 61, '=', 26) + fr(162, 52, 3, 6, 26, BL, LB, YE) + arc(68, 152, 22, True, '× 3') + arc(68, 152, 82, False, '× 3') + b_(20, 126, 180, 24, 6, bl(3)) + '</g>')),
    ('Add', '{b:3 parts} and {o:1 part} make 4 parts. They are still sixths: {y:6 stays 6}.', svg(150, fr(36, 48, 3, 6, 28, BL, LB, YE) + tx(73, 58, '+', 26) + fr(110, 48, 1, 6, 28, OR, LO, YE) + tx(147, 58, '=', 26) + fr(184, 48, 4, 6, 28, '#111', None, YE) + b_(20, 116, 180, 24, 6, bl(3) + og(1)) + tx(110, 108, '3 + 1 = 4', 17, '#0D47A1')))],
    'Do not add the denominators. 1/2 + 1/6 is <b>not</b> 2/8.', '“Make sixths. 3/6 + 1/6 = 4/6.”')
JB = chart('Find the missing fraction', '1/4 + {o:?} = 8/12', [
    ('Change', 'We need {y:twelfths}. 4 {r:× 3} = 12. Multiply top and bottom by 3.', svg(140, '<g transform="translate(0 14)">' + fr(58, 52, 1, 4, 26, BL) + tx(110, 61, '=', 26) + fr(162, 52, 3, 12, 26, BL, LB, YE) + arc(68, 148, 22, True, '× 3') + arc(68, 148, 82, False, '× 3') + '</g>')),
    ('Find the rest', 'The whole is 8 parts. We have {b:3 parts}. {o:5 parts} are missing.', svg(112, b_(5, 8, 210, 26, 12, bl(3) + og(5)) + tx(31, 28, '3', 17) + tx(101, 28, '?', 17) + fr(38, 72, 8, 12, 24) + tx(74, 80, M, 24) + fr(110, 72, 3, 12, 24, BL, LB) + tx(146, 80, '=', 24) + fr(182, 72, 5, 12, 24, OR, LO))),
    ('Check', 'Add the two parts. Do you get 8/12? {g:Yes ✓}', svg(112, fr(36, 56, 3, 12, 26, BL, LB) + tx(73, 65, '+', 26) + fr(110, 56, 5, 12, 26, OR, LO) + tx(147, 65, '=', 26) + fr(184, 56, 8, 12, 26)))],
    f'Do not write 8/12 {M} 1/4 = 7/8. Make the denominators the same first.', '“I have 3/12. I need 5/12 more to make 8/12.”')
JC = chart('Solve a word problem', 'Ali drinks {b:1/2 L} of water. Then Ali drinks {o:1/4 L}. {y:How much in all?}', [
    ('Read and color', 'Color the {b:first amount} and the {o:second amount}. Draw a bar. Put {y:?} over the whole.', svg(112, '<rect x="10" y="40" width="130" height="44" fill="#CFE3FA" stroke="#222" stroke-width="1.6"/><rect x="140" y="40" width="65" height="44" fill="#FFDDBD" stroke="#222" stroke-width="1.6"/>' + fr(75, 62, 1, 2, 17, BL) + fr(172, 62, 1, 4, 17, OR) + brace(10, 205, 34))),
    ('Add', 'We put 2 amounts together, so we add. Change 1/2: top and bottom {r:× 2}.', svg(112, fr(62, 28, 1, 2, 22, BL, LB) + tx(94, 36, '+', 22) + fr(126, 28, 1, 4, 22, OR, LO) + fr(62, 84, 2, 4, 22, BL, LB) + tx(94, 92, '+', 22) + fr(126, 84, 1, 4, 22, OR, LO) + tx(158, 92, '=', 22) + fr(190, 84, 3, 4, 22) + f'<path d="M42 30 C26 46 26 64 40 78" fill="none" stroke="{RE}" stroke-width="2.4"/><path d="M43 82 l-11 -2 l7 -8 z" fill="{RE}"/>' + tx(13, 61, '× 2', 17, RE))),
    ('Write the unit', 'The question asks for water, so write {y:L}. 3/4 is more than 1/2, so it makes sense. {g:✓}', svg(112, fr(88, 54, 3, 4, 32) + hl(116, 38, 28, 32) + tx(130, 65, 'L', 30)))],
    'Do not stop at the number. Write 3/4 <b>L</b>.', '“1/2 L and 1/4 L make 3/4 L in all.”')

G4 = dict(grade='4', cls='g4', std='4.NF.B.3', title='Add fractions within 1', types=[
    dict(name='Add', chart=JA, finish=[g4_add('1/3', '2/9', 1), g4_add('1/5', '3/10')], own=[g4_add('1/2', '3/8'), g4_add('2/3', '1/12'), g4_add('4/15', '2/5'), g4_add('3/4', '3/16')]),
    dict(name='Missing fraction', chart=JB, finish=[g4_miss('1/2', '9/10', True, 1), g4_miss('1/3', '8/9', False)], own=[g4_miss('1/4', '7/8'), g4_miss('2/5', '11/15', False), g4_miss('3/5', '14/15'), g4_miss('1/6', '11/12', False)]),
    dict(name='Solve a word problem', chart=JC, finish=[
        g4_word('Noor reads {b:{f}} of a book. Then Noor reads {o:{t}} of it. {y:How much in all?}', '1/2', '3/10', 'of the book', 1),
        g4_word('Hamad walks {f} km. Then Hamad walks {t} km. How far in all?', '2/5', '7/15', 'km')],
        own=[g4_word('A pitcher has {f} L of juice. Mariam adds {t} L. How much juice is there now?', '1/3', '5/12', 'L'), g4_word('Omar paints {f} of a wall. Then Omar paints {t} of it. How much of the wall is painted?', '1/6', '7/12', 'of the wall'),
             g4_word('Sara uses {f} kg of rice. Then Sara uses {t} kg. How much rice does Sara use in all?', '1/4', '5/8', 'kg'), g4_word('Khalid fills {f} of a tank. Then Khalid fills {t} more. How much of the tank is full?', '3/10', '2/5', 'of the tank')])],
    exit=[g4_add('2/5', '4/15'), g4_add('5/16', '1/2')])


# ------------------------------------------------------------------ Grade 5: decimals times whole numbers
def dec(n, p): s = f'{n:0{p + 1}d}'; return s[:-p] + '.' + s[-p:] if p else s


def g5_tools(a, p, b, fact=False):
    s = dec(a, p)
    if fact:
        third = dict(k='pvchart', cols=['T', 'O', 't', 'h'][1 if a < 10 ** (p + 1) else 0:2 + p], digits=s)
    else:        # b equal jumps on a number line
        top, at = a * b / 10 ** p, [float(dec(a * i, p)) for i in range(b + 1)]
        st = next(x for x in (1, 2, 4, 5, 10) if top / x <= 13)
        third = dict(k='numberline', **{'from': 0}, to=st * int(top // st + 1), step=st, decimals=p, jumps=[[at[i], at[i + 1], s] for i in range(b)])
    return [dict(k='column', op='×', a=s, b=b, mode='steps'), third, dict(k='barmodel', mode='equal', groups=b, each=float(s), total='?', answer=float(dec(a * b, p)))]


def g5_cv(a, p, b):
    s, nm = dec(a, p), ['one', 'tenth', 'hundredth']
    ds = [(a // 10 ** (p - i) % (10 if i else 1000), nm[i]) for i in range(p + 1)]
    f = ' and '.join(ones(n, w) for n, w in ds if n)
    return ([f'Build {s} with place value counters: {f}.', f'Make {b} equal groups.', 'Exchange 10 of a kind for 1 of the next kind.'], [f'Draw a bar with {b} equal parts.', f'Write {s} in each part.', f'Find the total of the {b} parts.'])


def carry(a, b):
    h, t, o = a % 10 * b, a // 10 % 10 * b, a // 100 * b
    return h, h // 10, t, t + h // 10, (t + h // 10) // 10, o, o + (t + h // 10) // 10


def g5_col(a, b, n=3, lit=(), x=27):
    h, c1, t, t1, c2, o, o1 = carry(a, b); r = f'{o1:2d}'
    res = [' ', ' ', '.', ' ', ' ']
    if n > 0: res[4] = str(h % 10)
    if n > 1: res[3] = str(t1 % 10)
    if n > 2: res[0], res[1] = r[0], r[1]
    s = dec(a, 2)
    u = {}
    if n > 0 and c1: u[3] = str(c1)
    if n > 1 and c2: u[1] = str(c2)
    return cols([' ' + s, '    ' + str(b), res], names='TO.th', x=x, s=29, lit=lit, under=u)


def g5_mul(a, b, done=0, pic=False):
    h, c1, t, t1, c2, o, o1 = carry(a, b); s = dec(a, 2); r = dec(a * b, 2)
    assert a * b % 10 and c1 and c2
    U = lambda n, w: f'{n} {w}' + ('' if n == 1 else 's')
    p = svg(126, g5_col(a, b, done, x=44), 200) if pic else ''
    return Pn(f'{s} × {b} =', [f'Hundredths: {b} × {a % 10} = [[{h}]]', f'Tenths: {b} × {a // 10 % 10} + {{r:{c1}}} = [[{t1}]]', f'Ones: {b} × {a // 100} + {{r:{c2}}} = [[{o1}]]. Check: {round(a / 100)} × {b} = [[{round(a / 100) * b}]]'], r, g5_tools(a, 2, b),
             ('I start with the hundredths. / I keep the decimal point in line.', f'{s} × {b} = [{r}].'), g5_cv(a, 2, b), done=done, pic=p)


def g5_fact(n, b, p, done=0):
    s, w = dec(n, p), n * b; r = dec(w, p); d = 10 ** p; W = f'{w:,}'
    e = round(n / d) if n > d else None
    return Pn(f'{n} × {b} = {W}<br>Find {s} × {b}.', [f'Compare: {n} ÷ [[{d}]] = {s}', f'Do the same: {W} ÷ {{r:{d}}} = [[{r}]]', (f'Check: estimate {e} × {b} = [[{e * b}]]' if e else f'Check: estimate: is it less than {b}? [[Yes]]')], r, g5_tools(n, p, b, True),
             (f'{s} is {n} divided by {d}. / So I divide the answer by {d}.', f'{s} × {b} = [{r}].'), g5_cv(n, p, b), done=done, q='m')


def g5_word(s, a, p, b, unit, done=0, pre=''):
    d, r = dec(a, p), dec(a * b, p); ans = f'{pre} {r}' if pre else f'{r} {unit}'
    return Pn(s.format(e=d, n=b), ['Read and color: draw a bar', f'Multiply: {d} × {b} = [[{r}]]', f'Write the unit: [[{ans}]]'], ans, g5_tools(a, p, b),
             ('The groups are equal, / so I multiply.', f'{d} × {b} = [{r}]. / The answer is [{ans}].'), g5_cv(a, p, b), q=True, done=done, pic=gbar(b, d, f'{b} ' + s.split('{n} ')[1].split('}')[0]) if done else '')


LA = chart('Multiply in columns', '3.46 × 4', [
    ('Hundredths', '4 × 6 = 24 hundredths. That is {r:2 tenths} and 4 hundredths. Write {y:4}.', svg(126, g5_col(346, 4, 1, (4,)) + tx(192, 98, '<tspan fill="#C0392B">2</tspan>4', 19) + arr(177, 98, 160, 98))),
    ('Tenths', '4 × 4 = 16. Add the {r:2}: 18 tenths. That is {r:1 one} and 8 tenths. Write {y:8}.', svg(126, g5_col(346, 4, 2, (3,)) + tx(190, 56, '16 + <tspan fill="#C0392B">2</tspan>', 16) + tx(190, 77, '= <tspan fill="#C0392B">1</tspan>8', 16))),
    ('Ones', '4 × 3 = 12. Add the {r:1}: {y:13 ones}. The point stays in line. 3 × 4 = 12 is close. {g:✓}', svg(126, hl(84.5, 22, 13, 84) + g5_col(346, 4, 3) + tx(190, 56, '12 + <tspan fill="#C0392B">1</tspan>', 16) + tx(190, 77, '= 13', 16)))],
    'Do not lose the point. 3.46 × 4 is <b>not</b> 1,384.', '“3 × 4 is 12, so 13.84 makes sense.”')
LB_ = chart('Use a fact you know', '24 × 3 = 72. Find 2.4 × 3.', [
    ('Compare', '{b:24} became {b:2.4}. It was divided by {r:10}.', svg(122, tx(54, 74, '24', 34, BL) + tx(166, 74, '2.4', 34, BL) + arc(62, 156, 40, True, '÷ 10') + tx(110, 112, '24 ÷ 10 = 2.4', 20))),
    ('Do the same', 'Divide {o:72} by {r:10} too. The digits move 1 place to the right.', svg(122, tx(54, 74, '72', 34, OR) + tx(166, 74, '7.2', 34, OR) + arc(62, 156, 40, True, '÷ 10') + tx(110, 112, '72 ÷ 10 = 7.2', 20))),
    ('Check: estimate', '2.4 is close to {y:2}. 2 × 3 = 6, and 7.2 is close to 6. {g:✓}', svg(122, tx(110, 50, '2 × 3 = 6', 26, '#0D47A1') + tx(110, 94, '2.4 × 3 = 7.2', 26)))],
    'Do not multiply by 10. 2.4 × 3 is <b>not</b> 720.', '“I divide 24 by 10, so I divide 72 by 10.”')
LC = chart('Solve a word problem', 'There are {o:4 boxes}. Each box has a mass of {b:2.36 kg}. {y:What is the total mass?}', [
    ('Read and color', 'Color the {o:groups} and {b:how much in each group}. Draw a bar with 4 equal parts.', svg(122, ''.join(f'<rect x="{10 + i * 50}" y="50" width="50" height="34" fill="#CFE3FA" stroke="#222" stroke-width="1.6"/>' + tx(35 + i * 50, 74, '2.36', 19, BL) for i in range(4)) + brace(10, 210, 42) + tx(110, 110, '4 boxes', 17, OR))),
    ('Multiply', 'The groups are equal, so we multiply. Start with the {y:hundredths}.', svg(126, g5_col(236, 4, 3, x=50))),
    ('Write the unit', 'The question asks for mass, so write {y:kg}. 2 × 4 = 8, and 9.44 is close. {g:✓}', svg(122, hl(126, 40, 46, 38) + tx(84, 70, '9.44', 32) + tx(149, 69, 'kg', 27)))],
    'Do not stop at the number. Write 9.44 <b>kg</b>.', '“4 boxes of 2.36 kg make 9.44 kg.”')

G5 = dict(grade='5', cls='g5', std='5.NBT.B.7', title='Multiply decimals by integers', types=[
    dict(name='Multiply in columns', chart=LA, finish=[g5_mul(237, 4, 1, True), g5_mul(526, 3 + 3, 0, True)], own=[g5_mul(164, 7), g5_mul(635, 3), g5_mul(478, 6), g5_mul(742, 8)]),
    dict(name='Use a fact you know', chart=LB_, finish=[g5_fact(43, 5, 1, 1), g5_fact(162, 4, 2)], own=[g5_fact(36, 7, 1), g5_fact(128, 3, 2), g5_fact(204, 8, 1), g5_fact(57, 6, 2)]),
    dict(name='Solve a word problem', chart=LC, finish=[
        g5_word('Huda uses {{o:{n} ribbons}}. Each ribbon is {{b:{e} m}} long. {{y:How many meters in all?}}', 145, 2, 3, 'm', 1),
        g5_word('A juice costs QR {e}. Ali buys {n} juices. How much does Ali pay?', 675, 2, 3, '', 0, 'QR')],
        own=[g5_word('A car uses {e} L of fuel every day. How much fuel does it use in {n} days?', 56, 1, 7, 'L'), g5_word('One book has a mass of {e} kg. What is the mass of {n} books?', 48, 2, 6, 'kg'),
             g5_word('Sara runs {e} km every day. How far does Sara run in {n} days?', 325, 2, 5, 'km'), g5_word('A ticket costs QR {e}. Omar buys {n} tickets. How much does Omar pay?', 1225, 2, 3, '', 0, 'QR')])],
    exit=[g5_mul(453, 6), g5_word('One bottle holds {e} L. How much do {n} bottles hold?', 135, 2, 5, 'L')])

LESSONS = {
    'k-addition-add-together': K,
    'g1-add-by-making-10': G1,
    'g2-add-two-numbers-across-a-10': G2,
    'g3-multiply-a-2-digit-number-by-a-1-digit-number': G3,
    'g4-add-fractions-within-1': G4,
    'g5-multiply-decimals-by-integers': G5,
}


# ------------------------------------------------------------------ the skill pages (skill.py): new problems for each type
def skill_more():
    return {
        'k-addition-add-together': [
            [k_add(a, b) for a, b in ((2, 2), (5, 1), (3, 4), (6, 4), (4, 1), (5, 5), (8, 1), (3, 6), (1, 7), (4, 3))],
            [k_word('{a} brown dogs. {b} black dogs. How many dogs in all?', 3, 3, 'dogs'), k_word('{a} green leaves. {b} yellow leaves. How many leaves in all?', 5, 3, 'leaves'),
             k_word('{a} big shells. {b} small shells. How many shells in all?', 4, 6, 'shells'), k_word('{a} red blocks. {b} blue blocks. How many blocks in all?', 7, 1, 'blocks'),
             k_word('{a} dates on a plate. {b} dates in a cup. How many dates in all?', 2, 3, 'dates')]],
        'g1-add-by-making-10': [
            [g1_add(a, b) for a, b in ((9, 3), (8, 8), (7, 6), (9, 8), (8, 5), (6, 6), (7, 9), (9, 2))],
            [g1_same(a, b) for a, b in ((9, 5), (8, 6), (7, 5), (9, 9), (8, 4), (6, 7), (7, 7))],
            [g1_word('{a} children are on a bus. {b} more children get on. How many children are on the bus now?', 9, 7, 'children'), g1_word('Noor picks {a} flowers. Then Noor picks {b} more. How many flowers does Noor have?', 7, 6, 'flowers'),
             g1_word('A box has {a} red pens and {b} blue pens. How many pens in all?', 8, 8, 'pens'), g1_word('Saad has {a} shells. Saad finds {b} more shells. How many shells now?', 6, 5, 'shells')]],
        'g2-add-two-numbers-across-a-10': [
            [g2_add(a, b) for a, b in ((236, 145), (418, 327), (153, 629), (507, 264), (345, 238), (729, 156), (264, 217), (638, 144))],
            [g2_right('Omar', 327, 248, 565), g2_right('Huda', 436, 129, 565), g2_right('Saad', 219, 354, 573), g2_right('Noor', 508, 176, 674)],
            [g2_word('A shop has {a} red balloons and {b} blue balloons. How many balloons in all?', 128, 246, 'balloons'), g2_word('A plane flies {a} km. Then it flies {b} km. How far does it fly in all?', 435, 328, 'km'),
             g2_word('A bag costs QR {a}. A coat costs QR {b}. How much do they cost in all?', 126, 257, '', 0, 'QR'), g2_word('A garden has {a} tomato plants and {b} bean plants. How many plants in all?', 319, 146, 'plants')]],
        'g3-multiply-a-2-digit-number-by-a-1-digit-number': [
            [g3_mul(a, b) for a, b in ((34, 5), (47, 3), (26, 8), (85, 6), (59, 4), (72, 7), (68, 9), (93, 5), (48, 6), (39, 8))],
            [g3_right('Omar', 46, 4, 164), g3_right('Reem', 57, 3, 171), g3_right('Saad', 83, 6, 488), g3_right('Sara', 29, 7, 203)],
            [g3_word('A farm has {n} fields. Each field has {e} trees. How many trees in all?', 56, 4, 'trees'), g3_word('Omar runs {e} minutes every day. How many minutes does Omar run in {n} days?', 25, 7, 'minutes'),
             g3_word('A shirt costs QR {e}. A coach buys {n} shirts. How much does the coach pay?', 47, 8, '', 0, 'QR'), g3_word('A hall has {n} rows. Each row has {e} chairs. How many chairs in all?', 18, 9, 'chairs')]],
        'g4-add-fractions-within-1': [
            [g4_add(s, t) for s, t in (('1/2', '1/4'), ('2/3', '1/6'), ('1/4', '5/12'), ('3/10', '3/5'), ('5/12', '1/3'), ('1/2', '5/14'), ('3/8', '1/4'), ('2/7', '5/14'))],
            [g4_miss('1/2', '7/8'), g4_miss('1/3', '5/6', False), g4_miss('2/3', '11/12'), g4_miss('3/4', '15/16', False), g4_miss('1/5', '7/10'), g4_miss('3/7', '13/14', False)],
            [g4_word('Reem uses {f} m of ribbon. Then Reem uses {t} m. How much ribbon does Reem use in all?', '1/5', '7/10', 'm'), g4_word('Ali eats {f} of a pizza. Huda eats {t} of it. How much of the pizza do they eat?', '1/4', '3/8', 'of the pizza'),
             g4_word('A farmer plants {f} of a field with dates. The farmer plants {t} of it with corn. How much of the field is planted?', '2/3', '2/9', 'of the field'), g4_word('Saad runs {f} km. Then Saad runs {t} km. How far does Saad run in all?', '1/2', '5/12', 'km')]],
        'g5-multiply-decimals-by-integers': [
            [g5_mul(a, b) for a, b in ((246, 3), (357, 4), (589, 2), (468, 7), (873, 6), (694, 8), (756, 9), (365, 3))],
            [g5_fact(42, 6, 1), g5_fact(135, 7, 2), g5_fact(306, 4, 1), g5_fact(68, 3, 2), g5_fact(214, 5, 2), g5_fact(75, 9, 1)],
            [g5_word('A plank is {e} m long. How long are {n} planks end to end?', 235, 2, 4, 'm'), g5_word('A bag of rice has a mass of {e} kg. What is the mass of {n} bags?', 25, 1, 9, 'kg'),
             g5_word('A sandwich costs QR {e}. Noor buys {n} sandwiches. How much does Noor pay?', 1475, 2, 6, '', 0, 'QR'), g5_word('A tap fills {e} L every minute. How much water does it fill in {n} minutes?', 84, 1, 8, 'L')]]}
OWN = dict(LESSONS)      # build.py adds the other files to LESSONS
def lessons(): return OWN
