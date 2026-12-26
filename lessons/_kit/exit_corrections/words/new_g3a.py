"""Grade 3, batch g3a of goal_match: the wrong answers of the changed exit tickets."""
from kit import *
import g3_4
from g3_4 import BN, gaps, ends, hops, NLT

D = {}
STR = 'fraction strips'

# ---------------------------------------------------------------- compare and order
D['g3-compare-and-order-non-unit-fractions'] = [Q('4/8 < 7/8. Order: 6/10, 6/8, 6/7', '<; 6/10, 6/8, 6/7', [
    W('6/7, 6/8, 6/10', 'Ordered the bottom numbers', 'Put 7, 8, 10 in order. But more equal parts in the whole means **smaller** parts.', 'More equal parts: each part is smaller.', [
        S('Show 1 part of each', FR((1, 7, '1/7'), (1, 8, '1/8', 'y'), (1, 10, '1/10', 'g')), '“Which part is the smallest? **1/10**.”'),
        S('Now show 6 parts of each', FR((6, 7, '6/7'), (6, 8, '6/8', 'y'), (6, 10, '6/10', 'g')), '“6 parts each. The tenths are the **shortest**.”'),
        S('Write the order', E('6/10 < 6/8 < 6/7'), '“Smallest to greatest: **6/10, 6/8, 6/7**.”')],
        ('Order from smallest to greatest: 3/4, 3/8, 3/6.', '3/8, 3/6, 3/4', '3/4, 3/6, 3/8'), use=STR),
    W('6/7, 6/10, 6/8', 'Copied the cards', 'Wrote the fractions as they are on the cards. They are not in order yet.', 'Find the smallest first. Write it first.', [
        S('Show the 3 fractions', FR((6, 7, '6/7'), (6, 10, '6/10', 'y'), (6, 8, '6/8', 'g')), '“Which one is the shortest? **6/10**.”'),
        S('Put the shortest first', FR((6, 10, '6/10', 'y'), (6, 8, '6/8', 'g'), (6, 7, '6/7')), '“Now they go from short to long.”'),
        S('Write the order', E('6/10 < 6/8 < 6/7'), '“Smallest to greatest: **6/10, 6/8, 6/7**.”')],
        ('Order from smallest to greatest: 2/3, 2/8, 2/4.', '2/8, 2/4, 2/3', '2/3, 2/8, 2/4'), use=STR),
    W('> for 4/8 and 7/8', 'Turned the sign the wrong way', 'Wrote the sign the wrong way. 4 parts is less than 7 parts of the same size.', 'Same size parts: fewer parts is less.', [
        S('Show both', FR((4, 8, '4/8'), (7, 8, '7/8', 'y')), '“Which one has more parts in color? **7/8**.”'),
        S('Open to the greater one', LN((200, 25, 40, 75, 'r'), (40, 75, 200, 125, 'r'), w=[(18, 82, '4/8'), (222, 82, '7/8')]), '“The big open side is next to the **greater** one.”'),
        S('Read it', E('4/8 (( < )) 7/8'), '“4/8 is less than 7/8.”')],
        ('Write < or > between 2/6 and 4/6.', '<', '>'), show=0, use=STR)])]


