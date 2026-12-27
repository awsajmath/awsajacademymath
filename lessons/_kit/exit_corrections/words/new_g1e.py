"""Grade 1 tables, graphs, position, turns, shapes, missing numbers and stories: the wrong answers of the exits that goal_match changed."""
from kit import *
import g1_1, g1_2, g1_3
from g1_1 import joined, TWO
from g1_2 import TY, hops, gap, take, TEN
from g1_3 import arrows, turn, PIC, jumps, pairs, CT, tx, ln, INK, YEL, RED

D = {}
CUBE = 'linking cubes'

# ================================================================ tables and graphs
WJ = MM((TY(13), 'water: 13'), (TY(5), 'juice: 5'), v=1)
WT = lambda **o: TB(['Drink', 'Total'], ['water', '13'], ['juice', '5'], h=1, **o)
D['g1-tables'] = [Q('Water 13, juice 5: 8 more', 'water 13, juice 5: 8 more', [
    W('18 more', 'Added', 'The totals are right. Then added: **13 + 5 = 18**. “How many more” compares the 2 numbers.', '“How many more” means find the difference.', [
        S('Read the 2 totals', WT(hi=[(1, 1), (2, 1)]), '“Water **13**. Juice **5**. How many **more**?”'),
        S('Put them side by side', LB(('water', 13, 'b', '13'), ('juice', 5, 'y', '5')), '“Look at the part of the water bar past the 5.”'),
        S('Find the difference', gap(13, 5), '“5 and what make 13? 13 − 5 = 8. **8** more chose water.”')],
        ('Tea: 11 children. Milk: 7 children. How many more chose tea?', '4', '18'), use=CUBE),
    W('13 more', 'Wrote the water total', 'Wrote how many chose water, **13**. Did not compare it with juice.', 'Match 5 with 5. Count only the extra ones.', [
        S('Say what 13 is', WT(hi=[(1, None)]), '“13 is **all** the water. The question is how many **more**.”'),
        S('Take away the 5 that match', take(13, 5), '“5 water cubes match the 5 juice cubes. Cross them out.”'),
        S('Count what is left', OB((8, 'c', 'b'), num=1), '“1, 2, 3 ... **8**. **8** more chose water than juice.”')],
        ('Red: 12 children. Blue: 9 children. How many more chose red?', '3', '12'), use=CUBE),
    W('Water: 5', 'Counted the groups', 'Counted 2 groups and 3 marks: 2 + 3 = **5**. But each group is **5** marks.', '1 group is 5. Count 5, 10, then 1 more each time.', [
        S('Look at 1 group', TY(5), '“4 marks up and 1 across. That is **5**, not 1.”'),
        S('Count the water row', TY(13), '“5, 10, 11, 12, **13**. Write 13.”'),
        S('Finish the table', WJ, '“Water **13**. Juice **5**. 13 − 5 = 8. **8** more.”')],
        ('Draw 2 groups of 5 and 1 more mark. What is the total?', '11', '3'), use='craft sticks')])]

AB = lambda **o: BG(('apple', 6), ('banana', 8), max=10, **o)
D['g1-block-diagrams'] = [dict(g1_2.D['g1-block-diagrams'][0]), Q('Shade apple 6 blocks and banana 8 blocks', '6 and 8', [
    W('Shaded 1 block', 'Shaded only block number 6', 'Shaded **one** block. But 6 children need 6 blocks.', '1 block is 1 child.', [
        S('Ask what 1 block is', OB((1, 'sq', 'y', '1 child')), '“1 block is **1** child. We have 6 children.”'),
        S('Shade from the bottom', OB((6, 'sq', 'y', 'apple'), num=1), '“1, 2, 3, 4, 5, **6**. Shade all the blocks up to 6.”'),
        S('Do the same for banana', AB(), '“Apple: **6** blocks. Banana: **8** blocks.”')],
        ('5 children. How many blocks?', '5', '1'), use=CUBE),
    W('8 and 6', 'Swapped the 2 numbers', 'Shaded 8 for apple. But apple is 6 in the table.', 'Read across each row.', [
        S('Read the apple row', TB(['Food', 'Children'], ['apple', '6'], ['banana', '8'], h=1, hi=[(1, None)]), '“Finger on **apple**. Go across: **6**.”'),
        S('Read the banana row', TB(['Food', 'Children'], ['apple', '6'], ['banana', '8'], h=1, hi=[(2, None)]), '“Finger on **banana**. Go across: **8**.”'),
        S('Match with the columns', AB(), '“Apple column: **6** blocks. Banana column: **8** blocks.”')],
        ('Tea 3, milk 7. How many blocks for tea?', '3', '7'), use=CUBE)], short='Shade the blocks')]

