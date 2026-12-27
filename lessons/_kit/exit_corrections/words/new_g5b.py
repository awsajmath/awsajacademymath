"""Grade 5: the exit questions that changed in the goal check, batch g5b."""
from kit import *
import g5_1, g5_3
from g5_1 import s, FB

D = {}
STR = 'fraction strips'

# ---- find the missing number: 812 ÷ ? = 29
DONE = LD(29, 812, ' 28', ['−58', '232', '−232', '  0'])
D['g5-introduction-to-long-division'] = [g5_1.D['g5-introduction-to-long-division'][0], Q('812 ÷ 28 = 29', '28', [
    W('23,548', 'Multiplied', 'Did **812 × 29**. But 812 is the whole. The missing number is one part of it, so it must be smaller.', '812 is the whole. Divide it.', [
        s('Try small numbers', A(3, 4, lb=1), '12 ÷ ? = 4. What is missing? 12 ÷ 4 = **3**. We divide the whole.'),
        s('Find the whole', BM([(29, '29', 'b'), (29, '29', 'b'), (29, '29', 'b'), (75, '...', 'd')], top='812'), '812 is the whole. How many groups of **29** fit in it?'),
        s('Divide 812 by 29', DONE, '812 ÷ 29 = 28, so 812 ÷ 28 = 29. The missing number is **28**.')],
        ('912 ÷ ? = 38. What is the missing number?', '24', '34,656'), use='12 counters, squared paper'),
    W('27 r 29', 'Stopped 1 group too early', 'Took **29 × 7 = 203** from 232 and had 29 left. But 29 is one more group.', 'What is left must be less than 29.', [
        s('Look at what is left', LD(29, 812, ' 27', ['−58', '232', '−203', ' 29']), '29 is left. Can I make one more group of 29?|Yes'),
        s('Try 1 more', TB(['29 × 7', '203'], ['29 × 8', '232'], ['29 × 9', '261'], hi=[(1, None)]), '7 is too small. 29 × **8** is 232.'),
        s('Write 8', DONE, 'Now 0 is left. The missing number is **28**.')],
        ('684 ÷ ? = 19. What is the missing number?', '36', '35 r 19'), use='a list of 29 × 1, 29 × 2 ...')], short='Missing number')]

# ---- what the remainder means: people and buses
LONG = LD(18, 834, ' 46', ['−72', '114', '−108', '  6'], rem='r 6')
BUS = BM([(46, '46 full buses', 'b'), (14, '6 left', 'y')], top='834 people')
BUS1 = BM([(46, '46 full buses', 'b'), (14, '1 more', 'g')], top='834 people')
QB = '500 people. 1 bus has 16 seats. How many buses?'
D['g5-long-division-with-remainders'] = [Q('834 people, 18 on a bus: 47 buses', '47', [
    W('46', 'Left 6 people out', '834 ÷ 18 = 46 r 6 is right. 46 buses are full, but 6 people have no seat.', 'The 6 people need 1 more bus.', [
        s('Do it with 20 people', G(6, 6, 6, 2, w=['full', 'full', 'full', '2 left']), '6 seats on a bus. 3 are full. Where do the last 2 people go?|1 more bus'),
        s('Look at our buses', BUS, '46 buses are full. **6 people** are left. They need a bus too.'),
        s('Add 1 bus', BUS1, '46 + 1 = 47. We need **47 buses**.')],
        (QB, '32', '31'), use='20 counters, 4 cups'),
    W('46 r 6', 'Did not answer the question', 'The division is right. But the question asks for a number of **buses**.', 'What do the 6 people need?', [
        s('Say what each number is', TB(['46', 'full buses'], ['6', 'people left'], z=30), '46 is buses. What is the 6?|people'),
        s('Look at the 6 people', BUS, 'Do they have a seat? (No) They need **1 more bus**.'),
        s('Answer the question', BUS1, 'How many buses? 46 + 1 = **47** buses.')],
        (QB, '32', '31 r 4'), use='20 counters, 4 cups'),
    W('52', 'Added the remainder', 'Did **46 + 6 = 52**. But the 6 are people, not buses. 6 people fit on 1 bus.', 'Add 1 bus, not 6.', [
        s('Look at the remainder', LONG, 'What is the 6? 6 buses or 6 people?|6 people'),
        s('Put 6 people on a bus', BM([(6, '6', 'y'), (12, 'empty', 'd')], top='18 seats'), 'All 6 fit on **1** bus. 12 seats are empty.'),
        s('Add 1 bus', BUS1, '46 + 1 = 47. We need **47 buses**.')],
        (QB, '32', '35'), use='20 counters, 4 cups')])]

