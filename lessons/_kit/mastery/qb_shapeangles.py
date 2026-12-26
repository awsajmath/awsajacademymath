"""Mastery Practice: angles where lines cross and inside shapes (6 lessons, Grade 5): vertical angles, triangles, quadrilaterals, polygons.
Every picture has its true angles. On each back page 2 pictures are given and 2 are drawn with a ruler and a protractor."""
from qb_base import *
from qb_angles import D, J, lst
OP = 'Vertical angles are equal'
def prob(q, how, short, tools, say, cv, a, key, eq, s, done=0, plain='', ans='', did=''): return mk(q, how, ans or short, short, tools, say, cv, a, key, (plain or a, under(re.sub(r'viewBox="0 0 220 150"', 'viewBox="0 0 220 150"', key), '{y:' + eq + '}')), s, done, True, did=did)

# ------------------------------------------------------------------ crossing lines
class Cross:
    """2 straight lines cross; k = the known angle (it starts at base); the others are a, b, c on the way around"""
    def __init__(s, k, base, nm='a'): s.k, s.f, s.base, s.nm = k, 180 - k, base, nm
    def pic(s, L, cols=None, H=150): return fan([s.k, s.f, s.k, s.f], L, s.base, H, cols, full=True)
    def empty(s): return fan([s.k, 180 - s.k, 180], None, s.base, 150, light=[1, 3])
    G = [('#E3EEFB', BL), None, None, None]
    def one(s, draw=False, done=0):
        k, n = s.k, s.nm; a = s.pic([D(k), '', n, '']); key = s.pic([D(k), '', D(k), ''], [CS[0], None, WY, None])
        q = f'2 straight lines cross. One angle is {D(k)}. Draw the lines. Find the angle across from it,\u00a0{n}.' if draw else f'Find angle {n}.'
        return prob(q, ['Follow the lines: they are [[straight]]', f'Look across: {n} is across from [[{D(k)}]]', f'They are equal: {n} = [[{D(k)}]]'], f'{n} = {D(k)}', [dict(k='turns', job='lines', ask='find', deg=k, rot=s.base % 60, name=n), dict(k='turns', job='across', ask='find', deg=k, rot=s.base % 60, name=n)],
            (f'{n} is across from {D(k)}. / {OP}.', f'[{n} = {D(k)}].'), ([f'Cross 2 straws. Make {D(k)}.', 'Look across the point.', 'Trace the angle. Turn it a half turn. It fits.'], ['Draw 2 lines that cross.', f'Color {D(k)}.', 'Color the angle across the point.']), s.empty() if draw else a, key, f'{n} = {D(k)}', f'Vertical angles: {D(k)} and {n}.', done, a, f'{n} = {D(k)}')
    def three(s, draw=False, done=0):
        k, f = s.k, s.f; a = s.pic([D(k), 'a', 'b', 'c']); key = s.pic([D(k), D(f), D(k), D(f)], [CS[0], CS[1], WY, CS[1]]); sh = f'a = {D(f)}, b = {D(k)}, c = {D(f)}'
        q = f'2 straight lines cross. One angle is {D(k)}. Draw the lines. Mark the other angles a, b and c, in order. Find them.' if draw else 'Find a, b and c.'
        return prob(q, [f'Go next to it: a = 180 − {k} = [[{D(f)}]]', f'Go across: b = [[{D(k)}]]', f'Go across again: c = [[{D(f)}]]. So [[w|{sh}]]'], sh, [dict(k='angle', deg=k), bar(180, [k, '?'])], (f'a is next to {D(k)}. / b is across from {D(k)}.', f'[{sh}].'),
            ([f'Cross 2 straws. Make {D(k)}.', f'The angle next to it: 180 − {k}.', 'Each angle has a twin across the point.'], ['Draw 2 lines that cross.', 'Color the 2 equal angles blue.', 'Color the other 2 equal angles orange.']), s.empty() if draw else a, key, f'{k} + {f} = 180', f'Vertical angles. Find a, b and c. {D(k)} abc', done, a, sh)
    def both(s, draw=False, done=0):
        k, f = s.k, s.f; a = s.pic(['a', 'b', 'a', '']); key = s.pic([D(k), D(f), D(k), ''], [CS[0], WY, CS[0], None]); sh = f'a = {D(k)}, b = {D(f)}'
        q = f'2 straight lines cross. 2 opposite angles add to {D(2 * k)}. Each one is\u00a0a. Draw the lines. Find a. Find the angle next to it,\u00a0b.' if draw else f'The 2 angles marked a add to {D(2 * k)}. Find a and b.'
        return prob(q, [f'Share by 2: a = {2 * k} ÷ 2 = [[{D(k)}]]', f'Go next to it: b = 180 − {k} = [[{D(f)}]]', f'Write both: [[w|{sh}]]'], sh, [dict(k='angle', deg=k), share(2 * k, 2)], ('The 2 angles a are equal. / b is next to a.', f'[{sh}].'),
            ([f'Fold a paper angle of {D(2 * k)} in half.', 'Each half is a.', f'Put a on a straight line. The rest is b.'], ['Color the 2 equal angles.', f'Share {D(2 * k)} in 2 parts.', 'Take 1 part away from 180.']), s.empty() if draw else a, key, f'180 − {k} = {f}', f'The 2 angles marked a add to {D(2 * k)}. Find a and b.', done, a, sh, s.pic(['a', 'b', 'a', ''], [CS[0], None, CS[0], None]))
