"""Grade 1 money, times tables, equal groups, divide by 2: the wrong answers of the exits that goal_match changed."""
from kit import *
import g1_2, g1_3
from g1_2 import G4, TEN
from g1_3 import pairs, jumps, rods, COINS, CT

D = {}

_a = '2 rows of 5. Write a times sentence for the columns.'
SIX = lambda **o: A(3, 6, by='c', **o)
D['g1-use-arrays'] = [Q('Rows: 6 + 6 + 6 = 18. Columns: 6 × 3 = 18', '18 and 6 × 3 = 18', [
    W('3 × 3 = 9', 'Counted the rows again', 'Wrote 3 for the columns. 3 is how many **rows**. Columns go down, and there are **6**.', 'Columns go down. Count them: 6.', [
        S('Show 1 column', SIX(s=1), '“A column goes **down**. It has 3 counters.”'),
        S('Count the columns', G(3, 3, 3, 3, 3, 3, w=['1', '2', '3', '4', '5', '6'], c='b'), '“1, 2, 3, 4, 5, **6** columns. 3 in each.”'),
        S('Write both sentences', E('6 + 6 + 6 = **18**', '**6** × 3 = **18**'), '“Rows: 18. Columns: 18. The same counters.”')], (_a, '5 × 2 = 10', '2 × 2 = 4'), use='counters and 6 pencils'),
    W('12 for the rows', 'Added only two 6s', 'Stopped at **6 + 6 = 12**. There is 1 more row of 6.', 'There are 3 rows. Add three 6s.', [
        S('Count the rows', A(3, 6, lb=1), '“How many rows? **3**. So I add three 6s.”'),
        S('Add the last row', A(3, 6, s=2), '“2 rows is 12. The yellow row is 6 more: **18**.”'),
        S('Jump in 3s for the columns', jumps(3, 6), '“6 columns of 3: 3, 6, 9, 12, 15, 18. **6 × 3 = 18** too.”')], ('Add 3 rows of 4: 4 + 4 + 4 =', '12', '8'), use=CT),
    W('9 for the columns', 'Added 6 and 3', 'Added: **6 + 3 = 9**. The sign is ×: 6 columns **of** 3.', '6 × 3 is 6 groups of 3. Count in 3s.', [
        S('Circle the sign', E('6 ((×)) 3'), '“This says 6 **groups of** 3.”'),
        S('Count the columns in 3s', G(3, 3, 3, 3, 3, 3, w=['3', '6', '9', '12', '15', '18'], c='y'), '“3, 6, 9, 12, 15, **18**.”'),
        S('Check with the rows', A(3, 6, num=1), '“6 + 6 + 6 = 18. **6 × 3 = 18**. It is the same.”')], ('5 × 2 =', '10', '7'), use=CT)])]

D['g1-calculate-with-money'] = [g1_2.D['g1-calculate-with-money'][0], Q('40 dh − 34 dh = 6 dh', '6 dh', [
    W('74 dh', 'Added', 'Saw the word “more” and added: **40 + 34 = 74**. The question compares Omar and Sara.', '“How much more” means find the gap.', [
        S('Circle the sign', E('40 dh ((−)) 34 dh'), '“Minus. We find how much **more** Omar has.”'),
        S('Put the bars side by side', LB(('Omar', 40, 'b', '40'), ('Sara', 34, 'y', '34')), '“Omar has more, but only a little more. Not 74.”'),
        S('Count up from 34', NL(34, 40, 1, j=[(i, i + 1, str(i - 33)) for i in range(34, 40)]), '“From 34 to 40 is **6** jumps. Omar has **6 dh** more.”')],
        ('Ali has 20 dh. Hind has 14 dh. How much more does Ali have?', '6 dh', '34 dh'), use='1 dh and 10 dh coins'),
    W('14 dh', 'No exchange', 'Took the small digit from the big one: **4 − 0 = 4**. Then 4 tens − 3 tens = 1 ten.', '0 ones: exchange 1 ten for 10 ones.', sub_exchange(40, 34), ('30 dh − 26 dh =', '4 dh', '16 dh'), use=BLOCKS)], short='How much more?')]

