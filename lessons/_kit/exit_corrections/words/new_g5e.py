"""Grade 5: the exit questions that changed in the goal check, batch g5e."""
from kit import *
import g5_1, g5_2, g5_4
from g5_1 import s, DP, DISCS, GRID, SHIFT

D = {}

# ---- add and subtract decimals
D['g5-add-and-subtract-decimals'] = [
    {**g5_1.D['g5-add-and-subtract-decimals'][0], 'wrong': g5_1.D['g5-add-and-subtract-decimals'][0]['wrong'][:2], 'short': '12.25 + 3.09'},
    Q('8.47 − 2.9 = 5.57', '5.57', [
    W('6.57', 'Did not cross out the 8', 'Exchanged 1 one for 10 tenths, but still used 8 ones: **8 − 2 = 6**.', 'The 8 becomes 7. Cross it out.', [
        s('Look at the tenths', C('8.47', '2.90', '−', hi=2, ans='   7'), 'I have 4 tenths. Can I take away 9 tenths?|No'),
        s('Exchange 1 one', C('8.47', '2.90', '−', hi=0, top={0: '7', 2: '14'}, cr=[0, 2], ans='   7'), '1 one is 10 tenths. Now I have 14 tenths and only **7** ones.'),
        s('Subtract each place', C('8.47', '2.90', '−', top={0: '7', 2: '14'}, cr=[0, 2], ans='5.57'), '14 − 9 = 5 and 7 − 2 = 5. **8.47 − 2.9 = 5.57**')],
        ('9.36 − 4.8 =', '4.56', '5.56'), use=DISCS),
    W('8.18', 'Lined up the last digits', 'Put the 9 under the 7. That is **8.47 − 0.29 = 8.18**. But 2.9 is 2 ones and 9 tenths.', 'Point under point: 2.9 is 2.90.', [
        s('Put both on the chart', DP('8.47', '2.9', w=1, d=2), '2.9 is **2** ones and **9** tenths. The 9 goes under the 4.'),
        s('Write a 0', C('8.47', '2.90', '−', hi=3), 'The hundredths are empty. 2.9 is the same as **2.90**.'),
        s('Now subtract', C('8.47', '2.90', '−', top={0: '7', 2: '14'}, cr=[0, 2], ans='5.57'), '7 − 0 = 7, 14 − 9 = 5, 7 − 2 = 5. The answer is **5.57**.')],
        ('9.36 − 4.8 =', '4.56', '8.88'), show=0, use=GRID)], short='8.47 − 2.9')]

# ---- divide decimals by integers
D['g5-divide-decimals-by-integers'] = [g5_1.D['g5-divide-decimals-by-integers'][0], Q('824 ÷ 4 = 206, so 8.24 ÷ 4 = 2.06', '2.06', [
    W('20.6', 'Moved only 1 place', 'Made the answer 10 times smaller. 8.24 is **100** times smaller than 824: 2 places.', '100 times smaller: 2 places right.', [
        s('Compare the totals', DP('824', '8.24', w=3, d=2, side=['', '÷ 100']), 'How many places did the 8 move?|2'),
        s('Share 8.24 into 4', BM([(1, '?'), (1, '?', 'b'), (1, '?'), (1, '?', 'b')], top='8.24'), '8 ÷ 4 is 2. Is each part about 2 or about 20?|about 2'),
        s('Move the answer 2 places', DP('206', '2.06', w=3, d=2, side=['', '÷ 100']), '206 ÷ 100 is 2.06. **8.24 ÷ 4 = 2.06**')],
        ('615 ÷ 3 = 205. Find 6.15 ÷ 3.', '2.05', '20.5'), show=0, use=SHIFT),
    W('206', 'Wrote the same answer', 'The digits are right, but 206 is for 824. Here we share only 8.24.', 'Less to share: a smaller answer.', [
        s('Share 8.24 into 4', BM([(1, '?'), (1, '?', 'b'), (1, '?'), (1, '?', 'b')], top='8.24'), 'We share about 8 into 4. Can each part be 206?|No'),
        s('Compare the totals', DP('824', '8.24', w=3, d=2, side=['', '÷ 100']), '8.24 is **100 times smaller** than 824.'),
        s('Move the answer too', DP('206', '2.06', w=3, d=2, side=['', '÷ 100']), 'The answer is 100 times smaller too. **8.24 ÷ 4 = 2.06**')],
        ('615 ÷ 3 = 205. Find 6.15 ÷ 3.', '2.05', '205'), use=SHIFT)], short='8.24 ÷ 4')]