def vertical(slug, r):
    seen = set()
    def new(n='a', lo=34, hi=147):
        while 1:
            k = r.randrange(lo, hi)
            if k in seen or 180 - k in seen or abs(k - 90) < 4: continue
            seen.add(k); return Cross(k, r.randrange(0, 180, 12), n)
    e1, e2, e3 = Cross(50, 0), Cross(65, 0), Cross(70, 0); seen.update([50, 65, 70]); no = [None] * 4; G = [CS[0], None, CS[0], None]
    c1 = chart('Across the point', '{b:50°} and {y:a}. 2 straight lines cross.', [('Follow the lines', 'The 2 lines are {o:straight}. They cross at 1 point.', e1.pic(['', '', '', ''], H=140)), ('Look across', 'Start in {b:50°}. Go across the point. You are in {y:a}.', e1.pic(['50°', '', 'a', ''], [CS[0], None, WY, None], 140)),
        ('They are equal', 'Vertical angles are equal. {y:a = 50°} {g:✓}', e1.pic(['50°', '', '50°', ''], [CS[0], None, CS[0], None], 140))], 'Look <b>across</b>, not next to it. The angle next to 50° is 130°.', '“a is across from 50 degrees. a is 50 degrees.”')
    c2 = chart('Find all 4 angles', '{b:65°} is known. Find {o:a}, {b:b} and {o:c}.', [('Go next to it', '{b:65°} and {o:a} make a straight line. 180 − 65 = {o:115°}.', e2.pic(['65°', 'a', '', ''], [CS[0], CS[1], None, None], 140)), ('Go across', '{b:b} is across from {b:65°}. They are equal.', e2.pic(['65°', '115°', '65°', ''], [CS[0], CS[1], CS[0], None], 140)),
        ('Go across again', '{o:c} is across from {o:a}. {y:c = 115°} {g:✓}', e2.pic(['65°', '115°', '65°', '115°'], [CS[0], CS[1], CS[0], CS[1]], 140))], 'a is <b>not</b> 65°. It is next to 65°, not across from it.', '“Next to it: add to 180. Across: equal.”')
    c3 = chart('2 equal angles', '{b:a} and {b:a} add to 140°. Find {b:a} and {y:b}.', [('Share by 2', 'The 2 angles {b:a} are equal. 140 ÷ 2 = {b:70°}.', e3.pic(['a', '', 'a', ''], [CS[0], None, CS[0], None], 140)), ('Go next to it', '{b:a} and {y:b} make a straight line. Take away from {r:180°}.', e3.pic(['70°', 'b', '', ''], [CS[0], WY, None, None], 140)),
        ('Write both', '180 − 70 = 110. {y:b = 110°} {g:✓}', under(e3.pic(['70°', '110°', '', ''], [CS[0], WY, None, None], 113), '{r:180} − {b:70} = 110'))], '140° is <b>2</b> angles. Share by 2 first.', '“Half of 140 is 70. 180 take away 70 is 110.”')
    t = [ty('Across the point', c1, [new().one(done=1), new('b').one()], [new('x').one(), new('y').one(), new('c').one(True), new('d').one(True)]), ty('Find all 4 angles', c2, [new().three(done=1), new().three()], [new().three(), new().three(), new().three(True), new().three(True)]),
         ty('2 equal angles', c3, [new().both(done=1), new().both()], [new().both(), new().both(), new().both(True), new().both(True)])]
    return t, [new('w').one(), new().three(True)]

# ------------------------------------------------------------------ triangles
S180 = 'Know the fact: the 3 angles add to [[180°]]'
CT = lambda: (['Cut out a paper triangle.', 'Tear off the 3 corners.', 'Put them on a straight line. They make 180°.'], ['Color the known angles.', 'Add them.', 'Take away from 180.'])
def base(P=((0, 0), (100, 0)), H=150, more=0):
    """1 side to start from, with a dot at each corner (more = the line goes on)"""
    f = lambda R: (ln((0, 0), (R, 0)) + dotv((0, 0)) + dotv((R - more * R, 0)), (lambda b: (b.add((0, -H * .75), (R, 6)), b)[1])(Box())); return svg(H, fit(f, 220, H, big=150 if not more else 180))
class Tri:
    """angles A (left), B (right), C (top); know = the corners that are given; ask = the corner to find; nm = its letter; d = the picture is turned"""
    def __init__(s, A, B, ask=2, nm='a', d=0, flip=False): s.a = [A, B, 180 - A - B]; s.ask, s.nm, s.d, s.flip = ask, nm, d, flip; s.x = s.a[ask]; s.ks = [q for i, q in enumerate(s.a) if i != ask]
    def pic(s, col=False, ans=False, H=150):
        x = s.ask; j = 0; L, C = [], []
        for i, q in enumerate(s.a):
            if i == x: L.append(D(q) if ans else s.nm); C.append(WY)
            else: L.append(D(q) if q != 90 or col else ''); C.append(CS[j]); j += 1
        return shape(turnP(tri(s.a[0], s.a[1]), s.d), L, H, C if col else None, sq=[i for i, q in enumerate(s.a) if q == 90])
    def third(s, draw=False, done=0):
        k = s.ks; t = sum(k); x, n = s.x, s.nm; rt = 90 in k
        q = (f'A triangle has {"a right angle" if rt else "angles of " + D(k[0])} and {"an angle of " if rt else ""}{D([z for z in k if z != 90][0] if rt else k[1])}. Draw it. Find the last angle,\u00a0{n}.' if draw else f'Find angle {n}.')
        return prob(q, ['Read the corner: it is [[90°]]' if rt else S180, 'Add the known: ' + (f'90 + {[z for z in k if z != 90][0]}' if rt else J(k)) + f' = [[{t}]]', f'Take it away: {n} = 180 − {t} = [[{D(x)}]]'], D(x), [dict(k='angle', deg=x), bar(180, k + ['?'])], (f'I know {lst(map(D, k))}. / I take away from 180.', f'Angle {n} is [{D(x)}].'), CT(), base() if draw else s.pic(), s.pic(True, True), f'180 − {t} = {x}', f'A triangle has angles of {D(k[0])} and {D(k[1])}. Find the 3rd angle.', done, s.pic(), f'{n} = {D(x)}')
def torn(a, H=140, cols=None, L=None): return fan(a, L or [D(q) for q in a], 0, H, cols or [CS[0], CS[1], WY], whole='180°')
def chTri(name, T, ex, bad, say, first=None):
    k = T.ks; t = sum(k); o = [T.a[i] for i in range(3) if i != T.ask]; n = [f'{{b:{D(k[0])}}}', f'{{o:{D(k[1])}}}']
    return chart(name, ex, [first or ('Know the fact', 'Tear off the 3 corners. They make a straight line: {r:180°}.', torn(k + [T.x], L=['', '', ''])), ('Add the known', f'We know {n[0]} and {n[1]}. {k[0]} + {k[1]} = {t}.', T.pic(True, H=140)), ('Take it away', f'180 − {t} = {T.x}. {{y:{T.nm} = {D(T.x)}}} {{g:✓}}', T.pic(True, True, 140))], bad, say)
TURN = [0, 0, 180, 20, -15, 0, 160, 0]
def newtri(r, rt=False, lo=32, hi=112):
    seen = set()
    def go(nm='a', draw=False):
        while 1:
            A, B = r.randrange(lo, hi), r.randrange(lo, hi)
            if rt: A, B = r.choice([(90, B), (A, 90)])
            C = 180 - A - B; K = tuple(sorted((A, B, C)))
            if C < lo or C > hi or K in seen or (90 in K) != rt or len(set(K)) < 3: continue
            if rt and not 32 <= K[0] <= 45: continue
            ask = 2 if draw or rt and r.random() < .4 else r.choice([i for i in range(3) if (A, B, C)[i] != 90]); seen.add(K); return Tri(A, B, ask, nm, 0 if draw else r.choice(TURN))
    return go
def strips(k, t, x, y, sh):
    """x is 1 strip, y is 2 strips"""
    from qb_lines import gt
    R = lambda i, c: ['sh', f's{i}', [[2 * i, 1], [2 * i + 2, 1], [2 * i + 2, 2], [2 * i, 2]], c]; W = lambda f: [['tx', f't{i}', 2 * i + 1, 1.5, f(i), 'w'] for i in range(3)]
    return gt(6, 3, [(f'Take away the known angle: 180 − {k} = {{{t}}}. This is x and y.', ['sh', 'a', [[0, 1], [6, 1], [6, 2], [0, 2]], 'y'], ['tx', 'b', 3, 2.5, str(t), 'y']), ('x is ~1 part~. y is |2 parts|. That makes 3 equal parts.', ['-', 'a'], R(0, 'g'), R(1, 'o'), R(2, 'o'), ['tx', 'c', 1, .5, 'x', 'g'], ['tx', 'd', 4, .5, 'y', 'o']),
        (f'{t} ÷ 3 = ~{x}~. Each part is {x}.', *W(lambda i: str(x))), f'So [{sh}]. // y is 2 × {x} = {y}. // *{sh}*'], ['So', sh])
