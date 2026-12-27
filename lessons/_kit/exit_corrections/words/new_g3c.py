"""Grade 3, batch g3c of goal_match: the wrong answers of the changed exit tickets."""
from kit import *
import g3_1, g3_3, g3_4
from g3_3 import FB
from g3_4 import tx, ln, PIE, NLT, hops, BN, PV4, INK, RED, FILL

D = {}
STR = 'fraction strips'

# ---------------------------------------------------------------- multiply
HALF = BM([(130, '26 × 5'), (130, '26 × 5')], top='26 × 10 = 260')
D['g3-efficient-multiplication'] = [g3_1.D['g3-efficient-multiplication'][0], Q('26 × 5 = 130, and a reason', '130', [
    W('260', 'Forgot to halve', 'Found **26 × 10 = 260** and stopped. That is 26 tens. We need 26 fives, half as much.', '5 is half of 10. Halve 260.', [
        S('Draw both halves', HALF, '“26 × 10 is **two** parts of 26 × 5. I need one part.”'), S('Take away half', B(260, x={'h': 1, 't': 3}), '“Half of 2 hundreds and 6 tens is **1 hundred and 3 tens**.”'),
        S('Write the answer', PW(260, 130, 130, hi=1), '“Half of 260 is 130. **26 × 5 = 130**”')], ('Find 14 × 5. Do 14 × 10, then halve.', '70', '140'), use='base-ten blocks'),
    W('65', 'Halved, did not double', 'Halved 26 but kept the 5: **13 × 5 = 65**. When one number is halved, the other must be doubled.', 'Halve 26, double 5: 13 × 10.', [
        S('Cut 26 in 2 halves', BM([(65, '13 × 5'), (65, '13 × 5')], top='26 × 5'), '“13 × 5 is only **half** of 26 × 5.”'), S('Put the halves together', E('26 × 5', '= 13 × **10**'), '“2 groups of 13 × 5 make **13 × 10**.”'),
        S('Write the answer', E('13 × 10 = **130**'), '“13 tens is 130. **26 × 5 = 130**”')], ('Find 14 × 5. Halve 14 and double 5.', '70', '35'), show=0, use='counters')], short='26 × 5')]

# ---------------------------------------------------------------- km and m
D['g3-measure-in-kilometres-and-metres'] = [Q('8,400 m = 8 km 400 m', '8 km 400 m', [
    W('8 km 4 m', 'Read 400 as 4', 'The 4 in 8,400 is 4 **hundreds**. That is 400.', 'The 4 is 4 hundreds: 400 m.', [
        S('Look at the 4', TB(['Th', 'H', 'T', 'O'], ['8', '4', '0', '0'], h=1, hi=[(1, 1)]), '“The 4 is in the hundreds. It is **400**, not 4.”'), S('Break apart 8,400', PW('8,400', '8,000', '400'), '“8,400 is 8,000 and **400**.”'),
        S('Write km and m', E('8,400 m', '= **8 km 400 m**'), '“8,400 m is **8 km 400 m**.”')], ('7,300 m = ? km ? m', '7 km 300 m', '7 km 3 m'), use='a place value chart'),
    W('84 km 0 m', 'Counted hundreds', '8,400 is 84 hundreds. But 1 km is 1 **thousand** meters.', '1 km = 1,000 m. Count thousands.', [
        S('Say the fact', NL(0, 1000, 1000, t=[(0, '0'), (1000, '1,000 m')], j=[(0, 1000, '1 km')]), '“1 kilometer is **1,000** meters.”'), S('Look at the thousands', TB(['Th', 'H', 'T', 'O'], ['8', '4', '0', '0'], h=1, hi=[(1, 0)]), '“8 thousands. That is **8 km**.”'),
        S('Write what is left', PW('8,400 m', '8 km', '400 m'), '“400 m are left. **8 km 400 m**”')], ('7,300 m = ? km ? m', '7 km 300 m', '73 km 0 m'), show=0, use='a place value chart')], short='8,400 m = ? km ? m'),
    g3_4.D['g3-measure-in-kilometres-and-metres'][1]]

