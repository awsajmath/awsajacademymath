"""Grade 4, first batch: numbers to 1,000,000, rounding, adding and subtracting, multiplying, dividing, equivalent fractions, mixed numbers."""
from kit import *

D = {}
INK, RED, BLUE, OR = '#1A1614', '#C62828', '#0D47A1', '#C76A00'
HD = ['HTh', 'TTh', 'Th', 'H', 'T', 'O']
CARDS, DISCS, LINE = 'digit cards', 'place value counters', 'a number line'


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"


def P(*rows, hi=None, n=0):
    """Place value chart. Each row is a word ('58036', a space is an empty box) or a list of cells; hi = the column to look at (from the left)."""
    n = n or max(map(len, rows)); r = [list(x.rjust(n) if isinstance(x, str) else x) for x in rows]
    return TB(HD[-n:], *[[c.strip() for c in x] for x in r], h=1, z=28 if n > 5 else 32, **({'hi': [(None, hi)]} if hi is not None else {}))


def DC(*g, per=5):
    """Place value counters: DC((7, 1000), (4, 1)) = 7 counters of 1,000, then 4 ones on a new row."""
    C_ = {1: '#F2C8A0', 10: '#F6E08A', 100: '#BFE0B8', 1000: '#BCD3F0', 10000: '#D8C3EC', 100000: '#EBC9BC'}; r = 29; s = ''; row = 0
    for n, v in g:
        for i in range(n):
            x, y = 4 + r + (i % per) * (2 * r + 6), 4 + r + (row + i // per) * (2 * r + 6); w = f(v)
            s += f"<circle cx='{x}' cy='{y}' r='{r}' fill='{C_[v]}' stroke='{INK}' stroke-width='2.4'/>" + tx(x, y + 6, w, {1: 24, 2: 22, 3: 21, 5: 18, 6: 16, 7: 14}[len(w)], INK)
        row += -(-n // per)
    return SV(8 + min(per, max(n for n, _ in g)) * (2 * r + 6) - 6, 8 + row * (2 * r + 6) - 6, s)


def EQ(a, b, c, d, t, u=None):
    """Two equal fractions with an arrow over the tops and an arrow under the bottoms: EQ(1, 4, 3, 12, '× 3')."""
    u = u or t; fr = lambda x, p, q: tx(x, 84, p, 38, RED if p == '?' else INK) + f"<path d='M{x - 28} 98H{x + 28}' stroke='{INK}' stroke-width='3.5'/>" + tx(x, 134, q, 38, RED if q == '?' else INK)
    ar = lambda y, k: f"<path d='M62 {y}Q130 {y - k * 38} 192 {y - k * 2}' fill='none' stroke='{OR}' stroke-width='3.5'/><path d='M200 {y + k * 3}l-16 {-k * 3}l10 {-k * 12}Z' fill='{OR}'/>"
    return SV(260, 214, "<g transform='translate(0 9)'>" + fr(50, a, b) + tx(130, 110, '=', 34, INK) + fr(210, c, d) + ar(46, 1) + tx(130, 20, t, 25) + ar(150, -1) + tx(130, 194, u, 25) + '</g>')


def RN(n, a, b, **o):
    """Rounding: a line from a to b with the halfway number and n in red."""
    m = (a + b) // 2; return NL(a, b, (b - a) / 10, t=[(a, f(a)), (m, f(m)), (b, f(b))], m=[(n, f(n), 'r')], **o)
def FAR(n, a, b): return NL(a, b, (b - a) / 10, t=[(a, f(a)), (b, f(b))], j=[(n, a, f(n - a)), (n, b, f(b - n))])
def RULE(place, up=1): return TB([place, 'Go'], ['0 1 2 3 4', 'back'], ['5 6 7 8 9', 'up'], h=1, hi=[(2 if up else 1, None)])
def TWO(a, b, **o): return TB(['thousands', 'the rest'], [a, b], h=1, z=36, **o)
def nxt(n, a, b, near, digit, place, check):
    """Round n (between a and b): find the two ends, look at the next digit, go to the near one."""
    return [S(f'Find the two {near}', RN(n, a, b), f'“{f(n)} is between **{f(a)}** and **{f(b)}**.”'),
            S(f'Look at the {place.lower()}', RULE(place, digit > 4), f'“The {place.lower()} digit is **{digit}**. Go {"up" if digit > 4 else "back"}.”'),
            S('Check on the line', FAR(n, a, b), f'“{f(min(n - a, b - n))} is the shorter jump. It rounds to **{f(check)}**.”')]


# ================================================================ numbers to 1,000,000
D['g4-numbers-to-10000'] = [Q('The 7 in 7,004 is worth 7,000', '7,000', [
    W('7', 'Wrote the digit', 'Wrote the digit 7, not what it is worth. The 7 is in the thousands place.', 'Say the place too: 7 thousands is 7,000.', [
        S('Read the heading', P('7004', hi=0), '“The 7 is under Th. Th means **thousands**.”'),
        S('Make 7 thousands', DC((7, 1000), per=4), '“1,000, 2,000, 3,000 ... **7,000**.” Touch each counter.'),
        S('Write the value', E('7 thousands', '= **7,000**'), '“The digit is 7. Its value is **7,000**.”')],
        ('What is the value of the 3 in 3,056?', '3,000', '3'), use=DISCS),
    W('700', 'Counted the places wrong', 'Put the 7 in the hundreds place. It is one more place to the left, in the thousands.', 'Name the places from the right.', [
        S('Start at the right', P('7004', hi=3), '“Point and say: ones, tens, hundreds, thousands.”'),
        S('Stop at the 7', P('7004', hi=0), '“The 7 is in the **thousands**, not in the hundreds.”'),
        S('Break the number apart', PW('7,004', '7,000', '4', hi=0), '“7,004 is 7,000 and 4. The 7 is worth **7,000**.”')],
        ('What is the value of the 3 in 3,056?', '3,000', '300'), use=CARDS),
    W('7,004', 'Wrote the whole number', 'Wrote the whole number. The question is only about the 7.', 'Break the number apart. Circle the part for the 7.', [
        S('Point to the 7 only', P('7004', hi=0), '“Cover the 0, 0 and 4. What place is the 7 in?” (thousands)'),
        S('Make the number', DC((7, 1000), (4, 1), per=4), '“7 thousands and 4 ones. Which counters are for the 7?”'),
        S('Break it apart', PW('7,004', '7,000', '4', hi=0), '“The 4 is another part. The 7 is worth **7,000**.”')],
        ('What is the value of the 3 in 3,056?', '3,000', '3,056'), use=DISCS)])]

D['g4-numbers-to-100000'] = [Q('58,036 = fifty-eight thousand, thirty-six', 'thirty-six; 50,000', [
    W('306 for 036', 'Read the 3 as hundreds', 'Wrote “fifty-eight thousand, three hundred six”. That is 58,306. The 3 is tens.', '0 hundreds: 036 is thirty-six.', [
        S('Read in 2 parts', TWO('58', '036'), '“Fifty-eight **thousand**. Now read the last 3 digits.”'),
        S('Look at the last 3 digits', V(['0', '3', '6'], hi=0), '“**0** hundreds, 3 tens, 6 ones. I do not say hundred.”'),
        S('Say it all', E('fifty-eight thousand,', '**thirty-six**'), '“3 tens and 6 ones is **thirty-six**.”')],
        ('42,058 = forty-two thousand, ...?', 'fifty-eight', 'five hundred eight'), use='a place value chart'),
    W('5,000', 'Put the 5 in the thousands', 'Put the 5 in the thousands. The 8 is there. The 5 is in the ten thousands.', 'The 5 is in the ten thousands.', [
        S('Find the place', P('58036', hi=0), '“From the right: ones, tens, hundreds, thousands, **ten thousands**.”'),
        S('Make 5 ten thousands', DC((5, 10000), per=3), '“10,000, 20,000, 30,000, 40,000, **50,000**.”'),
        S('Break 58 thousand apart', PW('58,000', '50,000', '8,000', hi=0), '“The 8 is worth 8,000. The 5 is worth **50,000**.”')],
        ('What is the value of the 4 in 42,058?', '40,000', '4,000'), use=DISCS)], short='58,036'),
    Q('70,300 = 70,000 + 300', '70,000 + 300', [
    W('7,000 + 300', 'Wrote 7,000 for the 7', 'Wrote 7,000 for the 7. But **7,000 + 300 = 7,300**, not 70,300.', 'The 7 is 7 ten thousands.', [
        S('Find the 7', P('70300', hi=0), '“The 7 is in the **ten thousands**. There are 0 thousands.”'),
        S('Make the number', DC((7, 10000), (3, 100), per=4), '“7 ten thousands is **70,000**. 3 hundreds is 300.”'),
        S('Fill in the parts', PW('70,300', '70,000', '300', hi=0), '“**70,300 = 70,000 + 300**”')],
        ('Complete: 40,600 is ? and 600.', '40,000', '4,000'), use=DISCS),
    W('70,000 + 30', 'Wrote 30 for the 3', 'Put the 3 in the tens: **70,000 + 30 = 70,030**. The 3 is in the hundreds.', 'The 3 is 3 hundreds: 300.', [
        S('Find the 3', P('70300', hi=2), '“From the right: ones, tens, **hundreds**. The 3 is hundreds.”'),
        S('Make 3 hundreds', B(300), '“3 hundreds is **300**, not 30.”'),
        S('Fill in the parts', PW('70,300', '70,000', '300', hi=1), '“**70,300 = 70,000 + 300**”')],
        ('Complete: 40,600 is 40,000 and ?', '600', '60'), use=BLOCKS)], short='70,300')]

D['g4-numbers-to-1000000'] = [Q('The 4 in 245,812 is worth 40,000', '40,000', [
    W('4,000', 'Counted the places wrong', 'Put the 4 in the thousands. The 5 is in the thousands. The 4 is in the ten thousands.', 'Name the places from the right.', [
        S('Find the 4', P('245812', hi=1), '“Ones, tens, hundreds, thousands, **ten thousands**.”'),
        S('Make 4 ten thousands', DC((4, 10000), per=4), '“10,000, 20,000, 30,000, **40,000**.”'),
        S('Check with its neighbor', PW('45,000', '40,000', '5,000', hi=0), '“The 5 is worth 5,000. The 4 is worth **40,000**.”')],
        ('What is the value of the 6 in 362,914?', '60,000', '6,000'), use=DISCS),
    W('4', 'Wrote the digit', 'Wrote the digit 4, not what it is worth.', 'Say the place too: 4 ten thousands.', [
        S('Read the heading', P('245812', hi=1), '“The 4 is under TTh. TTh means **ten thousands**.”'),
        S('Say the digit and the place', E('**4** ten thousands'), '“How many ten thousands? 4.”'),
        S('Count them', DC((4, 10000), per=4), '“10,000, 20,000, 30,000, 40,000. The value is **40,000**.”')],
        ('What is the value of the 6 in 362,914?', '60,000', '6'), use=DISCS)], short='The 4 in 245,812'),
    Q('three hundred thousand, forty-two = 300,042', '300,042', [
    W('342', 'Left out “thousand”', 'Heard three hundred and forty-two. Missed the word thousand.', 'Cover all after “thousand”. Write 300 first.', [
        S('Stop at “thousand”', TWO('300', '?'), '“Three hundred **thousand**. I write 300 under thousands.”'),
        S('Fill the last 3 places', TWO('300', '042', hi=[(1, 1)]), '“Forty-two has no hundreds. I write **0**, 4, 2.”'),
        S('Write the number', P('300042'), '“Three hundred thousand, forty-two is **300,042**.”')],
        ('Write two hundred thousand, sixteen as a number.', '200,016', '216'), use='a place value chart'),
    W('300,420', 'Put 42 in the wrong places', 'Put the 4 in the hundreds and the 2 in the tens. That is four hundred twenty.', '42 is 4 tens and 2 ones. Start at the ones.', [
        S('Make 42', B(42), '“42 is **4 tens** and **2 ones**. No hundreds.”'),
        S('Put it on the chart', V(['0', '4', '2'], hi=0), '“2 in the ones. 4 in the tens. **0** in the hundreds.”'),
        S('Write the number', P('300042'), '“300 thousands and 42. The number is **300,042**.”')],
        ('Write two hundred thousand, sixteen as a number.', '200,016', '200,160'), use=BLOCKS)], short='The number')]

D['g4-read-and-write-numbers-to-1000000'] = [Q('207,045 = 200,000 + 7,000 + 40 + 5', '200,000 + 7,000 + 40 + 5', [
    W('27 thousand', 'Missed the 0', 'Wrote twenty-seven thousand, forty-five. That is 27,045. The 0 is missing.', 'Read 207, then say thousand.', [
        S('Look at the 0', P('207045', hi=1), '“The 0 says: no ten thousands. It keeps the 2 in the **hundred thousands**.”'),
        S('Read in 2 parts', TWO('207', '045', hi=[(1, 0)]), '“How do I read 207? Two hundred seven. Then I say **thousand**.”'),
        S('Say it all', E('**two hundred seven**', '**thousand**, forty-five'), '“207,045 is two hundred seven thousand, forty-five.”')],
        ('308,021: how many thousands?', '308', '38'), use='a place value chart'),
    W('400 for the 4', 'Put the 4 in the hundreds', 'Wrote 400 for the 4. The hundreds digit is 0. The 4 is in the tens.', 'The 4 is 4 tens: 40.', [
        S('Find the 4', P('207045', hi=4), '“From the right: ones, **tens**. The 4 is in the tens.”'),
        S('Make 4 tens', B(40), '“10, 20, 30, 40. 4 tens is **40**.”'),
        S('Write the end again', E('200,000 + 7,000', '+ **40** + 5'), '“207,045 is 200,000 + 7,000 + **40** + 5.”')],
        ('What is the 2 in 308,021 worth?', '20', '200'), use=BLOCKS)], short='207,045'),
    Q('three hundred six thousand, fifteen = 306,015', '306,015', [
    W('306,15', 'Left out a 0', 'Wrote 15 after 306, without a 0 for the hundreds.', 'No hundreds: write 0.', [
        S('Write the thousands', TWO('306', '?'), '“Three hundred six **thousand**. I write 306.”'),
        S('Fill all 3 places', V(['0', '1', '5'], hi=0), '“Fifteen has no hundreds. I write **0** there.”'),
        S('Write the number', P('306015'), '“6 boxes, 6 digits. The number is **306,015**.”')],
        ('Write four hundred two thousand, twenty-one.', '402,021', '402,21'), use='a place value chart'),
    W('360,015', 'Put the 6 in the wrong place', 'Wrote 360 thousand. Three hundred **six** is 306.', 'Three hundred six is 306.', [
        S('Make three hundred six', B(306), '“3 hundreds, **0 tens**, 6 ones. I write 306.”'),
        S('Write it under thousands', TWO('306', '015', hi=[(1, 0)]), '“It is 306 **thousands**.”'),
        S('Write the number', P('306015', hi=1), '“0 ten thousands. The number is **306,015**.”')],
        ('Write four hundred two thousand, twenty-one.', '402,021', '420,021'), use=BLOCKS)], short='The number')]

D['g4-powers-of-10'] = [Q('2,000 = 200 tens', '200', [
    W('2', 'Counted the thousands', 'Counted the thousands. There are 2 thousands in 2,000, but the question asks for tens.', '1 thousand is 100 tens. 2 thousands is 200 tens.', [
        S('Make 2,000', DC((2, 1000)), '“2 thousands. The question asks: how many **tens**?”'),
        S('Count in tens', TB(['100', '10 tens'], ['1,000', '100 tens'], ['2,000', '200 tens'], hi=[(2, None)]), '“1 thousand is 100 tens. 2 thousands is **200** tens.”'),
        S('Check', E('200 × 10 = **2,000**'), '“200 tens make 2,000. The answer is **200** tens.”')],
        ('How many tens are in 3,000?', '300', '3'), use=DISCS),
    W('20', 'Counted the hundreds', 'Counted the hundreds. There are 20 hundreds in 2,000. Each hundred is 10 tens.', '1 hundred is 10 tens. 20 hundreds is 200 tens.', [
        S('Show 1 hundred in tens', B((0, 10, 0)), '“10 tens make 1 hundred.”'),
        S('Go from hundreds to tens', TB(['Hundreds', 'Tens'], ['1', '10'], ['10', '100'], ['20', '200'], h=1, hi=[(3, None)]), '“20 hundreds. 20 × 10 = **200** tens.”'),
        S('Check', E('200 × 10 = **2,000**'), '“200 tens make 2,000. The answer is **200** tens.”')],
        ('How many tens are in 3,000?', '300', '30'), use=BLOCKS)], short='Tens in 2,000'),
    Q('One-tenth the size of 830 is 83', '83', [
    W('8,300', 'Multiplied by 10', 'Made it 10 times as big: **830 × 10 = 8,300**. One-tenth is smaller.', 'One-tenth means ÷ 10. The number gets smaller.', [
        S('Cut 830 into 10 parts', BM([(1, '', 'b')] + [(1, '')] * 9, top='830'), '“One-tenth is 1 of 10 equal parts. It is **smaller** than 830.”'),
        S('Move 1 place right', P('830', ' 83'), '“÷ 10: 8 hundreds become 8 tens. 3 tens become 3 ones.”'),
        S('Check', E('10 × 83 = 830', '830 ÷ 10 = **83**'), '“10 parts of 83 make 830. One-tenth is **83**.”')],
        ('What is one-tenth the size of 640?', '64', '6,400'), show=1, use='a place value chart'),
    W('820', 'Took away 10', 'Took away 10: **830 − 10 = 820**. One-tenth means divide by 10.', 'One-tenth is 1 of 10 equal parts.', [
        S('Cut 830 into 10 parts', BM([(1, '?', 'b')] + [(1, '')] * 9, top='830'), '“One-tenth is **1 of 10 equal parts**. It is not 10 less.”'),
        S('Divide each part', TB(['800 ÷ 10', '80'], ['30 ÷ 10', '3']), '“One-tenth of 800 is 80. One-tenth of 30 is 3.”'),
        S('Put the parts together', PW('83', '80', '3', hi='w'), '“80 and 3 is 83. One-tenth of 830 is **83**.”')],
        ('What is one-tenth the size of 640?', '64', '630'), show=0, use='a paper strip')], short='One-tenth of 830')]

D['g4-10-100-1000-10000-100000-more-or-less'] = [Q('20,417: 1,000 less is 19,417 and 10 less is 20,407', '19,417; 20,407', [
    W('10,417', '1,000 less: took 10,000', 'Changed the ten thousands digit: **20,417 − 10,000 = 10,417**.', 'Exchange 1 ten thousand first.', [
        S('Find the thousands', P('20417', hi=1), '“I need to take 1 thousand. There are **0** thousands.”'),
        S('Exchange 1 ten thousand', P(['1', '10', '4', '1', '7'], hi=1), '“1 ten thousand is 10 thousands. Now I take away 1 thousand.”'),
        S('Read the new number', L(19417, (20417, 19417, '− 1,000')), '“10 − 1 = 9 thousands. The answer is **19,417**.”')],
        ('What is 1,000 less than 30,652?', '29,652', '20,652'), use=DISCS),
    W('21,417', '1,000 less: added 1,000', 'Found 1,000 more: **20,417 + 1,000 = 21,417**.', 'Less: go back on the line.', [
        S('Circle the word', E('1,000 ((less))'), '“Less means the number gets **smaller**.”'),
        S('Jump back', L(19417, (20417, 19417, '− 1,000')), '“Less goes back. I start at 20,417 and jump to the left.”'),
        S('Check the thousands', P('20417', '19417', hi=1), '“20 thousands, 1 less is 19 thousands. The answer is **19,417**.”')],
        ('What is 1,000 less than 30,652?', '29,652', '31,652'), use=LINE),
    W('20,317', '10 less: took 100', 'Changed the hundreds digit: **20,417 − 100 = 20,317**.', '10 is 1 ten. Change the tens.', [
        S('Say what 10 is', B(10), '“10 is **1 ten**. Which place changes?” (the tens)'),
        S('Find the tens', P('20417', hi=3), '“There is **1** ten. 1 − 1 = 0.”'),
        S('Write the new number', P('20417', '20407', hi=3), '“Only the tens change. The answer is **20,407**.”')],
        ('What is 10 less than 30,652?', '30,642', '30,552'), use=BLOCKS)], short='Less than 20,417'),
    Q('7,875 · 8,875 · 9,875 · 10,875', '10,875', [
    W('12,875', 'Wrote the next number', 'Wrote the number after 11,875. But 11,875 is the mistake.', 'Find the jump that is not 1,000.', [
        S('Check each jump', TB(['From', 'To', 'Jump'], ['7,875', '8,875', '1,000'], ['8,875', '9,875', '1,000'], ['9,875', '11,875', '2,000'], h=1, hi=[(3, None)], z=21), '“Which jump is too big? 9,875 to 11,875.”'),
        S('Make the right jump', L(10875, (9875, 10875, '+ 1,000')), '“From 9,875 I go up 1,000. I land on **10,875**.”'),
        S('Change the wrong number', E('9,875 + 1,000', '= **10,875**'), '“11,875 is wrong. It should be **10,875**.”')],
        ('Up by 1,000: 4,250 · 5,250 · 7,250. Fix it.', '6,250', '8,250'), use=LINE)], short='Find the mistake')]

D['g4-partition-numbers-to-1000000'] = [Q('438,390 = 400,000 + 30,000 + 8,000 + 300 + 90', '400,000 + 30,000 + ...', [
    W('40,000', 'Counted the places wrong', 'Wrote 40,000 for the 4. The 4 is in the hundred thousands.', 'The 4 is 4 hundred thousands.', [
        S('Find the 4', P('438390', hi=0), '“The 4 is the sixth digit from the right: **hundred thousands**.”'),
        S('Make 4 hundred thousands', DC((4, 100000), per=4), '“100,000, 200,000, 300,000, **400,000**.”'),
        S('Break 438 thousand apart', E('**400,000** + 30,000', '+ 8,000 + 300 + 90'), '“The 4 is worth **400,000**. The 3 next to it is worth 30,000.”')],
        ('Break apart 526,170. What is the 5 worth?', '500,000', '50,000'), use=DISCS),
    W('300 two times', 'Gave both 3s the same value', 'Wrote 300 for both 3s. The first 3 is in the ten thousands: 30,000.', 'The place gives the value.', [
        S('Find both 3s', TB(HD, list('438390'), h=1, z=28, hi=[(None, 1), (None, 3)]), '“There are 2 threes. Are they in the same place?” (No)'),
        S('Say each value', TB(['3 in TTh', '30,000'], ['3 in H', '300']), '“3 ten thousands is **30,000**. 3 hundreds is **300**.”'),
        S('Write all the parts', E('400,000 + **30,000**', '+ 8,000 + **300** + 90'), '“The first 3 is 30,000. The second 3 is 300.”')],
        ('Break apart 242,600. What is the first 2 worth?', '200,000', '2,000'), use=CARDS)], short='Break apart 438,390'),
    Q('70,000 + 500 + 9 = 70,509', '70,509', [
    W('7,509', 'Left out a 0', 'Wrote 7, 5, 0, 9. The thousands place is empty, so it needs a 0.', 'No thousands: write 0.', [
        S('Put 70,000 on the chart', P('7    ', hi=0), '“70,000 is **7 ten thousands**. The 7 goes under TTh.”'),
        S('Put 500 and 9', P('7 5 9', n=5), '“5 hundreds. 9 ones. Which places are empty?” (thousands, tens)'),
        S('Fill the empty places', P('70509', hi=1), '“0 thousands, 0 tens. The number is **70,509**.”')],
        ('60,000 + 400 + 3 =', '60,403', '6,403'), use=CARDS),
    W('70,059', 'Put the 5 in the tens', 'Wrote 5 next to 9, so the 5 is 5 tens: **70,000 + 50 + 9 = 70,059**.', '500 is 5 hundreds, not 5 tens.', [
        S('Make 509', B(509), '“500 is **5 hundreds**. 9 is 9 ones. No tens.”'),
        S('Put it on the chart', V(['5', '0', '9'], hi=1), '“There are no tens. I write **0** in the tens.”'),
        S('Write the whole number', P('70509', hi=2), '“The 5 is in the hundreds. The number is **70,509**.”')],
        ('60,000 + 400 + 3 =', '60,403', '60,043'), use=BLOCKS)], short='Standard form')]

N8 = lambda **o: NL(0, 80000, 20000, **o)
E8 = [(0, '0'), (80000, '80,000')]
SK = [(i * 20000, i * 20000 + 20000, '20,000') for i in range(4)]
D['g4-number-line-to-1000000'] = [Q('0 to 80,000 in 4 intervals: each is 20,000', '20,000', [
    W('16,000', 'Counted the marks', 'Divided by the 5 marks: **80,000 ÷ 5 = 16,000**. There are 5 marks but only 4 spaces.', 'Count the spaces, not the marks.', [
        S('Look at the line', N8(t=E8), '“An interval is the **space** between 2 marks.”'),
        S('Count the spaces', N8(t=E8, j=[(i * 20000, i * 20000 + 20000, str(i + 1)) for i in range(4)]), '“Jump from mark to mark: 1, 2, 3, **4** spaces.”'),
        S('Divide by the spaces', BM([(1, '20,000', 'b'), (1, '20,000')] * 2, top='80,000'), '“80,000 ÷ 4 = 20,000. Each interval is **20,000**.”')],
        ('A line has 4 marks in all: the first is 0, the last 60,000. Each interval?', '20,000', '15,000'), use=LINE),
    W('10,000', 'Guessed 10,000', 'Used 10,000 because many lines go up in 10,000s. 4 jumps of 10,000 end at 40,000.', 'Count on and check that the last mark is 80,000.', [
        S('Test 10,000', TB(['Mark', '10,000s'], ['1', '10,000'], ['2', '20,000'], ['3', '30,000'], ['4', '40,000'], h=1, hi=[(4, None)]), '“The last mark is 40,000. But the line says 80,000. Not right.”'),
        S('Share 80,000 into 4', BM([(1, '?', 'b'), (1, '?')] * 2, top='80,000'), '“There are 4 equal spaces. 8 ÷ 4 = 2, so 80,000 ÷ 4 = **20,000**.”'),
        S('Count on to check', N8(), '“20,000, 40,000, 60,000, 80,000. Each interval is **20,000**.”')],
        ('A line from 0 to 60,000 has 3 equal spaces. Each interval?', '20,000', '10,000'), use=LINE),
    W('40,000', 'Wrote the middle number', 'Found the number in the middle of the line. An interval is only 1 space.', '1 interval is from 0 to the first mark.', [
        S('Show the middle', N8(t=E8, m=[(40000, 'middle', 'b')]), '“The middle is 40,000. It is **2** spaces from 0.”'),
        S('Show 1 space', N8(t=E8, j=[(0, 20000, '1 space')]), '“The question asks about **1** space. Half of 40,000 is 20,000.”'),
        S('Count on to check', N8(), '“20,000, 40,000, 60,000, 80,000. Each interval is **20,000**.”')],
        ('A line from 0 to 40,000 has 4 equal spaces. Each interval?', '10,000', '20,000'), use=LINE)])]

D['g4-compare-and-order-numbers-to-100000'] = [Q('418,532 > 418,352', '>', [
    W('<', 'Compared the tens', 'Looked at the tens, 3 and 5, and wrote <. The hundreds come first.', 'Start at the left.', [
        S('Line them up', P('418532', '418352'), '“4 and 4: same. 1 and 1: same. 8 and 8: same.”'),
        S('Stop at the first difference', P('418532', '418352', hi=3), '“**5** hundreds and **3** hundreds. 5 is more. Stop here.”'),
        S('Write the sign', E('418,532 ((>)) 418,352'), '“The open side is next to the greater number.”')],
        ('627,841 and 627,481: write < or >.', '>', '<'), use='a place value chart'),
    W('=', 'Saw the same digits', 'Saw the same 6 digits. But the 5 and the 3 are in different places.', 'Compare the hundreds: 5 and 3.', [
        S('Line them up', P('418532', '418352', hi=3), '“The hundreds are not the same: 5 and 3.”'),
        S('Make the last 3 digits', MM((B(532), '532'), (B(352), '352'), v=1), '“Which is more, 532 or 352?” (**532**) Look at the hundreds only.'),
        S('Write the sign', E('418,532 ((>)) 418,352'), '“They are not equal. 418,532 is **greater**.”')],
        ('627,841 and 627,481: write <, > or =.', '>', '='), use=BLOCKS)], short='418,532 and 418,352'),
    Q('Smallest to greatest: 908, 972, 9,000, 90,000', '908, 972, 9,000, 90,000', [
    W('9,000 first', 'Did not count the digits', 'Wrote 9,000, 90,000, 908, 972. Did not see that 908 has fewer digits.', 'Fewer digits: smaller number.', [
        S('Put them on a chart', P('9000', '908', '90000', '972'), '“Which numbers have only 3 digits?” (908 and 972)'),
        S('Sort by digits', TB(['3 digits', '908, 972'], ['4 digits', '9,000'], ['5 digits', '90,000']), '“3 digits is less than 1,000. These come **first**.”'),
        S('Compare 908 and 972', V(['9', '0', '8'], ['9', '7', '2'], hi=1), '“0 tens is less than 7 tens. So: **908, 972, 9,000, 90,000**.”')],
        ('Which is smaller: 7,000 or 704?', '704', '7,000'), use='number cards'),
    W('90,000 first', 'Went from greatest to smallest', 'Wrote 90,000, 9,000, 972, 908. It goes the wrong way.', 'Smallest goes first.', [
        S('Circle the first word', E('((smallest)) to greatest'), '“Which word is first? **Smallest**.”'),
        S('Look for the smallest', P('9000', '908', '90000', '972'), '“908 and 972 have 3 digits. 908 is smaller. It goes first.”'),
        S('Go up', TB(['1st', '908'], ['2nd', '972'], ['3rd', '9,000'], ['4th', '90,000'], z=22), '“Each number is greater than the one before it.”')],
        ('Write 7,000 and 704, smallest first.', '704, 7,000', '7,000, 704'), show=2, use='number cards')], short='Order 4 numbers')]

D['g4-compare-and-order-numbers-to-1000000'] = [Q('538,204 < 538,402 and 87,650 > 87,560', '<; >', [
    W('>', '538,204: compared the ones', '538,204 and 538,402: looked at the ones, 4 and 2. The hundreds come first.', 'Start at the left.', [
        S('Start at the left', P('538204', '538402'), '“5 and 5, 3 and 3, 8 and 8. All the same so far.”'),
        S('Stop at the first difference', P('538204', '538402', hi=3), '“**2** hundreds and **4** hundreds. 2 is less. Stop here.”'),
        S('Write the sign', E('538,204 ((<)) 538,402'), '“The open side is next to the greater number.”')],
        ('416,305 and 416,503: write < or >.', '<', '>'), use='a place value chart'),
    W('<', '87,650: compared the tens', '87,650 and 87,560: looked at the tens, 5 and 6. The hundreds come first.', 'Hundreds before tens.', [
        S('Start at the left', P('87650', '87560'), '“8 and 8, 7 and 7. The same so far.”'),
        S('Stop at the hundreds', P('87650', '87560', hi=2), '“**6** hundreds and **5** hundreds. 6 is more. Do not look at the tens.”'),
        S('Check on a line', NL(87500, 87700, 50, t=[(87500, '87,500'), (87700, '87,700')], m=[(87560, '87,560', 'b'), (87650, '87,650', 'r')]), '“87,650 is farther to the right. **87,650 > 87,560**”')],
        ('94,730 and 94,370: write < or >.', '>', '<'), use='a place value chart')], short='Write <, > or ='),
    Q('Smallest first: 5,550, 50,500, 55,000', '5,550, 50,500, 55,000', [
    W('50,500 first', 'Did not count the digits', 'Wrote 50,500, 55,000, 5,550. But 5,550 has only 4 digits.', 'Fewer digits: smaller number.', [
        S('Line up the ones', P('50500', '5550', '55000'), '“Which number has no ten thousands?” (**5,550**)'),
        S('The 4-digit number is first', P('50500', '5550', '55000', hi=0), '“5,550 is less than 10,000. It comes **first**.”'),
        S('Order the other two', NL(50000, 56000, 1000, t=[(50000, '50,000'), (56000, '56,000')], m=[(50500, '50,500', 'b'), (55000, '55,000', 'r')]), '“Then 50,500, then 55,000: **5,550, 50,500, 55,000**.”')],
        ('Which is smaller: 40,300 or 4,430?', '4,430', '40,300'), show=0, use='a place value chart'),
    W('55,000 second', 'Did not look at the thousands', 'Wrote 5,550, 55,000, 50,500. Looked at the hundreds, not the thousands.', 'Look at the thousands next.', [
        S('Compare the ten thousands', P('55000', '50500', hi=0), '“5 and 5: the same. Go **1 place right**.”'),
        S('Compare the thousands', P('55000', '50500', hi=1), '“5 thousands and **0** thousands. 0 is less.”'),
        S('Write the order', TB(['1st', '5,550'], ['2nd', '50,500'], ['3rd', '55,000']), '“50,500 is less than 55,000. It comes second.”')],
        ('Which is smaller: 44,000 or 40,300?', '40,300', '44,000'), use='a place value chart')], short='Order 3 numbers')]

# ================================================================ rounding
D['g4-round-to-the-nearest-10-100-or-1000'] = [Q('Round 4,368 to the nearest 10, 100 and 1,000', '4,370; 4,400; 4,000', [
    W('4,370 each time', 'Changed the same digit', 'Rounded to the nearest 10 each time. The nearest 100 and the nearest 1,000 look at other digits.', '10, 100 and 1,000 have different ends on the line.', [
        S('Nearest 10', RN(4368, 4360, 4370), '“Between 4,360 and 4,370. It rounds to **4,370**.”'),
        S('Nearest 100', RN(4368, 4300, 4400), '“Now the ends are 4,300 and 4,400. It rounds to **4,400**.”'),
        S('Nearest 1,000', RN(4368, 4000, 5000), '“Now the ends are 4,000 and 5,000. It rounds to **4,000**.”')],
        ('Round 5,274 to the nearest 1,000.', '5,000', '5,270'), use=LINE),
    W('4,300', 'Went back to the nearest 100', 'Kept the 3 hundreds and wrote 0s: 4,300. But 68 is more than half of 100.', 'Look at the tens: 6 tens, so go up.', nxt(4368, 4300, 4400, 'hundreds', 6, 'Tens', 4400),
        ('Round 5,274 to the nearest 100.', '5,300', '5,200'), use=LINE),
    W('5,000', 'Always went up', 'Went up to 5,000 for the nearest 1,000. But 4,368 is before the halfway number, 4,500.', 'Look at the hundreds: 3 hundreds, so go back.', nxt(4368, 4000, 5000, 'thousands', 3, 'Hundreds', 4000),
        ('Round 5,274 to the nearest 1,000.', '5,000', '6,000'), use=LINE)])]

D['g4-round-within-100000'] = [Q('46,830 to the nearest 10,000 = 50,000', '50,000', [
    W('47,000', 'Rounded to the nearest 1,000', 'Rounded to the nearest 1,000. 47,000 is not a ten thousand.', 'The answer must be 40,000 or 50,000.', [
        S('Count in ten thousands', NL(0, 50000, 10000, t=[(10000, '10,000'), (30000, '30,000'), (50000, '50,000')]), '“10,000, 20,000, 30,000 ... Is 47,000 one of these?” (No)'),
        S('Find the two ends', RN(46830, 40000, 50000), '“46,830 is between **40,000** and **50,000**. Pick one.”'),
        S('Look at the thousands', RULE('Thousands'), '“6 thousands: go up. 46,830 rounds to **50,000**.”')],
        ('Round 37,460 to the nearest 10,000.', '40,000', '37,000'), use=LINE),
    W('40,000', 'Kept the 4', 'Kept the 4 and wrote 0s for the rest. But 46,830 is past the halfway number, 45,000.', 'Look at the thousands: 6, so go up.', nxt(46830, 40000, 50000, 'ten thousands', 6, 'Thousands', 50000),
        ('Round 37,460 to the nearest 10,000.', '40,000', '30,000'), use=LINE),
    W('45,000', 'Wrote the halfway number', 'Picked 45,000 because it is close. But it is the halfway number, not a ten thousand.', 'Halfway only helps you choose. Pick an end.', [
        S('Show the halfway number', NL(40000, 50000, 1000, t=[(40000, '40,000'), (45000, '45,000'), (50000, '50,000')]), '“45,000 is in the middle. It is not an end.”'),
        S('Before or after halfway?', RN(46830, 40000, 50000), '“46,830 is **after** halfway. Which end is closer?” (50,000)'),
        S('Check the jumps', FAR(46830, 40000, 50000), '“3,170 is the shorter jump. It rounds to **50,000**.”')],
        ('Round 37,460 to the nearest 10,000.', '40,000', '35,000'), use=LINE)])]

D['g4-round-within-1000000'] = [Q('362,815 to the nearest 100,000 = 400,000', '400,000', [
    W('300,000', 'Looked at the 3', 'Kept the 3 and wrote 0s. The next digit, 6, tells us to go up.', 'Look at the digit after the 3: 6, so go up.', nxt(362815, 300000, 400000, 'hundred thousands', 6, 'Ten thousands', 400000),
        ('Round 271,450 to the nearest 100,000.', '300,000', '200,000'), use=LINE)], short='Nearest 100,000'),
    Q('362,815 to the nearest 10,000 = 360,000', '360,000', [
    W('370,000', 'Always went up', 'Went up. But 2 thousands is less than halfway, so 362,815 is closer to 360,000.', 'Look at the thousands: 2, so go back.', nxt(362815, 360000, 370000, 'ten thousands', 2, 'Thousands', 360000),
        ('Round 271,450 to the nearest 10,000.', '270,000', '280,000'), use=LINE)], short='Nearest 10,000'),
    Q('765,210 to the nearest 1,000 = 765,000', '765,000', [
    W('770,000', 'Rounded to the nearest 10,000', 'Rounded to the nearest 10,000. The question asks for the nearest 1,000.', 'Nearest 1,000: keep 765 or go to 766.', [
        S('Read the thousands', TWO('765', '210', hi=[(1, 0)]), '“765 **thousands**. The answer is 765,000 or 766,000.”'),
        S('Put it on the line', RN(765210, 765000, 766000), '“765,210 is **before** halfway.”'),
        S('Look at the hundreds', RULE('Hundreds', 0), '“2 hundreds: go back. It rounds to **765,000**.”')],
        ('Round 384,160 to the nearest 1,000.', '384,000', '380,000'), use=LINE)], short='Nearest 1,000')]

D['g4-place-value-10-times-and-one-tenth-of-a-digit-s-value'] = [Q('900 is 10 times 90', '10', [
    W('100', 'Compared 900 with 9', '900 is 100 times 9. But the question asks about 90.', '90 to 900 is only 1 place: × 10.', [
        S('Line up 90 and 900', P(' 90', '900'), '“How many places does the 9 move?” (**1** place)'),
        S('Count 90s', TB(['1 × 90', '90'], ['2 × 90', '180'], ['10 × 90', '900'], hi=[(2, None)]), '“How many 90s make 900? **10**.”'),
        S('Say it', E('**10 ×** 90 = 900'), '“900 is **10** times 90.”')],
        ('700 is ? times 70.', '10', '100'), use='a place value chart'),
    W('9', 'Wrote the digit', 'Wrote the digit that is the same, 9. The question asks how many 90s are in 900.', 'Each place to the left is 10 times as big.', [
        S('Make 1 ten and 1 hundred', B((1, 1, 0)), '“10 tens make 1 hundred. A hundred is **10 times** a ten.”'),
        S('Move the 9', P(' 90', '900'), '“9 tens become 9 hundreds. The 9 moves 1 place: × **10**.”'),
        S('Check', E('**10 ×** 90 = 900'), '“9 times 90 is 810. 10 times 90 is 900. The answer is **10**.”')],
        ('700 is ? times 70.', '10', '7'), use=BLOCKS)], short='900 and 90'),
    Q('500 ÷ 10 = 50', '50', [
    W('5', 'Moved the 5 two places', 'Moved the 5 two places: **500 ÷ 100 = 5**. ÷ 10 moves it only 1 place.', '÷ 10: 1 place to the right.', [
        S('Cut 500 into 10 parts', BM([(1, '?', 'b')] + [(1, '')] * 9, top='500'), '“500 ÷ 10: 10 equal parts. How big is 1 part?”'),
        S('Move 1 place', P('500', ' 50'), '“5 hundreds become 5 **tens**. That is 1 place to the right.”'),
        S('Check', E('10 × 5 = 50', '10 × **50** = 500'), '“10 fives make only 50. 10 fifties make 500. The answer is **50**.”')],
        ('800 ÷ 10 =', '80', '8'), use='a place value chart')], short='500 ÷ 10')]


# ================================================================ adding, subtracting, multiplying
D['g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30'] = [Q('70 × 60 = 42 hundreds = 4,200', '4,200', [
    W('420', 'Wrote tens, not hundreds', 'Said 42 tens: **42 × 10 = 420**. Tens times tens makes hundreds: 42 hundreds.', '10 × 10 = 100, so tens × tens = hundreds.', [
        S('Show 10 rows of 10', DG((100, '100')), '“1 ten × 1 ten is not 1 ten. It is **1 hundred**.”'),
        S('Go up 2 steps', TB(['7 × 6', '42'], ['70 × 6', '420'], ['70 × 60', '4,200'], hi=[(2, None)]), '“7 × 6 = 42. Each new 0 makes it 10 times as big. We do it **2** times.”'),
        S('Say it in hundreds', E('42 **hundreds**', '= **4,200**'), '“7 tens × 6 tens = 42 hundreds. **70 × 60 = 4,200**”')],
        ('80 × 30 =', '2,400', '240'), use='a hundred square'),
    W('42', 'Used only the fact', 'Wrote the basic fact: **7 × 6 = 42**. The 7 is 7 tens and the 6 is 6 tens.', 'Say the tens: 7 tens × 6 tens.', [
        S('Is 42 big enough?', BM([(1, '60'), (1, '60', 'b')], top='120'), '“Only two 60s make 120. Can seventy 60s make 42?” (No)'),
        S('Say the tens', TB(['70', '7 tens'], ['60', '6 tens'], ['70 × 60', '42 hundreds'], hi=[(2, None)]), '“7 tens × 6 tens = 42 **hundreds**.”'),
        S('Write it as a number', P('4200'), '“42 hundreds is **4,200**. So 70 × 60 = 4,200.”')],
        ('80 × 30 =', '2,400', '24'), use='a place value chart'),
    W('130', 'Added', 'Added: **70 + 60 = 130**. The sign is ×.', 'Circle the sign. 70 × 60 is 70 groups of 60.', [
        S('Circle the sign', E('70 ((×)) 60'), '“Times. It means 70 **groups** of 60.”'),
        S('Look at only 3 groups', BM([(1, '60'), (1, '60', 'b'), (1, '60')], top='180'), '“3 groups of 60 are 180 already. 130 is too small.”'),
        S('Use the fact', TB(['7 × 6', '42'], ['70 × 6', '420'], ['70 × 60', '4,200'], hi=[(2, None)]), '“7 × 6 = 42, so 70 × 60 = **4,200**.”')],
        ('80 × 30 =', '2,400', '110'), use='a paper strip')])]

ADJ = MM(L(2724, (3724, 2724, '− 1,000')), L(2725, (2724, 2725, '+ 1')), v=1)
D['g4-mental-strategies'] = [Q('70,000 + 30,000 = 100,000', '100,000', [
    W('10,000', 'Wrote 10 thousands', 'Used 7 + 3 = 10 but wrote 10 thousands. The 7 and the 3 are ten thousands.', 'Say the unit: 7 ten thousands + 3 ten thousands.', [
        S('Make 70,000 and 30,000', DC((7, 10000), (3, 10000), per=4), '“7 ten thousands and 3 ten thousands. How many together?” (10)'),
        S('Say the unit', PW('?', '70,000', '30,000', hi='w'), '“The answer must be greater than 70,000. Can it be 10,000?” (No)'),
        S('10 ten thousands', E('10 ten thousands', '= **100,000**'), '“10 ten thousands make 1 hundred thousand. The sum is **100,000**.”')],
        ('60,000 + 40,000 =', '100,000', '10,000'), show=0, use=DISCS)], short='70,000 + 30,000'),
    Q('3,724 − 999 = 2,725', '2,725', [
    W('2,723', 'Took 1 more away', 'Took away 1,000 and then 1 more: **2,724 − 1 = 2,723**. We took 1 too many, so we give it back.', '1,000 is 1 more than 999. Give 1 back: + 1.', [
        S('Compare 999 and 1,000', NL(995, 1000, 1, t=[(995, '995'), (999, '999'), (1000, '1,000')], j=[(999, 1000, '1')]), '“1,000 is **1 more** than 999. So I take away 1 too many.”'),
        S('Take 1,000. Give 1 back', ADJ, '“I jump back 1,000. I took 1 too many. I jump forward **1**.”'),
        S('Write the 2 steps', E('3,724 − 1,000 = 2,724', '2,724 **+ 1** = **2,725**'), '“**3,724 − 999 = 2,725**”')],
        ('5,638 − 999 =', '4,639', '4,637'), use=LINE),
    W('2,724', 'Forgot to adjust', 'Took away 1,000 and stopped: **3,724 − 1,000 = 2,724**. We need to take away only 999.', 'Rounding took 1 too many. Give 1 back.', [
        S('Buy for 999, pay 1,000', BM([(9, '999', 'b'), (1.4, '1')], top='1,000'), '“It costs 999. I pay 1,000. I get **1** back.”'),
        S('Give 1 back', ADJ, '“2,724 is not the end. I add the **1** back.”'),
        S('Check', E('2,725 + 999', '= **3,724**'), '“The answer is **2,725**.”')],
        ('5,638 − 999 =', '4,639', '4,638'), use=LINE)], short='3,724 − 999')]

D['g4-add-whole-numbers-with-more-than-four-digits'] = [Q('32,461 + 4,352 = 36,813', '36,813', [
    W('36,713', 'Forgot the new hundred', '6 + 5 = 11 tens. Wrote 1 ten and forgot the new hundred: only 4 + 3 = 7 hundreds.', '11 tens is 1 hundred and 1 ten.', [
        S('Make 11 tens', B((0, 11, 0)), '“6 tens and 5 tens are **11** tens. Take 10 of them.”'),
        S('Write the new hundred', C('32461', ' 4352', '+', top={2: '1'}, hi=2, ans='   13'), '“10 tens are 1 hundred. I write a small **1** over the hundreds.”'),
        S('Add the small 1', C('32461', ' 4352', '+', top={2: '1'}, ans='36813'), '“4 + 3 + 1 = 8 hundreds. The answer is **36,813**.”')],
        ('25,374 + 3,261 =', '28,635', '28,535'), use=BLOCKS),
    W('75,981', 'Lined up at the left', 'Put 4,352 under the first digits: **32,461 + 43,520 = 75,981**. The 4 is 4 thousands.', 'Line up the ones. The 4 goes under the 2.', [
        S('Put the digits under the places', P('32461', '4352', hi=1), '“4,352 has no ten thousands. The 4 goes under **Th**.”'),
        S('Start at the ones', C('32461', ' 4352', '+', hi=4), '“Ones under ones: 2 goes under 1.”'),
        S('Now add', C('32461', ' 4352', '+', top={2: '1'}, ans='36813'), '“32 thousand and 4 thousand is about 36 thousand. The answer is **36,813**.”')],
        ('25,374 + 3,261 =', '28,635', '57,984'), use='squared paper')], short='32,461 + 4,352'),
    Q('54,937 + 23,592 = 78,529', '78,529', [
    W('77,529', 'Forgot the new thousand', '9 + 5 + 1 = 15 hundreds. Wrote 5 and forgot the new thousand: only 4 + 3 = 7 thousands.', '15 hundreds is 1 thousand and 5 hundreds.', [
        S('Make 15 hundreds', DC((15, 100)), '“9 + 5 and the new 1 are **15** hundreds. 10 of them make 1 thousand.”'),
        S('Write the new thousand', C('54937', '23592', '+', top={2: '1', 1: '1'}, hi=1, ans='  529'), '“I write 5 hundreds and a small **1** over the thousands.”'),
        S('Add the small 1', C('54937', '23592', '+', top={2: '1', 1: '1'}, ans='78529'), '“4 + 3 + 1 = 8 thousands. The answer is **78,529**.”')],
        ('43,826 + 25,531 =', '69,357', '68,357'), use=DISCS)], short='54,937 + 23,592')]

T5 = {0: '4', 1: '12', 2: '3', 3: '10', 4: '13'}
S5 = lambda **o: C('52413', '18265', M, **o)
D['g4-subtract-whole-numbers-with-more-than-four-digits'] = [Q('52,413 − 18,265 = 34,148', '34,148', [
    W('46,252', 'Smaller digit from larger digit', 'Turned the columns around: 5 − 3 = 2 in the ones, 6 − 1 = 5 in the tens. We always take the bottom from the top.', 'The top digit is too small? Exchange.', [
        S('Look at the ones', S5(hi=4), '“3 take away 5. Do I have enough ones?” (No) I cannot turn it around.'),
        S('Exchange 1 ten', S5(top={3: '0', 4: '13'}, cr=[3, 4], hi=4, ans='    8'), '“1 ten is 10 ones. Now I have 13 ones. 13 − 5 = **8**.”'),
        S('Do it in every column', S5(top=T5, cr=[0, 1, 2, 3, 4], ans='34148'), '“Top too small: exchange. The answer is **34,148**.”')],
        ('61,342 − 24,175 =', '37,167', '43,233'), use=DISCS),
    W('44,258', 'Did not make the top smaller', 'Exchanged, but did not cross out the digit that gave 1 away: 4 − 2 = 2 hundreds, 5 − 1 = 4 ten thousands.', 'I give 1 away: cross out, write 1 less.', [
        S('Give 1 ten to the ones', S5(top={3: '0', 4: '13'}, cr=[3, 4], hi=3), '“The tens had 1 and gave 1 away. Now **0** tens. Cross out the 1.”'),
        S('Cross out each time', S5(top={2: '3', 3: '10', 4: '13'}, cr=[2, 3, 4], hi=2, ans='  148'), '“The hundreds gave 1 to the tens. 4 is now **3**. 3 − 2 = 1.”'),
        S('Finish the same way', S5(top=T5, cr=[0, 1, 2, 3, 4], ans='34148'), '“5 ten thousands are now 4. 4 − 1 = 3. The answer is **34,148**.”')],
        ('61,342 − 24,175 =', '37,167', '47,277'), use=DISCS)], short='52,413 − 18,265'),
    Q('10,000 − 3,456 = 6,544', '6,544', [
    W('7,654', 'Made every 0 a 10', 'Made every 0 a 10: 10 − 3, 10 − 4, 10 − 5, 10 − 6. Only the ones get 10. The others give 1 away and are 9.', '10,000 is 9 thousands, 9 hundreds, 9 tens, 10 ones.', [
        S('Exchange 1 at a time', P(['10', '0', '0', '0'], ['9', '10', '0', '0'], ['9', '9', '10', '0']), '“10 thousands give 1 away: 9 are left. Then the hundreds give 1 away.”'),
        S('Stop at the ones', P(['9', '9', '9', '10'], hi=3), '“Only the **ones** keep 10. All the others are 9.”'),
        S('Now subtract', C('10000', ' 3456', M, top={0: '0', 1: '9', 2: '9', 3: '9', 4: '10'}, cr=[0, 1, 2, 3, 4], ans=' 6544'), '“10 − 6 = 4. 9 − 5 = 4. 9 − 4 = 5. 9 − 3 = 6. The answer is **6,544**.”')],
        ('10,000 − 2,345 =', '7,655', '8,765'), use=DISCS)], short='10,000 − 3,456')]

D['g4-round-to-check-answers'] = [Q('7,000 + 3,000 = 10,000. 9,659 is reasonable', '10,000, Yes', [
    W('8,000, No', 'Rounded both numbers down', 'Kept the first digits: **6,000 + 2,000 = 8,000**. But 6,789 and 2,870 are closer to 7,000 and 3,000.', 'Look at the hundreds: 7 and 8, so go up.', [
        S('Put 6,789 on a line', RN(6789, 6000, 7000), '“6,789 is after halfway. It is closer to **7,000**.”'),
        S('Put 2,870 on a line', RN(2870, 2000, 3000), '“2,870 is after halfway. It is closer to **3,000**.”'),
        S('Add and compare', E('7,000 + 3,000 = **10,000**'), '“9,659 is close to 10,000. **Yes**, it is reasonable.”')],
        ('Estimate 4,820 + 3,790. Is 8,610 reasonable?', '9,000, Yes', '7,000, No'), use=LINE),
    W('10,000, No', 'Wants the same number', 'Got 10,000, but said No because 9,659 is not 10,000. An estimate is close, not the same.', 'Reasonable means close, not equal.', [
        S('Show both on a line', NL(6000, 12000, 1000, t=[(6000, '6,000'), (10000, '10,000')], m=[(9659, '9,659', 'r')]), '“Where is 10,000? Is 9,659 close to it?” (Yes)'),
        S('See why it is a little less', TB(['6,789', 'up to 7,000'], ['2,870', 'up to 3,000']), '“We rounded both **up**. So 10,000 is a little more than the real sum.”'),
        S('Decide', E('9,659 is **close** to 10,000'), '“Close is good. **Yes**, it is reasonable.”')],
        ('Estimate 4,820 + 3,790. Is 8,610 reasonable?', '9,000, Yes', '9,000, No'), show=0, use=LINE)], short='6,789 + 2,870'),
    Q('5,000 + 4,000 = 9,000. 4,187 is not reasonable', '9,000, No', [
    W('Yes', 'Did not compare the numbers', 'Did not compare the estimate, 9,000, with 4,187. They are far apart.', 'Put 9,000 and 4,187 on a line. Far apart: No.', [
        S('Look at the parts', BM([(5312, '5,312', 'b'), (3875, '3,875')], top='?'), '“One part is 5,312. Can the whole be 4,187?” (No)'),
        S('Compare with the estimate', NL(0, 10000, 1000, t=[(0, '0'), (10000, '10,000')], m=[(4187, '4,187', 'r'), (9000, '9,000', 'b')]), '“The estimate is 9,000. 4,187 is **far** from it.”'),
        S('Decide', E('4,187 is **far** from 9,000'), '“Circle **No**. Mo must add again. The real sum is 9,187.”')],
        ('6,120 + 2,940: is 3,180 reasonable?', 'No', 'Yes'), use=LINE)], short='Mo’s answer')]

D['g4-inverse-operations-addition-and-subtraction'] = [Q('1,346 + 2,518 = 3,864, so 3,864 − 1,346 = 2,518', '3,864 − 1,346 = 2,518', [
    W('2,518 − 1,346', 'Did not start with the whole', 'Took one part from the other part. The whole is 3,864. We take a part from the **whole**.', 'Start with the whole: 3,864 − a part.', [
        S('Find the whole', BM([(1346, '1,346', 'b'), (2518, '2,518')], top='3,864'), '“1,346 and 2,518 are parts. **3,864** is the whole.”'),
        S('Take 1 part away', BM([(1346, '1,346', 'n'), (2518, '?')], top='3,864'), '“I start with the whole. I take away 1,346.”'),
        S('See the other part', E('**3,864** − 1,346', '= 2,518'), '“The other part is left: 2,518. The addition is right.”')],
        ('1,425 + 2,360 = 3,785. Write a subtraction to check.', '3,785 − 1,425 = 2,360', '2,360 − 1,425'), show=0, use='a bar model')], short='Check with subtraction'),
    Q('15,000 − 4,265 = 10,735', '10,735', [
    W('19,265', 'Added the numbers', 'Added: **15,000 + 4,265 = 19,265**. 15,000 is the whole, so a part cannot be greater.', '15,000 is the whole. Subtract the part.', [
        S('Find the whole', BM([(15000, '15,000', 'b')], [(4265, '4,265', 'y'), (10735, '?')]), '“The top bar is the **whole**. The part must be less than 15,000.”'),
        S('Take away the part', E('15,000 ((−)) 4,265'), '“Whole take away part gives the other part.”'),
        S('Check with addition', PW('15,000', '4,265', '10,735', hi=1), '“4,265 + 10,735 = 15,000. The missing part is **10,735**.”')],
        ('Whole: 12,000. One part: 3,150. The other part?', '8,850', '15,150'), show=0, use='a bar model'),
    W('11,265', 'Smaller digit from larger digit', 'Turned the columns around: 5 − 0 = 5, 6 − 0 = 6, 2 − 0 = 2. We take 4,265 from 15,000.', 'No ones on top? Exchange first.', [
        S('Look at the ones', C('15000', ' 4265', M, hi=4), '“0 take away 5. Do I have enough?” (No) I must exchange.'),
        S('Exchange 1 thousand', P(['1', '4', '9', '9', '10'], hi=4), '“15,000 is 14 thousands, 9 hundreds, 9 tens and **10 ones**.”'),
        S('Now subtract', C('15000', ' 4265', M, top={1: '4', 2: '9', 3: '9', 4: '10'}, cr=[1, 2, 3, 4], ans='10735'), '“10 − 5 = 5, 9 − 6 = 3, 9 − 2 = 7, 4 − 4 = 0. It is **10,735**.”')],
        ('Whole: 12,000. One part: 3,150. The other part?', '8,850', '11,150'), use=DISCS)], short='The missing part')]

D['g4-multi-step-addition-and-subtraction-problems'] = [Q('Tuesday 45 + 8 = 53. Altogether 45 + 53 = 98', '98', [
    W('53', 'Stopped at Tuesday', 'Found Tuesday, **45 + 8 = 53**, and stopped.', 'Altogether: Monday and Tuesday.', [
        S('Draw both days', BM([(45, '45', 'b')], [(45, '45', 'b'), (12, '8', 'y')], l=['Mon', 'Tue']), '“53 is only the Tuesday bar.”'),
        S('Put both days together', BM([(45, '45', 'b'), (53, '53', 'y')], top='?'), '“Altogether means Monday **and** Tuesday.”'),
        S('Add', E('45 + 53 = **98**'), '“Huda runs **98** laps altogether.”')],
        ('Monday: 30. Tuesday: 6 more. Altogether?', '66', '36'), use='a bar model'),
    W('82', 'Took away the 8', 'Took away: 45 − 8 = 37 for Tuesday. Then **45 + 37 = 82**.', '8 more: Tuesday is longer.', [
        S('Circle the word', E('8 laps ((more))'), '“Does Huda run more or less on Tuesday?” (more)'),
        S('Draw both days', BM([(45, '45', 'b')], [(45, '45', 'b'), (12, '8', 'y')], l=['Mon', 'Tue']), '“The Tuesday bar is **longer**: 45 + 8 = 53.”'),
        S('Add both days', E('45 + 53 = **98**'), '“Huda runs **98** laps altogether.”')],
        ('Monday: 30. Tuesday: 6 more. Altogether?', '66', '54'), use='a bar model')], short='Laps'),
    Q('Other number 2,600. Difference 2,600 − 900 = 1,700', '1,700', [
    W('2,600', 'Stopped at the other number', 'Found the other number, **3,500 − 900 = 2,600**, and stopped.', 'Now compare 2,600 and 900.', [
        S('Find the other number', BM([(900, '900', 'y'), (2600, '2,600', 'b')], top='3,500'), '“The two numbers are 900 and 2,600. Is that the question?” (No)'),
        S('Compare the numbers', BM([(2600, '2,600', 'b')], [(900, '900', 'y'), (1700, '?', 'd')]), '“The **difference** is how much longer one bar is.”'),
        S('Subtract', E('2,600 − 900', '= **1,700**'), '“The difference is **1,700**.”')],
        ('Total 1,000. One number is 300. Difference?', '400', '700'), use='a bar model'),
    W('4,400', 'Added 900 to the total', 'Added: **3,500 + 900 = 4,400**. But 900 is a part of 3,500.', '3,500 is the total of both.', [
        S('Show the total', BM([(900, '900', 'y'), (2600, '?', 'b')], top='3,500'), '“3,500 is **both** numbers. 900 is inside it.”'),
        S('Find the other number', PW('3,500', '900', '2,600', hi=1), '“3,500 − 900 = 2,600.”'),
        S('Find the difference', BM([(2600, '2,600', 'b')], [(900, '900', 'y'), (1700, '1,700', 'd')]), '“2,600 − 900 = 1,700. The difference is **1,700**.”')],
        ('Total 1,000. One number is 300. Difference?', '400', '1,300'), show=0, use='a bar model')], short='Difference')]

D['g4-multiply-by-10-100-and-1000'] = [Q('45 × 100 = 4,500', '4,500', [
    W('450', 'Moved only 1 place', 'Moved the digits 1 place: **45 × 10 = 450**. × 100 is × 10 and × 10 again.', '× 100: every digit moves 2 places left.', [
        S('Write 45', P('  45'), '“4 tens and 5 ones.”'),
        S('Move 1 place, then 1 more', P('  45', ' 450', '4500'), '“× 10: 450. × 10 again: 4,500. That is **2** places.”'),
        S('Say it in hundreds', E('45 hundreds', '= **4,500**'), '“45 × 100 is 45 hundreds. **45 × 100 = 4,500**”')],
        ('36 × 100 =', '3,600', '360'), use='digit cards on a place value chart'),
    W('45,000', 'Moved 3 places', 'Moved the digits 3 places: **45 × 1,000 = 45,000**. × 100 is only 2 places.', '100 is 10 × 10: 2 places.', [
        S('Break 100 apart', E('100 = 10 × 10'), '“How many tens do we multiply by?” (**2**) So 2 places.'),
        S('Move 2 places', P('  45', '4500'), '“4 tens become 4 **thousands**. 5 ones become 5 **hundreds**.”'),
        S('Test with 100s', TB(['10 × 100', '1,000'], ['40 × 100', '4,000'], ['45 × 100', '4,500'], hi=[(2, None)]), '“40 hundreds are 4,000. 45 hundreds are **4,500**.”')],
        ('36 × 100 =', '3,600', '36,000'), use='digit cards on a place value chart')], short='45 × 100'),
    Q('8 × 1,000 = 8,000', '8,000', [
    W('1,008', 'Added 8 and 1,000', 'Added: **8 + 1,000 = 1,008**. × 1,000 means 8 groups of 1,000.', 'Make 8 groups of 1,000.', [
        S('Make 8 groups of 1,000', DC((8, 1000), per=4), '“1,000, 2,000, 3,000 ... **8,000**.”'),
        S('Move the 8', P('   8', '8000', hi=0), '“The 8 moves **3** places left, from the ones to the thousands.”'),
        S('Write it', E('8 × 1,000 = **8,000**'), '“0s fill the hundreds, the tens and the ones. It is **8,000**.”')],
        ('6 × 1,000 =', '6,000', '1,006'), show=0, use=DISCS)], short='8 × 1,000')]

D['g4-divide-by-10-100-and-1000'] = [Q('4,700 ÷ 100 = 47', '47', [
    W('470', 'Moved only 1 place', 'Moved the digits 1 place: **4,700 ÷ 10 = 470**. ÷ 100 is ÷ 10 and ÷ 10 again.', '÷ 100: every digit moves 2 places right.', [
        S('Write 4,700', P('4700'), '“4 thousands and 7 hundreds. ÷ 100: how many places?” (2)'),
        S('Move 1 place, then 1 more', P('4700', ' 470', '  47'), '“÷ 10: 470. ÷ 10 again: 47. That is **2** places.”'),
        S('Check', E('47 × 100 = 4,700', '4,700 ÷ 100 = **47**'), '“47 hundreds make 4,700. The answer is **47**.”')],
        ('6,200 ÷ 100 =', '62', '620'), use='digit cards on a place value chart'),
    W('470,000', 'Multiplied by 100', 'Moved the digits left: **4,700 × 100 = 470,000**. ÷ makes this number smaller.', '÷ 100: move right. The number gets smaller.', [
        S('Circle the sign', E('4,700 ((÷)) 100'), '“Divide. Is the answer smaller or bigger than 4,700?” (smaller)'),
        S('Move 2 places right', P('4700', '  47'), '“4 thousands become 4 **tens**. 7 hundreds become 7 **ones**.”'),
        S('Count the hundreds', TB(['1,000', '10 hundreds'], ['4,000', '40 hundreds'], ['4,700', '47 hundreds'], hi=[(2, None)]), '“There are **47** hundreds in 4,700.”')],
        ('6,200 ÷ 100 =', '62', '620,000'), use='digit cards on a place value chart'),
    W('4,600', 'Took away 100', 'Subtracted: **4,700 − 100 = 4,600**. ÷ 100 asks how many hundreds are in 4,700.', '÷ 100: how many hundreds?', [
        S('Take 1 thousand', DC((10, 100)), '“1,000 is **10** hundreds.”'),
        S('Count all the hundreds', TB(['1,000', '10 hundreds'], ['4,000', '40 hundreds'], ['4,700', '47 hundreds'], hi=[(2, None)]), '“4,000 is 40 hundreds. 700 is 7 more: **47**.”'),
        S('See it on the chart', P('4700', '  47'), '“The digits move 2 places right. **4,700 ÷ 100 = 47**”')],
        ('6,200 ÷ 100 =', '62', '6,100'), use=DISCS)])]

LEFT = BM([(3643, 'left', 'b'), (917, '917', 'd')], [(3180, 'left', 'b'), (1380, '1,380', 'd')])
D['g4-compare-calculations'] = [Q('4,560 − 917 > 4,560 − 1,380', '>', [
    W('<', 'Thinks more taken is more left', 'Saw 917 < 1,380 and wrote <. But when we take **less** away, **more** is left.', 'Take away less: more is left.', [
        S('Look at the start', BM([(1, '4,560', 'b')], [(1, '4,560', 'b')]), '“Both start with 4,560. The start is the **same**.”'),
        S('Take away', LEFT, '“Take 917: more is left. Take 1,380: less is left.”'),
        S('Write the sign', E('4,560 − 917', '((>)) 4,560 − 1,380'), '“Less taken, more left. The first is **greater**.”')],
        ('7,200 − 450 and 7,200 − 980: < or >?', '>', '<'), use='2 paper strips'),
    W('=', 'Looked only at 4,560', 'Saw 4,560 in both and wrote =. The numbers we take away are not the same.', 'Same start. Now compare what we take away.', [
        S('Look at both parts', TB(['Start', 'Take away'], ['4,560', '917'], ['4,560', '1,380'], h=1, hi=[(None, 1)]), '“The start is the same. Do we take away the same?” (No)'),
        S('Take away', LEFT, '“917 is less than 1,380. So the first has **more** left.”'),
        S('Write the sign', E('4,560 − 917', '((>)) 4,560 − 1,380'), '“The first is **greater**.”')],
        ('7,200 − 450 and 7,200 − 980: <, > or =?', '>', '='), use='2 paper strips')], short='4,560 − 917'),
    Q('872 + 416 is greater than 872 + 316', '872 + 416', [
    W('872 + 316', 'Did not compare the second parts', 'Saw 872 in both and picked one. 316 has 3 hundreds and 416 has 4 hundreds.', '872 is the same. Add more, get more.', [
        S('Cover the 872', E('872 + ((316))', '872 + ((416))'), '“872 is in both. Compare only 316 and 416.”'),
        S('Look at the hundreds', V(['3', '1', '6'], ['4', '1', '6'], hi=0), '“4 hundreds is more than 3 hundreds. **416** is greater.”'),
        S('Put the parts together', BM([(872, '872', 'b'), (316, '316', 'y')], [(872, '872', 'b'), (416, '416', 'y')]), '“The second bar is longer. **872 + 416** is greater.”')],
        ('Which is greater: 538 + 240 or 538 + 340?', '538 + 340', '538 + 240'), use='2 paper strips')], short='872 + ?')]

D['g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number'] = [Q('1,430 × 6 = 8,580', '8,580', [
    W('8,586', 'Wrote 6 × 0 = 6', 'Wrote 6 in the ones: thought 6 × 0 is 6. Six groups of 0 are 0.', '6 × 0 = 0: 6 groups of nothing.', [
        S('Show 6 empty groups', G(0, 0, 0, 0, 0, 0), '“6 groups. 0 in each. How many?” (**0**)'),
        S('Write 0 in the ones', C('1430', '   6', '×', hi=3, ans='   0'), '“6 × 0 = **0**. I write 0 in the ones.”'),
        S('Multiply the rest', C('1430', '   6', '×', top={1: '1', 0: '2'}, ans='8580'), '“18 tens, 25 hundreds, 8 thousands. The answer is **8,580**.”')],
        ('1,320 × 4 =', '5,280', '5,284'), use='cups and counters')], short='1,430 × 6'),
    Q('2,607 × 4 = 10,428', '10,428', [
    W('8,428', 'Forgot the 2 new thousands', '6 × 4 = 24 hundreds. Wrote 4 and forgot the 2 thousands: only 2 × 4 = 8 thousands.', '24 hundreds is 2 thousands and 4 hundreds.', [
        S('Multiply the hundreds', C('2607', '   4', '×', top={3: '2', 1: '2'}, hi=2, ans='  428'), '“6 × 4 = 24 hundreds. I write 4. The small **2** goes over the thousands.”'),
        S('Look at all the parts', GM(['2,000', 600, 7], [4], [['8,000', '2,400', '28']]), '“600 × 4 is **2,400**. That has 2 more thousands.”'),
        S('Add the small 2', C('2607', '   4', '×', top={3: '2', 1: '2'}, hi=1, ans='10428'), '“2 × 4 = 8, and 2 more is **10**. The answer is **10,428**.”')],
        ('3,508 × 3 =', '10,524', '9,524'), show=2, use='a place value chart'),
    W('10,408', 'Lost the 2 tens', '7 × 4 = 28: wrote 8, then wrote 0 for the tens. The 2 tens from 28 are lost.', '0 × 4 = 0, then add the 2 tens.', [
        S('Multiply the ones', C('2607', '   4', '×', top={3: '2'}, hi=4, ans='    8'), '“7 × 4 = 28. I write 8. The small **2** is 2 tens.”'),
        S('Add the small 2', C('2607', '   4', '×', top={3: '2'}, hi=3, ans='   28'), '“0 × 4 = 0, and 2 more is **2** tens.”'),
        S('Multiply the rest', C('2607', '   4', '×', top={3: '2', 1: '2'}, ans='10428'), '“24 hundreds. 8 + 2 = 10 thousands. The answer is **10,428**.”')],
        ('3,508 × 3 =', '10,524', '10,504'), use='a place value chart')], short='2,607 × 4')]

D['g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model'] = [Q('26 × 31 = 600 + 180 + 20 + 6 = 806', '806', [
    W('606', 'Used only 2 boxes', 'Found 30 × 20 and 1 × 6 only: **600 + 6 = 606**.', '4 boxes: fill all 4.', [
        S('Draw the 4 boxes', GM([20, 6], [30, 1], [['600', '?'], ['?', '6']]), '“2 boxes are empty. Which ones?”'),
        S('Fill the empty boxes', GM([20, 6], [30, 1], [['600', '180'], ['20', '6']]), '“30 × 6 = **180**. 1 × 20 = **20**.”'),
        S('Add all 4 parts', E('600 + 180 + 20 + 6', '= **806**'), '“4 boxes, 4 parts. **26 × 31 = 806**”')],
        ('24 × 21 =', '504', '404'), use='an area model'),
    W('644', 'Used 3, not 30', 'Wrote 18 for 6 × 30: **600 + 18 + 20 + 6 = 644**. The 3 is 3 tens.', '6 × 3 tens = 18 tens.', [
        S('Look at the side', GM([20, 6], [30, 1], [['600', '?'], ['20', '6']]), '“The side is **30**, not 3. The box is 30 × 6.”'),
        S('Say the tens', TB(['3 × 6', '18'], ['30 × 6', '180'], hi=[(1, None)]), '“3 tens × 6 = 18 **tens**. That is 180.”'),
        S('Add all 4 parts', GM([20, 6], [30, 1], [['600', '180'], ['20', '6']]), '“600 + 180 + 20 + 6 = 806. **26 × 31 = 806**”')],
        ('24 × 21 =', '504', '432'), use='an area model')], short='26 × 31'),
    Q('34 × 26: 30 × 6 and 4 × 20 are missing', 'a) 30 × 6 and 4 × 20', [
    W('b) Nothing', 'Thinks 2 parts are enough', 'Thinks tens × tens and ones × ones is all of it. 2 boxes are empty.', '2 parts × 2 parts = 4 boxes.', [
        S('Draw the box', GM([30, 4], [20, 6], [['', ''], ['', '']]), '“30 and 4 on top. 20 and 6 at the side. How many boxes?” (**4**)'),
        S('Put in the 2 parts', GM([30, 4], [20, 6], [['600', '?'], ['?', '24']]), '“30 × 20 = 600. 4 × 6 = 24. **2** boxes are empty.”'),
        S('Name the empty boxes', GM([30, 4], [20, 6], [['done', '4 × 20'], ['30 × 6', 'done']]), '“Missing: **30 × 6** and **4 × 20**. Circle a.”')],
        ('43 × 25: we have 40 × 20 and 3 × 5. Missing?', '40 × 5 and 3 × 20', 'nothing'), use='an area model'),
    W('c) 34 + 26', 'Picked adding', 'Picked the two numbers with +. The boxes are for **×**.', 'Each empty box is a ×.', [
        S('Look at the sign', E('34 ((×)) 26'), '“Do we add 34 and 26?” (No) We multiply.'),
        S('Find the empty boxes', GM([30, 4], [20, 6], [['600', '?'], ['?', '24']]), '“2 boxes are empty. What do we multiply for each?”'),
        S('Name the empty boxes', GM([30, 4], [20, 6], [['done', '4 × 20'], ['30 × 6', 'done']]), '“Missing: **30 × 6** and **4 × 20**. Circle a.”')],
        ('43 × 25: we have 40 × 20 and 3 × 5. Missing?', '40 × 5 and 3 × 20', '43 + 25'), use='an area model')], short='What is missing?')]

G23 = lambda a, b, c, d: GM([20, 3], [10, 4], [[a, b], [c, d]])
D['g4-multiply-a-2-digit-number-by-a-2-digit-number'] = [Q('23 × 14: 92 + 230 = 322', '322', [
    W('115', 'Forgot the 0', 'Multiplied by 1, not by 10: 23 × 4 = 92, then 23. **92 + 23 = 115**.', 'The 1 is 1 ten: 23 × 10 = 230.', [
        S('Look at the 1', B(14), '“14 is **1 ten** and 4 ones. The 1 is 10.”'),
        S('Multiply by 10', P(' 23', '230', hi=2), '“23 × 10 = 230. I write the **0** first.”'),
        S('Add the 2 rows', C('230', ' 92', '+', top={0: '1'}, ans='322'), '“23 × 4 = 92. 230 + 92 = 322. **23 × 14 = 322**”')],
        ('32 × 13 =', '416', '128'), use=BLOCKS),
    W('212', 'Multiplied only straight down', 'Did only 20 × 10 and 3 × 4: **200 + 12 = 212**. 20 × 4 and 3 × 10 are missing.', 'Each part of 14 multiplies all of 23.', [
        S('Draw the 4 boxes', G23('200', '?', '?', '12'), '“200 and 12 are done. 2 boxes are empty.”'),
        S('Fill the empty boxes', G23('200', '30', '80', '12'), '“3 × 10 = **30**. 20 × 4 = **80**.”'),
        S('Add the rows', TB(['23 × 4', '92'], ['23 × 10', '230'], ['23 × 14', '322'], hi=[(2, None)]), '“80 + 12 = 92. 200 + 30 = 230. 92 + 230 = **322**.”')],
        ('32 × 13 =', '416', '306'), use='an area model'),
    W('92', 'Stopped after the ones', 'Found **23 × 4 = 92** and stopped. 14 is 4 and 10 more.', 'Now do 23 × 10. Then add.', [
        S('Break apart the 14', PW('14', '10', '4', hi=0), '“23 × 4 is done. 23 × **10** is not done.”'),
        S('Multiply by 10', G23('200', '30', '80', '12'), '“The bottom row is 92. The top row is 23 × 10 = **230**.”'),
        S('Add the 2 rows', TB(['23 × 4', '92'], ['23 × 10', '230'], ['23 × 14', '322'], hi=[(2, None)]), '“92 + 230 = 322. **23 × 14 = 322**”')],
        ('32 × 13 =', '416', '96'), use='an area model')])]


# ================================================================ dividing
AM = lambda d, *p, top=None: GM(list(top or ['?'] * len(p)), [d], [[str(x) for x in p]])
D['g4-divide-with-an-area-model'] = [Q('72 ÷ 3 = 24', '24', [
    W('Started with 30', '3 × 30 is more than 72', 'Started with **3 × 30 = 90**. That is more than 72, so 30 groups do not fit.', 'Try 10, 20, 30. Stop before 72.', [
        S('Try the tens', TB(['3 × 10', '30'], ['3 × 20', '60'], ['3 × 30', '90'], hi=[(1, None)]), '“Which is the biggest that fits in 72? **60**. 90 is too much.”'),
        S('Take away 60', AM(3, 60, 12, top=[20, '?']), '“72 − 60 = 12. **12** are left. Write it in the second box.”'),
        S('Divide what is left', AM(3, 60, 12, top=[20, 4]), '“12 ÷ 3 = 4. 20 + 4 = 24. **72 ÷ 3 = 24**”')],
        ('84 ÷ 3: do we start with 20 or 30?', '20', '30'), show=0, use='an area model'),
    W('20', 'Forgot the 12 left', 'Wrote 20 and stopped. **3 × 20 = 60**, so 12 are still left.', '72 − 60 = 12. Divide the 12 too.', [
        S('Show what is done', AM(3, 60, '?', top=[20, '?']), '“3 × 20 = 60. We need 72. How many are left?” (12)'),
        S('Divide the 12', AM(3, 60, 12, top=[20, 4]), '“12 ÷ 3 = **4**. Write 4 on top.”'),
        S('Add the top', PW('24', '20', '4', hi='w'), '“20 + 4 = 24. **72 ÷ 3 = 24**”')],
        ('84 ÷ 3 =', '28', '20'), use='an area model')], short='72 ÷ 3'),
    Q('345 ÷ 5 = 69', '69', [
    W('609', 'Wrote 60 and 9 side by side', 'Found 60 and 9, but wrote them side by side: 609. We add the parts.', 'Add the top numbers: 60 + 9.', [
        S('Look at the top', AM(5, 300, 45, top=[60, 9]), '“300 ÷ 5 = 60. 45 ÷ 5 = 9. Now put 60 and 9 together.”'),
        S('Add the parts', B(69), '“6 tens and 9 ones. **60 + 9 = 69**, not 609.”'),
        S('Check the size', E('345 ÷ 5 = **69**'), '“609 is more than 345, so it cannot be right. The answer is **69**.”')],
        ('285 ÷ 5 =', '57', '507'), use='an area model, base-ten blocks')], short='345 ÷ 5')]

SD = lambda d, n, q='', **o: LD(d, n, q, **o)
D['g4-short-division'] = [Q('236 ÷ 4 = 59', '59', [
    W('51 r 2', 'Lost the 3 tens left', '23 ÷ 4 = 5 r 3. Then did only 6 ÷ 4 = 1 r 2. The 3 tens left must go with the 6 ones.', '3 tens and 6 ones make 36 ones.', [
        S('Divide the 23 tens', SD(4, 236, ' 5'), '“4 × 5 = 20. 23 − 20 = **3** tens are left.”'),
        S('Exchange the 3 tens', B((0, 3, 6)), '“3 tens are 30 ones. With the 6 ones I have **36** ones.”'),
        S('Divide the 36', SD(4, 236, ' 59', top={2: '3'}), '“I write a small 3 before the 6. 36 ÷ 4 = 9. **236 ÷ 4 = 59**”')],
        ('235 ÷ 5 =', '47', '41'), use=BLOCKS),
    W('5 r 3', 'Stopped at the tens', 'Did 23 ÷ 4 = 5 r 3 and stopped. The 5 is 5 tens, and the 6 ones are not used.', 'Every digit must be used. Go on to the ones.', [
        S('Look at the places', P('236', ' 5 ', hi=1), '“The 5 is **5 tens**, so it is 50. The ones are still empty.”'),
        S('Put the small 3', SD(4, 236, ' 5', top={2: '3'}), '“3 tens are left. I write a small 3 before the 6: **36**.”'),
        S('Divide the ones', SD(4, 236, ' 59', top={2: '3'}), '“36 ÷ 4 = 9. **236 ÷ 4 = 59**”')],
        ('235 ÷ 5 =', '47', '4 r 3'), use='a place value chart'),
    W('509', 'Wrote the 0 in the middle', 'Found 0 hundreds, 5 tens and 9 ones, but wrote the 0 after the 5. 509 is more than 236.', 'The 5 goes over the tens, the 9 over the ones.', [
        S('Look at the hundreds', SD(4, 236, '0'), '“4 does not go into 2. The **0** goes over the 2, at the front.”'),
        S('Put the 5 over the tens', SD(4, 236, '05', top={2: '3'}), '“23 tens ÷ 4 = 5 tens. The **5** goes over the 3.”'),
        S('Put the 9 over the ones', SD(4, 236, ' 59', top={2: '3'}), '“36 ÷ 4 = 9. We do not write the 0 in front. The answer is **59**.”')],
        ('235 ÷ 5 =', '47', '407'), use='squared paper')])]

T61 = {1: '1', 2: '1', 3: '1'}
D['g4-divide-a-4-digit-number-by-a-1-digit-number'] = [Q('6,115 ÷ 5 = 1,223', '1,223', [
    W('1,001', 'Forgot what is left', 'Divided each digit alone: 6, 1, 1, 5 gave 1, 0, 0, 1. Lost what was left each time.', 'What is left goes to the next digit.', [
        S('Divide 6 thousands', DC((6, 1000), per=5), '“5 groups get 1 each. **1** thousand is left. Do not lose it.”'),
        S('Exchange it', SD(5, 6115, '1', top={1: '1'}), '“1 thousand is 10 hundreds. 10 and 1 more: **11** hundreds.”'),
        S('Do it each time', SD(5, 6115, '1223', top=T61), '“11 ÷ 5 = 2 r 1. Again 2 r 1. 15 ÷ 5 = 3. The answer is **1,223**.”')],
        ('7,345 ÷ 5 =', '1,469', '1,001'), use=DISCS),
    W('1,221', 'Lost the last ten', 'Right up to the tens. Then did 5 ÷ 5 = 1. But 1 ten was left, so it is 15 ÷ 5.', '1 ten left and 5 ones is 15 ones.', [
        S('Divide the 11 tens', SD(5, 6115, '122', top={1: '1', 2: '1'}), '“11 ÷ 5 = 2 r 1. **1** ten is left.”'),
        S('Exchange 1 ten', B((0, 1, 5)), '“1 ten and 5 ones: **15** ones.”'),
        S('Divide the 15', SD(5, 6115, '1223', top=T61), '“15 ÷ 5 = **3**. The answer is **1,223**.”')],
        ('7,345 ÷ 5 =', '1,469', '1,461'), use=BLOCKS),
    W('122 r 1', 'Stopped before the ones', 'Did 611 ÷ 5 = 122 r 1 and stopped. The 5 ones are not used.', '4 digits in: use all 4 digits.', [
        S('Count the digits', SD(5, 6115, '122', top={1: '1', 2: '1'}), '“Is there a number over each digit?” (No, not over the 5)'),
        S('Write the small 1', SD(5, 6115, '122', top=T61), '“1 ten is left. With 5 ones it makes **15**.”'),
        S('Divide the ones', SD(5, 6115, '1223', top=T61), '“15 ÷ 5 = 3. The answer is **1,223**.”')],
        ('7,345 ÷ 5 =', '1,469', '146 r 4'), use='squared paper')])]

D['g4-divide-with-remainders'] = [Q('8,407 ÷ 4 = 2,101 r 3', '2,101 r 3', [
    W('211 r 3', 'Left out the 0', '8 ÷ 4 = 2, 4 ÷ 4 = 1. Then 0 ÷ 4 = 0, but did not write the 0.', '0 tens ÷ 4 = 0. Write the 0.', [
        S('Divide the first 2 digits', SD(4, 8407, '21'), '“8 ÷ 4 = 2. 4 ÷ 4 = 1. Next is the 0.”'),
        S('Write the 0', SD(4, 8407, '210'), '“0 ÷ 4 = 0. I write **0** over the 0. It keeps the place.”'),
        S('Divide the 7', SD(4, 8407, '2101', rem='r 3'), '“7 ÷ 4 = 1 r 3. The answer is **2,101 r 3**.”')],
        ('9,608 ÷ 3 =', '3,202 r 2', '322 r 2'), use='squared paper'),
    W('2,101', 'Forgot the remainder', 'Divided well but did not write the 3 that are left.', '7 ones in groups of 4: 3 are left.', [
        S('Look at the 7 ones', G(4, 3, w=['1 group', '3 left']), '“7 ones: 1 group of 4. How many are left?” (**3**)'),
        S('Write what is left', SD(4, 8407, '2101', rem='r 3'), '“r means remainder. I write **r 3**.”'),
        S('Check', E('2,101 × 4 = 8,404', '8,404 + **3** = 8,407'), '“The answer is **2,101 r 3**.”')],
        ('9,608 ÷ 3 =', '3,202 r 2', '3,202'), use='counters')], short='8,407 ÷ 4'),
    Q('÷ 8: a remainder of 9 is not possible', 'No', [
    W('Yes', 'Thinks any remainder is OK', 'Did not see that 9 has another group of 8 in it. The remainder must be less than 8.', '9 left: make 1 more group of 8. Then 1 is left.', [
        S('Show 9 left', OB((9, 'c', 'y'), num=1), '“Saad has 9 left. Saad makes groups of 8.”'),
        S('Make 1 more group', G(8, 1, w=['8', '1 left']), '“Can Saad make 1 more group of 8?” (Yes) Now **1** is left.'),
        S('Say the rule', TB(['÷ 8', 'left'], ['can be', '0 to 7'], ['cannot be', '8, 9, ...'], h=1), '“The remainder is always less than 8. Circle **No**.”')],
        ('We divide by 5. Can the remainder be 6?', 'No', 'Yes'), use='counters')], short='Remainder of 9')]

D['g4-efficient-division'] = [Q('396 ÷ 2 = 198, 198 ÷ 3 = 66, so 396 ÷ 6 = 66', '66', [
    W('44', 'Divided by 3 and 3', 'Did ÷ 3 and ÷ 3: 396 ÷ 3 = 132, 132 ÷ 3 = 44. That is ÷ 9, because 3 × 3 = 9.', '6 = 2 × 3. Divide by 2, then by 3.', [
        S('Break apart the 6', G(3, 3, w='3'), '“6 is **2 groups of 3**. 2 × 3 = 6, so ÷ 2 and then ÷ 3.”'),
        S('Divide by 2', BM([(1, '198', 'b'), (1, '198')], top='396'), '“396 ÷ 2 = **198**. This is the first step.”'),
        S('Divide by 3', BM([(1, '66', 'b'), (1, '66'), (1, '66')], top='198'), '“198 ÷ 3 = 66. **396 ÷ 6 = 66**”')],
        ('252 ÷ 6: divide by 2, then by 3.', '42', '28'), use='a bar model'),
    W('198', 'Stopped after ÷ 2', 'Did only the first step: **396 ÷ 2 = 198**. Then we divide by 3.', '2 steps: ÷ 2, then ÷ 3.', [
        S('Look at ÷ 2', BM([(1, '198', 'b'), (1, '198')], top='396'), '“This is 2 parts. We need **6** parts.”'),
        S('Cut each part in 3', BM([(1, '66', 'b')] * 3 + [(1, '66')] * 3, top='396'), '“Each 198 is cut in 3. Now there are 6 parts.”'),
        S('Write both steps', E('396 ÷ 2 = 198', '198 ÷ 3 = **66**'), '“**396 ÷ 6 = 66**”')],
        ('252 ÷ 6: divide by 2, then by 3.', '42', '126'), use='a bar model')], short='396 ÷ 6'),
    Q('12 ÷ 4 = 3, so 1,200 ÷ 4 = 300', '300', [
    W('30', 'Wrote tens, not hundreds', 'Wrote 3 tens. But 1,200 is 12 **hundreds**, so the answer is 3 hundreds.', '12 hundreds ÷ 4 = 3 hundreds.', [
        S('Make 12 hundreds', DC((12, 100), per=4), '“1,200 is **12 hundreds**.”'),
        S('Make 4 equal groups', BM([(1, '300', 'b'), (1, '300')] * 2, top='1,200'), '“12 hundreds ÷ 4 = 3 **hundreds** in each part.”'),
        S('Check', E('4 × 30 = 120', '4 × **300** = 1,200'), '“30 is too small. **1,200 ÷ 4 = 300**”')],
        ('18 ÷ 3 = 6, so 1,800 ÷ 3 =', '600', '60'), use=DISCS)], short='1,200 ÷ 4')]

# ================================================================ fractions
FS = 'fraction strips'
D['g4-find-fractions-equivalent-to-a-unit-fraction'] = [Q('1/4 = 3/12 (× 3)', '3/12', [
    W('9/12', 'Added, did not multiply', '4 and 8 more make 12, so added 8 to the top too: 1 + 8 = 9. We must multiply.', '4 × 3 = 12, so do × 3 on the top too.', [
        S('Look at the two bars', FR((1, 4, '1/4'), (9, 12, '9/12', 'r')), '“Is the blue part the same size as the red part?” (No)'),
        S('Multiply both by 3', EQ(1, 4, 3, 12, '× 3'), '“4 × **3** = 12. So 1 × **3** = 3.”'),
        S('Check with bars', FR((1, 4, '1/4'), (3, 12, '3/12', 'y')), '“The same size. **1/4 = 3/12**”')],
        ('1/3 = ?/12', '4/12', '10/12'), use=FS),
    W('1/12', 'Kept the top the same', 'Changed only the bottom. 1 of 12 parts is much smaller than 1 of 4 parts.', 'Multiply the top and the bottom by 3.', [
        S('Look at the two bars', FR((1, 4, '1/4'), (1, 12, '1/12', 'r')), '“Are they the same size?” (No) 1/12 is smaller.'),
        S('Cut each fourth in 3', FR((1, 4, '1/4'), (3, 12, '3/12', 'y')), '“1 fourth is now **3** small parts.”'),
        S('Write the × arrows', EQ(1, 4, 3, 12, '× 3'), '“× 3 on the top and × 3 on the bottom. **1/4 = 3/12**”')],
        ('1/3 = ?/12', '4/12', '1/12'), use=FS)])]

D['g4-find-fractions-equivalent-to-a-non-unit-fraction'] = [Q('3/4 = 6/8', '6/8', [
    W('7/8', 'Added 4 to both', '4 and 4 more make 8, so added 4 to the top too: 3 + 4 = 7.', '4 × 2 = 8, so 3 × 2 = 6.', [
        S('Look at the two bars', FR((3, 4, '3/4'), (7, 8, '7/8', 'r')), '“Are they the same size?” (No) 7/8 is more.'),
        S('Multiply both by 2', EQ(3, 4, 6, 8, '× 2'), '“4 × **2** = 8. So 3 × **2** = 6.”'),
        S('Check with bars', FR((3, 4, '3/4'), (6, 8, '6/8', 'y')), '“The same size. **3/4 = 6/8**”')],
        ('2/3 = ?/6', '4/6', '5/6'), use=FS),
    W('3/8', 'Kept the top the same', 'Changed only the bottom. 3 of 8 parts is half as much as 3 of 4 parts.', 'Multiply the top by 2 as well.', [
        S('Look at the two bars', FR((3, 4, '3/4'), (3, 8, '3/8', 'r')), '“Are they the same size?” (No) 3/8 is smaller.'),
        S('Cut each fourth in 2', FR((3, 4, '3/4'), (6, 8, '6/8', 'y')), '“3 fourths are now **6** eighths.”'),
        S('Write the × arrows', EQ(3, 4, 6, 8, '× 2'), '“× 2 on the top, × 2 on the bottom. **3/4 = 6/8**”')],
        ('2/3 = ?/6', '4/6', '2/6'), use=FS)], short='3/4 = ?/8'),
    Q('4/9 = 20/45', '20/45', [
    W('20/25', 'Added 16 to both', '4 and 16 more make 20, so added 16 to the bottom too: 9 + 16 = 25.', '4 × 5 = 20, so 9 × 5 = 45.', [
        S('Is it more than half?', FR((4, 9, '4/9'), (20, 25, '20/25', 'r')), '“4/9 is less than half. 20/25 is a lot more. Not equal.”'),
        S('Find the ×', EQ(4, 9, 20, '?', '× 5', '× ?'), '“4 × what is 20?” (**5**) The bottom gets × 5 too.'),
        S('Multiply the bottom', EQ(4, 9, 20, 45, '× 5'), '“9 × 5 = 45. **4/9 = 20/45**”')],
        ('3/5 = 12/?', '12/20', '12/14'), use=FS)], short='4/9 = 20/?')]

D['g4-recognise-equivalent-fractions'] = [Q('3/4 = 12/16. Both are × 4', 'Yes', [
    W('No', 'Added, did not multiply', 'Found + 9 on the top and + 12 on the bottom. They are not the same, so said No.', 'Look for ×, not for +.', [
        S('Look at the two bars', FR((3, 4, '3/4'), (12, 16, '12/16', 'y')), '“Are they the same size?” (Yes) So they are equivalent.'),
        S('Find the ×', EQ(3, 4, 12, 16, '× 4'), '“3 × **4** = 12. 4 × **4** = 16. The same × on both.”'),
        S('Decide', E('3/4 = 12/16', '**Yes**'), '“The top and the bottom are both × 4. Circle **Yes**.”')],
        ('Is 2/3 equivalent to 10/15?', 'Yes, × 5', 'No'), use=FS),
    W('12/16 is more', 'Thinks bigger numbers are more', '12 and 16 are bigger than 3 and 4. But the parts are smaller, so the size is the same.', 'More parts, but smaller parts.', [
        S('Look at 3/4', FR((3, 4, '3/4')), '“4 big parts. 3 are blue.”'),
        S('Cut each part in 4', FR((3, 4, '3/4'), (12, 16, '12/16')), '“Now 16 small parts. 12 are blue. Did the blue part grow?” (No)'),
        S('Find the ×', EQ(3, 4, 12, 16, '× 4'), '“4 times as many parts, 4 times as many blue. **Yes**, they are equivalent.”')],
        ('Is 2/3 equivalent to 10/15?', 'Yes', 'No, 10/15 is more'), use=FS)])]

D['g4-convert-improper-fractions-to-mixed-numbers'] = [Q('8/5 = 1 3/5', '1 3/5', [
    W('1 3/8', 'Changed the bottom number', 'Found 1 whole and 3 more, but wrote 8 on the bottom. The parts are still fifths.', 'The parts are fifths. Keep the 5.', [
        S('Count the parts in 1 whole', FR((5, 5, '5/5')), '“1 whole is cut in **5** parts. Each part is 1 fifth.”'),
        S('Look at 8 fifths', FR((8, 5)), '“1 whole is full. In the next one, 3 **fifths** are blue.”'),
        S('Write it', E('8/5 = **1 3/5**'), '“1 whole and 3 fifths. The bottom number stays **5**.”')],
        ('Convert 7/4 to a mixed number.', '1 3/4', '1 3/7'), use=FS),
    W('3/5', 'Forgot the whole', 'Wrote only the 3 fifths that are left: 8 − 5 = 3. The full bar is 1 whole.', '5 fifths make 1 whole. Write the 1.', [
        S('Show 8 fifths', FR((8, 5)), '“How many bars are full?” (**1**)'),
        S('Break apart 8 fifths', PW('8/5', '1', '3/5', hi=0), '“5 fifths is **1**. 3 fifths are left.”'),
        S('Write it', E('8/5 = **1 3/5**'), '“1 whole and 3 fifths is **1 3/5**.”')],
        ('Convert 7/4 to a mixed number.', '1 3/4', '3/4'), use=FS),
    W('1 2/5', 'Counted the white parts', 'Counted the 2 parts that are not blue. The fraction is the blue parts.', 'Count the blue parts: 6, 7, 8.', [
        S('Find the last bar', FR((3, 5, '', 'y')), '“How many are colored?” (**3**) The 2 white parts do not count.'),
        S('Count all the fifths', FR((8, 5)), '“1, 2, 3, 4, 5: 1 whole. 6, 7, 8: **3** more.”'),
        S('Write it', E('8/5 = **1 3/5**'), '“1 whole and 3 colored fifths is **1 3/5**.”')],
        ('Convert 7/4 to a mixed number.', '1 3/4', '1 1/4'), use=FS)])]

F94 = FC((4, 4), (4, 4), (1, 4))
D['g4-convert-mixed-numbers-to-improper-fractions'] = [Q('2 1/4 = 9/4', '9/4', [
    W('8/4', 'Forgot to add the 1', 'Changed only the 2 wholes: **2 × 4 = 8** fourths. The 1/4 is not counted.', '8 fourths and 1 more fourth is 9 fourths.', [
        S('Change the wholes', FC((4, 4, '4/4'), (4, 4, '4/4')), '“2 wholes are 4 + 4 = **8** fourths.”'),
        S('Add the 1 fourth', FC((4, 4, '4/4'), (4, 4, '4/4'), (1, 4, '1/4', 'y')), '“Do not forget the last one: 8 + 1 = **9** fourths.”'),
        S('Write it', E('8/4 + 1/4 = **9/4**'), '“**2 1/4 = 9/4**”')],
        ('Convert 3 1/2 to an improper fraction.', '7/2', '6/2'), use='fraction circles'),
    W('3/4', 'Added 2 and 1', 'Added the 2 wholes and the 1: 2 + 1 = 3. But a whole is 4 fourths, not 1 fourth.', '1 whole is 4 fourths.', [
        S('Look at 1 whole', FC((4, 4, '4/4')), '“How many fourths make 1 whole?” (**4**)'),
        S('Count all the fourths', F94, '“4, 8, and 1 more: **9** fourths. 3/4 is less than 1 whole.”'),
        S('Write it', E('4/4 + 4/4 + 1/4', '= **9/4**'), '“**2 1/4 = 9/4**”')],
        ('Convert 3 1/2 to an improper fraction.', '7/2', '4/2'), use='fraction circles'),
    W('9/12', 'Counted all the parts', 'Counted 9 blue parts of 12 parts in 3 circles. The bottom is the parts in **1** whole: 4.', 'The bottom number: how many parts in 1 whole.', [
        S('Look at 1 circle', FC((1, 4, '1/4')), '“1 circle has **4** parts. Each part is 1 fourth.”'),
        S('Count the fourths', F94, '“There are 9 blue parts. Each part is still 1 **fourth**.”'),
        S('Write it', E('9 fourths', '= **9/4**'), '“9 parts, and each is a fourth. **2 1/4 = 9/4**”')],
        ('Convert 3 1/2 to an improper fraction.', '7/2', '7/8'), show=0, use='fraction circles')])]

D['g4-compare-fractions-less-than-1'] = [Q('3/4 = 6/8, so 3/4 > 5/8', '6/8; >', [
    W('<', 'Compared only the tops', 'Saw 3 and 5 and picked 5/8.', 'Make the parts the same: eighths.', [
        S('Look at the two bars', FR((3, 4, '3/4'), (5, 8, '5/8', 'y')), '“Which colored part is longer?” (**3/4**) Fourths are bigger parts.'),
        S('Change 3/4 to eighths', EQ(3, 4, 6, 8, '× 2'), '“Now both are eighths: 6/8 and 5/8.”'),
        S('Compare', E('6/8 ((>)) 5/8', '3/4 ((>)) 5/8'), '“6 eighths is more than 5 eighths. **3/4** is greater.”')],
        ('1/2 and 3/8: write < or >.', '>', '<'), show=0, use=FS),
    W('3/8', 'Kept the top the same', 'Changed 3/4 to 3/8: only the bottom.', '4 × 2 = 8, so 3 × 2 = 6.', [
        S('Look at the two bars', FR((3, 4, '3/4'), (3, 8, '3/8', 'r')), '“Are they the same size?” (No)'),
        S('Multiply both by 2', EQ(3, 4, 6, 8, '× 2'), '“× 2 on the bottom, so × 2 on the top: **6**.”'),
        S('Compare the eighths', FR((6, 8, '6/8'), (5, 8, '5/8', 'y')), '“3/4 is 6/8. 6/8 > 5/8, so **3/4 > 5/8**.”')],
        ('1/2 = ?/8', '4/8', '1/8'), use=FS)], short='3/4 and 5/8'),
    Q('3/10 > 3/23', '>', [
    W('<', 'Thinks 23 is more than 10', 'Saw 23 and 10 and picked 3/23.', 'More parts: smaller parts.', [
        S('Look at 1 part', FR((1, 10, '1/10'), (1, 23, '1/23', 'y')), '“Which part is bigger?” (1/10) 23 parts are very small.'),
        S('Take 3 parts of each', FR((3, 10, '3/10'), (3, 23, '3/23', 'y')), '“3 big parts or 3 small parts. Which is more?” (**3/10**)'),
        S('Write the sign', E('3/10 ((>)) 3/23'), '“The tops are the same. Bigger parts win: **3/10** is greater.”')],
        ('2/5 and 2/9: write < or >.', '>', '<'), use=FS),
    W('=', 'Looked only at the tops', 'Saw 3 and 3 and wrote =.', 'Same tops: compare the parts.', [
        S('Take 3 parts of each', FR((3, 10, '3/10'), (3, 23, '3/23', 'y')), '“3 parts and 3 parts. Are they the same length?” (No)'),
        S('Look at 1 part', FR((1, 10, '1/10'), (1, 23, '1/23', 'y')), '“1 whole in 10 parts or in 23 parts. **Tenths** are bigger.”'),
        S('Write the sign', E('3/10 ((>)) 3/23'), '“3 bigger parts is more. **3/10** is greater.”')],
        ('2/5 and 2/9: write <, > or =.', '>', '='), show=0, use=FS)], short='3/10 and 3/23')]
