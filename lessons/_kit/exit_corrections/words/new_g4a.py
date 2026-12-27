"""Grade 4, batch g4a of goal_match: the wrong answers of the changed exit tickets."""
from kit import *
import g4_1
from g4_1 import P, DC, CARDS, DISCS, LINE

D = {}
CH = 'a place value chart and counters'

# ---------------------------------------------------------------- numbers to 10,000
D['g4-numbers-to-10000'] = [Q('The chart shows 4,263. The 2 is worth 200', '4,263; 200', [
    W('2', 'Wrote the digit', 'Wrote the digit 2, not what it is worth. The 2 is in the hundreds place.', 'Say the place too: 2 hundreds is 200.', [
        S('Read the heading', P('4263', hi=1), '“The 2 is under H. H means **hundreds**.”'),
        S('Make 2 hundreds', B(200), '“100, **200**.” Point to each flat.'),
        S('Write the value', E('2 hundreds', '= **200**'), '“The digit is 2. Its value is **200**.”')],
        ('What is the value of the 3 in 5,318?', '300', '3'), use=BLOCKS),
    W('20', 'Counted the places wrong', 'Put the 2 in the tens place. It is one more place to the left, in the hundreds.', 'Name the places from the right.', [
        S('Start at the right', P('4263', hi=3), '“Point and say: ones, tens, **hundreds**, thousands.”'),
        S('Stop at the 2', P('4263', hi=1), '“The 2 is in the **hundreds**. The 6 is in the tens.”'),
        S('Break 263 apart', B(263), '“2 hundreds, 6 tens, 3 ones. The 2 is worth **200**.”')],
        ('What is the value of the 3 in 5,318?', '300', '30'), use=BLOCKS),
    W('4,236', 'Mixed up the tens and ones', 'Wrote 3 in the tens and 6 in the ones. The chart shows 6 tens and 3 ones.', 'Write the digits in the order of the chart.', [
        S('Make the number', DC((4, 1000), (2, 100), (6, 10), (3, 1), per=6), '“4 thousands, 2 hundreds, **6 tens**, 3 ones.”'),
        S('Write a digit in each column', P('4263', hi=2), '“How many tens? **6**. How many ones? 3.”'),
        S('Read the number', E('**4,263**'), '“Four thousand, two hundred **sixty-three**.”')],
        ('A chart has 5 Th, 3 H, 1 T, 8 O. What number?', '5,318', '5,381'), use=CH)])]

# ---------------------------------------------------------------- break apart in a different way
D['g4-partition-numbers-to-1000000'] = [g4_1.D['g4-partition-numbers-to-1000000'][0],
    Q('58,274 = 50,000 + 7,000 + 1,200 + 70 + 4', '1,200', [
    W('200', 'Forgot the exchange', 'Wrote 200 for the 2. But 8,000 is now 7,000. The other 1,000 is lost.', 'Exchange 1 thousand for 10 hundreds.', [
        S('Look at the thousands', P('58274', hi=1), '“There are 8 thousands. The slide has only **7,000**.”'),
        S('Exchange 1 thousand', DC((10, 100), (2, 100)), '“1 thousand is 10 hundreds. And 2 more: **12 hundreds**.”'),
        S('Check the parts', PW('8,200', '7,000', '1,200', hi=1), '“12 hundreds is **1,200**. 7,000 and 1,200 is 8,200.”')],
        ('46,350 = 45,000 + ? + 50', '1,300', '300'), use=DISCS),
    W('1,000', 'Forgot the 2 hundreds', 'Wrote only the 1 thousand that was missing. The 2 hundreds need a place too.', 'Add the 2 hundreds: 1,000 + 200.', [
        S('Find what is missing', PW('8,200', '7,000', '?', hi=1), '“8,200 is 7,000 and what?”'),
        S('Put 1,000 and 200 together', DC((1, 1000), (2, 100)), '“1 thousand and 2 hundreds is **1,200**.”'),
        S('Check the parts', E('50,000 + 7,000', '+ **1,200** + 70 + 4', '= 58,274'), '“Now all the parts make **58,274**.”')],
        ('46,350 = 45,000 + ? + 50', '1,300', '1,000'), use=DISCS)], short='58,274')]

