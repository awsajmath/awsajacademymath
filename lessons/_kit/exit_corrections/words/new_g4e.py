"""Grade 4, batch g4e of goal_match: the wrong answers of the changed exit tickets."""
from kit import *
import g4_2, g4_3, g4_4
from g4_2 import s, fig, same_sides, regs
from g4_3 import bus, tl

D = {}
PAPER = 'a paper corner'


def ren(w, name): return {**w, 'w': name}


# ---------------------------------------------------------------- perimeter of rectilinear shapes
RL = [(0, 0), (3, 0), (3, 3), (11, 3), (11, 5), (0, 5)]
def el(*w): return fig(RL, words={i: x for i, x in enumerate(w) if x}, k=23, ins=(1,))
LFOUND = el('3 cm', '3 cm', '8 cm', '2 cm', '11 cm', '5 cm')
D['g4-perimeter-of-rectilinear-shapes'] = [Q('a = 11 − 3 = 8 cm, perimeter = 32 cm', 'a = 8 cm, 32 cm', [
    W('Perimeter = 24', 'Left out side a', 'Added only the 5 numbers on the shape: **3 + 3 + 2 + 11 + 5 = 24**. Side a is a side too.', '6 sides, so add 6 numbers.', [
        S('Number the sides', el('1', '2', '3', '4', '5', '6'), '“Count the sides: 1, 2, 3, 4, 5, **6**. How many numbers did I add?” (5)'),
        S('Write 8 on side a', LFOUND, '“a = 11 − 3 = **8**. Now every side has a number.”'),
        S('Add 6 numbers', E('3 + 3 + 8', '+ 2 + 11 + 5', '= **32**'), '“6 sides, 6 numbers. a is 8 cm. The perimeter is **32 cm**.”')],
        ('L shape, sides in order: 6, 2, a, 3, 2, 5 cm. Perimeter?', '22 cm', '18 cm (no a)'), use='a colored pencil'),
    W('a = 14', 'Added to find a', 'Did **11 + 3 = 14**. But 11 cm is the long side. a is only a part of it.', 'The long side is the whole. Subtract.', [
        S('Find the long side', el('3 cm', '', 'a', '', '11 cm', ''), '“Is a longer or shorter than 11 cm?” (Shorter)'),
        S('Show the 2 parts', BM([(11, '11 cm', 'b')], [(3, '3 cm', 'y'), (8, 'a', 'w')]), '“3 cm and a together are as long as 11 cm.”'),
        S('Subtract, then add the sides', LFOUND, '“11 − 3 = 8, so a is **8 cm**. The perimeter is **32 cm**.”')],
        ('The long side is 9 cm. The 2 short sides are 4 cm and b. Find b.', '5 cm', '13 cm'), use='11 cubes'),
    W('Perimeter = 31', 'Found the area', 'Counted the squares inside: **3 × 3 = 9** and **11 × 2 = 22**, 31 in all. Perimeter is the way **around**.', 'Perimeter is around the outside.', [
        S('Trace the edge', el(), '“Move your finger **around** the shape. This is the perimeter.”'),
        S('Write the lengths', LFOUND, '“How long is each side? We add. We do not multiply.”'),
        S('Add as you go around', TB(['3', '+ 3', '+ 8', '+ 2', '+ 11', '+ 5'], ['3', '6', '14', '16', '27', '32'], hi=[(1, None)]), '“3, 6, 14, 16, 27, **32**. The perimeter is **32 cm**.”')],
        ('L shape, sides in order: 6, 2, 4, 3, 2, 5 cm. Perimeter?', '22 cm', '18'), use='a colored pencil')])]

