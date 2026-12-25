"""Mastery Practice: work out a missing angle (10 lessons, Grades 4 and 5): parts of an angle, on a straight line, around a point, crossing lines,
triangles, quadrilaterals and polygons. On each back page 2 pictures are given (at their true size) and 2 are drawn with a protractor."""
from qb_base import *
D = lambda n: f'{n}°'
J = lambda L: ' + '.join(map(str, L))
def lst(L): L = [str(x) for x in L]; return L[0] if len(L) == 1 else ', '.join(L[:-1]) + ' and ' + L[-1]
FACT = {90: 'A right angle is', 180: 'Angles on a straight line add to', 360: 'Angles around a point add to'}
WHO_ = {90: 'a right angle is', 180: 'a straight line is', 360: 'around a point is'}
ON = {90: 'a right angle', 180: 'a straight line', 360: 'a point'}

# ------------------------------------------------------------------ 1 angle cut in parts: the whole or a part is missing
class Cut:
    """W = the whole; ks = the known parts; at = the place of the missing part (None: the whole is asked); nm = its letter"""
    def __init__(s, W, ks, at, nm='a', base=0): s.W, s.ks, s.at, s.nm, s.base = W, ks, at, nm, base; s.x = W - sum(ks) if at is not None else W; s.P = list(ks); s.at is None or s.P.insert(at, s.x)
    def pic(s, col=False, known=True, ans=False, H=150, arc=False):
        x = s.at; sq = [i for i, p in enumerate(s.P) if p == 90 and i != x] if s.W != 90 else []
        L = [('sq' if i in sq else D(p)) if i != x else D(p) if ans else s.nm for i, p in enumerate(s.P)]; j = 0; C = []
        for i in range(len(s.P)):
            if i == x: C.append(WY if ans or col else None)
            else: C.append(CS[j]); j += 1
        odd = s.W not in (90, 180, 360); wh = '' if not odd and not arc else '?' if x is None and not ans else D(s.W)
        return fan(s.P, L, s.base, H, C if col else None, whole=wh, full=s.W == 360, sq=sq, wc=RE if col or arc else '#111')
    def empty(s, H=150):          # what is given to draw on
        if s.W == 360 or s.at is None: return fan([s.P[0], 359 - s.P[0]] if s.W == 360 else s.P, None, s.base, H, light=range(1, 9))
        return fan(s.P, None, s.base, H, light=range(1, len(s.P)), whole=D(s.W) if s.W not in (90, 180, 360) else '', wc='#111')
    @property
    def eq(s): k = sum(s.ks); return f'{s.W} − {k} = {s.x}' if s.at is not None else f'{J(s.ks)} = {s.W}'
    def how(s):
        k = sum(s.ks)
        if s.at is None: return [f'Look at the parts: {lst([D(q) for q in s.ks[:-1]] + [f"[[{D(s.ks[-1])}]]"])}', f'Add the parts: {J(s.ks)} = [[{s.W}]]', f'Write the whole: [[{D(s.W)}]]']
        return [f'Find the whole: {WHO_.get(s.W, "it is")} [[{D(s.W)}]]', f'Mark the known: {J(s.ks)} = [[{k}]]' if len(s.ks) > 1 else f'Mark the known: [[{D(k)}]]', f'Take it away: {s.nm} = {s.W} − {k} = [[{D(s.x)}]]']
    def tools(s):
        k = sum(s.ks)
        if s.at is None: return [dict(k='angle', deg=s.W), bar('?', s.ks)] + ([col('+', *s.ks)] if len(s.ks) == 2 else [])
        return [dict(k='angle', deg=s.W), bar(s.W, s.ks + ['?'])] + ([col('−', s.W, k)] if len(s.ks) == 1 and s.W != 180 else [])
    def words(s):
        if s.at is None: return 'Find the whole angle. ' + ' '.join(map(D, s.ks))
        t = {180: 'Angles on a straight line: ', 360: 'Angles around a point: ', 90: 'The whole angle is 90°. Known: '}.get(s.W, f'The whole angle is {D(s.W)}. Known: '); return t + ', '.join(map(D, s.ks)) + (f' and {s.nm}' if s.W in (180, 360) else '') + f'. Find angle {s.nm}.'
    def cv(s):
        w = {90: 'the corner of a paper', 180: 'a ruler', 360: 'a paper circle'}.get(s.W, 'a paper angle')
        if s.at is None: return ['Make each angle with 2 straws.', 'Put the angles side by side.', f'Measure the whole angle: {D(s.W)}.'], ['Draw the first angle.', 'Draw the next angle from its line.', f'Add: {J(s.ks)}.']
        return [f'Take {w}. It is the whole: {D(s.W)}.', f'Cover {lst(map(D, s.ks))} with paper angles.', f'The part you still see is {s.nm}.'], ['Color the known parts.', 'Mark the whole with an arc.', f'Take away: {s.W} − {sum(s.ks)}.']
    def say(s):
        if s.at is None: return f'The parts are {lst(map(D, s.ks))}. / I add the parts.', f'The whole angle is [{D(s.W)}].'
        return f'The whole is {D(s.W)}. / I take away {"the known part" if len(s.ks) < 2 else "the known parts"}.', f'Angle {s.nm} is [{D(s.x)}].'
    def ans(s): return D(s.W) if s.at is None else f'{s.nm} = {D(s.x)}'
    def prob(s, q, a, done=0):
        return mk(q, s.how(), s.ans(), D(s.x), s.tools(), s.say(), s.cv(), a, s.pic(True, ans=True), (s.pic(), under(s.pic(True, ans=True, H=125), '{y:' + s.eq + '}')), s.words(), done, True, did='' if s.at is None else s.pic(arc=True))
    def read(s, done=0):
        q = 'Find the whole angle.' if s.at is None else f'The whole angle is {D(s.W)}. Find angle {s.nm}.' if s.W not in FACT else f'Find angle {s.nm}.'
        return s.prob(q, s.pic(), done)
    def draw(s, done=0, story=''):
        n, k = len(s.ks), lst(map(D, s.ks))
        if s.at is None: q = story.format(*map(D, s.ks))
        elif s.W not in FACT: q = f'The whole angle is {D(s.W)}. ' + (f'One part is {k}. Draw the line.' if n < 2 else f'2 parts are {k}. Draw the lines.') + f' Find the last part,\u00a0{s.nm}.'
        else:
            w = {90: 'make a right angle', 180: 'are on a straight line', 360: 'go around a point'}[s.W]
            q = f'{n + 1} angles {w}. ' + (f'One is {k}. Draw them. Find the other angle,\u00a0{s.nm}.' if n < 2 else f'{n} of them are {k}. Draw them. Find the last angle,\u00a0{s.nm}.')
        return s.prob(q, s.empty(), done)
    def chart(s, name, bad, say):
        k = sum(s.ks); cw = ['b', 'o', 'g']
        if s.at is None:
            return chart(name, lst('{' + cw[i] + ':' + D(p) + '}' for i, p in enumerate(s.ks)), [('Look at the parts', 'The parts are side by side. ' + ' '.join('{' + cw[i] + ':' + D(p) + '}' for i, p in enumerate(s.ks)), s.pic(True, H=140)),
                ('Add the parts', 'Put the numbers together.', boxed([' + '.join('{' + cw[i] + ':' + str(p) + '}' for i, p in enumerate(s.ks)), f'= {s.W}'], 140, 26)), ('Write the whole', f'The {{r:whole}} angle is {{y:{D(s.W)}}}. {{g:✓}}', s.pic(True, ans=True, H=140))], bad, say)
        W = f'{{r:{D(s.W)}}}'; w = {90: f'The whole corner is a right angle: {W}.', 180: f'A straight line is {W}.', 360: f'All the way around a point is {W}.'}.get(s.W, f'The whole angle is {W}.')
        full = fan(s.P, None, s.base, 140, [('#FBE1DE', '#FBE1DE')] * len(s.P), whole=D(s.W), full=s.W == 360, light=range(1, len(s.P)) if s.W != 360 else range(1, 9), big=150 if s.W != 360 else 58)
        kt = ' '.join('{' + cw[i] + ':' + (D(p) if p != 90 or s.W == 90 else 'the square corner, 90°') + '}' + (' and' if i < len(s.ks) - 1 else '') for i, p in enumerate(s.ks))
        ex = (lst('{' + cw[i] + ':' + D(p) + '}' for i, p in enumerate(s.ks)) + f' and {{y:{s.nm}}}, ' + {90: 'in a right angle', 180: 'on a straight line', 360: 'around a point'}.get(s.W, f'whole {D(s.W)}'))
        return chart(name, ex, [('Find the whole', w, full), ('Mark the known', f'We know {kt}.' + (f' {J(s.ks)} = {k}.' if len(s.ks) > 1 else ''), s.pic(True, H=140)),
            ('Take it away', f'Whole − known: {s.W} − {k} = {s.x}. {{y:{s.nm} = {D(s.x)}}} {{g:✓}}', under(s.pic(True, ans=True, H=113), '{r:' + str(s.W) + '} − ' + str(k) + f' = {s.x}'))], bad, say)

