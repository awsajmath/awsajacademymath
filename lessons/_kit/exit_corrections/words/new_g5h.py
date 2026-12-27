"""Exit ticket corrections for the Grade 5 exits that goal_match changed (batch g5h)."""
from kit import *
import g5_1, g5_2, g5_3

D = {}
s = g5_2.s
UN = g5_2.UN

D['g5-end-of-year-investigation-projects'] = [Q('30 waters: cost QR 45, left QR 55', '45 and 55', [
    W('31.50', 'Added, did not multiply', 'Added: **30 + 1.50 = 31.50**. But each of the 30 waters costs QR 1.50.', '30 waters is 30 × QR 1.50.', [
        s('Buy 2 waters', MM((MO('1r', '50d'), '1 water'), (MO('1r', '50d'), '1 water')), '1 water is QR 1.50. 2 waters are **QR 3**. Do we add or multiply?'),
        s('Buy all 30', TB(['30 × QR 1', '30'], ['30 × QR 0.50', '15'], ['Cost', '45'], z=28, hi=[(2, None)]), '30 riyals and 30 halves. 30 + 15 = **45**.'),
        s('Find the money left', BM([(45, '45', 'b'), (55, '55')], top='100'), 'The cost is QR 45. 100 − 45 = 55. **QR 55** is left.')],
        ('20 pens cost QR 1.50 each. Find the cost.', 'QR 30', 'QR 21.50'), use='play money'),
    W('30 and 70', 'Forgot the 50 dirhams', 'Used QR 1 for each water: **30 × 1 = 30**, then 100 − 30 = 70. Each water is QR 1 **and** 50 dirhams.', '30 × 0.50 is QR 15 more.', [
        s('Look at 1 water', MO('1r', '50d'), 'QR 1.50 is 1 riyal **and** 50 dirhams.'),
        s('Add the 50 dirhams', TB(['30 × QR 1', '30'], ['30 × QR 0.50', '15'], ['Cost', '45'], z=28, hi=[(1, None)]), '2 halves make QR 1. So 30 halves make **QR 15**.'),
        s('Find the money left', BM([(45, '45', 'b'), (55, '55')], top='100'), 'The cost is QR 45. 100 − 45 = 55. **QR 55** is left.')],
        ('20 pens cost QR 2.50 each. Find the cost.', 'QR 50', 'QR 40'), use='play money')], short='The picnic'),
    Q('4 of 20 students chose red: 1/5', '1/5', [
    W('4/16', 'Compared red with the rest', 'Put 4 red over the 16 who did not choose red. The bottom number is the whole: 20.', 'The bottom number is all the students, 20.', [
        s('Show all the students', A(4, 5, fill=4), 'How many students in all? **20**. The 4 who chose red are students too.'),
        s('Write part over whole', TB(['chose red', '4'], ['all students', '20'], z=32, hi=[(1, None)]), 'Top: how many chose red. Bottom: **all** the students. 4/20'),
        s('Simplify', FR((4, 20, '4/20'), (1, 5, '1/5')), '4 ÷ 4 = 1 and 20 ÷ 4 = 5. **1/5** chose red.')],
        ('12 students chose a pet. 4 chose a cat. What fraction chose a cat?', '4/12 = 1/3', '4/8'), use='counters')], short='The fraction')]

