"""Kindergarten numbers to 20 and to 50: the wrong answers of the exits that goal_match changed."""
from kit import *
import k_1, k_3
from k_1 import NL, fr, track, towers, T10, hops, FR2, LINE, TRACK, CARDS, H15, E1020
from k_3 import P, hop, spot, CARS

D = {}
T = lambda a, b: [str(i) for i in range(a, b + 1)]

D['k-1-more-and-1-less'] = [Q('1 more than 18 is 19', '19', [
    W('17', 'Went back', 'Stepped back from 18. That is 1 less.', 'More: go to the big numbers.', [
        S('Find 18', track(T(16, 20), [2]), '“Finger on **18**.”'), S('Step on 1', track(T(16, 20), [3], [(2, 3, '1 more')]), '“**More**: we go this way.”'),
        S('Check with counters', fr('r' * 10, 'r' * 8 + 'y'), '“18 and 1 more. It is **19**.”')], ('What is 1 more than 12?', '13', '11'), use=TRACK)], short='1 more than 18'),
    Q('1 less than 16 is 15', '15', [
    W('17', 'Went on', 'Stepped on from 16. That is 1 more.', 'Less: go to the small numbers.', [
        S('Find 16', track(T(14, 18), [2]), '“Finger on **16**.”'), S('Step back 1', track(T(14, 18), [1], [(2, 1, '1 less')]), '“**Less**: we go this way.”'),
        S('Check with counters', fr('r' * 10, 'r' * 5), '“16, take 1 away. It is **15**.”')], ('What is 1 less than 13?', '12', '14'), use=TRACK),
    W('6', 'Took a full ten away', 'Took 1 from the 1 in 16. That 1 is 1 ten. We take 1 counter only.', 'Take 1 counter, not 1 frame.', [
        S('Show 16', fr('r' * 10, 'r' * 6), '“1 full frame and 6 more: **16**.”'), S('Take 1 counter', fr('r' * 10, 'r' * 5), '“Only **1** goes away.”'),
        S('Find it on the track', track(T(14, 18), [1], [(2, 1, '1 less')]), '“1 less than 16 is **15**.”')], ('What is 1 less than 18?', '17', '8'), use=FR2)], short='1 less than 16')]

D['k-use-a-number-line-to-20'] = [Q('The arrow points to 15. 1 more is 16', '15 and 16', [
    W('5 and 6', 'Started at 0', 'Counted the marks 1, 2, 3, 4, 5. But this line starts at 10.', 'Look at the start: 10.', [
        S('Read the start', NL(10, 20, 1, t=E1020, m=[(10, 'start', 'b')]), '“What number is here? **10**, not 0.”'), S('Count on from 10', NL(10, 20, 1, t=E1020, j=hops(10, 5)), '“11, 12, 13, 14, **15**.”'),
        S('Jump 1 more', NL(10, 20, 1, j=[(15, 16, '1 more')]), '“The arrow is at **15**. 1 more is **16**.”')], ('Line 10 to 20, only the ends have numbers. Point to 13. What is it?', '13', '3'), use=LINE),
    W('16 and 17', 'Counted the start mark', 'Said 11 at the first mark. But that mark is 10.', 'Say 10 at the first mark.', [
        S('Touch the first mark', NL(10, 20, 1, t=E1020, m=[(10, 'start', 'b')]), '“This is **10**. I do not say 11.”'), S('Count the hops', NL(10, 20, 1, t=E1020, j=hops(10, 5)), '“11, 12, 13, 14, **15**.”'),
        S('Jump 1 more', NL(10, 20, 1, j=[(15, 16, '1 more')]), '“The arrow is at **15**. 1 more is **16**.”')], ('Line 10 to 20, only the ends have numbers. Point to 14. What is it?', '14', '15'), use=LINE),
    W('15 and 14', 'Jumped back', 'Found 15. Then jumped back. That is 1 less.', '1 more is a jump forward.', [
        S('Find the arrow', NL(10, 20, 1, m=[(15, '15', 'r')]), '“The arrow is at **15**. Good.”'), S('Jump forward', NL(10, 20, 1, j=[(15, 16, '1 more')]), '“**More**: the numbers get bigger. I go this way.”'),
        S('Check with counters', fr('r' * 10, 'r' * 5 + 'y'), '“15 and 1 more is **16**.”')], ('What is 1 more than 17?', '18', '16'), use=LINE)])]

