"""Grade 4: exits that changed so that they ask the whole goal (goal_match, batch g4d)."""
from kit import *
import g4_2, g4_4
from g4_2 import s, FB, cop, sums, PC, STR, CIR, CTR
from g4_4 import DC, PD, FRS, DCT, GRID

D = {}
O2, O4 = g4_2.D, g4_4.D
CHART = 'a place value chart'

# ---------------------------------------------------------------- fractions
k = 'g4-multiply-a-unit-fraction-by-an-integer'
D[k] = [O2[k][0], Q('7 parts of 1/9 are shaded: 7 × 1/9 = 7/9', '7 × 1/9 = 7/9', [
    W('9 × 1/9', 'Counted all the parts', 'Counted all 9 parts of the bar. But only the **shaded** parts are in the multiplication.', 'Count only the shaded parts: 7.', [
        s('Name 1 part', FR((1, 9, '1/9')), 'The bar has 9 equal parts. 1 part is **1/9**.'),
        s('Count the shaded parts', FB(9, (7, 'b'), num=1), 'How many parts are shaded?|7'),
        s('Write the multiplication', E('**7** × 1/9 = 7/9'), '7 groups of 1 ninth. **7 × 1/9 = 7/9**')],
        ('5 of 8 parts are shaded. ? × 1/8 = ?', '5 × 1/8 = 5/8', '8 × 1/8 = 8/8'), use=STR)], short='The bar in 9 parts')]

MIX = [s('Make 2 groups of 2 2/3', FR((8, 3, '1st'), (8, 3, '2nd')), 'Each group has 2 wholes and 2 thirds.')]
k = 'g4-multiply-a-mixed-number-by-an-integer'
D[k] = [Q('2 2/3 × 2 = 4 + 4/3 = 5 1/3', '5 1/3', [
    W('4 2/3', 'Multiplied only the whole', 'Did 2 × 2 = 4 and copied 2/3. But there are 2 groups, so there are 4 thirds.', 'Multiply the whole and the fraction.', MIX + [
        s('Multiply both parts', GM([2, '2/3'], ['× 2'], [[4, '4/3']]), '2 × 2 = 4. And 2/3 × 2 = **4/3**.'),
        s('Put them together', FB(3, (12, 'b'), (4, 'y')), '4 wholes, and 4 thirds is 1 1/3. **2 2/3 × 2 = 5 1/3**')],
        ('2 3/5 × 2 =', '5 1/5', '4 3/5'), use=STR),
    W('4 4/3', 'Did not make a whole', 'Multiplied both parts, but stopped too soon. 4/3 is **more than 1**.', '4/3 is 1 whole and 1/3.', [
        s('Look at the thirds', FB(3, (4, 'y'), num=1), 'Is 4 thirds more than 1 whole?|Yes'),
        s('Make 1 whole', FB(3, (3, 'b'), (1, 'y')), '3 thirds make 1 whole. 1 third is left: **1 1/3**.'),
        s('Add the wholes', FB(3, (15, 'b'), (1, 'y')), '4 + 1 1/3 = 5 1/3. **2 2/3 × 2 = 5 1/3**')],
        ('2 3/5 × 2 =', '5 1/5', '4 6/5'), use=STR),
    W('4 4/6', 'Multiplied the bottom too', 'Did 3 × 2 = 6 for the bottom number. But the parts are still **thirds**.', '2 groups of 2 thirds are 4 thirds.', [
        s('Make 2 groups of 2/3', cop(2, 2, 3, '2/3'), 'What are these parts?|thirds'),
        s('Count the thirds', FB(3, (4, 'y'), num=1), '1, 2, 3, **4** thirds. 4/3 is 1 1/3.'),
        s('Add the 4 wholes', FB(3, (12, 'b'), (4, 'y')), '4 + 1 1/3 = 5 1/3. **2 2/3 × 2 = 5 1/3**')],
        ('2 3/5 × 2 =', '5 1/5', '4 6/10'), use=STR)])]

