"""Kindergarten: the wrong answers of the exit questions changed by goal_match (batch ke): equal groups, arrays, halves, fourths, turns, position, order, count to 100."""
from kit import *
import k_1, k_2, k_3
from k_1 import arr, track, NL, HC, nums
from k_2 import turn, strip, shp, CAR
from k_3 import plates, tx, ln, path, rect, circ, at, item, INK, RED, BLUE, PLATES

D = {}
YEL = '#FFE79A'

# ---------------------------------------------------------------- equal groups
P44 = lambda **k: plates(4, 4, **k)
D['k-add-equal-groups'] = [Q('4 + 4 = 8', '4 + 4 = 8', [
    W('2 + 4 = 6', 'Added the plates', '2 is how many plates. 4 is the cookies on 1 plate. We add cookies, not plates.', 'Write 1 number for each plate.', [
        S('Count the plates', P44(w=['plate 1', 'plate 2']), '“2 plates. We want to count the **cookies**.”'), S('Write a number for each plate', P44(w=['4', '4']), '“4 here, and 4 here.”'),
        S('Count them all', P44(num=2), '“**4 + 4 = 8**. 8 cookies.”')], ('Draw 2 plates with 3 dots each. Write the sentence.', '3 + 3 = 6', '2 + 3 = 5'), use=PLATES),
    W('Wrote 4 in all', 'Counted only 1 plate', 'Wrote 4 and 4, but then counted only 1 plate. We need the cookies on both plates.', 'Do not stop. Count on: 5, 6, 7, 8.', [
        S('Count plate 1', plates(4, num=1), '“1, 2, 3, 4. Is a plate left?” (Yes)'), S('Count on to plate 2', P44(num=2, hi=(1,)), '“4 ... 5, 6, 7, **8**.”'),
        S('Say the sentence', P44(w=['4', '4']), '“4 and 4 is 8. **4 + 4 = 8**.”')], ('Draw 2 plates with 5 dots each. Write the sentence.', '5 + 5 = 10', '5 in all'), use=PLATES)])]

# ---------------------------------------------------------------- arrays
D['k-make-arrays'] = [Q('Draw 2 rows of 4: 4 columns of 2', '4 columns of 2', [
    W('Drew 4 rows of 2', 'Mixed up rows and columns', 'Put 4 dots going down and 2 going across. A row goes **across**.', 'A row goes across.', [
        S('Draw 1 row, across', arr(1, 4, row=1), '“A row goes **across**. 1, 2, 3, 4.”'), S('Draw 1 more row under it', arr(2, 4, row=1), '“Row 1. Row 2. **2 rows of 4**.”'),
        S('Look down', arr(2, 4, col=1), '“Columns go down. **4 columns of 2**.”')], ('Put counters in 2 rows of 5. How many go across?', '5', '2'), show=0, use='counters'),
    W('2 columns of 4', 'Counted the rows', 'The drawing is right. Then said the rows, not the columns.', 'A column goes down.', [
        S('Show the rows', arr(2, 4, row=1), '“Across: 2 **rows** of 4.”'), S('Show the columns', arr(2, 4, col=1), '“Down: 1, 2, 3, **4** columns.”'),
        S('Count 1 column', arr(2, 1, num=1), '“1, 2. So **4 columns of 2**.”')], ('Make 2 rows of 5 counters. _ columns of _?', '5 columns of 2', '2 columns of 5'), use='counters and straws'),
    W('Drew 4 and 3', 'Rows not equal', 'Row 1 has 4 dots and row 2 has 3. In an array each row has the same number.', '1 dot under each dot.', [
        S('Look at the 2 rows', OB((4, 'c', 'r', 'row 1'), (3, 'c', 'r', 'row 2'), match=1), '“1 dot has no partner. Is it an array?” (No)'), S('Put 1 dot under each dot', arr(2, 4), '“4 and 4. The rows are **equal**.”'),
        S('Look down', arr(2, 4, col=1), '“**4 columns of 2**. Each column has 2.”')], ('Make an array: 3 counters, then 1 more row. Row 2 has?', '3', '2'), use='counters')])]

