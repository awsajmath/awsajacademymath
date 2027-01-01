from kit import *
import g4_3, g4_4
D = {}

# ---------------------------------------------------------------- read and plot
_old = g4_3.D['g4-read-and-plot-coordinates'][0]['wrong']
GP = 'grid paper and a counter'
def pl(*pt, **o): return CO(10, 10, pt=list(pt), **o)
D['g4-read-and-plot-coordinates'] = [Q('A is at (6, 3). B (3, 9) is 3 across, 9 up', 'A (6, 3). B at (3, 9)', [
    _old[0],
    W('Plotted B at (9, 3)', 'Went up first', 'Used 9 for across and 3 for up. The **first** number is always across.', 'First number across. Second number up.', [
        S('Touch the first number', TB(['across', 'up'], ['3', '9'], h=1, hi=[(None, 0)]), '“B is (3, 9). The first number is **3**. It says across.”'),
        S('Go 3 across, then 9 up', pl((3, 9, 'B', 'r'), ar=[(0, 0, 3, 0), (3, 0, 3, 9)]), '“Start at 0. 3 **across**. Then 9 **up**.”'),
        S('Compare the 2 points', pl((3, 9, '(3, 9)', 'r'), (9, 3, '(9, 3)', 'b')), '“They are different points. B is at **3 across, 9 up**.”')],
        ('Plot the point (2, 7). Where is it?', '2 across, 7 up', '7 across, 2 up'), use=GP),
    _old[1]])]

# ---------------------------------------------------------------- translation
SA = g4_4.SA; mv = g4_4.mv; SB = mv(SA, 6, -2); SC = mv(SB, -5, -1)
def tg(*sh, **o): return CO(10, 7, nonum=1, pg=[(s, c) for s, c in sh], **o)
TU = 'squared paper and a cut-out shape'
AB = (SA, 'b'), (SB, 'y')
D['g4-translation'] = [Q('A to B: 6 right, 2 down. Then B: 5 left, 1 down', '6 right, 2 down', [
    W('4 right, 2 down', 'Counted the gap', 'Counted the empty squares between A and B. Count from a vertex to the **same** vertex.', 'Same vertex to same vertex.', [
        S('Mark the same vertex', tg(*AB, pt=[(1, 6, '', 'r'), (7, 4, '', 'r')]), '“Top left vertex of A. Top left vertex of B.”'),
        S('Count from dot to dot', tg(*AB, pt=[(1, 6, '', 'r'), (7, 4, '', 'r')], ar=[(1, 6, 7, 6), (7, 6, 7, 4)]), '“1, 2, 3, 4, 5, **6** right. 1, **2** down.”'),
        S('Check another vertex', tg(*AB, pt=[(1, 4, '', 'r'), (7, 2, '', 'r')], ar=[(1, 4, 7, 4), (7, 4, 7, 2)]), '“It is the same: **6 right and 2 down**. Then B goes 5 left, 1 down.”')],
        ('A 2 by 2 square slides 5 right. The gap is 3 squares. How far?', '5 right', '3 right'), use=TU),
    W('7 right, 3 down', 'Counted the start as 1', 'Said 1 on the vertex where it starts, so each number is 1 too big.', 'The start is 0. Count the jumps.', [
        S('Put a finger on the vertex', tg(*AB, pt=[(1, 6, '0', 'r')]), '“This is the start. I say **0**, not 1.”'),
        S('Count the jumps', tg(*AB, pt=[(1, 6, '0', 'r')] + [(1 + i, 6, str(i), 'w') for i in range(1, 7)], ar=[(7, 6, 7, 4)]), '“1 jump, 2 jumps ... **6** jumps right. Then 2 jumps down.”'),
        S('Say the move', TB(['right', 'down'], ['6', '2'], h=1), '“A to B is **6 right, 2 down**. Then B goes 5 left, 1 down.”')],
        ('A square slides 3 right and 2 down. How far does each vertex go?', '3 right, 2 down', '4 right, 3 down'), use=TU),
    W('Moved B 1 left, 5 down', 'Swapped the 2 numbers', 'Used 1 for left and 5 for down. The shape goes off the grid.', 'First 5 left. Then 1 down.', [
        S('Mark one vertex of B', tg((SB, 'y'), pt=[(7, 4, '', 'r')]), '“Say the move: **5 left**, then 1 down.”'),
        S('Go 5 left, then 1 down', tg((SB, 'y'), pt=[(7, 4, '', 'r'), (2, 3, '', 'r')], ar=[(7, 4, 2, 4), (2, 4, 2, 3)]), '“1, 2, 3, 4, **5** left. Now **1** down. Mark it.”'),
        S('Do the same for each vertex', tg((SB, 'y'), (SC, 'g')), '“Same shape, same size. A to B is 6 right, 2 down. B goes **5 left, 1 down**.”')],
        ('Move a square 4 left and 2 down. How does each vertex move?', '4 left, 2 down', '2 left, 4 down'), use=TU)])]