k = 'g4-calculate-a-fraction-of-a-quantity'
D[k] = [Q('1/5 of 30 is 6, so 3/5 of 30 is 18', '6 and 18', [
    W('6 in both', 'Found only 1 part', 'Did 30 ÷ 5 = 6 and stopped. 6 is 1/5 of 30. We need 3/5.', '1 part is 6. 3 parts are 3 × 6.', [
        s('Share 30 into 5 parts', G(6, 6, 6, 6, 6), '30 in 5 equal groups. 1/5 is 1 group: **6**.'),
        s('Color 3 parts', sums('30', (3, '6', 'y'), (2, '6', 'w')), 'The top number is 3. I need **3** parts.'),
        s('Count the 3 parts', G(6, 6, 6, w='1/5'), '6, 12, 18. **3/5 of 30 is 18**.')],
        ('Find 2/3 of 18.', '12', '6'), use=CTR),
    W('9', 'Added 6 and 3', 'Added the 3 to the 6. But the 3 means **3 parts** of 6, not 3 more.', '3 parts of 6: 3 × 6.', [
        s('Share 30 into 5 parts', G(6, 6, 6, 6, 6), '30 in 5 equal groups. Each group has **6**.'),
        s('Take 3 groups', G(6, 6, 6, w='1/5'), 'The 3 tells me to take 3 **groups**.'),
        s('Multiply by 3', sums('30', (3, '6', 'y'), (2, '6', 'w')), '3 × 6 = 18. **3/5 of 30 is 18**.')],
        ('Find 2/3 of 18.', '12', '8'), use=CTR),
    W('50', 'Swapped the 3 and the 5', 'Did 30 ÷ 3 = 10 and 10 × 5 = 50. But a part of 30 cannot be more than 30.', 'Divide by the bottom. Multiply by the top.', [
        s('Look at the bottom number', sums('30', (5, '?', 'w')), 'The 5 says: cut 30 into **5** equal parts.'),
        s('Find 1 part', sums('30', (5, '6', 'w')), '30 ÷ 5 = **6**. This is 1/5 of 30.'),
        s('Take 3 parts', sums('30', (3, '6', 'y'), (2, '6', 'w')), 'The 3 says: take 3 parts. 3 × 6 = 18. **3/5 of 30 is 18**.')],
        ('Find 2/3 of 18.', '12', '27'), use=CTR)])]

k = 'g4-fraction-of-an-amount'
D[k] = [O2[k][0], Q('3/4 of 32 is 24, not 8', 'False: it is 24', [
    W('True', 'Checked only 1 part', 'Did 32 ÷ 4 = 8 and stopped. 8 is 1/4 of 32, not 3/4.', '1 part is 8. 3 parts are 24.', [
        s('Share 32 into 4 parts', sums('32', (4, '8', 'w')), '32 ÷ 4 = 8. 1 part is **8**.'),
        s('Color 3 parts', sums('32', (3, '8', 'y'), (1, '8', 'w')), 'The top number is 3. I need **3** parts.'),
        s('Multiply by 3', L(24, (0, 8, '8'), (8, 16, '8'), (16, 24, '8')), '3 × 8 = 24. 3/4 of 32 is **24**, not 8. It is **false**.')],
        ('True or false? 2/5 of 20 = 4.', 'False (it is 8)', 'True'), use=CTR)], short='True or false?')]

