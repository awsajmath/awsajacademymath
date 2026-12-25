"""Mastery Practice, time: days of the week, months, seconds minutes and hours, hours in a day, the digital clock, the 24-hour clock, the calendar."""
import calendar as CAL
from qf_base import *
from pics import clock
from qf_best import cards, match
from qf_mix import mk, fit, cvT, boxT, WK, DY, YR

DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']; MON = list(CAL.month_name)[1:]
ord_ = lambda n: f'{n}' + ('th' if 10 < n % 100 < 14 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th'))

# ------------------------------------------------------------------ pick the right word, or match things to words
dot = lambda t: t if t.endswith('.') else t + '.'
def words3(o, on=None):
    s = ''
    for i, t in enumerate(o): s += rect_(50, 5 + i * 38, 120, 32, r=8) + tx(110, 27 + i * 38, t, 19) + (f'<ellipse cx="110" cy="{21 + i * 38}" rx="70" ry="18.5" fill="none" stroke="{RE}" stroke-width="3.2"/>' if i == on else '')
    return svg(120, s)
ch_ = lambda o, on=None: words3(o, on) if len(o) > 2 else cards(o, on, z=19)
def pickT(r, name, q, items, tips, ch, mq, opts=None, mname='Match:', howc=None, big_=False):
    """items = (thing, answer, all the choices, why, short name). tips = the steps of the tool. howc = steps of a circle problem (item)"""
    I = list(items); r.shuffle(I)
    def tl(L, A, h): return nline(0, len(L) + 1, 1e9, [[i + 1, p[4], p[1], 'oyg'[i % 3]] + ([i % 2] if len(L) > 2 else []) for i, p in enumerate(L)], [], [(tips[0], 0, 0), (tips[1], 0, 0), (f'Think of the real thing. [a:{A}].', len(L), 0, tips[2], tips[3])], A, h, k='timeline')
    cv = (['Say the thing out loud.', 'Act it out.', 'Say the answer in a full sentence.'], ['Look at the words.', 'Think: when do I do this? How long does it take?', 'Circle 1.'])
    def cir(p, done=0):
        t, a, o, why, sh = p; o = list(o); r.shuffle(o); i = o.index(a); return mk(q.format(t=t), [w.format(a=a, why=why) for w in howc], a, [tl([p], a, cap(sh) + ':')], (f'I think of a real day. / {why}', f'The answer is [{a}].'), cv, ch_(o), ch_(o, i), a, done, big_)
    used = [set() for _ in I]
    def mat(done=0):
        while True:
            L = r.sample(I, 3); k = frozenset(p[0] for p in L)
            if len({p[1] for p in L}) == 3 and k not in S: S.add(k); break
        o = L[:]
        while [p[1] for p in o] == [p[1] for p in L]: r.shuffle(o)
        lf, rt = [p[4] for p in L], [p[1] for p in o]; J = [(i, rt.index(p[1])) for i, p in enumerate(L)]; A = ', '.join(f'{p[4]}: {p[1]}' for p in L)
        return mk(mq, [f'{cap(L[0][4])}: [[{L[0][1]}]]', f'{cap(L[1][4])}: [[{L[1][1]}]]', f'Last, {L[2][4]}: [[{L[2][1]}]]'], A, [tl(L, A, mname)], ('I think of the real things. / I start with the one I know best.', f'{cap(L[0][4])}: [{L[0][1]}].'), cv, match(lf, rt), match(lf, rt, J), f'{L[2][4]}: {L[2][1]}', done, big_)
    S = set(); return typ(name, ch, [cir(I[0], 1), cir(I[1]), cir(I[2]), cir(I[3]), mat(), mat()], [cir(I[4]), mat()])

# ------------------------------------------------------------------ a list of names in order: days or months
def rows(L, on=(), col=False, side_=None, W=None):
    """names in boxes from the top down; None = an empty box; on = boxes in yellow"""
    n = len(L); h = 34 if n < 5 else 28; w = W or (128 if side_ else 150); x = 214 - w if side_ else (220 - w) / 2; o = ''
    for i, t in enumerate(L):
        o += rect_(x, 3 + i * h, w, h - 4, YE if col and i in on else '#fff', r=5) + (tx(x + w / 2, 3 + i * h + h * .62, t, 18) if t else '') + (tx(x - 8, 3 + i * h + h * .62, side_[i], 16, '#111', 'end') if side_ else '')
    return svg(n * h + 6, o)
class Seq:
    def __init__(s, L, word): s.L, s.w, s.n = L, word, len(L); s.wrap = word == 'day'
    def at(s, i): return s.L[i % s.n]
    def tl(s, i, pts, steps, A, h):          # pts = index offsets from i, in order
        return nline(0, len(pts) + 1, 1, [[k + 1, s.at(i + d), w, c, k % 2] for k, (d, w, c) in enumerate(pts)], [], steps, A, h, k='timeline')
    def cv(s): return ([f'Say the {s.w}s together from the start.', f'Clap on each {s.w}.', 'Stop and say the next one.'], [f'Point to the {s.w} you know.', 'Go down 1 for after. Go up 1 for before.', 'Say the word.'])
    def ok(s, i, a, b): return s.wrap or 0 <= i + a and i + b < s.n
    def draws(s, r, U, lo, hi):
        while True:
            i = r.randrange(s.n)
            if s.ok(i, lo, hi) and i not in U: U.add(i); return i
    def missT(s, r):
        """4 names, 1 or 2 are missing"""
        U, V = set(), set(); w = s.w
        def one(done=0):
            i = s.draws(r, U, 0, 3); k = r.choice((1, 2)); N = [s.at(i + j) for j in range(4)]; A = N[k]
            return mk(f'Which {w} is missing?', [f'Start at the top: [[{N[0]}]]', f'Stop at the empty box: after [[{N[k - 1]}]]', f'Say the next one: [[{A}]]'], A, [s.tl(i, [(j, '?' if j == k else '', 'g' if j == k else 'y') for j in range(k + 1)], [(f'Say them in order. Start with [y:{N[0]}].', 1, 0), (f'{N[k - 1]} is [o:just before] the empty box.', k, 0), (f'After {N[k - 1]} comes [a:{A}].', k + 1, 0, f'The {w}s always come in the same order.', f'*{A}* comes after {N[k - 1]}.')], A, 'Missing:')], (f'I say the {w}s in order. / I stop at {N[k - 1]}.', f'Next is [{A}].'), s.cv(), rows([n if j != k else None for j, n in enumerate(N)]), rows(N, (k,), True), A, done, True)
        def two(done=0):
            i = s.draws(r, V, 0, 3); N = [s.at(i + j) for j in range(4)]; g = r.choice(((1, 3), (1, 2), (2, 3))); A = ' and '.join(N[k] for k in g); m = [n if j not in g else None for j, n in enumerate(N)]
            return mk(f'Write the 2 missing {w}s.', [f'Start at the top: [[{N[0]}]]', f'Stop at the empty box: write [[{N[g[0]]}]]', f'Say the next one: write [[{N[g[1]]}]]'], A, [s.tl(i, [(j, '', 'g' if j in g else 'y') for j in range(4)], [(f'Say them in order. Start with [y:{N[0]}].', 1, 0), (f'The first empty box is [o:{N[g[0]]}].', g[0] + 1, 0), (f'The 2 missing {w}s are [a:{A}].', 4, 0, f'The {w}s always come in the same order.', f'They are *{A}*.')], A, 'Missing:')], (f'I say the {w}s in order. / I start at {N[0]}.', f'They are [{A}].'), s.cv(), rows(m), rows(N, g, True), A, done, True)
        i = s.draws(r, set(), 0, 3); N = [s.at(i + j) for j in range(4)]
        ch = chart('Say them in order', f'Which {w} is missing?', [('Start at the top', f'Say each {w} in order: {{b:{N[0]}}}, {{b:{N[1]}}} ...', rows([N[0], N[1], None, N[3]], (0,), True)), ('Stop at the empty box', f'It comes after {{b:{N[1]}}}.', rows([N[0], N[1], None, N[3]], (2,), True)), ('Say the next one', f'After {N[1]} comes {{y:{N[2]}}}. {{g:✓}}', rows(N, (2,), True))], f'Do not jump over a {w}.' + (' After Saturday comes Sunday.' if s.wrap else ''), f'“{N[0]}, {N[1]}, {N[2]}, {N[3]}.”')
        return typ('Which one is missing?', ch, [one(1), one(), one(), one(), two(), two()], [one(), two()])
    def nextT(s, r):
        U, V = {'before': set(), 'after': set()}, set(); w = s.w
        def one(k, done=0):
            d = 1 if k == 'after' else -1; i = s.draws(r, U[k], -1, 1); X, A = s.at(i), s.at(i + d); P_ = [X, None] if d > 0 else [None, X]; F = [X, A] if d > 0 else [A, X]
            return mk(f'Which {w} comes {k} {X}?', [f'Find the {w}: [[{X}]]', f'Before or after? Go [[{"down" if d > 0 else "up"}]] 1', f'Write it: [[{A}]]'], A, [s.tl(i, [(0, '', 'y'), (1, 'after', 'g')] if d > 0 else [(-1, 'before', 'g'), (0, '', 'y')], [(f'Find [y:{X}].', 1 if d > 0 else 0, 0), (f'[o:{cap(k)}] means the one {"that comes next" if d > 0 else "that came first"}.', 1 if d > 0 else 0, 0), (f'{cap(k)} {X}: [a:{A}].', 2, 0, f'The {w}s always come in the same order.', f'*{A}* comes {k} {X}.')], A, f'{cap(k)} {X}:')], (f'I find {X}. / {cap(k)} means the one {"next" if d > 0 else "just before"}.', f'It is [{A}].'), s.cv(), rows(P_), rows(F, (1 if d > 0 else 0,), True), A, done, True)
        def two(done=0):
            i = s.draws(r, V, -1, 1); a, X, c = s.at(i - 1), s.at(i), s.at(i + 1); A = f'{a} and {c}'
            return mk(f'Write the {w} before and the {w} after {X}.', [f'Before {X}: [[{a}]]', f'After {X}: [[{c}]]', f'Say all 3: [[{a}, {X}, {c}]]'], A, [s.tl(i, [(-1, 'before', 'o'), (0, '', 'y'), (1, 'after', 'g')], [(f'Find [y:{X}]. It is in the middle.', 0, 0), (f'Before {X} comes [o:{a}].', 2, 0), (f'The 2 {w}s are [a:{A}].', 3, 0, f'The {w}s always come in the same order.', f'*{a}*, {X}, *{c}*.')], A, 'Before and after:')], (f'I find {X}. / Before is {a}.', f'I write [{A}].'), s.cv(), rows([None, X, None]), rows([a, X, c], (0, 2), True), A, done, True)
        i = s.draws(r, set(), -1, 1); a, X, c = s.at(i - 1), s.at(i), s.at(i + 1)
        ch = chart('Before and after', f'Which {w} comes after {X}?', [(f'Find the {w}', f'Find {{b:{X}}}.', rows([a, X, c], (1,), True)), ('Before or after?', f'{{o:After}}: go down 1. Before: go up 1.', rows([a, X, c], (2,), True)), ('Write it', f'After {X} comes {{y:{c}}}. {{g:✓}}', svg(108, big(c, 32, 30)))], f'“Before” goes back. Before {X} is {a}.', f'“{c} comes after {X}.”')
        return typ('Before and after', ch, [one('after', 1), one('before'), one('before'), one('after'), two(), two()], [one('after'), two()])
    def todayT(s, r):
        U, V = {1: set(), -1: set()}, set(); LB3 = ['yesterday', 'today', 'tomorrow']; N3 = lambda i: [s.at(i - 1), s.at(i), s.at(i + 1)]
        def one(d, done=0):
            i = s.draws(r, U[d], -1, 1); X, A = s.at(i), s.at(i + d); k = 'tomorrow' if d > 0 else 'yesterday'; v = 'is' if d > 0 else 'was'
            return mk(f'Today is {X}. What day {v} {k}?', [f'Find today: [[{X}]]', f'Up or down? {cap(k)}: go [[{"down" if d > 0 else "up"}]] 1', f'Write it: [[{A}]]'], A, [s.tl(i, [(0, 'today', 'y'), (1, k, 'g')] if d > 0 else [(-1, k, 'g'), (0, 'today', 'y')], [(f'Today is [y:{X}].', 1 if d > 0 else 0, 0), (f'{cap(k)} is the day [o:{"after" if d > 0 else "before"}] today.', 1 if d > 0 else 0, 0), (f'{cap(k)}: [a:{A}].', 2, 0, 'Yesterday, today, tomorrow: 3 days in order.', f'{cap(k)} {v} *{A}*.')], A, cap(k) + ':')], (f'Today is {X}. / {cap(k)} is the day {"after" if d > 0 else "before"} today.', f'{cap(k)} {v} [{A}].'), s.cv(), rows([None, X, None], side_=LB3), rows([s.at(i - 1) if d < 0 else None, X, s.at(i + 1) if d > 0 else None], (0 if d < 0 else 2,), True, LB3), A, done, True)
        def two(done=0):
            i = s.draws(r, V, -1, 1); a, X, c = N3(i); A = f'{a} and {c}'
            return mk(f'Today is {X}. Write yesterday and tomorrow.', [f'Yesterday: the day before {X}: [[{a}]]', f'Tomorrow: the day after {X}: [[{c}]]', f'Say all 3: [[{a}, {X}, {c}]]'], A, [s.tl(i, [(-1, 'yesterday', 'o'), (0, 'today', 'y'), (1, 'tomorrow', 'g')], [(f'Today is [y:{X}].', 0, 0), (f'Yesterday was [o:{a}].', 2, 0), (f'Yesterday and tomorrow: [a:{A}].', 3, 0, 'Yesterday, today, tomorrow: 3 days in order.', f'*{a}*, {X}, *{c}*.')], A, 'The 2 days:')], (f'Today is {X}. / Yesterday was {a}.', f'I write [{A}].'), s.cv(), rows([None, X, None], side_=LB3), rows([a, X, c], (0, 2), True, LB3), A, done, True)
        i = s.draws(r, set(), -1, 1); a, X, c = N3(i)
        ch = chart('Today and tomorrow', f'Today is {X}. What day is tomorrow?', [('Find today', f'Today is {{b:{X}}}.', rows([None, X, None], (1,), True, LB3)), ('Up or down?', f'{{o:Tomorrow}}: go down 1. Yesterday: go up 1.', rows([None, X, c], (2,), True, LB3)), ('Write it', f'Tomorrow is {{y:{c}}}. {{g:✓}}', svg(108, big(c, 32, 30)))], f'“Yesterday” is the day before. Yesterday was {a}.', f'“Today is {X}. Tomorrow is {c}.”')
        return typ('Yesterday, today, tomorrow', ch, [one(1, 1), one(-1), one(-1), one(1), two(), two()], [one(1), two()])
def yearP(on=None, col=False, nums=0):
    o = ''
    for i, m in enumerate(MON): x, y = 4 + i % 4 * 54, 4 + i // 4 * 40; o += rect_(x, y, 50, 36, ('#C4C4C4' if not col else YE) if i == on else '#fff', r=4) + tx(x + 25, y + 24, m[:3], 17) + (tx(x + 9, y + 12, str(i + 1), 11, BL) if col and i < nums else '')
    return svg(126, o)
def numT(r):
    U = supply(r, range(2, 12)); cv = (['Say the months from January.', 'Hold up 1 finger for each month.', 'Stop at the month. Say the number.'], ['Point to January. Say 1.', 'Go along the row. Count each box.', 'Stop at the month.'])
    def tl(i, A): m = MON[i - 1]; return nline(0, 13, 1, [[1, 'January', '1', 'y'], [i, m, str(i), 'g', 1]], [[j, j + 1, '', 'o'] for j in range(1, i)], [('January is month [y:1].', 1, 0), (f'Count on: [o:{", ".join(map(str, range(1, i + 1)))}].' if i < 7 else f'Count on: [o:1, 2, 3 ... {i}].', 2, i - 1), (f'{m} is month [a:{A}].', 2, i - 1, 'A year has 12 months.', f'{m} is number *{A}*.')], A, 'Number:', k='timeline')
    def f(draw, done=0):
        i = U(); m = MON[i - 1]; A = str(i); c = f'1, 2, 3 ... {i}' if i > 6 else ', '.join(map(str, range(1, i + 1)))
        return mk(f'Color {m}. What number is it?' if draw else 'The gray month: what number is it?', ['Start at January: number [[1]]', f'Count the boxes: [[{c}]]', f'Write the number: [[{A}]]'], A, [tl(i, A)], (f'I start at January. / I count: {c}.', f'{m} is number [{A}].'), cv, yearP(None if draw else i - 1), yearP(i - 1, True, i), A, done, True)
    i = U(); m = MON[i - 1]; ch = chart('Count the months', f'What number is {m}?', [('Start at January', 'January is number {b:1}.', yearP(0, True, 1)), ('Count the boxes', f'Go along each row. Stop at {{o:{m}}}.', yearP(i - 1, True, i)), ('Write the number', f'{m} is number {{y:{i}}}. {{g:✓}}', svg(126, big(str(i), 44, 32)))], 'January is 1, not 0. A year has 12 months.', f'“{m} is month number {i}.”')
    return typ('Count the months', ch, [f(0, 1), f(0), f(0), f(0), f(1), f(1)], [f(0), f(1)])

# ------------------------------------------------------------------ seconds, minutes, hours (Kindergarten)
SMH = [('to blink 1 time', 'seconds', 'blink'), ('to clap 2 times', 'seconds', 'clap'), ('to jump 3 times', 'seconds', 'jump'), ('to sit down', 'seconds', 'sit down'), ('to say your name', 'seconds', 'say my name'), ('to eat a snack', 'minutes', 'eat a snack'), ('to brush your teeth', 'minutes', 'brush teeth'), ('to take a shower', 'minutes', 'shower'), ('to get dressed', 'minutes', 'get dressed'), ('to draw a picture', 'minutes', 'draw'), ('to sleep at night', 'hours', 'sleep'), ('to be at school', 'hours', 'school day'), ('to fly to another country', 'hours', 'fly far')]
WH = {'seconds': 'It is very fast.', 'minutes': 'It takes a little time.', 'hours': 'It takes a very long time.'}; RK = {'seconds': 0, 'minutes': 1, 'hours': 2}
TIPS = ['[y:Seconds] are very fast. Clap 1 time: about 1 second.', '[o:Minutes] are longer. 1 minute has 60 seconds. [g:Hours] are very long.', 'Seconds, minutes, hours: from short to long.', 'Think of the *real* time.']
def smhT(r):
    I = [(t, a, ('seconds', 'minutes', 'hours'), WH[a], s) for t, a, s in SMH]; p = r.choice([x for x in I if x[1] == 'minutes'])
    ch = chart('Seconds, minutes, hours', f'How long does it take {p[0]}?', [('Know the 3 words', '{b:Seconds}: very fast. {o:Minutes}: longer. {g:Hours}: very long.', rows(['seconds', 'minutes', 'hours'], (), True)), ('Think of the real thing', f'It takes a little time.', rows(['seconds', 'minutes', 'hours'], (1,), True)), ('Pick the word', f'It takes {{y:minutes}}. {{g:✓}}', words3(['seconds', 'minutes', 'hours'], 1))], '1 hour is longer than 1 minute. 1 minute is longer than 1 second.', '“It takes minutes.”')
    J = [x for x in I if x is not p]; r.shuffle(J); G = {a: [x for x in J if x[1] == a] for a in RK}; J = [G['seconds'][0], G['hours'][0], G['minutes'][0], G['seconds'][1], G['minutes'][1]] + [x for a in RK for x in G[a][2 if a != 'hours' else 1:]]
    class R2:          # keeps the order of the 5 circle problems
        def shuffle(s, L): r.shuffle(L) if len(L) < 5 else None
        def __getattr__(s, k): return getattr(r, k)
    return pickT(R2(), 'Seconds, minutes or hours?', 'How long does it take {t}? Circle 1.', J, TIPS, ch, 'Draw a line from each thing to its time.', howc=['Know the 3 words', 'Think of the real thing: [[{why}]]', 'Pick the word: [[{a}]]'], big_=True)
def two2(a, b, W=None, col=False):
    o = ''
    for i, (t, nm) in enumerate(((a, 'A'), (b, 'B'))): y = 6 + i * 52; o += tx(14, y + 29, nm, 20) + rect_(32, y, 180, 44, (YE if W == nm else '#fff') if col else '#fff', r=6) + tx(122, y + 28, t, fit(t, 168, 19))
    return svg(112, o)
def longerT(r):
    seen = set(); V = {}
    def pick():
        while True:
            x, y = r.sample(SMH, 2)
            if x[1] != y[1] and frozenset((x, y)) not in seen: seen.add(frozenset((x, y))); return (x, y) if (RK[x[1]] > RK[y[1]]) == (len(seen) in (1, 3, 4, 7)) else (y, x)
    def tl(x, y, A, w): L, H = sorted((x, y), key=lambda q: RK[q[1]]); return nline(0, 3, 1e9, [[1, f'{"A" if L is x else "B"}: {L[2]}', L[1], 'y'], [2, f'{"A" if H is x else "B"}: {H[2]}', H[1], 'g']], [], [(f'{cap(L[2])}: [y:{L[1]}].', 1, 0), (f'{cap(H[2])}: [g:{H[1]}].', 2, 0), (f'{cap(w)} time: [a:{A}].', 2, 0, 'Seconds are short. Minutes are longer. Hours are very long.', f'*{A}* takes {w} time.')], A, cap(w) + ':', k='timeline')
    cv = (['Do the 2 things, or act them out.', 'Which one stops first?', 'The other one takes more time.'], ['Say seconds, minutes or hours for A.', 'Do the same for B.', 'Compare the 2 words.'])
    def one(w, done=0):
        x, y = pick(); hi = 'A' if RK[x[1]] > RK[y[1]] else 'B'; W = hi if w == 'more' else 'AB'.replace(hi, ''); return mk(f'Which takes {w} time, A or B?', [f'Look at A: [[{x[1]}]]', f'Look at B: [[{y[1]}]]', f'Compare: [[{W}]] takes {w} time'], f'{W} takes {w} time', [tl(x, y, W, w)], (f'A takes {x[1]}. / B takes {y[1]}.', f'[{W}] takes {w} time.'), cv, two2(x[2], y[2]), two2(x[2], y[2], W, True), W, done)
    def dr(a, done=0):
        G = [x for x in SMH if x[1] == a]; ex = r.choice(G); return mk(f'Draw 1 thing that takes {a}.', [f'Think: {a}. [[{WH[a]}]]', f'Draw it. It takes [[{a}]]'], f'Any thing that takes {a} is right: {ex[2]}, for example.', [nline(0, len(G) + 1, 1e9, [[i + 1, q[2], a, 'g', i % 2] for i, q in enumerate(G)], [], [(f'{cap(a)}: [y:{WH[a][0].lower() + WH[a][1:-1]}].', 0, 0), (f'Here are some things that take [a:{a}]. Draw 1 of them, or your own.', len(G), 0, 'You can pick your own thing.', f'It takes *{a}*.')], a, 'It takes:', k='timeline')], (f'I think of things that take {a}. / {WH[a]}', f'It takes [{a}].'), cv, svg(120, rect_(10, 4, 200, 112, r=6)), svg(120, rect_(10, 4, 200, 112, r=6) + big(ex[2], 28, 30) + tx(110, 100, f'It takes {a}.', 16)), a, done)
    x, y = pick(); hi = 'A' if RK[x[1]] > RK[y[1]] else 'B'; H = x if hi == 'A' else y
    ch = chart('More or less time?', 'Which takes more time, A or B?', [('Look at A', f'A takes {{b:{x[1]}}}.', two2(x[2], y[2], 'A', True)), ('Look at B', f'B takes {{o:{y[1]}}}.', two2(x[2], y[2], 'B', True)), ('Compare', f'{cap(H[1])} are longer. {{y:{hi}}} takes more time. {{g:✓}}', svg(112, big(hi, 44, 24)))], 'Seconds are short. Hours are long.', f'“{hi} takes {H[1]}. It takes more time.”')
    d = ['seconds', 'minutes', 'hours']; r.shuffle(d)
    return typ('More or less time?', ch, [one('more', 1), one('less'), one('less'), one('more'), dr(d[0]), dr(d[1])], [one('more'), dr(d[2])])
def smhR(r, who):
    J = SMH[:]; r.shuffle(J); G = {a: [x for x in J if x[1] == a] for a in RK}; cv = (['Act it out.', 'Count while you do it.', 'Say: seconds, minutes or hours.'], ['Read the thing.', 'Think of the real time.', 'Is the word right?']); U = iter([G['hours'][0], G['seconds'][0], G['minutes'][0], G['seconds'][1]])
    def tl(x): return nline(0, 4, 1e9, [[1, 'seconds', 'very fast', 'y'], [2, 'minutes', 'longer', 'o'], [3, 'hours', 'very long', 'g']], [], [('[y:Seconds] are very fast.', 1, 0), ('[o:Minutes] are longer. [g:Hours] are very long.', 3, 0), (f'{cap(x[2])}: [a:{x[1]}].', 3, 0, WH[x[1]], f'It takes *{x[1]}*.')], x[1], cap(x[2]) + ':', k='timeline')
    pic = lambda x, a, col=False: svg(104, rect_(10, 2, 200, 38, r=6) + tx(110, 28, x[2], fit(x[2], 180, 21)) + tx(110, 59, 'takes', 15, '#111', 'middle', 400) + rect_(50, 67, 120, 34, (YE if col else '#fff'), r=6) + (tx(110, 91, a, 20, '#111') if a else ''))
    def right(ok, done=0):
        x = next(U); W = who.pop(); s = x[1] if ok else {'seconds': 'hours', 'minutes': 'seconds', 'hours': 'seconds'}[x[1]]; Y = f'{WH[x[1]]} So it takes {x[1]}.'
        return mk(f'{W} says it takes {s} {x[0]}. Is {W} right?'.replace('your', 'the'  if 0 else 'your'), [f'Think of the real thing: [[{WH[x[1]]}]]', f'Pick the word: [[{x[1]}]]', f'Is {W} right? [[{"Yes" if ok else "No"}]]'], f'{"Yes" if ok else "No"}. {Y}', [tl(x)], (f'I think of the real thing. / {WH[x[1]]}', f'It takes [{x[1]}].'), cv, pic(x, s), pic(x, x[1], True), x[1], done, True)
    def fix(a, done=0):
        x = G[a][2 if a != 'hours' else 1]; W = who.pop(); s = {'seconds': 'hours', 'minutes': 'hours', 'hours': 'seconds'}[a]
        return mk(f'{W} writes {s} for “{x[2]}.” Write the right word in the box.', [f'Think of the real thing: [[{WH[a]}]]', f'Pick the word: [[{a}]]'], a, [tl(x)], (f'I think of the real thing. / {WH[a]}', f'I write [{a}].'), cv, pic(x, ''), pic(x, a, True), a, done, True)
    x = ('to wash your hands', 'seconds', 'wash hands'); x = ('to put on a hat', 'seconds', 'put on a hat')
    ch = chart('Is it right?', 'Omar says it takes hours to put on a hat.', [('Think of the real thing', 'Putting on a hat is {b:very fast}.', pic(x, 'hours')), ('Pick the word', 'Very fast means {y:seconds}.', rows(['seconds', 'minutes', 'hours'], (0,), True)), ('Is Omar right?', 'No. {r:Omar is not right. Hours are very long.}', svg(118, big('seconds', 32, 34)))], 'Think first. Then say yes or no.', '“It is very fast. It takes seconds.”')
    y = [True, False]; r.shuffle(y); a = ['minutes', 'seconds', 'hours']; r.shuffle(a)
    return typ('Is it right?', ch, [right(False, 1), right(True), right(y[0]), right(y[1]), fix(a[0]), fix(a[1])], [])

# ------------------------------------------------------------------ hours in a day
hr = lambda h: f'{h % 12 or 12} {"a.m." if h % 24 < 12 else "p.m."}'
hs = lambda n: pl(n, 'hour')
def day24(n=0, col=False, nums=False, on=None):
    o = ''
    for i in range(24): x, y = 6 + i % 12 * 17.4, 22 + i // 12 * 34; o += rect_(x, y, 17.4, 26, ('#C4C4C4' if not col else B5) if i < n else (O5 if col and nums else '#fff'), k=1.6) + (tx(round(x + 8.7, 1), y + 18, str(i + 1 if i < n else i + 1 - n), 11) if nums else '')
    return svg(94, o)
def sleepT(r):
    U = supply(r, range(5, 14)); cv = (['Draw 24 boxes on the board. 1 box is 1 hour.', 'Color the hours of sleep.', 'Count the boxes that are left.'], ['Count the gray boxes.', 'Count the white boxes.', 'Together they make 24.'])
    def tl(n, A): return nline(0, 24, 1, [[0, '0', None, 'y'], [n, str(n), None, 'o'], [24, '24', 'hours in a day', 'g']], [[0, n, 'sleep', 'y'], [n, 24, A, 'o']], [('A day has [y:24 hours].', 1, 0), (f'Sleep is [o:{hs(n)}].', 2, 1), (f'24 − {n} = {24 - n}. It is [a:{A}].', 3, 2, 'All the hours together make 24.', f'{n} + {24 - n} = 24. It is *{A}*.')], A, 'Not asleep:')
    def f(draw, done=0):
        n = U(); A = hs(24 - n); return mk(f'A day has 24 boxes. 1 box is 1 hour. Color {hs(n)} of sleep. How many hours are left?' if draw else 'The gray boxes are hours of sleep. How many hours are not gray?', ['Know this: 1 day = [[24]] hours', f'Take away the sleep: 24 − {n} = [[{24 - n}]]', f'Write it: [[{A}]]'], A, [tl(n, A)], (f'A day has 24 hours. / I take away {n}.', f'It is [{A}].'), cv, day24(0 if draw else n), day24(n, True, True), A, done)
    n = U(); A = hs(24 - n)
    ch = chart('24 hours in a day', f'You sleep {hs(n)}. How many hours are left?', [('Know this', '1 day has {b:24 hours}. 1 box is 1 hour.', day24()), ('Take away the sleep', f'24 − {{o:{n}}} = {{y:{24 - n}}}', day24(n, True, True)), ('Write it', f'There are {{y:{A}}} left. {{g:✓}}', svg(94, big(A, 32, 26)))], 'A clock has 12 numbers, but a day has 24 hours.', f'“24 take away {n} is {24 - n}. It is {A}.”')
    return typ('24 hours in a day', ch, [f(0, 1), f(0), f(0), f(0), f(1), f(1)], [f(0), f(1)])
AMPM = [('eat breakfast', '7 a.m.', '7 p.m.', 'breakfast', 'We do this in the morning.'), ('go to school', '8 a.m.', '8 p.m.', 'go to school', 'We do this in the morning.'), ('go to bed', '9 p.m.', '9 a.m.', 'bed time', 'We do this at night.'), ('eat dinner', '6 p.m.', '6 a.m.', 'dinner', 'We do this in the evening.'), ('eat lunch', '1 p.m.', '1 a.m.', 'lunch', 'We do this after noon.'), ('see the stars', '10 p.m.', '10 a.m.', 'stars', 'We do this at night.'), ('play in the park after school', '4 p.m.', '4 a.m.', 'play', 'We do this after noon.'), ('have a morning break at school', '10 a.m.', '10 p.m.', 'break', 'We do this in the morning.')]
def ampmT(r):
    I = [(t, a, (a, b), y, s) for t, a, b, s, y in AMPM]
    ch = chart('Is it a.m. or p.m.?', 'When do you wake up: 6 a.m. or 6 p.m.?', [('Know a.m. and p.m.', '{b:a.m.}: from midnight to noon. {o:p.m.}: from noon to midnight.', dayline(None, True)), ('Think of a real day', 'We wake up {b:in the morning}, before noon.', dayline({6: '6 a.m.'}, True, half=0)), ('Circle the time', 'Morning is a.m. It is {y:6 a.m.} {g:✓}', cards(['6 a.m.', '6 p.m.'], 0))], 'The number is the same, but the time is not. 6 p.m. is in the evening.', '“I wake up in the morning, so it is 6 a.m.”')
    return pickT(r, 'Is it a.m. or p.m.?', 'When do we {t}? Circle 1.', I, ['[y:a.m.] is from midnight to noon.', '[o:p.m.] is from noon to midnight.', 'Morning is a.m. Afternoon, evening and night until midnight are p.m.', 'Think: *morning* or *later*?'], ch, 'Draw a line from each thing to its time.', howc=['Know a.m. and p.m.', 'Think of a real day: [[{why}]]', 'Circle the time: [[{a}]]'])
def dayline(marks=None, col=False, half=None, hops=None, h24=False, names=None):
    """0 to 24 hours. marks = {hour: name}; h24: the numbers go to 24, else 12, 6, 12, 6, 12 with a.m. and p.m."""
    X = lambda h: 12 + h * 8.16; o = ''
    if half is not None: o += rect_(X(half * 12), 58, 98, 16, (B5, O5)[half], 'none', 0)
    o += ln(12, 66, 208, 66, '#111', 3) + ''.join(ln(X(i), 57 if i % 6 == 0 else 62, X(i), 75 if i % 6 == 0 else 70, '#111', 2.4 if i % 6 == 0 else 1.2) for i in range(25))
    for i in range(0, 25, 6): o += tx(round(min(X(i), 204), 1), 92, str(i if h24 else i % 12 or 12), 15)
    if not h24: o += tx(61, 111, 'a.m.', 16, BL if col else '#111') + tx(159, 111, 'p.m.', 16, OR if col else '#111')
    else: o += tx(110, 111, 'hours', 14, '#333', 'middle', 400)
    for a, b in hops or (): o += f'<path d="M{f1(X(a))} 52Q{f1((X(a) + X(b)) / 2)} 10 {f1(X(b))} 52" fill="none" stroke="{OR if col else "#111"}" stroke-width="2.6"/>'
    near = len(marks or {}) == 2 and max(marks) - min(marks) < 7 and not hops
    if len(marks or {}) == 2 and hops: o += ''.join(tx(round(X(h) + (4 if h == min(marks) else -4), 1), 50, t, 15, '#111', 'end' if h == min(marks) else 'start') for h, t in marks.items()); marks = {}
    for h, t in (marks or {}).items(): o += (f'<path d="M{f1(X(h))} 60l-5 -11h10z" fill="{BL if col else "#111"}"/>' + tx(round(X(h) + (4 if h == min(marks) else -4), 1), 42, t, 15, '#111', 'end' if h == min(marks) else 'start') if near else f'<path d="M{f1(X(h))} 60l-5 -11h10z" fill="{BL if col else "#111"}"/>' + tx(round(min(max(X(h), len(t) * 4.4), 220 - len(t) * 4.4), 1), 42, t, 15)) if t != 'x' else tx(round(X(h), 1), 73, '✗', 22, RE)
    return svg(116, o)
def hoursT(r, cross=True):
    """from a to b on the day line: how many hours, or when it ends"""
    P_ = [(a, n) for a in range(6, 12) for n in range(3, 11) if a + n > 12 and a + n < 21] if cross else [(a, n) for a in range(4, 10) for n in range(2, 8) if a + n < 12] + [(a, n) for a in range(13, 18) for n in range(2, 8) if a + n < 21]; r.shuffle(P_); q = []; seen = set()
    for a, n in P_:
        if (a not in [x[0] for x in q[-4:]]) and sum(1 for x in q if x[1] == n) < 2: q.append((a, n))
    U = iter(q); cv = (['Make a long line of 24 steps on the floor.', 'Stand on the start time.', 'Walk 1 step for each hour. Count.'], ['Find the start time.', 'Jump 1 hour at a time.', 'Count the jumps, not the marks.'])
    def tl(a, n, A, h):
        b = a + n; J = [[a, 12, hs(12 - a), 'y'], [12, b, hs(b - 12), 'o']] if a < 12 < b else [[a, b, hs(n), 'o']]; two = len(J) == 2
        return nline(a - 1, b + 1, 1, [[a, hr(a), None, 'y']] + ([[12, 'noon', None, 'y']] if two else []) + [[b, hr(b), None, 'g']], J, [(f'Start at [y:{hr(a)}].', 1, 0), (f'From {hr(a)} to noon: [y:{hs(12 - a)}].' if two else f'Jump 1 hour at a time: [o:{hs(n)}].', 2, 1), (f'From noon to {hr(b)}: {hs(b - 12)}. The answer is [a:{A}].' if two else f'The answer is [a:{A}].', 3 if two else 2, 2 if two else 1, 'Noon is 12 p.m. It is in the middle of the day.', f'From {hr(a)} to {hr(b)} is *{hs(n)}*.')], A, h)
    def rd(done=0):
        a, n = next(U); b = a + n; A = hs(n); th = r.choice(('The trip', 'The visit', 'The event')); two = a < 12 < b
        return mk(f'{th} starts at {dot(hr(a))} It ends at {dot(hr(b))} How many hours is it?', ([f'Find the start: [[{hr(a)}]]', f'Jump to noon and on: [[{12 - a}]] and [[{b - 12}]]', f'Add: {12 - a} + {b - 12} = [[{A}]]'] if two else [f'Find the start: [[{hr(a)}]]', f'Count the hours to {hr(b)}: [[{n}]]', f'Write it: [[{A}]]']), A, [tl(a, n, A, 'It takes:')], (f'I start at {hr(a)}. / I count the hours to {hr(b)}.', f'It is [{A}].'), cv, dayline({a: hr(a), b: hr(b)}), dayline({a: hr(a), b: hr(b)}, True, hops=[(a, 12), (12, b)] if two else [(a, b)]), A, done)
    def dr(done=0):
        a, n = next(U); b = a + n; A = hr(b); th = r.choice(('A trip', 'A visit', 'An event')); two = a < 12 < b
        return mk(f'{th} starts at {dot(hr(a))} It takes {hs(n)}. Draw the jump. When does it end?', ([f'Find the start: [[{hr(a)}]]', f'Jump to noon and on: {12 - a} and [[{b - 12}]]', f'The end is [[{A}]]'] if two else [f'Find the start: [[{hr(a)}]]', f'Count the hours: jump [[{n}]]', f'Write it: [[{A}]]']), A, [tl(a, n, A, 'It ends at:')], (f'I start at {hr(a)}. / I go on {hs(n)}.', f'It ends at [{A}].'), cv, dayline(), dayline({b: A}, True, hops=[(a, 12), (12, b)] if two else [(a, b)]), A, done)
    a, n = next(U); b = a + n; two = a < 12 < b
    ch = chart('Hours on the day line', f'From {hr(a)} to {hr(b)}: how many hours?', [('Find the start', f'Start at {{b:{hr(a)}}}. Each small space is 1 hour.', dayline({a: hr(a)}, True)), ('Jump to noon and on' if two else 'Count the hours', f'To noon: {{b:{hs(12 - a)}}}. Then {{o:{hs(b - 12)}}}.' if two else f'Jump to {hr(b)}: {{o:{hs(n)}}}.', dayline({}, True, hops=[(a, 12), (12, b)] if two else [(a, b)])), ('Add' if two else 'Write it', f'{12 - a} + {b - 12} = {{y:{n}}}. It is {{y:{hs(n)}}}. {{g:✓}}' if two else f'It is {{y:{hs(n)}}}. {{g:✓}}', svg(116, big(hs(n), 32, 34)))], 'Count the jumps, not the marks. Do not count the start time.', f'“From {hr(a)} to {hr(b)} is {hs(n)}.”')
    return typ('Hours on the day line', ch, [rd(1), rd(), rd(), rd(), dr(), dr()], [rd(), dr()])

# ------------------------------------------------------------------ clocks: digital, analog, 24 hours
h12 = lambda t: t // 60 % 12 or 12
dg = lambda t: f'{h12(t)}:{t % 60:02d}'
ap = lambda t: 'a.m.' if t % 1440 < 720 else 'p.m.'
f12 = lambda t: f'{dg(t)} {ap(t)}'
f24 = lambda t: f'{t // 60:02d}:{t % 60:02d}'
def digi(t, cx=110, y=26, w=150, col=False, on=False, tail=None, hi=''):
    """a digital clock; t = its words, None = empty with only the 2 dots"""
    h = w * .46; z = w * .285; o = rect_(cx - w / 2, y, w, h, '#222', '#222', 2, 8) + rect_(cx - w / 2 + 6, y + 6, w - 12, h - 12, (YE if on else '#EAF7EA') if col else '#fff', '#222', 1, 4)
    a, b = t.split(':') if t else ('', ''); m = y + h / 2 + z * .35; o += tx(cx, round(m - z * .05, 1), ':', round(z, 1)) + (tx(round(cx - z * .22, 1), round(m, 1), a, round(z, 1), BL if hi == 'h' else '#111', 'end') + tx(round(cx + z * .22, 1), round(m, 1), b, round(z, 1), OR if hi == 'm' else '#111', 'start') if t else '')
    return o
both = lambda t, dt, tail='', col=False, on=False, H=150, circ=None: svg(H, clock(t, 62, 74, 58, col=col) + digi(dt, 172, 40, 88, col, on) + (tail_(circ, col) if tail == '?' else tx(172, 108, tail, 18) if tail else ''))
def tail_(c=None, col=False): return tx(149, 110, 'a.m.', 17) + tx(195, 110, 'p.m.', 17) + (f'<ellipse cx="{149 if c == "a.m." else 195}" cy="104" rx="22" ry="14" fill="none" stroke="{RE}" stroke-width="3"/>' if c else '')
past = lambda t: f"{h12(t)} o'clock" if t % 60 == 0 else f'half past {h12(t)}' if t % 60 == 30 else f'quarter past {h12(t)}' if t % 60 == 15 else f'{t % 60} minutes past {h12(t)}'
where = lambda t: f'at {h12(t)}' if t % 60 == 0 else f'halfway between {h12(t)} and {h12(t + 60)}' if t % 60 == 30 else f'after {h12(t)}'
long_ = lambda t: f'at {t % 60 // 5 or 12}'
ck = lambda t, **k: dict(k='clock', time=dg(t), **k)
def cl_nl(t, A, h='Time:'): h_, m = h12(t), t % 60; return nline(0, 60, 5, [[0, f'{h_}:00', None, 'y'], [m, dg(t), None, 'g']] if m else [[0, f'{h_}:00', None, 'g'], [60, f'{h12(t + 60)}:00', None, 'y']], [[0, m, f'{m} minutes', 'o']] if m else [], [(f'The hour is [y:{h_}].', 1, 0), (f'The minutes are [o:{m:02d}].', 2 if m else 1, 1 if m else 0), (f'The time is [a:{A}].', 2, 1 if m else 0, 'The hour comes first. Then come the minutes.', f'It is *{A}*.')], A, h, k='timeline')
CVc = (['Set the time on a real clock.', 'Say the hour first.', 'Then say the minutes.'], ['Look at the number before the 2 dots: the hour.', 'Look at the number after the 2 dots: the minutes.', 'Say the time.'])
def digT(r, back=False):
    """digital to words, and digital to hands; back: hands to digital, words to digital"""
    V = [h * 60 + m for h in range(1, 13) for m in (0, 5, 10, 15, 20, 25, 30, 35, 40, 50)]; T_ = supply(r, V); D_ = lambda t, c=False, on=False, hi='': svg(120, digi(dg(t), col=c, on=on, hi=hi))
    def nx(ok=lambda t: True): return T_(ok)
    def words(done=0):
        t = nx(lambda t: 0 < t % 60 <= 40); A = past(t); return mk('Write the time in words.', [f'Before the 2 dots: hour [[{h12(t)}]]', f'After the 2 dots: [[{t % 60}]] minutes', 'Write the words' + (' (30 is half)' if t % 60 == 30 else ' (15 is a quarter)' if t % 60 == 15 else '') + f': [[{A}]]'], A, [cl_nl(t, A)], (f'The hour is {h12(t)}. / The minutes are {t % 60}.', f'It is [{A}].'), CVc, D_(t), D_(t, True, True), A, done)
    def hands(done=0):
        t = nx(); return mk(f'The digital clock shows {dg(t)}. Draw the hands to show the same time.', [f'Hour {h12(t)}: the short hand is [[{where(t)}]]', f'Minutes {t % 60:02d}: the long hand is [[{long_(t)}]]', f'Check: it is [[{dg(t)}]]'], f'{dg(t)}. Short hand {where(t)}. Long hand {long_(t)}.', [ck(t), cl_nl(t, dg(t))], (f'The short hand is {where(t)}. / The long hand is {long_(t)}.', f'It is [{dg(t)}].'), CVc, both(None, dg(t)), both(t, dg(t), col=True), dg(t), done, True)
    def read(done=0):
        t = nx(); A = dg(t); return mk('What time is it? Write it the digital way.', [f'Short hand: the hour is [[{h12(t)}]]', f'Long hand: the minutes are [[{t % 60:02d}]]', f'Write both: [[{A}]]'], A, [ck(t), cl_nl(t, A)], (f'The short hand is {where(t)}. / The long hand is {long_(t)}.', f'It is [{A}].'), CVc, both(t, None), both(t, dg(t), col=True, on=True), A, done, True)
    def fill(done=0):
        t = nx(lambda t: t % 60 not in (45, 50)); A = dg(t); return mk(f'Write this time on the digital clock: {past(t)}.', [f'Before the 2 dots: hour [[{h12(t)}]]', f'After the 2 dots: minutes [[{t % 60:02d}]]', f'Write both: [[{A}]]'], A, [cl_nl(t, A), ck(t)], (f'The hour is {h12(t)}. / The minutes are {t % 60:02d}.', f'I write [{A}].'), CVc, svg(120, digi(None)), D_(t, True, True), A, done)
    if not back:
        t = nx(lambda t: 0 < t % 60 <= 40 and t % 60 % 15); ch = chart('Read a digital clock', 'What time does the digital clock show?', [('Before the 2 dots', f'This is the {{b:hour}}: {{b:{h12(t)}}}.', D_(t, True, hi='h')), ('After the 2 dots', f'These are the {{o:minutes}}: {{o:{t % 60:02d}}}.', D_(t, True, hi='m')), ('Write the words', f'It is {{y:{past(t)}}}. {{g:✓}}', svg(120, big(past(t), 26, 38)))], '3:05 is 5 minutes past 3. It is not 50 minutes.', f'“It is {past(t)}.”')
        return typ('Read a digital clock', ch, [words(1), words(), words(), words(), hands(), hands()], [words(), hands()])
    t = nx(lambda t: t % 60 not in (0, 30)); ch = chart('Hands to digital', 'What time is it? Write it the digital way.', [('Short hand: the hour', f'It is {where(t)}. The hour is {{b:{h12(t)}}}.', svg(140, clock(t, 110, 70, 64, col=True, only='h'))), ('Long hand: the minutes', f'It is {long_(t)}. Count by 5s: {{o:{t % 60:02d}}}.', svg(140, clock(t, 110, 70, 64, col=True, only='m'))), ('Write both', f'Hour, 2 dots, minutes: {{y:{dg(t)}}} {{g:✓}}', svg(140, digi(dg(t), y=34, col=True, on=True)))], 'Write 2 numbers for the minutes: 05, not 5.', f'“The hour is {h12(t)}. The minutes are {t % 60}. It is {dg(t)}.”')
    return typ('Hands to digital', ch, [read(1), read(), read(), read(), fill(), fill()], [read(), fill()])
class DigR(Dev):
    """is it right: a digital clock and what a student says"""
    big = False; ref = 'The time'
    def say(s, t): return past(t)
    def pic(s, t, col=False, hint=False): return svg(120, digi(dg(t), col=col, on=hint))
    def blank(s): return svg(120, digi(None))
    def how(s, t): return [f'Before the 2 dots: hour [[{h12(t)}]]', f'After the 2 dots: [[{t % 60}]] minutes', f'Write the words: [[{past(t)}]]']
    def first(s, t): return f'The hour is {h12(t)}. / The minutes are {t % 60}.'
    def tools(s, t): return [cl_nl(t, past(t))]
    def cv(s, t): return CVc
    def wrong(s, t):
        h, m = h12(t), t % 60
        if m in (5,): return f'{m * 10} minutes past {h}', f'WHO read {m:02d} as {m * 10}. {m:02d} means {m} minutes.'
        if 0 < m <= 55: return past((t + 60) % 720), f'WHO read the next hour. The hour is {h}.'
    def good(s, t): return f'The hour is {h12(t)}. The minutes are {t % 60}.'
    def claim(s, t, who, said): return f'{who} says it is {said}. Is {who} right?'
    def fix(s, t, who, done=0):
        w = (t + 60) % 720 if t % 60 != 5 else t + 45; A = dg(t); return mk(f'It is {past(t)}. {who} writes {dg(w)}. Write it right on the clock.', [f'Before the 2 dots: hour [[{h12(t)}]]', f'After the 2 dots: minutes [[{t % 60:02d}]]', f'Write both: [[{A}]]'], A, [cl_nl(t, A), ck(t)], (f'The hour is {h12(t)}. / The minutes are {t % 60:02d}.', f'I write [{A}].'), CVc, s.blank(), s.pic(t, True, True), A, done)

# ---- 24 hours
def to12(t):
    H = t // 60; return [f'a.m. or p.m.? [[{ap(t)}]]', 'Find the hour: ' + (f'{H} − 12 = [[{H - 12}]]' if H > 12 else 'noon is [[12]]' if H == 12 else 'midnight is [[12]]' if H == 0 else f'it stays [[{H}]]')]
def to24(t):
    H = t // 60; return [f'a.m. or p.m.? [[{ap(t)}]]', 'Find the hour: ' + (f'{H - 12} + 12 = [[{H}]]' if H > 12 else 'noon is [[12]]' if H == 12 else 'midnight is [[00]]' if H == 0 else f'it stays [[{H:02d}]]')]
def nl24(t, A, h, d12=True):
    H = t // 60; x = round(t / 60, 3); lb = (f24(t), f12(t)) if d12 else (f12(t), f24(t)); pm = t > 779
    s1 = f'Noon is [y:12:00]. After noon it is p.m.' if t >= 720 else 'Before noon it is [y:a.m.]'; s2 = f'{f24(t)} is after noon: [o:{H} − 12 = {H - 12}].' if d12 and pm else f'{f12(t)} is after noon: [o:{H - 12} + 12 = {H}].' if pm else f'The hour is [o:12] at noon.' if H == 12 else (f'Midnight: [o:00] is 12 a.m.' if H == 0 else f'The hour stays [o:{H}].')
    return nline(0, 24, 1, [[0, '00:00', 'midnight', 'y'], [12, '12:00', 'noon', 'y'], [x, lb[0], lb[1], 'g', 1]], [[12, x, f'{H - 12} hours' + (' and more' if t % 60 else '') if H > 13 else '1 hour' + (' and more' if t % 60 else ''), 'o']] if pm else [], [(s1 if s1.endswith('.') else s1 + '.', 2, 0), (s2, 2 if not pm else 2, 1 if pm else 0), (f'{f24(t) if d12 else f12(t)} is [a:{A}].', 3, 1 if pm else 0, 'The 24-hour clock does not start again after noon. It goes on: 13, 14, 15 ...', f'It is *{A}*.')], A, h, k='timeline')
CV24 = (['Stand on a line of 24 steps.', 'Noon is step 12.', 'After noon, go on: 13, 14, 15.'], ['Is it before noon or after noon?', 'After noon: use 12.', 'The minutes do not change.'])
VS = [h * 60 + m for h in list(range(1, 12)) + list(range(13, 24)) * 2 for m in (0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55)] + [12 * 60 + 30, 12 * 60 + 15, 30, 15]
def h24T(r, d12):
    """d12: 24-hour to 12-hour, and draw the hands. else: 12-hour to 24-hour, hands and the 24-hour digital clock"""
    T_ = supply(r, VS); half = iter([1, 0, 1, 1, 1, 0, 1, 1, 0] if d12 else [1, 1, 0, 1, 1, 0, 1, 1, 0]); nx = lambda: (lambda p: T_(lambda t: (t >= 720) == bool(p)))(next(half)); D_ = lambda s, tl_='', c=False, on=False: svg(120, digi(s, y=14, col=c, on=on) + (tx(110, 108, tl_, 20) if tl_ else ''))
    def rd(done=0):
        t = nx()
        if d12: A = f12(t); return mk('Write this time with a.m. or p.m.', to12(t) + [f'Keep the minutes: [[{A}]]'], A, [nl24(t, A, '12-hour time:')], (f'I look at the hour: {f24(t)[:2]}. / It is {ap(t)}', f'It is [{A}].'), CV24, D_(f24(t)), svg(120, digi(dg(t), y=14, col=True, on=True) + tx(110, 108, ap(t), 20)), A, done)
        A = f24(t); return mk('Write this time on the 24-hour clock.', to24(t) + [f'Keep the minutes: [[{A}]]'], A, [nl24(t, A, '24-hour time:', False)], (f'It is {ap(t)} / ' + (f'I add 12 to the hour: {t // 60}.' if t // 60 > 12 else f'The hour is {t // 60:02d}.'), f'It is [{A}].'), CV24, D_(dg(t), ap(t)), D_(f24(t), '', True, True), A, done)
    def dr(done=0):
        t = nx()
        if d12: A = f12(t); return mk(f'It is {f24(t)}. Draw the hands. Circle a.m. or p.m.', to12(t) + [f'Keep the minutes: [[{A}]]. Draw the hands'], A, [ck(t), nl24(t, A, '12-hour time:')][1:], (f'I look at the hour: {f24(t)[:2]}. / It is {ap(t)}', f'I draw [{A}].'), CV24, both(None, f24(t), '?'), both(t, f24(t), '?', True, circ=ap(t)), A, done, True)
        A = f24(t); return mk(f'It is {f12(t)} Draw the hands. Write the 24-hour time in the box.', to24(t) + [f'Keep the minutes: [[{A}]]. Draw the hands'], A, [nl24(t, A, '24-hour time:', False)], (f'It is {ap(t)} / ' + (f'I add 12 to the hour: {t // 60}.' if t // 60 > 12 else f'The hour is {t // 60:02d}.'), f'I write [{A}].'), CV24, both(None, None), both(t, f24(t), col=True, on=True), A, done, True)
    t = nx(); H = t // 60; L_ = {13: 1}
    if d12: ch = chart('24-hour to 12-hour', f'Write {f24(t)} with a.m. or p.m.', [('a.m. or p.m.?', f'{{b:{H}}} is more than 12. It is after noon: {{b:p.m.}}', dayline({H: f'{H}:00'}, True, half=1, h24=True)), ('Find the hour', f'p.m.: {{o:{H} − 12 = {H - 12}}}. For a.m. the hour stays the same.', svg(116, tx(110, 48, f'{H} − 12', 28) + big(f'= {H - 12}', 30, 62))), ('Keep the minutes', f'It is {{y:{f12(t)}}} {{g:✓}}', D_(dg(t), 'p.m.', True, True))], 'Take away 12, not 10. The minutes do not change.', f'“{H} take away 12 is {H - 12}. It is {f12(t)}”')
    else: ch = chart('12-hour to 24-hour', f'Write {f12(t)} on the 24-hour clock.', [('a.m. or p.m.?', 'It is {b:p.m.} It is after noon.', dayline({H: hr(H)}, True, half=1)), ('Find the hour', f'p.m.: {{o:{H - 12} + 12 = {H}}}. For a.m. the hour stays the same.', svg(116, tx(110, 48, f'{H - 12} + 12', 28) + big(f'= {H}', 30, 62))), ('Keep the minutes', f'It is {{y:{f24(t)}}}. {{g:✓}}', D_(f24(t), '', True, True))], 'Add 12, not 10. Write 2 numbers for the hour: 09, not 9.', f'“{H - 12} and 12 is {H}. It is {f24(t)}.”')
    nm = '24-hour to 12-hour' if d12 else '12-hour to 24-hour'; return typ(nm, ch, [rd(1), rd(), rd(), rd(), dr(), dr()], [rd(), dr()])
def lineT(r, d12):
    """an X on the day line: whole hours"""
    hs_ = [13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 3, 5, 8, 9, 10]; U = supply(r, hs_); pm = lambda: U(lambda h: h > 12); am = lambda: U(lambda h: h < 12)
    lhow = lambda h: ([f'Count the hours: hour [[{h}]]', f'Before or after noon? After: {h} − 12 = [[{h - 12}]]' if h > 12 else 'Before or after noon? [[Before: a.m.]]'] if d12 else [f'Count the hours: [[{hr(h)}]]', f'Before or after noon? After: {h - 12} + 12 = [[{h}]]' if h > 12 else f'Before or after noon? [[Before: it stays {h}]]'])
    def rd(h, done=0):
        A = hr(h) if d12 else f'{h:02d}:00'; W = 'Write the time with a.m. or p.m.' if d12 else 'Write the time on the 24-hour clock.'
        how = lhow(h)
        return mk('What time is the arrow at? ' + W, how + [f'Write the time: [[{A}]]'], A, [nl24(h * 60, A, 'Time:', d12)], (f'I count the small spaces. 1 space is 1 hour. / It is {h if d12 else hr(h).rstrip(".") + "."}'.replace(f'It is {h}', f'It is hour {h}.') if d12 else f'I count the small spaces. 1 space is 1 hour. / It is {hr(h)}', f'It is [{A}].'), CV24, dayline({h: '?'}, h24=d12), dayline({h: A}, True, h24=d12, half=int(h > 12)), A, done)
    def dr(h, done=0):
        S = f'{h:02d}:00' if d12 else hr(h); A = hr(h) if d12 else f'{h:02d}:00'; t = h * 60
        return mk(f'Put an X on the line at {S}{"" if S.endswith(".") else "."} ' + ('Write it with a.m. or p.m.' if d12 else 'Write the 24-hour time.'), lhow(h) + [f'Write the time: [[{A}]]'], A, [nl24(t, A, 'Time:', d12)], (f'1 small space is 1 hour. / I go to {S}{"" if S.endswith(".") else "."}', f'It is [{A}].'), CV24, dayline(h24=d12), dayline({h: 'x'}, True, h24=d12, half=int(h > 12)), A, done)
    h = pm(); A = hr(h) if d12 else f'{h:02d}:00'
    ch = chart('The day line', 'What time is the arrow at?', [('Count the hours', f'1 small space is 1 hour. It is {{b:{"hour " + str(h) if d12 else hr(h)}}}', dayline({h: '?'}, True, h24=d12)), ('Before or after noon?', f'After noon. {{o:{f"{h} − 12 = {h - 12}" if d12 else f"{h - 12} + 12 = {h}"}}}', dayline({h: '?'}, True, half=1, h24=d12)), ('Write the time', f'It is {{y:{A}}}{"" if A.endswith(".") else "."} {{g:✓}}', svg(116, big(A, 34, 30)))], 'Noon is 12:00. Midnight is 00:00, the start of the day.', f'“{hr(h).rstrip(".")}. is the same as {h:02d}:00.”')
    return typ('The day line', ch, [rd(pm(), 1), rd(am()), rd(pm()), rd(pm()), dr(pm()), dr(am())], [rd(pm()), dr(pm())])
class R24(Dev):
    big = False; ref = 'The time'
    def __init__(s, d12): s.d = d12
    def say(s, t): return f12(t) if s.d else f24(t)
    def src(s, t): return f24(t) if s.d else f12(t)
    def pic(s, t, col=False, hint=False): return svg(120, digi(f24(t) if s.d or hint else dg(t), y=14, col=col, on=hint) + (tx(110, 108, ap(t), 20) if not s.d and not hint else '')) if not (s.d and hint) else svg(120, digi(dg(t), y=14, col=True, on=True) + tx(110, 108, ap(t), 20))
    def key(s, t): return s.pic(t, True, True)
    def figs(s, t): return [s.pic(t, True), s.pic(t, True, True)]
    def blank(s, t=None): return svg(120, digi(None, y=14) + (tx(84, 108, 'a.m.', 19) + tx(136, 108, 'p.m.', 19) if s.d else ''))
    def how(s, t): return to12(t) if s.d else to24(t)
    def first(s, t): return f'I look at the hour. / It is {ap(t)}'
    def tools(s, t): return [nl24(t, s.say(t), 'Time:', s.d)]
    def cv(s, t): return CV24
    def wrong(s, t):
        H = t // 60
        if s.d and H > 12: return (f'{H - 10}:{t % 60:02d} p.m.', f'WHO took away 10. We take away 12: {H} − 12 = {H - 12}.') if H < 22 else (f12(t)[:-4] + 'a.m.', 'WHO wrote a.m. After noon it is p.m.')
        if not s.d and H > 12: return f'{H - 2}:{t % 60:02d}', f'WHO added 10. We add 12: {H - 12} + 12 = {H}.'
    def good(s, t): H = t // 60; return (f'{H} − 12 = {H - 12}.' if s.d else f'{H - 12} + 12 = {H}.')
    def claim(s, t, who, said): d = lambda x: x if x.endswith('.') else x + '.'; return f'{who} says {s.src(t)} is {d(said)} Is {who} right?'
    def right(s, t, *a, **k): p = super().right(t, *a, **k); p['ans'] = p['ans'].replace('m..', 'm.'); return p
    def fix(s, t, who, done=0):
        w = s.wrong(t)[0]; A = s.say(t); d = lambda x: x if x.endswith('.') else x + '.'
        return mk(f'{who} writes {w} for {d(s.src(t))} It is wrong. Write it right on the clock.' + (' Circle a.m. or p.m.' if s.d else ''), s.how(t) + [f'Keep the minutes: [[{A}]]'], A, s.tools(t), (s.first(t), f'It is [{A}].'), CV24, s.blank(), s.pic(t, True, True) if not s.d else svg(120, digi(dg(t), y=14, col=True, on=True) + tx(84, 108, 'a.m.', 19) + tx(136, 108, 'p.m.', 19) + f'<ellipse cx="136" cy="102" rx="25" ry="14" fill="none" stroke="{RE}" stroke-width="3"/>'), A, done)

# ------------------------------------------------------------------ the calendar
MS = [(2027, m) for m in (1, 3, 4, 5, 6, 9, 10, 11)]
def month(y, m, gray=(), ring=(), col=False, hops=()):
    """a real month: Sunday first"""
    f = (CAL.monthrange(y, m)[0] + 1) % 7; n = CAL.monthrange(y, m)[1]; w = 30; h = 20; o = tx(110, 14, MON[m - 1], 16); R_ = -(-(f + n) // 7)
    for i, d in enumerate(DAYS): o += tx(5 + w * i + w / 2, 31, d[:3], 12.5, '#111')
    for d in range(1, n + 1):
        k = f + d - 1; x, yy = 5 + k % 7 * w, 36 + k // 7 * h; o += rect_(x, yy, w, h, ('#C9C9C9' if not col else YE) if d in gray else '#fff', '#777', 1.1) + tx(x + w / 2, yy + 15, str(d), 14)
    for d in ring: k = f + d - 1; o += f'<ellipse cx="{5 + k % 7 * w + 15}" cy="{36 + k // 7 * h + 10}" rx="14.5" ry="10.5" fill="none" stroke="{RE}" stroke-width="2.8"/>'
    return svg(38 + R_ * h, o)
wd = lambda y, m, d: DAYS[(CAL.weekday(y, m, d) + 1) % 7]
CVm = (['Look at a real calendar.', 'Put your finger on the date.', 'Go up to read the day. Go down for 1 week later.'], ['Find the date in the grid.', 'Go up to the top of the column.', 'Read the day.'])
def dayT(r):
    """which day is the date"""
    M = MS[:]; r.shuffle(M); U = set(); it = iter(M * 2)
    def pick():
        y, m = next(it)
        while True:
            d = r.randint(8, 28)
            if d not in U: U.add(d); return y, m, d
    def tl(y, m, d, A): N = MON[m - 1]; f = d - 7 if d > 7 else d; return nline(d - 4, d + 4, 1, [[d - 1, wd(y, m, d - 1), str(d - 1), 'y', 1], [d, A, str(d), 'g'], [d + 1, wd(y, m, d + 1), str(d + 1), 'y', 1]], [], [(f'Find [y:{N} {d}].', 0, 0), (f'{N} {d - 1} is [o:{wd(y, m, d - 1)}]. The next day is {N} {d}.', 1, 0), (f'{N} {d} is a [a:{A}].', 3, 0, 'All dates in 1 column have the same day name.', f'{N} {d} is a *{A}*.')], A, f'{N} {d}:', k='timeline')
    def f(draw, done=0):
        y, m, d = pick(); A = wd(y, m, d); N = MON[m - 1]; return mk(f'Circle {N} {d}. What day is it?' if draw else 'What day of the week is the gray date?', [f'Find the date: [[{N} {d}]]', f'Go up to the top: [[{A[:3]}]]', f'Write the full name: [[{A}]]'], A, [tl(y, m, d, A)], (f'I find {N} {d}. / I go up to the top of the column.', f'It is a [{A}].'), CVm, month(y, m, () if draw else (d,)), month(y, m, (d,), (d,), True), A, done, True)
    y, m, d = pick(); A = wd(y, m, d); N = MON[m - 1]
    ch = chart('Read the calendar', f'What day is {N} {d}?', [('Find the date', f'Find {{b:{d}}} in {N}.', month(y, m, (d,), (), True)), ('Go up', f'Go up to the top. It says {{o:{A[:3]}}}.', month(y, m, range(d % 7 or 7, d + 1, 7), (d,), True)), ('Write the full name', f'{N} {d} is a {{y:{A}}}. {{g:✓}}', svg(150, big(A, 32, 50)))], 'Go straight up. Do not move to the next column.', f'“{N} {d} is a {A}.”')
    return typ('Read the calendar', ch, [f(0, 1), f(0), f(0), f(0), f(1), f(1)], [f(0), f(1)])
def countT(r):
    """from date to date, and so many days later"""
    M = MS[:]; r.shuffle(M); it = iter(M * 2); U = set(); ds = lambda n: pl(n, 'day')
    def pick():
        y, m = next(it)
        while True:
            a, n = r.randint(1, 12), r.choice([8, 9, 10, 11, 12, 13, 15, 16, 17, 18])
            if a + n < 31 and n not in U: U.add(n); return y, m, a, n
            if len(U) > 9: U.clear()
    def J(a, n): w, d = divmod(n, 7); return [[a + 7 * i, a + 7 * i + 7, '1 week', 'y'] for i in range(w)] + [[a + 7 * w, a + n, ds(d), 'o']]
    def tl(m, a, n, A, h): N = MON[m - 1]; w, d = divmod(n, 7); return nline(a - 1, a + n + 1, 1, [[a, f'{N} {a}', None, 'y'], [a + n, f'{N} {a + n}', None, 'g']], J(a, n), [(f'Start at [y:{N} {a}].', 1, 0), (f'Jump {pl(w, "week")}: [y:{ds(7 * w)}]. Then jump [o:{ds(d)}].', 2, w + 1), (f'{7 * w} + {d} = {n}. The answer is [a:{A}].', 2, w + 1, '1 week has 7 days.', f'From {a} to {a + n} is *{ds(n)}*.')], A, h, k='timeline')
    cv = (['Put a finger on the start date.', 'Go down 1 row: that is 7 days.', 'Then count single days.'], ['Find the start date.', 'Jump down for each week.', 'Count the days that are left.'])
    def rd(done=0):
        y, m, a, n = pick(); N = MON[m - 1]; w, d = divmod(n, 7); A = ds(n); return mk(f'How many days are there from {N} {a} to {N} {a + n}?', [f'Go down {pl(w, "row")} to {a + 7 * w}: [[{7 * w}]] days', f'Count the rest: [[{ds(d)}]]', f'Add: {7 * w} + {d} = [[{A}]]'], A, [tl(m, a, n, A, 'Days:')], (f'I start at {a}. I go down {pl(w, "row")}. / That is {7 * w} days. Then {d} more.', f'It is [{A}].'), cv, month(y, m, (a, a + n)), month(y, m, range(a + 1, a + n + 1), (a, a + n), True), A, done, True)
    def dr(done=0):
        y, m, a, n = pick(); N = MON[m - 1]; w, d = divmod(n, 7); A = f'{N} {a + n}'; return mk(f'Today is {N} {a}. A trip starts in {n} days. Circle the date of the trip.', [f'{n} days = {pl(w, "week")} and [[{ds(d)}]]', f'Go down {pl(w, "row")}: [[{a + 7 * w}]]', f'Go on {ds(d)}. Circle [[{A}]]'], A, [tl(m, a, n, A, 'The trip:')], (f'I start at {a}. I go down {pl(w, "row")}. / Then I go on {ds(d)}.', f'It is [{A}].'), cv, month(y, m, (a,)), month(y, m, (a,), (a + n,), True), A, done, True)
    y, m, a, n = pick(); N = MON[m - 1]; w, d = divmod(n, 7)
    ch = chart('Count the days', f'How many days are there from {N} {a} to {N} {a + n}?', [('Go down', f'1 row is {{b:7 days}}. From {a} go down {pl(w, "row")}: {{b:{7 * w} days}}.', month(y, m, [a + 7 * i for i in range(w + 1)], (a,), True)), ('Count the rest', f'From {a + 7 * w} to {a + n} is {{o:{ds(d)}}}.', month(y, m, range(a + 7 * w + 1, a + n + 1), (a + n,), True)), ('Add', f'{7 * w} + {d} = {{y:{ds(n)}}} {{g:✓}}', svg(150, big(ds(n), 32, 50)))], 'Do not count the start date. The first jump goes to the next day.', f'“From {a} to {a + n} is {ds(n)}.”')
    return typ('Count the days', ch, [rd(1), rd(), rd(), rd(), dr(), dr()], [rd(), dr()])

L_ = {
    'k-days-of-the-week': lambda r, w: [(s := Seq(DAYS, 'day')).missT(r), s.nextT(r), s.todayT(r)],
    'k-months-of-the-year': lambda r, w: [(s := Seq(MON, 'month')).missT(r), s.nextT(r), numT(r)],
    'k-hours-minutes-and-seconds': lambda r, w: [smhT(r), longerT(r), smhR(r, w)],
    'g1-hours-in-a-day': lambda r, w: [sleepT(r), hoursT(r, False), ampmT(r)],
    'g2-days-and-hours': lambda r, w: [boxT(DY, r, [v for v in range(25, 80) if v % 24]), cvT(DY, r, [v for v in range(26, 71, 2)], (2, 4, 6, 8, 12)), hoursT(r)],
    'g2-read-time-on-a-digital-clock': lambda r, w: [digT(r), digT(r, True), rightT(DigR(), supply(r, [h * 60 + m for h in range(1, 13) for m in (5, 5, 10, 20, 25, 35, 40)]), w, r)],
    'g2-years-months-and-days': lambda r, w: [boxT(YR, r, [v for v in range(13, 47) if v % 12]), cvT(YR, r, range(13, 36), (1, 2, 3, 4, 6)), dayT(r)],
    'g3-years-months-weeks-and-days': lambda r, w: [boxT(WK, r, [v for v in range(8, 34) if v % 7]), boxT(YR, r, [v for v in range(13, 47) if v % 12]), countT(r)],
    'g3-convert-from-the-24-hour-clock': lambda r, w: [h24T(r, True), lineT(r, True), rightT(R24(True), supply(r, [v for v in VS if v > 780]), w, r)],
    'g3-convert-to-the-24-hour-clock': lambda r, w: [h24T(r, False), lineT(r, False), rightT(R24(False), supply(r, [v for v in VS if v > 780]), w, r)],
}
def lessons():
    I = index(); O = {}
    for g, f in L_.items(): r = random.Random(g); O[g] = lesson(g, I[g], f(r, names(r)))
    return O
