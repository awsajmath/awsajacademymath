from kit import *
import g4_1, g4_2, g4_3, g4_4
from g4_3 import hops, tl, CLOCK, seats
from g4_2 import RS

D = {}
RULER = 'a ruler with inches and cm'
IC = lambda n: TB(['inches', '2', '4', '6', '8', '10', '12', '14'][:n + 1], ['cm', '5', '10', '15', '20', '25', '30', '35'][:n + 1], hi=[(None, n)])
D['g4-convert-between-metric-and-imperial-units'] = [Q('35 cm is about 14 inches', '14', [
    W('87.5', 'Multiplied by 2.5', 'Did **35 × 2.5 = 87.5**. That is for inches to cm. An inch is longer than a cm, so we need fewer.', 'cm to inches: the number gets smaller.', [
        S('Compare 1 inch and 1 cm', LB(('1 inch', 5, 'b', '2.5 cm'), ('1 cm', 2, 'y')), '“Which is longer?” (An inch) “So we need **fewer** inches than cm.”'),
        S('Count the 5s in 35 cm', hops(5, 7), '“2 inches is about 5 cm. How many 5s are in 35?” (**7**)'),
        S('Count in 2s', IC(7), '“7 groups of 2 inches: 7 × 2 = 14. About **14 inches**.”')],
        ('40 cm is about ? inches', '16', '100'), use=RULER),
    W('7', 'Stopped at 7 jumps', 'Counted **35 ÷ 5 = 7** and stopped. But each 5 cm is 2 inches, not 1 inch.', 'Each jump of 5 cm is 2 inches.', [
        S('Show 1 jump', BM([(1, '1 inch', 'b'), (1, '1 inch', 'b')], top='5 cm'), '“1 inch is about 2.5 cm. So 5 cm is **2** inches.”'),
        S('Show 7 jumps', BM([(1, '2', 'b')] * 7, top='35 cm'), '“35 cm is 7 parts of 5 cm. Each part is **2 inches**.”'),
        S('Count the inches', IC(7), '“2, 4, 6, 8, 10, 12, 14. 35 cm is about **14 inches**.”')],
        ('40 cm is about ? inches', '16', '8'), use=RULER)], short='cm to inches'),
    g4_3.D['g4-convert-between-metric-and-imperial-units'][1]]

D['g4-estimate-capacity'] = [Q('Half full with 350 mL, so it holds about 700 mL', '700', [
    W('350', 'Gave what is inside', '350 mL is the water **inside**. Capacity is how much the pitcher holds when it is **full**.', 'Capacity: how much when full.', [
        S('Look at the pitcher', JG((350, 700, '350 mL')), '“350 mL is in it. Can it hold more?” (Yes)'),
        S('Fill it up', JG((350, 700, 'half'), (700, 700, 'full')), '“It is half full. The other half is 350 mL too.”'),
        S('Add the 2 halves', BM([(1, '350', 'b'), (1, '350')], top='700 mL'), '“350 + 350 = 700. The capacity is about **700 mL**.”')],
        ('A jar is half full with 400 mL. What is its capacity?', '800 mL', '400 mL'), use='water and a clear pitcher'),
    W('1,400', 'Saw a quarter, not a half', 'Did **4 × 350 = 1,400**. That is for a quarter full. This pitcher is half full.', 'Look first: how many parts fill it? 2.', [
        S('Compare the 2 pictures', JG((1, 4, 'quarter'), (2, 4, 'half')), '“Which one looks like our pitcher?” (The half)'),
        S('Count the parts', BM([(1, '350', 'b'), (1, '?')], top='full pitcher'), '“The water is 1 of **2** equal parts.”'),
        S('Add the 2 parts', BM([(1, '350', 'b'), (1, '350')], top='700 mL'), '“350 + 350 = 700. The capacity is about **700 mL**.”')],
        ('A jar is half full with 200 mL. What is its capacity?', '400 mL', '800 mL'), use='water and a clear pitcher')], short='Pitcher: look how full'),
    g4_4.D['g4-estimate-capacity'][1]]