D['g5-find-the-area-of-a-rectangle-with-fractional-side-lengths'] = [Q('3/5 × 3/4 = 9/20 square units', '9/20 square units', [
    W('6/9', 'Added, did not multiply', 'Added the tops and the bottoms: **3 + 3 = 6** and **5 + 4 = 9**.', 'Count boxes: 9 shaded out of 20.', [
        s('Look at the 2 sides', UN(5, 4, 3, 3, flat=1), 'The blue part is 3/5 wide and 3/4 high. Area is length × width.'),
        s('Count the blue boxes', UN(5, 4, 3, 3, num=1, lab=False), '3 columns and 3 rows are blue. **3 × 3 = 9** boxes.'),
        s('Count all the boxes', UN(5, 4, 3, 3, num=2, lab=False), '**5 × 4 = 20** boxes. The area is **9/20** square units.')],
        ('2/5 unit by 1/3 unit. Area?', '2/15', '3/8'), use='squared paper'),
    W('9', 'Counted boxes, not units', 'Counted 9 boxes. But 1 box is only **1/20** of a square unit.', 'The whole square is 1 square unit.', [
        s('Show 1 square unit', UN(1, 1, 0), 'The **whole** square is 1 square unit. Can the blue part be 9 square units? (No)'),
        s('Cut it into boxes', UN(5, 4, 0, num=2), '20 equal boxes make 1. Each box is **1/20**.'),
        s('Count the blue twentieths', UN(5, 4, 3, 3, num=1, lab=False), '9 boxes are blue. The area is **9/20** square units.')],
        ('1 square unit: 15 equal boxes, 8 shaded. Area?', '8/15', '8'), use='squared paper'),
    W('9/11', 'Compared blue with white', '9 blue over 11 white. The bottom must count **all** the boxes.', 'The bottom counts all 20 boxes.', [
        s('Count the blue boxes', UN(5, 4, 3, 3, num=1, lab=False), '9 boxes are blue. This is the top number.'),
        s('Count all the boxes', UN(5, 4, 3, 3, num=2, lab=False), 'Now blue **and** white: **20**. This is the bottom number.'),
        s('Write the fraction', UN(5, 4, 3, 3, flat=1), '9 out of 20. The area is **9/20** square units.')],
        ('1 square unit: 10 equal boxes, 3 shaded. Area?', '3/10', '3/7'), use='squared paper')])]

LINE3 = [(0, 0, '', 'b'), (3, 4, '', 'b'), (6, 8, '', 'b')]
D['g5-form-ordered-pairs-from-corresponding-terms'] = [g5_2.D['g5-form-ordered-pairs-from-corresponding-terms'][0],
    Q('Plot (0, 0), (3, 4) and (6, 8)', '3 dots on a line', [
    W('Plotted (4, 3)', 'Went up first', 'Went **up 3** and **across 4**. The first number is x: go across first.', 'x first: across 3. Then y: up 4.', [
        s('Name the numbers', TB(['x', 'y'], ['3', '4'], h=1, z=32, hi=[(1, 0)]), 'In (3, 4), x is **3** and y is **4**. x goes across.'),
        s('Go across, then up', CO(8, 9, ar=[(0, 0, 3, 0), (3, 0, 3, 4)], pt=[(3, 4, '(3, 4)', 'b')]), 'Start at 0. **3 across**, then **4 up**. Put a dot.'),
        s('Plot (6, 8) and join', CO(8, 9, pt=LINE3, ar=[(0, 0, 6, 8)]), '6 across, 8 up. The 3 dots are on **a straight line**.')],
        ('Plot (2, 5). Say where you go.', '2 across, 5 up', '5 across, 2 up'), use='a grid and a counter'),
    W('Put dots at 3 and at 4', 'Made 2 dots for 1 pair', 'Put one dot at 3 on the x line and one at 4 on the y line. A pair is only **1 dot**.', '1 pair is 1 dot: across 3, then up 4.', [
        s('Go across. No dot yet', CO(8, 9, ar=[(0, 0, 3, 0)]), 'Go 3 across. Do we put a dot here? (No, not yet)'),
        s('Go up from there', CO(8, 9, ar=[(0, 0, 3, 0), (3, 0, 3, 4)], pt=[(3, 4, '(3, 4)', 'b')]), 'From here go 4 up. **Now** put 1 dot.'),
        s('Plot (6, 8) and join', CO(8, 9, pt=LINE3, ar=[(0, 0, 6, 8)]), '3 pairs make **3 dots**. They are on a straight line.')],
        ('How many dots do (1, 2) and (2, 4) make?', '2 dots', '4 dots'), use='a grid and a counter')], short='Plot the pairs')]

