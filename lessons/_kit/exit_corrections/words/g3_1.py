"""Grade 3, first batch: rounding, adding and subtracting to 1,000, money, times-tables and division facts, two-step problems, equal fractions."""
from kit import *

D = {}
INK, RED, BLUE, FILL, YEL = '#1A1614', '#C62828', '#0D47A1', '#7A9AC2', '#F6C96A'


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE, a='middle'): return f"<text x='{x:g}' y='{y:g}' font-size='{z}' fill='{c}' text-anchor='{a}' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'/>"


def discs(r, c, word):
    """r rows of c place value counters; word = 10 or 100 on each."""
    z = 32 if word == '10' else 36; s = tx(30 + c * z / 2, 20, c, 22) + tx(12, 30 + r * z / 2 + 7, r, 22)
    for i in range(r):
        for j in range(c): x, y = 30 + j * z + z / 2, 28 + i * z + z / 2; s += f"<circle cx='{x:g}' cy='{y:g}' r='{z / 2 - 2:g}' fill='{YEL if word == '10' else '#CBDDF2'}' stroke='{INK}' stroke-width='1.8'/>" + tx(x, y + 6, word, 15, INK)
    return SV(34 + c * z, 32 + r * z, s)


def nines(r):
    """r rows of 10 with the last one of each row crossed out: r x 10 - r = r x 9."""
    z = 26 if r < 6 else 22; s = ''
    for i in range(r):
        for j in range(10):
            x, y = 6 + j * z + z / 2 + (8 if j == 9 else 0), 6 + i * z + z / 2; s += f"<circle cx='{x:g}' cy='{y:g}' r='{z / 2 - 2.5:g}' fill='{YEL if j == 9 else FILL}' stroke='{INK}' stroke-width='1.5'/>"
            if j == 9: k = z / 2 - 3; s += ln(x - k, y - k, x + k, y + k, RED, 3.5) + ln(x + k, y - k, x - k, y + k, RED, 3.5)
    return SV(22 + 10 * z, 12 + r * z, s)


def links(a, b, n, A_, B_):
    """a things on the left, b on the right; lines from the first n on the left to all on the right."""
    H = max(a, b) * 32 + 34; ya = lambda i: 48 + (max(a, b) - a) * 16 + i * 32; yb = lambda i: 48 + (max(a, b) - b) * 16 + i * 32
    s = tx(52, 20, A_, 20, INK) + tx(222, 20, B_, 20, INK)
    for i in range(n):
        for j in range(b): s += ln(52, ya(i), 222, yb(j), RED if i == n - 1 else '#5B7FB0', 2.6)
    s += ''.join(f"<circle cx='52' cy='{ya(i)}' r='12' fill='{YEL}' stroke='{INK}' stroke-width='2'/>" + tx(52, ya(i) + 6, i + 1, 16, INK) for i in range(a))
    s += ''.join(f"<circle cx='222' cy='{yb(i)}' r='12' fill='{FILL}' stroke='{INK}' stroke-width='2'/>" for i in range(b))
    return SV(274, H, s)


def rainbow(*p, x=()):
    """A factor rainbow: p = the pairs from the outside in; x = pairs drawn in red."""
    n = len(p); s = ''; W = 2 * n * 48
    for i, (a, b) in enumerate(p):
        l, r = 28 + i * 48, W - 20 - i * 48; h = (r - l) * .42; c = RED if i in x else BLUE
        s += f"<path d='M{l} 124C{l} {124 - h * 1.3:.0f} {r} {124 - h * 1.3:.0f} {r} 124' fill='none' stroke='{c}' stroke-width='4'/>" + tx(l, 152, a, 25, c if i in x else INK) + tx(r, 152, b, 25, c if i in x else INK)
    return SV(W + 8, 160, s)