# ---------------------------------------------------------------- perimeter on a grid
SIDES = [2, 2, 4, 2, 6, 4]
def ell(*red, num=0):
    """The L shape of the exit on its grid; red = the sides (0 to 5, clockwise from the top) in red with their lengths; num = 1 counts the squares inside."""
    c, m = 32, 32; P = [(0, 0), (2, 0), (2, 2), (6, 2), (6, 4), (0, 4)]; at = lambda p: (m + p[0] * c, m + p[1] * c); s = ''; k = 0
    for j in range(4):
        for i in range(6):
            if j < 2 and i > 1: continue
            k += 1; s += f"<rect x='{m + i * c}' y='{m + j * c}' width='{c}' height='{c}' fill='#CBDDF2' stroke='#8FA9C6' stroke-width='1.4'/>" + (tx(m + (i + .5) * c, m + (j + .5) * c + 6, k, 16) if num else '')
    off = [(0, -9), (16, 6), (0, -9), (16, 6), (0, 24), (-16, 6)]
    for i in range(6):
        (x, y), (u, v) = at(P[i]), at(P[(i + 1) % 6]); r = i in red; s += ln(x, y, u, v, RED if r else INK, 6 if r else 4)
        if r: s += tx((x + u) / 2 + off[i][0], (y + v) / 2 + off[i][1], SIDES[i], 21)
    return SV(2 * m + 6 * c, 2 * m + 4 * c, s)
SIX6 = range(6); ADD = E('2 + 2 + 4 + 2 + 6 + 4', '= **20**')
D['g3-perimeter-on-a-grid'] = [Q('2 + 2 + 4 + 2 + 6 + 4 = 20 cm', '20 cm', [
    W('16 cm', 'Counted the squares inside', 'Counted the **16** squares inside. That is the area, not the perimeter.', 'Perimeter is around. Count the edges.', [
        S('Look at the 2 ways', MM((ell(num=1), 'inside'), (ell(*SIX6), 'around')), '“Inside is area. **Around** is perimeter.”'), S('Count each side', ell(*SIX6), '“Put your finger on a corner. Go all the way around: **6 sides**.”'),
        S('Add the 6 sides', ADD, '“The perimeter is **20 cm**.”')], ('A rectangle is 5 squares by 2 squares. Each is 1 cm. Perimeter?', '14 cm', '10 cm'), use='squared paper'),
    W('14 cm', 'Missed the 2 middle sides', 'Added **2 + 2 + 6 + 4 = 14**. The 2 sides where the shape turns in were not counted.', 'Start at a corner. Check off all 6 sides.', [
        S('Find the sides you added', ell(0, 3, 4, 5), '“4 sides are red. Which sides are not red yet?”'), S('Find the other 2 sides', ell(1, 2), '“These 2 sides are around the shape too: **2 and 4**.”'),
        S('Add all 6 sides', ADD, '“14 and 6 more. The perimeter is **20 cm**.”')], ('An L shape has sides 1, 1, 2, 1, 3, 2 cm. Perimeter?', '10 cm', '7 cm'), use='squared paper'),
    W('10 cm', 'Added only 2 sides', 'Added the 2 longest sides: **6 + 4 = 10**. This shape has 6 sides.', 'Go all the way around: 6 sides.', [
        S('Count 2 sides', ell(4, 5), '“6 and 4 is 10. Did I go all the way around? No.”'), S('Go on to the start', ell(*SIX6), '“Check off each side: **6 sides**.”'),
        S('Add the 6 sides', ADD, '“The perimeter is **20 cm**.”')], ('A rectangle is 5 squares by 2 squares. Each is 1 cm. Perimeter?', '14 cm', '7 cm'), use='squared paper')], short='Perimeter')]

