"""Kindergarten to Grade 2: minimal help domain tests. n(a, b) = the number of Version A, of Version B."""
from draw import *
from draw import _

D = {}
def dom(slug):
    def add(f): D[slug] = f; return f
    return add


# ------------------------------------------------------------------ Kindergarten (the teacher reads the words)
@dom('k-cc')
def _k_cc():
    a, b, c = n(7, 6), n(9, 8), n(16, 18); st, s2, s3 = n(6, 8), n(27, 46), n(14, 23)
    m, l = n(8, 7), n(6, 9)
    return [page(
        box('K.CC.A.1', 'Count. Write the missing numbers.', [eq(f'{st}, {st + 1}, _, {st + 3}, _, {st + 5}', st + 2, st + 4), eq(f'{s2}, {s2 + 1}, _, _, {s2 + 4}', s2 + 2, s2 + 3), eq(n('20, 30, _, 50, _, 70', '40, 50, _, 70, _, 90'), n(40, 60), n(60, 80))], full=1),
        box('K.CC.A.2', f'Count on.', [Q(f'{s3}, ' + ', '.join(_(s3 + i, 15) for i in range(1, 6)))], full=1),
        box('K.CC.A.3', 'How many? Write the number.', [Q(dots(a) + '<br>' + _(a, 18)), Q(frames(c) + '<br>' + _(c, 18))], c=2, full=1), rows=[1.25, .6, 1.15]),
        page(
        box('K.CC.B.4', 'Count. How many?', [Q(scatter(b, 66, 40, OR) + '<br>' + _(b, 18))]),
        box('K.CC.B.5', f'Draw {n(12, 14)} circles.', [Q(svg(70, 46, '') if not S.key else dots(n(12, 14), 5, 3.2, c='#F7B4B4'))]),
        box('K.CC.C.6', 'Circle the group with more.', [Q(dots(m, 4, 3.4, c=GR) + '<br>' + dots(l, 4, 3.4, c=OR) + note(f'{"green" if m > l else "orange"} ({max(m, l)})'))]),
        box('K.CC.C.7', 'Circle the greater number.', [Q(ch(n([4, 7], [8, 5]), n(7, 8), 14)), Q(ch(n([10, 9], [6, 9]), n(10, 9), 14)), Q(ch(n([3, 8], [10, 7]), n(8, 10), 14))]))]


@dom('k-nbt')
def _k_nbt():
    a, b, c, d, e = n(3, 5), n(6, 4), n(17, 18), n(12, 16), n(15, 13)
    return [page(
        box('K.NBT.A.1', 'Write the missing number.', [eq(f'10 + {n(4, 2)} = _', n(14, 12)), eq(f'10 + _ = {n(18, 17)}', n(8, 7)), eq(f'{n(11, 19)} = 10 + _', n(1, 9)), eq(f'{n(16, 14)} = _ + {n(6, 4)}', 10)], c=2, full=1),
        box('K.NBT.A.1', 'Write the number.', [Q(frames(10 + a) + '<br>10 + ' + _(a, 14) + ' = ' + _(10 + a, 16))]),
        box('K.NBT.A.1', 'How many tens and ones?', [Q(blocks(0, 1, b, 3) + '<br>' + _(1, 12) + ' ten ' + _(b, 12) + ' ones')]), rows=[1, 1]),
        page(
        box('K.NBT.A.1', f'Draw {c}.', [Q(frames(0, ans=c, s=13))], full=1),
        box('K.NBT.A.1', 'Tens and ones', [Q(f'{d} = ' + _(1, 12) + ' ten ' + _(d - 10, 12) + ' ones'), Q('1 ten ' + f'{e - 10} ones = ' + _(e, 16)), Q(f'{n(19, 11)} = ' + _(1, 12) + ' ten ' + _(n(9, 1), 12) + n(' ones', ' one'))], full=1), rows=[1, 1.2])]


@dom('k-oa')
def _k_oa():
    r, g, x, y, w = n(3, 4), n(5, 2), n(9, 8), n(4, 3), n(7, 6)
    return [page(
        box('K.OA.A.1', 'Write the answer.', [Q(dots(n(6, 7), cross=n(2, 3)) + '<br>' + eq(f'{n(6, 7)} − {n(2, 3)} = _', 4)), Q(f'Draw {n(4, 5)} + {n(3, 2)}.<br><br><br><br>' + eq(f'{n(4, 5)} + {n(3, 2)} = _', 7))], c=2, full=1),
        box('K.OA.A.2', 'Listen. Solve.', [T(f'{r} red balls. {g} blue balls. How many balls in all?<br><br><br><br>' + _(r + g, 18)), T(f'{x} birds. {y} birds fly away. How many birds are left?<br><br><br><br>' + _(x - y, 18))], c=2, full=1), rows=[1, 1.15]),
        page(
        box('K.OA.A.3', f'Make {w} in 2 ways.', [Q(f'{w} = {_(n(1, 1))} + {_(n(6, 5))}'), Q(f'{w} = {_(n(2, 2))} + {_(n(5, 4))}' + note('or any 2 different ways'))]),
        box('K.OA.A.4', 'Make 10.', [eq(f'{n(6, 7)} + _ = 10', n(4, 3)), eq(f'{n(3, 1)} + _ = 10', n(7, 9)), eq(f'_ + {n(5, 8)} = 10', n(5, 2))]),
        box('K.OA.A.5', 'Add or subtract.', [eq(f'{p} {o} {q} = _', p + q if o == '+' else p - q) for p, o, q in n([(2, '+', 3), (4, '−', 1), (1, '+', 2), (5, '−', 3), (4, '+', 0), (3, '−', 3)], [(1, '+', 4), (5, '−', 2), (2, '+', 2), (4, '−', 3), (0, '+', 3), (2, '−', 1)])], c=2, full=1))]