# ---------------------------------------------------------------- reteaches for more than one question
def rnd(n, a, b, near, st, mid=1):
    """Is n nearer to a or to b? A number line from a to b, a red arrow at n."""
    t = [(a, f(a))] + ([((a + b) / 2, f((a + b) // 2))] if mid else []) + [(b, f(b))]
    return NL(a, b, st, t=t, m=[(n, f(n), 'r')])
def ends(a, b, st): return NL(a, b, st, t=[(a, f(a)), (b, f(b))])
def count(k, n, **o): return NL(0, k * n, k, j=[(i * k, i * k + k, str(i + 1)) for i in range(n)], **o)


# ================================================================ rounding
D['g3-round-to-the-nearest-10'] = [Q('34 → 30, 145 → 150, 898 → 900', '30, 150, 900', [
    W('34 → 40', 'Always went up', 'Went up to the next ten. But 34 is 4 away from 30 and 6 away from 40.', 'Count the jumps to both tens. Pick the short one.', [
        S('Find the 2 tens', ends(30, 40, 1), '“34 is between **30** and **40**.”'),
        S('Count to both tens', NL(30, 40, 1, t=[(30, '30'), (34, '34'), (40, '40')], j=[(34, 30, '4'), (34, 40, '6')]), '“4 back to 30. 6 up to 40. Which is shorter?” (4)'),
        S('Write the near ten', rnd(34, 30, 40, 30, 1), '“34 is before 35, the middle. 34 rounds to **30**.”')], ('Round 62 to the nearest 10.', '60', '70'), use='a number line'),
    W('898 → 890', 'Did not go up to 900', 'Changed the 8 ones to 0 and kept the 9 tens. But 898 is much nearer to 900.', 'The next ten after 890 is 900.', [
        S('Count in tens', NL(860, 900, 10), '“860, 870, 880, 890 ... What ten is next?” (**900**)'),
        S('Put 898 on the line', rnd(898, 890, 900, 900, 1), '“898 is after 895, the middle. It is near **900**.”'),
        S('Count to both tens', NL(890, 900, 1, t=[(890, '890'), (898, '898'), (900, '900')], j=[(898, 890, '8'), (898, 900, '2')]), '“8 back, 2 up. 2 is shorter. 898 rounds to **900**.”')], ('Round 597 to the nearest 10.', '600', '590'), use='a number line')], short='Round 34, 145, 898'),
    Q('761 and 763 round to 760', '761 and 763', [
    W('Circled 765', 'Sent the 5 back', 'Sent 765 back to 760. 765 is in the middle, and a number in the middle goes **up**.', '5 ones: go up to the next ten.', [
        S('Find the middle', rnd(765, 760, 770, 770, 1, 0), '“765 is 5 from 760 and 5 from 770. It is in the **middle**.”'),
        S('Say the rule', TB(['Ones', 'Go'], ['0 1 2 3 4', 'back'], ['5 6 7 8 9', 'up'], h=1, hi=[(2, None)]), '“5 ones or more: go **up**. So 765 goes up to 770.”'),
        S('Try all 4 numbers', NL(760, 770, 1, t=[(760, '760'), (770, '770')], m=[(761, '761'), (763, '763'), (765, '765', 'r'), (767, '767', 'r')], W=420), '“Only **761 and 763** go back to 760.”')], ('Round 435 to the nearest 10.', '440', '430'), use='a number line')], short='Which round to 760?')]

D['g3-round-to-the-nearest-100'] = [Q('713 rounds to 700', '700', [
    W('710', 'Rounded to the nearest 10', '710 is the nearest **10**. The question asks for the nearest **100**.', 'Say it first: 713 is between 700 and 800.', [
        S('Circle the 100', E('nearest ((100))'), '“My answer is a number of **hundreds**: 600, 700, 800 ...”'),
        S('Find the 2 hundreds', ends(700, 800, 10), '“713 is between **700** and **800**.”'),
        S('Which one is near?', rnd(713, 700, 800, 700, 10), '“713 is before 750, the middle. It rounds to **700**.”')], ('Round 386 to the nearest 100.', '400', '390'), use='a number line'),
    W('800', 'Always went up', 'Went up to the next hundred. But 713 is only 13 away from 700.', 'Find 750, the middle. 713 is before it.', [
        S('Find the middle', NL(700, 800, 10, t=[(700, '700'), (750, '750'), (800, '800')]), '“**750** is in the middle of 700 and 800.”'),
        S('Put 713 on the line', rnd(713, 700, 800, 700, 10), '“713 is before the middle. Which hundred is near?” (700)'),
        S('Look at the tens', V(['7', '1', '3'], hi=1), '“1 ten is less than 5 tens, so go back. 713 rounds to **700**.”')], ('Round 528 to the nearest 100.', '500', '600'), use='a number line')], short='Round 713'),
    Q('44 rounds to 0, and 250 rounds to 300', '0 and 300', [
    W('44 → 100', 'Did not use 0', 'Thinks a number cannot round to 0. But 44 is 44 away from 0 and 56 away from 100.', '44 is between 0 and 100. 0 is near.', [
        S('Find the 2 hundreds', ends(0, 100, 10), '“44 has no hundreds. It is between **0** and **100**.”'),
        S('Find the middle', rnd(44, 0, 100, 0, 10), '“44 is before 50, the middle. Which one is near?” (0)'),
        S('Count to both', NL(0, 100, 10, t=[(0, '0'), (44, '44'), (100, '100')], j=[(44, 0, '44'), (44, 100, '56')]), '“44 is shorter than 56. 44 rounds to **0**.”')], ('Round 37 to the nearest 100.', '0', '100'), use='a number line'),
    W('250 → 200', 'Sent the 50 back', 'Sent 250 back to 200. 250 is in the middle, and a number in the middle goes **up**.', '5 tens: go up to the next hundred.', [
        S('Put 250 on the line', rnd(250, 200, 300, 300, 10, 0), '“50 back to 200. 50 up to 300. It is in the **middle**.”'),
        S('Say the rule', TB(['Tens', 'Go'], ['0 1 2 3 4', 'back'], ['5 6 7 8 9', 'up'], h=1, hi=[(2, None)]), '“5 tens or more: go **up**.”'),
        S('Look at the tens', V(['2', '5', '0'], hi=1), '“5 tens, so go up. 250 rounds to **300**.”')], ('Round 650 to the nearest 100.', '700', '600'), use='a number line')], short='Round 44 and 250')]

D['g3-round-to-the-nearest-10-100-or-1000'] = [Q('7,126 rounds to 7,130', '7,130', [
    W('7,100', 'Rounded to the nearest 100', '7,100 is the nearest **100**. The question asks for the nearest **10**.', 'Nearest 10: find the ten before and the ten after.', [
        S('Circle the 10', E('nearest ((10))'), '“I look for tens: 7,110, 7,120, 7,130 ...”'),
        S('Find the 2 tens', NL(7100, 7150, 10), '“7,126 is between **7,120** and **7,130**.”'),
        S('Which one is near?', rnd(7126, 7120, 7130, 7130, 1), '“7,126 is after the middle. It rounds to **7,130**.”')], ('Round 3,458 to the nearest 10.', '3,460', '3,500'), use='a number line'),
    W('7,120', 'Changed the ones to 0', 'Wrote 0 for the ones and stopped. That always goes back, but 6 ones go **up**.', '6 ones: go up to the next ten.', [
        S('Find the 2 tens', ends(7120, 7130, 1), '“7,126 is between **7,120** and **7,130**.”'),
        S('Count to both tens', NL(7120, 7130, 1, t=[(7120, '7,120'), (7126, '7,126'), (7130, '7,130')], j=[(7126, 7120, '6'), (7126, 7130, '4')]), '“6 back, 4 up. Which is shorter?” (4 up)'),
        S('Go up', TB(['Th', 'H', 'T', 'O'], ['7', '1', '2', '6'], ['7', '1', '3', '0'], h=1, hi=[(2, 2)]), '“2 tens go up to 3 tens. 7,126 rounds to **7,130**.”')], ('Round 3,458 to the nearest 10.', '3,460', '3,450'), use='a number line')], short='Round 7,126'),
    Q('4,996 → 5,000 and 2,006 → 2,000', '5,000 and 2,000', [
    W('4,996 → 4,900', 'Did not go up to 5,000', 'Changed 96 to 00 and kept the 9 hundreds. But 4,996 is only 4 away from 5,000.', 'The next hundred after 4,900 is 5,000.', [
        S('Count in hundreds', NL(4600, 5000, 100), '“4,700, 4,800, 4,900 ... What hundred is next?” (**5,000**)'),
        S('Put 4,996 on the line', rnd(4996, 4900, 5000, 5000, 10), '“4,996 is after 4,950, the middle. It is near **5,000**.”'),
        S('Count to both', TB(['From 4,996', 'How far'], ['back to 4,900', '96'], ['up to 5,000', '4'], h=1, hi=[(2, None)]), '“4 is much shorter than 96. 4,996 rounds to **5,000**.”')], ('Round 2,974 to the nearest 100.', '3,000', '2,900'), use='a number line'),
    W('2,006 → 2,010', 'Rounded to the nearest 10', '2,010 is the nearest **10**. The question asks for the nearest **1,000**.', '2,006 is between 2,000 and 3,000.', [
        S('Circle the 1,000', E('nearest ((1,000))'), '“My answer is a number of **thousands**: 1,000, 2,000, 3,000.”'),
        S('Find the 2 thousands', ends(2000, 3000, 100), '“2,006 is between **2,000** and **3,000**.”'),
        S('Which one is near?', rnd(2006, 2000, 3000, 2000, 100), '“2,006 is very near **2,000**. It rounds to 2,000.”')], ('Round 5,008 to the nearest 1,000.', '5,000', '5,010'), use='a number line')], short='Round 4,996 and 2,006')]

# ================================================================ adding and subtracting to 1,000
ab = add_blocks(437, 218)
D['g3-add-two-4-digit-numbers-one-exchange'] = [Q('437 + 218 = 655', '655', [
    W('645', 'Forgot the small 1', 'Added the ones, **7 + 8 = 15**, wrote the 5 and forgot the new ten.', 'Write the new ten as a small 1. Add it.', [
        ab[1], S('Exchange 10 ones for 1 ten', B(655, n={'t': 1}), '“The yellow ten is **new**. I must count it.”'), carry(437, 218, 1)[2]], ('326 + 248 =', '574', '564'), show=2, use=BLOCKS),
    W('6,415', 'Wrote 15 in the ones', 'Wrote all of 15 in the ones place. One place holds only one digit.', '15 ones is 1 ten and 5 ones.', ab, ('326 + 248 =', '574', '5,614'), show=2, use=BLOCKS),
    W('219', 'Subtracted', 'Took away: **437 − 218 = 219**.', 'Circle the sign. Put the numbers together.', sign(437, 218, '+', 'Add the blocks', B(655, n={'t': 1})), ('326 + 248 =', '574', '78'), show=0, use=BLOCKS)])]

D['g3-add-two-4-digit-numbers-more-than-one-exchange'] = [Q('268 + 457 = 725', '725', [
    W('615', 'Missed both small 1s', 'Did not add the new ten or the new hundred: 6 tens + 5 tens is 11 tens, and **2 + 4 = 6**.', 'Write each new 1. Add it in the next column.', [
        S('Add the ones', C(268, 457, '+', top={1: '1'}, hi=2, ans='  5'), '“8 + 7 = 15. I write 5. The new ten is a small **1**.”'),
        S('Add the tens and the small 1', C(268, 457, '+', top={0: '1', 1: '1'}, hi=1, ans=' 25'), '“6 + 5 + 1 = 12. I write 2. The new hundred is a small **1**.”'),
        S('Add the hundreds and the small 1', C(268, 457, '+', top={0: '1', 1: '1'}, hi=0, ans='725'), '“2 + 4 + 1 = 7. The answer is **725**.”')], ('376 + 248 =', '624', '514'), use=BLOCKS),
    W('625', 'Missed the new hundred', 'Added the new ten: **6 + 5 + 1 = 12** tens. Wrote the 2 but forgot the new hundred.', '12 tens is 1 hundred and 2 tens.', [
        S('Look at the tens', B((6, 12, 5)), '“I have **12 tens**. That is more than 9 tens.”'),
        S('Exchange 10 tens for 1 hundred', B(725, n={'h': 1}), '“10 tens make 1 **new** hundred. Now I have 7 hundreds.”'),
        S('Write the small 1 and add it', C(268, 457, '+', top={0: '1', 1: '1'}, hi=0, ans='725'), '“2 + 4 + 1 = 7. The answer is **725**.”')], ('376 + 248 =', '624', '524'), use=BLOCKS),
    W('61,115', 'Wrote 11 and 15', 'Wrote 6, 11 and 15 side by side. One place holds only one digit.', '10 of one kind: exchange for 1 of the next.', [
        S('Put them together', B((6, 11, 15), r=1), '“6 hundreds, 11 tens and 15 ones. Can I write 15 in one place?” (No)'),
        S('Exchange 10 ones for 1 ten', B((6, 12, 5), n={'t': 1}), '“Now I have **12 tens** and 5 ones.”'),
        S('Exchange 10 tens for 1 hundred', B(725, n={'h': 1}), '“7 hundreds, 2 tens, 5 ones. **268 + 457 = 725**”')], ('376 + 248 =', '624', '51,114'), use=BLOCKS)])]

D['g3-subtract-two-4-digit-numbers-one-exchange'] = [Q('361 − 255 = 106', '106', [
    W('114', 'Took 1 from 5', 'Took the small digit from the big digit: **5 − 1 = 4**. But the 5 is what we take away.', '1 one is not enough. Exchange 1 ten.', sub_exchange(361, 255), ('592 − 368 =', '224', '236'), use=BLOCKS),
    W('116', 'Did not cross out the 6', 'Made 11 ones, **11 − 5 = 6**, but still had 6 tens. 1 ten was used.', 'Cross out the 6 tens. Write 5.', cross_out(361, 255, 1), ('592 − 368 =', '224', '234'), use=BLOCKS),
    W('16', 'Left out the 0', 'No tens are left. The student did not write 0 in the tens place, so 1 hundred looks like 1 ten.', '0 tens: write the 0.', [
        S('Show what is left', B(106), '“1 hundred, no tens and 6 ones.”'), S('Write each place', V(['1', '0', '6'], hi=1), '“5 tens − 5 tens = 0 tens. I write **0** to keep the place.”'),
        S('Read the answer', C(361, 255, M, top={1: '5', 2: '11'}, cr=[1, 2], ans='106'), '“One hundred six. **361 − 255 = 106**”')], ('473 − 265 =', '208', '28'), use=BLOCKS)], short='361 − 255'),
    Q('1 hundred = 10 tens', '10', [
    W('100', 'Counted ones', '100 is how many **ones** are in 1 hundred. The question asks for tens.', 'Count the tens in 1 hundred: 10.', [
        S('Show 1 hundred', B(100), '“This is 1 hundred. It has 100 small ones.”'), S('Make it with tens', B(100, t=10, h=0), '“10, 20, 30 ... 100. How many **tens**?” (10)'),
        S('Say both', TB(['1 hundred', 'is'], ['tens', '10'], ['ones', '100'], h=1, hi=[(1, None)]), '“1 hundred is 100 ones. 1 hundred is **10 tens**.”')], ('2 hundreds = ? tens', '20', '200'), use=BLOCKS)], short='1 hundred = ? tens')]

D['g3-subtract-two-4-digit-numbers-more-than-one-exchange'] = [Q('634 − 275 = 359', '359', [
    W('469', 'Did not cross out', 'Exchanged 2 times, but did not cross out: **13 − 7 = 6** tens and **6 − 2 = 4** hundreds.', 'After each exchange, cross out and write 1 less.', [
        S('Exchange 1 ten', B((6, 2, 14), n={'o': 10}, g={'t': 1}), '“Now I have 14 ones. 3 tens are now **2 tens**.”'),
        S('Exchange 1 hundred', B((5, 12, 14), n={'t': 10}, g={'h': 1}), '“2 tens and 10 more is 12 tens. 6 hundreds are now **5**.”'),
        S('Write it, then subtract', C(634, 275, M, top={0: '5', 1: '12', 2: '14'}, cr=[0, 1, 2], ans='359'), '“14 − 5 = 9, 12 − 7 = 5, 5 − 2 = 3. The answer is **359**.”')], ('523 − 168 =', '355', '465'), show=2, use=BLOCKS)], short='634 − 275'),
    Q('702 − 128 = 574', '574', [
    W('626', 'Took 2 from 8', 'Took the small digit from the big digit: **8 − 2 = 6** and **2 − 0 = 2**.', '2 ones is not enough. Open 1 hundred.', [
        S('Make 702', B(702), '“I have 2 ones and no tens. Can I take away 8 ones?” (No)'),
        S('Exchange 1 hundred', B((6, 9, 12), n={'t': 9, 'o': 10}, g={'h': 1}), '“1 hundred is **9 tens and 10 ones**. Now I have 12 ones.”'),
        S('Take away 128', B((6, 9, 12), n={'t': 9, 'o': 10}, x={'h': 1, 't': 2, 'o': 8}), '“5 hundreds, 7 tens, 4 ones are left. **702 − 128 = 574**”')], ('604 − 237 =', '367', '433'), use=BLOCKS),
    W('584', 'Kept 10 tens', 'Made 10 tens, then gave 1 ten to the ones, but still had 10 tens: **10 − 2 = 8**.', '1 of the 10 tens goes to the ones. 9 are left.', [
        S('Exchange 1 hundred for 10 tens', B((6, 10, 2), n={'t': 10}, g={'h': 1}), '“6 hundreds, **10 tens**, 2 ones.”'),
        S('Exchange 1 ten for 10 ones', B((6, 9, 12), n={'o': 10}, g={'t': 1}), '“I gave 1 ten away. 10 tens are now **9 tens**.”'),
        S('Subtract each column', C(702, 128, M, top={0: '6', 1: '9', 2: '12'}, cr=[0, 1, 2], ans='574'), '“12 − 8 = 4, 9 − 2 = 7, 6 − 1 = 5. The answer is **574**.”')], ('503 − 146 =', '357', '367'), use=BLOCKS)], short='702 − 128')]

BK, PE = BM([(425, '425'), (238, '238')], top='?'), BM([(385, '385'), (375, '?', 'd')], top='760')
D['g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models'] = [Q('425 books and 238 more = 663 books', '663', [
    W('653', 'Forgot the new ten', 'Added **5 + 8 = 13** and forgot the new ten.', '13 ones: 1 new ten and 3.', [
        S('Show the story', BK, '“425 books and 238 more. I put them **together**.”'), S('Exchange 10 ones for 1 ten', B(663, n={'t': 1}), '“5 + 8 = 13 ones. That makes 1 **new** ten.”'), carry(425, 238, 1)[2]],
        ('318 pens and 257 more. How many?', '575', '565'), show=2, use=BLOCKS),
    W('187', 'Subtracted', '**425 − 238 = 187**. But it buys more.', 'Buys more: add the 2 parts.', [
        S('Read the story', E('buys 238 ((more))'), '“Does the school have more books now, or fewer?” (More)'), S('Look at the bar model', BK, '“425 and 238 are the 2 parts. The **whole** is missing.”'),
        S('Add the parts', B(663, n={'t': 1}), '“**425 + 238 = 663** books.”')], ('318 pens and 257 more. How many?', '575', '61'), use=BLOCKS)], short='How many books?'),
    Q('760 people, 385 adults, 375 children', '375', [
    W('1,145', 'Added', '**760 + 385 = 1,145**. But 760 is all of them.', '760 is the whole. Subtract.', [
        S('Find the whole', BM([(760, '760 people')]), '“760 is **all** the people: adults and children.”'), S('Show the part we know', PE, '“385 are adults. Can there be more than 760 children?” (No)'),
        S('Take away the part', NL(0, 760, 380, t=[(0, '0'), (375, '375'), (760, '760')], j=[(760, 375, '− 385')]), '“**760 − 385 = 375** children.”')], ('640 people, 275 adults. Children?', '365', '915')),
    W('425', 'No exchange', 'Took small from big: **5 − 0 = 5**, **8 − 6 = 2**.', '0 ones: exchange first.', [
        S('Make 760', B(760), '“I have 0 ones. Can I take away 5 ones?” (No)'), S('Exchange 1 ten and 1 hundred', B((6, 15, 10), n={'t': 10, 'o': 10}, g={'h': 1}), '“Now I have 10 ones, 15 tens and 6 hundreds.”'),
        S('Take away 385', B((6, 15, 10), n={'t': 10, 'o': 10}, x={'h': 3, 't': 8, 'o': 5}), '“3 hundreds, 7 tens, 5 ones are left. **375** children.”')], ('640 people, 275 adults. Children?', '365', '435'), use=BLOCKS)], short='How many children?')]

# ================================================================ money
def riyal(n, d): return NL(n, n + 1, .1, t=[(n, f'QR {n}'), (n + .5, '50 dh'), (n + 1, f'QR {n + 1}')], m=[(n + d / 100, f'{d} dh', 'r')])
D['g3-estimate-with-money-us-dollars-cents'] = [Q('QR 7 and 80 dh is about QR 8', 'QR 8', [
    W('QR 7', 'Left out the dirhams', 'Read only the riyals and forgot the 80 dh. 80 dh is almost 1 more riyal.', '80 dh is more than 50 dh: go up.', [
        S('Show the money', MO('5r', '1r', '1r', '50d', '25d', '5d'), '“QR 7 and 80 dh. It is **more** than QR 7.”'), S('Put it on the line', riyal(7, 80), '“80 dh is after 50 dh, the middle. Which riyal is near?” (QR 8)'),
        S('Count to QR 8', NL(0, 100, 10, t=[(0, 'QR 7'), (80, '80 dh'), (100, 'QR 8')], j=[(80, 100, '20 dh')]), '“Only 20 dh more makes QR 8. It is about **QR 8**.”')], ('Round QR 5 and 90 dh to the nearest riyal.', 'QR 6', 'QR 5'), use='riyals and dirhams'),
    W('QR 10', 'Rounded to the nearest 10', 'Went to the next 10 riyals. The question asks for the nearest **1 riyal**.', 'Find the riyal before and the riyal after.', [
        S('Count in riyals', NL(5, 10, 1), '“QR 7 and 80 dh is between QR 7 and which riyal?” (QR 8)'), S('Look closely', riyal(7, 80), '“80 dh is after the middle. It is near **QR 8**.”'),
        S('Show the money', MO('5r', '1r', '1r', '50d', '25d', '5d'), '“20 dh more makes 1 riyal. It is about **QR 8**.”')], ('Round QR 6 and 75 dh to the nearest riyal.', 'QR 7', 'QR 10'), use='riyals and dirhams')], short='Round QR 7 and 80 dh'),
    Q('QR 4 and 85 dh + QR 2 and 70 dh is about QR 8', 'QR 8', [
    W('QR 7 and 55 dh', 'Found the exact total', 'Added the exact prices. The sum is right, but estimate means: **round first**, then add.', 'Round each price first. Then add.', [
        S('Round the first price', riyal(4, 85), '“85 dh is after the middle. About **QR 5**.”'), S('Round the second price', riyal(2, 70), '“70 dh is after the middle. About **QR 3**.”'),
        S('Add the easy numbers', MO('5r', '1r', '1r', '1r'), '“5 + 3 = 8. It is about **QR 8**.”')], ('Estimate: QR 3 and 90 dh + QR 4 and 65 dh', 'QR 9', 'QR 8 and 55 dh'), show=0, use='riyals and dirhams'),
    W('QR 7', 'Rounded only one price', 'Rounded QR 4 and 85 dh to QR 5, but left out the 70 dh: **5 + 2 = 7**.', 'Round both prices.', [
        S('Make a table', TB(['Price', 'About'], ['QR 4 and 85 dh', 'QR 5'], ['QR 2 and 70 dh', '?'], h=1), '“One price is rounded. What about the other one?”'), S('Round the second price', riyal(2, 70), '“70 dh is more than 50 dh. About **QR 3**.”'),
        S('Add', MO('5r', '1r', '1r', '1r'), '“5 + 3 = 8. It is about **QR 8**.”')], ('Estimate: QR 3 and 90 dh + QR 4 and 65 dh', 'QR 9', 'QR 8'), use='riyals and dirhams')], short='Estimate the total')]

D['g3-calculate-with-money-us-dollars-cents'] = [Q('QR 2, 36 dh + QR 1, 42 dh = QR 3, 78 dh', 'QR 3 and 78 dh', [
    W('QR 1 and 6 dh', 'Subtracted', 'Took away: **2 − 1 = 1** riyal and **42 − 36 = 6** dirhams.', 'Circle the +. Put the money together.', [
        S('Circle the sign', E('QR 2, 36 dh', '((+)) QR 1, 42 dh'), '“Plus. I put the money **together**.”'), S('Put the riyals together', MO('1r', '1r', '1r'), '“2 riyals and 1 riyal is **3 riyals**.”'),
        S('Add the dirhams', TB(['', 'QR', 'dh'], ['', '2', '36'], ['+', '1', '42'], ['', '3', '78'], h=1, hi=[(3, 1), (3, 2)]), '“36 + 42 = 78. The answer is **QR 3 and 78 dh**.”')], ('QR 3 and 25 dh + QR 1 and 52 dh', 'QR 4 and 77 dh', 'QR 2 and 27 dh'), show=2, use='riyals and dirhams')], short='Add'),
    Q('QR 6 − QR 3, 45 dh = QR 2, 55 dh', 'QR 2 and 55 dh', [
    W('QR 3 and 45 dh', 'Took away only riyals', 'Took away the 3 riyals, **6 − 3 = 3**, and kept the 45 dh. We must take away the 45 dh too.', 'Open 1 riyal: 100 dh. Take away 45 dh.', [
        S('Take away QR 3', MO(*['1r'] * 6, x=3), '“3 riyals are left. I must still take away **45 dh**.”'),
        S('Exchange 1 riyal', MO('1r', '1r', '50d', '5d', '25d', '10d', '10d'), '“1 riyal is **100 dh**. Now I have 2 riyals and 100 dh.”'),
        S('Take away 45 dh', MO('1r', '1r', '50d', '5d', '25d', '10d', '10d', x=3), '“100 − 45 = 55. **QR 2 and 55 dh** are left.”')], ('QR 8 − QR 5 and 30 dh', 'QR 2 and 70 dh', 'QR 3 and 30 dh'), use='riyals and dirhams'),
    W('QR 3 and 55 dh', 'Kept the exchanged riyal', 'Made 100 dh, **100 − 45 = 55**, but still had 6 riyals: **6 − 3 = 3**. 1 riyal was used.', 'After the exchange there are 5 riyals.', [
        S('Exchange 1 riyal', MO(*['1r'] * 5, '50d', '25d', '10d', '10d', '5d'), '“QR 6 is the same as **5 riyals** and 100 dh.”'),
        S('Write it', TB(['', 'QR', 'dh'], ['', '5', '100'], [M, '3', '45'], h=1, hi=[(1, 1), (1, 2)]), '“I gave 1 riyal away. 6 is now **5**.”'),
        S('Subtract', TB(['', 'QR', 'dh'], ['', '5', '100'], [M, '3', '45'], ['', '2', '55'], h=1, hi=[(3, 1), (3, 2)]), '“5 − 3 = 2 and 100 − 45 = 55. **QR 2 and 55 dh**.”')], ('QR 8 − QR 5 and 30 dh', 'QR 2 and 70 dh', 'QR 3 and 70 dh'), use='riyals and dirhams')], short='Subtract')]

# ================================================================ times-tables and division facts
D['g3-multiply-by-10'] = [Q('26 × 10 = 260', '260', [
    W('36', 'Added 10', 'Added: **26 + 10 = 36**. The sign is ×.', '26 × 10 is 26 tens, not 10 more.', [
        S('Show 26 tens', B((0, 26, 0)), '“26 × 10 is **26 tens**. This is much more than 36.”'),
        S('Exchange 20 tens', B(260, n={'h': 2}), '“10 tens make 1 hundred. 20 tens make **2 hundreds**.”'),
        S('Read the number', V(['2', '6', '0']), '“2 hundreds, 6 tens, 0 ones. **26 × 10 = 260**”')], ('43 × 10 =', '430', '53'), use=BLOCKS),
    W('2,600', 'Wrote 2 zeros', 'Multiplied by 100: **26 × 100 = 2,600**. ×10 moves each digit only 1 place.', '×10: each digit moves 1 place.', [
        S('Write 26 in the chart', V(['', '2', '6']), '“2 tens and 6 ones.”'),
        S('Move each digit 1 place', V(['', '2', '6'], ['2', '6', '0']), '“2 tens become 2 hundreds. 6 ones become 6 tens. **0** fills the ones.”'),
        S('Show it with blocks', B(260), '“2 hundreds and 6 tens. **26 × 10 = 260**”')], ('43 × 10 =', '430', '4,300'), use=BLOCKS)], short='26 × 10'),
    Q('50 × 4 = 200', '200', [
    W('20', 'Forgot the tens', 'Worked out **5 × 4 = 20** and stopped. But 50 is 5 **tens**, so the answer is 20 tens.', '5 tens × 4 = 20 tens = 200.', [
        S('Show 4 notes of QR 50', MO('50r', '50r', '50r', '50r'), '“50 × 4 has the same answer as 4 × 50. Can 4 notes of QR 50 be only QR 20?” (No)'),
        S('Count the tens', discs(4, 5, '10'), '“50 is 5 tens. 4 rows of 5 tens is **20 tens**.”'),
        S('Exchange the tens', B((2, 0, 0), n={'h': 2}), '“20 tens is 2 hundreds. **50 × 4 = 200**”')], ('30 × 5 =', '150', '15'), use='tens counters')], short='50 × 4')]

D['g3-related-facts-multiplication-and-division'] = [Q('80 × 6 = 480 and 8 × 600 = 4,800', '480 and 4,800', [
    W('4,800 for 80 × 6', 'Added 2 zeros', 'Made 48 **hundreds**. But 80 is 8 **tens**, so the answer is 48 tens.', '8 tens × 6 = 48 tens = 480.', [
        S('Start with the fact', A(6, 8, lb=1), '“**8 × 6 = 48**, the same answer as 6 × 8: 6 rows of 8.”'),
        S('Change each one to a ten', discs(6, 8, '10'), '“Now each counter is 10. 6 rows of 8 tens is **48 tens**.”'),
        S('Write 48 tens', V(['4', '8', '0']), '“48 tens is 480. One zero, for tens. **80 × 6 = 480**”')], ('I know 7 × 4 = 28. 70 × 4 =', '280', '2,800'), use='tens counters'),
    W('480 for 8 × 600', 'Added only 1 zero', 'Used 6 tens, not 6 hundreds: **8 × 60 = 480**. 600 is 6 **hundreds**.', '8 × 6 hundreds = 48 hundreds = 4,800.', [
        S('Say what 600 is', B(600), '“600 is **6 hundreds**.”'),
        S('Make 8 rows of 6 hundreds', discs(8, 6, '100'), '“8 × 6 = 48, so this is **48 hundreds**.”'),
        S('Write 48 hundreds', TB(['Th', 'H', 'T', 'O'], ['4', '8', '0', '0'], h=1), '“48 hundreds is 4,800. **8 × 600 = 4,800**”')], ('I know 7 × 4 = 28. 7 × 400 =', '2,800', '280'), use='hundreds counters')], short='80 × 6 and 8 × 600'),
    Q('420 ÷ 6 = 70', '70', [
    W('7', 'Forgot the tens', 'Used **42 ÷ 6 = 7** and stopped. But 420 is 42 **tens**.', '42 tens ÷ 6 = 7 tens = 70.', [
        S('Say what 420 is', B((4, 2, 0)), '“4 hundreds and 2 tens is **42 tens**.”'),
        S('Share 42 tens in 6 rows', discs(6, 7, '10'), '“42 ÷ 6 = 7. Each row has **7 tens**.”'),
        S('Check with ×', E('70 × 6 = **420**', '420 ÷ 6 = **70**'), '“7 tens is 70. **420 ÷ 6 = 70**”')], ('I know 35 ÷ 5 = 7. 350 ÷ 5 =', '70', '7'), use='tens counters')], short='420 ÷ 6')]

D['g3-multiples-of-3'] = [Q('4 × 3 + 1 × 3 = 15', '15', [
    W('13', 'Added 1, not 3', 'Worked out **4 × 3 = 12**, then added 1: **12 + 1 = 13**. But 1 × 3 is one more group of 3.', '1 × 3 is 1 more group of 3.', [
        S('Make 4 groups of 3', G(3, 3, 3, 3), '“4 × 3 = **12**.”'), S('Make 1 more group', G(3, w='1 × 3'), '“1 × 3 is one group. It has **3**, not 1.”'),
        S('Put them together', A(5, 3, s=4), '“12 + 3 = 15. That is 5 groups of 3. The answer is **15**.”')], ('5 × 3 + 1 × 3 =', '18', '16'), use='counters'),
    W('39', 'Worked left to right', 'Did 12 + 1 first, then × 3: **13 × 3 = 39**. We multiply before we add.', 'Do both × first. Then add.', [
        S('Circle each ×', E('((4 × 3)) + ((1 × 3))'), '“There are 2 parts. I multiply each part first.”'), S('Make each part', MM((A(4, 3), '4 × 3 = 12'), (A(1, 3), '1 × 3 = 3')), '“4 rows of 3 is 12. 1 row of 3 is 3.”'),
        S('Add the 2 parts', A(5, 3, s=4), '“12 + 3 = **15**. The answer is 15.”')], ('5 × 3 + 1 × 3 =', '18', '48'), use='counters')], short='4 × 3 + 1 × 3'),
    Q('27 is a multiple of 3: 27 = 9 × 3', 'Yes', [
    W('Circled No', 'Looked at the last digit', 'Thinks that a multiple of 3 must end in 3, 6 or 9. But 12, 15, 18 and 27 are multiples of 3 too.', 'Count in 3s. Do you say 27?', [
        S('Count in 3s', HC(3, 30, by=3, c=5), '“3, 6, 9, 12 ... These are the multiples of 3. Look at the last digits.”'), S('Find 27', HC(3, 30, by=3, c=5, hi=[27]), '“I say **27**. It is the number 9 jump.”'),
        S('Make groups of 3', A(9, 3, lb=1), '“9 groups of 3, and none left over. **Yes**: 27 = 9 × 3.”')], ('Is 24 a multiple of 3?', 'Yes (8 × 3)', 'No'), use='27 counters')], short='Is 27 a multiple of 3?')]

D['g3-multiply-and-divide-by-6'] = [Q('6 × 3 = 18, so 6 × 6 = 36', '36', [
    W('24', 'Added 6, not doubled', 'Found **6 × 3 = 18**, then added 6: **18 + 6 = 24**. 6 is double 3, so double the answer.', '6 × 6 is double 6 × 3.', [
        S('Make 6 rows of 3', A(6, 3, lb=1), '“**6 × 3 = 18**.”'), S('Make each row double', A(6, 6, s=3, by='c'), '“Each row had 3. Now it has 6. We added another **18**, not 6.”'),
        S('Double 18', PW(36, 18, 18, hi='w'), '“18 + 18 = 36. **6 × 6 = 36**”')], ('4 × 3 = 12, so 4 × 6 =', '24', '18'), use='counters'),
    W('12', 'Added', 'Added: **6 + 6 = 12**. 6 × 6 is 6 groups of 6.', '6 × 6 is 6 groups of 6.', [
        S('Show 6 + 6', A(2, 6), '“This is 6 + 6: only **2 groups** of 6.”'), S('Show 6 × 6', A(6, 6, lb=1), '“This is 6 × 6: **6 groups** of 6.”'),
        S('Use the 3s fact', A(6, 6, s=3, by='c'), '“6 × 3 = 18. Double 18 is 36. **6 × 6 = 36**”')], ('7 × 6 =', '42', '13'), use='counters')], short='6 × 6'),
    Q('60 ÷ 6 = 10', '10', [
    W('54', 'Subtracted', 'Took away: **60 − 6 = 54**. The sign is ÷: how many 6s are in 60?', 'Count the 6s in 60.', [
        S('Circle the sign', E('60 ((÷)) 6'), '“How many groups of 6 are in 60?”'), S('Jump in 6s to 60', count(6, 10, t=[(0, '0'), (30, '30'), (60, '60')]), '“6, 12, 18 ... 60. Count the jumps.” (10)'),
        S('Check with ×', A(10, 6, lb=1), '“10 groups of 6 is 60. **60 ÷ 6 = 10**”')], ('30 ÷ 6 =', '5', '24'), use='counters')], short='60 ÷ 6')]

D['g3-6-times-table-and-division-facts'] = [Q('6 × 6 = 36 and 70 ÷ 7 = 10', '6 and 70', [
    W('17', 'Added 7 and 10', 'For ? ÷ 7 = 10, added: **7 + 10 = 17**. The missing number is the whole: 10 groups of 7.', '? ÷ 7 = 10 means 10 × 7 = ?', [
        S('Say it with groups', G(*[7] * 10), '“The number makes **10 groups of 7**.”'), S('Find the whole', A(10, 7, lb=1), '“10 rows of 7. **10 × 7 = 70**.”'),
        S('Check it', E('**70** ÷ 7 = 10'), '“70 in groups of 7 is 10 groups. The missing number is **70**.”')], ('Find the missing number: ? ÷ 5 = 8.', '40', '13'), use='counters'),
    W('30', 'Subtracted', 'For 6 × ? = 36, took away: **36 − 6 = 30**. But 6 × 30 is much more than 36.', '6 rows of what make 36?', [
        S('Say it with rows', E('6 rows of **?** = 36'), '“6 rows. How many in each row?”'), S('Count in 6s to 36', count(6, 6), '“6, 12, 18, 24, 30, 36. How many jumps?” (6)'),
        S('Show the rows', A(6, 6, lb=1), '“6 rows of 6 is 36. The missing number is **6**. For the other one it is **70**.”')], ('Find the missing number: 6 × ? = 42.', '7', '36'), use='counters')], short='Missing numbers'),
    Q('54 ÷ 6 = 9 and 54 ÷ 9 = 6', '9 and 6', [
    W('6 and 9', 'Swapped the answers', 'Wrote the number we divide by. 54 ÷ 6 asks how many 6s, and that is 9.', '54 ÷ 6: how many 6s are in 54?', [
        S('Show 6 × 9 = 54', A(6, 9, lb=1), '“6 rows of 9. All of it is **54**.”'), S('Share 54 in 6 rows', A(6, 9, s=1, lb=['6', '?']), '“54 ÷ 6: look at 1 row. It has **9**.”'),
        S('Write both facts', E('54 ÷ 6 = **9**', '54 ÷ 9 = **6**'), '“I divide by one number. The answer is the **other** number.”')], ('7 × 8 = 56. 56 ÷ 7 = ? 56 ÷ 8 = ?', '8 and 7', '7 and 8'), use='counters')], short='54 ÷ 6 and 54 ÷ 9')]

D['g3-multiply-and-divide-by-9'] = [Q('8 × 9 = 72 edges', '72', [
    W('17', 'Added 8 and 9', 'Added: **8 + 9 = 17**. But there are 8 prisms, and each one has 9 edges.', '8 prisms: 8 groups of 9.', [
        S('Draw the 8 prisms', SH(*[dict(t='tri-prism', l='9')] * 8), '“Each prism has **9** edges. We count 9 eight times.”'), S('Use 10s', A(8, 10, s=9, by='c'), '“8 rows of 10 is **80**. That is 1 too many in each row.”'),
        S('Take away the yellow ones', nines(8), '“80 − 8 = 72. **8 × 9 = 72** edges.”')], ('6 × 9 =', '54', '15'), show=2, use='counters'),
    W('80', 'Used 10 and stopped', 'Used **8 × 10 = 80** and stopped. 9 is 1 less than 10, so each group has 1 too many.', '9 is 1 less than 10: take 1 from each group.', [
        S('Make 8 rows of 10', A(8, 10, lb=1), '“**8 × 10 = 80**. But I need rows of 9.”'), S('Take 1 from each row', nines(8), '“8 rows, so I take away **8**.”'),
        S('Jump back 8', L(72, (80, 72, '− 8')), '“80 − 8 = 72. **8 × 9 = 72** edges.”')], ('6 × 9 =', '54', '60'), use='counters')], short='8 × 9'),
    Q('5 × 9 = 45, 45 ÷ 5 = 9, 45 ÷ 9 = 5', '45, 45, 9, 5', [
    W('40 for 45 ÷ 5', 'Subtracted', 'Took away: **45 − 5 = 40**. The sign is ÷, not −.', 'Share 45 in 5 rows. Look at 1 row.', [
        S('Show the fact we know', A(5, 9, lb=1), '“**5 × 9 = 45**. 5 rows of 9.”'), S('Look at 1 row', A(5, 9, s=1, lb=['5', '?']), '“45 in 5 equal rows. How many in 1 row?” (9)'),
        S('Write the family', E('45 ÷ 5 = **9**', '45 ÷ 9 = **5**'), '“The family has only 3 numbers: 5, 9 and 45. **45 ÷ 5 = 9**”')], ('30 ÷ 5 =', '6', '25'), use='counters')], short='Fact family 5, 9, 45')]

D['g3-9-times-table-and-division-facts'] = [Q('8 × 9 = 72 and 36 ÷ 9 = 4', '72 and 4', [
    W('63 for 8 × 9', 'Missed one group of 9', 'Counted only 7 groups of 9: **7 × 9 = 63**.', 'Start at 8 × 10 = 80. Take away 8.', [
        S('Make 8 rows of 10', A(8, 10, lb=1), '“**8 × 10 = 80**. Count the rows: 8.”'), S('Take 1 from each row', nines(8), '“Now each row has 9. I took away **8**.”'),
        S('Jump back 8', L(72, (80, 72, '− 8')), '“80 − 8 = 72. **8 × 9 = 72**”')], ('7 × 9 =', '63', '54'), use='counters'),
    W('27 for 36 ÷ 9', 'Subtracted', 'Took away: **36 − 9 = 27**. The sign is ÷: how many 9s are in 36?', 'Count the 9s in 36.', [
        S('Circle the sign', E('36 ((÷)) 9'), '“How many groups of 9 are in 36?”'), S('Jump in 9s to 36', count(9, 4), '“9, 18, 27, 36. How many jumps?” (4)'),
        S('Check with ×', A(4, 9, lb=1), '“4 groups of 9 is 36. **36 ÷ 9 = 4**”')], ('45 ÷ 9 =', '5', '36'), use='counters')], short='8 × 9 and 36 ÷ 9'),
    Q('3 × 9 = 30 − 3 = 27', '27', [
    W('29', 'Took away 1, not 3', 'Took away only 1: **30 − 1 = 29**. But each of the 3 groups has 1 too many.', '3 groups: take 1 from each group.', [
        S('Make 3 rows of 10', A(3, 10, lb=1), '“**3 × 10 = 30**.”'), S('Take 1 from each row', nines(3), '“1, 2, 3. I take away **3**, one from each row.”'),
        S('Jump back 3', L(27, (30, 27, '− 3')), '“30 − 3 = 27. **3 × 9 = 27**”')], ('Use 6 × 10 = 60. Find 6 × 9.', '54', '59'), use='counters'),
    W('21', 'Took away 9, not 3', 'Took away 9: **30 − 9 = 21**. That is not 1 from each group.', '3 groups: take away 3.', [
        S('Compare the 2 facts', MM((A(3, 10), '3 × 10'), (A(3, 9), '3 × 9'), v=1), '“3 rows and 3 rows. What is different?” (Each row has 1 less)'), S('Cross out 1 in each row', nines(3), '“There are 3 rows, so I cross out **3**.”'),
        S('Jump back 3', L(27, (30, 27, '− 3')), '“30 − 3 = 27. **3 × 9 = 27**”')], ('Use 6 × 10 = 60. Find 6 × 9.', '54', '51'), use='counters')], short='3 × 9')]

D['g3-the-3-6-and-9-times-tables'] = [Q('9 × 3 = 27, 9 × 6 = 54, 9 × 9 = 81', '54 and 81', [
    W('30 for 9 × 6', 'Added 3 to 27', 'Added 3: **27 + 3 = 30**. 6 is double 3, so the answer is double 27.', '9 × 6 is double 9 × 3.', [
        S('Make 9 rows of 3', A(9, 3, lb=1), '“**9 × 3 = 27**.”'), S('Make each row 6', A(9, 6, s=3, by='c'), '“**Each** of the 9 rows gets 3 more. That is 27 more, not 3.”'),
        S('Double 27', PW(54, 27, 27, hi='w'), '“27 + 27 = 54. **9 × 6 = 54**”')], ('8 × 3 = 24, so 8 × 6 =', '48', '27'), use='counters'),
    W('54 for 9 × 9', 'Doubled 27', 'Doubled: **27 + 27 = 54**. That is 9 × 6. 9 is **three** 3s, so we need 27 three times.', '9 is 3 + 3 + 3: add 27 three times.', [
        S('Break apart the 9', E('9 = **3 + 3 + 3**'), '“How many 3s are in 9?” (3)'), S('Make 3 parts', BM([(27, '27'), (27, '27'), (27, '27')], top='9 × 9'), '“Each part is 9 × 3 = 27. There are **3** parts.”'),
        S('Add the parts', L(81, (27, 54, '+ 27'), (54, 81, '+ 27')), '“27, 54, 81. **9 × 9 = 81**, and 9 × 6 = 54.”')], ('7 × 3 = 21, so 7 × 9 =', '63', '42'), use='counters')], short='9 × 6 and 9 × 9'),
    Q('18 ÷ 6 = 3 and 72 ÷ 9 = 8', '3 and 8', [
    W('6 for 18 ÷ 6', 'Divided by 3', 'Used the 3s: **18 ÷ 3 = 6**. The question asks for 6s, and 18 ÷ 6 is half of that.', 'How many 6s are in 18?', [
        S('Take 18 counters', A(3, 6), '“18 counters. I make groups of **6**.”'), S('Count the 6s', count(6, 3), '“6, 12, 18. How many jumps?” (3)'),
        S('Check with ×', G(6, 6, 6), '“3 groups of 6 is 18. **18 ÷ 6 = 3**”')], ('24 ÷ 6 =', '4', '8'), use='18 counters')], short='18 ÷ 6 and 72 ÷ 9')]

D['g3-multiply-and-divide-by-7'] = [Q('5 × 7 = 35, 2 × 7 = 14, 7 × 7 = 49', '49', [
    W('37', 'Added 2, not 2 × 7', 'Added 2: **35 + 2 = 37**. But 2 more groups of 7 is 14.', 'Add 2 groups of 7, not 2.', [
        S('Make 5 rows of 7', A(5, 7, lb=1), '“**5 × 7 = 35**.”'), S('Put 2 more rows', A(7, 7, s=5), '“2 more **rows** of 7. How many yellow ones?” (14)'),
        S('Add the 2 parts', PW(49, 35, 14, hi='w'), '“35 + 14 = 49. **7 × 7 = 49**”')], ('5 × 4 = 20, so 7 × 4 =', '28', '22'), use='counters'),
    W('14 for 7 × 7', 'Added 7 and 7', 'Added: **7 + 7 = 14**. That is only 2 groups of 7.', '7 × 7 is 7 groups of 7.', [
        S('Show 7 + 7', A(2, 7, lb=1), '“This is 7 + 7: **2 groups** of 7.”'), S('Show 7 × 7', A(7, 7, s=5), '“This is 7 groups of 7: 5 groups and 2 groups.”'),
        S('Add the 2 parts', PW(49, 35, 14, hi='w'), '“35 + 14 = 49. **7 × 7 = 49**”')], ('6 × 7 =', '42', '13'), use='counters')], short='7 × 7'),
    Q('21 ÷ 7 = 3 and 56 ÷ 7 = 8', '3 and 8', [
    W('7 for 56 ÷ 7', 'Missed one 7', 'Stopped 1 jump too early: **7 × 7 = 49**, not 56.', 'Count in 7s until you say 56.', [
        S('Jump 5 times', count(7, 5), '“5 × 7 = 35. Am I at 56?” (No)'), S('Jump on to 56', count(7, 8), '“42, 49, **56**. How many jumps now?” (8)'),
        S('Check with ×', A(8, 7, lb=1), '“8 groups of 7 is 56. **56 ÷ 7 = 8**, and 21 ÷ 7 = 3.”')], ('42 ÷ 7 =', '6', '5'), use='counters')], short='21 ÷ 7 and 56 ÷ 7')]

D['g3-7-times-table-and-division-facts'] = [Q('6 × 7 = 42, 42 ÷ 7 = 6, 42 ÷ 6 = 7', '42, 42, 6, 7', [
    W('7 and 6', 'Swapped the ÷ answers', 'Wrote 7 for 42 ÷ 7 and 6 for 42 ÷ 6. That is the number we divide by, not the answer.', '42 ÷ 7: how many 7s are in 42?', [
        S('Show the family', A(6, 7, lb=1), '“6 rows of 7. All of it is **42**.”'), S('Count the 7s', count(7, 6), '“42 ÷ 7: how many 7s? 1, 2, 3, 4, 5, **6**.”'),
        S('Write both facts', E('42 ÷ 7 = **6**', '42 ÷ 6 = **7**'), '“I divide by one number. The answer is the **other** number.”')], ('7 × 9 = 63. 63 ÷ 7 = ? 63 ÷ 9 = ?', '9 and 7', '7 and 9'), use='counters')], short='Fact family 6, 7, 42'),
    Q('7 × 11 = 77 and 24 ÷ 3 = 8', '11 and 3', [
    W('192', 'Multiplied 24 and 8', 'For 24 ÷ ? = 8, multiplied: **24 × 8 = 192**. But 24 is the whole. The answer must be smaller.', '24 is the whole. How many 8s are in 24?', [
        S('Find the whole', OB((24, 'c')), '“24 is all of them. I share them, so my answer is **less** than 24.”'), S('Count the 8s in 24', count(8, 3), '“8, 16, 24. How many jumps?” (3)'),
        S('Check it', A(3, 8, lb=1), '“24 in 3 rows is 8 in each row. **24 ÷ 3 = 8**”')], ('Find the missing number: 30 ÷ ? = 6.', '5', '180'), use='24 counters'),
    W('70', 'Subtracted 7', 'For 7 × ? = 77, took away: **77 − 7 = 70**. But 7 × 70 is much more than 77.', '7 rows of what make 77?', [
        S('Say it with rows', E('7 rows of **?** = 77'), '“7 equal rows. How many in each row?”'), S('Use 7 × 10', A(7, 11, s=10, by='c'), '“7 × 10 = 70. 7 more makes 77, so 1 more in each row.”'),
        S('Write the missing number', E('7 × **11** = 77'), '“10 and 1 is 11. **7 × 11 = 77**”')], ('Find the missing number: 7 × ? = 56.', '8', '49'), use='counters')], short='Fill in the blanks')]

D['g3-multiply-three-numbers'] = [Q('7 × 4 × 5 = 140', '140', [
    W('28 or 20', 'Stopped after 1 step', 'Multiplied only one pair: **7 × 4 = 28** or **4 × 5 = 20**. One number is still left.', 'Cross off the 2 numbers you used. What is left?', [
        S('Multiply one pair', A(4, 5, lb=1), '“**4 × 5 = 20**. I used 4 and 5. Which number is left?” (7)'), S('Make 7 layers of 20', CU(5, 4, 7, top=1), '“One layer is 20 cubes. There are **7** layers.”'),
        S('Multiply again', B((0, 14, 0)), '“7 × 2 tens = 14 tens. The answer is **140**.”')], ('6 × 2 × 5 =', '60', '12 or 10'), use='cubes'),
    W('16', 'Added', 'Added all 3 numbers: **7 + 4 + 5 = 16**. The signs are ×.', 'Circle each ×. 4 × 5 first, then × 7.', [
        S('Circle the signs', E('7 ((×)) 4 ((×)) 5'), '“2 signs, so I multiply **2 times**.”'), S('Multiply the easy pair', A(4, 5, lb=1), '“4 rows of 5 is 20. **4 × 5 = 20**.”'),
        S('Now 7 times', B((0, 14, 0)), '“7 × 2 tens = 14 tens. The answer is **140**.”')], ('6 × 2 × 5 =', '60', '13'), use='counters'),
    W('33', 'Multiplied, then added', 'Did **7 × 4 = 28**, then added the 5: **28 + 5 = 33**. The second sign is × too.', '28 × 5 = 5 × 28: 5 groups of 28, not 5 more.', [
        S('Circle the second sign', E('7 × 4 ((×)) 5'), '“After the first pair I still **multiply**.”'), S('Make 5 groups of 28', BM([(28, '28')] * 5, top='5 groups'), '“7 × 4 = 28. 28 × 5 = 5 × 28: **5** groups of 28, not 5 more.”'),
        S('Pick an easier pair', CU(5, 4, 7, top=1), '“4 × 5 = 20 is easier. 20 × 7 = 140. The answer is **140**.”')], ('6 × 2 × 5 =', '60', '17'), use='cubes')])]

D['g3-multiply-by-1-and-0'] = [Q('11 × 1 = 11 and 11 × 0 = 0', '11 and 0', [
    W('12 for 11 × 1', 'Added 1', 'Added: **11 + 1 = 12**. But 11 × 1 is 11 groups of 1.', '11 groups of 1: count them.', [
        S('Show 11 + 1', OB((11, 'c', 'b'), (1, 'c', 'r')), '“This is 11 + 1. I put **1 more**.”'), S('Show 11 × 1', G(*[1] * 11), '“This is 11 × 1: 11 plates, **1** on each plate.”'),
        S('Count them', OB((11, 'c', 'y'), num=1, per=6), '“1, 2, 3 ... **11**. So 11 × 1 = 11, and 11 × 0 = 0.”')], ('14 × 1 =', '14', '15'), use='counters'),
    W('1 for 11 × 1', 'Thinks × 1 makes 1', 'Thinks that the answer is always 1 when we multiply by 1. The number stays the **same**.', '11 × 1 is the same as 1 × 11: one group of 11.', [
        S('Show 1 × 1', G(1), '“1 group of 1. This is 1 × 1 = 1.”'), S('Show 11 × 1', G(*[1] * 11), '“11 groups of 1. Is that only 1 counter?” (No)'),
        S('Turn it around', A(1, 11, lb=1), '“1 row of 11 is **11**. So 11 × 1 = 11, and 11 × 0 = 0.”')], ('14 × 1 =', '14', '1'), use='counters')], short='11 × 1 and 11 × 0'),
    Q('15 × 0 = 0, so the answer is False', 'False', [
    W('Circled True', 'Mixed up + 0 and × 0', 'Thinks that 0 changes nothing. That is true for adding: **15 + 0 = 15**. But 15 groups of 0 is 0.', '15 empty plates: 0 in all.', [
        S('Show 15 + 0', OB((15, 'c', 'b')), '“15 counters. I add nothing. I still have **15**.”'), S('Show 15 × 0', G(*[0] * 15), '“15 plates with **0** on each plate. How many counters?” (0)'),
        S('Write both', E('15 + 0 = 15', '15 × 0 = **0**'), '“15 × 0 is 0, not 15. The answer is **False**.”')], ('True or False? 23 × 0 is 23.', 'False (it is 0)', 'True'), use='plates or paper circles')], short='15 × 0: True or False?')]

D['g3-divide-a-number-by-1-and-itself'] = [Q('20 ÷ 1 = 20 and 9 ÷ 9 = 1', '20 and 1', [
    W('0 for 9 ÷ 9', 'Took away 9', 'Took away: **9 − 9 = 0**. But 9 ÷ 9 is 9 things shared with 9 children.', '9 shared with 9: each gets 1.', [
        S('Take 9 counters', OB((9, 'c', 'y')), '“9 counters for 9 children. Does each child get 0?” (No)'), S('Share them', G(*[1] * 9), '“Each child gets **1**.”'),
        S('Count the 9s', NL(0, 9, 1, j=[(0, 9, '1 jump')]), '“How many 9s are in 9? One. **9 ÷ 9 = 1**, and 20 ÷ 1 = 20.”')], ('7 ÷ 7 =', '1', '0'), use='counters'),
    W('1 for 20 ÷ 1', 'Mixed up the 2 rules', 'Thinks that ÷ 1 gives 1. But **20 ÷ 20 = 1**. When we divide by 1, the number stays the same.', '1 child gets all 20.', [
        S('Take 20 counters', OB((20, 'c', 'y')), '“20 counters for **1** child.”'), S('Give them all to 1 child', G(20, w='1 child'), '“How many does this child get?” (All 20)'),
        S('Write both rules', E('20 ÷ 1 = **20**', '20 ÷ 20 = **1**'), '“By 1: the same number. By itself: 1. **20 ÷ 1 = 20**”')], ('15 ÷ 1 =', '15', '1'), use='20 counters')], short='20 ÷ 1 and 9 ÷ 9'),
    Q('1 ÷ 5 is not the same as 5 ÷ 1', 'No', [
    W('Circled Yes', 'Thinks order does not matter', 'We can swap the numbers in 5 × 1, but not in 5 ÷ 1. **5 ÷ 1 = 5**, and 1 ÷ 5 is less than 1.', 'Act it out: 5 cakes for 1, then 1 cake for 5.', [
        S('5 cakes, 1 child: 5 ÷ 1', G(5, w='1 child'), '“This child gets **5** whole cakes.”'), S('1 cake, 5 children: 1 ÷ 5', FC((1, 5)), '“Each child gets only **1 piece** of the cake.”'),
        S('Compare', TB(['', 'Each child gets'], ['5 ÷ 1', '5 cakes'], ['1 ÷ 5', '1 piece'], h=1), '“Not the same. **No**: the order matters when we divide.”')], ('Is 2 ÷ 6 the same as 6 ÷ 2?', 'No', 'Yes'), use='counters and a paper circle')], short='1 ÷ 5 and 5 ÷ 1')]

D['g3-one-step-multiplication-and-division-word-problems'] = [Q('3 × 8 = 24 pencils', '24', [
    W('11', 'Added 3 and 8', 'Added: **3 + 8 = 11**. But 3 is the number of boxes, and **each** box has 8 pencils.', '“Each box has 8” means groups of 8.', [
        S('Draw the 3 boxes', G(8, 8, 8, t='pencil', w='box'), '“**Each** box has 8 pencils. Can 3 boxes have only 11?” (No)'), S('Count in 8s', count(8, 3), '“1 box: 8. 2 boxes: 16. 3 boxes: **24**.”'),
        S('Write it with ×', A(3, 8, lb=1), '“3 groups of 8. **3 × 8 = 24** pencils.”')], ('4 bags. Each bag has 6 dates. How many dates?', '24', '10'), use='counters'),
    W('5', 'Subtracted', 'Took away: **8 − 3 = 5**. Nothing goes away in this story. There are 3 equal groups.', 'Equal groups: multiply.', [
        S('Read the story again', E('3 boxes', '((each)) box: 8'), '“Does a pencil go away?” (No) “I see 3 **equal** groups.”'), S('Draw the bar model', BM([(8, '8'), (8, '8'), (8, '8')], top='?'), '“3 parts of 8. I must find the **whole**.”'),
        S('Find the whole', count(8, 3), '“8, 16, 24. **3 × 8 = 24** pencils.”')], ('4 bags. Each bag has 6 dates. How many dates?', '24', '2'), use='counters'),
    W('16', 'Counted only 2 boxes', 'Added 8 two times: **8 + 8 = 16**. There are 3 boxes.', 'Touch each box: 8, 16, 24.', [
        S('Count the boxes', G(8, 8, 8, t='pencil', w=['1', '2', '3']), '“How many boxes?” (3) “I must count **3** eights.”'), S('Jump for 2 boxes', NL(0, 24, 8, j=[(0, 8, '1'), (8, 16, '2')]), '“2 boxes: 16. One box is still left.”'),
        S('Jump for box 3', count(8, 3), '“16 and 8 more is 24. **3 × 8 = 24** pencils.”')], ('4 bags. Each bag has 6 dates. How many dates?', '24', '18 (only 3 bags)'), use='counters')])]

RB = [(1, 20), (2, 10), (4, 5)]
D['g3-factor-pairs'] = [Q('5 × 7 = 35 and 32 ÷ 4 = 8', '7 and 32', [
    W('2', 'Divided 8 by 4', 'For ? ÷ 4 = 8, divided: **8 ÷ 4 = 2**. But 2 ÷ 4 is not 8. The missing number is the whole.', '? ÷ 4 = 8 means 4 groups of 8.', [
        S('Say it with groups', G(8, 8, 8, 8), '“The number makes **4 groups** with 8 in each.”'), S('Find the whole', A(4, 8, lb=1), '“4 rows of 8. **4 × 8 = 32**.”'),
        S('Check it', E('**32** ÷ 4 = 8'), '“32 in 4 groups is 8 in each. The missing number is **32**.”')], ('Find the missing number: ? ÷ 3 = 6.', '18', '2'), use='counters'),
    W('30', 'Subtracted', 'For 5 × ? = 35, took away: **35 − 5 = 30**. But 5 × 30 is much more than 35.', 'Count in 5s until you say 35.', [
        S('Say it with groups', E('5 × ((?)) = 35'), '“5 groups of what make 35?”'), S('Count in 5s', count(5, 7), '“5, 10, 15 ... 35. How many jumps?” (7)'),
        S('Check it', A(5, 7, lb=1), '“5 rows of 7 is 35. The missing number is **7**. For the other one it is **32**.”')], ('Find the missing number: 6 × ? = 48.', '8', '42'), use='counters')], short='Missing numbers'),
    Q('Factors of 20: 1, 2, 4, 5, 10, 20', '1, 2, 4, 5, 10, 20', [
    W('Left out 4 and 5', 'Stopped at 2 × 10', 'Found 1 × 20 and 2 × 10, then stopped. Did not try 3, 4 and 5.', 'Try 1, 2, 3, 4, 5 in order.', [
        S('Write the pairs we have', rainbow((1, 20), (2, 10), ('?', '?')), '“1 × 20 and 2 × 10. Do I have all of them?”'), S('Try 3, then 4', A(4, 5, lb=1), '“3 rows: no. 4 rows: yes. 20 is **4 rows of 5**.”'),
        S('Fill the rainbow', rainbow(*RB, x=(2,)), '“4 and 5 meet in the middle. The factors are **1, 2, 4, 5, 10, 20**.”')], ('Find all the factors of 12.', '1, 2, 3, 4, 6, 12', '1, 2, 6, 12'), use='20 counters'),
    W('Wrote 3', 'Used a number that is no factor', 'Thinks that 3 is a factor of 20. But **3 × 6 = 18** and **3 × 7 = 21**. 20 is not there.', 'A factor makes equal groups with none left over.', [
        S('Make groups of 3', G(3, 3, 3, 3, 3, 3, 2), '“6 groups of 3, and **2 left over**. So 3 is not a factor of 20.”'), S('Try 4', G(4, 4, 4, 4, 4), '“5 groups of 4, and none left over. **4 is a factor**.”'),
        S('Fill the rainbow', rainbow(*RB, x=(2,)), '“The factors of 20 are **1, 2, 4, 5, 10, 20**.”')], ('Is 4 a factor of 18?', 'No', 'Yes'), use='20 counters')], short='Factors of 20')]

D['g3-use-factor-pairs'] = [Q('8 × 3 = 24, 24 × 2 = 48, so 8 × 6 = 48', '48', [
    W('26', 'Added 2', 'Added: **24 + 2 = 26**. 6 is 3 × 2, so we need 24 **two times**.', '× 2 means double: 24 + 24.', [
        S('Make 8 rows of 3', A(8, 3, lb=1), '“**8 × 3 = 24**.”'), S('Make it 2 times', A(8, 6, s=3, by='c'), '“2 times: 24 blue and **24** yellow. Not 2 more.”'),
        S('Double 24', PW(48, 24, 24, hi='w'), '“24 × 2 = 48. **8 × 6 = 48**”')], ('Find 7 × 6. Split 6 into 3 × 2.', '42', '23'), use='counters'),
    W('24', 'Stopped after × 3', 'Found **8 × 3 = 24** and stopped. That is only half of 8 × 6.', '6 is 3 × 2. Do × 2 as well.', [
        S('Split the 6', E('6 = 3 **× 2**'), '“I did × 3. What is left to do?” (× 2)'), S('Look at both halves', A(8, 6, s=3, by='c'), '“The blue part is 8 × 3 = 24. The yellow part is missing.”'),
        S('Double 24', PW(48, 24, 24, hi='w'), '“24 × 2 = 48. **8 × 6 = 48**”')], ('Find 7 × 6. Split 6 into 3 × 2.', '42', '21'), use='counters')], short='8 × 6'),
    Q('3 × 7 = 21 and 24 ÷ 6 = 4', '7 and 24', [
    W('2', 'Subtracted 6 − 4', 'For ? ÷ 6 = 4, took away: **6 − 4 = 2**. The missing number is the whole: 6 groups of 4.', '? ÷ 6 = 4 means 6 × 4 = ?', [
        S('Say it with groups', G(4, 4, 4, 4, 4, 4), '“The number is shared in 6 groups. Each group has **4**.”'), S('Find the whole', A(6, 4, lb=1), '“6 rows of 4. **6 × 4 = 24**.”'),
        S('Check it', E('**24** ÷ 6 = 4', '3 × **7** = 21'), '“24 in 6 groups is 4 in each. The missing numbers are 7 and **24**.”')], ('Find the missing number: ? ÷ 5 = 3.', '15', '2'), use='24 counters')], short='Missing numbers')]

D['g3-correspondence-problems'] = [Q('4 breads and 5 fillings: 4 × 5 = 20', '20', [
    W('9', 'Added 4 and 5', 'Added: **4 + 5 = 9**. That counts the things to choose from, not the sandwiches.', 'Each bread goes with all 5 fillings.', [
        S('Take 1 bread', links(4, 5, 1, 'Breads', 'Fillings'), '“Bread 1 can go with each filling. How many sandwiches?” (5)'), S('Take 2 breads', links(4, 5, 2, 'Breads', 'Fillings'), '“Bread 2 makes 5 more. Now I have **10**.”'),
        S('Do all 4 breads', A(4, 5, lb=1), '“4 breads, 5 sandwiches each. **4 × 5 = 20**”')], ('3 shirts and 4 caps. How many outfits?', '12', '7'), show=0, use='paper cards'),
    W('4', 'Used each bread one time', 'Made 1 sandwich with each bread. But bread 1 can go with **every** filling.', '1 bread makes 5 different sandwiches.', [
        S('Use bread 1 again', links(4, 5, 1, 'Breads', 'Fillings'), '“Bread 1 with filling 1, with filling 2 ... How many?” (5)'), S('Make a table', TB(['Bread', 'Sandwiches'], ['1', '5'], ['2', '5'], ['3', '5'], ['4', '5'], h=1), '“**Each** bread makes 5 sandwiches.”'),
        S('Add the fives', count(5, 4), '“5, 10, 15, 20. **4 × 5 = 20** sandwiches.”')], ('3 shirts and 4 caps. How many outfits?', '12', '3'), show=0, use='paper cards')], short='How many sandwiches?'),
    Q('3 × 5 = 15 and 2 × 6 = 12: Aisha has more', 'Aisha', [
    W('Circled both', 'Added, so the same', 'Added: **3 + 5 = 8** and **2 + 6 = 8**. To count combinations we multiply.', 'Multiply bands by clips.', [
        S('Join band 1 to each clip', links(3, 5, 1, 'Bands', 'Clips'), '“Aisha: 1 band goes with **5** clips. She has 3 bands.”'), S('Join all the bands', links(3, 5, 3, 'Bands', 'Clips'), '“3 bands, 5 lines each. **3 × 5 = 15**.”'),
        S('Do the same for Khadija', LB(('Aisha', 15, 'b', '15'), ('Khadija', 12, 'y', '12')), '“2 × 6 = 12. 15 is more than 12. **Aisha** has more.”')], ('Ali: 3 shirts, 4 caps. Omar: 2 shirts, 5 caps. Who has more?', 'Ali', 'The same'), use='paper cards'),
    W('Circled Khadija', 'Looked only at the 6 clips', 'Saw that 6 clips is more than 5 clips. But the number of bands counts too.', 'Look at both numbers: bands and clips.', [
        S('Write both numbers', TB(['', 'Bands', 'Clips'], ['Aisha', '3', '5'], ['Khadija', '2', '6'], h=1), '“Khadija has more clips. Who has more bands?” (Aisha)'), S('Join bands and clips', links(2, 6, 2, 'Bands', 'Clips'), '“Khadija: 2 bands, 6 lines each. **2 × 6 = 12**.”'),
        S('Compare', LB(('Aisha', 15, 'b', '15'), ('Khadija', 12, 'y', '12')), '“15 is more than 12. **Aisha** has more.”')], ('Ali: 3 shirts, 4 caps. Omar: 2 shirts, 5 caps. Who has more?', 'Ali', 'Omar'), use='paper cards')], short='Who has more?')]

D['g3-efficient-multiplication'] = [Q('17 × 4 = 40 + 28 = 68', '68', [
    W('47', 'Added 7, not 7 × 4', 'Did 10 × 4 = 40, then added only 7: **40 + 7 = 47**. The 7 must be multiplied by 4 too.', 'Multiply both parts by 4.', [
        S('Break apart 17', PW(17, 10, 7), '“17 is **10 and 7**.”'), S('Make 4 rows of 17', A(4, 17, s=10, by='c'), '“17 × 4 = 4 × 17. Blue: 4 rows of 10. Yellow: 4 rows of **7**, not only 7.”'),
        S('Add the 2 parts', GM([10, 7], [4], [[40, 28]]), '“40 + 28 = 68. **17 × 4 = 68**”')], ('15 × 3 =', '45', '35'), use='counters'),
    W('21', 'Added 17 and 4', 'Added: **17 + 4 = 21**. 17 × 4 has the same answer as 4 × 17: 17 four times.', '17 four times: 17 + 17 + 17 + 17.', [
        S('Draw the bar model', BM([(17, '17')] * 4, top='17 × 4'), '“17 **four times**. Two of them make 34 already.”'), S('Break apart each 17', A(4, 17, s=10, by='c'), '“4 rows of 10 is 40. 4 rows of 7 is **28**.”'),
        S('Add the 2 parts', GM([10, 7], [4], [[40, 28]]), '“40 + 28 = 68. **17 × 4 = 68**”')], ('15 × 3 =', '45', '18'), use='counters')], short='17 × 4'),
    Q('26 × 10 = 260, so 26 × 5 = 130', '130', [
    W('260', 'Forgot to halve', 'Found **26 × 10 = 260** and stopped. That is 26 tens. We need 26 fives, half as much.', '5 is half of 10. Halve 260.', [
        S('Draw both halves', BM([(130, '26 × 5'), (130, '26 × 5')], top='260'), '“26 × 10 is **two** parts of 26 × 5. I need one part.”'), S('Take away half', B(260, x={'h': 1, 't': 3}), '“Half of 2 hundreds and 6 tens is **1 hundred and 3 tens**.”'),
        S('Write the answer', PW(260, 130, 130, hi=1), '“Half of 260 is 130. **26 × 5 = 130**”')], ('Find 18 × 5. Do 18 × 10, then halve.', '90', '180'), use=BLOCKS),
    W('13', 'Halved 26, forgot × 10', 'Took half of 26: **26 ÷ 2 = 13**. The first step, × 10, is missing.', 'First × 10, then halve.', [
        S('Do × 10 first', B((0, 26, 0)), '“26 × 10 is 26 tens. That is **260**.”'), S('Take away half', B(260, x={'h': 1, 't': 3}), '“Now halve 260: 1 hundred and 3 tens are left.”'),
        S('Write the answer', PW(260, 130, 130), '“Half of 260 is 130. **26 × 5 = 130**”')], ('Find 18 × 5. Do 18 × 10, then halve.', '90', '9'), use=BLOCKS)], short='26 × 5')]

T3 = lambda n: MM((B(n), str(n)), (B(n), str(n)), (B(n), str(n)))
D['g3-divide-a-2-digit-number-by-a-1-digit-number-1'] = [Q('63 ÷ 3 = 20 + 1 = 21', '21', [
    W('3', 'Lost the tens', 'Did **6 ÷ 3 = 2** and **3 ÷ 3 = 1**, then **2 + 1 = 3**. But the 6 is 6 **tens**, so the 2 is 2 tens.', '6 tens ÷ 3 = 2 tens. That is 20.', [
        S('Break apart 63', B(63), '“63 is 6 **tens** and 3 ones: 60 and 3.”'), S('Share the 6 tens', T3(20), '“60 ÷ 3: each group gets 2 tens. That is **20**, not 2.”'),
        S('Share the 3 ones', T3(21), '“3 ÷ 3 = 1. 20 + 1 = 21. **63 ÷ 3 = 21**”')], ('96 ÷ 3 =', '32', '5'), use=BLOCKS),
    W('20', 'Forgot the 3 ones', 'Shared only the tens: **60 ÷ 3 = 20**. The 3 ones are still on the table.', 'Share the ones too: 1 for each group.', [
        S('Share the 6 tens', T3(20), '“60 ÷ 3 = 20. Did I share all of 63?” (No)'), S('Look at what is left', B(3), '“**3 ones** are left. 3 ÷ 3 = 1.”'),
        S('Give 1 to each group', T3(21), '“20 + 1 = 21. **63 ÷ 3 = 21**”')], ('96 ÷ 3 =', '32', '30'), use=BLOCKS),
    W('60', 'Subtracted', 'Took away: **63 − 3 = 60**. The sign is ÷: share 63 in 3 equal groups.', 'Share 63 in 3 equal groups.', [
        S('Circle the sign', E('63 ((÷)) 3'), '“Share in **3 equal groups**.”'), S('Break apart 63', PW(63, 60, 3), '“60 and 3. 60 ÷ 3 = 20 and 3 ÷ 3 = 1.”'),
        S('Show the 3 groups', T3(21), '“Each group has 2 tens and 1 one. **63 ÷ 3 = 21**”')], ('96 ÷ 3 =', '32', '93'), use=BLOCKS)])]

# ================================================================ patterns, rules, properties, two steps
def col4(a, b, **o): return TB(['×', '4'], ['2', '8'], ['3', '12'], ['4', a], ['5', b], h=1, **o)
D['g3-patterns-on-the-multiplication-table'] = [Q('The 4 column: 8, 12, 16, 20', '16 and 20', [
    W('14 and 16', 'Added 2 each time', 'Added 2: **12 + 2 = 14** and **14 + 2 = 16**. The 4 column goes up by 4 each time.', '8 to 12 is 4 more. Add 4 each time.', [
        S('Look at the 4 column', col4('?', '?', hi=[(1, 1), (2, 1)]), '“8, then 12. How many more?” (4)'), S('Jump by 4', NL(8, 20, 4, j=[(8, 12, '+ 4'), (12, 16, '+ 4'), (16, 20, '+ 4')]), '“Each jump is **4**: 8, 12, 16, 20.”'),
        S('Write the numbers', col4('16', '20', hi=[(3, 1), (4, 1)]), '“12 + 4 = 16 and 16 + 4 = 20. **16 and 20**.”')], ('The 5 column: 10, 15, ?, ?', '20 and 25', '17 and 19'), use='a multiplication table'),
    W('8 and 9', 'Added the 2 numbers', 'Added: **4 + 4 = 8** and **5 + 4 = 9**. The table has a × in the corner.', 'Look at the × sign: 4 × 4 and 5 × 4.', [
        S('Find the sign', col4('?', '?', hi=[(0, 0)]), '“The corner says **×**. So I multiply.”'), S('Show both boxes', MM((A(4, 4), '4 × 4 = 16'), (A(5, 4), '5 × 4 = 20')), '“4 rows of 4. Then 5 rows of 4.”'),
        S('Write the numbers', col4('16', '20', hi=[(3, 1), (4, 1)]), '“8, 12, **16, 20**. The numbers go up by 4.”')], ('Which numbers go in 6 × 6 and 7 × 6?', '36 and 42', '12 and 13'), use='a multiplication table')], short='The 4 column'),
    Q('5 × 8 = 40 is even', 'even', [
    W('Circled odd', 'Looked only at the 5', 'Saw that 5 is odd. But 8 is even: it makes pairs. 5 groups of 8 are all pairs too.', 'One even number is enough: the answer is even.', [
        S('Put 8 in pairs', A(4, 2), '“8 makes 4 pairs. None is left over. 8 is **even**.”'), S('Make 5 groups of 8', G(8, 8, 8, 8, 8), '“Each group is all pairs. Is one counter left alone?” (No)'),
        S('Look at the 8s', HC(8, 40, by=8, c=5, hi=[40]), '“8, 16, 24, 32, 40. All even. 5 × 8 = 40 is **even**.”')], ('Is 7 × 4 even or odd?', 'even (28)', 'odd'), use='40 counters')], short='5 × 8: even or odd?')]

def io(i, o, **k): return TB(['In', *i], ['Out', *o], **k)
A1, A2 = ('1', '3', '5', '7'), ('1', '2', '3', '4')
D['g3-find-the-rule-in-an-input-output-table'] = [Q('In + 7 = Out, so 7 → 14', 'add 7, 14', [
    W('Add 2', 'Looked along the Out row', 'Saw 8, 10, 12 go up by 2. That is Out to Out. A rule goes from **In** to **Out**.', 'Read down: 1 → 8, 3 → 10.', [
        S('Look down, not across', io(A1, ('8', '10', '12', '?'), hi=[(None, 1)]), '“1 goes in. 8 comes out. **1 + ? = 8**.”'), S('Jump from In to Out', NL(0, 12, 1, t=[(1, '1'), (3, '3'), (8, '8'), (10, '10')], j=[(1, 8, '+ 7'), (3, 10, '')], m=[]), '“1 to 8 is 7 more. 3 to 10 is 7 more too.”'),
        S('Use the rule', io(A1, ('8', '10', '12', '14'), hi=[(None, 4)]), '“The rule is **add 7**. 7 + 7 = 14.”')], ('In: 2, 4, 6. Out: 7, 9, 11. What is the rule?', 'add 5', 'add 2')),
    W('19', 'Added 7 to the last Out', 'Found the rule, add 7, but used it on 12: **12 + 7 = 19**. The rule starts from the **In** number.', 'Start from the In number above the box: 7.', [
        S('Find the empty box', io(A1, ('8', '10', '12', '?'), hi=[(None, 4)]), '“Look up. Which number goes in?” (7)'), S('Start from the In number', L(14, (7, 14, '+ 7')), '“Start at **7**, not at 12. 7 + 7 = 14.”'),
        S('Write the output', io(A1, ('8', '10', '12', '14'), hi=[(None, 4)]), '“7 goes in. **14** comes out. The rule is add 7.”')], ('In: 1, 2, 4, 6. Out: 6, 7, 9, ? Find the missing number.', '11', '14'), show=0)], short='Table 1'),
    Q('In × 10 = Out, so 4 → 40', 'multiply by 10, 40', [
    W('Add 9', 'Checked only 1 → 10', '**1 + 9 = 10** works for the first pair only. **2 + 9 = 11**, but the table says 20.', 'Check the rule on every pair.', [
        S('Try “add 9” on pair 1', io(A2, ('10', '20', '30', '?'), hi=[(None, 1)]), '“1 + 9 = 10. It works. Is one pair enough?” (No)'), S('Try it on pair 2', io(A2, ('10', '20', '30', '?'), hi=[(None, 2)]), '“2 + 9 = 11. The table says **20**. Add 9 is wrong.”'),
        S('Find a rule for all pairs', MM((B(10), '10'), (B(20), '20'), (B(30), '30')), '“1 ten, 2 tens, 3 tens: **multiply by 10**. 4 × 10 = 40.”')], ('In: 1, 2, 3. Out: 5, 10, 15. What is the rule?', 'multiply by 5', 'add 4'), use=BLOCKS)], short='Table 2')]

D['g3-properties-of-multiplication-commutative-identity-and-distributive'] = [Q('7 × 4 = 20 + 8 = 28', '28', [
    W('20', 'Forgot the 2 rows', 'Found **5 × 4 = 20** and stopped. The 2 yellow rows of 4 are not counted.', 'Count the 2 yellow rows too.', [
        S('Count all the rows', A(7, 4, lb=1), '“There are **7** rows of 4.”'), S('Split the rows', A(7, 4, s=5), '“5 blue rows: 20. 2 yellow rows: **8**.”'),
        S('Add both parts', PW(28, 20, 8, hi='w'), '“20 + 8 = 28. **7 × 4 = 28**”')], ('Split 6 rows of 3: (5 × 3) + (1 × 3) =', '18', '15'), use='counters'),
    W('11', 'Added 7 and 4', 'Added: **7 + 4 = 11**. 7 × 4 is 7 rows of 4.', '7 rows of 4, not 7 and 4.', [
        S('Show 7 + 4', OB((7, 'c', 'b'), (4, 'c', 'y')), '“This is 7 + 4. It is 11.”'), S('Show 7 × 4', A(7, 4, lb=1), '“This is 7 × 4: **7 rows** with 4 in each row.”'),
        S('Split it and add', A(7, 4, s=5), '“20 blue and 8 yellow. 20 + 8 = 28. **7 × 4 = 28**”')], ('6 × 3 =', '18', '9'), use='counters')], short='7 × 4'),
    Q('4 × (7 + 5) = (4 × 7) + (4 × 5) = 48', '48', [
    W('33', 'Did not multiply the 5', 'Did 4 × 7 = 28, then added only 5: **28 + 5 = 33**. The 5 is multiplied by 4 too.', '4 rows of 7 and 4 rows of 5.', [
        S('Make 4 rows of 7 and 5', A(4, 12, s=7, by='c'), '“Each row has 7 blue and 5 yellow. All of it is **48**.”'), S('Look at the yellow part', A(4, 5, lb=1), '“The yellow part is **4 rows of 5**. That is 20, not 5.”'),
        S('Add both parts', PW(48, 28, 20, hi='w'), '“28 + 20 = 48. The same counters, so the same answer: **48**.”')], ('3 × (6 + 4) is 30. Find (3 × 6) + (3 × 4).', '30', '22'), use='counters')], short='(4 × 7) + (4 × 5)')]

D['g3-two-step-word-problems-with-the-four-operations'] = [Q('3 × 7 = 21, then 21 − 4 = 17 dates', '17', [
    W('21', 'Stopped after step 1', 'Found all the dates, **3 × 7 = 21**, and stopped. 4 dates are eaten.', 'Read again: “4 dates are eaten.” Take away 4.', [
        S('Do step 1', G(7, 7, 7), '“3 plates of 7 dates. **3 × 7 = 21** dates at the start.”'), S('Read on', A(3, 7, x=4), '“**4 dates are eaten.** I cross out 4.”'),
        S('Do step 2', L(17, (21, 17, '− 4')), '“21 − 4 = 17. **17** dates are left.”')], ('4 bags of 5 dates. 6 are eaten. How many left?', '14', '20'), use='counters'),
    W('25', 'Added the 4', 'Found 21, then added: **21 + 4 = 25**. Eaten means the dates are gone.', 'Eaten: take away.', [
        S('Do step 1', G(7, 7, 7), '“**3 × 7 = 21** dates at the start.”'), S('Act out “eaten”', E('4 are ((eaten))'), '“Are there more dates now, or fewer?” (Fewer)'),
        S('Take away 4', A(3, 7, x=4), '“21 − 4 = 17. **17** dates are left.”')], ('4 bags of 5 dates. 6 are eaten. How many left?', '14', '26'), show=2, use='counters')], short='How many dates?'),
    Q('2 × 7 = 14, then 30 − 14 = QR 16', 'QR 16', [
    W('QR 23', 'Paid for only 1 pen', 'Took away one 7: **30 − 7 = 23**. Huda buys **2** pens.', '2 pens: 2 × 7 = 14. Then take away 14.', [
        S('Show the money', MO('10r', '10r', '10r'), '“Huda has QR 30. How many pens does she buy?” (2)'), S('Draw both pens', BM([(7, '7'), (7, '7'), (16, '?', 'd')], top='30'), '“1 pen is QR 7. 2 pens are **QR 14**.”'),
        S('Take away 14', L(16, (30, 16, '− 14')), '“30 − 14 = 16. **QR 16** is left.”')], ('QR 40. Buy 3 pens at QR 8 each. How much is left?', 'QR 16', 'QR 32'), use='riyals'),
    W('QR 14', 'Stopped after step 1', 'Found the cost of the pens, **2 × 7 = 14**, and stopped. The question asks what is **left**.', 'Read the question again: how much is left?', [
        S('Do step 1', BM([(7, '7'), (7, '7')], top='14'), '“2 pens cost **QR 14**. Is this the money she keeps?” (No)'), S('Circle the question', E('how much is ((left))?'), '“She had QR 30. She paid QR 14.”'),
        S('Do step 2', BM([(14, '14'), (16, '16')], top='30'), '“30 − 14 = 16. **QR 16** is left.”')], ('QR 40. Buy 3 pens at QR 8 each. How much is left?', 'QR 16', 'QR 24'), show=2, use='riyals')], short='How much money?')]

# ================================================================ fractions
D['g3-understand-the-whole'] = [Q('5 equal parts: each part is 1/5', '1/5', [
    W('5', 'Wrote how many parts', 'Wrote the number of parts in the whole. The question asks for the size of **one** part.', '1 of 5 equal parts: 1/5.', [
        S('Show the whole', FR((0, 5)), '“1 whole, 5 equal parts.”'), S('Color 1 part', FR((1, 5)), '“I look at **1** part. 1 out of how many?” (5)'),
        S('Write the fraction', FR((1, 5, '1/5')), '“1 out of 5 equal parts is one fifth: **1/5**.”')], ('A whole has 8 equal parts. What fraction is each part?', '1/8', '8'), use='a paper strip'),
    W('1/4', 'Counted the cuts', 'Counted the 4 lines inside the bar, not the parts. 4 cuts make **5** parts, so each part is one fifth.', 'Count the parts, not the lines.', [
        S('Fold and look', FR((0, 5)), '“I see 4 lines inside. Are the lines the parts?” (No)'), S('Count the parts', A(1, 5, sq=1, num=1), '“1, 2, 3, 4, **5** parts.”'),
        S('Write the fraction', FR((1, 5, '1/5')), '“1 part out of 5: **1/5**.”')], ('A whole has 8 equal parts. What fraction is each part?', '1/8', '1/7'), use='a paper strip'),
    W('5/1', 'Turned it upside down', 'Used the right numbers, but in the wrong places. 5/1 is 5 wholes. One part must be less than 1 whole.', 'Bottom: how many equal parts in the whole.', [
        S('Count all the parts', A(1, 5, sq=1, num=1), '“5 equal parts in the whole. **5 goes at the bottom.**”'), S('Color 1 part', FC((1, 5)), '“I look at 1 part. **1 goes at the top.**”'),
        S('Write the fraction', FC((1, 5, '1/5')), '“Each part is one fifth: **1/5**.”')], ('A whole has 8 equal parts. What fraction is each part?', '1/8', '8/1'), use='a paper circle')])]

IMP = TB(['Fraction', 'Improper?'], ['3/5', 'no'], ['5/5', 'yes'], ['7/4', 'yes'], ['2/9', 'no'], h=1, hi=[(2, None), (3, None)], z=20)
D['g3-understand-improper-fractions'] = [Q('3 wholes = 12 fourths = 12/4', '12', [
    W('7', 'Added 4 and 3', 'Added: **4 + 3 = 7**. But **each** of the 3 wholes has 4 fourths.', '4 fourths, 3 times.', [
        S('Show 1 whole', FR((4, 4)), '“1 whole has **4 fourths**.”'), S('Show 3 wholes', FR((12, 4)), '“3 wholes. **Each** one has 4 fourths. Count them all.”'),
        S('Count in 4s', count(4, 3), '“4, 8, 12. 3 wholes is **12 fourths**: 12/4.”')], ('1 whole has 3 thirds. How many thirds are in 4 wholes?', '12', '7'), use='fraction strips')], short='Fourths in 3 wholes'),
    Q('5/5 and 7/4 are improper', '5/5 and 7/4', [
    W('Left out 5/5', 'Thinks the top must be greater', 'Circled only 7/4. A fraction equal to 1 whole is improper too: top and bottom are the **same**.', 'Improper: 1 whole or more.', [
        S('Show 5/5', FR((5, 5, '5/5')), '“5 out of 5 parts. The whole bar is full: **1 whole**.”'), S('Say the rule', TB(['Top number', 'Fraction'], ['smaller', 'less than 1'], ['the same', 'improper'], ['greater', 'improper'], h=1, hi=[(2, None)]), '“1 whole **or more** is improper.”'),
        S('Check all 4 fractions', IMP, '“**5/5 and 7/4** are improper.”')], ('Which are improper: 2/3, 4/4, 6/5?', '4/4 and 6/5', 'only 6/5'), use='fraction strips'),
    W('Circled 2/9', 'Looked for a big number', 'Saw the big 9. But 9 is the bottom: small parts. 2/9 is much less than 1 whole.', 'Compare the top with the bottom.', [
        S('Show 2/9', FR((2, 9, '2/9')), '“Only 2 of 9 parts. Is the bar full?” (No)'), S('Show 7/4', FR((7, 4, '7/4')), '“7 is more than 4. It fills **1 whole and more**.”'),
        S('Check all 4 fractions', IMP, '“Top the same or greater: **5/5 and 7/4**.”')], ('Which one is improper: 3/10 or 9/8?', '9/8', '3/10'), use='fraction strips')], short='Which are improper?')]

TW = NL(0, 1, 1 / 12, t=[(0, '0'), (1 / 3, '1/3'), (2 / 3, '2/3'), (1, '1')], j=[(i / 12, (i + 1) / 12, str(i + 1)) for i in range(4)])
D['g3-equivalent-fractions-on-a-number-line'] = [Q('1/3 = 4/12', '4/12', [
    W('1/12', 'Kept the top number', 'Kept the 1 and changed only the bottom. A twelfth is much smaller than a third.', 'Count the twelfths up to 1/3.', [
        S('Compare the 2 bars', FR((1, 3, '1/3'), (1, 12, '1/12', 'r')), '“Do they have the same length?” (No, 1/12 is shorter)'), S('Jump to 1/3', TW, '“Jump in twelfths from 0 to 1/3. How many jumps?” (4)'),
        S('Show both', FR((1, 3, '1/3'), (4, 12, '4/12', 'y')), '“The same length. **1/3 = 4/12**”')], ('Find the missing number: 1/2 = ?/8.', '4', '1'), use='fraction strips'),
    W('3/12', 'Copied the 3', 'Took the 3 from 1/3 and wrote 3 twelfths. The 3 tells how many parts are in the whole.', 'How many twelfths are in 1 third? 4.', [
        S('Compare the 2 bars', FR((1, 3, '1/3'), (3, 12, '3/12', 'r')), '“3 twelfths stops too early. It is **shorter** than 1/3.”'), S('Cut 12 in 3 equal parts', A(3, 4, s=1), '“12 twelfths in 3 equal rows. One row, 1 third, has **4** twelfths.”'),
        S('Read the number line', TW, '“4 jumps of 1/12 go to 1/3. **1/3 = 4/12**”')], ('Find the missing number: 1/2 = ?/8.', '4', '2'), use='fraction strips'),
    W('10/12', 'Added 9 to both', 'Added the same number: **3 + 9 = 12** and **1 + 9 = 10**. We multiply top and bottom, we do not add.', '3 × 4 = 12, so 1 × 4 = 4.', [
        S('Compare the 2 bars', FR((1, 3, '1/3'), (10, 12, '10/12', 'r')), '“10 twelfths is almost 1 whole. It is much **longer** than 1/3.”'), S('Cut each third in 4', FR((1, 3, '1/3'), (4, 12, '?/12', 'y')), '“Each third makes 4 twelfths. How many are colored?” (4)'),
        S('Write it with ×', E('3 × 4 = 12', '1 × 4 = **4**'), '“Top and bottom × 4. **1/3 = 4/12**”')], ('Find the missing number: 1/2 = ?/8.', '4', '7'), use='fraction strips')])]

D['g3-equivalent-fraction-families'] = [Q('2/3 = 6/9', '6/9', [
    W('2/9', 'Kept the top number', 'Changed the bottom to 9 but kept the 2 at the top. Each shaded third is now **3** small parts, so the top changes too.', 'Count all the shaded small parts: 6.', [
        S('Compare the 2 bars', FR((2, 3, '2/3'), (2, 9, '2/9', 'r')), '“Is the same amount shaded?” (No, 2/9 is less)'), S('Cut each third in 3', FR((2, 3, '2/3'), (6, 9, '?/9', 'y')), '“1 third makes 3 ninths. 2 thirds make how many?” (6)'),
        S('Write it with ×', E('3 × 3 = 9', '2 × 3 = **6**'), '“Top and bottom × 3. **2/3 = 6/9**”')], ('Split each third into 2 equal parts: 2/3 = ?/6.', '4', '2'), use='a paper strip')], short='2/3 = ?/9'),
    Q('4/6 = 2/3 = 8/12', '2/3 or 8/12', [
    W('5/7', 'Added 1 to both', 'Added 1: **4 + 1 = 5** and **6 + 1 = 7**. That makes a new amount, not an equal one. The shaded part must stay the same.', 'Multiply or divide top and bottom. Never add.', [
        S('Compare the 2 bars', FR((4, 6, '4/6'), (5, 7, '5/7', 'r')), '“Look at the ends. Is the same amount shaded?” (No)'), S('Put the parts in pairs', FR((4, 6, '4/6'), (2, 3, '2/3', 'y')), '“2 sixths make 1 third. 4 sixths make **2 thirds**.”'),
        S('Write it with ÷', E('4 ÷ 2 = **2**', '6 ÷ 2 = **3**'), '“Top and bottom ÷ 2. **4/6 = 2/3**. 8/12 is right too.”')], ('Write one fraction equal to 3/4.', '6/8 (or 9/12 ...)', '4/5'), use='fraction strips'),
    W('8/6', 'Doubled only the top', 'Did **4 × 2 = 8** but kept the 6. 8/6 is more than 1 whole, and 4/6 is less than 1 whole, so they are not equal.', 'Do the same to the top and the bottom.', [
        S('Compare the 2 bars', FR((4, 6, '4/6'), (8, 6, '8/6', 'r')), '“8/6 is more than 1 whole. Is 4/6 more than 1 whole?” (No)'), S('Cut each sixth in 2', FR((4, 6, '4/6'), (8, 12, '8/12', 'y')), '“4 shaded parts make 8. All 6 parts make **12**.”'),
        S('Write it with ×', E('4 × 2 = **8**', '6 × 2 = **12**'), '“Top and bottom × 2. **4/6 = 8/12**. 2/3 is right too.”')], ('Write one fraction equal to 3/4.', '6/8 (or 9/12 ...)', '6/4'), use='fraction strips')], short='A fraction equal to 4/6')]
