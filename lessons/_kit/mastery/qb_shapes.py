"""Mastery Practice: shapes, their sides and angles, lines and rays, circles (7 lessons, Grade 3 to 5). Uses the scenes of qb_lines."""
from qb_lines import *
from qb_measure import T
CVQ = (['Make the shape with straws.', 'Check each corner with a paper corner.', 'Compare the sides.'], ['Mark the right angles.', 'Mark the equal sides.', 'Choose the best name.'])
Rc = lambda w, h: [(0, 0), (w, 0), (w, h), (0, h)]
def qname(P):
    L, R, p = lens(P), rts(P), len(prs(P)); e = max(L) - min(L) < .01
    return 'square' if e and len(R) == 4 else 'rectangle' if len(R) == 4 else 'rhombus' if e else 'parallelogram' if p == 2 else 'trapezoid' if p == 1 else 'quadrilateral'
FACT = {'square': '4 equal sides and 4 right angles', 'rectangle': '4 right angles', 'rhombus': '4 equal sides and no right angles', 'parallelogram': '2 pairs of parallel sides', 'trapezoid': 'only 1 pair of parallel sides'}
def props(Q, r, look, a, fin, pick=None, names=None):
    S = Q if isinstance(Q[0], list) else [Q]; return dict(k='shapes2d', task=dict(t='props', S=[dict(l=(names or AB)[i], p=[[x, round(r - y, 2)] for x, y in P]) for i, P in enumerate(S)], look=look, eq=['Answer:', a], fin=fin, why='Check the sides and the corners.', echo='Sides first, then corners.', **(dict(pick=pick) if pick else {})))
def best(P, done=0):
    c, r, Q = box(P); a = qname(P); n, R, L = len(prs(P)), len(rts(P)), lens(P); e = max(L) - min(L) < .01
    return gp('Write the best name for the shape.', [f'Pairs of parallel sides: [[{n}]]', f'Right angles: [[{R}]]', f'4 equal sides? [[{"Yes" if e else "No"}]]', f'It is a [[{a}]]'], f'It is a {a}.', a, c, r, [sh(Q)], [(f'Color the parallel sides: |{pl(n, "pair")}|.', *pairs(Q)), (f'Check the corners: ~{pl(R, "right angle")}~. ' + ('The 4 sides are equal.' if e else 'The 4 sides are not all equal.'), *marks(Q)), (f'It is a [{a}]. // It has {FACT[a]}. // *{cap(a)}*.',)], ['The shape:', a],
              (f'It has {pl(n, "pair")} of parallel sides and {pl(R, "right angle")}.', f'The best name is [{a}].'), CVQ, [props(Q, r, ['par', 'ra'], a, f'It is a [{a}].'), dict(k='shapes2d', shapes=[a])] if a != 'quadrilateral' else [], s='Name the shape.', done=done)
def drawq(P, hint=''):
    c, r, Q = box(P, c=10); a = qname(P); n, R = len(prs(P)), len(rts(P))
    return gp(f'Draw a {a}{hint}. Join the dots.', [f'It has [[{FACT[a]}]]', 'Draw the parallel sides first', f'Close it. It is a [[{a}]]'], f'Example: a {a} has {FACT[a]}.', a, c, r, [], [(f'A {{{a}}} has {FACT[a]}.', ['ln', 'x', *Q[0], *Q[1], 'r'], ['ln', 'y', *Q[2], *Q[3], 'r']), ('Join the ends.', ['-', 'x', 'y'], sh(Q), *pairs(Q), *marks(Q)), (f'It is a [{a}]. // It has {FACT[a]}. // *{cap(a)}*.',)], ['The shape:', a], (f'It has {FACT[a]}.', f'I drew a [{a}].'), CVQ, [props(Q, r, ['par', 'ra'], a, f'It is a [{a}].')])
def count2(P, done=0):
    c, r, Q = box(P); n, R = len(prs(P)), len(rts(P)); a = f'{pl(n, "pair")}, {pl(R, "right angle")}'
    return gp('Count the pairs of parallel sides and the right angles.', [f'Pairs of parallel sides: [[{n}]]', f'Right angles: [[{R}]]', f'So: [[w|{a}]]'], f'{pl(n, "pair")} of parallel sides, {pl(R, "right angle")}.', a, c, r, [sh(Q)], [(f'Color the parallel sides. |{pl(n, "pair")}|.', *pairs(Q)), (f'Check each corner. ~{pl(R, "right angle")}~.', *marks(Q)), (f'It has [{a}]. // Check all the sides and all the corners. // *Sides*, then *corners*.',)], ['Count:', a],
              ('I look for sides that go the same way. / I put a square corner in each corner.', f'It has [{a}].'), CVF, [props(Q, r, ['par', 'ra'], a, f'[{a}].')], done=done)