@dom('k-md')
def _k_md():
    A, B = n(58, 34), n(36, 52); sh = n('ttcstcct', 'cstsctss'); P = {'t': TRI, 's': SQ, 'c': 'circle'}
    glass = lambda w, h, x: rec(x, 40 - h, w, h, '#fff', INK, .8) + rec(x + .6, 40 - h + 3, w - 1.2, h - 3.6, '#BFE0FA', 'none', 0)
    gl = n((16, 34, 12, 14), (11, 14, 19, 33))
    ele = n(('An elephant is', 'heavy', 'light'), ('A feather is', 'light', 'heavy')); tr = n(('A tree is', 'tall', 'short'), ('A pencil is', 'short', 'tall'))
    return [page(
        box('K.MD.A.1', 'Circle the word.', [Q(f'{t[0]}<br><br>{ch(n(["heavy", "light"], ["heavy", "light"]) if "heavy" in t else ["tall", "short"], t[1], 9)}') for t in (ele, tr)], c=2, full=1),
        box('K.MD.A.2', 'Circle the longer one.', [Q(svg(64, 30, rec(1, 3, A, 7, YE) + rec(1, 18, B, 7, GR) + (ring(1 + max(A, B) / 2, 6.5 if A > B else 21.5, max(A, B) / 2 + 1, 5.6) if S.key else ''), 70))]),
        box('K.MD.A.2', 'Circle the one that holds more.', [Q(svg(60, 44, glass(gl[0], gl[1], 6) + glass(gl[2], gl[3], 34) + (ring(6 + gl[0] / 2 if S.v == 0 else 34 + gl[2] / 2, 23, 13, 19) if S.key else ''), 66))]), rows=[.7, 1]),
        page(
        box('K.MD.B.3', 'Count each kind of shape.', [*[Q('<span class="row">' + svg(12, 12, cir(6, 6, 4.6, SOFT) if P[z] == 'circle' else pol([(p * 12, q * 12) for p, q in P[z]]), 16) + _(sh.count(z), 18) + '</span>') for z in n('cst', 'tcs')],
            Q('Circle the kind with the most. ' + ch(['circle', 'square', 'triangle'], {'c': 'circle', 's': 'square', 't': 'triangle'}[max('cst', key=sh.count)] if len({sh.count(z) for z in 'cst'}) == 3 else [k for k, z in (('circle', 'c'), ('square', 's'), ('triangle', 't')) if sh.count(z) == max(sh.count(q) for q in 'cst')], 3))], full=1, art=shapes([('', P[z]) for z in sh], 150, 4, names=0)))]