# ---------------------------------------------------------------- reflection
T = [(2, 6), (6, 6), (6, 5)]; IM = [(2, 2), (6, 2), (6, 3)]; dn = lambda p, c='r': (*p, '', c)
def rf(*sh, **o): return CO(8, 8, mir=(0, 4, 8, 4), pg=[(s, c) for s, c in sh], **o)
RU = 'grid paper and a small mirror'
D['g4-reflection-in-horizontal-and-vertical-lines'] = [Q('The image is at (2, 2), (6, 2), (6, 3)', '(2, 2), (6, 2), (6, 3)', [
    W('Moved it down 4', 'Did not flip it', 'Moved every vertex down 4 squares. That is a translation. A reflection **flips** the shape.', 'Near the line stays near the line.', [
        S('Find the vertex near the line', rf((T, 'b'), pt=[(6, 5, 'near', 'r')]), '“This vertex is 1 square above the line. It is the **nearest**.”'),
        S('Mark 1 below the line', rf((T, 'b'), pt=[dn((6, 5)), dn((6, 3), 'y')], ar=[(6, 5, 6, 4), (6, 4, 6, 3)]), '“1 above, so **1 below**. Its image is near the line too.”'),
        S('Do the other 2. Join them', rf((T, 'b'), (IM, 'y'), ar=[(2, 6, 2, 4), (2, 4, 2, 2)]), '“2 above, so 2 below. The image is at **(2, 2), (6, 2), (6, 3)**.”')],
        ('A point is 3 above the line, one is 1 above. Which image is nearer?', 'the 1 above', 'the 3 above'), use=RU),
    W('Drew it 1 too high', 'Said 1 on the line', 'Counted the line as 1, so each vertex of the image is 1 square too near the line.', 'The line is 0. Count the squares.', [
        S('Count down to the line', rf((T, 'b'), pt=[dn((2, 6))], ar=[(2, 6, 2, 5), (2, 5, 2, 4)]), '“1, **2** squares. Now I am on the line.”'),
        S('Start at 0 on the line', rf((T, 'b'), pt=[(2, 4, '0', 'r'), (2, 3, '1', 'w'), (2, 2, '2', 'y')], ar=[(2, 4, 2, 3), (2, 3, 2, 2)]), '“The line is **0**. Then 1, **2** squares below.”'),
        S('Do each vertex. Join them', rf((T, 'b'), (IM, 'y')), '“The same distance each time: **(2, 2), (6, 2), (6, 3)**.”')],
        ('The line is y = 4. A point is at (5, 7). Where is its image?', '(5, 1)', '(5, 2)'), use=RU)], short='Reflect the triangle'),
    g4_4.D['g4-reflection-in-horizontal-and-vertical-lines'][1]]

# ---------------------------------------------------------------- known facts
HG = 'a hundred square'
D['g4-use-known-facts-to-add-and-subtract-decimals-within-1'] = [Q('0.52 + 0.37 = 0.89 and 0.86 − 0.32 = 0.54', '0.89 and 0.54', [
    W('8.9', 'Point in the wrong place', 'Used the fact 89, but wrote the point after the 8. 8.9 is more than 8 wholes.', '89 hundredths is 0.89.', [
        S('Show 0.52', DG((52, '0.52')), '“52 **hundredths**. It is less than 1 whole.”'),
        S('Put 0.37 more', DG((52, '52 + 37', 37)), '“52 + 37 = 89. Now **89 hundredths**. Still less than 1.”'),
        S('Write 89 hundredths', g4_3.PV(['0', '8', '9']), '“0 ones, 8 tenths, 9 hundredths: **0.89**. And 54 hundredths is **0.54**.”')],
        ('I know 43 + 25 = 68. So 0.43 + 0.25 is ?', '0.68', '6.8'), use=HG),
    W('89', 'Forgot the point', 'Wrote the whole number fact. But we add **hundredths**, not ones.', '89 hundredths, not 89 ones.', [
        S('Is it more than 1?', DG((52, '0.52'), (37, '0.37')), '“Both are less than 1 whole. Can they make 89 wholes?” (No)'),
        S('Put them together', DG((52, '89 squares', 37)), '“89 of 100 squares. That is 89 **hundredths**.”'),
        S('Write it with the point', C('0.52', '0.37', '+', hi=1, ans='0.89'), '“**0.52 + 0.37 = 0.89**. And 0.86 − 0.32 = **0.54**.”')],
        ('I know 61 + 24 = 85. So 0.61 + 0.24 is ?', '0.85', '85'), use=HG),
    W('1.18', 'Added both times', 'Did **0.86 + 0.32 = 1.18**. The sign in the second one is **−**.', 'Circle the sign: −.', [
        S('Circle the sign', E('0.86 ((−)) 0.32'), '“Minus. The answer is **less** than 0.86.”'),
        S('Show 0.86', DG((86, '0.86')), '“86 hundredths. Now cover **32** squares.”'),
        S('Count what is left', DG((54, '0.54 is left')), '“86 − 32 = 54. So **0.86 − 0.32 = 0.54**. The first answer is **0.89**.”')],
        ('I know 75 − 23 = 52. So 0.75 − 0.23 is ?', '0.52', '0.98'), use=HG)])]

# ---------------------------------------------------------------- choose a way
_e = g4_4.D['g4-efficient-strategies-for-adding-and-subtracting-decimals'][0]['wrong']
D['g4-efficient-strategies-for-adding-and-subtracting-decimals'] = [Q('15 − 4.25 is easier in jumps. It is 10.75', '15 − 4.25 = 10.75', [
    W('Circled 15.32 − 4.78', 'Did not look first', 'Both numbers have hundredths, so jumps are hard. That one is better in columns.', 'Look for a whole number.', [
        S('Look at 15.32 − 4.78', C('15.32', ' 4.78', M), '“2 − 8: not enough. I must exchange. **Columns** are better.”'),
        S('Look at 15 − 4.25', L(14.75, (15, 14.75, '− 0.25')), '“15 is a **whole number**, so jumps are easy. 15 − 0.25 = 14.75.”'),
        S('Jump the 4 too', L(10.75, (15, 14.75, '− 0.25'), (14.75, 10.75, '− 4')), '“14.75 − 4 = 10.75. So **15 − 4.25 = 10.75**.”')],
        ('Which is easier in jumps: 18 − 3.5 or 18.43 − 3.57?', '18 − 3.5', '18.43 − 3.57'), use=g4_4.NLT),
    _e[0], _e[1]])]