def times2(k, d, flip, draw=False, done=0, H=150, stage=3):
    """a triangle with 1 known angle; y is 2 times x"""
    t = 180 - k; x = t // 3; y = 2 * x; A = [k, x, y] if not flip else [x, k, y]; i, j = (0, 1) if not flip else (1, 0)
    def pic(col=False, ans=False, H=150): L = ['', '', 'y' if not ans else D(y)]; L[i], L[j] = D(k), 'x' if not ans else D(x); C = [None, None, WY if ans else CS[1]]; C[i], C[j] = CS[0], WY if ans else CS[2]; return shape(turnP(tri(A[0], A[1]), d), L, H, C if col else None, sq=[i] if k == 90 else ())
    sh = f'x = {D(x)}, y = {D(y)}'
    q = f'A triangle has {"an" if 80 <= k < 90 else "a"} {D(k)} angle. The other angles are x and y. y is 2 times x. Find x and y. Then draw the triangle.' if draw else 'y is 2 times x. Find x and y.'
    if stage < 3: return pic(True, stage == 2, H)
    return prob(q, [f'Find what is left: 180 − {k} = [[{t}]]', f'Make equal parts: {t} ÷ 3 = [[{x}]]', f'Write both: [[w|{sh}]]'], sh, [strips(k, t, x, y, sh), share(t, 3)], (f'x is 1 part. y is 2 parts. / {t} is 3 equal parts.', f'[{sh}].'), (['Make a train of 3 equal bars.', '1 bar is x. 2 bars are y.', f'Share {t} in 3.'], [f'Color {D(k)}.', f'Draw a bar for {t}. Cut it in 3.', '1 part is x. 2 parts are y.']), base() if draw else pic(), pic(True, True), f'{k} + {x} + {y} = 180', f'{t} ÷ 3 =', done, pic(), sh)
def triangles(slug, r):
    g, q = newtri(r), newtri(r, True); e, eq = Tri(60, 70, 2, 'a'), Tri(90, 35, 2, 'a')
    c1 = chTri('2 angles are known', e, '{b:60°}, {o:70°} and {y:a}', 'The angles of <b>every</b> triangle add to 180°. The size does not matter.', '“60 and 70 make 130. 180 take away 130 is 50.”')
    c2 = chTri('A right angle', eq, 'a {b:square corner}, {o:35°} and {y:a}', 'The square corner has no number. It is 90°. Count it.', '“90 and 35 make 125. 180 take away 125 is 55.”', ('Read the corner', 'A {b:square corner} means {b:90°}. It is a right triangle.', shape(tri(90, 35), None, 140, [CS[0], None, None], sq=[0])))
    c3 = chart('y is 2 times x', '{b:60°}, {g:x} and {o:y}. {y:y is 2 times x.}', [('Find what is left', 'Take away {b:60°} from 180°. 180 − 60 = 120. This is {g:x} and {o:y}.', times2(60, 0, False, H=140, stage=1)), ('Make equal parts', '{g:x} is 1 part. {o:y} is 2 parts. This makes {r:3 equal parts}.', svg(140, tx(110, 22, '120', 20) + tx(143, 40, 'y', 18, OR) + parts(20, 50, 180, 34, 3, ['#D6ECD0', LO, LO]) + tx(53, 72, 'x', 20, GR) + tx(120, 72, 'x', 20, OR) + tx(167, 72, 'x', 20, OR) + tx(110, 116, '120 ÷ 3 = 40', 20))),
        ('Write both', '{y:x = 40°} and y = 2 × 40, so {y:y = 80°}. {g:✓}', times2(60, 0, False, H=140, stage=2))], 'Do not share by 2. x and y are <b>3</b> equal parts.', '“3 parts make 120. 1 part is 40. 2 parts are 80.”')
    ks = [k for k in range(36, 100, 3) if k not in (60, 90) and k != (180 - k) / 3 and k != (180 - k) / 3 * 2]; r.shuffle(ks); T = lambda k, **z: times2(k, 0 if z.get('draw') else r.choice(TURN), r.random() < .5, **z)
    return [ty('2 angles are known', c1, [g().third(done=1), g('b').third()], [g('x').third(), g('y').third(), g('c', True).third(True), g('d', True).third(True)]), ty('A right angle', c2, [q().third(done=1), q('b').third()], [q('x').third(), q('y').third(), q('c', True).third(True), q('d', True).third(True)]),
            ty('y is 2 times x', c3, [T(ks[0], done=1), T(ks[1])], [T(ks[2]), T(ks[3]), T(ks[4], draw=True), T(ks[5], draw=True)])], [g('w').third(), q('a', True).third(True)]