# ---- pick a way to divide: people and vans
VAN = BM([(32, '32 full vans', 'b'), (12, '2 left', 'y')], top='258 people')
VAN1 = BM([(32, '32 full vans', 'b'), (12, '1 more', 'g')], top='258 people')
QV = '203 people. A van holds 6. How many vans?'
D['g5-solve-problems-with-division'] = [Q('258 ÷ 8 = 32 r 2, so 33 vans', '33 vans', [
    W('32 vans', 'Left 2 people out', '258 ÷ 8 = 32 r 2 is right. But 2 people have no van.', 'The 2 people need 1 more van.', [
        s('Do it with 18 people', G(8, 8, 2, w=['full', 'full', '2 left']), '8 in a van. 2 vans are full. Where do the last 2 people go?|1 more van'),
        s('Look at our vans', VAN, '32 vans are full. **2 people** are left.'),
        s('Add 1 van', VAN1, '32 + 1 = 33. **33 vans** are needed.')],
        (QV, '34', '33'), use='18 counters, 3 cups'),
    W('34 vans', 'Added the remainder', 'Did **32 + 2 = 34**. But the 2 are people, not vans. 2 people fit in 1 van.', 'Add 1 van, not 2.', [
        s('Look at the remainder', VAN, 'What is the 2? 2 vans or 2 people?|2 people'),
        s('Put 2 people in a van', BM([(2, '2', 'y'), (6, 'empty', 'd')], top='8 places'), 'Both fit in **1** van. 6 places are empty.'),
        s('Add 1 van', VAN1, '32 + 1 = 33. **33 vans** are needed.')],
        (QV, '34', '38'), use='18 counters, 3 cups'),
    W('6 vans', 'Lost a 0 in 240 ÷ 8', 'Wrote 3 for 240 ÷ 8. Then 3 and 2 is 5 r 2, so 6 vans. But 24 **tens** ÷ 8 is 3 tens.', '24 tens ÷ 8 = 3 tens = 30.', [
        s('Is it enough?', BM(*[[(8, '8', 'b')] * 6], top='48'), '6 vans hold 48 people. We have 258. Is it enough?|No'),
        s('Say it in tens', TB(['24 ÷ 8', '3'], ['24 tens ÷ 8', '3 tens'], ['240 ÷ 8', '30'], z=28, hi=[(2, None)]), '240 is 24 tens. 24 tens ÷ 8 = 3 **tens**. That is 30.'),
        s('Put the parts together', VAN1, '30 + 2 = 32 full vans, and 1 more van. **33 vans** are needed.')],
        ('165 people. A van holds 8. How many vans?', '21', '3'), use='place value counters')])]

