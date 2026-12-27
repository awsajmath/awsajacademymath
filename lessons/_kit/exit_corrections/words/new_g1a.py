"""Grade 1 numbers to 100, add and subtract: the wrong answers of the exits that goal_match changed."""
from kit import *
import g1_1, g1_2
from g1_1 import F, pv2, FRAMES, LINE, E56
from g1_2 import hops, take, TEN

D = {}

D['g1-numbers-to-20'] = [Q('10 + 2 = 12, twelve', '12, twelve', [
    W('102', 'Wrote 10, then 2', 'Wrote the 10 and the 2 side by side. But 102 is one hundred two.', '1 ten and 2 ones is 12.', [
        S('Look at the frames', F(10, 2), '“10 in the full frame. **2** more.”'), S('Write 1 digit in each place', pv2(12), '“1 ten. 2 ones. One digit in each place.”'),
        S('Count on to check', L(12, (10, 11, '+ 1'), (11, 12, '+ 1')), '“10 ... 11, 12. **10 + 2 = 12**, twelve.”')], ('10 + 4 =', '14', '104'), use=FRAMES),
    W('twenty', 'Mixed up 12 and 20', 'Circled twenty. Twelve and twenty both start with “tw”. But twenty is 2 tens.', 'Twenty is 2 tens. Twelve is 1 ten and 2 ones.', [
        S('Show both numbers', MM((B(12), 'twelve'), (B(20), 'twenty')), '“Twenty is **2 tens**. Twelve is **1 ten** and 2 ones.”'), S('Look at our frames', F(10, 2), '“How many full frames? Only **1**. So it is not twenty.”'),
        S('Match the word', TB(['12', '20'], ['twelve', 'twenty'], z=28, hi=[(0, 0), (1, 0)]), '“10 and 2 more is **12**. The word is **twelve**.”')], ('Show 1 ten and 3 ones. Is it thirteen or thirty?', 'thirteen', 'thirty'), show=0, use='ten frames, word cards'),
    W('13', 'Counted 1 too many', 'Counted all from 1 and said 1 number too many. The last number was 13.', 'Start at 10. Touch the 2 more.', [
        S('Do not count the full frame', F(10, n=1), '“It is full, so I know it is **10**.”'), S('Touch the 2 more', F(10, 2), '“I say 10. I touch these: 11, **12**.”'),
        S('Check: 1 number for each', OB((12, 'c'), num=1, per=6, z=30), '“One number for each counter. The last number is **12**, twelve.”')], ('10 + 5 =', '15', '16'), use=FRAMES)])]

MAT = 'blocks and a place value chart'
D['g1-use-a-place-value-chart'] = [Q('4 in Tens, 6 in Ones: 46', '46', [
    W('40 in Tens', 'Wrote 40, not 4', 'Wrote how much the rods are worth. The column says Tens already, so 4 is enough.', 'Each box holds 1 digit.', [
        S('Count the rods', B(40), '“How many tens? 1, 2, 3, **4** tens.”'), S('Write 1 digit in each box', TB(['Tens', 'Ones'], ['4', '6'], h=1, z=40, hi=[(1, 0)]), '“This box says Tens. I write **4**. It means 4 tens.”'),
        S('Read the number', B(46), '“4 tens and 6 ones. The number is **46**.”')], ('8 tens and 3 ones. What goes in the Tens box?', '8', '80'), use=MAT),
    W('64', 'Swapped tens and ones', 'Put the 6 in Tens and the 4 in Ones. 64 is 6 tens and 4 ones.', 'Look at the word over each box.', [
        S('Say the blocks', B(46), '“4 long blocks are **tens**. 6 small blocks are **ones**.”'), S('Read the words, then write', TB(['Tens', 'Ones'], ['4', '6'], h=1, z=40, hi=[(1, 0), (1, 1)]), '“Tens: **4**. Ones: **6**.”'),
        S('Read across the chart', L(46, (0, 40, '4 tens'), (40, 46, '6 ones')), '“40 and 6 more. The number is **46**.”')], ('2 tens and 9 ones is', '29', '92'), use=MAT),
    W('10', 'Counted each ten as 1', 'Counted each long block as 1: **4 + 6 = 10**.', '4 tens is 40, not 4.', [
        S('Count the tens in 10s', NL(0, 50, 10, j=[(i * 10, i * 10 + 10, '+ 10') for i in range(4)]), '“10, 20, 30, 40. 4 tens is **40**.”'), S('Show the tens and the ones', B(46, n={'o': 6}), '“40, then 6 more: 41, 42, 43, 44, 45, 46.”'),
        S('Write it in the chart', pv2(46), '“4 tens and 6 ones. The number is **46**.”')], ('5 tens and 7 ones is', '57', '12'), show=0, use=MAT)])]

