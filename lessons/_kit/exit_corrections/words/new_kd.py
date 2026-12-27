"""Kindergarten: the wrong answers of the exit questions changed by goal_match (batch kd)."""
from kit import *
import k_1, k_2, k_3
from k_1 import track, NL, hops, T10, LINE, TRACK, FRS
from k_2 import scale, stand, pot, cups, cubes, at, rect, path, ln, BALL, CAN, INK, P
from k_3 import plates

D = {}
H35 = [(30, '30'), (35, '35'), (40, '40')]
TW = '37 38 39 40 41 42 43'.split()

D['k-estimate-on-a-number-line-to-50'] = [Q('Arrow to 38: right of 35, near 40', 'near 40', [
    W('Drew it left of 35', 'Thinks 38 is less than 35', 'Both numbers start with 3. Did not look at the 8 and the 5.', '38 is more than 35. Go right.', [
        S('Make 35 and 38', MM((B(35), '35'), (B(38), '38')), '“3 tens and 3 tens. Now the ones: 5 and **8**.”'), S('Count on from 35', NL(30, 40, 1, t=H35, j=hops(35, 3)), '“35 ... 36, 37, **38**. We go right.”'),
        S('Draw the arrow', NL(30, 40, 5, t=H35, m=[(38, '38', 'r')]), '“38 is right of 35, **near 40**.”')], ('Draw a 20 to 30 line. Draw an arrow to 27.', 'right of 25', 'left of 25'), use=LINE),
    W('Drew it next to 35', 'Did not look at the end', 'Went right, but stopped too soon. 38 is only 2 jumps from 40.', 'Which is near: 35 or 40?', [
        S('Jump from 38 to 40', NL(30, 40, 1, t=H35, j=hops(38, 2)), '“1, 2. Only **2** jumps to 40.”'), S('Jump from 35 to 38', NL(30, 40, 1, t=H35, j=hops(35, 3)), '“1, 2, **3** jumps from 35.”'),
        S('Draw the arrow', NL(30, 40, 5, t=H35, m=[(38, '38', 'r')]), '“2 is less than 3. 38 is **near 40**.”')], ('Draw a 40 to 50 line. Draw an arrow to 49.', 'near 50', 'next to 45'), show=0, use=LINE),
    W('Halfway is 30', 'Wrote the start', 'Wrote the first number on the line. Halfway is the middle.', 'Halfway: the same jumps on each side.', [
        S('Point to the 2 ends', NL(30, 40, 10, m=[(30, 'start', 'b'), (40, 'end', 'b')]), '“It starts at 30. It ends at 40.”'), S('Jump 5 from each end', NL(30, 40, 1, t=[(30, '30'), (40, '40')], j=[(30, 35, '5'), (40, 35, '5')]), '“5 jumps. 5 jumps. We meet in the **middle**.”'),
        S('Write halfway', NL(30, 40, 5, t=H35, m=[(35, 'halfway', 'r')]), '“Halfway is **35**. 38 is more: near 40.”')], ('Draw a 20 to 30 line. What is halfway?', '25', '20'), use='a paper strip to fold')])]

