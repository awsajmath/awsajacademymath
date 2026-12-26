"""Kindergarten: the wrong answers of the exit questions changed by goal_match (batch ka)."""
from kit import *
import k_1, k_2
from k_1 import fr, NL, hops, tx, rect, ball, FR1, LINE, INK
from k_2 import P, COUNT

D = {}


def frogs(n, num=0, match=0):
    """n frogs. num = 1 counts them, match = 1 puts a counter under each frog with a line."""
    s = ''
    for i in range(n):
        x = 24 + i * 44; s += (ln2(x, 40, x, 66) + ball(x, 80, 14, '#E58A84') if match else '')
        s += f"<ellipse cx='{x}' cy='28' rx='18' ry='12' fill='#3F9B3A' stroke='{INK}' stroke-width='2'/>" + ''.join(ball(x + d, 14, 6, '#fff', 1.8) + ball(x + d, 14, 2.2, INK, 1) for d in (-9, 9)) + (tx(x, 62, i + 1, 21) if num else '')
    return SV(n * 44 + 6, 98 if match else 68 if num else 44, s)
def ln2(x, y, u, v): return f"<path d='M{x} {y}L{u} {v}' stroke='#1F4E8C' stroke-width='3'/>"


D['k-represent-objects'] = [Q('8 frogs, so 8 counters', '8: 5 on top, 3 below', [
    W('Drew 10 counters', 'Filled every box', 'Put a counter in all 10 boxes. But there are only 8 frogs.', '1 counter for each frog.', [
        S('Count the frogs', frogs(8, num=1), '“1, 2, 3, 4, 5, 6, 7, **8** frogs.”'), S('Put 1 counter for each frog', frogs(8, match=1), '“1 frog, 1 counter. No more frogs? **Stop**.”'),
        S('Count the counters', fr('rrrrrrrr', num=1), '“**8** counters. 2 boxes stay empty.”')], ('Show 6 toys. Draw 6 counters on a ten frame.', '6 counters', '10 counters'), use='a ten frame and counters'),
    W('Drew 5 counters', 'Stopped after the top row', 'Filled the top row and stopped. 8 is 5 and 3 more.', 'After 5, go on: 6, 7, 8.', [
        S('Count the top row', fr('rrrrr', num=1), '“1, 2, 3, 4, **5**. I need 8.”'), S('Go on in the next row', fr('rrrrryyy', num=1), '“5 ... 6, 7, **8**. Stop.”'),
        S('Check with the frogs', frogs(8, match=1), '“Every frog has a counter. **8** and 8.”')], ('Draw 9 counters on a ten frame.', '9 counters', '5 counters'), use='a ten frame and counters'),
    W('Wrote 7', 'Missed a frog', 'Counted too fast and did not touch 1 frog.', 'Touch each frog once.', [
        S('Look at the frogs', frogs(8), '“How many frogs?”'), S('Touch each frog', frogs(8, num=1), '“1 touch, 1 number: 1 to **8**.”'),
        S('Show it on the frame', fr('rrrrrrrr'), '“5 on top. 3 below. That is **8**.”')], ('Put 9 cubes in a line. How many?', '9', '8'), use=FR1)])]

def ROWS(match=0, extra=0):
    """Jassim's 9 cubes over Maha's 7. match = 1 draws the lines, extra = 1 puts yellow behind the 2 cubes left over."""
    X = lambda i: 92 + i * 27
    s = rect(X(7) - 4, 4, 56, 32, '#F6C96A', 2, '#E0A100', 6) if extra else ''
    s += ''.join(ln2(X(i) + 11, 31, X(i) + 11, 69) for i in range(7)) if match else ''
    for n, y, c, w in ((9, 9, '#3F9B3A', 'Jassim'), (7, 69, '#2F6FD1', 'Maha')): s += tx(42, y + 18, w, 21, INK) + ''.join(rect(X(i), y, 22, 22, c, 2) for i in range(n))
    return SV(340, 100, s)


D['k-fewer-more-same'] = [Q('Jassim has 9, Maha has 7: more', 'more', [
    W('fewer', 'Answered for Maha', 'Looked at the short row. Maha has fewer. The question is about Jassim.', 'Find the name first.', [
        S('Point to Jassim', ROWS(), '“Who is it about? **Jassim**.”'), S('Match the cubes', ROWS(match=1), '“2 cubes have no partner. They are Jassim’s.”'),
        S('Say the word', ROWS(extra=1), '“Jassim has extra. Jassim has **more**.”')], ('You have 6 cubes. I have 2. What do you have: fewer or more?', 'more', 'fewer'), use='cubes'),
    W('same', 'Did not match the rows', 'Saw 2 rows of cubes and said the same. But 2 cubes have no partner.', 'Same: no cube is left over.', [
        S('Look at the 2 rows', ROWS(), '“Do they stop at the same place?” (No)'), S('Match 1 to 1', ROWS(match=1), '“1 with 1. **2** cubes are left over.”'),
        S('Say who has extra', ROWS(extra=1), '“Not the same. Jassim has **more**.”')], ('Make a row of 5 cubes and a row of 4. Are they the same?', 'No', 'The same'), use='cubes')])]