# ---------------------------------------------------------------- perimeter of polygons
_p = g4_4.D['g4-perimeter-of-polygons'][0]['wrong']
TR = [(0, 0), (56, 0), (98, 56), (0, 56)]
D['g4-perimeter-of-polygons'] = [Q('A: 4 + 5 + 7 + 4 = 20 cm. B: 5 × 5 = 25 cm', 'A = 20 cm, B = 25 cm', [
    ren(_p[0], 'B = 10'),
    W('A = 28', 'Multiplied an irregular shape', 'Did **7 × 4 = 28**, one side times 4. That works only when all the sides are equal.', 'Sides not equal: add every side.', [
        S('Look at the sides of A', MS(TR, ['4 cm', '5 cm', '7 cm', '4 cm']), '“Are all the sides equal?” (No) “Then I cannot multiply.”'),
        S('Check off each side', MS(TR, ['4 ✓', '5 ✓', '7 ✓', '4 ✓']), '“I say each length one time: 4, 5, 7, 4.”'),
        S('Add every side', BM([(4, '4'), (5, '5', 'y'), (7, '7'), (4, '4', 'y')], top='20 cm'), '“4 + 5 = 9. 9 + 7 = 16. 16 + 4 = 20. A is **20 cm**.”')],
        ('A shape has sides of 3, 6, 5 and 4 cm. Find the perimeter.', '18 cm', '24 cm'), use='string and a ruler'),
    ren(_p[1], 'B = 20')])]

# ---------------------------------------------------------------- area of compound shapes
R1, R2 = [(0, 0), (100, 0), (100, 50), (0, 50)], [(0, 0), (60, 0), (60, 20), (100, 20), (100, 50), (0, 50)]
D['g4-area-of-compound-shapes'] = [g4_3.D['g4-area-of-compound-shapes'][0], Q('10 × 5 − 4 × 2 = 50 − 8 = 42 m²', '42 m²', [
    W('58', 'Added the cut-out', 'Found **50** and **8**, then added: 50 + 8 = 58. But the corner is gone.', 'Cut out means take away: 50 − 8.', [
        S('Draw the whole rectangle', MS(R1, ['10 m', '5 m', '', ''], in_='50 m²'), '“10 × 5 = 50. The whole rectangle is 50 m².”'),
        S('Cut out the corner', SQ('bbbbbbrrrr', 'bbbbbbrrrr', 'bbbbbbbbbb', 'bbbbbbbbbb', 'bbbbbbbbbb'), '“4 × 2 = 8 red squares. This piece is **gone**. Is the area bigger or smaller?” (Smaller)'),
        S('Take it away', MS(R2, ['', '', '', '', '10 m', '5 m'], in_=[(35, 28, '42 m²')]), '“50 − 8 = 42. The area is **42 m²**.”')],
        ('A 7 m by 5 m rectangle has a 2 m by 3 m corner cut out. Area?', '29 m²', '41 m²'), use='paper and scissors')], short='The cut corner')]

# ---------------------------------------------------------------- line graphs
_l = g4_4.D['g4-read-and-interpret-line-graphs'][0]['wrong']
HR = lambda *d, **o: BG(*d, g='line', step=20, max=120, **o)
D['g4-read-and-interpret-line-graphs'] = [Q('The heart rate falls: 100 − 95 = 5', '5', [
    W('10', 'Read 95 as 90', 'Read the point at minute 9 as 90: **100 − 90 = 10**. The point is one small line higher, at 95.', 'Each small line on this scale is 5.', [
        S('Count the small lines', NL(80, 100, 5, t=[(80, '80'), (100, '100')]), '“80 to 100 is 20, in 4 equal spaces. Each space is **5**.”'),
        S('Read minute 9', NL(80, 100, 5, m=[(95, 'minute 9', 'r')]), '“80, 85, 90, **95**. The point is 1 space below 100.”'),
        S('Subtract', L(95, (100, 95, '− 5')), '“100 − 95 = 5. It falls by **5**.”')],
        ('A scale goes 40, 45, 50, 55, 60. What is 1 space below 60?', '55', '50'), use='the graph and a ruler'),
    _l[0]], short='How much does it fall?'),
    Q('No point at 4 and a half: only an estimate', 'No', [
    W('Yes', 'Read the line as exact', 'Read a number from the line between 4 and 5. But nobody **measured** at 4 and a half minutes.', 'Only the points were measured.', [
        S('Point to the points', HR(('2', 75), ('3', 85), ('4', 100), ('5', 110)), '“Each point is a reading. Someone measured here.”'),
        S('Look between 4 and 5', NL(4, 5, .5, t=[(4, '4'), (4.5, '?'), (5, '5')], m=[(4, 'point', 'b'), (5, 'point', 'b')]), '“Is there a point at 4 and a half?” (No)'),
        S('Estimate', TB(['minute 4', 'between', 'minute 5'], ['100', 'about 105', '110'], h=1, z=26), '“The line only helps us **estimate**: about 105. So the answer is **No**.”')],
        ('Points at week 2 and week 3. Can you read the exact height at 2 and a half?', 'No, only an estimate', 'Yes'), show=0, use='the graph on the slide')], short='Exact at 4 and a half minutes?')]

