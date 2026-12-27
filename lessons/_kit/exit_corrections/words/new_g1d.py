"""Grade 1 length, fractions, time and tally charts: the wrong answers of the exits that goal_match changed."""
from kit import *
import g1_1, g1_2, g1_3
from g1_1 import cutsq, LAB
from g1_2 import TY, DAY
from g1_3 import bars, past, CLOCK

D = {}

# ================================================================ length
D['g1-compare-lengths-and-heights'] = [Q('11 cm > 7 cm', '11 cm > 7 cm', [
    W('11 cm < 7 cm', 'Turned the sign around', 'Measured well, but wrote the sign the wrong way. The open side goes next to the longer one.', 'The open side is next to the longer one.', [
        S('Find the longer one', LAB, '“A is 11 cm. B is 7 cm. **A** is longer.”'),
        S('Put the open side next to A', E('11 cm ((>)) 7 cm'), '“2 ends next to 11. 1 point next to 7.”'),
        S('Read it on the line', NL(0, 12, 1, m=[(7, 'B', 'b'), (11, 'A', 'r')]), '“11 is greater than 7. **11 cm > 7 cm**”')], ('9 cm ? 4 cm', '>', '<'), use='2 strips and a ruler'),
    W('12 cm > 8 cm', 'Counted the marks', 'Counted the lines on the ruler and said 1 at the 0. Each answer is 1 cm too big.', 'Start at 0. Read the number at the end.', [
        S('Count the jumps', NL(0, 7, 1, j=[(i, i + 1, str(i + 1)) for i in range(7)]), '“0 is the start. 1 jump is 1 cm. B has **7** jumps.”'),
        S('Read the end of A', RL(12, (0, 11), w='A'), '“A starts at 0. It stops at **11**. A is 11 cm.”'),
        S('Compare', LAB, '“A is 11 cm. B is 7 cm. **11 cm > 7 cm**”')], ('A line goes from 0 to 5 on a ruler. How long is it?', '5 cm', '6 cm'), use='2 strips and a ruler')])]

BOTH = BM([(70, '70 cm', 'r'), (20, '20 cm', 'b')], top='90 cm')
MORE = LB(('A', 70, 'r', '70 cm'), ('B', 20, 'b', '20 cm'))
D['g1-four-operations-with-lengths-and-heights'] = [Q('70 + 20 = 90 cm and 70 − 20 = 50 cm', '1. 90 cm  2. 50 cm', [
    W('90 cm and 90 cm', 'Added both times', 'Number 1 is right. In number 2, added again. “How much longer” asks for the difference.', '“How much longer” means subtract.', [
        S('Put A and B side by side', MORE, '“Which one is longer? A. Look at the part of A past B.”'),
        S('Take away 20', B(70, x={'t': 2}), '“7 tens. Take away 2 tens. **5** tens are left.”'),
        S('Write both answers', E('70 + 20 = **90**', '70 − 20 = **50**'), '“Altogether: **90 cm**. A is **50 cm** longer.”')], ('Ribbons: 60 cm and 10 cm. How much longer is the long one?', '50 cm', '70 cm'), use='2 paper strips, tens'),
    W('50 cm and 90 cm', 'Mixed up the 2 questions', 'Subtracted for “altogether” and added for “how much longer”. The sums are right, but in the wrong place.', 'Altogether: add. How much longer: subtract.', [
        S('Match words and signs', TB(['altogether', '+'], ['how much longer', '−'], z=24), '“Altogether: put together. How much longer: find the difference.”'),
        S('Do number 1', BOTH, '“End to end. 70 + 20 = **90**. 90 cm altogether.”'),
        S('Do number 2', MORE, '“Side by side. 70 − 20 = 50. **90 cm** and **50 cm**.”')], ('Ribbons: 60 cm and 20 cm. How long altogether?', '80 cm', '40 cm'), show=0, use='2 paper strips'),
    W('9 cm and 5 cm', 'Forgot the tens', 'Did 7 + 2 = 9 and 7 − 2 = 5. But these are **tens**: 9 tens and 5 tens.', '9 tens is 90. 5 tens is 50.', [
        S('Make both numbers', {'k': 'b2', 'a': B(70), 'b': B(20)}, '“70 is 7 **tens**. 20 is 2 **tens**.”'),
        S('Put the tens together', B(90, n={'t': 2}), '“7 tens and 2 tens is 9 tens. Count: 10, 20 ... **90**.”'),
        S('Take 2 tens from 7 tens', B(70, x={'t': 2}), '“5 tens are left: 50. **90 cm** and **50 cm**.”')], ('Ribbons: 40 cm and 30 cm. How long altogether?', '70 cm', '7 cm'), use=BLOCKS)])]