# ---------------------------------------------------------------- number line
TT = [(700000, '700,000'), (800000, '800,000')]
N7 = lambda **o: NL(700000, 800000, 20000, **{'t': TT, **o})
hop = lambda n, w=None: [(700000 + 20000 * i, 720000 + 20000 * i, w or str(i + 1)) for i in range(n)]
D['g4-number-line-to-1000000'] = [Q('Red arrow: 760,000. 720,000 is the first mark', '760,000; first mark', [
    W('730,000', 'Counted in 10,000s', 'Counted 3 jumps of 10,000. But this line has only 5 intervals, not 10.', 'Find what 1 interval is worth first.', [
        S('Count the intervals', N7(j=hop(5)), '“1, 2, 3, 4, **5** intervals.”'),
        S('Share 100,000 into 5', BM([(1, '20,000', 'b'), (1, '20,000'), (1, '20,000', 'b'), (1, '20,000'), (1, '20,000', 'b')], top='100,000'), '“100,000 ÷ 5 = 20,000. Each interval is **20,000**.”'),
        S('Count on 3 intervals', N7(t=TT + [(760000, '760,000')], j=hop(3, '20,000')), '“720,000, 740,000, **760,000**.”')],
        ('A line from 300,000 to 400,000 has 5 equal spaces. What is mark 4?', '380,000', '340,000'), use=LINE),
    W('60,000', 'Started at 0', 'Counted on 3 jumps of 20,000 from 0. The line starts at 700,000.', 'Start at the first number: 700,000.', [
        S('Look at the start', N7(m=[(700000, 'start', 'r')]), '“Where does the line start? At **700,000**, not at 0.”'),
        S('Count on from 700,000', N7(t=TT + [(760000, '760,000')], j=hop(3, '20,000')), '“700,000, 720,000, 740,000, **760,000**.”'),
        S('Check', E('700,000 + 60,000', '= **760,000**'), '“The arrow is between 700,000 and 800,000. It is **760,000**.”')],
        ('A line from 300,000 to 400,000 has 5 equal spaces. What is mark 4?', '380,000', '80,000'), use=LINE),
    W('Drew 720,000 at mark 2', 'Counted marks as 10,000', 'Counted 710,000, 720,000. But 1 interval is 20,000, so mark 2 is 740,000.', '1 interval is 20,000: mark 1 is 720,000.', [
        S('Show 1 interval', N7(j=[(700000, 720000, '20,000')]), '“1 interval is **20,000**.”'),
        S('Write the marks', N7(t=[(700000, '700,000'), (740000, '740,000'), (800000, '800,000')], m=[(720000, '720,000', 'r')]), '“The first mark is **720,000**. The second is 740,000.”'),
        S('Draw the arrow', N7(m=[(720000, '720,000', 'r')]), '“700,000 + 20,000 = **720,000**. Draw the arrow at the first mark.”')],
        ('Draw 300,000 to 400,000 with 5 equal spaces. Which mark is 340,000?', 'mark 2', 'mark 4'), use=LINE)])]

# ---------------------------------------------------------------- compare
D['g4-compare-and-order-numbers-to-100000'] = [Q('48,532 > 48,352', '>', [
    W('<', 'Compared the tens', 'Looked at the tens, 3 and 5, and wrote <. The hundreds come first.', 'Start at the left.', [
        S('Line them up', P('48532', '48352'), '“4 and 4: same. 8 and 8: same.”'),
        S('Stop at the first difference', P('48532', '48352', hi=2), '“**5** hundreds and **3** hundreds. 5 is more. Stop here.”'),
        S('Write the sign', E('48,532 ((>)) 48,352'), '“The open side is next to the greater number.”')],
        ('27,841 and 27,481: write < or >.', '>', '<'), use='a place value chart'),
    W('=', 'Saw the same digits', 'Saw the same 5 digits. But the 5 and the 3 are in different places.', 'Compare the hundreds: 5 and 3.', [
        S('Line them up', P('48532', '48352', hi=2), '“The hundreds are not the same: 5 and 3.”'),
        S('Make the last 3 digits', MM((B(532), '532'), (B(352), '352'), v=1), '“Which is more, 532 or 352?” (**532**) Look at the hundreds only.'),
        S('Write the sign', E('48,532 ((>)) 48,352'), '“They are not equal. 48,532 is **greater**.”')],
        ('27,841 and 27,481: write <, > or =.', '>', '='), use=BLOCKS)], short='48,532 and 48,352'),
    g4_1.D['g4-compare-and-order-numbers-to-100000'][1]]