k = 'g4-use-fractions-as-operators'
D[k] = [Q('3/5 of 10 = 6 and 10 × 3/5 = 6. Which is easier?', '6 and 6, 5 is a factor', [
    W('2', 'Found only 1 part', 'Did 10 ÷ 5 = 2 and stopped. That is 1/5 of 10. We need 3/5.', '1 part is 2. 3 parts are 3 × 2.', [
        s('Share 10 into 5 parts', G(2, 2, 2, 2, 2), '10 in 5 equal groups. 1/5 is 1 group: **2**.'),
        s('Take 3 groups', sums('10', (3, '2', 'y'), (2, '2', 'w')), 'The top number is 3. I need **3** groups.'),
        s('Count them', G(2, 2, 2, w='1/5'), '2, 4, 6. **3/5 of 10 = 6**')],
        ('Find 2/3 of 12.', '8', '4'), use=CTR),
    W('30/50', 'Multiplied the bottom too', 'Multiplied both numbers by 10: 10 × 3 = 30 and 10 × 5 = 50. 30/50 is less than 1.', '10 groups of 3 fifths are 30 fifths.', [
        s('Name the parts', cop(3, 3, 5, '3/5'), 'Here are 3 of the 10 groups. The parts are **fifths**.'),
        s('Count 10 groups', TB(['Groups', '1', '2', '3', '10'], ['Fifths', '3', '6', '9', '30'], h=1, z=22, hi=[(1, 4)]), '10 × 3 = 30. The parts are still fifths: **30/5**.'),
        s('Make the wholes', FB(5, (30, 'b')), '5 fifths fill 1 bar. 30 ÷ 5 = 6. **10 × 3/5 = 6**')],
        ('8 × 3/4 =', '6', '24/32'), use=STR),
    W('3 is a factor of 10', 'Looked at the top number', 'Used the 3. But we divide by the **bottom** number, and 3 does not go into 10 evenly.', 'We divide by 5. 5 is a factor of 10.', [
        s('Try groups of 3', G(3, 3, 3, 1), '3, 6, 9 and 1 left. Is 3 a factor of 10?|No'),
        s('Try groups of 5', G(5, 5), '5, 10. Nothing is left. **5** is a factor of 10.'),
        s('Divide by the bottom', sums('10', (3, '2', 'y'), (2, '2', 'w')), '10 ÷ 5 = 2 is easy, so "of" is easy: **5 is a factor of 10**.')],
        ('3/4 of 8 is easy. Which number is a factor of 8?', '4', '3'), use=CTR)])]

k = 'g4-equivalent-fractions-and-decimals-tenths'
D[k] = [Q('0.8 = 8/10', '8/10', [
    W('8/100', 'Wrote hundredths', 'Put the 8 over 100. That is only 8 small squares. 0.8 is 8 **tenths**.', 'First place after the point: tenths.', [
        s('Name the place', PC(['0', '8', ''], hi=1), 'Which place is the 8 in?|Tenths'),
        s('Compare the two', DG((80, '8/10'), (8, '8/100')), '8 tenths are 8 columns. 8/100 is only 8 small squares.'),
        s('Write the fraction', FR((8, 10, '8/10')), '8 parts of 10 are shaded. **0.8 = 8/10**')],
        ('Write 0.6 as a fraction.', '6/10', '6/100'), use=CHART),
    W('1/8', 'Put the 8 on the bottom', 'Thought 0.8 means 1 of 8 parts. But the 8 tells **how many** tenths.', 'The 8 counts tenths: 8 over 10.', [
        s('Compare the two', FR((1, 8, '1/8'), (8, 10, '0.8', 'y')), '1/8 is a small part. 0.8 is almost 1 whole.'),
        s('Count the tenths', NL(0, 1, .1, t=[(0, '0'), (.5, '0.5'), (1, '1')], m=[(.8, '0.8', 'r')]), '8 jumps of 1 tenth from 0. That is **8** tenths.'),
        s('Write the fraction', FB(10, (8, 'b'), num=1), 'Top: 8 parts. Bottom: tenths. **0.8 = 8/10**')],
        ('Write 0.6 as a fraction.', '6/10', '1/6'), use=CHART)], short='0.8'), O2[k][1]]