D['g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds'] = [Q('9 feet = 108 inches, 5 pounds = 80 ounces', '108 and 80', [
    W('21', 'Added 12', 'Added for 9 feet: **9 + 12 = 21**. But every foot has 12 inches, so we multiply.', '9 groups of 12, not 9 and 12.', [
        S('Show 1 foot, then 2', hops(12, 2), '“1 foot is 12 inches. 2 feet is **24** inches. That is more than 21 already.”'),
        S('Every foot gives 12 more', BM([(1, '12', 'y')] * 9, top='9 feet'), '“9 feet is **9 groups of 12**.”'),
        S('Write it in the table', TB(['feet', '1', '9'], ['inches', '12', '108'], hi=[(1, 2)]), '“9 × 12 = 108. **9 feet = 108 inches**”')],
        ('11 feet = ? inches', '132', '23'), use='a 1 foot ruler'),
    W('90', 'Used 10 inches', 'Used 10 inches in a foot: **9 × 10 = 90**. But 1 foot is 12 inches.', '1 foot is 12 inches, not 10.', [
        S('Look at 1 foot', RL(12, (0, 12), u='in', w='1 foot'), '“Read the last number on the ruler. 1 foot is **12** inches.”'),
        S('Split 12 into 10 and 2', GM([10, 2], [9], [[90, 18]]), '“9 × 10 = 90. I still need 9 × 2 = **18**.”'),
        S('Add the 2 parts', BM([(1, '12', 'y')] * 9, top='108 inches'), '“90 + 18 = 108. **9 feet = 108 inches**”')],
        ('11 feet = ? inches', '132', '110'), use='a 1 foot ruler'),
    W('60', 'Used 12 ounces', 'Used the number for feet on 5 pounds: **5 × 12 = 60**. But 1 pound is 16 ounces.', 'Feet use 12. Pounds use 16.', [
        S('Match unit and number', TB(['1 foot', '12 inches'], ['1 pound', '16 ounces'], hi=[(1, None)]), '“Feet and inches: 12. Pounds and ounces: **16**.”'),
        S('Make 5 pounds', BM([(1, '16', 'b')] * 5, top='5 pounds'), '“5 pounds. Each pound is 16 ounces.”'),
        S('Count in 16s', hops(16, 5), '“16, 32, 48, 64, 80. **5 pounds = 80 ounces**. And 9 feet = 108 inches.”')],
        ('10 pounds = ? ounces', '160', '120'), use='the table of units')])]

D['g4-measurement-word-problems-distance-time-mass-money-and-capacity'] = [g4_3.D['g4-measurement-word-problems-distance-time-mass-money-and-capacity'][0],
    Q('8:20 and 1 hour 35 minutes is 9:55', '9:55 a.m.', [
    W('8:55', 'Forgot the hour', 'Added only 35 minutes to 8:20. The trip is 1 hour **and** 35 minutes long.', '2 jumps: the minutes and the hour.', [
        S('Say how long it is', BM([(35, '35 min', 'y'), (60, '1 hour', 'b')], top='the trip'), '“The time has **2** parts: 1 hour and 35 minutes.”'),
        S('Jump the minutes, then 1 hour', tl(['8:20', '8:55', '9:55'], ['35 min', '1 hour'], [1, 1.6]), '“35 minutes after 8:20 is **8:55**. Then 1 hour more.”'),
        S('Read the clock', CK((9, 55, '9:55')), '“20 + 35 = 55. The trip ends at **9:55 a.m.**”')],
        ('Start 3:10. It is 1 hour 25 minutes long. End?', '4:35', '3:35'), use=CLOCK),
    W('9:20', 'Forgot the minutes', 'Jumped 1 hour to 9:20 and stopped. There are 35 more minutes.', 'Jump the minutes first, then the hour.', [
        S('Jump 35 minutes', CK((8, 20, '8:20'), (8, 55, '8:55'), hi='m'), '“20 + 35 = **55**. It is 8:55. Is the trip over?” (No)'),
        S('Jump 1 hour more', tl(['8:20', '8:55', '9:55'], ['35 min', '1 hour'], [1, 1.6]), '“1 hour after 8:55 is **9:55**.”'),
        S('Read the clock', CK((9, 55, '9:55')), '“The trip ends at **9:55 a.m.**”')],
        ('Start 3:10. It is 1 hour 25 minutes long. End?', '4:35', '4:10'), use=CLOCK)], short='The end time')]