D['k-estimate-on-a-number-line-to-20'] = [Q('An arrow for 14, just before 15', 'just before halfway', [
    W('Drew it after halfway', 'Did not use halfway', 'Put 14 on the side of 20. Halfway is 15, and 14 comes before 15.', 'Halfway is 15. 14 is before it.', [
        S('Find halfway', NL(10, 20, 5, t=H15), '“10 here. 20 here. Halfway is **15**.”'), S('Say before or after', track(T(13, 16), [1], [(2, 1, 'before')]), '“14, 15. 14 is **before** 15.”'),
        S('Draw the arrow', NL(10, 20, 5, t=H15, m=[(14, '14', 'r')]), '“Just before halfway: **14** goes here.”')], ('Draw a 10 to 20 line. Does 12 go before or after halfway?', 'Before', 'After'), use=LINE),
    W('Drew it next to 10', 'Did not look how far', '14 goes before halfway. But it is close to 15, not close to 10.', '14 is only 1 hop from 15.', [
        S('Hop 5 from 10', NL(10, 20, 1, t=H15, j=hops(10, 5)), '“11, 12, 13, 14, **15**. This is halfway.”'), S('Go back 1 hop', NL(10, 20, 1, t=H15, j=[(15, 14, '14')]), '“14 is only **1 hop** before halfway.”'),
        S('Draw the arrow', NL(10, 20, 5, t=H15, m=[(14, '14', 'r')]), '“Close to 15: **14** goes here.”')], ('Draw a 10 to 20 line. Is 13 closer to 10 or to 15?', '15', '10'), use=LINE)])]

D['k-order-numbers-to-20'] = [Q('14, 18, 20 and 20, 18, 14', '14, 18, 20 and 20, 18, 14', [
    W('18, 14, 20', 'Copied the cards', 'Wrote the numbers as they are on the page.', 'Which is the smallest?', [
        S('Make 3 towers', towers((18, '18', 'r'), (14, '14'), (20, '20')), '“Down, then **up**. This is not in order.”'), S('Swap 18 and 14', towers((14, '14', 'y'), (18, '18'), (20, '20')), '“14 is the smallest. It goes **first**.”'),
        S('Turn the row around', towers((20, '20', 'y'), (18, '18'), (14, '14')), '“**14, 18, 20**. Greatest first: **20, 18, 14**.”')], ('Put in order, smallest first: 15, 12, 17.', '12, 15, 17', '15, 12, 17'), use=CARDS),
    W('20, 14, 18', 'Looked at the ones only', 'Saw 0, 4 and 8 ones. But 20 has 2 tens, so it is the greatest.', 'Look at the tens first.', [
        S('Show the 3 numbers', MM((B(20), '20'), (B(14), '14'), (B(18), '18')), '“Which one has **2 tens**? 20.”'), S('Put 20 last', towers((14, '14'), (18, '18'), (20, '20', 'y')), '“2 tens is the most. **20** is the greatest.”'),
        S('Turn the row around', towers((20, '20', 'y'), (18, '18'), (14, '14')), '“**14, 18, 20**. Greatest first: **20, 18, 14**.”')], ('Put in order, smallest first: 16, 20, 13.', '13, 16, 20', '20, 13, 16'), use=BLOCKS),
    W('14, 18, 20 two times', 'Did not turn it around', 'Smallest first is right. But greatest first starts with 20.', 'Greatest first starts with 20.', [
        S('Read smallest first', NL(13, 20, 1, m=[(14, 'start', 'r'), (18, '18', 'b'), (20, '20', 'b')]), '“We go up: 14, 18, 20.”'), S('Start at the greatest', NL(13, 20, 1, m=[(14, '14', 'b'), (18, '18', 'b'), (20, 'start', 'r')]), '“Now start here. Go **back**.”'),
        S('Write greatest first', track(['20', '18', '14']), '“**20, 18, 14**.”')], ('Put in order, greatest first: 11, 17, 14.', '17, 14, 11', '11, 14, 17'), use=CARDS)])]

