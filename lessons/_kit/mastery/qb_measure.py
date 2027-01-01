"""Mastery Practice: see, name, compare, estimate, measure and draw angles (11 lessons, Grades 2 to 5). All angles have their true size.
On each back page 2 angles are given and 2 are drawn."""
from qb_base import *
from pics import clock
D = lambda n: f'{n}°'
def T(job='angle', **k): return dict(k='turns', job=job, **k)
def cap(s): return s[0].upper() + s[1:]
OF = {'acute': 'less than 90°', 'right': 'exactly 90°', 'obtuse': 'more than 90° and less than 180°', 'reflex': 'more than 180°'}
OK = {'acute': 'smaller than a right angle', 'right': 'the same as a right angle', 'obtuse': 'bigger than a right angle', 'reflex': 'bigger than a straight line'}
CK = {'acute': 'Hold the paper corner on the angle.', 'draw': ''}
CVN = (['Take the corner of a sheet of paper.', 'Put it on the angle.', 'Is the angle smaller, the same or bigger?'], ['Draw a square corner on the angle.', 'Look at the second line.', 'Is it inside or outside the corner?'])
def corner_on(d, base, H=150, col=True, ans=''):
    """an angle with a right angle on it in green"""
    def f(R):
        v, b, o = (0, 0), Box(), ''; b.add(v, pt(v, R, base), pt(v, R, base + d), pt(v, R, base + 90)); r = R * .5
        for x in range(0, d + 1, 15): b.add(pt(v, r, base + x))
        o = wedge(v, r, base, base + d, *CS[0]) if d != 90 else wedge(v, r, base, base + d, CS[0][0], 'none')
        if not col: o = ''
        return o + ln(v, pt(v, R, base + 90), GR, 2.4, '6 5') + corner(v, base, 13, GR) + ln(v, pt(v, R, base)) + ln(v, pt(v, R, base + d)) + dotv(v), b
    return svg(H, fit(f, 220, H))
def opts(K): return ', '.join(K[:-1]) + ' or ' + K[-1]
K2, K3, K4 = ['acute', 'obtuse'], ['acute', 'right', 'obtuse'], ['acute', 'right', 'obtuse', 'reflex']

# ------------------------------------------------------------------ name an angle
def nline(d):
    e = 360 if d > 180 else 180; return svg(150, ln((12, 75), (208, 75)) + ''.join(ln((12 + v * 196 / e, 67), (12 + v * 196 / e, 83)) + tx(round(12 + v * 196 / e + (4 if v == 0 else -9 if v == e else 0), 1), 106, D(v), 16) for v in (0, 90, 180, 360) if v <= e))
def name(d, base, K, done=0, words=False, draw=False):
    k = kind(d); a = one(d, base); key = corner_on(d, base) if d <= 180 else one(d, base, col=True); small = K is K2; g2 = small or K is K3
    than = 'Compare: it is [[' + {'acute': 'smaller', 'right': 'the same', 'obtuse': 'bigger', 'reflex': 'bigger'}[k] + ']]' + (' than a straight line' if k == 'reflex' else '') if not words else f'Find the number: {d} is ' + {'acute': '[[less]] than 90', 'right': '[[equal]] to 90', 'obtuse': '[[between]] 90 and 180', 'reflex': '[[more]] than 180'}[k]
    q = f'An angle is {D(d)}. ' + ('Draw it with a protractor. ' if draw else '') + f'Is it {opts(K)}?' if words else f'Is this angle {opts(K)}?'
    how = [('Put on a corner: a square corner' if g2 else 'Put on a corner: it is [[90°]]') if not words else 'Know 90° and 180°: a right angle, a [[straight line]]', than, f'{"Say the name" if words else "Name it"}: [[{k}]]']
    p = mk(q, how, f'It is {an(k)} angle.' + (f' {D(d)} is {OF[k]}.' if words else ''), k, [T(deg=d, base=base, ask='name'), dict(k='angle', deg=d)], (f'I compare it with a {"straight line" if k == "reflex" else "right angle"}. / It is {OK[k]}.', f'The angle is [{k}].'), CVN if not words else (['Turn 2 straws from a right angle.', f'Stop at {D(d)}.', 'Is it more or less than a right angle?'], ['Write 0, 90 and 180 on a line.', f'Put {d} on the line.', 'Read the name.']),
            (arm(base, d) if draw else a if not words else nline(d)), key, (a, key), (f'An angle measures {D(d)}. ' if words else '') + f'Is it {opts(K)}?', done, True, did='' if words else corner_on(d, base, col=False)); return p
EX = {'acute': 50, 'right': 90, 'obtuse': 125, 'reflex': 250}
def drawk(k, base, d=None, done=0, two=False):
    d = d or EX[k]; t = {'acute': ' An acute angle opens less than a right angle.', 'right': ' A right angle is a square corner.', 'obtuse': ' An obtuse angle opens more than a right angle.', 'reflex': ' A reflex angle is more than half a turn.'}[k]
    how = ['Think of a right angle: a [[square corner]]', {'acute': 'Draw the second line [[inside]] the corner', 'right': 'Draw the second line [[on]] the corner', 'obtuse': 'Draw the second line [[past]] the corner', 'reflex': 'Draw the second line. Mark the [[big]] side'}[k], f'Check: the angle is [[{k}]]']
    why = {'acute': f'{d} is less than 90.', 'right': 'A quarter turn is 90 degrees.', 'obtuse': f'{d} is more than 90 and less than 180.', 'reflex': f'{d} is more than 180.'}[k]
    return mk(f'Draw {an(k)} angle. The dot is the corner of the angle.', how, f'Your angle must be {OK[k]}. Example: {D(d)}. It is {k}.', k, [T(deg=d, base=base, ask='draw', why=why), dict(k='angle', deg=d)], ('I think of a square corner. / ' + how[1].replace('[[', '').replace(']]', '') + '.', f'My angle is [{k}].'), CVN, arm(base, d), corner_on(d, base) if d <= 180 else one(d, base, col=True), None, f'An angle measures {D(d)}. Is it acute, right, obtuse or reflex?', done, True)
def chName(K, ex=None):
    A = {'acute': (50, 0), 'right': (90, 0), 'obtuse': (130, 0)}
    KK = [k for k in K if k != 'reflex']; c = [('Put on a corner', 'Put a {g:square corner} on the angle. It is ' + ('{g:90°}.' if K is K4 else 'a {g:right angle}.'), corner_on(50, 0, 140, col=False)), ('Compare', 'The angle is {b:smaller} than the {g:square corner}.', corner_on(50, 0, 140)), ('Name it', '{y:Smaller is acute.} {g:✓}' + (' The same is right.' if K is not K2 else '') + ' Bigger is obtuse.', many([(*A[k], 1) for k in KK], 112, range(len(KK)), names=KK))]
    if K is K4: return chart('Name the angle', 'less than {g:90°}, {g:90°}, or more?', c, 'More than 180° is a <b>reflex</b> angle. It goes past a straight line. Look at the arc.', '“Less than 90: acute. 90: right. More than 90: obtuse. More than 180: reflex.”')
    return chart('Name the angle', 'compare with a {g:right angle}', c, 'Longer lines do not make a bigger angle. Look at how wide it opens.', '“Smaller is acute. Bigger is obtuse.”' if K is K2 else '“Smaller is acute. A square corner is right. Bigger is obtuse.”')
def chWords():
    ln3 = lambda x, c: svg(140, f'<path d="M14 70H206" stroke="#111" stroke-width="2.6"/>' + ''.join(f'<path d="M{14 + v * 192 / 180:.0f} 62v16" stroke="#111" stroke-width="2.6"/>' + tx(14 + v * 192 / 180 + (4 if v == 0 else -8 if v == 180 else 0), 100, D(v), 16, GR if v == 90 else '#111') for v in (0, 90, 180)) + (hl(18, 26, 90, 26, LB) + tx(63, 45, 'acute', 17, BL) + hl(112, 26, 90, 26, LO) + tx(157, 45, 'obtuse', 17, OR) if c else '') + (dotv((14 + x * 192 / 180, 70), 6, RE) + tx(14 + x * 192 / 180, 128, D(x), 18, RE) if x else ''))
    return chart('Name it from its size', 'an angle of {r:105°}', [('Know 90° and 180°', 'A {g:right angle} is {g:90°}. A straight line is 180°.', ln3(0, 0)), ('Find the number', '{r:105} is more than 90. It is less than 180.', ln3(105, 0)), ('Say the name', 'Less than 90°: {b:acute}. Between 90° and 180°: {o:obtuse}. {y:105° is obtuse.} {g:✓}', ln3(105, 1))], 'Only 90° is a right angle. More than 180° is a <b>reflex</b> angle.', '“105 is more than 90 and less than 180. It is obtuse.”')

# ------------------------------------------------------------------ compare and order
def cmp2(a, b, ask, done=0, letters='AB', lens=(1, 1)):
    g = ask == 'greater'; A = [(a[0], a[1], lens[0]), (b[0], b[1], lens[1])]; w = 'A' if (a[0] > b[0]) == g else 'B'; pic = lambda c=(): many(A, 126, c); it = [dict(l='A', deg=a[0], base=a[1], len=lens[0] if lens[0] == 1 else .45), dict(l='B', deg=b[0], base=b[1], len=lens[1] if lens[1] == 1 else .45)]
    big, sm = ('A', 'B') if a[0] > b[0] else ('B', 'A')
    return mk(f'Which angle is {ask}: A\u00a0or\u00a0B?', ['Look at the opening: color it', f'Lay A on B: [[{big}]] opens wider', f'Say it: [[{w}]] is {ask}'], f'Angle {w} is {ask}. {big} opens wider than {sm}.', w, [T('onto', items=it, ask=ask), T('order', items=it, **{'from': 'great' if g else 'small'}, pick=True)], (f'{big} opens wider. / {sm} is inside {big}.', f'The {ask} angle is [{w}].'), (['Trace 1 angle on thin paper.', 'Lay it on the other angle.', 'The angle that opens wider is greater.'], ['Color how wide each angle opens.', 'Do not look at the length of the lines.', 'Compare the colors.']), pic(), pic((0, 1)), None, f'Circle the {ask} angle.', done, True, did=pic((0, 1)))
def drawcmp(d, base, ask, ex, extra='', done=0):
    """angle A is given; draw B, smaller or greater"""
    A = [(d, base, 1), (ex, 0, 1)]; w = {'greater': 'wider', 'smaller': 'less wide'}[ask]; it = [dict(l='A', deg=d, base=base), dict(l='B', deg=ex, base=0)]
    return fin(mk(f'Draw angle B. Make it {ask} than angle A.{extra}', [f'Look at how wide A [[opens]]', f'Start B on its line. Open it [[{"more" if ask == "greater" else "less"}]] than A', f'Check: B is [[{ask}]] than A'], f'B opens {"more" if ask == "greater" else "less"} than A. B is {ask} than A.', ask, [T('onto', items=it, ask=ask, words=f'B is *{ask}* than A.'), T('order', items=it, **{'from': 'great' if ask == 'greater' else 'small'}, pick=True)], (f'I look at how wide A opens. / I open B {"more" if ask == "greater" else "less"}.', f'B is [{ask}] than A.'), (['Trace A on thin paper.', 'Lay it on the line of B.', f'Open B {"more" if ask == "greater" else "less"}.'], ['Draw the first line of B.', 'Think of A on that line.', f'Draw the second line {"past" if ask == "greater" else "before"} it.']), many(A, 126, light=(1,)), many(A, 126, (0, 1)), None, f'Circle the {ask} angle.', done, True), f'So B is {ask} than A.')
