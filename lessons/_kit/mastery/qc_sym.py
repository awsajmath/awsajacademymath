"""Mastery Practice: Complete a symmetric figure (Grade 3): find the mirror square, complete half of a shape, shade a pattern.
The half we have is yellow, the count to the mirror line is orange, the new half is blue."""
from qc_base import *

def sqs(n): return f'{n} square' + 's' * (n != 1)
class Sq:
    """a square grid with a dashed mirror line; squares are (column, row) from the top left. line 'v' = up and down, 'h' = across"""
    def __init__(g, c, r, line, at, H=146, W=220): g.c, g.r, g.line, g.at, g.W = c, r, line, at, W; g.s = min((W - 16) / c, (H - 12) / r); g.x0 = (W - c * g.s) / 2; g.H = g.r * g.s + 12
    def p(g, x, y): return round(g.x0 + x * g.s, 1), round(6 + y * g.s, 1)
    def mir(g, q): return (2 * g.at - 1 - q[0], q[1]) if g.line == 'v' else (q[0], 2 * g.at - 1 - q[1])
    def base(g, shade={}):
        o = ''
        for i in range(g.c):
            for j in range(g.r): x, y = g.p(i, j); o += f'<rect x="{x}" y="{y}" width="{g.s:.1f}" height="{g.s:.1f}" fill="{shade.get((i, j), "#fff")}" stroke="#777" stroke-width="1.2"/>'
        return o
    def mirror(g, c='#111'): a, b = (g.p(g.at, 0), g.p(g.at, g.r)) if g.line == 'v' else (g.p(0, g.at), g.p(g.c, g.at)); d = (0, 5) if g.line == 'v' else (5, 0); return f'<path d="M{a[0] - d[0]} {a[1] - d[1]}L{b[0] + d[0]} {b[1] + d[1]}" stroke="{c}" stroke-width="3.4" stroke-dasharray="7 4"/>'
    def let(g, q, t): x, y = g.p(q[0] + .5, q[1] + .5); z = min(18, g.s * .72); return tx(x, y + z * .36, t, z)
    def poly(g, S, f='none', c='#111'): return '<path d="M' + 'L'.join('%s %s' % g.p(*v) for v in S) + f'Z" fill="{f}" stroke="{c}" stroke-width="2.8" stroke-linejoin="round"/>'
    def count(g, q):
        """1, 2, 3 in the squares from q to the mirror line"""
        k = g.at - q[0] if q[0] < g.at else q[0] - g.at + 1; d = 1 if q[0] < g.at else -1
        return ''.join(tx(g.p(g.at - d * (n - .5), 0)[0], g.p(0, q[1])[1] - 3, str(n), 13, OR) for n in range(1, k + 1))
    def pic(g, b='', shade={}, mc='#111'): return svg(round(g.H), g.base(shade) + b + g.mirror(mc), g.W)
    # the same things for the Best tools (there y goes up)
    def job(g, steps, eq, base=()): return dict(k='gridmap', job='grid', x1=g.c, y1=g.r, nums=False, **{'mx' if g.line == 'v' else 'my': g.at if g.line == 'v' else g.r - g.at}, base=list(base), steps=steps, eq=eq)
    def cell(g, i, q, col, lb=''): x, y = q[0], g.r - 1 - q[1]; return ['sh', i, [[x, y], [x + 1, y], [x + 1, y + 1], [x, y + 1]], col, dict(lb=lb) if lb else {}]
    def shp(g, i, S, col): return ['sh', i, [[x, g.r - y] for x, y in S], col]
    def go(g, i, a, b, lab, col='o'): return ['go', i, a[0], g.r - a[1], b[0], g.r - b[1], col, lab]