line = lambda k, **o: NL(0, 10, 1, j=hops(4, k, first=1), **o)
D['k-the-number-line'] = [Q('3 is circled. 4 to 9 is 5 jumps', '5 jumps', [
    W('6 jumps', 'Counted the numbers', 'Counted 4, 5, 6, 7, 8, 9. That is 6 numbers. Do not count the start.', 'Count the jumps, not the numbers.', [
        S('Put a finger on 4', NL(0, 10, 1, m=[(4, '4', 'r')]), '“4 is the **start**. I do not count it.”'), S('Jump 1 time', line(1), '“4 to 5. That is **1** jump.”'),
        S('Count all the jumps', line(5), '“1, 2, 3, 4, **5** jumps.”')], ('Draw a 0 to 10 line. How many jumps from 2 to 5?', '3', '4'), use=LINE),
    W('9 jumps', 'Wrote where it stops', 'Wrote 9. That is the number we land on. It is not how many jumps.', '9 is the stop. Count the jumps.', [
        S('Find the start and the stop', NL(0, 10, 1, m=[(4, 'start', 'r'), (9, 'stop', 'b')]), '“Start at 4. Stop at 9.”'), S('Jump and count', line(5), '“1, 2, 3, 4, **5**.”'),
        S('Say it', P('bbbbb', 1), '“1 counter for each jump. **5** jumps.”')], ('Draw a 0 to 10 line. How many jumps from 6 to 8?', '2', '8'), use='a number line and counters'),
    W('Circled 2', 'Said 1 at the 0', 'Counted the marks and said 1 at the 0. So the count stopped at 2.', 'The first mark is 0.', [
        S('Touch the first mark', NL(0, 10, 1, m=[(0, '0', 'r')]), '“This is **0**, not 1.”'), S('Jump and count', NL(0, 10, 1, j=hops(0, 3)), '“1, 2, **3**.”'),
        S('Read the number', NL(0, 10, 1, m=[(3, '3', 'r')]), '“Here it says **3**. Circle it.”')], ('Draw a 0 to 10 line. Circle 5.', '5', '4'), use=LINE)])]

D['k-number-bonds-within-10'] = [Q('2 ways to make 8', '5 + 3 = 8, 6 + 2 = 8', [
    W('5 + 3 and 5 + 3', 'Wrote the same way again', 'Found 1 way and wrote it 2 times. The question asks for 2 different ways.', 'Turn over 1 more counter.', [
        S('Show way 1', P('rrrrryyy', cap='5 + 3 = 8'), '“5 red, 3 yellow. This is 1 way.”'), S('Turn 1 yellow to red', P('rrrrrryy', hi=(5, 6)), '“Now 6 red and 2 yellow. Still **8**.”'),
        S('Write way 2', P('rrrrryyy|rrrrrryy', cap='6 + 2 = 8'), '“The parts change. **6 + 2 = 8**”')], ('Show 2 ways to make 5 with 2-color counters.', '4 + 1, 3 + 2', '4 + 1, 4 + 1'), use='2-color counters'),
    W('5 + 8', 'Wrote the whole as a part', 'Counted all 8 counters for the yellow part. 8 is the whole.', 'Count only the yellow ones.', [
        S('Count the red', P('rrrrryyy', hi=(0, 5)), '“**5** red. That is 1 part.”'), S('Count only the yellow', P('rrrrryyy', (5, 1), hi=(5, 8)), '“1, 2, **3** yellow. That is the other part.”'),
        S('Write the 2 parts', PW(8, 5, 3, hi='w'), '“5 and 3 are the parts. **8** is the whole.”')], ('Put 4 red and 2 yellow counters. What are the 2 parts?', '4 and 2', '4 and 6'), use=COUNT)])]

D['k-systematic-number-bonds-within-10'] = [k_2.D['k-systematic-number-bonds-within-10'][0], Q('Has Badr found all the bonds to 6?', 'No', [
    W('Yes', 'Forgot the bonds with 0', 'Did not think of 0. The bonds 6 + 0 and 0 + 6 are missing.', 'Start with all red. End with no red.', [
        S('Start with all red', P('rrrrrr'), '“6 red, 0 yellow. **6 + 0**. Did Badr write it?” (No)'), S('End with all yellow', P('ryyyyy|yyyyyy'), '“1 + 5. Turn 1 more: **0 + 6**. Did Badr write it?” (No)'),
        S('Look for the bonds', TB(['6 + 0', 'missing'], ['5 + 1', '✓'], ['4 + 2', '✓'], ['3 + 3', '✓'], ['2 + 4', '✓'], ['1 + 5', '✓'], ['0 + 6', 'missing'], z=20, hi=[(0, None), (6, None)]), '“2 bonds are missing. The answer is **No**.”')],
      ('Bonds to 3: 2 + 1, 1 + 2. Is that all of them?', 'No', 'Yes'), use='2-color counters')], short='Did Badr find them all?')]