def cuts(r, W, n, step=5, lo=30, hi=None, nm='ab', rot=False, sq=False, first=None):
    """a maker of new Cuts: n known parts; W may be a function; every part is big enough to read"""
    seen = set(); names = list('abcdxyw')
    def go(ask=True, letter='a', least=0):
        for _ in range(9000):
            w = W() if callable(W) else W; ks = [r.randrange(lo, (hi or w), step) for _ in range(n)]
            if sq: ks[r.randrange(n)] = 90
            x = w - sum(ks); key = (w, tuple(sorted(ks)))
            if min(ks + [x]) < least or x < lo or key in seen or (sorted(ks + [x]) in [sorted(q) for q in seen if isinstance(q, list)]) or x == 90 and w != 360 or x in ks or len(set(ks)) < n: continue
            if not sq and 90 in ks: continue
            if w == 360 and any(abs(p - 180) < 12 for p in ks + [x]): continue
            seen.add(key); at = r.randrange(n + 1); base = 0 if w in (180, 90) or w < 200 and not rot else r.randrange(0, 360, 15)
            return Cut(w, ks, at if ask else None, letter, base)
        raise AssertionError((W, n))
    return go
def whole(r, n, lo, hi, step=5):
    seen = set()
    def go():
        for _ in range(9000):
            ks = [r.randrange(25, 90, step) for _ in range(n)]
            if lo <= sum(ks) <= hi and sum(ks) not in (90, 180) and len(set(ks)) == n and tuple(sorted(ks)) not in seen: seen.add(tuple(sorted(ks))); return Cut(sum(ks), ks, None, base=0)
    return go
