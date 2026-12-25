"""Mastery Practice, Grade 2: word problems with bars (4 lessons): longer by, shorter by, 1 step, 2 steps."""
import re
from gf_kit import *
from content import P

TINT = {'b': (LB, BL), 'o': (LO, OR), 'r': (OO, RE)}
def paint(t, V, c):
    """put the numbers V = {letter: (number, color)} in a story, with their units, in color if c"""
    return re.sub(r'(QR )?\{(\w)\}( (?:cm|m)\b)?', lambda m: (lambda v: f'{{{V[m[2]][1]}:{v}}}' if c else v)((m[1] or '') + str(V[m[2]][0]) + (m[3] or '')), t)


# ------------------------------------------------------------------ longer and shorter
class Len(K):
    """L = the longer one, S = the shorter one, D = the difference; k = the one to find; t = (long name, short name, unit)"""
    q = True
    def __init__(s, L, S, k, t, w, flip=False):
        s.L, s.S, s.D, s.k, s.t, s.w = L, S, L - S, k, t, w; s.r = {'D': s.D, 'L': L, 'S': S}[k]; s.un = t[2]; s.a = f'{s.r} {s.un}'; s.flip = flip
        s.A, s.B, s.o = (S, s.D, '+') if k == 'L' else (L, S, '-') if k == 'D' else (L, s.D, '-'); s.N = 'Add' if s.o == '+' else 'Subtract'; s.e = f'{s.A} {"+" if s.o == "+" else M} {s.B}'
    def key(s): return s.L, s.S
    def words(s, c):
        l, h, U = s.t; T = lambda x: x[0].upper() + x[1:]; w = s.w; V = dict(L=(s.L, 'b'), S=(s.S, 'o'), D=(s.D, 'r')); y = lambda q: '{y:' + q + '}' if c else q
        a, b, x, z = (l, h, 'L', 'S') if w == 'longer' else (h, l, 'S', 'L')                 # a = the one that is "longer" / "shorter"
        if s.k == 'D': p = [f'The {a} is {{{x}}} {U} long.', f'The {b} is {{{z}}} {U} long.']; return paint(' '.join(p[::-1] if s.flip else p), V, c) + ' ' + y(f'How much {w} is the {a}?')
        if s.k == x: return paint(f'The {b} is {{{z}}} {U} long. The {a} is {{D}} {U} {w}.', V, c) + ' ' + y(f'How long is the {a}?')      # "17 cm longer": the word fits the answer
        return paint(f'The {a} is {{{x}}} {U} long. It is {{D}} {U} {w} than the {b}.', V, c) + ' ' + y(f'How long is the {b}?')        # the word is about the other one
    def sq(s): return f'{s.e} = ?'
    def fin(s): return f'{s.e} = {s.r}'
    def why(s): return {'D': 'I find the difference, / so I subtract.', 'L': 'I find the longer one, / so I add.', 'S': 'I find the shorter one, / so I subtract.'}[s.k]
    def how(s): return ['Read and draw 2 bars', f'{s.N}: {s.e} = [[{s.r}]]', f'Write the unit: [[{s.a}]]']
    def cv(s): return ([f'Make a train of cubes for {s.A}.', {'D': f'Put {s.B} under it.', 'L': f'Put {s.B} more on the end.', 'S': f'Take {s.B} away.'}[s.k], 'Find the length the question asks for.'], ['Draw 2 bars. Line them up on the left.', 'The longer one gets the longer bar.', 'Put ? on the part you do not know.'])
    def tools(s):
        op = '+' if s.o == '+' else '-'; j = nl(min(s.A, s.r) // 10 * 10, (max(s.A, s.r) // 10 + 1) * 10, 10 if s.B > 10 else 1, jumps=[[s.A, s.r, ('+' if op == '+' else M) + str(s.B)]])
        return ([dict(k='barmodel', mode='compare', a=s.L, b=s.S, diff='?', answer=s.D)] if s.k == 'D' else [bm('?', [s.S, s.D], s.L)] if s.k == 'L' else [bm(s.L, [s.D, '?'], s.S)]) + [col(s.A, s.B, op), j]
    def bar(s, q=True, y=26):
        t = lambda v, k: '?' if q and k == s.k else str(v); f = lambda k, c: YE if q and k == s.k else c; w = max(76, min(140, 200 * s.S / s.L)); c = lambda k, x: '#111' if q and k == s.k else x
        return rect(10, 200, y, 34, f('L', LB), t(s.L, 'L'), c('L', BL)) + rect(10, w, y + 42, 34, f('S', LO), t(s.S, 'S'), c('S', OR)) + f'<rect x="{10 + w:.1f}" y="{y + 42}" width="{200 - w:.1f}" height="34" fill="{f("D", OO)}" stroke="#222" stroke-dasharray="5 4"/>' + tx(round(110 + w / 2, 1), y + 66, t(s.D, 'D'), 19, c('D', RE))
    def figs(s): return s.bar(), s.bar(False)
    def chart(s, name):
        l, h, U = s.t; k = s.k; col_ = {'D': 'the {b:longer} and the {o:shorter} length', 'L': 'the {o:shorter} length and the {r:difference}', 'S': 'the {b:longer} length and the {r:difference}'}[k]
        why = {'D': 'We want the {y:difference}, so we subtract.', 'L': f'The {l} is {{r:{s.D} {U}}} more, so we {{y:add}}.', 'S': f'The {h} is {{r:{s.D} {U}}} less, so we {{y:subtract}}.'}[k]
        trap = (k == 'S' and s.w == 'longer') or (k == 'L' and s.w == 'shorter')
        bad = f'Do not add. “How much {s.w}” asks for the <b>difference</b>.' if k == 'D' else f'The word “{s.w}” is there, but do <b>not</b> {"add" if k == "S" else "subtract"}. The {h if k == "S" else l} is {"shorter" if k == "S" else "longer"}.' if trap else f'{s.D} {U} is <b>not</b> the answer. It is only the difference.'
        return chart(name, s.words(True), [('Read and draw', f'Color {col_}. Draw 2 bars.', svg(130, s.bar())), (s.N, why, svg(130, lines((s.e, '#111'), (f'= {s.r}', '#111', 1), z=28, y=50, g=50))), ('Write the unit', f'Look at the question again. The answer is {{y:{s.a}}}. {{g:✓}}', svg(130, s.bar(False)))], bad, f'“{s.e} = {s.r}. The {l if k != "S" else h} is {s.a}{" " + s.w if k == "D" else " long"}.”' if k != 'D' or s.w == 'longer' else f'“{s.e} = {s.r}. The {h} is {s.a} shorter.”')
def lword(s, done=0):
    return fig(summed(P(s.words(bool(done)), s.how(), s.a, s.tools(), (s.why(), f'{s.e} = [{s.r}]. / The answer is [{s.a}].'), s.cv(), q=True, done=done, pic=svg(130, s.bar()) if done else ''), s.sq(), str(s.r), f'{s.fin()}.'), *s.figs())

RIB = [('green ribbon', 'black ribbon', 'cm'), ('red rope', 'blue rope', 'm'), ('white stick', 'brown stick', 'cm'), ('blue scarf', 'gray scarf', 'cm'), ('metal pipe', 'plastic pipe', 'm'), ('red track', 'green track', 'cm'), ('white string', 'yellow string', 'cm'),
       ('gold chain', 'silver chain', 'cm'), ('sofa', 'desk', 'cm'), ('big rug', 'small rug', 'cm')]


# ------------------------------------------------------------------ 2 steps
class Two(K):
    """a, then b, then c; o = the 2 signs; C = one amount is a, the other is a + b or a − b, how many in all"""
    q = True
    def __init__(s, a, b, c, o, t):
        s.A, s.B, s.C, s.o, s.t = a, b, c, o, t; s.m = a + b if o[0] == '+' else a - b; s.all = c is None; s.c = a if s.all else c; s.r = s.m + s.c if o[1] == '+' else s.m - s.c; s.u = t[2]; s.a = un_(s.r, s.u); S = lambda x: '+' if x == '+' else M
        s.S = [S(x) for x in o]; s.e1 = f'{a} {s.S[0]} {b}'; s.e2 = f'{a} + {s.m}' if s.all else f'{s.m} {s.S[1]} {s.c}'; s.e = s.e2 if s.all else f'{s.e1} {s.S[1]} {s.c}'
    def ok(s): return 0 < s.m <= 100 and 5 < s.r <= 100 and s.m != s.B and s.m != s.c and len({s.A, s.B, s.C, s.m, s.r}) == 5 and (s.o[0] == '+' or s.m > 9)
    def key(s): return s.A, s.B, s.c
    def words(s, c): V = dict(a=(s.A, 'b'), b=(s.B, 'o'), c=(s.C, 'r')); return paint(s.t[0], V, c) + ' ' + ('{y:' + s.t[1] + '}' if c else s.t[1])
    def cards_(s): W = {'+': 'add', '-': 'subtract'}; return ['Other amount', 'Both amounts'] if s.all else [f'Step 1: {W[s.o[0]]}', f'Step 2: {W[s.o[1]]}']
    def how(s): c = s.cards_(); return [f'{c[0]}: {s.e1} = [[{s.m}]]', f'{c[1]}: {s.e2} = [[{s.r}]]', f'Write the unit: [[{s.a}]]']
    def why(s): return 'I find the other amount first. / Then I add both.' if s.all else f'First I {["subtract", "add"][s.o[0] == "+"]}. / Then I {["subtract", "add"][s.o[1] == "+"]}.'
    def cv(s): return ([f'Take {s.A} cubes.', f'{"Add" if s.o[0] == "+" else "Take away"} {s.B}.' + (' That is the other amount.' if s.all else ''), 'Put both amounts together.' if s.all else f'Then {"add" if s.o[1] == "+" else "take away"} {s.C}.'], ['Draw a bar for step 1.', 'Find the number in the middle.', 'Draw a new bar for step 2.'])
    def tools(s):
        L = [s.A, s.m, s.r]; j = nl(min(L) // 10 * 10, (max(L) // 10 + 1) * 10, 10, jumps=[[s.A, s.m, s.S[0] + str(s.B)], [s.m, s.r, s.S[1] + str(s.c)]])
        return [j, bm('?', [s.A, s.m] if s.all else [s.m, s.c], s.r) if s.o[1] == '+' else bm(s.m, [s.c, '?'], s.r)]
    def one(s, q=True, y=50): return two_bar(s.A, s.B, s.m, y, 'w' if q else None) if s.o[0] == '+' else two_bar(s.B, s.m, s.A, y, 'b' if q else None)
    def two(s, q=True, y=50): x, z = (s.A, s.m) if s.all else (s.m, s.c); return two_bar(x, z, s.r, y, 'w' if q else None) if s.o[1] == '+' else two_bar(s.c, s.r, s.m, y, 'b' if q else None)
    def figs(s): return s.one(), s.two(False)
    def chart(s, name):
        c = s.cards_(); t1 = f'{s.t[3]}: {s.e1} = {{y:{s.m}}}.'; t2 = f'{s.t[4]}: {s.e2} = {{y:{s.r}}}.'
        return chart(name, s.words(True), [(c[0], t1, svg(130, s.one())), (c[1], t2, svg(130, s.two())), ('Write the unit', f'The answer is {{y:{s.a}}}. {{g:✓}}', svg(130, lines((s.e1 + f' = {s.m}', '#111'), (s.e2 + f' = {s.r}', '#111', 1), z=23, y=54, g=48)))], f'Do not stop at {un_(s.m, s.u)}. That is only <b>step 1</b>.', f'“{s.why().replace(" / ", " ")} The answer is {s.a}.”')
def un_(v, u): return f'QR {v}' if u == 'QR' else f'{v} {u}'
def tword(s, done=0):
    return fig(summed(P(s.words(bool(done)), s.how(), s.a, s.tools(), (s.why(), f'{s.e1} = [{s.m}]. / {s.e2} = [{s.r}].'), s.cv(), q=True, done=done), f'{s.e} = ?', str(s.r), f'{s.e} = {s.r}.'), *s.figs())


# ------------------------------------------------------------------ the stories
TOT = [('A box has {a} red pens and {b} blue pens.', 'How many pens in all?', 'pens'), ('A farm has {a} sheep and {b} goats.', 'How many animals in all?', 'animals'), ('Ali reads {a} pages on Sunday and {b} pages on Monday.', 'How many pages in all?', 'pages'), ('A book costs QR {a}. A game costs QR {b}.', 'How much do they cost in all?', 'QR'),
       ('Reem picks {a} dates. Then Reem picks {b} more.', 'How many dates in all?', 'dates'), ('{a} girls and {b} boys are in a pool.', 'How many children in all?', 'children'), ('A shop sells {a} apples and {b} oranges.', 'How many pieces of fruit in all?', 'pieces')]
LEFT = [('A box has {a} beads. {b} beads are red. The rest are blue.', 'How many beads are blue?', 'beads'), ('Huda has QR {a}. Huda spends QR {b}.', 'How much is left?', 'QR'), ('A class has {a} students. {b} are girls.', 'How many are boys?', 'boys'), ('A tray has {a} cookies. Children eat {b} cookies.', 'How many cookies are left?', 'cookies'),
        ('A book has {a} pages. Sara reads {b} pages.', 'How many pages are left?', 'pages'), ('A bus has {a} seats. {b} seats are full.', 'How many seats are empty?', 'seats'), ('A string is {a} cm long. Nasser cuts off {b} cm.', 'How long is it now?', 'cm')]
SOME = [('Mariam has {b} stickers. Mariam gets some more. Now Mariam has {a} stickers.', 'How many stickers did Mariam get?', 'stickers', '-'), ('Ali has {b} cards. Ali gets some more. Now Ali has {a} cards.', 'How many cards did Ali get?', 'cards', '-'), ('A shop has some hats. It sells {a}. Now {b} are left.', 'How many hats were there at first?', 'hats', '+'),
        ('A bus has {b} people. More people get on. Now there are {a} people.', 'How many people got on?', 'people', '-'), ('Noor has some dates. Noor gives away {a} dates. Now Noor has {b} dates.', 'How many dates did Noor have at first?', 'dates', '+'), ('A pond has {b} ducks. Some more ducks come. Now there are {a} ducks.', 'How many ducks came?', 'ducks', '-'),
        ('Khalid has some money. Khalid spends QR {a}. Now Khalid has QR {b}.', 'How much did Khalid have at first?', 'QR', '+')]
AS = [('A shop has {a} apples. It gets {b} more apples. Then it sells {c} apples.', 'How many apples are left?', 'apples', 'Find all the apples', 'Take away the apples sold'), ('Hamad has QR {a}. Hamad gets QR {b} more. Then Hamad spends QR {c}.', 'How much is left?', 'QR'), ('A bus has {a} people. {b} people get on. Then {c} people get off.', 'How many people are on the bus now?', 'people'),
      ('Sara picks {a} red flowers and {b} white flowers. Sara gives away {c} flowers.', 'How many flowers are left?', 'flowers'), ('A class has {a} red pens and {b} blue pens. Students take {c} pens.', 'How many pens are left?', 'pens'), ('A farm has {a} brown eggs and {b} white eggs. It sells {c} eggs.', 'How many eggs are left?', 'eggs'), ('Yusuf has {a} cards. Yusuf gets {b} more. Then Yusuf loses {c} cards.', 'How many cards does Yusuf have now?', 'cards')]
SA = [('A library has {a} books. Students take {b} books. Then {c} new books come.', 'How many books are there now?', 'books', 'Take away the books', 'Add the new books'), ('Aisha has {a} beads. Aisha uses {b} beads. Then Aisha buys {c} more.', 'How many beads does Aisha have now?', 'beads'), ('A tree has {a} birds. {b} birds fly away. Then {c} birds come.', 'How many birds are in the tree now?', 'birds'),
      ('Huda has QR {a}. Huda spends QR {b}. Then Huda gets QR {c}.', 'How much does Huda have now?', 'QR'), ('A bus has {a} people. {b} people get off. Then {c} people get on.', 'How many people are on the bus now?', 'people'), ('A shop has {a} hats. It sells {b} hats. Then it gets {c} more.', 'How many hats are there now?', 'hats'), ('A tank has {a} L of water. {b} L are used. Then {c} L are added.', 'How much water is there now?', 'L')]
ALL = [('Ali has {a} stickers. Noor has {b} more than Ali.', 'How many stickers do they have in all?', 'stickers', 'Find how many Noor has', 'Add both amounts', '+'), ('Reem reads {a} pages. Omar reads {b} more than Reem.', 'How many pages in all?', 'pages', '', '', '+'), ('A book costs QR {a}. A cap costs QR {b} less than the book.', 'How much do they cost in all?', 'QR', '', '', '-'),
       ('Class A has {a} students. Class B has {b} fewer students.', 'How many students in all?', 'students', '', '', '-'), ('A shop sells {a} red balls. It sells {b} more blue balls than red balls.', 'How many balls in all?', 'balls', '', '', '+'), ('Farm A has {a} goats. Farm B has {b} more goats than Farm A.', 'How many goats in all?', 'goats', '', '', '+'), ('Team A has {a} points. Team B has {b} fewer points.', 'How many points in all?', 'points', '', '', '-')]

LO_, SH_ = 'g2-solve-longer-by-problems-using-bar-models', 'g2-solve-shorter-by-problems-using-bar-models'
ONE, TWO = 'g2-solve-one-step-word-problems-using-bar-models', 'g2-solve-two-step-word-problems-identifying-both-operations'


def lesson(slug, info):
    m = Maker(slug, info); r = m.r; R = r.randrange; trade = lambda s: (s.A % 10 + s.B % 10 > 9) if s.o == '+' else s.A % 10 < s.B % 10
    if slug in (LO_, SH_):
        w = 'longer' if slug == LO_ else 'shorter'; it = {}
        def mk(k, i):
            def g():
                l, h, U = RIB[i % 10]
                if i % 10 > 7: L, D = R(120, 220), R(15, 70)                   # a sofa, a desk and a rug
                else: L, D = R(31, 100), R(6, 50)
                if r.random() < .5 and i % 10 < 8: l, h = h, l
                return Len(L, L - D, k, (l, h, U), w, r.random() < .5) if L - D > 14 and D % 10 else None
            return g
        kinds = ['D', 'L' if w == 'longer' else 'S', 'S' if w == 'longer' else 'L']; names = [f'Find how much {w}', f'Find the {w} length', f'Find the {"shorter" if w == "longer" else "longer"} length']; n_ = [0]
        def T(j):
            k = kinds[j]; off = [0, 3, 6][j]; pk = lambda i, f=lambda s: True: m.pick(mk(k, off + i), f); c = m.pick(mk(k, [0, 1, 2][j]), lambda s: trade(s) and not s.flip); return m.T(names[j], c.chart(names[j]), lambda i: lword(pk(1 + i, lambda s: trade(s) == bool(i)), 1 - i), lambda i: lword(pk(3 + i)))
        return m.lesson([T(0), T(1), T(2)], [lword(m.pick(mk(kinds[0], 4))), lword(m.pick(mk(kinds[2], 1)))])
    if slug == ONE:
        def mk(o):
            def g(t): a, b = (R(12, 70), R(8, 50)) if o(t) == '+' else (R(31, 100), R(8, 80)); return W(a, b, o(t), t) if (a + b <= 100 if o(t) == '+' else a - b > 5 and a - b != b) and a % 10 and b % 10 and not ('class' in t[0] and not (19 < a < 31 and 8 < b < 18)) and not ('string' in t[0] and a < 40) and not ('tray' in t[0] and a > 60) else None
            return g
        def mc(t): a, b = R(21, 31), R(9, 17); return W(a, b, '-', t)
        def some(t): x = mk(lambda t: t[3])(t); x and setattr(x, 'mixed', True); return x          # some stories add, some subtract
        g2 = lambda t: mc(t) if 'class' in t[0] else mk(lambda t: '-')(t); T3 = m.stories('Find the missing number', SOME, some, lambda s: trade(s))
        return m.lesson([m.stories('Find the total', TOT, mk(lambda t: '+'), trade), m.stories('Find the part', LEFT, g2, trade), T3], [word(m.pick(lambda: g2(('A hall has {a} seats. {b} people sit down.', 'How many seats are empty?', 'seats')))), word(m.pick(lambda: mk(lambda t: '-')(('Reem has {b} beads. Reem gets some more. Now Reem has {a} beads.', 'How many beads did Reem get?', 'beads'))))])
    def g(o, t):
        a, b, c = R(21, 80), R(6, 40), R(6, 40)
        if len(o) == 1: return Two(R(20, 30), R(3, 9), None, o + '+', t) if 'Class' in t[0] else Two(R(21, 45), R(12, 40) if 'cap' in t[0] else R(6, 20), None, o + '+', t)
        return Two(a, b, c, o, t) if (o == '+-' or a - b > 5) else None
    def st(name, L, o, ex=()): return m.stories(name, L, lambda t: g(o or t[5], t), lambda s: True, tword)
    return m.lesson([st('Add, then subtract', AS, '+-'), st('Subtract, then add', SA, '-+'), st('Find one amount, then the total', ALL, None)],
                    [tword(m.pick(lambda: g('-+', ('Noor has {a} dates. Noor gives away {b} dates. Then Noor gets {c} more.', 'How many dates does Noor have now?', 'dates')))), tword(m.pick(lambda: g('+', ('Sara has {a} shells. Hamad has {b} more shells than Sara.', 'How many shells do they have in all?', 'shells', '', '', '+'))))])


def lessons(): I_ = index(); return {s: lesson(s, I_[s]) for s in (LO_, SH_, ONE, TWO)}