# ---------------------------------------------------------------- halves and fourths
AB = lambda a, b, ws: plates(*a, *b, t='g', per=2, w=ws)
D['k-recognise-a-half-of-a-quantity'] = [Q('A shows halves: each group is half of 12', 'A, half of 12', [
    W('Circled B', 'Saw 2 groups and stopped', 'B has 2 groups, 8 and 4. They are not equal, so they are not halves.', 'Halves: 2 equal groups.', [
        S('Count the groups in B', plates(8, 4, t='g', w=['8', '4']), '“8 and 4. The same?” (No)'), S('Count the groups in A', plates(6, 6, t='g', w=['6', '6']), '“6 and 6. **Equal**.”'),
        S('Match 1 to 1', OB((6, 'c', 'g'), (6, 'c', 'g'), match=1), '“No counter is left over. **A** shows halves.”')], ('Make 5 and 5. Make 7 and 3. Which shows halves?', '5 and 5', '7 and 3'), use='24 counters'),
    W('Half of 6', 'Wrote 1 group', 'Counted 1 group. 6 is the half. The whole is all the counters: 12.', 'Half **of** what? Count them all.', [
        S('Show 1 half', plates(6, t='g', num=1), '“This is **1 half**: 6.”'), S('Put the 2 halves together', plates(6, 6, t='g', num=2), '“1, 2, 3 ... **12**. This is the whole.”'),
        S('Say it', plates(6, 6, t='g', w=['half', 'half']), '“Each group is half of **12**.”')], ('Make 2 groups of 4 cubes. Each group is half of ?', '8', '4'), use='12 counters')])]

D['k-find-a-half-of-a-quantity'] = [k_3.D['k-find-a-half-of-a-quantity'][0], Q('Share 8 cookies: half of 8 is 4', '4', [
    W('Drew 5 and 3', 'Groups not equal', 'Put 5 on one plate and 3 on the other. Half needs 2 equal groups.', '1 here, 1 here, again and again.', [
        S('Look at 5 and 3', plates(5, 3, w=['5', '3']), '“Is it fair? Are they equal?” (No)'), S('Share 1 at a time', plates(1, 1), '“1 here, 1 here. Go on.”'),
        S('Check the 2 plates', plates(4, 4, w=['4', '4']), '“4 and 4. Equal. Half of 8 is **4**.”')], ('Share 6 counters onto 2 plates. Half of 6 is ?', '3', '4'), use='8 counters and 2 plates')], short='Half of 8')]
D['k-find-a-half-of-a-quantity'][0]['short'] = 'Half of 20'

F_ = lambda *g, **k: plates(*g, **k)
D['k-recognise-a-quarter-of-a-quantity'] = [Q('A shows fourths. A fourth of 20 is 5', 'A, 5', [
    W('Circled B', 'Saw 4 groups and stopped', 'B has 4 groups: 6, 4, 6, 4. They are not equal, so they are not fourths.', 'Fourths: 4 **equal** groups.', [
        S('Count each plate in B', F_(6, 4, 6, 4, w=['6', '4', '6', '4']), '“4 plates. The same on each?” (No)'), S('Count each plate in A', F_(5, 5, 5, 5, w=['5', '5', '5', '5']), '“5, 5, 5, 5. **Equal**.”'),
        S('Take 1 plate', F_(5, 5, 5, 5, hi=(0,)), '“A shows fourths. 1 plate is a fourth: **5**.”')], ('Make 2, 2, 2, 2. Make 3, 1, 3, 1. Which shows fourths?', '2, 2, 2, 2', '3, 1, 3, 1'), use=PLATES),
    k_3.D['k-recognise-a-quarter-of-a-quantity'][0]['wrong'][0], k_3.D['k-recognise-a-quarter-of-a-quantity'][0]['wrong'][1]])]

