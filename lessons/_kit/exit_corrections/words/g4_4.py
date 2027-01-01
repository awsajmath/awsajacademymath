"""Grade 4, fourth batch: decimals to thousandths, negative numbers, factors and multiples, powers, percentages, volume, perimeter, line graphs, moving shapes, Roman numerals."""
import math
from kit import *

D = {}
INK, RED, BLUE, FILL, YEL = '#1A1614', '#C62828', '#0D47A1', '#7A9AC2', '#F6C96A'
DCT, GRID, NLT, CUBES = 'decimal place value counters', 'a hundred grid', 'a number line', 'centimeter cubes'


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3, d=''): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def tag(x, y, s): return f"<circle cx='{x:g}' cy='{y:g}' r='11' fill='#fff' stroke='{RED}' stroke-width='2'/>" + tx(x, y + 6, s, 16)


def DC(*d, hi=None):
    """Decimal place value counters from the ones: DC(0, 6, 0, 3) = 0.603. hi = the column to look at."""
    W, r = 80, 17; rows = max(3, *((n + 1) // 2 for n in d)); H = 34 + rows * 36 + 6; s = ''
    for i, n in enumerate(d):
        x = 3 + i * W; word = ('1', '0.1', '0.01', '0.001')[i]
        s += f"<rect x='{x}' y='3' width='{W}' height='{H}' fill='{'#FFF1C9' if hi == i else '#fff'}' stroke='{INK}' stroke-width='2.5'/>" + tx(x + W / 2, 24, ('Ones', 'Tenths', 'Hundr.', 'Thous.')[i], 17, INK)
        for k in range(n):
            cx, cy = x + 21 + k % 2 * 38, 55 + k // 2 * 36
            s += f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{('#EDA9A4', YEL, '#A8D3AA', '#D3BCE4')[i]}' stroke='{INK}' stroke-width='1.6'/>" + tx(cx, cy + 5, word, (17, 15, 13, 11)[i], INK)
    return SV(len(d) * W + 6, H + 6, s + ln(3, 34, len(d) * W + 3, 34, INK, 2) + f"<circle cx='{3 + W}' cy='{H - 6}' r='6' fill='{RED}'/>")


BOX = dict(A=(12, 66), B=(196, 66), C=(196, 164), D=(12, 164), E=(72, 18), F=(256, 18), G=(256, 116), H=(72, 116))
BE = ['AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'GH', 'HE', 'AE', 'BF', 'CG', 'DH']
def box3(red=(), faces=()):
    """A rectangular prism with its hidden edges. red = edges in red with numbers (1 to 4 front, 5 to 8 back, 9 to 12 joining), faces = words on it."""
    P = lambda k: 'M' + 'L'.join(f'{BOX[c][0]} {BOX[c][1]}' for c in k) + 'Z'
    s = f"<path d='{P('ABCD')}' fill='#A9C3E3'/><path d='{P('AEFB')}' fill='#DCE8F5'/><path d='{P('BFGC')}' fill='#7A9AC2'/>"
    for i, e in enumerate(BE, 1):
        if i not in red: s += ln(*BOX[e[0]], *BOX[e[1]], INK, 3, '6 6' if 'H' in e else '')
    for i in red: e = BE[i - 1]; s += ln(*BOX[e[0]], *BOX[e[1]], RED, 6, '2 9' if 'H' in e else '')
    for i in red: a, b = (BOX[c] for c in BE[i - 1]); s += tag((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, i)
    return SV(270, 180, s + ''.join(tx(x, y, w, 26) for x, y, w in faces))


def net():
    s = ''; R = [(50, 4, 96, 44, 1), (50, 48, 96, 64, 2), (50, 112, 96, 44, 3), (6, 48, 44, 64, 4), (146, 48, 44, 64, 5), (190, 48, 96, 64, 6)]
    for x, y, w, h, n in R: s += f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{['#DCE8F5', '#A9C3E3', '#7A9AC2'][n % 3]}' stroke='{INK}' stroke-width='3'/>" + tx(x + w / 2, y + h / 2 + 9, n, 26, INK)
    return SV(292, 160, s)


# ---------------------------------------------------------------- pictures used in more than one lesson
OT = ['Ones', 'Tenths', 'Hundredths', 'Thousandths']
def PD(*rows, n=3, hi=None, side=False):
    """Decimal place value table. n = how many places, hi = the column to look at, side = a word before each row."""
    return TB(([''] if side else []) + OT[:n], *rows, h=1, z=30, **({'hi': [(None, hi)]} if hi is not None else {}))
def NEG(a, b, *m, **o): return NL(a, b, 1, m=m, **o)
def tenths(a, x=0):
    """a tenths in rows of ten, the last x crossed out."""
    b = a - 10; return OB((10, 'c', 'b', '', max(0, x - b)), (b, 'c', 'y', '', min(x, b))) if b > 0 else OB((a, 'c', 'b', '', x))
def RN(a, b, x, w):
    """x on a line from a to b, with halfway."""
    g = lambda v: f'{v:g}'; h = round((a + b) / 2, 3)
    return NL(a, b, round((b - a) / 10, 3), t=[(a, g(a)), (h, g(h)), (b, g(b))], m=[(x, w, 'r')])


# ================================================================ decimals
D['g4-complements-to-1'] = [Q('0.58 + 0.42 = 1', '0.42', [
    W('0.52', 'Made 10 in each place', 'Made 10 two times: 5 and **5**, then 8 and **2**. But the 8 and 2 already make 1 more tenth.', 'Hundredths make 10. Tenths make 9.', [
        S('Shade 0.58', DG((58, '0.58')), '“58 squares are shaded. How many are empty?”'),
        S('Fill the empty squares', DG((58, '', 42)), '“2 squares fill this column. Then 4 full columns. That is **42**.”'),
        S('Look at each place', TB(['', 'Tenths', 'Hundredths'], ['0.58', '5', '8'], ['0.42', '4', '2'], ['make', '9', '10'], h=1, hi=[(3, None)]), '“Tenths make **9**. Hundredths make **10**. 0.58 + **0.42** = 1”')],
        ('0.34 + ? = 1', '0.66', '0.76'), use=GRID)], short='0.58 + ? = 1'),
    Q('1 m − 0.385 m = 0.615 m', '0.615 m', [
    W('0.625 m', 'Made 10 in 2 places', 'Made 9 with the tenths, but then made 10 with the hundredths **and** the thousandths.', 'Only the last place makes 10. The others make 9.', [
        S('Draw the ribbon', BM([(385, '0.385'), (615, '?')], top='1 m'), '“The whole ribbon is 1 m. One piece is 0.385 m.”'),
        S('Make 9, make 9, make 10', TB(['', 'Tenths', 'Hundredths', 'Thousandths'], ['0.385', '3', '8', '5'], ['rest', '6', '1', '5'], ['make', '9', '9', '10'], h=1, hi=[(3, None)]), '“3 and 6 make 9. 8 and **1** make 9. 5 and 5 make 10.”'),
        S('Write the rest', BM([(385, '0.385'), (615, '0.615')], top='1 m'), '“0.385 + 0.615 = 1. The rest is **0.615 m**.”')],
        ('1 − 0.274 =', '0.726', '0.736'), use='a strip of paper'),
    W('1.385 m', 'Added the piece', 'Added: **1 + 0.385 = 1.385**. But the rest is a part of the 1 m, so it is shorter than 1 m.', 'The rest is a part. It is less than 1 m.', [
        S('Hold up 1 m', BM([(1000, '1 m')], [(385, '0.385'), (615, '?')]), '“We cut it. Can one part be longer than the whole ribbon?” (No)'),
        S('Start at the piece', NL(0, 1, .1, t=[(0, '0'), (.385, '0.385'), (1, '1')], j=[(.385, 1, '?')]), '“From 0.385, how much more to get to 1?”'),
        S('Write the rest', BM([(385, '0.385'), (615, '0.615')], top='1 m'), '“0.385 + 0.615 = 1. The rest is **0.615 m**.”')],
        ('A 1 m rope is cut. One piece is 0.246 m. How long is the rest?', '0.754 m', '1.246 m'), use='a strip of paper')], short='The rest of the ribbon')]

D['g4-add-and-subtract-decimals-across-1'] = [Q('0.8 + 0.5 = 1.3', '1.3', [
    W('0.13', 'Wrote 13 tenths as 0.13', '**8 + 5 = 13**, but 0.13 is 13 hundredths. We have 13 **tenths**.', '13 tenths is 1.3.', [
        S('Make both numbers', OB((8, 'c', 'b', '0.8'), (5, 'c', 'y', '0.5')), '“Each counter is **0.1**. I have 8 tenths and 5 tenths.”'),
        S('Fill the first frame', F(8, 5), '“2 of the 5 fill it. 10 tenths make **1**.”'),
        S('Read the number', PD(['1.', '3'], n=2), '“1 whole and 3 tenths. **0.8 + 0.5 = 1.3**”')],
        ('0.9 + 0.6 =', '1.5', '0.15'), use='2 ten frames and counters'),
    W('1.5', 'Added all of the 0.5', 'Made 1, then added all: **1 + 0.5 = 1.5**. But 0.2 of it was used.', 'Use 0.2 first. Then add only 0.3.', [
        S('Make 0.8', F(8), '“Each counter is 0.1. 0.8 needs **0.2** more to make 1.”'),
        S('Break apart 0.5', PW('0.5', '0.2', '0.3'), '“0.2 goes to the 0.8. **0.3** is left.”'),
        S('Jump to 1, then jump 0.3', L(1.3, (.8, 1, '+ 0.2'), (1, 1.3, '+ 0.3')), '“1 + 0.3 = 1.3. **0.8 + 0.5 = 1.3**”')],
        ('0.9 + 0.6 =', '1.5', '1.6'), use='2 ten frames and counters')], short='0.8 + 0.5'),
    Q('1.4 − 0.9 = 0.5', '0.5', [
    W('1.5', 'Turned the tenths round', 'Did not exchange. Did **9 − 4 = 5** in the tenths and kept the 1.', '1.4 is 14 tenths.', [
        S('Make 1.4', tenths(14), '“Each counter is 0.1. 1.4 is **14 tenths**.”'),
        S('Take away 9 tenths', tenths(14, 9), '“Take 4 to get to 1. Then take 5 more.”'),
        S('Count what is left', OB((5, 'c', 'b')), '“5 tenths are left. **1.4 − 0.9 = 0.5**”')],
        ('1.6 − 0.9 =', '0.7', '1.3'), use='2 ten frames and counters'),
    W('0.1', 'Took away 0.9 again', 'Took 0.4 to get to 1, then took all of the 0.9: **1 − 0.9 = 0.1**.', 'Take 0.4. Then take only 0.5.', [
        S('Break apart 0.9', PW('0.9', '0.4', '0.5'), '“1.4 needs to lose **0.4** to get to 1.”'),
        S('Jump back to 1', L(1, (1.4, 1, '− 0.4')), '“0.4 is used. **0.5** is still left to take.”'),
        S('Jump back 0.5 more', L(.5, (1.4, 1, '− 0.4'), (1, .5, '− 0.5')), '“1 − 0.5 = 0.5. **1.4 − 0.9 = 0.5**”')],
        ('1.6 − 0.9 =', '0.7', '0.1'), show=2, use=NLT)], short='1.4 − 0.9')]

D['g4-add-decimals-with-different-numbers-of-decimal-places'] = [Q('2.36 + 1.9 = 4.26', '4.26', [
    W('2.55', 'Lined up the last digits', 'Put the 9 under the 6, so 1.9 became 0.19: **2.36 + 0.19 = 2.55**.', 'Line up the points. 9 tenths go under 3 tenths.', [
        S('Make 1.9', DC(1, 9, 0), '“1.9 is 1 one and 9 **tenths**. It has no hundredths.”'),
        S('Line up the points', C('2.36', '1.90', '+', hi=2), '“Point under point. The 9 goes under the **3**. I write a 0 at the end.”'),
        S('Add each column', C('2.36', '1.90', '+', top={0: '1'}, ans='4.26'), '“3 + 9 = 12 tenths. That is 1 one and 2 tenths. **4.26**”')],
        ('3.47 + 1.8 =', '5.27', '3.65'), use='a place value chart'),
    W('3.126', 'Wrote 12 in the tenths', 'Added the tenths, **3 + 9 = 12**, and wrote both digits. One place holds only one digit.', '12 tenths is 1 one and 2 tenths.', [
        S('Add the tenths', OB((3, 'c', 'b', '0.3'), (9, 'c', 'y', '0.9')), '“Each counter is 0.1. 3 tenths and 9 tenths make **12 tenths**.”'),
        S('Exchange 10 tenths', F(10, 2), '“10 tenths make **1 one**. 2 tenths are left.”'),
        S('Write the new one', C('2.36', '1.90', '+', top={0: '1'}, hi=0, ans='4.26'), '“2 + 1 + 1 = 4 ones. **2.36 + 1.9 = 4.26**”')],
        ('3.47 + 1.8 =', '5.27', '4.127'), use='2 ten frames and counters')], short='2.36 + 1.9'),
    Q('0.59 + 11.9 = 12.49', '12.49', [
    W('11.49', 'Lost the new one', 'Added the tenths, **5 + 9 = 14**, wrote the 4 and forgot the new one.', '14 tenths is 1 one and 4 tenths.', [
        S('Add the tenths', F(5, 9), '“Each counter is 0.1. 5 and 9 make 14 tenths. **1 one** and 4 tenths.”'),
        S('Write the new one', C(' 0.59', '11.90', '+', top={1: '1'}, hi=1, ans='  .49'), '“14 tenths: I write 4, and I write the new **1** over the ones.”'),
        S('Add the ones', C(' 0.59', '11.90', '+', top={1: '1'}, ans='12.49'), '“0 + 1 + 1 = 2 ones. **0.59 + 11.9 = 12.49**”')],
        ('0.64 + 12.7 =', '13.34', '12.34'), use='2 ten frames and counters'),
    W('11.68', 'Put the 9 in hundredths', 'Read 11.9 as 11.09 and put the 9 under the 9: **0.59 + 11.09 = 11.68**.', 'The 9 is next to the point: 9 tenths.', [
        S('Compare the 2 numbers', DG((90, '0.9'), (9, '0.09')), '“9 tenths is 9 full columns. 9 hundredths is 9 small squares.”'),
        S('Write the 9 in its place', TB(['Tens', 'Ones', 'Tenths', 'Hundr.'], ['', '0.', '5', '9'], ['1', '1.', '9', '0'], h=1, z=30, hi=[(None, 2)]), '“11.9: the 9 is first after the point. It is in the **tenths**.”'),
        S('Add each column', C(' 0.59', '11.90', '+', top={1: '1'}, ans='12.49'), '“9 + 0 = 9. 5 + 9 = 14. **0.59 + 11.9 = 12.49**”')],
        ('0.64 + 12.7 =', '13.34', '12.71'), use=GRID)], short='0.59 + 11.9')]

D['g4-subtract-decimals-with-different-numbers-of-decimal-places'] = [Q('8.4 − 2.15 = 6.25', '6.25', [
    W('6.35', 'No exchange', 'Did **5 − 0 = 5** in the hundredths, or exchanged and forgot that the 4 tenths are now 3.', 'Exchange 1 tenth. 4 tenths are now 3.', [
        S('Can I take 5 from 0?', C('8.40', '2.15', M, hi=3), '“8.4 is 8.40. There are 0 hundredths. I need to take 5. Not enough.”'),
        S('Exchange 1 tenth', DC(8, 3, 10, hi=2), '“1 tenth is 10 hundredths. Now I have **3** tenths and 10 hundredths.”'),
        S('Subtract each column', C('8.40', '2.15', M, top={2: '3', 3: '10'}, cr=[2, 3], ans='6.25'), '“10 − 5 = 5. 3 − 1 = 2. 8 − 2 = 6. The answer is **6.25**.”')],
        ('7.6 − 3.24 =', '4.36', '4.44 or 4.46'), use=DCT),
    W('5.89', 'Put the 4 in hundredths', 'Wrote the 4 over the 5, so 8.4 became 8.04: **8.04 − 2.15 = 5.89**.', '8.4 is 8.40. The 4 is in the tenths.', [
        S('Compare 8.4 and 8.04', MM((DC(0, 4), '0.4'), (DC(0, 0, 4), '0.04')), '“In 8.4, the 4 is 4 **tenths**, not 4 hundredths.”'),
        S('Line up the points', C('8.40', '2.15', M, hi=2), '“4 tenths go over 1 tenth. The empty place gets a **0**.”'),
        S('Exchange and subtract', C('8.40', '2.15', M, top={2: '3', 3: '10'}, cr=[2, 3], ans='6.25'), '“10 − 5 = 5. 3 − 1 = 2. 8 − 2 = 6. The answer is **6.25**.”')],
        ('7.6 − 3.24 =', '4.36', '3.82'), use='a place value chart'),
    W('6.3', 'Left out the 5', 'Nothing was over the 5, so the 5 was left out: **8.4 − 2.1 = 6.3**.', 'Write a 0 over the 5. Then take the 5 away.', [
        S('Find the empty place', PD(['8.', '4', '?'], ['2.', '1', '5'], hi=2), '“What is over the 5? Nothing yet. We still have to take away the 5.”'),
        S('Write a 0', PD(['8.', '4', '0'], ['2.', '1', '5'], hi=2), '“4 tenths is the same as 40 hundredths. 8.4 = **8.40**.”'),
        S('Exchange and subtract', C('8.40', '2.15', M, top={2: '3', 3: '10'}, cr=[2, 3], ans='6.25'), '“10 − 5 = 5. 3 − 1 = 2. 8 − 2 = 6. The answer is **6.25**.”')],
        ('7.6 − 3.24 =', '4.36', '4.4'), use='a place value chart')])]

D['g4-efficient-strategies-for-adding-and-subtracting-decimals'] = [Q('15 − 4.25 = 10.75', '10.75', [
    W('11.25', 'Kept the 0.25', 'Took 4 from 15 and wrote the 0.25 again: **15 − 4 = 11**, then .25. The 0.25 was never taken away.', 'Take away 0.25. Then take away 4.', [
        S('Break apart 4.25', PW('4.25', '4', '0.25'), '“I have to take away **both** parts.”'),
        S('Take away 0.25, then 4', L(10.75, (15, 14.75, '− 0.25'), (14.75, 10.75, '− 4')), '“15 − 0.25 = 14.75. Then 14.75 − 4 = 10.75. That is **below** 11.”'),
        S('Test it', C('10.75', ' 4.25', '+', top={1: '1', 3: '1'}, ans='15.00'), '“10.75 and 4.25 make 15. **15 − 4.25 = 10.75**”')],
        ('12 − 3.25 =', '8.75', '9.25'), use=NLT),
    W('11.75', 'Forgot the exchange', 'Did **1 − 0.25 = 0.75**, which is right, but still had 15 ones: **15 − 4 = 11**.', 'I used 1 of the ones. Now there are 14.', [
        S('Exchange 1 one', BM([(14, '14'), (3, '1', 'y')], top='15'), '“I open 1 of the 15 ones. It is 100 hundredths. **14** ones are left.”'),
        S('Take 0.25 from the 1', DG((75, '0.75 is left')), '“100 hundredths take away 25 is 75. **0.75** is left.”'),
        S('Take 4 from the 14', C('14', ' 4', M, ans='10'), '“14 − 4 = 10. 10 and 0.75 is 10.75. **15 − 4.25 = 10.75**”')],
        ('12 − 3.25 =', '8.75', '9.75'), use=GRID),
    W('10.25', 'Gave back 0.25', 'Took away 5, which is easy, then gave back 0.25. But 5 is **0.75** more than 4.25.', '4.25 to 5 is 0.75. Give back 0.75.', [
        S('Take away 5 first', L(10, (15, 10, '− 5')), '“5 is easier. But it is more than 4.25. I took too much.”'),
        S('How much too much?', L(5, (4.25, 5, '+ 0.75')), '“From 4.25 to 5 is **0.75**. I took 0.75 too much.”'),
        S('Give back 0.75', L(10.75, (15, 10, '− 5'), (10, 10.75, '+ 0.75')), '“10 + 0.75 = 10.75. **15 − 4.25 = 10.75**”')],
        ('12 − 3.25 =', '8.75', '8.25'), use=NLT)])]

D['g4-decimal-sequences'] = [Q('2.36, 2.39, 2.42: add 0.03, then 2.45', 'add 0.03; 2.45', [
    W('add 3', 'Forgot the place', 'Saw that 6 goes to 9 and wrote 3. But the 6 and the 9 are **hundredths**.', '3 hundredths is 0.03.', [
        S('Look at the place', PD(['2.', '3', '6'], ['2.', '3', '9'], hi=2), '“Which digit changes? The **hundredths**: 6 to 9.”'),
        S('Shade 0.36, then 0.39', DG((36, '0.36'), (36, '0.39', 3)), '“I colored 3 more small squares. That is 3 hundredths, **0.03**.”'),
        S('Jump 0.03 each time', NL(2.36, 2.45, .03, t=[(2.36, '2.36'), (2.39, '2.39'), (2.42, '2.42'), (2.45, '2.45')], j=[(2.36, 2.39, '+ 0.03'), (2.39, 2.42, '+ 0.03'), (2.42, 2.45, '+ 0.03')]), '“The rule is **add 0.03**. The next term is **2.45**.”')],
        ('4.12, 4.14, 4.16. Rule?', 'add 0.02', 'add 2'), use=GRID),
    W('add 0.3', 'Wrote 3 tenths', 'Wrote 3 **tenths**. But 2.36 and 0.3 more is 2.66, not 2.39.', '0.3 is 3 columns. 0.03 is 3 small squares.', [
        S('Compare 0.3 and 0.03', DG((30, '0.3'), (3, '0.03')), '“0.3 is 3 full columns. 0.03 is 3 small squares.”'),
        S('Test the rule', PD(['2.', '3', '6'], ['0.', '0', '3'], ['2.', '3', '9'], hi=2), '“The tenths stay 3. Only the hundredths change: 6 and **3** more is 9.”'),
        S('Write the rule and go on', L(2.45, (2.39, 2.42, '+ 0.03'), (2.42, 2.45, '+ 0.03')), '“The rule is **add 0.03**. The next term is **2.45**.”')],
        ('4.12, 4.14, 4.16. Rule?', 'add 0.02', 'add 0.2'), use=GRID)], short='2.36, 2.39, 2.42'),
    Q('19, 18.4, 17.8: subtract 0.6, then 17.2', 'subtract 0.6; 17.2', [
    W('subtract 1.4', 'Mixed ones and tenths', 'Did 19 to 18 is 1, then wrote the 4 tenths of 18.4. But 19 − 1.4 is 17.6, not 18.4.', 'From 18.4 up to 19 is 0.6.', [
        S('Put them on a line', NL(18, 19, .1, t=[(18, '18'), (18.4, '18.4'), (19, '19')], m=[(18.4, '18.4', 'r')]), '“18.4 is between 18 and 19. So we went down **less than 1**.”'),
        S('Count the tenths', L(18.4, (19, 18.4, '− 0.6')), '“From 19 back to 18.4 is 6 tenths. **0.6**”'),
        S('Go on', L(17.2, (18.4, 17.8, '− 0.6'), (17.8, 17.2, '− 0.6')), '“The rule is **subtract 0.6**. The next term is **17.2**.”')],
        ('12, 11.3, 10.6. Rule?', 'subtract 0.7', 'subtract 1.3'), use=NLT),
    W('18.4 comes next', 'Went up', 'Found 0.6 but added it: **17.8 + 0.6 = 18.4**. The numbers are getting smaller.', 'The numbers go down, so subtract.', [
        S('Up or down?', LB(('19', 19, 'b'), ('18.4', 18.4, 'b'), ('17.8', 17.8, 'b')), '“Each number is a little **smaller**. We go down.”'),
        S('Draw the jumps', L(17.8, (19, 18.4, '− 0.6'), (18.4, 17.8, '− 0.6')), '“Each jump goes back 0.6.”'),
        S('Make one more jump', L(17.2, (18.4, 17.8, '− 0.6'), (17.8, 17.2, '− 0.6')), '“17.8 − 0.6 = 17.2. The next term is **17.2**.”')],
        ('12, 11.3, 10.6. What is the next term?', '9.9', '11.3'), use=NLT)], short='19, 18.4, 17.8')]

PH = lambda *r, **o: TB(['Hundreds', 'Tens', 'Ones', 'Tenths'], *r, h=1, z=30, **o)
D['g4-multiply-and-divide-decimals-missing-values'] = [Q('7.7 × 100 = 770', '100', [
    W('10', 'Counted only 1 place', 'Saw 77 and 770: one more 0. But 7.7 is not 77. **7.7 × 10 = 77**.', '2 places to the left is × 100.', [
        S('Put 7.7 on the chart', PH(['', '', '7.', '7']), '“7 ones and 7 tenths.”'),
        S('Move the digits 1 place', PH(['', '', '7.', '7'], ['', '7', '7', '']), '“1 place to the left is × 10. That is 77. I need 770.”'),
        S('Move 1 more place', PH(['', '', '7.', '7'], ['', '7', '7', ''], ['7', '7', '0', ''], hi=[(3, None)]), '“2 places is × 10 and × 10 again: × 100. **7.7 × 100 = 770**”')],
        ('4.6 × ? = 460', '100', '10'), show=2, use='a place value chart'),
    W('1,000', 'Counted the digits', 'Counted the 3 digits in 770 and wrote 3 zeros. But **7.7 × 1,000 = 7,700**.', 'Count the places the digits move.', [
        S('Find the first 7', PH(['', '', '7.', '7'], ['7', '7', '0', '']), '“In 7.7 the first 7 is in the ones. In 770 it is in the **hundreds**.”'),
        S('Count the places', L(770, (7.7, 77, '× 10'), (77, 770, '× 10')), '“Ones to tens, tens to hundreds. **2** places.”'),
        S('Write the number', E('× 10 × 10', '= × **100**'), '“2 places, so × 100. **7.7 × 100 = 770**”')],
        ('4.6 × ? = 460', '100', '1,000'), use='a place value chart')], short='7.7 × ? = 770'),
    Q('9.5 ÷ 10 = 0.95', '9.5', [
    W('0.095', 'Divided again', 'Divided by 10 again: **0.95 ÷ 10 = 0.095**. The start number is bigger.', 'Go back with × 10.', [
        S('Draw the machine', E('? **÷ 10** = 0.95'), '“A number goes in. It is divided by 10. 0.95 comes out.”'),
        S('Go back with × 10', PD(['0.', '9', '5'], ['9.', '5', '']), '“The opposite of ÷ 10 is **× 10**. The digits move 1 place to the left.”'),
        S('Test it', PD(['9.', '5', ''], ['0.', '9', '5'], hi=None), '“I put 9.5 in. 0.95 comes out. The start number is **9.5**.”')],
        ('? ÷ 10 = 0.38', '3.8', '0.038'), use='a place value chart'),
    W('95', 'Moved 2 places', 'Took the point away and wrote 95. That is 2 places: **95 ÷ 100 = 0.95**.', '÷ 10 is 1 place, not 2.', [
        S('Test 95', TB(['Tens', 'Ones', 'Tenths', 'Hundr.'], ['9', '5', '', ''], ['', '9.', '5', ''], h=1, z=30), '“95 ÷ 10 = 9.5. That is not 0.95. So 95 is too big.”'),
        S('Go back 1 place', TB(['Tens', 'Ones', 'Tenths', 'Hundr.'], ['', '0.', '9', '5'], ['', '9.', '5', ''], h=1, z=30, hi=[(2, None)]), '“From 0.95, move the digits **1 place** to the left. 9.5”'),
        S('Test it', E('**9.5** ÷ 10', '= 0.95'), '“9.5 ÷ 10 = 0.95. The start number is **9.5**.”')],
        ('? ÷ 10 = 0.38', '3.8', '38'), use='a place value chart')], short='? ÷ 10 = 0.95')]


# ================================================================ 3D shapes, factors and multiples
D['g4-3d-shapes'] = [Q('A rectangular prism: 6 faces, 12 edges, 8 vertices', '6, 12, 8', [
    W('3 faces', 'Counted what they can see', 'Counted only the faces in the picture: top, front and side. The other 3 faces are behind and under.', 'Each face has a partner on the other side.', [
        S('Count the faces you see', box3(faces=[(134, 104, '1'), (164, 51, '2'), (226, 100, '3')]), '“Front, top, side. I see **3**. Now turn the box.”'),
        S('Find the partners', TB(['front', 'back'], ['top', 'bottom'], ['left side', 'right side'], z=26), '“Every face has a partner. **3 pairs** of faces.”'),
        S('Open the box', net(), '“1, 2, 3, 4, 5, 6. A rectangular prism has **6** faces, 12 edges and 8 vertices.”')],
        ('Look at a picture of a cube. How many faces does the cube have?', '6', '3'), show=2, use='a real box'),
    W('9 edges', 'Missed the hidden edges', 'Counted only the 9 edges in the picture. 3 edges are behind.', 'Count 4 front, 4 back, 4 that join them.', [
        S('Count the front edges', box3(red=(1, 2, 3, 4)), '“4 edges go round the front.”'),
        S('Count the back edges', box3(red=(5, 6, 7, 8)), '“4 more go round the back. The dotted ones are hidden. 4 + 4 = 8”'),
        S('Count the edges that join', box3(red=(9, 10, 11, 12)), '“4 edges join front and back. **12** edges. (6 faces and 8 vertices.)”')],
        ('Look at a picture of a cube. How many edges does the cube have?', '12', '9'), use='a real box')], short='6 faces, 12 edges, 8 vertices'),
    Q('Not all 3D shapes have a vertex', 'False', [
    W('True', 'Thought only of boxes', 'Thought of cubes and pyramids. They have vertices, but a sphere is a 3D shape too and it has none.', 'Look for one shape with no vertex: a sphere.', [
        S('Touch each vertex', SH({'t': 'cube', 'l': '8 vertices'}, {'t': 'pyramid', 'l': '5 vertices'}), '“A vertex is where edges meet. It feels sharp. These have some.”'),
        S('Now feel a ball', SH({'t': 'sphere', 'l': '0 vertices'}), '“Is there a sharp corner?” (No) “A sphere is 3D and has **0** vertices.”'),
        S('Say why it is false', SH({'t': 'sphere', 'l': '0'}, {'t': 'cylinder', 'c': 'y', 'l': '0'}), '“A sphere has none. A cylinder has none. So “all” is **false**.”')],
        ('True or false? All 3D shapes have at least 1 edge.', 'False', 'True'), use='a ball, a can and a box')], short='All 3D shapes have a vertex?')]

FT = lambda n, m, a, b, k: TB([f'{n}'] + a, [f'{m}'] + b, hi=[(None, j) for j in k])
D['g4-common-factors'] = [Q('20 and 32: common factors 1, 2 and 4', '1, 2 and 4', [
    W('2 and 4', 'Forgot 1', 'Found 2 and 4, but forgot **1**. 1 is a factor of every number.', '1 is always a common factor.', [
        S('Make 1 row of 20', A(1, 20), '“1 row of 20. It works. So **1** is a factor of 20.”'),
        S('Write the pairs', TB(['20', '1 × 20', '2 × 10', '4 × 5'], ['32', '1 × 32', '2 × 16', '4 × 8'], hi=[(None, 1)], z=22), '“Start with 1 every time. Then 2. Then 3? No. Then 4.”'),
        S('Circle the same factors', FT(20, 32, ['1', '2', '4', '5', '10', '20'], ['1', '2', '4', '8', '16', '32'], (1, 2, 3)), '“In both lists: **1, 2 and 4**.”')],
        ('Find the common factors of 12 and 18.', '1, 2, 3 and 6', '2, 3 and 6'), use='counters'),
    W('4', 'Wrote only the greatest', 'Wrote only the greatest one. The question asks for **all** of them.', 'Common factors: write all of them.', [
        S('Read the question', E('common factor**s**'), '“It says factor**s**. There can be more than one.”'),
        S('List all the factors', FT(20, 32, ['1', '2', '4', '5', '10', '20'], ['1', '2', '4', '8', '16', '32'], ()), '“All the numbers that go into 20. All the numbers that go into 32.”'),
        S('Circle all the same ones', FT(20, 32, ['1', '2', '4', '5', '10', '20'], ['1', '2', '4', '8', '16', '32'], (1, 2, 3)), '“3 numbers are in both lists: **1, 2 and 4**.”')],
        ('Find the common factors of 12 and 18.', '1, 2, 3 and 6', '6'), show=2, use='counters')], short='20 and 32'),
    Q('Greatest common factor of 28 and 42: 14', '14', [
    W('7', 'Stopped too soon', '7 is a common factor, but it is not the **greatest** one. 14 goes into both too.', 'Look for a bigger one.', [
        S('List the factors of 28', TB(['1', '2', '4', '7', '14', '28']), '“1 × 28, 2 × 14, 4 × 7. Now I have them all.”'),
        S('Try each one in 42', TB(['28', '1', '2', '4', '7', '14', '28'], ['42?', 'yes', 'yes', 'no', 'yes', 'yes', 'no'], hi=[(None, 5)]), '“Start from the big end. 28? No. **14**? Yes, 3 × 14 = 42.”'),
        S('Take the greatest', TB(['28', '2 × 14'], ['42', '3 × 14'], hi=[(None, 1)], z=28), '“1, 2, 7 and 14 are common. The greatest is **14**.”')],
        ('Greatest common factor of 30 and 45?', '15', '5'), use='counters'),
    W('84', 'Found a multiple', '84 is a common **multiple**: **28 × 3 = 84**, **42 × 2 = 84**.', 'Factors of 28 are 28 or less.', [
        S('Factor or multiple?', TB(['factors of 28'], ['1, 2, 4, 7, 14, 28'], ['multiples of 28'], ['28, 56, 84 ...'], z=22, hi=[(0, None), (1, None)]), '“Factors go **into** 28. Multiples are 28 or more.”'),
        S('Break 28 into equal parts', BM([(14, '14'), (14, '14')], [(14, '14', 'y'), (14, '14', 'y'), (14, '14', 'y')], l=['28', '42']), '“Parts of 14 fit in 28. Parts of 14 fit in 42 too.”'),
        S('Check for a bigger one', E('28 ÷ **14** = 2', '42 ÷ **14** = 3'), '“No bigger number goes into both. The answer is **14**.”')],
        ('Greatest common factor of 12 and 18?', '6', '36'), use='counters')], short='28 and 42')]

D['g4-common-multiples'] = [Q('Common multiples of 3 and 6: 6, 12, 18', '6, 12, 18', [
    W('18, 36, 54', 'Started with 3 × 6', 'Did **3 × 6 = 18** and counted in 18s. 18 is a common multiple, but it is not the first one.', 'List both. Look for the first match.', [
        S('Jump in 3s and in 6s', MM((NL(0, 18, 3, j=[(i, i + 3, '') for i in range(0, 18, 3)]), '3s'), (NL(0, 18, 3, j=[(i, i + 6, '') for i in range(0, 18, 6)]), '6s'), v=1), '“Where do both land?” (6, 12, 18)'),
        S('Write both lists', TB(['3s', '3', '6', '9', '12', '15', '18'], ['6s', '', '6', '', '12', '', '18'], hi=[(None, 2), (None, 4), (None, 6)]), '“6 is in both lists. It comes **before** 18.”'),
        S('Take the first three', TB(['1st', '2nd', '3rd'], ['6', '12', '18'], h=1, z=32), '“The first three common multiples are **6, 12, 18**.”')],
        ('Write the first three common multiples of 2 and 4.', '4, 8, 12', '8, 16, 24'), use=NLT),
    W('3, 6, 9', 'Listed only the 3s', 'Wrote the first three multiples of 3. But 3 and 9 are not multiples of 6.', 'Common: the number is in both lists.', [
        S('Can I make 9 with 6s?', G(6, 3, w=['6', '3 left']), '“1 group of 6, and 3 are left. 9 is **not** a multiple of 6.”'),
        S('Write both lists', TB(['3s', '3', '6', '9', '12', '15', '18'], ['6s', '', '6', '', '12', '', '18'], hi=[(None, 2), (None, 4), (None, 6)]), '“Common means in **both** lists.”'),
        S('Write the first three', TB(['1st', '2nd', '3rd'], ['6', '12', '18'], h=1, z=32), '“In both lists: **6, 12, 18**.”')],
        ('Write the first three common multiples of 2 and 4.', '4, 8, 12', '2, 4, 6'), use='counters')], short='3 and 6'),
    Q('First common multiple of 8 and 10: 40, not 80', 'No. 40', [
    W('Yes', 'Multiplied 8 and 10', '**8 × 10 = 80** is a common multiple, but it is not the **first** one. 40 comes before it.', 'Count in 10s. Stop at the first multiple of 8.', [
        S('Count in 10s', TB(['10s', '10', '20', '30', '40'], ['in 8s?', 'no', 'no', 'no', 'yes'], hi=[(None, 4)]), '“Is 10 in the 8s? 20? 30? **40**? Yes, 5 × 8 = 40.”'),
        S('Show both ways to 40', BM([(8, '8')] * 5, [(10, '10', 'y')] * 4, l=['8s', '10s']), '“5 eights and 4 tens. Both make **40**.”'),
        S('Compare 40 and 80', NL(0, 80, 10, m=[(40, 'first', 'r'), (80, 'second', 'b')]), '“40 comes first. So **No**, Yusuf is not right.”')],
        ('What is the first common multiple of 4 and 6?', '12', '24'), use=NLT)], short='8 and 10: is it 80?')]


# ================================================================ negative numbers (1), volume (1)
D['g4-compare-and-order-negative-numbers'] = [Q('−6 < −2', '−6 < −2', [
    W('>', 'Looked only at 6 and 2', 'Thinks −6 is greater because 6 is greater than 2. But −6 is further **below** 0.', 'On the line, the number on the left is smaller.', [
        S('Show both temperatures', JG((-6, 2, '−6', 2), (-2, 2, '−2', 2), th=1, lo=-8), '“Which one is lower? **−6**. It is colder.”'),
        S('Find both on the line', NEG(-7, 1, (-6, '−6', 'r'), (-2, '−2', 'b')), '“Left is smaller. −6 is on the **left** of −2.”'),
        S('Write the sign', E('−6 ((<)) −2'), '“The small end points to the smaller number. **−6 < −2**”')],
        ('Write < or > between −8 and −5.', '<', '>'), use=NLT)], short='−6 and −2'),
    Q('−6, −3, 0, 2 from smallest to greatest', '−6, −3, 0, 2', [
    W('0, 2, −3, −6', 'Did not see the minus', 'Ordered 0, 2, 3, 6 as if there were no minus signs.', 'Negative numbers are smaller than 0.', [
        S('Which are below 0?', TB(['below 0', '0', 'above 0'], ['−3  −6', '0', '2'], h=1, z=30), '“The minus tells me: below 0. −3 and −6 come **before** 0.”'),
        S('Put them on the line', NEG(-7, 3, (-6, '−6', 'r'), (-3, '−3', 'r'), (0, '0', 'b'), (2, '2', 'b')), '“Read from left to right. Left is the smallest.”'),
        S('Write the order', TB(['−6', '−3', '0', '2'], z=32), '“From smallest to greatest: **−6, −3, 0, 2**.”')],
        ('Order from smallest to greatest: 3, −7, 0, −4.', '−7, −4, 0, 3', '0, 3, −4, −7'), use=NLT),
    W('−3, −6, 0, 2', 'Put −3 before −6', 'Put the negatives first, which is right, but thought −3 is smaller because 3 is smaller than 6.', '−6 is further below 0, so it is smaller.', [
        S('Compare −3 and −6', JG((-3, 3, '−3', 3), (-6, 3, '−6', 3), th=1, lo=-9), '“Which is colder? **−6**. It is the smaller number.”'),
        S('Jump back from 0', MM((NL(-7, 1, 1, j=[(0, -3, '3 back')]), ''), (NL(-7, 1, 1, j=[(0, -6, '6 back')]), ''), v=1), '“−6 is 6 jumps below 0. −3 is only 3 jumps. −6 is on the left.”'),
        S('Write the order', TB(['−6', '−3', '0', '2'], z=32, hi=[(0, 0), (0, 1)]), '“From smallest to greatest: **−6, −3, 0, 2**.”')],
        ('Order from smallest to greatest: 3, −7, 0, −4.', '−7, −4, 0, 3', '−4, −7, 0, 3'), show=0, use=NLT)], short='Order the 4 numbers')]

D['g4-compare-volume'] = [Q('A (5 cubes) < B (6 cubes)', '<', [
    W('>', 'Looked at the height', 'A is taller, so they chose A. But volume is how many cubes, not how tall.', 'Count the cubes in each shape.', [
        S('Which is taller?', MM((SQ('b..', 'b..', 'bbb'), 'A'), (SQ('bbb', 'bbb'), 'B')), '“A is taller. But is it **bigger**? We have to count.”'),
        S('Count the cubes', MM((SQ('b..', 'b..', 'bbb', num=1), 'A: 5 cm³'), (SQ('bbb', 'bbb', num=1), 'B: 6 cm³')), '“A has **5** cubes. B has **6** cubes.”'),
        S('Write the sign', E('5 cm³ ((<)) 6 cm³'), '“5 is less than 6. So A **<** B.”')],
        ('Build a tower of 4 cubes and a flat 2 by 3 block. Tower ? block', '<', '>'), use=CUBES)], short='A and B'),
    Q('3 layers of 4 cubes: 12 cm³', '12 cm³', [
    W('7', 'Added 4 and 3', 'Added the numbers: **4 + 3 = 7**. But each of the 3 layers has 4 cubes.', '3 layers of 4: 4 + 4 + 4.', [
        S('Build 1 layer', CU(2, 2, 1, top=1), '“1 layer has **4** cubes.”'),
        S('Put on the next layers', MM((CU(2, 2, 1), '1 layer: 4'), (CU(2, 2, 3), '3 layers: 12')), '“Each layer is 4 more: 4, 8, **12**.”'),
        S('Multiply', TB(['layers', 'cubes in each', 'volume'], ['3', '4', '12 cm³'], h=1, z=28), '“3 × 4 = 12. The volume is **12 cm³**.”')],
        ('6 cubes in each layer. 2 layers. Find the volume.', '12 cm³', '8 cm³'), use=CUBES),
    W('16', 'Counted the squares', 'Counted the squares you can see: 6 in front, 6 at the side, 4 on top. One cube can show 2 or 3 squares.', 'Count cubes, one layer at a time.', [
        S('Hold up 1 cube', CU(1, 1, 1), '“I see 3 squares. But how many cubes?” (**1**)'),
        S('Take the shape apart', MM((CU(2, 2, 1), 'layer 1'), (CU(2, 2, 1), 'layer 2'), (CU(2, 2, 1), 'layer 3')), '“Take off one layer at a time. Each layer has **4** cubes.”'),
        S('Put it together', CU(2, 2, 3, lb=['2', '2', '3']), '“4 + 4 + 4 = 12 cubes. The volume is **12 cm³**.”')],
        ('4 cubes in each layer, 2 by 2. 2 layers. Find the volume.', '8 cm³', '12 cm³'), use=CUBES)], short='3 layers of 4')]

LINE = lambda *v: TB(list(v), z=30)
D['g4-count-through-zero-in-1s'] = [Q('1, 0, −1, −2, −3', '−1, −2', [
    W('1, 2', 'Left out the minus sign', 'Went past 0 but wrote 1 and 2 with no minus. That says **above** 0.', 'Below 0, every number has a minus.', [
        S('Put a finger on 1', NEG(-4, 2, (1, 'start', 'b')), '“We go back. 1, then 0. Do we stop?” (No)'),
        S('Jump back past 0', NL(-4, 2, 1, j=[(1, 0, ''), (0, -1, ''), (-1, -2, ''), (-2, -3, '')]), '“1, 0, **negative** 1, **negative** 2, negative 3.”'),
        S('Fill the boxes', TB(['1', '0', '−1', '−2', '−3'], z=30, hi=[(0, 2), (0, 3)]), '“Below 0 I write the minus: **−1, −2**.”')],
        ('0, ?, −2, ?, −4. Write the missing numbers.', '−1, −3', '1, 3'), use=NLT)], short='1, 0, ?, ?, −3'),
    Q('−3, −2, −1, 0, 1', '−2, 1', [
    W('−4, 1', 'Went the wrong way', 'After 3 comes 4, so they wrote −4 after −3. But counting on goes **up**, to 0.', 'Counting on goes right, nearer to 0.', [
        S('Start at −3', NEG(-5, 2, (-3, 'start', 'b')), '“Count on means go **right**.”'),
        S('Jump 1 to the right', NL(-5, 2, 1, j=[(-3, -2, '+ 1'), (-2, -1, '+ 1'), (-1, 0, '+ 1'), (0, 1, '+ 1')]), '“−3 and 1 more is **−2**. We get nearer to 0.”'),
        S('Fill the boxes', TB(['−3', '−2', '−1', '0', '1'], z=30, hi=[(0, 1), (0, 4)]), '“The missing numbers are **−2** and **1**.”')],
        ('Count on: −5, ?, −3. What is missing?', '−4', '−6'), use=NLT),
    W('−2, −1', 'Turned back at 0', 'Got to 0 and wrote −1 again. After 0 we keep going up: 1.', 'Do not turn round at 0. Next is 1.', [
        S('Walk up to 0', NL(-4, 3, 1, j=[(-3, -2, ''), (-2, -1, ''), (-1, 0, '')]), '“−3, −2, −1, 0. Which way are we walking?” (Right)'),
        S('Take 1 more step', NL(-4, 3, 1, j=[(-3, -2, ''), (-2, -1, ''), (-1, 0, ''), (0, 1, '+ 1')]), '“The same way. 0 and 1 more is **1**.”'),
        S('Fill the boxes', TB(['−3', '−2', '−1', '0', '1'], z=30, hi=[(0, 1), (0, 4)]), '“The missing numbers are **−2** and **1**.”')],
        ('Count on: −2, −1, 0, ?, ?', '1, 2', '−1, −2'), use=NLT)], short='−3, ?, −1, 0, ?')]
D['g4-count-through-zero-in-multiples'] = [Q('Back in 4s: 8, 4, 0, −4, −8, −12', '0, −4, −8, −12', [
    W('0, 4, 8, 12', 'Left out the minus signs', 'Jumped the right way, but wrote 4, 8 and 12 with no minus. They are **below** 0.', 'Left of 0, write the minus.', [
        S('Jump back to 0', NL(-12, 8, 4, j=[(8, 4, '− 4'), (4, 0, '− 4')]), '“8, 4, **0**. Do we stop at 0?” (No)'),
        S('Keep jumping back', NL(-12, 8, 4, j=[(0, -4, '− 4'), (-4, -8, '− 4'), (-8, -12, '− 4')]), '“0, **negative** 4, **negative** 8, **negative** 12.”'),
        S('Write the numbers', TB(['8', '4', '0', '−4', '−8', '−12'], hi=[(0, 2), (0, 3), (0, 4), (0, 5)]), '“After 4 comes **0, −4, −8, −12**.”')],
        ('Count back in 3s: 6, 3, ?, ?, ?', '0, −3, −6', '0, 3, 6'), use=NLT)], short='Count back in 4s'),
    Q('−20, −15, −10, −5, 0, 5', '−5, 0, 5', [
    W('−15, −20, −25', 'Counted the wrong way', 'Went back again from −10. But −20, −15, −10 is going **up**, nearer to 0.', 'Look at which way the numbers go.', [
        S('Draw the first jumps', NL(-20, 5, 5, j=[(-20, -15, ''), (-15, -10, '')]), '“−20 to −15 to −10. Which way?” (Right, up to 0)'),
        S('Go on the same way', NL(-20, 5, 5, j=[(-10, -5, '+ 5'), (-5, 0, '+ 5'), (0, 5, '+ 5')]), '“5 more each time: **−5, 0, 5**.”'),
        S('Write the numbers', TB(['−20', '−15', '−10', '−5', '0', '5'], hi=[(0, 3), (0, 4), (0, 5)]), '“The next 3 numbers are **−5, 0, 5**.”')],
        ('Write the next 3 numbers: −12, −9, −6, ?, ?, ?', '−3, 0, 3', '−9, −12, −15'), use=NLT),
    W('−5, 5, 10', 'Skipped 0', 'Went from −5 to 5. That is a jump of **10**. 0 is in the middle.', '0 is a number too. Land on it.', [
        S('Jump 5 from −10', NL(-20, 10, 5, j=[(-10, -5, '+ 5')]), '“−10 and 5 more is −5.”'),
        S('Jump 5 from −5', NL(-20, 10, 5, j=[(-10, -5, '+ 5'), (-5, 0, '+ 5')]), '“−5 and 5 more. Where do we land? On **0**.”'),
        S('Jump 5 from 0', NL(-20, 10, 5, j=[(-10, -5, '+ 5'), (-5, 0, '+ 5'), (0, 5, '+ 5')]), '“0 and 5 more is 5. The next 3 numbers are **−5, 0, 5**.”')],
        ('Write the next 3 numbers: −12, −9, −6, ?, ?, ?', '−3, 0, 3', '−3, 3, 6'), use=NLT)], short='−20, −15, −10, ...')]


# ================================================================ powers
D['g4-cube-numbers'] = [Q('7³ = 7 × 7 × 7 = 343', '343', [
    W('21', 'Multiplied 7 × 3', 'Read the small 3 as times 3: **7 × 3 = 21**.', 'The small 3 means three 7s multiplied.', [
        S('Write out 7³', E('7 × 7 × 7'), '“The small 3 says: write 7 three times and **multiply**.”'),
        S('Build 1 layer', A(7, 7, sq=1, lb=1), '“7 rows of 7. **7 × 7 = 49** in 1 layer.”'),
        S('Stack 7 layers', CU(7, 7, 7), '“7 layers of 49. 7 × 49 = 343. **7³ = 343**”')],
        ('Find 5³.', '125', '15'), show=2, use='cubes'),
    W('283', 'Lost the 6 tens', 'Did **9 × 7 = 63**, wrote 3 and forgot the 6 tens. **4 × 7 = 28**, so 283.', '63 ones is 6 tens and 3 ones.', [
        S('Break apart 49', GM([40, 9], [7], [['?', '?']]), '“49 is 40 and 9. I multiply **both** by 7.”'),
        S('Multiply each part', GM([40, 9], [7], [[280, 63]]), '“40 × 7 = 280. 9 × 7 = 63. Do not lose the **6 tens** of 63.”'),
        S('Add the parts', C(280, ' 63', '+', top={0: '1'}, ans='343'), '“280 + 63 = 343. **7³ = 343**”')],
        ('6³ = 36 × 6. Find it.', '216', '186'), use='paper')], short='7³ in 2 steps'),
    Q('4³ is 64, not 12', 'False. 64', [
    W('True', 'Multiplied 4 × 3', 'Did **4 × 3 = 12**. But the small 3 means 4 × 4 × 4.', '4³ is 4 × 4 × 4.', [
        S('Show 4 × 3', A(4, 3, sq=1), '“4 rows of 3 is 12. That is flat. A cube is not flat.”'),
        S('Build 4³', CU(4, 4, 4, lb=['4', '4', '4']), '“4 long, 4 wide, 4 high. **4 × 4 × 4**”'),
        S('Multiply in 2 steps', E('4 × 4 = 16', '16 × 4 = **64**'), '“4³ is **64**, not 12. The answer is **False**.”')],
        ('Is 2³ equal to 6?', 'No. It is 8', 'Yes'), use='cubes'),
    W('16', 'Stopped after 2 fours', 'Did **4 × 4 = 16** and stopped. That is 4², only 1 layer.', '16 is 1 layer. Make 4 layers.', [
        S('Build 1 layer', CU(4, 4, 1, top=1), '“4 × 4 = 16. This is 1 layer. Is it a cube?” (No)'),
        S('Stack 4 layers', CU(4, 4, 4), '“16, 32, 48, **64**. Now it is a cube.”'),
        S('Write all the 4s', E('4 × 4 × 4', '16 × 4 = **64**'), '“Three 4s, not two. **4³ = 64**, so False.”')],
        ('Find 3³.', '27', '9'), use='cubes')], short='Does 4³ make 12?')]

D['g4-square-numbers'] = [Q('81 = 9 × 9 = 9²', '9 × 9 = 9²', [
    W('81²', 'Squared the answer', 'Wrote the 81 again. But 81² is 81 × 81. The number we multiply is **9**.', 'The big number is the side: 9.', [
        S('Make a square of 81', A(9, 9, sq=1), '“81 small squares make 1 big square.”'),
        S('Count one side', A(9, 9, sq=1, lb=1), '“How long is each side? **9**. So 9 × 9.”'),
        S('Write it the short way', E('9 × 9 = **9²**'), '“9 times itself is 9 squared. **81 = 9²**”')],
        ('49 = 7 × 7 = ?', '7²', '49²'), use='squared paper'),
    W('No', 'Tried to cut 81 in 2', '81 is odd, so they said No. But square means a number times **itself**.', 'Look for a number times itself.', [
        S('Make small squares', MM((A(1, 1, sq=1), '1'), (A(2, 2, sq=1), '4'), (A(3, 3, sq=1), '9'), z=1), '“1, 4, 9 are square numbers. 1 and 9 are odd. That is fine.”'),
        S('Try sides for 81', TB(['8 × 8', '64'], ['9 × 9', '81'], ['10 × 10', '100'], z=28, hi=[(1, None)]), '“Which one makes 81? **9 × 9**.”'),
        S('Draw the square', A(9, 9, sq=1, lb=1), '“Yes, 81 is a square number. **9 × 9 = 9²**”')],
        ('Is 49 a square number?', 'Yes, 7 × 7', 'No'), use='squared paper')], short='Is 81 square?'),
    Q('6² is 36, so Nasser (12) is not right', 'No. 36', [
    W('Yes', 'Agreed with 12', 'Read the small 2 as times 2: **6 × 2 = 12**.', '6² is 6 rows of 6.', [
        S('Show 6 × 2', A(6, 2, sq=1), '“6 rows of 2 is 12. Is this a square?” (No)'),
        S('Make a real square', A(6, 6, sq=1, lb=1), '“6 squared: 6 rows of 6. All sides are 6.”'),
        S('Multiply', E('6² = 6 × 6', '= **36**'), '“6 × 6 = **36**. So **No**, Nasser is not right.”')],
        ('Is 5² equal to 10?', 'No. It is 25', 'Yes'), use='squared paper'),
    W('8', 'Added 6 and 2', 'Added the big and the small number: **6 + 2 = 8**.', 'The small 2 means two 6s multiplied.', [
        S('Read it aloud', E('6²', '6 **squared**'), '“The small 2 is not for adding. It says: a square.”'),
        S('Draw the square', A(6, 6, sq=1, lb=1), '“6 rows of 6. Count in 6s: 6, 12, 18, 24, 30, **36**.”'),
        S('Write it out', E('6 × 6 = **36**'), '“6² is **36**, not 8 and not 12. Nasser is not right.”')],
        ('Find 5².', '25', '7'), use='squared paper')], short='6²: is it 12?')]


# ================================================================ percentages
def quarter(): return SQ(*(['bbbbb.....'] * 5 + ['..........'] * 5))
D['g4-equivalent-fractions-decimals-and-percentages'] = [Q('1/4 = 0.25 = 25% and 9/10 = 0.9 = 90%', '0.25 = 25%; 0.9 = 90%', [
    W('0.4 and 4%', 'Copied the denominator', 'Copied the 4 of 1/4. But the 4 says **how many equal parts**. It is not the decimal.', 'Find 1/4 of 100 small squares: 25.', [
        S('Show 1/4', FR((1, 4, '1/4')), '“1 of 4 equal parts. Is it more or less than half?” (Less)'),
        S('Find 1/4 of 100', quarter(), '“100 squares in 4 equal parts. 1 part is **25** squares.”'),
        S('Write it 3 ways', TB(['1/4', '25/100', '0.25', '25%'], z=26), '“25 out of 100. **1/4 = 0.25 = 25%**”')],
        ('Write 1/5 as a decimal and a percent.', '0.2 = 20%', '0.5 and 5%'), use=GRID),
    W('0.14 and 14%', 'Wrote both digits', 'Put the 1 and the 4 together: 14. But 1/4 is 1 **out of** 4 parts.', '100 ÷ 4 = 25, so 1/4 is 25 out of 100.', [
        S('Say the fraction', FC((1, 4, '1/4')), '“1 out of 4 equal parts. Not fourteen.”'),
        S('Share 100 into 4 parts', BM([(25, '25', 'b'), (25, '25'), (25, '25'), (25, '25')], top='100'), '“100 ÷ 4 = 25. One part is **25**.”'),
        S('Shade and write', MM((quarter(), '0.25 = 25%')), '“25 out of 100. **1/4 = 0.25 = 25%**”')],
        ('Write 1/5 as a decimal and a percent.', '0.2 = 20%', '0.15 and 15%'), use=GRID),
    W('9%', 'Read 9 tenths as 9%', '9/10 = 0.9 is right, but then wrote 9%. Percent means out of **100**, not out of 10.', '9 tenths is 90 hundredths: 90%.', [
        S('Show 9/10', FR((9, 10, '9/10')), '“9 of 10 equal parts. Nearly all of it.”'),
        S('Compare 90 and 9 squares', DG((90, '90%'), (9, '9%')), '“1 tenth is 10 squares. 9 tenths is **90** squares.”'),
        S('Write it 3 ways', TB(['9/10', '90/100', '0.9', '90%'], z=26), '“90 out of 100. **9/10 = 0.9 = 90%**”')],
        ('Write 7/10 as a percent.', '70%', '7%'), use=GRID)])]

D['g4-percentages-as-decimals'] = [Q('30% = 0.3 and 7% = 0.07', '0.3; 0.07', [
    W('0.7', 'Wrote 7% as 7 tenths', '0.7 is 70 squares out of 100. 7% is only **7** squares.', '7% is 7 hundredths: 0.07.', [
        S('Shade 7%', DG((7, '7%')), '“Percent means out of 100. 7% is **7** small squares.”'),
        S('Compare', DG((70, '0.7'), (7, '0.07')), '“0.7 is 7 full columns. That is 70 squares, 70%.”'),
        S('Write it on the chart', PD(['0.', '0', '7'], hi=2), '“7 **hundredths**. No tenths, so I write a 0. **7% = 0.07**”')],
        ('Write 4% as a decimal.', '0.04', '0.4'), use=GRID),
    W('0.03', 'Wrote 30% as 3 hundredths', 'Dropped the 0 and wrote 3 hundredths. But 30% is **30** hundredths.', '30 squares is 3 full columns: 0.3.', [
        S('Shade 30%', DG((30, '30%')), '“30 out of 100 squares. That is 3 full columns.”'),
        S('Compare', DG((30, '0.3'), (3, '0.03')), '“3 columns is 3 **tenths**. 3 squares is 3 hundredths.”'),
        S('Write it on the chart', PD(['0.', '3', '0'], hi=1), '“30 hundredths is 3 tenths. **30% = 0.3**. (And 7% = 0.07.)”')],
        ('Write 80% as a decimal.', '0.8', '0.08'), use=GRID)], short='30% and 7%'),
    Q('0.6 = 60% and 0.05 = 5%', '= and =', [
    W('0.6 < 60%', 'Read 0.6 as 6%', 'Saw a 6 and thought 6%. But 0.6 is 6 **tenths**, 60 squares.', '0.6 is 6 columns: 60 squares.', [
        S('Shade 0.6', DG((60, '0.6'), t=1), '“0.6 is 6 tenths. 6 full columns.”'),
        S('Count the small squares', DG((60, '60 squares')), '“10, 20, 30, 40, 50, **60**. That is 60%.”'),
        S('Write the sign', E('0.6 ((=)) 60%'), '“60 squares and 60 squares. They are **equal**.”')],
        ('0.9 ? 90%. Write <, > or =.', '=', '<'), use=GRID),
    W('0.05 < 5%', 'Saw only the 5', 'Thought 5 is bigger than 0.05. But 5% is not 5. It is 5 **out of 100**.', '5% is 5 out of 100: 0.05.', [
        S('Shade 5%', DG((5, '5%')), '“5% is 5 out of 100 squares.”'),
        S('Shade 0.05', DG((5, '0.05'), (5, '5%')), '“0.05 is 5 hundredths. The **same** 5 squares.”'),
        S('Write the sign', E('0.05 ((=)) 5%'), '“2 names for the same amount. They are **equal**.”')],
        ('0.02 ? 2%. Write <, > or =.', '=', '<'), use=GRID)], short='Compare 0.6 and 60%, 0.05 and 5%')]

D['g4-percentages-as-fractions'] = [Q('67% = 67/100', '67/100', [
    W('67/10', 'Used the wrong denominator', 'Wrote 67 tenths. That is more than 6 wholes. Percent means out of **100**.', '% means out of 100.', [
        S('Shade 67%', DG((67, '67%')), '“67 small squares are shaded.”'),
        S('Count all the squares', DG((67, '67', 33)), '“Blue and yellow: how many squares in all? **100**.”'),
        S('Write the fraction', TB(['shaded', 'all', 'fraction'], ['67', '100', '67/100'], h=1, z=28), '“67 out of 100. **67% = 67/100**”')],
        ('Write 29% as a fraction.', '29/100', '29/10'), use=GRID),
    W('6/7', 'Used the 2 digits', 'Put one digit on top and one below. But 67 is **one** number: sixty-seven.', '67 goes on top. 100 goes below.', [
        S('Read the number', E('**67** %'), '“Sixty-seven percent. 67 is one number.”'),
        S('Shade 67 squares', DG((67, '67')), '“6 columns are 60. 7 more squares make **67**.”'),
        S('Write the fraction', TB(['shaded', 'all', 'fraction'], ['67', '100', '67/100'], h=1, z=28), '“67 shaded, 100 in all. **67% = 67/100**”')],
        ('Write 29% as a fraction.', '29/100', '2/9'), use=GRID)], short='67% as a fraction'),
    Q('3/10 = 30/100 = 30%', 'Yes', [
    W('No', 'Thought 3 tenths is 3%', 'Saw 3 and 30 and thought they are different. But 3 tenths is 30 **hundredths**.', '1 tenth is 10%. 3 tenths is 30%.', [
        S('Shade 3 tenths', DG((30, '3/10'), t=1), '“3 of 10 equal columns.”'),
        S('Cut each tenth in 10', DG((30, '30/100')), '“Now count the small squares: 10, 20, **30**.”'),
        S('Write what is equal', E('3/10 = 30/100', '= **30%**'), '“The same part is shaded. So **Yes**, they are equal.”')],
        ('Is 7 tenths equal to 70%?', 'Yes', 'No'), use=GRID)], short='3 tenths and 30%')]

D['g4-understand-percentages'] = [Q('24 of 100 squares shaded: 24%', '24%', [
    W('76%', 'Counted the empty squares', 'Found the part that is **not** shaded: **100 − 24 = 76**.', 'Percent shaded: count the shaded squares.', [
        S('Show the hundred square', DG((24, '24 shaded')), '“Blue is shaded. White is not shaded.”'),
        S('Point to the shaded part', BM([(24, '24', 'b'), (76, '76 empty')], top='100'), '“The question says **shaded**. That is the 24.”'),
        S('Write the percent', MM((DG((24, '')), '24 out of 100')), '“24 out of 100 is **24%**.”')],
        ('35 squares of 100 are shaded. What percent is shaded?', '35%', '65%'), use=GRID),
    W('0.24%', 'Mixed decimal and percent', '24 squares is 0.24 **or** 24%. Not both together. 0.24% is less than 1 square.', 'Write 24% or 0.24, not both.', [
        S('Shade 1 square', DG((1, '1%')), '“1 square is **1%**.”'),
        S('Shade 24 squares', DG((24, '24%')), '“24 squares is 24 times 1%. That is **24%**.”'),
        S('Match the names', TB(['fraction', 'decimal', 'percent'], ['24/100', '0.24', '24%'], h=1, z=28, hi=[(None, 2)]), '“3 names for the same part. With the % sign I write **24%**.”')],
        ('35 squares of 100 are shaded. What percent is shaded?', '35%', '0.35%'), use=GRID)], short='24 squares of 100'),
    Q('3 of 10 equal parts shaded: 30%', '30%', [
    W('3%', 'Counted parts, not percent', 'Counted 3 parts and wrote 3%. But each part is 1 out of 10. That is **10%**.', 'Each of the 10 parts is 10%.', [
        S('Find 1 part', FR((1, 10, '10%')), '“The whole bar is 100%. 10 equal parts. 1 part is **10%**.”'),
        S('Count the parts in tens', FR((3, 10, '30%')), '“10%, 20%, **30%**.”'),
        S('Check on a hundred square', DG((30, '30%'), (3, '3%')), '“3 columns is 30 squares. 3% is only 3 squares. The answer is **30%**.”')],
        ('A bar has 10 equal parts. 4 are shaded. What percent?', '40%', '4%'), use='a bar of 10 parts')], short='3 parts of 10')]


# ================================================================ capacity, volume, difference
D['g4-estimate-capacity'] = [Q('500 mL fills it to half, so it holds 1,000 mL', '1,000 mL', [
    W('500 mL', 'Gave what is inside', '500 mL is the water **inside**. Capacity is how much the glass holds when it is **full**.', 'Capacity: how much when full.', [
        S('Show the glass', JG((500, 1000, 'half')), '“500 mL is in it. Can it hold more?” (Yes)'),
        S('Fill it up', JG((500, 1000, '500 mL'), (1000, 1000, 'full')), '“Half is 500. The other half is 500 too.”'),
        S('Add the 2 halves', BM([(1, '500', 'b'), (1, '500')], top='1,000 mL'), '“500 + 500 = 1,000. The capacity is about **1,000 mL**.”')],
        ('300 mL fills a jar to half full. What is its capacity?', '600 mL', '300 mL'), use='water and a clear glass'),
    W('250 mL', 'Halved the 500', 'Saw the word half and did **500 ÷ 2 = 250**. But 500 mL is **already** half.', '500 is the half. Double it.', [
        S('Draw the glass', JG((500, 1000, '500')), '“Where is the 500 mL? It is the **half**.”'),
        S('Can the full glass be less?', BM([(1, '500', 'b'), (1, '?')], top='?'), '“500 mL is only one part. The full glass holds **more**.”'),
        S('Double it', BM([(1, '500', 'b'), (1, '500')], top='1,000 mL'), '“2 halves: 500 + 500 = 1,000. About **1,000 mL**.”')],
        ('300 mL fills a jar to half full. What is its capacity?', '600 mL', '150 mL'), use='water and a clear glass')], short='Glass: half full'),
    Q('150 mL is a quarter, so it holds 600 mL', '600 mL', [
    W('300 mL', 'Doubled, like for half', 'Did **150 + 150 = 300**. That is 2 quarters, only half full.', '4 quarters make a full bottle.', [
        S('Show a quarter', JG((150, 600, 'quarter')), '“The bottle has 4 equal parts. 1 part is full.”'),
        S('Pour in one more', BM([(1, '150', 'b'), (1, '150', 'b'), (1, ''), (1, '')]), '“2 parts: 300 mL. Is the bottle full?” (No, half)'),
        S('Fill all 4 parts', BM([(1, '150', 'b')] * 4, top='600 mL'), '“4 × 150 = 600. The capacity is about **600 mL**.”')],
        ('200 mL fills a bottle to a quarter. Capacity?', '800 mL', '400 mL'), use='water and a bottle'),
    W('450 mL', 'Counted only the empty part', 'Found the 3 empty quarters, **3 × 150 = 450**, and forgot the water inside.', 'Count the part that is already full too.', [
        S('Show the empty parts', BM([(1, '150', 'b'), (1, '?'), (1, '?'), (1, '?')]), '“3 parts are empty. 3 × 150 = 450.”'),
        S('Put the first part back', BM([(1, '150', 'b'), (3, '450')], top='?'), '“The 150 mL inside counts too.”'),
        S('Add all 4 parts', BM([(1, '150', 'b')] * 4, top='600 mL'), '“450 + 150 = 600. The capacity is about **600 mL**.”')],
        ('200 mL fills a bottle to a quarter. Capacity?', '800 mL', '600 mL'), use='water and a bottle')], short='Bottle: a quarter full')]


def can():
    """The can from above: cubes that fit (blue) and the space round them (yellow)."""
    u, c = 28, 90; s = f"<circle cx='{c}' cy='{c}' r='{3 * u}' fill='{YEL}' stroke='{INK}' stroke-width='4'/>"
    for i in range(-2, 2):
        for j in range(-2, 2): s += f"<rect x='{c + i * u}' y='{c + j * u}' width='{u}' height='{u}' fill='{FILL}' stroke='{INK}' stroke-width='2'/>"
    return SV(180, 180, s)
D['g4-estimate-volume'] = [Q('4 layers of 6 cubes: about 24 cm³', '24', [
    W('10', 'Added 6 and 4', 'Added the numbers: **6 + 4 = 10**. But **each** layer has 6 cubes.', '4 layers of 6: 6 + 6 + 6 + 6.', [
        S('Build 1 layer', CU(3, 2, 1, top=1), '“1 layer has **6** cubes.”'),
        S('Stack 4 layers', CU(3, 2, 4), '“Count one layer at a time: 6, 12, 18, **24**.”'),
        S('Multiply', TB(['layers', 'cubes in each', 'volume'], ['4', '6', '24 cm³'], h=1, z=28), '“4 × 6 = 24. The volume is about **24 cm³**.”')],
        ('1 layer has 5 cubes. There are about 3 layers. Estimate the volume.', '15 cm³', '8 cm³'), use=CUBES),
    W('6', 'Counted 1 layer only', 'Gave the volume of the first layer. There are about **4** layers.', 'Count every layer.', [
        S('Show the bottom layer', MM((CU(3, 2, 1), '1 layer'), (CU(3, 2, 4), '4 layers')), '“6 is only the bottom. The shape goes up **4** layers.”'),
        S('Count in 6s', NL(0, 24, 6, j=[(0, 6, '1'), (6, 12, '2'), (12, 18, '3'), (18, 24, '4')]), '“1 jump for each layer: 6, 12, 18, **24**.”'),
        S('Write the volume', TB(['layers', 'cubes in each', 'volume'], ['4', '6', '24 cm³'], h=1, z=28), '“4 × 6 = 24. About **24 cm³**.”')],
        ('1 layer has 5 cubes. There are about 3 layers. Estimate the volume.', '15 cm³', '5 cm³'), use=CUBES)], short='4 layers of 6'),
    Q('The can holds more than the 25 cubes', 'greater', [
    W('less', 'Forgot the gaps', 'Thought the cubes fill the can or stick out. But cubes leave **gaps** at the round side.', 'The gaps are part of the can too.', [
        S('Look into the can', can(), '“Blue is cubes. What is yellow? **Gaps**.”'),
        S('Fill the gaps', MM((SH('cube'), 'cubes: 25 cm³'), (SH({'t': 'cylinder', 'c': 'y'}), 'can: more')), '“Rice can go in the gaps. So the can holds the cubes **and** more.”'),
        S('Compare', LB(('cubes', 25, 'b', '25 cm³'), ('can', 30, 'y', 'more than 25')), '“The cubes are 25 cm³. The real volume is **greater**.”')],
        ('A round jar is filled with 40 cubes. Is its volume 40 cm³, more or less?', 'more', 'less'), show=0, use='a can, cubes and rice')], short='Can: greater or less?')]

D['g4-find-the-difference'] = [Q('From −4 to 5 is 4 + 5 = 9', '4 + 5 = 9', [
    W('1', 'Took 4 from 5', 'Left out the minus and did **5 − 4 = 1**. But −4 is on the **other side** of 0.', 'Jump to 0. Then jump to 5. Add.', [
        S('Find both numbers', NEG(-5, 5, (-4, '−4', 'r'), (5, '5', 'b')), '“Are they close together?” (No) “0 is between them.”'),
        S('Jump to 0, then to 5', NL(-5, 5, 1, j=[(-4, 0, '4'), (0, 5, '5')]), '“From −4 to 0 is **4**. From 0 to 5 is **5**.”'),
        S('Add the 2 jumps', BM([(4, '4', 'b'), (5, '5', 'y')], top='9'), '“**4 + 5 = 9**. The difference is 9.”')],
        ('Find the difference between 3 and −5.', '8', '2'), use=NLT),
    W('10', 'Counted the numbers', 'Counted −4, −3, −2 ... 5 and got **10** numbers. The difference is the number of **jumps**.', 'Count the jumps, not the numbers.', [
        S('Put a finger on −4', NEG(-5, 5, (-4, 'start', 'r')), '“This is the start. I have not jumped yet.”'),
        S('Count each jump', NL(-5, 5, 1, j=[(i, i + 1, str(i + 5)) for i in range(-4, 5)]), '“1, 2, 3, 4 to get to 0. Then 5, 6, 7, 8, **9**.”'),
        S('Check with 2 big jumps', NL(-5, 5, 1, j=[(-4, 0, '4'), (0, 5, '5')]), '“**4 + 5 = 9**. The difference is 9.”')],
        ('Find the difference between 3 and −5.', '8', '9'), use=NLT),
    W('−9', 'Put a minus on it', 'The jumps are right, but the difference says **how far apart**. A distance has no minus.', 'How far apart? Write it with no minus.', [
        S('Walk from −4 to 5', NL(-5, 5, 1, j=[(-4, 5, '9 steps')]), '“How many steps? **9**.”'),
        S('Walk back', NL(-5, 5, 1, j=[(5, -4, '9 steps')]), '“From 5 to −4. Still 9 steps. The same distance.”'),
        S('Write the difference', BM([(4, '4', 'b'), (5, '5', 'y')], top='9'), '“**4 + 5 = 9**. They are 9 apart.”')],
        ('Find the difference between 3 and −5.', '8', '−8'), use=NLT)])]

D['g4-multiply-a-4-digit-number-by-a-2-digit-number'] = [Q('1,234 × 21 = 25,914', '25,914', [
    W('3,702', 'Forgot the 0', 'Multiplied by 2, not by 20: **1,234 × 2 = 2,468**. Then **1,234 + 2,468 = 3,702**.', 'The 2 in 21 is 20. Write the 0 first.', [
        S('Break apart 21', PW(21, 20, 1, hi=0), '“The 2 in 21 is in the tens. It is **20**, not 2.”'),
        S('Multiply by 1 and by 20', TB(['1,234 × 1', '1,234'], ['1,234 × 20', '24,680'], z=26, hi=[(1, None)]), '“For × 20, I write a **0** first. Then 1,234 × 2.”'),
        S('Add the 2 rows', C(' 1234', '24680', '+', ans='25914'), '“1,234 + 24,680 = 25,914. The answer is **25,914**.”')],
        ('1,213 × 31 =', '37,603', '4,852'), use='squared paper'),
    W('24,680', 'Multiplied only by 20', 'Did **1,234 × 20 = 24,680** and stopped. 1 more group of 1,234 is missing.', '21 groups is 20 groups and 1 more group.', [
        S('Break apart 21', PW(21, 20, 1, hi=1), '“21 groups: 20 groups and **1** more group.”'),
        S('Multiply every part', GM(['1,000', 200, 30, 4], [20, 1], [['20,000', '4,000', '600', '80'], ['1,000', '200', '30', '4']]), '“Top row: 24,680. Bottom row: **1,234**. I need both.”'),
        S('Add the 2 rows', C(' 1234', '24680', '+', ans='25914'), '“1,234 + 24,680 = 25,914. The answer is **25,914**.”')],
        ('1,213 × 31 =', '37,603', '36,390'), use='squared paper'),
    W('25,814', 'Lost the new hundred', 'Both rows are right. In the tens, **3 + 8 = 11**, but they forgot the new hundred.', '11 tens is 1 hundred and 1 ten.', [
        S('Add the tens', C(' 1234', '24680', '+', hi=3, ans='   14'), '“3 tens + 8 tens = **11 tens**. I write 1.”'),
        S('Write the new hundred', C(' 1234', '24680', '+', top={2: '1'}, hi=2, ans='   14'), '“10 tens make **1 hundred**. I write it over the hundreds.”'),
        S('Add it too', C(' 1234', '24680', '+', top={2: '1'}, ans='25914'), '“2 + 6 + 1 = 9 hundreds. The answer is **25,914**.”')],
        ('1,213 + 36,390 =', '37,603', '37,503'), use='squared paper')])]


# ================================================================ decimals in order, rounding, thousandths
D['g4-order-and-compare-decimals-same-number-of-decimal-places'] = [Q('0.756 > 0.719 and 0.4 = 0.40', '> and =', [
    W('<', 'Thought more digits is more', 'For 0.4 and 0.40: read 4 and 40. But the 0 at the end adds nothing.', '0.4 and 0.40 are the same.', [
        S('Shade 0.4', DG((40, '0.4'), t=1), '“4 tenths. 4 full columns.”'),
        S('Shade 0.40', DG((40, '0.4'), (40, '0.40')), '“40 hundredths. The **same** 4 columns.”'),
        S('Write the sign', PD(['0.', '4', ''], ['0.', '4', '0'], hi=1), '“4 tenths and 4 tenths. **0.4 = 0.40**”')],
        ('0.7 ? 0.70. Write <, > or =.', '=', '<'), use=GRID),
    W('>', 'Thought tenths are always more', 'For 0.4 and 0.40: tenths are bigger **pieces**, but 0.40 has 10 times as many.', '1 tenth is 10 hundredths.', [
        S('Compare the pieces', DG((10, '0.1'), (1, '0.01')), '“1 tenth is bigger than 1 hundredth. True.”'),
        S('Now count the pieces', DG((40, '4 tenths'), (40, '40 of 100')), '“4 big pieces. 40 small pieces. The **same** part is blue.”'),
        S('Write the sign', E('0.4 ((=)) 0.40'), '“The same amount. **0.4 = 0.40**”')],
        ('0.7 ? 0.70. Write <, > or =.', '=', '>'), use=GRID)], short='Compare 0.4 and 0.40'),
    Q('0.172, 0.209, 0.379, 0.693', '0.172, 0.209, 0.379, 0.693', [
    W('0.693 first', 'Went from big to small', 'Wrote 0.693, 0.379, 0.209, 0.172. Ascending means **smallest first**.', 'Ascending goes up, like stairs.', [
        S('Draw the stairs', LB(('1st', .172, 'b'), ('2nd', .209, 'b'), ('3rd', .379, 'b'), ('4th', .693, 'b'), up=1), '“Ascending: we go **up**. The smallest is first.”'),
        S('Compare the tenths', TB(['0.379', '3'], ['0.209', '2'], ['0.693', '6'], ['0.172', '1'], hi=[(None, 1)]), '“Tenths: 3, 2, 6, 1. Which is the smallest? **1**.”'),
        S('Write the order', TB(['0.172', '0.209'], ['0.379', '0.693'], z=30), '“1, 2, 3, 6 tenths: **0.172, 0.209, 0.379, 0.693**.”')],
        ('Ascending: 0.345, 0.308, 0.512, 0.276. Which is first?', '0.276', '0.512'), show=0, use='number cards'),
    W('0.209 first', 'Looked at the 0', 'Saw the 0 in 0.209 and thought it is the smallest. But compare the **tenths** first.', 'Start at the tenths.', [
        S('Write them on a chart', PD(['0.', '2', '0', '9'], ['0.', '1', '7', '2'], n=4), '“Where do I start? At the **left**.”'),
        S('Compare the tenths', PD(['0.', '2', '0', '9'], ['0.', '1', '7', '2'], n=4, hi=1), '“1 tenth is less than 2 tenths. So 0.172 is smaller.”'),
        S('Write the order', TB(['0.172', '0.209'], ['0.379', '0.693'], z=30), '“0.172 comes first: **0.172, 0.209, 0.379, 0.693**.”')],
        ('Ascending: 0.345, 0.308, 0.512, 0.276. Which is first?', '0.276', '0.308'), use='a place value chart')], short='Order: ascending')]

D['g4-round-to-1-decimal-place'] = [Q('6.51 rounds to 6.5', '6.5', [
    W('7', 'Rounded to a whole number', '7 is the nearest **whole number**. The question asks for the nearest **tenth**.', 'Nearest tenth: 1 digit after the point.', [
        S('Name the tenths', RN(6, 7, 6.51, '6.51'), '“6 and 7 are whole numbers. I need the **tenths** next to 6.51.”'),
        S('Zoom in', RN(6.5, 6.6, 6.51, '6.51'), '“6.51 is between 6.5 and 6.6. Which is nearer?”'),
        S('Write 1 decimal place', L(6.5, (6.51, 6.5, '0.01'), (6.51, 6.6, '0.09')), '“Only 0.01 back to 6.5. **6.51 rounds to 6.5**.”')],
        ('Round 4.72 to the nearest tenth.', '4.7', '5'), use=NLT),
    W('6.6', 'Always rounded up', 'Went up to the next tenth. But 6.51 is much nearer to **6.5**.', '1 hundredth is less than 5. Stay at 6.5.', [
        S('Find it on the line', RN(6.5, 6.6, 6.51, '6.51'), '“Halfway is 6.55. Is 6.51 past halfway?” (No)'),
        S('Look at the hundredths', PD(['6.', '5', '1'], hi=2), '“The hundredths digit is **1**. 0, 1, 2, 3, 4 stay down.”'),
        S('Write the tenth', L(6.5, (6.51, 6.5, '0.01'), (6.51, 6.6, '0.09')), '“The tenths stay 5. **6.51 rounds to 6.5**.”')],
        ('Round 4.72 to the nearest tenth.', '4.7', '4.8'), show=0, use=NLT)], short='Round 6.51'),
    Q('8.45 rounds to 8.5', '8.5', [
    W('8.4', 'Rounded halfway down', 'Cut off the 5, or thought halfway goes down. The rule is: halfway goes **up**.', 'Halfway goes up: 5 rounds up.', [
        S('Find it on the line', RN(8.4, 8.5, 8.45, '8.45'), '“8.45 is exactly **halfway** between 8.4 and 8.5.”'),
        S('Look at the hundredths', PD(['8.', '4', '5'], hi=2), '“The digit is **5**. 5, 6, 7, 8, 9 go up.”'),
        S('Go up 1 tenth', PD(['8.', '4', '5'], ['8.', '5', ''], hi=1), '“4 tenths go up to 5 tenths. **8.45 rounds to 8.5**.”')],
        ('Round 3.65 to 1 decimal place.', '3.7', '3.6'), show=0, use=NLT)], short='Round 8.45')]

D['g4-round-to-the-nearest-whole-number'] = [Q('6.4 rounds to 6, and 6.85 rounds to 7', '6; 7', [
    W('6 for 6.85', 'Cut off the decimal', 'Dropped the .85 and kept 6. But 6.85 is nearer to **7**.', '6.85 is past 6.5, so go up.', [
        S('Find it on the line', RN(6, 7, 6.85, '6.85'), '“Is 6.85 past halfway, 6.5?” (Yes)'),
        S('Measure both gaps', L(7, (6.85, 6, '0.85'), (6.85, 7, '0.15')), '“0.85 back to 6. Only **0.15** up to 7.”'),
        S('Write the nearer number', PD(['6.', '8', '5'], ['7', '', ''], hi=1), '“8 tenths is 5 or more, so go up. **6.85 rounds to 7**.”')],
        ('Round 8.76 to the nearest whole number.', '9', '8'), use=NLT),
    W('7 for 6.4', 'Always rounded up', 'Went up because there is a decimal. But 6.4 is nearer to **6**.', '6.4 is before 6.5, so stay at 6.', [
        S('Find it on the line', RN(6, 7, 6.4, '6.4'), '“Is 6.4 past halfway, 6.5?” (No)'),
        S('Measure both gaps', L(6, (6.4, 6, '0.4'), (6.4, 7, '0.6')), '“**0.4** back to 6. 0.6 up to 7.”'),
        S('Write the nearer number', PD(['6.', '4'], ['6', ''], n=2, hi=1), '“4 tenths is less than 5, so stay. **6.4 rounds to 6**.”')],
        ('Round 8.3 to the nearest whole number.', '8', '9'), use=NLT)], short='Round 6.4 and 6.85'),
    Q('5.38 rounds to 5. It is less than 5.5', '5; 5.5', [
    W('6', 'Looked at the last digit', 'Saw the 8 at the end and went up. But look at the **tenths**: 3.', 'Look at the tenths, not the last digit.', [
        S('Find it on the line', RN(5, 6, 5.38, '5.38'), '“5.38 is before halfway. It is less than **5.5**.”'),
        S('Look at the tenths', PD(['5.', '3', '8'], hi=1), '“The digit next to the ones is **3**. It is less than 5.”'),
        S('Write the whole number', L(5, (5.38, 5, '0.38'), (5.38, 6, '0.62')), '“5 is nearer. **5.38 rounds to 5**.”')],
        ('Round 4.29 to the nearest whole number.', '4', '5'), use=NLT),
    W('5.4', 'Rounded to a tenth', '5.4 is the nearest **tenth**. A whole number has no digits after the point.', 'Whole number: nothing after the point.', [
        S('Name the whole numbers', RN(5, 6, 5.38, '5.38'), '“Which whole numbers are next to 5.38? **5 and 6**.”'),
        S('Which is nearer?', L(5, (5.38, 5, '0.38'), (5.38, 6, '0.62')), '“0.38 to 5. 0.62 to 6. **5** is nearer.”'),
        S('Write it', PD(['5.', '3', '8'], ['5', '', ''], hi=0), '“**5.38 rounds to 5**. It is less than 5.5.”')],
        ('Round 4.29 to the nearest whole number.', '4', '4.3'), show=0, use=NLT)], short='Round 5.38')]

D['g4-thousandths-as-decimals'] = [Q('6/10 + 2/100 + 5/1000 = 0.625', '0.625', [
    W('6.25', 'Put the 6 in the ones', 'Wrote 6 before the point. That is 6 **ones**. But 6/10 is 6 **tenths**, less than 1.', '6 tenths go after the point.', [
        S('Show 6/10', FR((6, 10, '6/10')), '“Is it more or less than 1 whole?” (Less) “So 0 ones.”'),
        S('Put counters on the chart', DC(0, 6, 2, 5), '“0 ones. 6 tenths, 2 hundredths, 5 thousandths.”'),
        S('Write the number', PD(['0.', '6', '2', '5'], n=4, hi=1), '“0 ones, then the point, then 6 tenths. **0.625**”')],
        ('3/10 + 7/100 + 1/1000 as a decimal?', '0.371', '3.71'), use=DCT)], short='6/10 + 2/100 + 5/1000'),
    Q('2 ones, 4 tenths, 2 thousandths = 2.402', '2.402', [
    W('2.42', 'Left out the 0', 'Wrote the digits next to each other. That makes the last 2 **hundredths**, not thousandths.', 'No hundredths: write a 0.', [
        S('Put counters on the chart', DC(2, 4, 0, 2), '“Which column is empty? **Hundredths**.”'),
        S('Write 0 in the empty place', PD(['2.', '4', '0', '2'], n=4, hi=2), '“The 0 keeps the last 2 in the thousandths.”'),
        S('Read it back', PW('2.402', '2', '0.4', '0.002'), '“2 ones, 4 tenths, 2 thousandths. **2.402**”')],
        ('Write the number: 3 ones, 5 tenths and 4 thousandths.', '3.504', '3.54'), use=DCT),
    W('2.042', 'Put the 0 in the wrong place', 'Knew it needs a 0, but put it in the tenths. Then the 4 is 4 **hundredths**.', 'Tenths come first after the point: 4.', [
        S('Name the places', TB(['Ones', 'Tenths', 'Hundredths', 'Thousandths'], ['2.', '?', '?', '?'], h=1, z=30), '“Point to each column and say its name.”'),
        S('Put counters on the chart', DC(2, 4, 0, 2, hi=2), '“4 in the tenths. 2 in the thousandths. The **hundredths** are empty.”'),
        S('Write a digit for each column', PD(['2.', '4', '0', '2'], n=4, hi=2), '“The 0 goes in the hundredths. **2.402**”')],
        ('Write the number: 3 ones, 5 tenths and 4 thousandths.', '3.504', '3.054'), use=DCT)], short='2 ones, 4 tenths, 2 thousandths')]

FRS = lambda a, b, c: TB(['tenths', 'hundredths', 'thousandths'], [f'{a}/10', f'{b}/100', f'{c}/1000'], h=1, z=30)
D['g4-thousandths-as-fractions'] = [Q('243/1000 = 2/10 + 4/100 + 3/1000', '2/10 + 4/100 + 3/1000', [
    W('3, 4, 2', 'Put the digits in backward', 'Started from the ones end of 243, so 3 went over 10. But **0.243** starts with 2 tenths.', 'The first digit is the tenths: 2/10.', [
        S('Show 0.243', DC(0, 2, 4, 3), '“243 thousandths is 0.243. What is in the tenths?” (2)'),
        S('Match digit and place', PD(['0.', '2', '4', '3'], n=4, hi=1), '“2 **tenths**, 4 hundredths, 3 thousandths. Left to right.”'),
        S('Write the fractions', FRS(2, 4, 3), '“**243/1000 = 2/10 + 4/100 + 3/1000**”')],
        ('516/1000 = ?/10 + ?/100 + ?/1000', '5, 1, 6', '6, 1, 5'), use=DCT),
    W('200, 40, 3', 'Used 200 + 40 + 3', 'Broke 243 into **200 + 40 + 3** and put 200 over 10. But 200/1000 is only **2/10**.', '200 thousandths is 2 tenths.', [
        S('Exchange', TB(['10 thousandths', '1 hundredth'], ['100 thousandths', '1 tenth'], z=26), '“100 thousandths make 1 **tenth**. So 200 make 2 tenths.”'),
        S('Make each part simple', TB(['200/1000', '2/10'], ['40/1000', '4/100'], ['3/1000', '3/1000'], z=26, hi=[(None, 1)]), '“200 thousandths is 2 **tenths**. 40 thousandths is 4 **hundredths**.”'),
        S('Write the fractions', FRS(2, 4, 3), '“Only 1 digit in each box: **2, 4, 3**.”')],
        ('516/1000 = ?/10 + ?/100 + ?/1000', '5, 1, 6', '500, 10, 6'), use=DCT),
    W('243/10', 'Put all of 243 over 10', 'Thought it is 243 **tenths**. That is more than 24 wholes. 243/1000 is less than 1.', 'Only the 2 is tenths.', [
        S('More or less than 1?', BM([(243, '243', 'b'), (757, '')], top='1 whole = 1000 parts'), '“243 of 1,000 parts. Less than 1 whole.”'),
        S('Show it with counters', DC(0, 2, 4, 3, hi=1), '“How many tenths? Only **2**.”'),
        S('Write the fractions', FRS(2, 4, 3), '“**243/1000 = 2/10 + 4/100 + 3/1000**”')],
        ('516/1000 = ?/10 + ?/100 + ?/1000. How many tenths?', '5', '516'), use=DCT)])]

D['g4-thousandths-on-a-place-value-chart'] = [Q('6 tenths and 3 thousandths = 0.603', '0.603', [
    W('0.63', 'Left out the 0', 'Wrote 6 and 3 next to each other. That is 3 **hundredths**, not 3 thousandths.', 'An empty column gets a 0.', [
        S('Put counters on the chart', DC(0, 6, 0, 3, hi=2), '“Which column is empty? **Hundredths**.”'),
        S('Write a digit in each column', PD(['0.', '6', '0', '3'], n=4, hi=2), '“Empty column: write **0**.”'),
        S('Compare', TB(['0.63', '3 hundredths'], ['0.603', '3 thousandths'], z=26, hi=[(1, None)]), '“We need 3 thousandths. The number is **0.603**.”')],
        ('Write the number: 8 tenths and 5 thousandths.', '0.805', '0.85'), use=DCT)], short='6 tenths, 3 thousandths'),
    Q('0.348 = 0.3 + 0.04 + 0.008 = 0.3 + 0.03 + 0.018', '0.04 + 0.008; 0.018', [
    W('0.4 and 0.8', 'Forgot the zeros', 'Wrote 4 tenths and 8 tenths. But the 4 is 4 **hundredths** and the 8 is 8 **thousandths**.', 'Keep each digit in its own column.', [
        S('Show 0.348', DC(0, 3, 4, 8), '“3 tenths, 4 hundredths, 8 thousandths.”'),
        S('Write each part on its own', PD(['0.', '3', '', ''], ['0.', '0', '4', ''], ['0.', '0', '0', '8'], n=4), '“The 4 stays in the hundredths: **0.04**. The 8: **0.008**.”'),
        S('Put the parts together', PW('0.348', '0.3', '0.04', '0.008'), '“0.348 = 0.3 + **0.04** + **0.008**”')],
        ('0.265 = 0.2 + ? + ?', '0.06 and 0.005', '0.6 and 0.5'), use=DCT),
    W('0.008 two times', 'Lost 1 hundredth', 'In the second way only 0.03 is used. **1 hundredth** is left, and it goes with the 0.008.', '0.01 and 0.008 make 0.018.', [
        S('Show 0.04 + 0.008', DC(0, 3, 4, 8, hi=2), '“4 hundredths. The second way takes only **3** of them.”'),
        S('Exchange 1 hundredth', BM([(40, '0.04', 'b'), (8, '0.008', 'y')], [(30, '0.03', 'b'), (18, '0.018', 'y')]), '“1 hundredth is 10 thousandths. Now I have **18** thousandths.”'),
        S('Write the second way', PW('0.348', '0.3', '0.03', '0.018'), '“18 thousandths is 0.018. 0.348 = 0.3 + 0.03 + **0.018**”')],
        ('0.265 = 0.2 + 0.05 + ?', '0.015', '0.005'), use=DCT)], short='Break apart 0.348 in 2 ways')]

D['g4-roman-numerals-to-1000'] = [Q('683 = DCLXXXIII', 'DCLXXXIII', [
    W('CCCCCC for 600', 'Used too many Cs', 'Wrote 600 with six Cs. We never write the same letter more than **3** times.', 'D is 500. 600 is DC.', [
        S('Learn the letters', TB(['D', 'C', 'L', 'X', 'I'], ['500', '100', '50', '10', '1'], h=0, hi=[(None, 0)]), '“Is there one letter for 500? Yes: **D**.”'),
        S('Make 600', BM([(5, 'D = 500', 'b'), (1, 'C', 'y')], top='600'), '“500 and 100 more. 600 is **DC**.”'),
        S('Write each part', TB(['600', '80', '3'], ['DC', 'LXXX', 'III'], z=28), '“600, 80, 3. **683 = DCLXXXIII**”')],
        ('Write 730 in Roman numerals.', 'DCCXXX', 'CCCCCCCXXX'), use='letter cards'),
    W('DCXXCIII', 'Wrote 80 as XXC', 'Took 20 from 100 to make 80. But only **one** small letter can go in front.', '80 is 50 and 30: LXXX.', [
        S('Break apart 80', PW(80, 50, 30), '“80 is 50 and 30.”'),
        S('Write it with letters', BM([(5, 'L = 50', 'b'), (1, 'X', 'y'), (1, 'X', 'y'), (1, 'X', 'y')], top='80'), '“L, then three Xs. 80 is **LXXX**.”'),
        S('Write each part', TB(['600', '80', '3'], ['DC', 'LXXX', 'III'], z=28), '“600, 80, 3. **683 = DCLXXXIII**”')],
        ('Write 82 in Roman numerals.', 'LXXXII', 'XXCII'), use='letter cards')], short='683 in Roman numerals'),
    Q('DCX = 610 and CDX = 410', '610; 410', [
    W('610 for CDX', 'Added all the letters', 'Added **100 + 500 + 10 = 610**. But the C is in front of the bigger D, so we subtract it.', 'Small in front of big: subtract.', [
        S('Write the values', TB(['C', 'D', 'X'], ['100', '500', '10'], z=28), '“Look at the first two. 100 is **smaller** than 500.”'),
        S('Small first: subtract', L(400, (500, 400, '− 100')), '“C before D is 500 − 100 = 400. **CD = 400**”'),
        S('Compare the 2 numbers', TB(['DCX', '500 + 100 + 10', '610'], ['CDX', '400 + 10', '410'], z=22, hi=[(1, None)]), '“DCX is 610, but **CDX is 410**.”')],
        ('What number is CDL?', '450', '650'), use='letter cards')], short='DCX and CDX')]


# ================================================================ perimeter, line graphs
PENT = [(50, 0), (100, 38), (81, 98), (19, 98), (0, 38)]
D['g4-perimeter-of-polygons'] = [Q('5 sides of 5 cm: 5 × 5 = 25 cm', '25', [
    W('10', 'Added 5 and 5', 'Added the number of sides and the length: **5 + 5 = 10**. That is only 2 sides.', '5 sides of 5 cm: multiply.', [
        S('Walk along 2 sides', MS(PENT, ['5 cm', '5 cm'], c='l'), '“5 and 5 is 10. Am I back at the start?” (No)'),
        S('Walk along every side', MS(PENT, ['5 cm'] * 5, c='l'), '“Regular: all 5 sides are the same. 5, 10, 15, 20, **25**.”'),
        S('Multiply', TB(['sides', 'length', 'perimeter'], ['5', '5 cm', '25 cm'], h=1, z=28), '“5 × 5 = 25. The perimeter is **25 cm**.”')],
        ('A regular hexagon has sides of 4 cm. Find the perimeter.', '24 cm', '10 cm'), use='string or straws'),
    W('20', 'Counted 4 sides', 'Did **4 × 5 = 20**, as for a square. A pentagon has **5** sides.', 'Pentagon: 5 sides. Count them.', [
        S('Compare the shapes', SH({'t': 'square', 'l': '4 sides'}, {'t': 'pentagon', 'c': 'y', 'l': '5 sides'}), '“A square has 4 sides. A **pentagon** has 5.”'),
        S('Number the sides', SH({'t': 'pentagon', 'sides': 1}, z=170), '“Touch each side: 1, 2, 3, 4, **5**.”'),
        S('Jump 5 for each side', NL(0, 25, 5, j=[(i * 5, i * 5 + 5, str(i + 1)) for i in range(5)]), '“5 jumps of 5 cm. The perimeter is **25 cm**.”')],
        ('A regular hexagon has sides of 4 cm. Find the perimeter.', '24 cm', '16 cm'), use='string or straws'),
    W('30', 'Counted one side twice', 'Went round and counted the first side again: **6 × 5 = 30**.', 'Mark the start. Stop when you are back.', [
        S('Mark the start', MS(PENT, ['5 ✓'], c='l'), '“I put a mark on the first side. I count it one time.”'),
        S('Mark each side', MS(PENT, ['5 ✓', '10 ✓', '15 ✓', '20 ✓', '25 ✓'], c='l'), '“5, 10, 15, 20, 25. All sides have a mark. **Stop**.”'),
        S('Check with multiplying', TB(['sides', 'length', 'perimeter'], ['5', '5 cm', '25 cm'], h=1, z=28), '“5 × 5 = 25. The perimeter is **25 cm**.”')],
        ('A regular hexagon has sides of 4 cm. Find the perimeter.', '24 cm', '28 cm'), use='string or straws')])]

LS = [(0, 0), (40, 0), (40, 62.5), (70, 62.5), (70, 100), (0, 100)]
def ell(*w, **o): return MS(LS, list(w), **o)
D['g4-perimeter-of-rectilinear-shapes'] = [Q('4 + 5 + 3 + 3 + 7 + 8 = 30 cm', '30 cm', [
    W('27', 'Missed a side', 'Added only 5 sides. One side of 3 cm is missing: **4 + 5 + 3 + 7 + 8 = 27**.', '6 sides, so add 6 numbers.', [
        S('Number the sides', ell('1', '2', '3', '4', '5', '6'), '“Count the sides: 1, 2, 3, 4, 5, **6**.”'),
        S('Mark each length', ell('4 ✓', '5 ✓', '3 ✓', '3 ✓', '7 ✓', '8 ✓'), '“Go round. Two sides are 3 cm. I mark **both**.”'),
        S('Add 6 numbers', E('4 + 5 + 3', '+ 3 + 7 + 8', '= **30**'), '“6 sides, 6 numbers. The perimeter is **30 cm**.”')],
        ('L-shape, sides in order: 6, 2, 4, 3, 2, 5 cm. Perimeter?', '22 cm', '19 cm (no 3)'), use='a colored pencil'),
    W('41', 'Found the area', 'Counted the squares inside: **8 × 4 = 32** and **3 × 3 = 9**, 41 in all. Perimeter is the way **round**.', 'Perimeter is round the outside.', [
        S('Trace the edge', ell(c='w'), '“Move your finger **round** the shape. This is the perimeter.”'),
        S('Write the lengths', ell('4 cm', '5 cm', '3 cm', '3 cm', '7 cm', '8 cm'), '“How long is each side? We add. We do not multiply.”'),
        S('Add as you go round', TB(['4', '+ 5', '+ 3', '+ 3', '+ 7', '+ 8'], ['4', '9', '12', '15', '22', '30'], hi=[(1, None)]), '“4, 9, 12, 15, 22, **30**. The perimeter is **30 cm**.”')],
        ('L-shape, sides in order: 6, 2, 4, 3, 2, 5 cm. Perimeter?', '22 cm', '18'), use='a colored pencil'),
    W('15', 'Added only the long sides', 'Added the 2 longest sides: **8 + 7 = 15**. That is only half of the way round.', 'Go all the way round.', [
        S('Trace 8 and 7', ell('', '', '', '', '7 cm', '8 cm'), '“I walked 2 sides. Am I back at the start?” (No)'),
        S('Find the other sides', ell('4 cm', '5 cm', '3 cm', '3 cm', '7 cm', '8 cm'), '“4 more sides: 4, 5, 3, 3. That is **15** more.”'),
        S('Add both parts', BM([(15, '8 + 7 = 15', 'b'), (15, '4 + 5 + 3 + 3', 'y')], top='30 cm'), '“15 + 15 = 30. The perimeter is **30 cm**.”')],
        ('L-shape, sides in order: 6, 2, 4, 3, 2, 5 cm. Perimeter?', '22 cm', '11 cm'), use='a colored pencil')])]

HR = lambda **o: BG(('0', 60), ('1', 70), ('2', 75), ('3', 85), ('4', 100), g='line', step=20, max=100, **o)
D['g4-read-and-interpret-line-graphs'] = [Q('The heart rate falls: 100 − 95 = 5', '5', [
    W('195', 'Added the 2 numbers', 'Did **100 + 95 = 195**. “How much it falls” asks for the **difference**.', 'Falls means goes down. Subtract.', [
        S('Show the 2 readings', LB(('minute 8', 100, 'b', '100'), ('minute 9', 95, 'y', '95')), '“Which is less? 95. It went **down**.”'),
        S('Find the gap', R(100, 95, '?', 'b', v=(3, 1)), '“100 is the whole. 95 is still there. How much is gone?”'),
        S('Jump down', L(95, (100, 95, '− 5')), '“**100 − 95 = 5**. It falls by 5.”')],
        ('The heart rate is 110, then 104. How much does it fall?', '6', '214'), use='the graph on the slide'),
    W('15', 'Kept 10 tens', 'Exchanged a ten, **10 − 5 = 5**, but still had 10 tens: **10 − 9 = 1**. 9 tens are left, not 10.', '10 tens are now 9 tens.', [
        S('Exchange 1 ten', TB(['Tens', 'Ones'], ['10', '0'], ['9', '10'], h=1, z=30, hi=[(2, None)]), '“100 is 10 tens. I open 1 ten. Now **9** tens and 10 ones.”'),
        S('Subtract each column', C('100', ' 95', M, top={1: '9', 2: '10'}, cr=[0, 1, 2], ans='  5'), '“10 − 5 = 5. 9 − 9 = 0.”'),
        S('Check by counting up', L(100, (95, 100, '+ 5')), '“96, 97, 98, 99, 100. **5** jumps. 100 − 95 = 5”')],
        ('The heart rate is 100, then 96. How much does it fall?', '4', '14'), use='the graph on the slide')], short='How much does it fall?'),
    Q('Between 2 readings we can only estimate', 'No', [
    W('Yes', 'Read the line as exact', 'Read a number from the line between 2 and 3. But nobody **measured** at 2 and a half minutes.', 'Only the dots were measured.', [
        S('Point to the dots', HR(), '“Each dot is a reading. Someone measured here.”'),
        S('Look between 2 and 3', NL(2, 3, .5, t=[(2, '2'), (2.5, '?'), (3, '3')], m=[(2, 'dot', 'b'), (3, 'dot', 'b')]), '“Is there a dot at 2 and a half?” (No)'),
        S('Estimate', TB(['minute 2', 'between', 'minute 3'], ['75', 'about 80', '85'], h=1, z=26), '“The line only helps us **estimate**: about 80. So the answer is **No**.”')],
        ('Dots at week 4 and week 5. Can you read the exact height at 4 and a half?', 'No, only an estimate', 'Yes'), show=0, use='the graph on the slide')], short='Exact at 2 and a half minutes?')]


# ================================================================ moving shapes
def mir(*pt, pg=(), ar=(), **o): return CO(8, 5, mir=(4, 0, 4, 5), nonum=1, pt=list(pt), pg=list(pg), ar=list(ar), **o)
D['g4-reflection-in-horizontal-and-vertical-lines'] = [Q('3 squares left of the line goes to 3 squares right', '3 squares right', [
    W('6 squares right', 'Counted the 3 twice', 'Went 3 to the line and 3 more, then wrote 6. The point and its image are 6 apart, but the image is **3** from the line.', 'Count from the line, not from the point.', [
        S('Count to the mirror line', mir((1, 2, 'A', 'b'), ar=[(1, 2, 4, 2)]), '“1, 2, **3** squares to the red line.”'),
        S('Start again at the line', mir((1, 2, 'A', 'b'), (7, 2, 'image', 'y'), ar=[(4, 2, 7, 2)]), '“Start at the line. 1, 2, **3** squares on the other side.”'),
        S('Fold to check', mir((1, 2, '3 left', 'b'), (7, 2, '3 right', 'y')), '“Fold on the red line. They meet. **3 squares right of the line**.”')],
        ('A point is 2 squares left of a vertical line. Where is its image?', '2 squares right', '4 squares right'), use='squared paper'),
    W('3 squares left', 'Did not cross the line', 'Kept the image on the same side. A reflection goes to the **other side** of the line.', 'The image is on the other side.', [
        S('Hold up a mirror', mir((1, 2, 'A', 'b')), '“The red line is a mirror. A is on the left.”'),
        S('Cross the line', mir((1, 2, 'A', 'b'), (7, 2, 'image', 'y'), ar=[(1, 2, 7, 2)]), '“The image is on the **other** side, on the right.”'),
        S('Check the distance', mir((1, 2, '3 left', 'b'), (7, 2, '3 right', 'y')), '“The same distance: 3 and 3. **3 squares right of the line**.”')],
        ('A point is 2 squares left of a vertical line. Where is its image?', '2 squares right', '2 squares left'), use='squared paper and a mirror')], short='3 squares left of the line'),
    Q('In a vertical line the y-coordinate stays', 'the y-coordinate', [
    W('x-coordinate', 'Mixed up x and y', 'The point goes left to right, so **x** changes. It does not go up or down, so **y** stays.', 'Left and right is x. Up and down is y.', [
        S('Draw the point and its image', CO(8, 5, mir=(4, 0, 4, 5), pt=[(1, 3, '(1, 3)', 'b'), (7, 3, '(7, 3)', 'y')]), '“It moves across. Did it go up or down?” (No)'),
        S('Compare the numbers', TB(['', 'x', 'y'], ['point', '1', '3'], ['image', '7', '3'], h=1, z=28, hi=[(None, 2)]), '“x: 1 and 7, it changed. y: 3 and 3, the **same**.”'),
        S('Say the rule', TB(['vertical line', 'y stays'], ['horizontal line', 'x stays'], z=24, hi=[(0, None)]), '“In a vertical line, **the y-coordinate** stays the same.”')],
        ('A point is reflected in a horizontal line. Which coordinate stays?', 'x-coordinate', 'y-coordinate'), use='squared paper')], short='Which coordinate stays?')]

SA = [(1, 6), (2, 6), (2, 5), (3, 5), (3, 4), (1, 4)]
def mv(p, x, y): return [(a + x, b + y) for a, b in p]
def tr(*sh, **o): return CO(9, 7, nonum=1, pg=[(s, c) for s, c in sh], **o)
D['g4-translation'] = [Q('Each vertex moves 5 right and 3 down', '5 right and 3 down', [
    W('Moved 3 right, 5 down', 'Swapped the 2 numbers', 'Used 3 for right and 5 for down. Here the shape even goes off the grid.', 'First 5 right. Then 3 down.', [
        S('Mark one vertex', tr((SA, 'b'), pt=[(1, 6, '', 'r')]), '“Pick one vertex. Say the move: **5 right**, 3 down.”'),
        S('Go 5 right, then 3 down', tr((SA, 'b'), pt=[(1, 6, '', 'r'), (6, 3, '', 'y')], ar=[(1, 6, 6, 6), (6, 6, 6, 3)]), '“1, 2, 3, 4, **5** right. 1, 2, **3** down. Mark it.”'),
        S('Draw the shape', tr((SA, 'b'), (mv(SA, 5, -3), 'y'), pt=[(1, 6, '', 'r'), (6, 3, '', 'r')]), '“The same shape. Each vertex moved **5 right and 3 down**.”')],
        ('Move a square 4 right and 2 down. How does each vertex move?', '4 right, 2 down', '2 right, 4 down'), use='squared paper and a cut-out shape'),
    W('Moved 4 right, 2 down', 'Counted the start as 1', 'Said 1 on the vertex where it starts. Then 5 is only 4 squares away and 3 is only 2.', 'The start is 0. Count the jumps.', [
        S('Put a finger on a vertex', tr((SA, 'b'), pt=[(1, 6, '0', 'r')]), '“This is the start. I say **0**, not 1.”'),
        S('Count the jumps', tr((SA, 'b'), pt=[(1, 6, '0', 'r')] + [(1 + i, 6, str(i), 'w') for i in range(1, 6)], ar=[(6, 6, 6, 3)]), '“1 jump, 2 jumps ... **5** jumps right. Then 3 jumps down.”'),
        S('Draw the shape', tr((SA, 'b'), (mv(SA, 5, -3), 'y'), ar=[(1, 6, 6, 3)]), '“Check another vertex. It moved **5 right and 3 down** too.”')],
        ('Move a square 4 right and 2 down. How does each vertex move?', '4 right, 2 down', '3 right, 1 down'), use='squared paper and a cut-out shape'),
    W('Drew a longer shape', 'Moved only 1 vertex', 'Moved one vertex the right way and drew the rest by eye. A translation never changes the size.', 'Move every vertex. The shape stays the same.', [
        S('Count the squares in A', tr((SA, 'b')), '“A has 3 squares. The image must have **3** squares too.”'),
        S('Move every vertex', tr((SA, 'b'), pt=[(*p, '', 'r') for p in SA] + [(*p, '', 'y') for p in mv(SA, 5, -3)]), '“6 vertices. Move **each** one 5 right and 3 down.”'),
        S('Join the 6 points', tr((SA, 'b'), (mv(SA, 5, -3), 'y')), '“Same shape, same size. Each vertex went **5 right and 3 down**.”')],
        ('Move a 2 by 1 rectangle 4 right and 2 down. How big is the image?', '2 by 1', 'not 2 by 1'), use='squared paper and a cut-out shape')])]

def go(a, *b, **o):
    """Grid with a point, its moves (one arrow each) and where it lands."""
    p = [a, *b]; return CO(9, 8, pt=[(*a, '' if b and b[0][0] > a[0] else f'({a[0]}, {a[1]})', 'b')] + ([(*p[-1], f'({p[-1][0]}, {p[-1][1]})', 'y')] if len(b) > 1 else []), ar=[(*p[i], *p[i + 1]) for i in range(len(b))], **o)
XY = lambda a, m, e: TB(['', 'x', 'y'], ['start', str(a[0]), str(a[1])], ['move', *m], ['end', str(e[0]), str(e[1])], h=1, z=26, hi=[(3, None)])
D['g4-translation-with-coordinates'] = [Q('(5, 3) goes 2 right, 4 up to (7, 7)', '(7, 7)', [
    W('(2, 4)', 'Wrote only the move', 'Wrote the numbers of the move. The point does not start at 0. It starts at **(5, 3)**.', 'Start at (5, 3), then add the move.', [
        S('Find the start', go((5, 3)), '“5 across, 3 up. The point is here.”'),
        S('Move it', go((5, 3), (7, 3), (7, 7)), '“2 right. Then 4 up. Where is it now? **(7, 7)**”'),
        S('Add the move', XY((5, 3), ('+ 2', '+ 4'), (7, 7)), '“5 + 2 = 7. 3 + 4 = 7. The new point is **(7, 7)**.”')],
        ('Translate (4, 1) 3 right and 5 up.', '(7, 6)', '(3, 5)'), use='squared paper'),
    W('(3, 7)', 'Went left, not right', 'Did **5 − 2 = 3** for x. Right means x gets **bigger**. The y is correct.', 'Right: add to x. Left: subtract.', [
        S('Point to the right', go((5, 3), (7, 3)), '“Right is this way. 5, 6, **7**. The numbers get bigger.”'),
        S('Go up', go((5, 3), (7, 3), (7, 7)), '“Now 4 up: 4, 5, 6, **7**.”'),
        S('Write the new numbers', XY((5, 3), ('+ 2', '+ 4'), (7, 7)), '“5 + 2 = 7. 3 + 4 = 7. The new point is **(7, 7)**.”')],
        ('Translate (4, 1) 3 right and 5 up.', '(7, 6)', '(1, 6)'), show=0, use='squared paper')], short='(5, 3): 2 right, 4 up'),
    Q('(8, 6) goes 3 left, 5 down to (5, 1)', '(5, 1)', [
    W('(3, 3)', 'Swapped the 2 moves', 'Took 5 from x and 3 from y: **8 − 5 = 3** and **6 − 3 = 3**. Left goes with x, down goes with y.', 'Left changes x. Down changes y.', [
        S('Say what each move changes', TB(['left, right', 'x'], ['up, down', 'y'], z=28), '“3 left changes **x**. 5 down changes **y**.”'),
        S('Move it', go((8, 6), (5, 6), (5, 1)), '“3 left: 7, 6, **5**. 5 down: 5, 4, 3, 2, **1**.”'),
        S('Write the new numbers', XY((8, 6), ('− 3', '− 5'), (5, 1)), '“8 − 3 = 5. 6 − 5 = 1. The new point is **(5, 1)**.”')],
        ('Translate (9, 8) 2 left and 6 down.', '(7, 2)', '(3, 6)'), use='squared paper'),
    W('(11, 11)', 'Added the moves', 'Did **8 + 3 = 11** and **6 + 5 = 11**. That is right and up. Left and down get **smaller**.', 'Left and down: subtract.', [
        S('Which way?', go((8, 6), (5, 6)), '“Left is this way. The x numbers get **smaller**.”'),
        S('Go down', go((8, 6), (5, 6), (5, 1)), '“Down: the y numbers get **smaller** too.”'),
        S('Subtract both', XY((8, 6), ('− 3', '− 5'), (5, 1)), '“8 − 3 = 5. 6 − 5 = 1. The new point is **(5, 1)**.”')],
        ('Translate (9, 8) 2 left and 6 down.', '(7, 2)', '(11, 14)'), use='squared paper')], short='(8, 6): 3 left, 5 down')]


# ================================================================ negative numbers (2)
D['g4-understand-negative-numbers'] = [Q('The thermometer shows −5 °C', '−5 °C', [
    W('5 °C', 'Left out the minus sign', 'Counted 5 from 0, which is right, but it is on the **cold** side of 0.', 'Below 0, write the minus: −5.', [
        S('Find 0 first', NL(-6, 6, 1, t=[(i, ('−' if i < 0 else '') + str(abs(i))) for i in range(-6, 7, 2)], m=[(0, '0', 'b'), (-5, '?', 'r')]), '“Is the red line before 0 or after 0?” (Before)'),
        S('Compare the 2 numbers', JG((-5, 6, '−5', 1), (5, 6, '5', 1), th=1, lo=-6), '“5 °C is above 0. −5 °C is below 0. It is **colder**.”'),
        S('Read it', NL(-6, 6, 1, t=[(i, ('−' if i < 0 else '') + str(abs(i))) for i in range(-6, 7, 2)], j=[(0, -5, '5 below 0')]), '“5 below 0 is negative 5. **−5 °C**”')],
        ('Show a thermometer at 3 below 0. What is the temperature?', '−3 °C', '3 °C'), use='a thermometer or number line'),
    W('−7 °C', 'Counted the wrong way', 'Started at −6 and thought the next mark is −7. But the marks go **up** to 0: −6, −5, −4.', 'Between −6 and −4 is −5.', [
        S('Read the marks next to it', NL(-7, -3, 1, t=[(-6, '−6'), (-4, '−4')], m=[(-5, '?', 'r')]), '“It is between −6 and −4.”'),
        S('Fill in the mark', NL(-7, -3, 1, m=[(-5, '−5', 'r')]), '“−7, −6, **−5**, −4, −3. The number between is −5.”'),
        S('Count from 0 to check', NL(-6, 0, 1, j=[(-i, -i - 1, str(i + 1)) for i in range(5)]), '“1, 2, 3, 4, **5** marks below 0. It is **−5 °C**.”')],
        ('A mark is halfway between −4 and −2. What number is it?', '−3', '−5'), use='a thermometer or number line')], short='Read the temperature'),
    Q('−6 °C is colder than −1 °C', '−6 °C', [
    W('−1 °C', 'Thought 1 is less than 6', 'Looked at 1 and 6 and chose the smaller. But below 0, **6 below** is colder than 1 below.', 'Further below 0 is colder.', [
        S('Show both temperatures', JG((-1, 2, '−1', 1), (-6, 2, '−6', 1), th=1, lo=-7), '“Which red line is lower? **−6**.”'),
        S('Count down from 0', MM((NL(-7, 1, 1, j=[(0, -1, '1')]), ''), (NL(-7, 1, 1, j=[(0, -6, '6 below')]), ''), v=1), '“−1 is 1 below 0. −6 is **6** below 0.”'),
        S('Say which is colder', TB(['−1 °C', '1 below 0'], ['−6 °C', '6 below 0'], z=26, hi=[(1, None)]), '“**−6 °C** is colder. It is further below 0.”')],
        ('Which is colder, −2 °C or −8 °C?', '−8 °C', '−2 °C'), show=0, use='a thermometer')], short='Which is colder?')]
