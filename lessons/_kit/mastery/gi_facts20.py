"""Mastery Practice for the 6 lessons of 25 Dec: the missing number within 20 and the 3 word problem lessons (Grade 1), add and
subtract within 20 a fast way (Grade 2). The kinds come from gh_kinds.py (number bonds, near doubles), ge_ops.py (make 10) and
ge_core.py (stories); new here: Part (a story with a missing part), Than (a story with 2 bars), Think (the add fact)."""
from ge_core import *
from ge_core import L as Les
from ge_ops import Jmp
import gh_kinds as gk, gh_lessons as gh


# ------------------------------------------------------------------ stories with one step
class Part(Wd):
    """the whole and one part are known: a = the whole, b = the part"""
    def __init__(s, a, b, t, went=''): Wd.__init__(s, a, b, '-', t); s.went = went
    def why(s): return {'came': 'I know the end and the start. / So I subtract.', 'went': 'I know the start and what is left. / So I subtract.'}.get(s.went, 'I know the whole and 1 part. / So I subtract.')
    def chart(s, name):
        s.reason = {'came': 'We know the {b:end} and the {o:start}, so we {y:subtract}.', 'went': 'We know the {b:start} and {o:what is left}, so we {y:subtract}.'}.get(s.went, 'We know the {b:whole} and {o:one part}, so we {y:subtract}.')
        return Wd.chart(s, name)
class Than(Wd):
    """2 bars that start together. t = (story, question, unit, name on the bar of a, name on the other bar);
    form d: how many more or fewer; big: a, the other has b more; small: a, the other has b fewer"""
    def __init__(s, a, b, form, t): Wd.__init__(s, a, b, '+' if form == 'big' else '-', t); s.form = form; s.p, s.q2 = t[3:]
    def more(s): return True
    def why(s): return {'d': 'The extra part is the difference. / So I subtract.', 'big': f'{s.q2} has more. / So I add the extra part.', 'small': f'{s.q2} has fewer. / So I take away the extra part.'}[s.form]
    def bar(s, y=54, q=True):
        A, B, r = int(s.A), int(s.B), int(s.r); hi, lo = max(A, r) if s.form != 'd' else A, B if s.form == 'd' else min(A, r); u = 200 / hi; k = lo * u; z = 18; Q_ = lambda v, h: '?' if h and q else str(v)
        nm = lambda t, yy: tx(10, yy, t, 14, '#111', 'start'); top_, low = (s.p, s.q2) if s.form != 'big' else (s.q2, s.p)
        big_ = rect(10, 200, y - 24, 30, YE if s.form == 'big' else LB, Q_(hi, s.form == 'big'), '#111' if s.form == 'big' else BL, z)
        ext = max(200 - k, 24); k = 200 - ext
        sm = rect(10, k, y + 28, 30, YE if s.form == 'small' else LB if s.form == 'big' else LO, Q_(lo, s.form == 'small'), '#111' if s.form == 'small' else BL if s.form == 'big' else OR, z)
        e = f'<rect x="{10 + k:.1f}" y="{y + 28}" width="{ext:.1f}" height="30" fill="{YE if s.form == "d" else LO}" stroke="#222" stroke-dasharray="5 4"/>' + tx(round(10 + k + ext / 2, 1), y + 28 + 15 + z * .36, Q_(hi - lo, s.form == 'd'), z, '#111' if s.form == 'd' else OR)
        return nm(top_, y - 29) + big_ + nm(low, y + 23) + sm + e
    def how(s): return ['Read and color.', *Wd.how(s)[1:]]
    def cv(s):
        A, B = int(s.A), int(s.B)
        if s.form == 'd': return ([f'Make a tower of {A} and a tower of {B}.', 'Put them side by side.', 'Count the extra cubes.'], [f'Draw 2 bars: {A} and {B}.', 'Start them together on the left.', 'Find the extra part.'])
        w = ('Put on', 'more') if s.form == 'big' else ('Take off', 'cubes'); return ([f'Make a tower of {A} for {s.p}.', f'Make the same tower for {s.q2}.', f'{w[0]} {B} {w[1]}. Count.'], [f'Draw a bar of {A}.', f'Draw a {"longer" if s.form == "big" else "shorter"} bar for {s.q2}.', f'Write {B} in the extra part.'])
    def tools(s):
        A, B, r = int(s.A), int(s.B), int(s.r); f = s.form; bars = [dict(value=A, label=s.p), dict(value=B if f == 'd' else '?', label=s.q2)]
        return [bar(mode='compare', bars=bars, diff='?' if f == 'd' else B, answer=r), gk.cu(A, B) if f == 'd' else gk.tf(A, B) if f == 'big' else gk.tf(A, 0, B), nl([B, A] if f == 'd' else [A, r], 0, 20)]
    def chart(s, name):
        s.col = {'d': 'Color the {b:bigger} and the {o:smaller} amount. Draw 2 bars. Start them together.', 'big': f'Draw the {{b:{int(s.A)}}} bar. {s.q2} has {{o:{int(s.B)} more}}, so draw a longer bar.', 'small': f'Draw the {{b:{int(s.A)}}} bar. {s.q2} has {{o:{int(s.B)} fewer}}, so draw a shorter bar.'}[s.form]
        s.reason = {'d': 'The extra part is the {y:difference}, so we subtract.', 'big': 'We want the {y:longer} bar, so we add the extra part.', 'small': 'We want the {y:shorter} bar, so we take away the extra part.'}[s.form]
        return Wd.chart(s, name)


