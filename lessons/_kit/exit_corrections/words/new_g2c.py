"""Grade 2 multiply, divide, length, fractions and scales: the wrong answers of the exits that goal_match changed (batch g2c)."""
from kit import *
import g2_1, g2_2, g2_3
from g2_2 import circle_cut, cut, C4

D = {}

_ways = '3 shirts, 2 shorts. How many ways?'
D['g2-link-multiplication-and-division'] = [Q('2 × 70 = 140 and 14 ÷ 2 = 7', '140 and 7', [
    W('14 and 7', 'Forgot that 70 is 7 tens', 'Used 7, not 70: **2 × 7 = 14**. But 70 is 7 **tens**, so the answer is 14 tens.', '70 is 7 tens. The answer is in tens too.', [
        S('Show 7 tens', B((0, 7, 0)), '“70 is **7 tens**.”'), S('Make 2 groups', MM((B((0, 7, 0)), '70'), (B((0, 7, 0)), '70')), '“2 groups of 7 tens is **14 tens**.”'),
        S('Write both facts', E('2 × 70 = **140**', '14 ÷ 2 = **7**'), '“14 tens is 140. The answers are **140 and 7**.”')],
        ('Use 2 × 6 = 12. Find 2 × 60.', '120', '12'), use=BLOCKS),
    W('140 and 70', 'Made both answers tens', 'Wrote 70 for 14 ÷ 2. But 14 is 14 **ones**, not 14 tens.', '14 ones shared by 2 is 7 ones.', [
        S('Show the fact', A(2, 7, lb=1), '“2 rows of 7. **14** counters.”'), S('Share 14 into 2', G(7, 7, w='7'), '“We share ones. Each group has **7** ones.”'),
        S('Write both facts', E('2 × 70 = **140**', '14 ÷ 2 = **7**'), '“Only the first one has tens. The answers are **140 and 7**.”')],
        ('Use 2 × 6 = 12. Find 12 ÷ 2.', '6', '60'), use='14 counters')], short='Use 2 × 7 = 14'),
    g2_2.D['g2-link-multiplication-and-division'][1]]

D['g2-how-many-ways'] = [Q('2 shirts and 4 shorts: 8 ways', '8 ways', [
    W('6 ways', 'Added', 'Added the shirts and the shorts: **2 + 4 = 6**. That counts the clothes, not the ways.', 'Every shirt goes with 4 shorts: 2 × 4.', [
        S('Start with the white shirt', G(4, w='white'), '“White goes with red, blue, green and gray. **4 ways**.”'), S('Do it for the black shirt', G(4, 4, w=['white', 'black']), '“Black goes with the same 4. **4 more ways**.”'),
        S('Count all the ways', A(2, 4, lb=1), '“2 groups of 4. **2 × 4 = 8** ways.”')], (_ways, '6', '5'), use='paper shirts and shorts'),
    W('4 ways', 'Counted only 1 shirt', 'Counted the ways with one shirt and stopped. The other shirt has 4 ways too.', 'Count the rows for both shirts.', [
        S('Count the white rows', TB(['white', 'red'], ['white', 'blue'], ['white', 'green'], ['white', 'gray'], z=20), '“1, 2, 3, **4** ways with the white shirt.”'),
        S('Count the black rows', TB(['black', 'red'], ['black', 'blue'], ['black', 'green'], ['black', 'gray'], z=20), '“Go on: 5, 6, 7, **8**.”'),
        S('Put them together', G(4, 4, w=['white', 'black']), '“4 ways and 4 ways. There are **8 ways**.”')], (_ways, '6', '2'), use='paper shirts and shorts')], short='Shirts and shorts'),
    g2_3.D['g2-how-many-ways'][1]]

