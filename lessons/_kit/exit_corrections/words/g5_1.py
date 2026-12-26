"""Grade 5, first batch: metric units, numbers to 10,000,000, powers of 10, multiplying and dividing, decimals, fractions and mixed numbers."""
import math
from kit import *

D = {}
INK, RED, BLUE, FILL, YEL, HIY = '#1A1614', '#C62828', '#0D47A1', '#7A9AC2', '#F6C96A', '#FFF1C9'
HD = ['M', 'HTh', 'TTh', 'Th', 'H', 'T', 'O']
CARDS, DISCS, LINE, STR, AREA, GRID = 'digit cards', 'place value counters', 'a number line', 'fraction strips', 'an area model', 'a hundred grid'
SHIFT = 'digit cards on a place value chart'


# ---------------------------------------------------------------- my own drawings
def s(h, p, say):
    """One step. 'Question?|No' puts the answer after the quotes."""
    a, _, b = say.partition('|'); return S(h, p, f'“{a}”' + (f' ({b})' if b else ''))
def tx(x, y, w, z=20, c=BLUE, an='middle'): return f"<text x='{x:g}' y='{y:g}' font-size='{z:g}' fill='{c}' text-anchor='{an}' font-family='Andika,Lexend,sans-serif' font-weight='700'>{w}</text>"
def ln(x, y, u, v, c=INK, w=3): return f"<path d='M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'/>"
def rect(x, y, w, h, f='#fff', k=2, c=INK): return f"<rect x='{x:g}' y='{y:g}' width='{w:g}' height='{h:g}' fill='{f}' stroke='{c}' stroke-width='{k}'/>"


def P(*rows, hi=None, n=0):
    """Whole number place value chart. A row is a word ('58036', a space is an empty box); hi = the column to look at (from the left)."""
    n = n or max(map(len, rows)); r = [list(x.rjust(n)) for x in rows]
    return TB(HD[-n:], *[[c.strip() for c in x] for x in r], h=1, z=28 if n > 5 else 32, **({'hi': [(None, hi)]} if hi is not None else {}))


def DP(*rows, w=1, d=3, hi=None, side=()):
    """Place value chart for decimals: DP('4.7', '470', w=3, d=1). w = whole places, d = decimal places, hi = the column, side = a word after each row."""
    H = (['H', 'T', 'O'] if w + d > 4 else ['Hundreds', 'Tens', 'Ones'])[3 - w:] + ['Tenths', 'Hundredths', 'Thousandths'][:d]; W = [max(58, len(h) * 9 + 10) for h in H]; X = [3 + sum(W[:i]) for i in range(len(W) + 1)]; o = ''
    for i, h in enumerate(H): o += rect(X[i], 3, W[i], 32, HIY if hi == i else '#EAF1FB') + tx(X[i] + W[i] / 2, 25, h, 15.5, INK)
    for k, r in enumerate(rows):
        a, _, b = r.partition('.'); c = list(a.rjust(w)) + list(b.ljust(d)); y = 35 + k * 52
        for i, q in enumerate(c): o += rect(X[i], y, W[i], 52, HIY if hi == i else '#fff') + (tx(X[i] + W[i] / 2, y + 38, q, 34, BLUE if hi == i else INK) if q != ' ' else '')
        if d: o += f"<circle cx='{X[w]}' cy='{y + 40}' r='6' fill='{RED}'/>"
        if len(side) > k and side[k]: o += tx(X[-1] + 10, y + 36, side[k], 22, BLUE, 'start')
    return SV(X[-1] + 4 + (max(len(q) for q in side) * 12.5 + 12 if side else 0), 38 + len(rows) * 52, o)