LU = g1_2.LU
D['g1-interpret-pictograms-1-1'] = [Q('Rice 6, salad 2: 4 more. In all: 11', '4 more, 11 in all', [
    W('8 more', 'Added rice and salad', 'Added: **6 + 2 = 8**. “How many more” asks for the extra triangles in the rice row.', 'Match the 2 rows. Count the extra ones.', [
        S('Match the rows', OB((6, 'tri', 'g', 'rice'), (2, 'tri', 'g', 'salad'), match=1, z=26), '“2 rice triangles have a partner. The others are **extra**.”'),
        S('Find the difference', gap(6, 2), '“2 and what make 6? **4**. 6 − 2 = **4**.”'),
        S('Now find how many in all', LU(), '“4 more had rice. In all: 3 + 6 + 2 = 11. **4 more, 11 in all**.”')],
        ('Draw circles: cats 7, birds 3. How many more cats?', '4', '10'), show=0, use='counters'),
    W('8 in all', 'Left out the fish row', 'Added only rice and salad: **6 + 2 = 8**. “In all” means **every** row.', 'In all: count every row.', [
        S('Point to every row', LU(), '“How many rows? 3. Fish teachers count too.”'),
        S('Add the 3 numbers', BM([(3, '3', 'b'), (6, '6', 'y'), (2, '2', 'g')], top='?'), '“3 + 6 = 9. 9 + 2 = **11**.”'),
        S('Write both answers', E('6 − 2 = **4**', '3 + 6 + 2 = **11**'), '“**4 more** had rice than salad. **11** teachers **in all**.”')],
        ('Draw circles: red 2, blue 4, green 3. How many in all?', '9', '7'), use='counters'),
    W('6 more', 'Wrote the rice row', 'Counted the rice row, **6**. That is how many had rice, not how many **more**.', 'Take away the 2 that match salad.', [
        S('Read both rows', LU(hi=1), '“Rice is **6**. Salad is 2. How many **more**?”'),
        S('Take away 2', OB((6, 'tri', 'g', 'rice', 2)), '“2 of the 6 match salad. Cross them out. **4** are left.”'),
        S('Write both answers', E('6 − 2 = **4**', '3 + 6 + 2 = **11**'), '“**4 more** had rice than salad. **11** teachers **in all**.”')],
        ('Draw circles: tea 5, milk 3. How many more tea?', '2', '5'), use='counters')])]

HF = [(2, '2', 'b'), (2, '2', 'b'), (2, '2', 'b'), (2, '2', 'b')]
_d = '1 circle = 2 days. How do you show 5 days?'
D['g1-draw-pictograms-2-5-and-10'] = [dict(g1_3.D['g1-draw-pictograms-2-5-and-10'][0]), Q('1 circle = 2 days: 9 days is 4 and a half', '4 and a half', [
    W('9 circles', 'Drew 1 circle for each day', 'Drew 1 circle for each day. But 1 circle is **2** days.', 'Read the key. Put the 9 in 2s.', [
        S('Read the key', TB(['1 circle', '2 days'], ['2 circles', '4 days'], z=24, hi=[(0, None)]), '“1 circle is **2** days, not 1.”'),
        S('Put 9 in 2s', pairs(9), '“2, 4, 6, 8. That is 4 circles. **1** day is left over.”'),
        S('Draw the circles', PIC(('sun', 9), key=2), '“1 day is half of 2. Draw **4 circles and half a circle**.”')],
        (_d, '2 and a half', '5 circles'), use=CT),
    W('5 circles', 'Drew a full circle for 1', '4 circles is 8 days. Then drew a **full** circle for 1 day.', '1 day is half a circle.', [
        S('Count the 5 circles', jumps(2, 5), '“2, 4, 6, 8, 10. 5 circles is **10** days. Is it 9?” (No)'),
        S('Look at the last one', BM([*HF, (1, '1', 'y')], top='9 days'), '“4 circles is 8. We need only **1** more day.”'),
        S('Draw half a circle', PIC(('sun', 9), key=2), '“Half of 2 is 1. **4 circles and half a circle** is 9.”')],
        (_d, '2 and a half', '3 circles'), use=CT)], short='1 circle = 2')]