RULER = 'a cm ruler'
_door = 'From 1 m to 2 m: 10 equal gaps. A door is 8 gaps past 1 m. How tall?'
_M = lambda **o: NL(0, 10, 1, t=[(0, '1 m'), (10, '2 m')], **o)
D['g2-measure-in-metres-and-centimetres'] = [Q('A is 4 cm. B is 1 m and 70 cm', '4 cm, 1 m and 70 cm', [
    W('1 m and 7 cm', 'Counted each mark as 1 cm', 'Counted 7 marks after 1 m and wrote 7 cm. On the tall stick each mark is **10 cm**.', 'Each mark is 10 cm. Count in 10s.', [
        S('Count all the gaps', _M(j=[(i, i + 1, str(i + 1)) for i in range(10)]), '“1 m is 100 cm. 10 gaps, so each gap is **10 cm**.”'), S('Count on in 10s', _M(j=[(i, i + 1, str(10 * i + 10)) for i in range(7)]), '“Start at 1 m: 10, 20, 30, 40, 50, 60, **70**.”'),
        S('Write m, then cm', TB(['m', 'cm'], ['1', '70'], h=1, z=34), '“The plant is **1 m and 70 cm** tall. The line is 4 cm.”')], (_door, '1 m and 80 cm', '1 m and 8 cm'), use='a meter stick'),
    W('0 m and 70 cm', 'Forgot the first meter', 'Counted 70 cm well, but started at 1 m. The plant is taller than 1 m.', 'Write the 1 m first. Then the extra cm.', [
        S('Find 1 m', LB(('1 m', 100, 'b', '1 m'), ('Plant', 170, 'g')), '“Is the plant taller than 1 m?” (Yes)'), S('Find the extra part', BM([(100, '1 m', 'b'), (70, '70 cm', 'y')], top='plant'), '“1 whole meter, and **70 cm** more.”'),
        S('Write both parts', TB(['m', 'cm'], ['1', '70'], h=1, z=34), '“The plant is **1 m and 70 cm** tall. The line is 4 cm.”')], (_door, '1 m and 80 cm', '80 cm'), use='a meter stick'),
    W('A is 5 cm', 'Counted numbers, not spaces', 'Counted the numbers 0, 1, 2, 3, 4. That is 5 numbers, but only 4 spaces.', 'Count the spaces from 0 to 4.', [
        S('Trace the line', RL(10, (0, 4)), '“Start at 0. Move along the line. Stop when it stops.”'), S('Count the spaces', NL(0, 10, 1, j=[(i, i + 1, str(i + 1)) for i in range(4)]), '“1, 2, 3, **4**. Each space is 1 cm.”'),
        S('Write the length', LB(('Line A', 4, 'p', '4 cm'), ('Ruler', 10, 'y', '10 cm')), '“Line A is **4 cm**. The plant is 1 m and 70 cm.”')], ('Draw a line from 0 to 7 cm over a 10 cm ruler. How long is it?', '7 cm', '8 cm'), use=RULER)])]

D['g2-metres-centimetres-and-millimetres'] = [Q('The best unit for a bus: m', 'm', [
    W('cm', 'Looked at the small picture', 'Measured the bus in the picture. A real bus is very long, so cm are too small.', 'Think of a real bus, not the picture.', [
        S('Look at 1 cm', RL(5, (0, 1)), '“1 cm is about as wide as a finger. Is a bus that small?” (No)'), S('Take big steps', NL(0, 10, 1, t=[(0, '0'), (10, '10 m')], j=[(0, 1, '1 step')]), '“1 m is 1 big step. A bus is about **10** big steps.”'),
        S('Choose the unit', TB(['crayon', 'cm'], ['bus', 'm'], z=30, hi=[(1, 1)]), '“A bus is very long. The best unit is **m**.”')], ('Best unit for a real classroom: mm, cm or m?', 'm', 'cm'), show=1, use='a meter stick'),
    W('mm', 'Mixed up mm and m', 'Both words start with m. But mm is the **smallest** unit and m is the longest.', 'mm is tiny. m is 1 big step.', [
        S('Look at 1 mm', RL(3, (0, .1), sub=10), '“1 mm is this tiny space. An ant is a few mm.”'), S('Put the units in order', TB(['mm', 'ant'], ['cm', 'crayon'], ['m', 'bus'], z=26, hi=[(2, None)]), '“Tiny, small, long. Which one is for a bus?”'),
        S('Take big steps', NL(0, 10, 1, t=[(0, '0'), (10, '10 m')], j=[(0, 1, '1 step')]), '“A bus is about 10 big steps. The best unit is **m**.”')], ('Which is longer: 1 mm or 1 m?', '1 m', '1 mm'), use='a meter stick')], short='Best unit for a bus'),
    g2_1.D['g2-metres-centimetres-and-millimetres'][1]]