# ------------------------------------------------------------------ a triangle with a line: 2 facts
class Out:
    """angles A (left, known) and B (right), the base goes on past B. way: line = the outside angle next to B is given; cross = the vertical angle of B is given"""
    def __init__(s, A, B, way, flip=False): s.A, s.B, s.C, s.way, s.flip = A, B, 180 - A - B, way, flip
    def pic(s, col=False, ans=False, H=150, only=0, outc=True):
        A, B, C, n1 = s.A, s.B, s.C, 'b' if s.way == 'line' else 'a'; n2 = 'c' if s.way == 'line' else 'b'; o = 180 - B if s.way == 'line' else B; P = tri(A, B); fl = s.flip
        L = [D(A) if A != 90 or col else '', D(B) if ans else n1, D(C) if ans == 2 or ans is True else n2]; Cc = [CS[0], CS[2] if ans == 1 else WY if ans else None, WY if ans is True else None]
        def more(Q):
            v, u, t = Q[1] if not fl else Q[0], Q[0] if not fl else Q[1], Q[2]; R = math.dist(u, v); sg = -1 if fl else 1; e = (v[0] + sg * .42 * R, v[1]); o_, pts = ln(v, e), [e]; a0, a1 = (0, 180 - B) if not fl else (B, 180)
            if s.way == 'cross':
                k = math.dist(t, v); m = .36 * R / k; w = (v[0] + (v[0] - t[0]) * m, v[1] + (v[1] - t[1]) * m); o_ += ln(v, w); pts.append(w); a0, a1 = (360 - B, 360) if not fl else (180, 180 + B)
            c = CS[1] if col else ('none', '#111'); q, d = lab_at(v, a0, a1, D(o), 14, 60); ar = 19 if col else 14; mm = math.radians((a0 + a1) / 2); d = max(d, ar + max(tw(D(o), 14) / 2 * abs(math.cos(mm)), 7 * abs(math.sin(mm))) + 4); q = pt(v, d, (a0 + a1) / 2)
            o_ += wedge(v, ar, a0, a1, c[0], c[1]) + put(q, D(o), 14, c[1]); w = tw(D(o), 14) / 2; pts += [(q[0] - w, q[1] - 9), (q[0] + w, q[1] + 9)]; return o_, pts
        if fl: P = flipP(P); P = [P[1], P[2], P[0]] if False else P; L, Cc = [L[1], L[0], L[2]], [Cc[1], Cc[0], Cc[2]]; P = tri(B, A)
        return shape(P, L, H, Cc if col else None, sq=[i for i, q in enumerate([B, A, C] if fl else [A, B, C]) if q == 90 and (i == (1 if fl else 0))], extra=more)
    def prob(s, draw=False, done=0):
        A, B, C = s.A, s.B, s.C; line = s.way == 'line'; o = 180 - B if line else B; n1, n2 = ('b', 'c') if line else ('a', 'b'); sh = f'{n1} = {D(B)}, {n2} = {D(C)}'
        q = (f'A triangle has angles {"of 90°" if A == 90 else D(A)}, {n1} and {n2}. ' + (f'{n1} is on a straight line with an angle of {D(o)}.' if line else f'{n1} and an angle of {D(o)} are vertical angles.') + f' Draw it. Find {n1} and {n2}.') if draw else f'Find {n1}. Then find {n2}.'
        how = [f'Use the line: {n1} = 180 − {o} = [[{D(B)}]]' if line else f'Look opposite: {n1} = [[{D(B)}]]', f'Use the triangle: {A} + {B} = [[{A + B}]]', f'Take it away: {n2} = 180 − {A + B} = [[{D(C)}]]']
        tools = [bar(180, [A, B, '?']), dict(k='angle', deg=C)] if line else [dict(k='angle', deg=o), dict(k='turns', job='lines', ask='find', deg=o, rot=20, name='a')]
        art0 = (lambda R: None) if False else base(more=.3)
        return prob(q, how, sh, tools, ((f'{n1} and {D(o)} make a straight line.' if line else f'{n1} is opposite {D(o)}.') + ' / Then I use the triangle.', f'[{sh}].'), (['Draw the triangle on card. Cut it out.', f'Put a ruler on the line at {n1}.', 'Tear off the corners to check.'], [f'Color the angle outside: {D(o)}.', f'Write {n1} in the triangle.', 'Add the 2 angles. Take away from 180.']), art0 if draw else s.pic(), s.pic(True, True), f'{A} + {B} + {C} = 180', f'A triangle has angles of {D(A)} and {D(B)}. Find the 3rd angle.' if line else f'{D(A)} ba{D(o)}. Find {n1}. Then find {n2}.', done, s.pic(), sh, s.pic(True))
def missing(slug, r):
    seen = set()
    def new(way, A=None, draw=False):
        while 1:
            a = A or r.randrange(38, 80); B = r.randrange(38, 76 if A else 100); C = 180 - a - B
            if C < 32 or 90 in (B, C) or (a, B) in seen or len({a, B, C}) < 3 or a == 180 - B: continue
            seen.add((a, B)); return Out(a, B, way, not draw and r.random() < .45)
    def ch(name, s, ex, one, two, bad, say): return chart(name, ex, [(one[0], one[1], s.pic(True, H=140)), ('Use the triangle', two, s.pic(True, 1, 140)), ('Take it away', f'180 − {s.A + s.B} = {s.C}. {{y:{"c" if s.way == "line" else "b"} = {D(s.C)}}} {{g:✓}}', s.pic(True, True, 140))], bad, say)
    e1, e2, e3 = Out(50, 65, 'line'), Out(60, 70, 'cross'), Out(90, 55, 'line'); seen.update([(50, 65), (60, 70), (90, 55)])
    t1 = ty('A straight line outside', ch('A straight line outside', e1, '{b:50°} inside, {o:115°} outside. Find {g:b} and {y:c}.', ('Use the line', '{g:b} and {o:115°} make a straight line. 180 − 115 = {g:65°}.'), 'Now we know {b:50°} and {g:65°}. 50 + 65 = 115.', 'The angle outside is <b>not</b> in the triangle. Find b first.', '“The line gives b. The triangle gives c.”'), [new('line').prob(done=1), new('line').prob()], [new('line').prob(), new('line').prob(), new('line', draw=True).prob(True), new('line', draw=True).prob(True)])
    t2 = ty('Lines that cross', ch('Lines that cross', e2, '{b:60°} inside, {o:70°} outside. Find {g:a} and {y:b}.', ('Look opposite', '{g:a} is opposite {o:70°}. Vertical angles are equal. {g:a = 70°}'), 'Now we know {b:60°} and {g:70°}. 60 + 70 = 130.', 'Opposite: <b>equal</b>. Do not take away from 180 here.', '“a is opposite 70, so a is 70. The triangle gives b.”'), [new('cross').prob(done=1), new('cross').prob()], [new('cross').prob(), new('cross').prob(), new('cross', draw=True).prob(True), new('cross', draw=True).prob(True)])
    t3 = ty('A right triangle and a line', ch('A right triangle and a line', e3, 'a {b:square corner}, {o:125°} outside. Find {g:b} and {y:c}.', ('Use the line', '{g:b} and {o:125°} make a straight line. 180 − 125 = {g:55°}.'), 'The {b:square corner} is {b:90°}. 90 + 55 = 145.', 'The square corner is 90°. Add it, too.', '“The line gives b. The square corner is 90. The triangle gives c.”'), [new('line', 90).prob(done=1), new('line', 90).prob()], [new('line', 90).prob(), new('line', 90).prob(), new('line', 90, True).prob(True), new('line', 90, True).prob(True)])
    return [t1, t2, t3], [new('line').prob(), new('cross').prob()]