# ---- estimate, then add in your head
D['g5-mental-calculations-and-estimation'] = [Q('398 + 213 = 611 (about 600)', '611', [
    W('613', 'Did not take the 2 away', 'Did **400 + 213 = 613**. But 400 is 2 more than 398.', 'I added 2 too many. Take 2 away.', [
        s('Change 398 to 400', L(400, (398, 400, '+ 2')), '400 is easy. How much more than 398 is it?|2'),
        s('Add 400', L(613, (213, 613, '+ 400')), '213 + 400 = 613. Is this too big or too small? (**Too big** by 2)'),
        s('Take the 2 away', L(611, (613, 611, '− 2')), '613 − 2 = 611. **398 + 213 = 611**')],
        ('597 + 126 =', '723', '726'), show=2, use='an empty number line'),
    W('615', 'Went the wrong way', 'Did 400 + 213 = 613. Then added 2 more, not took 2 away.', '400 is too many, so go back 2.', [
        s('Try a small one', L(13, (3, 13, '+ 10'), (13, 12, '− 1')), '9 + 3: I add 10. That is 1 too many. I go **back** 1. It is 12.'),
        s('Compare 398 and 400', BM([(398, '398', 'b'), (30, '2', 'y')], top='400'), '400 is **2 more** than 398. So 613 is 2 too many.'),
        s('Go back 2', L(611, (613, 611, '− 2')), '613 − 2 = 611. **398 + 213 = 611**')],
        ('597 + 126 =', '723', '729'), show=2, use='an empty number line'),
    W('About 500', 'Rounded 398 down', 'Looked only at the 3 in 398: **300 + 200 = 500**. But 398 is very close to 400.', 'Round to the nearest 100.', [
        s('Find 398', NL(300, 400, 10, t=[(300, '300'), (350, '350'), (400, '400')], m=[(398, '398', 'r')]), 'Which hundred is closer, 300 or 400?|400'),
        s('Find 213', NL(200, 300, 10, t=[(200, '200'), (250, '250'), (300, '300')], m=[(213, '213', 'r')]), 'Which hundred is closer, 200 or 300?|200'),
        s('Add and check', E('400 + 200 = **600**', '398 + 213 = **611**'), 'The estimate is 600. Our answer is **611**. That is close.')],
        ('Estimate 289 + 415. Round to the nearest 100.', '700', '600'), show=0, use='a number line')])]

# ---- name the point, then simplify
tenths = lambda n=0, **o: NL(0, 10, 1, t=[(0, '0'), (10, '1')], **({'j': [(i, i + 1, str(i + 1)) for i in range(n)]} if n else {}), **o)
old = g5_3.D['g5-equivalent-fractions-on-a-number-line']
D['g5-equivalent-fractions-on-a-number-line'] = [dict(old[0], wrong=old[0]['wrong'][:1]), Q('The point is 6/10 = 3/5', '6/10 = 3/5', [
    old[1]['wrong'][0],
    W('6/10 only', 'Did not simplify', '6/10 is the right name for the point. But 6 and 10 can both be divided by **2**.', 'Divide the top and the bottom by 2.', [
        s('Name the point', tenths(6, m=[(6, 'point', 'r')]), '6 jumps of 10. The point is 6/10. Is it in simplest form?|No'),
        s('Make groups of 2', FR((6, 10, '6/10'), (3, 5, '3/5', 'y')), '2 small parts make 1 big part. 6 ÷ 2 = 3 and 10 ÷ 2 = 5.'),
        s('Write both names', NL(0, 5, 1, t=[(0, '0'), (3, '3/5'), (5, '1')], m=[(3, 'point', 'r')]), 'The point did not move. **6/10 = 3/5**')],
        ('A line 0 to 1 has 8 equal parts. The point is at part 2. Simplify.', '1/4', '2/8'), use='paper strips')], short='Simplify')]

# ---- order 3 fractions
SMALL = FR((4, 10, '2/5', 'g'), (5, 10, '1/2'), (7, 10, '7/10', 'y'))
D['g5-compare-and-order-denominator'] = [g5_3.D['g5-compare-and-order-denominator'][0], Q('Smallest to greatest: 2/5, 1/2, 7/10', '2/5, 1/2, 7/10', [
    W('1/2, 2/5, 7/10', 'Ordered the tops', 'Ordered 1, 2, 7. But halves, fifths and tenths are not the same size.', 'Make all of them tenths first.', [
        s('Draw 1/2 and 2/5', FR((1, 2, '1/2'), (2, 5, '2/5', 'g')), 'Which is longer? (1/2) So 1/2 is **not** the smallest.'),
        s('Make tenths', FR((5, 10, '5/10'), (4, 10, '4/10', 'g'), (7, 10, '7/10', 'y')), '1/2 = **5/10** and 2/5 = **4/10**. Now the parts are the same size.'),
        s('Order the tenths', SMALL, '4, 5, 7. From smallest to greatest: **2/5, 1/2, 7/10**')],
        ('Order from smallest to greatest: 2/3, 3/5, 8/15', '8/15, 3/5, 2/3', '2/3, 3/5, 8/15'), use=STR)], short='The order')]