@dom('k-g')
def _k_g():
    ball = lambda up: svg(44, 46, rec(10, 14 if up else 6, 24, 24, YE) + cir(22, 8 if up else 38, 6, OR))
    beside = svg(60, 32, rec(n(8, 22), 6, 24, 24, YE) + cir(n(42, 12), 24, 6, OR)); two = n(('square', 'triangle'), ('triangle', 'rectangle'))
    draw = {'square': SQ, 'triangle': TRI, 'rectangle': RC}
    it = n([('A', TRI), ('B', SQ), ('C', TRI2), ('D', 'circle'), ('E', RC), ('F', TRI3)], [('A', RC), ('B', TRI), ('C', 'circle'), ('D', RC2), ('E', rg(6)), ('F', RC)])
    so = n([('ball', 'sphere', 'solid'), ('square', None, 'flat')], [('box', 'cube', 'solid'), ('circle', 0, 'flat')])
    return [page(
        box('K.G.A.1', 'Where is the ball? Circle.', [Q('<span class="row" style="gap:6mm">' + ball(n(1, 0)) + '</span>' + ch(['above', 'below'], n('above', 'below')))]),
        box('K.G.A.1', 'Where is the ball? Circle.', [Q(beside + '<br>' + ch(['next to', 'under'], 'next to'))]),
        box('K.G.A.2', f'Circle all the {n("triangles", "rectangles")}.', [Q(shapes(it, 150, 6, n('ACF', 'ADF'), names=0))], full=1),
        box('K.G.A.3', 'Flat or solid? Circle.', [Q('<span class="row" style="gap:9mm">' + (solid(z[1], 22) if z[1] else svg(24, 24, rec(3, 3, 18, 18, SOFT) if z[1] is None else cir(12, 12, 9.5, SOFT))) + ch(['flat', 'solid'], z[2]) + '</span>') for z in so], c=2, full=1), rows=[1.1, .7, .8]),
        page(
        box('K.G.B.4', 'Count the sides and corners.', [Q('<span class="row" style="gap:4mm">' + svg(30, 30, pol([(x * 30, y * 30) for x, y in n(SQ2, TRI2)]), 27) + f'<span class="nw">{_(n(4, 3), 9)} sides<br>{_(n(4, 3), 9)} corners</span></span>'), Q('<span class="row" style="gap:4mm">' + svg(30, 30, pol([(x * 30, y * 30) for x, y in rg(n(6, 5), n(0, -90))]), 27) + f'<span class="nw">{_(n(6, 5), 9)} sides<br>{_(n(6, 5), 9)} corners</span></span>')], c=2, full=1),
        *[box('K.G.B.5', f'Draw a {t}.', [Q(svg(60, 44, pol([(8 + x * 44, y * 44) for x, y in draw[t]], '#fff', RED)) if S.key else svg(60, 44, ''))]) for t in two],
        box('K.G.B.6', n('Draw 1 line. Make 2 triangles.', 'Draw 1 line. Make 2 squares.'), [Q(svg(70, 36, pol(n([(19, 2), (51, 2), (51, 34), (19, 34)], [(3, 2), (67, 2), (67, 34), (3, 34)])) + (n(ln(19, 2, 51, 34, RED, 1), ln(35, 2, 35, 34, RED, 1)) if S.key else '')))], full=1), rows=[.9, 1, .85])]