# ================================================================ parts and fractions
D['g1-introduction-to-parts-and-whole'] = [Q('The whole is 7. The parts are 4 and 3', 'whole 7, parts 4 and 3', [
    dict(g1_1.D['g1-introduction-to-parts-and-whole'][0]['wrong'][0], w='Whole: 4'),
    dict(g1_1.D['g1-introduction-to-parts-and-whole'][0]['wrong'][1], w='Whole: 14'),
    W('Parts: 7 and 4', 'Used the whole as a part', 'Wrote 7 as a part. 7 is the whole: it is all of it. The parts are the 2 smaller numbers.', 'The parts are inside the whole.', [
        S('Show the whole', OB((7, 'c', 'b'), num=1), '“This is all of it. The **whole** is 7.”'),
        S('Break it into 2 parts', OB((4, 'c', 'b'), (3, 'c', 'y')), '“4 here and 3 here. The parts are **4** and **3**.”'),
        S('Find them in the picture', PW(7, 4, 3), '“7 is the whole. **4** and **3** are the parts.”')], ('Draw it: 9 on top, 5 and 4 under it. What are the parts?', '5 and 4', '9 and 5'), use='counters')])]

HV = [(85, 10, 85, 160), (10, 85, 160, 85)]
N4 = [(47, 58, 1), (123, 58, 2), (47, 134, 3), (123, 134, 4)]
ONE = [(10, 10), (85, 10), (85, 85), (10, 85)]
_f = 'Draw 3 equal parts. Shade 1. Write the fraction.'
D['g1-unit-fractions'] = [Q('1 of 4 equal parts is 1/4, one fourth', '1/4, one fourth', [
    W('1/3', 'Counted the white parts', 'Wrote 3 at the bottom, for the 3 white parts. The bottom counts **all** the parts.', 'The bottom counts all 4 parts.', [
        S('Count all the parts', cutsq(HV, N4, ONE), '“1, 2, 3, **4**. I count the shaded one too.”'),
        S('Compare 1/3 and 1/4', FC((1, 3, '1/3', 'y'), (1, 4, '1/4')), '“1/3 has 3 parts in all. Ours has **4**.”'),
        S('Write it and name it', FR((1, 4, '1/4')), '“1 of 4 equal parts: **1/4**. We say **one fourth**.”')], (_f, '1/3', '1/2'), show=0, use='a paper square in 4 parts'),
    W('1/1', 'Counted only the shaded part', 'Wrote 1 at the bottom, for the 1 shaded part. The bottom says how many equal parts there are in **all**.', 'Bottom: all the parts. Top: shaded.', [
        S('Count all the parts', cutsq(HV, N4), '“4 equal parts. The **4** goes at the bottom.”'),
        S('Count the shaded part', cutsq(HV, shade=ONE), '“**1** part is shaded. That is the 1 on top.”'),
        S('Write it and name it', FC((1, 4, '1/4')), '“1 of 4 equal parts: **1/4**, **one fourth**.”')], (_f, '1/3', '1/1'), use='a paper square in 4 parts'),
    W('Circled one half', 'Calls every part a half', 'Thinks that any part of a shape is a half. A half is 1 of **2** equal parts. Here there are 4.', 'The name comes from how many parts.', [
        S('Count the parts', cutsq(HV, N4), '“How many equal parts? **4**. So it is not a half.”'),
        S('Match name and parts', FC((1, 2, 'half'), (1, 3, 'third'), (1, 4, 'fourth')), '“2 parts: half. 3 parts: third. 4 parts: **fourth**.”'),
        S('Write it and name it', FR((1, 4, 'one fourth')), '“1 of 4 equal parts: **1/4**, **one fourth**.”')], ('Draw 3 equal parts. Shade 1. What is its name?', 'one third', 'one half'), use='a paper square in 4 parts')])]

