"""New exit questions of the goal match, batch g3b."""
from kit import *
import g3_1, g3_2, g3_3
from g3_1 import count, links
D = {}
TILES = 'square tiles'
def T3(n):
    """3 groups with the same tens and ones in each."""
    return g3_1.T3(n)


s = 'g3-subtract-two-4-digit-numbers-one-exchange'
O = g3_1.D[s][0]
D[s] = [{**O, 'wrong': [O['wrong'][0], O['wrong'][2]]}, Q('736 − 274 = 462', '462', [
    W('542', 'Took 3 from 7', 'Took the small digit from the big digit: **7 − 3 = 4**. But the 7 is what we take away.', '3 tens is not enough. Exchange 1 hundred.', sub_exchange_100(736, 274), ('528 − 253 =', '275', '335'), use=BLOCKS),
    W('562', 'Did not cross out the 7', 'Made 13 tens, **13 − 7 = 6**, but still had 7 hundreds. 1 hundred was used.', 'Cross out the 7 hundreds. Write 6.', cross_out(736, 274, 0), ('528 − 253 =', '275', '375'), use=BLOCKS)], short='736 − 274')]

ONE = lambda **k: NL(0, 4000, 1000, **k)
s = 'g3-checking-strategies'
D[s] = [g3_3.D[s][0], Q('3,912 − 1,895 is about 2,000, so 1,017 is not right', '2,000, No', [
    W('Yes', 'Did not compare', 'Found the estimate, 2,000, but did not look at 1,017 again. 1,017 is far from 2,000.', 'Is the answer close to the estimate?', [
        S('Find the estimate', ONE(j=[(3900, 2000, '− 1,900')]), '“3,900 − 1,900 = **2,000**. The answer must be close to 2,000.”'),
        S('Mark the answer 1,017', ONE(t=[(0, '0'), (2000, '2,000'), (4000, '4,000')], m=[(1017, '1,017', 'r')]), '“Is 1,017 close to 2,000?” (No)'),
        S('Decide', TB(['estimate', '2,000'], ['Noor', '1,017'], hi=[(1, None)]), '“1,017 is about 1,000 too small. **No**, Noor is not right.”')],
        ('Someone says 4,108 − 2,095 = 1,013. Estimate: 4,100 − 2,100. Right?', '2,000, No', 'Yes'), use='a number line')], short='Estimate to check')]

R7 = ('bbbbbbb', 'yyyyyyy', 'ggggggg')
s = 'g3-count-squares'
D[s] = [g3_2.D[s][0], Q('3 rows of 7 squares = 21 squares', '21', [
    W('10', 'Added 3 and 7', 'Added the rows and the squares: **3 + 7 = 10**.', '3 rows of 7 is 7 + 7 + 7.', [
        S('Make 1 row of 7', SQ('bbbbbbb'), '“This is 1 row. It has 7 squares.”'),
        S('Make 3 rows', SQ(*R7), '“3 rows. Each row has 7: 7, 14, **21**.”'),
        S('Count to check', SQ(*['b' * 7] * 3, num=1), '“7 + 7 + 7 = 21. The area is **21** squares.”')],
        ('A rectangle has 2 rows of 6 squares. Find the area.', '12', '8'), use=TILES),
    W('20', 'Counted the edges', 'Counted round the outside: **7 + 3 + 7 + 3 = 20**. That is the perimeter.', 'Count the squares inside.', [
        S('Show round the outside', g3_2.edges(7, 3, 20), '“This is **around**. It is the perimeter, not the area.”'),
        S('Show the inside', SQ(*['b' * 7] * 3, num=1), '“Area is **inside**. Count the squares.”'),
        S('Multiply to check', E('3 rows of 7', '3 × 7 = **21**'), '“The area is **21** squares.”')],
        ('A rectangle has 2 rows of 6 squares. Find the area.', '12', '16'), use=TILES)], short='3 rows of 7')]

