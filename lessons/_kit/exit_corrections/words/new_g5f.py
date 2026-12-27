"""New exit questions of batch g5f (graphs, pie charts and angles)."""
from kit import *
import g5_3, g5_4
from g5_3 import DB, LIN, TRI, FAN, PIED, PROT
from g5_4 import PB, GRID, STRIP

D = {}

# ---------------------------------------------------------------- line graph
H = [('1', 2), ('2', 3), ('3', 6), ('4', 7), ('5', 9)]
LG = lambda n=5, **o: BG(*H[:n], g='line', step=1, max=10, **o)
D['g5-line-graphs'] = [Q('Week 2 is 3 cm. Points at (4, 7) and (5, 9)', '3 cm; (4, 7) and (5, 9)', [
    W('2 cm in the table', 'Read the line below', 'Read the number **2** on the side. The point is 1 small line above 2.', '1 line above 2 is 3.', [
        S('Go up from Week 2', LG(3, hi=1), '“Find Week 2. Go up to the point. Then go across.”'),
        S('Count the small lines', NL(0, 10, 1, t=[(0, '0'), (2, '2'), (4, '4'), (6, '6'), (8, '8'), (10, '10')], m=[(3, 'Week 2', 'r')]), '“Each small line is 1 cm. 1 more than 2 is **3**.”'),
        S('Write 3', TB(['Week', '1', '2', '3'], ['cm', '2', '3', '6'], hi=[(None, 2)]), '“Week 2 is **3 cm**.”')],
        ('A scale shows 4 and 6. A point is halfway. What number?', '5', '4'), use='the graph and a ruler'),
    W('Drew Week 4 at 8', 'Used only the printed numbers', 'Put the point on the **8** line. The table says 7 cm. 7 is the line between 6 and 8.', '7 is halfway between 6 and 8.', [
        S('Read the table', TB(['Week', '4', '5'], ['cm', '7', '9'], hi=[(None, 1)]), '“Week 4 is **7 cm**.”'),
        S('Find 7 on the scale', NL(0, 10, 1, t=[(0, '0'), (2, '2'), (4, '4'), (6, '6'), (8, '8'), (10, '10')], m=[(7, '7', 'r')]), '“7 is between 6 and 8. It is on the small line.”'),
        S('Draw both points', LG(), '“Week 4 at **7**. Week 5 at **9**. Then join them.”')],
        ('The scale shows 2, 4, 6. Where is 5?', 'Between 4 and 6', 'At 6'), use='the graph and a ruler'),
    W('Drew no lines', 'Stopped at the dots', 'Drew 2 points but no lines. A line graph joins the points in order.', 'Join week 3 to 4, then 4 to 5.', [
        S('Look at the first 3 weeks', LG(3), '“Lines join these points. They show the change.”'),
        S('Read the next 2 points', TB(['Week', '3', '4', '5'], ['cm', '6', '7', '9'], hi=[(None, 2), (None, 3)]), '“From 6 up to 7. From 7 up to 9.”'),
        S('Join them in order', LG(), '“Points at **(4, 7) and (5, 9)**, joined with a ruler.”')],
        ('Draw points (1, 2), (2, 4), (3, 3). What is next?', 'Join them in order', 'Nothing'), show=2, use='a ruler')])]

