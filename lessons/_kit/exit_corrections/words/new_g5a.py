"""Grade 5: the exit questions that changed in the goal check, batch g5a."""
from kit import *
import g5_1, g5_3, g5_4
from g5_3 import JMP, pairs_table

D = {}
M = '−'

# ---- number line to 10,000,000
PART = lambda n, **o: NL(0, 10, 1, t=[(0, '0'), (10, '4,000,000')], j=[(i, i + 1, str(i + 1)) for i in range(n)], **o)
TOA = NL(0, 10, 1, t=[(0, '0'), (7, 'A'), (10, '4,000,000')], j=[(i, i + 1, str(i + 1)) for i in range(7)])
D['g5-number-line-to-10000000'] = [Q('A = 2,800,000. Arrow at 1,200,000: mark 3', '2,800,000', [
    W('700,000', 'Counted by 100,000', 'Counted 7 intervals, but thought each one is 100,000. Here each interval is **400,000**.', 'First find what 1 interval is worth.', [
        S('Count the intervals', PART(10), '“How many intervals from 0 to 4,000,000?” (**10**)'),
        S('Share 4,000,000', TB(['10 intervals', '4,000,000'], ['1 interval', '400,000'], hi=[(1, None)]), '“4,000,000 ÷ 10 = 400,000. Each interval is **400,000**.”'),
        S('Count to A', TOA, '“A is 7 intervals after 0. 7 × 400,000 = **2,800,000**”')],
        ('0 to 2,000,000 in 10 equal parts. What is the 7th mark after 0?', '1,400,000', '700,000'), use='a number line'),
    W('3,200,000', 'Counted 0 as mark 1', 'Counted the marks from 0 and got 8: **8 × 400,000 = 3,200,000**. A is only 7 intervals after 0.', 'Count the jumps, not the marks.', [
        S('Start at 0', PART(1), '“0 is the start. The first **jump** ends at 400,000.”'),
        S('Count the jumps to A', TOA, '“How many jumps from 0 to A?” (**7**)'),
        S('Multiply', E('7 × 400,000 = **2,800,000**'), '“7 jumps of 400,000. A is **2,800,000**.”')],
        ('0 to 3,000,000 in 10 equal parts. What is the 5th mark after 0?', '1,500,000', '1,800,000'), use='a number line'),
    W('Arrow at mark 1', 'Guessed the place', 'Put the arrow at the first mark after 0. That mark is **400,000**, not 1,200,000.', 'Count by 400,000 to find the mark.', [
        S('Find the first mark', NL(0, 10, 1, t=[(0, '0'), (10, '4,000,000')], j=[(0, 1, '')], m=[(1, '400,000', 'r')]), '“One jump is 400,000. Is that 1,200,000?” (No)'),
        S('Count to 1,200,000', TB(['1 jump', '400,000'], ['2 jumps', '800,000'], ['3 jumps', '1,200,000'], hi=[(2, None)]), '“400,000, 800,000, 1,200,000. That is **3 jumps**.”'),
        S('Draw the arrow', NL(0, 10, 1, t=[(0, '0'), (7, 'A'), (10, '4,000,000')], j=[(0, 1, ''), (1, 2, ''), (2, 3, '')], m=[(3, '1,200,000', 'r')]), '“The arrow is at mark 3. A is **2,800,000**.”')],
        ('Same line. How many jumps from 0 to 2,000,000?', '5', '1'), use='a number line')], short='Number line')]