s = 'g3-6-times-table-and-division-facts'
D[s] = [Q('6 × 6 = 36 and 18 ÷ 6 = 3', '6 and 18', [
    W('2', 'Divided 6 by 3', 'For ? ÷ 6 = 3, did **6 ÷ 3 = 2**. But the missing number is the total.', 'The total comes first: 3 groups of 6.', [
        S('Say it with groups', G(6, 6, 6), '“The number makes **3 groups of 6**.”'), S('Find the total', A(3, 6, lb=1), '“3 rows of 6. **3 × 6 = 18**.”'),
        S('Check it', E('**18** ÷ 6 = 3'), '“18 in groups of 6 is 3 groups. The missing number is **18**.”')], ('Find the missing number: ? ÷ 8 = 4.', '32', '2'), use='counters'),
    W('30', 'Subtracted', 'For 6 × ? = 36, took away: **36 − 6 = 30**. But 6 × 30 is much more than 36.', '6 rows of what make 36?', g3_1.D[s][0]['wrong'][1]['steps'][:2] + [
        S('Show the rows', A(6, 6, lb=1), '“6 rows of 6 is 36. The missing number is **6**. For the other one it is **18**.”')], ('Find the missing number: 6 × ? = 42.', '7', '36'), use='counters')], short='Missing numbers'),
    g3_1.D[s][1]]

s = 'g3-7-times-table-and-division-facts'
D[s] = [g3_1.D[s][0], Q('7 × 11 = 77 and 63 ÷ 9 = 7', '11 and 9', [
    W('56', 'Subtracted 7 from 63', 'For 63 ÷ ? = 7, took away: **63 − 7 = 56**. The sign is ÷: share 63 in equal groups.', 'How many 7s are in 63?', [
        S('Circle the sign', E('63 ((÷)) ? = 7'), '“63 shared in equal groups. Each group gets **7**.”'), S('Count the 7s in 63', count(7, 9), '“7, 14, 21 ... 63. How many jumps?” (9)'),
        S('Check it', A(9, 7, lb=1), '“63 in 9 rows is 7 in each row. **63 ÷ 9 = 7**”')], ('Find the missing number: 28 ÷ ? = 7.', '4', '21'), use='cubes'),
    W('70', 'Subtracted 7 from 77', 'For 7 × ? = 77, took away: **77 − 7 = 70**. But 7 × 70 is much more than 77.', '7 rows of what make 77?', g3_1.D[s][1]['wrong'][1]['steps'], ('Find the missing number: 7 × ? = 56.', '8', '49'), use='counters')], short='Fill in the blanks')]

s = 'g3-12-times-table-and-division-facts'
D[s] = [Q('12 × 10 = 120 and 60 ÷ 12 = 5', '120, 5', [
    W('22 for 12 × 10', 'Added', 'Added the two numbers: **12 + 10 = 22**.', '12 × 10 is 12 groups of 10.', g3_3.D[s][0]['wrong'][0]['steps'], ('9 × 10 =', '90', '19'), use=BLOCKS),
    W('48 for 60 ÷ 12', 'Subtracted', 'Took away one 12: **60 − 12 = 48**. The sign is ÷.', 'How many 12s are in 60?', [
        S('Circle the sign', E('60 ((÷)) 12'), '“Divide. How many **12s** are in 60?”'),
        S('Jump in 12s', count(12, 5), '“12, 24, 36, 48, 60. How many jumps?” (5)'),
        S('Check it', A(5, 12, s=10, by='c'), '“5 rows of 12 is 60. **60 ÷ 12 = 5**”')],
        ('36 ÷ 12 =', '3', '24'), use='counters')], short='Multiply or divide'),
    g3_3.D[s][1]]

s = 'g3-divide-a-2-digit-number-by-a-1-digit-number-1'
LEFT = TB(['group 1', '2 tens'], ['group 2', '2 tens'], ['group 3', '2 tens'], ['left', '1 ten'], hi=[(3, None)])
D[s] = [Q('78 ÷ 3 = 20 + 6 = 26', '26', [
    W('70 and 8', 'Broke apart tens and ones', 'Broke 78 into **70 and 8**. But 3 groups cannot share 7 tens equally: 1 ten is left.', '1 ten is left. Put it with the ones.', [
        S('Share the 7 tens', LEFT, '“2 tens each is 6 tens: **60**. 1 ten is left.”'),
        S('Exchange the ten', B((0, 0, 18), n={'o': 10}, g={'t': 1}), '“1 ten is 10 ones. 10 and 8 is **18 ones**.”'),
        S('Divide each part', PW(78, 60, 18), '“60 ÷ 3 = 20 and 18 ÷ 3 = 6. **78 ÷ 3 = 26**”')], ('Break apart 45 to divide by 3.', '30 and 15', '40 and 5'), use=BLOCKS),
    W('8', 'Lost the tens', 'Did 6 ÷ 3 = 2 and 18 ÷ 3 = 6, then **2 + 6 = 8**. But the 2 is 2 **tens**.', '6 tens ÷ 3 = 2 tens. That is 20.', [
        S('Break apart 78', PW(78, 60, 18, hi=0), '“60 is 6 **tens**.”'),
        S('Share the 6 tens', T3(20), '“60 ÷ 3: each group gets 2 tens. That is **20**, not 2.”'),
        S('Share the 18 ones', T3(26), '“18 ÷ 3 = 6. 20 + 6 = 26. **78 ÷ 3 = 26**”')], ('72 ÷ 3 =', '24', '6'), use=BLOCKS),
    W('20', 'Forgot the 18', 'Shared only the 6 tens: **60 ÷ 3 = 20**. 18 is still on the table.', 'Share the 18 too: 6 for each group.', [
        S('Share the 6 tens', T3(20), '“60 ÷ 3 = 20. Did I share all of 78?” (No)'),
        S('Look at what is left', B((0, 0, 18)), '“**18 ones** are left. 18 ÷ 3 = 6.”'),
        S('Give 6 to each group', T3(26), '“20 + 6 = 26. **78 ÷ 3 = 26**”')], ('72 ÷ 3 =', '24', '20'), use=BLOCKS)])]