def drawc(P, words):
    c, r, Q = box(P, c=10); n, R = len(prs(P)), len(rts(P)); a = f'{pl(n, "pair")}, {pl(R, "right angle")}'
    return gp(f'Draw a shape with 4 sides, {words}. Join the dots.', ['Draw 1 flat side first', 'Join the dots to close the shape', f'Check: [[w|{a}]]'], f'Example: {pl(n, "pair")} of parallel sides, {pl(R, "right angle")}.', a, c, r, [], [('Draw 1 flat side.', ['ln', 'x', *Q[0], *Q[1], 'k']), ('Close the shape. Mark the parallel sides and the right angles.', sh(Q), *pairs(Q), *marks(Q)), (f'It has [{a}]. // This is 1 way to draw it. // *Sides*, then *corners*.',)], ['Count:', a], ('I draw 1 side. / I check the parallel sides and the corners.', f'It has [{a}].'), CVF, [props(Q, r, ['par', 'ra'], a, f'[{a}].')])
def claim(P, who, said, ok, why, name, done=0):
    c, r, Q = box(P); a = 'Yes' if ok else 'No'; L = lens(P); e = max(L) - min(L) < .01; R = len(rts(P))
    return gp(f'{who} says: “It has {said}, so it is a {name}.” Is {who} right?', [f'4 equal sides? [[{"Yes" if e else "No"}]]', f'Right angles: [[{R}]]', f'So the answer is [[{a}]]'], f'{a}. {why}', a, c, r, [sh(Q)], [('A {' + name + f'}} has {FACT[name]}.',), (f'Check the sides and the corners. ~{pl(R, "right angle")}~.', *([['ln', f'e{i}', *Q[i], *Q[(i + 1) % 4], 'o'] for i in range(4)] if e else pairs(Q)), *marks(Q)), (f'Is {who} right? [{a}]. // {why} // A {name}: *{FACT[name]}*.',)], [f'Is {who} right?', a], (f'A {name} has {FACT[name]}. / I check both.', f'[{a}]. {why}'), CVQ, [props(Q, r, ['par', 'ra'], a, f'[{a}].')], done=done)
def clue(P, words):
    c, r, Q = box(P, c=10); a = qname(P)
    return gp(f'Draw a shape with 4 sides. It has {words}. Write its name.', ['Draw the shape on the dots', 'Check the sides and the corners', f'It is a [[{a}]]'], f'It is a {a}.', a, c, r, [], [('Draw 4 sides. Join the dots.', sh(Q)), (f'Check: {words}.', *pairs(Q), *marks(Q)), (f'It is a [{a}]. // It has {words}. // *{cap(a)}*.',)], ['The shape:', a], ('I draw it. / I check the sides and the corners.', f'It is a [{a}].'), CVQ, [props(Q, r, ['par', 'ra'], a, f'It is a [{a}].'), dict(k='shapes2d', shapes=[a])], s='Name the shape.')
