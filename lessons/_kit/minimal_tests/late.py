"""Grades 3 to 5: minimal help domain tests. n(a, b) = the number of Version A, of Version B."""
from draw import *
from draw import _

D = {}
def dom(slug):
    def add(f): D[slug] = f; return f
    return add
SW = 'Show your work.'
CMP = 'Write &lt;, &gt; or&nbsp;=.'


# ------------------------------------------------------------------ Grade 3
@dom('g3-oa')
def _g3_oa():
    a, b = n(6, 7), n(4, 3); g, k = n((5, 3), (4, 5)); io = n((6, (3, 5, 7, 9)), (8, (2, 4, 6, 9)))
    return [page(
        box('3.OA.A.1', 'Write a multiplication sentence.', [Q(' + '.join([str(a)] * b) + '<br>' + _(f'{b} × {a} = {a * b}', 42)), Q(groups(g, k) + _(f'{g} × {k} = {g * k}', 42))]),
        box('3.OA.A.4', 'Write the missing number.', [eq(f'{n(4, 6)} × _ = {n(32, 42)}', n(8, 7)), eq(f'_ ÷ {n(6, 8)} = {n(7, 4)}', n(42, 32)), eq(f'{n(45, 63)} ÷ _ = 9', n(5, 7))]),
        box('3.OA.B.5', 'Write the missing number.', [eq(f'{n(8, 9)} × {n(7, 6)} = {n(7, 6)} × _', n(8, 9), w=10), eq(n('(2 × 5) × 7 = 2 × (_ × 7)', '(3 × 2) × 9 = 3 × (_ × 9)'), n(5, 2), w=10), eq(n('6 × 9 = (6 × 5) + (6 × _)', '7 × 8 = (7 × 5) + (7 × _)'), n(4, 3), w=10)], fs=14.5),
        box('3.OA.B.6', 'Write the missing numbers.', [Q(eq(f'{x} × _ = {x * y}', y) + '<br>' + eq(f'{x * y} ÷ {x} = _', y)) for x, y in n([(8, 6), (7, 9)], [(6, 9), (8, 7)])]),
        box('3.OA.C.7', 'Multiply or divide.', [eq(f'{x} {o} {y} = _', x * y if o == '×' else x // y) for x, o, y in n([(9, '×', 4), (7, '×', 7), (56, '÷', 8), (36, '÷', 4), (6, '×', 8), (42, '÷', 7), (3, '×', 9), (60, '÷', 10)], [(8, '×', 4), (9, '×', 9), (48, '÷', 6), (27, '÷', 3), (7, '×', 6), (64, '÷', 8), (5, '×', 9), (70, '÷', 10)])], c=3, full=1)),
        page(
        work('3.OA.A.2', f'{n(28, 35)} children make teams of {n(4, 5)}. How many teams are there?', 7, 'teams'),
        work('3.OA.A.2', f'{n(9, 6)} children share {n(36, 48)} dates equally. How many dates does each child get?', n(4, 8), 'dates'),
        work('3.OA.A.3', f'A hall has {n(7, 9)} rows of chairs. Each row has {n(6, 8)} chairs. How many chairs are there?', n(42, 72), 'chairs'),
        work('3.OA.A.3', f'{n(40, 54)} pens go into {n(5, 6)} equal boxes. How many pens are in each box?', n(8, 9), 'pens')),
        page(
        work('3.OA.D.8', n('Sara has 50 stickers. She gives away 14 stickers. She puts the rest into 4 equal piles. How many stickers are in each pile?', 'Noor has 60 stickers. She gives away 18 stickers. She puts the rest into 7 equal piles. How many stickers are in each pile?'), n(9, 6), 'stickers', 'Solve. Show both steps.', how=n('50 − 14 = 36. 36 ÷ 4 = 9.', '60 − 18 = 42. 42 ÷ 7 = 6.')),
        work('3.OA.D.8', n('Omar buys 3 packs of pens. Each pack has 8 pens. He gives 5 pens to Ali. How many pens does Omar have left?', 'Khalid buys 4 packs of cards. Each pack has 9 cards. He gives 7 cards to Ali. How many cards does Khalid have left?'), n(19, 29), n('pens', 'cards'), 'Solve. Show both steps.', how=n('3 × 8 = 24. 24 − 5 = 19.', '4 × 9 = 36. 36 − 7 = 29.')),
        work('3.OA.D.9', Q(table([['In', *io[1]], ['Out', *[io[0] * x for x in io[1]]]], head=0, side=1, w=12)), f'× {io[0]}', head='Write the rule.', lab='Rule:'),
        explain('3.OA.D.9', n('When you multiply 4 by any whole number, is the answer odd or even? How do you know?', 'When you multiply 6 by any whole number, is the answer odd or even? How do you know?'), n('Even. 4 = 2 + 2, so the answer always makes 2 equal groups.', 'Even. 6 = 3 + 3, so the answer always makes 2 equal groups.')))]


@dom('g3-nbt')
def _g3_nbt():
    return [page(
        box('3.NBT.A.1', 'Round to the nearest 10.', [Q(f'{x} &nbsp;→&nbsp; {_(y, 18)}') for x, y in n([(68, 70), (243, 240), (795, 800)], [(74, 70), (387, 390), (496, 500)])]),
        box('3.NBT.A.1', 'Round to the nearest 100.', [Q(f'{x} &nbsp;→&nbsp; {_(y, 18)}') for x, y in n([(462, 500), (738, 700), (950, '1,000')], [(371, 400), (649, 600), (963, '1,000')])]),
        box('3.NBT.A.3', 'Multiply.', [eq(f'{x} × {y} = _', x * y) for x, y in n([(4, 20), (7, 60), (3, 90), (50, 6), (80, 8), (5, 40)], [(3, 40), (6, 70), (9, 20), (60, 5), (70, 7), (4, 90)])], c=2, full=1), rows=[1, .8]),
        page(*[work('3.NBT.A.2', Q(f'{x} {o} {y}'), x + y if o == '+' else x - y, head=('Add. ' if o == '+' else 'Subtract. ') + SW) for x, o, y in n([(347, '+', 285), (568, '+', 274), (623, '−', 358), (700, '−', 246)], [(456, '+', 378), (289, '+', 463), (734, '−', 467), (800, '−', 352)])]),
        page(
        work('3.NBT.A.2', f'A school has {n(525, 436)} books. It buys {n(138, 257)} more books. How many books does it have now?', n(663, 693), 'books'),
        work('3.NBT.A.2', f'A shop has {n(412, 603)} pencils. It sells {n(265, 278)} pencils. How many pencils are left?', n(147, 325), 'pencils'),
        work('3.NBT.A.3', f'A box holds {n(30, 40)} crayons. A class has {n(8, 7)} boxes. How many crayons does the class have?', n(240, 280), 'crayons'),
        explain('3.NBT.A.1', n('Ali says 350 rounds to 300. Is Ali right? How do you know?', 'Huda says 650 rounds to 600. Is Huda right? How do you know?'), n('No. 350 is halfway between 300 and 400. Halfway rounds up: 400.', 'No. 650 is halfway between 600 and 700. Halfway rounds up: 700.')))]


@dom('g3-nf')
def _g3_nf():
    a, b = n((3, 8), (5, 6)); c, d = n((2, 6), (3, 4)); p, q = n((3, 4), (5, 8)); w = n(3, 4)
    return [page(
        box('3.NF.A.1', 'What fraction is shaded?', [Q('<span class="row" style="gap:8mm">' + pie(a, b, 14) + fb((a,), (b,)) + '</span>'), Q('<span class="row" style="gap:6mm">' + bar(c, d, 52, 12) + fb((c,), (d,)) + '</span>')]),
        box('3.NF.A.1', F(f'Shade {n("3/4", "2/3")}.'), [Q(bar(0, n(4, 3), 72, 16, ans=n(3, 2)))]),
        box('3.NF.A.2', 'Write the fraction for each point.', [Q('<span class="row" style="gap:9mm">' + nl(0, 1, q, {0: 0, q: 1}, [(p, 'A')], 108) + 'A = ' + fb((p,), (q,)) + '</span>'), Q('<span class="row" style="gap:9mm">' + nl(0, 2, n(6, 8), {0: 0, n(3, 4): 1, n(6, 8): 2}, [(n(5, 7), 'B')], 108) + 'B = ' + fb((n(5, 7),), (n(3, 4),)) + '</span>')], full=1),
        box('3.NF.A.2', F(f'Mark {n("2/3", "4/6")} on the number line.'), [Q(nl(0, 1, n(3, 6), {0: 0, n(3, 6): 1}, w=150, ap=[(n(2, 4), n('2/3', '4/6'))]))], full=1), rows=[1.15, 1.2, .62]),
        page(
        box('3.NF.A.3.B', 'Write the missing number.', [Q('<span class="row">' + F(f'{x}/{y}') + ' = ' + fb((z,), t) + '</span>') for x, y, z, t in n([(1, 2, 2, 4), (2, 3, 4, 6), (3, 4, 6, 8)], [(1, 2, 3, 6), (1, 3, 2, 6), (1, 4, 2, 8)])]),
        box('3.NF.A.3.C', 'Write the missing number.', [Q(f'<span class="row">{w} = ' + fb((w,), 1) + '</span>'), Q('<span class="row">1 = ' + fb((n(6, 8),), n(6, 8)) + '</span>'), Q('<span class="row">' + F(n('8/4', '6/2')) + ' = ' + _(n(2, 3)) + '</span>')]),
        box('3.NF.A.3.D', CMP, [Q(cmp_(x, y)) for x, y in n([('2/6', '5/6'), ('1/3', '1/8'), ('3/4', '3/6'), ('4/8', '1/2')], [('3/8', '7/8'), ('1/6', '1/2'), ('2/3', '2/4'), ('1/2', '3/6')])], c=2),
        explain('3.NF.A.3.D', n('Omar ate 1/4 of a cake. Sara ate 1/6 of the same cake. Who ate more? How do you know?', 'Ali ate 1/8 of a pizza. Noor ate 1/3 of the same pizza. Who ate more? How do you know?'), n('Omar. Fourths are bigger parts than sixths.', 'Noor. Thirds are bigger parts than eighths.')))]


@dom('g3-md')
def _g3_md():
    h = n((7, 28), (4, 43)); pg = n([('Mon', 8), ('Tue', 14), ('Wed', 12), ('Thu', 6)], [('Mon', 12), ('Tue', 6), ('Wed', 14), ('Thu', 10)]); L = n([1, 2, 3, 1, 2], [2, 1, 1, 3, 2]); r, c = n((4, 6), (5, 7))
    comp = [(y, x) for y in range(5) for x in range(5) if x < 2 or y >= n(3, 2)]
    Lsh = lambda: svg(76, 56, pol(n([(16, 4), (36, 4), (36, 24), (66, 24), (66, 46), (16, 46)], [(16, 4), (42, 4), (42, 26), (66, 26), (66, 46), (16, 46)])) + (tx(26, 3, '4 m', 4.4) + tx(14, 27, '8 m', 4.4, a='end') + tx(68, 37, '4 m', 4.4, a='start') + tx(41, 52, '10 m', 4.4) if S.v == 0 else tx(29, 3, '5 m', 4.4) + tx(14, 27, '9 m', 4.4, a='end') + tx(68, 38, '4 m', 4.4, a='start') + tx(41, 52, '10 m', 4.4)), 76)
    ra, rb = n(((8, 2), (6, 4)), ((5, 4), (7, 2)))
    la = 4 * 8 + 6 * 4 if S.v == 0 else 5 * 9 + 5 * 4
    return [page(
        box('3.MD.A.1', 'Write the time.', [Q(clock(*h, mm=42) + '<br>' + _(f'{h[0]}:{h[1]:02}', 26))]),
        box('3.MD.A.2', 'Circle the best estimate.', [T(a + '<br>' + ch(o, z)) for a, o, z in n([('the mass of an apple', ['150 g', '150 kg'], '150 g'), ('the water in a bathtub', ['200 mL', '200 L'], '200 L'), ('the mass of a cat', ['4 g', '4 kg'], '4 kg')], [('the mass of a chair', ['5 g', '5 kg'], '5 kg'), ('the water in a glass', ['250 mL', '250 L'], '250 mL'), ('the mass of a pencil', ['6 g', '6 kg'], '6 g')])]),
        box('3.MD.C.5', 'Find the area. Each square is 1 square cm.', [Q(grid(3, n(5, 6), 8) + '<br>' + _(3 * n(5, 6)) + ' square cm')]),
        box('3.MD.C.6', 'Count the squares. Find the area.', [Q(grid(5, 5, 7.4, cells=comp) + '<br>' + _(len(comp)) + ' square units')])),
        page(
        work('3.MD.A.1', n('Huda starts to read at 3:15. She stops at 3:50. How many minutes does she read?', 'Khalid starts to run at 5:20. He stops at 6:05. How many minutes does he run?'), n(35, 45), 'minutes'),
        work('3.MD.A.2', n('A bag of rice has a mass of 5 kg. What is the mass of 7 bags?', 'A bucket holds 9 L of water. How much water do 6 buckets hold?'), n(35, 54), n('kg', 'L')),
        work('3.MD.C.7', Q(rect(46, 26, f'{n(9, 8)} m', f'{n(6, 7)} m') + ''), n(54, 56), 'square m', 'Find the area. ' + SW),
        work('3.MD.C.7', Q(Lsh()), la, 'square m', 'Find the area. ' + SW, how=n('(4 × 8) + (6 × 4) = 32 + 24 = 56', '(5 × 9) + (5 × 4) = 45 + 20 = 65'))),
        page(
        work('3.MD.D.8', Q(rect(48, 22, f'{n(12, 11)} cm', f'{n(5, 6)} cm')), 34, 'cm', 'Find the perimeter. ' + SW),
        work('3.MD.D.8', T(f'The perimeter of a rectangle is {n(30, 28)} cm. One side is {n(11, 9)} cm. How long is the other side?'), n(4, 5), 'cm', how=n('11 + 11 = 22. 30 − 22 = 8. 8 ÷ 2 = 4.', '9 + 9 = 18. 28 − 18 = 10. 10 ÷ 2 = 5.')),
        box('3.MD.B.3', 'Use the picture graph.', [T(f'How many books on {pg[1][0]}? {_(pg[1][1])}'), T(f'How many more books on {n("Wed than Mon", "Mon than Tue")}? {_(n(4, 6))}'), T(f'Friday has {n(10, 14)} books. How many circles? {_(n(5, 7))}')], full=1, side=1, art=f'<div style="font:700 12pt/1.6 Andika">Books read</div>' + pictograph(pg, 2, 'books'))),
        page(
        box('3.MD.B.4', 'Measure each line to the nearest quarter inch. Use a ruler.', [Q('<span class="row" style="gap:12mm">' + svg(z * 25.4 + 2, 8, ln(1, 4, 1 + z * 25.4, 4, INK, 1.4) + ln(1, 1.6, 1, 6.4, INK, .8) + ln(1 + z * 25.4, 1.6, 1 + z * 25.4, 6.4, INK, .8)) + '<span class="nw">' + _(frs(Fr(z)), 20) + ' inches</span></span>') for z in n([2.5, 3.25, 1.75], [3.5, 2.25, 2.75])], full=1),
        box('3.MD.B.4', F('The shells are ' + ', '.join(frs(1 + Fr(i, 4)) if i % 4 else str(1 + i // 4) for i, k in enumerate(L) for j in range(k)) + ' inches long. Draw an X for each shell.'), [Q(lineplot([frs(1 + Fr(i, 4)) for i in range(5)], L if S.key else [4, 0, 0, 0, 0], 140, 'Length in inches', blank=1))], full=1)),
        page(
        work('3.MD.C.7', n('A classroom floor is 9 m long and 7 m wide. What is the area of the floor?', 'A garden is 8 m long and 6 m wide. What is the area of the garden?'), n(63, 48), 'square m', how=n('9 × 7 = 63', '8 × 6 = 48')),
        box('3.MD.C.7', 'Find the area of A and B. Then add.', [Q(parts2(*n((4, 10, 3), (6, 10, 2))) + '<br>' + ''.join(f'<span class="nw">{t} = {_(z, 17)} square m</span><br>' for t, z in zip(('A', 'B', 'Total'), n((40, 12, 52), (60, 12, 72)))))], fs=16),
        box('3.MD.D.8', 'Find the perimeter and the area of each rectangle. Each square is 1 square cm.', [
            Q('<span class="row" style="gap:7mm">' + tx_('A') + grid(ra[1], ra[0], 7) + tx_('B') + grid(rb[1], rb[0], 7) + '</span><br><br>' + table([['', 'Perimeter', 'Area'], *[[t, (f'{2 * (x + y)} cm',), (f'{x * y} square cm',)] for t, (x, y) in (('A', ra), ('B', rb))]], w=42)),
            T('Which rectangle has the greater area? &nbsp; ' + ch(['A', 'B'], 'A' if ra[0] * ra[1] > rb[0] * rb[1] else 'B'))], full=1), rows=[1, 1.35])]


def tx_(t): return f'<span style="color:{BL}">{t}</span>'
def parts2(h, a, b, s=4.6):          # a rectangle cut in parts A and B
    return svg((a + b) * s + 18, h * s + 9, rec(13, 7, a * s, h * s, SOFT) + rec(13 + a * s, 7, b * s, h * s, '#FCE9CF') + tx(13 + a * s / 2, 5.2, f'{a} m', 4.6) + tx(13 + (a + b / 2) * s, 5.2, f'{b} m', 4.6) + tx(11.4, 8.6 + h * s / 2, f'{h} m', 4.6, a='end') + tx(13 + a * s / 2, 9 + h * s / 2, 'A', 6, BL) + tx(13 + (a + b / 2) * s, 9 + h * s / 2, 'B', 6, BL))


@dom('g3-g')
def _g3_g():
    it = n([('A', SQ), ('B', TZ), ('C', TRI), ('D', PA), ('E', rg(5)), ('F', KT)], [('A', RH), ('B', rg(6, 0)), ('C', RC), ('D', TRI2), ('E', TZ), ('F', QD)]); hq = n('ABDF', 'ACEF')
    part = lambda r, c: svg(74, 38, rec(2, 2, 70, 34) + (''.join(ln(2 + 70 * i / c, 2, 2 + 70 * i / c, 36, RED) for i in range(1, c)) + (ln(2, 19, 72, 19, RED) if r == 2 else '') + rec(2, 2, 70 / c, 34 / r, '#F7B4B4', RED) if S.key else ''))
    return [page(
        box('3.G.A.1', 'Circle all the quadrilaterals.', [Q(shapes(it, 160, 6, hq))], full=1),
        box('3.G.A.1', 'True or false? Circle.', [T(f'{s}<br>' + ch(['True', 'False'], 'True' if z else 'False')) for s, z in n([('Every square is a rectangle.', 1), ('Every rectangle is a square.', 0), ('A rhombus has 4 equal sides.', 1), ('A triangle can have 4 angles.', 0)], [('Every square is a rhombus.', 1), ('Every quadrilateral is a rectangle.', 0), ('A rectangle has 4 right angles.', 1), ('A pentagon has 6 sides.', 0)])], c=2, full=1),
        box('3.G.A.2', f'Cut into {n(6, 8)} equal parts. Shade 1 part.', [Q(part(2, n(3, 4)))]),
        box('3.G.A.2', 'What fraction of the area is 1 part?', [Q('<span class="row" style="gap:8mm">' + n(svg(38, 30, ''.join(rec(1 + 9 * i, 1, 9, 27, SOFT if i == 0 else '#fff') for i in range(4))), svg(38, 30, ''.join(rec(1 + 12 * (i % 3), 1 + 13.5 * (i // 3), 12, 13.5, SOFT if i == 0 else '#fff') for i in range(6)))) + fb((1,), (n(4, 6),)) + '</span>')]), rows=[.7, 1, 1.05]),
        page(
        box('3.G.A.1', n('Draw a quadrilateral that is not a rectangle.', 'Draw a quadrilateral that has no right angles.'), [Q(svg(70, 70, '') if not S.key else svg(70, 50, pol([(14, 10), (60, 10), (50, 40), (4, 40)], '#fff', RED)) + note('one way'))]),
        box('3.G.A.1', n('Draw a rhombus that is not a square.', 'Draw a rectangle that is not a square.'), [Q(svg(70, 70, '') if not S.key else svg(70, 60, pol(n([(35, 4), (55, 30), (35, 56), (15, 30)], [(8, 14), (62, 14), (62, 42), (8, 42)]), '#fff', RED)) + note('one way'))]),
        explain('3.G.A.1', n('How are a square and a rectangle the same? How are they different?', 'How are a square and a rhombus the same? How are they different?'), n('Same: 4 sides and 4 right angles. Different: a square always has 4 equal sides.', 'Same: 4 equal sides. Different: a square always has 4 right angles.')),
        explain('3.G.A.2', n('Reem cuts a square into 4 parts. The parts are not equal. Is 1 part 1/4 of the square? How do you know?', 'Omar cuts a circle into 3 parts. The parts are not equal. Is 1 part 1/3 of the circle? How do you know?'), n('No. Fourths must be 4 equal parts.', 'No. Thirds must be 3 equal parts.')))]


# ------------------------------------------------------------------ Grade 4
SCA = [(.06, .3), (.5, .72), (.96, .72)]          # a triangle with an obtuse angle, no equal sides
@dom('g4-nbt')
def _g4_nbt():
    a = n(48203, 60517)
    return [page(
        box('4.NBT.A.1', 'Write the answer.', [eq(f'{n(174, 268)} × 10 = _', n('1,740', '2,680'), w=20), eq(f'{n("3,500", "7,200")} ÷ 10 = _', n(350, 720), w=20), T(f'In {n("5,532", "8,663")}, the first {n(5, 6)} is worth how many times the second {n(5, 6)}? {_(10)}')]),
        box('4.NBT.A.2', 'Write the number.', [T(n('thirty-six thousand, four hundred two', 'fifty-one thousand, two hundred seven') + f'<br>{_(n("36,402", "51,207"), 26)}'), Q(f'{cm(a)} =<br><span class="nw" style="font-size:14pt">' + ' + '.join(_(cm(z), w) for z, w in ((a // 10000 * 10000, 17), (a // 1000 % 10 * 1000, 14), (a // 100 % 10 * 100, 10), (a // 10 % 10 * 10, 8), (a % 10, 6)) if z) + '</span>')], fs=16),
        box('4.NBT.A.2', CMP, [Q(cmp_(x, y)) for x, y in n([('45,318', '45,381'), ('9,870', '10,002'), ('607,250', '607,250')], [('72,406', '72,046'), ('8,999', '12,100'), ('530,618', '530,618')])], fs=17),
        box('4.NBT.A.3', 'Round.', [T(f'<b>{x}</b> to the nearest {p}<br>{_(z, 26)}') for x, p, z in n([('4,552', '100', '4,600'), ('38,461', '1,000', '38,000'), ('795,210', '10,000', '800,000')], [('6,347', '100', '6,300'), ('52,738', '1,000', '53,000'), ('394,806', '10,000', '390,000')])]) ),
        page(*[work('4.NBT.B.4', Q(f'{cm(x)} {o} {cm(y)}'), cm(x + y if o == '+' else x - y), head=('Add. ' if o == '+' else 'Subtract. ') + SW) for x, o, y in n([(3725, '+', 2816), (50000, '−', 13642)], [(4867, '+', 3575), (40000, '−', 17358)])],
        *[work(s, Q(f'{cm(x)} {o} {cm(y)}'), z, head=('Multiply. ' if o == '×' else 'Divide. ') + SW) for s, x, o, y, z in n([('4.NBT.B.5', 1326, '×', 4, '5,304'), ('4.NBT.B.5', 34, '×', 27, 918)], [('4.NBT.B.5', 2418, '×', 3, '7,254'), ('4.NBT.B.5', 46, '×', 23, '1,058')])]),
        page(*[work('4.NBT.B.6', Q(f'{cm(x)} ÷ {y}'), f'{cm(x // y)}' + (f' r {x % y}' if x % y else ''), head='Divide. ' + SW) for x, y in n([(872, 4), (3157, 6)], [(918, 6), (2645, 7)])],
        work('4.NBT.B.5', f'A bus has {n(48, 54)} seats. How many seats do {n(16, 13)} buses have?', n(768, 702), 'seats'),
        work('4.NBT.B.4', n('A city has 184,350 people. Another city has 97,825 people. How many more people live in the first city?', 'A shop sold 126,480 pens last year. It sold 87,915 pens this year. How many more pens did it sell last year?'), n('86,525', '38,565'), n('people', 'pens')))]


@dom('g4-oa')
def _g4_oa():
    x, y = n((36, (1, 2, 3, 4, 6, 9, 12, 18, 36)), (48, (1, 2, 3, 4, 6, 8, 12, 16, 24, 48))); st, ad = n((3, 7), (5, 6))
    return [page(
        box('4.OA.A.1', 'Write the missing number.', [Q(f'{n(35, 42)} is {n(5, 6)} times as many as {_(7)}'), Q(f'{n(24, 32)} is {_(n(3, 4))} times as many as 8'), T(n('Write an equation: 18 is 6 times as many as 3.', 'Write an equation: 20 is 4 times as many as 5.') + f'<br>{_(n("18 = 6 × 3", "20 = 4 × 5"), 44)}')], fs=15),
        box('4.OA.B.4', 'Prime or composite? Circle.', [Q(f'{z}: &nbsp;' + ch(['prime', 'composite'], 'prime' if all(z % i for i in range(2, z)) else 'composite', 4)) for z in n((17, 27, 51, 43), (19, 33, 57, 41))], fs=15),
        box('4.OA.B.4', f'Write all the factors of {x}.', [Q(_(', '.join(map(str, y)), 150))], full=1),
        box('4.OA.C.5', 'Write the next 3 numbers.', [Q(f'<small style="font-weight:400">Start at {st}. Add {ad}.</small><br>' + eq(f'{st}, {st + ad}, _, _, _', *[st + ad * i for i in (2, 3, 4)], w=17)), T(f'{n("The numbers go odd, even, odd, even. Why?", "The numbers go odd, odd, odd. Why?")}' + lines(n('7 is odd. Adding an odd number changes odd to even and even to odd.', '6 is even. Adding an even number to an odd number gives an odd number.'), 2))], full=1), rows=[1.1, .42, 1]),
        page(
        work('4.OA.A.2', n('Noor has 6 stickers. Ali has 7 times as many stickers as Noor. How many stickers does Ali have?', 'Sara has 8 cards. Omar has 6 times as many cards as Sara. How many cards does Omar have?'), n(42, 48), n('stickers', 'cards')),
        work('4.OA.A.2', n('A red rope is 45 m long. It is 5 times as long as a blue rope. How long is the blue rope?', 'A tall tower is 72 m high. It is 8 times as high as a house. How high is the house?'), 9, 'm'),
        work('4.OA.A.3', n('50 children go on a trip. Each van holds 8 children. How many vans do they need?', '65 children go on a trip. Each van holds 9 children. How many vans do they need?'), n(7, 8), 'vans', how=n('50 ÷ 8 = 6 r 2. The last 2 children need 1 more van.', '65 ÷ 9 = 7 r 2. The last 2 children need 1 more van.')),
        work('4.OA.A.3', n('A shop has 6 boxes of 24 eggs. It sells 95 eggs. How many eggs are left?', 'A shop has 7 boxes of 36 pens. It sells 128 pens. How many pens are left?'), n(49, 124), n('eggs', 'pens'), 'Solve. Show both steps.', how=n('6 × 24 = 144. 144 − 95 = 49.', '7 × 36 = 252. 252 − 128 = 124.')))]


@dom('g4-nf')
def _g4_nf():
    H100 = lambda k: svg(42, 42, ''.join(rec(1 + 4 * (i // 10), 1 + 4 * (i % 10), 4, 4, B5 if i < k else '#fff', '#567', .25) for i in range(100)))
    e = lambda x, y, z, t: Q('<span class="row">' + F(f'{x}/{y}') + ' = ' + fb((z,), t) + '</span>')
    return [page(
        box('4.NF.A.1', 'Write the missing number.', [e(*z) for z in n([(2, 3, 8, 12), (3, 5, 30, 50), (4, 10, 2, 5)], [(3, 4, 9, 12), (2, 5, 40, 100), (6, 8, 3, 4)])]),
        box('4.NF.A.2', CMP, [Q(cmp_(x, y)) for x, y in n([('3/4', '5/8'), ('2/5', '1/2'), ('4/6', '8/12')], [('2/3', '5/6'), ('5/8', '1/2'), ('6/10', '3/5')])]),
        box('4.NF.B.3', 'Write 2 different sums.', [Q('<span class="row">' + F(n('5/8', '4/6')) + ' = ' + _(n('1/8 + 4/8', '1/6 + 3/6'), 46) + '</span>'), Q('<span class="row">' + F(n('5/8', '4/6')) + ' = ' + _(n('2/8 + 3/8', '2/6 + 2/6'), 46) + '</span>' + note('or any 2 different sums'))]),
        box('4.NF.B.3', 'Add or subtract.', [eq(f'{x} = _', z, w=18) for x, z in n([('3/8 + 4/8', '7/8'), ('9/10 − 6/10', '3/10'), ('4/5 + 3/5', '1 2/5')], [('2/6 + 3/6', '5/6'), ('11/12 − 4/12', '7/12'), ('5/8 + 6/8', '1 3/8')])])),
        page(
        work('4.NF.B.3', Q(n('2 3/5 + 1 4/5', '3 5/8 + 1 6/8')), n('4 2/5', '5 3/8'), head='Add. ' + SW),
        work('4.NF.B.3', Q(n('4 1/6 − 1 5/6', '5 1/4 − 2 3/4')), n('2 2/6 (or 2 1/3)', '2 2/4 (or 2 1/2)'), head='Subtract. ' + SW),
        work('4.NF.B.4', Q(n('5 × 3/4', '4 × 5/6')), n('15/4 (or 3 3/4)', '20/6 (or 3 1/3)'), head='Multiply. ' + SW),
        work('4.NF.B.4', n('A cake uses 2/3 cup of milk. How much milk do 4 cakes use?', 'A bag holds 3/5 kg of dates. How much do 6 bags hold?'), n('8/3 (or 2 2/3)', '18/5 (or 3 3/5)'), n('cups', 'kg'))),
        page(
        box('4.NF.C.5', 'Write the missing number.', [Q('<span class="row">' + F(f'{x}/10') + ' = ' + fb((x * 10,), 100) + '</span>') for x in n((3, 7), (4, 9))] + [eq(n('2/10 + 5/100 = _', '6/10 + 3/100 = _'), n('25/100', '63/100'), w=18)]),
        box('4.NF.C.6', 'Write as a decimal.', [eq(f'{x} = _', z, w=18) for x, z in n([('7/10', '0.7'), ('46/100', '0.46'), ('5/100', '0.05'), ('2 3/10', '2.3')], [('9/10', '0.9'), ('83/100', '0.83'), ('8/100', '0.08'), ('4 1/10', '4.1')])]),
        box('4.NF.C.7', CMP, [Q(cmp_(x, y)) for x, y in n([('0.4', '0.38'), ('0.06', '0.6'), ('0.7', '0.70')], [('0.52', '0.6'), ('0.9', '0.09'), ('0.30', '0.3')])]),
        explain('4.NF.C.7', n('Reem says 0.35 is greater than 0.4 because 35 is greater than 4. Is Reem right? How do you know?', 'Khalid says 0.28 is greater than 0.5 because 28 is greater than 5. Is Khalid right? How do you know?'), n('No. 0.4 = 0.40. 40 hundredths is more than 35 hundredths.', 'No. 0.5 = 0.50. 50 hundredths is more than 28 hundredths.'))),
        page(
        work('4.NF.B.3', n('Omar runs 3/10 km. Then he runs 4/10 km. How far does Omar run in all?', 'Noor uses 2/12 of a box of tiles. Then she uses 5/12 of the box. What fraction of the box does Noor use in all?'), n('7/10', '7/12'), n('km', 'of the box'), full=1, how=n('3/10 + 4/10 = 7/10', '2/12 + 5/12 = 7/12')),
        work('4.NF.B.3', n('A ribbon is 7/8 m long. Sara cuts off 3/8 m. How long is the ribbon now?', 'A bottle has 9/10 L of water. Ali drinks 4/10 L. How much water is left?'), n('4/8 (or 1/2)', '5/10 (or 1/2)'), n('m', 'L'), full=1, how=n('7/8 − 3/8 = 4/8', '9/10 − 4/10 = 5/10')))]


@dom('g4-md')
def _g4_md():
    L = n([1, 3, 2, 2], [2, 1, 4, 1]); v = ['1/8', '2/8', '3/8', '4/8']
    return [page(
        box('4.MD.A.1', 'Write the missing number.', [eq_u(*z) for z in n([('4 km', '4,000', 'm'), ('7 minutes', '420', 'seconds'), ('3 kg', '3,000', 'g'), ('5 feet', '60', 'inches')], [('6 m', '600', 'cm'), ('3 hours', '180', 'minutes'), ('8 L', '8,000', 'mL'), ('4 pounds', '64', 'ounces')])], fs=16),
        box('4.MD.C.5', 'Write the number of degrees.', [T(z + f'<br>{_(a, 16)}°') for z, a in n([('a right angle', 90), ('a full turn', 360), ('30 angles of 1° put together', 30)], [('half of a full turn', 180), ('a quarter turn', 90), ('45 angles of 1° put together', 45)])]),
        box('4.MD.C.6', 'Measure the angle. Use a protractor.', [Q('<span class="row" style="flex-direction:column;align-items:flex-start;gap:5mm">' + angle(z, a0, 44) + f'<span class="nw">{_(z, 14)}°</span></span>') for z, a0 in n([(65, 0), (130, 0)], [(40, 0), (115, 0)])], c=2, full=1), rows=[1, 1]),
        page(
        work('4.MD.C.7', Q(split(90, n(28, 53))), n(62, 37), 'degrees', 'Find angle a. ' + SW, lab='a =', w=20),
        work('4.MD.C.7', Q(split(n(140, 125), n(85, 70)) + f'<span class="w">The whole angle is {n(140, 125)}°.</span>'), 55, 'degrees', 'Find angle a. ' + SW, lab='a =', w=20),
        work('4.MD.A.3', f'A garden is {n(12, 15)} m long and {n(8, 6)} m wide. Find the area and the perimeter.', n('96', '90'), 'square m &nbsp; P: ' + _(n(40, 42), 16) + ' m', lab='A:', w=16),
        work('4.MD.A.3', f'The area of a rectangle is {n(72, 84)} square cm. It is {n(9, 7)} cm wide. How long is it?', n(8, 12), 'cm')),
        page(
        work('4.MD.A.2', n('A train leaves at 12:15. It arrives at 2:40. How long is the trip?', 'A movie starts at 4:35. It ends at 6:20. How long is the movie?'), n('2 hours 25 minutes', '1 hour 45 minutes'), w=48),
        work('4.MD.A.2', n('A bottle holds 2 L of juice. Ali drinks 350 mL. How many mL are left?', 'A bag holds 3 kg of flour. Huda uses 750 g. How many grams are left?'), n('1,650', '2,250'), n('mL', 'g')),
        box('4.MD.B.4', F('The seeds are ' + ', '.join(v[i] for i, k in enumerate(L) for j in range(k)) + ' inch long. Draw an X for each seed.'), [Q(lineplot(v, L if S.key else [4, 0, 0, 0], 130, 'Length in inches', blank=1)), T(f'How much longer is the longest seed than the shortest seed? {_("3/8", 16)} inch')], full=1))]
def eq_u(a, z, u): return Q(f'<span class="nw">{a} = {_(z, 17)} {u}</span>')


@dom('g4-g')
def _g4_g():
    L = lambda k: {'ray': ln(4, 14, 38, 6) + cir(4, 14, 1.1, INK) + AR(38, 6, 34, -8), 'line': ln(4, 14, 38, 6) + AR(38, 6, 34, -8) + AR(4, 14, -34, 8), 'segment': ln(4, 14, 38, 6) + cir(4, 14, 1.1, INK) + cir(38, 6, 1.1, INK), 'parallel': ln(4, 5, 38, 5) + ln(4, 15, 38, 15), 'perpendicular': ln(21, 1, 21, 19) + ln(4, 10, 38, 10) + f'<path d="M21 7h3v3" fill="none" stroke="{INK}" stroke-width=".5"/>'}[k]
    tri = n([('A', TRI3), ('B', TRI), ('C', [(.06, .3), (.5, .72), (.96, .72)])], [('A', TRI), ('B', [(.06, .3), (.5, .72), (.96, .72)]), ('C', [(.84, .14), (.84, .84), (.16, .84)])]); rt = n('A', 'C'); ob = n('C', 'B')
    sy = n([('A', RC, 2), ('B', TRI, 1), ('C', PA, 0)], [('A', SQ, 4), ('B', SCA, 0), ('C', TZ, 1)]); G = 30
    axes = {'RC': [((.5, .22), (.5, .78)), ((.02, .5), (.98, .5))], 'TRI': [((.5, .05), (.5, .93))], 'SQ': [((.5, .1), (.5, .9)), ((.1, .5), (.9, .5)), ((.12, .12), (.88, .88)), ((.88, .12), (.12, .88))], 'TZ': [((.5, .16), (.5, .88))], 'PA': []}
    nm = {id(RC): 'RC', id(TRI): 'TRI', id(PA): 'PA', id(SQ): 'SQ', id(TZ): 'TZ', id(SCA): 'PA'}
    return [page(
        box('4.G.A.1', 'Write the name: line, ray or line segment.', [Q('<span class="row" style="gap:3mm">' + svg(42, 20, L(k), 34) + _(k if k != 'segment' else 'line segment', 32) + '</span>') for k in n(('ray', 'segment', 'line'), ('segment', 'line', 'ray'))], fs=14),
        box('4.G.A.1', 'Parallel or perpendicular?', [Q(svg(42, 20, L(k), 42) + _(k, 44)) for k in n(('parallel', 'perpendicular'), ('perpendicular', 'parallel'))], fs=15),
        box('4.G.A.1', 'Acute, right or obtuse?', [Q(angle(z, a0, 26, arc=0) + _('acute' if z < 90 else 'right' if z == 90 else 'obtuse', 32)) for z, a0 in n([(50, 0), (125, 0), (90, 0)], [(90, 0), (35, 0), (145, 0)])], c=3, full=1, fs=15), rows=[1.25, 1]),
        page(
        box('4.G.A.2', 'Use the triangles.', [T(f'Which triangle has a right angle? {_(rt, 16)}'), T(f'Which triangle has an obtuse angle? {_(ob, 16)}')], full=1, side=1, art=shapes(tri, 92, 3)),
        box('4.G.A.3', 'Draw all the lines of symmetry. How many?', [Q(svg(G, G, pol([(x * G, y * G) for x, y in ps]) + (''.join(ln(p[0] * G, p[1] * G, q[0] * G, q[1] * G, RED, .7, '2 1.4') for p, q in axes[nm[id(ps)]]) if S.key else ''), 38) + _(k, 18)) for t, ps, k in sy], c=3, full=1),
        box('4.G.A.1', f'Draw a {n(70, 110)}° angle. Use a protractor.', [Q(svg(70, 50, '') if not S.key else angle(n(70, 110), 0, 30) + note(f'{n(70, 110)}°, close to 2° is right'))]),
        explain('4.G.A.2', n('Omar says every square is a parallelogram. Is Omar right? How do you know?', 'Sara says every rectangle is a parallelogram. Is Sara right? How do you know?'), n('Yes. A square has 2 pairs of parallel sides.', 'Yes. A rectangle has 2 pairs of parallel sides.')), rows=[.62, .85, 1.1])]
def AR(x, y, dx, dy):          # an arrow head at the end of a line
    a = math.atan2(dy, dx); return ''.join(ln(x, y, x - 3 * math.cos(a + s), y - 3 * math.sin(a + s)) for s in (.5, -.5))


# ------------------------------------------------------------------ Grade 5
@dom('g5-nbt')
def _g5_nbt():
    return [page(
        box('5.NBT.A.1', 'Write the missing number.', [T(f'In {n("6.6", "8.8")}, the {n(6, 8)} in the ones place is {_(10)} times the {n(6, 8)} in the tenths place.'), T(f'{n("0.04", "0.07")} is {_("1/10")} of {n("0.4", "0.7")}.')]),
        box('5.NBT.A.2', 'Write the answer.', [eq_p(*z) for z in n([('58 × 10<sup>3</sup>', '58,000'), ('3.4 × 10<sup>2</sup>', '340'), ('52.8 ÷ 10', '5.28'), ('9 ÷ 100', '0.09')], [('45 × 10<sup>3</sup>', '45,000'), ('7.2 × 10<sup>2</sup>', '720'), ('61.3 ÷ 10', '6.13'), ('4 ÷ 100', '0.04')])]),
        box('5.NBT.A.3', 'Write the number.', [T(n('four and thirty-six thousandths', 'seven and fifty-two thousandths') + f'<br>{_(n("4.036", "7.052"), 24)}'), Q(eq(n('2 + 0.5 + 0.03 = _', '6 + 0.1 + 0.08 = _'), n('2.53', '6.18'), w=17))], fs=16),
        box('5.NBT.A.3', CMP, [Q(cmp_(x, y)) for x, y in n([('0.35', '0.305'), ('0.554', '0.56'), ('1.2', '1.200')], [('0.47', '0.407'), ('0.628', '0.63'), ('3.5', '3.500')])]),
        box('5.NBT.A.4', 'Round.', [T(f'<b>{x}</b> to the nearest {p}<br>{_(z, 20)}') for x, p, z in n([('5.63', 'tenth', '5.6'), ('8.7', 'whole number', '9'), ('2.387', 'hundredth', '2.39')], [('4.28', 'tenth', '4.3'), ('6.4', 'whole number', '6'), ('9.154', 'hundredth', '9.15')])], c=3, full=1), rows=[1, 1, .55]),
        page(*[work(s, Q(f'{x} {o} {y}'), z, head=h + SW) for s, x, o, y, z, h in n([('5.NBT.B.5', 324, '×', 27, '8,748', 'Multiply. '), ('5.NBT.B.6', '1,512', '÷', 24, 63, 'Divide. '), ('5.NBT.B.7', '4.68', '+', '2.85', '7.53', 'Add. '), ('5.NBT.B.7', '6.2', '−', '3.75', '2.45', 'Subtract. ')], [('5.NBT.B.5', 426, '×', 34, '14,484', 'Multiply. '), ('5.NBT.B.6', '1,564', '÷', 23, 68, 'Divide. '), ('5.NBT.B.7', '5.79', '+', '3.64', '9.43', 'Add. '), ('5.NBT.B.7', '8.3', '−', '4.56', '3.74', 'Subtract. ')])]),
        page(*[work('5.NBT.B.7', Q(f'{x} {o} {y}'), z, head=h + SW) for x, o, y, z, h in n([('3.6', '×', '2.4', '8.64', 'Multiply. '), ('7.2', '÷', '0.6', '12', 'Divide. ')], [('4.3', '×', '1.8', '7.74', 'Multiply. '), ('9.6', '÷', '0.8', '12', 'Divide. ')])],
        work('5.NBT.B.7', n('A notebook costs QR 8.45. Reem buys 4 notebooks. She pays with QR 50. How much change does she get?', 'A pen costs QR 6.75. Ali buys 6 pens. He pays with QR 50. How much change does he get?'), n('QR 16.20', 'QR 9.50'), head='Solve. Show both steps.', how=n('4 × 8.45 = 33.80. 50 − 33.80 = 16.20.', '6 × 6.75 = 40.50. 50 − 40.50 = 9.50.')),
        work('5.NBT.B.6', n('A school has 1,175 books. It puts 25 books on each shelf. How many shelves does it need?', 'A farm packs 1,728 eggs. Each tray holds 36 eggs. How many trays does it need?'), n(47, 48), n('shelves', 'trays')))]
def eq_p(a, z): return Q(f'<span class="nw">{a} = {_(z, 20)}</span>')


@dom('g5-nf')
def _g5_nf():
    return [page(
        work('5.NF.A.1', Q(n('2/3 + 1/4', '3/5 + 1/3')), n('11/12', '14/15'), head='Add. ' + SW),
        work('5.NF.A.1', Q(n('3 1/2 − 1 2/3', '4 1/4 − 2 5/6')), n('1 5/6', '1 5/12'), head='Subtract. ' + SW),
        work('5.NF.A.2', n('Khalid walks 1/2 km. Then he walks 2/5 km. How far does he walk in all?', 'Noor walks 3/8 km. Then she walks 1/2 km. How far does she walk in all?'), n('9/10', '7/8'), 'km'),
        work('5.NF.A.2', n('A rope is 4 1/4 m long. Reem cuts off 1 1/2 m. How much rope is left?', 'A rope is 5 1/3 m long. Omar cuts off 2 1/2 m. How much rope is left?'), n('2 3/4', '2 5/6'), 'm')),
        page(
        work('5.NF.B.3', n('6 children share 4 pizzas equally. How much pizza does each child get?', '8 children share 6 pizzas equally. How much pizza does each child get?'), n('2/3 (or 4/6)', '3/4 (or 6/8)'), 'of a pizza'),
        work('5.NF.B.4', Q(n('3/4 × 2/5', '5/6 × 3/10')), n('3/10 (or 6/20)', '1/4 (or 15/60)'), head='Multiply. ' + SW),
        work('5.NF.B.4', Q(svg(74, 46, rec(4, 2, 40, 32, SOFT) + ftx(24, 40.4, n('5/6', '3/4'), 5) + tx(30, 42.6, 'm', 5) + ftx(50, 17, n('2/3', '1/2'), 5) + tx(56, 19, 'm', 5))), n('5/9 (or 10/18)', '3/8'), 'square m', 'Find the area. ' + SW),
        box('5.NF.B.5', 'Do not multiply. ' + CMP, [Q(cmp_(x, y)) for x, y in n([('7 × 3/4', '7'), ('5 × 4/3', '5'), ('9 × 6/6', '9')], [('8 × 5/4', '8'), ('6 × 2/3', '6'), ('4 × 5/5', '4')])])),
        page(
        work('5.NF.B.6', n('A bus trip takes 4/5 hour. Huda sleeps for 1/2 of the trip. What fraction of an hour does she sleep?', 'A bus trip takes 5/6 hour. Ali reads for 2/5 of the trip. What fraction of an hour does he read?'), n('2/5 (or 4/10)', '1/3 (or 10/30)'), 'hour'),
        work('5.NF.B.6', n('A recipe uses 1 1/2 cups of flour. Ali makes 3/4 of the recipe. How much flour does he need?', 'A recipe uses 2 1/2 cups of rice. Sara makes 1/3 of the recipe. How much rice does she need?'), n('1 1/8 (or 9/8)', '5/6'), n('cups', 'cup')),
        work('5.NF.B.7', Q(n('1/4 ÷ 3', '1/5 ÷ 2')), n('1/12', '1/10'), head='Divide. ' + SW),
        work('5.NF.B.7', n('A ribbon is 5 m long. Sara cuts it into pieces. Each piece is 1/4 m. How many pieces does she cut?', 'A ribbon is 4 m long. Omar cuts it into pieces. Each piece is 1/6 m. How many pieces does he cut?'), n(20, 24), 'pieces'))]


@dom('g5-md')
def _g5_md():
    L = n([2, 1, 3, 2], [1, 3, 2, 2]); v = ['1/4', '1/2', '3/4', '1']; T_ = sum(k * Fr(x) for k, x in zip(L, v))
    a, b, c = n((4, 2, 3), (5, 3, 2)); p, q, r = n((8, 5, 6), (9, 4, 7))
    return [page(
        box('5.MD.A.1', 'Write the missing number.', [eq_v(*z) for z in n([('2.5 m', '250', 'cm'), ('4 pounds', '64', 'ounces'), ('3,400 g', '3.4', 'kg'), ('8 feet', '96', 'inches')], [('3.2 L', '3,200', 'mL'), ('6 feet', '72', 'inches'), ('4,700 m', '4.7', 'km'), ('5 gallons', '20', 'quarts')])], fs=16),
        box('5.MD.C.3', 'What do we measure? Circle.', [T(f'{s}<br>' + ch(o, z)) for s, o, z in n([('the space inside a box', ['area', 'volume'], 'volume'), ('How many unit cubes fill a box?', ['volume', 'perimeter'], 'volume'), ('the unit for volume', ['cm²', 'cm³'], 'cm³')], [('the water that fills a tank', ['volume', 'area'], 'volume'), ('How many unit squares cover a floor?', ['volume', 'area'], 'area'), ('the unit for the space in a room', ['m³', 'm²'], 'm³')])]),
        box('5.MD.C.4', 'Each cube is 1 cubic cm. Find the volume.', [Q(cub(a, b, c, 8) + '<br>' + _(a * b * c) + ' cubic cm')]),
        work('5.MD.C.5', Q(cub(6, 3, 4, 7, 0, (f'{p} m', f'{q} m', f'{r} m'))), p * q * r, 'cubic m', 'Find the volume. ' + SW)),
        page(
        work('5.MD.C.5', n('A box is 10 cm long, 6 cm wide and 4 cm high. A small box of 60 cubic cm goes inside. How much space is left?', 'A tank is 9 cm long, 5 cm wide and 8 cm high. Water fills 150 cubic cm of it. How much space is left?'), n(180, 210), 'cubic cm', 'Solve. Show both steps.', how=n('10 × 6 × 4 = 240. 240 − 60 = 180.', '9 × 5 × 8 = 360. 360 − 150 = 210.')),
        work('5.MD.A.1', n('Omar has 1.5 L of juice. He fills cups of 250 mL. How many cups can he fill?', 'Huda has 2.4 m of ribbon. She cuts pieces of 40 cm. How many pieces can she cut?'), 6, n('cups', 'pieces')),
        box('5.MD.B.2', 'The line plot shows the juice in some glasses.', [T(f'How many glasses are there? {_(sum(L))}'), T(F(f'How many glasses hold more than {n("1/2", "1/4")} cup? ') + _(n(sum(L[2:]), sum(L[1:])))), T(f'How much juice is there in all? {_(frs(T_), 22)} cups')], full=1, art=lineplot(v, L, 120, 'Cups of juice')), rows=[1, 1.1])]
def eq_v(a, z, u): return Q(f'<span class="nw">{a} = {_(z, 17)} {u}</span>')


@dom('g5-g')
def _g5_g():
    P = n([(3, 7, 'A'), (8, 2, 'B'), (0, 5, 'C')], [(6, 4, 'A'), (2, 9, 'B'), (7, 0, 'C')]); W = n([(4, 6, 'D'), (9, 1, 'E'), (0, 3, 'F')], [(5, 8, 'D'), (1, 6, 'E'), (8, 0, 'F')]); k = n(3, 4); pt = [(x, k * x, '') for x in ((1, 2, 3) if S.v == 0 else (0, 1, 2))]
    return [page(
        box('5.G.A.1', 'Write the ordered pair for each point.', [Q(f'{t}: {_(f"({x}, {y})", 26)}') for x, y, t in P], full=1, side=1, art=coord(10, P, s=7.4)),
        box('5.G.A.1', 'Plot and label each point.', [Q(f'{t} ({x}, {y})') for x, y, t in W], full=1, side=1, art=coord(10, ap=W, s=7.4))),
        page(
        box('5.G.A.2', n('Each box holds 3 pens. x = boxes, y = pens.', 'Each car has 4 wheels. x = cars, y = wheels.'), [Q(table([['x', *[p[0] for p in pt]], ['y', *[(p[1],) for p in pt]]], head=0, side=1, w=11)), T('Plot the 3 points. Join them.'), T(n('How many pens are in 5 boxes? ', 'How many wheels do 6 cars have? ') + _(n(15, 24)))], full=1, side=1, art=coord(10, ap=pt, s=7, join=1)),
        box('5.G.B.3', 'True or false? Circle.', [T(f'{s}<br>' + ch(['True', 'False'], 'True' if z else 'False')) for s, z in n([('All squares are rhombuses.', 1), ('All parallelograms are rectangles.', 0), ('All rectangles have 4 right angles.', 1)], [('All squares are rectangles.', 1), ('All rhombuses are squares.', 0), ('All rhombuses have 4 equal sides.', 1)])]),
        explain('5.G.B.4', n('A shape has 4 equal sides and no right angles. What is the best name? How do you know?', 'A shape has 4 right angles and 4 equal sides. What is the best name? How do you know?'), n('Rhombus. It has 4 equal sides. It is not a square: it has no right angles.', 'Square. It has 4 equal sides and 4 right angles.')), rows=[1.1, 1])]


@dom('g5-oa')
def _g5_oa():
    a, b = n((3, 6), (2, 8)); gp = n([(1, 3), (2, 6), (3, 9)], [(3, 1), (6, 2), (9, 3)])
    return [page(
        *[work('5.OA.A.1', Q(x), z, head='Find the value. ' + SW) for x, z in n([('25 + 9 × 13', 142), ('4 × (18 − 7) + 6', 50), ('[36 ÷ (2 + 4)] × 5', 30)], [('40 + 6 × 14', 124), ('5 × (21 − 9) − 8', 52), ('[48 ÷ (3 + 5)] × 7', 42)])],
        box('5.OA.A.2', 'Write an expression.', [T(s + f'<br>{_(z, 52)}') for s, z in n([('Add 8 and 7. Then multiply by 3.', '(8 + 7) × 3'), ('Divide 40 by 5. Then subtract 2.', '40 ÷ 5 − 2')], [('Subtract 4 from 12. Then multiply by 6.', '(12 − 4) × 6'), ('Multiply 9 by 3. Then add 10.', '9 × 3 + 10')])])),
        page(
        box('5.OA.B.3', f'Both patterns start at 0. Write the numbers.', [Q(table([['x: add ' + str(a), 0, *[(a * i,) for i in (1, 2, 3, 4)]], ['y: add ' + str(b), 0, *[(b * i,) for i in (1, 2, 3, 4)]]], head=0, side=1, w=19)), Q('<span class="w">Write the ordered pairs.</span><br>' + '(0, 0) &nbsp; ' + ' &nbsp; '.join(_(f'({a * i}, {b * i})', 25) for i in (1, 2, 3)))], full=1, fs=16),
        explain('5.OA.B.3', f'Look at your 2 patterns. How does each y number compare with its x number?', f'Each y is {b // a} times its x. Adding {b} is {b // a} times as much as adding {a}.'),
        box('5.OA.B.3', 'Draw a dot for each ordered pair.', [Q('<span class="w">' + ', &nbsp;'.join(f'({x}, {y})' for x, y in gp) + '</span><br>' + coord(10, ap=[(x, y, '') for x, y in gp]))], fs=16),
        explain('5.OA.A.2', n('Do not calculate. Look at 3 × (256 + 48). How many times as large is it as 256 + 48? How do you know?', 'Do not calculate. Look at 5 × (734 − 89). How many times as large is it as 734 − 89? How do you know?'), n('3 times as large. It is 3 groups of 256 + 48.', '5 times as large. It is 5 groups of 734 − 89.'), full=1, k=2), rows=[.85, 1.2, .62])]