def order(A, up=True, done=0, draw=False):
    n = len(A); L = 'ABCD'; o = sorted(range(n), key=lambda i: A[i][0] * (1 if up else -1)); r = ', '.join(L[i] for i in o); A3 = [(*a, 1) for a in A]; it = [dict(l=L[i], deg=a[0], base=a[1]) for i, a in enumerate(A)]; w = 'smallest' if up else 'greatest'; ks = [kind(A[i][0]) for i in o]
    how = ['Compare each one: use a square corner', f'Find the ends: [[w|{L[o[0]]} and {L[o[-1]]}]]', f'Write the letters: [[w|{r}]]']
    return mk(f'Write the letters in order. Start with the {w} angle.', how, r, r, [T('order', items=it, **{'from': 'small' if up else 'great'}), T('angles', items=it, want='label')], (f'I find the {w} angle first. / Then I find the next one.', f'The order is [{r}].'), (['Cut out the angles.', 'Lay them on each other.', f'Put the {w} one first.'], ['Color how wide each angle opens.', 'Write acute, right or obtuse under each.', 'Now put them in order.']), many(A3, 126), many(A3, 126, range(n)), None, f'Put the angles in order. Start with the {w}.', done, True, did=many(A3, 126, range(n)))
def draw3(K, up, ex, done=0):
    """draw the angles that are named, then order them"""
    o = sorted(range(3), key=lambda i: ex[i][0] * (1 if up else -1)); L = 'ABC'; r = ', '.join(L[i] for i in o); w = 'smallest' if up else 'greatest'; A = [(*e, 1) for e in ex]; it = [dict(l=L[i], deg=e[0], base=e[1]) for i, e in enumerate(ex)]
    return mk(f'Draw 3 angles. A is {K[0]}, B is {K[1]} and C is {K[2]}. Write the letters in order. Start with the {w} angle.', ['Draw a [[square corner]] for the right angle', 'Acute opens less. Obtuse opens [[more]]', f'In order: [[w|{r}]]'], r, r, [T('order', items=it, **{'from': 'small' if up else 'great'}), T('angles', items=it, want='label')], ('Acute is less than right. / Obtuse is more than right.', f'The order is [{r}].'), CVN, many(A, 126, light=(0, 1, 2)), many(A, 126, range(3)), None, f'Put the angles in order. Start with the {w}.', done, True)
def longer(a, b, who, ok, done=0):
    """the angle with longer lines is not always the greater one. A has the longer lines."""
    A = [(a[0], a[1], 1), (b[0], b[1], .5)]; big = 'A' if a[0] > b[0] else 'B'; it = [dict(l='A', deg=a[0], base=a[1], len=1), dict(l='B', deg=b[0], base=b[1], len=.45)]; yn = 'Yes' if ok else 'No'; y = f'{big} opens wider. ' + ('The length of the lines does not matter.' if ok else 'Longer lines do not make a greater angle.')
    return mk(f'{who} says angle A is greater. Is {who} right?', ['Look at the opening: do not look at the [[length]]', f'Lay A on B: [[{big}]] opens wider', f'Decide: is A greater? [[{yn}]]'], f'{yn}. {y}', yn, [T('onto', items=it, ask='greater', words=f'{big} opens wider. So the answer is *{yn}*.', lb='Is A greater?', v=yn), T('order', items=it, **{'from': 'great'}, pick=True)], ('I look at how wide each angle opens. / Long lines do not matter.', f'[{yn}]. {big} opens wider.'), (['Trace the angle with short lines.', 'Lay it on the other angle.', 'The one that opens wider is greater.'], ['Make the short lines longer.', 'The angle stays the same.', 'Now compare.']), many(A, 126), many(A, 126, (0, 1)), None, 'Circle the greater angle.', done, True, did=many(A, 126, (0, 1)))
def drawlen(d, base, ask, ex, done=0):
    A = [(d, base, 1), (ex, 0, .5)] if ask == 'greater' else [(d, base, .5), (ex, 0, 1)]; it = [dict(l='A', deg=d, base=base, len=A[0][2]), dict(l='B', deg=ex, base=0, len=A[1][2])]; m = 'more' if ask == 'greater' else 'less'; s = 'shorter' if ask == 'greater' else 'longer'
    return fin(mk(f'Draw angle B. Make it {ask} than angle A, with {s} lines.', [f'Draw {s} lines. This does not change the [[angle]]', f'Open B [[{m}]] than A', f'Check: B is [[{ask}]] than A'], f'B opens {m} than A, so B is {ask}. Its lines are {s}.', ask, [T('onto', items=it, ask=ask, words=f'B is *{ask}* than A.'), T('order', items=it, **{'from': 'great' if ask == 'greater' else 'small'}, pick=True)], (f'I open B {m} than A. / The lines are {s}.', f'B is [{ask}] than A.'), (['Trace A on thin paper.', 'Lay it on the line of B.', f'Open B {m}.'], ['Draw the lines first with a ruler.', 'Look at how wide A opens.', f'Open B {m}.']), many(A, 126, light=(1,)), many(A, 126, (0, 1)), None, f'Circle the {ask} angle.', done, True), f'So B is {ask} than A.')
def chCmp(name, long=False):
    A, B = (40, 0, 1), (75, 0, .5 if long else 1); lay = lambda H: fan([40, 35], ['A', ''], 0, H, [CS[0], CS[1]])
    if long: return chart(name, 'A has {b:longer lines}. Is A greater?', [('Look at the opening', 'Do not look at the lines. Look at how wide each angle opens.', many([A, B], 112, (0, 1))), ('Lay A on B', '{b:A} fits inside {o:B}. {o:B} opens wider.', lay(136)), ('Decide', '{r:No.} {y:B is greater.} The long lines of A do not matter. {g:✓}', many([A, (75, 0, 1)], 112, (0, 1)))], 'Longer lines do <b>not</b> make a greater angle.', '“B opens wider, so B is greater.”')
    return chart(name, 'angles {b:A} and {o:B}', [('Look at the opening', 'How wide does each angle open? Color it.', many([A, B], 112, (0, 1))), ('Lay A on B', '{b:A} fits inside {o:B}. {o:B} opens wider.', lay(136)), ('Say it', '{y:B is greater.} A is smaller. {g:✓}', boxed(['{o:B} opens wider', '{y:B is greater}'], 136, 22))], 'Longer lines do <b>not</b> make a greater angle. Look at the opening.', '“B opens wider than A. B is greater.”')
def chOrder(name, up=True):
    A = [(120, 0, 1), (45, 0, 1), (90, 0, 1)]
    return chart(name, 'angles {b:A}, {o:B} and {g:C}', [('Compare each one', 'Use a square corner. {b:A} is bigger. {o:B} is smaller. {g:C} fits.', many(A, 108, range(3))), ('Find the ends', f'{{o:B}} is the smallest. {{b:A}} is the greatest.', boxed(['{o:B} is acute', '{g:C} is right', '{b:A} is obtuse'], 130, 21)), ('Write the letters', ('Smallest first: {y:B, C, A} {g:✓}' if up else 'Greatest first: {y:A, C, B} {g:✓}'), boxed(['{y:B, C, A}' if up else '{y:A, C, B}'], 130, 30))], 'Read the question. Do you start with the smallest or the greatest?', '“Acute, then right, then obtuse. B, C, A.”' if up else '“Obtuse, then right, then acute. A, C, B.”')

# ------------------------------------------------------------------ angles in shapes on dots
SHAPES = {   # corners on a grid: which kinds of angles they have is worked out
    'rect': [(0, 0), (5, 0), (5, 3), (0, 3)], 'sq': [(0, 0), (3, 0), (3, 3), (0, 3)], 'rt': [(0, 0), (4, 0), (0, 3)], 'trap2': [(0, 0), (5, 0), (3, 3), (0, 3)], 'house': [(0, 0), (4, 0), (4, 2), (2, 3), (0, 2)], 'para': [(0, 0), (4, 0), (6, 3), (2, 3)], 'tri': [(0, 0), (4, 0), (2, 3)], 'obt': [(0, 0), (3, 0), (5, 3)],
    'trap': [(0, 0), (6, 0), (4, 3), (2, 3)], 'home': [(0, 0), (4, 0), (5, 2), (3, 4), (0, 3)], 'hex': [(1, 0), (4, 0), (5, 2), (4, 4), (1, 4), (0, 2)], 'cut': [(0, 0), (4, 0), (4, 2), (2, 4), (0, 4)], 'kite': [(2, 0), (4, 3), (2, 4), (0, 3)], 'rhomb': [(2, 0), (4, 3), (2, 6), (0, 3)], 'arrow': [(0, 0), (3, 0), (4, 2), (3, 4), (0, 4)], 'one': [(0, 0), (4, 0), (5, 3), (0, 4)]}
def angs(P):
    n = len(P); o = []
    for i in range(n): a, v, c = P[i - 1], P[i], P[(i + 1) % n]; o.append(round((math.degrees(math.atan2(a[1] - v[1], a[0] - v[0]) - math.atan2(c[1] - v[1], c[0] - v[0]))) % 360, 1))
    return o
def ongrid(P, marks=False, H=150, m=1, draw=False, size=None):
    w, h = max(p[0] for p in P), max(p[1] for p in P); c, r = size or (max(6, w + 2 * m), max(4, h + 2 * m)); g = Grid(c, r, True, H); dx, dy = (c - w) // 2, (r - h) // 2; Q = [(x + dx, y + dy) for x, y in P]
    if draw: return g.svg()
    o = g.poly(Q, fill='#fff' if not marks else '#F7FAFE')
    for i, d in enumerate(angs(P)):
        v, a = Q[i], Q[(i + 1) % len(Q)]; b = math.degrees(math.atan2(a[1] - v[1], a[0] - v[0])); k = kind(d) if abs(d - 90) > .6 else 'right'
        if marks == 'r' and k != 'right': continue
        if marks: o += (corner(g.at(*v), b, 11, GR, 3) if k == 'right' else wedge(g.at(*v), 13, b, b + d, *(CS[0] if k == 'acute' else CS[1])))
    return g.svg(o)
def tally(P): K = [('right' if abs(d - 90) < .6 else kind(d)) for d in angs(P)]; return {k: K.count(k) for k in K3}
def pl(n, w): return f'{n} {w}' + ('' if n == 1 else 's')
def board(P): h = max(p[1] for p in P); w = max(p[0] for p in P); z = max(w, h) + 1; return dict(k='geoboard', size=max(5, z), shapes=[[[x, h - y] for x, y in P]], show=['angles'])
def rights(P, done=0):
    t = tally(P); n = t['right']; N = len(P); a, key = ongrid(P), ongrid(P, True)
    items = [dict(l='ABCDEF'[i], deg=round(d)) for i, d in enumerate(angs(P))]
    return mk('How many right angles does the shape have?', [f'Look at each corner: there are [[{N}]]', 'Try a square corner on each one', f'Count the ones that fit: [[{n}]]'], pl(n, 'right angle') + '.', str(n), [board(P)] + ([T('angles', items=items, want='label')] if N < 6 else []), ('I put a square corner in each corner. / I count the ones that fit.', f'It has [{n}] right angle{"" if n == 1 else "s"}.'), (['Take the corner of a sheet of paper.', 'Put it in each corner of the shape.', 'Count the corners that fit.'], ['Number the corners.', 'Mark each square corner.', 'Count the marks.']), a, key, None, 'How many right angles does the shape have?', done, True)
def drawrights(n, P, N='', done=0):
    q = f'Draw a shape with {"exactly " if n else ""}{pl(n, "right angle") if n else "no right angles"}{N}. Join the dots.'; t = tally(P)['right']; assert t == n
    return mk(q, ['Draw a flat line. Draw a line straight up: 1 [[right angle]]', 'Join the dots to close the shape', f'Count the right angles: [[{n}]]'] if n else ['Use slanted lines', 'Join the dots to close the shape', f'Count the right angles: [[{n}]]'], f'Any shape with {n} right angles is correct. Here is an example with {n}.'.replace('1 right angles', '1 right angle'), str(n), [board(P)] + ([T('house')] if n == 2 else [T('angles', items=[dict(l='ABCDEF'[i], deg=round(d)) for i, d in enumerate(angs(P))], want='label')]), ('I draw the square corners first. / Then I close the shape.' if n else 'I use slanted lines. / Then I check each corner.', f'My shape has [{n}] right angle{"" if n == 1 else "s"}.'), (['Make the shape on a geoboard.', 'Check each corner with a paper corner.', 'Count.'], ['Draw the first corner.', 'Close the shape.', 'Mark the square corners.']), ongrid(P, draw=True), ongrid(P, True, 130), (ongrid(P, draw=True), ongrid(P, True)), 'How many right angles does the shape have?', done, True)