RH = [(0, 0), (5, 0), (8, 4), (3, 4)]; RH2 = [(0, 0), (3, 1), (4, 4), (1, 3)]
def g3quad(slug, r):
    w = shuf(r, WHO); PA = [(0, 0), (4, 0), (6, 3), (2, 3)]; c, h, Q = box(PA); sc = lambda *p: scene(c, h, [sh(Q), *p], 140)
    t1 = ty('The best name', chart('The best name', 'a shape with 4 sides', [('Find the parallel sides', '{r:Red} is 1 pair. {b:Blue} is 1 pair. 2 pairs.', sc(*pairs(Q))), ('Check the corners', 'Does a paper corner fit? No right angles.', sc(*pairs(Q), ['pt', 'a', *Q[0], '', 'o'], ['pt', 'b', *Q[1], '', 'o'])), ('Choose the best name', '2 pairs, no right angles: a {y:parallelogram}. {g:✓}', boxed(['4 right angles: rectangle', '4 equal sides: rhombus', 'both: square', '1 pair: trapezoid'], 140, 17))], 'A square is a rectangle and a rhombus, too. Its best name is square.', '“2 pairs of parallel sides: a parallelogram.”'),
            [best(Rc(5, 3), 1), best([(0, 0), (6, 0), (4, 3), (1, 3)])], [best(Rc(4, 4)), best(RH2), drawq([(0, 0), (5, 0), (6, 3), (1, 3)], ' with no right angles'), drawq([(0, 0), (6, 0), (4, 3), (2, 3)])])
    X = [(0, 0), (5, 0), (3, 3), (0, 3)]; c2, h2, Q2 = box(X); s2 = lambda *p: scene(c2, h2, [sh(Q2), *p], 140)
    t2 = ty('Parallel sides and right angles', chart('Parallel sides and right angles', 'count both', [('Look at the sides', 'The {r:red} sides go the same way: 1 pair.', s2(*pairs(Q2))), ('Look at the corners', 'A paper corner fits here: {g:2 right angles}.', s2(*marks(Q2))), ('Write both', '{y:1 pair, 2 right angles} {g:✓}', boxed(['{r:1} pair', '{g:2} right angles'], 140, 22))], 'Check every corner. A corner can look nearly square.', '“1 pair of parallel sides. 2 right angles.”'),
            [count2(Rc(6, 2), 1), count2([(0, 0), (4, 0), (5, 3), (1, 3)])], [count2([(0, 0), (4, 0), (6, 3), (0, 3)]), count2([(0, 0), (5, 1), (4, 4), (1, 3)]), drawc([(0, 0), (4, 0), (4, 2), (0, 2)], 'all with right angles'), drawc([(0, 0), (6, 0), (3, 3), (0, 3)], '1 pair of parallel sides and 2 right angles')])
    c3, h3, Q3 = box(RH); s3 = lambda *p: scene(c3, h3, [sh(Q3), *p], 140)
    t3 = ty('Is it right?', chart('Is it right?', '“It has 4 equal sides, so it is a square.”', [('Know the shape', 'A square has {o:4 equal sides} and {g:4 right angles}.', boxed(['{o:4 equal sides}', '{g:4 right angles}'], 140, 21)), ('Check the sides', 'Yes. The 4 sides are {o:equal}.', s3(*[['ln', f'e{i}', *Q3[i], *Q3[(i + 1) % 4], 'o'] for i in range(4)])), ('Check the corners', 'No right angles. It is a {y:rhombus}, not a square. {g:✓}', s3())], 'Check the sides and the corners. A square needs both.', '“Equal sides, no right angles: a rhombus.”'),
            [claim(RH2, w[0], '4 equal sides', False, 'It has no right angles. It is a rhombus.', 'square', 1), claim(Rc(5, 2), w[1], '4 right angles', True, 'A rectangle has 4 right angles.', 'rectangle')], [claim(Rc(6, 3), w[2], '4 right angles', False, 'The sides are not all equal. It is a rectangle.', 'square'), claim([(1, 0), (4, 1), (3, 4), (0, 3)], w[3], '4 equal sides and 4 right angles', True, 'A square can be turned.', 'square'), clue(Rc(5, 3), '4 right angles, and the sides are not all equal'), clue([(0, 0), (5, 0), (4, 3), (1, 3)], 'only 1 pair of parallel sides')])
    return [t1, t2, t3], [best(PA), clue(Rc(3, 3), '4 equal sides and 4 right angles')]
# ------------------------------------------------------------------ triangles
def tri3(a, b, c, W=10, H=6):
    """a triangle with the sides a (base), b (right), c (left), as big as fits in W by H"""
    x = (a * a + c * c - b * b) / (2 * a); y = math.sqrt(c * c - x * x); P = [(0, 0), (a, 0), (x, y)]; m = min(p[0] for p in P); w = max(p[0] for p in P) - m; k = min((W - 3.4) / w, (H - 1.8) / y); P = [((p[0] - m) * k, p[1] * k) for p in P]; w *= k; return [((W - w) / 2 + p, 1.1 + q) for p, q in P]
SK = lambda s: {1: 'equilateral', 2: 'isosceles', 3: 'scalene'}[len(set(s))]
SF = {'equilateral': '3 equal sides', 'isosceles': '2 equal sides', 'scalene': 'no equal sides'}
CVT = (['Cut 3 straws the same as the sides.', 'Put them next to each other.', 'How many are the same?'], ['Circle the equal numbers.', 'Count the equal sides.', 'Write the name.'])
def slabs(P, s, k='k', d=.55, u='cm'):
    n = len(P); o = []
    for j in range(n): a, b = P[j], P[(j + 1) % n]; L = math.dist(a, b); nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L; t = f'{s[j]} {u}' if s[j] is not None and u else s[j]; o += [['tx', f'n{j}', (a[0] + b[0]) / 2 + nx * (d + 1.05 * abs(nx) * (len(t) > 2)), (a[1] + b[1]) / 2 + ny * d, t, k]] if t else []
    return o