# ---- subtract fifths and thirds
D['g5-add-and-subtract-any-two-fractions'] = [Q('4/5 − 1/3 = 12/15 − 5/15 = 7/15', '7/15', [
    W('3/2', 'Subtracted tops and bottoms', 'Did 4 − 1 = 3 and 5 − 3 = 2. Fifths and thirds are not the same size.', 'Make both fifteenths first.', [
        s('Check the size', FR((4, 5, '4/5'), (3, 2, '3/2', 'r')), '3/2 is **more** than 4/5. We took away. Can that be right?|No'),
        s('Make fifteenths', MM(FR((4, 5, '4/5'), (12, 15, '12/15')), FR((1, 3, '1/3', 'y'), (5, 15, '5/15', 'y')), v=1), '4/5 is **12/15**. 1/3 is **5/15**. Now the parts are the same size.'),
        s('Take away 5 fifteenths', FB(15, (12, 'b'), xp=5), '12 − 5 = 7 fifteenths. **4/5 − 1/3 = 7/15**')],
        ('7/8 − 1/3 =', '13/24', '6/5'), use=STR),
    W('3/15', 'Changed only the bottoms', 'Wrote 4/15 and 1/15 and kept the tops: **4/15 − 1/15 = 3/15**. The tops must change too.', 'Bottom × 3, so top × 3.', [
        s('Compare 4/5 and 4/15', FR((4, 5, '4/5'), (4, 15, '4/15', 'r')), 'Are they the same length?|No'),
        s('Find the same length', FR((4, 5, '4/5'), (12, 15, '12/15'), (1, 3, '1/3', 'y'), (5, 15, '5/15', 'y')), '4/5: × 3 on both, **12/15**. 1/3: × 5 on both, **5/15**.'),
        s('Take away 5 fifteenths', FB(15, (12, 'b'), xp=5), '12 − 5 = 7 fifteenths. **4/5 − 1/3 = 7/15**')],
        ('2/3 − 1/4 =', '5/12', '1/12'), use=STR)], short='4/5 − 1/3'), g5_1.D['g5-add-and-subtract-any-two-fractions'][1]]

# ---- 2 steps: ribbon
QR = 'A rope is 2 1/2 m. Ali uses 3/4 m and 1/3 m. What is left?'
D['g5-multi-step-problems'] = [g5_1.D['g5-multi-step-problems'][0], Q('1 3/4 − 1/2 − 1/3 = 11/12 m', '11/12 m', [
    W('1 1/4 m', 'Stopped after step 1', 'Took away only the 1/2: 21/12 − 6/12 = 15/12. That is **1 1/4**. Noor uses 1/3 m too.', 'Now take away 4/12.', [
        s('Draw the ribbon', BM([(6, '1/2', 'y'), (4, '1/3', 'g'), (11, '?', 'b')], top='1 3/4 m'), 'How many pieces does Noor use? (**2**) So we have 2 steps.'),
        s('Do step 1', FB(12, (21, 'b'), xp=6), '21 twelfths, take away 6. 15 are left. Are we done?|No'),
        s('Do step 2', FB(12, (15, 'b'), xp=4), '15 − 4 = 11 twelfths. **11/12 m** is left.')],
        (QR, '1 5/12 m', '1 3/4 m'), show=2, use=STR)], short='How much ribbon?')]