# ---------------------------------------------------------------- thousandths
k = 'g4-thousandths-as-fractions'
CK3 = '516/1000 = ?/10 + ?/100 + ?/1000'
D[k] = [Q('326/1000 = 3/10 + 2/100 + 6/1000', '3/10 + 2/100 + 6/1000', [
    W('326/100', 'Used 100 for the whole', 'Counted 326 parts and put them over 100. But this whole has **1,000** parts.', '326 of 1,000 parts: 326/1000.', [
        S('Look at the whole', TB(['1 box', '10 parts'], ['1 column', '100 parts'], ['10 columns', '1,000 parts'], z=26, hi=[(2, None)]), '“The whole has 10 columns of 100 parts. That is **1,000** parts.”'),
        S('More or less than 1?', BM([(326, '326', 'b'), (674, '')], top='1 whole = 1000 parts'), '“326/100 is more than 3 wholes. We shaded **less** than 1.”'),
        S('Write the fractions', FRS(3, 2, 6), '“**326/1000 = 3/10 + 2/100 + 6/1000**”')],
        ('418 of 1,000 parts are shaded. What fraction?', '418/1000', '418/100'), use=DCT),
    W('6, 2, 3', 'Put the digits in backward', 'Started from the ones end of 326, so 6 went over 10. But **0.326** starts with 3 tenths.', 'The first digit is the tenths: 3/10.', [
        S('Show 0.326', DC(0, 3, 2, 6), '“326 thousandths is 0.326. What is in the tenths?” (3)'),
        S('Match digit and place', PD(['0.', '3', '2', '6'], n=4, hi=1), '“3 **tenths**, 2 hundredths, 6 thousandths. Left to right.”'),
        S('Write the fractions', FRS(3, 2, 6), '“**326/1000 = 3/10 + 2/100 + 6/1000**”')],
        (CK3, '5, 1, 6', '6, 1, 5'), use=DCT),
    W('300, 20, 6', 'Used 300 + 20 + 6', 'Broke 326 into **300 + 20 + 6** and put 300 over 10. But 300/1000 is only **3/10**.', '300 thousandths is 3 tenths.', [
        S('Exchange', TB(['10 thousandths', '1 hundredth'], ['100 thousandths', '1 tenth'], z=26), '“100 thousandths make 1 **tenth**. So 300 make 3 tenths.”'),
        S('Make each part simple', TB(['300/1000', '3/10'], ['20/1000', '2/100'], ['6/1000', '6/1000'], z=26, hi=[(None, 1)]), '“300 thousandths is 3 **tenths**. 20 thousandths is 2 **hundredths**.”'),
        S('Write the fractions', FRS(3, 2, 6), '“Only 1 digit in each box: 3, 2, 6. **326/1000 = 3/10 + 2/100 + 6/1000**”')],
        (CK3, '5, 1, 6', '500, 10, 6'), use=DCT)])]

k = 'g4-thousandths-on-a-place-value-chart'
D[k] = [O4[k][0], Q('Counters for 1.324: 1 one, 3, 2 and 4', '1, 3, 2, 4 counters', [
    W('4 in the tenths', 'Drew the digits backward', 'Read the digits after the point from right to left. The first one after the point is **tenths**.', 'After the point: tenths first.', [
        S('Write 1.324 on a chart', PD(['1.', '3', '2', '4'], n=4, hi=1), '“Which digit is in the tenths?” (3)'),
        S('Draw the tenths', DC(1, 3, 0, 0, hi=1), '“1 one. Then **3** counters of 0.1.”'),
        S('Draw the rest', DC(1, 3, 2, 4), '“2 counters of 0.01 and 4 of 0.001. The chart shows **1.324**.”')],
        ('Draw 2.135. How many counters in the tenths?', '1', '5'), use=DCT),
    W('1 in the tenths', 'Started 1 column late', 'Put the 1 in the tenths, so every digit is in the wrong column and the 4 has no place.', 'The digit before the point is ones.', [
        S('Find the point', TB(['1', '.', '324'], z=34, hi=[(0, 0)]), '“The 1 is **before** the point. It is 1 whole.”'),
        S('Draw the ones first', DC(1, 0, 0, 0, hi=0), '“1 counter in the **ones**.”'),
        S('Go across the chart', DC(1, 3, 2, 4), '“Then 3 tenths, 2 hundredths, 4 thousandths. The chart shows **1.324**.”')],
        ('Draw 2.135. Which column has 2 counters?', 'the ones', 'the tenths'), use=DCT)], short='Draw counters: 1.324')]

k = 'g4-order-and-compare-decimals-same-number-of-decimal-places'
D[k] = [Q('0.756 > 0.719 and 2.416 < 2.461', '> and <', [
    W('> and >', 'Looked at the last digit', 'For 2.416 and 2.461: saw 6 and 1 at the end. But the **hundredths** come before the thousandths.', 'Start at the left. Hundredths decide.', [
        S('Write them on a chart', PD(['2.', '4', '1', '6'], ['2.', '4', '6', '1'], n=4), '“Start at the left. Ones: the same. Tenths: the **same**.”'),
        S('Compare the hundredths', PD(['2.', '4', '1', '6'], ['2.', '4', '6', '1'], n=4, hi=2), '“1 hundredth and 6 hundredths. Which is less?” (1)'),
        S('Write the sign', E('2.416 ((<)) 2.461'), '“1 hundredth is less than 6 hundredths. **2.416 < 2.461**”')],
        ('3.528 ? 3.582. Write < or >.', '<', '>'), use=CHART)], short='Write > or <'), O4[k][1]]