# ---------------------------------------------------------------- schedules
D['g4-read-and-interpret-timetables'] = [Q('14:30 to 15:20 is 50 minutes', '15:20, 50 minutes', [
    W('90 minutes', 'Subtracted like whole numbers', 'Did 1520 − 1430 = 90. But an hour has **60** minutes, not 100.', 'Jump to the o’clock first.', [
        S('Look at 1 hour', CK((14, 30, '14:30'), (15, 0, '15:00')), '“14:30 to 15:00 is half an hour: **30** minutes.”'),
        S('Jump to the o’clock, then on', tl(['14:30', '15:00', '15:20'], ['30 min', '20 min'], [3, 2]), '“First jump to 15:00. Then jump to 15:20.”'),
        S('Add the 2 jumps', BM([(30, '30', 'b'), (20, '20', 'y')], top='50 minutes'), '“30 + 20 = 50. It arrives at **15:20**. The trip takes **50 minutes**.”')],
        ('A bus leaves at 10:50. It arrives at 11:10. How long is the trip?', '20 minutes', '60 minutes'), use='a paper clock'),
    W('14:20', 'Read the wrong column', 'Found the Health center row, but read the **13:30** bus. Each column is one bus.', 'One column is one bus. Stay in the 14:30 column.', [
        S('Find the 14:30 bus', bus([(0, 3)]), '“The bus leaves at 14:30. Put your finger on **14:30**.”'),
        S('Color its column', bus([(None, 3)]), '“This column is one bus. My finger stays in this column.”'),
        S('Go down to Health center', bus([(3, 0), (3, 3)]), '“14:30, 14:37, 15:03, **15:20**. It arrives at 15:20.”')],
        ('Same table. The 13:30 bus leaves. When is it at the Pool?', '14:03', '13:03'), use='the schedule and a ruler'),
    W('30 minutes', 'Stopped at the o’clock', 'Counted from 14:30 to 15:00 and stopped. The bus arrives at 15:20.', 'After the o’clock, count on.', [
        S('Show leaves and arrives', tl(['14:30', '15:20'], ['the trip'], end='15:20'), '“It leaves at 14:30. It **arrives** at 15:20.”'),
        S('Make 2 jumps', tl(['14:30', '15:00', '15:20'], ['30 min', '?'], [3, 2]), '“30 minutes to 15:00. Is the bus there?” (No)'),
        S('Count on 20 more', tl(['14:30', '15:00', '15:20'], ['30 min', '20 min'], [3, 2], end='15:20'), '“20 more minutes. 30 + 20 = **50 minutes**.”')],
        ('A bus leaves at 09:40. It arrives at 10:15. How long is the trip?', '35 minutes', '20 minutes'), use='a paper clock')])]