_c, _x = 'mmmm......|nnnnnnnnnn', dict(lab=['Mo', 'Ali'], c=36)
_n = {8 + i: str(i + 1) for i in range(6)}
D['k-subtraction-finding-the-difference'] = [Q('10 cars and 4 cars: 6 more', '6', [
    W('14', 'Added 4 and 10', 'Counted all the cars together: **4 + 10 = 14**.', 'How many more: match, then count the rest.', [
        S('Put the cars in 2 lines', P('mmmm|nnnnnnnnnn', **_x), '“Who has more? **Ali**.”'), S('Look past the ones that match', P(_c, hi=(8, 14), **_x), '“4 here, 4 here. Same. Look at the **extra** cars.”'),
        S('Count the extra cars', P(_c, w=_n, hi=(8, 14), **_x), '“1, 2, 3, 4, 5, 6. Ali has **6** more.”')], ('Mo has 3 cubes. Ali has 8. How many more has Ali?', '5', '11'), use=CARS),
    W('10', 'Counted all of Ali’s cars', 'Ali has 10 cars. But 4 of them match Mo’s cars.', '“More” is only the extra cars.', [
        S('Count Ali’s cars', P('nnnnnnnnnn', 1, c=36), '“Ali **has** 10. How many **more** than Mo?”'), S('Match the cars', OB((4, 'sq', 'r', 'Mo'), (10, 'sq', 'b', 'Ali'), match=1, z=24), '“These cars have a partner.”'),
        S('Count the cars with no partner', P(_c, w=_n, hi=(8, 14), **_x), '“1, 2, 3, 4, 5, 6. Ali has **6** more.”')], ('Mo has 3 cubes. Ali has 8. How many more has Ali?', '5', '8'), use=CARS),
    W('7', 'Counted the 4 too', 'Counted on from 4 but said 1 at the 4: 4, 5, 6, 7, 8, 9, 10.', 'Start at 4. Say 1 when you land on 5.', [
        S('Start at 4', spot(4, 'Mo'), '“Mo has 4. I start here.”'), S('Jump to 10', hop(4, 10), '“1, 2, 3, 4, 5, **6** jumps.”'),
        S('Check with the cars', P(_c, hi=(8, 14), **_x), '“6 extra cars. Ali has **6** more.”')], ('Mo has 3 cubes. Ali has 8. How many more has Ali?', '5', '6'), use='a number line')])]

CN = '9 counters in 2 colors'
D['k-related-facts'] = [Q('4 facts for 7, 2 and 9', '2 + 7 = 9 and 9 − 2 = 7', [
    W('2 − 9', 'Did not start with the whole', 'Started the minus fact with a part. We cannot take 9 from 2 counters.', 'Minus: start with the whole, 9.', [
        S('Put out 2. Take away 9?', P('bb', 1), '“I have only 2. Can I take away 9?” (No)'), S('Start with all 9', P('rrrrr|rrbb'), '“**9** is the whole. We start with 9.”'),
        S('Take away the 2', P('rrrrr|rrbb', x=2), '“How many are left? **9 − 2 = 7**.”')], ('The whole is 5. The parts are 4 and 1. How does a minus fact start?', '5 −', '1 −'), show=1, use=CN),
    W('9 + 2', 'Used the whole as a part', 'Added the 9. But 9 is the whole. The parts are 7 and 2.', 'Add the 2 parts: 7 and 2.', [
        S('Find the whole and the parts', PW(9, 7, 2, hi='w'), '“**9** is all of them. 7 and 2 are the parts.”'), S('Put the parts together', P('rrrrrrr bb', 1, c=36), '“7 and 2 make **9**.”'),
        S('Turn the parts around', P('bb rrrrrrr', 1, c=36), '“2 and 7. Still 9. **2 + 7 = 9**.”')], ('The whole is 6. The parts are 4 and 2. What do we add?', '4 and 2', '6 and 2'), use=CN),
    W('7 + 2 = 9 again', 'Wrote the same fact 2 times', 'It is true, but it is the same fact. We turn the parts around to make a new one.', 'Turn the parts around.', [
        S('Show 7 and 2', P('rrrrrrr bb', 1, c=36), '“This is 7 + 2 = 9. We have this one.”'), S('Turn it around', P('bb rrrrrrr', 1, c=36), '“Now **2** is first.”'),
        S('Say the new fact', E('7 + 2 = 9', '2 + 7 = 9'), '“A new fact: **2 + 7 = 9**.”')], ('3 + 1 = 4. Write the other add fact.', '1 + 3 = 4', '3 + 1 = 4'), use=CN)])]