# ------------------------------------------------------------------ subtract: think of the add fact
class Think(G):
    title = 'Think of the add fact'; fix = 'Say the add fact first.'
    def __init__(s, a, b): s.A, s.B = a, b; s.r = a - b; s.a = str(s.r); s.e = f'{a} {M} {b}'
    def ok(s): return 10 < s.A < 19 and 1 < s.B < 10 and 1 < s.r < 10 and s.r != s.B
    def key(s): return s.A, s.B
    def lv(s): return s.A
    def show(s): return s.e
    def how(s): return [f'Write the add fact: {s.B} + ? = {s.A}', f'Find the missing part: {s.B} + [[{s.r}]] = {s.A}', f'Use it: {s.e} = [[{s.a}]]']
    def say(s): return f'{s.B} and what make {s.A}? / {s.B} and {s.r} make {s.A}.'
    def cv(s): return ([f'Put out {s.B} counters.', f'Add more until you have {s.A}.', 'Count what you added.'], [f'Draw a part-whole model. The whole is {s.A}.', f'Write {s.B} in one part.', 'Find the other part.'])
    def tools(s): return [pw(s.A, [s.B, '?'], s.r), nl([s.B, 10, s.A], 0, 20), bar(mode='partwhole', whole=s.A, parts=[s.B, '?'], answer=s.r)]
    def bd(s, q): return bond(110, 34, s.A, s.B, '?' if q else s.r, '#111', BL, OR if not q else '#111', 44, 22, 22)
    def figs(s): return s.bd(True), s.bd(False)
    def line(s, y=66):
        x = [30, 110, 190]; v = [s.B, 10, s.A]; o = f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>'
        for i in range(3): o += f'<path d="M{x[i]} {y - 7}v14" stroke="#222" stroke-width="2.2"/>' + tx(x[i], y + 31, v[i], 20, BL if not i else '#111') + (arc(x[i - 1] + 4, x[i] - 2, y - 9, True, '+' + str([0, 10 - s.B, s.A - 10][i]), OR) if i else '')
        return o
    def cards(s):
        A, B, r = s.A, s.B, s.r
        return [('Write the add fact', f'The whole is {A}. One part is {{b:{B}}}. So {{b:{B}}} + {{y:?}} = {A}.', s.bd(True)), ('Find the missing part', f'Go to 10: {{o:{10 - B}}}. Go to {A}: {{o:{A - 10}}}. {10 - B} + {A - 10} = {{o:{r}}}.', s.line()), ('Use it', f'{{b:{B}}} + {{o:{r}}} = {A}, so {A} {M} {{b:{B}}} = {{y:{r}}}. {{g:✓}}', lines((f'{B} + {r} = {A}', '#111'), (f'{A} {M} {B} = {r}', '#111', 1), z=28, y=50, g=50))], f'{A} is the whole. Do not add {A} and {B}.', f'“{B} and {r} make {A}. So {A} take away {B} is {r}.”'
    def wrong(s): return str(s.r + 1), f'counted the {s.B} too'