# ---------------------------------------------------------------- double bar graph
CUB = lambda q='': LB(('School', 15, 'b', '15'), ('Home', 5, 'o', '5'))
D['g5-dual-bar-charts'] = [Q('Thursday: 15 school lunch, 10 more than home', '15; 10 more', [
    W('14 or 16 children', 'Read the nearest number', 'Read a number on the side, 14 or 16. The bar stops at the line **between** them.', 'The line between 14 and 16 is 15.', [
        S('Find the bar', DB(only=('Thu',)), '“Thursday. School lunch is the **blue** bar.”'),
        S('Look between 14 and 16', NL(12, 16, 1, t=[(12, '12'), (14, '14'), (16, '16')], m=[(15, '?', 'r')]), '“The numbers go up by 2. The small lines go up by 1. Halfway is **15**.”'),
        S('Go across from the top', DB('Thu', 0), '“**15** children. Home lunch is 5, so it is 15 − 5 = **10** more.”')],
        ('Same graph: how many had school lunch on Tuesday?', '13', '12 or 14'), use='a ruler'),
    W('5 more', 'Read the other bar', 'Wrote the home lunch bar, **5**. “How many more” asks for the extra part of the taller bar.', 'Take away: 15 − 5.', [
        S('Read both bars', DB(only=('Thu',)), '“School lunch is 15. Home lunch is 5.”'),
        S('Put them side by side', CUB(), '“Where is the extra part? After the first 5.”'),
        S('Find the extra part', E('15 − 5 = **10**'), '“**10 more** children had school lunch.”')],
        ('One bar is 12, the other bar is 8. How many more is 12?', '4', '8'), use='2 towers of cubes'),
    W('20 more', 'Added both bars', 'Added the bars: **15 + 5 = 20**. That is all the children. “How many more” compares.', 'How many more: subtract.', [
        S('Circle the words', E('how many', '((more))'), '“Do we put the bars together or compare them?” (Compare)'),
        S('Compare the bars', CUB(), '“Match 5 with 5. What is left of the long bar?”'),
        S('Subtract', E('15 − 5 = **10**'), '“School lunch has **10 more**.”')],
        ('One bar is 9, the other bar is 6. How many more is 9?', '3', '15'), use='2 towers of cubes')])]

# ---------------------------------------------------------------- pie charts
PT = lambda: FC((3, 5, '3/5'))
D['g5-read-and-interpret-pie-charts'] = [Q('1 TV is 3/5 of 100 = 60', '3/5; 60', [
    W('1/3', 'Counted the colors', 'Saw 3 colors and wrote 1/3. But the colors are not equal in size.', 'Count the equal parts: 5, not 3.', [
        S('Look at the colors', PB(5, 3, ['1 TV', '1 TV', '1 TV', '2 TVs', '0 TVs'], '100', at=()), '“Is each color the same size? No. 1 TV is bigger.”'),
        S('Count the equal parts', PT(), '“Count the parts, not the colors: **5** equal parts. 1 TV is 3 of them.”'),
        S('Find 3 parts', PB(5, 3, '20', '100', at=()), '“1 TV is **3/5**. 3 × 20 = **60 children**.”')],
        ('4 equal parts: 2 red, 1 blue, 1 green. What fraction is red?', '2/4', '1/3'), use='a paper circle'),
    W('20', 'Counted only 1 part', 'Did **100 ÷ 5 = 20** and stopped. That is only 1 of the 3 parts.', '1 TV has 3 parts: 3 × 20.', [
        S('Count the parts', PT(), '“How many parts are 1 TV? **3**”'),
        S('Find 1 part', PB(5, 3, '20', '100', at=()), '“5 equal parts share 100. Each part is 20 children.”'),
        S('Take the 3 parts', E('3 × 20 = **60**'), '“3/5 of 100 is **60 children**.”')],
        ('80 children. 3 of 4 equal parts chose cats. How many children?', '60', '20'), use='a paper circle'),
    W('3', 'Counted parts, not children', 'Counted the 3 parts. Each part stands for many children.', 'Find how many children 1 part is.', [
        S('Count the parts', PT(), '“3 **parts**. But the circle is 100 children.”'),
        S('Put children in each part', PB(5, 3, '20', '100', at=()), '“100 ÷ 5 = 20. Each part is **20 children**.”'),
        S('Add the parts', E('20 + 20 + 20 = **60**'), '“**60 children** have 1 TV.”')],
        ('80 children. 3 of 4 equal parts chose cats. How many children?', '60', '3'), use='a paper circle')])]