_n = 'A cake costs 63 dh. You pay QR 1. What is the change?'
D['g1-find-change-us-dollars-cents'] = [Q('Pear: 100 − 54 = 46 dh. Cap: 10 − 3 = QR 7', '46 dh and QR 7', [
    W('56 dh', 'Counted 1 ten too many', 'Went from 54 to 60: 6. Then said 60, 70, 80, 90, 100. That is 5 numbers but only **4** jumps.', 'From 60 to 100 is 4 jumps of 10.', [
        S('Go to the next ten', L(60, (54, 60, '+ 6')), '“54 and **6** more is 60.”'),
        S('Count the jumps of 10', NL(60, 100, 10, j=[(i, i + 10, str((i - 50) // 10)) for i in range(60, 100, 10)]), '“60 is the start. 1, 2, 3, **4** jumps. That is 40.”'),
        S('Put the 2 jumps together', BM([(54, '54 dh', 'n'), (6, '6', 'y'), (40, '40', 'g')], top='100 dh'), '“6 and 40 is **46 dh**. And the cap change is **QR 7**.”')], (_n, '37 dh', '47 dh'), show=1, use=COINS),
    W('54 dh and QR 3', 'Wrote the prices', 'Wrote what Tariq **spends**. Change is the money he gets back.', 'Change is what is left.', [
        S('Pay for the cap', MO(*['1r'] * 10, x=3), '“3 riyals go to the shop. **7** are left. The change is QR 7.”'),
        S('Pay for the pear', BM([(54, '54 dh', 'n'), (46, '?', 'd')], top='100 dh'), '“QR 1 is 100 dirhams. How much is left?”'),
        S('Count on to 100', L(100, (54, 60, '+ 6'), (60, 100, '+ 40')), '“6 and 40 is 46. The change is **46 dh** and **QR 7**.”')], (_n, '37 dh', '63 dh'), show=2, use=COINS),
    W('QR 13', 'Added', 'Added: **10 + 3 = 13**. He spends money, so he has less than QR 10 now.', 'Spend means take away.', [
        S('Circle the sign', E('10 ((−)) 3'), '“He **spends** 3. Does he have more or less?” (less)'),
        S('Count on from 3 to 10', NL(0, 10, 1, j=[(i, i + 1, str(i - 2)) for i in range(3, 10)]), '“1, 2, 3, 4, 5, 6, **7** jumps. The change is QR 7.”'),
        S('Do the pear the same way', L(100, (54, 60, '+ 6'), (60, 100, '+ 40')), '“Count on to 100. Pear: **46 dh**. Cap: **QR 7**.”')], ('A pen costs QR 4. You pay QR 10. What is the change?', 'QR 6', 'QR 14'), use=COINS)])]

_f1, _f2 = '6 × 5 =', '? × 5 = 40. What is the missing number?'
D['g1-the-5-times-table'] = [Q('10 × 5 = 50 and 12 × 5 = 60', '50 and 12', [
    W('50 and 65', 'Added 5 to 60', 'Added: **60 + 5 = 65**. 60 is all of it already. We need how many 5s make 60.', '60 is the total. How many 5s?', [
        S('Find the total', E('? × 5 = ((60))'), '“60 is **all** of it. The missing number is smaller.”'),
        S('Start from 10 fives', B((0, 6, 0), n={'t': 1}), '“10 fives is 50. We need 1 more ten. That is **2** more fives.”'),
        S('Count the 5s to 60', jumps(5, 12), '“10 jumps is 50, 11 is 55, **12** is 60. **12 × 5 = 60**. The answers are 50 and 12.”')], (_f2, '8', '45'), show=2, use='a number line'),
    W('15 and 12', 'Added 10 and 5', 'Added: **10 + 5 = 15**. The sign is ×: 10 groups of 5.', '10 groups of 5. Count in 5s.', [
        S('Circle the sign', E('10 ((×)) 5'), '“This says 10 **groups of** 5.”'),
        S('Make 10 groups of 5', A(10, 5), '“10 rows. 5 in each row. Count in 5s.”'),
        S('Count in 5s', HC(5, 50, by=5, c=5, hi=[50]), '“5, 10, 15 ... **50**. **10 × 5 = 50**. And the other answer is 12.”')], (_f1, '30', '11'), use=CT),
    W('50 and 11', 'Stopped at 55', 'Lost count. 11 fives is **55**. One more 5 makes 60.', 'Touch each 5 when you say it.', [
        S('Count 11 fives', HC(5, 60, by=5, c=6, hi=[55]), '“5, 10, 15 ... 55. That is 11 fives. We are not at 60.”'),
        S('Add 1 more 5', L(60, (50, 55, '11th 5'), (55, 60, '12th 5')), '“1 more five: **60**. That is 12 fives.”'),
        S('Check with rows', A(12, 5, s=10), '“10 rows is 50. 2 more rows is 60. The answers are **50** and **12**.”')], (_f2, '8', '7'), use='a number chart')])]

_z = 'Draw 4 equal groups of 2. How many altogether?'
D['g1-recognise-equal-groups'] = [Q('B is equal: 3 equal groups of 4. 12 altogether', 'B, 3, 4 and 12', [
    W('Circled A', 'Did not count each group', 'The first 2 groups of A have 4. The last group has only **3**, so A is not equal.', 'Count every group. Is it the same?', [
        S('Count each group in A', G(4, 4, 3, w=['4', '4', '3']), '“4, 4, **3**. Not the same. A is **not** equal.”'),
        S('Count each group in B', G(4, 4, 4, w=['4', '4', '4'], c='b'), '“4, 4, **4**. The same. B is **equal**.”'),
        S('Write about B', E('**3** equal groups', 'of **4**. **12** in all.'), '“Circle **B**. 3 equal groups of 4. 4, 8, **12** altogether.”')], ('Groups of 5, 5 and 4. Are they equal?', 'no', 'yes'), use='counters and 3 plates'),
    W('4 groups of 3', 'Swapped the 2 numbers', 'Wrote how many are in each group first. The first number is how many **groups**.', 'First: how many groups. Then: in each.', [
        S('Count the groups in B', G(4, 4, 4, w=['1', '2', '3'], c='b'), '“Point to each group: 1, 2, **3** groups.”'),
        S('Count inside 1 group', G(4, w='4 in 1 group', c='b'), '“1, 2, 3, **4** in this group.”'),
        S('Say the sentence', G(4, 4, 4, w=['4', '8', '12'], c='b'), '“B: **3** equal groups of **4**. 4, 8, **12** altogether.”')], ('Draw 4 equal groups of 2. ? equal groups of ?', '4 groups of 2', '2 groups of 4'), use='counters and 3 plates'),
    W('7 altogether', 'Added 3 and 4', 'Added: **3 + 4 = 7**. The 3 is the groups, not things to count.', 'Count the counters: 4, 8, 12.', [
        S('Look at 1 group', G(4, w='4', c='b'), '“1 group has **4**.”'),
        S('Count in 4s', L(12, (0, 4, '+ 4'), (4, 8, '+ 4'), (8, 12, '+ 4')), '“3 groups, so 3 jumps: 4, 8, **12**.”'),
        S('Count to check', OB((12, 'c', 'b'), num=1, per=4), '“1, 2, 3 ... **12**. B is 3 equal groups of 4. 12 altogether.”')], (_z, '8', '6'), use='counters and 3 plates')])]

D['g1-make-equal-groups'] = [Q('Ring groups of 4: 5 equal groups of 4', '5 groups of 4', [
    W('4 groups of 5', 'Swapped the 2 numbers', 'Wrote how many are in each ring first. The first number is how many **groups**.', 'Count the rings first. Then count inside 1 ring.', [
        S('Count the rings', G(4, 4, 4, 4, 4, w=['1', '2', '3', '4', '5'], c='r'), '“Point to each ring: 1, 2, 3, 4, **5** groups.”'),
        S('Count inside 1 ring', G(4, c='r', w='4 in 1 ring'), '“1, 2, 3, **4**. There are 4 in each group.”'),
        S('Say the sentence', G4(5, w='4', c='r'), '“There are **5** equal groups of **4**.”')],
        ('Draw 12 dots. Ring groups of 6. ? equal groups of ?', '2 groups of 6', '6 groups of 2'), show=0, use='20 counters'),
    W('Made 4 rings', 'Read “of 4” as 4 rings', 'Made 4 rings with 5 in each. “Groups of 4” means **4 in each ring**.', '“Groups of 4” means 4 in each ring.', [
        S('Read the words', E('groups of ((4))'), '“4 goes **inside** each ring. I do not know how many rings yet.”'),
        S('Ring 4, then 4 more', G(4, 4, c='r', w=['4', '4']), '“1, 2, 3, 4: ring. 1, 2, 3, 4: ring. Do it again.”'),
        S('Stop when none are left', G(4, 4, 4, 4, 4, w=['4', '8', '12', '16', '20'], c='r'), '“20 counters are gone. **5** equal groups of **4**.”')],
        ('Draw 10 dots. Ring groups of 5. How many rings?', '2', '5'), use='20 counters'),
    W('5 groups of 20', 'Counted all the counters', 'Counted all 20 counters. “Groups of” asks how many are in **1** group.', 'Look at 1 ring only. Count inside it.', [
        S('Look at 1 ring', G(4, c='r'), '“Look at only **1** ring. How many are in it? **4**.”'),
        S('Look at the next ring', G(4, 4, w='4', c='r'), '“4 again. The groups are **equal**.”'),
        S('Say the sentence', G4(5, w='4', c='r'), '“**5** equal groups of **4**. All together that is 20.”')],
        ('Draw 6 dots. Ring groups of 3. ? equal groups of ?', '2 groups of 3', '2 groups of 6'), show=2, use='20 counters')])]

_d = 'Share 12 onto 2 plates. 12 ÷ 2 ='
D['g1-divide-by-2'] = [Q('20 ÷ 2 = 10 and 16 ÷ 2 = 8', '10 and 8', [
    W('14 for 16 ÷ 2', 'Took away 2', 'Took away 2: **16 − 2 = 14**. The sign is ÷. Share **all** 16 onto 2 plates.', '÷ 2 here means share onto 2 plates.', [
        S('Circle the sign', E('16 ((÷)) 2'), '“This says **divide by 2**. We share 16 onto 2 plates.”'),
        S('Share all 16', G(8, 8, w='8'), '“1 here, 1 there ... until all are gone. **8** on each plate.”'),
        S('Do 20 in groups of 2', pairs(20), '“20 has **10** groups of 2. **20 ÷ 2 = 10** and **16 ÷ 2 = 8**.”')], (_d, '6', '10'), use='16 counters and 2 plates'),
    W('11 for 20 ÷ 2', 'Counted the 0', 'Counted the numbers 0, 2, 4 ... 20. That is **11** numbers, but only 10 jumps.', 'Count the jumps, not the numbers.', [
        S('Start at 0', NL(0, 20, 2, m=[(0, 'start', 'r')]), '“0 is the start. I did not jump yet.”'),
        S('Count the jumps', jumps(2, 10), '“Jump: 1. Jump: 2 ... stop at 20. **10** jumps.”'),
        S('Check with counters', pairs(20), '“Count the 2s: 1, 2, 3 ... 10. **20 ÷ 2 = 10**. And 16 ÷ 2 = **8**.”')], ('Jump in 2s to 14. 14 ÷ 2 =', '7', '8'), use='a number line, 20 counters'),
    W('16 for 16 ÷ 2', 'Put 16 on each plate', 'Drew 16 on **each** plate. But we have only 16 to share, so each plate has fewer.', 'We have only 16. Share them all.', [
        S('Show 16', OB((16, 'c', 'b'), per=8), '“This is all we have: **16**.”'),
        S('Share them', G(8, 8, w='8'), '“1 here, 1 there. Stop when none are left. **8** on each.”'),
        S('Check', E('8 + 8 = **16**', '16 ÷ 2 = **8**'), '“8 and 8 is 16. So 16 ÷ 2 = **8**. And 20 ÷ 2 = **10**.”')], (_d, '6', '12'), use='16 counters and 2 plates')])]

_h = 'Find half of 12.'
D['g1-doubling-and-halving'] = [Q('Double 9 = 18. Half of 20 = 10', '18 and 10', [
    W('18 for half of 20', 'Took away 2', 'Took away 2: **20 − 2 = 18**. Half means 2 **equal parts**.', 'Half: share into 2 equal parts.', [
        S('Show 20', F(10, 10), '“This is **20**: 2 full ten frames.”'),
        S('Share into 2 equal parts', G(10, 10, w='10'), '“1 here, 1 there ... until all are gone. **10** in each part.”'),
        S('Check', PW(20, 10, 10), '“10 and 10 is 20. Half of 20 is **10**. And double 9 is **18**.”')], (_h, '6', '10'), use='20 counters and 2 plates'),
    W('11 for double 9', 'Added 2', 'Thought double means 2 more: **9 + 2 = 11**. Double means **the same amount** again.', 'Double 9 is 9 and 9.', [
        S('Make 9', OB((9, 'c', 'r'), z=26), '“This is 9.”'),
        S('Make the same again', OB((9, 'c', 'r'), (9, 'c', 'y'), z=26), '“Double: make **the same** again. 9 and 9.”'),
        S('Count all', F(9, 9), '“9 + 9 = 18. Double 9 is **18**. And half of 20 is **10**.”')], ('Double 6 =', '12', '8'), use=TEN),
    W('40 for half of 20', 'Doubled the 20', 'Doubled: **20 + 20 = 40**. Half is **less** than 20, not more.', 'Double is more. Half is less.', [
        S('Match the words', TB(['double', 'more'], ['half', 'less'], z=30, hi=[(1, None)]), '“The word is **half**. The answer is less than 20.”'),
        S('Cut 20 into 2 parts', BM([(10, '10', 'b'), (10, '10', 'y')], top='20'), '“2 equal parts. Each part is **10**.”'),
        S('Check with counters', G(10, 10, w='10'), '“10 and 10 make 20. Half of 20 is **10**. And double 9 is **18**.”')], (_h, '6', '24'), use='20 counters and 2 plates')])]

_j = '? × 10 = 70. What is the missing number?'
D['g1-the-10-times-table'] = [g1_3.D['g1-the-10-times-table'][0], Q('4 × 10 = 40', '4', [
    W('30', 'Took away 10', 'Took away: **40 − 10 = 30**. The sign is ×, so we look for groups of 10.', 'How many 10s make 40?', [
        S('Circle the sign', E('? ((×)) 10 = 40'), '“How many **groups of 10** make 40?”'),
        S('Put out tens to 40', rods(4), '“10, 20, 30, 40. Stop. How many tens? **4**.”'),
        S('Check', jumps(10, 4), '“4 jumps of 10 is 40. **4 × 10 = 40**”')], (_j, '7', '60'), use=BLOCKS),
    W('5', 'Counted the 0', 'Counted the numbers 0, 10, 20, 30, 40. That is **5** numbers, but only 4 jumps.', 'Count the jumps, not the numbers.', [
        S('Start at 0', NL(0, 40, 10, m=[(0, 'start', 'r')]), '“0 is the start. I did not jump yet.”'),
        S('Count the jumps', jumps(10, 4), '“1, 2, 3, **4** jumps. I am at 40.”'),
        S('Check with blocks', rods(4), '“4 tens is 40. **4 × 10 = 40**”')], (_j, '7', '8'), use='a number line')], short='? × 10 = 40')]