# ------------------------------------------------------------------ the stories
JOIN = [('Ali has {a} dates. Ali gets {b} more dates.', 'How many dates does Ali have now?', 'dates'), ('{a} children play in the park. {b} more children come.', 'How many children play now?', 'children'), ('{a} birds sit in a tree. {b} more birds come.', 'How many birds sit in the tree now?', 'birds'), ('Sara has {a} beads. Sara finds {b} more beads.', 'How many beads does Sara have now?', 'beads'),
        ('A box has {a} pens. Noor puts in {b} more pens.', 'How many pens are in the box now?', 'pens'), ('{a} cars are in the lot. {b} more cars come in.', 'How many cars are in the lot now?', 'cars'), ('Hamad has {a} shells. Hamad picks up {b} more shells.', 'How many shells does Hamad have now?', 'shells'), ('{a} fish swim in a pond. {b} more fish come.', 'How many fish swim in the pond now?', 'fish')]
AWAY = [('A plate has {a} cookies. Huda eats {b} cookies.', 'How many cookies are left?', 'cookies'), ('{a} birds sit on a wall. {b} birds fly away.', 'How many birds are left?', 'birds'), ('Khalid has {a} balloons. {b} balloons pop.', 'How many balloons are left?', 'balloons'), ('{a} children are on a bus. {b} children get off.', 'How many children are left on the bus?', 'children'),
        ('Reem has {a} stickers. Reem gives away {b} stickers.', 'How many stickers does Reem have left?', 'stickers'), ('A box has {a} eggs. {b} eggs break.', 'How many eggs are left?', 'eggs'), ('{a} cars are in the lot. {b} cars drive away.', 'How many cars are left?', 'cars'), ('Yusuf has {a} crayons. Yusuf loses {b} crayons.', 'How many crayons are left?', 'crayons')]
CHANGE = [('came', ('Ali has {b} dates. Ali gets some more. Now Ali has {a} dates.', 'How many dates did Ali get?', 'dates')), ('went', ('A plate has {a} cookies. Ali eats some. Now {b} are left.', 'How many did Ali eat?', 'cookies')), ('came', ('There are {b} birds. More birds come. Now there are {a}.', 'How many birds came?', 'birds')), ('went', ('Noor has {a} balloons. Some balloons pop. Now {b} balloons are left.', 'How many balloons popped?', 'balloons')),
          ('came', ('Sara has {b} beads. Sara finds some more. Now Sara has {a} beads.', 'How many beads did Sara find?', 'beads')), ('went', ('{a} children are on a bus. Some children get off. Now {b} children are left.', 'How many children got off?', 'children')), ('came', ('A box has {b} pens. Hamad puts in some more. Now it has {a} pens.', 'How many pens did Hamad put in?', 'pens'))]
BOTH = [('There are {a} red apples and {b} green apples.', 'How many apples are there in all?', 'apples'), ('{a} boys and {b} girls play a game.', 'How many children play the game?', 'children'), ('Huda has {a} blue pens and {b} red pens.', 'How many pens does Huda have in all?', 'pens'), ('A farm has {a} goats and {b} sheep.', 'How many animals are there in all?', 'animals'),
        ('A box has {a} big balls and {b} small balls.', 'How many balls are in the box?', 'balls'), ('Yusuf has {a} toy cars and {b} toy trucks.', 'How many toys does Yusuf have in all?', 'toys'), ('A vase has {a} white flowers and {b} pink flowers.', 'How many flowers are there in all?', 'flowers'), ('A pond has {a} ducks and {b} geese.', 'How many birds are there in all?', 'birds')]
APART = [('There are {a} apples. {b} are red. The rest are green.', 'How many apples are green?', 'green apples'), ('{a} children play a game. {b} are boys. The rest are girls.', 'How many are girls?', 'girls'), ('Reem has {a} pens. {b} are blue. The rest are red.', 'How many pens are red?', 'red pens'), ('A farm has {a} animals. {b} are goats. The rest are sheep.', 'How many are sheep?', 'sheep'),
         ('A box has {a} balls. {b} are big. The rest are small.', 'How many balls are small?', 'small balls'), ('Omar has {a} toys. {b} are cars. The rest are trucks.', 'How many are trucks?', 'trucks'), ('A vase has {a} flowers. {b} are white. The rest are pink.', 'How many flowers are pink?', 'pink flowers'), ('There are {a} cups. {b} are full. The rest are empty.', 'How many cups are empty?', 'empty cups')]