def bars_(s, a, eq, words, k='gridmap'):
    """the sides laid next to each other"""
    m = max(s); f = 1 if m <= 10 else 10 / m; return dict(gt(max(8, math.ceil(m * f) + 2), 4, [('Lay the sides next to each other.', *[['ln', f's{i}', 0, 3 - i, v * f, 3 - i, 'obg'[i]] for i, v in enumerate(s)]), ('Compare the lengths.', *[['tx', f'x{i}', v * f + .8, 3 - i, f'{v} cm', 'obg'[i]] for i, v in enumerate(s)]), words], eq), k=k)
def byside(s, done=0):
    P = tri3(*s); a = SK(s); e = {1: 3, 2: 2, 3: 0}[len(set(s))]; hot = max(set(s), key=s.count); W = ('It has {SF}. It is [{a}]. // Equilateral: 3 equal. Isosceles: 2 equal. Scalene: 0 equal. // *{SF}*: {a}.').format(SF=SF[a], a=a)
    return gp('Is the triangle equilateral, isosceles or scalene?', ['Compare the 3 sides', f'Equal sides: [[{e}]]', f'It is [[{a}]]'], f'It is {a}. It has {SF[a]}.', a, 10, 6, [sh(P), *slabs(P, s)], [('Compare the 3 sides.',), (f'Look for equal sides. There are |{e}|.', *([['ln', f'e{i}', *P[i], *P[(i + 1) % 3], 'o'] for i in range(3) if s[i] == hot] if e else [])), (W,)], ['The triangle:', a], (f'It has {SF[a]}.', f'It is [{a}].'), CVT, [bars_(s, a, ['The triangle:', a], (W,))], dots=None, done=done)
def wordside(s, r):
    a = SK(s); e = {1: 3, 2: 2, 3: 0}[len(set(s))]
def drawt(P, w, more='', kind_='side'):
    c, r, Q = box(P, c=10); L = lens(P); e = [i for i in range(3) if sum(abs(L[i] - x) < .01 for x in L) > 1]; A = angs(P); 
    if kind_ == 'side': f = SF[w]; hi = [['ln', f'e{i}', *Q[i], *Q[(i + 1) % 3], 'o'] for i in e]; assert w == SK([round(x, 3) for x in L])
    else: f = AF[w]; hi = marks(Q) if w == 'right' else []; assert w == ak(P)
    return gp(f'Draw {an(w)} triangle{more}. Join the dots.', [f'{cap(an(w))} triangle has [[{f}]]', 'Join 3 dots', f'Check: it is [[{w}]]'], f'Example: {an(w)} triangle has {f}.', w, c, r, [], [(f'{cap(an(w))} triangle has {{{f}}}.', *[['pt', f'd{i}', *q, '', 'o'] for i, q in enumerate(Q)]), ('Join the 3 dots.', sh(Q), *hi), (f'It is [{w}]. // It has {f}. // *{cap(w)}*: {f}.',)], ['The triangle:', w], (f'I need {f}.', f'My triangle is [{w}].'), CVT, [geo(P)], s='How many sides does the shape have?')
AF = {'right': '1 right angle', 'acute': '3 acute angles', 'obtuse': '1 obtuse angle'}
def ak(P): m = max(angs(P)); return 'right' if abs(m - 90) < .6 else 'acute' if m < 90 else 'obtuse'
def byangle(P, done=0):
    c, r, Q = box(P); a = ak(P); A = angs(P); i = A.index(max(A)); items = [dict(l=AB[j], deg=round(d)) for j, d in enumerate(A)]
    return gp('Is the triangle right, acute or obtuse?', ['Find the biggest angle', f'It is [[{ {"right": "the same as", "acute": "smaller than", "obtuse": "bigger than"}[a]}]] a paper corner', f'The triangle is [[{a}]]'], f'It is {a}. It has {AF[a]}.', a, c, r, [sh(Q)], [('Find the biggest angle.', ['pt', 'b', *Q[i], '', 'o']), ('Try a square corner: ' + {'right': 'it fits.', 'acute': 'the angle is smaller.', 'obtuse': 'the angle is bigger.'}[a], ['jn', 'q', right(Q, i, 1), 'g'] if a == 'right' else ['jn', 'q', sqc(Q, i), 'r']), (f'It is [{a}]. // It has {AF[a]}. // *{AF[a]}*: {a}.',)], ['The triangle:', a], ('I check the biggest angle with a paper corner.', f'The triangle is [{a}].'), (['Take the corner of a paper.', 'Put it on the biggest angle.', 'Does it fit?'], ['Mark the biggest angle.', 'Draw a square corner on it.', 'Write right, acute or obtuse.']), [T('angles', items=items, want='label'), geo(P)], s='How many sides does the shape have?', done=done)