D['g5-pie-charts-with-percentages'] = [Q('30% of 250 children = 75', '75', [
    W('30', 'Read the percent as children', 'Wrote the 30 from 30%. That is the answer only when there are 100 children.', 'Find 30% of 250.', [
        S('Show 30%', PB(10, 3, '', '250'), '“Chess is 30% of the circle. The whole circle is **250** children.”'),
        S('Share 250 children', PB(10, 3, '25', '250'), '“10 equal parts of 10%. 250 ÷ 10 = **25** in each part.”'),
        S('Take 3 parts', E('3 × 25 = **75**'), '“30% of 250 is **75 children**.”')],
        ('A pie chart shows 300 children. Tea is 20%. How many?', '60', '20'), use=STRIP),
    W('25', 'Stopped at 10%', 'Did **250 ÷ 10 = 25** and stopped. That is 10%. Chess is 30%.', '30% is 3 times 10%.', [
        S('Find 10%', PB(10, 1, '25', '250'), '“1 part is 10%. It is 25 children.”'),
        S('Color 30%', PB(10, 3, '25', '250'), '“30% is **3** parts of 10%.”'),
        S('Add the 3 parts', E('25 + 25 + 25 = **75**'), '“Chess is **75 children**.”')],
        ('A pie chart shows 200 children. Tea is 30%. How many?', '60', '20'), use=STRIP)], short='30% of 250 children'),
    Q('10% is worth 14, so the total is 140', '140', [
    W('1.4', 'Found 10% of 14', 'Did **14 ÷ 10 = 1.4**. But 14 is already the 10% part.', '14 is 1 part. The total is 10 parts.', [
        S('Show the part', FC((1, 10, '10% is 14')), '“14 is one **part**. The total must be bigger.”'),
        S('Fill all 10 parts', PB(10, 1, '14', '?'), '“10 parts of 10% make 100%. Each one is 14.”'),
        S('Multiply by 10', E('10 × 14 = **140**'), '“The total is **140**.”')],
        ('A 10% part is worth 7. Find the total.', '70', '0.7'), use=STRIP)], short='10% is worth 14')]

T1 = lambda: TB(['children', 'degrees'], ['24', '360°'], ['1', '15°'], h=1, z=28, hi=[(2, None)])
D['g5-draw-pie-charts'] = [Q('Red 120°, blue 150°, green 90°, drawn', '120°, 150°, 90°', [
    W('80°, 100°, 60°', 'Used 10° for 1 child', 'Did 8 × 10, 10 × 10 and 6 × 10. 10° is right for 36 children. Here there are 24.', '360 ÷ 24 = 15. 1 child is 15°.', [
        S('Add the degrees', TB(['24 × 10°', '240°', 'not full'], ['24 × 15°', '360°', 'full'], z=26, hi=[(0, None)]), '“80 + 100 + 60 = 240. Does it fill a circle of 360°?” (No)'),
        S('Find 1 child', T1(), '“360 ÷ 24 = 15. Each child gets **15°**.”'),
        S('Multiply and draw', PIED, '“Red 8 × 15 = **120**. Blue 10 × 15 = **150**. Green 6 × 15 = **90**.”')],
        ('18 children chose a pet. 5 chose a cat. How many degrees for cats?', '100°', '50°'), use='a paper circle'),
    W('8°, 10°, 6°', 'Copied the children', 'Wrote the number of children as degrees. **8 + 10 + 6 = 24**, but a circle has 360°.', '1 child is 15°, not 1°.', [
        S('Add the degrees', AN((24, '24°'), (90, '90°')), '“8° + 10° + 6° is only 24°. Does it fill a circle of 360°?” (No)'),
        S('Find 1 child', T1(), '“360 ÷ 24 = 15. Each child gets **15°**.”'),
        S('Multiply and draw', PIED, '“Red 8 × 15 = **120**. Blue 10 × 15 = **150**. Green 6 × 15 = **90**.”')],
        ('12 children chose a pet. 5 chose a cat. How many degrees for cats?', '150°', '5°'), use='a paper circle'),
    W('Drew blue over red', 'Measured from the same line', 'Measured 120° and 150° from the same line. So blue covers red.', 'Start blue where red ends.', [
        S('Draw red', AP(120, 240, w=['red', '']), '“Red is 120° from the first line.”'),
        S('Turn the protractor', AP(120, 150, 90, w=['red', 'blue', '?']), '“Put 0 on the **new** line. Now measure 150° for blue.”'),
        S('Check what is left', AP(120, 150, 90, w=['red', 'blue', 'green']), '“120 + 150 + 90 = 360. The part left is green, **90°**.”')],
        ('Draw 100°, then 80°. Where does the 80° start?', 'At the end of 100°', 'At the first line'), use='a protractor')])]