# ---------------------------------------------------------------- the whole
NINE = FR((2, 9)); BOTH9 = BM([(2, '2/9', 'b'), (7, '7/9', 'y')], top='1 whole = 9/9')
D['g3-understand-the-whole'] = [Q('9 equal parts. Shade 7/9 more.', '9 parts; 7/9 more', [
    W('9 parts; 2/9 more', 'Wrote the shaded part', 'Wrote how much is shaded **now**: 2/9. The question asks how much **more** we must shade.', 'Count the white parts.', [
        S('Look at the bar', NINE, '“2 parts are shaded. That is 2/9. It is done.”'), S('Count the white parts', BM([(2, '2/9', 'b')] + [(1, str(i), 'y') for i in range(1, 8)]), '“1, 2, 3, 4, 5, 6, **7**. 7 more parts to shade.”'),
        S('Make 1 whole', BOTH9, '“2/9 and **7/9** make 1 whole. Shade 7/9 more.”')], ('5/8 is shaded. How much more makes 1 whole?', '3/8', '5/8'), use='a paper strip'),
    W('7 parts; 7/7 more', 'Counted only white parts', 'Counted the 7 white parts and left out the 2 shaded parts. The whole is **all** the parts.', 'Count all the parts: shaded and white.', [
        S('Count all the parts', A(1, 9, sq=1, num=1), '“1, 2, 3 ... **9**. The whole has 9 equal parts.”'), S('Name 1 part', FR((1, 9, '1/9')), '“9 equal parts. Each part is **1/9**.”'),
        S('Make 1 whole', BOTH9, '“7 white parts is **7/9**. Shade 7/9 more.”')], ('A bar has 1 blue part and 4 white parts. How much is white?', '4/5', '4/4'), use='a paper strip'),
    W('9 parts; 7 more', 'Left out the bottom number', 'Counted 7 white parts, but **7** means 7 wholes. Each part is only 1 ninth.', '7 parts of 9: write 7/9.', [
        S('Name 1 part', FR((1, 9, '1/9')), '“This is not 1 whole. It is **1 ninth**.”'), S('Name 7 parts', FR((7, 9, '7/9', 'y')), '“7 parts out of 9 is **7 ninths**.”'),
        S('Make 1 whole', BOTH9, '“2/9 and **7/9** make 1 whole.”')], ('5/8 is shaded. How much more makes 1 whole?', '3/8', '3'), show=0, use='a paper strip')], short='How much more?')]

# ---------------------------------------------------------------- count beyond 1
T7 = [(0, '0'), (10 / 7, '1 3/7'), (13 / 7, '1 6/7'), (2, '2')]
L7 = lambda **o: NL(0, 2, 1 / 7, **{'t': T7, **o})
D['g3-count-beyond-1'] = [g3_3.D['g3-count-beyond-1'][0], Q('1 6/7, 1 3/7, then 1, 4/7', '1, 4/7', [
    W('1, 1 4/7', 'Kept the 1', '1 4/7 is **more** than 1. We are counting back.', 'Back from 1 is less than 1.', [
        S('Show 1', FB(7, (7, 'b')), '“7 sevenths. We are at **1 whole**.”'), S('Take away 3 sevenths', FB(7, (4, 'b')), '“7 sevenths take away 3. **4 sevenths** are left.”'),
        S('Check on the line', L7(t=[(0, '0'), (4 / 7, '4/7'), (1, '1'), (2, '2')], j=[(1, 4 / 7, '')]), '“**4/7** is before 1. It has no whole.”')],
        ('Count back 2/5: 1, ?', '3/5', '1 3/5'), use=STR),
    W('1 6/7, 2 2/7', 'Counted on, not back', 'Added 3/7 each time. **Back** means smaller.', 'Back: jump to the left.', [
        S('Look at the first jump', L7(j=[(13 / 7, 10 / 7, '3/7')]), '“From 1 6/7 to 1 3/7. The number gets **smaller**.”'), S('Take away 3 sevenths', FB(7, (7, 'b')), '“1 3/7 take away 3/7. **1** whole is left.”'),
        S('Jump back again', L7(t=[(0, '0'), (4 / 7, '4/7'), (1, '1'), (10 / 7, '1 3/7'), (2, '2')], j=[(10 / 7, 1, ''), (1, 4 / 7, '')]), '“**1**, then **4/7**.”')],
        ('Count back 2/5: 1 2/5, ?', '1', '1 4/5'), use='a number line')], short='Count back')]