def sqc(Q, i, k=1.2):
    """a square corner laid on the first side of corner i"""
    v, a = Q[i], Q[(i + 1) % 3]; L = math.dist(v, a); u = ((a[0] - v[0]) / L * k, (a[1] - v[1]) / L * k); n = (-u[1], u[0]); return [list(v), [v[0] + u[0], v[1] + u[1]], [v[0] + u[0] + n[0], v[1] + u[1] + n[1]], [v[0] + n[0], v[1] + n[1]], list(v)]
def g3tri(slug, r):
    s = [5, 5, 3]; P = tri3(3, 5, 5); sc = lambda *p: scene(10, 6, [sh(P), *slabs(P, [3, 5, 5]), *p], 140, None)
    t1 = ty('Name it by its sides', chart('Name it by its sides', '5 cm, 5 cm and 3 cm', [('Compare the sides', 'Read the 3 numbers.', sc()), ('Find the equal sides', '{o:5 cm} and {o:5 cm} are equal. 2 equal sides.', sc(['ln', 'a', *P[1], *P[2], 'o'], ['ln', 'b', *P[2], *P[0], 'o'])), ('Say the name', '2 equal sides: {y:isosceles} {g:✓}', boxed(['3 equal: equilateral', '{y:2 equal: isosceles}', '0 equal: scalene'], 140, 18))], 'Compare all 3 sides before you choose the name.', '“2 equal sides: isosceles.”'),
            [byside([4, 6, 6], 1), byside([5, 5, 5])], [byside([7, 4, 5]), byside([3, 7, 7]), drawt([(0, 0), (4, 0), (2, 4)], 'isosceles'), drawt([(0, 0), (6, 0), (1, 3)], 'scalene')])
    X = [(0, 0), (3, 0), (5, 3)]; c, h, Q = box(X); i = angs(X).index(max(angs(X))); sx = lambda *p: scene(c, h, [sh(Q), *p], 140)
    t2 = ty('Name it by its angles', chart('Name it by its angles', 'right, acute or obtuse?', [('Find the biggest angle', 'It is {o:here}.', sx(['pt', 'a', *Q[i], '', 'o'])), ('Try a square corner', 'The angle is {r:bigger} than the corner.', sx(['jn', 'q', sqc(Q, i), 'r'])), ('Say the name', 'Bigger: {y:obtuse} {g:✓}', boxed(['fits: right', 'all smaller: acute', '{y:1 bigger: obtuse}'], 140, 19))], 'A right triangle can be turned. The right angle can be at the top.', '“1 angle is bigger than a right angle: obtuse.”'),
            [byangle([(0, 0), (4, 0), (0, 3)], 1), byangle([(0, 0), (4, 0), (2, 3)])], [byangle([(0, 0), (4, 0), (6, 2)]), byangle([(2, 0), (4, 2), (0, 4)]), drawt([(0, 0), (4, 0), (4, 3)], 'right', '', 'a'), drawt([(1, 0), (4, 0), (0, 3)], 'obtuse', '', 'a')])
    c, h, Q = box([(0, 0), (4, 0), (2, 3)]); C = [list(q) for q in Q]
    t3 = ty('Is it a triangle?', chart('Is it a triangle?', '3 shapes', [('3 straight sides?', 'This side is {r:curved}: not a triangle.', scene(c, h, [['jn', 's', C[:3], 'k'], ['jn', 'h', arcp(Q[2], Q[0]), 'r']], 140)), ('Is it closed?', 'There is a {r:gap}: not a triangle.', scene(c, h, [['jn', 's', C + [[Q[2][0] - 1, Q[2][1] - 1.5]], 'k'], ['pt', 'a', Q[2][0] - 1, Q[2][1] - 1.5, '', 'r']], 140)), ('Straight and closed?', 'Yes. It is a {g:triangle}. {g:✓}', scene(c, h, [sh(Q, 'g')], 140))], 'A triangle can be long, thin or turned. It is still a triangle.', '“3 straight sides, all closed: a triangle.”'),
            [isit([(0, 0), (4, 0), (1, 3)], 'curve', 'triangle', 1), isit([(0, 2), (6, 0), (3, 3)], 'ok', 'triangle')], [isit([(0, 0), (5, 1), (2, 4)], 'open', 'triangle'), isit([(0, 0), (5, 0), (3, 3), (2, 3)], 'n', 'triangle'), last([(0, 0), (5, 0), (1, 4)]), last([(0, 0), (4, 0), (4, 3)], 2)])
    return [t1, t2, t3], [byside([7, 5, 4]), drawt([(0, 0), (3, 0), (0, 3)], 'right', ' with 2 equal sides', 'a')]