MIXED = [('+', ('A shelf has {a} big books and {b} small books.', 'How many books are on the shelf?', 'books')), ('-', ('A shelf has {a} books. {b} are big. The rest are small.', 'How many books are small?', 'small books')), ('+', ('Sara has {a} round beads and {b} square beads.', 'How many beads does Sara have in all?', 'beads')), ('-', ('{a} birds are in the park. {b} are white. The rest are gray.', 'How many birds are gray?', 'gray birds')),
         ('+', ('A bag has {a} dates and {b} figs.', 'How many pieces of fruit are in the bag?', 'pieces')), ('-', ('A lot has {a} cars. {b} are black. The rest are white.', 'How many cars are white?', 'white cars')), ('-', ('Khalid has {a} shells. {b} are in a box. The rest are in a bag.', 'How many shells are in the bag?', 'shells'))]
two = [('Ali', 'Sara', 'stickers'), ('Noor', 'Omar', 'shells'), ('Hamad', 'Reem', 'cards'), ('Huda', 'Yusuf', 'beads'), ('Khalid', 'Mariam', 'pens')]
MOREQ = [(f'{p} has {{a}} {u}. {q} has {{b}} {u}.', f'How many more {u} does {p} have?', f'more {u}', p, q) for p, q, u in two] + [('There are {a} sheep and {b} goats.', 'How many more sheep are there than goats?', 'more sheep', 'sheep', 'goats'), ('There are {a} red cars and {b} blue cars.', 'How many more red cars are there than blue cars?', 'more red cars', 'red', 'blue')]
FEWQ = [(f'{q} has {{a}} {u}. {p} has {{b}} {u}.', f'How many fewer {u} does {p} have?', f'fewer {u}', q, p) for (p, q, _), u in zip(two, ('books', 'dates', 'balls', 'crayons', 'marbles'))] + [('There are {a} apples and {b} oranges.', 'How many fewer oranges are there than apples?', 'fewer oranges', 'apples', 'oranges'), ('There are {a} girls and {b} boys.', 'How many fewer boys are there than girls?', 'fewer boys', 'girls', 'boys')]
OTHER = [(f, (f'{p} has {{a}} {u}. {q} has {{b}} {"more" if f == "big" else "fewer"} {u} than {p}.', f'How many {u} does {q} have?', u, p, q)) for f, p, q, u in
         (('big', 'Sara', 'Ali', 'stickers'), ('small', 'Omar', 'Noor', 'dates'), ('big', 'Reem', 'Ali', 'pens'), ('small', 'Yusuf', 'Huda', 'shells'), ('big', 'Mariam', 'Khalid', 'cards'), ('small', 'Hamad', 'Reem', 'beads'), ('big', 'Noor', 'Yusuf', 'books'))]
G2ADD = JOIN[:4] + BOTH[1:5]
G2SUB = [AWAY[0], APART[2], AWAY[3], APART[4], AWAY[4], APART[0], AWAY[5]]


# ------------------------------------------------------------------ the lessons
def missing(slug, info):
    def spec(r, six, tell, right, one):
        m = lambda f: [s for s in gh.miss(range(11, 21), f, 2) if 2 < s.y < 10 and s.x < 13]; n = lambda s: s.x > s.y > 2 and 11 < s.c < 17
        return [lambda: six(r.sample(m('a+?'), 12) + r.sample(m('?+'), 7), lambda s: n(s) and s.form == 'a+?', 'The missing number in an add'), lambda: six(m('c-?'), n), lambda: six(m('?-'), lambda s: n(s) and s.c < 15)], [m('?+'), m('c-?')]
    return dict(gh.lesson(slug, info, spec), grade='1', cls='g1')

def near(slug, info):
    def spec(r, six, tell, right, one):
        N = [gh.Near(n, k, t) for n in range(4, 9) for k in (False, True) for t in (False, True)]; return [lambda: six(N, lambda s: s.known is False and s.n in (6, 7))], [N]
    return gh.lesson(slug, info, spec)