XM = [('0', 0), ('1/4', 2), ('1/2', 1), ('3/4', 3), ('1', 0)]
D['g5-fraction-line-plots'] = [Q('3 bottles of 3/4 liter: 2 1/4 liters', '2 1/4 liters', [
    W('3 liters', "Counted the X's", "Counted 3 X's above 3/4 and wrote 3. That is 3 **bottles**. Each bottle has 3/4 liter.", '3 bottles of 3/4 liter: 3 × 3/4.', [
        s('Say what 1 X is', BG(*XM, g='dots', hi=3), "Each X is **1 bottle**. 3 X's are 3 bottles, not 3 liters."),
        s('Draw the 3 bottles', FR((3, 4, '3/4'), (3, 4, '3/4'), (3, 4, '3/4')), 'Each bottle has **3/4** liter. How many fourths in all?|9'.replace('|9', ' (9)')),
        s('Put the fourths together', FR((9, 4, '9/4')), '4 fourths make 1 liter. 9/4 = **2 1/4** liters.')],
        ("4 X's are above 1/2 liter. Find the total.", '2 liters', '4 liters'), use='fraction strips'),
    W('3/4 liter', 'Used only 1 bottle', "Read the number under the X's: 3/4. That is **1 bottle**. There are 3 bottles.", "3 X's: multiply 3/4 by 3.", [
        s("Count the X's above 3/4", BG(*XM, g='dots', hi=3), "How many X's? **3**. So there are 3 bottles of 3/4 liter."),
        s('Draw 1 bar for each X', FR((3, 4, '3/4'), (3, 4, '3/4'), (3, 4, '3/4')), '3 X’s, 3 bars. 3 + 3 + 3 is **9** fourths.'),
        s('Put the fourths together', FR((9, 4, '9/4')), '4 fourths make 1 liter. 9/4 = **2 1/4** liters.')],
        ("5 X's are above 1/2 liter. Find the total.", '2 1/2 liters', '1/2 liter'), use='fraction strips'),
    W('9/12', 'Multiplied the bottom too', 'Did **3 × 3 = 9** and **3 × 4 = 12**. The parts are still fourths, so the bottom stays 4.', 'Fourths stay fourths: 9/4.', [
        s('Draw the 3 bottles', FR((3, 4, '3/4'), (3, 4, '3/4'), (3, 4, '3/4')), 'Each small part is 1 **fourth**.'),
        s('Count the fourths', TB(['bottles', '1', '2', '3'], ['fourths', '3', '6', '9'], z=30, hi=[(None, 3)]), '3, 6, 9 fourths. The name does not change: **9/4**.'),
        s('Make whole liters', FR((9, 4, '9/4')), '9/4 is more than 2 wholes. It is **2 1/4** liters.')],
        ("5 X's are above 1/4 liter. Find the total.", '1 1/4 liters', '5/20'), use='fraction strips')])]

SEQ = lambda hi=None: TB(['Add 2', '0', '2', '4', '6'], ['Add 8', '0', '8', '16', '24'], z=26, hi=[(None, hi)] if hi else [])
D['g5-generate-two-sequences-using-two-different-rules'] = [Q('Add 8 from 0: 0, 8, 16, 24', '0, 8, 16, 24', [
    g5_2.D['g5-generate-two-sequences-using-two-different-rules'][0]['wrong'][0],
    W('0, 8, 10, 12', 'Changed to the other rule', 'Added 8 once, then added 2. Each row keeps its **own** rule.', 'The rule is + 8 every time.', [
        s('Look at the jumps', L(12, (0, 8, '+ 8'), (8, 10, '+ 2')), 'Are the 2 jumps the same? (No) The rule is add **8**.'),
        s('Make every jump 8', L(24, (0, 8, '+ 8'), (8, 16, '+ 8'), (16, 24, '+ 8')), 'Say it each time: add 8, add 8, add 8.'),
        s('Write the 4 terms', TB(['1', '2', '3', '4'], ['0', '8', '16', '24'], h=1, z=30), 'The terms are **0, 8, 16, 24**.')],
        ('A adds 3. B adds 6. Both start at 0. Write 4 terms of B.', '0, 6, 12, 18', '0, 6, 9, 12'), use='a number line')], short='Write the terms'),
    Q('Each Add 8 term is 4 times the Add 2 term', '4 times', [
    W('6', 'Checked only 1 column', 'Saw 2 and 8 and found 6 more: **8 − 2 = 6**. That is true only in that column.', 'Check every column: always 4 times.', [
        s('Look at column 2', SEQ(2), '8 is 6 more than 2. It is also 4 times 2. Which one works every time?'),
        s('Look at column 3', SEQ(3), '16 is **12** more than 4, not 6 more. But 16 is **4 times** 4.'),
        s('Check column 4', BM([(1, '6', 'b'), (3, '', 'x')], [(1, '6', 'y')] * 4), '4 × 6 = 24. Each Add 8 term is **4 times** the Add 2 term.')],
        ('A: 0, 3, 6, 9. B: 0, 9, 18, 27. Each B term is ? times the A term.', '3', '6'), use='the table')], short='Compare the terms')]