# ---------------------------------------------------------------- percents
k = 'g4-understand-percentages'
D[k] = [O4[k][0], Q('Shade 80% of a bar of 10 parts: 8 parts', '8 parts', [
    W('2 parts', 'Shaded what is left', '2 parts are 20%. That is the part that stays **empty**.', '80% is 8 parts of 10%.', [
        S('Find 1 part', FR((1, 10, '10%')), '“The whole bar is 100%. 1 part is **10%**.”'),
        S('Count to 80%', TB(['1', '2', '3', '4', '5', '6', '7', '8'], ['10', '20', '30', '40', '50', '60', '70', '80'], z=20, hi=[(None, 7)]), '“10, 20, 30, 40, 50, 60, 70, **80**. That is 8 parts.”'),
        S('Shade 8 parts', FR((8, 10, '80%')), '“8 parts are shaded. 2 are empty. **80% is 8 parts**.”')],
        ('A bar has 10 equal parts. Shade 70%. How many parts?', '7', '3'), use='a bar of 10 parts')], short='Shade 80%')]

k = 'g4-percentages-as-decimals'
D[k] = [Q('38% = 0.38 and 2% = 0.02', '0.38 and 0.02', [
    W('0.2', 'Wrote 2% as 2 tenths', '0.2 is 20 squares out of 100. 2% is only **2** squares.', '2% is 2 hundredths: 0.02.', [
        S('Shade 2%', DG((2, '2%')), '“Percent means out of 100. 2% is **2** small squares.”'),
        S('Compare', DG((20, '0.2'), (2, '0.02')), '“0.2 is 2 full columns. That is 20 squares, 20%.”'),
        S('Write it on the chart', PD(['0.', '0', '2'], hi=2), '“2 **hundredths**. No tenths, so I write a 0. **2% = 0.02**”')],
        ('Write 4% as a decimal.', '0.04', '0.4'), use=GRID),
    W('3.8', 'Put the point too far right', '3.8 is more than 3 wholes. 38% is **less than 1** whole.', '38% is 38 hundredths: 0.38.', [
        S('Shade 38%', DG((38, '38%')), '“38 out of 100 squares. Is it more than 1 whole?” (No)'),
        S('Look at the columns', DG((30, '0.38', 8)), '“3 full columns are 3 **tenths**. 8 more squares are 8 **hundredths**.”'),
        S('Write it on the chart', PD(['0.', '3', '8'], hi=0), '“0 ones, 3 tenths, 8 hundredths. **38% = 0.38**”')],
        ('Write 54% as a decimal.', '0.54', '5.4'), use=GRID)], short='38% and 2%'),
    Q('0.7 = 70% and 0.09 = 9%', '70% and 9%', [
    W('7%', 'Read 0.7 as 7 hundredths', 'Saw a 7 and wrote 7%. But 0.7 is 7 **tenths**, 70 squares.', '0.7 is 7 columns: 70 squares.', [
        S('Shade 0.7', DG((70, '0.7'), t=1), '“0.7 is 7 tenths. 7 full columns.”'),
        S('Count the small squares', DG((70, '70 squares')), '“10, 20, 30, 40, 50, 60, **70** out of 100.”'),
        S('Write the percent', E('0.7 = 70/100', '= **70%**'), '“70 out of 100. **0.7 = 70%**”')],
        ('Write 0.4 as a percent.', '40%', '4%'), use=GRID),
    W('90%', 'Did not see the 0', 'Read 0.09 as 0.9. The 0 says there are **no tenths**, only 9 hundredths.', '0.09 is 9 squares: 9%.', [
        S('Read the places', PD(['0.', '0', '9'], hi=2), '“0 tenths. The 9 is in the **hundredths**.”'),
        S('Compare', DG((90, '0.9'), (9, '0.09')), '“0.9 is 9 columns. 0.09 is only 9 small **squares**.”'),
        S('Write the percent', E('0.09 = 9/100', '= **9%**'), '“9 out of 100. **0.09 = 9%**”')],
        ('Write 0.03 as a percent.', '3%', '30%'), use=GRID)], short='0.7 and 0.09')]