_q = 'Find 3/4 of 16.'
CO28 = '28 counters, 4 plates'
D['g1-find-three-quarters'] = [Q('3/4 of 28 = 21', '21', [
    W('7', 'Found only 1 fourth', 'Found 1 group: **28 ÷ 4 = 7**, and stopped. That is 1 fourth. We need 3 fourths.', '1 fourth is 7. Take 3 of them.', [
        S('Find 1 fourth', bars(4, 7, '28', on=1), '“4 equal groups. 1 group is 1 fourth. It has 7.”'),
        S('Take 3 groups', bars(4, 7, '28', on=3), '“**3** fourths is 3 groups. Color 3.”'),
        S('Count them', OB((7, 'c', 'r', '7'), (7, 'c', 'r', '14'), (7, 'c', 'r', '21')), '“7, 14, 21. 3/4 of 28 is **21**.”')], (_q, '12', '4'), use=CO28),
    W('25', 'Took away 3', 'Took away 3 counters: **28 − 3 = 25**. The 3 means 3 **groups**, not 3 counters.', 'Make 4 groups. Then take 3 groups.', [
        S('Read the 2 numbers', E('**3** groups', 'of the **4**'), '“The bottom 4: make 4 groups. The top 3: take 3 groups.”'),
        S('Make 4 equal groups', G(7, 7, 7, 7, c='r', w='7'), '“28 in 4 groups is **7** in each.”'),
        S('Take 3 groups', bars(4, 7, '28', on=3), '“3 groups of 7: 7, 14, 21. 3/4 of 28 is **21**.”')], (_q, '12', '13'), use=CO28),
    W('3', 'Counted groups, not counters', 'Took 3 groups. Then wrote how many **groups**, not how many counters are in them.', 'Count the counters in the 3 groups.', [
        S('Take 3 groups', bars(4, 7, '28', on=3), '“I color 3 groups. Good. What is in them?”'),
        S('Look inside', G(7, 7, 7, c='r', w=['7', '14', '21']), '“7 in each group. Count the **counters**: 7, 14, 21.”'),
        S('Add to check', E('7 + 7 + 7 = **21**'), '“3 groups of 7. 3/4 of 28 is **21**.”')], (_q, '12', '3'), use=CO28)])]

# ================================================================ time
_p, _l, _s = 'Show 5:15 on a clock. Quarter past what?', 'Show quarter to 7. Where is the long hand?', 'Show quarter to 7. Where is the short hand?'
D['g1-quarter-past-and-quarter-to'] = [Q('A: quarter past 10. B: quarter to 3', 'A: 10. B: long hand on 9', [
    W('Quarter past 3', 'Read the long hand as the hour', 'On clock A, read the **3** next to the long hand. The hour is at the short hand: 10.', 'The short hand shows the hour.', [
        S('Name the hands', CK((10, None, 'hour'), (None, 15, 'minutes')), '“The **short** hand is the hour. The **long** hand is the minutes.”'),
        S('Read the short hand', CK((10, 15), hi='h'), '“The short hand has just passed **10**. The hour is 10.”'),
        S('Read the long hand', CK((10, 15, 'past 10'), hi='m'), '“On 3 it is a quarter past. It is **quarter past 10**.”')], (_p, 'quarter past 5', 'quarter past 3'), use=CLOCK),
    W('Put long hand on 3', 'Drew quarter past', 'On clock B, put the long hand on 3. That is quarter **past**. Quarter **to** is on 9.', 'To: a quarter is left before 12.', [
        S('Compare past and to', CK((None, 15, 'quarter past'), (None, 45, 'quarter to')), '“Quarter past is on 3. Quarter **to** is on 9.”'),
        S('See what is left', CK((2, 45, 'now'), (3, 0, '3:00')), '“From 9 to 12 is 1 quarter. Then it is 3:00.”'),
        S('Draw both hands', CK((2, 45, 'quarter to 3'), hi='m'), '“**Long hand on 9**. Short hand almost at 3.”')], (_l, 'on 9', 'on 3'), use=CLOCK),
    W('Put short hand past 3', 'Showed quarter to 4', 'On clock B, the long hand is right. But the short hand is **after** 3. It is not 3:00 yet.', 'To 3: the short hand is before 3.', [
        S('Ask: is it 3:00 yet?', CK((2, 45, 'now'), (3, 0, '3:00')), '“Quarter **to** 3. 3:00 comes soon. It is not 3:00 yet.”'),
        S('Look at the short hand', CK((2, 45, 'to 3'), (3, 45, 'to 4'), hi='h'), '“Before 3 is quarter to **3**. After 3 is quarter to **4**.”'),
        S('Draw both hands', CK((2, 45, 'quarter to 3'), hi='h'), '“Long hand on 9. **Short hand almost at 3**.”')], (_s, 'a little before 7', 'past 7'), use=CLOCK)])]