BIG = BM([(5, '40', 'y'), (2, '', 'x')], [(5, 'all of 40', 'b'), (2, 'more', 'b')])
SMALL = BM([(5, '40', 'y')], [(3, '3/5', 'b'), (2, '', 'd')])
D['g5-multiplication-as-scaling'] = [Q('7/5 × 40 > 40 and 3/5 × 40 < 40', '>, <', [
    W('> and >', 'Thinks × makes it bigger', 'Saw × and thought that the answer is always bigger. But 3/5 is **less than 1**.', '3/5 is less than 1, so the answer is less than 40.', [
        s('Look at the 3/5', FR((5, 5, '1', 'y'), (3, 5, '3/5')), 'Is 3/5 more or less than 1 whole? (**Less**)'),
        s('Take 3/5 of 40', SMALL, 'I color 3 of the 5 parts. Do I have all of the 40? (No)'),
        s('Write both signs', TB(['7/5 × 40', '>', '40'], ['3/5 × 40', '<', '40'], z=30, hi=[(1, None)]), 'More than 1: greater. Less than 1: less. **> and <**')],
        ('Compare. Do not multiply. 2/3 × 60 ? 60', '<', '>'), use='a strip of paper'),
    W('< and <', 'Thinks a fraction is small', 'Thought that every fraction makes the answer less. But 5/5 is 1, so 7/5 is **greater than 1**.', '7/5 is greater than 1, so the answer is greater.', [
        s('Look at the 7/5', FR((5, 5, '1', 'y'), (7, 5, '7/5')), '5 fifths make 1 whole. Is 7/5 more or less than 1? (**More**)'),
        s('Take 7/5 of 40', BIG, 'I have all of the 40 and **2 more parts**.'),
        s('Write both signs', TB(['7/5 × 40', '>', '40'], ['3/5 × 40', '<', '40'], z=30, hi=[(0, None)]), 'More than 1: greater. Less than 1: less. **> and <**')],
        ('Compare. Do not multiply. 5/4 × 20 ? 20', '>', '<'), use='a strip of paper')])]