JM = lambda **o: PIC(('juice', 45), ('milk', 20), key=10, t='tri', **o)
D['g1-interpret-pictograms-2-5-and-10'] = [Q('Juice is 45. 45 − 20 = 25 more than milk', '45 children, 25 more', [
    W('50 children', 'Counted the half as 10', 'Said 10 for the half triangle too: 10, 20, 30, 40, **50**. Half of 10 is **5**.', 'Half a triangle is half of 10. That is 5.', [
        S('Break a ten in half', BM([(10, '10', 'g')], [(5, '5', 'g'), (5, '5', 'w')]), '“1 triangle is 10. **Half** a triangle is **5**.”'),
        S('Count the juice row', NL(0, 50, 10, j=[(0, 10, '10'), (10, 20, '10'), (20, 30, '10'), (30, 40, '10'), (40, 45, '5')]), '“10, 20, 30, 40. Then 5 more: **45**.”'),
        S('Find how many more', gap(45, 20), '“Juice **45**. Milk 20. 45 − 20 = 25. **25** more.”')],
        ('1 star = 10. How many is 2 stars and half a star?', '25', '30'), show=0, use=BLOCKS),
    W('65 more', 'Added the 2 rows', 'Juice is 45, that is right. Then added: **45 + 20 = 65**. “How many more” compares.', '“How many more” means find the difference.', [
        S('Look at both rows', JM(), '“Juice **45**. Milk **20**. Which has more?”'),
        S('Find the extra part', gap(45, 20), '“20 and what make 45?”'),
        S('Take away 2 tens', B(45, x={'t': 2}), '“4 tens take away 2 tens. 45 − 20 = **25**. Juice **45**, **25** more.”')],
        ('Red: 35 children. Blue: 10 children. How many more chose red?', '25', '45'), use=BLOCKS),
    W('5 children', 'Counted the pictures', 'Counted 5 pictures in the juice row. Did not use the key: 1 triangle is **10** children.', 'Read the key. Say 10 for each triangle.', [
        S('Read the key', PIC(('1 triangle', 10), key=10, t='tri'), '“Is 1 triangle 1 child?” (No) “It is **10** children.”'),
        S('Count the juice row', JM(hi=0), '“10, 20, 30, 40. Half a triangle is 5 more: **45**.”'),
        S('Find how many more', gap(45, 20), '“Juice **45**. Milk 20. 45 − 20 = 25. **25** more.”')],
        ('1 star = 10. How many is 3 stars?', '30', '3'), use=BLOCKS)])]

# ================================================================ position and turns
def ball(to='', hands=False):
    """The picture of the exit: a ball with A above, B left, C right, D below. to = the letters that are red (an arrow goes there)."""
    P = dict(A=(140, 30, 'cup'), B=(40, 96, 'car'), C=(240, 96, 'apple'), D=(140, 162, 'book')); s = f"<circle cx='140' cy='92' r='17' fill='{YEL}' stroke='{INK}' stroke-width='2.5'/>"
    for k, (x, y, w) in P.items():
        on = k in to; s += tx(x, y - 2, k, 25, RED if on else INK) + tx(x, y + 18, w, 17, INK)
        if on: s += {'B': ln(116, 92, 78, 92, RED, 4) + ln(78, 92, 86, 85, RED, 4) + ln(78, 92, 86, 99, RED, 4), 'C': ln(164, 92, 202, 92, RED, 4) + ln(202, 92, 194, 85, RED, 4) + ln(202, 92, 194, 99, RED, 4),
                     'D': ln(140, 113, 140, 135, RED, 4) + ln(140, 135, 133, 127, RED, 4) + ln(140, 135, 147, 127, RED, 4), 'A': ln(140, 71, 140, 54, RED, 4) + ln(140, 54, 133, 62, RED, 4) + ln(140, 54, 147, 62, RED, 4)}[k]
    if hands: s += tx(40, 24, 'LEFT', 18) + tx(240, 24, 'RIGHT', 18)
    return SV(280, 188, s)