# ---- multiply and divide decimals in context
MILK = lambda t: BM([(1, '1.09', 'b' if i % 2 else 'l') for i in range(5)], top=t)
D['g5-multiply-and-divide-decimals-in-context'] = [g5_1.D['g5-multiply-and-divide-decimals-in-context'][0], Q('5 bottles at QR 1.09: 1.09 × 5 = QR 5.45', '×, QR 5.45', [
    W('Circled ÷', 'Shared the price', 'Thought QR 1.09 is for all 5 bottles. It is the price of **1** bottle. The whole is missing.', 'The whole is missing: multiply.', [
        s('Draw 5 bottles', MILK('?'), 'Each bottle costs QR 1.09. What is missing: one part or the whole?|the whole'),
        s('More or less?', MO('1r', '5d', '1d', '1d', '1d', '1d'), 'This is 1 bottle. Do 5 bottles cost more?|Yes, more. So we **multiply**.'),
        s('Multiply', GM([1, .09], [5], [['5', '0.45']]), '5 riyals and 45 dirhams. 5 bottles cost **QR 5.45**.')],
        ('1 pen costs QR 2.05. Find the cost of 4 pens. × or ÷?', '×, QR 8.20', '÷'), show=0, use='play money')], short='5 bottles of milk')]

# ---- decimals and fractions
D['g5-decimal-and-fraction-equivalents'] = [g5_2.D['g5-decimal-and-fraction-equivalents'][0], Q('0.8 = 8/10 and 0.08 = 8/100', '8/10 and 8/100', [
    W('8/10 for 0.08', 'Read hundredths as tenths', 'Saw the 8 and wrote tenths. In 0.08 the 8 is in the **hundredths** place.', '2 places after the point: over 100.', [
        S('Show 0.8 and 0.08', DG((80, '0.8'), (8, '0.08')), '“Are they the same? (No) 0.08 is only **8 small squares**.”'),
        S('Find the place of the 8', TB(['Ones', 'Tenths', 'Hundredths'], ['0.', '8', ''], ['0.', '0', '8'], h=1, z=28, hi=[(2, 2)]), '“In 0.08 the 8 is in the **hundredths**.”'),
        S('Write the fraction', DG((8, '8/100')), '“8 out of 100 squares. **0.08 = 8/100**”')],
        ('Write 0.03 as a fraction.', '3/100', '3/10'), use='a hundred grid')], short='0.8 and 0.08')]

# ---- fractions to percentages
HG = 'a hundred grid'
D['g5-fractions-to-percentages'] = [Q('7/25 = 28/100 = 28%', '28%', [
    W('7%', 'Changed only the bottom', 'Multiplied the bottom by 4 but not the top, so the 7 stayed: 7 hundredths is 7%.', 'Multiply the top and the bottom by 4.', [
        S('Cut 100 into 25 parts', SQ('bbbb', 'yyyy', 'bbbb', 'yyyy', 'bbbb', 'yyyy', 'bbbb'), '“100 squares in 25 parts: **4** squares in each. Here are 7 of the parts.”'),
        S('Multiply both by 4', TB(['7', '× 4', '28'], ['25', '× 4', '100'], z=30, hi=[(None, 1)]), '“25 × 4 = 100, so 7 × 4 = **28**.”'),
        S('Write the percent', DG((28, '28%')), '“28 out of 100. **7/25 = 28%**”')],
        ('Change 6/25 to a percentage.', '24%', '6%'), use=HG),
    W('82%', 'Added 75 to both', 'Did **25 + 75 = 100** and **7 + 75 = 82**. Adding changes the size of a fraction.', 'Multiply by 4. Do not add 75.', [
        S('More or less than half?', BM([(7, '7', 'b'), (18, '', 'w')], top='25'), '“7 out of 25 is less than half. Can it be 82%? (No)”'),
        S('Multiply both by 4', TB(['7', '× 4', '28'], ['25', '× 4', '100'], z=30, hi=[(None, 1)]), '“25 times what is 100? **4**. Do the same to the top.”'),
        S('Write the percent', DG((28, '28%')), '“7 × 4 = 28. **7/25 = 28%**”')],
        ('Change 6/25 to a percentage.', '24%', '81%'), use=HG),
    W('0.28%', 'Wrote the decimal with %', 'Changed 7/25 to 0.28 and put a % sign after it. 0.28 is out of 1. Percent is out of 100.', 'Percent means out of 100.', [
        S('Show 0.28', DG((28, '0.28')), '“0.28 is 28 squares out of 100.”'),
        S('Compare 1% and 28%', DG((1, '1%'), (28, '28%')), '“1% is one small square. 0.28% is even less than that.”'),
        S('Write it out of 100', E('0.28 = 28/100', '= **28%**'), '“28 out of 100 is **28%**.”')],
        ('Change 6/25 to a percentage.', '24%', '0.24%'), use=HG)])]