D['k-1-more-1-less'] = [Q('1 more than 40 is 41, 1 less is 39', '41, 39', [
    W('39, 41', 'Mixed up more and less', 'Stepped left for 1 more and right for 1 less.', 'More: right. Less: left.', [
        S('Find 40', track(TW, [3]), '“Finger on **40**.”'), S('Step right for 1 more', track(TW, [4], [(3, 4, '1 more')]), '“**More** is bigger. 1 more is **41**.”'),
        S('Step left for 1 less', track(TW, [2], [(3, 2, '1 less')]), '“**Less** is smaller. **41** and **39**.”')], ('What is 1 more and 1 less than 26?', '27, 25', '25, 27'), use=TRACK),
    W('50, 30', 'Changed a full ten', 'Added 1 ten and took away 1 ten. The question says 1, not 1 ten.', 'Change 1 one, not 1 ten.', [
        S('Show 40', T10(4), '“4 full frames: **40**.”'), S('Put 1 more counter', MM((B(40), '40'), (B(41), '41')), '“Only **1** more: 41.”'),
        S('Take 1 less on the track', track(TW, [2, 4], [(3, 4, 'more'), (3, 2, 'less')]), '“1 step each way: **41** and **39**.”')], ('What is 1 more and 1 less than 30?', '31, 29', '40, 20'), use=FRS),
    W('41, 40', 'Did not go back to 40', 'Went to 41. Then stepped back from 41, not from 40.', 'Start at 40 each time.', [
        S('Step to 1 more', track(TW, [4], [(3, 4, '1 more')]), '“1 more than 40 is **41**.”'), S('Go back to 40', track(TW, [3]), '“Finger on **40** again. We start here.”'),
        S('Step to 1 less', track(TW, [2], [(3, 2, '1 less')]), '“1 less than 40 is **39**. So 41 and 39.”')], ('What is 1 more and 1 less than 18?', '19, 17', '19, 18'), use='a number track and a toy')])]

PEN = lambda **o: LB(('A', 9, 'r'), ('B', 7, 'b'), **o)
KID = lambda: LB(('C', 6, 'b'), ('D', 9, 'r'), up=1)
D['k-compare-lengths-and-heights'] = [Q('Pencil A is longer, child D is taller', 'A and D', [
    W('Circled pencil B', 'Mixed up longer and shorter', 'Picked the pencil that stops first. That one is shorter.', 'Longer goes further.', [
        S('Look at the start', XT(0), '“The pencils start at the same line.”'), S('Find the end that goes further', PEN(), '“B stops. **A goes further**.”'),
        S('Say it', TB(['A', 'longer'], ['B', 'shorter'], hi=[(0, 1)]), '“A is **longer**. And D is taller: circle **A and D**.”')], ('Put a 5-cube train and a 3-cube train. Which is longer?', 'the 5-cube train', 'the 3-cube train'), use='2 pencils'),
    W('Circled child C', 'Mixed up taller and shorter', 'Picked the child whose head is lower. That child is shorter.', 'Taller goes higher.', [
        S('Look at the floor', XT(0), '“They stand on the same floor.”'), S('Look at the tops', KID(), '“C is low. **D goes higher**.”'),
        S('Say it', TB(['C', 'shorter'], ['D', 'taller'], hi=[(1, 1)]), '“D is **taller**. Circle **A and D**.”')], ('Make a tower of 4 cubes and a tower of 7. Which is taller?', 'the tower of 7', 'the tower of 4'), use='cubes')])]

SPOON = path('M-3 0V-26H3V0Z', '#C9CED3', 1.8) + f"<ellipse cx='0' cy='-34' rx='8' ry='11' fill='#C9CED3' stroke='{INK}' stroke-width='1.8'/>"
BOTTLE = path('M-11 0V-28L-5 -36V-44H5V-36L11 -28V0Z', '#BFE0F5', 2.2) + rect(-6, -49, 12, 6, '#2F6FD1', 1.6)
MELON = f"<ellipse cx='0' cy='-18' rx='26' ry='18' fill='#3F9B3A' stroke='{INK}' stroke-width='2.2'/>" + ''.join(f"<path d='M{x} -35Q{x * 1.8} -18 {x} -1' fill='none' stroke='#1F5E22' stroke-width='3'/>" for x in (-10, 0, 10))
UD = ('up', 'down')
D['k-heavier-and-lighter'] = [Q('A: the bottle is heavier. B: the ball is lighter', 'bottle, ball', [
    W('Circled the spoon', 'Thinks up is heavier', 'Saw that the spoon is high and thought high means more. High is lighter.', 'The heavy side goes down.', [
        S('Start with a level scale', scale('', ''), '“Nothing on it. It is **level**.”'), S('Put the bottle on', scale('', BOTTLE, 'r'), '“The bottle pulls this side **down**.”'),
        S('Put the spoon on', scale(SPOON, BOTTLE, 'r', ('lighter', 'heavier')), '“Still down. The **bottle** is heavier. On B, the **ball** is lighter.”')], ('The rock side is down. The leaf side is up. Which is heavier?', 'the rock', 'the leaf'), use='a balance scale'),
    W('Circled the melon', 'Looked for heavier again', 'Found the heavier one on both scales. Scale B asks for the lighter one.', 'Read the word: lighter. Look up.', [
        S('Say the word', E('**lighter**', 'goes up'), '“The word is **lighter**, not heavier.”'), S('Look at the 2 sides', scale(BALL, MELON, 'r', UD), '“Which side is up? The ball side.”'),
        S('Say it', scale(BALL, MELON, 'r', ('lighter', 'heavier')), '“The **ball** is lighter. On A, the **bottle** is heavier.”')], ('The book side is down. The pen side is up. Which is lighter?', 'the pen', 'the book'), use='a balance scale')])]