LET = 'abxycdw'
def six(go, letters='abxycd', **k): return [go(letter=letters[i], **k) for i in range(6)]
def types_part(name, go, bad, say, letters='abxycd', least=40):
    ex = go(letter='a', least=least); S = six(go, letters); return ty(name, ex.chart(name, bad, say.format(W=ex.W, k=sum(ex.ks), x=ex.x)), [S[0].read(1), S[1].read()], [S[2].read(), S[3].read(), S[4].draw(), S[5].draw()])

# ------------------------------------------------------------------ equal angles that are left
class Equal:
    """on a line or around a point: k is known (0: nothing), the other n angles are equal"""
    def __init__(s, W, k, n, base=0): s.W, s.k, s.n, s.base = W, k, n, base; s.r = W - k; s.x = s.r // n; assert s.r % n == 0; s.P = ([k] if k else []) + [s.x] * n
    def pic(s, col=False, ans=False, H=150):
        o = 1 if s.k else 0; C = ([CS[0]] if s.k else []) + [WY if ans else CS[1]] * s.n; L = ([D(s.k)] if s.k else []) + [D(s.x) if ans else 'a'] * s.n
        return fan(s.P, L, s.base, H, C if col else None, full=s.W == 360, sq=[0] if s.k == 90 else ())
    def whole(s): return fan(s.P, ([D(s.k)] if s.k else []) + ['a'] * s.n, s.base, 150, None, full=s.W == 360, sq=[0] if s.k == 90 else (), whole=D(s.W), wc=RE)
    def empty(s): return fan([1, s.W - 2, 1] if s.W == 180 else [1, 358], None, s.base, 150, light=[1, 2, 3][:2] if s.W == 180 else [1, 2])
    def prob(s, draw=False, done=0):
        w = {180: 'on a straight line', 360: 'around a point'}[s.W]; n = s.n
        if draw: q = (f'{n} equal angles are {w}. Draw them.' if not s.k else f'{n + 1} angles are {w}. One is {D(s.k)}. The other {n} are equal. Draw them.') + ' Find the size of 1 equal angle,\u00a0a.'
        else: q = f'The {n} angles marked a are equal. Find angle a.'
        how = [f'Find the whole: {WHO_[s.W]} [[{D(s.W)}]]'] + ([f'Take away: {s.W} − {s.k} = [[{s.r}]]'] if s.k else []) + [f'Share it: a = {s.r} ÷ {n} = [[{D(s.x)}]]']
        t = f'The {n} angles are equal. They are {"on a straight line" if s.W == 180 else "around a point"}. Find angle a.'
        tools = ([dict(k='angle', deg=s.W)] if not s.k else []) + [share(s.r, n)] + ([bar(s.W, [s.k, '?'])] if s.k else [])
        tools = tools if not s.k else [share(s.r, n), dict(k='column', op='÷', a=s.r, b=n, layout='short')]
        cv = ([f'Fold a paper angle of {D(s.r)}.', f'Fold it in {n} equal parts.', 'Measure 1 part.'], ['Mark the whole.'] + ([f'Color {D(s.k)}.'] if s.k else []) + [f'Share {D(s.r)} in {n} equal parts.'])
        text = t if not s.k else f'{s.r} ÷ {n} ='
        return mk(q, how, f'a = {D(s.x)}', D(s.x), tools, (f'The {n} angles are equal. / I share {D(s.r)}.', f'Angle a is [{D(s.x)}].'), cv, s.empty() if draw else s.pic(), s.pic(True, True), (s.pic(), under(s.pic(True, True, 125), f'{{y:{s.r} ÷ {n} = {s.x}}}')), text, done, True, did=s.whole())
    def chart(s, name):
        n = s.n; w = 'on a straight line' if s.W == 180 else 'around a point'
        full = fan(s.P, None, s.base, 140, [('#FBE1DE', '#FBE1DE')] * len(s.P), whole=D(s.W), full=s.W == 360, light=range(1, len(s.P)) if s.W == 180 else range(1, 9), big=150 if s.W == 180 else 58)
        return chart(name, f'{{b:{D(s.k)}}} and {n} equal angles {{o:a}}, {w}', [('Find the whole', f'{FACT[s.W]} {{r:{D(s.W)}}}.', full), ('Take away', f'{s.W} − {{b:{s.k}}} = {s.r}. This is left for the {{o:{n} equal angles}}.', under(s.pic(True, H=113), f'{{r:{s.W}}} − {{b:{s.k}}} = {s.r}')),
            ('Share it', f'{s.r} ÷ {n} = {s.x}. {{y:a = {D(s.x)}}} {{g:✓}}', under(s.pic(True, True, 113), f'{s.r} ÷ {n} = {s.x}'))], f'Do not stop at {s.r}. {D(s.r)} is all {n} angles together.', f'“{s.r} shared by {n} is {s.x}. Each equal angle is {s.x} degrees.”')

