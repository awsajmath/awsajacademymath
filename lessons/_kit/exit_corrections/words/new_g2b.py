from kit import *

D = {}

C1 = '563 − 127 ='
D['g2-subtract-two-numbers-across-a-10'] = [Q('462 − 218 = 244', '244', [
    W('256', 'No exchange', 'Took the small digit from the big digit in the ones: **8 − 2 = 6**.', 'Exchange 1 ten for 10 ones.', sub_exchange(462, 218), (C1, '436', '444'), use=BLOCKS),
    W('254', 'Forgot to cross out the ten', 'Exchanged a ten, but still used 6 tens: **6 − 1 = 5**.', 'Cross out the 6. Write 5.', cross_out(462, 218, 1), (C1, '436', '446')),
    W('680', 'Added', 'Added: **462 + 218 = 680**.', 'Circle the sign. Take away.', sign(462, 218, M, 'Take away with blocks', B((4, 5, 12), n={'o': 10}, x={'h': 2, 't': 1, 'o': 8})), (C1, '436', '690'), show=0, use=BLOCKS)])]

C2 = 'Estimate 704 − 281. Then work it out.'
D['g2-estimate-answers'] = [Q('806 − 291: about 500, exactly 515', '500 and 515', [
    W('600', 'Rounded 291 to 200', 'Looked only at the 2 in 291 and used 200: **800 − 200 = 600**.', '291 is closer to 300.', [
        S('Find 291', L(300, (291, 300, '9')), '“291 is only 9 away from **300**.”'), S('Look the other way', L(200, (291, 200, '91')), '“It is 91 away from 200. That is far.”'),
        S('Use the closer hundred', E('800 − 300 = **500**', '806 − 291 = **515**'), '“The estimate is **500**. The exact answer, **515**, is close to it.”')], (C2, '400 and 423', '500'), show=0),
    W('Exact: 695', 'No exchange', 'Took the small digit from the big digit in the tens: **9 − 0 = 9**. 695 is far from 500.', 'Exchange 1 hundred for 10 tens.', sub_exchange_100(806, 291), (C2, '400 and 423', '583'), use=BLOCKS),
    W('Exact: 615', 'Forgot to cross out the hundred', 'Exchanged a hundred, but still used 8 hundreds: **8 − 2 = 6**.', 'Cross out the 8. Write 7.', cross_out(806, 291, 0), (C2, '400 and 423', '523'))])]

D['g2-inverse-operations'] = [Q('Check: 36 + 24 = 60, so B is correct', 'B', [
    W('A', 'Did not compare the numbers', 'Worked out **52 − 28 = 24**, but did not see that A says 34, not 24.', 'The check must give 34. It gives 24.', [
        S('Show A', R(52, 34, 28, 'w', [34, 28]), '“A says: 34 and 28 make 52. Let us check.”'), S('Take away one part', R(52, 24, 28, 'a', [24, 28]), '“52 − 28 = **24**. A says 34. A is not correct.”'),
        S('Check B', R(60, 36, 24, 'w', [36, 24]), '“36 + 24 = **60**. We get 60 back. **B** is correct.”')], ('Is 45 + 17 = 72 correct?', 'No: 72 − 17 = 55', 'Yes'), show=1),
    W('Check A: 80', 'Added again', 'Added: **52 + 28 = 80**. A is an addition, so we check it with subtraction.', 'Check + with −.', [
        S('Find the whole', R(52, '?', 28, 'w', [24, 28]), '“52 is the whole. 28 is a part.”'), S('Take away the part', B((0, 4, 12), n={'o': 10}, x={'t': 2, 'o': 8}), '“52 − 28 = **24**. A needs 34, so A is not correct.”'),
        S('Check B', E('36 + 24 = **60**'), '“B is a subtraction, so I add. I get 60 back. **B** is correct.”')], ('Check 26 + 17 = 43.', '43 − 17 = 26', '43 + 17 = 60'), use=BLOCKS),
    W('Check B: 12', 'Subtracted again', 'Subtracted: **36 − 24 = 12**. B is a subtraction, so we check it with addition.', 'Check − with +.', [
        S('Find the parts', R('?', 36, 24, 'w', [36, 24]), '“36 is left. 24 was taken away. They are the 2 parts.”'), S('Put the parts together', {'k': 'b2', 'a': B(36), 'b': B(24)}, '“I put the 24 **back**. 36 + 24.”'),
        S('Compare', R(60, 36, 24, 'w', [36, 24]), '“36 + 24 = **60**. We get 60 back. **B** is correct.”')], ('Check 70 − 25 = 45.', '45 + 25 = 70', '45 − 25 = 20'), use=BLOCKS)])]