# ---- shapes with the same area
TWO = MM((A(2, 9, sq=1, num=1), '2 by 9'), (A(3, 6, sq=1, num=1), '3 by 6'), v=1)
D['g5-shapes-same-area'] = [g5_4.D['g5-shapes-same-area'][0], Q('Area 18 cm²: 1 by 18, 2 by 9, 3 by 6', '2 of: 2 by 9, 3 by 6', [
    W('Drew 4 by 5', 'Made 18 around the edge', 'The distance around it is 18 cm: 4 + 5 + 4 + 5. The area is 20 cm².', 'Area is the squares inside.', [
        S('Count inside 4 by 5', A(4, 5, sq=1, num=1), '“Count the squares **inside**. There are 20, not 18.”'),
        S('Find 2 numbers for 18', E('? × ? = 18', '2 × 9 = **18**'), '“Rows × squares in a row must make 18.”'),
        S('Draw and count', TWO, '“**2 by 9** and **3 by 6** both have 18 squares inside.”')],
        ('Draw a rectangle with an area of 10 cm².', '2 by 5 or 1 by 10', '2 by 3'), use='18 square tiles'),
    W('Drew 3 by 6 twice', 'Turned the same rectangle', 'Drew 3 by 6 and 6 by 3. Both are 18 cm², but it is the same rectangle, turned.', 'Different means different side lengths.', [
        S('Compare 3 by 6 and 6 by 3', MM((A(3, 6, sq=1), ''), (A(6, 3, sq=1), '')), '“Turn one of them. They match. It is 1 rectangle, not 2.”'),
        S('List the pairs for 18', E('**2 × 9** = 18', '**3 × 6** = 18'), '“Which pairs make 18? **1 × 18** makes 18 too.”'),
        S('Draw 2 different pairs', TWO, '“**2 by 9** and **3 by 6**: same area, different sides.”')],
        ('Draw 2 different rectangles with an area of 10 cm².', '2 by 5 and 1 by 10', '2 by 5 and 5 by 2'), use='18 square tiles')], short='Draw an area of 18 cm²')]

# ---- area and perimeter of a rectilinear shape: 10 wide, 7 tall
Lp = [(0, 0), (40, 0), (40, 50), (100, 50), (100, 70), (0, 70)]
SIDES = ['4 cm', '5 cm', '6 cm', '2 cm', '10 cm', '7 cm']
PARTS = SQ(*['bbbb'] * 5, *['bbbbyyyyyy'] * 2)
D['g5-area-and-perimeter'] = [Q('The L shape: area 40, perimeter 34', 'Area 40, perimeter 34', [
    W('Area 70', 'Multiplied the longest sides', 'Did **10 × 7 = 70**. That is a full rectangle. This shape has a corner missing.', 'Split it into 2 rectangles.', [
        S('Look for the missing corner', SQ(*['bbbb......'] * 5, *['bbbbbbbbbb'] * 2), '“10 by 7 is the whole grid. Is the whole grid blue? (No)”'),
        S('Split the shape', PARTS, '“Blue: 7 rows of 4. Yellow: 2 rows of 6.”'),
        S('Add the 2 areas', BM([(28, '7 × 4 = 28', 'b'), (12, '2 × 6 = 12', 'y')], top='40'), '“28 + 12 = 40. The area is **40 square cm**.”')],
        ('An L shape: sides 3, 4, 5, 2, 8, 6 cm. Area?', '28 square cm', '48'), use='squared paper'),
    W('Perimeter 36', 'Counted the split line', 'Added the split line too: **34 + 2 = 36**. The split line is inside the shape.', 'Only the 6 sides on the outside.', [
        S('Trace the edge', MS(Lp, SIDES), '“Put your finger on a corner. Go all the way round. How many sides? **6**”'),
        S('Look at the split line', MS(Lp, [''] * 6, ln=[(40, 50, 40, 70, '')]), '“This line is **inside**. We do not count it.”'),
        S('Add the 6 sides', TB(['4', '5', '6', '2', '10', '7'], z=30), '“4 + 5 + 6 + 2 + 10 + 7 = 34. The perimeter is **34 cm**.”')],
        ('An L shape: sides 3, 4, 5, 2, 8, 6 cm. Perimeter?', '28 cm', '30 cm'), use='string and a ruler'),
    W('Area 34', 'Mixed up the 2 words', 'Wrote 34 for the area and 40 for the perimeter. The sums are right but the names are mixed up.', 'Perimeter goes round. Area is inside.', [
        S('Go round it', MS(Lp, SIDES, c='w'), '“**Perimeter** is the way round: 34 cm.”'),
        S('Fill the inside', PARTS, '“**Area** is the squares inside: 28 + 12 = 40.”'),
        S('Match word and number', TB(['round it', '34 cm'], ['inside', '40 square cm'], z=26), '“Area is **40 square cm**. Perimeter is **34 cm**.”')],
        ('An L shape: sides 3, 5, 4, 2, 7, 7 cm. Area?', '29 square cm', '28'), use='string and squared paper')])]