def countk(P, done=0, turn=''):
    t = tally(P); s = ', '.join(f'{t[k]} {k}' for k in K3 if t[k]); K = [k for k in K3 if t[k]]; items = [dict(l='ABCDEF'[i], deg=round(d)) for i, d in enumerate(angs(P))]
    return mk('How many angles are right, acute and obtuse?', [f'Find the right angles: [[{t["right"]}]]', f'Look at the others: [[{t["acute"]}]] acute, [[{t["obtuse"]}]] obtuse', f'Count each kind: [[w|{s}]]'], s + '.', s, [T('angles', items=items, want='label'), board(P)] if len(P) < 6 else [board(P)], ('I check each corner with a square corner. / I count each kind.', f'[{s}].'), (['Put a paper corner in each corner.', 'Say: smaller, the same or bigger.', 'Count each kind.'], ['Mark the right angles.', 'Color the acute angles blue.', 'Color the obtuse angles orange.']), ongrid(P), ongrid(P, True), None, 'How many right angles does the shape have?', done, True, did=ongrid(P, 'r'))
def kinds(P, k, sh, n):
    """the shape on squares; the corners of 1 kind get a dot"""
    from qb_lines import gt
    x0 = 1 + (6 - max(p[0] for p in P)) // 2; Q = [(x + x0, y + 1) for x, y in P]; r = max(y for x, y in Q) + 1; A = angs(P); K = lambda a: 'right' if abs(a - 90) < .6 else 'acute' if a < 90 else 'obtuse'
    return gt(8, r, [('This is 1 way to draw it. Every corner is an angle.', ['sh', 's', Q, 'y']), (f'{cap(k)}: {OK[k]}. Mark each one.', *[['pt', f'p{i}', *Q[i], '', 'o'] for i, a in enumerate(A) if K(a) == k]), f'Count the dots: [{sh}]. // Your shape can look different. // It has *{sh}* angle{"" if n == 1 else "s"}.'], ['Count:', sh])
def drawk2(P, k, what, done=0):
    t = tally(P); n = t[k]; items = [dict(l='ABCDEF'[i], deg=round(d)) for i, d in enumerate(angs(P))]; sh = f'{n} {k}'
    return mk(f'Draw a shape with {what}. Join the dots.', [f'Draw {an(k)} angle first: {OK[k].replace("the same as a right angle", "a square corner")}', 'Join the dots to close the shape', f'Count: [[{sh}]] angle{"" if n == 1 else "s"}'], f'Example: {sh} angle{"" if n == 1 else "s"}.', sh, [T('angles', items=items, want='label'), kinds(P, k, sh, n)], ('I draw that angle first. / Then I close the shape.', f'My shape has [{sh}] angle{"" if n == 1 else "s"}.'), (['Make the shape on a geoboard.', 'Check each corner with a paper corner.', 'Count.'], ['Draw the first angle.', 'Close the shape.', 'Mark each kind of angle.']), ongrid(P, draw=True), ongrid(P, True, 130), (ongrid(P, draw=True), ongrid(P, True)), 'How many right angles does the shape have?', done, True)
def chShape(P, name, ex, kinds):
    t = tally(P); g = lambda **k: ongrid(P, True, 140); s = ', '.join(f'{t[k]} {k}' for k in K3 if t[k])
    if not kinds: return chart(name, ex, [('Look at each corner', f'The shape has {len(P)} corners. Go around it.', ongrid(P, H=140)), ('Try a square corner', 'Put the corner of a paper in each corner. {g:It fits:} a right angle.', ongrid(P, True, 140)), ('Count the ones that fit', f'Mark them with a small {{g:square}}. {{y:{t["right"]} right angles}} {{g:✓}}', boxed([f'{{y:{t["right"]} right angles}}'], 140, 24))], 'A turned corner can be a right angle, too. Check with a paper corner.', f'“The square corner fits {t["right"]} times. The shape has {t["right"]} right angles.”')
    return chart(name, ex, [('Find the right angles', f'Mark each {{g:square corner}}. Right angles: {{g:{t["right"]}}}', ongrid(P, 'r', H=140)), ('Look at the others', '{b:Smaller} is acute. {o:Bigger} is obtuse. Color them.', ongrid(P, True, 140)), ('Count each kind', f'{len(P)} corners, {len(P)} angles. {{y:{s}}} {{g:✓}}', boxed([f'{{{dict(right="g", acute="b", obtuse="o")[k]}:{t[k]} {k}}}' for k in K3 if t[k]], 140, 24))], f'Check: {" + ".join(str(t[k]) for k in K3 if t[k])} = {len(P)}. The number of angles is the number of corners.', f'“{s.replace(", ", " and ")}. That is {len(P)} angles.”')