def equals(r, W, L, name, five=5):
    """L = the pairs (known: yes or no, how many) for the chart, 2 finish, 4 own"""
    seen = set()
    def new(known, n):
        for _ in range(4000):
            k = r.randrange(30, W - 60, five) if known else 0; x = (W - k) / n
            if x % 1 or x < 24 or (k, n) in seen or k == x or x % five or k in (90, 180) or x == 90 and W == 180 or k and x in (90,): continue
            if W == 360 and (abs(x * n - 180) < 1 or abs(x - 180) < 9): continue
            seen.add((k, n)); return Equal(W, k, n, 0 if W == 180 else r.randrange(0, 360, 30))
        raise AssertionError((W, known, n))
    X = [new(*z) for z in L]; return ty(name, X[0].chart(name), [X[1].prob(done=1), X[2].prob()], [X[3].prob(), X[4].prob(), X[5].prob(True), X[6].prob(True)])

def additive(slug, r):
    w = whole(r, 2, 60, 170); w3 = whole(r, 3, 95, 175)
    ex, S = w(), [w() for _ in range(6)]
    ST = ['A fan turns {}. Then it turns {} more. Draw the 2 turns. Find the whole turn.', 'A door opens {}. Then it opens {} more. Draw the 2 turns. Find the whole turn.']
    t1 = ty('Find the whole angle', ex.chart('Find the whole angle', 'The whole angle is bigger than each part. Do not take away.', f'“{ex.ks[0]} and {ex.ks[1]} make {ex.W}. The whole angle is {ex.W} degrees.”'), [S[0].read(1), S[1].read()], [S[2].read(), S[3].read(), S[4].draw(story=ST[0]), S[5].draw(story=ST[1])])
    odd = lambda: r.choice([x for x in range(70, 171, 5) if x != 90]); g = cuts(r, odd, 1); g3 = cuts(r, lambda: r.choice(range(110, 176, 5)), 2)
    t2 = types_part('Find the missing part', g, 'The whole angle goes from the first line to the last line. It is not a part.', '“The whole is {W}. {W} take away {k} is {x}. The part is {x} degrees.”')
    t3 = types_part('3 parts', g3, 'Add the 2 known parts first. Then take away 1 time.', '“{k} is known. {W} take away {k} is {x}.”', least=35)
    return [t1, t2, t3], [w3().read(), g(letter='b').draw()]