# ------------------------------------------------------------------ points, lines, line segments and rays
KF = {'line segment': (2, 'It stops at both ends.'), 'ray': (1, 'It starts at a point and goes on 1 way.'), 'line': (0, 'It goes on both ways.')}
def obj(k, a, b, A='', B='', c='k', i='l', col=None):
    """a line, a line segment or a ray through a and b; the arrows go on past the points"""
    L = math.dist(a, b); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); e = (b[0] + u[0] * 1.7, b[1] + u[1] * 1.7); s = (a[0] - u[0] * 1.7, a[1] - u[1] * 1.7); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    ps = [['pt', 'p' + A + i, *a, A, 'k', 'u'], ['pt', 'p' + B + i, *b, B, 'k', 'u']] if A else []
    if k == 'line segment': return [['ln', i, *a, *b, c]] + ps
    if k == 'ray': return [['go', i, *a, *e, c]] + ps
    return [['go', i, *m, *e, c], ['go', i + '2', *m, *s, c]] + ps
CVR2 = (['Hold a string tight: a line segment.', 'Point a light: it starts and goes on. A ray.', 'A line goes on both ways.'], ['Put a dot at each endpoint.', 'Draw an arrow where it goes on.', 'Write the name with 2 letters.'])
def three(k, ans):
    """the 3 kinds next to each other"""
    o = []; y = {'line segment': 5, 'ray': 3, 'line': 1}
    for w, j in y.items(): o += [q for q in obj(w, (4, j), (7, j), c='k', i='z' + w[:5])] + [['pt', 'a' + w, 4, j, '', 'k'], ['pt', 'b' + w, 7, j, '', 'k']]
    return dict(gt(13, 6, [('Look at the 3 kinds.', *o), ('Count the endpoints: 2, 1 or 0.', *[['tx', 'n' + w, 11.6, j, str(KF[w][0]), 'o'] for w, j in y.items()]), (f'It is [{ans}]. // {KF[k][1]} // *{k}*: {pl(KF[k][0], "endpoint")}.', *[q for q in obj(k, (4, y[k]), (7, y[k]), c='b', i='z' + k[:5])])], ['It is:', ans]), k='gridmap')
def nameit(k, A, B, a, b, done=0):
    n, f = KF[k]; nm = f'{k} {A}{B}'; al = f' or {k} {B}{A}' if k != 'ray' else ''; pr = obj(k, a, b, A, B)
    return gp('Is it a line, a line segment or a ray? Write its name.', [f'Endpoints: [[{n}]]', f'It is a [[{k}]]', f'Its name: [[w|{nm}]]'], f'It is {nm}{al}.', nm, 11, 6, pr, [('Look at the 2 ends.',), (f'Count the endpoints: |{n}|. {f}', *([['pt', 'e1', *a, '', 'o']] if n else []), *([['pt', 'e2', *b, '', 'o']] if n == 2 else [])), (f'It is [{nm}]. // {f} // {cap(k)}: *{pl(n, "endpoint")}*.',)], ['The name:', nm], (f'It has {pl(n, "endpoint")}. / {f}', f'It is [{nm}].'), CVR2, [three(k, nm)], dots=None, done=done, H=120)
def drawo(k, A, B, a, b):
    n, f = KF[k]; nm = f'{k} {A}{B}'; pr = [['pt', 'p' + A, *a, A, 'k', 'u'], ['pt', 'p' + B, *b, B, 'k', 'u']]; q = f'Draw a ray from {A} through {B}.' if k == 'ray' else f'Draw a {k} ' + (f'from {A} to {B}.' if n else f'through {A} and {B}.')
    return gp(q, [f'A {k} has [[{pl(n, "endpoint")}]]', f'Draw it with a ruler. Arrows: [[{2 - n}]]', f'Its name: [[w|{nm}]]'], f'{cap(nm)}: {pl(2 - n, "arrow") if n < 2 else "no arrows"}.', nm, 11, 6, pr, [(f'A {{{k}}} has {pl(n, "endpoint")}.',), (f'{f} Draw it.', *obj(k, a, b, c='o')), (f'This is [{nm}]. // {f} // {cap(k)}: *{pl(n, "endpoint")}*.',)], ['The name:', nm], (f'{f}', f'I drew [{nm}].'), CVR2, [three(k, nm)], dots=False)