E4 = dict(w=['1', '2', '3', '4'])
D['k-find-a-quarter-of-a-quantity'] = [Q('A fourth of 20 is 5', '5', [
    W('10', 'Made 2 groups', 'Shared into 2 groups. That is half. A fourth needs 4 groups.', 'Fourth: 4 equal groups.', [
        S('Look at 2 groups', plates(10, 10), '“2 groups of 10. This is **half**.”'), S('Get 4 plates', plates(0, 0, 0, 0, **E4), '“A fourth: we need **4** plates.”'),
        S('Share the 20', plates(5, 5, 5, 5, num=1), '“5 on each plate. A fourth of 20 is **5**.”')], ('Put out 8 counters. A fourth of 8 is ?', '2', '4'), show=2, use='20 counters and 4 plates'),
    W('4', 'Counted the plates', 'There are 4 plates. But a fourth is how many are **on** 1 plate.', 'Count on 1 plate.', [
        S('Count the plates', plates(5, 5, 5, 5, **E4), '“4 plates. That is not the answer yet.”'), S('Look at 1 plate', plates(5, 5, 5, 5, hi=(0,)), '“**1** plate is a fourth.”'),
        S('Count on this plate', plates(5, num=1), '“1, 2, 3, 4, 5. A fourth of 20 is **5**.”')], ('Share 12 counters onto 4 plates. A fourth of 12 is ?', '3', '4'), show=2, use='20 counters and 4 plates'),
    W('Drew 6, 6, 4, 4', 'Groups not equal', 'All 20 are on the plates, but the plates are not the same.', '1 on each plate. Then go again.', [
        S('Look at the plates', plates(6, 6, 4, 4, w=['6', '6', '4', '4']), '“Are they equal?” (No)'), S('Share 1 at a time', plates(1, 1, 1, 1), '“1 here, 1 here, 1 here, 1 here. Go again.”'),
        S('Check the 4 plates', plates(5, 5, 5, 5, w=['5', '5', '5', '5']), '“All the same. A fourth of 20 is **5**.”')], ('Share 8 counters onto 4 plates. How many on each?', '2 on each', '3, 3, 1, 1'), use='20 counters and 4 plates')])]

# ---------------------------------------------------------------- turns
MM = getattr(k_2, 'MM', None)
D['k-describe-turns'] = [Q('Left, around to down: three-quarter turn', 'three-quarter turn', [
    W('quarter turn', 'Looked at start and end', 'Left and down are next to each other. But the blue arrow goes the long way around.', 'Follow the blue arrow. Count.', [
        S('Put a finger on the start', turn(0, end=0), '“It starts **left**. Which way does the blue arrow go?”'), S('Count the quarters', turn(3), '“1, 2, **3** quarters.”'),
        S('Look at a quarter turn', turn(1), '“This is only 1. Ours is 3: a **three-quarter turn**.”')], ('Point up. Turn 3 quarters. What turn is it?', 'three-quarter turn', 'quarter turn'), use='a paper arrow'),
    W('half turn', 'Stopped at 2 quarters', 'Counted 2 quarters. A half turn stops at the other side: right. The arrow goes on to down.', 'Half is 2. Ours is 3.', [
        S('Do a half turn', turn(2), '“1, 2. It points **right**. Is that the end?” (No)'), S('Go on to the end', turn(3), '“1, 2, **3**. Now it points down.”'),
        S('Say the name', E('**3 quarters**', 'three-quarter turn'), '“3 quarters is a **three-quarter turn**.”')], ('Point right. Turn 3 quarters. What turn is it?', 'three-quarter turn', 'half turn'), use='a paper arrow'),
    W('full turn', 'Thinks it goes all around', 'The arrow goes a long way. But a full turn ends where it started.', 'Full turn: back at the start.', [
        S('Do a full turn', turn(4), '“1, 2, 3, **4**. It is back at the start.”'), S('Do our turn', turn(3), '“1, 2, 3. Is it back at the start?” (No)'),
        S('Say the name', E('**3 quarters**', 'three-quarter turn'), '“1 quarter is missing. A **three-quarter turn**.”')], ('Point up. Turn 3 quarters. Is it a full turn?', 'No, three-quarter', 'Yes'), use='a paper arrow')])]

# ---------------------------------------------------------------- left and right
HEART = "<path transform='translate(13 15) scale(.55)' d='M40 74C-10 40 14 -2 40 22C66 -2 90 40 40 74Z' fill='#D9362F' stroke='#1A1614' stroke-width='4'/>"
CH = [(4, shp('c')), (5, HEART)]
D['k-describe-position-left-and-right'] = [Q('Heart: right. Circle: 2nd square', 'right, 2nd square', [
    W('Circled left', 'Mixed up left and right', 'Does not know which side is left yet, or started at the heart.', 'Start at the circle. Go to the heart.', [
        S('Show left and right', strip(4, words=[(46, '← left', INK), (186, 'right →', RED)]), '“This side is left. This side is **right**.”'), S('Put your finger on the circle', strip(6, CH[:1]), '“We start here, at the **circle**.”'),
        S('Go to the heart', strip(6, CH, words=[(300, 'right →', RED)]), '“I go this way. The heart is to the **right**.”')], ('Put a pen to the right of a book. Where is the pen?', 'right', 'left'), show=2, use='2 toys and a right arrow card'),
    W('Drew in square 3', 'Counted the start square', 'Said 1 on the circle. So the circle moved only 2 squares.', 'The next square is 1.', [
        S('Find the start', strip(6, CH), '“The circle is here. This is not 1.”'), S('Jump and count', strip(6, CH, jump=(4, 1)), '“1, 2, **3**.”'),
        S('Draw the circle', strip(6, [(1, shp('c'))] + CH[1:]), '“It stops in the **2nd square**.”')], ('6 squares, a cup in the 5th. Move it 2 left. Where?', '3rd square', '4th square'), use='a paper track and a counter')])]