G1 = '#FFE45C'; GY = '#BDBDBD'
class S(Base):
    # 1: the square that is the mirror image; shade the other half, mirror line up and down
    def twin(s, i, done=0, draw=False):
        g = Sq(8, 5, 'v', 4)
        if draw: return s.shade(g, done)
        k = s.nx('k', (2, 3, 4)); left = s.nx('side', (True, False)); row = s.r.randint(1, 3); A = (4 - k, row) if left else (3 + k, row); M = g.mir(A)
        slide = (A[0] + 4, row) if left else (A[0] - 4, row); near = [(M[0] + d, row) for d in (-1, 1) if (M[0] + d) // 4 == M[0] // 4]; o = [M] + [slide] * (slide != M) + near + [(M[0], row + 1), (M[0], row - 1)]; o = list(dict.fromkeys(o))[:3]; s.r.shuffle(o); L = dict(zip('BCD', o)); a = next(n for n in L if L[n] == M)
        ls = g.let(A, 'A') + ''.join(g.let(q, n) for n, q in L.items()); sd = 'left' if M[0] < 4 else 'right'; e = lambda q: (q[0] + (1 if q[0] >= 4 else 0), q[1] + .5)
        T = g.job([['Find {A}. Find the mirror line.', g.cell('A', A, 'y', 'A'), *[g.cell(n, q, 'w', n) for n, q in L.items()]], [f'Count from A to the mirror line: |{sqs(k)}|.', g.go('g', e(A), (4, row + .5), str(k))], [f'Count {sqs(k)} on the other side.<br>You stop at [{a}]. // The mirror image is the same number of squares from the line. // *{a}* is the mirror image of A.', g.go('h', (4, row + .5), e(M), str(k)), g.cell(a, M, 'b', a)]], ['Mirror image of A:', a])
        return s.pr('Find the mirror image of square A.', ['Find the line and square A', f'Count to the line: [[{k}]] squares', f'Count again: {k} squares to the {sd}, square [[{a}]]'], f'square {a}', g.pic(ls), g.pic(ls + g.count(A) + g.count(M), {A: G1, M: B5}), a, [T], (f'A is {sqs(k)} from the mirror line.', f'The mirror image is square [{a}].'), (['Fold a paper. Open it.', 'Put a counter on one side.', 'Put a counter on the other side, just as far from the fold.'], ['Draw the grid and the mirror line.', f'Count {k} squares to the line.', f'Count {k} squares on the other side.']), done, st=g.pic(ls, {A: G1}, RE))
    def pat(s, g):
        """3 or 4 squares on one side of the line, at different distances, in one piece"""
        far = s.nx('far' + g.line, (True, False)); n = s.nx('n' + g.line, (3, 4, 5)); I = [(i, j) for i in range(g.c) for j in range(g.r) if ((i if g.line == 'v' else j) < g.at) == far]
        d = lambda q: g.at - .5 - q[0] if g.line == 'v' else g.at - .5 - q[1]
        while True:
            P_ = [s.r.choice(I)]
            while len(P_) < n: P_.append(s.r.choice([q for q in I if q not in P_ and any(abs(q[0] - p[0]) + abs(q[1] - p[1]) == 1 for p in P_)]))
            t = 1 - (g.line == 'v')
            if len({abs(d(q)) for q in P_}) > 1 and min(abs(d(q)) for q in P_) <= 1.5 and len({q[1 - t] for q in P_}) > 1 and not sym(P_): return sorted(P_)
    def shade(s, g, done, across=False):
        P_ = s.pat(g); Q = [g.mir(q) for q in P_]; n = len(P_); W = {'v': 'to the side', 'h': 'up or down'}[g.line]
        T1 = dict(k='symmetry', grid=dict(cols=g.c, rows=g.r), line=g.line, at=g.at, cells=[list(q) for q in P_])
        T2 = g.job([['Find the {shaded squares} and the mirror line.', *[g.cell(f'a{i}', q, 'y') for i, q in enumerate(P_)]], [f'Take one square. Count to the |line|. Count the same on the other side.', g.cell('b0', Q[0], 'b')], [f'Do this for each square. Shade [{n}] squares. // Each square has a partner, just as far from the line. // {n} squares here, *{n} squares* there.', *[g.cell(f'b{i}', q, 'b') for i, q in enumerate(Q) if i]]], ['Shade:', f'{n} squares'])
        return s.pr('Shade squares to make the pattern symmetrical.', ['Count from each square to the mirror line.', 'Count the same on the other side.', f'Shade [[{n}]] squares'], f'{n} squares are shaded on the other side.', g.pic('', {q: GY for q in P_}), g.pic('', {**{q: G1 for q in P_}, **{q: B5 for q in Q}}), str(n), [T1, T2], (f'There are {n} squares on this side.', f'I shade [{n}] squares on the other side.'), (['Put square tiles on one side of a line.', 'Put one tile on the other side for each tile.', 'Fold to check.'], ['Draw the mirror line.', 'Count from each square to the line.', 'Shade the same on the other side.']), done)
    def chTwin(s):
        g = Sq(6, 4, 'v', 3, 104, 170); A = (1, 1); M = (4, 1); f = lambda b='', sh={}, m=RE: g.pic(g.let(A, 'A') + b, {A: G1, **sh}, m)
        return chart('Find the mirror square', 'Where is the mirror image of square A? The dashed line is the mirror line.', [('Find the line', 'Find {y:square A}. Find the {r:mirror line}.', f()), ('Count to the line', 'A is {o:2 squares} from the line. Count A too.', f(g.count(A))), ('Count again', 'Go 2 squares on the other side. Stop {b:here}. {g:✓}', f(g.count(A) + g.count(M), {M: B5}))], 'Do not count from the {r:edge} of the grid. Count from the <b>mirror line</b>.', '“2 squares to the line, then 2 squares on the other side.”')
    # 2: half of a shape
    def half(s, i, done=0, draw=False):
        name = s.nx('nm' + str(draw), ('rectangle', 'rhombus', 'trapezoid', 'triangle')); ask = 'wide' if not draw and s.nx('ask', (0, 1)) else 'name'; left = s.nx('hs', (True, False)); g = Sq(10, 6, 'v', 5)
        while True:
            w = s.r.choice((2, 3, 4)); t = s.r.choice((0, 1)); h = s.r.choice((4, 5) if name != 'rhombus' else (4,)); b = t + h
            if b <= 6 and 2 * w != h: break
        u = s.r.randint(1, w - 1); H = {'rectangle': [(0, t), (w, t), (w, b), (0, b)], 'rhombus': [(0, t), (w, t + h // 2), (0, b)], 'trapezoid': [(0, t), (u, t), (w, b), (0, b)], 'triangle': [(0, t), (w, b), (0, b)]}[name]
        d = -1 if left else 1; A = [(5 + d * x, y) for x, y in H]; M = [(10 - x, y) for x, y in A]; y0 = {'rhombus': t + h // 2}.get(name, b); sd = 'right' if left else 'left'
        full = g.pic(g.poly(A, G1) + g.poly(M, B5)); plain = g.pic(g.poly(A, '#ddd')); far = (5 + d * w, y0); fm = (5 - d * w, y0); yy = min(y0, 5.5) if name != 'rhombus' else y0
        fx = g.p(*far); cnt = g.pic(g.poly(A, '#ddd') + g.count((5 - w if left else 4 + w, y0)) + f'<circle cx="{fx[0]}" cy="{fx[1]}" r="4.5" fill="{OR}"/>', {}, RE)
        st = [['Find the {half} and the mirror line.', g.shp('A', A, 'y')], [f'The far corner is |{sqs(w)}| from the line.', g.go('g', far, (5, y0), str(w))]]
        cv = (['Fold a paper. Cut half of a shape on the fold.', 'Open it.', 'Look at the whole shape.'], ['Draw the mirror line and the half.', 'Count from each corner to the line.', 'Draw the other half.'])
        if ask == 'wide':
            T = g.job(st + [[f'The other half is the same. {w} + {w} = [{2 * w}] squares wide. // The 2 halves match when we fold. // The whole shape is *{2 * w} squares* wide.', g.shp('B', M, 'b'), g.go('h', (5, y0), fm, str(w))]], ['Whole shape:', f'{2 * w} squares wide'])
            return s.pr('This is half of a symmetrical shape. Find the width of the whole shape.', [f'Count each corner: [[{w}]] squares', f'Go across the line: [[{w}]] more', f'Join the corners: {w} + {w} = [[{2 * w}]]'], f'{2 * w} squares', plain, full, str(2 * w), [T], (f'Half is {sqs(w)} wide.', f'The whole shape is [{2 * w}] squares wide.'), cv, done, st=cnt)
        T = g.job(st + [[f'Count {w} on the other side. Join the corners. It is a [{name}]. // Each corner has a partner, just as far from the line. // The whole shape is a *{name}*.', g.shp('B', M, 'b')]], ['It is a', name])
        why = {'rectangle': '4 sides, 4 right angles', 'rhombus': '4 equal sides', 'trapezoid': '4 sides, 1 pair of parallel sides', 'triangle': '3 sides'}[name]
        if draw: return s.pr('Complete the symmetrical shape. The dashed line is the mirror line.', ['Count from each corner to the line.', f'The far corner goes [[{w}]] squares to the {sd} of the line', f'Join the corners. It is a [[{name}]]'], f'It is a {name}.', plain, full, name, [T], (f'The far corner is {sqs(w)} from the line.', f'The whole shape is a [{name}].'), cv, done)
        return s.pr('This is half of a symmetrical shape. Name the whole shape.', [f'Count each corner: [[{w}]] squares', f'Go across the line: [[{w}]] more', f'Join the corners: a [[w|{name}]]'], f'a {name}', plain, full, name, [T], (f'It has {why}.', f'The whole shape is a [{name}].'), cv, done, st=cnt)
    def chHalf(s):
        g = Sq(6, 6, 'v', 3, 116, 170); A = [(3, 0), (1, 5), (3, 5)]; M = [(6 - x, y) for x, y in A]; dt = lambda x, c: '<circle cx="%s" cy="%s" r="5" fill="%s"/>' % (*g.p(x, 5), c); n = lambda q: g.count(q).replace('<text', '<text', 1); f = lambda b, m=RE: g.pic(g.poly(A, G1) + b, {}, m)
        return chart('Complete the shape', 'Half of a shape is shown. The dashed line is the mirror line. What is the whole shape?', [('Count each corner', 'The corner is {o:2 squares} from the line.', f(n((1, 6)) + dt(1, OR))), ('Go across the line', 'Count {o:2 squares} on the other side. Draw a {b:dot}.', f(n((1, 6)) + n((4, 6)) + dt(1, OR) + dt(5, BL))), ('Join the corners', 'Join the dots. It is a {b:triangle}. {g:✓}', f(g.poly(M, B5)))], 'A corner {r:on} the mirror line does not move.', '“The corner is 2 squares from the line, so its partner is 2 squares from the line.”')
    # 3: mirror line across
    def right(s, i, done=0, draw=False):
        g = Sq(8, 6, 'h', 3)
        if draw: return s.shade(g, done, True)
        ok = s.nx('ok', (True, False)); x = s.w(); P_ = s.pat(g); Q = [g.mir(q) for q in P_]; R = Q[:]; n = len(P_)
        if not ok:
            k = s.r.randrange(n); far = Q[k][1] > 2
            c = [q for q in ((Q[k][0], Q[k][1] + 1), (Q[k][0], Q[k][1] - 1), (Q[k][0] + 1, Q[k][1]), (Q[k][0] - 1, Q[k][1])) if q not in Q and 0 <= q[0] < 8 and 0 <= q[1] < 6 and (q[1] > 2) == far]
            if not c: return s.right(i, done, draw)
            R[k] = bad = s.r.choice(c)
        pr_ = [(p, q) for p, q in zip(P_, Q) if q in R]; nr = min(abs(2.5 - q[1]) for q in P_); by = [z for z in pr_ if abs(2.5 - z[0][1]) == nr]; aw = [z for z in pr_ if z not in by]
        an = 'Yes. Each square has a partner.' if ok else 'No. 1 square is in the wrong place.'; w = 'Yes' if ok else 'No'
        key = g.pic('' if ok else (lambda a: f'<path d="M{a[0] - 6} {a[1] - 6}l12 12m0 -12l-12 12" stroke="{RE}" stroke-width="3.4"/>')(g.p(bad[0] + .5, bad[1] + .5)), {**{q: G1 for q in P_}, **{q: B5 for q in R if ok or q != bad}, **({} if ok else {bad: '#F7C6C0'})})
        a = [g.cell(f'a{i}', q, 'y') for i, q in enumerate(P_)]; good = [g.cell(f'b{i}', q, 'b') for i, q in enumerate(R) if ok or q != bad]
        T = g.job([['Find the {first half} and the mirror line.', *a, *[g.cell(f'b{i}', q, 'w') for i, q in enumerate(R)]], ['Count from each square to the |line|. Look for its partner.', *good], [('Each square has a partner.' if ok else '1 square is in the wrong place.') + f'<br>Is {x} right? [{w}]. // Partners are just as far from the line. // ' + (f'The pattern is *symmetrical*.' if ok else 'The pattern is *not* symmetrical.'), *([] if ok else [g.cell(f'b{k}', bad, 'r')])]], [f'Is {x} right?', w])
        return s.pr(f'{x} says: The pattern is symmetrical. Is {x} right?', [f'Nearest squares: [[{len(by)}]] with a partner', f'Squares farther away: [[{len(aw)}]] with a partner', f'Check: [[{0 if ok else 1}]] in the wrong place. Right? [[{w}]]'], an, g.pic('', {q: GY for q in P_ + R}), key, w, [T], ('Each square needs a partner, just as far from the line.', f'Is {x} right? [{w}].'), (['Put square tiles above a line.', 'Put the partners below the line.', 'Check each pair.'], ['Draw the mirror line.', 'Join each square to its partner.', 'Look for a square with no partner.']), done, st=g.pic('', {**{q: GY for q in P_ + R}, **{p: G1 for p, _ in by}, **{q: B5 for _, q in by}}, RE))
    def chRight(s):
        g = Sq(6, 4, 'h', 2, 104, 170); P_ = [(1, 1), (2, 1), (2, 0), (3, 1)]; Q = [g.mir(q) for q in P_]; f = lambda sh, b='': g.pic(b, {**{q: G1 for q in P_}, **sh}, RE); n = lambda q, t: g.let(q, t).replace('#111', OR)
        return chart('Mirror line across', 'Shade squares to make the pattern symmetrical. The mirror line goes across.', [('Nearest squares', 'These touch the line. Their partners are {b:just below} it.', f({q: B5 for q in Q if q[1] == 2})), ('Squares farther away', 'This one is {o:2 squares} up. Go {o:2 squares} down.', f({q: B5 for q in Q}, n((2, 1), '1') + n((2, 0), '2') + n((2, 2), '1') + n((2, 3), '2'))), ('Check', '4 squares {y:above}, 4 squares {b:below}. {g:✓}', f({q: B5 for q in Q}))], 'The number of squares is {r:not enough}. Each square must be in the right place.', '“2 squares up, so 2 squares down.”')
def sym(P_):
    """is the half already the same when it flips on its own line? (then a wrong slide looks right)"""
    a = [q[0] for q in P_]; b = [q[1] for q in P_]; f = lambda t: {(min(a) + max(a) - q[0], q[1]) if t else (q[0], min(b) + max(b) - q[1]) for q in P_} == set(P_); return f(0) or f(1)
def lessons():
    q = 'g3-complete-a-symmetric-figure'; s = S(q); return {q: lesson(q, s, [('Find the mirror square', s.chTwin(), s.twin), ('Complete the shape', s.chHalf(), s.half), ('Mirror line across', s.chRight(), s.right)], index()[q], (0, 1))}