def rayn(A, B, a, b, done=0):
    nm = f'ray {A}{B}'
    return gp(f'Is it ray {min(A, B)}{max(A, B)} or ray {max(A, B)}{min(A, B)}?', [f'The ray starts at [[{A}]]', f'It goes through [[{B}]]', f'It is [[w|{nm}]]'], f'It is {nm}. It starts at {A}.', nm, 11, 6, obj('ray', a, b, A, B), [('Find the endpoint. The ray starts there.', ['pt', 'e', *a, '', 'o']), (f'It starts at |{A}|. It goes through ~{B}~.', ['pt', 'e2', *b, '', 'g']), (f'It is [{nm}]. // The first letter is the endpoint. // Start at *{A}*.',)], ['The name:', nm], ('The first letter is where the ray starts.', f'It is [{nm}].'), CVR2, [three('ray', nm)], dots=None, done=done, H=120)
def rays2(A, B, C, a, b, c):
    q = f'{A}{B} and {A}{C}'; P = [['pt', 'p' + n, *v, n, 'k', s] for n, v, s in ((A, a, 'l'), (B, b, 'u'), (C, c, 'd'))]; Z = lambda v, i, k: [obj('ray', a, v, c=k, i=i)[0]]
    return gp(f'Draw ray {A}{B}. Draw ray {A}{C}.', [f'Both rays start at [[{A}]]', f'Draw 1 ray through {B} and 1 ray through [[{C}]]', f'I drew [[w|{q}]]'], f'Rays {q}. Both start at {A}.', q, 11, 6, P, [(f'Both rays start at {{{A}}}.',), (f'Draw 1 ray through |{B}|. Draw 1 ray through ~{C}~.', *Z(b, 'r1', 'o'), *Z(c, 'r2', 'g')), (f'These are rays [{q}]. // The first letter is the endpoint. // Start at *{A}*.',)], ['The rays:', q], (f'Both rays start at {A}.', f'I drew rays [{q}].'), CVR2, [three('ray', q)], dots=False)
def countl(P, E, names, k='line segments', done=0, draw=False):
    """points P and the segments E between them; k = rays: all from the first point"""
    n = len(E); L = [n_ for n_ in names]; g = (sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P)); sd = lambda p: 'u' if p[1] > g[1] + .3 else 'd' if p[1] < g[1] - .3 else 'l' if p[0] < g[0] else 'r'
    pts = [['pt', 'p' + L[i], *p, L[i], 'k', sd(p)] for i, p in enumerate(P)]; ray = k == 'rays'; S = lambda c: [(['go', f's{i}', *P[a], *P[b], c] if ray else ['ln', f's{i}', *P[a], *P[b], c]) for i, (a, b) in enumerate(E)]
    if ray: pts = [pts[0][:-1] + ['l' if any(p[1] < P[0][1] - 1 for p in P) else 'd']]
    mid = lambda e, t=.5 + .15 * draw: (P[e[0]][0] * (1 - t) + P[e[1]][0] * t, P[e[0]][1] * (1 - t) + P[e[1]][1] * t); N = [['tx', f'm{i}', *mid(e, .72 if ray else .38 if draw else .5), str(i + 1), 'o'] for i, e in enumerate(E)]; one_ = k[:-1]
    q = f'How many {k} are there?' if not draw else (f'Draw {n} rays from point {L[0]}. How many endpoints are there?' if ray else f'Join every point to every other point. How many line segments are there?'); a = str(n) if not (draw and ray) else '1'
    how = ['Mark each one with a small line', 'Count them 1 time each', f'There are [[{n}]] {k}'] if not (draw and ray) else [f'All the rays start at [[{L[0]}]]', f'Draw {n} rays with arrows', 'Endpoints: [[1]]']
    fin = f'There are [{n}] {k}. // Count each one 1 time. // *{n}* {k}.' if a != '1' else f'There is [1] endpoint. // All the rays start at {L[0]}. // *1* endpoint.'
    return gp(q, how, f'There are {n} {k}.' if a != '1' else f'1 endpoint. All {n} rays start at {L[0]}.', a, 10, 6, (S('k') if not draw else []) + pts, [(f'A {one_} has {"1 endpoint" if ray else "2 endpoints"}.', *(S('b') if draw else [])), ('Count each one.', *N), (fin,)], [cap(k) + ':' if a != '1' else 'Endpoints:', a], ('I mark each one when I count it.', f'I count [{a}].'), CVR2, [dict(k='numberline', min=0, max=10)], s=f'Start at 0. Jump {a}.', dots=None if not draw else True, done=done)