# ---------------------------------------------------------------- angles
D['g5-measure-and-classify-angles'] = [Q('The angle is 75°. It is acute', '75°; acute', [
    W('105°', 'Read the wrong scale', 'Started at 180, not at 0. The protractor shows **75** and **105** at the same place.', 'Start at the 0 on the arm.', [
        S('Compare with 90°', AN((75, '?'), (90, '90°')), '“Is it smaller than a right angle? Yes. So it is less than 90°.”'),
        S('Start at 0', AN((75, '?'), pro=1), '“Put a finger on the **0** on the arm. Count up: 10, 20, 30 ... 70, 75.”'),
        S('Read the angle', AN((75, '75°'), pro=1), '“**75°**. It is less than 90°, so it is **acute**.”')],
        ('An acute angle shows 40 and 140. Which one is it?', '40°', '140°'), use='a protractor'),
    W('obtuse', 'Mixed up 2 words', 'Mixed up **acute** and **obtuse**. Obtuse is more than 90°. 75° is less than 90°.', 'Acute: less than 90°. Obtuse: more than 90°.', [
        S('Show a right angle', AN((90, '90°')), '“Hold up the corner of a paper. This is 90°.”'),
        S('Compare with 90°', AN((50, 'acute'), (130, 'obtuse')), '“Smaller than the corner: **acute**. Wider: **obtuse**.”'),
        S('Look at 75°', AN((75, '75°'), pro=1), '“75 is less than 90. The angle is 75° and **acute**.”')],
        ('An angle measures 130°. What type is it?', 'obtuse', 'acute'), use='the corner of a paper'),
    W('85°', 'Counted back from 80', 'Knew that the arm is 5 from 80, but read the marks the wrong way. The numbers go up: 70, **75**, 80.', 'Halfway from 70 to 80 is 75.', [
        S('Find the 2 tens', AN((75, '?'), pro=1), '“The arm is between which 2 tens? **70 and 80**”'),
        S('Look between 70 and 80', NL(60, 90, 5, t=[(60, '60'), (70, '70'), (80, '80'), (90, '90')], m=[(75, '?', 'r')]), '“Halfway between 70 and 80 is **75**.”'),
        S('Name the type', AN((75, '75°')), '“75° is less than 90°. It is **75°, acute**.”')],
        ('An arm is halfway between 40 and 50. How many degrees?', '45°', '55°'), use='a protractor')])]

D['g5-calculate-angles'] = [Q('a = 180° − 58° = 122° and b = 360° − 245° = 115°', 'a = 122°; b = 115°', [
    W('a = 32°', 'Used 90°', 'Took from a right angle: **90 − 58 = 32**. Here the 2 angles are on a straight line, 180°.', 'A straight line is 180°, not 90°.', [
        S('Look at angle a', LIN(58, '58°', 'a'), '“Is a smaller or greater than a right angle?” (Greater) “So it is not 32°.”'),
        S('Count the right angles', AP(90, 90, w=['90°', '90°']), '“A straight line is **2** right angles. 90 + 90 = 180”'),
        S('Take from 180', AP(58, 122, w=['58°', '122°']), '“180 − 58 = 122. **a = 122°**, and b = 115°.”')],
        ('Two angles make a straight line. One is 47°. Find the other.', '133°', '43°'), use='the corner of a sheet of paper'),
    W('b = 245°', 'Stopped at the sum', 'Added the angles we know, **140 + 105 = 245**, and stopped. b is the part that is left.', 'Now do 360 − 245.', [
        S('Look at the 3 angles', AP(140, 105, 115, w=['140°', '105°', 'b']), '“We know 140° and 105°. We want **b**.”'),
        S('Join the 2 we know', AP(245, 115, w=['245°', '?']), '“245° is done. The full turn is **360°**. What is left?”'),
        S('Take from 360', AP(140, 105, 115, w=['140°', '105°', '115°']), '“360 − 245 = 115. **b = 115°**, and a = 122°.”')],
        ('3 angles go around a point: 150°, 100° and c. Find c.', '110°', '250°'), use='a paper circle'),
    W('b = 220°', 'Took away only 1 angle', 'Did **360 − 140 = 220** and forgot the 105° angle.', 'Take away 140 and 105.', [
        S('Touch each angle', AP(140, 105, 115, w=['140°', '105°', 'b']), '“3 angles go around the point. We know **2** of them.”'),
        S('Add the 2 we know', E('140 + 105 = **245**'), '“Add both angles first.”'),
        S('Take from 360', AP(140, 105, 115, w=['140°', '105°', '115°']), '“360 − 245 = 115. **b = 115°**, and a = 122°.”')],
        ('3 angles go around a point: 150°, 100° and c. Find c.', '110°', '210°'), show=2, use='a paper circle')])]