J8 = [(i, i + 1, str(i - 49)) for i in range(50, 58)]
D['g1-10s-and-1s-on-the-number-line-to-100'] = [Q('The arrow is on 53. 58 is 8 marks after 50', '53, arrow on 58', [
    W('54', 'Counted the 50 mark', 'Counted the 50 mark as 1: 1, 2, 3, 4 marks. So the answer was 1 too big.', 'Start at 50. Count the jumps.', [
        S('Touch 50', NL(50, 60, 1, t=E56, m=[(50, 'start', 'b')]), '“This mark is **50**. We start here.”'), S('Count the jumps', NL(50, 60, 1, t=E56, j=J8[:3]), '“1, 2, **3** jumps.”'),
        S('Say the numbers', NL(50, 60, 1, m=[(53, '53', 'r')]), '“50 ... 51, 52, **53**.”')], ('Draw a line from 40 to 50 in 1s. Point to 46.', '46', '47'), use=LINE),
    W('Drew it on 57', 'Counted the 50 mark', 'Wanted 58 and counted 8 marks, but the 50 mark was number 1. That is only 7 jumps.', 'Count 8 jumps, not 8 marks.', [
        S('Put a finger on 50', NL(50, 60, 1, t=E56, m=[(50, 'start', 'b')]), '“I am on 50. I did not jump yet.”'), S('Jump 8 times', NL(50, 60, 1, t=E56, j=J8), '“1, 2, 3, 4, 5, 6, 7, **8** jumps.”'),
        S('Check from 60', NL(50, 60, 1, m=[(58, '58', 'r')]), '“60 ... 59, **58**. It is 2 marks before 60. The first arrow is on **53**.”')], ('Draw a line from 70 to 80 in 1s. Draw an arrow for 76.', 'on 76', 'on 75'), use=LINE),
    W('80', 'Counted in 10s', 'Counted on in 10s: 50 ... 60, 70, 80. But each small jump is 1.', '50 to 60 is 10. Each small jump is 1.', [
        S('Look at both ends', NL(50, 60, 1, t=E56), '“50 to 60. Our number is **between** 50 and 60.”'), S('Count the small jumps', NL(50, 60, 1, t=E56, j=[(i, i + 1, '') for i in range(50, 60)]), '“10 small jumps from 50 to 60. So each one is **1**.”'),
        S('Count on in 1s', NL(50, 60, 1, m=[(53, '53', 'r')]), '“51, 52, **53**.”')], ('Draw a line from 40 to 50 in 1s. Point to 42.', '42', '60'), use=LINE)])]

D['g1-add-three-1-digit-numbers'] = [g1_2.D['g1-add-three-1-digit-numbers'][0], Q('2 + 9 + 8 = 19 pens', '19 pens', [
    W('11', 'Added only 2 numbers', 'Added only the red and the blue pens: **2 + 9 = 11**. The 8 green pens are missing.', 'Tick each number when you use it.', [
        S('Show all the pens', OB((2, 'c', 'r', 'red'), (9, 'c', 'b', 'blue'), (8, 'c', 'g', 'green'), z=26), '“How many colors? **3**. So I add 3 numbers.”'),
        S('Make 10 first', F(2, 8, n=1), '“2 and 8 make **10**. I used the red and the green.”'),
        S('Add the blue pens', F(10, 9), '“10 and 9 more. Reem has **19** pens.”')],
        ('4 red, 7 blue and 6 green pens. How many pens?', '17', '11'), use=TEN),
    W('10', 'Stopped at 10', 'Made 10 with **2 + 8 = 10** and stopped. The 9 blue pens are not used yet.', 'After you make 10, add the number that is left.', [
        S('Make 10', F(2, 8, n=1), '“2 and 8 make 10. Good.”'), S('Find the number that is left', E('2 + ((9)) + 8'), '“I used 2 and 8. The **9** is still here.”'),
        S('Add the 9', F(10, 9), '“10 + 9 = **19**. Reem has 19 pens.”')],
        ('3 red, 5 blue and 7 green pens. How many pens?', '15', '10'), show=2, use=TEN)], short='The pens story')]

_old = g1_2.D['g1-subtract-across-10'][0]
D['g1-subtract-across-10'] = [{**_old, 'wrong': [_old['wrong'][0], _old['wrong'][2]]}, Q('12 − 7 = 5', '10, 5, 5', [
    W('10 − 7 = 3', 'Took all 7 again', 'Took 2 to get to 10, then took all 7. That is 9, not 7.', 'Break the 7 into 2 and 5.', [
        S('Break apart the 7', PW(7, 2, 5), '“7 is **2** and **5**. 2 takes me to 10.”'), S('Jump back to 10', L(10, (12, 10, '− 2')), '“2 are used. Only **5** are left to take away.”'),
        S('Jump back 5 more', L(5, (12, 10, '− 2'), (10, 5, '− 5')), '“10 − 5 = 5. **12 − 7 = 5**”')],
        ('11 − 5 =', '6', '5'), show=2, use='a number line'),
    W('15', 'Jumped on, not back', 'Got to 10, then added: **10 + 5 = 15**.', 'Both jumps go back.', [
        S('Circle the sign', E('12 ((−)) 7'), '“Take away. The answer is **smaller** than 12.”'), S('Take 2, then 5 more', take(12, 7), '“I take away 7 in all. **5** are left.”'),
        S('Jump back 2 times', L(5, (12, 10, '− 2'), (10, 5, '− 5')), '“Back 2, back 5. **12 − 7 = 5**”')],
        ('14 − 8 =', '6', '14'), use='counters and a number line')], short='12 − 7')]