def g4lines(slug, r):
    sg = lambda k, *p: scene(11, 5, [*obj(k, (3, 2), (8, 3), 'A', 'B', 'b'), *p], 140, None)
    t1 = ty('Line, line segment or ray?', chart('Line, line segment or ray?', 'look at the ends', [('2 endpoints', 'A {b:line segment} stops at both ends.', sg('line segment')), ('1 endpoint', 'A {b:ray} starts at a point. It goes on 1 way.', sg('ray')), ('0 endpoints', 'A {b:line} goes on both ways.', sg('line'))], 'An arrow means it goes on. No arrow means it stops at the point.', '“2 endpoints: a line segment. 1: a ray. 0: a line.”'),
            [nameit('line segment', 'G', 'H', (2.5, 2), (8.5, 4), 1), nameit('line', 'E', 'F', (3, 4), (8, 2))], [nameit('ray', 'S', 'T', (3, 1.6), (7, 4)), nameit('line', 'C', 'D', (3, 3), (8, 3)), drawo('line segment', 'E', 'F', (2, 2), (9, 4)), drawo('line', 'J', 'K', (3, 4), (8, 2))])
    t2 = ty('Name a ray', chart('Name a ray', 'where does the ray start?', [('Find the endpoint', 'The ray starts at {o:M}.', scene(11, 5, [*obj('ray', (3, 1.5), (7, 3), 'M', 'N'), ['pt', 'pMl', 3, 1.5, 'M', 'o', 'u']], 140, None)), ('Find the next point', 'It goes through {g:N}.', scene(11, 5, [*obj('ray', (3, 1.5), (7, 3), 'M', 'N'), ['pt', 'pNl', 7, 3, 'N', 'g', 'u']], 140, None)), ('Write the name', 'Start with the endpoint: {y:ray MN} {g:✓}', boxed(['ray {o:M}{g:N}'], 140, 30))], 'Ray MN and ray NM are not the same. The first letter is the endpoint.', '“It starts at M and goes through N: ray MN.”'),
            [rayn('A', 'B', (3, 2), (7, 3.5), 1), rayn('D', 'C', (8, 3), (4, 3))], [rayn('Q', 'P', (8, 1.6), (4, 4)), rayn('R', 'S', (3.5, 3.6), (7, 2)), drawo('ray', 'M', 'N', (2, 4), (7, 2)), rays2('A', 'B', 'C', (2, 3), (7, 5), (7, 1))])
    P = [(1.5, 1), (8.5, 1), (5, 5)]; sP = lambda *p: scene(10, 6, [['ln', 'a', *P[0], *P[1], 'k'], ['ln', 'b', *P[1], *P[2], 'k'], ['ln', 'c', *P[2], *P[0], 'k'], *p], 140, None)
    t3 = ty('Count them', chart('Count them', 'how many line segments?', [('Look at the points', 'A line segment goes from 1 point to the next.', sP(*[['pt', f'q{i}', *p, '', 'b'] for i, p in enumerate(P)])), ('Mark and count', 'Write a number on each one: {o:1, 2, 3}.', sP(['tx', 'x', 5, 1, '1', 'o'], ['tx', 'y', 6.75, 3, '2', 'o'], ['tx', 'z', 3.25, 3, '3', 'o'])), ('Write the number', '{y:3 line segments} {g:✓}', boxed(['{y:3 line segments}'], 140, 22))], 'Do not count the points. Count the line segments.', '“I mark each one. I count 3.”'),
            [countl([(2, 1), (8, 1), (8, 5), (2, 5)], [(0, 1), (1, 2), (2, 3), (3, 0)], 'ABCD', done=1), countl([(5, 2.5), (8.5, 5), (1.5, 5), (5, .3)], [(0, 1), (0, 2), (0, 3)], 'OXYZ', 'rays')], [countl([(1.5, 1), (8.5, 1), (8.5, 5), (1.5, 5)], [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], 'EFGH'), countl([(5, 3), (9, 3), (7.5, 5.6), (2.5, 5.6), (1, 3)], [(0, 1), (0, 2), (0, 3), (0, 4)], 'OVWXY', 'rays'), countl([(2, 1), (8, 1), (5, 5)], [(0, 1), (1, 2), (2, 0)], 'JKL', draw=True), countl([(2, 1), (8, 1), (7, 5), (3, 5)], [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (1, 3)], 'RSTU', draw=True)])
    return [t1, t2, t3], [nameit('ray', 'K', 'L', (3, 4), (7, 2)), drawo('line segment', 'R', 'S', (2, 4), (9, 2))]
def lessons(): I = index(); return {s: build(s, *f(s, random.Random(s)), I) for s, f in MAKE.items()}
MAKE = {'g3-quadrilaterals': g3quad, 'g3-triangles': g3tri, 'g4-points-lines-line-segments-and-rays': g4lines}