s = 'g3-divide-a-2-digit-number-by-a-1-digit-number-2'
B7 = G(6, 6, 6, 6, 6, 6, 6, 2)
D[s] = [g3_3.D[s][0], Q('44 dates, 6 in a box: 7 full boxes, 2 left over', '7 and 2', [
    W('8 full boxes', 'Counted the 2 dates as a box', 'Counted the last 2 dates as 1 more box. That box is not full.', 'Count only the full boxes.', [
        S('Fill the boxes', B7, '“6 in each. Is the last one full? (No) Only 2.”'),
        S('Count the full boxes', G(6, 6, 6, 6, 6, 6, 6), '“**7 full boxes**. That is 42 dates.”'),
        S('Name what is left', TB(['7', 'full boxes'], ['2', 'dates left'], hi=[(1, None)]), '“42 and 2 is 44. **7** full boxes and **2** left over.”')],
        ('30 eggs, 4 in a box. How many full boxes?', '7', '8'), use='counters'),
    W('6 boxes, 8 left', 'Stopped too early', 'Filled 6 boxes: **6 × 6 = 36**. 8 dates are left, and 8 is enough for 1 more box.', 'The left over must be less than 6.', [
        S('Look at the 8 left', OB((8, 'c', 'y', 'left')), '“Can I fill 1 more box with 8 dates? **Yes**.”'),
        S('Fill 1 more box', OB((8, 'c', 'y', 'left', 6)), '“6 go in the box. **2** are left.”'),
        S('Count all the boxes', B7, '“**7** full boxes and **2** left over. 2 is less than 6. We stop.”')],
        ('38 dates, 5 in a box. How many full boxes? How many left?', '7 and 3', '6 and 8'), use='counters')], short='Boxes of dates')]

s = 'g3-correspondence-problems'
tab = lambda a, b, c, **o: TB(['', 'fish', 'egg', 'beef'], ['rice', '✓', a, '✓'], ['corn', b, '✓', c], h=1, **o)
D[s] = [g3_1.D[s][0], Q('rice + egg, corn + fish, corn + beef: 6 meals', '6 meals', [
    W('5 meals', 'Added 2 and 3', 'Added: **2 + 3 = 5**. That counts the foods, not the meals.', '2 rows of 3 meals: 2 × 3.', [
        S('Join rice to each food', links(2, 3, 1, 'Side', 'Top'), '“Rice goes with fish, egg and beef. That is **3** meals.”'),
        S('Join corn to each food', links(2, 3, 2, 'Side', 'Top'), '“Corn makes 3 more meals.”'),
        S('Count the boxes', tab('✓', '✓', '✓'), '“Each ✓ is 1 meal. 2 rows of 3. **2 × 3 = 6** meals.”')],
        ('3 shirts and 4 caps. How many outfits?', '12', '7'), show=0, use='food word cards'),
    W('3 meals', 'Counted only the new meals', 'Counted the 3 meals just written. The table had 3 meals before.', 'Count every box in the table.', [
        S('Look at the start', tab('', '', ''), '“Each ✓ is 1 meal. How many are in the table?” (3)'),
        S('Write the missing meals', tab('✓', '✓', '✓', hi=[(1, 2), (2, 1), (2, 3)]), '“rice + egg, corn + fish, corn + beef: 3 more meals.”'),
        S('Count them all', E('3 + 3 = **6**', '2 × 3 = **6**'), '“All the boxes count. **6** meals.”')],
        ('A table has 2 rows of 4. You fill in 3 boxes. How many meals in all?', '8', '3'), use='food word cards')], short='Finish the table')]