BOXES = lambda n, w='7': [(1, w, 'b')] * n
D['g4-multi-step-word-problems-divide-and-interpret-the-remainder'] = [Q('59 ÷ 7 = 8 r 3: 8 full boxes, 9 for all', '8 full, 9 for all', [
    W('8 and 8', 'Dropped it both times', '8 full boxes is right. But 8 boxes hold **8 × 7 = 56** books. 3 books have no box.', 'All the books: the last 3 need a box.', [
        S('Fill 8 boxes', BM(BOXES(8), top='56 books'), '“8 × 7 = 56. That is 8 **full** boxes.”'),
        S('Find the last 3 books', BM(BOXES(8) + [(.6, '3', 'y')], top='59 books'), '“59 − 56 = 3. Are **all** the books in a box?” (No)'),
        S('Give them 1 more box', TB(['full boxes', '8'], ['boxes for all', '9'], hi=[(1, None)]), '“8 + 1 = 9. 8 full boxes, and **9 boxes** for all 59 books.”')],
        ('30 books, 8 in a box. Full boxes? For all?', '3 and 4', '3 and 3'), show=1, use='counters and cups'),
    W('9 and 9', 'Rounded up both times', '9 boxes for all is right. But the last box has only 3 books. It is not **full**.', 'Full means 7 books in the box.', [
        S('Look at the last box', BM([(3, '3', 'y'), (4, 'empty', 'w')], top='box 9'), '“3 books are in it. Is this box full?” (No)'),
        S('Count only the full boxes', BM(BOXES(8) + [(.6, '3', 'y')], top='59 books'), '“Count the boxes with **7**: 1, 2, 3, 4, 5, 6, 7, 8.”'),
        S('Answer both questions', TB(['full boxes', '8'], ['boxes for all', '9'], hi=[(0, None)]), '“**8** full boxes. **9** boxes for all the books.”')],
        ('30 books, 8 in a box. Full boxes? For all?', '3 and 4', '4 and 4'), use='counters and cups'),
    W('8 and 11', 'Added the remainder', 'Added **8 + 3 = 11** for all the books. But 3 is books, not boxes.', '3 books fit in 1 box, not in 3 boxes.', [
        S('Say what each number is', TB(['8', 'full boxes'], ['r 3', 'books left'], hi=[(1, None)]), '“The remainder is 3 **books**.”'),
        S('How many boxes for 3 books?', BM([(3, '3', 'y'), (4, 'empty', 'w')], top='1 more box'), '“3 books fit in **1** box.”'),
        S('Add 1 box', TB(['full boxes', '8'], ['boxes for all', '9'], hi=[(1, None)]), '“8 + 1 = 9. 8 full boxes, and **9 boxes** for all 59 books.”')],
        ('30 books, 8 in a box. Full boxes? For all?', '3 and 4', '3 and 9'), use='counters and cups')])]

AM = g4_1.AM
D['g4-divide-with-an-area-model'] = [Q('87 ÷ 3 = 29', '29', [
    W('Started with 30', '3 × 30 is more than 87', 'Started with **3 × 30 = 90**. That is more than 87, so 30 groups do not fit.', 'Try 10, 20, 30. Stop before 87.', [
        S('Try the tens', TB(['3 × 10', '30'], ['3 × 20', '60'], ['3 × 30', '90'], hi=[(1, None)]), '“Which is the biggest that fits in 87? **60**. 90 is too much.”'),
        S('Take away 60', AM(3, 60, 27, top=[20, '?']), '“87 − 60 = 27. **27** are left. Write it in the second box.”'),
        S('Divide what is left', AM(3, 60, 27, top=[20, 9]), '“27 ÷ 3 = 9. 20 + 9 = 29. **87 ÷ 3 = 29**”')],
        ('84 ÷ 3: do we start with 20 or 30?', '20', '30'), show=0, use='an area model'),
    W('20', 'Forgot the 27 left', 'Wrote 20 and stopped. **3 × 20 = 60**, so 27 are still left.', '87 − 60 = 27. Divide the 27 too.', [
        S('Show what is done', AM(3, 60, '?', top=[20, '?']), '“3 × 20 = 60. We need 87. How many are left?” (27)'),
        S('Divide the 27', AM(3, 60, 27, top=[20, 9]), '“27 ÷ 3 = **9**. Write 9 on top.”'),
        S('Add the top', PW('29', '20', '9', hi='w'), '“20 + 9 = 29. **87 ÷ 3 = 29**”')],
        ('84 ÷ 3 =', '28', '20'), use='an area model')], short='87 ÷ 3'),
    g4_1.D['g4-divide-with-an-area-model'][1]]