PEAR = path('M0 -44C9 -44 8 -30 14 -22C22 -10 14 0 0 0C-14 0 -22 -10 -14 -22C-8 -30 -9 -44 0 -44Z', '#8BC34A', 2.2) + ln(0, -44, 3, -52, '#5B3A1E', 3)
D['k-compare-mass'] = [Q('Can 5 cubes, pear 3 cubes: the pear is lighter', '5, 3, the pear', [
    W('Circled the can', 'Thinks more cubes is lighter', 'Counted 5 and 3. Then picked the one with more cubes. That one is heavier.', 'Fewer cubes is lighter.', [
        S('Make 2 towers', LB(('can', 5, 'r', '5'), ('pear', 3, 'g', '3'), up=1), '“5 cubes. 3 cubes. Which is fewer? **3**.”'), S('Put them on 1 scale', scale(CAN, PEAR, 'l', ('heavier', 'lighter')), '“The can goes **down**. The pear goes **up**.”'),
        S('Say it', TB(['can', '5', 'heavier'], ['pear', '3', 'lighter'], hi=[(1, 2)]), '“3 is fewer than 5. **The pear** is lighter.”')], ('A key is 2 cubes. A cup is 7 cubes. Which is lighter?', 'the key', 'the cup'), use='cubes and a balance scale'),
    W('4 cubes for the can', 'Missed a cube', 'Did not touch each cube. The tower has 5 cubes.', 'Touch each cube once.', [
        S('Look at scale A', XT(0), '“How many cubes for the can?”'), S('Touch each cube', P('RRRRR', 1), '“1, 2, 3, 4, **5** cubes.”'),
        S('Count the pear cubes', P('RRRRR|RRR', lab=['can', 'pear']), '“Can **5**. Pear **3**. 3 is fewer: **the pear** is lighter.”')], ('Make a tower of 6 cubes. How many?', '6', '5'), use='cubes')])]

BK = lambda f=0: (pot(92, 88, f, 'bucket'), 100); GS = lambda f=.15: (pot(56, 96, f), 80)
D['k-full-and-empty'] = [Q('The bucket holds more. The glass is nearly empty', 'bucket, nearly empty', [
    W('Circled the glass', 'Looked at the water', 'The glass has water now. But the question is how much each one can hold.', 'Can hold: how much when it is full.', [
        S('Look at both', stand((*BK(), 'bucket'), (*GS(), 'glass')), '“Which one is big?” (The bucket)'), S('Fill both', stand((*BK(.92), 'more'), (*GS(.92), 'less')), '“Now both are full. Which has more water?”'),
        S('Circle the bucket', stand((*BK(), 'bucket')), '“The **bucket** can hold more. The glass is **nearly empty**.”')], ('An empty pot and a full cup. Which can hold more?', 'the pot', 'the cup'), use='a bucket, a clear cup and water'),
    W('Circled empty', 'Did not see the water', 'There is only a little water. But empty means no water at all.', 'A little water: nearly empty.', [
        S('Show an empty glass', stand((*GS(0), 'empty')), '“No water at all. This is **empty**.”'), S('Pour a little water', stand((*GS(0), 'empty'), (GS()[0], 150, 'nearly empty'), gap=30), '“A little water. This is **nearly empty**.”'),
        S('Look at our picture', stand((*BK(), 'bucket'), (*GS(), 'glass')), '“The bucket holds more. The glass is **nearly empty**.”')], ('Put 1 spoon of water in a clear cup. Empty or nearly empty?', 'nearly empty', 'empty'), use='a clear cup and water')])]

