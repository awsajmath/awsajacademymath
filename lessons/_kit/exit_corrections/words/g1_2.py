"""Grade 1, second batch: lengths, time, data, addition and subtraction, word problems, equal groups, money, mass, volume, shapes, fractions."""
from kit import *

D = {}
INK, RED, BLUE = '#1A1614', '#C62828', '#0D47A1'
TEN = '2 ten frames and counters'


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'/>"


def TY(n):
    """Tally marks, every 5th one across."""
    s = ''; g = lambda k: 14 + k // 5 * 74 + k % 5 * 13
    for k in range(n): x = g(k); s += ln(x - 58, 62, x - 6, 22, RED if n == 5 else INK, 5) if k % 5 == 4 else ln(x, 12, x, 72, INK, 5)
    return SV(14 + (n - 1) // 5 * 74 + 58, 84, s)


PENT = [(20, 24), (112, 24), (166, 68), (112, 112), (20, 112)]                              # the 2 shapes of the vertices slide
HEXA = [(20, 20), (124, 20), (64, 74), (64, 118), (124, 172), (20, 172)]
FIVE = [(28, 20), (138, 36), (160, 104), (72, 140), (20, 90)]                                # the shape of the sides slide
def poly(P, tags=0, sides=0, c='#CBDDF2', num=1):
    """A shape. tags = the first so many corners numbered, sides = the first so many sides red and numbered."""
    n = len(P); s = "<path d='M" + 'L'.join(f'{x} {y}' for x, y in P) + f"Z' fill='{c}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
    s += ''.join(ln(*P[i], *P[(i + 1) % n], RED, 6) for i in range(sides))
    mark = lambda x, y, k: f"<circle cx='{x:g}' cy='{y:g}' r='13' fill='#fff' stroke='{RED}' stroke-width='2.5'/>" + tx(x, y + 7, k, 19)
    s += ''.join(mark(*P[i], i + 1) for i in range(tags)) + ''.join(mark((P[i][0] + P[(i + 1) % n][0]) / 2, (P[i][1] + P[(i + 1) % n][1]) / 2, i + 1) for i in range(sides * num))
    return SV(max(x for x, _ in P) + 20, max(y for _, y in P) + 20, s)


# ---------------------------------------------------------------- pictures and reteaches for more than one lesson
def hops(a, b, lo=None, hi=None):
    """Count the jumps from a to b."""
    d = 1 if b > a else -1; lo = min(a, b) if lo is None else lo; hi = max(a, b) if hi is None else hi
    return NL(lo, hi, 1, W=max(170, 34 * (hi - lo)), j=[(a + d * i, a + d * i + d, str(i + 1)) for i in range(abs(b - a))])
def gap(big, small, l=None): return BM([(big, str(big), 'y')], [(small, str(small), 'b'), (big - small, '?', 'd')], **({'l': l} if l else {}))
def take(n, x, c='b'): return OB((n, 'c', c, '', x), per=10, gap=5)
def sticks(n): return B((0, n, 0))


# ================================================================ lengths
AB = lambda *on: LB(*[(n, v, c if n in on else 'w') for n, v, c in (('A', 18, 'b'), ('B', 28, 'o'), ('C', 12, 'g'))])
BAC = LB(('B', 28, 'o'), ('A', 18, 'b'), ('C', 12, 'g'))
D['g1-order-lengths-and-heights'] = [Q('Longest to shortest: B, A, C', 'B, A, C', [
    W('C, A, B', 'Started with the shortest', 'Put the lines from shortest to longest. The question says **longest** first.', 'Read which one comes first: the longest.', [
        S('Read the order', E('**longest** first', 'shortest last'), '“Which line do I write first? The **longest**.”'),
        S('Find the longest', AB('B'), '“Which line goes the farthest? **B**. Write B first.”'),
        S('Then the next longest', BAC, '“B is longest. Then A. C is shortest. **B, A, C**”')],
        ('Draw P 5 cm, R 9 cm, S 3 cm. Order them from longest to shortest.', 'R, P, S', 'S, P, R'), use='3 strips of paper'),
    W('A, B, C', 'Copied the ABC order', 'Wrote the letters in ABC order, from top to bottom. Did not compare the lines.', 'Look at the lines, not at the letters.', [
        S('Look at the ends', AB('A', 'B', 'C'), '“All 3 lines start together. Look where they **end**.”'),
        S('Which one ends last?', AB('B'), '“B goes the farthest. B is the longest, so it is first.”'),
        S('Compare the other two', BAC, '“A is longer than C. The order is **B, A, C**.”')],
        ('Draw D 4 cm, E 6 cm, F 10 cm. Order them from longest to shortest.', 'F, E, D', 'D, E, F'), use='3 strips of paper'),
    W('B, C, A', 'Mixed up the last two', 'Found the longest line, B. Did not compare A and C.', 'After the longest, compare the two that are left.', [
        S('The longest is right', AB('B'), '“B is the longest. Yes, B is first.”'),
        S('Compare the two left', LB(('A', 18, 'b'), ('C', 12, 'g')), '“Which one is longer, A or C? **A** is longer.”'),
        S('Write the order', BAC, '“Each line is shorter than the one before it. **B, A, C**”')],
        ('Draw G 7 cm, H 3 cm, J 5 cm. Order them from longest to shortest.', 'G, J, H', 'G, H, J'), use='3 strips of paper')])]

BL_ = LB(('bed', 21, 'b'), ('string', 21, 'o'), ('lamp', 13, 'y'))
D['g1-compare-lengths-with-a-string'] = [Q('“The lamp is longer than the bed.” False', 'False', [
    W('True', 'Did not use the string', 'Guessed. The string shows how long the bed is, and the lamp does not reach the end of it.', 'Compare each thing with the string.', [
        S('Put the string by the bed', LB(('bed', 21, 'b'), ('string', 21, 'o')), '“The string is **as long as** the bed.”'),
        S('Put the string by the lamp', LB(('string', 21, 'o'), ('lamp', 13, 'y')), '“Does the lamp reach the end of the string?” (No) “It is **shorter**.”'),
        S('Compare the bed and the lamp', BL_, '“The lamp is shorter than the bed. The sentence is **False**.”')],
        ('A string is as long as a desk. A book is shorter. “The book is longer.”', 'False', 'True'), use='a string, 2 things from the classroom'),
    W('Swapped the words', 'Read the sentence backwards', 'Read “The bed is longer than the lamp”. That is true, but it is not this sentence.', 'Point to the first thing in the sentence.', [
        S('Find the first word', E('The **lamp** is', 'longer than the bed.'), '“What is this sentence about? The **lamp**.”'),
        S('Point to the lamp', LB(('bed', 21, 'w'), ('string', 21, 'o'), ('lamp', 13, 'y')), '“Is the lamp the longer one?” (No) “It stops before the string stops.”'),
        S('Decide', BL_, '“The bed is longer. The lamp is shorter. The sentence is **False**.”')],
        ('A pen is 6 cubes. A key is 3 cubes. “The key is longer than the pen.”', 'False', 'True'), use='a string, 2 things from the classroom')])]


# ================================================================ time
D['g1-o-clock-and-half-past'] = [Q('6:30: the hour hand is between 6 and 7', 'halfway between 6 and 7', [
    W('Put both hands on 6', 'Hour hand did not move', 'Drew the hour hand right on 6. At 6:30 half of the hour is gone, so it is halfway to 7.', 'At half past, the hour hand is halfway to the next number.', [
        S('Start at 6:00', CK((6, 0, '6:00'), hi='h'), '“At 6 o\'clock the short hand is **right on** 6.”'),
        S('Move to 7:00', CK((7, 0, '7:00'), hi='h'), '“1 hour later it is on 7. It moves slowly all the time.”'),
        S('Stop halfway: 6:30', CK((6, 30, '6:30'), hi='h'), '“Half an hour is gone. The short hand is **halfway between 6 and 7**.”')],
        ('Draw the hands for 3:30. Where is the hour hand?', 'halfway from 3 to 4', 'right on 3'), show=2, use='a clock with hands that turn together'),
    W('Drew 6 o\'clock', 'Minute hand on 12', 'Put the minute hand on 12. That is 6:00. For 30 minutes the minute hand goes to 6.', 'Half past: the minute hand goes halfway round, to 6.', [
        S('Read the time', E('6:**30**'), '“6 hours and **30** minutes. That is half past 6.”'),
        S('Count to 30 minutes', CK((6, 30), hi='m', five=1), '“From 12: 5, 10, 15, 20, 25, **30**. The long hand stops at 6.”'),
        S('Compare', CK((6, 0, '6:00'), (6, 30, '6:30')), '“o\'clock: long hand on 12. Half past: long hand on **6**.”')],
        ('Show half past 9. Which number does the minute hand point to?', '6', '12'), use='a clock with hands that turn together'),
    W('Swapped the hands', 'Mixed up long and short', 'Drew the short hand on 6 and the long hand between 6 and 7. The long hand shows the minutes.', 'Short hand: hours. Long hand: minutes.', [
        S('Find the long hand', CK((6, 30), hi='m'), '“The **long** hand shows the minutes. 30 minutes: it is on 6.”'),
        S('Find the short hand', CK((6, 30), hi='h'), '“The **short** hand shows the hour. It is past 6 but not yet 7.”'),
        S('Say the time', CK((6, 30, '6:30')), '“Long hand on 6. Short hand **between 6 and 7**. Half past 6.”')],
        ('Show half past 2. Which hand is right on 6?', 'the long hand', 'the short hand'), use='a clock with hands that turn together')])]

DAY = lambda *m, **o: NL(0, 24, 12, W=200, t=[(0, 'midnight'), (12, 'noon'), (24, 'midnight')], m=m, **o)
D['g1-hours-in-a-day'] = [Q('1 day = 24 hours', '24', [
    W('12', 'Went round the clock once', 'Counted the 12 numbers on the clock. The hour hand goes round **2 times** in 1 day.', '2 times round the clock: 12 + 12 = 24 hours.', [
        S('Go round one time', CK((12, 0, '12 hours')), '“From midnight to noon, the hour hand goes round once. **12** hours.”'),
        S('Go round again', NL(0, 24, 12, W=200, t=[(0, 'midnight'), (12, 'noon'), (24, 'midnight')], j=[(0, 12, '12 hours'), (12, 24, '12 hours')]), '“From noon to midnight it goes round again. 12 more hours.”'),
        S('Add both parts', BM([(12, '12', 'y'), (12, '12', 'b')], top='24 hours'), '“**12 + 12 = 24**. 1 day is **24** hours.”')],
        ('It is noon. How many hours until noon tomorrow?', '24', '12'), use='a clock with hands that turn'),
    W('60', 'Mixed up hours and minutes', 'Gave the **minutes in 1 hour**. That is 60. The question asks for hours in 1 day.', '1 hour is 60 minutes. 1 day is 24 hours.', [
        S('Circle the words', E('How many ((hours))', 'in 1 ((day))?'), '“We count **hours**. In one **day**.”'),
        S('Put the 2 facts side by side', TB(['', 'has'], ['1 hour', '60 minutes'], ['1 day', '24 hours'], h=1, hi=[(2, None)]), '“1 hour has 60 minutes. 1 day has **24 hours**.”'),
        S('Check with the day', NL(0, 24, 12, W=200, t=[(0, 'midnight'), (12, 'noon'), (24, 'midnight')], j=[(0, 12, '12 hours'), (12, 24, '12 hours')]), '“12 hours and 12 hours. 1 day is **24** hours.”')],
        ('Which one is 24: minutes in an hour, or hours in a day?', 'hours in a day', 'minutes in an hour'), use='a clock')], short='How many hours?'),
    Q('A new day starts at midnight', 'b) midnight', [
    W('a) noon', 'Chose 12 in the daytime', 'Knows that the new day starts at 12, but chose the 12 in the **daytime**. Noon is the middle of the day.', 'Noon is the middle of the day. Midnight starts a new day.', [
        S('Find noon', DAY((12, 'the sun is high', 'b')), '“At noon it is light. We are at school. It is the **middle** of the day.”'),
        S('Find midnight', DAY((24, 'we sleep', 'r')), '“At **midnight** it is dark. We sleep. This day stops.”'),
        S('Go to the next day', NL(0, 48, 12, W=290, t=[(0, ''), (12, 'noon'), (24, 'midnight'), (36, 'noon'), (48, '')], j=[(0, 24, 'Monday'), (24, 48, 'Tuesday')]), '“Monday stops and Tuesday starts at **midnight**.”')],
        ('It is Monday, 11:59 at night. What day is it 2 minutes later?', 'Tuesday', 'Monday'), show=2, use='a calendar')], short='When does a day start?')]

D['g1-minutes-in-an-hour'] = [Q('1 hour: 60 minutes. A quarter of an hour: 15 minutes', '60; 15', [
    W('25', 'Used 100, not 60', 'Thought of 100: a quarter of 100 is 25. But 1 hour is **60** minutes.', 'Cut 60 minutes into 4 equal parts.', [
        S('Count 1 hour', CK((12, 0), five=2), '“Count by 5s round the clock: 5, 10, 15 ... **60**. Not 100.”'),
        S('Cut 60 into 4 equal parts', BM([(15, '15', 'y'), (15, '15'), (15, '15'), (15, '15')], top='60 minutes'), '“A quarter is 1 of **4** equal parts. 15 + 15 + 15 + 15 = 60.”'),
        S('Show it on the clock', CK((12, 15, '15 minutes'), hi='m', five=1), '“The long hand goes a quarter of the way round. **15** minutes.”')],
        ('How many minutes are in half an hour?', '30', '50'), use='a clock with hands that turn'),
    W('30', 'Used half, not a quarter', 'Gave the minutes in **half** an hour. A quarter is smaller than a half.', 'A quarter is half of a half.', [
        S('Show half an hour', FC((2, 4, '30')), '“Half of the clock is 30 minutes. This is 2 quarters.”'),
        S('Show a quarter', FC((1, 4, '15')), '“A quarter is **1 of 4** equal parts. It is half of 30.”'),
        S('Show it on the clock', CK((12, 15, '15 minutes'), hi='m', five=1), '“From 12 to 3: 5, 10, **15**. A quarter of an hour is 15 minutes.”')],
        ('It is a quarter past 4. How many minutes past 4 is it?', '15', '30'), use='a paper circle folded in 4'),
    W('3', 'Read the 3 on the clock', 'Saw the minute hand on the **3** and wrote 3. Each number on the clock is 5 minutes.', 'From one number to the next is 5 minutes.', [
        S('Find a quarter', CK((12, 15), hi='m'), '“After a quarter of an hour the long hand points to 3.”'),
        S('Count by 5s to the 3', NL(0, 15, 5, j=[(0, 5, '5'), (5, 10, '5'), (10, 15, '5')]), '“3 jumps of 5 minutes: 5, 10, **15**.”'),
        S('Write the minutes', CK((12, 15, '15 minutes'), hi='m', five=1), '“The 3 means **15** minutes.”')],
        ('The long hand points to 4. How many minutes past the hour is it?', '20', '4'), use='a clock with hands that turn')])]


# ================================================================ data
D['g1-make-tally-charts'] = [Q('14 in tally marks: 2 gates and 4 marks', '2 gates and 4 marks', [
    W('Drew 14 single marks', 'No gates', 'Drew 14 marks in a row. The number is right, but it is slow to count.', 'Mark number 5 goes across. That makes a gate.', [
        S('Count 14 in rows of 5', OB((14, 'c', 'b'), per=5), '“5, 10, 11, 12, 13, **14**. Fives are fast to count.”'),
        S('Make 1 gate', TY(5), '“1, 2, 3, 4. Number **5** goes across.”'),
        S('Show 14', TY(14), '“5, 10, 11, 12, 13, **14**. 2 gates and 4 marks.”')],
        ('Show 8 with tally marks.', '1 gate and 3 marks', '8 marks in a row'), use='craft sticks'),
    W('Drew 5 up, 1 across', '6 marks in a gate', 'Drew 5 marks and then 1 across. That gate is **6**, not 5.', '4 marks up, then 1 across. That is 5.', [
        S('Draw 4 marks', TY(4), '“1, 2, 3, 4. Now **stop**.”'), S('Number 5 goes across', TY(5), '“The line across is number **5**. A gate is 5.”'),
        S('Show 14', TY(14), '“5, 10, 11, 12, 13, **14**. 2 gates and 4 marks.”')],
        ('Show 7 with tally marks.', '1 gate and 2 marks', '5 up, 1 across, 1 more'), use='craft sticks'),
    W('Drew 1 gate, 4 marks', 'Thought a gate is 10', 'Used 1 gate for the ten in 14. But 1 gate is 5, so this shows **5 + 4 = 9**.', '1 gate is 5. 10 needs 2 gates.', [
        S('Count 1 gate', TY(5), '“1, 2, 3, 4, **5**. 1 gate is 5, not 10.”'), S('Make 10', TY(10), '“5, **10**. 2 gates make 10.”'),
        S('Put 4 more', TY(14), '“10, 11, 12, 13, **14**. 2 gates and 4 marks.”')],
        ('Show 12 with tally marks.', '2 gates and 2 marks', '1 gate and 2 marks'), use='craft sticks')])]

CV = lambda hi: TB(['Flavor', 'Children'], ['chocolate', '13'], ['vanilla', '7'], h=1, hi=hi)
D['g1-tables'] = [Q('13 chocolate, 7 vanilla: 6 more', '6', [
    W('20', 'Added', 'Added: **13 + 7 = 20**. That is all the children. “How many more” compares the 2 numbers.', '“How many more” means find the difference.', [
        S('Find the 2 numbers', CV([(1, 1), (2, 1)]), '“Chocolate **13**. Vanilla **7**. How many **more**?”'),
        S('Put them side by side', OB((13, 'c', 'b'), (7, 'c', 'y'), per=13, z=18), '“Match them. Some chocolate counters have no partner.”'),
        S('Find the difference', gap(13, 7), '“7 and what make 13? **13 − 7 = 6**. 6 more.”')],
        ('Red: 12 children. Blue: 8 children. How many more chose red?', '4', '20'), use='linking cubes'),
    W('13', 'Wrote the bigger number', 'Wrote how many chose chocolate, **13**. Did not compare it with vanilla.', '13 is all the chocolate. Find only the extra ones.', [
        S('Say what 13 is', CV([(1, None)]), '“13 is how many chose chocolate. The question is how many **more**.”'),
        S('Match 7 with 7', LB(('chocolate', 13, 'b', '13'), ('vanilla', 7, 'y', '7')), '“Look at the part of the long bar that is past the 7.”'),
        S('Count up from 7', hops(7, 13), '“From 7 to 13 is **6** jumps. **6** more.”')],
        ('Cats: 11 children. Dogs: 9 children. How many more chose cats?', '2', '11'), use='linking cubes'),
    W('7', 'Counted the 7', 'Counted up from 7 and counted 7 too: 7, 8, 9, 10, 11, 12, 13 is **7** numbers. Or copied the 7.', 'Count the jumps, not the numbers.', [
        S('Start at 7', LB(('chocolate', 13, 'b', '13'), ('vanilla', 7, 'y', '7')), '“Vanilla has 7. How many more to get to 13?”'),
        S('Count the jumps', hops(7, 13), '“7 is the start. Jump: 8, 9, 10, 11, 12, 13. **6** jumps.”'),
        S('Check', R(13, 7, 6, 'b', (7, 6)), '“7 and 6 make 13. **6** more.”')],
        ('Tea: 14 children. Milk: 9 children. How many more chose tea?', '5', '6'), use='a number line')])]

D['g1-block-diagrams'] = [Q('10 yellow, 3 red: 7 more', '7', [
    W('13', 'Added the columns', 'Added: **10 + 3 = 13**. That is all the children. “How many more” compares the columns.', '“How many more” means find the difference.', [
        S('Read both columns', XT(0), '“Yellow is **10**. Red is **3**.”'),
        S('Look at the extra blocks', LB(('yellow', 10, 'y', '10'), ('red', 3, 'r', '3')), '“How much taller is yellow? Start where red stops.”'),
        S('Count the extra ones', gap(10, 3), '“3 and what make 10? **10 − 3 = 7**. 7 more.”')],
        ('Draw 9 blocks for cats and 4 for dogs. How many more cats?', '5', '13'), use='linking cubes'),
    W('10', 'Counted all the yellow', 'Wrote how many like yellow, **10**. Did not compare it with red.', 'Take away the blocks that match red.', [
        S('Build both towers', XT(0), '“10 yellow cubes. 3 red cubes. Which has **more**?”'),
        S('Take away 3 from yellow', take(10, 3, 'y'), '“3 yellow cubes match the 3 red ones. Take them away.”'),
        S('Count what is left', OB((7, 'c', 'y'), num=1), '“**7** yellow cubes have no partner. 7 more.”')],
        ('Draw 8 blocks for tea and 2 for milk. How many more tea?', '6', '8'), use='linking cubes')], short='How many more?'),
    Q('Mint: 3 children', '3', [
    W('4', 'Read the wrong column', 'Read the column for vanilla, **4**. Or counted the 0 line too: 0, 1, 2, 3 is 4 numbers.', 'Find the name first. Then go up its column.', [
        S('Find the name', BG(('mint', 3), ('lemon', 0), ('vanilla', 4), max=5), '“Read the names under the columns. Point to **mint**.”'),
        S('Go up from 0', BG(('mint', 3), ('lemon', 0), ('vanilla', 4), max=5, hi=0), '“Start at 0. Go up to the top. Look across: **3**.”'),
        S('Count the blocks', OB((3, 'sq', 'o'), num=1), '“1, 2, **3** blocks. **3** children chose mint.”')],
        ('Draw blocks: red 2, blue 6, green 7. How many for blue?', '6', '7'), use='linking cubes')], short='How many chose mint?')]

PG = lambda r, b, **o: TB(['Color', 'Votes'], ['blue', b], ['red', r], h=1, **o)
D['g1-draw-pictograms-1-1'] = [Q('blue: 5 circles, red: 3 circles', 'blue 5, red 3', [
    W('Swapped the rows', 'Did not match the names', 'Drew 3 circles for blue and 5 for red. Each row has its own number.', 'Read the name, then the number in the same row.', [
        S('Read across the blue row', PG(3, 5, hi=[(1, None)]), '“Blue. How many votes? **5**.”'),
        S('Read across the red row', PG(3, 5, hi=[(2, None)]), '“Red. How many votes? **3**.”'),
        S('Draw each row', BG(('blue', 5), ('red', 3), g='pic'), '“Blue gets **5** circles. Red gets **3** circles.”')],
        ('Tea has 2 votes. Milk has 6. How many circles for tea?', '2', '6'), use='counters'),
    W('Wrote 5 and 3', 'Numbers, not pictures', 'Copied the numbers into the graph. A picture graph shows each vote with a **circle**.', 'Draw 1 circle for each vote.', [
        S('Read the key', OB((1, 'c', 'y', '1 vote =')), '“1 circle is **1** vote.”'),
        S('Put 1 circle for each vote', OB((5, 'c', 'y', 'blue'), num=1), '“1, 2, 3, 4, **5**. 5 votes, 5 circles.”'),
        S('Draw both rows', BG(('blue', 5), ('red', 3), g='pic'), '“Now I can **see** it: blue 5, red 3. Blue has more.”')],
        ('Show 4 votes for green in a picture graph. What do you draw?', '4 circles', 'the number 4'), use='counters')], short='Draw the rows'),
    Q('8 votes: draw 8 circles', '8', [
    W('1', 'Used 1 circle for all 8', 'Thought 1 circle shows all 8 votes. The key says 1 circle is only **1** vote.', 'Read the key. Draw 1 circle for each vote.', [
        S('Read the key', OB((1, 'c', 'y', '1 vote =')), '“1 circle is **1** vote.”'),
        S('Match them', OB((8, 'sq', 'b', 'votes'), (8, 'c', 'y', 'circles'), match=1, z=24), '“1 vote, 1 circle. 1 vote, 1 circle ...”'),
        S('Count the circles', OB((8, 'c', 'y'), num=1), '“1, 2, 3 ... **8**. 8 votes need **8** circles.”')],
        ('1 star = 1 book. How many stars for 6 books?', '6', '1'), use='counters')], short='How many circles?')]

LU = lambda **o: BG(('fish', 3), ('rice', 6), ('salad', 2), g='pic', t='tri', **o)
D['g1-interpret-pictograms-1-1'] = [Q('Most teachers had rice', 'rice', [
    W('salad', 'Chose the shortest row', 'Chose the row with the **fewest** triangles. “Most” means the biggest number.', 'Most means the longest row.', [
        S('Say what “most” means', LB(('most', 6, 'g'), ('fewest', 2, 'n')), '“**Most** is the biggest number. Fewest is the smallest.”'),
        S('Count each row', LU(), '“Fish 3. Rice 6. Salad 2.”'),
        S('Find the most', LU(hi=1), '“6 is the biggest number. Most teachers had **rice**.”')],
        ('Draw circles: cats 4, dogs 7, birds 1. Which has the most?', 'dogs', 'birds'), use='counters'),
    W('fish', 'Chose the first row', 'Chose the first name in the graph. Did not count the rows.', 'Count every row before you choose.', [
        S('Count the first row', OB((3, 'tri', 'g', 'fish'), num=1), '“Fish has **3**. Can I stop now?” (No) “Look at the other rows.”'),
        S('Match the rows', OB((3, 'tri', 'g', 'fish'), (6, 'tri', 'g', 'rice'), match=1), '“Fish stops at 3. Rice goes on. Rice has **more**.”'),
        S('Look at all 3 rows', LU(hi=1), '“3, 6 and 2. The most is 6. That is **rice**.”')],
        ('Draw circles: red 2, blue 5, green 3. Which has the most?', 'blue', 'red'), use='counters')])]


# ================================================================ addition and subtraction
D['g1-fact-families-addition-and-subtraction-bonds-within-20'] = [Q('9 + 8 = 17, 8 + 9 = 17, 17 − 9 = 8, 17 − 8 = 9', '8, 9, 8, 9', [
    W('Put the 9 first', 'Started with a part', 'Wrote the take-away fact as 9 − 17. A take-away fact starts with the whole, **17**.', 'Take-away facts start with the whole, 17.', [
        S('Find the whole', PW(17, 9, 8, hi='w'), '“Which number is the biggest? 17. It is the **whole**.”'),
        S('Take a part from the whole', take(17, 9), '“I have 17. I take away 9. **8** are left.”'),
        S('Write both facts', E('((17)) − 9 = 8', '((17)) − 8 = 9'), '“Take away: the **17** always comes first.”')],
        ('Write 1 take-away fact for 7, 6 and 13.', '13 − 7 = 6', 'starts with 7 − 13'), use='17 counters'),
    W('26', 'Added 17 and 9', 'Did not see the minus sign: **17 + 9 = 26**. No number in this family is bigger than 17.', 'Take a part away from the whole.', [
        S('Circle the sign', E('17 ((−)) 9'), '“Take away. The answer is **smaller** than 17.”'),
        S('Cover one part', R(17, 9, '?', 'w', (9, 8)), '“17 is all of it. 9 is one part. What is the other part?”'),
        S('Use the family', PW(17, 9, 8, hi=1), '“9 and 8 make 17. So **17 − 9 = 8** and 17 − 8 = 9.”')],
        ('Family 8, 5, 13. Find 13 − 8.', '5', '21'), show=0, use='17 counters'),
    W('9 for 17 − 9', 'Wrote the same part again', 'Wrote 9 again. If I take away the 9, the **other** part is left. That is 8.', 'Take away one part. The other part is left.', [
        S('Show the 2 parts', OB((9, 'c', 'b', '9'), (8, 'c', 'y', '8'), z=24), '“17 counters: 9 blue and 8 yellow.”'),
        S('Take away the 9 blue ones', OB((9, 'c', 'b', '9', 9), (8, 'c', 'y', '8'), z=24), '“The blue ones are gone. What is left? The **8** yellow ones.”'),
        S('Write it', E('17 − 9 = **8**', '17 − 8 = **9**'), '“Take away 9, 8 is left. Take away 8, 9 is left.”')],
        ('Family 9, 6, 15. Find 15 − 9.', '6', '9'), use='counters in 2 colors')])]

D['g1-related-facts'] = [Q('6 + 3 = 9, so 60 + 30 = 90', '9; 90', [
    W('900', 'Wrote 2 zeros', 'Did 6 + 3 = 9 and then wrote a zero for the 60 **and** a zero for the 30.', '6 tens + 3 tens = 9 tens. 9 tens is 90.', [
        S('Show 60 and 30', MM((sticks(6), '60'), (sticks(3), '30')), '“60 is **6 tens**. 30 is **3 tens**.”'),
        S('Put the tens together', B(90), '“6 tens and 3 tens is **9 tens**.”'),
        S('Write 9 tens', V(['9', '0'], hi=0), '“9 tens, 0 ones. **60 + 30 = 90**”')],
        ('50 + 20 =', '70', '700'), use=BLOCKS),
    W('9', 'Forgot that they are tens', 'Wrote the answer to **6 + 3 = 9** again. 60 and 30 are tens.', '9 ones is 9. 9 tens is 90.', [
        S('Add the ones', MM((B(6), '6'), (B(3), '3')), '“6 ones and 3 ones is 9 **ones**.”'),
        S('Add the tens', MM((sticks(6), '60'), (sticks(3), '30')), '“6 tens and 3 tens is 9 **tens**.”'),
        S('Compare 9 and 90', MM((B(9), '9'), (B(90), '90')), '“9 tens is much more than 9. **60 + 30 = 90**”')],
        ('4 + 2 = 6. Find 40 + 20.', '60', '6'), use=BLOCKS),
    W('63', 'Added 3 ones', 'Added 3 ones, not 3 tens: **60 + 3 = 63**.', '30 is 3 tens. Add tens to tens.', [
        S('Show 30', B(30), '“30 is **3 tens**. It is not 3 ones.”'),
        S('Put 3 tens with 60', B(90, n={'t': 3}), '“6 tens and 3 more **tens** is 9 tens.”'),
        S('Count the tens', NL(60, 90, 10, j=[(60, 70, '+ 10'), (70, 80, '+ 10'), (80, 90, '+ 10')]), '“60, 70, 80, **90**. 60 + 30 = 90”')],
        ('50 + 40 =', '90', '54'), use=BLOCKS)])]

D['g1-add-and-subtract-1s'] = [Q('34 + 5 = 39, 78 − 6 = 72', '39; 72', [
    W('18', 'Took 6 from the tens', 'Took 6 tens, not 6 ones: **78 − 60 = 18**.', '6 is 6 ones. Take it from the 8 ones.', [
        S('Make 78', B(78), '“7 tens and 8 ones. The 6 is 6 **ones**.”'),
        S('Take away 6 ones', B(78, x={'o': 6}), '“I take 6 small cubes. The tens **stay**.”'),
        S('Count what is left', B(72), '“7 tens and 2 ones. **78 − 6 = 72**”')],
        ('59 − 4 =', '55', '19'), use=BLOCKS),
    W('38', 'Counted the 34', 'Counted on for 34 + 5 but said 34 first: 34, 35, 36, 37, 38.', 'Start at 34. The first jump lands on 35.', [
        S('Make 34', B(34), '“I have 34 already. I do not count it again.”'),
        S('Jump 5 times', hops(34, 39), '“35, 36, 37, 38, **39**.”'),
        S('Check with cubes', B(39, n={'o': 5}), '“4 ones and 5 ones is 9 ones. **34 + 5 = 39**”')],
        ('62 + 4 =', '66', '65'), use=BLOCKS)], short='34 + 5 and 78 − 6'),
    Q('Start at 18, count back 5: end at 13', '13', [
    W('14', 'Counted the 18', 'Said 18 as number 1: 18, 17, 16, 15, 14. The first jump back lands on 17.', '18 is the start. Count the jumps back.', [
        S('Stand on 18', NL(12, 19, 1, m=[(18, 'start', 'b')]), '“I start at 18. I did not jump yet.”'),
        S('Jump back 5 times', hops(18, 13, 12, 19), '“17, 16, 15, 14, **13**. 5 jumps.”'),
        S('Check with counters', take(18, 5), '“18 take away 5. **13** are left.”')],
        ('Start at 16. Count back 4. Where do you end?', '12', '13'), use='a number line on the floor'),
    W('23', 'Counted on', 'Went forward: **18 + 5 = 23**. Count **back** means the numbers get smaller.', 'Back means smaller numbers.', [
        S('Circle the word', E('Count ((back)) 5'), '“Back. Do the numbers get bigger or **smaller**?”'),
        S('Jump back 5 times', hops(18, 13, 12, 19), '“17, 16, 15, 14, **13**.”'),
        S('Write it', E('18 − 5 = **13**'), '“13 is smaller than 18. I end at **13**.”')],
        ('Start at 17. Count back 3. Where do you end?', '14', '20'), use='a number line on the floor')], short='Count back 5')]

D['g1-add-three-1-digit-numbers'] = [Q('6 + 8 + 4 = 18', '18', [
    W('14', 'Added only 2 numbers', 'Added only **6 + 8 = 14** and forgot the 4.', 'Tick each number when you use it.', [
        S('Show all 3 numbers', OB((6, 'c', 'b', '6'), (8, 'c', 'y', '8'), (4, 'c', 'r', '4'), z=26), '“How many numbers do I add? **3**.”'),
        S('Make 10 first', F(6, 4, n=1), '“6 and 4 make **10**. I used the 6 and the 4.”'),
        S('Add the last number', F(10, 8), '“10 and 8 more. **6 + 8 + 4 = 18**”')],
        ('7 + 5 + 3 =', '15', '12'), use=TEN),
    W('10', 'Stopped at 10', 'Made 10 with **6 + 4 = 10** and stopped. The 8 is not used yet.', 'After you make 10, add the number that is left.', [
        S('Make 10', F(6, 4, n=1), '“6 and 4 make 10. Good.”'),
        S('Find the number that is left', E('6 + ((8)) + 4'), '“I used 6 and 4. The **8** is still here.”'),
        S('Add the 8', F(10, 8), '“10 + 8 = **18**.”')],
        ('9 + 6 + 1 =', '16', '10'), show=2, use=TEN)], short='6 + 8 + 4'),
    Q('8 + 7 = 15', '7', [
    W('23', 'Added 8 and 15', 'Added the 2 numbers: **8 + 15 = 23**. But 15 is the whole.', '15 is the whole. Find the other part.', [
        S('Show the whole', R(15, 8, '?', 'w', (8, 7)), '“15 is all of it. 8 is one part.”'),
        S('Fill up to 15', F(8, 7), '“8 and 2 make 10. 5 more make 15. That is **7** yellow ones.”'),
        S('Check', PW(15, 8, 7, hi=1), '“**8 + 7 = 15**. The missing number is 7.”')],
        ('9 + ? = 14, so ? =', '5', '23'), show=0, use=TEN),
    W('8', 'Counted the 8', 'Counted up from 8 and counted 8 too: 8, 9, 10, 11, 12, 13, 14, 15 is **8** numbers.', 'Count the jumps, not the numbers.', [
        S('Start with 8', F(8), '“I have 8. I want 15.”'),
        S('Count the jumps', hops(8, 15), '“9, 10, 11, 12, 13, 14, 15. That is **7** jumps.”'),
        S('Check', F(8, 7), '“8 and **7** make 15.”')],
        ('7 + ? = 12, so ? =', '5', '6'), use=TEN)], short='8 + ? = 15')]

D['g1-subtract-across-10'] = [Q('13 − 5 = 8', '8', [
    W('12', 'Took the 3 from the 5', 'Took the small digit from the big one: **5 − 3 = 2**. Then wrote 1 ten and 2 ones.', 'Take 3 to get to 10. Then take 2 more.', [
        S('Make 13', OB((13, 'c', 'b'), per=10, gap=5), '“10 and 3. I need to take away **5**. There are only 3 extra ones.”'),
        S('Take 3. Get to 10', take(13, 3), '“13 − 3 = **10**. I took 3. I need to take 2 more.”'),
        S('Take 2 more', take(13, 5), '“10 − 2 = 8. **13 − 5 = 8**”')],
        ('14 − 6 =', '8', '12'), use=TEN),
    W('5', 'Took 5 again from 10', 'Took 3 to get to 10, then took all 5: **10 − 5 = 5**. That takes away 8, not 5.', 'Break the 5 into 3 and 2.', [
        S('Break apart the 5', PW(5, 3, 2), '“5 is **3** and **2**. 3 takes me to 10.”'),
        S('Jump back to 10', L(10, (13, 10, '− 3')), '“3 are used. Only **2** are left to take away.”'),
        S('Jump back 2 more', L(8, (13, 10, '− 3'), (10, 8, '− 2')), '“10 − 2 = 8. **13 − 5 = 8**”')],
        ('12 − 6 =', '6', '4'), show=2, use=TEN),
    W('9', 'Counted the 13', 'Counted back but said 13 first: 13, 12, 11, 10, 9.', '13 is the start. The first jump lands on 12.', [
        S('Start on 13', NL(7, 14, 1, m=[(13, 'start', 'b')]), '“I am on 13. I did not jump yet.”'),
        S('Jump back 5 times', hops(13, 8, 7, 14), '“12, 11, 10, 9, **8**. 5 jumps.”'),
        S('Check with counters', take(13, 5), '“13 take away 5. **8** are left.”')],
        ('11 − 4 =', '7', '8'), use='a number line')], short='13 − 5'),
    Q('6 + 2 = 8, 7 − 4 = 3, 17 − 9 = 8', '8, 3, 8', [
    W('11 for 7 − 4', 'Added every time', 'Added all 3 times. For the second one: **7 + 4 = 11**. The sign is minus.', 'Circle the sign before you start.', [
        S('Circle the sign', C(7, 4, M), '“Is this plus or **minus**? Minus. Take away.”'),
        S('Take away 4', OB((7, 'c', 'b', '', 4)), '“7 counters. 4 go away. **3** are left.”'),
        S('Write the answer', C(7, 4, M, ans='3'), '“**7 − 4 = 3**. The answer is smaller than 7.”')],
        ('9 − 2 =', '7', '11'), use='counters')], short='+ or −')]

BAR9 = lambda hi='': R(12, 9, '?', hi, (9, 3))
D['g1-find-the-missing-number-within-20'] = [Q('9 + 3 = 12', '3', [
    W('21', 'Added the 2 numbers', 'Added: **12 + 9 = 21**. But 12 is the whole and 9 is one part.', 'The long bar is the whole. Find the other part.', [
        S('Find the whole', BAR9('w'), '“The long bar is **12**. It is all of it.”'),
        S('Find the part you know', BAR9('a'), '“9 is one part. The other part is small. Can it be 21?” (No)'),
        S('Fill up to 12', F(9, 3), '“9 and **3** make 12. **9 + 3 = 12**”')],
        ('8 + ? = 13, so ? =', '5', '21'), show=0, use=TEN),
    W('4', 'Counted the 9', 'Counted up from 9 and counted 9 too: 9, 10, 11, 12 is **4** numbers.', 'Count the jumps, not the numbers.', [
        S('Start at 9', F(9), '“I have 9. I want 12.”'),
        S('Count the jumps', hops(9, 12, 8, 13), '“9 to 10, to 11, to 12. That is **3** jumps.”'),
        S('Check', F(9, 3), '“9 and 3 more is 12. The missing number is **3**.”')],
        ('8 + ? = 11, so ? =', '3', '4'), use=TEN),
    W('9', 'Copied the 9', 'Wrote the 9 again. 9 and 9 make 18, not 12.', 'Test your number: do the 2 parts make 12?', [
        S('Test 9', E('9 + 9 = **18**'), '“Does 9 and 9 make 12?” (No) “It is too big.”'),
        S('Look at the bar', BAR9('b'), '“The ? part is much **smaller** than the 9 part.”'),
        S('Take 9 from 12', take(12, 9), '“12 take away 9. **3** are left. 9 + 3 = 12”')],
        ('7 + ? = 11, so ? =', '4', '7'), use='12 counters')])]

D['g1-compare-number-sentences'] = [Q('13 + 5 < 13 + 9', '<', [
    W('>', 'Turned the sign round', 'The sign opens to 13 + 5. That is the **smaller** side.', 'The open side goes to the bigger number.', [
        S('Compare the 2 sides', BM([(13, '13', 'b'), (5, '5', 'y')], [(13, '13', 'b'), (9, '9', 'y')]), '“Both start with 13. 9 is more than 5. This side is **bigger**.”'),
        S('Look at the sign', E('small **<** BIG'), '“The **open** side looks at the bigger number.”'),
        S('Write the sign', E('13 + 5 ((<)) 13 + 9'), '“13 + 5 is less than 13 + 9.”')],
        ('Write <, > or = between 12 + 3 and 12 + 7.', '<', '>'), use='linking cubes'),
    W('=', 'Looked only at the 13', 'Saw 13 on both sides and stopped. Did not look at the 5 and the 9.', 'The 13 is the same. Now compare 5 and 9.', [
        S('Find what is the same', E('**13** + 5', '**13** + 9'), '“13 and 13. The same.”'),
        S('Compare what is left', OB((5, 'c', 'b', '5'), (9, 'c', 'y', '9'), match=1, z=26), '“5 and 9. Not the same. **9** is more.”'),
        S('Write the sign', E('13 + 5 ((<)) 13 + 9'), '“18 is less than 22.”')],
        ('Write <, > or = between 11 + 4 and 11 + 6.', '<', '='), use='linking cubes')], short='<, > or =')
    , Q('20 − 7 = 8 + 5 is True', 'True', [
    W('False', 'Did not work out 8 + 5', 'Found 20 − 7 = 13, looked at the 8 and said “not the same”. The other side is 8 **+ 5**.', 'Work out both sides. Then compare.', [
        S('Work out the left side', take(20, 7), '“20 take away 7. **13** are left.”'),
        S('Work out the right side', F(8, 5), '“8 and 5 is **13**.”'),
        S('Compare', BS('20 − 7', '8 + 5'), '“13 and 13. Both sides are the same. **True**.”')],
        ('True or False? 15 − 6 = 4 + 5', 'True', 'False'), show=2, use='2 colors of cubes')], short='True or False')]

D['g1-missing-number-problems'] = [Q('20 + 9 = 25 + 4', '4', [
    W('29', 'Wrote the total', 'Worked out the left side, **20 + 9 = 29**, and wrote 29.', '= means the same on both sides.', [
        S('Show both sides', BS('20 + 9', '25 + ?'), '“Both sides must be the **same**.”'),
        S('Work out the left side', BM([(20, '20', 'b'), (9, '9', 'y')], [(25, '25', 'b'), (4, '?', 'd')]), '“20 + 9 = 29. The right side must be 29 too.”'),
        S('Count up from 25', hops(25, 29, 24, 30), '“26, 27, 28, 29. **4** more. 20 + 9 = 25 + **4**”')],
        ('10 + 8 = 15 + ?, so ? =', '3', '18'), use=BLOCKS),
    W('9', 'Copied the 9', 'Wrote 9 again. But 25 is more than 20, so we need **less** than 9.', '25 is 5 more than 20. So we need 5 less than 9.', [
        S('Compare 20 and 25', BM([(20, '20', 'b'), (9, '9', 'y')], [(25, '25', 'b'), (4, '?', 'd')]), '“The bars are the same length. 25 is longer than 20.”'),
        S('Move 5 from the 9', OB((9, 'c', 'y', '', 5)), '“5 of the 9 are in the 25 already. How many are left? **4**.”'),
        S('Check both sides', BS('20 + 9', '25 + 4'), '“29 and 29. The missing number is **4**.”')],
        ('30 + 7 = 32 + ?, so ? =', '5', '7'), use=BLOCKS)], short='20 + 9 = 25 + ?'),
    Q('53 − 9 = 50 − 6', '6', [
    W('44', 'Wrote the answer of 53 − 9', 'Worked out the left side, **53 − 9 = 44**, and wrote 44.', 'Both sides are 44. What do I take from 50?', [
        S('Work out the left side', L(44, (53, 50, '− 3'), (50, 44, '− 6')), '“53 − 9: back 3, then back 6. I am at **44**.”'),
        S('Look at the right side', BS('44', '50 − ?'), '“50 take away what is **44**?”'),
        S('Jump from 50 to 44', hops(50, 44, 43, 51), '“49, 48, 47, 46, 45, 44. **6** jumps. 53 − 9 = 50 − **6**”')],
        ('42 − 5 = 40 − ?, so ? =', '3', '37'), show=2, use=BLOCKS),
    W('12', 'Took away 3 more', 'Started at 50, not 53, and took away 3 **more**: 9 + 3 = 12.', 'Start 3 lower, so take away 3 less.', [
        S('Go from 53 to 44', L(44, (53, 50, '− 3'), (50, 44, '− 6')), '“9 is 3 and 6. The first jump takes me to 50.”'),
        S('Start at 50', L(44, (50, 44, '− 6')), '“At 50 the 3 are gone already. Only **6** are left to take away.”'),
        S('Check both sides', BS('53 − 9', '50 − 6'), '“44 and 44. The missing number is **6**.”')],
        ('64 − 8 = 60 − ?, so ? =', '4', '12'), use=BLOCKS)], short='53 − 9 = 50 − ?')]


# ================================================================ word problems
D['g1-word-problems-join-and-take-away'] = [Q('6 beads, some more, now 13: Lina got 7', '7', [
    W('19', 'Added', 'Saw “more” and added: **6 + 13 = 19**. But 13 is what Lina has at the end.', '13 is the whole, at the end. Find the part Lina got.', [
        S('Tell the story', E('6 + ? = **13**'), '“First 6. Then some more. **Now 13**.”'),
        S('Find the whole', R(13, 6, '?', 'w', (6, 7)), '“13 is all the beads. 6 is one part.”'),
        S('Fill up to 13', F(6, 7), '“6 and **7** make 13. Lina got **7** beads.”')],
        ('Ali has 5 cars. Ali gets more. Now Ali has 12. How many did Ali get?', '7', '17'), use='13 beads or counters'),
    W('13', 'Wrote the total', 'Wrote how many beads Lina has now, **13**. The question is how many Lina **got**.', 'Lina had 6 of them before. Take those away.', [
        S('Read the question', E('How many beads', 'Lina ((got))?'), '“Not how many Lina has. How many Lina **got**.”'),
        S('Show the end', take(13, 6), '“13 beads now. 6 of them were there before. Cross them out.”'),
        S('Count the new beads', OB((7, 'c', 'b'), num=1), '“**7** beads are new. Lina got **7**.”')],
        ('A bus has 4 children. More get on. Now 11. How many got on?', '7', '11'), use='13 beads or counters'),
    W('8', 'Counted the 6', 'Counted up from 6 and counted 6 too: 6, 7, 8, 9, 10, 11, 12, 13 is **8** numbers.', 'Count the jumps, not the numbers.', [
        S('Start with 6', OB((6, 'c', 'b')), '“Lina has 6. The next bead makes **7**.”'),
        S('Count the jumps', hops(6, 13), '“7, 8, 9, 10, 11, 12, 13. That is **7** jumps.”'),
        S('Check', R(13, 6, 7, 'b', (6, 7)), '“6 and 7 make 13. Lina got **7** beads.”')],
        ('Sara has 8 pens. Sara gets more. Now Sara has 12. How many more?', '4', '5'), use='13 beads or counters')])]

SF = lambda hi='': R('?', 8, 7, hi, (8, 7))
D['g1-word-problems-put-together-and-take-apart'] = [Q('8 spoons and 7 forks: 15 in all', '15', [
    W('1', 'Took away', 'Took away: **8 − 7 = 1**. That tells how many more spoons there are, not how many in all.', '“In all” means put the parts together.', [
        S('Circle the words', E('How many ((in all))?'), '“In all: we put the spoons and the forks **together**.”'),
        S('Show the 2 parts', SF('w'), '“8 is one part. 7 is one part. The whole is **missing**.”'),
        S('Put them together', F(8, 7), '“8 and 2 make 10. 5 more is 15. **8 + 7 = 15**”')],
        ('There are 9 cups and 6 plates. How many in all?', '15', '3'), use=TEN),
    W('14', 'Counted the 8 again', 'Counted on but said 8 first: 8, 9, 10, 11, 12, 13, 14.', 'I have 8 already. The first fork is number 9.', [
        S('Make 8', OB((8, 'c', 'b', 'spoons')), '“8 spoons. I have counted them already.”'),
        S('Count on 7', hops(8, 15), '“9, 10, 11, 12, 13, 14, **15**. 7 jumps.”'),
        S('Check with 10', F(8, 7), '“10 and 5 is 15. There are **15** in all.”')],
        ('There are 7 pens and 5 books. How many in all?', '12', '11'), use=TEN),
    W('16', 'Used the double', 'Used **8 + 8 = 16**. But there are only 7 forks, so it is 1 less.', '7 is 1 less than 8. The total is 1 less than 16.', [
        S('Match the 2 rows', OB((8, 'c', 'b', 'spoons'), (7, 'c', 'y', 'forks'), match=1, z=24), '“Every fork has a spoon. 1 spoon has **no** partner.”'),
        S('Use the double 7', OB((7, 'c', 'b'), (7, 'c', 'y')), '“7 + 7 = 14. That is 7 spoons and 7 forks.”'),
        S('Add 1 more spoon', F(8, 7), '“14 and 1 more is 15. **8 + 7 = 15**”')],
        ('There are 7 cats and 6 dogs. How many in all?', '13', '14'), use=TEN)])]

AM = LB(('Maryam', 6, 'b', '6'), ('Ali', 13, 'g', '13'))
D['g1-word-problems-how-many-more-how-many-fewer'] = [Q('Ali 13, Maryam 6: Ali has 7 more', '7', [
    W('19', 'Added', 'Saw the word “more” and added: **13 + 6 = 19**. That is all the marbles together.', '“How many more than” compares 2 numbers.', [
        S('Circle the words', E('How many ((more))', '((than)) Maryam?'), '“More **than**. We compare Ali and Maryam.”'),
        S('Put the bars side by side', AM, '“Ali has the longer bar. How much longer?”'),
        S('Find the difference', gap(13, 6, ['Ali', 'Maryam']), '“6 and what make 13? **13 − 6 = 7**. Ali has 7 more.”')],
        ('Omar has 11 pens. Sara has 5. How many more does Omar have?', '6', '16'), use='linking cubes in 2 colors'),
    W('13', 'Wrote how many Ali has', 'Wrote all of Ali\'s marbles, **13**. The question asks only for the **extra** ones.', 'Match 6 with 6. Count the extra ones.', [
        S('Build both rows', OB((13, 'c', 'g'), (6, 'c', 'b'), per=13, z=18), '“Ali has 13. Maryam has 6. 6 of them match.”'),
        S('Take away the ones that match', take(13, 6, 'g'), '“Take 6 from the 13. These have a partner.”'),
        S('Count the extra ones', OB((7, 'c', 'g'), num=1), '“**7** marbles have no partner. Ali has **7** more.”')],
        ('Hind has 12 stickers. Noor has 8. How many more does Hind have?', '4', '12'), use='linking cubes in 2 colors'),
    W('8', 'Counted the 6', 'Counted up from 6 and counted 6 too: 6, 7, 8, 9, 10, 11, 12, 13 is **8** numbers.', 'Count the jumps, not the numbers.', [
        S('Start where Maryam stops', AM, '“Maryam stops at 6. Ali goes on to 13.”'),
        S('Count the jumps', hops(6, 13), '“7, 8, 9, 10, 11, 12, 13. **7** jumps.”'),
        S('Check', E('6 + 7 = 13', '13 − 6 = **7**'), '“6 and 7 more is 13. Ali has **7** more.”')],
        ('Ali is 9. A cousin is 14. How many years older is the cousin?', '5', '6'), use='a number line')])]

D['g1-solve-one-step-word-problems-within-20-using-bar-models'] = [Q('11 pencils and 3 more: 14 pencils', '14', [
    W('Put 14 in a part', '14 in the wrong box', 'Found 14 but wrote it in a small box. 14 is the **whole**. It goes in the long bar.', 'The long bar is all of it. The small boxes are the parts.', [
        S('Read the parts', OB((11, 'pencil', 'y'), (3, 'pencil', 'b'), per=6, z=36), '“11 pencils is one part. 3 more is the other part.”'),
        S('Fill in the 2 parts', R('?', 11, 3, 'ab', (11, 3)), '“**11** goes in the big part. **3** goes in the small part.”'),
        S('Write the whole on top', R(14, 11, 3, 'w', (11, 3)), '“11 + 3 = 14. **14** goes on top. It is all of them.”')],
        ('10 cars. 4 more come. Which number goes in the long bar?', '14', '10 or 4'), show=2, use='a bar model on the board'),
    W('8', 'Made 11 the whole', 'Put 11 on top, as the whole, and took away 3: **11 − 3 = 8**. But 3 more pencils **come**.', 'More pencils come. The number gets bigger.', [
        S('Act out the story', OB((11, 'pencil', 'y'), (3, 'pencil', 'b'), per=6, z=36), '“11 pencils. Ali **brings** 3 more. Are there more or fewer now?” (More)'),
        S('Find the 2 parts', R('?', 11, 3, 'ab', (11, 3)), '“11 and 3 are the parts. We do not know the whole.”'),
        S('Put the parts together', F(11, 3), '“11, 12, 13, 14. **11 + 3 = 14** pencils”')],
        ('12 birds. 5 more come. How many now?', '17', '7'), use='14 pencils'),
    W('13', 'Counted the 11 again', 'Counted on but said 11 first: 11, 12, 13.', 'I have 11 already. The first new pencil is number 12.', [
        S('Start with 11', F(11), '“I have 11. I do not count 11 again.”'),
        S('Jump 3 times', hops(11, 14, 10, 15), '“12, 13, **14**. 3 jumps.”'),
        S('Write it in the bar', R(14, 11, 3, 'w', (11, 3)), '“The whole is **14** pencils.”')],
        ('13 cups. 4 more come. How many now?', '17', '16'), use=TEN)])]

D['g1-doubling-and-halving'] = [Q('Double 9 = 18', '18', [
    W('11', 'Added 2', 'Thought double means 2 more: **9 + 2 = 11**. Double means 2 **of the same number**.', 'Double 9 is 9 and 9.', [
        S('Make 9', OB((9, 'c', 'r'), z=26), '“This is 9.”'),
        S('Make the same again', OB((9, 'c', 'r'), (9, 'c', 'y'), z=26), '“Double: make **the same** again. 9 and 9.”'),
        S('Count all', F(9, 9), '“9 + 9 = 18. Double 9 is **18**.”')],
        ('Double 6 =', '12', '8'), use=TEN),
    W('99', 'Wrote 9 two times', 'Wrote the 9 next to the 9. That says **ninety-nine**. Double means 9 + 9.', 'Double means add the number to itself.', [
        S('Look at 99', B(99), '“99 is 9 tens and 9 ones. That is far too many.”'),
        S('Make 9 and 9', OB((9, 'c', 'r'), (9, 'c', 'y'), z=26), '“Double 9 is 9 ones and 9 ones.”'),
        S('Fill the ten first', F(9, 9), '“9 and 1 is 10. 8 more is 18. **9 + 9 = 18**”')],
        ('Double 7 =', '14', '77'), use=TEN),
    W('17', 'Counted the 9 again', 'Counted on but said 9 first: 9, 10, 11 ... 17 is 9 numbers.', 'I have 9 already. The next one is 10.', [
        S('Make 9', F(9), '“I have 9. I do not count it again.”'),
        S('Put 1 more', F(9, 1), '“The next counter is number **10**.”'),
        S('Put the other 8', F(9, 9), '“11, 12 ... 18. Double 9 is **18**.”')],
        ('Double 8 =', '16', '15'), use=TEN)])]


# ================================================================ temperature and money
TH = lambda **o: NL(0, 20, 2, t=[(0, '0'), (10, '10'), (20, '20')], **o)
D['g1-temperature'] = [Q('1 mark = 2 °C. The arrow is at 12 °C', '2; 12 °C', [
    W('6 °C', 'Counted each mark as 1', 'Counted 6 marks from 0 and wrote 6. On this scale each mark is worth **2**.', 'Find what 1 mark is worth first.', [
        S('Count from 0 to 10', NL(0, 10, 2, t=[(0, '0'), (10, '10')], j=[(i * 2, i * 2 + 2, str(i + 1)) for i in range(5)]), '“How many jumps from 0 to 10? **5**. Not 10 jumps.”'),
        S('Find 1 mark', NL(0, 10, 2, j=[(i, i + 2, '2') for i in range(0, 10, 2)]), '“Count by 2s: 2, 4, 6, 8, 10. Yes. **1 mark is 2**.”'),
        S('Count by 2s to the arrow', NL(0, 20, 2, m=[(12, '12', 'r')]), '“2, 4, 6, 8, 10, **12**. It is **12 °C**.”')],
        ('Marks go 0, ?, ?, ?, ?, 10. The arrow is on mark 3 after 0. Read it.', '6 °C', '3 °C'), use='a thermometer'),
    W('11 °C', '1 more after 10', 'Read 10, then counted the next mark as **1**: 11. The next mark is 2 more.', 'From 10, the next mark is 2 more: 12.', [
        S('Start at 10', TH(m=[(10, '10', 'b')]), '“Go to 10 first. The arrow in the question is 1 mark after it.”'),
        S('Look at the marks to 20', NL(10, 20, 2, j=[(i, i + 2, '2') for i in range(10, 20, 2)]), '“5 jumps from 10 to 20. Each jump is **2**.”'),
        S('Read the arrow', TH(m=[(12, '12', 'r')]), '“1 mark after 10 is **12**. It is **12 °C**.”')],
        ('A scale goes up in 2s. The arrow is 1 mark after 20. Read it.', '22 °C', '21 °C'), use='a thermometer'),
    W('10 °C', 'Read the nearest number', 'Read the number near the arrow, **10**. The arrow is 1 mark after it.', 'Put a finger on the arrow. Go straight down.', [
        S('Go down from the arrow', TH(m=[(12, '?', 'r')]), '“Is the arrow right on 10?” (No) “It is **1 mark** more.”'),
        S('Write all the numbers', NL(0, 20, 2), '“Each mark is 2: 0, 2, 4, 6, 8, 10, **12** ...”'),
        S('Read the arrow', NL(0, 20, 2, m=[(12, '12', 'r')]), '“The arrow is on **12**. It is **12 °C**.”')],
        ('A scale goes up in 2s. The arrow is 2 marks after 10. Read it.', '14 °C', '10 °C'), use='a thermometer')])]

D['g1-count-money-pence-us-dollars-cents'] = [Q('10, 5, 25, 1 and 10 dh make 51 dh', '51 dh', [
    W('5 dh', 'Counted the coins', 'Counted 5 coins. A coin can be worth more than 1. We add what is **on** the coins.', 'Read the number on each coin. Add the numbers.', [
        S('Look at one coin', MO('25d'), '“This is 1 coin. How much is it worth? **25** dirhams.”'),
        S('Put the biggest first', MO('25d', '10d', '10d', '5d', '1d'), '“25, 10, 10, 5, 1. Start with the biggest.”'),
        S('Add as you go', TB(['25', '10', '10', '5', '1'], ['25', '35', '45', '50', '51'], hi=[(1, 4)], z=20), '“25, 35, 45, 50, **51**. It is **51 dh**.”')],
        ('You have a 25 dh, a 10 dh and a 5 dh coin. How much money?', '40 dh', '3 dh'), use='real or paper coins'),
    W('41 dh', 'Missed a 10', 'Used only one 10 dh coin: **25 + 10 + 5 + 1 = 41**. There are 2 of them.', 'Move each coin when you count it.', [
        S('Put the same coins together', MO('25d', '10d', '10d', '5d', '1d'), '“How many 10 dh coins? **2**.”'),
        S('Count the tens', L(45, (25, 35, '+ 10'), (35, 45, '+ 10')), '“25, 35, **45**. Two tens, two jumps.”'),
        S('Add the small coins', L(51, (45, 50, '+ 5'), (50, 51, '+ 1')), '“45 and 5 is 50. 1 more is 51. **51 dh**”')],
        ('You have 25 dh, 10 dh, 10 dh and 1 dh. How much money?', '46 dh', '36 dh'), use='real or paper coins'),
    W('31 dh', 'Counted 25 as 5', 'Used 5 for the 25 dh coin: **10 + 10 + 5 + 5 + 1 = 31**.', 'Read both digits: 25, not 5.', [
        S('Compare 2 coins', MO('25d', '5d'), '“Read them: **twenty-five** and five. Not the same.”'),
        S('Start with 25', MO('25d', '10d', '10d', '5d', '1d'), '“The biggest coin is 25. Say **25** first.”'),
        S('Add the others', TB(['25', '10', '10', '5', '1'], ['25', '35', '45', '50', '51'], hi=[(1, 4)], z=20), '“25, 35, 45, 50, **51**. It is **51 dh**.”')],
        ('You have a 25 dh, a 5 dh and a 1 dh coin. How much money?', '31 dh', '11 dh'), use='real or paper coins')])]


# ================================================================ equal groups
G4 = lambda n, **o: G(*[4] * n, **o)
D['g1-make-equal-groups'] = [Q('5 equal groups of 4', '5 groups of 4', [
    W('4 groups of 5', 'Swapped the 2 numbers', 'Wrote how many are in each group first. The first number is how many **groups**.', 'Count the rings first. Then count inside 1 ring.', [
        S('Count the groups', G(4, 4, 4, 4, 4, w=['1', '2', '3', '4', '5'], c='r'), '“Point to each ring: 1, 2, 3, 4, **5** groups.”'),
        S('Count inside 1 group', G(4, c='r', w='4 in 1 group'), '“1, 2, 3, **4**. There are 4 in each group.”'),
        S('Say the sentence', G4(5, w='4', c='r'), '“There are **5** equal groups of **4**.”')],
        ('Draw 3 rings with 6 dots in each. ? equal groups of ?', '3 groups of 6', '6 groups of 3'), show=0, use='counters and 5 plates'),
    W('5 groups of 20', 'Counted all the counters', 'Counted all 20 counters. “Groups of” asks how many are in **1** group.', 'Look at 1 ring only. Count inside it.', [
        S('Cover 4 groups', G(4, c='r'), '“Look at only **1** group. How many are in it? **4**.”'),
        S('Look at the next group', G(4, 4, w='4', c='r'), '“4 again. The groups are **equal**.”'),
        S('Say the sentence', G4(5, w='4', c='r'), '“**5** equal groups of **4**. All together that is 20.”')],
        ('Draw 4 rings with 2 dots in each. ? equal groups of ?', '4 groups of 2', '4 groups of 8'), show=0, use='counters and 5 plates')])]

D['g1-add-equal-groups'] = [Q('2 groups of 7: 7 + 7 = 14', '14', [
    W('2 + 7 = 9', 'Added groups and size', 'Added the number of groups and the number in each group. But 2 only says how many groups.', 'Write the 7 one time for each group.', [
        S('Make 2 groups of 7', G(7, 7, w='7'), '“How many in this group? 7. And in this one? **7**.”'),
        S('Write a number for each group', E('**7** + **7**'), '“2 groups, so I write 7 **two times**.”'),
        S('Add', F(7, 7), '“**7 + 7 = 14**. There are 14, not 9.”')],
        ('2 equal groups. 5 in each group. Write the addition.', '5 + 5 = 10', '2 + 5 = 7'), show=0, use='counters and 2 plates'),
    W('Wrote seven 2s', 'Made 7 groups of 2', 'Wrote 2 + 2 + 2 + 2 + 2 + 2 + 2. The total is 14 too, but that is 7 groups of 2.', 'Add the number that is in each group.', [
        S('This is 7 groups of 2', G(*[2] * 7, w='2'), '“7 rings. 2 in each. This is **not** our problem.”'),
        S('This is 2 groups of 7', G(7, 7, w='7'), '“2 rings. **7** in each. This is our problem.”'),
        S('Write what is in each ring', E('7 + 7 = **14**'), '“7 and 7. The addition is **7 + 7 = 14**.”')],
        ('2 equal groups. 4 in each group. Write the addition.', '4 + 4 = 8', '2 + 2 + 2 + 2 = 8'), use='counters and 2 plates')], short='2 groups of 7'),
    Q('4 + 4 + 4 + 4 = 16', '16', [
    W('4 + 4 = 8', 'Added groups and size', 'Added **4** groups and **4** in each group. The picture has 4 groups, so we write four 4s.', 'Write the 4 one time for each group.', [
        S('Count the groups', G(4, 4, 4, 4, w=['1', '2', '3', '4']), '“1, 2, 3, **4** groups.”'),
        S('Write 4 under each group', G4(4, w='4'), '“4 in this one. 4 in this one ... I write 4 **four times**.”'),
        S('Add by 4s', NL(0, 16, 4, j=[(i, i + 4, '4') for i in range(0, 16, 4)]), '“4, 8, 12, 16. **4 + 4 + 4 + 4 = 16**”')],
        ('Draw 3 rings with 3 dots in each. Write the addition.', '3 + 3 + 3 = 9', '3 + 3 = 6'), use='counters and 4 plates')], short='The picture')]

D['g1-introduce-the-multiplication-symbol'] = [Q('4 + 4 + 4 = 12, so 3 × 4 = 12', '3 × 4 = 12', [
    W('7', 'Added 3 and 4', 'Wrote the × sign but added: **4 + 3 = 7**. The sign × means **groups of**.', '3 × 4 means 3 groups of 4.', [
        S('Read the sign', E('3 ((×)) 4'), '“Say: 3 **groups of** 4.”'),
        S('Make 3 groups of 4', G4(3, w='4'), '“1 group, 2 groups, 3 groups. 4 in each.”'),
        S('Count all', NL(0, 12, 4, j=[(0, 4, '4'), (4, 8, '4'), (8, 12, '4')]), '“4, 8, **12**. **3 × 4 = 12**”')],
        ('Draw 2 rings with 5 dots in each. 2 × 5 =', '10', '7'), use='counters and 3 plates'),
    W('4 × 3', 'Swapped the 2 numbers', '4 × 3 says 4 groups of 3. The total is 12 too, but the picture shows **3** groups of **4**.', 'First the groups, then how many in each.', [
        S('Count the groups', G(4, 4, 4, w=['1', '2', '3']), '“How many rings? **3**. I write 3 first.”'),
        S('Count inside 1 group', G(4, w='4 in 1 group'), '“How many in each ring? **4**. I write 4 next.”'),
        S('Write it', E('4 + 4 + 4 = 12', '**3 × 4 = 12**'), '“Three 4s. **3 × 4 = 12**”')],
        ('Draw 5 rings with 2 dots in each. Write the multiplication.', '5 × 2 = 10', '2 × 5 = 10'), show=0, use='counters and 3 plates'),
    W('4 × 4 × 4', 'Changed each + to ×', 'Put × in place of each +. But × counts the groups: there are **3** fours.', 'Count how many 4s. Write that number first.', [
        S('Look at the addition', E('4 + 4 + 4'), '“How many 4s do I add? 1, 2, **3**.”'),
        S('Match the picture', G4(3, w='4'), '“3 rings. Each ring is one 4. **Three** 4s.”'),
        S('Write it the short way', E('4 + 4 + 4 = 12', '**3 × 4 = 12**'), '“3 times I add 4. **3 × 4 = 12**”')],
        ('Write 5 + 5 + 5 + 5 as a multiplication.', '4 × 5 = 20', '5 × 5 × 5 × 5'), use='counters and 3 plates')])]

D['g1-make-equal-groups-grouping'] = [Q('12 apples, 2 on each plate: 12 ÷ 2 = 6', '6', [
    W('2', 'Wrote how many on a plate', 'Wrote the number of apples on each plate, **2**. The question is how many **plates**.', 'Count the plates, not the apples on a plate.', [
        S('Make 1 plate', G(2, t='apple', c='r', w='2 on 1 plate'), '“2 apples on a plate. That is **1** plate.”'),
        S('Go on until all are used', G(*[2] * 6, t='apple', c='r', w=['1', '2', '3', '4', '5', '6']), '“Count the **plates**: 1, 2, 3, 4, 5, 6.”'),
        S('Write it', E('12 ÷ 2 = **6**'), '“12 apples in groups of 2. There are **6** plates.”')],
        ('15 cubes. 5 in each bag. How many bags?', '3', '5'), use='12 counters'),
    W('10', 'Took away 2 one time', 'Took away only 1 group: **12 − 2 = 10**. The sign ÷ means make groups until nothing is left.', 'Take 2 again and again until 0.', [
        S('Take 1 group of 2', OB((12, 'apple', 'r', '', 2), per=6), '“1 plate is full. 10 apples are left. Am I finished?” (No)'),
        S('Take 2 again and again', NL(0, 12, 2, j=[(12 - 2 * i, 10 - 2 * i, str(i + 1)) for i in range(6)]), '“12, 10, 8, 6, 4, 2, 0. That is **6** jumps.”'),
        S('Count the plates', G(*[2] * 6, t='apple', c='r', w=['1', '2', '3', '4', '5', '6']), '“**6** plates. **12 ÷ 2 = 6**”')],
        ('10 socks. 2 in each pair. How many pairs?', '5', '8'), use='12 counters'),
    W('Drew 2 big groups', 'Made 2 groups of 6', 'Shared the apples into 2 groups. Here 2 is how many go **in** each group.', '2 on each plate: put a ring round 2 apples.', [
        S('Circle the words', E('**2** apples', 'on ((each)) plate'), '“2 is for **one** plate. Each plate gets 2.”'),
        S('Put a ring round 2', G(2, 2, t='apple', c='r', w='2'), '“2 apples, a ring. 2 more, a new ring.”'),
        S('Use all 12', G(*[2] * 6, t='apple', c='r', w='2'), '“How many rings? **6** plates. **12 ÷ 2 = 6**”')],
        ('8 dots. Make groups of 2. How many groups do you draw?', '4', '2'), use='12 counters')])]

D['g1-make-equal-groups-sharing'] = [Q('18 shared into 3 equal groups: 18 ÷ 3 = 6', '6', [
    W('3', 'Wrote how many groups', 'Wrote the number of groups, **3**. The question is how many are **in** each group.', '3 is how many groups. Count inside 1 group.', [
        S('Draw 3 groups', G(0, 0, 0, w=['1', '2', '3']), '“3 rings. This is the **3**. They are empty.”'),
        S('Share: 1 for you, 1 for you ...', G(1, 1, 1), '“1 in each ring. I used 3. I go on until all 18 are used.”'),
        S('Count inside 1 group', G(6, 6, 6, w='6'), '“**6** in each group. **18 ÷ 3 = 6**”')],
        ('Share 10 into 2 equal groups. How many in each group?', '5', '2'), show=2, use='18 counters, 3 plates'),
    W('15', 'Took away 3', 'Took away 3: **18 − 3 = 15**. The sign ÷ means share into equal groups.', '÷ 3 means share all 18 into 3 groups.', [
        S('Read the sign', E('18 ((÷)) 3'), '“Share 18 into 3 **equal groups**.”'),
        S('Give 3 out again and again', NL(0, 18, 3, j=[(i * 3, i * 3 + 3, str(i + 1)) for i in range(6)]), '“Each time I give 1 to every group. 3 are used. **6** times.”'),
        S('Look at the groups', G(6, 6, 6, w='6'), '“Each group has **6**. **18 ÷ 3 = 6**”')],
        ('Share 12 into 3 equal groups. How many in each group?', '4', '9'), show=2, use='18 counters, 3 plates'),
    W('Drew 5, 6 and 7', 'Groups are not equal', 'Used all 18, but the groups are not the same. **Equal** groups have the same number.', 'Equal means the same number in each group.', [
        S('Check the groups', TB(['Group 1', 'Group 2', 'Group 3'], ['5', '6', '7'], h=1, hi=[(1, 0), (1, 2)]), '“5, 6 and 7. Are they **the same**?” (No) “Not equal.”'),
        S('Move 1 counter', G(6, 6, 6, w='6'), '“Move 1 from the 7 to the 5. Now all have **6**.”'),
        S('Check it', E('6 + 6 + 6 = 18', '18 ÷ 3 = **6**'), '“3 groups of 6 is 18. Each group has **6**.”')],
        ('Share 9 into 3 equal groups. How many in each group?', '3, 3 and 3', '2, 3 and 4'), use='18 counters, 3 plates')])]

by = lambda n, k: NL(0, n * k, k, j=[(i * k, i * k + k, str(i + 1)) for i in range(n)], W=max(170, 34 * n))
D['g1-the-5-and-10-times-tables'] = [Q('7 × 5 = 35, 7 × 10 = 70', '35; 70', [
    W('12; 17', 'Added', 'Added: **7 + 5 = 12** and **7 + 10 = 17**. The sign × means **groups of**.', '7 × 5 means 7 groups of 5.', [
        S('Read the sign', E('7 ((×)) 5'), '“7 **groups of** 5.”'),
        S('Count by 5s, 7 times', by(7, 5), '“5, 10, 15, 20, 25, 30, **35**. 7 × 5 = 35”'),
        S('Count by 10s, 7 times', sticks(7), '“10, 20, 30, 40, 50, 60, **70**. 7 × 10 = 70”')],
        ('4 × 5 =', '20', '9'), use='7 tens, 7 hands with 5 fingers')], short='7 × 5 and 7 × 10'),
    Q('4 × 10 = 8 × 5', '8', [
    W('4', 'Copied the 4', 'Wrote 4 again. But 4 × 5 is only 20, and 4 × 10 is 40.', 'Each 10 is two 5s. So we need 8 fives.', [
        S('Make 4 tens', BM([(1, '10', 'b')] * 4, top='40'), '“4 groups of 10 is **40**.”'),
        S('Cut each 10 into two 5s', BM([(1, '10', 'b')] * 4, [(.5, '5', 'y')] * 8), '“Each 10 is 5 and 5. Count the 5s: **8**.”'),
        S('Check both sides', BS('4 × 10', '8 × 5'), '“40 and 40. The missing number is **8**.”')],
        ('3 × 10 = ? × 5, so ? =', '6', '3'), use='10 dh and 5 dh coins'),
    W('40', 'Wrote the total', 'Worked out **4 × 10 = 40** and wrote 40. The box is how many 5s.', 'Both sides are 40. How many 5s make 40?', [
        S('Work out the left side', sticks(4), '“4 tens. 10, 20, 30, **40**.”'),
        S('Look at the right side', BS('40', '? × 5'), '“How many **5s** make 40?”'),
        S('Count by 5s to 40', by(8, 5), '“5, 10, 15, 20, 25, 30, 35, 40. **8** jumps. 8 × 5 = 40”')],
        ('2 × 10 = ? × 5, so ? =', '4', '20'), show=2, use='10 dh and 5 dh coins'),
    W('2', 'Halved the 4', '5 is half of 10, so halved the 4 too. We need **more** groups.', 'The groups are half as big. We need double.', [
        S('Test 2', by(2, 5), '“2 groups of 5 is only **10**. We need 40.”'),
        S('Cut each 10 into two 5s', BM([(1, '10', 'b')] * 4, [(.5, '5', 'y')] * 8), '“1 ten is 2 fives. 4 tens is **8** fives.”'),
        S('Check both sides', BS('4 × 10', '8 × 5'), '“40 and 40. The missing number is **8**.”')],
        ('6 × 10 = ? × 5, so ? =', '12', '3'), use='10 dh and 5 dh coins')], short='4 × 10 = ? × 5')]

D['g1-divide-by-5'] = [Q('35 ÷ 5 = 7', '7', [
    W('30', 'Took away 5', 'Took away only 1 group: **35 − 5 = 30**. The sign ÷ asks how many groups of 5 there are.', 'Make groups of 5 until all are used.', [
        S('Take 1 group of 5', OB((35, 'c', 'b', '', 5), per=10, z=18), '“1 group. 30 birds are left. Am I finished?” (No)'),
        S('Make all the groups', A(7, 5, lb=['7', '5']), '“5 in each row. Count the rows: 1, 2, 3, 4, 5, 6, **7**.”'),
        S('Count by 5s to check', by(7, 5), '“5, 10, 15, 20, 25, 30, 35. 7 jumps. **35 ÷ 5 = 7**”')],
        ('20 ÷ 5 =', '4', '15'), use='35 counters'),
    W('6', 'Stopped at 30', 'Counted by 5s but stopped one jump too early: 5, 10, 15, 20, 25, **30**. That is only 30 birds.', 'Count by 5s until you say 35.', [
        S('Say where to stop', E('35 ÷ 5'), '“There are **35** birds. I count by 5s until I say 35.”'),
        S('Put up 1 finger for each 5', by(7, 5), '“5, 10, 15, 20, 25, 30, **35**. How many fingers? **7**.”'),
        S('Check', A(7, 5, lb=['7', '5']), '“7 groups of 5 is 35. **35 ÷ 5 = 7**”')],
        ('25 ÷ 5 =', '5', '4'), use='fingers, a number line')], short='35 birds'),
    Q('40 pencils, 5 children: 40 ÷ 5 = 8', '8', [
    W('5', 'Wrote how many children', 'Wrote the number of children, **5**. The question is how many pencils **each** child gets.', '5 is how many children. Find how many each one gets.', [
        S('Draw the 5 children', BM([(1, '?', 'l')] * 5, top='40'), '“5 boxes, 1 for each child. 40 pencils for all of them.”'),
        S('Give 1 to each child', by(8, 5), '“Each time I use 5 pencils. 5, 10, 15 ... 40. **8** times.”'),
        S('Look at 1 child', BM([(1, '8', 'y')] + [(1, '8', 'l')] * 4, top='40'), '“Each child gets **8** pencils. **40 ÷ 5 = 8**”')],
        ('30 pencils are shared between 5 children. How many each?', '6', '5'), show=2, use='40 cubes, 5 plates')], short='40 pencils')]

D['g1-divide-by-10'] = [Q('50 ÷ 10 = 5', '5', [
    W('50', 'Counted the small cubes', 'Counted all 50 cubes. The question is how many **tens** there are in 50.', 'Count the tens, not the cubes.', [
        S('Look at 1 ten', B(10), '“This is 10 cubes. It is **1** ten.”'),
        S('Count the tens', sticks(5), '“1, 2, 3, 4, **5** tens. 5 tens is 50.”'),
        S('Jump by 10s to 50', by(5, 10), '“10, 20, 30, 40, 50. 5 jumps. **50 ÷ 10 = 5**”')],
        ('Show 3 tens. 30 ÷ 10 =', '3', '30'), use=BLOCKS)], short='50 ÷ 10'),
    Q('100 stickers, 10 on a page: 10 pages', '10', [
    W('90', 'Took away 10', 'Took away 1 page: **100 − 10 = 90**. That is how many stickers are left after 1 page.', 'Fill pages until all 100 stickers are used.', [
        S('Fill 1 page', DG((10, '1 page: 10')), '“10 stickers on a page. 90 are left. Am I finished?” (No)'),
        S('Fill all the pages', DG((100, '100 stickers')), '“1 column is 1 page. How many pages? **10**.”'),
        S('Jump by 10s to 100', by(10, 10), '“10, 20, 30 ... 100. 10 jumps. **100 ÷ 10 = 10** pages”')],
        ('60 stickers. 10 fit on a page. How many pages?', '6', '50'), show=2, use=BLOCKS),
    W('1', 'Took off 2 zeros', 'Took both zeros off 100 and wrote 1. That is 1 hundred. 1 page holds only 10 stickers.', '100 is 10 tens.', [
        S('Test 1 page', DG((10, '1 page: 10')), '“1 page is only **10** stickers. We have 100.”'),
        S('Show 100 as tens', MM((B(100), '1 hundred'), (sticks(10), '10 tens')), '“100 is **10 tens**.”'),
        S('Write it', E('100 ÷ 10 = **10**'), '“10 tens, so 10 pages. **100 ÷ 10 = 10**”')],
        ('100 beads. 10 beads on each string. How many strings?', '10', '1'), use=BLOCKS)], short='100 stickers')]


# ================================================================ volume and capacity
D['g1-four-operations-with-volume-and-capacity'] = [Q('50 mL and 35 mL: total 85, difference 15', '85 mL; 15 mL', [
    W('Added two times', 'Difference 85, too', 'Wrote 85 mL for both. **50 + 35 = 85** is the total. The difference is how much **more** A has.', 'Total: put together. Difference: compare.', [
        S('Show A and B', JG((50, 60, 'A', 10), (35, 60, 'B', 10)), '“A has 50 mL. B has 35 mL.”'),
        S('Total: put them together', BM([(50, 'A: 50', 'b'), (35, 'B: 35', 'y')], top='85'), '“50 + 35 = **85** mL. That is the total.”'),
        S('Difference: compare them', gap(50, 35, ['A', 'B']), '“How much more does A have? 50 − 35 = **15** mL.”')],
        ('A has 40 mL. B has 30 mL. Find the difference.', '10 mL', '70 mL'), show=2, use='2 measuring cups, water'),
    W('25 mL', 'No exchange', 'For the difference, took the small digit from the big one: **5 − 0 = 5**. Then 5 tens − 3 tens = 2 tens.', '0 ones: exchange 1 ten for 10 ones.', [
        S('Can I take 5 from 0 ones?', B(50), '“50 has 0 ones. I need to take away 5 ones. **No**.”'),
        S('Exchange 1 ten', B((0, 4, 10), n={'o': 10}, g={'t': 1}), '“1 ten is 10 ones. Now I have 4 tens and 10 ones.”'),
        S('Take away 35', B((0, 4, 10), n={'o': 10}, x={'t': 3, 'o': 5}), '“1 ten and 5 ones are left. **50 − 35 = 15** mL”')],
        ('60 mL − 25 mL =', '35 mL', '45 mL'), use=BLOCKS)], short='Total and difference'),
    Q('4 bottles of 2 L: 4 × 2 L = 8 L', '8 L', [
    W('6 L', 'Added 4 and 2', 'Added: **4 + 2 = 6**. But 4 is the number of bottles. Each bottle has 2 L.', 'Write 2 L for each bottle. Then add.', [
        S('Draw the 4 bottles', JG(*[(2, 2.2, '2 L')] * 4), '“4 bottles. 2 L in **each** one.”'),
        S('Count by 2s', by(4, 2), '“2, 4, 6, **8**. 4 jumps of 2.”'),
        S('Write both ways', E('2 + 2 + 2 + 2 = 8', '4 × 2 = **8**'), '“4 groups of 2 L is **8 L**.”')],
        ('5 bottles hold 2 L each. How much in all?', '10 L', '7 L'), show=0, use='4 bottles')], short='4 bottles')]


# ================================================================ shapes
D['g1-count-sides-on-2d-shapes'] = [Q('5 sides: a pentagon', '5 sides, pentagon', [
    W('Said hexagon', 'Mixed up the names', 'Counted 5 sides, but used the wrong name. A **hexagon** has 6 sides.', '5 sides: pentagon. 6 sides: hexagon.', [
        S('Count the sides', poly(FIVE, sides=5), '“1, 2, 3, 4, **5** sides.”'),
        S('Match the number and the name', SH(dict(t='pentagon', l='5: pentagon', sides=1), dict(t='hexagon', l='6: hexagon', c='y', sides=1)), '“5 sides: **pentagon**. 6 sides: hexagon. Say it with me.”'),
        S('Name the shape', poly(FIVE), '“5 sides. It is a **pentagon**.”')],
        ('Draw a shape with 6 straight sides. What is its name?', 'hexagon', 'pentagon'), use='shape cards'),
    W('6 sides', 'Counted 1 side again', 'Went round the shape and counted the first side **two times**.', 'Mark the first side. Stop when you come back to it.', [
        S('Mark where you start', poly(FIVE, sides=1), '“I put a mark on side **1**. I start here.”'),
        S('Go round, mark each side', poly(FIVE, sides=4), '“2, 3, 4 ... Is there one more with no mark?” (Yes)'),
        S('Stop at the first mark', poly(FIVE, sides=5), '“**5**. The next one has a mark, so I stop. 5 sides: a **pentagon**.”')],
        ('Draw a triangle. Mark and count the sides. How many?', '3', '4'), show=0, use='a pencil to mark the sides'),
    W('4 sides', 'Missed 1 side', 'Did not mark the sides, and missed one. A 4-sided shape has 4 corners. This one has 5.', 'Mark each side when you count it.', [
        S('Mark and count', poly(FIVE, sides=4), '“1, 2, 3, 4. Look: 1 side has **no mark**.”'),
        S('Mark the last side', poly(FIVE, sides=5), '“**5**. Now every side has a mark.”'),
        S('Compare', SH(dict(t='square', l='4 sides', c='y', sides=1), dict(t='pentagon', l='5 sides', sides=1)), '“A square has 4 sides. This one has **5**. It is a **pentagon**.”')],
        ('Draw a hexagon. Mark and count the sides. How many?', '6', '5'), use='a pencil to mark the sides')])]

D['g1-count-vertices-on-2d-shapes'] = [Q('Pentagon: 5 vertices. Hexagon: 6 vertices', '5; 6', [
    W('7 for the hexagon', 'Counted a vertex twice', 'Went round the shape and counted the first vertex again. Did not see where to stop.', 'Mark the first vertex. Stop when you come back to it.', [
        S('Mark where you start', poly(HEXA, tags=1, c='#E3D7EE'), '“I put a dot on this vertex. This is **1**.”'),
        S('Go round, mark each one', poly(HEXA, tags=5, c='#E3D7EE'), '“2, 3, 4, 5. Is there one more with no dot?” (Yes)'),
        S('Stop at the first dot', poly(HEXA, tags=6, c='#E3D7EE'), '“**6**. The next one has a dot, so I stop. A hexagon has **6** vertices.”')],
        ('Draw a square. Mark and count the vertices. How many?', '4', '5'), show=0, use='a pencil to mark the vertices'),
    W('4 for the hexagon', 'Missed the 2 inside', 'Counted only the 4 corners on the **outside**. The 2 corners that go in are vertices too.', 'A vertex is where 2 sides meet, also when it goes in.', [
        S('Say what a vertex is', LN((40, 120, 120, 40, 'k'), (120, 40, 200, 120, 'k'), w=[(120, 26, 'vertex', 'r')]), '“A **vertex** is a corner: 2 sides meet.”'),
        S('Follow the sides', poly(HEXA, sides=6, c='#E3D7EE', num=0), '“Slide a finger along. Each time I **turn**, there is a vertex.”'),
        S('Mark every vertex', poly(HEXA, tags=6, c='#E3D7EE'), '“3 and 4 go in. They count too. A hexagon has **6** vertices.”')],
        ('Draw an L shape. One corner goes in. How many vertices?', '6', '5'), show=2, use='a pencil to mark the vertices'),
    W('4 for the pentagon', 'Missed the point', 'Saw a square with 4 corners and missed the **point** on the right side.', 'Go all the way round. Mark each vertex.', [
        S('Start at the top left', poly(PENT, tags=2, c='#CFE8C5'), '“1, 2. Which one is next? Go **along the side**.”'),
        S('Mark the point', poly(PENT, tags=3, c='#CFE8C5'), '“The point is a vertex too. This is **3**.”'),
        S('Go back to the start', poly(PENT, tags=5, c='#CFE8C5'), '“4, 5. A pentagon has **5** vertices.”')],
        ('Draw a house shape: a square with a roof. How many vertices?', '5', '4'), use='a pencil to mark the vertices')])]


# ================================================================ adding 2-digit numbers
D['g1-add-two-2-digit-numbers-across-a-10'] = [Q('35 + 26 = 61', '61', [
    W('51', 'Forgot the new ten', 'Added the ones, **5 + 6 = 11**, wrote the 1 and forgot the new ten.', 'Exchange 10 ones for 1 ten. Count it.', add_blocks(35, 26), ('47 + 25 =', '72', '62'), show=2, use=BLOCKS),
    W('511', 'Wrote all 11 ones', 'Wrote 5 tens and then all of 11 in the ones place. One place holds only one digit.', '11 ones is 1 ten and 1 one.', [
        S('Put them together', B((0, 5, 11), r=1), '“5 tens and 11 ones. 11 is too many for the ones place.”'),
        S('Exchange 10 ones', B(61, n={'t': 1}), '“10 ones make **1 new ten**. 1 one is left.”'),
        S('Write the number', V(['6', '1'], hi=0), '“6 tens and 1 one. **35 + 26 = 61**”')],
        ('28 + 34 =', '62', '512'), use=BLOCKS),
    W('55', 'Did not add the 6', 'Added only the 2 tens of 26: **35 + 20 = 55**. Forgot the 6 ones.', '26 is 2 tens and 6 ones. Add both.', [
        S('Break apart 26', B(26), '“26 is **2 tens** and **6 ones**.”'),
        S('Add the 2 tens', L(55, (35, 45, '+ 10'), (45, 55, '+ 10')), '“35, 45, 55. The 6 is still here.”'),
        S('Add the 6 ones', L(61, (55, 60, '+ 5'), (60, 61, '+ 1')), '“55 and 6 more is 61. **35 + 26 = 61**”')],
        ('46 + 17 =', '63', '56'), show=2, use=BLOCKS)])]

D['g1-add-two-2-digit-numbers-not-across-a-10'] = [Q('43 + 25 = 68', '68', [
    W('86', 'Swapped the tens and ones', 'Found 8 ones and 6 tens, and wrote the 8 first. The tens go **first**, on the left.', 'Tens on the left, ones on the right.', [
        S('Add the ones', C(43, 25, '+', hi=1, ans=' 8'), '“3 + 5 = 8 **ones**. I write 8 on the right.”'),
        S('Add the tens', C(43, 25, '+', hi=0, ans='68'), '“4 + 2 = 6 **tens**. I write 6 on the left.”'),
        S('Check with blocks', B(68), '“6 tens and 8 ones. **43 + 25 = 68**”')],
        ('32 + 15 =', '47', '74'), use=BLOCKS),
    W('48', 'Added only the 5 ones', 'Added 5 and forgot the 2 tens of 25: **43 + 5 = 48**.', '25 is 2 tens and 5 ones. Add both.', [
        S('Break apart 25', B(25), '“25 is **2 tens** and **5 ones**.”'),
        S('Add ones to ones', B(48, n={'o': 5}), '“43 and 5 ones is 48. The 2 tens are still here.”'),
        S('Add tens to tens', B(68, n={'t': 2}), '“2 more tens: 58, **68**. 43 + 25 = 68”')],
        ('52 + 36 =', '88', '58'), show=2, use=BLOCKS),
    W('95', 'Mixed the tens and ones', 'Added 5 to the 4 tens and 2 to the 3 ones: **43 + 52 = 95**.', 'Ones with ones. Tens with tens.', [
        S('Say the parts of 25', V(['2', '5'], hi=1), '“The 2 is 2 **tens**. The 5 is 5 **ones**.”'),
        S('Match the places', V(['4', '3'], ['2', '5'], hi=1), '“Ones under ones: 3 + 5 = 8. Tens under tens: 4 + 2 = 6.”'),
        S('Check with blocks', {'k': 'b2', 'a': B(43), 'b': B(25)}, '“6 tens and 8 ones. **43 + 25 = 68**”')],
        ('31 + 24 =', '55', '73'), use=BLOCKS)])]


# ================================================================ more money
D['g1-calculate-with-money'] = [Q('QR 4 + QR 5 = QR 9', 'QR 9', [
    W('QR 1', 'Took away', 'Took away: 5 − 4 = 1. That is how much **more** the kite costs. The total cost is both together.', 'Total cost means pay for both. Add.', [
        S('Circle the words', E('Find the', '((total)) cost.'), '“Total: I buy the ball **and** the kite.”'),
        S('Pay for both', MM((OB((4, 'c', 'y')), 'ball: 4'), (OB((5, 'c', 'b')), 'kite: 5'), v=1), '“4 riyals for the ball. 5 riyals for the kite.”'),
        S('Count all the riyals', F(4, 5, n=1), '“4 and 5 is 9. **QR 4 + QR 5 = QR 9**”')],
        ('A pen is QR 3. A book is QR 6. Find the total cost.', 'QR 9', 'QR 3'), use='paper money')], short='The total cost'),
    Q('30 dh − 22 dh = 8 dh', '8 dh', [
    W('52 dh', 'Added', 'Saw the word “more” and added: **30 + 22 = 52**. The question compares Omar and Sara.', '“How much more” means find the difference.', [
        S('Circle the sign', E('30 dh ((−)) 22 dh'), '“Minus. We find how much **more** Omar has.”'),
        S('Put the bars side by side', LB(('Omar', 30, 'b', '30'), ('Sara', 22, 'y', '22')), '“Omar has more, but only a little more. Not 52.”'),
        S('Count up from 22', hops(22, 30), '“From 22 to 30 is **8** jumps. Omar has **8 dh** more.”')],
        ('Ali has 20 dh. Hind has 14 dh. How much more does Ali have?', '6 dh', '34 dh'), use='1 dh and 10 dh coins'),
    W('12 dh', 'No exchange', 'Took the small digit from the big one: **2 − 0 = 2**. Then 3 tens − 2 tens = 1 ten.', '0 ones: exchange 1 ten for 10 ones.', sub_exchange(30, 22), ('40 dh − 26 dh =', '14 dh', '26 dh'), use=BLOCKS)], short='How much more?')]

D['g1-choose-notes-and-coins'] = [Q('25 dh + 10 dh + 10 dh = 45 dh', '25 + 10 + 10', [
    W('Picked 25, 10 and 5', 'Makes only 40 dh', 'Picked 25, 10 and 5: **25 + 10 + 5 = 40**. That is 5 dh too little.', 'Add as you pick. Stop at 45.', [
        S('Start with the biggest', MO('25d'), '“I have **25**. I need 45.”'),
        S('Add and say the total', L(45, (25, 35, '+ 10'), (35, 45, '+ 10')), '“25, 35. If I pick the 5, I am at 40. I pick the other 10: **45**.”'),
        S('Circle the coins', MO('25d', '10d', '10d'), '“25 + 10 + 10 = **45** dh”')],
        ('Coins: 25, 10, 10, 5, 1 dh. Which coins make 35 dh?', '25 and 10', '25 and 5'), use='real or paper coins'),
    W('Circled all the coins', 'Did not stop at 45', 'Added all 5 coins: **25 + 10 + 10 + 5 + 1 = 51**. That is more than 45.', 'We do not need every coin. Stop at 45.', [
        S('Say what you need', E('**45** dh'), '“I need 45. Not more, not less.”'),
        S('Count and stop', TB(['25', '10', '10', '5', '1'], ['25', '35', '45', '50', '51'], hi=[(1, 2)], z=20), '“25, 35, **45**. Stop. 50 is too much.”'),
        S('Leave the other coins', MO('25d', '10d', '10d'), '“25 + 10 + 10 = **45** dh. The 5 and the 1 stay.”')],
        ('Coins: 25, 10, 10, 5, 1 dh. Which coins make 30 dh?', '25 and 5', 'all 5 coins'), use='real or paper coins'),
    W('Said there is no 45', 'Looked for 1 coin', 'Looked for one coin that says 45. We can put **more than one** coin together.', 'Put coins together to make 45.', [
        S('Look at the coins', MO('25d', '10d', '10d', '5d', '1d'), '“No coin says 45. Can I put coins **together**?” (Yes)'),
        S('Put coins together', L(45, (25, 35, '+ 10'), (35, 45, '+ 10')), '“25 and 10 is 35. 10 more is **45**.”'),
        S('Circle the coins', MO('25d', '10d', '10d'), '“3 coins make 45 dh: **25 + 10 + 10**.”')],
        ('Coins: 25, 10, 10, 5, 1 dh. Can you make 15 dh? How?', '10 and 5', 'no 15 dh coin'), use='real or paper coins')])]

D['g1-compare-amounts-of-money'] = [Q('4 riyals < 7 riyals, 30 dh > 3 dh', '<; >', [
    W('< on line 2', 'Turned the sign round', 'The sign opens to 3 dh. But 30 dh is **more** than 3 dh, so it must open to 30 dh.', 'The open side goes to the bigger amount.', [
        S('Compare the riyals', TB(['QR', 'dh'], ['8', '30'], ['8', '3'], h=1, hi=[(None, 0)]), '“QR 8 and QR 8. The same. Now look at the dirhams.”'),
        S('Compare the dirhams', MM((MO('25d', '5d'), '30 dh'), (MO('1d', '1d', '1d'), '3 dh')), '“30 dh is **more** than 3 dh.”'),
        S('Open to the bigger amount', E('30 dh ((>)) 3 dh'), '“QR 8 and 30 dh is more. The sign opens to it: **>**”')],
        ('Write <, > or = between QR 5 and 40 dh, QR 5 and 4 dh.', '>', '<'), use='paper money'),
    W('Wrote = both times', 'Compared only 1 part', 'Saw 15 dh and 15 dh on line 1, and QR 8 and QR 8 on line 2. Did not look at the other part.', 'Compare the riyals first. If they are the same, look at the dh.', [
        S('Line 1: look at the riyals', LB(('left', 4, 'b', 'QR 4'), ('right', 7, 'y', 'QR 7')), '“4 riyals is less than 7 riyals. I write **<**.”'),
        S('Line 2: riyals, then dirhams', TB(['QR', 'dh'], ['8', '30'], ['8', '3'], h=1, hi=[(None, 1)]), '“The riyals are the same. **30** dh is more than **3** dh.”'),
        S('Write both signs', E('QR 4 ((<)) QR 7', '30 dh ((>)) 3 dh'), '“Line 1 is **<**. Line 2 is **>**.”')],
        ('Write <, > or = between QR 6 and 20 dh, QR 9 and 20 dh.', '<', '='), use='paper money')])]


# ================================================================ mass, volume, fractions
D['g1-compare-mass'] = [Q('The ball is heavier: its side is down', 'ball', [
    W('apple', 'Thought up means heavy', 'Chose the side that is **up**. On a balance the heavy side goes **down**.', 'Heavy goes down. Light goes up.', [
        S('Hold 2 things', E('heavy: **down**', 'light: **up**'), '“Hold a book and a paper. Which hand goes **down**? The heavy one.”'),
        S('Look at the balance', BS('ball', 'apple', 'l'), '“Which side is down? The **ball**.”'),
        S('Say why', E('The **ball** is heavier.', 'Its side is **down**.'), '“The ball is heavier because its side is **down**.”')],
        ('A cup is down, a pen is up on a balance. Which is heavier?', 'the cup', 'the pen'), use='a balance or a coat hanger'),
    W('Said it is bigger', 'Used size, not mass', 'Chose the ball because it looks bigger. That is not a reason: a big thing can be **light**.', 'Look at which side is down, not at the size.', [
        S('Compare big and small', BS('big balloon', 'small stone', 'r'), '“The balloon is big, but it is **light**. The stone is small and heavy.”'),
        S('Look at the balance', BS('ball', 'apple', 'l'), '“Do not look at the size. Which side is **down**?”'),
        S('Say the reason', E('The ball is heavier', '**because** it is down.'), '“The **ball** is heavier because its side is down.”')],
        ('A small key is down, a big sponge is up. Which is heavier? Why?', 'the key: it is down', 'the sponge: it is big'), use='a balance, a balloon')])]

D['g1-compare-volume-and-capacity'] = [Q('A has less water than B: A < B', '<', [
    W('>', 'Turned the sign round', 'The sign opens to A. But A has **less** water. It must open to B.', 'The open side goes to the one with more.', [
        S('Find the one with more', JG((3, 10, 'A'), (8, 10, 'B')), '“Which one has **more** water? B.”'),
        S('Look at the sign', E('less **<** more'), '“The **open** side looks at the one with more.”'),
        S('Write the sign', E('A ((<)) B'), '“A has less than B. The sign opens to **B**.”')],
        ('Cup A is full. Cup B is almost empty. Write <, > or =.', 'A > B', 'A < B'), use='2 cups with water'),
    W('=', 'Compared the containers', 'Saw 2 containers of the **same size**. We compare the water inside, not the containers.', 'Look at how high the water is.', [
        S('Look at the containers', JG((0, 10, 'A'), (0, 10, 'B')), '“When they are empty, they are the same.”'),
        S('Look at the water', JG((3, 10, 'A'), (8, 10, 'B')), '“Point to the top of the water. Is it the same?” (No) “B is **higher**.”'),
        S('Write the sign', E('A ((<)) B'), '“B has more water. The sign opens to **B**.”')],
        ('2 cups are the same size. A has a little water, B is full. Sign?', 'A < B', 'A = B'), use='2 cups with water')])]

FI = lambda n, w=None, **o: FR((n, 5, w or f'{n}/5'), **o)
D['g1-count-in-fractions-up-to-a-whole'] = [Q('Count in fifths: 1/5, 2/5, 3/5, 4/5, 5/5', '1/5 to 5/5', [
    W('5/1', 'Swapped top and bottom', 'Wrote the 5 parts on top and 1 whole below. The bottom number says how many **equal parts**: 5.', 'Bottom: all the parts. Top: the blue parts.', [
        S('Count all the parts', FR((0, 5)), '“1 whole is cut into **5** equal parts. 5 goes on the **bottom**.”'),
        S('Count the blue parts', FR((4, 5, '4/5'), (5, 5, '5/5')), '“4 blue parts, then **5** blue parts. This goes on **top**.”'),
        S('Say it', FC((5, 5, '5/5')), '“5 of 5 parts are blue. **5/5** is 1 whole.”')],
        ('A bar has 4 equal parts. All 4 are blue. Write the fraction.', '4/4', '4/1'), use='fraction strips'),
    W('1/4 for the first', 'Counted the white parts', 'Counted 1 blue part and 4 white parts. The bottom number is **all** the parts, blue and white.', 'Bottom number: count all the parts, 5.', [
        S('Count all the parts', FR((1, 5)), '“Blue and white together: 1, 2, 3, 4, **5** parts.”'),
        S('Write the bottom, then the top', FI(1), '“**5** parts in all. **1** is blue. One fifth.”'),
        S('Go on to 1 whole', FR((2, 5, '2/5'), (3, 5, '3/5'), (4, 5, '4/5'), (5, 5, '5/5')), '“The bottom is always **5**. The top goes 2, 3, 4, 5.”')],
        ('A bar has 3 equal parts. 1 is blue. Write the fraction.', '1/3', '1/2'), use='fraction strips'),
    W('1/5 every time', 'Did not count on', 'Wrote 1/5 for each picture. In each picture **1 more** part is blue.', 'Count the blue parts again in each picture.', [
        S('Look at 2 pictures', FR((1, 5, '1/5'), (2, 5, '2/5')), '“1 blue part. Then 2 blue parts. **1 more** each time.”'),
        S('Count on the line', NL(0, 1, .2, t=[(0, '0'), (.2, '1/5'), (.4, '2/5'), (.6, '3/5'), (.8, '4/5'), (1, '5/5')], j=[(i / 5, (i + 1) / 5, '') for i in range(5)]), '“1 fifth, 2 fifths, 3 fifths, 4 fifths, **5 fifths**.”'),
        S('Look at the last one', FI(5), '“All 5 parts are blue: **5/5**. That is 1 whole.”')],
        ('A bar has 5 equal parts. 3 are blue. Write the fraction.', '3/5', '1/5'), use='fraction strips')])]