C4 = '82 riyals. Spend 39 riyals. Left?'
D['g2-make-decisions'] = [Q('73 − 49 = 24', '24', [
    W('122', 'Added', 'Added: **73 + 49 = 122**. Noor spends money, so Noor has less than 73.', 'The whole is 73. A part is gone: subtract.', [
        S('Act it out', B(73), '“Noor has 73 riyals. Noor spends 49. Is there more or less now?” (Less)'), S('Put it in the bar', R(73, 49, '?', 'w', [49, 24]), '“73 is the whole. 49 is a part. So I **subtract**.”'),
        S('Use a quick way', L(24, (73, 23, '− 50'), (23, 24, '+ 1')), '“**73 − 49 = 24**. 24 is less than 73.”')], (C4, '43', '121'), use=BLOCKS),
    W('22', 'Took 1 more away', 'Took away 50, then 1 more: **73 − 51 = 22**. But 50 is already 1 too many.', '50 is 1 too many. Put 1 back.', [
        S('Compare 49 and 50', BM([(50, '50', 'b')], [(49, '49', 'y'), (1, '', 'd')]), '“50 is 1 **more** than 49.”'), S('Take away 50', L(23, (73, 23, '− 50')), '“I took 1 too many. Do I take more, or put 1 back?” (Put 1 back)'),
        S('Put 1 back', L(24, (73, 23, '− 50'), (23, 24, '+ 1')), '“23 + 1 = 24. **73 − 49 = 24**”')], (C4, '43', '41'), show=2, use='a number line'),
    W('36', 'No exchange', 'Took the small digit from the big digit: **9 − 3 = 6**.', 'Exchange 1 ten for 10 ones.', sub_exchange(73, 49), (C4, '43', '57'), use=BLOCKS)])]

J2 = NL(134, 142, 1, W=250, j=[(138, 140, '+ 2')])
D['g2-multiples-of-2'] = [Q('After 138 comes 140. 257 is not even', '140 and No', [
    W('139', 'Counted in 1s', 'Went 1 up. 139 ends in 9, so it is odd. It is not a multiple of 2.', 'Multiples of 2 go up in 2s.', [
        S('Look at the ones of 139', OB((9, 'c', 'b'), per=5), '“Make pairs with 9. 1 is alone. So 139 is odd.”'), S('Jump 2', J2, '“138, then 2 more: **140**.”'),
        S('Check in the 2s', HC(130, 144, by=2, c=4, hi=[140]), '“I count in 2s: 136, 138, **140**.”')], ('Next multiple of 2 after 64?', '66', '65'), use='a number line'),
    W('136', 'Went back 2', 'Took away 2: **138 − 2 = 136**. Next means after, so the number is bigger.', 'Next is after 138. Add 2.', [
        S('Find 138', HC(130, 144, by=2, c=4, hi=[138]), '“I count in 2s. I stop at 138.”'), S('Go forward', J2, '“**Next** means after. I go forward 2.”'),
        S('Check in the 2s', HC(130, 144, by=2, c=4, hi=[140]), '“After 138 comes **140**.”')], ('Next multiple of 2 after 64?', '66', '62'), use='a number line'),
    W('Yes', 'Looked at the first digit', 'Saw the 2 in 257. The 2 is in the hundreds. The ones digit tells us, and it is 7.', 'Look at the ones digit: 7 is odd.', [
        S('Find the ones digit', V(['2', '5', '7'], hi=2), '“Even or odd? Look only at the **ones**: 7.”'), S('Make pairs with 7', OB((4, 'c', 'b'), (3, 'c', 'b'), match=1), '“3 pairs. 1 is alone. 7 is odd.”'),
        S('Answer', E('257 ends in ((7))', 'Is 257 even? **No**'), '“Even numbers end in 0, 2, 4, 6 or 8. 257 is not even.”')], ('Is 483 even?', 'No', 'Yes'), use='counters')])]