# ------------------------------------------------------------------ isosceles triangles
class Iso:
    """t = the top angle, b = each base angle; give = top, base or out (the angle outside, next to a base angle)"""
    def __init__(s, b, give, d=0): s.b, s.t, s.give, s.d = b, 180 - 2 * b, give, d; s.o = 180 - b
    def pic(s, col=False, ans=False, H=150, step=0):
        b, t, g = s.b, s.t, s.give; know = CS[0]; L = {'top': ['a', '' if not ans else 'a', D(t)], 'base': [D(b), '', 'a'], 'out': ['a' if not (ans or step) else D(b), '' if not (ans or step) else D(b), 'b']}[g]
        if ans: L = [D(b), D(b), D(t)]
        C = {'top': [WY, WY, know], 'base': [know, CS[0] if ans or step else None, WY], 'out': [CS[2], CS[2] if ans or step else None, WY]}[g]
        if g == 'base' and step: L[1] = D(b)
        def more(Q):
            v = Q[0]; e = (v[0] - .4 * math.dist(Q[0], Q[1]), v[1]); a0, a1 = b, 180; c = CS[1] if col else ('none', '#111'); ar = 19 if col else 14; mm = math.radians((a0 + a1) / 2); d = max(lab_at(v, a0, a1, D(s.o), 14, 60)[1], ar + max(tw(D(s.o), 14) / 2 * abs(math.cos(mm)), 7 * abs(math.sin(mm))) + 4); q = pt(v, d, (a0 + a1) / 2); w = tw(D(s.o), 14) / 2
            return ln(v, e) + wedge(v, ar, a0, a1, *c) + put(q, D(s.o), 14, c[1]), [e, (q[0] - w, q[1] - 9), (q[0] + w, q[1] + 9)]
        return shape(turnP(tri(b, b), s.d), L, H, C if col else None, ticks=[0, 1, 1], extra=more if g == 'out' else None, sq=[2] if t == 90 else ())
    def prob(s, draw=False, done=0):
        b, t, o = s.b, s.t, s.o
        if s.give == 'top':
            sh = D(b); q = f'An isosceles triangle has a top angle of {D(t)}. Find a base angle,\u00a0a. Then draw the triangle.' if draw else 'The triangle is isosceles. Find angle a.'
            how = ['See equal angles: color the 2 base angles', f'Take away the top: 180 − {t} = [[{180 - t}]]', f'Share by 2: a = {180 - t} ÷ 2 = [[{D(b)}]]']; tools = [dict(k='column', op='÷', a=180 - t, b=2, layout='short'), share(180 - t, 2)]; eq = f'{t} + {b} + {b} = 180'; w = f'{180 - t} ÷ 2 ='; say = f'The 2 base angles are equal. / I share {180 - t}.'; ans = f'a = {D(b)}'
        elif s.give == 'base':
            sh = D(t); q = f'An isosceles triangle has 2 base angles of {D(b)}. Draw it. Find the top angle,\u00a0a.' if draw else 'The triangle is isosceles. Find angle a.'
            how = [f'Find its twin: {D(b)} and [[{D(b)}]]', f'Add them: {b} + {b} = [[{2 * b}]]', f'Take it away: a = 180 − {2 * b} = [[{D(t)}]]']; tools = [dict(k='angle', deg=b), bar(180, [b, b, '?'])]; eq = f'180 − {2 * b} = {t}'; w = f'Angles in a triangle. Both base angles are {D(b)}. Find the top angle.'; say = f'The other base angle is {D(b)}, too. / I add them.'; ans = f'a = {D(t)}'
        else:
            sh = f'a = {D(b)}, b = {D(t)}'; q = f'An isosceles triangle has base angles a. One of them is on a straight line with an angle of {D(o)}. The top angle is b. Draw it. Find a and b.' if draw else 'The triangle is isosceles. Find a. Then find b.'
            how = [f'Use the line: a = 180 − {o} = [[{D(b)}]]', f'Find its twin: {b} + {b} = [[{2 * b}]]', f'Take it away: b = 180 − {2 * b} = [[{D(t)}]]. So [[w|{sh}]]']; tools = [dict(k='angle', deg=b), bar(180, [b, b, '?'])]; eq = f'{b} + {b} + {t} = 180'; w = f'Angles in a triangle. Both base angles are {D(b)}. Find the top angle.'; say = 'The line gives a. / Both base angles are a.'; ans = sh
        cv = (['Fold a paper triangle in half.', 'The 2 base angles match. They are equal.', 'Tear off the corners. They make 180°.'], ['Mark the 2 equal sides.', 'Color the 2 equal angles.', 'Use 180 for all 3 angles.']); a0 = base(more=.3) if s.give == 'out' else base()
        if draw and s.give == 'out': a0 = svg(150, f'<g transform="translate(220 0) scale(-1 1)">{inner(a0)}</g>')
        return prob(q, how, sh, tools, (say, f'[{ans}].'), cv, a0 if draw else s.pic(), s.pic(True, True), eq, w, done, s.pic(), ans, s.pic(True, step=int(s.give == 'base')))
def special(slug, r):
    B = [b for b in range(36, 77) if b not in (45, 60, 70, 65, 72) and abs(180 - 3 * b) > 3]; r.shuffle(B); T0 = [0, 0, 180, 0, 20]
    N = lambda g, draw=False: Iso(B.pop(), g, 0 if draw or g == 'out' else r.choice(T0))
    e1, e2, e3 = Iso(70, 'top'), Iso(65, 'base'), Iso(72, 'out')
    c1 = chart('The top angle is known', '{b:40°} at the top. Find {y:a}.', [('See equal angles', '2 {o:equal sides}, so 2 equal {y:base angles}.', e1.pic(True, H=140)), ('Take away the top', '180 − {b:40} = 140. This is left for the 2 {y:base angles}.', boxed(['{r:180} − {b:40}', '= 140'], 140, 26)), ('Share by 2', '140 ÷ 2 = 70. {y:a = 70°} {g:✓}', e1.pic(True, True, 140))], 'Do not stop at 140°. It is <b>both</b> base angles together.', '“180 take away 40 is 140. Half of 140 is 70.”')
    c2 = chart('A base angle is known', '{b:65°} at the base. Find {y:a}.', [('Find its twin', 'The 2 base angles are equal. The other one is {b:65°}, too.', e2.pic(True, H=140, step=1)), ('Add them', '{b:65} + {b:65} = 130.', boxed(['{b:65} + {b:65}', '= 130'], 140, 26)), ('Take it away', '180 − 130 = 50. {y:a = 50°} {g:✓}', e2.pic(True, True, 140))], 'Take away <b>2</b> base angles, not 1.', '“65 and 65 make 130. 180 take away 130 is 50.”')
    c3 = chart('An angle outside', '{o:108°} outside. Find {g:a} and {y:b}.', [('Use the line', '{g:a} and {o:108°} make a straight line. 180 − 108 = {g:72°}.', e3.pic(True, H=140)), ('Find its twin', 'The 2 base angles are equal: {g:72°} and {g:72°}. 72 + 72 = 144.', e3.pic(True, H=140, step=1)), ('Take it away', '180 − 144 = 36. {y:b = 36°} {g:✓}', e3.pic(True, True, 140))], 'The angle outside is <b>not</b> in the triangle.', '“The line gives a. The twin is the same. The triangle gives b.”')
    f = lambda g, c, n: ty(n, c, [N(g).prob(done=1), N(g).prob()], [N(g).prob(), N(g).prob(), N(g, True).prob(True), N(g, True).prob(True)])
    return [f('top', c1, 'The top angle is known'), f('base', c2, 'A base angle is known'), f('out', c3, 'An angle outside')], [N('top').prob(), N('base', True).prob(True)]

# ------------------------------------------------------------------ quadrilaterals and polygons
def diag(j):
    """the lines from corner j that cut a shape into triangles"""
    return lambda Q: (''.join(ln(Q[j], Q[(j + i) % len(Q)], RE, 1.8, '6 4') for i in range(2, len(Q) - 1)), [])