# ------------------------------------------------------------------ estimate, measure and draw with a protractor
def prot(d=None, left=False, fine=False, H=128, base=True, cnt=0, col=False, ext=True):
    """a protractor on an angle; left = the angle starts on the left arm; cnt = the numbers to that size are lit; d None: only 1 arm"""
    cx, cy, R = 110, 114, 98; v = (cx, cy); o = f'<path d="M{cx - R} {cy}A{R} {R} 0 0 1 {cx + R} {cy}Z" fill="#FBFDFF" stroke="#555" stroke-width="1.4"/>'
    for i in range(0, 181, 1 if fine else 5):
        l = 9 if i % 10 == 0 else 6 if i % 5 == 0 else 3; o += ln(pt(v, R, i), pt(v, R - l, i), '#333', 1 if i % 5 == 0 else .5)
    for i in range(0, 181, 10):
        for inn in (True, False):
            r = 68 if inn else 81; n = i if inn else 180 - i; p = pt(v, r, i); lit = cnt and inn != left and n <= cnt
            if i in (0, 180): p = (p[0], p[1] - 4.5)
            o += (f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="6.6" fill="{YE}"/>' if lit else '') + tx(round(p[0], 1), round(p[1] + 3, 1), str(n), 8 if n < 100 else 7.2, '#111' if not (cnt and inn == left) else '#AAA', w=700 if inn else 400)
    o += wedge(v, 34, 180 - d if left else 0, 180 if left else d, *CS[0]) if col and d else ''
    o += ln(v, pt(v, 106, 180 if left else 0), '#111', 2.8); e = 180 - d if left and d else d
    if d: o += ln(v, pt(v, 108, e), RE if col else '#111', 2.8)
    return svg(H, o + dotv(v, 3.4))
def cntw(d): t = d // 10 * 10; return '{y:0, 10, 20 ... %d}' % t + (f' and {d % 10} more' if d % 10 else '')
CVM = (['Put the center of the protractor on the dot.', 'Put the 0 line on 1 line of the angle.', 'Start at 0. Count up to the other line.'], ['Draw the lines longer with a ruler.', 'Is it more or less than 90°?', 'Circle the scale that starts at 0.'])
def readp(d, left, fine=False, typ=False, done=0, draw=False):
    sc = 'outer' if left else 'inner'; k = kind(d); sh = D(d) if not typ else f'{D(d)}, {k}'; words = 'Measure the angle. Read the left arm.' if left else 'Measure the angle.'
    if draw: q = f'Draw the other line on the protractor. Make an angle of {D(d)}.' + (' Write the type of angle.' if typ else '')
    else: q = 'Read the protractor. Find the size of the angle.' + (' Write the type of angle.' if typ else '')
    how = [f'Find 0: use the [[{sc}]] numbers', (f'Count up from 0: [[{d}]]' if not draw else f'Count up from 0. Stop at [[{d}]]'), f'Write the size: [[{D(d)}]]' if not typ else f'Write the size and the type: [[w|{sh}]]']
    return mk(q, how, (f'{D(d)}. It is {an(k)} angle.' if typ else f'The angle is {D(d)}.'), sh, [dict(k='angle', deg=d, protractor=True)] + ([T('sweep', deg=d, by=10, **{'from': 'left' if left else 'right'})] if not d % 10 else [T(deg=d, base=0, ask='name')]), (f'I start at 0 on the {"left" if left else "right"}. / I use the {sc} numbers.', f'The angle is [{sh}].'), CVM, prot(None, left, fine) if draw else prot(d, left, fine), prot(d, left, fine, cnt=d, col=True), (prot(d if not draw else None, left, fine), prot(d, left, fine, cnt=d, col=True)), words if not draw else f'Draw an angle of {D(d)}.' + (' Start at the right end.' if left else ''), done, True, did=prot(None if draw else d, left, fine, cnt=1))
def meas(d, base, typ=False, done=0):
    k = kind(d); sh = D(d) if not typ else f'{D(d)}, {k}'; left = 90 < base < 270
    return mk('Measure the angle with a protractor.' + (' Write its type.' if typ else ''), [f'Compare with 90°: it is [[{"more" if d > 90 else "less"}]]', 'Put on the protractor: start at [[0]]', f'Count up from 0: [[{"w|" * typ}{sh}]]'], (f'{D(d)}. It is {an(k)} angle.' if typ else f'The angle is {D(d)}.') + ' (2° more or less is correct.)', sh, [dict(k='angle', deg=d, protractor=True), T(deg=d, base=base % 180, ask='estimate')], ('I put the center on the dot. / I start at 0 and count up.', f'The angle is [{sh}].'), CVM, one(d, base), one(d, base, D(d), True), None, 'Measure the angle.', done, True, did=corner_on(d, base, col=False))
def drawm(d, base, typ=False, done=0):
    k = kind(d); sh = D(d) if not typ else f'{D(d)}, {k}'
    return mk(f'Draw an angle of {D(d)}. The dot is the corner of the angle.' + (' Write its type.' if typ else ''), ['Put on the protractor: center on the [[dot]]', f'Count and mark: stop at [[{d}]]', f'Draw the line: [[{"w|" * typ}{sh}]]'], f'An angle of {D(d)}.' + (f' It is {an(k)} angle.' if typ else ''), sh, [dict(k='angle', deg=d, protractor=True), T(deg=d, base=base % 180, ask='draw', why=f'{d} is {OF[k].replace("°", "")}.')], ('I put the 0 line on the line. / I count up from 0.', f'My angle is [{sh}].'), CVM, arm(base, d), one(d, base, D(d), True), None, f'Draw an angle of {D(d)}.', done, True, did=prot(None, base == 180, cnt=1) if base in (0, 180) else '')
def wrongp(d, who, done=0, ok=False, left=False):
    s = d if ok else 180 - d; yn = 'Yes' if ok else 'No'; y = '' if ok else f' {who} read the wrong numbers.'
    return mk(f'{who} says this angle is {D(s)}. Is {who} right?', [f'Look at the angle: it is [[{"less" if d < 90 else "more"}]] than 90°', f'Start at 0: count up to [[{D(d)}]]', f'Decide: is it {D(s)}? [[{yn}]]'], f'{yn}. The angle is {D(d)}.{y}', yn, [dict(k='angle', deg=d, protractor=True), T(deg=d, base=0, ask='name')], ('I start at 0 on the first line. / Then I compare.', f'[{yn}]. It is {D(d)}.'), CVM, prot(d, left), prot(d, left, cnt=d, col=True), (prot(d, left), prot(d, left, cnt=d, col=True)), 'Measure the angle.' + (' Read the left arm.' if left else ''), done, True)
def fixp(d, who, done=0):
    A = lambda c=(), l=(1,): many([(180 - d, 0, 1), (d, 0, 1)], 122, c, l, names=[who, 'My angle'])
    return mk(f'{who} wants to draw {D(d)}. This angle is not {D(d)}. Draw the right angle size next to it.'.replace('Draw the right angle size next to it.', f'Draw an angle of {D(d)} next to it.'), [f'{D(d)} is [[{"less" if d < 90 else "more"}]] than 90°', f'Start at 0. Count up to [[{d}]]', f'Draw the line: [[{D(d)}]]'], f'My angle is {D(d)}. {who} drew {D(180 - d)}: the wrong numbers.', D(d), [dict(k='angle', deg=d, protractor=True), T(deg=d, base=0, ask='draw', why=f'{d} is {OF[kind(d)].replace("°", "")}.')], (f'{d} is {"less" if d < 90 else "more"} than 90. / I start at 0.', f'My angle is [{D(d)}].'), CVM, A(), A((0, 1), ()), None, f'Draw an angle of {D(d)}.', done, True)
def chRead(name, d, left=False, typ=False):
    sc = 'outer' if left else 'inner'; return chart(name, f'0 is on the {"left" if left else "right"}', [('Find 0', f'The center is on the dot. The first line is on {{y:0}}: use the {{b:{sc}}} numbers.', prot(d, left, H=122, cnt=1)), ('Count up from 0', f'{cntw(d)}. Stop at the {{r:other line}}.', prot(d, left, H=122, cnt=d)), ('Write the size' + ' and the type' * typ, f'It is {"less" if d < 90 else "more"} than 90°' + (f': {kind(d)}. {{y:{D(d)}, {kind(d)}}} {{g:✓}}' if typ else f', so {d} is a good answer. {{y:{D(d)}}} {{g:✓}}'), prot(d, left, H=122, cnt=d, col=True))], f'There are 2 sets of numbers. Here {180 - d} is <b>wrong</b>. Start at 0.', f'“I start at 0 and count up. The angle is {d} degrees.”')
def chMeas(name, d, typ=False): return chart(name, 'this angle and a {b:protractor}', [('Compare with 90°', f'The angle is {{b:{"smaller" if d < 90 else "bigger"}}} than a square corner. It is {"less" if d < 90 else "more"} than 90°.', corner_on(d, 0, 136)), ('Put on the protractor', 'The center goes on the {r:dot}. The 0 line goes on 1 line.', prot(d, H=122, cnt=1)), ('Count up from 0', f'{cntw(d)}. The angle is {{y:{D(d)}{", " + kind(d) if typ else ""}}}. {{g:✓}}', prot(d, H=122, cnt=d, col=True))], f'{180 - d}° cannot be right. This angle is {"less" if d < 90 else "more"} than 90°.', f'“I start at 0. I count up to {d}. The angle is {d} degrees.”')
def chDraw(name, d, left=False): return chart(name, f'draw an angle of {{y:{D(d)}}}', [('Put on the protractor', 'The center goes on the {r:dot}. The 0 line goes on the line.', prot(None, left, H=122, cnt=1)), ('Count and mark', f'Start at 0. {cntw(d)}. Make a mark there.', prot(None, left, H=122, cnt=d)), ('Draw the line', f'Join the {{r:dot}} and the mark with a ruler. {{y:{D(d)}}} {{g:✓}}', prot(d, left, H=122, cnt=d, col=True))], f'Do not use the other numbers. {D(180 - d)} is {"more" if d < 90 else "less"} than 90°.', f'“Dot, 0, count up to {d}, draw.”')
def chWrong(d): return chart('Is it right?', f'Omar says this angle is {{r:{D(180 - d)}}}.', [('Look at the angle', f'It is {{b:{"smaller" if d < 90 else "bigger"}}} than a square corner. So it is {"less" if d < 90 else "more"} than 90°.', corner_on(d, 0, 136)), ('Start at 0', f'Count up from 0: {{y:{D(d)}}}.', prot(d, H=122, cnt=d, col=True)), ('Decide', f'{{r:No.}} Omar read the wrong numbers. The angle is {{y:{D(d)}}}. {{g:✓}}', boxed([f'{{r:{180 - d}° ✗}}', f'{{y:{D(d)} ✓}}'], 130, 26))], 'Always ask first: is it more or less than 90°?', f'“The angle is {d} degrees. Omar did not start at 0.”')

def nearest(d, base, O, done=0):
    k = kind(d); O = sorted(O); a = one(d, base); m = 'less' if d < 90 else 'more' if d > 90 else 'the same'
    return mk(f'What is the best estimate: {", ".join(map(D, O[:-1]))} or {D(O[-1])}?', ['Think of 90°: a square corner', f'Say more or less: it is [[{m}]]' + (' than 90°' if d != 90 else ''), f'Choose: about [[{D(d)}]]'], f'About {D(d)}. It is {"a right angle" if d == 90 else m + " than 90°"}.', D(d), [T(deg=d, base=base % 180, ask='estimate'), dict(k='angle', deg=d)], (f'I think of a square corner: 90°. / The angle is {m}{" than 90°" if d != 90 else ""}.', f'It is about [{D(d)}].'), CVE, a, corner_on(d, base), None, 'Estimate the angle.', done, True, did=corner_on(d, base, col=False))
CVE = (['Show 90° with 2 straws. This is a square corner.', 'Show half of it: 45°.', 'Is the angle more or less?'], ['Draw a square corner on the angle.', 'Think of 45°, 90°, 135° and 180°.', 'Say the nearest one. Go a little up or down.'])
def lines4(d, base, H=150, show=True):
    """the angle with the lines at 45, 90, 135"""
    def f(R):
        v, b, o = (0, 0), Box(), ''
        for q in (0, 45, 90, 135, 180): p = pt(v, R, base + q); b.add(p); o += ln(v, p, GR, 1.6, '5 5') if q not in (0,) else ''; r = pt(v, R + 13, base + q); b.text(r, D(q), 12); o += put(r, D(q), 12, GR)
        return wedge(v, R * .55, base, base + d, *CS[0]) + o + ln(v, pt(v, R, base)) + ln(v, pt(v, R * .97, base + d), RE, 3) + dotv(v), b
    return svg(H, fit(f, 220, H))
def near(d): z = min((0, 45, 90, 135, 180), key=lambda q: abs(q - d)); return z
def est(d, base, done=0):
    z = near(d); lo = max(0, d - 10); w = 'a little more than' if d > z else 'a little less than' if d < z else 'the same as'
    return mk('Estimate the size of the angle. Do not use a protractor.', [f'Think of 90°: it is [[{"less" if d < 90 else "more"}]] than 90°', f'Think of the middle: it is near [[{D(z)}]]', f'Go a little up or down: about [[{D(d)}]]'], f'About {D(d)}. {D(d - 10)} to {D(d + 10)} is a good estimate.', D(d), [T('sweep', deg=d, by=45), T(deg=d, base=0, ask='estimate')], (f'I think of 45, 90, 135 and 180. / It is {w} {z}.', f'It is about [{D(d)}].'), CVE, one(d, base), lines4(d, base), None, 'Estimate the angle.', done, True, did=corner_on(d, base, col=False))
def drawest(d, base, done=0):
    z = near(d); w = 'a little more than' if d > z else 'a little less than' if d < z else 'the same as'
    return mk(f'Do not use a protractor. Draw an angle of about {D(d)}.', [f'{D(d)} is {w} [[{D(z)}]]', f'Think of {D(z)}. Draw the line [[{"past" if d > z else "before" if d < z else "on"}]] it', f'My angle is about [[{D(d)}]]'], f'An angle of about {D(d)}. {D(d - 10)} to {D(d + 10)} is good.', D(d), [T(deg=d, base=base % 180, ask='draw', why=f'{D(d)} is {w} {D(z)}.'), T('sweep', deg=d, by=45)], (f'{d} is {w} {z}. / I draw the line near {z}.', f'My angle is about [{D(d)}].'), CVE, arm(base, d), lines4(d, base), None, 'Estimate the angle.', done, True)
def estclaim(d, s, who, ok, done=0, base=0):
    k = kind(d); yn = 'Yes' if ok else 'No'; m = 'less' if d < 90 else 'more'
    return fin(mk(f'{who} says this angle is about {D(s)}. Is {who} right?', [f'Think of 90°: it is [[{m}]] than 90°', f'Estimate it: about [[{D(d)}]]', f'Decide: is it about {D(s)}? [[{yn}]]'], f'{yn}. The angle is {m} than 90°. It is about {D(d)}.', yn, [T(deg=d, base=base % 180, ask='estimate'), T('sweep', deg=d, by=45)], ('I think of a square corner. / Then I compare.', f'[{yn}]. It is about {D(d)}.'), CVE, one(d, base), lines4(d, base), None, 'Estimate the angle.', done, True, did=corner_on(d, base, col=False)), f'Is {who} right? {yn}.')
def fixest(d, s, who, done=0):
    A = lambda c=(), l=(1,): many([(s, 0, 1), (d, 0, 1)], 122, c, l, names=[who, 'My angle']); m = 'less' if d < 90 else 'more'
    return mk(f'{who} wants an angle of about {D(d)}. This angle is not {D(d)}. Draw a better one next to it.', [f'{D(d)} is [[{m}]] than 90°', f'{who}’s angle is [[{"more" if d < 90 else "less"}]] than 90°', f'Draw about [[{D(d)}]]'], f'My angle is about {D(d)}. It must be {m} than 90°.', D(d), [T(deg=d, base=0, ask='draw', why=f'{d} is {OF[kind(d)].replace("°", "")}.'), T('sweep', deg=d, by=45)], (f'{d} is {m} than 90. / I draw the line {"before" if d < 90 else "past"} the corner.', f'My angle is about [{D(d)}].'), CVE, A(), A((0, 1), ()), None, 'Estimate the angle.', done, True)

def reflex(d, base, draw=False, done=0):
    x = 360 - d; pic = lambda c=False, a=False: fan([d, x], [D(d), D(x) if a else 'a'], base, 150, [CS[0], WY] if c else None, full=True); q = f'Draw an angle of {D(d)}. Mark the reflex angle\u00a0a on the other side. Find\u00a0a.' if draw else 'Find the reflex angle a.'
    return mk(q, ['Go all the way around: [[360°]]', f'Mark the known: [[{D(d)}]]', f'Take it away: a = 360 − {d} = [[{D(x)}]]'], f'a = {D(x)}', D(x), [dict(k='angle', deg=360), bar(360, [d, '?']), col('−', 360, d)], ('The 2 angles go all the way around. / I take the small angle away from 360.', f'The reflex angle is [{D(x)}].'), (['Open a paper fan a little.', 'Look at the outside of the fan.', 'Inside and outside make 360°.'], ['Color the small angle.', 'Draw an arc around the outside.', f'360 − {d}.']), arm(base, d) if draw else pic(), pic(True, True), None, f'Angles around a point: {D(d)} and a. Find angle a.', done, True, did='' if draw else fan([d, x], [D(d), 'a'], base, 150, None, full=True, whole='360°'))

# ------------------------------------------------------------------ lines and angles with a ruler
def lined(d, a, b=None, right=False, H=150, col=False, light=False):
    """a line a cm long; an angle of d at its left or right end; a new line b cm long"""
    def f(R):
        k = R / max(a, b or a); v, w = ((0, 0), (a * k, 0)); B = Box(); c = w if right else v; e = pt(c, (b or a) * k, 180 - d if right else d); B.add(v, w); o = ln(v, w) + dotv(v, 3) + dotv(w, 3); q = (a * k / 2, 14); B.text(q, f'{a} cm', 14); o += put(q, f'{a} cm', 14)
        if light: B.add((0, -H * .6)); return o, B
        B.add(e); s = (180 - d, 180) if right else (0, d); r = min(24, R * .3); dd = lab_at(c, *s, D(d), 14, R)[1]; m = math.radians(sum(s) / 2); p = pt(c, max(dd, r + 4 + max(tw(D(d), 14) / 2 * abs(math.cos(m)), 7 * abs(math.sin(m)))), sum(s) / 2); B.text(p, D(d), 14)
        o = wedge(c, r, *s, *(CS[0] if col else ('none', '#111'))) + o + ln(c, e, RE if col else '#111') + put(p, D(d), 14, BL if col else '#111')
        if b: u = ((c[0] + e[0]) / 2, (c[1] + e[1]) / 2); g = 180 - d if right else d; z = pt(u, 9 + tw(f'{b} cm', 14) / 2 * abs(math.sin(math.radians(g))) , g + (-90 if right else 90)); B.text(z, f'{b} cm', 14); o += put(z, f'{b} cm', 14, RE if col else '#111')
        return o, B
    return svg(H, fit(f, 220, H))
def ruled(d, a, b=None, right=False, done=0, given=False):
    e = 'right' if right else 'left'; q = (f'This line is {a} cm long. ' if False else f'Draw a line {a} cm long. ') + f'Draw an angle of {D(d)} at the {e} end.' + (f' Make the new line {b} cm long.' if b else '')
    how = [f'Draw the line: [[{a} cm]]', f'Mark the angle: count up to [[{D(d)}]]'] + ([f'Measure the new line: [[{b} cm]]'] if b else [f'Draw the new line: the angle is [[{D(d)}]]']); sh = D(d) if not b else f'{b} cm'
    w = f'Draw a line {a} cm long. At the {e} end, draw a {D(d)} angle.' + (f' Make the new line {b} cm long.' if b else '')
    return mk(q, how, f'{a} cm, then {D(d)}' + (f', then {b} cm.' if b else f' at the {e} end.'), sh, [dict(k='angle', deg=d, protractor=True), T(deg=d, base=0, ask='draw', why=f'{d} is {OF[kind(d)].replace("°", "")}.')], (f'I draw {a} cm with a ruler. / I put the protractor on the {e} end.', (f'The angle is {D(d)}. / The new line is [{sh}].' if b else f'The angle is [{sh}].')), (['Use a ruler. Start at 0.', 'Mark the 2 ends of the line.', 'Use the protractor at 1 end.'], [f'Draw the line: {a} cm.', f'Circle the {e} end.', f'Mark {D(d)}. Draw the new line.']), '', lined(d, a, b, right, col=True, H=100), (lined(d, a, None, right, light=True), lined(d, a, b, right, col=True)), w, done, False, did=lined(d, a, None, right, light=True))
def ruledok(who, d, a, b, bad='', done=0):
    """what must be drawn, and a drawing with its sizes: is it right?"""
    yn = 'No' if bad else 'Yes'; right = bad == 'end'; b2 = b + 2 if bad == 'len' else b; pic = lambda c=False: lined(d, a, b2, right, col=c); y = {'': 'Every size is the same.', 'end': 'The angle is at the wrong end.', 'len': f'The new line must be {b} cm.'}[bad]
    q = f'{who} must draw a line of {a} cm, an angle of {D(d)} at the left end and a new line of {b} cm. Is this drawing right?'
    return mk(q, [f'Check the line: {a} cm', f'Check the angle: {D(d)} at the [[left]] end', f'Check the new line: [[{b} cm]]', f'So the answer is [[{yn}]]'], f'{yn}. {y}', yn, [dict(k='angle', deg=d, protractor=True), T(deg=d, base=0, ask='name')], ('I check the 2 lengths. / I check the angle and its end.', f'[{yn}]. {y}'), (['Read the 3 sizes.', 'Touch each one in the drawing.', 'Is each one the same?'], ['Circle the left end.', 'Check off each size.', 'Look for a size that is wrong.']), pic(), pic(True), None, f'Draw an angle of {D(d)}.', done, True)
def endm(d, right, done=0):
    e = 'right' if right else 'left'; pic = lambda c=False: lined(d, 6, None, right, col=c) if c else re.sub(r'<text[^>]*>(?:(?!</text>).)*°</text>', '', lined(d, 6, None, right))
    return mk(f'Measure the angle at the {e} end of the line.', [f'Put the center on the [[{e}]] end', f'0 is on the [[{"outer" if right else "inner"}]] numbers', f'Count up from 0: [[{D(d)}]]'], f'The angle is {D(d)}. (2° more or less is correct.)', D(d), [dict(k='angle', deg=d, protractor=True), T(deg=d, base=180 - d if right else 0, ask='estimate')], (f'I put the protractor on the {e} end. / I start at 0.', f'The angle is [{D(d)}].'), CVM, pic(), pic(True), None, 'Measure the angle.' + (' Read the left arm.' if right else ''), done, True)
def checkd(d, s, who, base, done=0):
    """is this drawn angle the size it must be? measure it"""
    ok = d == s; yn = 'Yes' if ok else 'No'
    return mk(f'{who} must draw an angle of {D(s)}. Measure this angle. Is it right?', ['Put the center on the [[dot]]', f'Start at 0. Count up: [[{D(d)}]]', f'So the answer is [[{yn}]]'], f'{yn}. This angle is {D(d)}.' + ('' if ok else f' It must be {D(s)}.'), yn, [dict(k='angle', deg=d, protractor=True), T(deg=d, base=base % 180, ask='estimate')], ('I measure it with a protractor. / Then I compare.', f'[{yn}]. It is {D(d)}.'), CVM, one(d, base), one(d, base, D(d), True), None, 'Measure the angle.', done, True)

# ------------------------------------------------------------------ clocks and quarter turns (Grade 2)
def clockp(h, draw=False, done=0):
    d = min(h * 30, 360 - h * 30); k = kind(d); t = h * 60
    q = f'Draw the hands. The time is {h} o’clock. Is the angle between the hands acute or obtuse?' if draw else 'Is the angle between the hands acute or obtuse?'
    return mk(q, ['Know 3 o’clock: a [[right angle]]', f'Compare: the hands open [[{"less" if d < 90 else "more"}]]', f'Name it: [[{k}]]'], f'It is {k}. It opens {"less" if d < 90 else "more"} than a right angle.', k, [T(deg=d, clock=True, ask='name', base=90 if h > 6 else 90 - d), T(deg=d, base=0, ask='name')], (f'The hands are 2 lines. / I compare with 3 o’clock.', f'The angle is [{k}].'), (['Set a clock to 3 o’clock: a right angle.', f'Now set it to {h} o’clock.', 'Is it more or less?'], ['Draw the 2 hands.', 'Draw a square corner.', 'Compare.']), svg(150, clock(None if draw else t)).replace('viewBox="0 0 220 150"', 'viewBox="-35 0 220 150"'), svg(150, clock(t, col=True)).replace('viewBox="0 0 220 150"', 'viewBox="-35 0 220 150"'), None, 'Is it acute, right or obtuse?', done, True)
def cl(t, H=140, **k): return svg(H, clock(t, 110, H / 2, H / 2 - 4, **k))
def chClock(): return chart('Clock hands', 'the {b:hands} are the 2 lines of the angle', [('Know 3 o’clock', 'At 3 o’clock the hands make a {g:right angle}.', cl(180, col=True)), ('Compare', 'At 1 o’clock the hands open {b:less}. At 5 o’clock they open {o:more}.', svg(140, clock(60, 56, 58, 50, col=True) + clock(300, 164, 58, 50, col=True) + tx(56, 130, 'less', 17, BL) + tx(164, 130, 'more', 17, OR))), ('Name it', 'Less is {b:acute}. More is {o:obtuse}. {g:✓}', boxed(['less: {b:acute}', 'more: {o:obtuse}'], 140, 24))], 'Look at the smaller side between the hands, not the long way around.', '“It opens less than at 3 o’clock. The angle is acute.”')
TN = {1: 'a quarter turn', 2: 'a half turn', 3: 'a three-quarter turn', 4: 'a full turn'}
def dial(q=0, start=0, col=False, H=150, end=True, lab=True):
    """an arrow that turns clockwise q quarters from start (0 up, 1 right ...)"""
    cx, cy, R = 110, H / 2, min(58, H / 2 - 14); o = ''; a0 = 90 - 90 * start; v = (cx, cy)
    if col:
        for i in range(q): a = a0 - 90 * (i + 1); o += wedge(v, R * .72, a, a + 90, CS[i][0], CS[i][1]) + corner(v, a, 13, CS[i][1]) + put(pt(v, R * .48, a + 45), str(i + 1), 14, CS[i][1])
    else: o += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#999" stroke-width="1.2" stroke-dasharray="4 4"/>'
    o += arrw(v, pt(v, R, a0), '#777' if col or end and q else '#111', 3.4)
    if q and end and q != 4: o += arrw(v, pt(v, R, a0 - 90 * q), BL if col else '#111', 4)
    return svg(H, o + dotv(v, 4))
def arrw(p, q, c, w=3):
    a = math.atan2(q[1] - p[1], q[0] - p[0]); g = lambda t, r: (q[0] - r * math.cos(a + t), q[1] - r * math.sin(a + t)); e = g(0, 8); return ln(p, e, c, w) + f'<path d="M{q[0]:.1f} {q[1]:.1f}L{g(.5, 13)[0]:.1f} {g(.5, 13)[1]:.1f}L{g(-.5, 13)[0]:.1f} {g(-.5, 13)[1]:.1f}Z" fill="{c}"/>'
def curl(v, r, a0, q, c='#111', w=2.2, cw=True):
    """a curved arrow around v: q quarters from the angle a0 (degrees, up = 90)"""
    s = -1 if cw else 1; n = 90 * q - 14; a1 = a0 + s * n; p, e = pt(v, r, a0), pt(v, r, a1); t = pt(v, r, a1 + s * 13); big = 1 if n > 180 else 0; n1, n2 = pt(v, r - 5.5, a1), pt(v, r + 5.5, a1)
    return f'<path d="M{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 {big} {1 if cw else 0} {e[0]:.1f} {e[1]:.1f}" fill="none" stroke="{c}" stroke-width="{w}"/><path d="M{t[0]:.1f} {t[1]:.1f}L{n1[0]:.1f} {n1[1]:.1f}L{n2[0]:.1f} {n2[1]:.1f}Z" fill="{c}"/>'
def turned(q, start, H=150):
    """the question's picture: where the arrow starts, and its turn"""
    v = (110, H / 2); a0 = 90 - 90 * start; return svg(H, arrw(v, pt(v, 44, a0), '#111', 4) + dotv(v, 4) + curl(v, 60, a0, q))
WAY = ['up', 'right', 'down', 'left']
def turnra(q, start=0, done=0, draw=False, words=None):
    e = WAY[(start + q) % 4]; wn = words or f'The arrow makes {TN[q]}.'; tool2 = T('facts', list=['quarter', 'half'], words=f'Each quarter turn is 1 right angle. The answer is *{q}*.', v=str(q), lb='Right angles')
    if draw: return mk(f'The arrow points {WAY[start]}. It turns {pl(q, "right angle")} clockwise. Draw the arrow after the turn.', [f'1 right angle is [[1]] quarter turn', f'Turn {q}: count the corners', f'Now the arrow points [[{e}]]'], f'The arrow points {e}.', e, [dict(k='turns', start=WAY[start], turn={1: 'quarter', 2: 'half', 3: 'three-quarter', 4: 'full'}[q], dir='clockwise')], (f'{pl(q, "right angle")} is {TN[q]}. / I turn the way clock hands go.', f'The arrow points [{e}].'), (['Hold a pencil. Point it ' + WAY[start] + '.', f'Turn it {q} time{"s" if q > 1 else ""}, a quarter each time.', 'Look where it points.'], ['Draw a cross.', 'Go around the way clock hands go.', f'Count {pl(q, "corner")}.']), dial(0, start), dial(q, start, True), None, f'The arrow points {WAY[start]}. It makes {TN[q]} clockwise. Which way does the arrow point now? Circle where it faces.', done, True)
    return mk(f'{wn} Find the number of right angles.', ['Know a quarter turn: [[1]] right angle', f'Count the quarters: [[{q}]]', f'Write the number: [[{q}]] right angle{"" if q == 1 else "s"}'], pl(q, 'right angle') + '.', str(q), [dict(k='turns', start=WAY[start], turn={1: 'quarter', 2: 'half', 3: 'three-quarter', 4: 'full'}[q], dir='clockwise'), tool2][q == 1:], ('Each quarter turn is 1 right angle. / I count the quarter turns.', f'It turns [{q}] right angle{"" if q == 1 else "s"}.'), (['Stand up. Turn a quarter: 1 right angle.', 'Go on. Count each quarter.', 'Stop at the end of the turn.'], ['Draw a cross.', 'Number the corners 1, 2, 3, 4.', 'Color the corners of the turn.']), turned(q, start), dial(q, start, True), None, (f'{q} quarter turns make {TN[q]}.' if q > 1 else 'A quarter turn is 1 right angle. Right angles did the arrow turn?'), done, True)
def twoturn(q1, q2, who, done=0):
    q = q1 + q2; return mk(f'{who} makes {TN[q1]}. Then {who} makes {TN[q2]}. Find the number of right angles in all.', [f'{cap(TN[q1])}: [[{q1}]]', f'{cap(TN[q2])}: [[{q2}]]', f'Add: {q1} + {q2} = [[{q}]]'], pl(q, 'right angle') + '.', str(q), [dict(k='turns', start='up', turn='quarter', dir='clockwise'), T('facts', list=['quarter', 'half'], words=f'Each quarter turn is 1 right angle. {q1} + {q2} = *{q}*.', v=str(q), lb='Right angles')], ('Each quarter turn is 1 right angle. / I add the 2 turns.', f'{q1} + {q2} = [{q}].'), (['Stand up. Make the first turn.', 'Make the second turn.', 'Count every quarter.'], ['Draw a cross.', 'Color the first turn. Color the second turn.', 'Count the corners.']), dial(0, 0), dial(q, 0, True), None, f'{q} quarter turns make {TN[q]}.' if q < 5 else '', done, True)

# ------------------------------------------------------------------ the lessons
def picker(r, D0, B=(0, 0, 0, 20, 40, -20, 90, 180)):
    seen = set()
    def go(k=None, test=lambda d: True, base=None):
        for _ in range(5000):
            d = r.choice(D0); b = r.choice(B) % 360 if base is None else base
            if (k and kind(d) != k) or not test(d) or (d, b) in seen or any(x[0] == d for x in seen) and d != 90: continue
            seen.add((d, b)); return d, b
        raise AssertionError((k, sorted(seen)))
    return go
def shuf(r, L): L = list(L); r.shuffle(L); return L
def g2cmp(slug, r):
    p = picker(r, list(range(25, 76, 5)) + list(range(110, 161, 5))); K = shuf(r, ['acute', 'obtuse'] * 2); t1 = ty('Acute or obtuse?', chName(K2), [name(*p('acute'), K2, 1), name(*p('obtuse'), K2)], [name(*p('obtuse'), K2), name(*p('acute'), K2), drawk('acute', 0), drawk('obtuse', 180, 235 - 110)])
    c = lambda a, b, w, n=0: cmp2((a, r.choice([0, 20, 40])), (b, r.choice([0, 0, 30])), w, n)
    t2 = ty('Which angle is greater?', chCmp('Compare 2 angles'), [c(30, 80, 'greater', 1), c(120, 60, 'greater')], [c(70, 130, 'greater'), c(65, 35, 'smaller'), drawcmp(60, 0, 'greater', 110), drawcmp(120, 0, 'smaller', 70)])
    H = [1, 2, 4, 5, 7, 8, 10, 11]; A, O = shuf(r, [2, 10, 11]), shuf(r, [4, 7, 8]); t3 = ty('Clock hands', chClock(), [clockp(A[0], done=1), clockp(O[0])], [clockp(O[1]), clockp(A[1]), clockp(A[2], True), clockp(O[2], True)])
    return [t1, t2, t3], [name(*p('obtuse'), K2), c(100, 50, 'smaller')]
def isr(d, b, done=0):
    k = kind(d); yn = 'Yes' if d == 90 else 'No'; w = {'acute': 'smaller than', 'right': 'the same as', 'obtuse': 'bigger than'}[k]; T1 = [T(deg=d, base=b, ask='right', words=f'The turn is {w} a quarter turn. *{yn}*.'), dict(k='angle', deg=d)]
    return mk('Is this a right angle?', ['Take a paper corner: it is a [[right angle]]', f'Put it on the angle: it is [[{w}]] the corner', f'Decide: a right angle? [[{yn}]]'], f'{yn}. It is {w} a square corner.', yn, T1, ('I put a paper corner on the angle. / I look at the second line.', f'[{yn}]. It is {w} a right angle.'), CVN, fan([d], ['.'], b, 150), corner_on(d, b), None, 'Is it acute, right or obtuse?', done, True)


def g2right(slug, r):
    t1 = ty('Is it a right angle?', chart('Is it a right angle?', 'check with a {g:paper corner}', [('Take a paper corner', 'The corner of a paper is a {g:square corner}. It is a right angle.', corner_on(90, 0, 140)), ('Put it on the angle', '1 side of the paper goes on 1 line. Look at the {b:other line}.', corner_on(60, 0, 140)), ('Decide', 'It fits here, so it is a {g:right angle}. A turned one is right, too.', corner_on(90, 30, 140))], 'A right angle can be turned. It is still a right angle.', '“The square corner fits. It is a right angle.”'),
              [isr(90, 0, 1), isr(65, 0)], [isr(90, 45), isr(110, 20), drawk('right', 0), drawk('right', 150)])
    S = SHAPES; t2 = ty('Right angles in shapes', chShape(S['trap2'], 'Right angles in shapes', 'how many {g:right angles}?', False), [rights(S['rect'], 1), rights(S['rt'])], [rights(S['para']), rights(S['cut']), drawrights(2, S['house']), drawrights(1, S['one'])])
    t3 = ty('Right angles in turns', chart('Right angles in turns', 'a {b:quarter turn} is 1 right angle', [('Know a quarter turn', 'The arrow makes {b:a quarter turn}. It is {b:1} right angle.', dial(1, 0, True, 140)), ('Count the quarters', '{b:1}, {o:2}. A half turn is 2 quarters.', dial(2, 0, True, 140)), ('Write the number', 'A half turn is {o:2} right angles. A full turn is {y:4}. {g:✓}', dial(4, 0, True, 140))], 'A half turn is not 1 right angle. It is 2.', '“1 quarter, 2 quarters, 3 quarters, 4. A full turn is 4 right angles.”'),
              [turnra(2, 0, 1), turnra(3, 1)], [turnra(4, 1), twoturn(1, 2, 'Saad'), turnra(1, 2, draw=True), turnra(3, 0, draw=True)])
    return [t1, t2, t3], [isr(120, 0), rights(S['home'])]
def which(k, A, done=0):
    ls = ['ABCD'[i] for i, a in enumerate(A) if kind(a[0]) == k]; res = ' and '.join(ls); it = [dict(l='ABCD'[i], deg=a[0], base=a[1]) for i, a in enumerate(A)]; A3 = [(*a, 1) for a in A]
    return mk(f'Which angle{"s are" if len(ls) > 1 else " is"} {k}?', ['Know the word: ' + {'acute': 'acute is [[smaller]] than the corner', 'right': 'the corner [[fits]] a right angle', 'obtuse': 'obtuse is [[bigger]] than the corner'}[k], 'Check each angle: use a paper corner', f'Write the letter{"s" * (len(ls) > 1)}: [[{res}]]'], res, res, [T('angles', items=it, want=k), T('angles', items=it, want='label')], (f'I check each angle. / {cap(k)} is {OK[k]}.', f'[{res}] {"are" if len(ls) > 1 else "is"} {k}.'), CVN, many(A3, 126), many(A3, 126, [i for i, a in enumerate(A) if kind(a[0]) == k]), None, f'Circle the {k} angles.', done, True)
def pair(k, d1, d2, done=0):
    A = [(d1, 0, 1), (d2, 0, 1)]; return mk(f'Draw 2 different {k} angles.', [f'{cap(an(k))} angle is [[{ {"acute": "smaller", "obtuse": "bigger"}[k] }]] than a right angle', 'Draw 1 angle. Then open the next one a little more', f'Check: both angles are [[{k}]]'], f'Example: {D(d1)} and {D(d2)}. Both are {k}.', k, [T('angles', items=[dict(l='A', deg=d1), dict(l='B', deg=d2)], want='label'), T(deg=d1, base=0, ask='draw', why=f'{d1} is {OF[k].replace("°", "")}.')], ('I think of a square corner. / Both angles are ' + {'acute': 'inside', 'obtuse': 'past'}[k] + ' the corner.', f'My angles are [{k}].'), CVN, many(A, 126, light=(0, 1)), many(A, 100, (0, 1)), None, f'An angle measures {D(d1)}. Is it acute, right or obtuse?', done, True)


def g3ident(slug, r):
    p = picker(r, list(range(25, 76, 5)) + [90] * 3 + list(range(110, 161, 5))); K = shuf(r, ['right', 'obtuse'])
    t1 = ty('Name the angle', chName(K3), [name(*p('acute'), K3, 1), name(*p('obtuse'), K3)], [name(*p('right', base=30), K3), name(*p('acute'), K3), drawk('right', 180, 90), drawk('obtuse', 0)])
    t2 = ty('Find the angle', chart('Find the angle', 'which one is {o:obtuse}?', [('Know the word', '{o:Obtuse} is bigger than a square corner.', corner_on(130, 0, 140)), ('Check each angle', 'Put a paper corner on A, B and C.', many([(50, 0, 1), (90, 0, 1), (130, 0, 1)], 112)), ('Write the letter', 'A is acute. B is right. {y:C is obtuse.} {g:✓}', many([(50, 0, 1), (90, 0, 1), (130, 0, 1)], 112, (2,)))], 'Check <b>every</b> angle. There can be more than 1.', '“C is bigger than a square corner. C is obtuse.”'),
              [which('obtuse', [(40, 0), (120, 0), (90, 20)], 1), which('right', [(110, 0), (70, 20), (90, 30)])], [which('acute', [(130, 0), (55, 0), (90, 0)]), which('obtuse', [(145, 0), (30, 20), (105, 0)]), pair('acute', 35, 65), pair('obtuse', 110, 140)])
    S = SHAPES; t3 = ty('Angles in shapes', chShape(S['trap2'], 'Angles in shapes', 'how many of {g:each kind}?', True), [countk(S['rt'], 1), countk(S['house'])], [countk(S['para']), countk(S['cut']), drawk2(S['tri'], 'acute', '3 acute angles'), drawk2(S['trap'], 'obtuse', '4 sides and exactly 2 obtuse angles')])
    return [t1, t2, t3], [name(*p('right', base=60), K3), countk(S['one'])]
def g3order(slug, r):
    b = lambda: r.choice([0, 0, 20, 40]); c = lambda x, y, w, n=0: cmp2((x, b()), (y, b()), w, n)
    t1 = ty('Greater or smaller?', chCmp('Greater or smaller?'), [c(35, 100, 'greater', 1), c(80, 50, 'smaller')], [c(120, 150, 'greater'), c(75, 60, 'smaller'), drawcmp(45, 0, 'greater', 75, ' It must be less than a right angle.'), drawcmp(130, 0, 'smaller', 105, ' It must be more than a right angle.')])
    o = lambda A, up, n=0: order([(x, r.choice([0, 0, 25])) for x in A], up, n)
    t2 = ty('Put 3 angles in order', chOrder('Put 3 angles in order'), [o([90, 40, 130], True, 1), o([70, 150, 35], True)], [o([140, 60, 100], True), o([55, 125, 85], False), draw3(['obtuse', 'acute', 'right'], True, [(130, 0), (45, 0), (90, 0)]), draw3(['right', 'obtuse', 'acute'], False, [(90, 0), (125, 0), (50, 0)])])
    W = shuf(r, WHO); t3 = ty('Long lines and short lines', chCmp('Long lines and short lines', True), [longer((45, 0), (90, 0), W[0], False, 1), longer((110, 0), (60, 0), W[1], True)], [longer((50, 20), (75, 0), W[2], False), longer((140, 0), (115, 0), W[3], True), drawlen(70, 0, 'smaller', 40), drawlen(60, 0, 'greater', 100)])
    return [t1, t2, t3], [o([115, 30, 75], True), longer((95, 0), (120, 0), W[4], False)]
def g4class(slug, r):
    p = picker(r, list(range(25, 81, 5)) + [90] * 3 + list(range(100, 166, 5)) + list(range(200, 321, 10)))
    t1 = ty('Name the angle', chName(K4), [name(*p('obtuse'), K4, 1), name(*p('reflex'), K4)], [name(*p('acute'), K4), name(*p('reflex'), K4), drawk('obtuse', 0), drawk('reflex', 0)])
    n = lambda k, lo, hi: name(r.choice([x for x in range(lo, hi) if x % 10]), 0, K4, words=True)
    N = [name(r.randrange(131, 176), 0, K4, 1, True), name(r.randrange(181, 262), 0, K4, 0, True), name(r.randrange(84, 90), 0, K4, 0, True), name(r.randrange(91, 97), 0, K4, 0, True)]
    t2 = ty('Name it from its size', chWords(), N[:2], N[2:] + [name(r.choice([35, 40, 55, 65]), 0, K4, 0, True, True), name(r.choice([110, 115, 145, 150]), 0, K4, 0, True, True)])
    S = SHAPES; t3 = ty('Angles in shapes', chShape(S['trap2'], 'Angles in shapes', 'how many of {g:each kind}?', True), [countk(S['rt'], 1), countk(S['home'])], [countk(S['obt']), countk(S['arrow']), drawk2(S['trap'], 'acute', '4 sides and exactly 2 acute angles'), drawk2(S['house'], 'obtuse', 'at least 3 obtuse angles')])
    return [t1, t2, t3], [name(*p('obtuse'), K4), name(r.randrange(262, 330), 0, K4, 0, True)]
def g4est(slug, r):
    W = shuf(r, WHO); b = lambda: r.choice([0, 0, 15, 30, 180])
    t1 = ty('Choose the best estimate', chart('Choose the best estimate', '40°, 90° or 140°?', [('Think of 90°', 'Put a {g:square corner} on the angle in your mind. It is {g:90°}.', corner_on(140, 0, 140)), ('Say more or less', 'The angle is {b:bigger} than the corner. It is {b:more than 90°}.', boxed(['{b:more than} 90°'], 140, 24)), ('Choose', '40° is too small. 90° is too small. {y:About 140°} {g:✓}', boxed(['{r:40° ✗}', '{r:90° ✗}', '{y:140° ✓}'], 140, 23))], 'An estimate is a good guess. It is not the exact size.', '“It is more than 90 degrees. It is about 140 degrees.”'),
              [nearest(40, b(), [40, 90, 140], 1), nearest(120, b(), [60, 120, 180])], [nearest(80, b(), [30, 80, 130]), nearest(160, b(), [50, 110, 160]), drawest(90, 0), drawest(170, 0)])
    t2 = ty('Estimate the angle', chart('Estimate the angle', 'about how many degrees?', [('Think of 90°', 'The angle is {b:less than 90°}.', corner_on(60, 0, 140)), ('Think of the middle', '{g:45°} is half of a right angle. {g:135°} is halfway from 90° to 180°.', lines4(60, 0, 140)), ('Go a little up or down', 'It is a little {b:more than 45°}. {y:About 60°} {g:✓}', boxed(['{g:45°} and a little more', '{y:about 60°}'], 140, 20))], 'Estimate first, with no protractor. 10° more or less is fine.', '“It is a little more than 45. My estimate is 60 degrees.”'),
              [est(50, 0, 1), est(100, 0)], [est(130, b()), est(30, b()), drawest(120, 0), drawest(45, 180)])
    t3 = ty('Is it right?', chart('Is it right?', 'Omar says this angle is about {r:60°}.', [('Think of 90°', 'The angle is {b:bigger} than a square corner. It is {b:more than 90°}.', corner_on(120, 0, 140)), ('Estimate it', 'It is a little less than {g:135°}. It is about {y:120°}.', lines4(120, 0, 140)), ('Decide', '{r:No.} 60° is less than 90°. The angle is about {y:120°}. {g:✓}', boxed(['{r:60° ✗}', '{y:120° ✓}'], 140, 26))], 'Ask first: is it more or less than 90°?', '“It is more than 90. 60 is not a good estimate.”'),
              [estclaim(150, 30, W[0], False, 1), estclaim(70, 70, W[1], True)], [estclaim(40, 140, W[2], False, base=20), estclaim(110, 110, W[3], True), fixest(65, 115, W[4]), fixest(135, 45, W[5])])
    return [t1, t2, t3], [est(75, 0), drawest(140, 0)]
def g4meas(slug, r):
    W = shuf(r, WHO); p = picker(r, [x for x in range(25, 156, 5) if abs(x - 90) > 8], (0, 0, 15, 30, 180, 195)); q = picker(r, [x for x in range(30, 156, 10) if x != 90]); lo, hi = (lambda d: d < 90), (lambda d: d > 90)
    t1 = ty('Read the protractor', chRead('Read the protractor', 65), [readp(q('acute')[0], False, done=1), readp(p('obtuse')[0], False)], [readp(p('acute')[0], True), readp(p('obtuse')[0], True), readp(q('acute')[0], False, draw=True), readp(p('obtuse')[0], False, draw=True)])
    t2 = ty('Measure the angle', chMeas('Measure the angle', 50), [meas(*p('acute'), done=1), meas(*p('obtuse'))], [meas(*p('acute')), meas(*p('obtuse')), drawm(p('acute')[0], 0), drawm(p('obtuse')[0], 0)])
    t3 = ty('Is it right?', chWrong(40), [wrongp(55, W[0], 1), wrongp(125, W[1], ok=True)], [wrongp(145, W[2]), wrongp(75, W[3], left=True), fixp(40, W[4]), fixp(110, W[5])])
    return [t1, t2, t3], [meas(*p('acute')), drawm(p('obtuse')[0], 180)]
def g5meas(slug, r):
    p = picker(r, [x for x in range(26, 156) if abs(x - 90) > 8 and x % 10 not in (1, 9)], (0,)); q = picker(r, [x for x in range(25, 156, 5) if abs(x - 90) > 8], (0, 15, 30, 180, 200)); f = picker(r, range(35, 150, 5), (0, 20, 45, 100, 180))
    P = lambda k, l, **z: readp(p(k)[0], l, True, True, **z)
    t1 = ty('Read and name', chRead('Read and name', 125, typ=True), [P('acute', False, done=1), P('obtuse', False)], [P('acute', True), P('obtuse', True), P('acute', False, draw=True), P('obtuse', True, draw=True)])
    t2 = ty('Measure and name', chMeas('Measure and name', 65, True), [meas(*q('obtuse'), True, 1), meas(*q('acute'), True)], [meas(*q('acute'), True), meas(*q('obtuse'), True), drawm(q('acute')[0], 0, True), drawm(q('obtuse')[0], 180, True)])
    fx = f(test=lambda d: d == 70); X = [f(test=lambda d: d != 90) for _ in range(6)]
    t3 = ty('Find the reflex angle', chart('Find the reflex angle', '{b:70°} inside. Find {y:a} outside.', [('Go all the way around', 'The 2 angles go around the dot: {r:360°}.', fan([70, 290], None, 0, 140, [('#FBE1DE', '#FBE1DE')] * 2, whole='360°', full=True)), ('Mark the known', 'The small angle is {b:70°}. {y:a} is the reflex angle.', fan([70, 290], ['70°', 'a'], 0, 140, [CS[0], WY], full=True)), ('Take it away', '360 − 70 = 290. {y:a = 290°} {g:✓}', fan([70, 290], ['70°', '290°'], 0, 140, [CS[0], WY], full=True))], 'A reflex angle is more than 180°. Check your answer.', '“360 take away 70 is 290. The reflex angle is 290 degrees.”'),
              [reflex(*X[0], done=1), reflex(*X[1])], [reflex(*X[2]), reflex(*X[3]), reflex(X[4][0], 0, True), reflex(X[5][0], 0, True)])
    return [t1, t2, t3], [meas(*q('acute'), True), reflex(*f(test=lambda d: d != 90))]
def g4lines(slug, r):
    W = shuf(r, WHO); A = shuf(r, [30, 35, 40, 50, 55, 60, 65, 70, 75, 80]); O = shuf(r, [100, 105, 110, 115, 120, 125, 130, 135, 145])
    t1 = ty('Draw an angle', chDraw('Draw an angle', 50), [drawm(A[0], 0, done=1), drawm(O[0], 0)], [checkd(A[1], A[1], W[0], 0), checkd(180 - A[2], A[2], W[1], 20), drawm(A[3], 180), drawm(O[1], 0)])
    def rch(right, d, a, b=None):
        e = 'right' if right else 'left'; return chart('Angles at the right end' if right and not b else 'Angles at the left end' if not b else '2 lines and an angle', f'a line of {{b:{a} cm}}, an angle of {{y:{D(d)}}} at the {e} end' + (f', a new line of {{r:{b} cm}}' if b else ''), [('Draw the line', f'Use a ruler. Start at 0. Stop at {{b:{a} cm}}.', lined(d, a, None, right, 140, light=True)), ('Mark the angle', f'Put the center on the {{r:{e}}} end. Count up from 0 to {{y:{d}}}. Make a mark.', prot(None, right, H=122, cnt=d)), (('Draw the new line', f'Join the end and the mark. The angle is {{y:{D(d)}}}. {{g:✓}}') if not b else ('Measure the new line', f'Join the end and the mark. Stop at {{r:{b} cm}}. {{g:✓}}')) + (lined(d, a, b, right, 140, True),)], f'At the {e} end, 0 is on the {"outer" if right else "inner"} numbers.' if not b else 'Measure from the corner of the angle, not from the end of the ruler.', f'“{e[0].upper() + e[1:]} end, 0, count up to {d}, draw.”' if not b else f'“{a} centimeters, {d} degrees, {b} centimeters.”')
    cm = lambda: r.choice([4, 5, 6, 7])
    t2 = ty('Angles at the right end', rch(True, 60, 6), [ruled(A[4], 5, right=True, done=1), ruled(O[2], 4, right=True)], [endm(A[5], True), endm(O[3], True), ruled(A[6], 7), ruled(A[7], 4, right=True)])
    t3 = ty('2 lines and an angle', rch(False, 45, 6, 4), [ruled(A[8], 5, 3, done=1), ruled(O[4], 4, 5)], [ruledok(W[2], A[9], 6, 4, 'end'), ruledok(W[3], O[5], 5, 3, r.choice(['', 'len'])), ruled(A[0], 7, 5, True), ruled(O[6], 6, 4, True)])
    return [t1, t2, t3], [drawm(O[7], 0), ruled(85, 5, 4)]
def rtshape(w, h, tri=False, given=False, done=0):
    """a rectangle or a right triangle on squares of 1 cm"""
    g = Grid(9, 6); x, y = (9 - w) // 2, (6 - h) // 2; P = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)] if not tri else [(x, y), (x + w, y), (x, y + h)]; nm = 'right triangle' if tri else 'rectangle' if w != h else 'square'
    sz = lambda c: put(g.at(x + w / 2, y - .55), f'{w} cm', 14, c) + put(g.at(x + 1, y + h / 2 - (.6 if tri else 0)), f'{h} cm', 14, c); key = g.svg(g.poly(P, fill=LB), *(corner(g.at(*P[i]), [0, 90, 180, 270][i], 9, GR) for i in range(1 if tri else 4)), sz(BL))
    n = 1 if tri else 4; a2 = w * h
    return dict(P=P, g=g, key=key, nm=nm, n=n)
def rect(w, h, tri=False, mode='draw', done=0, who='', bad=False):
    z = rtshape(w, h, tri); g, P, nm, n = z['g'], z['P'], z['nm'], z['n']; cv = (['Make 2 lines with straws and a paper corner.', f'Cut the straws: {w} cm and {h} cm.', 'Close the shape.'], ['Mark the first corner on the squares.', f'Count {w} across. Count {h} up.', 'Join the points with a ruler.'])
    if mode == 'draw':
        q = f'Each square is 1 cm. Draw a {nm} ' + (f'with sides of {w} cm and {h} cm next to the right angle.' if tri else f'{w} cm long and {h} cm wide.' if w != h else f'with sides of {w} cm.')
        how = [f'Draw 1 side: [[{w} cm]]', f'Make a right angle: go up [[{h} cm]]', ('Close the shape: [[1]] right angle' if tri else 'Close the shape: [[4]] right angles')]; short = str(n); ans = f'A {nm}: {w} cm and {h} cm. It has {pl(n, "right angle")}.'; a = g.svg()
        say = (f'I draw {w} cm. / I make a right angle.', f'My {nm} has [{n}] right angle{"" if n == 1 else "s"}.')
    else:
        w2 = w + 1 if bad else w; yn = 'No' if bad else 'Yes'; a = g.svg(g.poly(P, fill='#fff')); q = f'Each square is 1 cm. {who} must draw a {nm} ' + (f'with sides of {w2} cm and {h} cm next to the right angle.' if tri else f'{w2} cm long and {h} cm wide.') + ' Is it right?'
        how = [f'Count across: [[{w} cm]]', f'Count up: [[{h} cm]]', f'So the answer is [[{yn}]]']; short = yn; ans = f'{yn}. The shape is {w} cm across and {h} cm up.' + (f' It must be {w2} cm across.' if bad else ''); say = ('I count the squares. / Then I compare.', f'[{yn}]. It is {w} cm and {h} cm.')
    H = max(5, w + 1, h + 1); Q = [[x - P[0][0], H - 1 - (y - P[0][1])] for x, y in P]
    o_ = mk(q, how, ans, short, [dict(k='geoboard', size=H, shapes=[Q], show=['angles']), T(deg=90, base=0, ask='right', words='The corner is a right angle: 90°.' if mode != 'draw' else f'The shape has *{n}* right angle{"" if n == 1 else "s"}.')], say, cv, a, z['key'], None, 'How many right angles does the shape have?', done, True, did=g.svg(g.line(P[0], P[1], BL, 3.4), put(g.at(P[0][0] + w / 2, P[0][1] - .55), f'{w} cm', 14, BL)))
    return fin(o_, 'So it has 1 right angle.') if tri and mode == 'draw' else o_
def tgrid(P, A, B, C):
    """the triangle on squares with its 3 angles"""
    from qb_lines import gt
    X, Y = [p[0] for p in P], [p[1] for p in P]; k = min(8 / (max(X) - min(X)), 5 / (max(Y) - min(Y))); Q = [(round((x - min(X)) * k + (9 - k * (max(X) - min(X))) / 2, 2), round((y - min(Y)) * k + .5, 2)) for x, y in P]; c = (sum(x for x, y in Q) / 3, sum(y for x, y in Q) / 3)
    at = lambda i: [round(Q[i][n] + (c[n] - Q[i][n]) * .42, 2) for n in (0, 1)]; o = sorted(range(3), key=lambda i: (Q[i][1] > 1, Q[i][0]))
    return gt(9, 6, [(f'Measure the base angles: {{{D(A)}}} and {{{D(B)}}}.', ['sh', 's', Q, 'y'], ['tx', 'a', *at(o[0]), D(A), 'w'], ['tx', 'b', *at(o[1]), D(B), 'w']), f'Add them: {A} + {B} = |{A + B}|.', (f'180 − {A + B} = [{D(C)}]. // All 3 angles add to 180°. // The top angle is *{D(C)}*.', ['tx', 'c', *at(o[2]), D(C), 'g'])], ['The top angle:', D(C)])
def tdraw(b, A, B, mode='draw', done=0, who='', bad=0, col=False):
    """a triangle from its base and the 2 angles at its ends"""
    C = 180 - A - B; P = tri(A, B); sc = lambda A2, lab, c=False: shape(tri(A2, B), lab, 150, [CS[0], CS[1], WY] if c else None, extra=None) if False else shape(tri(A2, B), lab, 134, [CS[0], CS[1], WY] if c else None)
    base = svg(150, ln((40, 118), (180, 118)) + dotv((40, 118), 3.4) + dotv((180, 118), 3.4) + tx(110, 142, f'{b} cm', 16)); foot = lambda v: under(v, f'{b} cm'); key = foot(sc(A, [D(A), D(B), D(C)], True)); cv = (['Cut a straw for the base.', 'Make an angle at each end with a protractor.', 'Where the 2 lines meet is the top.'], ['Mark the 2 ends of the base.', f'Mark {D(A)} on the left. Mark {D(B)} on the right.', 'Draw both lines longer. They cross at the top.'])
    if mode == 'draw':
        q = f'Draw a triangle. The base is {b} cm. The base angles are {D(A)} and {D(B)}. What is the top angle?' if A != B else f'Draw an isosceles triangle. The base is {b} cm. Both base angles are {D(A)}. What is the top angle?'
        how = [f'Draw 1 angle: [[{D(A)}]] at the left end', f'Draw the next angle: [[{D(B)}]] at the right end', f'Check the top: 180 − {A} − {B} = [[{D(C)}]]']; short = D(C); ans = f'The top angle is {D(C)}.'; say = ('I draw an angle at each end of the base. / All 3 angles add to 180.', f'The top angle is [{D(C)}].'); a = ''; tools = [dict(k='angle', deg=C), bar(180, [A, B, '?'])]; s = f'A triangle has angles of {D(A)} and {D(B)}. Find the 3rd angle.' if A != B else f'Angles in a triangle. Both base angles are {D(A)}. Find the top angle.'; fg = (base, key)
    else:
        q = f'Measure the 2 base angles. Then find the top angle.' if A != B else f'This triangle is isosceles. Measure 1 base angle. Then find the top angle.'
        how = [f'On the left: [[{D(A)}]]. On the right: [[{D(B)}]]', f'Add: {A} + {B} = [[{A + B}]]', f'Top angle: 180 − {A + B} = [[{D(C)}]]'] if A != B else [f'1 base angle: [[{D(A)}]]. The other one is the same', f'Add: {A} + {B} = [[{A + B}]]', f'Top angle: 180 − {A + B} = [[{D(C)}]]']; short = D(C); ans = f'The top angle is {D(C)}. (4° more or less is correct.)'; say = ('I measure the base angles. / All 3 angles add to 180.', f'The top angle is [{D(C)}].'); a = shape(P, None, 150, ticks=[0, 1, 1] if A == B else None); tools = [dict(k='angle', deg=C), tgrid(P, A, B, C) if A != B else bar(180, [A, B, '?'])]; s = f'A triangle has angles of {D(A)} and {D(B)}. Find the 3rd angle.' if A != B else f'Angles in a triangle. Both base angles are {D(A)}. Find the top angle.'; fg = (a, key)
    return mk(q, how, ans, short, tools, say, cv, a, key, fg, s, done, True, did=lined(A, b, None, False, col=True))
def g5draw(slug, r):
    W = shuf(r, WHO); z = rtshape(6, 4); g, P = z['g'], z['P']; l1 = g.svg(g.line(P[0], P[1], BL, 3.4), put(g.at(4, .45), '6 cm', 14, BL)); l2 = g.svg(g.line(P[0], P[1], BL, 3.4), g.line(P[0], P[3], OR, 3.4), corner(g.at(*P[0]), 0, 9, GR), put(g.at(4, .45), '6 cm', 14, BL), put(g.at(2, 3), '4 cm', 13, OR)); z1 = lambda v: v.replace('viewBox="0 0 220 150"', 'viewBox="20 0 180 150"')
    t1 = ty('Right angle shapes', chart('Right angle shapes', '{b:6 cm} long, {o:4 cm} wide', [('Draw 1 side', 'Use a ruler. Draw {b:6 cm}.', l1), ('Make a right angle', 'Draw a {g:square corner}. Go up {o:4 cm}.', l2), ('Close the shape', 'Draw the other 2 sides. Check: {g:4 right angles} {g:✓}', z['key'])], 'Do not guess the corner. Use the squares, or a protractor at 90°.', '“6 centimeters, right angle, 4 centimeters, close.”'), [rect(5, 3, done=1), rect(4, 3, True)], [rect(7, 4, mode='check', who=W[0]), rect(5, 4, True, 'check', who=W[1], bad=True), rect(6, 3), rect(5, 2, True)])
    def chT(n, e, b, A, B, bad): C = 180 - A - B; a0 = lined(A, b, None, False, 140, col=True); return chart(n, e, [('Draw 1 angle', f'Draw the base: {b} cm. Draw {{b:{D(A)}}} at the left end.', a0), ('Draw the next angle', f'Draw {{o:{D(B)}}} at the right end. The 2 lines {{r:cross}}.', shape(tri(A, B), [D(A), D(B), ''], 140, [CS[0], CS[1], None])), ('Check the top', f'180 − {A} − {B} = {C}. Measure it: {{y:{D(C)}}} {{g:✓}}', shape(tri(A, B), [D(A), D(B), D(C)], 140, [CS[0], CS[1], WY]))], bad, f'“{b} centimeters, {A} degrees, {B} degrees. The top is {C} degrees.”')
    t2 = ty('Triangles from 2 angles', chT('Triangles from 2 angles', 'base 6 cm, {b:50°} and {o:70°}', 6, 50, 70, 'At the right end, 0 is on the <b>outer</b> numbers.'), [tdraw(5, 60, 40, done=1), tdraw(6, 35, 75)], [tdraw(6, 55, 75, 'read'), tdraw(6, 40, 85, 'read'), tdraw(7, 45, 65), tdraw(5, 30, 100)])
    t3 = ty('Isosceles triangles', chT('Isosceles triangles', 'base 5 cm, both base angles {b:65°}', 5, 65, 65, 'Both base angles must be the same. Measure both.'), [tdraw(6, 50, 50, done=1), tdraw(4, 70, 70)], [tdraw(6, 40, 40, 'read'), tdraw(6, 75, 75, 'read'), tdraw(5, 55, 55), tdraw(7, 35, 35)])
    return [t1, t2, t3], [rect(4, 4), tdraw(6, 45, 70)]
LIST = {'g5-draw-shapes-accurately': g5draw, 'g2-compare-angles': g2cmp, 'g2-right-angles': g2right, 'g3-identify-angles': g3ident, 'g3-compare-and-order-angles': g3order, 'g4-classify-angles': g4class, 'g4-estimate-angles': g4est, 'g4-measure-angles-up-to-180': g4meas, 'g5-measure-and-classify-angles': g5meas, 'g4-draw-lines-and-angles-accurately': g4lines}
def lessons():
    I = index(); return {s: build(s, *f(s, random.Random(s)), I) for s, f in LIST.items()}


# ------------------------------------------------------------------ the skill pages (skill.py): new problems for each type
def skill_more():
    S = SHAPES
    return {
        'g2-right-angles': [[isr(75, 0), isr(90, 20), isr(130, 0), isr(90, 60), isr(50, 30), isr(100, 0), isr(90, 10), isr(40, 0), isr(145, 0), isr(80, 40)],
                            [rights(S['sq']), rights(S['trap2']), rights(S['tri']), rights(S['house']), rights(S['hex']), rights(S['trap']), drawrights(4, S['rect']), drawrights(0, S['trap']), drawrights(1, S['rt']), drawrights(2, S['trap2'])],
                            [turnra(1, 2), turnra(2, 1), turnra(3, 2), turnra(4, 0), twoturn(1, 1, 'Noor'), twoturn(2, 1, 'Huda'), twoturn(2, 2, 'Ali'), twoturn(3, 1, 'Reem'), turnra(2, 0, draw=True), turnra(2, 1, draw=True), turnra(1, 0, draw=True), turnra(3, 2, draw=True)]],
        'g3-identify-angles': [[],
                               [which('right', [(60, 0), (90, 15), (120, 0)]), which('acute', [(45, 10), (100, 0), (70, 0)]), which('obtuse', [(90, 0), (115, 0), (80, 0)]), which('acute', [(90, 40), (150, 0), (25, 0)]), which('right', [(90, 0), (90, 45), (75, 0)]), which('obtuse', [(100, 0), (90, 10), (160, 0)]), pair('acute', 20, 75), pair('obtuse', 100, 155)],
                               [countk(S['rect']), countk(S['obt']), countk(S['trap']), countk(S['trap2']), countk(S['tri']), countk(S['home']), drawk2(S['obt'], 'obtuse', '3 sides and 1 obtuse angle'), drawk2(S['rect'], 'right', '4 right angles'), drawk2(S['para'], 'acute', '4 sides and exactly 2 acute angles')]],
        'g4-classify-angles': [[], [], [countk(S['rect']), countk(S['tri']), countk(S['trap']), countk(S['trap2']), countk(S['para']), countk(S['house']), countk(S['cut']), countk(S['one']), drawk2(S['tri'], 'acute', '3 acute angles'), drawk2(S['obt'], 'obtuse', '3 sides and 1 obtuse angle'), drawk2(S['trap2'], 'right', '4 sides and exactly 2 right angles')]],
        'g5-draw-shapes-accurately': [[],
                                      [tdraw(6, 45, 60, 'read'), tdraw(5, 70, 50, 'read'), tdraw(8, 35, 65, 'read'), tdraw(6, 30, 80), tdraw(5, 65, 45), tdraw(7, 50, 80), tdraw(4, 60, 75), tdraw(8, 40, 55)],
                                      [tdraw(5, 45, 45, 'read'), tdraw(7, 65, 65, 'read'), tdraw(8, 30, 30, 'read'), tdraw(6, 60, 60), tdraw(5, 70, 70), tdraw(8, 40, 40), tdraw(4, 75, 75), tdraw(7, 50, 50)]]}