_old = g2_2.D['g2-understand-the-denominators-of-unit-fractions'][0]['wrong']
D['g2-understand-the-denominators-of-unit-fractions'] = [Q('A circle in fourths: denominator 4', '4 parts, denominator 4', [
    W('2', 'Counted the lines', 'Counted the **2** lines. The denominator counts the equal parts, and 2 lines make 4 parts.', 'Count the parts, not the lines.', [
        S('Look at the lines', circle_cut(C4), '“I drew 2 lines. The denominator does not count lines.”'), S('Count the equal parts', FC((4, 4)), '“Touch each part: 1, 2, 3, **4**.”'),
        S('Write the denominator', FC((1, 4, '1/4')), '“4 equal parts. The denominator is **4**.”')],
        ('2 lines side by side cut a bar in equal parts. Denominator?', '3', '2'), use='paper circles to fold'),
    _old[0], _old[2]])]

_o = 'Smallest to greatest: 5/6, 1/6, 4/6'
_c = 'Write < or >: 2/7 and 2/3.'
D['g2-compare-and-order-non-unit-fractions'] = [Q('4/9 < 4/5. The order is 1/8, 3/8, 6/8', '<; 1/8, 3/8, 6/8', [
    W('>', 'Bigger number, bigger part', 'Saw that 9 is more than 5. But **more** parts means each part is **smaller**.', 'Ninths are smaller parts than fifths.', [
        S('Look at 1 part', FR((1, 9, '1/9'), (1, 5, '1/5', 'y')), '“Which part is bigger, a ninth or a fifth?” (a fifth)'), S('Take 4 parts of each', FR((4, 9, '4/9'), (4, 5, '4/5', 'y')), '“4 small parts, 4 big parts. Which is longer? **4/5**.”'),
        S('Write the sign', E('4/9 **<** 4/5'), '“4/9 is **less than** 4/5.”')], (_c, '<', '>'), use='fraction strips'),
    W('=', 'Looked only at the tops', 'Saw 4 and 4 and said equal. But the parts are not the **same size**.', '4 parts each, but not the same size.', [
        S('Read both fractions', E('4/9  and  4/5'), '“4 parts and 4 parts. Now read the bottom numbers.”'), S('See the parts', FR((4, 9, '4/9'), (4, 5, '4/5', 'y')), '“The same length? No. Fifths are bigger.”'),
        S('Write the sign', E('4/9 **<** 4/5'), '“4/9 is **less than** 4/5.”')], (_c, '<', '='), use='fraction strips'),
    W('6/8, 3/8, 1/8', 'Started with the greatest', 'Put the greatest first. The arrow says smallest → greatest.', 'Find the smallest first.', [
        S('Read the arrow', E('((smallest)) → greatest'), '“Which one do I write first? The **smallest**.”'), S('Count the eighths', FR((1, 8, '1/8'), (3, 8, '3/8'), (6, 8, '6/8')), '“All eighths. 1 part is the smallest, then 3, then 6.”'),
        S('Write the order', E('**1/8**, **3/8**, **6/8**'), '“Smallest to greatest: **1/8, 3/8, 6/8**.”')], (_o, '1/6, 4/6, 5/6', '5/6, 4/6, 1/6'), use='fraction strips')])]