# ---------------------------------------------------------------- break apart
TWO = E('3 4/9 = 3 + 4/9', '3 4/9 = 2 + **1 4/9**')
D['g3-partition-a-mixed-number'] = [Q('3 4/9 = 3 + 4/9 and 2 + 1 4/9', '4/9 and 1 4/9', [
    W('4/9 and 4/9', 'Lost 1 whole', 'Wrote 4/9 both times. But 2 + 4/9 is only 2 4/9. **1 whole** is missing.', '3 is 2 and 1. Keep the 1.', [
        S('Show 3 4/9', PIE(3, 4, 9), '“3 wholes and 4 ninths.”'), S('Take 2 wholes away', PIE(3, 4, 9, xw=2), '“What is left? **1 whole and 4 ninths**.”'),
        S('Write the 2 ways', TWO, '“3 and 4/9. 2 and **1 4/9**.”')], ('5 2/3 = 4 + ?', '1 2/3', '2/3'), use='fraction circles'),
    W('4 for 4/9', 'Dropped the 9', 'Wrote 4 for the fraction part. **4** is 4 wholes. The part is 4 **ninths**.', 'The part is 4 ninths: 4/9.', [
        S('Look at the part', FC((4, 9, '4/9')), '“This is not even 1 whole. It is 4 **ninths**.”'), S('Write the first way', PW('3 4/9', '3', '4/9'), '“3 wholes and **4/9**.”'),
        S('Write the 2 ways', TWO, '“3 and 4/9. 2 and **1 4/9**.”')], ('5 2/3 = 5 + ?', '2/3', '2'), use='fraction circles'),
    W('4/9 and 2 4/9', 'Took 1 whole, not 2', 'Took 1 whole from 3, so 2 were left. But the first part is **2**, so only 1 whole is left.', '3 − 2 = 1 whole left.', [
        S('Take 2 wholes away', PIE(3, 4, 9, xw=2), '“Count the wholes that are left: **1**.”'), S('Write the second way', PW('3 4/9', '2', '1 4/9'), '“2 wholes and **1 4/9**.”'),
        S('Check the wholes', E('2 + 1 = **3**'), '“2 and 1 make 3 wholes. **1 4/9** is right.”')], ('4 1/5 = 3 + ?', '1 1/5', '3 1/5'), show=0, use='fraction circles')], short='Break apart 3 4/9')]

# ---------------------------------------------------------------- number lines
L5 = lambda **o: BN(6, 8, 1 / 5, 1, **o)
AT = S('Draw the arrow', L5(m=[(7.4, '7 2/5', 'r')]), '“The arrow is at **7 2/5**.”')
ARR = dict(g3_4.D['g3-number-lines-with-mixed-numbers'][0], short='Read the arrow')
D['g3-number-lines-with-mixed-numbers'] = [ARR, Q('7 2/5 is the 2nd mark after 7', 'arrow at 7 2/5', [
    W('Arrow at 6 2/5', 'Started at 6', 'Counted 2 marks from **6**, the start of the line. 7 2/5 is more than 7.', 'Start at 7, not at 6.', [
        S('Find the whole number', L5(m=[(7, 'start', 'b')]), '“7 2/5 has **7** wholes. Put your finger on 7.”'), S('Jump 2 fifths', L5(**hops(1 / 5, 2, 7)), '“1 fifth, **2 fifths** after 7.”'), AT],
        ('Where do you start to find 4 2/3?', 'at 4', 'at 3'), use=NLT)], short='Draw the arrow')]