def DC(*g, per=5):
    """Place value counters: DC((7, 1000), (4, .1)) = 7 counters of 1,000, then 4 tenths on a new row."""
    C_ = {1: '#F2C8A0', 100: '#BFE0B8', 1000: '#BCD3F0', 10000: '#D8C3EC', 100000: '#EBC9BC', 1000000: '#F6E08A', .1: YEL, .01: '#A8D3AA', .001: '#D3BCE4'}; r = 29; o = ''; row = 0
    for n, v in g:
        for i in range(n):
            x, y = 4 + r + (i % per) * (2 * r + 6), 4 + r + (row + i // per) * (2 * r + 6); w = f(v) if v >= 1 else f'{v:g}'
            o += f"<circle cx='{x}' cy='{y}' r='{r}' fill='{C_[v]}' stroke='{INK}' stroke-width='2.4'/>" + tx(x, y + 6, w, {1: 24, 3: 21, 4: 20, 5: 18, 6: 16, 7: 14, 9: 11}[len(w)], INK)
        row += -(-n // per)
    return SV(8 + min(per, max(n for n, _ in g)) * (2 * r + 6) - 6, 8 + row * (2 * r + 6) - 6, o)


def FB(d, *parts, xp=0):
    """Fraction bars: FB(5, (9, 'b'), (3, 'y')) = 9 fifths blue, then 3 yellow. xp = the last shaded parts crossed out."""
    C = {'b': FILL, 'y': YEL, 'g': '#8DBB8F'}; Q_ = [C[c] for k, c in parts for _ in range(k)]; N = math.ceil(len(Q_) / d); per = 1 if N < 4 else 2
    W = 260 if per == 1 else 150; o = ''; k = 0
    for i in range(N):
        x, y = 3 + i % per * (W + 12), 3 + i // per * 68; w = W / d
        for j in range(d):
            k += 1; on = k <= len(Q_); o += rect(round(x + j * w, 1), y, round(w, 1), 56, Q_[k - 1] if on else '#fff', 1.6)
            if on and k > len(Q_) - xp: o += ln(x + j * w + 3, y + 12, x + j * w + w - 3, y + 44, RED) + ln(x + j * w + w - 3, y + 12, x + j * w + 3, y + 44, RED)
        o += rect(x, y, W, 56, 'none', 3.5)
    return SV(per * (W + 12) - 6, math.ceil(N / per) * 68 - 6, o)


def OV(a, b):
    """0.a × 0.b on a hundred square: a tenths across (blue), b tenths down (yellow), both = green."""
    c = 17; o = ''
    for i in range(10):
        for j in range(10): o += rect(4 + j * c, 4 + i * c, c, c, '#7FB483' if j < a and i < b else '#CBDDF2' if j < a else '#FBE9BF' if i < b else '#fff', 1)
    o += rect(4, 4, 10 * c, 10 * c, 'none', 3.5) + rect(4, 4, a * c, b * c, 'none', 3.5, RED)
    return SV(250, 204, o + tx(4 + a * c / 2, 198, f'0.{a}', 22) + tx(182, 4 + b * c / 2 + 8, f'0.{b}', 22, BLUE, 'start'))


def glass(tall=0, full=0):
    """A drinking glass: tall = the arrow for its height, full = water in it."""
    o = (f"<path d='M44 60H116L108 150H52Z' fill='#9CC7E8'/>" if full else '') + f"<path d='M38 14L52 150H108L122 14' fill='none' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
    if tall: o += ln(146, 16, 146, 148, RED, 4) + ln(137, 28, 146, 16, RED, 4) + ln(155, 28, 146, 16, RED, 4) + ln(137, 136, 146, 148, RED, 4) + ln(155, 136, 146, 148, RED, 4) + tx(162, 90, 'cm', 26, RED, 'start')
    if full: o += tx(80, 112, 'mL', 28, INK)
    return SV(204 if tall else 160, 158, o)


def KIDS(d, *p, top=()): return GM(list(top or ['?'] * len(p)), [d], [[str(x) for x in p]])   # the area model for division
def parts_(*r, hi=None): return TB(['Wholes', 'Parts'], *r, h=1, z=30, **({'hi': hi} if hi else {}))
def hop(end, st, n, word=None, **o):
    """n equal jumps of st from 0, on a line to end."""
    g = lambda v: f'{v:g}'; return NL(0, end, st, t=[(round(i * st, 3), g(round(i * st, 3))) for i in range(round(end / st) + 1)], j=[(i * st, (i + 1) * st, word or str(i + 1)) for i in range(n)], **o)


# ================================================================ measures and numbers to 10,000,000
D['g5-metric-measures'] = [Q('The best unit for the capacity of a glass is mL', 'mL', [
    W('L', 'Picked a unit that is too big', 'Knows L is for capacity, but 1 liter is a big bottle. A glass holds much less.', '1 liter fills about 4 glasses.', [
        s('Show 1 liter', JG((1000, 1000, '1 liter', 250)), 'This holds 1 liter. 1 liter is 1,000 mL.'),
        s('Pour it into glasses', OB((4, 'cup', 'b'), z=52), '1 liter fills about **4** glasses. Is one glass 1 liter?|No'),
        s('Measure 1 glass', JG((250, 1000, '1 glass', 250)), '1 glass holds about 250 mL. The best unit is **mL**.')],
        ('Best unit for the capacity of a teacup: mL or L?', 'mL', 'L'), use='a 1 liter bottle and a glass'),
    W('g', 'Thought of how heavy it is', 'g (grams) tells how **heavy** a thing is. Capacity is how much the glass **holds**.', 'Capacity = how much it holds.', [
        s('Say the word capacity', glass(full=1), 'Capacity is how much a glass can **hold**.'),
        s('Match the unit to the job', TB(['g, kg', 'how heavy'], ['mL, L', 'how much it holds'], ['cm, m', 'how long'], hi=[(1, None)]), 'Which units tell how much it holds?|mL and L'),
        s('Pick the small one', TB(['a spoon', '5 mL'], ['a glass', '250 mL'], ['a big bottle', '1 L'], hi=[(1, None)]), 'A glass is smaller than a big bottle. The best unit is **mL**.')],
        ('Best unit for the capacity of a spoon: mL, g or cm?', 'mL', 'g'), use='a glass and water'),
    W('cm', 'Thought of how tall it is', 'cm tells how **long or tall** a thing is. Capacity is how much the glass **holds**.', 'cm = how tall. mL = how much it holds.', [
        s('Show how tall it is', glass(tall=1), 'We measure how tall with a ruler. That is **cm**.'),
        s('Show how much it holds', glass(full=1), 'We fill it with water. That is **capacity**.'),
        s('Pick the unit', TB(['how tall', 'cm'], ['how much it holds', 'mL'], hi=[(1, None)]), 'The question says capacity. The best unit is **mL**.')],
        ('Best unit for the capacity of a bathtub: L, cm or g?', 'L', 'cm'), use='a glass, a ruler and water')])]

D['g5-numbers-to-1000000'] = [Q('The 4 in 472,692 is worth 400,000', '400,000', [
    W('4,000', 'Counted it as thousands', 'Saw 4 before the comma and said 4 thousands. The 4 is in the hundred thousands.', 'Name the place: hundred thousands.', [
        s('Read the thousands', TB(['thousands', 'the rest'], ['472', '692'], h=1, z=36, hi=[(1, 0)]), 'We have **472** thousands, not 4 thousands.'),
        s('Find the 4', P('472692', hi=0), 'The 4 is under HTh. That is **hundred thousands**.'),
        s('Make 4 hundred thousands', DC((4, 100000), per=4), '100,000, 200,000, 300,000, **400,000**. The 4 is worth **400,000**.')],
        ('What is the value of the 3 in 358,214?', '300,000', '3,000'), use=DISCS),
    W('4', 'Wrote the digit', 'Wrote the digit 4, not what it is worth in this number.', 'Digit and place: 4 hundred thousands.', [
        s('Point to the 4', P('472692', hi=0), 'The digit is 4. What place is it in?|hundred thousands'),
        s('Make it', DC((4, 100000), per=4), 'Each counter is 100,000. I have 4 of them.'),
        s('Write the value', E('4 hundred thousands', '= **400,000**'), 'The digit is 4. Its value is **400,000**.')],
        ('What is the value of the 6 in 617,250?', '600,000', '6'), use=DISCS)], short='Value of the 4'),
    Q('604,821 = 600,000 + 4,000 + 800 + 20 + 1', '4,000 and 800', [
    W('4,000 and 80', 'Put the 8 in the tens', 'Wrote the 8 as 8 tens. The 8 is in the hundreds, and the tens are already there: 20.', '8 is in the hundreds: 800.', [
        s('Find the 8', P('604821', hi=3), 'The 8 is under H. That is **hundreds**.'),
        s('Make the parts', DC((4, 1000), (8, 100)), '4 thousands is 4,000. 8 hundreds is **800**.'),
        s('Check: add the parts', TB(['600,000'], ['4,000'], ['800'], ['20'], ['1'], hi=[(1, 0), (2, 0)]), 'All together: 604,821. The missing parts are **4,000 and 800**.')],
        ('205,947 = 205,000 + ? + 47', '900', '90'), use=DISCS)], short='Break apart 604,821')]

D['g5-numbers-to-10000000'] = [Q('Three million, twenty thousand, five hundred three', '3,020,503', [
    W('3,20,503', 'Left out a 0', 'Wrote 20 after the comma. A group after a comma always has **3** digits: 020.', '3 digits after each comma: 020.', [
        s('Say it in groups', TB(['millions', 'thousands', 'ones'], ['3', '20', '503'], h=1, z=34, hi=[(1, 1)]), 'After a comma we need 3 digits. Does 20 have 3 digits?|No'),
        s('Find the empty box', P('3 20503', hi=1), 'There are no hundred thousands. The box is **empty**.'),
        s('Put a 0 in it', P('3020503', hi=1), '**0** holds the place. The number is **3,020,503**.')],
        ('Write: five million, forty thousand, two hundred six.', '5,040,206', '5,40,206'), show=2, use=SHIFT),
    W('3,200,503', 'Put the 0 after the 20', 'Wrote 200 thousand, not 20 thousand. The 0 has to go in front: 020.', '20 thousand is 2 ten thousands.', [
        s('Make twenty thousand', DC((2, 10000)), '10,000, 20,000. That is **2** ten thousands.'),
        s('Put the 2 under TTh', P('3 20503', hi=2), 'The 2 goes under **TTh**. Which box is empty?|HTh'),
        s('Put 0 in the empty box', P('3020503', hi=1), '3 million, 20 thousand, 503. The number is **3,020,503**.')],
        ('Write: six million, thirty thousand, four hundred one.', '6,030,401', '6,300,401'), show=2, use=SHIFT)], short='Write the numeral'),
    Q('The 4 in 2,741,906 is worth 40,000', '40,000', [
    W('4,000', 'Counted it as thousands', 'Said 4 thousands. In 741 thousands, the 1 is the thousands digit. The 4 is one place to the left.', 'Name the places: TTh.', [
        s('Read the thousands', TB(['millions', 'thousands', 'ones'], ['2', '741', '906'], h=1, z=34, hi=[(1, 1)]), 'We have 741 thousands: 700 and **40** and 1.'),
        s('Find the 4', P('2741906', hi=2), 'The 4 is under TTh. That is **ten thousands**.'),
        s('Make 4 ten thousands', DC((4, 10000), per=4), '10,000, 20,000, 30,000, **40,000**. The 4 is worth **40,000**.')],
        ('What is the value of the 5 in 3,852,140?', '50,000', '5,000'), use=DISCS)], short='Value of the 4')]

GR3 = lambda a, b, c, **o: TB(['millions', 'thousands', 'ones'], [a, b, c], h=1, z=34, **o)
D['g5-read-and-write-numbers-to-10000000'] = [Q('Two million, eighty-three thousand, twelve', '2,083,012', [
    W('2,83,12', 'Left out the 0s', 'Wrote only the digits heard: 2, 83, 12. After a comma there are always **3** digits.', '3 digits after each comma.', [
        s('Say it in groups', GR3('2', '83', '12', hi=[(1, 1), (1, 2)]), 'Do 83 and 12 have 3 digits?|No'),
        s('Find the empty boxes', P('2 83 12', n=7), 'No hundred thousands. No hundreds. **2** boxes are empty.'),
        s('Fill them with 0', P('2083012'), 'The 0s hold the places. The number is **2,083,012**.')],
        ('Write: six million, forty-one thousand, eighteen.', '6,041,018', '6,41,18'), show=2, use=SHIFT)], short='Write in digits'),
    Q('Half a million = 500,000', '500,000', [
    W('50,000', 'Halved 100,000', '50,000 is half of **100,000**. 1 million is 10 times as big.', '1 million is 1,000 thousands.', [
        s('Say 1 million in thousands', E('1 million', '= **1,000** thousands'), '1 million is 1,000 thousands.'),
        s('Find the middle', NL(0, 1000000, 100000, t=[(0, '0'), (500000, '500,000'), (1000000, '1,000,000')], m=[(500000, 'half', 'r')]), 'The middle of 0 and 1 million is **500 thousand**.'),
        s('Check: double it', BM([(1, '500,000'), (1, '500,000', 'b')], top='1,000,000'), 'Two of them make 1 million. Half a million is **500,000**.')],
        ('Write a quarter of a million in digits.', '250,000', '25,000'), use=LINE)], short='Half a million'),
    Q('4,505,604 = four million, five hundred five thousand, ...', 'five hundred five thousand', [
    W('five hundred fifty', 'Read 505 as 550', 'Wrote “five hundred **fifty** thousand”. That is 550 thousand. We have 505 thousand.', '505: 0 tens and 5 ones.', [
        s('Look at the thousands', GR3('4', '505', '604', hi=[(1, 1)]), 'Read this group first: 505. Then say thousand.'),
        s('Compare 505 and 550', V([5, 0, 5], [5, 5, 0]), '505 has 0 tens and **5 ones**. 550 has 5 tens.'),
        s('Say all of it', E('five hundred **five**', 'thousand'), 'Four million, **five hundred five thousand**, six hundred four.')],
        ('Write 303 in words.', 'three hundred three', 'three hundred thirty'), use=CARDS)], short='Write in words')]

D['g5-powers-of-10'] = [Q('5,241 × 100 = 524,100', '524,100', [
    W('52,410', 'Moved only 1 place', 'Moved the digits 1 place: **5,241 × 10 = 52,410**. × 100 is × 10 and × 10 again.', '× 100: 2 places to the left.', [
        s('Break 100 apart', E('100 = 10 × 10'), 'How many times do we multiply by 10?|2 times'),
        s('Move 1 place, then 1 more', P('5241', '52410', '524100'), '× 10: 52,410. × 10 again: **524,100**. That is 2 places.'),
        s('Say it in hundreds', E('5,241 hundreds', '= **524,100**'), '5,241 × 100 is 5,241 hundreds. That is **524,100**.')],
        ('3,628 × 100 =', '362,800', '36,280'), use=SHIFT)], short='5,241 × 100'),
    Q('5,241 is one-tenth the size of 52,410', '5,241', [
    W('524,100', 'Made it 10 times as big', 'Multiplied: **52,410 × 10 = 524,100**. One-tenth the size is smaller: ÷ 10.', 'One-tenth is smaller. Divide by 10.', [
        s('Show one-tenth', FR((1, 10)), 'One-tenth is 1 of 10 equal parts. Is it smaller or bigger?|smaller'),
        s('Move 1 place right', P('52410', '5241'), '÷ 10: every digit moves **1 place right**.'),
        s('Check with × 10', E('5,241 × 10 = 52,410'), '10 of them make 52,410. The number is **5,241**.')],
        ('What is one-tenth the size of 37,680?', '3,768', '376,800'), use=SHIFT)], short='One-tenth the size'),
    Q('46 × 10 × 10 is not the same as 46 × 20', 'No', [
    W('Yes', 'Added the two 10s', 'Added **10 + 10 = 20**. But × 10 and × 10 again is × 100.', '10 × 10 = 100, not 20.', [
        s('Multiply by 10, two times', TB(['46', ''], ['× 10', '460'], ['× 10 again', '4,600'], hi=[(2, None)]), '46 × 10 = 460. 460 × 10 = **4,600**.'),
        s('Look at 10 × 10', DG((100, '10 × 10'), (20, '10 + 10')), '10 groups of 10 is **100**. Two 10s added is only 20.'),
        s('Compare the answers', TB(['46 × 100', '4,600'], ['46 × 20', '920']), '4,600 and 920 are not the same. The answer is **No**.')],
        ('Is 35 × 10 × 10 the same as 35 × 20?', 'No', 'Yes'), use=GRID)], short='Yes or No')]

FIVE = lambda w, **o: NL(0, 10, 2, t=[(0, '0'), (10, '10,000,000')], j=[(2 * i, 2 * i + 2, w or str(i + 1)) for i in range(5)], **o)
D['g5-number-line-to-10000000'] = [Q('0 to 10,000,000 in 5 parts: each is 2,000,000', '2,000,000', [
    W('1,000,000', 'Divided by 10', 'Divided 10 million by 10. This line has **5** parts, not 10.', 'Count the parts. Divide by 5.', [
        s('Count the parts', FIVE(''), 'Count the jumps, not the marks: 1, 2, 3, 4, **5**.'),
        s('Share 10 million', BM([(1, '2'), (1, '2', 'b'), (1, '2'), (1, '2', 'b'), (1, '2')], top='10 million'), '10 million ÷ 5. Each part is **2 million**.'),
        s('Count along the line', NL(0, 10, 2, t=[(v, str(v)) for v in range(0, 11, 2)], m=[(10, '10 million', 'b')]), 'In millions: 2, 4, 6, 8, 10. Each interval is **2,000,000**.')],
        ('0 to 1,000,000 in 4 equal parts. How big is each part?', '250,000', '100,000'), use=LINE),
    W('2,500,000', 'Counted the marks in the middle', 'Counted the 4 marks between the ends and divided 10 million by 4. There are **5** parts.', 'Count the spaces, not the marks.', [
        s('Look at the marks', NL(0, 10, 2, t=[(0, '0'), (10, '10,000,000')], m=[(2, '1', 'b'), (4, '2', 'b'), (6, '3', 'b'), (8, '4', 'b')]), '4 marks in the middle. Are the marks the parts?|No'),
        s('Count the jumps', FIVE(''), 'Each part is a **space**. 1, 2, 3, 4, **5** spaces.'),
        s('Share 10 million', BM([(1, '2'), (1, '2', 'b'), (1, '2'), (1, '2', 'b'), (1, '2')], top='10 million'), '10 million ÷ 5 = 2 million. Each interval is **2,000,000**.')],
        ('Draw 0 to 6,000,000 in 3 equal parts. How big is each part?', '2,000,000', '3,000,000'), use=LINE),
    W('200,000', 'Lost a 0', 'Knew 10 ÷ 5 = 2, but wrote 2 hundred thousands, not 2 millions.', '10 million ÷ 5 = 2 million.', [
        s('Test it', TB(['1 jump', '200,000'], ['5 jumps', '1,000,000']), '5 jumps of 200,000 make only 1 million. Is that 10 million?|No'),
        s('Share 10 million', BM([(1, '2'), (1, '2', 'b'), (1, '2'), (1, '2', 'b'), (1, '2')], top='10 million'), '10 **million** ÷ 5 = 2 **million**.'),
        s('Write 2 million', P('2000000', hi=0), '2 millions, then six 0s. Each interval is **2,000,000**.')],
        ('0 to 9,000,000 in 3 equal parts. How big is each part?', '3,000,000', '300,000'), use='a place value chart')])]


# ================================================================ multiplying and dividing
D['g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number'] = [Q('312 × 23 = 936 + 6,240 = 7,176', '7,176', [
    W('1,560', 'Forgot the 0 in the second row', 'Multiplied by 2, not by 20: **936 + 624 = 1,560**. The 2 in 23 is 2 tens.', '312 × 20 = 6,240. Write the 0.', [
        s('Look at the 2', B(23), '23 is **2 tens** and 3 ones. The 2 is worth 20.'),
        s('Multiply by 20', P(' 624', '6240', hi=3), '312 × 2 = 624. 312 × 20 is 10 times that: **6,240**.'),
        s('Add the 2 rows', C('6240', ' 936', '+', top={0: '1'}, ans='7176'), '6,240 + 936 = 7,176. **312 × 23 = 7,176**')],
        ('213 × 32 =', '6,816', '1,065'), use=BLOCKS),
    W('6,176', 'Forgot the new thousand', 'Both rows are right. Then 9 + 2 = 11 hundreds: wrote 1 and lost the new thousand.', '11 hundreds = 1 thousand, 1 hundred.', [
        s('Add the hundreds', DC((9, 100), (2, 100)), '9 hundreds and 2 hundreds. How many?|11 hundreds'),
        s('Exchange 10 hundreds', C('6240', ' 936', '+', top={0: '1'}, hi=0, ans=' 176'), '11 hundreds is **1 thousand** and 1 hundred. Write the small 1.'),
        s('Add the new thousand', C('6240', ' 936', '+', top={0: '1'}, ans='7176'), '6 + 1 = **7** thousands. **312 × 23 = 7,176**')],
        ('241 × 23 =', '5,543', '4,543'), use=DISCS)], short='312 × 23'),
    Q('43 × 6 = 258, so 43 × 60 = 2,580', '2,580', [
    W('258', 'Forgot that 60 is 6 tens', 'Wrote the answer to 43 × 6. 60 is 10 times 6, so the answer is 10 times as big.', '60 is 10 times 6.', [
        s('Look at 6 and 60', MM((B(6), '6'), (B(60), '60')), '60 is **10 times** as big as 6.'),
        s('Make 258 ten times as big', P(' 258', '2580'), '× 10: every digit moves 1 place left. **0** fills the ones.'),
        s('Write both facts', TB(['43 × 6', '258'], ['43 × 60', '2,580'], hi=[(1, None)]), '10 times 258 is 2,580. **43 × 60 = 2,580**')],
        ('34 × 7 = 238. Find 34 × 70.', '2,380', '238'), use=BLOCKS)], short='43 × 60')]

D['g5-solve-problems-with-multiplication'] = [Q('53 × 99 = 5,300 − 53 = 5,247', '5,247', [
    W('5,299', 'Took away 1, not 1 group', 'Took away 1: **5,300 − 1 = 5,299**. 99 is 1 **group** less than 100, and each group is 53.', 'Take away 1 group: 53.', [
        s('Try a small one', A(10, 5, x=5), 'Ten 5s. I want nine 5s. I cross out one **5**, not 1.'),
        s('Look at the 100 groups', XT(0), '53 × 100 has the same answer as 100 groups of 53. The red part is 1 group: **53**.'),
        s('Take away 53', C('5300', '  53', M, top={1: '2', 2: '9', 3: '10'}, cr=[1, 2, 3], ans='5247'), 'Exchange 1 hundred for 9 tens and 10 ones. **53 × 99 = 5,247**')],
        ('42 × 99 =', '4,158', '4,199'), use='counters'),
    W('5,353', 'Added 53', 'Added one more 53: **5,300 + 53 = 5,353**. That is 53 × 101.', '99 is less than 100. Take away.', [
        s('Compare 99 and 100', NL(98, 102, 1, m=[(99, '99', 'r'), (100, '100', 'b')]), '99 is 1 **less** than 100. So the answer is less than 5,300.'),
        s('Look at the bar', XT(0), '53 × 99 is **shorter** than 53 × 100. We take 53 away.'),
        s('Take away 53', C('5300', '  53', M, top={1: '2', 2: '9', 3: '10'}, cr=[1, 2, 3], ans='5247'), 'Exchange 1 hundred for 9 tens and 10 ones. **53 × 99 = 5,247**')],
        ('35 × 99 =', '3,465', '3,535'), use=LINE),
    W('5,300', 'Stopped at 53 × 100', 'Found **53 × 100 = 5,300** and stopped. We want 99 groups, not 100.', '100 groups is 1 group too many.', [
        s('Look at the bar', XT(0), 'All of it is 100 groups of 53. We need only the **blue** part: 99 groups.'),
        s('How many too many?', TB(['100 groups', '5,300'], ['1 group', '53'], ['99 groups', '?'], hi=[(1, None)]), '100 groups is 1 group too many. Take away **53**.'),
        s('Take away 53', C('5300', '  53', M, top={1: '2', 2: '9', 3: '10'}, cr=[1, 2, 3], ans='5247'), 'Exchange 1 hundred for 9 tens and 10 ones. **53 × 99 = 5,247**')],
        ('24 × 99 =', '2,376', '2,400'), use='a paper strip')])]

D['g5-short-division'] = [Q('6,252 ÷ 4 = 1,563', '1,563', [
    W('1,010', 'Dropped what was left over', 'Divided each digit alone and dropped the leftovers: 6 ÷ 4 is 1, 2 ÷ 4 is 0, 5 ÷ 4 is 1, 2 ÷ 4 is 0.', 'What is left moves to the next digit.', [
        s('Share 6 thousands', DC((6, 1000), per=4), '4 groups get 1 each. How many thousands are left?|2'),
        s('Move the 2 on', LD(4, 6252, '1', top={1: '2'}), '2 thousands left is 20 hundreds. Now we have **22** hundreds.'),
        s('Do it for every digit', LD(4, 6252, '1563', top={1: '2', 2: '2', 3: '1'}), '22 ÷ 4 is 5, 2 left. 25 ÷ 4 is 6, 1 left. 12 ÷ 4 is 3. **1,563**')],
        ('7,416 ÷ 3 =', '2,472', '2,102'), use=DISCS)], short='6,252 ÷ 4'),
    Q('349 guests, 8 at each table: 44 tables', '44', [
    W('43', 'Left 5 guests out', '349 ÷ 8 is 43 with 5 left. 43 tables is only 344 seats, so 5 guests have no seat.', '5 guests left: 1 more table.', [
        s('Seat the guests', TB(['tables', 'seats'], ['43', '344'], ['44', '352'], h=1), '43 tables have 344 seats. How many guests have no seat?|5'),
        s('Look at the 5 guests', OB((5, 'c', 'r'), z=42), 'Can they stay without a table?|No'),
        s('Get 1 more table', G(5, w='table 44', c='b'), '43 tables and **1 more**. We need **44** tables.')],
        ('50 eggs, 6 in each box. How many boxes hold all of them?', '9', '8'), show=0, use='counters and cups'),
    W('43 r 5', 'Did not answer the question', 'The division is right. But the question asks how many **tables**, and 5 guests still need one.', 'r 5 is 5 guests. Give them a table.', [
        s('Say what each number is', TB(['43', 'full tables'], ['r 5', '5 guests left'], hi=[(1, None)]), '43 is full tables. What is the 5?|5 guests'),
        s('Seat the 5 guests', G(5, w='1 more table', c='b'), 'The 5 guests need a table too.'),
        s('Count all the tables', PW('44', '43', '1', hi='w'), '43 full tables and 1 more. We need **44** tables.')],
        ('26 children, 4 in each car. How many cars?', '7', '6 r 2'), use='counters and cups')], short='How many tables?')]

D['g5-division-using-factors'] = [Q('864 ÷ 24: 864 ÷ 4 = 216, 216 ÷ 6 = 36', '36', [
    W('20, then 4', 'Split 24 into 20 + 4', 'Divided by 20, then by 4. That is ÷ 80, because 20 × 4 = 80. We need two numbers with 24 as the **product**.', 'Use factors: 4 × 6 = 24.', [
        s('Look for a × fact', TB(['20 + 4 = 24', 'adds'], ['4 × 6 = 24', 'multiplies'], hi=[(1, None)]), 'For this way we need numbers that **multiply** to 24.'),
        s('Make 24 with equal rows', A(4, 6, lb=1), '4 rows of 6. 4 and 6 are **factors** of 24.'),
        s('Divide by 4, then by 6', TB(['864 ÷ 4', '216'], ['216 ÷ 6', '36'], hi=[(1, None)]), '864 ÷ 4 = 216. 216 ÷ 6 = 36. **864 ÷ 24 = 36**')],
        ('To find 540 ÷ 18, divide by which 2 numbers?', '3 and 6 (or 2 and 9)', '10 and 8'), use='counters'),
    W('216', 'Stopped after the first step', 'Found **864 ÷ 4 = 216** and stopped. That is only ÷ 4. We still have to divide by 6.', '4 is done. Now ÷ 6.', [
        s('Share into 4 parts', BM([(1, '216'), (1, '216', 'b'), (1, '216'), (1, '216', 'b')], top='864'), '4 parts of 216. But we need **24** parts.'),
        s('Cut each part into 6', A(4, 6, sq=1), '4 parts, 6 pieces in each. Now there are **24** pieces.'),
        s('Divide by 6', TB(['864 ÷ 4', '216'], ['216 ÷ 6', '36'], hi=[(1, None)]), '216 ÷ 6 = 36. **864 ÷ 24 = 36**')],
        ('630 ÷ 18: first 630 ÷ 3 = 210. What is 630 ÷ 18?', '35', '210'), use='a paper strip to fold'),
    W('108', 'Used the digits 2 and 4', 'Divided by 2, then by 4: 432, then 108. That is ÷ 8, because 2 × 4 = 8.', '2 × 4 is 8, not 24. Use 4 × 6.', [
        s('Look at the 2 in 24', B(24), 'The 2 is 2 **tens**. 24 is not 2 × 4.'),
        s('Make 24 with equal rows', A(4, 6, lb=1), '4 rows of 6 make 24. We use **4 and 6**.'),
        s('Divide by 4, then by 6', TB(['864 ÷ 4', '216'], ['216 ÷ 6', '36'], hi=[(1, None)]), '864 ÷ 4 = 216. 216 ÷ 6 = 36. **864 ÷ 24 = 36**')],
        ('384 ÷ 32 =', '12', '64'), use='counters')])]

D['g5-divide-by-a-2-digit-number-with-an-area-model'] = [Q('1,656 ÷ 36 = 40 + 6 = 46', '46', [
    W('Started with 50', '36 × 50 is too much', 'Started with **36 × 50 = 1,800**. That is more than 1,656, so 50 does not fit.', '36 × 40 = 1,440 fits.', [
        s('Try the tens', TB(['36 × 30', '1,080'], ['36 × 40', '1,440'], ['36 × 50', '1,800'], hi=[(1, None)]), 'Which is the biggest that fits in 1,656?|1,440. 1,800 is too much'),
        s('Take away 1,440', KIDS(36, '1,440', 216, top=[40, '?']), '1,656 − 1,440 = **216**. Write it in the second box.'),
        s('Divide what is left', KIDS(36, '1,440', 216, top=[40, 6]), '36 × 6 = 216. 40 + 6 = 46. **1,656 ÷ 36 = 46**')],
        ('1,512 ÷ 42: do we start with 30 or 40?', '30', '40'), show=0, use=AREA),
    W('406', 'Wrote 40 and 6 side by side', 'Found 40 and 6, but wrote them side by side: 406. We **add** the two parts.', 'Add the top numbers: 40 + 6.', [
        s('Look at the top', KIDS(36, '1,440', 216, top=[40, 6]), 'The top is 40 and 6. Now put them together.'),
        s('Add the parts', B(46), '4 tens and 6 ones. **40 + 6 = 46**'),
        s('Check the size', TB(['36 × 40', '1,440'], ['36 × 46', '1,656'], ['36 × 400', '14,400'], hi=[(1, None)]), '406 is much too big. **1,656 ÷ 36 = 46**')],
        ('1,344 ÷ 42 =', '32', '302'), use=BLOCKS)], short='1,656 ÷ 36'),
    Q('896 ÷ 28 = 30 + 2 = 32', '32', [
    W('30', 'Forgot the 56 left', 'Stopped after **28 × 30 = 840**. 896 − 840 = 56, so 56 are still left.', '56 are left. Divide them too.', [
        s('Show what is done', KIDS(28, 840, '?', top=[30, '?']), '28 × 30 = 840. We have 896. How many are left?|56'),
        s('Divide the 56', KIDS(28, 840, 56, top=[30, 2]), '28 and 28 make 56. Write **2** on top.'),
        s('Add the top', PW('32', '30', '2', hi='w'), '30 + 2 = 32. **896 ÷ 28 = 32**')],
        ('1,058 ÷ 23 =', '46', '40'), use=AREA)], short='896 ÷ 28')]

D['g5-introduction-to-long-division'] = [Q('714 ÷ 42 = 17', '17', [
    W('1 r 29', 'Did not bring down the 4', 'Did 71 − 42 = 29 and stopped. The 71 is 71 **tens**. The 4 ones are still there.', 'Bring down the 4. Now it is 294.', [
        s('Divide the 71 tens', LD(42, 714, ' 1', ['−42', '29']), '42 goes into 71 one time. **29** tens are left.'),
        s('Bring down the 4', LD(42, 714, ' 1', ['−42', '294']), '29 tens and 4 ones is **294**. We are not done.'),
        s('Divide 294', LD(42, 714, ' 17', ['−42', '294', '−294', '  0']), '42 × 7 = 294. Nothing is left. **714 ÷ 42 = 17**')],
        ('782 ÷ 34 =', '23', '2 r 10'), use='squared paper'),
    W('16 r 42', 'Stopped 1 group too early', 'Took **42 × 6 = 252** and had 42 left. But 42 is one more group.', 'What is left must be less than 42.', [
        s('Look at what is left', LD(42, 714, ' 16', ['−42', '294', '−252', ' 42']), '42 is left. Can I make one more group of 42?|Yes'),
        s('Try 1 more', TB(['42 × 6', '252'], ['42 × 7', '294'], ['42 × 8', '336'], hi=[(1, None)]), '6 is too small. 42 × **7** is 294.'),
        s('Write 7', LD(42, 714, ' 17', ['−42', '294', '−294', '  0']), 'Now 0 is left. **714 ÷ 42 = 17**')],
        ('612 ÷ 36 =', '17', '16 r 36'), use='a list of 42 × 1, 42 × 2 ...')], short='714 ÷ 42'),
    Q('6,120 ÷ 17 = 360, so 6,480 ÷ 18 = 360', '18', [
    W('16', 'Went 1 down, not 1 up', 'Thought a bigger total needs a smaller divisor. More in all, with the same 360 in each group, needs **more** groups.', 'One more group of 360: 18.', [
        s('Say it in groups', TB(['total', 'groups of 360'], ['6,120', '17'], ['6,480', '?'], h=1), '17 groups of 360 make 6,120. Now we have more.'),
        s('How much more?', L(6480, (6120, 6480, '+ 360')), '6,480 − 6,120 = 360. That is **1 more** group.'),
        s('Count the groups', TB(['total', 'groups of 360'], ['6,120', '17'], ['6,480', '18'], h=1, hi=[(2, None)]), '17 groups and 1 more is 18. The missing number is **18**.')],
        ('2,250 ÷ 15 = 150. 2,400 ÷ ? = 150', '16', '14'), use='counters in cups')], short='Find the missing number')]

LONG = LD(18, 834, ' 46', ['−72', '114', '−108', '  6'], rem='r 6')
D['g5-long-division-with-remainders'] = [Q('834 ÷ 18 = 46 r 6', '46 r 6', [
    W('47', 'Rounded up', 'Found 46 with 6 left and rounded up. 47 groups of 18 is 846. We have only 834.', 'Write what is left: r 6.', [
        s('Can we make 47 groups?', TB(['18 × 46', '828'], ['18 × 47', '846']), 'We have 834. Is it enough for 846?|No'),
        s('Find what is left', L(834, (828, 834, '6 left')), '46 groups is 828. From 828 to 834 is **6**.'),
        s('Write the remainder', LONG, '46 groups and 6 left. **834 ÷ 18 = 46 r 6**')],
        ('675 ÷ 21 =', '32 r 3', '33'), use='squared paper'),
    W('46', 'Left out the remainder', '46 is right, but **18 × 46 = 828**. There are 6 more in 834.', '834 − 828 = 6. Write r 6.', [
        s('Check with ×', TB(['18 × 46', '828'], ['we have', '834']), 'Are they the same?|No'),
        s('Look at the last line', LONG, '114 − 108 = 6. The 6 is the **remainder**.'),
        s('Write both parts', E('834 ÷ 18 = 46 **r 6**'), '46 groups of 18, and 6 left. The answer is **46 r 6**.')],
        ('500 ÷ 16 =', '31 r 4', '31'), use='squared paper'),
    W('45 r 24', 'Stopped 1 group too early', 'Took **18 × 5 = 90** from 114 and had 24 left. One more 18 fits in 24.', 'The remainder must be less than 18.', [
        s('Look at what is left', BM([(18, '18', 'b'), (6, '6', 'y')], top='24'), '24 is left. Is there one more 18 in 24?|Yes'),
        s('Try 1 more', TB(['18 × 5', '90'], ['18 × 6', '108'], ['18 × 7', '126'], hi=[(1, None)]), 'What fits best in 114? 18 × **6** = 108.'),
        s('Write 6', LONG, '6 is left, and 6 is less than 18. **834 ÷ 18 = 46 r 6**')],
        ('590 ÷ 14 =', '42 r 2', '41 r 16'), use='a list of 18 × 1, 18 × 2 ...')])]

D['g5-solve-problems-with-division'] = [Q('868 ÷ 4 = 200 + 17 = 217', '217', [
    W('2,017', 'Joined 200 and 17', 'Wrote 20, then 17 next to it, and did not add 200 and 17. 2,017 is **2,000 + 17**.', 'Add the parts: 200 + 17.', [
        s('Look at the parts', PW('?', '200', '17', hi='w'), '800 ÷ 4 = 200. 68 ÷ 4 = 17. What do we do now?|add'),
        s('Make 200 and 17', B(217), '2 hundreds, 1 ten and 7 ones. **200 + 17 = 217**'),
        s('Check the size', BM([(1, '217'), (1, '217', 'b'), (1, '217'), (1, '217', 'b')], top='868'), '2,017 is more than 868, so it is too big. **868 ÷ 4 = 217**')],
        ('636 ÷ 3 =', '212', '2,012'), use=BLOCKS),
    W('37', 'Wrote 20 for 800 ÷ 4', 'Lost a 0: wrote 20, then **20 + 17 = 37**. 8 hundreds ÷ 4 is 2 **hundreds**.', '8 hundreds ÷ 4 = 2 hundreds.', [
        s('Make 8 hundreds', DC((8, 100), per=4), 'Share 8 hundreds into 4 groups.'),
        s('Look at 1 group', DC((2, 100)), 'Each group has 2 **hundreds**. 800 ÷ 4 = **200**.'),
        s('Add the parts', PW('217', '200', '17', hi='w'), '200 + 17 = 217. **868 ÷ 4 = 217**')],
        ('655 ÷ 5: 600 ÷ 5 and 55 ÷ 5. What is 655 ÷ 5?', '131', '23'), use=DISCS),
    W('200', 'Divided only the 800', 'Did **800 ÷ 4 = 200** and stopped. The 68 is not shared yet.', 'Now divide the 68 too.', [
        s('Look at both parts', PW('868', '800', '68', hi=1), '800 is done. **68** is not done.'),
        s('Share the 68', BM([(1, '17'), (1, '17', 'b'), (1, '17'), (1, '17', 'b')], top='68'), '68 ÷ 4 = **17**'),
        s('Add the parts', PW('217', '200', '17', hi='w'), '200 + 17 = 217. **868 ÷ 4 = 217**')],
        ('936 ÷ 3 =', '312', '300'), use='a part-whole model')])]

D['g5-reason-from-known-facts'] = [Q('8 × 9 = 72, so 720 ÷ 9 = 80 and 720 ÷ 8 = 90', '80 and 90', [
    W('8', 'Forgot that 720 is 10 times 72', 'Used **72 ÷ 9 = 8**. 720 is 10 times 72, so the answer is 10 times as big.', '72 tens ÷ 9 = 8 tens.', [
        s('Share 72', BM([(1, '8', 'b' if i % 2 else 'l') for i in range(9)], top='72'), '72 in 9 parts: 8 in each part.'),
        s('Share 720', BM([(1, '80', 'b' if i % 2 else 'l') for i in range(9)], top='720'), '720 is 72 **tens**. Each part is 8 tens: **80**.'),
        s('Write both facts', TB(['72 ÷ 9', '8'], ['720 ÷ 9', '80'], hi=[(1, None)]), '10 times as much to share. **720 ÷ 9 = 80**')],
        ('Use 6 × 7 = 42. Find 420 ÷ 7.', '60', '6'), use='place value counters'),
    W('90 and 80', 'Mixed up the two answers', 'Wrote the number we divide by, 10 times as big. 720 ÷ 9 asks for the **other** number, 8 tens.', '÷ 9: the other number is 8 tens.', [
        s('Look at the fact', A(8, 9, lb=1), '8 rows of 9 is 72. 72 ÷ 9 gives the rows: **8**.'),
        s('Put the 0 on', TB(['72 ÷ 9 = 8', '720 ÷ 9 = 80'], ['72 ÷ 8 = 9', '720 ÷ 8 = 90']), '÷ 9 gives **8** tens. ÷ 8 gives **9** tens.'),
        s('Check with ×', E('9 × 80 = 720', '8 × 90 = 720'), 'Both are 720. The answers are **80**, then **90**.')],
        ('Use 6 × 7 = 42. Find 420 ÷ 6.', '70', '60'), use='counters')], short='Use 8 × 9 = 72'),
    Q('65 × 5 = 325, so 65 × 6 = 390', '390', [
    W('326', 'Added 1, not 1 group', 'Saw that 6 is 1 more than 5 and added 1: **325 + 1 = 326**. It is one more **65**.', 'One more group is 65 more.', [
        s('Look at the bar', XT(0), '5 parts make 325. How big is the new part?|65'),
        s('Add 1 more 65', L(390, (325, 385, '+ 60'), (385, 390, '+ 5')), '325 + 60 = 385. 385 + 5 = **390**.'),
        s('Write both facts', TB(['65 × 5', '325'], ['65 × 6', '390'], hi=[(1, None)]), 'One more 65. **65 × 6 = 390**')],
        ('35 × 4 = 140. Find 35 × 5.', '175', '141'), use='paper strips')], short='65 × 6')]


# ================================================================ decimals: moving the digits, place value, rounding
D['g5-multiply-by-10-100-and-1000'] = [Q('4.7 × 100 = 470', '470', [
    W('4.700', 'Put 0s after the point', 'Put two 0s at the end. 4.700 is still 4.7: nothing moved.', 'Move the digits 2 places left.', [
        s('Compare 4.7 and 4.700', DP('4.7', '4.700'), 'The 4 is still 4 ones. The 7 is still 7 tenths. They are **the same**.'),
        s('Move the digits', DP('4.7', '47', '470', w=3, d=1, side=['', '× 10', '× 10']), '× 100 is × 10 two times. Every digit moves **2** places left.'),
        s('Check the size', E('4 × 100 = 400', '4.7 × 100 = **470**'), '4 hundreds is 400, so 4.700 is much too small. It is **470**.')],
        ('3.8 × 100 =', '380', '3.800'), use=SHIFT),
    W('47', 'Moved only 1 place', 'Moved the digits 1 place: **4.7 × 10 = 47**. × 100 is × 10 and × 10 again.', '100 = 10 × 10: 2 places.', [
        s('Break 100 apart', E('100 = 10 × 10'), 'How many places do the digits move?|2'),
        s('Move 1 place, then 1 more', DP('4.7', '47', '470', w=3, d=1, side=['', '× 10', '× 10']), '4.7, then 47, then **470**.'),
        s('Find the 4', DP('470', w=3, d=1, hi=0), '4 ones became 4 hundreds. **4.7 × 100 = 470**, 2 places left.')],
        ('2.6 × 100 =', '260', '26'), use=SHIFT)], short='4.7 × 100'),
    Q('0.629 × 1,000 = 629. Do the digits change? No', 'No', [
    W('Yes', 'Thinks the digits are new', '629 looks like a new number. But the digits 6, 2 and 9 are the same. Only their **places** change.', 'Same digits, new places.', [
        s('Read the digits', DP('0.629', w=3), 'Say the digits: 6, 2, 9.'),
        s('Move 3 places left', DP('0.629', '629', w=3), 'Now say them again: 6, 2, 9. Are they the same digits?|Yes'),
        s('Say what changed', TB(['before', '6 tenths'], ['after', '6 hundreds'], hi=[(1, None)]), 'The places change. Do the digits change? **No**.')],
        ('0.481 × 1,000 = 481. Do the digits change?', 'No', 'Yes'), use=SHIFT)], short='Do the digits change?')]

D['g5-divide-by-10-100-and-1000'] = [Q('506 ÷ 100 = 5.06', '5.06', [
    W('5.6', 'Dropped the 0', 'Left out the 0. In 506 the 0 holds the tens. After ÷ 100 it holds the **tenths**.', 'Move all 3 digits: 5, 0 and 6.', [
        s('Write 506', DP('506', w=3, d=2, hi=1), '5 hundreds, **0** tens, 6 ones. The 0 is a digit too.'),
        s('Move all the digits', DP('506', '5.06', w=3, d=2, hi=3), '2 places right. The 0 goes in the **tenths**.'),
        s('Find the 6', DP('5.06', w=1, d=2, hi=2), 'The 6 is 6 **hundredths**, not 6 tenths. **506 ÷ 100 = 5.06**')],
        ('408 ÷ 100 =', '4.08', '4.8'), use=SHIFT)], short='506 ÷ 100'),
    Q('2.4 ÷ 100 = 0.024', '0.024', [
    W('0.24', 'Moved only 1 place', 'Moved the digits 1 place: **2.4 ÷ 10 = 0.24**. ÷ 100 is ÷ 10 and ÷ 10 again.', '÷ 100: 2 places to the right.', [
        s('Break 100 apart', E('100 = 10 × 10'), '÷ 100 is ÷ 10, then ÷ 10 again. How many places?|2'),
        s('Move 1 place, then 1 more', DP('2.4', '0.24', '0.024', side=['', '÷ 10', '÷ 10']), '2.4, then 0.24, then **0.024**.'),
        s('Find the 2', DP('0.024', hi=2), '2 ones became 2 hundredths. **2.4 ÷ 100 = 0.024**')],
        ('3.7 ÷ 100 =', '0.037', '0.37'), use=SHIFT)], short='2.4 ÷ 100'),
    Q('Is 63 ÷ 100 = 63.00 correct? No, it is 0.63', 'No', [
    W('Yes', 'Thinks .00 means ÷ 100', 'Thinks two 0s after the point is ÷ 100. But 63.00 is still 63: nothing got smaller.', '63.00 is 63. Move the digits.', [
        s('Compare 63 and 63.00', DP('63', '63.00', w=2, d=2), '6 tens and 3 ones in both. They are **the same**.'),
        s('Move 2 places right', DP('63', '0.63', w=2, d=2), '6 tens become 6 tenths. 3 ones become 3 hundredths.'),
        s('Show 63 out of 100', DG((63, '0.63')), '63 ÷ 100 is 63 hundredths: 0.63. Joud is **not** correct. **No**')],
        ('Is 85 ÷ 100 = 85.00 correct?', 'No', 'Yes'), use=GRID)], short='Is Joud correct?')]

D['g5-place-value-within-1'] = [Q('4 tenths, 6 hundredths, 3 thousandths = 0.463', '0.463', [
    W('463', 'Forgot the point', 'Wrote only the digits. 463 is 4 **hundreds**. Here there are 0 ones and 4 tenths.', '0 ones, then the point.', [
        s('Look at the ones', DP('0.463', hi=0), 'There are no counters in the ones. We write **0**, then the point.'),
        s('Is it more than 1?', DG((46, '')), '4 tenths, 6 hundredths and a bit. It is **less than 1**. Can it be 463?|No'),
        s('Write the number', DP('0.463'), '0 ones, 4 tenths, 6 hundredths, 3 thousandths: **0.463**')],
        ('Write: 0 ones, 2 tenths, 8 hundredths, 5 thousandths.', '0.285', '285'), show=0, use=DISCS),
    W('4.63', 'Started in the ones', 'Put the 4 in the ones. The 4 counters are **0.1** counters, so they are tenths.', 'The 4 is 4 tenths: 0.4.', [
        s('Look at 4 counters', DC((4, .1), per=4), 'Each one is 0.1. Four of them is **0.4**, not 4.'),
        s('Put the digits in', DP('0.463', hi=1), 'The 4 goes under **tenths**. The ones are 0.'),
        s('Read the number', DP('0.463'), '0 ones, 4 tenths, 6 hundredths, 3 thousandths: **0.463**')],
        ('Write: 0 ones, 7 tenths, 1 hundredth, 9 thousandths.', '0.719', '7.19'), use=DISCS)], short='Write the number'),
    Q('0.573 = 0.5 + 0.07 + 0.003', '0.5 + 0.07 + 0.003', [
    W('0.5 + 0.7 + 0.3', 'Wrote every digit as tenths', 'Wrote 0. before each digit. Only the 5 is tenths. The 7 is hundredths and the 3 is thousandths.', 'Say the place of each digit.', [
        s('Say each place', DP('0.573'), '5 **tenths**, 7 **hundredths**, 3 **thousandths**.'),
        s('Keep each digit in its place', DP('0.5', '0.07', '0.003'), 'The 7 stays in the hundredths: 0.07. The 3 stays in the thousandths: 0.003.'),
        s('Add the parts', E('0.5 + 0.07 + 0.003', '= 0.573'), 'The parts are **0.5 + 0.07 + 0.003**.')],
        ('Break apart 0.846.', '0.8 + 0.04 + 0.006', '0.8 + 0.4 + 0.6'), use=SHIFT)], short='Break apart 0.573')]

D['g5-place-value-integers-and-decimals'] = [Q('The 3 in 70.36 is worth 0.3', '0.3', [
    W('3', 'Said the digit', 'Read the digit 3, not what it is worth. The 3 comes after the point, in the tenths.', '3 tenths is 0.3.', [
        s('Find the 3', DP('70.36', w=2, d=2, hi=2), 'The 3 is under **tenths**.'),
        s('Make 3 tenths', DC((3, .1)), 'Each counter is 0.1. Three of them: 0.1, 0.2, **0.3**.'),
        s('Compare 3 and 0.3', NL(0, 3, 1, m=[(.3, '0.3', 'r'), (3, '3', 'b')]), '3 is 3 ones. 3 tenths is less than 1. The value is **0.3**.')],
        ('What is the value of the 8 in 52.87?', '0.8', '8'), use=DISCS),
    W('0.03', 'Went 1 place too far', 'Said 3 hundredths. The first place after the point is **tenths**.', 'After the point: tenths come first.', [
        s('Name the places', DP('70.36', w=2, d=2), 'Point and say: tens, ones, **tenths**, hundredths.'),
        s('Look at 0.3 and 0.03', DG((30, '0.3'), (3, '0.03')), '3 tenths is 3 columns. 3 hundredths is only 3 small squares.'),
        s('Find the 3', DP('70.36', w=2, d=2, hi=2), 'The 3 is in the **tenths**. The value is **0.3**.')],
        ('What is the value of the 6 in 40.65?', '0.6', '0.06'), use=GRID)], short='Value of the 3 in 70.36'),
    Q('6 tens, 1 one, 0 tenths, 5 hundredths, 9 thousandths', '61.059', [
    W('61.59', 'Left out the 0 tenths', 'Skipped the 0. Then the 5 moves into the tenths and the 9 into the hundredths.', '0 tenths: write the 0.', [
        s('Put in the digits', DP('61. 59', w=2, hi=2), 'The tenths box is **empty**. What do we write there?|0'),
        s('Write the 0', DP('61.059', w=2, hi=2), '**0** holds the place, so 5 stays in the hundredths.'),
        s('Read each place', DP('61.059', w=2), '6 tens, 1 one, 0 tenths, 5 hundredths, 9 thousandths: **61.059**')],
        ('Write: 4 tens, 2 ones, 0 tenths, 7 hundredths, 3 thousandths.', '42.073', '42.73'), use=SHIFT)], short='Write the number')]

D['g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left'] = [Q('1/10 of the 8 in 157.82 is the 8 in 3.08', 'b) 3.08', [
    W('c) 618.5', 'Went the wrong way', 'The 8 in 618.5 is worth 8. That is **10 times** 0.8, not 1/10 of it.', '1/10 is smaller: 1 place right.', [
        s('Find the 8 in 157.82', DP('157.82', w=3, d=2, hi=3), 'The 8 is in the tenths. It is worth **0.8**.'),
        s('Move 1 place right', DP('0.8', '0.08', d=2, side=['', '÷ 10']), '1/10 of it is smaller. 0.8 ÷ 10 = **0.08**.'),
        s('Look for 0.08', DP('618.5', '3.08', w=3, d=2, hi=4), 'Which has 8 in the **hundredths**? Circle **b) 3.08**.')],
        ('1/10 of the 6 in 43.61: is it the 6 in 2.06 or in 76.5?', '2.06', '76.5'), use=SHIFT),
    W('d) 0.8', 'Picked the same value', 'The 8 in 0.8 is worth 0.8. That is the **same** as in 157.82, not 1/10 of it.', '1/10 of 0.8 is 0.08.', [
        s('Compare the two 8s', DP('157.82', '0.8', w=3, d=2, hi=3), 'Both are 8 tenths. They are the same size.'),
        s('Find 1/10 of 0.8', DG((80, '0.8'), (8, '0.08')), '8 columns is 0.8. Cut it by 10: only **8 small squares**, 0.08.'),
        s('Find 8 hundredths', DP('3.08', d=2, hi=2), 'The 8 in 3.08 is in the hundredths. Circle **b) 3.08**.')],
        ('1/10 of the 5 in 31.52: is it the 5 in 4.05 or in 0.5?', '4.05', '0.5'), use=GRID)])]

D['g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form'] = [Q('5.093 = 5 × 1 + 0 × 1/10 + 9 × 1/100 + 3 × 1/1000', '0, 9 and 3', [
    W('9 × 1/10', 'Missed the 0 tenths', 'Skipped the 0 and put the 9 with 1/10. The 9 is in the hundredths.', 'Write 0 × 1/10 first.', [
        s('Read each place', DP('5.093', hi=1), 'What digit is in the tenths?|0'),
        s('Find the 9', DP('5.093', hi=2), 'The 9 is in the **hundredths**. It goes with 1/100.'),
        s('Match digit and place', TB(['0', '× 1/10'], ['9', '× 1/100'], ['3', '× 1/1000'], hi=[(0, None)]), '0 tenths, 9 hundredths, 3 thousandths: **0, 9 and 3**.')],
        ('In 6.047, does the 4 go with 1/10 or with 1/100?', '1/100', '1/10'), use='a place value chart'),
    W('0.09 × 1/100', 'Counted the place two times', 'Wrote the value 0.09 and then × 1/100 too. The 1/100 already says the place. Write the digit: 9.', 'Write the digit: 9 × 1/100.', [
        s('Make 9 hundredths', DC((9, .01)), 'Each counter is 1/100. How many counters?|9'),
        s('Write it as ×', TB(['how many', 'each one'], ['9', '1/100'], h=1, hi=[(1, 0)]), '9 of them, each 1/100. That is **9 × 1/100**.'),
        s('Do the others', TB(['0', '× 1/10'], ['9', '× 1/100'], ['3', '× 1/1000']), 'In the boxes we write the digits: **0, 9 and 3**.')],
        ('In 2.068 there is ? × 1/100. What is the ?', '6', '0.06'), use=DISCS)])]

def near(n, a, b, w, st=None):
    """n on a line from a to b with the halfway number."""
    g = lambda v: f'{v:.{w}f}' if v != int(v) or w else f'{v:g}'; h = round((a + b) / 2, 4)
    return NL(a, b, round((b - a) / 10, 5), t=[(a, g(a)), (h, f'{h:g}'), (b, g(b))], m=[(n, f'{n:g}', 'r')])
RULE = lambda place, up: TB([place, 'Go'], ['0 1 2 3 4', 'back'], ['5 6 7 8 9', 'up'], h=1, hi=[(2 if up else 1, None)])
D['g5-round-decimals'] = [Q('6.84 to the nearest whole number is 7', '7', [
    W('6', 'Cut off the decimals', 'Took off the .84 and wrote 6. But 6.84 is much closer to 7.', 'Which is nearer, 6 or 7?', [
        s('Find the 2 whole numbers', near(6.84, 6, 7, 0), '6.84 is between **6** and **7**. Is it past the middle?|Yes'),
        s('Look at the tenths', RULE('Tenths', 1), 'The tenths digit is **8**. Go up.'),
        s('Compare the jumps', NL(6, 7, .1, t=[(6, '6'), (6.84, '6.84'), (7, '7')], j=[(6.84, 6, '0.84'), (6.84, 7, '0.16')]), '0.16 is the shorter jump. 6.84 rounds to **7**.')],
        ('Round 3.72 to the nearest whole number.', '4', '3'), show=0, use=LINE)], short='Nearest whole number'),
    Q('6.84 to the nearest tenth is 6.8', '6.8', [
    W('6.9', 'Always rounds up', 'Went up to the next tenth. 6.84 is only 0.04 past 6.8, so it goes back.', 'The hundredths digit is 4: go back.', [
        s('Find the 2 tenths', near(6.84, 6.8, 6.9, 1), '6.84 is between **6.8** and **6.9**. Is it past the middle?|No'),
        s('Look at the hundredths', RULE('Hundredths', 0), 'The hundredths digit is **4**. Go back.'),
        s('Compare the jumps', NL(6.8, 6.9, .01, t=[(6.8, '6.8'), (6.84, '6.84'), (6.9, '6.9')], j=[(6.84, 6.8, '0.04'), (6.84, 6.9, '0.06')]), '0.04 is the shorter jump. 6.84 rounds to **6.8**.')],
        ('Round 5.43 to the nearest tenth.', '5.4', '5.5'), show=0, use=LINE)], short='Nearest tenth'),
    Q('22.745 to the nearest hundredth is 22.75', '22.75', [
    W('22.74', 'Rounded the halfway 5 down', '22.745 is exactly halfway. When the next digit is 5 we go **up**.', '5 goes up.', [
        s('Find the 2 hundredths', near(22.745, 22.74, 22.75, 2), '22.745 is in the middle of 22.74 and 22.75.'),
        s('Look at the thousandths', RULE('Thousandths', 1), 'The thousandths digit is **5**. The rule says 5 goes **up**.'),
        s('Go up 1 hundredth', DP('22.745', '22.75', w=2, hi=3), '4 hundredths become 5. 22.745 rounds to **22.75**.')],
        ('Round 14.365 to the nearest hundredth.', '14.37', '14.36'), use=LINE)], short='Nearest hundredth')]

D['g5-add-and-subtract-decimals'] = [Q('12.25 + 3.09 = 15.34', '15.34', [
    W('15.214', 'Wrote 14 with no exchange', '5 + 9 = 14 hundredths, and wrote all of the 14. Only 1 digit fits in each place.', '14 hundredths = 1 tenth, 4 hundredths.', [
        s('Add the hundredths', DC((5, .01), (9, .01)), '5 hundredths and 9 hundredths. How many?|14'),
        s('Exchange 10 for 1 tenth', DC((1, .1), (4, .01)), '10 hundredths is **1 tenth**. Now 1 tenth and 4 hundredths.'),
        s('Write the new tenth', C('12.25', ' 3.09', '+', top={3: '1'}, ans='15.34'), '4 in the hundredths. 2 + 0 + 1 = 3 tenths. The sum is **15.34**.')],
        ('23.46 + 5.07 =', '28.53', '28.413'), use=DISCS),
    W('15.24', 'Forgot the new tenth', 'Wrote 4 for the 14 hundredths, but did not add the new tenth: only 2 + 0 = 2.', 'Write the small 1. Add it.', [
        s('Add the hundredths', C('12.25', ' 3.09', '+', hi=4, ans='    4'), '5 + 9 = 14. I write 4. I have 1 new **tenth**.'),
        s('Write the small 1', C('12.25', ' 3.09', '+', top={3: '1'}, hi=3, ans='   34'), '2 + 0 + **1** = 3 tenths.'),
        s('Add the rest', C('12.25', ' 3.09', '+', top={3: '1'}, ans='15.34'), '2 + 3 = 5 and 1 ten. **12.25 + 3.09 = 15.34**')],
        ('31.38 + 4.04 =', '35.42', '35.32'), use='squared paper'),
    W('16.15', 'Read 3.09 as 3.9', 'Left out the 0 and added 3.9: **12.25 + 3.9 = 16.15**. 3.09 is 9 hundredths, not 9 tenths.', '3.09 has 0 tenths.', [
        s('Look at 0.09 and 0.9', DG((9, '0.09'), (90, '0.9')), 'They are not the same. We have **0.09**.'),
        s('Put both on the chart', DP('12.25', '3.09', w=2, d=2, hi=2), '3.09 has **0** tenths. The 9 is under the hundredths.'),
        s('Add each place', C('12.25', ' 3.09', '+', top={3: '1'}, ans='15.34'), '5 + 9 = 14, 2 + 0 + 1 = 3. The sum is **15.34**.')],
        ('14.23 + 2.05 =', '16.28', '16.73'), use=GRID)])]

D['g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern'] = [Q('6.3 × 10² = 6.3 × 100 = 630', '630', [
    W('6.300', 'Put 0s after the point', 'Put two 0s at the end. 6.300 is still 6.3: nothing moved.', 'Move the digits 2 places left.', [
        s('Compare 6.3 and 6.300', DP('6.3', '6.300'), 'The 6 is still 6 ones in both. They are **the same**.'),
        s('Move the digits', DP('6.3', '63', '630', w=3, d=1, side=['', '× 10', '× 10']), '10² is × 10 two times. Every digit moves **2** places left.'),
        s('Check the size', E('6 × 100 = 600', '6.3 × 100 = **630**'), 'It must be more than 600. **6.3 × 10² = 630**')],
        ('2.9 × 10² =', '290', '2.900'), use=SHIFT),
    W('126', 'Read 10² as 20', 'Said 10² is 10 × 2 and found **6.3 × 20 = 126**. 10² is 10 × 10.', '10² = 10 × 10 = 100.', [
        s('Build 10²', DG((100, '10 × 10')), '10 rows of 10. How many squares?|100'),
        s('Say what the 2 means', TB(['10¹', '10', '10'], ['10²', '10 × 10', '100'], ['10³', '10 × 10 × 10', '1,000'], hi=[(1, None)]), 'The small 2 tells **how many 10s** we multiply.'),
        s('Multiply by 100', DP('6.3', '630', w=3, d=1), 'Every digit moves 2 places left. **6.3 × 10² = 630**')],
        ('4.2 × 10² =', '420', '84'), show=0, use=GRID)], short='6.3 × 10²'),
    Q('45 ÷ 10³ = 0.045, 3 places to the right', '0.045', [
    W('45,000', 'Moved the digits left', 'Multiplied: **45 × 1,000 = 45,000**. The sign is ÷, so the number gets smaller.', '÷ goes to the right.', [
        s('Circle the sign', E('45 ((÷)) 1,000'), '10³ is 1,000. Is the answer bigger or smaller than 45?|smaller'),
        s('Move 3 places right', DP('45', '4.5', '0.45', '0.045', w=2, side=['', '÷ 10', '÷ 10', '÷ 10']), '÷ 10, ÷ 10, ÷ 10. The digits go **right**.'),
        s('Say the pattern', TB(['× 10³', '3 places left'], ['÷ 10³', '3 places right'], hi=[(1, None)]), '45 ÷ 10³ = **0.045**. The digits moved 3 places to the right.')],
        ('38 ÷ 10³ =', '0.038', '38,000'), use=SHIFT)], short='45 ÷ 10³')]


# ================================================================ decimals: multiplying and dividing
D['g5-multiply-decimals-by-integers'] = [Q('4.3 × 4 = 17.2', '17.2', [
    W('16.12', 'Did not exchange 12 tenths', '3 tenths × 4 is 12 tenths, and wrote it as .12. But .12 is 12 **hundredths**.', '12 tenths = 1 one and 2 tenths.', [
        s('Make 4 groups of 3 tenths', DC((3, .1), (3, .1), (3, .1), (3, .1)), 'How many tenths in all?|12 tenths'),
        s('Exchange 10 tenths', DC((1, 1), (2, .1)), '10 tenths is **1 one**. So 12 tenths is 1.2.'),
        s('Add the ones', C('4.3', '  4', '×', top={1: '1'}, ans='17.2'), '4 × 4 = 16 ones, and 1 more is **17**. **4.3 × 4 = 17.2**')],
        ('3.4 × 3 =', '10.2', '9.12'), use=DISCS),
    W('172', 'Left out the point', 'Found **43 × 4 = 172** and stopped. 4.3 is 43 **tenths**, so the answer is 172 tenths.', '4 × 4 is 16, so near 16.', [
        s('Check the size', BM([(1, '4.3'), (1, '4.3', 'b'), (1, '4.3'), (1, '4.3', 'b')], top='?'), '4 fours are 16. Can the answer be 172?|No'),
        s('Say the tenths', TB(['43 × 4', '172'], ['43 tenths × 4', '172 tenths'], hi=[(1, None)]), '4.3 is 43 tenths. We have 172 **tenths**.'),
        s('Put it on the chart', DP('17.2', w=2, d=1), '172 tenths is 17 ones and 2 tenths. **4.3 × 4 = 17.2**')],
        ('2.6 × 3 =', '7.8', '78'), use='a place value chart')], short='4.3 × 4'),
    Q('5 × 3 = 15, so 0.5 × 3 = 1.5', '1.5', [
    W('0.15', 'Put 15 after the point', 'Kept the 0. and wrote 15 after it. 15 **tenths** is 1 one and 5 tenths.', '15 tenths is 1.5.', [
        s('Make 3 groups of 0.5', DC((5, .1), (5, .1), (5, .1)), 'Count the tenths. How many?|15 tenths'),
        s('Jump on the line', hop(2, .5, 3, '0.5'), '0.5, 1, **1.5**. It is more than 1.'),
        s('Look at both facts', TB(['5 × 3', '15'], ['0.5 × 3', '1.5'], ['0.05 × 3', '0.15'], hi=[(1, None)]), '**0.5 × 3 = 1.5**. The answer 0.15 is for 0.05 × 3.')],
        ('0.4 × 6 =', '2.4', '0.24'), use=DISCS)], short='0.5 × 3')]

D['g5-multiply-decimals-by-decimals'] = [Q('0.6 × 0.3 = 0.18', '0.18', [
    W('1.8', 'Tenths × tenths is not tenths', 'Found 6 × 3 = 18 and wrote 18 **tenths**. Tenths × tenths makes **hundredths**.', '18 hundredths is 0.18.', [
        s('Show 0.6 of the square', DG((60, '0.6')), 'The whole square is 1. 0.6 × 0.3 has the same answer as 0.3 **of this**.'),
        s('Show 0.3 of it', OV(6, 3), 'Count the green squares: 3 rows of 6 is 18 **hundredths**.'),
        s('Write 18 hundredths', DP('0.18', d=2), 'It is less than 0.6. **0.6 × 0.3 = 0.18**')],
        ('0.7 × 0.4 =', '0.28', '2.8'), use=GRID),
    W('0.9', 'Added', 'Added: **0.6 + 0.3 = 0.9**. The sign is ×.', 'Circle the sign. Use 6 × 3.', [
        s('Circle the sign', E('0.6 ((×)) 0.3'), '0.6 × 0.3 has the same answer as 0.3 **of** 0.6. That is less than 0.6.'),
        s('Show 0.3 of 0.6', OV(6, 3), '6 across, 3 down. The green part is **18** small squares.'),
        s('Use the fact', TB(['6 × 3', '18'], ['0.6 × 0.3', '0.18'], hi=[(1, None)]), '18 hundredths. **0.6 × 0.3 = 0.18**')],
        ('0.4 × 0.3 =', '0.12', '0.7'), use=GRID)], short='0.6 × 0.3'),
    Q('14 × 2 = 28, so 1.4 × 0.2 = 0.28', '0.28', [
    W('2.8', 'Changed only one number', 'That is **1.4 × 2 = 2.8**. We multiply by 0.2, and 0.2 is 10 times smaller than 2.', 'Both numbers have tenths: hundredths.', [
        s('Go down step by step', TB(['14 × 2', '28'], ['1.4 × 2', '2.8'], ['1.4 × 0.2', '0.28'], hi=[(2, None)]), 'Each time a number is 10 times smaller, the answer is too.'),
        s('Look at the parts', GM([1, .4], [.2], [['0.2', '0.08']]), '1 × 0.2 = 0.2. 0.4 × 0.2 = **0.08**.'),
        s('Add the parts', DG((20, '0.2 + 0.08', 8)), '20 squares and 8 more is 28 hundredths. **1.4 × 0.2 = 0.28**')],
        ('2.3 × 0.3 =', '0.69', '6.9'), show=0, use=GRID)], short='1.4 × 0.2')]

D['g5-divide-decimals-by-integers'] = [Q('7.32 ÷ 3 = 2.44', '2.44', [
    W('2.1', 'Dropped the 1 one left over', '7 ÷ 3 is 2 with 1 left. Dropped the 1, then did 3 ÷ 3 = 1 and dropped the last 2 too.', '1 one left is 10 tenths.', [
        s('Share 7 ones', DC((7, 1), per=3), '3 groups get 2 each. How many are left?|1'),
        s('Exchange the 1 one', DC((10, .1), (3, .1)), '1 one is **10 tenths**. With the 3 tenths we have **13** tenths.'),
        s('Divide each place', LD(3, '7.32', '2.44', top={2: '1', 3: '1'}), '13 ÷ 3 is 4, 1 left. 12 ÷ 3 is 4. **7.32 ÷ 3 = 2.44**')],
        ('7.45 ÷ 5 =', '1.49', '1.01'), use=DISCS),
    W('244', 'Left out the point', 'The digits are right, but the point is missing. 244 is much more than 7.32.', 'The point goes over the point.', [
        s('Check the size', BM([(1, '?'), (1, '?', 'b'), (1, '?')], top='7.32'), 'We share about 7 into 3. Is each part near 2 or near 200?|near 2'),
        s('Put the point first', LD(3, '7.32', ' .'), 'Write the point on top, right over the point.'),
        s('Now divide', LD(3, '7.32', '2.44', top={2: '1', 3: '1'}), '2, point, 4, 4. **7.32 ÷ 3 = 2.44**')],
        ('6.84 ÷ 3 =', '2.28', '228'), use='squared paper')], short='7.32 ÷ 3'),
    Q('8.24 ÷ 4 = 2.06, so 82.4 ÷ 4 = 20.6', '20.6', [
    W('0.206', 'Moved the wrong way', 'Made the answer 10 times **smaller**. 82.4 is 10 times bigger, so each part is bigger too.', 'More to share: a bigger answer.', [
        s('Compare the totals', DP('8.24', '82.4', w=2, d=2, side=['', '× 10']), '82.4 is **10 times bigger** than 8.24.'),
        s('Share 82.4 into 4', BM([(1, '20.6'), (1, '20.6', 'b'), (1, '20.6'), (1, '20.6', 'b')], top='82.4'), '80 ÷ 4 is 20. So each part is about 20.'),
        s('Make the answer bigger too', DP('2.06', '20.6', w=2, d=2, side=['', '× 10']), '10 times 2.06 is 20.6. **82.4 ÷ 4 = 20.6**')],
        ('6.15 ÷ 3 = 2.05. Find 61.5 ÷ 3.', '20.5', '0.205'), use=SHIFT)], short='82.4 ÷ 4')]

D['g5-divide-by-a-decimal'] = [Q('2.4 ÷ 0.3 = 24 ÷ 3 = 8', '8', [
    W('0.8', 'Changed only the 0.3', 'Multiplied only 0.3 by 10 and worked out **2.4 ÷ 3 = 0.8**. Both numbers must change.', '× 10 on both: 24 ÷ 3.', [
        s('Count the 0.3s', hop(2.4, .3, 8), 'How many jumps of 0.3 to get to 2.4?|8'),
        s('Say it in tenths', TB(['2.4', '24 tenths'], ['0.3', '3 tenths']), '**Both** are tenths now. How many 3s are in 24?'),
        s('Divide', G(3, 3, 3, 3, 3, 3, 3, 3), '24 tenths in groups of 3 tenths: 8 groups. **2.4 ÷ 0.3 = 8**')],
        ('3.5 ÷ 0.7 =', '5', '0.5'), show=0, use=LINE),
    W('80', 'Changed only the 2.4', 'Multiplied only 2.4 by 10 and worked out **24 ÷ 0.3 = 80**. Both numbers must change.', '× 10 on both: 24 ÷ 3.', [
        s('Test it', TB(['10 × 0.3', '3'], ['80 × 0.3', '24']), 'Ten 0.3s make 3 already. Can eighty fit in 2.4?|No'),
        s('Say it in tenths', TB(['2.4', '24 tenths'], ['0.3', '3 tenths']), 'Multiply **both** by 10: 24 and 3.'),
        s('Count the 0.3s', hop(2.4, .3, 8), '24 ÷ 3 = 8. **2.4 ÷ 0.3 = 8**')],
        ('1.8 ÷ 0.2 =', '9', '90'), use=LINE)], short='2.4 ÷ 0.3'),
    Q('0.6 ÷ 0.2 = 3', '3', [
    W('0.3', 'Thinks the answer has tenths too', 'Knew 6 ÷ 2 = 3 but wrote 3 **tenths**. We count **how many** 0.2s, so it is 3 groups.', 'Count the groups: 3.', [
        s('Show 0.6', DC((6, .1), per=6), '6 tenths.'),
        s('Make groups of 0.2', G(2, 2, 2, w='0.2'), 'How many groups of 0.2?|3 groups'),
        s('Check on the line', hop(.6, .2, 3), '3 jumps, not 0.3 of a jump. **0.6 ÷ 0.2 = 3**')],
        ('0.8 ÷ 0.4 =', '2', '0.2'), use=DISCS)], short='0.6 ÷ 0.2')]

D['g5-multiply-and-divide-decimals-in-context'] = [Q('7 rods are 0.84 m in all: 0.84 ÷ 7 = 0.12 m', '0.12', [
    W('1.2 m', 'Put the point in the wrong place', 'Did 84 ÷ 7 = 12 and wrote 1.2. One rod cannot be longer than all 7 rods.', '84 hundredths ÷ 7 = 12 hundredths.', [
        s('Look at all 7 rods', BM([(1, '?', 'b' if i % 2 else 'l') for i in range(7)], top='0.84 m'), 'All 7 are less than 1 m. Can one rod be 1.2 m?|No'),
        s('Say it in hundredths', TB(['0.84', '84 hundredths'], ['÷ 7', '12 hundredths'], hi=[(1, None)]), '0.84 is 84 **hundredths**. 84 ÷ 7 = 12 hundredths.'),
        s('Write 12 hundredths', DP('0.12', d=2), '1 tenth and 2 hundredths. One rod is **0.12 m**.')],
        ('4 equal ropes are 0.92 m in all. How long is one rope?', '0.23 m', '2.3 m'), use='a paper strip to fold'),
    W('5.88 m', 'Multiplied', 'Multiplied: **0.84 × 7 = 5.88**. 0.84 m is already the length of all 7 rods.', 'One rod is a part. Divide.', [
        s('Draw the rods', BM([(1, '?', 'b' if i % 2 else 'l') for i in range(7)], top='0.84 m'), '0.84 m is **all** the rods. We want 1 part.'),
        s('Bigger or smaller?', FR((1, 7)), 'One rod is 1 of 7 equal parts. It is **smaller** than 0.84. Divide.'),
        s('Divide', LD(7, '0.84', '0.12', top={3: '1'}), '8 ÷ 7 is 1, 1 left. 14 ÷ 7 is 2. One rod is **0.12 m**.')],
        ('3 equal ribbons are 0.96 m in all. How long is one?', '0.32 m', '2.88 m'), show=0, use='a paper strip to fold')], short='The 7 rods'),
    Q('5 bottles at QR 1.09: 1.09 × 5 = QR 5.45', '5.45', [
    W('QR 6.09', 'Added 5', 'Added the 5: **1.09 + 5 = 6.09**. 5 is how many bottles, not riyals.', '5 bottles is 5 groups of 1.09.', [
        s('Draw 5 bottles', BM([(1, '1.09', 'b' if i % 2 else 'l') for i in range(5)], top='?'), 'Each bottle costs QR 1.09. We pay it **5 times**.'),
        s('Multiply each part', GM([1, .09], [5], [['5', '0.45']]), '5 × 1 riyal = 5. 5 × 9 dirhams = 45 dirhams.'),
        s('Add the parts', E('5 + 0.45 = **5.45**'), '5 riyals and 45 dirhams. 5 bottles cost **QR 5.45**.')],
        ('A pen costs QR 2.05. How much do 4 pens cost?', 'QR 8.20', 'QR 6.05'), show=0, use='play money')], short='5 bottles of milk')]


# ================================================================ fractions and mixed numbers
D['g5-add-and-subtract-simple-fractions'] = [Q('1/3 + 7/12 = 4/12 + 7/12 = 11/12', '11/12', [
    W('8/15', 'Added the tops and the bottoms', 'Added 1 + 7 = 8 and 3 + 12 = 15. The bottom number tells the size of the parts. We do not add it.', 'Same size parts first: twelfths.', [
        s('Check the size', FR((7, 12, '7/12'), (8, 15, '8/15', 'r')), '8/15 is **less** than 7/12. Can that be the total?|No'),
        s('Cut 1/3 into twelfths', FR((1, 3, '1/3'), (4, 12, '4/12')), 'The same length. 1/3 is **4/12**.'),
        s('Add the twelfths', FB(12, (4, 'b'), (7, 'y')), '4 twelfths and 7 twelfths. **1/3 + 7/12 = 11/12**')],
        ('1/4 + 3/8 =', '5/8', '4/12'), use=STR),
    W('8/12', 'Changed only the bottom', 'Wrote 1/12 for 1/3: **1/12 + 7/12 = 8/12**. When the bottom is × 4, the top is × 4 too.', '1/3 is 4/12, not 1/12.', [
        s('Compare 1/3 and 1/12', FR((1, 3, '1/3'), (1, 12, '1/12', 'r')), 'Are they the same length?|No'),
        s('Find the same length', FR((1, 3, '1/3'), (4, 12, '4/12')), 'Count the small parts under 1/3: **4**. So 1/3 is 4/12.'),
        s('Add the twelfths', FB(12, (4, 'b'), (7, 'y')), '4 and 7 is 11 twelfths. **1/3 + 7/12 = 11/12**')],
        ('1/2 + 3/10 =', '8/10', '4/10'), use=STR)], short='1/3 + 7/12'),
    Q('3/4 − 5/8 = 6/8 − 5/8 = 1/8', '1/8', [
    W('2/4', 'Subtracted tops and bottoms', 'Took the small number from the big one: 5 − 3 = 2 and 8 − 4 = 4. The parts are not the same size yet.', 'Change 3/4 to eighths first.', [
        s('Look at the parts', FR((3, 4, '3/4'), (5, 8, '5/8', 'y')), 'Are the parts the same size?|No'),
        s('Cut fourths into eighths', FR((3, 4, '3/4'), (6, 8, '6/8')), 'Each fourth is 2 eighths. 3/4 is **6/8**.'),
        s('Take away 5 eighths', FB(8, (6, 'b'), xp=5), '6 eighths, take away 5 eighths. **3/4 − 5/8 = 1/8**')],
        ('2/3 − 1/6 =', '3/6', '1/3'), use=STR)], short='3/4 − 5/8')]

D['g5-add-and-subtract-any-two-fractions'] = [Q('1/5 + 3/4 = 4/20 + 15/20 = 19/20', '19/20', [
    W('4/9', 'Added the tops and the bottoms', 'Added 1 + 3 = 4 and 5 + 4 = 9. Fifths and fourths are not the same size.', 'Make both twentieths first.', [
        s('Check the size', FR((3, 4, '3/4'), (4, 9, '4/9', 'r')), '4/9 is **less** than 3/4. Can that be the total?|No'),
        s('Make twentieths', MM(FR((1, 5, '1/5'), (4, 20, '4/20')), FR((3, 4, '3/4', 'y'), (15, 20, '15/20', 'y')), v=1), '1/5 is **4/20**. 3/4 is **15/20**. Now the parts are the same size.'),
        s('Add the twentieths', FB(20, (4, 'b'), (15, 'y')), '4 and 15 is 19 twentieths. **1/5 + 3/4 = 19/20**')],
        ('1/3 + 2/5 =', '11/15', '3/8'), show=2, use=STR),
    W('4/20', 'Changed only the bottoms', 'Wrote 1/20 and 3/20 and kept the tops: **1/20 + 3/20 = 4/20**. The tops must change too.', 'Bottom × 4, so top × 4.', [
        s('Compare 1/5 and 1/20', FR((1, 5, '1/5'), (1, 20, '1/20', 'r')), 'Are they the same length?|No'),
        s('Find the same length', FR((1, 5, '1/5'), (4, 20, '4/20'), (3, 4, '3/4', 'y'), (15, 20, '15/20', 'y')), '1/5: × 4 on both, **4/20**. 3/4: × 5 on both, **15/20**.'),
        s('Add the twentieths', FB(20, (4, 'b'), (15, 'y')), '4 and 15 is 19 twentieths. **1/5 + 3/4 = 19/20**')],
        ('1/2 + 2/5 =', '9/10', '3/10'), use=STR)], short='1/5 + 3/4'),
    Q('2/3 + 3/4 = 8/12 + 9/12 = 17/12 = 1 5/12', '1 5/12', [
    W('17/24', 'Added the 12s', '8/12 and 9/12 are right. Then added 12 + 12 = 24. The parts are still **twelfths**.', 'Add the tops. Keep the 12.', [
        s('Look at the parts', FR((8, 12, '8/12'), (9, 12, '9/12', 'y')), 'What size are all the parts?|twelfths'),
        s('Put them together', FB(12, (8, 'b'), (9, 'y')), '8 twelfths and 9 twelfths is **17 twelfths**. The size does not change.'),
        s('Take out 1 whole', E('17/12 = 12/12 + 5/12', '= **1 5/12**'), '12 twelfths is 1 whole. 5 are left. The sum is **1 5/12**.')],
        ('3/5 + 1/2 =', '1 1/10', '11/20'), use=STR)], short='2/3 + 3/4')]

D['g5-add-mixed-numbers'] = [Q('2 2/3 + 1 1/6 = 3 5/6', '3 5/6', [
    W('3 3/9', 'Added the tops and the bottoms', 'The wholes are right. For the parts, added 2 + 1 = 3 and 3 + 6 = 9.', 'Change 2/3 to sixths first.', [
        s('Check the parts', FR((2, 3, '2/3'), (3, 9, '3/9', 'r')), '3/9 is **less** than 2/3. Can that be the total?|No'),
        s('Cut thirds into sixths', FR((2, 3, '2/3'), (4, 6, '4/6')), 'Each third is 2 sixths. 2/3 is **4/6**.'),
        s('Add wholes, add parts', parts_(['2', '4/6'], ['1', '1/6'], ['3', '5/6'], hi=[(3, None)]), '2 + 1 = 3. 4/6 + 1/6 = 5/6. The sum is **3 5/6**.')],
        ('1 1/2 + 2 1/4 =', '3 3/4', '3 2/6'), use=STR),
    W('3 3/6', 'Changed only the bottom', 'Wrote 2/6 for 2/3: **2/6 + 1/6 = 3/6**. The top must change too.', '2/3 is 4/6, not 2/6.', [
        s('Compare 2/3 and 2/6', FR((2, 3, '2/3'), (2, 6, '2/6', 'r')), 'Are they the same length?|No'),
        s('Find the same length', FR((2, 3, '2/3'), (4, 6, '4/6')), 'Bottom × 2, so top × 2. 2/3 is **4/6**.'),
        s('Add the sixths', FB(6, (4, 'b'), (1, 'y')), '4 and 1 is 5 sixths. With the 3 wholes it is **3 5/6**.')],
        ('2 1/4 + 1 5/8 =', '3 7/8', '3 6/8'), use=STR)], short='2 2/3 + 1 1/6'),
    Q('7 5/8 + 1 2/3 = 8 31/24 = 9 7/24', '9 7/24', [
    W('8 7/24', 'Forgot the new whole', 'Knew 31/24 is 1 whole and 7/24, but wrote only the 7/24. The new whole is lost.', '31/24 is 1 7/24. 8 + 1 = 9.', [
        s('Look at the parts', FB(24, (15, 'b'), (16, 'y')), '15/24 and 16/24 fill **1 whole**, and 7/24 more.'),
        s('Take out the whole', E('31/24 = 24/24 + 7/24', '= **1 7/24**'), '24 twenty-fourths is **1 whole**. 7 are left.'),
        s('Add the new whole', parts_(['8', '31/24'], ['9', '7/24'], hi=[(2, None)]), '8 and 1 more is **9**. The sum is **9 7/24**.')],
        ('4 3/4 + 2 5/8 =', '7 3/8', '6 3/8'), use=STR)], short='7 5/8 + 1 2/3')]

D['g5-subtract-mixed-numbers'] = [Q('4 2/5 − 2 3/4 = 3 28/20 − 2 15/20 = 1 13/20', '1 13/20', [
    W('2 7/20', 'Took the parts the wrong way', '8/20 is less than 15/20, so did 15 − 8 = 7. We must take 15 **from** 8, and 8 is too small.', 'Exchange 1 whole: 8/20 is 28/20.', [
        s('Look at the parts', FR((8, 20, '8/20'), (15, 20, '15/20', 'y')), 'I have 8/20. Can I take away 15/20?|No'),
        s('Exchange 1 whole', FB(20, (20, 'y'), (8, 'b')), '1 whole is 20/20. 20 and 8 is **28/20**. Now 3 wholes and 28/20.'),
        s('Take away 15/20', FB(20, (28, 'b'), xp=15), '28 − 15 = 13. 3 − 2 = 1. The potatoes are **1 13/20 kg** heavier.')],
        ('3 1/4 − 1 2/3 =', '1 7/12', '2 5/12'), use=STR),
    W('2 13/20', 'Did not take the whole away', 'Made 28/20, but kept 4 wholes: 4 − 2 = 2. One whole was used for the parts.', '4 becomes 3.', [
        s('Exchange 1 whole', FB(20, (20, 'y'), (8, 'b')), 'Where did the 20/20 come from?|1 of the 4 wholes'),
        s('Cross out the 4', parts_(['4', '8/20'], ['3', '28/20'], hi=[(2, None)]), 'I gave 1 whole away. **3** wholes are left.'),
        s('Subtract', TB(['', 'Wholes', 'Parts'], ['have', '3', '28/20'], ['take away', '2', '15/20'], ['left', '1', '13/20'], h=1, hi=[(3, None)]), '3 − 2 = 1. 28 − 15 = 13. The answer is **1 13/20** kg.')],
        ('5 1/3 − 2 1/2 =', '2 5/6', '3 5/6'), use=STR)], short='Potatoes and carrots'),
    Q('5 2/3 − 1 8/9 = 4 15/9 − 1 8/9 = 3 7/9', '3 7/9', [
    W('3 8/9', 'Exchanged 1 whole for 10', 'Added 10 to the 6: 16/9, then 16 − 8 = 8. In ninths, 1 whole is **9** parts, not 10.', '1 whole = 9/9.', [
        s('Cut 1 whole into ninths', FB(9, (9, 'y')), 'Count the parts in 1 whole. How many?|9'),
        s('Add them to 6/9', FB(9, (9, 'y'), (6, 'b')), '9 and 6 is **15** ninths. Now we have 4 15/9.'),
        s('Take away 8/9', FB(9, (15, 'b'), xp=8), '15 − 8 = 7 ninths. 4 − 1 = 3. The answer is **3 7/9**.')],
        ('4 1/4 − 1 5/8 =', '2 5/8', '2 7/8'), use=STR)], short='5 2/3 − 1 8/9')]

D['g5-multi-step-problems'] = [Q('3/4 + 1 1/3 − 1/2 = 19/12 = 1 7/12', '1 7/12', [
    W('1 3/5', 'Used the tops and the bottoms', 'Did 3 + 1 − 1 = 3 and 4 + 3 − 2 = 5. The parts are not the same size.', 'Make all of them twelfths.', [
        s('Look at the parts', FR((3, 4, '3/4'), (1, 3, '1/3', 'y'), (1, 2, '1/2', 'r')), 'Are the parts the same size?|No'),
        s('Make twelfths', FR((9, 12, '9/12'), (4, 12, '4/12', 'y'), (6, 12, '6/12', 'r')), '3/4 is **9/12**. 1/3 is **4/12**. 1/2 is **6/12**.'),
        s('Add, then take away', E('9 + 16 − 6 = 19', '19/12 = **1 7/12**'), '1 1/3 is 16/12. 19 twelfths is **1 7/12**.')],
        ('2/3 + 1 1/4 − 1/2 =', '1 5/12', '1 2/5'), use=STR),
    W('2 1/12', 'Stopped before the last step', 'Added 3/4 and 1 1/3 and got 25/12. That is **2 1/12**. Did not take away 1/2.', 'Now take away 6/12.', [
        s('Add the first two', FB(12, (9, 'b'), (16, 'y')), '9 twelfths and 16 twelfths is **25** twelfths. Are we done?|No'),
        s('Circle the next step', E('3/4 + 1 1/3 ((−)) 1/2'), 'There is one more sign. Take away 1/2. That is **6/12**.'),
        s('Take away 6 twelfths', FB(12, (25, 'b'), xp=6), '25 − 6 = 19 twelfths. The answer is **1 7/12**.')],
        ('1/2 + 1 3/4 − 1/3 =', '1 11/12', '2 3/12'), use=STR)], short='3/4 + 1 1/3 − 1/2'),
    Q('Milk 1/5 cup, water 3/4 cup: 11/20 cup more', '11/20', [
    W('19/20 cup', 'Added the milk and the water', 'Added: **15/20 + 4/20 = 19/20**. “How much more” asks for the difference.', 'How much more: subtract.', [
        s('Draw both drinks', FR((3, 4, 'Water'), (1, 5, 'Milk', 'y')), 'Which is more? How much **more**? Look at the gap.'),
        s('Make twentieths', FR((15, 20, '15/20'), (4, 20, '4/20', 'y')), 'Water is **15/20**. Milk is **4/20**.'),
        s('Take away the milk', FB(20, (15, 'b'), xp=4), '15 − 4 = 11. Noor drinks **11/20 cup** more water.')],
        ('Tea: 1/3 cup. Juice: 1/2 cup. How much more juice?', '1/6 cup', '5/6 cup'), use=STR)], short='How much more water?')]

D['g5-multiply-fractions-by-integers'] = [Q('3/7 × 4 = 12/7 = 1 5/7', '1 5/7', [
    W('12/28', 'Multiplied the bottom too', 'Did 3 × 4 = 12 and 7 × 4 = 28. That makes the parts smaller. They stay sevenths.', 'Only the top: 12 sevenths.', [
        s('Make 4 groups of 3/7', FR((3, 7, '3/7'), (3, 7, '3/7', 'y'), (3, 7, '3/7'), (3, 7, '3/7', 'y')), 'What size is every part?|sevenths'),
        s('Put them together', FB(7, (3, 'b'), (3, 'y'), (3, 'b'), (3, 'y')), '3, 6, 9, 12. We have 12 **sevenths**: 12/7.'),
        s('Write it 2 ways', E('12/7 = 7/7 + 5/7', '= **1 5/7**'), '7 sevenths is 1 whole. 5 are left. **1 5/7**')],
        ('2/5 × 3 =', '6/5', '6/15'), use=STR),
    W('7/7', 'Added the 4 to the top', 'Did 3 + 4 = 7. The sign is ×: we need 4 groups of 3 sevenths.', '4 groups of 3 sevenths.', [
        s('Circle the sign', E('3/7 ((×)) 4'), 'Times 4. That is 3/7, **4 times**.'),
        s('Make 4 groups of 3/7', FR((3, 7, '3/7'), (3, 7, '3/7', 'y'), (3, 7, '3/7'), (3, 7, '3/7', 'y')), 'Count the sevenths: 3, 6, 9, **12**.'),
        s('Take out 1 whole', FB(7, (3, 'b'), (3, 'y'), (3, 'b'), (3, 'y')), '12/7 is 1 whole and 5/7 more: **1 5/7**.')],
        ('2/9 × 5 =', '10/9', '7/9'), use=STR)], short='3/7 × 4'),
    Q('1 3/4 × 3 = 3 9/4 = 5 1/4', '5 1/4', [
    W('3 3/4', 'Multiplied only the whole', 'Did 1 × 3 = 3 and kept the 3/4. The 3/4 is in all 3 groups too.', 'The 3/4 is also × 3.', [
        s('Make 3 groups of 1 3/4', FC((1, 1), (3, 4, '', 'y'), (1, 1), (3, 4, '', 'y'), (1, 1), (3, 4, '', 'y')), 'How many wholes? How many 3/4s?|3 and 3'),
        s('Put the 3/4s together', FB(4, (3, 'y'), (3, 'b'), (3, 'y')), '3/4 × 3 is 9/4. That is **2 1/4**.'),
        s('Add wholes and parts', E('3 + 2 1/4 = **5 1/4**'), '3 wholes and 2 1/4 more. **1 3/4 × 3 = 5 1/4**')],
        ('1 2/3 × 2 =', '3 1/3', '2 2/3'), use='fraction circles')], short='1 3/4 × 3')]