# ---------------------------------------------------------------- forward and backward
D['k-describe-position-forwards-and-backwards'] = [Q('Car: backward 3. Bus: dot in the 5th square', 'backward, 3', [
    W('Circled forward', 'Did not look at the front', 'The car goes to the right. But its front points left. The back goes first.', 'Find the front of the car.', [
        S('Find the front', strip(6, [CAR(2, 1)], words=[(80, '← front', RED)]), '“Here is the light. The front is **this way**.”'), S('Move the car', strip(6, [CAR(5, 1)], jump=(2, 5)), '“1, 2, 3. The **back** goes first.”'),
        S('Say the word', strip(6, [CAR(2, 1)], words=[(60, 'forward', INK), (260, 'backward', RED)]), '“The other way from the front: **backward**.”')], ('A car faces right. It moves left. Forward or backward?', 'backward', 'forward'), use='a toy car'),
    W('4 squares', 'Counted the start square', 'Said 1 on the car. We count only the squares it moves into.', 'The next square is 1.', [
        S('Find the start', strip(6, [CAR(2, 1)]), '“The car is here. This is not 1.”'), S('Jump and count', strip(6, [CAR(2, 1)], jump=(2, 5)), '“1, 2, **3** squares.”'),
        S('Say it', strip(6, [CAR(5, 1)], jump=(2, 5)), '“The car moves **backward 3** squares.”')], ('A car is in square 2. It moves to square 4. How many?', '2 squares', '3 squares'), use='a toy car and a paper track'),
    W('Dot in the 4th square', 'Counted the bus as 1', 'Said 1 on the bus. So the dot is 1 square too near.', 'The next square is 1.', [
        S('Find the start', strip(6, [CAR(0)]), '“Use a toy car for the bus. It starts here.”'), S('Jump 4 squares', strip(6, [CAR(0)], jump=(0, 4)), '“1, 2, 3, **4**. The front goes first.”'),
        S('Draw the dot', strip(6, [CAR(0), (4, circ(35, 35, 13, INK))]), '“The dot is in the **5th square**.”')], ('A car is in square 1. Move it 3 forward. Where?', '4th square', '3rd square'), use='a toy bus and a paper track')])]

# ---------------------------------------------------------------- order
CUP = path('M8 8H28L25 34H11Z', '#F2B36B', 2) + "<path d='M27 13C36 13 36 25 26 26' fill='none' stroke='#1A1614' stroke-width='2.4'/>"
BOOK = rect(7, 4, 27, 33, '#5B8FD0', 2.2) + rect(7, 4, 6, 33, '#2F5FA8', 2.2) + rect(17, 10, 13, 6, '#fff', 1.4)
def line5(words=(), hi=(), ring=()):
    """The line of the exit slide: flag, cup, star, ball, apple, book."""
    s = ln(18, 6, 18, 92, INK, 4) + path('M18 8L46 20L18 32Z', '#5FA463', 2) + tx(27, 122, 'front', 20, INK)
    for i, d in enumerate((CUP, item('*'), item('l'), item('a'), BOOK)):
        x = 62 + i * 72; s += (f"<rect x='{x - 4}' y='28' width='68' height='66' rx='10' fill='{YEL}'/>" if i in hi else '') + at(x, 31, d, 1.5) + (rect(x - 6, 24, 72, 74, 'none', 4, RED, 20) if i in ring else '')
        if i < len(words): s += tx(x + 30, 122, words[i], 22)
    return SV(424, 132, s)