TH = 'a ball and 4 things round it'
D['g1-language-of-position'] = [Q('Left of the ball: B. Below the ball: D', 'left B, below D', [
    W('left: C', 'Mixed up left and right', 'Went to the apple, on the **right**. The car is on the left.', 'Hold up your left hand. It makes an L.', [
        S('Find left and right', ball(hands=True), '“Left hand up. It makes an **L**. Point to that side.”'),
        S('Go left from the ball', ball('B'), '“Start at the ball. Go **left**. It is the car: **B**.”'),
        S('Go down from the ball', ball('BD'), '“Now go **down** from the ball: D. Left is **B**. Below is **D**.”')],
        ('Draw a dot. Draw a star on its right. Is the dot left or right?', 'left', 'right'), use=TH),
    W('below: A', 'Mixed up above and below', 'Went up to the cup. That is **above** the ball. Below means lower down.', 'Below: go down. Above: go up.', [
        S('Do it with your hands', E('**above**: up', '**below**: down'), '“Hand up: above. Hand down: **below**.”'),
        S('Go down from the ball', ball('D'), '“Start at the ball. Go **down**. It is the book: **D**.”'),
        S('Write both letters', ball('BD'), '“Left of the ball is **B**. Below the ball is **D**.”')],
        ('Put a pen on a book. Is the book above or below the pen?', 'below', 'above'), use=TH),
    W('below: C', 'Started at the wrong place', 'Did not start at the ball. The apple is next to the ball, not below it.', 'Put your finger on the ball first.', [
        S('Start at the ball', ball(), '“Put a finger on the **ball**. We always start here.”'),
        S('Go left. Go back.', ball('B'), '“Left: **B**. Now go back to the ball.”'),
        S('Go down', ball('BD'), '“From the ball, go down: **D**. Left is **B**. Below is **D**.”')],
        ('Draw a dot. Draw a star under it. Is the star above or below?', 'below', 'next to'), use=TH)])]

_r = 'Turn from down to right. Which way?'
BOTH = MM((turn(1), 'clockwise'), (turn(1, start=1, way=-1), 'our arrow'))
PA = 'a paper arrow and a clock'
D['g1-describe-turns'] = [dict(g1_3.D['g1-describe-turns'][0]), Q('Right to up: a quarter, counterclockwise', 'counter\u00adclockwise', [
    W('clockwise', 'Mixed up the 2 ways', 'The arrow goes the **other** way from the clock hands.', 'This is not like the clock.', [
        S('Watch the clock', CK((None, 0, 'start'), (None, 15, 'clockwise')), '“Clock hands go from up to right. That is **clockwise**.”'),
        S('Look at our arrow', arrows((90, 'Before'), (0, 'After')), '“Our arrow goes from right to up. Is it the same way?” (No)'),
        S('Look at both ways', BOTH, '“It is the other way: a **quarter turn counterclockwise**.”')],
        (_r, 'counterclockwise', 'clockwise'), use=PA),
    W('half turn', 'Did not count the quarters', 'A **half** turn from right ends at left, not up.', 'Right to up is 1 quarter.', [
        S('See a half turn', arrows((90, 'Before'), (270, 'half turn')), '“Right to **left** is a half turn. Our arrow points up.”'),
        S('Count the quarters', turn(1, start=1, way=-1), '“Right to up: only **1** quarter.”'),
        S('Look at the way', BOTH, '“Not like the clock. It is a **quarter turn counterclockwise**.”')],
        ('Turn from down to right. How far?', 'a quarter', 'a half'), use=PA)], short='Right to up')]