# ------------------------------------------------------------------ Grade 1
@dom('g1-nbt')
def _g1_nbt():
    s, t, u = n(97, 108), n(62, 81), n(52, 73); p, q = n(47, 64), n(35, 28); a, b = n(38, 46), n(5, 7); c, d = n(4, 5), n(30, 20)
    return [page(
        box('1.NBT.A.1', 'Count. Write the missing numbers.', [eq(f'{s}, {s + 1}, _, _, {s + 4}', s + 2, s + 3), eq(f'{t}, {t - 1}, _, _, {t - 4}', t - 2, t - 3)], full=1),
        box('1.NBT.B.2', 'Tens and ones', [Q(f'{p} = {_(p // 10)} tens {_(p % 10)} ones'), Q(f'{q // 10} tens {q % 10} ones = {_(q)}'), Q('<span class="row" style="gap:8mm">' + blocks(0, u // 10, u % 10, 2.6) + _(u, 18) + '</span>')], full=1),
        box('1.NBT.B.3', 'Write &lt;, &gt; or =.', [Q(cmp_(x, y)) for x, y in n([(34, 43), (71, 69), (58, 58), (90, 89)], [(52, 25), (67, 76), (80, 79), (41, 41)])]),
        box('1.NBT.C.5', '10 more or 10 less', [Q(f'10 more than {n(46, 57)}<br>{_(n(56, 67))}'), Q(f'10 less than {n(83, 74)}<br>{_(n(73, 64))}'), eq(f'{n(59, 38)} + 10 = _', n(69, 48)), eq(f'{n(72, 95)} − 10 = _', n(62, 85))]), rows=[.72, 1, 1.2]),
        page(
        box('1.NBT.C.6', 'Subtract.', [eq(f'{x} − {y} = _', x - y, w=10) for x, y in n([(60, 40), (90, 20), (80, 30)], [(70, 30), (90, 60), (50, 20)])], c=3, full=1),
        *[work('1.NBT.C.4', Q(f'{x} + {y}'), x + y, head='Add. Show your work.') for x, y in n([(45, 30), (36, 7)], [(27, 50), (58, 6)])],
        work('1.NBT.C.4', f'Sara has {a} stickers. She gets {b} more stickers. How many stickers does Sara have now?', a + b, 'stickers'),
        work('1.NBT.C.4', f'A shop has {c} boxes of 10 pens. It gets {d} more pens. How many pens are there now?', c * 10 + d, 'pens'), rows=[.3, 1, 1])]


@dom('g1-oa')
def _g1_oa():
    a, b = n(8, 9), n(6, 4); t, y = n(15, 13), n(9, 6); p, q, r = n((4, 6, 5), (7, 2, 8)); d1, d2 = n(13, 15), n(7, 8)
    tf = n([('9 + 3 = 12', 1), ('17 = 12 + 6', 0), ('8 + 2 = 7 + 3', 1), ('14 − 5 = 10', 0)], [('16 = 9 + 7', 1), ('6 + 5 = 12', 0), ('9 + 1 = 5 + 4', 0), ('13 − 4 = 9', 1)])
    for s, z in tf: S.log.append((s, ('T' if z else 'F',)))
    return [page(
        box('1.OA.C.6', 'Add or subtract.', [eq(f'{x} {o} {z} = _', x + z if o == '+' else x - z) for x, o, z in n([(6, '+', 2), (7, '−', 4), (9, '+', 5), (14, '−', 8), (8, '+', 8), (12, '−', 3), (10, '+', 7), (16, '−', 9), (7, '+', 6)], [(5, '+', 3), (9, '−', 6), (8, '+', 6), (13, '−', 7), (9, '+', 9), (11, '−', 4), (10, '+', 4), (17, '−', 8), (5, '+', 7)])], c=3, full=1),
        box('1.OA.B.3', 'Write the answer.', [Q(f'{a + 1} + {b} = {a + b + 1}<br>' + eq(f'{b} + {a + 1} = _', a + b + 1)), eq(n('2 + 7 + 8 = _', '6 + 9 + 4 = _'), n(17, 19))]),
        box('1.OA.B.4', 'Write the missing numbers.', [Q(eq(f'{d2} + _ = {d1}', d1 - d2) + '<br>' + eq(f'{d1} − {d2} = _', d1 - d2)), Q(eq(f'{n(6, 4)} + _ = {n(11, 12)}', n(5, 8)) + '<br>' + eq(f'{n(11, 12)} − {n(6, 4)} = _', n(5, 8)))])),
        page(
        box('1.OA.D.7', 'True or false? Circle.', [Q(f'{s}<br>' + ch(['True', 'False'], 'True' if z else 'False', 5)) for s, z in tf], c=2, full=1),
        box('1.OA.D.8', 'Write the missing number.', [eq(f'_ + {n(6, 5)} = {n(14, 13)}', 8), eq(f'11 − _ = {n(2, 5)}', n(9, 6)), eq(f'{n(19, 18)} = _ + {n(9, 10)}', n(10, 8))]),
        box('1.OA.C.5', 'Count on. Count back.', [eq(f'{n(9, 8)}, _, _, _', *[n(9, 8) + i for i in (1, 2, 3)]), eq(f'{n(14, 17)}, _, _, _', *[n(14, 17) - i for i in (1, 2, 3)]), eq(f'{n(12, 15)} + 3 = _', n(15, 18)), eq(f'{n(16, 13)} − 2 = _', n(14, 11))])),
        page(
        work('1.OA.A.1', f'Omar has {a} red blocks and {b} blue blocks. How many blocks does Omar have?', a + b, 'blocks'),
        work('1.OA.A.1', f'There are {t} children. {y} children are boys. How many children are girls?', t - y, 'girls'),
        work('1.OA.A.1', f'Reem has {n(12, 14)} pens. Sara has {n(7, 9)} pens. How many more pens does Reem have than Sara?', 5, 'more pens'),
        work('1.OA.A.2', f'Noor picks {p} flowers. Ali picks {q} flowers. Huda picks {r} flowers. How many flowers in all?', p + q + r, 'flowers')),
        page(
        work('1.OA.A.1', n('There are 14 dates on a plate. Huda eats 6 dates. How many dates are left?', 'There are 16 cars. 7 cars drive away. How many cars are left?'), n(8, 9), n('dates', 'cars'), full=1),
        work('1.OA.A.1', n('Khalid has 7 stickers. He gets some more. Now he has 13 stickers. How many stickers did he get?', 'Sara has 8 shells. She finds some more. Now she has 15 shells. How many shells did she find?'), n(6, 7), n('stickers', 'shells'), full=1))]


@dom('g1-md')
def _g1_md():
    L = n([('A', 46), ('B', 62), ('C', 30)], [('A', 60), ('B', 26), ('C', 44)]); o = ', '.join(k for k, z in sorted(L, key=lambda z: z[1])); r = n((8, 5, 3), (4, 9, 6)); k1, k2 = n(6, 8), n(9, 5)
    lin = svg(74, 34, ''.join(tx(3, 8 + i * 11, k, 5.4, BL) + rec(9, 3.5 + i * 11, z, 5.4, [YE, GR, B5][i]) for i, (k, z) in enumerate(L)))
    ti = n([(2, 0), (10, 30)], [(5, 0), (8, 30)]); dr = n([(7, 0), (4, 30)], [(11, 0), (1, 30)])
    return [page(
        box('1.MD.A.1', 'Order from shortest to longest.', [Q(lin + '<br>' + _(o, 40))]),
        box('1.MD.A.1', 'Solve.', [T(n('Rope A is longer than rope B. Rope B is longer than rope C. Which rope is the longest?', 'Pen A is shorter than pen B. Pen B is shorter than pen C. Which pen is the longest?') + '<br><br>' + _(n('A', 'C'), 24))]),
        box('1.MD.A.2', 'How many cubes long?', [Q(cubes(k1, k1) + '<br>' + _(k1) + ' cubes')]),
        box('1.MD.A.2', 'How many cubes long?', [Q(cubes(k2, k2, c=OR) + '<br>' + _(k2) + ' cubes')]), rows=[1.05, .8]),
        page(
        box('1.MD.B.3', 'Write the time.', [Q(clock(h, m, mm=40) + '<br>' + _(f'{h}:{m:02}', 26)) for h, m in ti], c=2, full=1),
        box('1.MD.B.3', 'Draw the hands.', [Q(clock(h, m, 0, 40, 1) + f'<br>{h}:{m:02}') for h, m in dr], c=2, full=1)),
        page(
        box('1.MD.C.4', 'Children picked a fruit. Use the table.', [
            T(f'How many children picked apple? {_(r[0])}'), T(f'Which fruit has the most children? {_(["apple", "banana", "orange"][r.index(max(r))], 28)}'), T(f'How many more children picked {n("apple than orange", "banana than apple")}? {_(n(r[0] - r[2], r[1] - r[0]))}'), T(f'How many children in all? {_(sum(r))}')], full=1, art=table([['Fruit', 'Children'], ['apple', r[0]], ['banana', r[1]], ['orange', r[2]]], w=36, fs=17)))]


@dom('g1-g')
def _g1_g():
    it = n([('A', TRI), ('B', OPEN), ('C', TRI2), ('D', SQ), ('E', TRI3), ('F', CURVY)], [('A', RC), ('B', TZ), ('C', SQ2), ('D', RC2), ('E', PA), ('F', TRI)])
    P = lambda ps, x, y, g: pol([(x + a * g, y + b * g) for a, b in ps])
    return [page(
        box('1.G.A.1', f'Circle all the {n("triangles", "rectangles")}.', [Q(shapes(it, 150, 6, n('ACE', 'ACD'), names=0))], full=1),
        box('1.G.A.1', 'Count the sides and corners.', [Q('<span class="row" style="gap:4mm">' + svg(30, 30, pol([(x * 30, y * 30) for x, y in ps]), 27) + f'<span class="nw">{_(k, 10)} sides<br>{_(k, 10)} corners</span></span>') for ps, k in n([(rg(5), 5), (RH, 4)], [(rg(6, 0), 6), (TZ, 4)])], c=2, full=1),
        box('1.G.A.1', f'Draw a shape with {n(3, 4)} straight sides.', [Q(svg(60, 44, '') if not S.key else note(f'any closed shape with {n(3, 4)} straight sides'))]),
        box('1.G.A.1', 'How many faces?', [Q(solid(n('cube', 'prism'), 34) + '<br>' + _(6) + ' faces')]), rows=[.6, .8, 1]),
        page(
        box('1.G.A.2', n('Draw lines. Make 4 triangles.', 'Draw 1 line. Make 2 triangles.'), [Q(svg(60, 44, pol([(10, 2), (50, 2), (50, 42), (10, 42)]) + ((ln(10, 2, 50, 42, RED, 1) + (ln(50, 2, 10, 42, RED, 1) if S.v == 0 else '')) if S.key else '')) + note('one way'))]),
        box('1.G.A.2', 'What new shape can they make? Circle.', [Q(n(svg(60, 26, rec(4, 3, 20, 20, SOFT) + rec(34, 3, 20, 20, SOFT)), svg(60, 26, P([(0, 0), (0, 1), (1, 1)], 4, 3, 20) + P([(0, 0), (1, 0), (1, 1)], 34, 3, 20))) + '<br>' + ch(n(['rectangle', 'circle'], ['square', 'circle']), n('rectangle', 'square')))]),
        box('1.G.A.3', 'How much is shaded? Circle.', [Q(pie(*n((1, 2), (1, 4)), 15) + ch(['half', 'quarter'], n('half', 'quarter'), 4)), Q(bar(*n((1, 4), (1, 2)), 60, 14) + ch(['half', 'quarter'], n('quarter', 'half'), 4))]),
        box('1.G.A.3', n('Make 4 equal parts. Shade 1 part.', 'Make 2 equal parts. Shade 1 part.'), [Q(svg(60, 44, rec(6, 4, 48, 34, '#fff')) if not S.key else svg(60, 44, ''.join(rec(6 + i * 48 / n(4, 2), 4, 48 / n(4, 2), 34, '#F7B4B4' if i == 0 else '#fff', RED) for i in range(n(4, 2)))))]),
        box('1.G.A.3', 'The 2 shapes are the same size. Which shaded part is smaller?', [Q('<span class="row" style="gap:5mm">A ' + n(pie(1, 2, 15), bar(1, 4, 42, 22)) + ' &nbsp; B ' + n(pie(1, 4, 15), bar(1, 2, 42, 22)) + ' &nbsp; ' + ch(['A', 'B'], n('B', 'A'), 6) + '</span>')], full=1), rows=[1, 1, .62])]


# ------------------------------------------------------------------ Grade 2
@dom('g2-nbt')
def _g2_nbt():
    a, b, c, d = n((5, 3, 6, 0), (4, 7, 2, 0)); h = n((2, 4, 3), (3, 1, 5)); w1 = n(('four hundred eighteen', 418), ('six hundred thirty-two', 632)); e = n(725, 846)
    return [page(
        box('2.NBT.A.1', 'Write the number.', [Q(f'{a} hundreds {b} tens {c} ones<br>{_(a * 100 + b * 10 + c, 22)}'), Q(blocks(*h, 1.7) + '<br>' + _(h[0] * 100 + h[1] * 10 + h[2], 22))], fs=15),
        box('2.NBT.A.3', 'Write the number.', [Q(f'{w1[0]}<br>{_(w1[1], 22)}'), Q(f'{e} = {_(e // 100 * 100, 16)} + {_(e // 10 % 10 * 10, 13)} + {_(e % 10, 10)}')], fs=15),
        box('2.NBT.A.2', 'Skip count.', [eq(s.replace('?', '_'), *x, w=12) for s, x in n([('85, 90, ?, ?, 105', (95, 100)), ('370, 380, ?, ?, 410', (390, 400)), ('300, 400, ?, 600, ?', (500, 700))], [('75, 80, ?, ?, 95', (85, 90)), ('580, 590, ?, ?, 620', (600, 610)), ('500, 600, ?, 800, ?', (700, 900))])], fs=15),
        box('2.NBT.A.4', 'Write &lt;, &gt; or =.', [Q(cmp_(x, y)) for x, y in n([(364, 346), (508, 580), (729, 729)], [(275, 257), (609, 690), (431, 431)])]),
        box('2.NBT.B.8', 'Add or subtract in your head.', [eq(f'{x} {o} {y} = _', x + y if o == '+' else x - y, w=16) for x, o, y in n([(453, '+', 10), (628, '−', 100), (390, '+', 100), (715, '−', 10)], [(562, '+', 100), (847, '−', 10), (290, '+', 10), (936, '−', 100)])], c=2, full=1), rows=[1.05, 1, .6]),
        page(
        *[work('2.NBT.B.5', Q(f'{x} {o} {y}'), x + y if o == '+' else x - y, head='Show your work.') for x, o, y in n([(47, '+', 38), (72, '−', 45)], [(56, '+', 27), (83, '−', 36)])],
        *[work('2.NBT.B.7', Q(f'{x} {o} {y}'), x + y if o == '+' else x - y, head='Show your work.') for x, o, y in n([(364, '+', 258), (531, '−', 176)], [(457, '+', 285), (624, '−', 358)])]),
        page(
        work('2.NBT.B.6', Q(n('23 + 14 + 36 + 17', '35 + 12 + 25 + 18')), n(90, 90), head='Add. Show your work.'),
        work('2.NBT.B.7', f'A school has {n(236, 318)} girls and {n(248, 275)} boys. How many children are there?', n(484, 593), 'children'),
        work('2.NBT.A.1', f'A bag holds 10 pens. How many bags make {n(200, 300)} pens?', n(20, 30), 'bags'),
        explain('2.NBT.B.9', n('Ali says 48 + 30 = 51. Is Ali right? How do you know?', 'Huda says 65 − 20 = 63. Is Huda right? How do you know?'), n('No. 30 is 3 tens. 4 tens + 3 tens = 7 tens. 48 + 30 = 78.', 'No. 20 is 2 tens. 6 tens − 2 tens = 4 tens. 65 − 20 = 45.')))]


@dom('g2-oa')
def _g2_oa():
    a, b = n(24, 37), n(15, 26); p, q, r = n((21, 14, 10), (33, 12, 20)); g, k = n((3, 5), (4, 3)); m, t = n(62, 71), n(25, 34)
    return [page(
        box('2.OA.B.2', 'Add or subtract.', [eq(f'{x} {o} {y} = _', x + y if o == '+' else x - y) for x, o, y in n([(8, '+', 7), (15, '−', 6), (9, '+', 4), (13, '−', 8), (6, '+', 6), (17, '−', 9), (5, '+', 8), (12, '−', 7), (9, '+', 9), (14, '−', 5), (7, '+', 9), (11, '−', 8)], [(9, '+', 6), (14, '−', 8), (7, '+', 5), (16, '−', 7), (8, '+', 8), (13, '−', 6), (4, '+', 9), (11, '−', 5), (7, '+', 7), (18, '−', 9), (8, '+', 9), (12, '−', 4)])], c=3, full=1),
        box('2.OA.C.3', 'Odd or even? Circle.', [Q(f'{x}: &nbsp; ' + ch(['odd', 'even'], 'odd' if x % 2 else 'even', 5)) for x in n((8, 13, 17), (15, 6, 18))]),
        box('2.OA.C.4', 'Write the addition.', [Q(array(g, k, d=3.6) + '<br>' + '<span class="nw">' + ' + '.join(_(k, 8) for i in range(g)) + ' = ' + _(g * k, 10) + '</span>')], fs=16)),
        page(
        work('2.OA.A.1', f'There are {a} cats and {b} dogs. How many animals are there?', a + b, 'animals'),
        work('2.OA.A.1', f'Khalid has {m} cards. He gives {t} cards to Reem. How many cards does Khalid have left?', m - t, 'cards'),
        work('2.OA.A.1', f'{p} boys and {q} girls are in the gym. Then {r} children leave. How many children are left?', p + q - r, 'children', 'Solve. Show both steps.'),
        explain('2.OA.C.3', f'Is {n(16, 14)} the sum of 2 equal numbers? Write the 2 numbers. Is {n(16, 14)} odd or even?', n('Yes. 8 + 8 = 16. 16 is even.', 'Yes. 7 + 7 = 14. 14 is even.')))]


@dom('g2-md')
def _g2_md():
    L, w = n(5, 6), n(4, 3); A, B = n(7, 6), n(3, 2); a, b = n(48, 56), n(14, 27); c, d = n(35, 28), n(27, 34); h = n((9, 25), (4, 40)); cnt = n([2, 3, 1, 2], [1, 2, 4, 1]); r = n([('cat', 6), ('dog', 8), ('fish', 3)], [('cat', 7), ('dog', 4), ('fish', 5)]); g = n([('apple', 4), ('banana', 7), ('grape', 3), ('orange', 6)], [('bus', 5), ('car', 7), ('walk', 2), ('bike', 4)])
    two = svg(94, 26, rec(3, 2, A * 11, 7, YE) + rec(3, 13, B * 11, 7, GR) + tx(5, 7.2, f'{A} cm', 4.4, a='start') + tx(5, 18.2, f'{B} cm', 4.4, a='start'), 82)
    return [page(
        box('2.MD.A.1', 'How long is the bar?', [Q(ruler(7, 11, L, w=82) + '<br>' + _(L) + ' inches')]),
        box('2.MD.A.4', 'How much longer is the yellow bar?', [Q(two + '<br>' + _(A - B) + ' cm')]),
        box('2.MD.A.2', 'Inches or centimeters?', [T(f'A pencil is {n(6, 7)} inches long. Now measure it in centimeters. Will the number be more or less than {n(6, 7)}?<br><br>' + ch(['more', 'less'], 'more'))]),
        box('2.MD.A.3', 'Circle the best estimate.', [T(z + '<br>' + ch(o, x)) for z, o, x in n([('How long is a new pencil?', ['7 inches', '7 feet'], '7 inches'), ('How tall is a door?', ['2 cm', '2 m'], '2 m')], [('How long is a bus?', ['12 cm', '12 m'], '12 m'), ('How long is a spoon?', ['6 inches', '6 feet'], '6 inches')])]),
        box('2.MD.B.6', 'Write the missing numbers on the number line.', [Q(nlb(*n((0, 100, 10, {0: 0, 10: 100, 5: 50}, (3, 8)), (0, 50, 10, {0: 0, 10: 50, 4: 20}, (2, 7)))))], full=1), rows=[1, 1, .6]),
        page(
        work('2.MD.B.5', f'A stick is {a} cm long. A straw is {b} cm shorter. How long is the straw?', a - b, 'cm'),
        work('2.MD.B.5', f'A blue ribbon is {c} inches long. A red ribbon is {d} inches long. How long are the 2 ribbons together?', c + d, 'inches'),
        box('2.MD.C.7', 'Write the time. Circle a.m. or p.m.', [Q(clock(*h, mm=38) + '<br>' + _(f'{h[0]}:{h[1]:02}', 24)), T(n('Sara is at school in the morning.', 'Omar plays football after school.').replace('football', 'soccer') + '<br>' + ch(['a.m.', 'p.m.'], n('a.m.', 'p.m.')))]),
        work('2.MD.C.8', n('Noor has a QR 10 note, a QR 5 note and three QR 1 notes. How much money does Noor have?', 'Ali has two QR 10 notes, a QR 5 note and two QR 1 notes. How much money does Ali have?'), n('QR 18', 'QR 27'))),
        page(
        box('2.MD.D.9', 'The crayons are ' + ', '.join(str(z) for z in n([3, 2, 5, 3, 2, 3, 4, 5], [4, 3, 2, 4, 5, 4, 3, 4])) + ' inches long. Draw an X for each crayon.', [Q(lineplot([2, 3, 4, 5], cnt, 120, 'Length in inches', blank=1) if S.key else lineplot([2, 3, 4, 5], [5, 0, 0, 0], 120, 'Length in inches', blank=1))], full=1),
        box('2.MD.D.10', 'Use the graph.', [T(f'How many children have a dog? {_(r[1][1])}'), T(f'How many {n("more children have a cat than a fish", "more children have a cat than a dog")}? {_(n(r[0][1] - r[2][1], r[0][1] - r[1][1]))}'), T(f'How many children in all? {_(sum(z for k_, z in r))}')], full=1, side=1, art=bars(r, 10, 2, title='Our pets', w=84, h=62))),
        page(
        box('2.MD.B.6', 'Use the number line to solve.', [Q(nl(0, 100, 20, {i: i * 5 for i in range(0, 21, 2)}, w=168, ap=[(z // 5, z)]) + eq(f'{x} {o} {y} = _', z, w=18)) for x, o, y, z in n([(40, '+', 25, 65), (80, '−', 35, 45)], [(20, '+', 55, 75), (90, '−', 25, 65)])], full=1),
        box('2.MD.D.10', 'Use the table. Draw the bars on the graph.', [Q(bars([(k_, z if S.key else 0) for k_, z in g], 8, 1, title=n('Fruit we like', 'How we get to school'), w=112, h=86))], full=1, side=1, art=table([[n('Fruit', 'Way'), 'Children'], *g], w=26, fs=14)))]
def nlb(lo, hi, k, lab, miss, w=170):          # number line with boxes to fill
    X = lambda i: 7 + i * (w - 14) / k; st = (hi - lo) // k
    s = ln(2, 8, w - 2, 8, INK, .7) + ''.join(ln(X(i), 5.4, X(i), 10.6) + (tx(X(i), 17, lab[i], 5.4) if i in lab else '') for i in range(k + 1))
    s += ''.join(rec(X(i) - 6, 12.4, 12, 8.4) + (tx(X(i), 18.6, lo + i * st, 5.4, RED) if S.key else '') for i in miss); return svg(w, 22, s)


@dom('g2-g')
def _g2_g():
    r, c = n((3, 4), (2, 5)); it = n([('A', rg(5)), ('B', KT), ('C', rg(6, 0)), ('D', TRI3)], [('A', rg(6, 0)), ('B', TRI2), ('C', rg(5)), ('D', RH)]); nm = {'A': n('pentagon', 'hexagon'), 'B': n('quadrilateral', 'triangle'), 'C': n('hexagon', 'pentagon'), 'D': n('triangle', 'quadrilateral')}; k = n('C', 'A')
    way = lambda o: svg(36, 36, mm=30, body=rec(2, 2, 32, 32) + ((''.join(ln(2 + 8 * i, 2, 2 + 8 * i, 34, RED, .8) for i in (1, 2, 3)) if o else ln(18, 2, 18, 34, RED, .8) + ln(2, 18, 34, 18, RED, .8)) if S.key else ''))
    return [page(
        box('2.G.A.1', 'Write the letter.', [Q(f'{t}: {_(next(z for z in nm if nm[z] == t), 14)}') for t in ('triangle', 'quadrilateral', 'pentagon', 'hexagon')], c=2, full=1, fs=16, art=shapes(it, 150, 4)),
        box('2.G.A.1', f'Draw a shape with {n(5, 4)} sides and {n(5, 4)} angles.', [Q(svg(60, 50, '') if not S.key else note(f'any {n("pentagon", "quadrilateral")}: closed, {n(5, 4)} straight sides'))]),
        box('2.G.A.1', 'Count.', [Q('<span class="row" style="gap:4mm">' + solid('cube', 30) + '<span class="nw">' + n(f'{_(6, 9)} faces<br>{_(8)} vertices', f'{_(12)} edges<br>{_(6)} faces') + '</span></span>')]), rows=[.85, 1]),
        page(
        box('2.G.A.2', f'Draw lines. Make {r} rows and {c} columns. How many squares?', [Q((svg(c * 13 + 2, r * 13 + 2, rec(1, 1, c * 13, r * 13)) if not S.key else svg(c * 13 + 2, r * 13 + 2, ''.join(rec(1 + x * 13, 1 + y * 13, 13, 13, '#fff', RED) for x in range(c) for y in range(r)))) + '<br>' + _(r * c) + ' squares')], full=1),
        box('2.G.A.3', 'Write the missing word or number.', [Q(pie(1, n(3, 4), 11) + f'1 part is a {_(n("third", "fourth"), 24)}'), Q(f'{_(n(4, 3), 11)} {n("fourths", "thirds")} = 1 whole')], fs=16),
        box('2.G.A.3', 'Make 4 equal parts in 2 different ways.', [Q('<span class="row" style="gap:6mm">' + way(0) + way(1) + '</span>' + note('two ways like these'))]), rows=[.9, 1])]