# ---------------------------------------------------------------- classify angles
D['g4-classify-angles'] = [Q('A is obtuse. B is reflex', 'A obtuse, B reflex', [
    W('B obtuse', 'Looked at the wrong side', 'Named the space with no red mark. The red mark goes the long way around.', 'Follow the red mark.', [
        s('Follow the red mark', AN((220, 'angle B')), 'Move your finger along the mark. **This** is the angle.'),
        s('Compare with a straight line', AN((180, '180°'), (220, 'more')), 'A straight line is 180°. The mark goes **past** it.'),
        s('Write the name', TB(['90° to 180°', 'more than 180°'], ['obtuse', 'reflex'], h=1, z=26, hi=[(1, 1)]), 'More than 180° is reflex. B is **reflex**.')],
        ('An angle is 230°. What is its name?', 'reflex', 'obtuse'), use='a paper corner and a pencil'),
    W('A acute', 'Mixed up acute and obtuse', 'Wrote the name for a small angle. A is wider than a square corner.', 'Acute is small. Obtuse is wide.', [
        s('Put a paper corner on A', AN((90, '90°'), (115, 'angle A')), 'Is A smaller or bigger than the corner? **Bigger**.'),
        s('Look at the 2 names', AN((40, 'acute'), (115, 'obtuse')), 'Acute is less than 90°. **Obtuse** is more than 90°.'),
        s('Write the name', TB(['less than 90°', '90° to 180°'], ['acute', 'obtuse'], h=1, z=26, hi=[(1, 1)]), 'A is between 90° and 180°. A is **obtuse**.')],
        ('An angle is 130°. What is its name?', 'obtuse', 'acute'), use=PAPER),
    W('A reflex', 'Thinks every big angle is reflex', 'Saw that A is bigger than 90° and wrote reflex. But A is less than a straight line.', 'Reflex is more than a straight line.', [
        s('Look at a straight line', AN((180, '180°')), 'A straight line is 180°. Reflex opens **more** than this.'),
        s('Put A next to it', AN((115, 'angle A'), (180, '180°')), 'Does A open more than the straight line?|No'),
        s('Write the name', TB(['90° to 180°', 'more than 180°'], ['obtuse', 'reflex'], h=1, z=26, hi=[(1, 0)]), 'A is more than 90° and less than 180°. A is **obtuse**.')],
        ('An angle is 150°. What is its name?', 'obtuse', 'reflex'), use='a pencil')])]

# ---------------------------------------------------------------- estimate angles
D['g4-estimate-angles'] = [Q('The angle is about 60° (50 to 70)', 'about 60°', [
    W('120', 'Did not compare with 90°', 'Wrote a number that is more than 90. But the angle is smaller than a square corner.', 'Compare with a square corner first.', [
        s('Lay a paper corner on it', AN((90, '90°'), (60, 'our angle')), 'Is our angle bigger or smaller? **Smaller**.'),
        s('Look at 120°', AN((120, '120°'), (60, 'our angle')), '120° is wide. Our angle is not wide.'),
        s('Estimate', NL(0, 180, 45, t=[(0, '0'), (45, '45'), (90, '90'), (180, '180')], m=[(60, 'here', 'r')]), 'Less than 90, a bit more than 45: about **60°**.')],
        ('Open 2 pencils less than a square corner. 70° or 110°?', '70°', '110°'), use=PAPER),
    W('90', 'Gave the angle we know best', 'Wrote 90 for a square corner. But the corner is too wide for this angle.', 'Lay a paper corner on the angle.', [
        s('Lay a paper corner on it', AP(60, 30, w=['ours', '']), 'The corner is wider. There is a **part left** over.'),
        s('Fold the corner in half', AN((45, '45°'), (60, 'our angle')), 'Half a corner is 45°. Our angle is a bit **more**.'),
        s('Estimate', AN((60, 'about 60°')), 'It is between 45 and 90. It is about **60°**.')],
        ('An angle is a bit more than half a square corner. 50° or 90°?', '50°', '90°'), use='a paper corner to fold'),
    W('30', 'Guessed too small', 'Saw that it is less than 90°, but did not compare with half a corner, 45°.', 'Compare with half a corner: 45°.', [
        s('Fold a paper corner in half', AP(45, 45, w=['45°', '45°']), '90 ÷ 2 = 45. Half a corner is **45°**.'),
        s('Lay the half on the angle', AN((45, '45°'), (60, 'our angle')), 'Our angle is **wider** than 45°. So 30 is too small.'),
        s('Estimate', NL(0, 90, 15, t=[(0, '0'), (45, '45'), (60, '60'), (90, '90')], m=[(60, 'here', 'r')]), 'A bit more than 45: about **60°**.')],
        ('An angle is wider than half a square corner. 25° or 65°?', '65°', '25°'), use='a paper corner to fold')])]