# ---- add and subtract
ALL = {0: '7', 1: '10', 2: '13', 3: '3', 4: '12'}
D['g5-add-and-subtract-integers'] = [g5_3.D['g5-add-and-subtract-integers'][0], Q('81,342 − 36,518 = 44,824', '44,824', [
    W('55,236', 'Took smaller from bigger', 'In the ones, did **8 − 2 = 6**. The bottom digit is bigger, so we must exchange.', 'Top digit too small? Exchange.', [
        S('Look at the ones', C(81342, 36518, M, hi=4), '“I have 2 ones. Can I take away 8 ones?” (No) “I exchange **1 ten**.”'),
        S('Exchange 1 ten', C(81342, 36518, M, hi=4, top={3: '3', 4: '12'}, cr=[3, 4], ans='    4'), '“4 tens become 3 tens. Now I have 12 ones. 12 − 8 = **4**”'),
        S('Do the same each time', C(81342, 36518, M, top=ALL, cr=[0, 1, 2, 3, 4], ans='44824'), '“13 − 5 = 8 and 10 − 6 = 4. The answer is **44,824**.”')],
        ('72,431 − 35,216 =', '37,215', '43,225'), use='place value counters'),
    W('55,834', 'Did not cross out', 'Exchanged, but did not make the next digit 1 smaller. It happened 3 times.', 'When I exchange, the next digit gets 1 smaller.', [
        S('Exchange 1 ten', C(81342, 36518, M, hi=3, top={3: '3', 4: '12'}, cr=[3, 4], ans='    4'), '“I exchange 1 ten for 10 ones. 4 tens become **3 tens**.”'),
        S('Take away the tens', C(81342, 36518, M, hi=3, top={3: '3', 4: '12'}, cr=[3, 4], ans='   24'), '“Now I use the new digit. 3 − 1 = **2** tens.”'),
        S('Cross out each time', C(81342, 36518, M, top=ALL, cr=[0, 1, 2, 3, 4], ans='44824'), '“Each exchange makes the next digit 1 smaller. The answer is **44,824**.”')],
        ('63,752 − 28,419 =', '35,333', '45,343'), use='place value counters')], short='Subtract')]

# ---- common factors
D['g5-common-factors'] = [Q('Factors of 28: 1, 2, 4, 7, 14, 28', '1, 2, 4, 7, 14, 28', [
    W('1, 2, 14, 28', 'Missed a pair', 'Did not try 4, so the pair **4 × 7 = 28** is missing.', 'Try 1, 2, 3, 4 ... in order.', [
        S('Try 4', A(4, 7, lb=1), '“Can 28 counters make 4 equal rows?” (Yes) “4 rows of **7**.”'),
        S('Write pairs in order', pairs_table(28, (1, 2, 4), 2), '“3 does not work. **4 × 7** is a pair. 5 and 6 do not work.”'),
        S('Write the list', E('1, 2, **4**, **7**, 14, 28'), '“7 is on the list already, so I stop. **1, 2, 4, 7, 14, 28**”')],
        ('List all the factors of 20.', '1, 2, 4, 5, 10, 20', '1, 2, 10, 20'), use='28 counters')], short='Factors of 28'),
    Q('Common factors of 28 and 42: 1, 2, 7, 14', '1, 2, 7, 14', [
    W('14', 'Wrote only the greatest', '14 is the greatest common factor. The question asks for **all** the common factors.', 'Circle every number that is on both lists.', [
        S('Write both lists', TB(['28', '1, 2, 4, 7, 14, 28'], ['42', '1, 2, 3, 6, 7, 14, 21, 42']), '“Common means it is on **both** lists.”'),
        S('Check each factor of 28', TB(['', '1', '2', '4', '7', '14', '28'], ['28', '✓', '✓', '✓', '✓', '✓', '✓'], ['42', '✓', '✓', '', '✓', '✓', ''], h=1, z=26, hi=[(None, 1), (None, 2), (None, 4), (None, 5)]), '“Which have 2 checks? Not only 14. **1, 2 and 7** too.”'),
        S('Write them all', E('**1, 2, 7, 14**'), '“The common factors are **1, 2, 7, 14**.”')],
        ('What are the common factors of 16 and 20?', '1, 2, 4', '4'), use='2 lists on paper'),
    W('1, 2, 4, 7, 14, 28', 'Wrote one list', 'Wrote all the factors of 28. But 4 and 28 are not factors of 42.', 'It must be on both lists.', [
        S('Try 4 with 42', A(4, 11, x=2), '“I put 42 counters in 4 rows. The last row is 2 short. **4 does not work.**”'),
        S('Look at both lists', TB(['28', '1, 2, 4, 7, 14, 28'], ['42', '1, 2, 3, 6, 7, 14, 21, 42']), '“Is 4 on the list for 42?” (No) “Is 28?” (No) “I cross them out.”'),
        S('Write the common ones', E('**1, 2, 7, 14**'), '“The common factors are **1, 2, 7, 14**.”')],
        ('What are the common factors of 16 and 20?', '1, 2, 4', '1, 2, 4, 8, 16'), use='2 lists on paper')], short='28 and 42')]