C6 = '4 rows of 15. How many in all?'
R4 = A(4, 12, s=2)
D['g2-multiply-by-4'] = [Q('12, 24, 48. 12 × 4 = 48', '48', [
    W('24', 'Doubled only 1 time', 'Doubled 12 one time: **12 + 12 = 24**. That is only 2 rows.', '2 rows is 24. Double again for 4 rows.', [
        S('Look at 2 rows', A(2, 12), '“1 row is 12. 2 rows is **24**.”'), S('Double again', R4, '“Now 4 rows. 24 and 24 more.”'),
        S('Write the fact', E('24 + 24 = **48**', '12 × 4 = **48**'), '“4 rows is **48**.”')], (C6, '60', '30'), use='an array card'),
    W('36', 'Added 12, did not double', 'Added 1 more row, not 2: **24 + 12 = 36**. That is 3 rows.', 'Double 24: 24 and 24.', [
        S('Look at 3 rows', A(3, 12, s=2), '“24 and 12 is 36. That is only 3 rows.”'), S('Show 2 rows and 2 rows', R4, '“Double means the same again: **24** and **24**.”'),
        S('Write the fact', E('24 + 24 = **48**', '12 × 4 = **48**'), '“4 rows is **48**.”')], (C6, '60', '45'), use='an array card'),
    W('16', 'Added 12 and 4', 'Added the 2 numbers: **12 + 4 = 16**. There are many more than 16 dots.', '12 groups of 4: count all the groups.', [
        S('Look at 1 column', A(4, 12, s=1, by='c'), '“1 column has 4. How many columns?” (12)'), S('Double, then double again', R4, '“2 rows is 24. 4 rows is 24 and 24.”'),
        S('Write the fact', E('24 + 24 = **48**', '12 × 4 = **48**'), '“12 groups **of** 4 is **48**.”')], (C6, '60', '19'), use='an array card')])]

B5, B3 = [(6, '6', 'b')] * 5, [(10, '10', 'y')] * 3
D['g2-reasoning-about-multiplication'] = [Q('4 × 5 = 5 × 4 and 30 ÷ 5 < 30 ÷ 3', '= and <', [
    W('30 ÷ 5 is more', 'Thinks 5 parts are bigger', 'Saw that **5 > 3** and wrote >. More parts means that each part is smaller.', 'Same 30. More parts, so smaller parts.', [
        S('Share 30 into 5 parts', BM(B5, top='30'), '“5 parts. Each part is **6**.”'), S('Share 30 into 3 parts', BM(B5, B3), '“3 parts. Each part is **10**. Which part is longer?”'),
        S('Write the sign', E('6 **<** 10', '30 ÷ 5 **<** 30 ÷ 3'), '“6 is less than 10. I write **<**.”')], ('Write <, > or =. 24 ÷ 4 and 24 ÷ 3', '<', '>'), use='2 paper strips'),
    W('= two times', 'Looked only at the 30', 'Saw 30 on both sides and wrote =. The whole is the same, but the parts are not.', 'Look at 1 part of each bar.', [
        S('Look at the 2 bars', BM(B5, B3), '“Both bars are 30. Are the parts the same size?” (No)'), S('Compare 1 part', LB(('30 ÷ 5', 6, 'b', '6'), ('30 ÷ 3', 10, 'y', '10')), '“1 part is 6. The other part is **10**.”'),
        S('Write the sign', E('6 **<** 10', '30 ÷ 5 **<** 30 ÷ 3'), '“For the divisions I write **<**. For 4 × 5 and 5 × 4 I write **=**.”')], ('Write <, > or =. 24 ÷ 4 and 24 ÷ 3', '<', '='), use='2 paper strips'),
    W('4 × 5 is less', 'Looked at the first number', 'Saw that **4 < 5** and stopped. We compare the answers, not the first numbers.', 'The same 2 numbers, swapped: the same answer.', [
        S('Show 4 rows of 5', A(4, 5, lb=1), '“4 rows, 5 in each. This is 20.”'), S('Turn the array', A(5, 4, lb=1), '“I turned it. Did I add any dots?” (No)'),
        S('Compare the answers', E('20 **=** 20', '4 × 5 **=** 5 × 4'), '“The numbers are swapped. The answer is the same: **=**.”')], ('Write <, > or =. 3 × 6 and 6 × 3', '=', '<'), use='2 array cards')])]

import g2_2
from g2_2 import jumps
D['g2-the-2-4-and-8-times-tables'] = [g2_2.D['g2-the-2-4-and-8-times-tables'][0], Q('9 × 8 = 72', '72', [
    W('144', 'Doubled 1 time too many', 'Started at 18 and doubled 3 times: 36, 72, **144**. But the first double is 9 to 18.', 'Start at 9. Double 3 times.', [
        S('Start at 9', E('9 → **18**', '1 double'), '“9 × 2 is 18. That is the **first** double.”'), S('Match each double', TB(['9 × 2', '18'], ['9 × 4', '36'], ['9 × 8', '72'], hi=[(2, None)]), '“Double 1: 18. Double 2: 36. Double 3: **72**. Stop.”'),
        S('Check with 8s', jumps(8, 9), '“9 jumps of 8 land on 72. **9 × 8 = 72**”')],
        ('Find 4 × 8. Double 3 times.', '32', '64'), use='linking cubes')], short='9 × 8')]
