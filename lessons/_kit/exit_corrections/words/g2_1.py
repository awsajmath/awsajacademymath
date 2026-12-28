"""Grade 2: numbers to 1,000, number lines, length, money and time."""
from kit import *

D = {}
RULER, CLOCK, COINS = 'a ruler', 'a paper clock', 'play money'


# ---------------------------------------------------------------- pictures only this file uses
def lines_dots(t, o):
    """Tens as lines and ones as dots, the way students draw a number."""
    s = ''.join(f'<path d="M{14 + i * 24} 8V108" stroke="#1F4E8C" stroke-width="6" stroke-linecap="round"/>' for i in range(t)); x = 14 + t * 24 + 10
    s += ''.join(f'<circle cx="{x + i // 5 * 24}" cy="{16 + i % 5 * 21}" r="7.5" fill="#F6C96A" stroke="#1A1614" stroke-width="2"/>' for i in range(o))
    return SV(x + (o + 4) // 5 * 24, 116, s)


def counters(h, t, o, hi=None):
    """The place value chart with 100, 10 and 1 counters."""
    s = ''
    for k, (n, name, v, c) in enumerate(((h, 'Hundreds', 100, '#8DBB8F'), (t, 'Tens', 10, '#F6C96A'), (o, 'Ones', 1, '#E58A84'))):
        x = 3 + k * 98
        s += f'<rect x="{x}" y="3" width="98" height="196" fill="{"#FFF1C9" if hi == k else "#fff"}" stroke="#1A1614" stroke-width="2.5"/><text x="{x + 49}" y="24" font-size="17" text-anchor="middle" font-family="Andika,Lexend,sans-serif" font-weight="700" fill="#1A1614">{name}</text>'
        for i in range(n):
            cx, cy = x + (49 if n <= 5 else 31 + i // 5 * 36), 48 + i % 5 * 33
            s += f'<circle cx="{cx}" cy="{cy}" r="15" fill="{c}" stroke="#1A1614" stroke-width="1.8"/><text x="{cx}" y="{cy + 5}" font-size="{12 if v == 100 else 15}" text-anchor="middle" font-family="Andika,Lexend,sans-serif" font-weight="700" fill="#1A1614">{v}</text>'
    return SV(300, 202, s + '<path d="M3 31H297" stroke="#1A1614" stroke-width="2"/>')


def day(*marks):
    """One day in a line: a.m. is midnight to noon, p.m. is noon to midnight. marks = (hour 0 to 24, word)."""
    t = lambda x, y, w, z, c='#1A1614', a='middle': f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="{a}" font-family="Andika,Lexend,sans-serif" font-weight="700" fill="{c}">{w}</text>'
    s = '<rect x="5" y="62" width="150" height="46" fill="#F6C96A" stroke="#1A1614" stroke-width="2.5"/><rect x="155" y="62" width="150" height="46" fill="#7A9AC2" stroke="#1A1614" stroke-width="2.5"/>'
    s += t(80, 93, 'a.m.', 24) + t(230, 93, 'p.m.', 24) + t(5, 130, 'midnight', 16, a='start') + t(155, 130, 'noon', 16) + t(305, 130, 'midnight', 16, a='end')
    for h, w in marks:
        x = 5 + h * 12.5
        s += f'<path d="M{x} 30V50" stroke="#C62828" stroke-width="4"/><path d="M{x} 60l-7 -13h14Z" fill="#C62828"/>' + t(x, 22, w, 18, '#C62828')
    return SV(310, 136, s)


# ---------------------------------------------------------------- numbers to 1,000
D['g2-represent-numbers-to-100'] = [Q('Draw 52: 5 lines and 2 dots', '5 lines, 2 dots', [
    W('7 dots', 'Drew every digit with dots', 'Drew 5 dots and 2 dots. That shows 7. The 5 in 52 is 5 **tens**, so it needs lines.', 'A line is 1 ten. A dot is 1 one.', [
        S('Make 52', B(52), '“How many tens? **5**. How many ones? **2**.”'), S('Say what we draw', MM((lines_dots(1, 0), '1 ten'), (lines_dots(0, 1), '1 one')), '“A line is 10. A dot is 1.”'),
        S('Draw 52', lines_dots(5, 2), '“10, 20, 30, 40, 50, 51, **52**. 5 lines and 2 dots.”')], ('Draw 34 with lines and dots.', '3 lines, 4 dots', '7 dots'), use=BLOCKS),
    W('52 dots', 'Drew only ones', 'Drew 52 dots and no lines. The total is right, but the tens do not show.', 'Ring 10 dots. Draw 1 line for them.', [
        S('Look at 10 dots', MM((lines_dots(0, 10), '10 ones'), (lines_dots(1, 0), '1 ten')), '“10 dots are the same as 1 line.”'), S('Make 52 with tens', B(52), '“I use tens first: 10, 20, 30, 40, **50**.”'),
        S('Draw 52', lines_dots(5, 2), '“**5 lines** and **2 dots**. Now I can see 52 fast.”')], ('Draw 34 with lines and dots.', '3 lines, 4 dots', '34 dots'), show=0, use=BLOCKS)], short='Draw 52'),
    Q('6 tens and 7 ones = 67', '67', [
    W('76', 'Wrote the ones first', 'Wrote the ones digit first. 76 is 7 tens and 6 ones.', 'Tens on the left. Ones on the right.', [
        S('Make 6 tens and 7 ones', B(67), '“Point to the tens. Point to the ones.”'), S('Write the tens first', V(['6', '7'], hi=0), '“**6** tens go on the left. **7** ones go on the right.”'),
        S('Read and check', E('60 + 7 = **67**'), '“Sixty and seven. The number is **67**.”')], ('Write the number: 3 tens and 8 ones.', '38', '83'), use=BLOCKS),
    W('13', 'Added the digits', 'Added the digits: **6 + 7 = 13**. But the 6 is 6 tens, not 6 ones.', '6 tens is 60. Count in tens first.', [
        S('Make 6 tens and 7 ones', B(67), '“Is this only 13? No. We have 6 **tens**.”'), S('Count the tens in 10s', B(60), '“10, 20, 30, 40, 50, **60**.”'),
        S('Count on the ones', B(67), '“60 ... 61, 62, 63, 64, 65, 66, **67**.”')], ('Write the number: 3 tens and 8 ones.', '38', '11'), use=BLOCKS)], short='6 tens and 7 ones')]

D['g2-partition-numbers-to-100'] = [Q('67 = 60 + 7', '60 + 7', [
    W('6 + 7', 'Wrote the digits', 'Wrote the digits, not what they are worth. **6 + 7 = 13**, not 67.', 'The 6 is 6 tens. 6 tens is 60.', [
        S('Make 67', B(67), '“67 has **6 tens** and **7 ones**.”'), S('Count the tens', B(60), '“10, 20, 30, 40, 50, 60. 6 tens is **60**.”'),
        S('Write the parts', PW(67, 60, 7), '“**67 = 60 + 7**”')], ('Break apart 48: 48 = ? + 8', '40', '4'), use=BLOCKS)], short='67 = ? + ?'),
    Q('67 = 50 + 17', '17', [
    W('7', 'Kept the old ones', 'Kept the 7 from 60 + 7. But **50 + 7 = 57**, not 67. 1 ten is lost.', 'Move 1 ten to the ones: 10 + 7 = 17.', [
        S('Make 67', B(67), '“67 is 6 tens and 7 ones.”'), S('Move 1 ten', MM((B(50), '50'), (B(17, n={'t': 1}), '10 + 7')), '“I keep 50. The other ten goes with the 7 ones.”'),
        S('Write the new parts', PW(67, 50, 17), '“10 + 7 = 17. **67 = 50 + 17**”')], ('48 = 30 + ?', '18', '8'), use=BLOCKS),
    W('10', 'Forgot the 7 ones', 'Moved the 1 ten but forgot the 7 ones. **50 + 10 = 60**, not 67.', 'The other part has 1 ten and 7 ones.', [
        S('Make 67', B(67), '“I take 5 tens away for the 50. What is left?”'), S('Look at what is left', B(17), '“1 ten **and** 7 ones. That is **17**.”'),
        S('Check the total', PW(67, 50, 17, hi=1), '“50 + 7 = 57. 57 + 10 = 67. So **67 = 50 + 17**”')], ('48 = 30 + ?', '18', '10'), use=BLOCKS)], short='67 = 50 + ?')]

D['g2-hundreds'] = [Q('100 = 10 tens', '10', [
    W('1', 'Saw 1 hundred', 'Wrote 1 because 100 is **1 hundred**. The question asks for tens.', 'Build 1 hundred with tens. Count the tens.', [
        S('Show 1 hundred', B(100), '“This is 1 hundred. How many **tens** are in it?”'), S('Cover it with tens', B((0, 10, 0)), '“1, 2, 3, 4, 5, 6, 7, 8, 9, **10** tens.”'),
        S('Say it', E('100 = **10** tens'), '“1 hundred is the same as **10 tens**.”')], ('200 = ? tens', '20', '2'), use=BLOCKS)], short='100 = ? tens'),
    Q('600 = 60 tens', '60', [
    W('6', 'Counted hundreds', 'Wrote 6 because 600 is 6 **hundreds**. 6 tens is only 60.', 'Each hundred is 10 tens. Count in 10s.', [
        S('6 tens or 6 hundreds?', MM((B(60), '6 tens = 60'), (B(600), '600')), '“Are they the same? No. 600 is much more.”'), S('Open 1 hundred', B((0, 10, 0)), '“1 hundred is **10 tens**.”'),
        S('Count for 6 hundreds', TB(['Hundreds', 1, 2, 3, 4, 5, 6], ['Tens', 10, 20, 30, 40, 50, 60], hi=[(1, 6)]), '“10, 20, 30, 40, 50, **60**. 600 = **60 tens**.”')], ('400 = ? tens', '40', '4'), show=2, use=BLOCKS),
    W('16', 'Added 10 and 6', 'Knew 100 is 10 tens, then added 6: **10 + 6 = 16**. But **every** hundred has 10 tens.', 'Every hundred has 10 tens: 6 groups of 10.', [
        S('Show 600', B(600), '“How many hundreds? **6**.”'), S('Give each hundred 10 tens', BM([(1, '10'), (1, '10'), (1, '10'), (1, '10'), (1, '10'), (1, '10')], top='6 hundreds'), '“Each hundred is 10 tens. I have 6 of them.”'),
        S('Count in 10s', E('6 × 10 = **60**'), '“10, 20, 30, 40, 50, **60** tens.”')], ('400 = ? tens', '40', '14'), use=BLOCKS)], short='600 = ? tens')]

D['g2-represent-numbers-to-1000'] = [Q('2 hundreds 5 tens 8 ones = 258', '258', [
    W('15', 'Counted the pieces', 'Counted every block as 1: **2 + 5 + 8 = 15**. The blocks are not worth the same.', 'Count hundreds, then tens, then ones.', [
        S('Ask what each block is worth', MM((B(100), '100'), (B(10), '10'), (B(1), '1')), '“This is 100. This is 10. This is 1.”'), S('Count the hundreds first', B(258), '“100, 200 ... 210, 220, 230, 240, 250 ... then 8 ones.”'),
        S('Write the number', V(['2', '5', '8']), '“2 hundreds, 5 tens, 8 ones. **258**”')], ('Show 1 hundred, 4 tens and 3 ones. What number is it?', '143', '8'), use=BLOCKS),
    W('285', 'Swapped tens and ones', 'Wrote 8 in the tens place and 5 in the ones place.', 'Hundreds, tens, ones: always in this order.', [
        S('Make the number', B(258), '“How many tens? **5**. How many ones? **8**.”'), S('Put each digit in its place', V(['2', '5', '8'], hi=1), '“The **5** goes under Tens. The 8 goes under Ones.”'),
        S('Read it', E('200 + 50 + 8 = **258**'), '“Two hundred fifty-eight.”')], ('Show 1 hundred, 4 tens and 3 ones. What number is it?', '143', '134'), use=BLOCKS),
    W('200508', 'Wrote each part in full', 'Wrote 200, 50 and 8 next to each other. Each place holds only one digit.', 'One digit for each place: 2, 5, 8.', [
        S('Say the parts', B(258), '“200 and 50 and 8.”'), S('Put the parts together', C(200, ' 50', '+'), '“200 + 50 = 250. Then I add 8.”'),
        S('Write one digit in each place', V(['2', '5', '8']), '“2 hundreds, 5 tens, 8 ones. **258**”')], ('Show 1 hundred, 4 tens and 3 ones. What number is it?', '143', '100403'), show=2, use=BLOCKS)])]

D['g2-partition-numbers-to-1000'] = [Q('518 = 500 + 10 + 8', '500 + 10 + 8', [
    W('500 + 1 + 8', 'Wrote 1, not 1 ten', 'Wrote the digit 1. But the 1 is 1 **ten**. **500 + 1 + 8 = 509**, not 518.', 'The 1 is in the tens place. It is worth 10.', [
        S('Make 518', B(518), '“5 hundreds, 1 ten, 8 ones.”'), S('Point to the 1', V(['5', '1', '8'], hi=1), '“The 1 is under Tens. 1 ten is **10**.”'),
        S('Write what each digit is worth', PW(518, 500, 10, 8), '“**518 = 500 + 10 + 8**”')], ('Break apart 316: 316 = 300 + ? + 6', '10', '1'), use=BLOCKS),
    W('5 + 1 + 8', 'Wrote the digits', 'Wrote the digits, not what they are worth. **5 + 1 + 8 = 14**, not 518.', 'Say the value: 500, 10, 8.', [
        S('Make 518', B(518), '“Is this only 14? No. These 5 are **hundreds**.”'), S('Say what each part is worth', MM((B(500), '500'), (B(10), '10'), (B(8), '8')), '“5 hundreds is 500. 1 ten is 10. 8 ones is 8.”'),
        S('Write the parts', E('518 = **500 + 10 + 8**'), '“500 and 10 and 8 make 518.”')], ('Break apart 316.', '300 + 10 + 6', '3 + 1 + 6'), use=BLOCKS),
    W('500 + 80 + 1', 'Swapped tens and ones', 'Gave the 8 to the tens and the 1 to the ones. **500 + 80 + 1 = 581**, not 518.', '1 ten is 10. 8 ones is 8.', [
        S('Make 518', B(518), '“Touch the long block. How many? Only **1**.”'), S('Put the digits in the chart', V(['5', '1', '8'], hi=1), '“1 is under Tens. 8 is under Ones.”'),
        S('Write the parts', PW(518, 500, 10, 8), '“1 ten is 10. 8 ones is 8. **518 = 500 + 10 + 8**”')], ('Break apart 316.', '300 + 10 + 6', '300 + 60 + 1'), use=BLOCKS)])]

D['g2-flexible-partitioning-of-numbers-to-1000'] = [Q('345 = 100 + 240 + 5', '240', [
    W('140', 'Moved only 1 hundred', 'Moved 1 hundred to the tens, not 2. **100 + 140 + 5 = 245**, not 345.', '1 hundred stays. 2 hundreds must move.', [
        S('Make 345', B(345), '“345 has **3** hundreds.”'), S('Keep 1 hundred', B(345, n={'h': 2}), '“1 blue hundred stays. **2** yellow hundreds go with the 4 tens.”'),
        S('Write the part', E('200 + 40 = **240**', '345 = 100 + **240** + 5'), '“2 hundreds and 4 tens is **240**.”')], ('463 = 100 + ? + 3', '360', '160'), use=BLOCKS),
    W('245', 'Counted the 5 two times', 'Took 100 away: **345 − 100 = 245**. But the 5 is there already.', 'The 5 has its own place. Do not count it again.', [
        S('Take 100 from 345', B(345, x={'h': 1}), '“245 is left. But look at the question.”'), S('Put the 5 in its place', PW(345, 100, '?', 5, hi=2), '“The 5 ones have their own place.”'),
        S('Write the part', E('100 + **240** + 5 = 345'), '“2 hundreds and 4 tens is **240**.”')], ('463 = 100 + ? + 3', '360', '363'), use=BLOCKS)], short='345 = 100 + ? + 5'),
    Q('400 + 50 + 4 = 300 + 150 + 4 is true', 'True', [
    W('False', 'Different parts, so false', 'Saw different numbers and said false. Did not add each side.', 'Add each side. Are the totals the same?', [
        S('Make 400 + 50 + 4', B(454), '“4 hundreds, 5 tens, 4 ones. This is **454**.”'), S('Move 1 hundred to the tens', B(454, n={'h': 1}), '“3 blue hundreds. The yellow one goes with the 5 tens. Nothing is lost.”'),
        S('Add each side', E('400 + 50 + 4 = **454**', '300 + 150 + 4 = **454**'), '“Both make 454. It is **True**.”')], ('True or False? 520 = 400 + 120', 'True', 'False'), use=BLOCKS)], short='True or False?')]

D['g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form'] = [Q('2 tens = 20', '20', [
    W('2', 'Wrote how many tens', 'Wrote how many tens, not what they are worth. 2 tens are worth 20.', 'Count 2 tens: 10, 20.', [
        S('Make 325', B(325), '“Find the 2 tens.”'), S('Count the 2 tens', B(20), '“10, **20**.”'),
        S('Say what each digit is worth', TB(['3 hundreds', '2 tens', '5 ones'], ['300', '20', '5'], h=1, hi=[(1, 1)]), '“2 tens = **20**.”')], ('4 tens = ?', '40', '4'), use=BLOCKS)], short='2 tens = ?'),
    Q('359 = 300 + 50 + 9', '300 + 50 + 9', [
    W('3 + 5 + 9', 'Wrote the digits', 'Wrote the digits, not what they are worth. **3 + 5 + 9 = 17**, not 359.', '3 is 300. 5 is 50. 9 is 9.', [
        S('Put 359 in the chart', V(['3', '5', '9']), '“3 hundreds, 5 tens, 9 ones.”'), S('Say what each part is worth', MM((B(300), '300'), (B(50), '50'), (B(9), '9')), '“3 hundreds is **300**. 5 tens is **50**.”'),
        S('Write it', E('359 =', '**300 + 50 + 9**'), '“300 and 50 and 9 make 359.”')], ('Write 246 in expanded form.', '200 + 40 + 6', '2 + 4 + 6'), use=BLOCKS)], short='359 = ? + ? + ?'),
    Q('359 in words', 'three hundred fifty-nine', [
    W('No “hundred”', 'Wrote three fifty-nine', 'Wrote “three fifty-nine”. The 3 is in the hundreds place, so we say “hundred”.', 'Say the digit, then its place: three hundred.', [
        S('Make 359', B(359), '“How many hundreds? **Three hundred**.”'), S('Read each part', TB(['300', 'three hundred'], ['50', 'fifty'], ['9', 'nine'], hi=[(0, 1)]), '“300 is **three hundred**. 50 is fifty. 9 is nine.”'),
        S('Put the words together', E('359', '**three hundred fifty-nine**'), '“Three hundred fifty-nine.”')], ('Write 246 in words.', 'two hundred forty-six', 'two forty-six'), use=BLOCKS)], short='359 in words')]

D['g2-hundreds-tens-and-ones'] = [Q('5 hundreds 2 tens 8 ones = 528', '528', [
    W('15', 'Counted the counters', 'Counted every counter as 1: **5 + 2 + 8 = 15**. A green counter is 100, not 1.', 'Read the number on the counter.', [
        S('Read the counters', counters(1, 1, 1), '“This one is 100. This one is 10. This one is 1.”'), S('Count each column', counters(5, 2, 8, hi=0), '“100, 200, 300, 400, **500**. Then 510, **520**. Then 8 more.”'),
        S('Write the number', V(['5', '2', '8']), '“5 hundreds, 2 tens, 8 ones. **528**”')], ('Draw 3 hundreds, 1 ten and 4 ones counters. What number?', '314', '8'), use='place value counters'),
    W('582', 'Swapped tens and ones', 'Wrote the 8 before the 2. The tens come before the ones.', 'Write in the same order as the chart.', [
        S('Count the tens column', counters(5, 2, 8, hi=1), '“How many tens? Only **2**.”'), S('Write under each heading', V(['5', '2', '8'], hi=1), '“5, then **2**, then 8. The same order as the chart.”'),
        S('Check with blocks', B(528), '“Five hundred twenty-eight. **528**”')], ('Draw 3 hundreds, 1 ten and 4 ones counters. What number?', '314', '341'), use='place value counters'),
    W('500 hundreds', 'Wrote 500, not 5', 'Counted 100, 200, 300, 400, 500 and wrote 500. The question asks **how many** hundreds.', 'How many counters? 5 hundreds.', [
        S('Touch the hundreds', counters(5, 2, 8, hi=0), '“How many counters are here? 1, 2, 3, 4, **5**.”'), S('Say both ways', E('**5** hundreds = 500'), '“5 hundreds. They are worth 500.”'),
        S('Write one digit in each place', V(['5', '2', '8'], hi=0), '“**5** hundreds, 2 tens, 8 ones. **528**”')], ('Draw 3 hundreds counters. Say: ? hundreds.', '3', '300'), show=0, use='place value counters')])]

D['g2-find-1-10-or-100-more-or-less'] = [Q('10 less than 109 is 99', '99', [
    W('9', 'Took away 1 hundred', 'Took away 1 hundred, not 1 ten: **109 − 100 = 9**.', 'No tens? Exchange 1 hundred for 10 tens.', [
        S('Make 109', B(109), '“I need to take 1 **ten**. I see 0 tens.”'), S('Exchange 1 hundred', B((0, 10, 9), n={'t': 10}, g={'h': 1}), '“1 hundred is 10 tens. Now I can take a ten.”'),
        S('Take away 1 ten', B((0, 10, 9), n={'t': 10}, x={'t': 1}), '“9 tens and 9 ones are left. **99**”')], ('10 less than 204 is', '194', '104'), use=BLOCKS),
    W('119', 'Found 10 more', 'Added 10: **109 + 10 = 119**. “Less” means the number gets smaller.', '“Less” means go back.', [
        S('Say the word “less”', E('10 ((less))'), '“Less: the number gets **smaller**.”'), S('Go back on the line', L(99, (109, 99, '− 10')), '“I go back 10. I pass 100.”'),
        S('See it in the chart', HC(90, 109, hi=[99, 109]), '“10 less is 1 row up. 10 less than 109 is **99**.”')], ('10 less than 204 is', '194', '214'))], short='10 less than 109'),
    Q('698 is 1 less than 699 (the ones change)', '698', [
    W('689', 'Took away 1 ten', 'Took 1 from the tens: **699 − 10 = 689**. Then the tens circle is wrong too.', '1 less changes the ones, not the tens.', [
        S('Make 699', B(699, x={'o': 1}), '“1 less: take away **1 one**.”'), S('Find the ones', V(['6', '9', '9'], ['', '', '− 1'], hi=2), '“The ones are on the right: 9 − 1 = **8**.”'),
        S('Read the new number', V(['6', '9', '8'], hi=2), '“**698**. The **ones** changed.”')], ('1 less than 477 is', '476', '467'), use=BLOCKS),
    W('700', 'Found 1 more', 'Added 1: **699 + 1 = 700**. “Less” means the number gets smaller.', '1 less is the number **before** 699.', [
        S('Say the word “less”', E('1 ((less))'), '“Less: I go **back**.”'), S('Go back 1 on the line', NL(697, 701, 1, m=[(698, '1 less', 'r')]), '“Start at 699. Go back 1. I land on **698**.”'),
        S('Look at the digits', V(['6', '9', '9'], ['6', '9', '8'], hi=2), '“**698** is 1 less than 699. The ones changed.”')], ('1 less than 477 is', '476', '478'))], short='1 less than 699')]

D['g2-compare-numbers-to-1000'] = [Q('538 < 583', '<', [
    W('>', 'Compared the ones', 'Looked at the ones: 8 is more than 3. But the tens come first.', 'Compare hundreds, then tens. Stop there.', [
        S('Compare the hundreds', V(['5', '3', '8'], ['5', '8', '3'], hi=0), '“5 and 5. The same. Look at the next place.”'), S('Compare the tens', V(['5', '3', '8'], ['5', '8', '3'], hi=1), '“3 tens is less than 8 tens. **Stop here.**”'),
        S('Write the sign', E('538 ((<)) 583'), '“538 is less than 583. **538 < 583**”')], ('Write <, > or =.  627 ? 672', '<', '>'), use=BLOCKS),
    W('=', 'Saw the same digits', 'Both numbers have a 5, a 3 and an 8. But the digits are in different places.', 'The place of a digit changes its value.', [
        S('Put both in the chart', V(['5', '3', '8'], ['5', '8', '3'], hi=1), '“The same digits. But are they in the same places? No.”'), S('Show the tens', MM((B(30), '3 tens'), (B(80), '8 tens')), '“538 has 3 tens. 583 has **8 tens**. That is more.”'),
        S('Write the sign', E('538 ((<)) 583'), '“538 is less. **538 < 583**”')], ('Write <, > or =.  627 ? 672', '<', '='), use=BLOCKS)], short='538 ? 583'),
    Q('540 and 454 are greater than 450', '540 and 454', [
    W('Only 540', 'Missed 454', 'Circled only the biggest number. 454 is also greater than 450, by 4.', 'Check every number, also the close ones.', [
        S('Put 450 on the line', NL(400, 550, 50, m=[(450, '450', 'r')]), '“Every number to the right of 450 is greater.”'), S('Compare 454 and 450', V(['4', '5', '4'], ['4', '5', '0'], hi=2), '“4 and 4. 5 and 5. **4 ones** is more than 0 ones.”'),
        S('Check all 4 numbers', TB(['405', 'no'], ['540', 'yes'], ['454', 'yes'], ['445', 'no'], hi=[(1, None), (2, None)]), '“**540 and 454** are greater than 450.”')], ('Which are greater than 320?  302, 410, 325', '410 and 325', '410'), use=BLOCKS),
    W('445 too', 'Looked at the ones of 445', 'Circled 445 because 5 ones is more than 0 ones. But 445 has only 4 tens.', 'Compare the tens before the ones.', [
        S('Compare the tens', V(['4', '4', '5'], ['4', '5', '0'], hi=1), '“4 tens is less than 5 tens. **Stop here.**”'), S('Find both on the line', NL(440, 460, 10, m=[(445, '445'), (450, ' ', 'r'), (454, '454')]), '“445 is before 450. 454 is after 450.”'),
        S('Check all 4 numbers', TB(['405', 'no'], ['540', 'yes'], ['454', 'yes'], ['445', 'no'], hi=[(1, None), (2, None)]), '“**540 and 454** are greater than 450.”')], ('Which are greater than 320?  410, 325, 319', '410 and 325', 'All 3'), use=BLOCKS)], short='Greater than 450')]

_order = 'Order 261, 627, 208, 253. Smallest first.'
D['g2-order-numbers-to-1000'] = [Q('405, 412, 429, 718', '405, 412, 429, 718', [
    W('412 first', 'Ordered by the ones', 'Wrote 412, 405, 718, 429. Looked only at the last digit: 2, 5, 8, 9. The hundreds come first.', 'Compare hundreds, then tens, then ones.', [
        S('Look at the hundreds', TB(['H', 'T', 'O'], [4, 1, 2], [7, 1, 8], [4, 2, 9], [4, 0, 5], h=1, hi=[(None, 0)]), '“4, 7, 4, 4. **718** has the most hundreds. It goes last.”'),
        S('Look at the tens', TB(['H', 'T', 'O'], [4, 0, 5], [4, 1, 2], [4, 2, 9], h=1, hi=[(None, 1)]), '“The hundreds are the same. Tens: **0, 1, 2**.”'),
        S('Write the order', E('**405, 412, 429, 718**'), '“405 is smallest. 718 is greatest.”')], (_order, '208, 253, 261, 627', '261, 253, 627, 208'), use=BLOCKS),
    W('718 first', 'Started with the greatest', 'Wrote 718, 429, 412, 405. This goes from greatest to smallest. The question starts with the smallest.', 'Find the smallest first. Write it on the left.', [
        S('Circle the first word', E('((smallest))', 'to greatest'), '“Which number do I write first? The **smallest**.”'), S('Put them on the line', NL(400, 750, 50, t=[(400, '400'), (500, '500'), (600, '600'), (700, '700')], m=[(405, '405', 'r'), (718, '718')]), '“405 is on the left. It is the smallest.”'),
        S('Write from left to right', E('**405, 412, 429, 718**'), '“The numbers get bigger.”')], (_order, '208, 253, 261, 627', '627, 261, 253, 208'), show=0),
    W('405 after 429', 'Read 405 as 450', 'Wrote 412, 429, 405, 718. Read 405 as 450. The 0 in the middle means **no tens**.', '405 has 0 tens, so it comes first.', [
        S('Make 405 and 412', MM((B(405), '405'), (B(412), '412')), '“405 has **0 tens**. 412 has 1 ten.”'), S('Compare the tens', TB(['H', 'T', 'O'], [4, 0, 5], [4, 1, 2], [4, 2, 9], h=1, hi=[(None, 1)]), '“0 tens, 1 ten, 2 tens. 405 is the smallest.”'),
        S('Write the order', E('**405, 412, 429, 718**'), '“**405** comes first.”')], (_order, '208, 253, 261, 627', '253, 261, 208, 627'), use=BLOCKS)])]

D['g2-count-in-50s'] = [Q('50, 100, 150, 200, 250, 300, 350, 400, 450', '100, 250, 300, 400', [
    W('210 after 200', 'Added 10', 'Added 10, not 50: **200 + 10 = 210**.', '50 is 5 tens. Jump 50 each time.', [
        S('Show one jump of 50', B(50), '“50 is **5 tens**, not 1 ten.”'), S('Jump 50 from 200', L(250, (200, 210, '+ 10'), (210, 250, '+ 40')), '“10 only takes me to 210. I need 40 more. **250**”'),
        S('Fill in the track', TB([150, 200, 250, 300, 350, 400], hi=[(0, 2), (0, 3), (0, 5)]), '“200, **250**, **300**, 350, **400**.”')], ('Count in 50s: 500, 550, ?', '600', '560'), use=BLOCKS),
    W('300 after 200', 'Counted in 100s', 'Added 100, not 50: **200 + 100 = 300**. It missed 250.', '2 jumps of 50 make 100. Do not miss one.', [
        S('Show 50 and 50', MM((B(50), '50'), (B(50), '50')), '“50 and 50 make 100. That is **2** jumps.”'), S('Jump 50 from 200', L(300, (200, 250, '+ 50'), (250, 300, '+ 50')), '“200, **250**, 300. I say 250 first.”'),
        S('Fill in the track', TB([150, 200, 250, 300, 350, 400], hi=[(0, 2), (0, 3), (0, 5)]), '“200, **250**, **300**, 350, **400**.”')], ('Count in 50s: 500, 550, ?', '600', '650'), use=BLOCKS)])]

_l5 = [(i * 10, i * 10 + 10, str(i + 1)) for i in range(5)]
_ends = [(0, '0'), (50, '50')]
_c5 = 'A line goes from 0 to 100 with 5 intervals. What is each worth?'
D['g2-number-line-to-100'] = [Q('0 to 50 with 5 intervals: each is worth 10', '10', [
    W('5', 'Counted the intervals', 'Wrote how many intervals there are. The question asks how much **each** one is worth.', 'Share 50 into 5 equal jumps.', [
        S('Count the intervals', NL(0, 50, 10, t=_ends, j=_l5), '“There are **5** jumps. How big is each jump?”'), S('Try jumps of 5', E('5, 10, 15, 20, **25**'), '“5 jumps of 5 stop at 25. I need 50. Try 10.”'),
        S('Jump in 10s', NL(0, 50, 10, j=[(i * 10, i * 10 + 10, '10') for i in range(5)]), '“10, 20, 30, 40, 50. Each interval is worth **10**.”')], (_c5, '20', '5'), show=2),
    W('6', 'Counted the marks', 'Counted the marks: there are 6. An interval is the **space** between 2 marks.', 'Count the spaces, not the marks.', [
        S('Show one interval', NL(0, 50, 10, t=_ends, j=[(0, 10, '1')]), '“An interval goes from one mark to the next.”'), S('Count the intervals', NL(0, 50, 10, t=_ends, j=_l5), '“1, 2, 3, 4, **5** intervals.”'),
        S('Find what each is worth', E('5 × **10** = 50'), '“5 jumps of 10 make 50. Each is worth **10**.”')], (_c5, '20', '6')),
    W('50', 'Used the whole line', 'Wrote the end of the line. 50 is all 5 intervals together.', '50 is the whole line. Share it into 5.', [
        S('Show the whole', BM([(50, '50')], [(10, '?'), (10, '?'), (10, '?'), (10, '?'), (10, '?')]), '“50 is the whole line. We cut it into 5 equal parts.”'), S('Fill each part', BM([(50, '50')], [(10, '10'), (10, '10'), (10, '10'), (10, '10'), (10, '10')]), '“10, 20, 30, 40, 50. Each part is **10**.”'),
        S('Write the numbers', NL(0, 50, 10), '“The line counts up in 10s. Each interval is worth **10**.”')], (_c5, '20', '100'))])]

_k = [(i * 100, i * 100 + 100, str(i + 1)) for i in range(10)]
_e1 = [(0, '0'), (500, ' ' * 52), (1000, '1,000')]   # the spaces make the numbers smaller: 1,000 is cut at the end of the line when it is big
_c2 = 'A line goes from 600 to 800. The arrow is in the middle. What number?'
D['g2-number-line-to-1000'] = [Q('0 to 1,000 with 10 intervals: each is 100', '100', [
    W('10', 'Counted the intervals', 'Wrote how many intervals there are: 10. Each one is worth 1,000 ÷ 10.', '10 jumps of 100 make 1,000.', [
        S('Count the intervals', NL(0, 1000, 100, t=_e1, j=_k), '“There are **10** jumps from 0 to 1,000.”'), S('Try jumps of 10', NL(0, 100, 10), '“10 jumps of 10 stop at 100. That is not 1,000.”'),
        S('Jump in 100s', NL(0, 1000, 100, t=[(0, '0'), (200, '200'), (400, '400'), (600, '600'), (800, '800'), (900, ' ' * 3), (1000, '1,000')]), '“100, 200, 300 ... 1,000. Each interval is **100**.”')], ('A line goes from 0 to 500 with 5 intervals. What is each worth?', '100', '5'), show=2)], short='Each interval is ?'),
    Q('The middle of 200 and 400 is 300', '300', [
    W('201', 'Wrote the next number', 'Counted on by 1 from 200. But one mark here is not worth 1.', 'Look at both ends first: 200 and 400.', [
        S('Read both ends', NL(200, 400, 100, t=[(200, '200'), (400, '400')], m=[(300, '?', 'r')]), '“It starts at 200 and ends at 400. The arrow is in the **middle**.”'), S('Find 201', NL(200, 400, 100, t=[(200, '200'), (400, '400')], m=[(201, '201')]), '“201 is here, next to 200. It is not in the middle.”'),
        S('Count in 100s', L(300, (200, 300, '+ 100'), (300, 400, '+ 100')), '“200, **300**, 400. The number is **300**.”')], (_c2, '700', '601')),
    W('250', 'Thought half is 50', 'Added 50: **200 + 50 = 250**. 250 is halfway to 300, not to 400.', 'From 200 to 400 is 200. Half of 200 is 100.', [
        S('Find how long the line is', L(400, (200, 400, '+ 200')), '“From 200 to 400 is **200**.”'), S('Cut it in half', L(400, (200, 300, '+ 100'), (300, 400, '+ 100')), '“2 equal jumps. Each jump is **100**.”'),
        S('Write the number', NL(200, 400, 50, m=[(300, '300', 'r')]), '“250 is too early. The middle is **300**.”')], (_c2, '700', '650'))], short='What number?')]

_t9 = [(900, '900'), (925, ' ' * 22), (950, '950'), (1000, '1,000')]
D['g2-estimate-on-a-number-line-to-1000'] = [Q('934 is closer to 900', '900', [
    W('1,000', 'Thinks big means 1,000', 'Chose 1,000 because 934 is a big number. But 934 is before 950, the halfway number.', 'Before halfway? It is closer to 900.', [
        S('Find halfway', NL(900, 1000, 10, t=_t9, m=[(950, 'halfway', 'r')]), '“Halfway from 900 to 1,000 is **950**.”'), S('Put 934 on the line', NL(900, 1000, 10, t=_t9, m=[(934, '934')]), '“934 is **before** 950.”'),
        S('Compare the jumps', L(934, (934, 900, '34'), (934, 1000, '66')), '“34 is less than 66. 934 is closer to **900**.”')], ('Is 728 closer to 700 or 800?', '700', '800')),
    W('950', 'Chose the halfway mark', '950 is the closest mark, but it is only there to help. The question asks: 900 or 1,000?', 'Choose one of the two ends.', [
        S('Circle the two choices', E('((900)) or ((1,000))'), '“I must choose one of these two.”'), S('Use 950 to help', NL(900, 1000, 10, t=_t9, m=[(934, '934')]), '“934 is on the 900 side of 950.”'),
        S('Compare the jumps', L(934, (934, 900, '34'), (934, 1000, '66')), '“34 back, 66 forward. 934 is closer to **900**.”')], ('Is 728 closer to 700 or 800?', '700', '750'))])]

_a1 = L(68, (43, 53, '+ 10'), (53, 63, '+ 10'), (63, 68, '+ 5'))
_s1 = L(52, (86, 56, '− 30'), (56, 52, '− 4'))
D['g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones'] = [Q('43 + 25 = 68', '68', [
    W('50', 'Jumped 2 ones, not 2 tens', 'Made 2 small jumps and 5 small jumps: **43 + 2 + 5 = 50**. The 2 is 2 tens.', '25 is 2 tens and 5 ones: 2 big jumps, 5 small.', [
        S('Make 25', B(25), '“25 is **2 tens** and 5 ones.”'), S('Jump the 2 tens', L(63, (43, 53, '+ 10'), (53, 63, '+ 10')), '“A ten is a big jump: 43, **53**, **63**.”'),
        S('Jump the 5 ones', _a1, '“64, 65, 66, 67, **68**. **43 + 25 = 68**”')], ('Draw the jumps: 31 + 24 =', '55', '37')),
    W('67', 'Counted the start', 'Jumped to 63, then said 63 again for the first one: 63, 64, 65, 66, 67.', 'Count jumps. The first jump lands on 64.', [
        S('Jump the 2 tens', L(63, (43, 53, '+ 10'), (53, 63, '+ 10')), '“43, 53, 63. I am on 63.”'), S('Jump 5 ones', NL(62, 69, 1, j=[(63, 64, '1'), (64, 65, '2'), (65, 66, '3'), (66, 67, '4'), (67, 68, '5')]), '“Jump 1 lands on **64**. Count the jumps, not the marks.”'),
        S('Write the answer', _a1, '“5 jumps from 63 is **68**. **43 + 25 = 68**”')], ('Draw the jumps: 31 + 24 =', '55', '54'))]),
    Q('86 − 34 = 52', '52', [
    W('120', 'Jumped forward', 'Jumped forward and added: **86 + 34 = 120**.', 'Take away: jump back.', [
        S('Circle the sign', E('86 ((−)) 34'), '“Take away. The answer is **smaller** than 86.”'), S('Jump back 3 tens', L(56, (86, 76, '− 10'), (76, 66, '− 10'), (66, 56, '− 10')), '“I go to the left: 76, 66, **56**.”'),
        S('Jump back 4 ones', _s1, '“55, 54, 53, **52**. **86 − 34 = 52**”')], ('Draw the jumps: 75 − 23 =', '52', '98')),
    W('60', 'Jumped the ones forward', 'Jumped back 30 to 56, then forward 4: **56 + 4 = 60**. All the jumps must go back.', 'Take away the tens **and** the ones.', [
        S('Make 34', B(34), '“I take away 3 tens **and** 4 ones.”'), S('Jump back 30', L(56, (86, 56, '− 30')), '“86 back to **56**. Which way for the 4?”'),
        S('Keep going back', _s1, '“Back again: 55, 54, 53, **52**. **86 − 34 = 52**”')], ('Draw the jumps: 75 − 23 =', '52', '58'), show=2)])]


# ---------------------------------------------------------------- length
_c17 = 'Draw a line from 0 to 7 cm over a 10 cm ruler. How long is it?'
D['g2-measure-in-metres-and-centimetres'] = [Q('The purple line is 9 cm', '9', [
    W('12', 'Read the end of the ruler', 'Read the last number on the ruler. The line stops before that, at 9.', 'Look where the line ends, not the ruler.', [
        S('Trace the line', RL(12, (0, 9)), '“Put your finger on 0. Move along the line. Stop when it stops.”'), S('Go down to the ruler', NL(0, 12, 1, m=[(9, 'line ends', 'r')]), '“The line ends here. Read the number: **9**.”'),
        S('Write the length', LB(('Line', 9, 'p', '9 cm'), ('Ruler', 12, 'y', '12 cm')), '“The ruler is 12 cm. The line is **9 cm**.”')], (_c17, '7 cm', '10 cm'), use=RULER),
    W('10', 'Counted the marks', 'Counted the numbers 0, 1, 2 ... 9. That is 10 numbers, but only 9 spaces.', 'Start at 0. Count the spaces.', [
        S('Show 1 cm', NL(0, 12, 1, j=[(0, 1, '1')]), '“1 cm is the **space** from 0 to 1.”'), S('Count the spaces', NL(0, 12, 1, j=[(i, i + 1, str(i + 1)) for i in range(9)]), '“1, 2, 3, 4, 5, 6, 7, 8, **9**.”'),
        S('Read the ruler', RL(12, (0, 9)), '“It starts at 0 and ends at 9. The line is **9 cm**.”')], (_c17, '7 cm', '8 cm'), use=RULER)])]

_c18 = 'Draw a line that is 4 cm and 5 mm. How many mm is it?'
D['g2-measure-in-millimetres'] = [Q('1 cm = 10 mm', '10', [
    W('100', 'Mixed up mm and cm', 'Thought of 1 meter: **100 cm** are in 1 m. In 1 cm there are only 10 mm.', 'Count the small spaces in 1 cm: 10.', [
        S('Look at 1 cm', RL(3, (0, 1), sub=10), '“This is 1 cm. The very small spaces are millimeters.”'), S('Count the small spaces', NL(0, 10, 1, j=[(i, i + 1, str(i + 1)) for i in range(10)]), '“1, 2, 3, 4, 5, 6, 7, 8, 9, **10**.”'),
        S('Say it', TB(['1 cm', '10 mm'], ['1 m', '100 cm'], hi=[(0, 1)]), '“1 cm is **10 mm**. 1 m is 100 cm.”')], ('How many mm are in 2 cm?', '20', '200'), use=RULER)], short='1 cm = ? mm'),
    Q('The line is 75 mm', '75', [
    W('70', 'Forgot the 5 mm', 'Counted 7 cm as 70 mm, but the line goes 5 mm **past** the 7.', 'Count 10 for each cm, then the small marks.', [
        S('Read the full cm', RL(10, (0, 7.5), sub=2), '“The line passes 7. It stops halfway to 8.”'), S('Count past the 7', NL(70, 80, 1, m=[(75, 'end', 'r')]), '“7 cm is 70 mm. Then 71, 72, 73, 74, **75**.”'),
        S('Put them together', L(75, (0, 70, '70 mm'), (70, 75, '5 mm')), '“70 and 5 more. The line is **75 mm**.”')], (_c18, '45', '40'), use=RULER),
    W('12', 'Added 7 and 5', 'Read 7 cm and 5 mm, then added: **7 + 5 = 12**. But each cm is 10 mm.', 'Change the cm to mm first: 7 cm = 70 mm.', [
        S('Show 7 cm', BM([(1, '10'), (1, '10'), (1, '10'), (1, '10'), (1, '10'), (1, '10'), (1, '10')], top='7 cm'), '“Each cm is **10 mm**: 10, 20, 30, 40, 50, 60, **70**.”'), S('Add the 5 small ones', L(75, (0, 70, '70 mm'), (70, 75, '5 mm')), '“7 cm is 70 mm. Now add 5 mm.”'),
        S('Check on the ruler', NL(70, 80, 1, m=[(75, '75 mm', 'r')]), '“70 + 5 = 75. The line is **75 mm**.”')], (_c18, '45', '9'), show=0, use=RULER)], short='Length in mm')]

_c19 = 'Draw a line that is 2 cm and 6 mm. Measure it.'
D['g2-measure-in-centimetres-and-millimetres'] = [Q('The straw is 3 cm and 5 mm', '3 cm and 5 mm', [
    W('5 cm, 3 mm', 'Swapped cm and mm', 'Found 3 and 5 but wrote them in the wrong boxes. The big numbers on the ruler are cm.', 'Numbers are cm. Small marks are mm.', [
        S('Find the cm', RL(5, (0, 3.5), sub=10), '“The last number the straw passes is **3**. 3 **cm**.”'), S('Count the small marks', NL(30, 40, 1, t=[(30, '3 cm'), (40, '4 cm')], j=[(30 + i, 31 + i, str(i + 1)) for i in range(5)]), '“After the 3, count the small spaces: 1, 2, 3, 4, **5 mm**.”'),
        S('Write cm first, then mm', TB(['cm', 'mm'], [3, 5], h=1), '“The straw is **3 cm and 5 mm**.”')], (_c19, '2 cm and 6 mm', '6 cm and 2 mm'), use=RULER),
    W('4 cm, 5 mm', 'Took the next cm', 'Read the number after the end of the straw. The straw does not get to 4.', 'Use the last number the straw passes.', [
        S('Look at the end', RL(5, (0, 3.5), sub=10), '“Does the straw get to 4? **No.** It passes 3.”'), S('Show 3 cm and 4 cm', LB(('3 cm', 3), ('Straw', 3.5, 'g'), ('4 cm', 4)), '“The straw is longer than 3 cm and shorter than 4 cm.”'),
        S('Count on from 3 cm', NL(30, 40, 1, t=[(30, '3 cm'), (40, '4 cm')], j=[(30 + i, 31 + i, str(i + 1)) for i in range(5)]), '“3 cm and then 5 small spaces: **3 cm and 5 mm**.”')], (_c19, '2 cm and 6 mm', '3 cm and 6 mm'), show=0, use=RULER)])]

D['g2-metres-centimetres-and-millimetres'] = [Q('50 cm < 1 m', '<', [
    W('>', 'Compared 50 and 1', 'Saw that 50 is more than 1 and did not look at the units.', 'Use the same unit: 1 m = 100 cm.', [
        S('Circle the units', E('50 ((cm)) ? 1 ((m))'), '“The units are not the same. Make them the same first.”'), S('Change 1 m to cm', LB(('50 cm', 50, 'b', '50'), ('1 m', 100, 'y', '100')), '“1 m is **100 cm**. Now compare 50 and 100.”'),
        S('Write the sign', E('50 cm ((<)) 100 cm', '50 cm ((<)) 1 m'), '“50 cm is less than 1 m.”')], ('Write <, > or =.  80 cm ? 2 m', '<', '>'), use='a meter stick')], short='50 cm ? 1 m'),
    Q('8 cm = 80 mm, so 94 mm is longer', '80 mm, 94 mm is longer', [
    W('18 mm', 'Added 10', 'Knew that 10 is important, but added it: **8 + 10 = 18**. **Each** cm is 10 mm.', '8 cm is 8 groups of 10 mm.', [
        S('Show 1 cm', RL(3, (0, 1), sub=10), '“1 cm is **10 mm**.”'), S('Give each cm 10 mm', BM([(1, '10')] * 8, top='8 cm'), '“10, 20, 30, 40, 50, 60, 70, **80**.”'),
        S('Compare the lengths', LB(('8 cm', 80, 'b', '80 mm'), ('94 mm', 94, 'y', '94 mm')), '“8 cm = **80 mm**. 94 mm is longer.”')], ('6 cm = ? mm', '60', '16'), use=RULER),
    W('Circled 8 cm', 'Thinks cm is always longer', 'Chose cm because 1 cm is longer than 1 mm. Did not look at how many mm.', 'Change 8 cm to mm, then compare.', [
        S('Circle the units', E('94 ((mm)) or 8 ((cm))'), '“The units are not the same. I cannot compare yet.”'), S('Change 8 cm to mm', BM([(1, '10')] * 8, top='8 cm'), '“10, 20, 30, 40, 50, 60, 70, **80 mm**.”'),
        S('Compare 80 and 94', LB(('8 cm', 80, 'b', '80 mm'), ('94 mm', 94, 'y', '94 mm')), '“94 is more than 80. **94 mm** is longer.”')], ('Which is longer: 5 cm or 62 mm?', '62 mm', '5 cm'), show=2, use=RULER)], short='8 cm and 94 mm')]

_c21 = 'Order 40 mm, 6 cm, 5 cm. Longest first.'
D['g2-compare-lengths'] = [Q('170 cm < 2 m', '<', [
    W('>', 'Compared 170 and 2', 'Saw that 170 is more than 2 and did not look at the units.', 'Use the same unit: 2 m = 200 cm.', [
        S('Circle the units', E('170 ((cm)) ? 2 ((m))'), '“cm and m are not the same unit.”'), S('Change 2 m to cm', BM([(100, '100 cm'), (100, '100 cm')], [(170, '170 cm', 'b')], top='2 m'), '“1 m is 100 cm. 2 m is **200 cm**.”'),
        S('Write the sign', E('170 cm ((<)) 200 cm', '170 cm ((<)) 2 m'), '“170 cm is less than 2 m.”')], ('Write <, > or =.  250 cm ? 3 m', '<', '>'), use='a meter stick')], short='170 cm ? 2 m'),
    Q('8 cm, 7 cm, 60 mm', '8 cm, 7 cm, 60 mm', [
    W('60 mm first', 'Looked only at the numbers', 'Wrote 60 mm, 8 cm, 7 cm. 60 is the biggest number, but mm are very small.', 'Change 60 mm to cm first: 6 cm.', [
        S('Circle the units', E('60 ((mm))', '8 ((cm))   7 ((cm))'), '“One of them is in mm. Change it.”'), S('Change 60 mm to cm', BM([(1, '10')] * 6, [(1, '1')] * 6, l=['mm', 'cm'], top='60 mm'), '“10 mm is 1 cm. 60 mm is **6 cm**.”'),
        S('Compare in cm', LB(('8 cm', 8), ('7 cm', 7), ('60 mm', 6, 'g', '6 cm')), '“Longest first: **8 cm, 7 cm, 60 mm**.”')], (_c21, '6 cm, 5 cm, 40 mm', '40 mm, 6 cm, 5 cm'), use=RULER),
    W('8 cm last', 'Started with the shortest', 'Wrote 60 mm, 7 cm, 8 cm. This starts with the shortest. The question starts with the longest.', 'Find the longest first. Write it on the left.', [
        S('Circle the word', E('Start with', 'the ((longest))'), '“Which length do I write first? The **longest**.”'), S('Find the longest', LB(('60 mm', 6, 'g', '6 cm'), ('7 cm', 7, 'y'), ('8 cm', 8, 'b')), '“The longest bar is **8 cm**. I write it first.”'),
        S('Write from longest to shortest', E('**8 cm, 7 cm, 60 mm**'), '“Long, shorter, shortest.”')], (_c21, '6 cm, 5 cm, 40 mm', '40 mm, 5 cm, 6 cm'))], short='Order 3 lengths')]

D['g2-add-lengths'] = [Q('54 cm + 72 cm = 126 cm = 1 m and 26 cm', '126 cm = 1 m and 26 cm', [
    W('12 m and 6 cm', 'Cut 126 in the wrong place', 'Cut 126 after the 12. But 1 m is 100 cm, so only the 1 **hundred** is meters.', 'Take out 100 cm. That is 1 m.', [
        S('Show 126 cm', B(126), '“126 is 1 hundred and **26**.”'), S('Take out 1 meter', BM([(100, '100 cm'), (50, '26 cm', 'y')], [(100, '1 m'), (50, '26 cm', 'y')]), '“100 cm is **1 m**. 26 cm are left.”'),
        S('Write it', E('126 cm =', '**1 m and 26 cm**'), '“1 meter and 26 centimeters.”')], ('148 cm = ? m and ? cm', '1 m and 48 cm', '14 m and 8 cm'), use='a meter stick')], short='54 cm + 72 cm'),
    Q('50 mm + 8 cm = 13 cm', '13', [
    W('58', 'Added without converting', 'Added the numbers with different units: **50 + 8 = 58**.', 'Change 50 mm to cm first: 5 cm.', [
        S('Circle the units', E('50 ((mm)) + 8 ((cm))'), '“mm and cm. I cannot add them yet.”'), S('Change 50 mm to cm', BM([(1, '10')] * 5, [(1, '1')] * 5, l=['mm', 'cm'], top='50 mm'), '“10 mm is 1 cm. 50 mm is **5 cm**.”'),
        S('Add the cm', BM([(5, '5 cm'), (8, '8 cm', 'y')], top='13 cm'), '“5 + 8 = 13. The total is **13 cm**.”')], ('40 mm + 7 cm = ? cm', '11', '47'), use=RULER),
    W('130', 'Found mm, not cm', 'Changed 8 cm to 80 mm and added: **50 + 80 = 130**. That is right in mm. The question asks for cm.', 'Look at the unit after the answer box.', [
        S('Circle the unit', E('50 mm + 8 cm = ? ((cm))'), '“The answer must be in **cm**.”'), S('Change 50 mm to cm', BM([(1, '10')] * 5, [(1, '1')] * 5, l=['mm', 'cm'], top='50 mm'), '“50 mm is **5 cm**. The 8 is in cm already.”'),
        S('Add the cm', BM([(5, '5 cm'), (8, '8 cm', 'y')], top='13 cm'), '“5 + 8 = 13. The total is **13 cm**.”')], ('40 mm + 7 cm = ? cm', '11', '110'), show=0, use=RULER)], short='50 mm + 8 cm')]

D['g2-subtract-lengths'] = [Q('360 cm − 125 cm = 235 cm', '235', [
    W('245', 'No exchange', 'Had 0 ones and needed to take 5. Wrote 5 in the ones and did not exchange a ten.', 'Exchange 1 ten for 10 ones.', [
        *sub_exchange(360, 125)[:2], S('Take away 125', sub_exchange(360, 125)[2]['p'], '“2 hundreds, 3 tens, 5 ones are left. **235 cm**”')], ('4 m 50 cm − 1 m 26 cm = ? cm', '324', '336'), use=BLOCKS)], short='3 m 60 cm − 125 cm'),
    Q('5 cm − 20 mm = 3 cm', '3', [
    W('15', 'Took 5 from 20', 'Did not look at the units and took the small number from the big one: **20 − 5 = 15**.', 'Change 20 mm to cm first: 2 cm.', [
        S('Compare the lengths', LB(('5 cm', 5, 'b'), ('20 mm', 2, 'y')), '“5 cm is **longer** than 20 mm. I take 20 mm from 5 cm.”'), S('Change 20 mm to cm', BM([(1, '10 mm'), (1, '10 mm')], [(1, '1 cm'), (1, '1 cm')], top='20 mm'), '“10 mm is 1 cm. 20 mm is **2 cm**.”'),
        S('Take 2 cm from 5 cm', OB((5, 'sq', 'b', '', 2)), '“1 box is 1 cm. 5 − 2 = 3. **3 cm** are left.”')], ('7 cm − 30 mm = ? cm', '4', '23'), use=RULER),
    W('30', 'Found mm, not cm', 'Changed 5 cm to 50 mm: **50 − 20 = 30**. That is right in mm. The question asks for cm.', 'Look at the unit after the answer box.', [
        S('Circle the unit', E('5 cm − 20 mm = ? ((cm))'), '“The answer must be in **cm**.”'), S('Change 30 mm to cm', BM([(1, '10 mm'), (1, '10 mm'), (1, '10 mm')], [(1, '1 cm'), (1, '1 cm'), (1, '1 cm')], top='30 mm'), '“30 mm is 3 cm.”'),
        S('Check in cm', OB((5, 'sq', 'b', '', 2)), '“20 mm is 2 cm. 5 − 2 = 3. **3 cm** are left.”')], ('7 cm − 30 mm = ? cm', '4', '40'), use=RULER)], short='5 cm − 20 mm')]

_c24 = 'About how tall is a door?  7 cm, 7 inches, 7 feet or 7 meters?'
_bed = S('Think of a real bed', BM([(1, '1 foot')] * 6, top='bed = 6 feet'), '“6 rulers in a line. A bed is about **6 feet** long.”')
D['g2-measure-and-estimate-in-inches-and-feet'] = [Q('A bed is about 6 feet long', '6 feet', [
    W('6 inches', 'Mixed up inches and feet', 'Saw 6 but chose the small unit. 6 inches is about as long as a pencil.', '1 foot is 12 inches: one long ruler.', [
        S('Show 6 inches', RL(12, (0, 6), u='inches', w='pencil'), '“This is 6 inches. Can you sleep on it? No.”'), S('Show 1 foot', RL(12, (0, 12), u='inches', w='1 foot'), '“1 foot is **12 inches**. It is as long as 2 of these pencils.”'),
        _bed], (_c24, '7 feet', '7 inches'), use='a 12-inch ruler'),
    W('6 cm', 'Chose the smallest unit', '6 cm is shorter than a crayon. A bed must be longer than a person.', 'Show 6 cm with your fingers. Too short.', [
        S('Show 6 cm', RL(12, (0, 6)), '“6 cm. Show it with your fingers. It is very short.”'), S('Compare with a pencil', LB(('6 cm', 6, 'y'), ('Pencil', 15, 'o')), '“6 cm is shorter than a pencil. A bed is much longer.”'),
        _bed], (_c24, '7 feet', '7 cm'), show=2, use='a 12-inch ruler'),
    W('6 meters', 'Chose too long a unit', 'A meter is more than 3 feet. 6 meters is as long as 3 beds in a line.', '6 meters is about 3 beds. Too long.', [
        S('Show 1 meter', LB(('1 foot', 12, 'y'), ('1 meter', 39, 'g')), '“1 meter is much longer than 1 foot.”'), S('Compare 6 meters and a bed', LB(('6 meters', 236, 'g'), ('Bed', 72, 'b')), '“6 meters is about **3 beds** in a line. Too long.”'),
        _bed], (_c24, '7 feet', '7 meters'), use='a meter stick')])]

_c25 = 'A line ends at 4 on a 6-inch ruler and at 10 on a cm ruler. How long?'
_both = TB(['inches', 'cm'], [5, 13], h=1)
D['g2-compare-units-inches-feet-yards-and-centimetres'] = [Q('The brush is 5 inches, about 13 cm', '5 inches, 13 cm', [
    W('13 inches', 'Read the wrong ruler', 'Read 13 on the cm ruler and wrote it for inches.', 'Read the unit on the ruler first.', [
        S('Point to the unit', MM((RL(6, (0, 5), u='inches'), ' '), v=1), '“This ruler says **inches**. The brush ends at **5**.”'), S('Now read the other ruler', RL(15, (0, 12.7), u='cm'), '“This ruler says **cm**. The brush ends near **13**.”'),
        S('Write each number with its unit', _both, '“**5 inches** and **13 cm**. The same brush, 2 units.”')], (_c25, '4 inches, 10 cm', '10 inches'), show=2, use='an inch and cm ruler'),
    W('6 inches', 'Read the end of the ruler', 'Read the last number on the ruler. The brush stops at 5.', 'Look where the brush ends, not the ruler.', [
        S('Trace the brush', RL(6, (0, 5), u='inches'), '“Start at 0. Stop when the brush stops.”'), S('Read the number there', NL(0, 6, 1, m=[(5, 'brush ends', 'r')]), '“The brush ends at **5**.”'),
        S('Write both lengths', _both, '“**5 inches**. On the other ruler: **13 cm**.”')], (_c25, '4 inches, 10 cm', '6 inches'), use='an inch and cm ruler'),
    W('5 cm', 'Same number for both units', 'Wrote 5 for inches and 5 for cm. But 1 inch is longer than 1 cm, so we need more cm.', 'Small unit, bigger number.', [
        S('Compare 1 inch and 1 cm', LB(('1 inch', 2.54, 'y'), ('1 cm', 1, 'b')), '“1 cm is shorter. I need **more** of them.”'), S('Read the cm ruler', RL(15, (0, 12.7), u='cm'), '“The brush ends near **13** on this ruler.”'),
        S('Write both lengths', _both, '“**5 inches** is about **13 cm**.”')], (_c25, '4 inches, 10 cm', '4 inches, 4 cm'), show=0, use='an inch and cm ruler')])]

_near = lambda a, b, x, w: NL(a, b, .25, t=[(i, str(i)) for i in range(a, b + 1)], big=1, m=[(x, w, 'r')])
D['g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit'] = [Q('The ribbon is about 6 inches', '6', [
    W('7', 'Always went up', 'The ribbon goes a little past 6, so the student went up to 7. But the end is much closer to 6.', 'Is it past halfway? No. Stay at 6.', [
        S('See where it ends', RL(8, (0, 6.2), u='inches'), '“It ends a little past 6. Is it closer to 6 or 7?”'), S('Look at halfway', _near(6, 7, 6.2, 'end'), '“Halfway is in the middle. The end is **before** halfway.”'),
        S('Choose the closer number', E('about **6** inches'), '“It is closer to 6. The ribbon is about **6 inches**.”')], ('A line ends a little past 4 inches. How long is it?', 'about 4 inches', 'about 5 inches'), use='an inch ruler'),
    W('8', 'Read the end of the ruler', 'Read the last number on the ruler. The ribbon ends near 6.', 'Look where the ribbon ends, not the ruler.', [
        S('Compare ribbon and ruler', LB(('Ribbon', 6.2, 'b'), ('Ruler', 8, 'y', '8 inches')), '“The ruler is 8 inches. The ribbon is shorter.”'), S('Go down from the end', RL(8, (0, 6.2), u='inches'), '“Follow the red line down from the end of the ribbon. It is near **6**.”'),
        S('Write the length', E('about **6** inches'), '“The ribbon is about **6 inches**.”')], ('A line ends at 3. The ruler ends at 12. How long is the line?', '3', '12'), use='an inch ruler')], short='Ribbon'),
    Q('The crayon is about 10 cm', '10', [
    W('9', 'Read the mark before', 'Read the last number the crayon passes. But the end is almost at 10.', 'Find the closest number, not the one before.', [
        S('See where it ends', RL(11, (0, 9.8)), '“It passes 9. Is it closer to 9 or 10?”'), S('Look at halfway', _near(9, 10, 9.8, 'end'), '“The end is **after** halfway. It is almost at 10.”'),
        S('Choose the closer number', E('about **10** cm'), '“It is closer to 10. The crayon is about **10 cm**.”')], ('A line ends a little before 6 cm. How long is it?', 'about 6 cm', 'about 5 cm'), use=RULER)], short='Crayon')]

_t27 = TB(['Object', 'Length (in)'], ['A pencil', 5], ['B crayon', 4], h=1)
D['g2-record-the-measurement-data-in-a-table'] = [Q('A pencil is 5 inches, B crayon is 4 inches', 'A 5, B 4', [
    W('B = 3', 'Read the mark before', 'Read the last number the crayon passes. But the end is almost at 4.', 'Find the closest number: 4.', [
        S('See where B ends', RL(6, (0, 3.8), u='inches', w='B'), '“It passes 3. Is it closer to 3 or 4?”'), S('Look at halfway', _near(3, 4, 3.8, 'end'), '“The end is **after** halfway. It is closer to **4**.”'),
        S('Write it in the table', _t27, '“A is 5 inches. B is **4 inches**.”')], ('A key ends a little before 3 inches. What do I write?', '3', '2'), use='an inch ruler'),
    W('A = 4, B = 5', 'Swapped the rows', 'Measured well but wrote the lengths in the wrong rows.', 'Put a finger on the name, then write.', [
        S('Compare A and B', LB(('A pencil', 5, 'y'), ('B crayon', 4, 'r')), '“Which is longer? **A**, the pencil.”'), S('Find the row for A', TB(['Object', 'Length (in)'], ['A pencil', 5], ['B crayon', ''], h=1, hi=[(1, None)]), '“My finger is on **A pencil**. I write 5 here.”'),
        S('Now the row for B', _t27, '“B is the crayon: 4. The longer one has the bigger number.”')], ('A pen is 6 inches and a key is 2 inches. Fill in a table.', 'pen 6, key 2', 'pen 2, key 6'))])]

_lp = lambda *n, **k: BG(*[(str(i + 2), v) for i, v in enumerate(n)], g='dots', **k)
_c28 = 'Plot 4, 6, 6, 7 inches. How many Xs over 6?'
D['g2-show-measurement-data-on-a-line-plot'] = [Q('Xs over 3, 4, 5: 1, 1 and 3', '3: 1 X, 4: 1 X, 5: 3 Xs', [
    W('One X over 5', 'One X for all the 5s', 'Drew one X for each **number**, not for each brush. 3 brushes are 5 inches long.', '5 brushes, so 5 Xs in all.', [
        S('Count the brushes', TB([3, 5, 4, 5, 5], hi=[(0, 1), (0, 3), (0, 4)]), '“There are **5** brushes. 3 of them are 5 inches long.”'), S('Cross off, then draw', _lp(0, 1, 1, 1, 0), '“3, 5, 4. That is 3 brushes. 2 more to draw: 5 and 5.”'),
        S('Put the same lengths on top', _lp(0, 1, 1, 3, 0, hi=3), '“3 Xs over 5. Count all: **5 brushes, 5 Xs**.”')], (_c28, '2', '1'), show=2),
    W('5 Xs over 5', 'Used the length as a count', 'Drew 5 Xs because the brush is 5 inches. The number under the line already shows the length.', 'One X is one brush.', [
        S('Say what one X is', _lp(0, 0, 0, 1, 0), '“One X over 5: **one brush** that is 5 inches long.”'), S('Count the brushes of 5 inches', TB([3, 5, 4, 5, 5], hi=[(0, 1), (0, 3), (0, 4)]), '“How many 5s? 1, 2, **3**.”'),
        S('Draw 3 Xs over 5', _lp(0, 1, 1, 3, 0, hi=3), '“3 brushes, so **3 Xs** over 5. 1 X over 3 and 1 X over 4.”')], (_c28, '2', '6'))], short='Draw the Xs'),
    Q('2 spoons are 7 inches long', '2', [
    W('4', 'Counted all the Xs', 'Counted every X. The question asks only for the spoons of 7 inches.', 'Find 7 on the line. Count only those Xs.', [
        S('Find the 7', BG(('5', 0), ('6', 1), ('7', 2), ('8', 1), ('9', 0), g='dots', hi=2), '“Put your finger on **7 inches**. Look up.”'), S('Count above the 7', TB(['6 in', '7 in', '8 in'], ['X', 'X X', 'X'], h=1, hi=[(1, 1)]), '“1, **2**. The other Xs are other lengths.”'),
        S('Say the answer', E('**2** spoons', 'are 7 inches long'), '“2 Xs, so **2 spoons**.”')], ('Draw Xs: 1 over 3, 3 over 4, 1 over 5. How many 4s?', '3', '5'), show=0),
    W('7', 'Wrote the length', 'Wrote the length, 7 inches. The question asks **how many** spoons.', 'The Xs show how many.', [
        S('Circle the first word', E('((Count)) the spoons'), '“The answer is how many spoons, not how long.”'), S('Find the 7 and look up', BG(('5', 0), ('6', 1), ('7', 2), ('8', 1), ('9', 0), g='dots', hi=2), '“7 is the length. The Xs above it are the **spoons**.”'),
        S('Count the Xs', E('X X = **2** spoons'), '“1, 2. **2 spoons** are 7 inches long.”')], ('Draw Xs: 1 over 3, 3 over 4, 1 over 5. How many 4s?', '3', '4'))], short='How many are 7 inches?')]


def compare_bars(small, sn, big, bn, unit, word, a='g', b='n'):
    """How much longer or shorter: match the bars, look at the part with no partner, subtract."""
    d = bn - sn
    return [S('Draw the 2 bars', BM([(sn, str(sn), a), (d, '?', 'd')], [(bn, str(bn), b)], l=[small, big]), f'“The {big} one is {bn}. The {small} one is {sn}. ? is the **difference**.”'),
            S('Match the same part', BM([(sn, str(sn), a)], [(sn, str(sn), b), (d, '?', 'y')], l=[small, big]), f'“They both have {sn}. The rest is how much {word}.”'),
            S('Subtract', BM([(sn, str(sn), a), (d, str(d), 'y')], top=str(bn)), f'“**{bn} − {sn} = {bn - sn}**. It is **{d} {unit}** {word}.”')]


D['g2-solve-longer-by-problems-using-bar-models'] = [Q('64 − 29 = 35: the black ribbon is 35 cm longer', '35', [
    W('93', 'Added', 'Saw “longer” and added: **64 + 29 = 93**. No ribbon is that long.', '“How much longer” is the difference: subtract.', compare_bars('green', 29, 'black', 64, 'cm', 'longer'), ('Ropes: 52 cm and 18 cm. How much longer?', '34', '70'), use='2 paper strips'),
    W('45', 'No exchange', 'Took the small digit from the big digit: **9 − 4 = 5** and **6 − 2 = 4**.', 'Exchange 1 ten for 10 ones.', [
        *sub_exchange(64, 29)[:2], S('Take away 29', sub_exchange(64, 29)[2]['p'], '“3 tens and 5 ones. The black ribbon is **35 cm** longer.”')], ('Ropes: 52 cm and 18 cm. How much longer?', '34', '46'), use=BLOCKS)])]

D['g2-solve-shorter-by-problems-using-bar-models'] = [Q('71 − 36 = 35: the black rope is 35 inches shorter', '35', [
    W('107', 'Added', 'Added the two ropes: **71 + 36 = 107**. No rope is that long.', '“How much shorter” is the difference: subtract.', compare_bars('black', 36, 'white', 71, 'inches', 'shorter', 'n', 'w'), ('Ropes: 82 cm and 45 cm. How much shorter?', '37', '127'), use='2 paper strips'),
    W('45', 'No exchange', 'Took the small digit from the big digit: **6 − 1 = 5** and **7 − 3 = 4**.', 'Exchange 1 ten for 10 ones.', [
        *sub_exchange(71, 36)[:2], S('Take away 36', sub_exchange(71, 36)[2]['p'], '“3 tens and 5 ones. The black rope is **35 inches** shorter.”')], ('Ropes: 82 cm and 45 cm. How much shorter?', '37', '43'), use=BLOCKS)], short='How much shorter?'),
    Q('58 − 24 = 34: the straw is 34 cm', '34', [
    W('82', 'Added', 'Added: **58 + 24 = 82**. But the straw is **shorter** than the stick.', 'Shorter: take 24 away from 58.', [
        S('Ask who is longer', BM([(58, '58', 'g')], [(34, '?', 'b'), (24, '24', 'd')], l=['stick', 'straw']), '“The straw is shorter. Its number is **smaller** than 58.”'), S('Take away 24', B(58, x={'t': 2, 'o': 4}), '“58 take away 2 tens and 4 ones.”'),
        S('Write the length', BM([(58, '58', 'g')], [(34, '34', 'b'), (24, '24', 'd')], l=['stick', 'straw']), '“**58 − 24 = 34**. The straw is **34 cm**.”')], ('Stick: 47 cm. Straw: 15 cm shorter. Straw = ?', '32', '62'), use=BLOCKS),
    W('24', 'Copied the difference', 'Wrote 24. That is how much **shorter** the straw is, not how long it is.', '24 is the missing part. Find the straw.', [
        S('Show what 24 is', BM([(58, '58', 'g')], [(34, '?', 'x'), (24, '24', 'y')], l=['stick', 'straw']), '“24 is the space at the end. It is not the straw.”'), S('Point to the straw', BM([(58, '58', 'g')], [(34, '?', 'b'), (24, '24', 'd')], l=['stick', 'straw']), '“This is the straw. 58 is the straw **and** the 24.”'),
        S('Subtract', B(58, x={'t': 2, 'o': 4}), '“**58 − 24 = 34**. The straw is **34 cm**.”')], ('Stick: 47 cm. Straw: 15 cm shorter. Straw = ?', '32', '15'), use='2 paper strips')], short='How long is the straw?')]


# ---------------------------------------------------------------- money (riyals and dirhams)
_c31 = 'Count 10 riyals, 1 riyal, 50 dh and 25 dh. How much?'
D['g2-pounds-and-pence-us-dollars-cents'] = [Q('The money is 7 riyals and 65 dirhams', '7 riyals and 65 dirhams', [
    W('72', 'Added riyals and dirhams', 'Added everything together: **7 + 65 = 72**. A riyal is worth much more than a dirham.', 'Count riyals. Then count dirhams.', [
        S('Sort the money', MM((MO('5r', '1r', '1r'), 'riyals'), (MO('50d', '10d', '5d'), 'dirhams'), v=1), '“Notes are riyals. These coins are dirhams. Make 2 groups.”'), S('Count each group', TB(['riyals', 'dirhams'], ['5 + 1 + 1', '50 + 10 + 5'], ['7', '65'], h=1), '“Riyals: 5, 6, **7**. Dirhams: 50, 60, **65**.”'),
        S('Write both numbers', E('**7** riyals', 'and **65** dirhams'), '“7 riyals **and** 65 dirhams. Two numbers.”')], (_c31, '11 riyals, 75 dirhams', '86'), show=0, use=COINS),
    W('3 and 3', 'Counted the pieces', 'Counted 3 notes and 3 coins. It matters what each one is worth.', 'Read the number on each note and coin.', [
        S('Read each number', MO('5r', '1r', '1r', '50d', '10d', '5d'), '“This one note is **5** riyals. This one coin is **50** dirhams.”'), S('Count on with the riyals', L(7, (0, 5, '5'), (5, 6, '1'), (6, 7, '1')), '“5, 6, **7** riyals.”'),
        S('Count on with the dirhams', L(65, (0, 50, '50'), (50, 60, '10'), (60, 65, '5')), '“50, 60, **65**. I have **7 riyals and 65 dirhams**.”')], (_c31, '11 riyals, 75 dirhams', '2 and 2'), use=COINS)])]

_c32 = 'QR 3 and 15 dh = ? dh'
_c32b = 'Convert 428 dh: QR ? and ? dh'
D['g2-convert-pounds-and-pence-us-dollars-cents'] = [Q('QR 2 and 24 dh = 224 dh', '224', [
    W('26', 'Added 2 and 24', 'Added the numbers: **2 + 24 = 26**. But QR 2 is 200 dirhams, not 2.', '1 riyal is 100 dirhams. Count 100, 200.', [
        S('Show QR 2 and 24 dh', BM([(100, '1 riyal', 'g'), (100, '1 riyal', 'g'), (60, '24 dh', 'y')]), '“2 riyals and 24 dirhams. Change the riyals first.”'), S('Change the riyals', BM([(100, '100', 'g'), (100, '100', 'g'), (60, '24', 'y')], top='all in dirhams'), '“1 riyal is **100 dirhams**. 2 riyals: 100, **200**.”'),
        S('Add the 24', E('200 + 24 = **224**'), '“QR 2 and 24 dh is **224 dirhams**.”')], (_c32, '315', '18'), use=COINS),
    W('44', 'Used 10, not 100', 'Changed 1 riyal to 10 dirhams: **20 + 24 = 44**. 1 riyal is 100 dirhams.', '2 coins of 50 make 1 riyal: 100 dirhams.', [
        S('Make 1 riyal with coins', MM((MO('1r'), ' '), (MO('50d', '50d'), ' ')), '“50 and 50 is **100**. 100 dirhams make 1 riyal.”'), S('Change 2 riyals', L(200, (0, 100, 'QR 1'), (100, 200, 'QR 1')), '“1 riyal: 100. 2 riyals: **200** dirhams.”'),
        S('Add the 24', E('200 + 24 = **224**'), '“QR 2 and 24 dh is **224 dirhams**.”')], (_c32, '315', '45'), show=0, use=COINS)], short='QR 2 and 24 dh'),
    Q('645 dh = QR 6 and 45 dh', '6 and 45', [
    W('QR 64 and 5 dh', 'Cut 645 in the wrong place', 'Cut 645 after the 64. But 1 riyal is 100 dirhams, so only the **hundreds** are riyals.', 'How many hundreds? 6. So QR 6.', [
        S('Find the hundreds', V(['6', '4', '5'], hi=0), '“1 riyal is 100 dirhams. How many hundreds? **6**.”'), S('Take out the riyals', MO(*['1r'] * 6, '25d', '10d', '10d'), '“600 dirhams are **6 riyals**. 45 dirhams are left as coins.”'),
        S('Write it', E('645 dh =', '**QR 6 and 45 dh**'), '“6 riyals and 45 dirhams.”')], (_c32b, 'QR 4 and 28 dh', 'QR 42 and 8 dh'), use=COINS)], short='645 dh')]

_c33 = 'QR 3 and 20 dh + QR 5 and 45 dh = ?'
_a33 = lambda *k: TB(['riyals', 'dirhams'], [4, 25], ['+ 2', '+ 30'], *k, h=1)
D['g2-add-money-us-dollars-cents'] = [Q('QR 4 and 25 dh + QR 2 and 30 dh = QR 6 and 55 dh', 'QR 6 and 55 dh', [
    W('QR 61', 'Added all 4 numbers', 'Added everything as one number: **4 + 2 + 25 + 30 = 61**. Riyals and dirhams are not the same.', 'Riyals with riyals. Dirhams with dirhams.', [
        S('Put them in 2 columns', _a33(), '“Riyals here. Dirhams here. They do not mix.”'), S('Add the dirhams', TB(['riyals', 'dirhams'], [4, 25], ['+ 2', '+ 30'], [' ', '55'], h=1, hi=[(3, 1)]), '“25 + 30 = **55** dirhams.”'),
        S('Add the riyals', TB(['riyals', 'dirhams'], [4, 25], ['+ 2', '+ 30'], ['6', '55'], h=1, hi=[(3, 0)]), '“4 + 2 = 6 riyals. **QR 6 and 55 dh**”')], (_c33, 'QR 8 and 65 dh', 'QR 73'), use=COINS),
    W('QR 6 and 28 dh', 'Added 3, not 30', 'The riyals are right. Then added 3 dirhams, not 30: **25 + 3 = 28**.', '30 is 3 tens. Count on in tens.', [
        S('Make 25 and 30', {'k': 'b2', 'a': B(25), 'b': B(30)}, '“30 is **3 tens**, not 3 ones.”'), S('Count on in tens', L(55, (25, 35, '+ 10'), (35, 45, '+ 10'), (45, 55, '+ 10')), '“25 ... 35, 45, **55** dirhams.”'),
        S('Write both numbers', E('QR **6** and **55** dh'), '“4 + 2 is 6 riyals. 55 dirhams. **QR 6 and 55 dh**”')], (_c33, 'QR 8 and 65 dh', 'QR 8 and 24 dh'), use=BLOCKS)])]

_c34 = 'QR 8 and 60 dh − QR 5 and 20 dh = ?'
D['g2-subtract-money-us-dollars-cents'] = [Q('QR 6 and 75 dh − QR 2 and 40 dh = QR 4 and 35 dh', 'QR 4 and 35 dh', [
    W('QR 8 and 115 dh', 'Added', 'Added: **6 + 2 = 8** riyals and **75 + 40 = 115** dirhams.', 'Circle the sign. Take away.', [
        S('Circle the sign', E('QR 6 ((−)) QR 2', '75 dh ((−)) 40 dh'), '“Take away. I will have **less** than QR 6.”'), S('Take away 2 riyals', MO('1r', '1r', '1r', '1r', '1r', '1r', x=2), '“6 − 2 = **4** riyals.”'),
        S('Take away 40 dirhams', B(75, x={'t': 4}), '“75 − 40 = **35** dirhams. **QR 4 and 35 dh**”')], (_c34, 'QR 3 and 40 dh', 'QR 13 and 80 dh'), use=COINS),
    W('QR 4 and 75 dh', 'Forgot the dirhams', 'Took away the 2 riyals but copied the 75. The 40 dirhams must go too.', 'Do 2 subtractions: riyals and dirhams.', [
        S('Put them in 2 columns', TB(['riyals', 'dirhams'], [6, 75], ['− 2', '− 40'], h=1, hi=[(2, None)]), '“What do I take away? 2 riyals **and** 40 dirhams.”'), S('Take away 40 dirhams', B(75, x={'t': 4}), '“75 − 40 = **35** dirhams.”'),
        S('Write both numbers', TB(['riyals', 'dirhams'], [6, 75], ['− 2', '− 40'], [4, 35], h=1, hi=[(3, None)]), '“4 riyals and 35 dirhams. **QR 4 and 35 dh**”')], (_c34, 'QR 3 and 40 dh', 'QR 3 and 60 dh'), use=COINS)])]

_c35 = 'A pen costs QR 2 and 40 dh. You pay QR 5. How much change?'
D['g2-find-change-us-dollars-cents'] = [Q('QR 10 − QR 3 = QR 7', 'QR 7', [
    W('QR 13', 'Added', 'Added the price: **10 + 3 = 13**. Change is what you get **back**. It is less than you paid.', 'Change: what is left of your 10 riyals.', [
        S('Show QR 10', MO(*['1r'] * 10), '“I have 10 riyals. The cap costs 3.”'), S('Pay for the cap', MO(*['1r'] * 10, x=3), '“3 riyals go to the shop.”'),
        S('Count what is left', R(10, 3, 7, 'b', v=(3, 7)), '“7 are left. The change is **QR 7**.”')], ('A ball costs QR 4. You pay QR 10. How much change?', 'QR 6', 'QR 14'), use=COINS)], short='A cap for QR 3'),
    Q('QR 5 − QR 1 and 30 dh = QR 3 and 70 dh', 'QR 3 and 70 dh', [
    W('QR 4 and 30 dh', 'Copied the 30 dirhams', 'Took QR 1 from QR 5 and copied the 30 dh. But the 30 dh must be paid too.', 'Count up from the price to QR 5.', [
        S('Start at the price', NL(1, 5, 1, t=[(i, f'QR {i}') for i in range(1, 6)], m=[(1.3, 'price', 'r')]), '“The pencil is QR 1 and 30 dh. I count up to QR 5.”'),
        S('Go to the next riyal', NL(0, 100, 10, t=[(0, 'QR 1'), (30, '30 dh'), (100, 'QR 2')], j=[(30, 100, '70 dh')]), '“From 30 dh to the next riyal is **70 dirhams**.”'),
        S('Then count the riyals', NL(1, 5, 1, t=[(i, f'QR {i}') for i in range(1, 6)], j=[(1.3, 2, '70 dh'), (2, 5, 'QR 3')]), '“QR 2 to QR 5 is 3 riyals. The change is **QR 3 and 70 dh**.”')], (_c35, 'QR 2 and 60 dh', 'QR 3 and 40 dh'), use=COINS),
    W('QR 4 and 70 dh', 'Forgot the opened riyal', 'Found 100 − 30 = 70 dirhams. Then forgot that 1 riyal was changed to coins.', '1 riyal is now coins. Only 4 riyals are left.', [
        S('Change 1 riyal to coins', MO('1r', '1r', '1r', '1r', '50d', '50d'), '“5 riyals are now **4** riyals and 100 dirhams.”'), S('Take away the price', TB(['riyals', 'dirhams'], [4, 100], ['− 1', '− 30'], h=1, hi=[(1, None)]), '“The price is 1 riyal and 30 dirhams. I start with **4** riyals.”'),
        S('Write the change', TB(['riyals', 'dirhams'], [4, 100], ['− 1', '− 30'], [3, 70], h=1, hi=[(3, None)]), '“4 − 1 = 3 and 100 − 30 = 70. **QR 3 and 70 dh**”')], (_c35, 'QR 2 and 60 dh', 'QR 3 and 60 dh'), show=2, use=COINS)], short='A pencil for QR 1 and 30 dh')]


# ---------------------------------------------------------------- time
_c36 = 'Draw the hands for 3:40.'
D['g2-tell-the-time-to-5-minutes'] = [Q('8:20: long hand on 4, short hand just past 8', 'Long on 4, short past 8', [
    W('Long hand on 2', 'Thinks 20 is the number 2', 'Put the long hand on 2. The 2 is 10 minutes, so this clock shows 8:10.', 'Count in 5s from 12: 5, 10, 15, 20.', [
        S('Count the minutes in 5s', CK((None, 20), five=1, hi='m'), '“Start at 12. 5, 10, 15, **20**. I stop at the **4**.”'), S('Compare 2 and 4', CK((8, 10, '8:10'), (8, 20, '8:20'), hi='m'), '“Long hand on 2: 10 minutes. Long hand on **4**: 20 minutes.”'),
        S('Show 8:20', CK((8, 20, '8:20')), '“Long hand on **4**. Short hand a little past 8.”')], (_c36, 'Long hand on 8', 'Long hand on 4'), show=0, use=CLOCK),
    W('Hands swapped', 'Mixed up the 2 hands', 'Put the short hand near 4 and the long hand on 8. The short hand shows the hour.', 'Short hand: hour. Long hand: minutes.', [
        S('Name the hands', CK((8, None, 'hour'), (None, 20, 'minutes')), '“The **short** hand is the hour. The **long** hand is the minutes.”'), S('Put the short hand near 8', CK((8, 20), hi='h'), '“The hour is 8. The short hand is a little past **8**.”'),
        S('Put the long hand on 4', CK((8, 20, '8:20'), hi='m', five=1), '“5, 10, 15, 20. The long hand is on **4**. This is 8:20.”')], (_c36, 'Long on 8, short past 3', 'Long near 3, short on 8'), show=0, use=CLOCK),
    W('Short hand on 8', 'Short hand did not move', 'Put the short hand exactly on 8. That is for 8:00. At 8:20 it has moved a little.', 'The short hand moves slowly from 8 to 9.', [
        S('Show 8:00', CK((8, 0, '8:00'), hi='h'), '“At 8:00 the short hand is exactly on 8.”'), S('Move the long hand', CK((8, 0, '8:00'), (8, 20, '8:20'), (9, 0, '9:00'), hi='h'), '“When the long hand moves, the short hand moves too.”'),
        S('Show 8:20', CK((8, 20, '8:20')), '“Long hand on 4. Short hand **between 8 and 9**.”')], (_c36, 'Short between 3 and 4', 'Short exactly on 3'), use=CLOCK)])]

_c37 = 'Draw a clock at 6:50. What time is it?'
D['g2-read-time-on-a-digital-clock'] = [Q('The clock shows 9:45', '9:45', [
    W('10:45', 'Read the next hour', 'The short hand is near 10, so the student read 10. But it is not 10:00 yet.', 'The hour is the number the short hand passed.', [
        S('Look at the short hand', CK((9, 45), hi='h'), '“It is **between** 9 and 10. It did not get to 10.”'), S('Compare 9:00, 9:45, 10:00', CK((9, 0, '9:00'), (9, 45, '9:45'), (10, 0, '10:00'), hi='h'), '“The hour is still **9** until 10:00.”'),
        S('Read the minutes', CK((9, 45, '9:45'), five=1, hi='m'), '“Long hand on 9: count in 5s to 45. It is **9:45**.”')], (_c37, '6:50', '7:50'), use=CLOCK),
    W('9:09', 'Read the 9, not 45', 'Read the number at the long hand. For minutes, each number is 5 more minutes.', 'Count in 5s from 12 to the long hand.', [
        S('Find the long hand', CK((9, 45), hi='m'), '“The long hand shows the minutes. It is on the 9.”'), S('Count in 5s', CK((None, 45), five=1, hi='m'), '“5, 10, 15, 20, 25, 30, 35, 40, **45**.”'),
        S('Write the time', E('**9 : 45**'), '“Hour first, then minutes. **9:45**”')], (_c37, '6:50', '6:10'), use=CLOCK)])]

_c38 = 'You eat dinner at 7:00. a.m. or p.m.?'
D['g2-use-am-and-pm'] = [Q('Breakfast at 8:00 is a.m.', 'a.m.', [
    W('p.m.', 'Mixed up a.m. and p.m.', 'Thinks p.m. is the morning. p.m. starts at noon, 12:00 in the day.', 'a.m.: before noon. p.m.: after noon.', [
        S('Show the whole day', day(), '“a.m. is from midnight to noon. p.m. is from noon to midnight.”'), S('Find breakfast', day((8, 'breakfast 8:00')), '“Breakfast is in the morning. It is before noon.”'),
        S('Say it', E('8:00 ((a.m.))'), '“Morning is a.m. Breakfast is at **8:00 a.m.**”')], (_c38, 'p.m.', 'a.m.')),
    W('Circled both', 'Thinks both are right', '8:00 comes 2 times each day. But we eat **breakfast** in the morning only.', 'Look for the clue: breakfast.', [
        S('Find 8:00 two times', day((8, '8:00'), (20, '8:00')), '“8:00 comes 2 times: in the morning and in the evening.”'), S('Circle the clue', E('You eat', '((breakfast)) at 8:00'), '“When do you eat breakfast? In the **morning**.”'),
        S('Choose one', day((8, '8:00 a.m.')), '“Morning is before noon. It is **8:00 a.m.**”')], (_c38, 'p.m.', 'Both'))])]

D['g2-years-months-and-days'] = [Q('A year has 365 days, a leap year has 366', '365 and 366', [
    W('366 and 365', 'Swapped the 2 numbers', 'Gave the extra day to every year. Only a **leap year** has 1 more day.', 'Leap year: 1 day **more**. 365 + 1 = 366.', [
        S('Show a year', BM([(365, '365')], l=['year']), '“Most years have **365** days.”'), S('Add the leap day', BM([(300, '365')], [(300, '365'), (50, '1', 'y')], l=['year', 'leap year']), '“A leap year gets **1 more day**: February 29.”'),
        S('Write both', TB(['a year', 'a leap year'], [365, 366], h=1), '“A year: **365**. A leap year: **366**.”')], ('How many days has February in a leap year?', '29', '28'), use='a calendar')], short='Year and leap year'),
    Q('5 weeks > 1 month', '>', [
    W('<', 'Thinks a month is always more', 'Saw “month”, the bigger unit, and did not count the days. There are 5 weeks.', 'Change both to days: 35 and 31.', [
        S('Count the days in 5 weeks', TB(['weeks', 1, 2, 3, 4, 5], ['days', 7, 14, 21, 28, 35], hi=[(1, 5)]), '“7, 14, 21, 28, **35** days.”'), S('Compare with a month', LB(('5 weeks', 35, 'b', '35 days'), ('1 month', 31, 'y', '31 days')), '“The longest month has 31 days.”'),
        S('Write the sign', E('35 ((>)) 31'), '“35 is more than 31. 5 weeks is **more**.”')], ('Write <, > or =.  13 months ? 1 year', '>', '<'), use='a calendar'),
    W('=', 'Thinks 5 weeks is 1 month', 'Thinks a month is 5 weeks. A calendar page can have 5 rows, but not every row is a full week.', 'Most months are 4 weeks and a few days.', [
        S('Show 4 weeks', BM([(7, '7'), (7, '7'), (7, '7'), (7, '7')], top='4 weeks = 28 days'), '“7, 14, 21, 28. A month is 28 to 31 days.”'), S('Compare with 5 weeks', LB(('5 weeks', 35, 'b', '35 days'), ('1 month', 31, 'y', '31 days')), '“5 full weeks is **35 days**. No month is so long.”'),
        S('Write the sign', E('35 ((>)) 31'), '“35 is more than 31. 5 weeks is **more** than 1 month.”')], ('Write <, > or =.  10 weeks ? 2 months', '>', '='), use='a calendar')], short='5 weeks ? 1 month')]

_c40 = '3 days = ? hours'
_t40 = TB(['1 day', '2 days', '3 days', '4 days'], [24, 48, 72, 96], h=1, hi=[(1, 3)])
D['g2-days-and-hours'] = [Q('1 day = 24 hours', '24', [
    W('12', 'Counted one turn of the clock', 'The clock shows 12 hours. But the short hand goes round **2 times** in one day.', '12 hours a.m. and 12 hours p.m.', [
        S('Look at the clock', CK((12, 0), hi='h'), '“One time round is **12** hours. Is that the whole day?”'), S('Show the whole day', day((6, 'round 1'), (18, 'round 2')), '“a.m. is 12 hours. p.m. is 12 hours. 2 times round.”'),
        S('Add them', BM([(12, '12', 'y'), (12, '12', 'b')], top='24 hours'), '“12 + 12 = 24. 1 day is **24 hours**.”')], ('From noon today to noon tomorrow: how many hours?', '24', '12'), use=CLOCK)], short='1 day = ? hours'),
    Q('4 days = 96 hours', '96', [
    W('28', 'Added 24 and 4', 'Added the 2 numbers: **24 + 4 = 28**. But **each** day has 24 hours.', 'Add 24 four times, one for each day.', [
        S('Draw 4 days', BM([(1, '24'), (1, '24'), (1, '24'), (1, '24')], top='4 days'), '“Each day has 24 hours. Here are **4** days.”'), S('Add 24 for each day', L(96, (0, 24, '+ 24'), (24, 48, '+ 24'), (48, 72, '+ 24'), (72, 96, '+ 24')), '“24, 48, 72, **96**.”'),
        S('Write the hours', _t40, '“4 days is **96 hours**.”')], (_c40, '72', '27'), use=BLOCKS),
    W('86', 'Lost the new ten', 'Added the ones, **4 + 4 + 4 + 4 = 16**, wrote the 6 and forgot the new ten.', '16 ones is 1 new ten and 6 ones.', [
        S('Make 24 four times', B((0, 8, 16), n={'o': 10}), '“8 tens and 16 ones.”'), S('Exchange 10 ones', B(96, n={'t': 1}), '“10 ones make 1 new ten. Now I have **9** tens.”'),
        S('Check with the table', _t40, '“24, 48, 72, 96. 4 days is **96 hours**.”')], (_c40, '72', '62'), use=BLOCKS)], short='4 days = ? hours')]

_c41 = '2 minutes and 15 seconds = ? seconds'
_b41 = BM([(60, '60'), (60, '60'), (60, '60'), (30, '25', 'y')], top='3 min and 25 s')
D['g2-minutes-and-seconds'] = [Q('3 minutes and 25 seconds = 205 seconds', '205', [
    W('325', 'Put 3 next to 25', 'Wrote 3 and 25 next to each other, as if 1 minute is 100 seconds. It is **60** seconds.', '3 minutes is 60 + 60 + 60 = 180 seconds.', [
        S('Show 1 minute', CK((None, 0, '1 minute'), five=2), '“One time round is **60** seconds, not 100.”'), S('Change each minute', _b41, '“3 minutes: 60, 120, **180** seconds.”'),
        S('Add the 25 seconds', L(205, (180, 185, '+ 5'), (185, 205, '+ 20')), '“180 + 25 = 205. It is **205 seconds**.”')], (_c41, '135', '215'), use='a clock with a second hand'),
    W('28', 'Added 3 and 25', 'Added the numbers: **3 + 25 = 28**. But the 3 is minutes, not seconds.', 'Change the minutes to seconds first.', [
        S('Circle the units', E('3 ((minutes))', '25 ((seconds))'), '“The units are not the same. I cannot add them yet.”'), S('Change each minute', _b41, '“3 minutes: 60, 120, **180** seconds.”'),
        S('Add the seconds', E('180 + 25 = **205**'), '“Now all are seconds. It is **205 seconds**.”')], (_c41, '135', '17'), use='a clock with a second hand')], short='3 min and 25 s'),
    Q('245 seconds is not 2 minutes 45 seconds', 'No: 4 minutes, 5 seconds', [
    W('Yes', 'Read 245 as 2 and 45', 'Cut 245 into 2 and 45. But 2 minutes is 120 seconds, not 200.', 'Take out groups of 60.', [
        S('Change 2 min and 45 s', E('60 + 60 + 45 = **165**'), '“2 minutes and 45 seconds is 165 seconds, not 245.”'), S('Take out minutes from 245', BM([(60, '60'), (60, '60'), (60, '60'), (60, '60'), (20, '5', 'y')], top='245 seconds'), '“60, 120, 180, **240**. That is 4 minutes. 5 are left.”'),
        S('Write the answer', E('245 seconds =', '**4 minutes, 5 seconds**'), '“**No.** It is 4 minutes and 5 seconds.”')], ('Is 130 seconds 1 minute and 30 seconds?', 'No: 2 min and 10 s', 'Yes'), use='a clock with a second hand')], short='Is 245 s 2 min 45 s?')]

_c42 = 'It takes 5 ? to clap 5 times. Seconds, minutes or hours?'
D['g2-units-of-time'] = [Q('It takes 10 seconds to do 5 star jumps', 'seconds', [
    W('minutes', 'Did not think how fast it is', 'Chose minutes. But 10 minutes is long: you can do many more than 5 jumps.', 'Do it! Count while you jump.', [
        S('Do 5 star jumps', TB(['jump', 1, 2, 3, 4, 5], ['count', 2, 4, 6, 8, 10]), '“Jump and count slowly: 1, 2, 3 ... to **10**.”'), S('Compare with 1 minute', LB(('5 jumps', 10, 'y', '10'), ('1 minute', 60, 'b', '60 seconds')), '“1 minute is 60 seconds. We finish long before that.”'),
        S('Choose the unit', E('10 ((seconds))'), '“Very fast things: **seconds**.”')], (_c42, 'seconds', 'minutes'), use='a timer'),
    W('hours', 'Does not know how long it is', 'Chose hours. 10 hours is longer than a day at school.', 'Match each unit to something you do.', [
        S('Match the units', TB(['1 second', 'clap'], ['1 minute', 'tie 2 shoes'], ['1 hour', 'a long lesson'], z=20), '“Second: very short. Minute: short. Hour: long.”'), S('Do 5 star jumps', TB(['jump', 1, 2, 3, 4, 5], ['count', 2, 4, 6, 8, 10]), '“Jump and count to **10**. Did it take all day? No.”'),
        S('Choose the unit', E('10 ((seconds))'), '“5 star jumps take 10 **seconds**.”')], (_c42, 'seconds', 'hours'), show=0, use='a timer')])]