# ---- common multiples
D['g5-common-multiples'] = [g5_3.D['g5-common-multiples'][0], Q('Every 4 days and every 10 days: together in 20 days', '20 days', [
    W('40', 'Multiplied the numbers', 'Did **4 × 10 = 40**. Day 40 is a day for both, but it is not the first one.', 'List both. Find the first number on both.', [
        S('Jump by 4 and by 10', JMP(4, 10, 40, (20, 40)), '“Nia is on the top line. Khadija is on the other line.”'),
        S('Find the first match', TB(['by 4', '4', '8', '12', '16', '20'], ['by 10', '10', '20', '30', '40', ''], z=25, hi=[(0, 5), (1, 2)]), '“20 and 40 are days for both. Which comes **first**?” (20)'),
        S('Answer the question', JMP(4, 10, 20, (20,)), '“Both land on 20. It is in **20 days**.”')],
        ('One bell rings every 6 min, one every 8 min. Both ring now. When next?', 'in 24 min', 'in 48 min'), use='a number line'),
    W('14', 'Added the numbers', 'Added: **4 + 10 = 14**. Nia’s days are 4, 8, 12, 16 and 20. Day 14 is not one of them.', 'Count by 4 and by 10. Do not add.', [
        S('Check day 14', HC(1, 20, c=5, hi=[4, 8, 12, 16, 20]), '“The yellow days are Nia’s days. Is 14 one of them?” (No)'),
        S('Find Khadija’s days', HC(1, 20, c=5, hi=[10, 20]), '“Now the yellow days are Khadija’s days. **10 and 20**”'),
        S('Find the same day', JMP(4, 10, 20, (20,)), '“20 is a day for both. It is in **20 days**.”')],
        ('Bus A comes every 3 days, bus B every 5 days. Both come today. When next?', 'in 15 days', 'in 8 days'), use='a calendar')], short='Nia and Khadija')]

# ---- squares and cubes
D['g5-square-and-cube-numbers'] = [g5_4.D['g5-square-and-cube-numbers'][0], Q('9 × 9 × 9 = 9³ and 12 × 12 = 12²', '9³ and 12²', [
    W('9²', 'Counted the × signs', 'Saw 2 × signs and wrote a small 2. But there are three 9s.', 'Count the numbers, not the × signs.', [
        S('Count the 9s', TB(['9', '×', '9', '×', '9'], ['1', '', '2', '', '3'], z=30, hi=[(1, None)]), '“How many 9s do we multiply?” (**3**)'),
        S('Look at a smaller cube', CU(3, 3, 3, lb=['3', '3', '3']), '“3 × 3 × 3 makes a cube. Three 3s is 3³. We say 3 **cubed**.”'),
        S('Write the small 3', E('9 × 9 × 9 = **9³**', '12 × 12 = **12²**'), '“Three 9s is **9³**. Two 12s is **12²**.”')],
        ('Write with a small ² or ³: 5 × 5 × 5 =', '5³', '5²'), use='centimeter cubes'),
    W('12³', 'Mixed up ² and ³', 'Used the small 3 for two 12s. Two 12s make a square, so the small number is **2**.', 'Square: 2 numbers. Cube: 3 numbers.', [
        S('Make the square', A(12, 12, sq=1, lb=1), '“12 rows of 12 is a **square**. It has 2 sides to multiply.”'),
        S('Match the words', TB(['12 × 12', 'two 12s', '²'], ['9 × 9 × 9', 'three 9s', '³'], z=25, hi=[(0, None)]), '“How many 12s?” (2) “We say 12 **squared**.”'),
        S('Write both', E('9 × 9 × 9 = **9³**', '12 × 12 = **12²**'), '“Three 9s is **9³**. Two 12s is **12²**.”')],
        ('Write with a small ² or ³: 7 × 7 =', '7²', '7³'), use='squared paper')], short='Small ² or ³')]