WALK = 'a grid on the floor'
def route(n=0, m=0, zero=False, corner=False):
    """The 4 by 2 grid of the exit. n = squares numbered to the corner, m = 1 numbers the last square, zero = writes 0 at the start."""
    c = lambda i: 6 + 60 * i + 30; s = ''
    for x in range(4):
        for y in range(2): s += f"<rect x='{6 + 60 * x}' y='{6 + 60 * y}' width='60' height='60' fill='{'#FFF3D0' if corner and (x, y) == (3, 0) else '#fff'}' stroke='#9AA6B2' stroke-width='2'/>"
    s += ln(c(0) + 18, 36, c(3), 36, '#E07A1F', 5) + ln(c(3), 36, c(3), 84, '#E07A1F', 5) + ln(c(3), 84, c(3) - 8, 74, '#E07A1F', 5) + ln(c(3), 84, c(3) + 8, 74, '#E07A1F', 5)
    s += f"<circle cx='{c(0)}' cy='36' r='18' fill='#2A62C9' stroke='{INK}' stroke-width='2.5'/>" + ln(c(0) - 9, 36, c(0) + 9, 36, '#fff', 4) + ln(c(0) + 9, 36, c(0) + 2, 29, '#fff', 4) + ln(c(0) + 9, 36, c(0) + 2, 43, '#fff', 4)
    s += tx(c(3), 116, 'tree', 17, '#2E7D32') + (tx(18, 62, '0', 18, RED) if zero else '')
    s += ''.join(tx(c(i) - (12 if i == 3 else 0), 60, i, 21, RED) for i in range(1, n + 1)) + (tx(c(3) + 19, 86, '1', 21, RED) if m else '')
    return SV(252, 132, s)
ALL3 = E('**3** squares', '**right** turn', '**1** square')
D['g1-describe-movement-and-turns'] = [Q('3 squares, right turn, 1 square', '3, right, 1', [
    W('4 squares', 'Counted the start square', 'Counted the square that the arrow starts in. That gives **4**. The first **move** is 1.', 'The start is 0. The first move is 1.', [
        S('Say 0 at the start', route(zero=True), '“I stand here. I did not move yet: **0**.”'),
        S('Count the moves', route(3, zero=True), '“Move: 1. Move: 2. Move: **3**. Now I am at the corner.”'),
        S('Finish the route', ALL3, '“Turn **right**. Move 1 more square. **3, right, 1**.”')],
        ('Stand still. Take 2 steps. How many moves?', '2', '3'), use=WALK),
    W('left turn', 'Mixed up left and right', 'Circled left. The arrow faces right, then it goes down. That is a **right** turn.', 'Turn your body the same way as the arrow.', [
        S('Stop at the corner', route(3, corner=True), '“Walk 3 squares. **Stop** at the corner.”'),
        S('Turn like the arrow', MM((turn(1, start=1), 'right turn'), (turn(1, start=1, way=-1), 'left turn')), '“From right to **down** is a right turn. A left turn goes up.”'),
        S('Finish the route', ALL3, '“Turn **right**. Move 1 square. **3, right, 1**.”')],
        ('Face the door. Turn to your right hand. Left or right turn?', 'right turn', 'left turn'), use=WALK),
    W('2 squares at the end', 'Counted the corner again', 'Counted the corner square and the tree square: **2**. We are at the corner already.', 'After the turn, start to count again.', [
        S('Stop at the corner', route(3, corner=True), '“3 moves. I am at the corner **now**.”'),
        S('Turn and move', route(3, 1), '“Turn right. Move: **1**. I am at the tree.”'),
        S('Say the route', ALL3, '“3 squares, turn **right**, 1 square. **3, right, 1**.”')],
        ('Stand at a corner. Take 1 step. How many moves?', '1', '2'), use=WALK)])]