# ---------------------------------------------------------------- number line 0 to 1
SEV = lambda **o: NL(0, 1, 1 / 7, t=[(0, '0'), (1, '1')], **o)
D['g3-fractions-on-a-number-line'] = [Q('6 marks make 7 equal intervals of 1/7', '6 marks; 1/7', [
    W('1/6', 'Counted the marks', 'Counted the 6 marks between 0 and 1. But 6 marks make **7** spaces.', 'Count the spaces, not the marks.', [
        S('Draw a bar over the line', BM([(1, str(i + 1), 'y' if i in (0, 6) else 'b') for i in range(7)]), '“6 cuts make **7** parts. Count them.”'),
        S('Count the jumps', SEV(**hops(1 / 7, 7)), '“Jump from 0 to 1. 1, 2, 3, 4, 5, 6, **7** jumps.”'),
        S('Name 1 jump', SEV(j=[(0, 1 / 7, '1/7')]), '“7 equal jumps make 1. Each interval is **1/7**.”')],
        ('4 marks split a line from 0 to 1 into equal parts. What is 1 part?', '1/5', '1/4'), use='a number line and a strip of paper'),
    W('Drew 7 marks', 'Drew 1 mark for each part', 'Thinks 7 intervals need 7 marks. But 0 and 1 are the ends already, so **6** marks are enough.', '1 mark less than the number of intervals.', [
        S('Start with 2 intervals', NL(0, 1, .5, t=[(0, '0'), (1, '1')], j=[(0, .5, '1'), (.5, 1, '2')]), '“2 intervals. How many marks inside? **1**.”'),
        S('Fold a strip into 7 parts', FR((0, 7)), '“7 parts. Count the lines inside: **6**.”'),
        S('Count the marks', SEV(m=[(i / 7, str(i), 'r') for i in range(1, 7)]), '“**6** marks make 7 intervals. Each interval is 1/7.”')],
        ('You want 4 equal intervals from 0 to 1. How many marks do you draw?', '3', '4'), use='a strip of paper to fold'),
    W('7/1', 'Wrote it upside down', 'Put the 7 on top. The number of equal parts in the whole goes **under** the line.', '7 equal parts: the 7 goes under the line.', [
        S('Show the whole', FR((7, 7)), '“The whole is cut into **7** equal parts.”'), S('Point to 1 part', FR((1, 7)), '“I look at **1** part.”'),
        S('Write the fraction', TB(['1', 'the part we look at'], ['7', 'parts in the whole'], hi=[(None, 0)]), '“1 on top, 7 under it. Each interval is **1/7**.”')],
        ('A line from 0 to 1 has 4 equal intervals. What is each interval?', '1/4', '4/1'), use=STR)])]


# ---------------------------------------------------------------- break apart in 2 ways
D['g3-flexible-partitioning-of-numbers-to-10000'] = [Q('5,846 = 5,000 + 700 + 140 + 6', '40; 140', [
    W('40 and 40', 'Forgot the other hundred', 'Wrote the 4 tens again. But 700 is 1 hundred less than 800, so 10 more tens are needed.', '1 hundred went to the tens: 14 tens.', [
        S('Make the last part, 846', B(846), '“5,000 is done. **846** is left: 8 hundreds, 4 tens, 6 ones.”'),
        S('Exchange 1 hundred', B((7, 14, 6), n={'t': 10}, g={'h': 1}), '“7 hundreds now. 1 hundred is 10 tens. Now I have **14 tens**.”'),
        S('Write the tens part', PW(846, 700, 140, 6), '“14 tens is **140**. 5,000 + 700 + 140 + 6 is still 5,846.”')],
        ('2,367 = 2,000 + 200 + ? + 7', '160', '60'), use=BLOCKS),
    W('40 and 14', 'Wrote how many tens', 'Counted 14 tens and wrote 14. But 14 tens are worth **140**.', '14 tens is 140, not 14.', [
        S('Show 14 tens', B((0, 14, 0)), '“Each rod is 10. There are **14** rods.”'),
        S('Exchange 10 tens for 1 hundred', B((1, 4, 0), n={'h': 1}), '“10 tens make 100. 100 and 40 is **140**.”'),
        S('Write the tens part', PW(846, 700, 140, 6), '“The missing part is **140**.”')],
        ('4,539 = 4,000 + 400 + ? + 9', '130', '13'), use=BLOCKS)], short='2 ways'),
    g3_4.D['g3-flexible-partitioning-of-numbers-to-10000'][1]]