def halo(a):
    """the numbers on top of the cutting lines, with white behind them"""
    L = re.findall(r'<path[^>]*stroke-dasharray[^>]*/>', a)
    for l in L: a = a.replace(l, '')
    return a.replace('<text ', ''.join(L) + '<text ', 1).replace('<text ', '<text paint-order="stroke" stroke="#fff" stroke-width="6" stroke-linejoin="round" ')
class Poly:
    """a shape with its true angles; ask = the corner to find; tot = what the angles add to"""
    def __init__(s, A, P, ask, nm): s.A, s.P, s.ask, s.nm = A, P, ask, nm; s.n = len(A); s.tot = (s.n - 2) * 180; s.ks = [a for i, a in enumerate(A) if i != ask]; s.x = A[ask]
    def pic(s, col=False, ans=False, H=150, known=True, cut=False):
        L, C, j = [], [], 0
        for i, a in enumerate(s.A):
            if i == s.ask: L.append(D(a) if ans else s.nm); C.append(WY)
            else: L.append(D(a) if a != 90 or s.n > 4 else ''); C.append(CS[j % 4]); j += 1
        a = shape(s.P, L, H, C if col else None, sq=[i for i, a in enumerate(s.A) if a == 90 and i != s.ask and s.n < 5], z=14 if s.n < 6 else 13, extra=diag(s.ask) if cut else None); return halo(a) if cut else a
    def sketch(s):
        """the shape on squares, cut into triangles, with its angles"""
        from qb_lines import gt
        X, Y = [p[0] for p in s.P], [p[1] for p in s.P]; k = min(8 / (max(X) - min(X)), 5.6 / (max(Y) - min(Y))); Q = [(round((x - min(X)) * k + (9 - k * (max(X) - min(X))) / 2, 2), round((y - min(Y)) * k + .2, 2)) for x, y in s.P]
        c = (sum(x for x, y in Q) / s.n, sum(y for x, y in Q) / s.n); at = lambda i: [round(Q[i][j] + (c[j] - Q[i][j]) * .3, 2) for j in (0, 1)]; T = [['tx', f't{i}', *at(i), D(a), 'w'] for i, a in enumerate(s.A) if i != s.ask]; W = {5: 'pentagon', 6: 'hexagon'}[s.n]
        return gt(9, 6, [(f'Sketch a {W}. Label the angles.', ['sh', 'p', Q, 'y'], *T, ['tx', 'q', *at(s.ask), s.nm, 'o']), (f'Cut it into {s.n - 2} triangles. {s.n - 2} × 180 = |{s.tot}|.', *[['ln', f'c{i}', *Q[s.ask], *Q[(s.ask + i) % s.n], 'o', 1] for i in range(2, s.n - 1)]),
            f'Add the known angles: ~{sum(s.ks)}~.', (f'{s.tot} − {sum(s.ks)} = [{D(s.x)}] // The {s.n} angles add to {s.tot}. // Angle {s.nm} is *{D(s.x)}*', ['tx', 'q', *at(s.ask), D(s.x), 'g'])], [f'{s.tot} − {sum(s.ks)} =', D(s.x)])
    def prob(s, draw=False, done=0, name='quadrilateral'):
        k, x, n = sum(s.ks), s.x, s.nm; sk = s.n > 4; W = {4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 7: 'heptagon'}[s.n]; rt = s.ks.count(90) if not sk else 0; o = [a for a in s.ks if a != 90]
        if draw: q = (f'A {W} has {rt} right angle{"s" if rt > 1 else ""} and {"an angle" if len(o) < 2 else "angles"} of {lst(map(D, o))}. Draw it. Find the last angle,\u00a0{n}.' if rt else f'A {W} has angles of {lst(map(D, s.ks))}. ' + ('Sketch it. Label the angles.' if sk else 'Draw it.') + f' Find the last angle,\u00a0{n}.')
        else: q = f'Find angle {n}.'
        how = [f'Find the sum: {s.n - 2} × 180 = [[{D(s.tot)}]]' if sk else 'Read the corners: each square corner is [[90°]]' if rt else f'Know the fact: the 4 angles add to [[{D(s.tot)}]]', f'Add the known: {J(s.ks)} = [[{k}]]', f'Take it away: {n} = {s.tot} − {k} = [[{D(x)}]]']
        tools = [bar(s.tot, s.ks + ['?']), dict(k='angle', deg=360)] if s.n == 4 else [bar(s.tot, [k, '?']), col('−', s.tot, k)]
        if draw and sk: tools = [bar(s.tot, s.ks + ['?']), s.sketch()]
        w = f'The whole angle is {D(s.tot)}. Known: {", ".join(map(D, s.ks))}. Find angle {n}.' if s.n == 4 or draw else f'{s.tot} − {k} ='
        return prob(q, how, D(x), tools, (f'All {s.n} angles add to {s.tot}. / I take away the known angles.', f'Angle {n} is [{D(x)}].'), ([f'Cut out a paper {W}.', 'Tear off the corners.', 'Put them around a point.' if s.n == 4 else f'Cut it into {s.n - 2} triangles. Each one is 180°.'], ['Color the known angles.', 'Add them.', f'Take away from {s.tot}.']), ('' if sk else base()) if draw else s.pic(), s.pic(True, True), f'{s.tot} − {k} = {x}', w, done, s.pic(), f'{n} = {D(x)}', s.pic(cut=True) if sk else '')
def makepoly(r, n, rt=0, step=1, lo=58, hi=125):
    seen = set()
    def go(nm='a', draw=False):
        for _ in range(200000):
            A = [r.randrange(lo, hi, step) for _ in range(n)]
            for i in range(rt): A[i] = 90
            A[-1] += (n - 2) * 180 - sum(A)
            if not lo <= A[-1] <= hi or A.count(90) != rt or tuple(sorted(A)) in seen or len(set(A)) < n - max(0, rt - 1) or any(abs(A[i] + A[(i + 1) % n] - 180) < 6 for i in range(n)) and n == 4 and not rt: continue
            P = by_angles(A, [r.uniform(70, 110) for _ in range(n - 2)])
            if not P: continue
            j = r.randrange(rt, n)
            if n > 4 and A[j] == 100: continue
            S = [math.dist(P[i], P[(i + 1) % n]) for i in range(n)]
            if min(S) < (.68 if n > 4 else .5) * max(S): continue
            seen.add(tuple(sorted(A))); d = 0 if draw or rt else r.choice([0, 0, 90, 180, 12, -14]); return Poly(A, turnP(P, d), j, nm)
        raise AssertionError((n, rt))
    return go