_c = 'Show 4:40 on a clock. How many minutes to which hour?'
TO2 = CK((1, 50, 'now'), (2, 0, '2:00'))
D['g1-tell-the-time-to-5-minutes'] = [Q('A: 20 minutes past 11. B: 10 minutes to 2', 'A: 20 past 11. B: 10 to 2', [
    dict(past(11, 20, 'Show 5:10 on a clock. What time is it?', '10 minutes past 5', ('2 minutes past 5', '', ''), 4)[0], w='A: 4 past 11'),
    W('B: 10 to 1', 'Used the hour it passed', 'The minutes are right. But the short hand has **passed** 1. It is going to 2.', 'Minutes to: look at the next hour.', [
        S('Look at the short hand', CK((1, 50), hi='h'), '“It is between 1 and 2. Which number is **next**? 2.”'),
        S('See the next hour', TO2, '“Soon it is 2:00. The clock is going **to 2**, not to 1.”'),
        S('Say the time', TB(['minutes', 'to'], ['10', '2'], h=1, z=32, hi=[(1, 1)]), '“10 minutes before 2. It is **10 minutes to 2**.”')], (_c, '20 minutes to 5', '20 minutes to 4'), use=CLOCK),
    W('B: 50 to 2', 'Counted from 12 all the way', 'Counted 5, 10, 15 ... **50** from 12. That is minutes **past** 1. For minutes **to**, count what is left.', 'Count from the long hand up to 12.', [
        S('Find the long hand', CK((1, 50), hi='m'), '“The long hand is on 10. How far is it **to** 12?”'),
        S('Count what is left', NL(45, 60, 5, t=[(45, '9'), (50, '10'), (55, '11'), (60, '12')], j=[(50, 55, '5'), (55, 60, '5')]), '“From 10 to 11 is 5. From 11 to 12 is 5. That is **10**.”'),
        S('Say the time', TO2, '“10 minutes are left. It is **10 minutes to 2**.”')], (_c, '20 minutes to 5', '40 minutes to 5'), use=CLOCK)])]

_h = 'How many times does 4 o’clock come in 1 day?'
AMPM = DAY((7, 'morning', 'r'), (19, 'night', 'r'))
D['g1-hours-in-a-day'] = [g1_2.D['g1-hours-in-a-day'][0], Q('7 o’clock comes 2 times in 1 day', '2 times', [
    W('1', 'Counted only 1 time', 'Thought of 7 in the morning only. There is a 7 at night too.', 'Morning and night: 2 times.', [
        S('Find 7 in the morning', DAY((7, 'morning', 'r')), '“We get up. It is 7 o’clock in the **morning**. 1 time.”'),
        S('Find 7 at night', AMPM, '“The day goes on. It is 7 o’clock at **night**. 2 times.”'),
        S('Look at the clock', CK((7, 0, 'morning'), (7, 0, 'night')), '“The clock looks the same. 7 o’clock comes **2 times** in 1 day.”')], (_h, '2 times', '1 time'), use='a clock with hands that turn')], short='7 o’clock')]

# ================================================================ data
CH = TB(['Shape', 'Total'], ['square', '9'], ['circle', '6'], h=1)
NINE = MM((TY(9), 'square: 9'), (TY(6), 'circle: 6'), v=1)
D['g1-make-tally-charts'] = [Q('Square: 9. Circle: 6', 'square 9, circle 6', [
    W('Drew 9 single marks', 'No gates', 'Drew 9 marks in a row. The number is right, but it is slow to count.', 'Mark number 5 goes across. That makes a gate.', [
        S('Count 9 as 5 and 4', OB((9, 'sq', 'b'), per=5), '“5, 6, 7, 8, **9**. A five is fast to count.”'),
        S('Make 1 gate', TY(5), '“1, 2, 3, 4. Number **5** goes across.”'),
        S('Show 9 and 6', NINE, '“9 is **1 gate and 4 marks**. 6 is **1 gate and 1 mark**.”')], ('Show 8 with tally marks.', '1 gate and 3 marks', '8 marks in a row'), use='craft sticks'),
    W('Drew 5 up, 1 across', '6 marks in a gate', 'Drew 5 marks and then 1 across. That gate is **6**, not 5.', '4 marks up, then 1 across. That is 5.', [
        S('Draw 4 marks', TY(4), '“1, 2, 3, 4. Now **stop**.”'),
        S('Number 5 goes across', TY(5), '“The line across is number **5**. A gate is 5.”'),
        S('Show 9 and 6', NINE, '“9 is **1 gate and 4 marks**. 6 is **1 gate and 1 mark**.”')], ('Show 7 with tally marks.', '1 gate and 2 marks', '5 up, 1 across, 1 more'), use='craft sticks'),
    W('Square: 15', 'Counted all the shapes', 'Counted the squares and the circles together: 9 + 6 = 15. Each row is for 1 shape.', '1 row, 1 shape. Cross out each one.', [
        S('Find 1 shape', SH('square', dict(t='circle', x=1), 'square', per=3), '“This row says **square**. I do not count the circles.”'),
        S('Count one kind at a time', OB((9, 'sq', 'b'), (6, 'c', 'y'), num=1), '“Squares: 9. Now the circles: 6. Cross out each one.”'),
        S('Write the totals', CH, '“Square: **9**. Circle: **6**.”')], ('Draw 4 stars and 3 dots. How many stars?', '4', '7'), use='squares and circles cut from paper')])]