GL = k_2.GL
D['k-compare-volume'] = [Q('B has more water. C has less water', 'More: B. Less: C', [
    W('Circled A', 'Mixed up more and less', 'Picked the low water. Low water is less.', 'High water is more.', [
        S('Point to the top of the water', GL(.45, .9), '“A is low. B is **high**.”'), S('Say the word for each', GL(.45, .9, 'less', 'more'), '“A little is less. A lot is **more**.”'),
        S('Look at only the water', LB(('A', 45, '#8EC5EE'), ('B', 90, '#8EC5EE'), up=1), '“**B** has more. And for less, circle **C**.”')], ('2 same cups: 1 is full, 1 is nearly empty. Which has more?', 'the full cup', 'the nearly empty cup'), use='2 same cups and water'),
    W('Circled D', 'Looked for more again', 'Found more water both times. C and D ask for less water.', 'Read the word: less. Look low.', [
        S('Say the word', E('**less**', 'is lower'), '“The word is **less**, not more.”'), S('Point to the top of the water', GL(.3, .65, 'C', 'D'), '“Which one is lower? **C**.”'),
        S('Say it', GL(.3, .65, 'less', 'more'), '“**C** has less water. And **B** has more than A.”')], ('2 same cups: 1 is half full, 1 is full. Which has less?', 'the half full cup', 'the full cup'), use='2 same cups and water')])]

PT = pot(104, 78, .92)
D['k-measure-capacity'] = [Q('8 cups fill the pot', '8', [
    W('9', 'Counted the pot too', 'Counted the pot and then the 8 cups. The pot is the thing we fill.', 'Count only the cups.', [
        S('Point to the pot', stand((PT, 110, 'pot')), '“We **fill** this. We do not count it.”'), S('Count only the cups', cups(8, 1), '“1, 2, 3, 4, 5, 6, 7, **8** cups.”'),
        S('Say it', E('**8** cups', 'fill the pot'), '“**8** cups fill the pot.”')], ('Draw 1 bucket and 6 cups. How many cups?', '6', '7'), use='a pot, a cup and rice'),
    W('5', 'Counted only the top row', 'Stopped after the top row. There are 3 more cups under it.', 'After 5, go on: 6, 7, 8.', [
        S('Count the top row', cups(5, 1), '“1, 2, 3, 4, **5**. Are there more cups?” (Yes)'), S('Count the next row', cups(8, 1), '“5 ... 6, 7, **8**.”'),
        S('Show it with counters', P('bbbbb|yyy', 1), '“5 and 3 more. **8** cups.”')], ('Draw 5 cups. Draw 2 cups under them. How many cups?', '7', '5'), use='cups or cubes')])]