def para(k, d, flip, draw=False, done=0, H=150, stage=9):
    f = 180 - k; A = [k, f, k, f]; w, h = 110, 62; c = math.cos(math.radians(k)); P = [(0, 0), (w, 0), (w + h * c, h * math.sin(math.radians(k))), (h * c, h * math.sin(math.radians(k)))]
    def pic(col=False, ans=0, H=150): return shape(turnP(P, d), [D(k), 'a' if ans < 1 else D(f), 'b' if ans < 2 else D(k), ''], H, [CS[0], CS[1] if ans < 2 else WY, None if ans < 2 else WY, None] if col else None, ticks=None)
    if stage < 3: return pic(True, stage, H)
    sh = f'a = {D(f)}, b = {D(k)}'; q = f'A parallelogram has an angle of {D(k)}. Draw it. Find the angle next to it,\u00a0a. Find the opposite angle,\u00a0b.' if draw else 'This is a parallelogram. Find a and b.'
    return prob(q, [f'Go next to it: a = 180 − {k} = [[{D(f)}]]', f'Go opposite: b = [[{D(k)}]]', f'Write both: [[w|{sh}]]'], sh, [bar(180, [k, '?']), col('−', 180, k)], ('Angles next to each other add to 180. / Opposite angles are equal.', f'[{sh}].'), (['Cut out 2 of the same paper parallelogram.', 'Turn one a half turn. It fits on the other.', 'So opposite angles are equal.'], [f'Color {D(k)}.', 'Color the opposite angle the same.', 'The angles next to it: take away from 180.']), base() if draw else pic(), pic(True, 2), f'{k} + {f} = 180', f'180 − {k} =', done, pic(), sh, pic(True))
def quads(slug, r):
    g, q = makepoly(r, 4), makepoly(r, 4, 2); q1 = makepoly(r, 4, 1)
    P4 = by_angles([80, 95, 115, 70], [100, 78]); e = Poly([80, 95, 115, 70], P4, 2, 'a'); er = Poly([90, 90, 65, 115], [(0, 0), (100, 0), (100, 90), (0, 90 - 100 / math.tan(math.radians(65)) * 1)], 3, 'a')
    er = Poly([90, 90, 65, 115], by_angles([90, 90, 65, 115], [100, 100]), 3, 'a')
    ring = fan([80, 95, 70, 115], None, 0, 140, [CS[0], CS[1], CS[2], WY], whole='360°', full=True)
    def ch(name, e, ex, one, bad, say): k = sum(e.ks); return chart(name, ex, [one, ('Add the known', f'{J(e.ks)} = {k}.', e.pic(True, H=140)), ('Take it away', f'360 − {k} = {e.x}. {{y:a = {D(e.x)}}} {{g:✓}}', e.pic(True, True, 140))], bad, say)
    c1 = ch('3 angles are known', e, '{b:80°}, {o:95°}, {g:70°} and {y:a}', ('Know the fact', 'Tear off the 4 corners. They go all the way around: {r:360°}.', ring), 'A quadrilateral has 360°. 180° is for a triangle.', '“The 3 angles make 245. 360 take away 245 is 115.”')
    c2 = ch('Right angles', er, '2 {b:square corners}, {g:65°} and {y:a}', ('Read the corners', 'Each {b:square corner} is 90°. 2 of them are {b:180°}.', shape(er.P, None, 140, [CS[0], CS[1], None, None], sq=[0, 1])), 'Count every square corner. Each one is 90°.', '“90 and 90 and 65 make 245. 360 take away 245 is 115.”')
    c3 = chart('A parallelogram', '{b:65°} is known. Find {o:a} and {y:b}.', [('Go next to it', 'Angles next to each other add to {r:180°}. 180 − 65 = {o:115°}.', para(65, 0, 0, H=140, stage=0)), ('Go opposite', '{y:b} is opposite {b:65°}. Opposite angles are equal.', para(65, 0, 0, H=140, stage=1)), ('Write both', '{y:a = 115°} and {y:b = 65°}. {g:✓}', para(65, 0, 0, H=140, stage=2))], 'Next to it is <b>not</b> equal. Opposite is equal.', '“Next to it: 180 take away 65. Opposite: the same.”')
    ks = [k for k in list(range(48, 80)) + list(range(101, 133)) if k not in (65, 115)]; r.shuffle(ks); used = []
    def k():
        while 1:
            z = ks.pop()
            if 180 - z not in used: used.append(z); return z
    X = lambda **z: para(k(), 0 if z.get('draw') else r.choice([0, 0, 90, 180, 15]), 0, **z)
    return [ty('3 angles are known', c1, [g().prob(done=1), g('b').prob()], [g('x').prob(), g('y').prob(), g('c', True).prob(True), g('d', True).prob(True)]), ty('Right angles', c2, [q().prob(done=1), q1('b').prob()], [q1('x').prob(), q('y').prob(), q('c', True).prob(True), q1('d', True).prob(True)]),
            ty('A parallelogram', c3, [X(done=1), X()], [X(), X(), X(draw=True), X(draw=True)])], [g('w').prob(), q1('x').prob()]

NAMES = {3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 7: 'heptagon', 8: 'octagon', 9: 'nonagon', 10: 'decagon', 12: '12-sided polygon'}
def reg(n, d=None): a0 = 270 - 180 / n if d is None else d; return [(math.cos(math.radians(a0 + 360 / n * i)), math.sin(math.radians(a0 + 360 / n * i))) for i in range(n)]
def commas(n): return f'{n:,}'
def an(w): return ('an ' if w[0] in 'aeiou' else 'a ') + w
def cutpic(P, H=150, cols=True, start=0):      # all the triangles from 1 corner
    n = len(P); T = [LB, LO, '#D6ECD0', '#E6D9FB', '#FFF3B0', '#F8CFCA']
    def f(R):
        k = max(max(p[0] for p in P) - min(p[0] for p in P), max(p[1] for p in P) - min(p[1] for p in P)); Q = [(x / k * R, -y / k * R) for x, y in P]; Q = Q[start:] + Q[:start]; b = Box(); b.add(*Q); o = ''
        for i in range(1, n - 1): o += poly([Q[0], Q[i], Q[i + 1]], '#111', 1.8, T[(i - 1) % 6]); c = [sum(q[j] for q in (Q[0], Q[i], Q[i + 1])) / 3 for j in (0, 1)]; o += put(c, str(i), 14)
        my = sum(z_[1] for z_ in Q) / n; q = (Q[0][0], Q[0][1] + (11 if Q[0][1] > my else -11)); b.text(q, 'A', 14); return o + poly(Q, w=2.6) + dotv(Q[0], 3.6, RE) + put(q, 'A', 14), b
    return svg(H, fit(f, 220, H))
def lump(r, n):
    """an uneven polygon with all its corners on an oval: easy to count, not regular"""
    while 1:
        a = sorted(r.uniform(0, 360) for _ in range(n)); g = [(a[(i + 1) % n] - a[i]) % 360 for i in range(n)]
        if min(g) > 200 / n and max(g) < 600 / n: return [(1.25 * math.cos(math.radians(x)), .95 * math.sin(math.radians(x))) for x in a]
def plainpoly(P, H=150, A=True):
    m = min(range(len(P)), key=lambda i: P[i][1]); return shape(P, None, H, names=['A' if A and i == m else '' for i in range(len(P))]), m