O3 = ['1st', '2nd', '3rd']
D['k-ordinal-numbers'] = [Q('3rd: the ball. Last: the book', 'the ball, the book', [
    W('Circled 3 things', 'Counted 3, not the 3rd', '3 means 3 things. 3rd means only 1 thing: the one in place 3.', '3rd is 1 thing.', [
        S('Start at the front', line5(O3[:1]), '“Point to the flag. The cup is **1st**.”'), S('Say each place', line5(O3), '“1st, 2nd, **3rd**. Stop!”'),
        S('Circle only the 3rd', line5(O3, ring=(2,)), '“Only 1 ring. The **ball** is 3rd.”')], ('Put 5 toys in a line. Touch the 2nd one.', '1 toy', '2 toys'), show=2, use='5 toys in a line'),
    W('Last: the cup', 'Mixed up first and last', 'The cup is at the front. It is 1st. Last is at the other end.', 'Last is far from the flag.', [
        S('Find the front', line5(hi=(0,)), '“The cup is next to the flag. It is **1st**.”'), S('Walk to the end', line5(['1st', '', '', '', 'last'], hi=(4,)), '“Go on, go on. No more. This is the **end**.”'),
        S('Circle the last one', line5(['1st', '', '', '', 'last'], ring=(4,)), '“The **book** is last.”')], ('In a line: pen (front), cup, key. Which is last?', 'the key', 'the pen'), use='5 toys in a line'),
    W('Last: the apple', 'Stopped too soon', 'The apple is the 4th one. There is 1 more thing after it.', 'Last: nothing comes after it.', [
        S('Point to the apple', line5(O3 + ['4th'], hi=(3,)), '“Does something come after the apple?” (Yes)'), S('Go 1 more', line5(O3 + ['4th', '5th'], hi=(4,)), '“The book. Something after it?” (No)'),
        S('Circle the last one', line5(['', '', '', '', 'last'], ring=(4,)), '“Nothing is after the book. The **book** is last.”')], ('Put 4 toys in a line. Touch the last one.', 'the 4th toy', 'the 3rd toy'), use='5 toys in a line')])]

# ---------------------------------------------------------------- count from 50 to 100
UP, DN = [57, 58, 59, 60, 61], [88, 87, 86, 85, 84]
D['k-count-from-50-to-100'] = [Q('59, 60, 61 and 86, 85, 84', '59, 60, 61 and 86, 85, 84', [
    W('88, 87, 88, 89', 'Turned around', 'Wrote 88, 89 after 87. That is forward. 88, 87 goes backward: 1 less.', 'Backward: 1 less each time.', [
        S('Look at 88, 87', track([88, 87, '?', '?', '?']), '“88, then 87. Bigger or smaller?” (Smaller)'), S('Jump back', NL(84, 88, 1, j=[(87, 86, '1'), (86, 85, '2'), (85, 84, '3')]), '“1 less, 1 less, 1 less.”'),
        S('Fill the track', track(DN, [2, 3, 4]), '“88, 87, **86, 85, 84**.”')], ('Fill in: 66, 65, _, _.', '64, 63', '66, 67'), use='a number track'),
    W('59, 61, 62', 'Skipped 60', 'Went from 59 to 61. The new ten, 60, is missing.', 'After 59 comes 60.', [
        S('Hop from 59', NL(57, 61, 1, t=nums(57, 61, 60)), '“59 ... 1 hop. What is **here**?”'), S('Look at the chart', HC(51, 70, hi=[59, 60]), '“59, then a new ten: **60**.”'),
        S('Fill the track', track(UP, [2, 3, 4]), '“57, 58, **59, 60, 61**.”')], ('Fill in: 68, 69, _, _.', '70, 71', '71, 72'), use='a number chart'),
    W('59, 50, 51', 'Started the 50s again', 'After 59 went back to 50. After the 50s come the 60s.', 'The next ten is 60.', [
        S('Count the tens', NL(0, 70, 10, j=k_1.hops(0, 6, 10)), '“10, 20, 30, 40, 50, **60**.”'), S('Look at the chart', HC(51, 70, hi=[59, 60]), '“59 is the last one with 5 tens. Then **60**.”'),
        S('Fill the track', track(UP, [3, 4]), '“59, **60, 61**.”')], ('Fill in: 78, 79, _, _.', '80, 81', '70, 71'), use='a number chart')])]