# ================================================================ shapes
TOG = SV(250, 130, f"<path d='M10 10H120V120H10Z' fill='#CBDDF2' stroke='{INK}' stroke-width='4'/><path d='M120 10H230V120H120Z' fill='{YEL}' stroke='{INK}' stroke-width='4'/>")
TWOSQ = SH(dict(t='square', l='B'), dict(t='square', c='y', l='B'))
PT = '4 paper triangles'
D['g1-compose-and-recompose-shapes'] = [Q('2 triangles make B. 2 of those make A', 'B, then A', [
    W('B and B', 'Named only 1 square', '2 triangles make a square, B: that is right. But **2** squares side by side make a longer shape.', 'Put 2 squares side by side. Trace the outside.', [
        S('Take 2 squares', TWOSQ, '“This is B and this is B. Put them side by side.”'),
        S('Look at the new shape', TOG, '“Trace the outside. Are all 4 sides equal?” (No)'),
        S('Name both shapes', E('2 triangles: **B**', '2 squares: **A**'), '“2 long sides, 2 short sides: a rectangle. **B, then A**.”')],
        ('Put 2 square books side by side. What shape is it?', 'rectangle', 'square'), use=PT),
    W('A and B', 'Swapped the 2 letters', 'Wrote A first. 2 triangles make the **square**, B. Then 2 squares make the rectangle, A.', 'Do it in order: triangles first.', [
        S('Join the 2 triangles', joined(True), '“4 equal sides. This is a square: **B**.”'),
        S('Join 2 squares', TOG, '“Now 2 of those. This is longer: a rectangle, **A**.”'),
        S('Write the letters', E('2 triangles: **B**', '2 squares: **A**'), '“First **B**, then **A**.”')],
        ('Join 4 equal squares in 1 row. Square or rectangle?', 'rectangle', 'square'), use=PT),
    W('C', 'Did not see straight sides', 'Chose the circle. The new shape has straight sides. A circle has **no** straight sides.', 'Put them together. Count the sides.', [
        S('Slide the 2 triangles', TWO, '“The 2 long sides go together.”'),
        S('Count the sides outside', joined(True), '“1, 2, 3, **4** straight sides. It is a square: **B**.”'),
        S('Join 2 squares', TOG, '“4 straight sides again: a rectangle, A. **B, then A**.”')],
        ('Put 4 small squares together, 2 on 2. Square or circle?', 'square', 'circle'), use=PT)])]

# ================================================================ missing numbers and stories
D['g1-find-the-missing-number-within-20'] = [Q('9 + 7 = 16 and 12 − 3 = 9', '7 and 12', [
    W('7 and 6', 'Took away in the second one', 'The 7 is right. Then did **9 − 3 = 6**. But in ? − 3 = 9 the **whole** is missing.', 'The whole is missing: add the 2 parts.', [
        S('Tell it as a story', E('? − 3 = 9'), '“I had some. 3 went away. **9** are left. Did I have more than 9?” (Yes)'),
        S('Look at the bar', R('?', 3, 9, 'w', (3, 9)), '“The parts are 3 and 9. The **whole** is missing.”'),
        S('Put the parts together', F(9, 3), '“9 + 3 = 12, so **12** − 3 = 9. The numbers are **7** and **12**.”')],
        ('? − 2 = 8, so ? =', '10', '6'), use=TEN),
    W('25 and 12', 'Added in the first one', 'Did **9 + 16 = 25**. But 16 is the whole. 9 is one part of it.', 'The whole is 16. Find the other part.', [
        S('Find the whole', R(16, 9, '?', 'w', (9, 7)), '“**16** is all of it. 9 is one part. Can ? be 25?” (No)'),
        S('Jump from 9 to 16', hops(9, 16), '“9 is the start. Count the jumps: **7**.”'),
        S('Check both', E('9 + **7** = 16', '**12** − 3 = 9'), '“9 and 7 make 16. The numbers are **7** and **12**.”')],
        ('8 + ? = 14, so ? =', '6', '22'), use=TEN),
    W('8 and 12', 'Counted the 9', 'Counted up from 9 and counted 9 too: 9, 10, 11 ... 16 is **8** numbers.', 'Count the jumps, not the numbers.', [
        S('Start at 9', F(9), '“I have 9. I want 16. The next one makes **10**.”'),
        S('Count the jumps', hops(9, 16), '“10, 11, 12, 13, 14, 15, 16. That is **7** jumps.”'),
        S('Check both', E('9 + **7** = 16', '**12** − 3 = 9'), '“9 and 7 make 16. The numbers are **7** and **12**.”')],
        ('8 + ? = 13, so ? =', '5', '6'), use=TEN)])]