D['k-count-from-20-to-50'] = [Q('Forward: 47, 48, then 49, 50', '49 and 50', [
    W('49 and 410', 'Said forty-ten', 'After forty-nine said “forty-ten” and wrote 410. After 49 comes a new ten: 50.', 'After 49 comes 50.', [
        S('Show 49', B(49), '“4 tens and 9 ones.”'), S('Add 1 more', B(50, n={'t': 1}), '“9 ones and 1 more make a new ten. **5 tens**.”'),
        S('Fill the track', track(T(47, 50), [2, 3], [(2, 3, '')]), '“47, 48, **49, 50**.”')], ('What comes after 29?', '30', '210'), use=BLOCKS)], short='Forward'),
    Q('Backward: 42, 41, then 40, 39', '40 and 39', [
    W('40 and 41', 'Turned around at 40', 'Counted back to 40. Then went forward again.', 'Keep going back: 40, 39.', [
        S('Count back to 40', track(['42', '41', '40', '?'], [2], [(0, 1, '−1'), (1, 2, '−1')]), '“42, 41, **40**. Keep going the same way.”'), S('Take 1 more away', NL(38, 42, 1, j=[(42, 41, ''), (41, 40, ''), (40, 39, '39')]), '“1 less than 40 is **39**.”'),
        S('Fill the track', track(['42', '41', '40', '39'], [2, 3]), '“42, 41, **40, 39**.”')], ('Count back: 32, 31, 30, _.', '29', '31'), use=TRACK),
    W('40 and 49', 'Stayed in the forties', 'Knows a 9 comes next. But 1 less than 40 has only 3 tens: 39.', 'Before 40 come the thirties.', [
        S('Show 40', B(40), '“4 tens. No ones.”'), S('Take 1 away', B(39), '“Exchange 1 ten for 10 ones. Take 1: **3 tens** and 9 ones.”'),
        S('Fill the track', track(['42', '41', '40', '39'], [2, 3]), '“42, 41, **40, 39**.”')], ('What is just before 30?', '29', '39'), use=BLOCKS)], short='Backward')]

OUT = '28 cubes or sticks'
st = lambda n, ring=0, w=None: P('|'.join('*' * min(10, n - i) for i in range(0, n, 10)), c=30, ring=[(k, 0, 10) for k in range(ring)], w=w)
D['k-count-by-making-groups-of-tens'] = [Q('2 tens and 8 ones: 28', '28', [
    W('10', 'Added 2 and 8', 'Counted each group of ten as 1: **2 + 8 = 10**.', '1 group is 10 stars.', [
        S('Look in 1 group', st(10, 1), '“How many are in the ring? **10**, not 1.”'), S('Count the groups in 10s', st(20, 2, {9: '10', 19: '20'}), '“10, **20**.”'),
        S('Count on the 8', st(28, 2, {9: '10', 19: '20', **{20 + i: str(21 + i) for i in range(8)}}), '“20 ... 21, 22, 23, 24, 25, 26, 27, **28**.”')], ('Make 2 tens and 5 ones with sticks. How many?', '25', '7'), use=OUT),
    W('82', 'Swapped tens and ones', 'Wrote the 8 ones first. 82 is 8 tens and 2 ones.', 'The tens go first.', [
        S('Count the rings', st(28, 2), '“**2** rings. **8** are left.”'), S('Write the tens first', V(['2', '8'], hi=0), '“2 tens, then 8 ones.”'),
        S('Check with blocks', MM((B(28), '28'), (B(82), '82')), '“2 tens and 8 ones is **28**.”')], ('Make 4 tens and 1 one with sticks. How many?', '41', '14'), use=OUT),
    W('20', 'Forgot the 8 left over', 'Counted the 2 groups and stopped. 8 stars are not in a group.', 'Count the ones outside too.', [
        S('Count the groups', st(20, 2, {9: '10', 19: '20'}), '“10, **20**. Are we done?”'), S('Look for more', st(28, 2), '“No! **8** are left.”'),
        S('Count on', NL(18, 28, 1, j=hops(20, 8), W=290), '“20 ... 21, 22, 23, 24, 25, 26, 27, **28**.”')], ('Put out 23 sticks. Make tens. How many in all?', '23', '20'), use=OUT)])]

D['k-partition-into-tens-and-ones'] = [Q('37 is 30 and 7', '30 and 7', [
    W('3 and 7', 'Wrote 3, not 30', 'Wrote the digits in the circles. But the 3 is 3 tens, so that part is 30.', '3 tens is 30.', [
        S('Make 37', B(37), '“3 tens and 7 ones.”'), S('Count the tens', T10(3), '“10, 20, **30**. 3 tens is 30.”'),
        S('Fill the circles', PW(37, 30, 7), '“37 is **30** and **7**.”')], ('Break apart 42.', '40 and 2', '4 and 2'), use=BLOCKS),
    W('70 and 3', 'Swapped tens and ones', 'Made 7 tens and 3 ones. That is 73, not 37.', 'The first digit is the tens.', [
        S('Look at 37 and 73', MM((B(37), '37'), (B(73), '73')), '“37 has **3** tens. 73 has 7 tens.”'), S('Pull 37 apart', MM((B(30), '30'), (B(7), '7')), '“3 tens here. 7 ones here.”'),
        S('Fill the circles', PW(37, 30, 7), '“37 is **30** and **7**.”')], ('Break apart 26.', '20 and 6', '60 and 2'), use=BLOCKS)])]