def online(slug, r):
    g, g2 = cuts(r, 180, 1), cuts(r, 180, 2); q = cuts(r, 180, 2, sq=True)
    t1 = types_part('2 angles on a line', g, 'The whole line is 180°. It is not 360° and it is not 90°.', '“The line is 180 degrees. 180 take away {k} is {x}.”')
    t2 = types_part('3 angles on a line', g2, 'Add both known angles first. Do not forget one.', '“{k} is known. 180 take away {k} is {x}.”')
    t3 = equals(r, 180, [(1, 2), (1, 2), (1, 3), (1, 2), (0, 4), (1, 3), (1, 2)], 'Equal angles on a line')
    return [t1, t2, t3], [g(letter='b').read(), q(letter='a').read()]
def around(slug, r):
    g, g2, q = cuts(r, 360, 1, lo=40, hi=320), cuts(r, 360, 2, lo=40, hi=230), cuts(r, 360, 3, lo=40, hi=170, sq=True)
    t1 = types_part('2 angles around a point', g, 'All the way around is 360°. 180° is only a straight line.', '“All the way around is 360 degrees. 360 take away {k} is {x}.”')
    t2 = types_part('3 angles around a point', g2, 'Add both known angles first. Then take away from 360.', '“{k} is known. 360 take away {k} is {x}.”', least=75)
    t3 = types_part('4 angles around a point', q, 'The square corner has no number. It is 90°. Count it too.', '“{k} is known. 360 take away {k} is {x}.”', least=70)
    return [t1, t2, t3], [g2(letter='b').read(), g(letter='a').draw()]
def mixed5(slug, r):
    g, g1, g2, p = cuts(r, 90, 1, step=1, lo=25), cuts(r, 180, 1, step=1), cuts(r, 180, 2, step=1), cuts(r, 360, 2, step=1, lo=40, hi=230)
    t1 = types_part('In a right angle', g, 'The square corner means 90°. It is not 180°.', '“The corner is 90 degrees. 90 take away {k} is {x}.”')
    t2 = types_part('On a straight line', g2, 'Add both known angles first. A straight line is 180°, not 360°.', '“{k} is known. 180 take away {k} is {x}.”')
    t3 = types_part('Around a point', p, 'All the way around is 360°. 180° is only a straight line.', '“{k} is known. 360 take away {k} is {x}.”', least=75)
    return [t1, t2, t3], [g1(letter='b').read(), p(letter='a').draw()]

LIST = {'g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle': additive, 'g4-calculate-angles-on-a-straight-line': online, 'g4-calculate-angles-around-a-point': around, 'g5-calculate-angles': mixed5}
def lessons():
    I = index(); return {s: build(s, *f(s, random.Random(s)), I) for s, f in LIST.items()}