BD = '13 beads or counters'
JA = E('6 + **7** = 13', '13 − 3 = **10**')
D['g1-word-problems-join-and-take-away'] = [Q('6 beads, now 13: gets 7. Gives 3: 10 left', '7 and 10', [
    W('19 and 10', 'Added 6 and 13', 'Saw “more” and added: **6 + 13 = 19**. But 13 is what Lina has **now**.', '13 is the whole. Find the part Lina gets.', [
        S('Tell the story', E('6 + ? = **13**'), '“First 6. Then some more. **Now 13**.”'),
        S('Find the whole', R(13, 6, '?', 'w', (6, 7)), '“13 is all the beads. 6 is one part.”'),
        S('Fill up to 13', F(6, 7), '“6 and **7** make 13. Lina gets **7**. Then 13 − 3 = **10**.”')],
        ('Ali has 5 cars. Ali gets more. Now Ali has 11. How many did Ali get?', '6', '16'), use=BD),
    W('7 and 16', 'Added the 3 beads', 'The 7 is right. Then added: **13 + 3 = 16**. Lina **gives away** 3, so there are fewer.', 'Give away means some go. Take away.', [
        S('Act it out', E('Lina ((gives away))', '3 beads.'), '“Do the beads come or **go**?” (They go.) “More or fewer?” (fewer)'),
        S('Take 3 from 13', take(13, 3), '“13 beads. Cross out 3. **10** are left.”'),
        S('Write both answers', JA, '“Lina gets **7** beads. **10** beads are left.”')],
        ('Sara has 14 pens. Sara gives away 4. How many are left?', '10', '18'), use=BD),
    W('7 and 4', 'Took 3 from the 7', 'Did **7 − 3 = 4**. But Lina has **all 13** beads now, not only the 7 new ones.', 'Start with all the beads Lina has now.', [
        S('Ask how many now', OB((6, 'c', 'b', 'first'), (7, 'c', 'y', 'new'), z=24), '“6 beads and 7 new beads. **Now** Lina has 13.”'),
        S('Take 3 from 13', take(13, 3), '“Start with all 13. Cross out 3. **10** are left.”'),
        S('Write both answers', JA, '“Lina gets **7** beads. **10** beads are left.”')],
        ('Omar has 5 cars and gets 6. Omar gives away 1. How many are left?', '10', '5'), use=BD)])]

CB = E('13 + 4 = **17**', '7 + **6** = 13')
D['g1-word-problems-put-together-and-take-apart'] = [Q('13 cars, 4 buses: 17. 7 cars red: 6 blue', '17 and 6', [
    W('17 and 20', 'Added 13 and 7', 'The 17 is right. Then added: **13 + 7 = 20**. But 13 is **all** the cars. The 7 red cars are in it.', '13 is all the cars. Find the blue part.', [
        S('Find the whole', R(13, 7, '?', 'w', (7, 6)), '“**13** is all the cars. 7 are red. Can 20 be blue?” (No)'),
        S('Cross out the red cars', take(13, 7), '“7 of the 13 are red. The rest are **blue**.”'),
        S('Count the blue cars', CB, '“7 and 6 make 13. **17** in all. **6** blue cars.”')],
        ('There are 12 cups. 8 are red. The rest are blue. How many are blue?', '4', '20'), use='13 cubes in 2 colors'),
    W('17 and 10', 'Took 7 from all 17', 'Did **17 − 7 = 10**. But the 17 has buses in it. The red and blue ones are only **cars**.', 'Use only the 13 cars.', [
        S('Take the buses out', OB((13, 'sq', 'b', 'cars'), (4, 'sq', 'y', 'buses'), per=13, z=17), '“Which ones are red or blue? Only the **cars**: 13.”'),
        S('Find the blue part', R(13, 7, '?', '', (7, 6)), '“13 cars. 7 are red. Count on from 7 to 13: **6**.”'),
        S('Write both answers', CB, '“**17** cars and buses in all. **6** blue cars.”')],
        ('10 pens and 3 books. 6 pens are red. The other pens?', '4', '7'), use='cubes'),
    W('9 and 6', 'Took away 4 buses', 'Did **13 − 4 = 9**. “In all” means put the cars and the buses **together**.', '“In all” means add the parts.', [
        S('Circle the words', E('How many ((in all))?'), '“In all: we put cars and buses **together**.”'),
        S('Join the 2 parts', hops(13, 17), '“Start at 13. 4 more: 14, 15, 16, **17**.”'),
        S('Write both answers', CB, '“**17** in all. 7 and 6 make 13, so **6** blue cars.”')],
        ('There are 12 pens and 5 books. How many in all?', '17', '7'), use='17 cubes')])]