# ---------------------------------------------------------------- estimate
D['g3-estimate-on-a-number-line-to-10000'] = [Q('Midpoint 3,000. The arrow goes to 4,500', '3,000; arrow at 4,500', [
    W('5,000', 'Used a line to 10,000', 'Wrote 5,000, the midpoint of 0 to 10,000. But this line ends at **6,000**.', 'Look at the end of the line. Then halve it.', [
        S('Read the 2 ends', NL(0, 6000, 6000, t=ends(0, 6000)), '“Where does the line end? **6,000**.”'),
        S('Share 6 thousands in 2 halves', NL(0, 6000, 1000, t=ends(0, 6000), j=[(0, 3000, '3 thousands'), (3000, 6000, '3 thousands')]), '“Half of 6 thousands is **3 thousands**.”'),
        S('Write the midpoint', NL(0, 6000, 3000, m=[(3000, '3,000', 'r')]), '“The midpoint is **3,000**. The arrow goes to 4,500, on the right.”')],
        ('What is the midpoint of 0 and 8,000?', '4,000', '5,000'), use=NLT),
    W('Drew it at 1,500', 'Used the wrong half', 'Found halfway between 0 and 3,000. That is **1,500**, not 4,500.', '4,500 is more than 3,000. Go to the right.', [
        S('Compare with 3,000', LB(('4,500', 4500, 'b'), ('3,000', 3000, 'y')), '“4,500 is **more** than 3,000.”'),
        S('Go to the right half', NL(3000, 6000, 1500, m=[(4500, 'halfway', 'r')]), '“More than 3,000 is on the **right**. 4,500 is in the middle here.”'),
        S('Draw the arrow', NL(0, 6000, 3000, m=[(4500, '4,500', 'r')]), '“4,500 is halfway between **3,000 and 6,000**.”')],
        ('Draw a line from 0 to 100. Where is 75?', 'Halfway, 50 to 100', 'Halfway, 0 to 50'), use='a strip of paper to fold'),
    W('Drew it near 6,000', 'Thinks 4,500 is the end', 'Put 4,500 next to 6,000. But 4,500 is still **1,500** away from 6,000.', '4,500 is halfway from 3,000 to 6,000.', [
        S('Find the middle first', NL(0, 6000, 3000, m=[(3000, 'halfway', 'b')]), '“The middle of the line is **3,000**.”'),
        S('Cut the right half in 2', NL(0, 6000, 1500, t=ends(0, 3000, 6000), j=[(3000, 4500, '1,500'), (4500, 6000, '1,500')]), '“From 3,000 to 4,500 and from 4,500 to 6,000. The same gap.”'),
        S('Draw the arrow', NL(0, 6000, 3000, m=[(4500, '4,500', 'r')]), '“4,500 is **halfway** between 3,000 and 6,000.”')],
        ('Draw a line from 0 to 1,000. Where is 750?', 'Halfway, 500 to 1,000', 'Next to 1,000'), use='a strip of paper to fold')])]


# ---------------------------------------------------------------- round to the nearest 1,000
D['g3-round-to-the-nearest-1000'] = [g3_4.D['g3-round-to-the-nearest-1000'][0],
    Q('8,500 rounds to 9,000. 2,904 rounds to 3,000', '9,000; 3,000', [
    W('8,000 for 8,500', 'Went back from halfway', 'Went back to 8,000. 8,500 is exactly halfway, and halfway goes to the **next** thousand.', 'Exactly halfway: go to the next thousand.', [
        S('Put 8,500 on a line', BN(8000, 9000, 100, 500, m=[(8500, '8,500', 'r')]), '“Where is 8,500? **Exactly halfway**.”'),
        S('Look at the hundreds', TB(['Th', 'H', 'T', 'O'], ['8', '5', '0', '0'], h=1, hi=[(None, 1)]), '“The hundreds digit is **5**. 5 or more goes to the next thousand.”'),
        S('Jump to the next thousand', NL(8000, 9000, 500, t=ends(8000, 9000), j=[(8500, 9000, 'next')]), '“8,500 rounds to **9,000**.”')],
        ('Round 4,500 to the nearest 1,000.', '5,000', '4,000'), use=NLT),
    W('2,900 for 2,904', 'Rounded to the nearest 100', 'Went to the nearest hundred. The nearest **1,000** is 2,000 or 3,000.', 'Nearest 1,000: the answer ends in 000.', [
        S('Find the 2 thousands', BN(2000, 3000, 100, 500, m=[(2904, '2,904', 'r')]), '“2,904 is between **2,000** and **3,000**.”'),
        S('Measure both gaps', gaps(2000, 2904, 3000, 3000), '“904 back to 2,000. Only **96** to 3,000.”'),
        S('Write the closer thousand', TB(['2,904 to 2,000', '904'], ['2,904 to 3,000', '96'], hi=[(1, None)]), '“To the nearest 1,000, 2,904 rounds to **3,000**.”')],
        ('Round 6,803 to the nearest 1,000.', '7,000', '6,800'), use=NLT)], short='Round 2 numbers')]