X = lambda *w: AP(132, 48, 132, 48, w=list(w))
D['g5-vertically-opposite-angles'] = [Q('y = 132° because vertical angles are equal', '132°; vertical angles', [
    W('48°', 'Thinks y is next to 132°', 'Did **180 − 132 = 48**. But y is **across** the point from 132°, so they are equal.', 'Across the point: equal.', [
        S('Find the angle across', X('132°', '', 'y', ''), '“y is across the point from 132°. They touch only at the point.”'),
        S('Open the strips', X('132°', '48°', '132°', '48°'), '“Open 2 crossed strips. The 2 vertical angles open the **same**.”'),
        S('Write y', X('132°', '', '132°', ''), '“**y = 132°.** The reason: vertical angles are equal.”')],
        ('2 lines cross. One angle is 110°. Find the one across from it.', '110°', '70°'), use='2 crossed strips'),
    W('Circled straight line', 'Mixed up the 2 reasons', 'Used the reason for angles that are next to each other. 132° and y are not next to each other.', 'Across: vertical. Next to: straight line.', [
        S('Look at a straight line', AP(132, 48, w=['132°', '48°']), '“These 2 are side by side. Together they make a **straight line**, 180°.”'),
        S('Look at y', X('132°', '', 'y', ''), '“Is y side by side with 132°?” (No) “It is across the point.”'),
        S('Say the reason', X('132°', '', '132°', ''), '“Across the point: **vertical angles**. They are equal, so y = 132°.”')],
        ('2 lines cross. 2 angles face each other. Name them.', 'vertical angles', 'straight line'), use='2 crossed strips'),
    W('228°', 'Used 360°', 'Did **360 − 132 = 228**. All 4 angles make 360°, not only these 2.', 'y opens the same as 132°.', [
        S('Count the angles', X('132°', '', 'y', ''), '“How many angles go around the point? **4**, not 2.”'),
        S('Open the strips', X('132°', '48°', '132°', '48°'), '“132 + 48 + 132 + 48 = 360. All 4 make a full turn.”'),
        S('Write y', X('132°', '', '132°', ''), '“y is across from 132°. Vertical angles are equal: **y = 132°**.”')],
        ('2 lines cross. One angle is 110°. Find the one across from it.', '110°', '250°'), use='2 crossed strips')])]

T_ = g5_3.D['g5-angles-in-a-triangle'][0]
D['g5-angles-in-a-triangle'] = [Q('x = 85° because the 3 angles add to 180°', '85°; 180°', T_['wrong'][:2] + [
    W('add to 360°', 'Used the full turn', 'Wrote 360° for the reason. 360° is a full turn around a point. A triangle is **180°**.', 'The 3 corners make a straight line.', [
        S('Tear off the corners', TRI(58, 37, '58°', '37°', 'x'), '“Tear the 3 corners off a paper triangle.”'),
        S('Put them together', AP(58, 37, 85, w=['58°', '37°', 'x']), '“They make a straight line. That is half a turn: **180°**.”'),
        S('Write x and the reason', TRI(58, 37, '58°', '37°', '85°'), '“**x = 85°** because angles in a triangle add to **180°**.”')],
        ('A triangle has 3 angles. What do they add to?', '180°', '360°'), use='a paper triangle')])]