_N = lambda **o: NL(0, 120, 30, **{'t': [(0, '0'), (120, '120')], **o})
_J = [(30 * i, 30 * i + 30, str(i + 1)) for i in range(4)]
D['g2-use-scales'] = [Q('0 to 120 in 4 gaps: 30 each, arrow at 90', '30 and 90', [
    W('40 and 120', 'Counted the marks inside', 'Counted the 3 marks between 0 and 120: **120 ÷ 3 = 40**. But 3 marks make 4 gaps.', 'Count the gaps, not the marks.', [
        S('Count the jumps', _N(j=_J), '“Jump from 0 to 120. **4** jumps.”'), S('Share 120 by 4', BM([(30, '30', 'b')] * 4, top='120'), '“**120 ÷ 4 = 30**. Each gap is 30.”'),
        S('Count on to the arrow', NL(0, 120, 30, m=[(90, 'arrow', 'r')]), '“30, 60, **90**. Each interval is **30**. The arrow is at **90**.”')],
        ('Draw a line 0 to 60 with 2 marks inside. What is each gap?', '20', '30'), show=0, use='a number line'),
    W('30 and 3', 'Counted the gaps only', 'Found 30, then counted **3** gaps to the arrow and stopped. Each gap is worth 30.', 'Count on in 30s, not in 1s.', [
        S('Count the gaps to the arrow', _N(j=_J[:3]), '“3 gaps. That is how many, not the number.”'), S('Count on in 30s', NL(0, 120, 30, t=[(0, '0'), (120, '120')], j=[(0, 30, '30'), (30, 60, '60'), (60, 90, '90')]), '“Each gap is 30: 30, 60, **90**.”'),
        S('Write the number', E('30 + 30 + 30', '= **90**'), '“The arrow is at **90**.”')],
        ('An arrow is 4 gaps after 0. Each gap is 20. What number is it?', '80', '4'), use='a number line'),
    W('10 and 30', 'Thought every gap is 10', 'Counted in 10s without a check. 4 gaps of 10 is only **40**, not 120.', 'Test it: do you land on 120?', [
        S('Test 10', NL(0, 40, 10, m=[(40, 'end', 'r')]), '“10, 20, 30, 40. We need 120. Too small.”'), S('Share 120', BM([(30, '30', 'b')] * 4, top='120'), '“4 gaps make 120. Each gap is **30**.”'),
        S('Count on to the arrow', NL(0, 120, 30, m=[(90, 'arrow', 'r')]), '“30, 60, **90**. The arrow is at **90**.”')],
        ('Draw a line 0 to 80 with 4 equal gaps. What is each worth?', '20', '10'), use='a number line')])]

from g2_3 import shared, HC, Y
D['g2-divide-a-2-digit-number-by-a-1-digit-number-with-remainders'] = [g2_3.D['g2-divide-a-2-digit-number-by-a-1-digit-number-with-remainders'][0],
    Q('19 ÷ 5: no remainder of 5. 19 ÷ 5 = 3 r 4', 'No. 3 r 4', [
    W('Yes', 'Thinks 5 can be left over', 'Thinks any number can be left over. But 5 left over makes 1 more group of 5.', '5 left over is 1 more group. The remainder is less than 5.', [
        S('Show 5 left over', SQ('rrrrr'), '“5 are left. Can I make 1 more group of 5?” (Yes)'), S('Ring the new group', G(5, w='group'), '“So 5 is never left over. It is a group.”'),
        S('Now share 19', shared(19, 5), '“**No**. 3 groups of 5, and 4 are left. **19 ÷ 5 = 3 r 4**”')], ('Can 17 ÷ 3 have r 3?', 'No, 5 r 2', 'Yes'), use=Y),
    W('4 r 1', 'Went past 19', 'Counted in 5s to 20, 1 group too many. Wrote the 1 from 19 to 20.', 'Stop before you pass 19: 15, not 20.', [
        S('Count in 5s', HC(5, 20, by=5, c=4, hi=[15]), '“Which is the last number before 19?” (15)'), S('Make 3 groups', shared(19, 5), '“3 groups of 5 is 15. **4** are left.”'),
        S('Check it', E('3 × 5 + 4 = 19', '19 ÷ 5 = **3 r 4**'), '“15 and 4 is 19. The answer is **3 r 4**.”')], ('17 ÷ 3 =', '5 r 2', '6 r 1'), use=Y)], short='Remainder of 5?')]