# ---------------------------------------------------------------- lengths and angles in shapes
L2 = [(0, 0), (4, 0), (4, 2), (11, 2), (11, 8), (0, 8)]
AW = {0: '4 cm', 1: '2 cm', 2: 'a', 3: 'b', 4: '11 cm', 5: '8 cm'}
def lx(words, red=()): return fig(L2, words=words, red=red, k=18, ins=(1,))
D['g4-lengths-and-angles-in-shapes'] = [g4_2.D['g4-lengths-and-angles-in-shapes'][0], Q('a = 11 − 4 = 7 cm and b = 8 − 2 = 6 cm', '7 and 6', [
    W('a = 15', 'Added the lengths', 'Added 11 + 4 = 15. But 11 cm is the whole length. Side a is only a part of it.', 'The long side is the whole. Subtract.', [
        s('Find the whole length', lx(AW, red=(4,)), 'The bottom goes all the way across: **11 cm**.'),
        s('Find its 2 parts', BM([(11, '11 cm', 'b')], [(4, '4 cm', 'y'), (7, 'a', 'w')]), '4 cm and a together are as long as 11 cm.'),
        s('Subtract', lx({**AW, 2: '7 cm', 3: '6 cm'}, red=(2,)), '11 − 4 = 7, so a is **7 cm**. 8 − 2 = 6, so b is **6 cm**.')],
        ('An L shape is 10 cm long. One part is 3 cm. The other part?', '7 cm', '13 cm'), use='grid paper'),
    W('a = 11', 'Copied the long side', 'Copied 11 cm, as for a rectangle. But 4 cm and a **together** make 11 cm.', '2 short sides make the long side.', [
        s('Point to the top sides', lx(AW, red=(0, 2)), 'Across the top there are **2** sides: 4 cm and a.'),
        s('Match them to the bottom', BM([(11, '11 cm', 'b')], [(4, '4 cm', 'y'), (7, 'a', 'w')]), 'Both together are 11 cm. Can a be 11 cm?|No'),
        s('Subtract', lx({**AW, 2: '7 cm', 3: '6 cm'}, red=(2,)), '11 − 4 = 7, so a is **7 cm**. 8 − 2 = 6, so b is **6 cm**.')],
        ('An L shape is 9 cm long. One part is 5 cm. The other part?', '4 cm', '9 cm'), use='grid paper')], short='Find a and b')]

# ---------------------------------------------------------------- regular and irregular polygons
HX = [(x * 32, y * 32) for x, y in [(0, 1.414), (1.414, 0), (3.414, 0), (4.828, 1.414), (3.414, 2.828), (1.414, 2.828)]]
D['g4-regular-and-irregular-polygons'] = [g4_2.D['g4-regular-and-irregular-polygons'][0], Q('6 equal sides, angles not equal: irregular', 'irregular', [
    W('regular', 'Looked only at the sides', 'Saw 6 equal sides and stopped. The angles must be equal too.', 'Equal sides are not enough. Check the angles.', [
        s('Check the sides', same_sides(HX), 'All 6 sides are 4 cm. That is the first rule.'),
        s('Check the angles', regs(HX, ['90°', '135°', '135°', '90°', '135°', '135°'], k=1.4), '90° and 135°. Are the angles all equal?|No'),
        s('Write the name', TB(['Sides', 'Angles', 'Name'], ['equal', 'not equal', 'irregular'], h=1, hi=[(1, 1)]), 'One rule is missing. The shape is **irregular**.')],
        ('4 equal sides, but not equal angles. What is it?', 'irregular', 'regular'), use=PAPER)], short='6 equal sides')]