def lesson(slug, info):
    X = Les(slug); R = X.r.randrange; t = slug[3:]
    def story(cls, lo, hi, part=(3, 10), f=lambda s: True):
        """whole lo to hi, both parts 3 to 9 (a compare: 2 or more)"""
        def mk(S_):
            w, p = R(lo, hi + 1), R(*part); q = w - p
            if not 1 < q < 13 or p == q: return None
            s = cls(w, p, q, S_); return s if s.r not in (s.A, s.B) and f(s) else None
        return mk
    add = lambda w, p, q, S_: Wd(max(p, q), min(p, q), '+', S_); sub = lambda w, p, q, S_: Wd(w, p, '-', S_); part = lambda w, p, q, S_: Part(w, p, S_)
    if t == 'word-problems-join-and-take-away':
        ch = lambda w, p, q, S_: Part(w, p, S_[1], S_[0])
        ty = [X.words(JOIN, story(add, 8, 20), 'Join: how many now?'), X.words(AWAY, story(sub, 8, 18), 'Take away: how many are left?'), X.words(CHANGE, story(ch, 9, 18), 'How many came or went away?', True)]
        ex = [word(X.pick(lambda: story(sub, 11, 18)(('A shop has {a} hats. It sells {b} hats.', 'How many hats are left?', 'hats')))), word(X.pick(lambda: story(ch, 11, 18)(('came', ('Mariam has {b} stamps. Mariam gets some more. Now Mariam has {a} stamps.', 'How many stamps did Mariam get?', 'stamps')))))]
    elif t == 'word-problems-put-together-and-take-apart':
        mx = lambda S_: story(add if S_[0] == '+' else part, 9, 20 if S_[0] == '+' else 18)(S_[1])
        ty = [X.words(BOTH, story(add, 8, 20), 'Put together: how many in all?'), X.words(APART, story(part, 9, 18), 'Take apart: find the other part'), X.words(MIXED, mx, 'Find the whole or find a part?', True)]
        ex = [word(X.pick(lambda: story(add, 11, 20)(('A tray has {a} cheese pies and {b} meat pies.', 'How many pies are on the tray?', 'pies')))), word(X.pick(lambda: story(part, 11, 18)(('A class has {a} kites. {b} are red. The rest are yellow.', 'How many kites are yellow?', 'yellow kites'))))]
    elif t == 'word-problems-how-many-more-how-many-fewer':
        d = lambda w, p, q, S_: Than(w, p, 'd', S_); o = lambda S_: (lambda big_: (lambda s: s if s and s.r > 2 and s.B < 7 else None)(story((lambda w, p, q, Z: Than(q, p, 'big', Z)) if big_ else (lambda w, p, q, Z: Than(w, p, 'small', Z)), 9, 18, (2, 7))(S_[1])))(S_[0] == 'big')
        ty = [X.words(MOREQ, story(d, 7, 18), 'How many more?'), X.words(FEWQ, story(d, 7, 18), 'How many fewer?'), X.words(OTHER, o, 'How many does the other child have?', True)]
        ex = [word(X.pick(lambda: story(d, 11, 18)(('Fatima has {a} grapes. Adam has {b} grapes.', 'How many more grapes does Fatima have than Adam?', 'more grapes', 'Fatima', 'Adam')))), word(X.pick(lambda: o(('small', ('Lulwa has {a} coins. Saad has {b} fewer coins than Lulwa.', 'How many coins does Saad have?', 'coins', 'Lulwa', 'Saad')))))]
    elif t == 'add-within-20-pick-a-fast-way':
        f = lambda: Jmp(R(7, 10), R(2, 9), '+'); far = lambda s: s.A - s.B > 1; n_ = near(slug, info)
        ty = [X.three(f, lambda s: s.y > 1, 'Make 10 first', far), n_['types'][0], X.words(G2ADD, story(add, 11, 18, f=lambda s: s.A < 10), 'Solve a word problem')]; ex = [prob(X.pick(f, far)), n_['exit'][0]]
    else:
        f = lambda: Think(R(11, 19), R(2, 10)); ty = [X.three(f, lambda s: 5 < s.B < 9 and s.A < 16 and s.A - 10 != 10 - s.B), X.rt(f, lambda s: s.B > 5), X.words(G2SUB, story(sub, 11, 18, f=lambda s: s.r < 10), 'Solve a word problem', True)]; ex = [prob(X.pick(f)), prob(X.pick(f))]
    out = X.done(ty, ex); return dict(out, grade=slug[1], cls=slug[:2])

LIST = ['g1-word-problems-join-and-take-away', 'g1-word-problems-put-together-and-take-apart', 'g1-word-problems-how-many-more-how-many-fewer', 'g2-add-within-20-pick-a-fast-way', 'g2-subtract-within-20-think-of-the-add-fact']
def lessons():
    I_ = index(); m = 'g1-find-the-missing-number-within-20'; return {m: missing(m, I_[m]), **{s: lesson(s, I_[s]) for s in LIST}}