def polysum(r, n, draw=False, done=0):
    P = lump(r, n) if not draw else reg(n); a, m = plainpoly(P); t = n - 2; T = t * 180; W = NAMES[n]
    q = f'Draw {an(W)}. It has {n} sides. Cut it into triangles from 1 corner. Find the sum of its angles.' if draw else f'This is {an(W)}. Draw lines from A to cut it into triangles. Find the sum of its angles.'
    return prob(q, ['Cut into triangles: draw lines from 1 corner', f'Count the triangles: {n} − 2 = [[{t}]]', f'Times 180: {t} × 180 = [[{D(commas(T))}]]'], D(commas(T)), [col('×', 180, t), dict(k='barmodel', mode='equal', groups=t, each=180, total='?', answer=T)], (f'{W[0].upper() + W[1:]}: {n} sides, {t} triangles. / Each triangle is 180.', f'The sum is [{D(commas(T))}].'), ([f'Make {an(W)} with straws.', 'Put strings from 1 corner to the other corners.', 'Count the triangles.'], ['Start at 1 corner.', 'Draw a line to every other corner.', f'Count: {t} triangles.']), '' if draw else a, cutpic(P, start=m), f'{t} × 180 = {commas(T)}', f'180 × {t} =', done, a, did=cutpic(P, start=m))
def polyone(r, n, draw=False, done=0):
    T = (n - 2) * 180; x = T // n; W = NAMES[n]; P = reg(n); a = shape(P, ['x'] + [''] * (n - 1), 150) if n < 11 else shape(P, None, 150); key = shape(P, [D(x)] + [''] * (n - 1), 150, [WY] + [None] * (n - 1), z=14)
    f = lambda R: (''.join(dotv((x_ * R, -y * R), 3) for x_, y in P), (lambda b: (b.add(*[(x_ * R, -y * R) for x_, y in P]), b)[1])(Box())); dots = svg(150, fit(f, 220, 150))
    q = f'Join the dots. Make a regular polygon with {n} sides. Find the size of 1 angle.' if draw else f'This is a regular {W}. Find angle x.'
    return prob(q, [f'Find the sum: {n - 2} × 180 = [[{D(commas(T))}]]', f'Look at the angles: [[{n}]] equal angles', f'Share the sum: {commas(T)} ÷ {n} = [[{D(x)}]]'], D(x), [share(T, n), col('÷', T, n)], (f'The {n} angles are equal. / I share {commas(T)} by {n}.', f'1 angle is [{D(x)}].'), (['Make the polygon with equal straws.', 'Cut it into triangles from 1 corner.', f'Share the sum by {n}.'], ['Count the sides.', 'Count the triangles.', f'Find the sum. Share it by {n}.']), dots if draw else a, key, f'{commas(T)} ÷ {n} = {x}', f'{commas(T)} ÷ {n} =', done, a if not draw else dots, f'x = {D(x)}' if not draw else D(x), shape(P, ['x'] + [''] * (n - 1), 150, extra=diag(1)) if n < 11 else '')
def polygons(slug, r):
    c6 = reg(6); g5, g6 = makepoly(r, 5, 0, 5, 80, 140), makepoly(r, 6, 0, 5, 95, 150); E = Poly([110, 95, 120, 100, 115], by_angles([110, 95, 120, 100, 115], [100, 80, 84]), 2, 'a')
    c1 = chart('The sum of the angles', 'a {b:hexagon}: {b:6 sides}', [('Cut into triangles', 'Start at 1 corner. Draw a line to every other corner.', cutpic(c6, 140)), ('Count the triangles', 'There are 2 {r:fewer} triangles than sides. {b:6} − 2 = {o:4}.', boxed(['{b:6} sides − 2', '= {o:4} triangles'], 140, 24)), ('Times 180', 'Each triangle has 180°. {o:4} × 180 = {y:720°} {g:✓}', boxed(['{o:4} × 180', '{y:= 720°}'], 140, 28))], 'Draw every line from the <b>same</b> corner. The lines must not cross.', '“6 sides, 4 triangles. 4 times 180 is 720.”')
    p5 = reg(5); c2 = chart('1 angle of a regular polygon', 'a regular pentagon: {b:5 equal sides}, {b:5 equal angles}', [('Find the sum', '{b:5} − 2 = {o:3} triangles. {o:3} × 180 = 540°.', cutpic(p5, 140)), ('Look at the angles', 'The polygon is {b:regular}. All {b:5} angles are equal.', shape(p5, ['x'] * 5, 140, [CS[0]] * 5)), ('Share the sum', '540 ÷ {b:5} = 108. {y:x = 108°} {g:✓}', under(shape(p5, ['108°'] + [''] * 4, 113, [WY] + [None] * 4), '540 ÷ {b:5} = 108'))], 'Share by the number of <b>angles</b> (5), not by the triangles (3).', '“The sum is 540. 540 shared by 5 is 108.”')
    k = sum(E.ks); c3 = chart('A missing angle', 'a pentagon with 4 known angles. Find {y:a}.', [('Find the sum', '5 sides, 3 triangles. 3 × 180 = {r:540°}.', cutpic(E.P, 140)), ('Add the known', f'{J(E.ks)} = {k}.', E.pic(True, H=140)), ('Take it away', f'540 − {k} = {E.x}. {{y:a = {D(E.x)}}} {{g:✓}}', E.pic(True, True, 140))], 'This pentagon is <b>not</b> regular. Do not share by 5.', f'“The sum is 540. 540 take away {k} is {E.x}.”')
    return [ty('The sum of the angles', c1, [polysum(r, 5, done=1), polysum(r, 8)], [polysum(r, 7), polysum(r, 9), polysum(r, 4, True), polysum(r, 10, True)]), ty('1 angle of a regular polygon', c2, [polyone(r, 6, done=1), polyone(r, 8)], [polyone(r, 9), polyone(r, 10), polyone(r, 4, True), polyone(r, 12, True)]),
            ty('A missing angle', c3, [g5().prob(done=1), g5('b').prob()], [g5('x').prob(), g6('y').prob(), g5('c', True).prob(True), g5('d', True).prob(True)])], [g5('w').prob(), g6('x').prob()]

LIST = {'g5-vertically-opposite-angles': vertical, 'g5-angles-in-a-triangle': triangles, 'g5-angles-in-a-triangle-missing-angles': missing, 'g5-angles-in-a-triangle-special-cases': special, 'g5-angles-in-quadrilaterals': quads, 'g5-angles-in-polygons': polygons}
def lessons():
    I = index(); return {s: build(s, *f(s, random.Random(s)), I) for s, f in LIST.items()}


# ------------------------------------------------------------------ the skill pages (skill.py): new problems for each type
def skill_more():
    r = random.Random('more')
    return {'g5-angles-in-polygons': [[], [polyone(r, 5), polyone(r, 12), polyone(r, 3), polyone(r, 4), polyone(r, 5, True), polyone(r, 8, True), polyone(r, 6, True), polyone(r, 9, True)], []]}