D['g5-problem-solving-across-strands'] = [Q('Pay QR 50 for 3 × QR 7.50: change 27.50', '27.50', [
    W('22.50', 'Stopped at the cost', 'Found the cost: **3 × 7.50 = 22.50**. That is not the change.', '22.50 is the cost. Now find the change.', [
        s('Show the cost', BM([(7.5, '7.50', 'b')] * 3, top='22.50'), '3 tickets cost QR 22.50. Is this the question? (No, we need the change)'),
        s('Show the money paid', BM([(22.5, '22.50', 'b'), (27.5, '?')], top='50'), 'Omar pays QR 50. The white part is the **change**.'),
        s('Count up to 50', TB(['22.50 to 23', '0.50'], ['23 to 50', '27'], ['Change', '27.50'], z=28, hi=[(2, None)]), '0.50 and 27. The change is **QR 27.50**.')],
        ('Pay QR 20 for 2 pens at QR 4.50. Change?', 'QR 11', 'QR 9'), use='play money'),
    W('42.50', 'Used only 1 ticket', 'Took away 1 ticket: **50 − 7.50 = 42.50**. There are 3 tickets.', 'Find the cost of 3 tickets first.', [
        s('Show the 3 tickets', BM([(7.5, '7.50', 'b')] * 3, top='?'), 'How many tickets? **3**. Each one costs QR 7.50.'),
        s('Find the cost', E('3 × 7 = 21', '3 × 0.50 = 1.50', '21 + 1.50 = **22.50**'), 'The 3 tickets cost **QR 22.50**.'),
        s('Take it from QR 50', BM([(22.5, '22.50', 'b'), (27.5, '27.50')], top='50'), '50 − 22.50 = 27.50. The change is **QR 27.50**.')],
        ('Pay QR 20 for 2 pens at QR 4.50. Change?', 'QR 11', 'QR 15.50'), show=2, use='play money')], short='The change'),
    g5_3.D['g5-problem-solving-across-strands'][1]]

OLD = g5_1.D['g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form'][0]
D['g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form'] = [Q('5.093: write 0, 9, 3 and 93 thousandths', '0, 9, 3 and 93', [*OLD['wrong'],
    W('930', 'Added a 0 at the end', 'Made 093 into 3 digits by writing 930. That is **5.930**. In 5.093 the 0 comes first.', '9 hundredths and 3 thousandths: 93.', [
        s('Read each place', g5_1.DP('5.093', hi=3), 'What is the last place? (**thousandths**)'),
        s('Change the hundredths', TB(['9 hundredths', '90 thousandths'], ['3 thousandths', '3 thousandths'], z=26), '1 hundredth is 10 thousandths. 90 + 3 = **93** thousandths.'),
        s('Say it in words', E('5 and **93** thousandths'), 'Five **and** ninety-three thousandths. The boxes: **0, 9, 3 and 93**.')],
        ('Write 2.048 in words: 2 and ? thousandths.', '48', '480'), use='a place value chart')])]

R = g5_3.D['g5-reasoning-tasks']
D['g5-reasoning-tasks'] = [Q('The sum of 3 odd numbers is odd: always', 'always', [R[0]['wrong'][0],
    W('always, 2 + 3 + 4 = 9', 'Used even numbers', '**2 and 4 are even**. The example must have 3 odd numbers.', 'Odd numbers: 1, 3, 5, 7, 9.', [
        s('Test each number', TB(['2', '3', '4'], ['even', 'odd', 'even'], z=30, hi=[(None, 1)]), 'Make pairs. Which number has **1 extra**? (Only 3)'),
        s('Choose 3 odd numbers', g5_3.ODD(1, 3, 5), '1, 3 and 5 each have 1 extra. They are all **odd**.'),
        s('Write the example', E('1 + 3 + 5 = **9**'), '9 is odd. It is **always** odd, and this example shows it.')],
        ('Give an example: the sum of 2 odd numbers is even.', '3 + 5 = 8', '2 + 6 = 8'), use='counters')], short='3 odd numbers'),
    Q('0.6 is greater than 0.58: True', 'True', [R[1]['wrong'][0],
    W('0.6 = 6 hundredths', 'Read tenths as hundredths', '6 hundredths is 0.06. In 0.6 the 6 is in the **tenths**.', '6 tenths is 60 hundredths.', [
        s('Shade 6 tenths', DG((60, '0.6')), '1 tenth is 1 column: 10 small squares. Shade 6 columns.'),
        s('Count the hundredths', TB(['tenths', '1', '6'], ['hundredths', '10', '60'], z=30, hi=[(None, 2)]), '6 columns of 10 squares. 0.6 is **60** hundredths.'),
        s('Compare', DG((60, '0.60'), (58, '0.58')), '60 hundredths is more than 58 hundredths. It is **True**.')],
        ('0.4 = ? hundredths', '40', '4'), show=0, use='2 hundred grids')], short='0.6 and 0.58')]