# ---- multiply
ML = 'g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number'
D[ML] = [Q('2,316 × 42 = 4,632 + 92,640 = 97,272', '97,272', [
    W('13,896', 'Forgot the 0', 'Multiplied by 4, not by 40: **4,632 + 9,264 = 13,896**. The 4 in 42 is 4 tens.', '2,316 × 40 = 92,640. Write the 0.', [
        S('Look at the 4', B(42), '“42 is **4 tens** and 2 ones. The 4 is worth 40.”'),
        S('Multiply by 40', TB(['TTh', 'Th', 'H', 'T', 'O'], ['', '9', '2', '6', '4'], ['9', '2', '6', '4', '0'], h=1, z=28, hi=[(None, 4)]), '“2,316 × 4 = 9,264. 2,316 × 40 is 10 times that: **92,640**.”'),
        S('Add the 2 rows', C('92640', ' 4632', '+', top={1: '1'}, ans='97272'), '“92,640 + 4,632 = 97,272. The answer is **97,272**.”')],
        ('1,213 × 32 =', '38,816', '6,065'), use='place value blocks'),
    W('96,272', 'Forgot the new thousand', 'Both rows are right. Then 6 + 6 = 12 hundreds: wrote 2 and lost the new thousand.', '12 hundreds = 1 thousand, 2 hundreds.', [
        S('Add the hundreds', C('92640', ' 4632', '+', hi=2, ans='   72'), '“6 hundreds and 6 hundreds. How many?” (12 hundreds)'),
        S('Exchange 10 hundreds', C('92640', ' 4632', '+', top={1: '1'}, hi=1, ans='  272'), '“12 hundreds is **1 thousand** and 2 hundreds. I write the small 1.”'),
        S('Add the new thousand', C('92640', ' 4632', '+', top={1: '1'}, ans='97272'), '“2 + 4 + 1 = **7** thousands. The answer is **97,272**.”')],
        ('1,253 × 32 =', '40,096', '39,096'), use='place value counters')], short='2,316 × 42'), g5_1.D[ML][1]]

# ---- solve problems
BOX = BM([(80, '99 boxes', 'b'), (24, '1 box', 'y')], top='100 boxes: 5,700 dates')
SUB = C('5700', '  57', M, top={1: '6', 2: '9', 3: '10'}, cr=[1, 2, 3], ans='5643')
D['g5-solve-problems-with-multiplication'] = [Q('57 × 99 = 5,700 − 57 = 5,643', '5,643', [
    W('5,601', 'Took away 99', 'Picked b): **5,700 − 99 = 5,601**. But 1 box too many is 57 dates, not 99.', 'Take away 1 box: 57 dates.', [
        S('Try a small one', A(10, 5, x=5), '“10 boxes of 5. I want 9 boxes. I take away one **5**, not 9.”'),
        S('Look at 100 boxes', BOX, '“How many dates are in the 1 box too many?” (**57**)'),
        S('Take away 57', SUB, '“5,700 − 57 = 5,643. There are **5,643** dates.”')],
        ('42 × 99 =', '4,158', '4,101'), use='counters'),
    W('5,757', 'Added 57', 'Picked a): **5,700 + 57 = 5,757**. That is 101 boxes.', '99 is less than 100. Take away.', [
        S('Compare 99 and 100', NL(98, 102, 1, m=[(99, '99', 'r'), (100, '100', 'b')]), '“99 is 1 **less** than 100. So the answer is less than 5,700.”'),
        S('Look at the bar', BOX, '“99 boxes is **shorter** than 100 boxes. We take 1 box away.”'),
        S('Take away 57', SUB, '“5,700 − 57 = 5,643. There are **5,643** dates.”')],
        ('35 × 99 =', '3,465', '3,535'), use='a number line'),
    W('5,700', 'Stopped at 100 boxes', 'Found **57 × 100 = 5,700** and stopped. We want 99 boxes, not 100.', '100 boxes is 1 box too many.', [
        S('Look at the bar', BOX, '“All of it is 100 boxes. We need only the **blue** part: 99 boxes.”'),
        S('How many too many?', TB(['100 boxes', '5,700'], ['1 box', '57'], ['99 boxes', '?'], hi=[(1, None)]), '“100 boxes is 1 box too many. I take away **57**.”'),
        S('Take away 57', SUB, '“5,700 − 57 = 5,643. There are **5,643** dates.”')],
        ('24 × 99 =', '2,376', '2,400'), use='a paper strip')], short='99 boxes')]