ON, BACK = '10 20 30 40 50'.split(), '50 40 30 20 10'.split()
D['k-count-in-10s'] = [Q('10, 20, 30, 40, 50 and back', '20, 40 and 40, 30', [
    W('11, 31', 'Counted in 1s', 'Went on by 1: 10, 11 and 30, 31. In this track each step is 10.', '1 step is 1 full ten.', [
        S('Show 10', k_1.fr('r' * 10, lab=['10']), '“This is **10**.”'), S('Put 1 more ten each time', T10(4), '“10, **20**, 30, **40**.”'),
        S('Fill the tracks', MM(track(ON, [1, 3]), track(BACK, [1, 2]), v=1), '“On: **20, 40**. Back: **40, 30**.”')], ('Count in 10s: 20, _, 40.', '30', '21'), use=FRS),
    W('60, 70 on the way back', 'Went on, not back', 'Counted on from 50. But the next track goes down to 10.', 'Back: 1 ten less.', [
        S('Show 50', T10(5), '“5 full frames: **50**.”'), S('Take 1 ten away', T10(4), '“1 ten less: **40**. The numbers get smaller.”'),
        S('Fill the track', track(BACK, [1, 2], [(0, 1, ''), (1, 2, '')]), '“50, **40, 30**, 20, 10.”')], ('Count back in 10s: 40, _, 20.', '30', '50'), use=FRS)])]

L4 = k_3.L4
PL = lambda **o: plates(5, 4, 5, lay=L4, **o)
D['k-recognise-equal-groups'] = [Q('5, 4 and 5 are not equal groups', '5, 4, 5. No', [
    W('5, 5, 5. Yes', 'Did not count the middle', 'Counted 5 and wrote 5 for all the plates. The middle plate has only 4.', 'Count every plate.', [
        S('Look at the plates', PL(), '“They look the same. Let us **count**.”'), S('Count each plate', PL(num=1, w=['5', '4', '5']), '“5. **4**! 5.”'),
        S('Match 2 plates', OB((5, 'c', 'r'), (4, 'c', 'r'), match=1), '“1 has no partner. Not equal: **No**.”')], ('Draw 3 plates: 3 dots, 2 dots, 3 dots. Count. Are they equal?', '3, 2, 3. No', '3, 3, 3. Yes'), use=k_3.PLATES),
    W('5, 4, 5. Yes', 'Does not know equal yet', 'Counted right. But equal means the same number in each group.', 'Equal: the same number on each plate.', [
        S('Show equal groups', plates(5, 5, 5, w=['5', '5', '5']), '“The same number on each plate. This is **equal**.”'), S('Look at our picture', PL(w=['5', '4', '5']), '“5, 4, 5. Is it the same number?” (No)'),
        S('Find the plate with less', PL(w=['', '1 less', ''], hi=(1,)), '“This one has only 4. The groups are not equal: **No**.”')], ('Draw 3 boxes: 2 dots, 2 dots, 4 dots. Are the groups equal?', 'No', 'Yes'), use=k_3.PLATES)])]

DN = [24, 22, 20, 18, 16]
D['k-count-in-2s'] = [k_3.D['k-count-in-2s'][0], Q('24, 22, 20, 18, 16', '20, 18', [
    W('24, 26', 'Counted up, not back', 'Added 2 after 22. But the numbers go down.', '24, 22: it gets smaller.', [
        S('Look at 24 and 22', track([24, 22, '?', '?', 16], (0, 1)), '“24, then 22. Smaller. We go **back**.”'), S('Jump back 2', NL(16, 24, 1, W=280, j=[(24, 22, '− 2'), (22, 20, '− 2')]), '“22. Back 2. I land on **20**.”'),
        S('Go back 2 again', track(DN, (2, 3)), '“24, 22, **20, 18**, 16.”')], ('Count back in 2s: 14, 12, ?, ?, 6', '10, 8', '14, 16'), use=LINE),
    W('21, 20', 'Went back in 1s', 'Took away 1 each time, not 2.', 'Take away 2 each time.', [
        S('Show 22 in 2s', k_3.P('rr rr rr rr|rr rr rr rr|rr rr rr', c=30), '“22 counters. All in **pairs**.”'), S('Take 1 pair away', k_3.P('rr rr rr rr|rr rr rr rr|rr rr rr', x=2, c=30), '“Take away **2**. 20 are left.”'),
        S('Fill the track', track(DN, (2, 3)), '“24, 22, **20, 18**, 16.”')], ('Count back in 2s: 14, 12, ?, ?, 6', '10, 8', '11, 10'), use='counters in pairs')], short='Count back in 2s')]