# ---------------------------------------------------------------- equivalent fractions
D['g3-equivalent-fraction-families'] = [g3_1.D['g3-equivalent-fraction-families'][0], Q('4/6 = 8/12 = 12/18 (2/3 is right too)', '8/12, 12/18', [
    W('5/7, 6/8', 'Added 1 to both', 'Added 1 to the top and the bottom each time. That makes a **new** amount, not an equal one.', 'Split every part. Multiply, never add.', [
        S('Compare the 2 bars', FR((4, 6, '4/6'), (5, 7, '5/7', 'r')), '“Look at the ends. Is the same amount shaded?” (No)'), S('Split each sixth into 2', FR((4, 6, '4/6'), (8, 12, '8/12', 'y')), '“Now 8 of 12 parts are shaded. **4/6 = 8/12**”'),
        S('Split each sixth into 3', FR((4, 6, '4/6'), (12, 18, '12/18', 'g')), '“Now 12 of 18 parts are shaded. **4/6 = 12/18**”')], ('Write 2 fractions equal to 3/5.', '6/10, 9/15', '4/6, 5/7'), use='paper strips'),
    W('8/6, 12/6', 'Changed only the top', 'Did 4 × 2 and 4 × 3, but kept the **6**. When we split the parts, all the parts are split.', 'Do the same to the top and the bottom.', [
        S('Compare the 2 bars', FR((4, 6, '4/6'), (8, 6, '8/6', 'r')), '“8/6 is more than 1 whole. Is 4/6 more than 1 whole?” (No)'), S('Split each sixth into 2', FR((4, 6, '4/6'), (8, 12, '8/12', 'y')), '“4 shaded parts make 8. All 6 parts make **12**.”'),
        S('Write it with ×', E('4 × 2 = **8**, 6 × 2 = **12**', '4 × 3 = **12**, 6 × 3 = **18**'), '“**8/12** and **12/18** are both equal to 4/6.”')], ('Write 2 fractions equal to 3/5.', '6/10, 9/15', '6/5, 9/5'), use='paper strips')], short='2 fractions equal to 4/6')]

# ---------------------------------------------------------------- tenths
B2 = lambda t, **o: NL(0, 2, .4, t=t, **o); E2 = [(0, '0'), (2, '2')]
ALL4 = [(0, '0'), (.4, '0.4'), (.8, '0.8'), (1.2, '1.2'), (1.6, '1.6'), (2, '2')]
D['g3-tenths-on-a-number-line'] = [Q('1.3, 1.4, 1.5. Each interval on line 2 is 0.4.', '1.3, 1.4, 1.5; 0.4', [
    g3_3.D['g3-tenths-on-a-number-line'][0]['wrong'][0],
    W('0.1 on line 2', 'Used line 1 again', 'Wrote 0.1 because line 1 counts in 0.1. Line 2 has other numbers and only **5** intervals.', 'Look at the ends. Count the intervals.', [
        S('Count the intervals', B2(E2, j=[(.4 * i, .4 * i + .4, str(i + 1)) for i in range(5)]), '“From 0 to 2 there are **5** equal intervals.”'), S('Share 20 tenths', BM([(4, '4', 'b')] * 5, top='2 wholes = 20 tenths'), '“20 tenths shared into 5. **4 tenths** each.”'),
        S('Check by counting', B2(ALL4), '“0.4, 0.8, 1.2, 1.6, 2. Each interval is **0.4**.”')], ('0 to 1 has 5 equal intervals. What is each worth?', '0.2', '0.1'), use='tenths pieces'),
    W('0.5 on line 2', 'Counted the intervals', 'Counted 5 intervals and wrote 0.5. But **5** is how many intervals, not how big each one is.', 'Share 20 tenths into 5.', [
        S('Try 0.5', NL(0, 2.5, .5, t=[(0, '0'), (.5, '0.5'), (1, '1'), (1.5, '1.5'), (2, '2'), (2.5, '2.5')]), '“5 jumps of 0.5 go to 2.5. That is **too far**.”'), S('Share 20 tenths', BM([(4, '4', 'b')] * 5, top='2 wholes = 20 tenths'), '“20 tenths shared into 5. **4 tenths** each.”'),
        S('Check by counting', B2(ALL4), '“0.4, 0.8, 1.2, 1.6, 2. Each interval is **0.4**.”')], ('0 to 1 has 5 equal intervals. What is each worth?', '0.2', '0.5'), show=0, use='tenths pieces')], short='The 2 lines')]