J40 = lambda n: hops(40, n)
_m = 'g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30'
D[_m] = [Q('70 × 60 = 4,200 and 320 ÷ 40 = 8', '4,200 and 8', [
    g4_1.D[_m][0]['wrong'][0],
    W('80', 'Kept a zero', 'Knew **32 ÷ 4 = 8**, then wrote a 0 on it for 320 ÷ 40. But 80 groups of 40 is 3,200.', '32 tens ÷ 4 tens is 8, not 8 tens.', [
        S('Write both in tens', TB(['320', '32 tens'], ['40', '4 tens']), '“320 is 32 **tens**. 40 is 4 **tens**.”'),
        S('Count the 40s', J40(8), '“How many 40s make 320? Count the jumps: **8**.”'),
        S('Check it', E('8 × 40 = 320', '320 ÷ 40 = **8**'), '“8 groups of 40 is 320. So 320 ÷ 40 = **8**. And 70 × 60 = 4,200.”')],
        ('240 ÷ 60 =', '4', '40'), use='ten counters'),
    W('280', 'Subtracted', 'Did **320 − 40 = 280**. The sign is ÷: how many groups of 40?', '÷ asks: how many 40s are in 320?', [
        S('Circle the sign', E('320 ((÷)) 40'), '“Divide. How many **groups** of 40 are in 320?”'),
        S('Count the 40s', J40(8), '“40, 80, 120, 160, 200, 240, 280, 320. That is **8** jumps.”'),
        S('Use the fact', TB(['32 ÷ 4', '8'], ['32 tens ÷ 4 tens', '8'], ['320 ÷ 40', '8'], hi=[(2, None)]), '“32 ÷ 4 = 8, so 320 ÷ 40 = **8**. And 70 × 60 = 4,200.”')],
        ('240 ÷ 60 =', '4', '180'), use='ten counters')])]

def TM(c='k', w=()): return LN((220, 60, 30, 60, c, 'r'), w=[(220, 36, 'T'), (70, 36, 'M'), *w], W=250, H=110)
D['g4-points-lines-line-segments-and-rays'] = [Q('1 endpoint at T, 1 arrow past M: ray TM', 'ray TM', [
    W('ray MT', 'Read from left to right', 'Wrote the letters from left to right. The name of a ray starts at its **endpoint**, T.', 'Endpoint letter first: T, then M.', [
        S('Find the endpoint', TM('k', [(220, 98, 'start')]), '“Where does the ray start?” (At **T**)'),
        S('Go along the ray', TM('r', [(220, 98, '1st'), (70, 98, '2nd')]), '“I put my finger on T. I go past **M** and on.”'),
        S('Write the name', E('ray **TM**'), '“T first, then M. It is **ray TM**.”')],
        ('A ray starts at K and goes left through B. Name?', 'ray KB', 'ray BK'), use='string and 2 sticky dots'),
    W('line TM', 'Saw an arrow, wrote line', 'Saw an arrow and picked line. A line has 2 arrows. This has only **1** arrow.', '1 arrow: ray. 2 arrows: line.', [
        S('Look at a line', LN((30, 60, 220, 60, 'k', 'a'), w=[(60, 98, 'arrow'), (190, 98, 'arrow')], W=250, H=110), '“A line goes on **both** ways. It has 2 arrows.”'),
        S('Look at our figure', TM('r', [(210, 98, 'stop'), (50, 98, 'arrow')]), '“How many arrows?” (**1**) “It stops at T.”'),
        S('Write the name', TB(['2 arrows', 'line'], ['1 arrow', 'ray TM'], ['0 arrows', 'line segment'], hi=[(1, None)]), '“1 endpoint and 1 arrow. It is **ray TM**.”')],
        ('A figure has 1 endpoint and 1 arrow. What is it?', 'a ray', 'a line'), use='string and 2 sticky dots')], short='Name the figure'),
    g4_2.D['g4-points-lines-line-segments-and-rays'][1]]