TT = lambda b='b', c='c': TRI(55, 65, '55°', b, c)
D['g5-angles-in-a-triangle-missing-angles'] = [Q('b = 180° − 115° = 65°, then c = 60°', 'b = 65°; c = 60°; triangle', [
    W('b = 115°', 'Copied the angle', 'Thought that b and 115° are the same. They are side by side on a straight line.', 'They add to 180°. They are not the same.', [
        S('Look at the 2 angles', LIN(65, 'b', '115°'), '“Which angle is greater? 115°. So b is **smaller**.”'),
        S('Fill the straight line', AP(115, 65, w=['115°', 'b']), '“Both angles together make a straight line: **180°**.”'),
        S('Find b, then c', TT('65°', '60°'), '“180 − 115 = 65. **b = 65°**. Then 180 − 120 = 60. **c = 60°**”')],
        ('Two angles make a straight line. One is 105°. Find the other.', '75°', '105°'), use='a folded strip of paper'),
    W('c = 125°', 'Took away only 1 angle', 'Did **180 − 55 = 125** and forgot b. The triangle has 3 angles.', 'Take away 55 and b.', [
        S('Write b in the triangle', TT('65°'), '“First we find b: 65°. Write it in the triangle.”'),
        S('Put the 3 corners together', AP(55, 65, 60, w=['55°', '65°', 'c']), '“55 + 65 = 120. How much is left of 180°?”'),
        S('Find c', TT('65°', '60°'), '“180 − 120 = 60. b = 65° and **c = 60°**.”')],
        ('Two angles of a triangle are 50° and 70°. Find the third angle.', '60°', '130°'), use='a paper triangle'),
    W('c: straight line', 'Circled the reason for b', 'Found the angles, but **straight line** is the reason for b, not for c.', 'Look at what c is inside.', [
        S('Look at b', LIN(65, 'b', '115°'), '“b and 115° make a straight **line**.”'),
        S('Look at c', TT('65°'), '“55°, 65° and c are the 3 angles of the **triangle**.”'),
        S('Circle the reason for c', TT('65°', '60°'), '“c = 60° because angles in a **triangle** add to 180°.”')],
        ('2 angles fill a straight edge. Which reason: line or triangle?', 'line', 'triangle'), use='a ruler')])]

D['g5-angles-in-polygons'] = [Q('11 sides: 9 × 180° = 1,620°', '9; 1,620', [
    W('1,980°', 'Used 11 triangles', 'Used 1 triangle for each side: **11 × 180 = 1,980**. From one corner we get only 9 triangles.', '11 sides, 9 triangles: 11 − 2 = 9.', [
        S('Pick 1 corner', FAN(5), '“Try 5 sides. Draw lines from **one** corner. How many triangles? **3**”'),
        S('Look at the pattern', TB(['sides', '5', '6', '8', '11'], ['triangles', '3', '4', '6', '9'], z=27, hi=[(None, 4)]), '“The number of triangles is always **2 less** than the sides.”'),
        S('Multiply', E('11 − 2 = 9', '9 × 180 = **1,620**'), '“9 triangles, each 180°. The sum is **1,620°**.”')],
        ('Find the sum of the angles in a hexagon (6 sides).', '720°', '1,080°'), use='a ruler'),
    W('360°', 'Thought every shape is 360°', 'Used the sum for 4-sided shapes. A shape with more sides has a greater sum.', 'Count the triangles. Each one is 180°.', [
        S('Start with 4 sides', FAN(4), '“4 sides make 2 triangles. 2 × 180 = 360. So 360° is for **4** sides.”'),
        S('Add 1 side', FAN(5), '“5 sides make 3 triangles. 1 more side is 1 more triangle.”'),
        S('Go to 11 sides', E('11 − 2 = 9', '9 × 180 = **1,620**'), '“11 sides make 9 triangles. The sum is **1,620°**.”')],
        ('Find the sum of the angles in a pentagon (5 sides).', '540°', '360°'), use='a ruler')], short='The sum'),
    g5_3.D['g5-angles-in-polygons'][1]]
