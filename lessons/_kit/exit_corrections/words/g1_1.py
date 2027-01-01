"""Grade 1, first batch: numbers to 120, comparing, counting in steps, adding, shapes, fractions, length."""
from kit import *

D = {}
INK, RED, BLUE, FILL, YEL, GRN = '#1A1614', '#C62828', '#0D47A1', '#7A9AC2', '#F6C96A', '#8DBB8F'
LINE = 'a number line'
FRAMES = '2 ten frames and counters'
CUBES = 'cubes'


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3, d=''): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def tag(x, y, s): return f"<circle cx='{x:g}' cy='{y:g}' r='11' fill='#fff' stroke='{RED}' stroke-width='2'/>" + tx(x, y + 6, s, 16)
def cross(w, h): return ln(8, 8, w - 8, h - 8, RED, 5) + ln(w - 8, 8, 8, h - 8, RED, 5)
def rect(x, y, w, h, f, k=2.4): return f"<rect x='{x:g}' y='{y:g}' width='{w:g}' height='{h:g}' fill='{f}' stroke='{INK}' stroke-width='{k}'/>"


def straws(t, o, num=0, per=6):
    """t bundles of 10 straws and o loose ones. num = 1 counts 10, 20 ... under the bundles, 2 also under the loose straws."""
    s = ''; H = 96 if num else 74; W = 0
    for i in range(t):
        x, y = 6 + i % per * 52, 4 + i // per * H
        s += ''.join(ln(x + 2 + k * 4.4, y, x + 2 + k * 4.4, y + 60, '#B8860B' if k % 2 else '#D9A514', 3.6) for k in range(10)) + f"<rect x='{x - 2}' y='{y + 23}' width='48' height='12' rx='3' fill='{RED}'/>"
        if num: s += tx(x + 22, y + 82, (i + 1) * 10, 18)
        W = max(W, x + 50)
    c = t % per or (per if t else 0); x0, y = 6 + c * 52 + 8, 4 + max(0, t - 1) // per * H; g = 30 if num == 2 else 14
    for k in range(o):
        x = x0 + k * g; s += ln(x, y, x, y + 60, '#B8860B', 5) + (tx(x, y + 82, t * 10 + k + 1, 15) if num == 2 else ''); W = max(W, x + 14)
    return SV(W + 4, 4 + ((t - 1) // per + 1 if t else 1) * H - 4, s)


BOX = dict(A=(12, 66), B=(196, 66), C=(196, 164), D=(12, 164), E=(72, 18), F=(256, 18), G=(256, 116), H=(72, 116))
def box3(faces=()):
    P = lambda k: 'M' + 'L'.join(f'{BOX[c][0]} {BOX[c][1]}' for c in k) + 'Z'
    s = f"<path d='{P('ABCD')}' fill='#A9C3E3'/><path d='{P('AEFB')}' fill='#DCE8F5'/><path d='{P('BFGC')}' fill='#7A9AC2'/>"
    for e in ['AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'GH', 'HE', 'AE', 'BF', 'CG', 'DH']: s += ln(*BOX[e[0]], *BOX[e[1]], INK, 3, '6 6' if 'H' in e else '')
    return SV(270, 180, s + ''.join(tx(x, y, w, 30, INK) for x, y, w in faces))
TOP3 = [(120, 153, '1'), (134, 53, '2'), (226, 100, '3')]


def net():
    s = ''; R = [(76, 4, 96, 44, 1), (76, 48, 96, 64, 2), (76, 112, 96, 44, 3), (32, 48, 44, 64, 4), (172, 48, 44, 64, 5), (216, 48, 96, 64, 6)]
    for x, y, w, h, n in R: s += rect(x - 26, y, w, h, ['#DCE8F5', '#A9C3E3', '#7A9AC2'][n % 3], 3) + tx(x - 26 + w / 2, y + h / 2 + 9, n, 26, INK)
    return SV(292, 160, s)


def cyl(top='', bottom='', curve='', roll=False):
    """A cylinder. top, bottom, curve = words on its parts; roll = the parts laid out flat (2 circles and the curved piece)."""
    if roll:
        s = f"<circle cx='44' cy='74' r='38' fill='{YEL}' stroke='{INK}' stroke-width='3'/><circle cx='276' cy='74' r='38' fill='{YEL}' stroke='{INK}' stroke-width='3'/>" + rect(96, 34, 128, 80, '#EDE7DC', 3)
        return SV(320, 150, s + tx(44, 84, top, 30, INK) + tx(276, 84, bottom, 30, INK) + tx(160, 82, curve, 22, RED) + tx(44, 138, 'top', 19) + tx(276, 138, 'bottom', 19))
    s = f"<path d='M50 34V146A70 22 0 0 0 190 146V34' fill='#EDE7DC' stroke='{INK}' stroke-width='3.5'/><path d='M50 146A70 22 0 0 1 190 146' fill='none' stroke='{INK}' stroke-width='2.4' stroke-dasharray='6 6'/><ellipse cx='120' cy='34' rx='70' ry='22' fill='{YEL if top else '#fff'}' stroke='{INK}' stroke-width='3.5'/>"
    if bottom: s += f"<ellipse cx='120' cy='146' rx='70' ry='22' fill='{YEL}' stroke='{INK}' stroke-width='3' stroke-dasharray='6 5'/>"
    return SV(240, 176, s + tx(120, 43, top, 26, INK) + tx(120, 155, bottom, 26, INK) + tx(120, 100, curve, 22, RED))


TP = {k: (x * 2.3 + 4, y * 2.1 - 16) for k, (x, y) in dict(A=(30, 24), B=(56, 84), C=(4, 84), D=(70, 12), E=(96, 72), F=(44, 72)).items()}
TE = ['AB', 'BC', 'CA', 'DE', 'EF', 'FD', 'AD', 'BE', 'CF']
def tprism(red=(), first=1):
    """A triangular prism. red = edges in red with numbers: 1 to 3 front triangle, 4 to 6 back triangle, 7 to 9 the long edges."""
    P = lambda k: 'M' + 'L'.join(f'{TP[c][0]:g} {TP[c][1]:g}' for c in k) + 'Z'
    s = f"<path d='{P('ABC')}' fill='#B79AD0'/><path d='{P('ADEB')}' fill='#E6D9F1'/>"
    for i, e in enumerate(TE, 1): on = i in red; s += ln(*TP[e[0]], *TP[e[1]], RED if on else INK, 6 if on else 3, ('2 9' if on else '6 6') if 'F' in e else '')
    for n, i in enumerate(red): (a, b), (c, d) = (TP[k] for k in TE[i - 1]); k = {5: .3, 6: .45, 9: .5}.get(i, .5); s += tag(a + (c - a) * k, b + (d - b) * k, n + first)
    return SV(236, 176, s)


PY = dict(P=(16, 142), Q=(134, 164), R=(206, 116), S=(88, 98), T=(110, 14)); PE_ = ['PQ', 'QR', 'RS', 'SP', 'TP', 'TQ', 'TR', 'TS']
def pyr(balls='', at=1):
    """A square-based pyramid. balls = corners numbered: PQRS base, T top."""
    P = lambda k: 'M' + 'L'.join(f'{PY[c][0]} {PY[c][1]}' for c in k) + 'Z'
    s = f"<path d='{P('PQT')}' fill='#CBDDF2'/><path d='{P('QRT')}' fill='#A9C3E3'/>"
    for e in PE_: s += ln(*PY[e[0]], *PY[e[1]], INK, 3, '6 6' if 'S' in e else '')
    return SV(224, 180, s + ''.join(tag(*PY[c], i) for i, c in enumerate(balls, at)))


def cutsq(lines=(), num=(), shade=None, bad=False):
    """The square of the exit slide with straight cuts; num = [(x, y, word)], shade = corners of the shaded part."""
    s = rect(10, 10, 150, 150, '#fff', 5) + (f"<path d='M{'L'.join(f'{x} {y}' for x, y in shade)}Z' fill='{FILL}' stroke='{INK}' stroke-width='3'/>" if shade else '')
    return SV(170, 170, s + ''.join(ln(*q, INK, 4) for q in lines) + ''.join(tx(x, y, w, 30, INK) for x, y, w in num) + (cross(170, 170) if bad else ''))
MID = (85, 10, 85, 160)


def barcut(ws, num=(), col=()):
    """A bar cut into parts as wide as ws."""
    s = ''; x = 6
    for i, w in enumerate(ws): s += rect(x, 6, w, 74, col[i] if col else '#fff', 3.4) + (tx(x + w / 2, 54, num[i], 26, INK) if num else ''); x += w
    return SV(x + 6, 86, s)


def train(n, a=1, b=0, num=0, gray=True):
    """n cubes in a row with a line over cubes a to b. num = 1 counts the cubes under the line, 2 counts from the first cube."""
    c = 31; s = ''
    for i in range(1, n + 1):
        on = a <= i <= b; s += rect(4 + (i - 1) * c, 34, c, c, GRN if on or not gray else '#EAE6DF', 2)
        w = i - a + 1 if num == 1 and on else i if num == 2 else ''
        s += tx(4 + (i - .5) * c, 57, w, 19, INK) if w else ''
    if b: s += ln(4 + (a - 1) * c + 3, 18, 4 + b * c - 3, 18, '#1F4E8C', 9) + ln(4 + (a - 1) * c, 8, 4 + (a - 1) * c, 34, RED, 2.4, '4 3') + ln(4 + b * c, 8, 4 + b * c, 34, RED, 2.4, '4 3')
    return SV(n * c + 8, 72, s)


def penta(k=5, gap=False, num=True):
    """The first k sides of a pentagon; gap = the last side stops too soon."""
    P = [(100, 12), (182, 72), (150, 166), (50, 166), (18, 72)]; s = ''
    for i in range(k):
        (a, b), (c, d) = P[i], P[(i + 1) % 5]
        if gap and i == 4: c, d = a + (c - a) * .55, b + (d - b) * .55
        s += ln(a, b, c, d, INK, 5) + (tx((a + c) / 2 * .78 + 22, (b + d) / 2 * .78 + 30, i + 1, 24) if num else '')
    return SV(200, 182, s + (f"<circle cx='82' cy='26' r='22' fill='none' stroke='{RED}' stroke-width='4'/>" if gap else ''))


# ---------------------------------------------------------------- helpers for the words
def jl(a, b, st, frm, n, by, **o):
    """A number line a to b with n jumps of by from frm; the number it lands on is over each jump."""
    return NL(a, b, st, j=[(frm + i * by, frm + (i + 1) * by, str(i + 1)) for i in range(n)], **o)
def pv2(n, hi=None): return V([str(n // 10), str(n % 10)], hi=hi)
def tens2(a, b, op):
    """a op b (tens only) with 2-digit numbers, in blocks and on a chart."""
    t, o = divmod(a, 10); n = b // 10; r = a + b if op == '+' else a - b
    return [S(f'Say what {b} is', B(b), f'“{b} is **{n} tens** and 0 ones.”'),
            S('Change the tens only', V([str(t), str(o)], [f'{op} {n}', ''], hi=0), f'“{t} tens {op} {n} tens. The {o} ones stay the same.”'),
            S('Add the tens' if op == '+' else 'Take away the tens', B((0, t + n, o), n={'t': n}) if op == '+' else B(a, x={'t': n}), f'“{r // 10} tens and {o} ones. **{a} {op} {b} = {r}**”')]


# ================================================================ numbers to 100
D['g1-numbers-to-20'] = [Q('10 + 1 = 11', '11', [
    W('101', 'Wrote 10, then 1', 'Wrote the 10 and the 1 side by side. But 101 is one hundred one.', '1 ten and 1 one is 11.', [
        S('Look at the frames', F(10, 1), '“10 in the full frame. **1** more.”'), S('Write 1 digit in each place', pv2(11), '“1 ten. 1 one. One digit in each place.”'),
        S('Find it on the chart', HC(1, 20, hi=[11]), '“1 more than 10 is 11. **10 + 1 = 11**”')], ('10 + 4 =', '14', '104'), use=FRAMES),
    W('10', 'Forgot the 1 more', 'Counted the full frame and stopped. The 1 more was not counted.', '10 is not all. Count on 1 more.', [
        S('Show the full frame', F(10, n=1), '“A full frame is **10**.”'), S('Now show both frames', F(10, 1), '“Is this 10? No. There is **1 more**.”'),
        S('Count on from 10', L(11, (10, 11, '+ 1')), '“10 ... 11. **10 + 1 = 11**”')], ('10 + 3 =', '13', '10'), use=FRAMES),
    W('12', 'Counted 1 too many', 'Counted all from 1 and said 1 number too many. The last number was 12.', 'Start at 10. Touch the 1 more.', [
        S('Do not count the full frame', F(10, n=1), '“It is full, so I know it is **10**.”'), S('Touch the 1 more', F(10, 1), '“I say 10. I touch this one: **11**.”'),
        S('Check: 1 number for each', OB((11, 'c'), num=1, per=6, z=30), '“One number for each counter. The last number is **11**.”')], ('10 + 5 =', '15', '16'), use=FRAMES)])]

D['g1-count-objects-to-100-by-making-10s'] = [Q('5 groups of 10 and 4 more: 54', '54', [
    W('45', 'Swapped tens and ones', 'Wrote the 4 more first, then the 5 groups. 45 is 4 groups of 10 and 5 more.', 'Tens first, then ones.', [
        S('Count the groups in 10s', straws(5, 4, 1), '“10, 20, 30, 40, **50**. That is 5 tens.”'), S('Put each number in its place', pv2(54), '“5 groups: **tens**. 4 more: **ones**.”'),
        S('Count on to check', straws(5, 4, 2), '“50 ... 51, 52, 53, **54**.”')], ('3 groups of 10 and 7 more is', '37', '73'), use='straws or sticks in 10s'),
    W('9', 'Counted a group as 1', 'Counted each group as 1 straw: **5 + 4 = 9**.', 'One group is 10 straws, not 1.', [
        S('Open 1 group', MM((straws(1, 0), '1 group'), (straws(0, 10), '10 straws')), '“How many straws are in 1 group? **10**.”'), S('Count the groups in 10s', straws(5, 0, 1), '“10, 20, 30, 40, **50**.”'),
        S('Count on the loose straws', straws(5, 4, 2), '“50 ... 51, 52, 53, **54**.”')], ('3 groups of 10 and 7 more is', '37', '10'), use='straws or sticks in 10s'),
    W('50', 'Forgot the 4 more', 'Counted the 5 groups and stopped. The 4 loose straws were not counted.', 'After 50, count on the loose straws.', [
        S('Count the groups', straws(5, 0, 1), '“10, 20, 30, 40, **50**. Am I done?”'), S('Look for loose straws', straws(5, 4), '“No. There are **4 more**.”'),
        S('Count on from 50', NL(48, 56, 1, j=[(i, i + 1, '+ 1') for i in range(50, 54)]), '“51, 52, 53, **54**.”')], ('6 groups of 10 and 2 more is', '62', '60'), use='straws or sticks in 10s')])]

D['g1-recognise-tens-and-ones'] = [Q('4 tens and 5 ones is 45', '45', [
    W('54', 'Swapped tens and ones', 'Wrote the 5 ones first. 54 is 5 tens and 4 ones.', 'The tens go first.', [
        S('Count the tens', B(40), '“10, 20, 30, 40. That is **4 tens**.”'), S('Compare the 2 numbers', MM((B(45), '45'), (B(54), '54')), '“54 has 5 tens. We have **4** tens.”'),
        S('Write tens, then ones', pv2(45, 0), '“4 tens, 5 ones. The number is **45**.”')], ('2 tens and 8 ones is', '28', '82'), use=BLOCKS),
    W('9', 'Counted a ten as 1', 'Counted each long block as 1: **4 + 5 = 9**.', 'One long block is 10.', [
        S('Touch 1 long block', MM((B(10), '1 ten'), (B((0, 0, 10)), '10 ones')), '“Count the squares in it. There are **10**.”'), S('Count the long blocks in 10s', B(40), '“10, 20, 30, **40**.”'),
        S('Count on the ones', B(45, n={'o': 5}), '“41, 42, 43, 44, **45**.”')], ('3 tens and 6 ones is', '36', '9'), use=BLOCKS),
    W('405', 'Wrote 40, then 5', 'Wrote 40 and then 5. But 405 has 4 hundreds.', '4 tens and 5 ones: 2 digits.', [
        S('Show 40 and 5', MM((B(40), '40'), (B(5), '5')), '“40 and 5 more.”'), S('Write 1 digit in each place', pv2(45), '“4 in the tens. 5 in the ones. Only **2** digits.”'),
        S('Read the number', B(45), '“40, and 5 more. Forty-five. **45**.”')], ('6 tens and 2 ones is', '62', '602'), use=BLOCKS)])]

D['g1-use-a-place-value-chart'] = [Q('4 tens and 7 ones is 47', '47', [
    W('74', 'Swapped tens and ones', 'Put the 7 in the tens and the 4 in the ones. 74 is 7 tens and 4 ones.', 'Look at the word over each box.', [
        S('Say the blocks', B(47), '“4 long blocks are **tens**. 7 small blocks are **ones**.”'), S('Read the words, then write', TB(['Tens', 'Ones'], ['4', '7'], h=1, z=40, hi=[(1, 0)]), '“This box says Tens. How many tens? **4**.”'),
        S('Read across the chart', L(47, (0, 40, '4 tens'), (40, 47, '7 ones')), '“40 and 7 more. The number is **47**.”')], ('2 tens and 9 ones is', '29', '92'), use='blocks and a place value chart'),
    W('407', 'Wrote 40, then 7', 'Wrote 40 and then 7. But 407 has 4 hundreds.', 'Each box holds 1 digit.', [
        S('Show 40 and 7', MM((B(40), '40'), (B(7), '7')), '“40 is 4 tens. 7 is 7 ones.”'), S('Write 1 digit in each box', pv2(47), '“4 in the tens. 7 in the ones. **2** boxes, 2 digits.”'),
        S('Put them together', B(47), '“4 tens and 7 ones. The number is **47**.”')], ('8 tens and 3 ones is', '83', '803'), use='blocks and a place value chart'),
    W('11', 'Added the 2 digits', 'Counted each ten as 1: **4 + 7 = 11**.', '4 tens is 40, not 4.', [
        S('Count the tens in 10s', NL(0, 50, 10, j=[(i * 10, i * 10 + 10, '+ 10') for i in range(4)]), '“10, 20, 30, 40. 4 tens is **40**.”'), S('Show the tens and the ones', B(47, n={'o': 7}), '“40, then 7 more: 41, 42, 43 ... 47.”'),
        S('Write it in the chart', pv2(47), '“4 tens and 7 ones. The number is **47**.”')], ('5 tens and 6 ones is', '56', '11'), show=0, use='blocks and a place value chart')])]

D['g1-partition-numbers-to-100'] = [Q('74 = 70 + 4', '70 + 4', [
    W('7 + 4', 'Wrote 7, not 70', 'Wrote the digits. But the 7 is 7 tens, so it is worth 70. **7 + 4 = 11**, not 74.', '7 tens is 70.', [
        S('Make 74', B(74), '“7 tens and 4 ones.”'), S('Count the tens', NL(0, 80, 10, j=[(i * 10, i * 10 + 10, '') for i in range(7)]), '“10, 20, 30, 40, 50, 60, **70**. 7 tens is 70.”'),
        S('Break it apart', PW(74, 70, 4), '“70 and 4. **74 = 70 + 4**”')], ('Break apart 36.', '30 + 6', '3 + 6'), use=BLOCKS),
    W('40 + 7', 'Swapped tens and ones', 'Made the 4 the tens and the 7 the ones. **40 + 7 = 47**.', 'The first digit is the tens.', [
        S('Put 74 in the chart', pv2(74, 0), '“The first digit is the tens. **7** tens.”'), S('Show the parts', MM((B(70), '70'), (B(4), '4')), '“7 tens is 70. 4 ones is 4.”'),
        S('Put them together', B(74), '“70 and 4 more. **74 = 70 + 4**”')], ('Break apart 28.', '20 + 8', '80 + 2'), use=BLOCKS)], short='Break apart 74'),
    Q('5 tens and 8 ones is 58', '58', [
    W('85', 'Swapped tens and ones', 'Wrote the 8 first. 85 is 8 tens and 5 ones.', 'Tens first, then ones.', [
        S('Make 5 tens and 8 ones', B(58), '“5 long blocks. 8 small blocks.”'), S('Compare with 85', MM((B(58), '58'), (B(85), '85')), '“85 has 8 tens. We need **5** tens.”'),
        S('Write tens, then ones', pv2(58, 0), '“5 tens, 8 ones. The number is **58**.”')], ('3 tens and 9 ones is', '39', '93'), use=BLOCKS),
    W('508', 'Wrote 50, then 8', 'Wrote 50 and then 8. But 508 has 5 hundreds.', '5 tens and 8 ones: 2 digits.', [
        S('Show 50 and 8', MM((B(50), '50'), (B(8), '8')), '“50 is 5 tens. 8 is 8 ones.”'), S('Write 1 digit in each place', pv2(58), '“5 tens. 8 ones. Only **2** digits.”'),
        S('Jump to check', L(58, (0, 50, '+ 50'), (50, 58, '+ 8')), '“50 and 8 more is **58**.”')], ('6 tens and 4 ones is', '64', '604'), use=BLOCKS)], short='5 tens and 8 ones')]

SQ53 = SQ(*['bbbbbbbbbb'] * 5, 'yyy')
D['g1-write-numbers-to-100-in-words'] = [Q('53 is fifty-three', '53, fifty-three', [
    W('35', 'Swapped tens and ones', 'Wrote the 3 ones first. 35 is thirty-five.', 'Count the rows of 10 first.', [
        S('Count the rows of 10', SQ53, '“10, 20, 30, 40, **50**. And 3 more.”'), S('Write the tens first', pv2(53, 0), '“5 rows of 10: 5 tens. 3 more: 3 ones.”'),
        S('Say it, then write it', E('**53**', 'fifty-three'), '“50 and 3: **fifty-three**.”')], ('6 rows of 10 and 2 more is', '62, sixty-two', '26, twenty-six'), use=CUBES),
    W('five three', 'Read the 2 digits', 'Read the digits one by one. The 5 is 5 tens, and we say fifty.', '5 tens is fifty, not five.', [
        S('Show what the 5 is', B(50), '“Is this five? No. It is 5 tens: **fifty**.”'), S('Match each part to a word', TB(['50', '3'], ['fifty', 'three'], z=28), '“50 is fifty. 3 is three.”'),
        S('Join them with a line', E('**fifty-three**'), '“I write fifty, a small line, then three. **53** is fifty-three.”')], ('Write 47 in words.', 'forty-seven', 'four seven'), use=BLOCKS),
    W('fifteen-three', 'Mixed up 50 and 15', 'Wrote fifteen (15) for fifty (50). The 2 words sound almost the same.', '5 tens is fif**ty**. 15 is fif**teen**.', [
        S('Show both numbers', MM((B(50), 'fifty'), (B(15), 'fifteen')), '“Fif-**ty**: 5 tens. Fif-**teen**: 1 ten and 5 ones.”'), S('Find our tens', SQ53, '“5 rows of 10. That is **fifty**.”'),
        S('Write the word', E('fif**ty**-three'), '“50 and 3 more. **53** is fifty-three.”')], ('Write 64 in words.', 'sixty-four', 'sixteen-four'), show=0, use=BLOCKS)])]

D['g1-flexibly-partition-numbers-to-100'] = [Q('53 = 50 + 3 and 53 = 40 + 13', '3 and 13', [
    W('40 + 3', 'Forgot the broken ten', 'Used 4 tens and 3 ones: **40 + 3 = 43**. The 5th ten is missing.', 'The ten we break is 10 ones. Keep them.', [
        S('Make 53', B(53), '“5 tens and 3 ones.”'), S('Break 1 ten', B((0, 4, 13), n={'o': 10}, g={'t': 1}), '“1 ten is 10 ones. Now I have 4 tens and **13** ones.”'),
        S('Write the 2 parts', PW(53, 40, 13), '“40 and 13. **53 = 40 + 13**”')], ('65 = 50 + ?', '15', '5'), use=BLOCKS),
    W('40 + 10', 'Forgot the 3 ones', 'Moved the ten but left out the 3 ones. **40 + 10 = 50**, not 53.', '10 ones and 3 ones is 13 ones.', [
        S('Break 1 ten of 53', B((0, 4, 13), n={'o': 10}, g={'t': 1}), '“Here are the 10 new ones. Are there more ones?”'), S('Count all the ones', F(10, 3), '“10 and 3 more is **13**.”'),
        S('Jump to check', L(53, (40, 50, '+ 10'), (50, 53, '+ 3')), '“40, then 13 more. **53 = 40 + 13**”')], ('86 = 70 + ?', '16', '10'), use=BLOCKS)], short='Break apart 53'),
    Q('Is 74 = 30 + 40?', 'False', [
    W('True', 'Looked at the tens only', '3 tens and 4 tens is 7 tens, and 74 has 7 tens. But 7 tens is 70. The 4 ones are missing.', 'Make both sides. Are they the same?', [
        S('Make 30 + 40', B((0, 7, 0), n={'t': 4}), '“3 tens and 4 tens is 7 tens. That is **70**.”'), S('Put 74 next to it', MM((B(74), '74'), (B(70), '30 + 40')), '“Is it the same? No. 74 has **4 ones** more.”'),
        S('Circle the answer', E('30 + 40 = 70', '**False**'), '“70 is not 74. The answer is **False**.”')], ('Is 85 = 50 + 30?', 'False', 'True'), use=BLOCKS)], short='True or False?')]

D['g1-write-numbers-to-100-in-expanded-form'] = [Q('68 = 60 + 8', '60 + 8', [
    W('6 + 8', 'Wrote 6, not 60', 'Wrote the digits. But the 6 is 6 tens, so it is worth 60. **6 + 8 = 14**, not 68.', '6 tens is 60.', [
        S('Make 68', B(68), '“6 tens and 8 ones.”'), S('Say how much each digit is', MM((B(60), '60'), (B(8), '8')), '“The 6 is **60**. The 8 is **8**.”'),
        S('Write the expanded form', PW(68, 60, 8), '“**68 = 60 + 8**”')], ('Write 45 in expanded form.', '40 + 5', '4 + 5'), use=BLOCKS),
    W('80 + 6', 'Swapped tens and ones', 'Made the 8 the tens and the 6 the ones. **80 + 6 = 86**.', 'The first digit is the tens.', [
        S('Put 68 in the chart', pv2(68, 0), '“The first digit is the tens. **6** tens.”'), S('Show the tens and the ones', B(68), '“6 tens is 60. 8 ones is 8.”'),
        S('Jump to check', L(68, (0, 60, '+ 60'), (60, 68, '+ 8')), '“60 and 8 more. **68 = 60 + 8**”')], ('Write 29 in expanded form.', '20 + 9', '90 + 2'), use=BLOCKS)], short='Expanded form of 68'),
    Q('Is 7 + 60 = 76?', 'False', [
    W('True', 'Read the 7 as tens', 'Saw the 7 first and made it the tens. But this 7 is 7 ones. The tens are in the 60.', 'Find the tens first. 60 is 6 tens.', [
        S('Show 7 and 60', MM((B(7), '7'), (B(60), '60')), '“7 is 7 **ones**. 60 is 6 **tens**.”'), S('Put the tens first', B(67), '“6 tens and 7 ones. That is **67**.”'),
        S('Compare 67 and 76', MM((B(67), '67'), (B(76), '76')), '“They are not the same. The answer is **False**.”')], ('Is 4 + 80 = 48?', 'False', 'True'), show=0, use=BLOCKS)], short='True or False?')]

# ================================================================ number lines
ENDS = [(0, '0'), (100, '100')]
D['g1-10s-on-the-number-line-to-100'] = [Q('The arrow points to 70', '70', [
    W('60', 'Skipped a mark', 'Counted in 10s but skipped 1 mark. The count was one 10 too small.', 'Touch every mark. Say one 10 for each.', [
        S('Touch 0', NL(0, 100, 10, t=ENDS, m=[(70, '?', 'r')]), '“We start at **0**. The next mark is 10.”'), S('Jump to every mark', NL(0, 100, 10, t=ENDS, j=[(i * 10, i * 10 + 10, str(i * 10 + 10)) for i in range(7)]), '“10, 20, 30, 40, 50, 60, **70**.”'),
        S('Write the numbers', NL(0, 100, 10, m=[(70, '70', 'r')]), '“The arrow is on **70**.”')], ('Draw a 0 to 100 line with marks in 10s. Point to 40.', '40', '30'), use=LINE),
    W('7', 'Counted in 1s', 'Counted the jumps 1, 2, 3 ... 7. But each jump on this line is 10.', 'Each jump is 10, not 1.', [
        S('Look at the ends', NL(0, 100, 10, t=ENDS), '“It starts at 0 and ends at 100. There are 10 jumps.”'), S('Show 1 jump', MM((B(10), '1 jump = 10')), '“1 jump is **10**. So I count in 10s.”'),
        S('Count 7 jumps in 10s', NL(0, 100, 10, t=ENDS, j=[(i * 10, i * 10 + 10, str(i * 10 + 10)) for i in range(7)]), '“10, 20, 30, 40, 50, 60, **70**.”')], ('Draw a 0 to 100 line with marks in 10s. Point to 30.', '30', '3'), show=2, use=LINE),
    W('80', 'Called the 0 mark 10', 'Said 10 at the 0 mark, so every number was one 10 too big.', 'The first mark is 0. Then say 10.', [
        S('Name the first mark', NL(0, 100, 10, t=[(0, '0')], m=[(0, 'start', 'b')]), '“This mark is **0**. I do not say 10 here.”'), S('Say 10 at the next mark', NL(0, 100, 10, t=[(0, '0'), (10, '10')], j=[(0, 10, '+ 10')]), '“1 jump. Now I say **10**.”'),
        S('Go on to the arrow', NL(0, 100, 10, m=[(70, '70', 'r')]), '“20, 30, 40, 50, 60, **70**.”')], ('Draw a 0 to 100 line with marks in 10s. Point to 50.', '50', '60'), use=LINE)])]

E56 = [(50, '50'), (60, '60')]
D['g1-10s-and-1s-on-the-number-line-to-100'] = [Q('The arrow is on 53', '53', [
    W('54', 'Counted the 50 mark', 'Counted the 50 mark as 1: 1, 2, 3, 4 marks. So the answer was 1 too big.', 'Start at 50. Count the jumps.', [
        S('Touch 50', NL(50, 60, 1, t=E56, m=[(50, 'start', 'b')]), '“This mark is **50**. We start here.”'), S('Count the jumps', NL(50, 60, 1, t=E56, j=[(50 + i, 51 + i, str(i + 1)) for i in range(3)]), '“1, 2, **3** jumps.”'),
        S('Say the numbers', NL(50, 60, 1, m=[(53, '53', 'r')]), '“50 ... 51, 52, **53**.”')], ('Draw a line from 40 to 50 in 1s. Point to 46.', '46', '47'), use=LINE),
    W('3', 'Forgot the 50', 'Counted 3 jumps and wrote 3. But this line starts at 50, not at 0.', 'Look where the line starts.', [
        S('Read the first number', NL(50, 60, 1, t=E56), '“Where does the line start? At **50**.”'), S('Jump from 50', L(53, (50, 53, '+ 3')), '“50 and 3 more.”'),
        S('Write the number', NL(50, 60, 1, m=[(53, '53', 'r')]), '“5 tens and 3 ones. The arrow is on **53**.”')], ('Draw a line from 70 to 80 in 1s. Point to 75.', '75', '5'), use=LINE),
    W('80', 'Counted in 10s', 'Counted on in 10s: 50 ... 60, 70, 80. But each small jump is 1.', '50 to 60 is 10. Each small jump is 1.', [
        S('Look at both ends', NL(50, 60, 1, t=E56), '“50 to 60. Our number is **between** 50 and 60.”'), S('Count the small jumps', NL(50, 60, 1, t=E56, j=[(i, i + 1, '') for i in range(50, 60)]), '“10 small jumps from 50 to 60. So each one is **1**.”'),
        S('Count on in 1s', NL(50, 60, 1, m=[(53, '53', 'r')]), '“51, 52, **53**.”')], ('Draw a line from 40 to 50 in 1s. Point to 42.', '42', '60'), use=LINE)])]

L10 = lambda *m: NL(0, 100, 10, m=[list(x) for x in m])
D['g1-estimate-numbers-on-a-number-line'] = [Q('65 is halfway between 60 and 70', '60 and 70, halfway', [
    W('Drew it near 70', 'Did not find halfway', 'Knew that 65 is between 60 and 70, but drew the arrow close to 70. 65 is in the middle.', '60 to 65 is 5. 65 to 70 is 5. So: halfway.', [
        S('Find the 2 tens', L10((60, '60', 'b'), (70, '70', 'b')), '“65 is after 60 and before 70.”'), S('Look closer', NL(60, 70, 1, j=[(60, 65, '5'), (65, 70, '5')]), '“5 jumps to 65. 5 more to 70. It is **halfway**.”'),
        S('Draw the arrow', L10((65, '65', 'r')), '“In the middle of 60 and 70. **65** is here.”')], ('Draw an arrow for 35 on a line from 0 to 100.', 'halfway, 30 and 40', 'near 40'), use=LINE),
    W('50 and 60', 'Read 65 as 56', 'Swapped the digits. 56 is between 50 and 60, but 65 has 6 tens.', 'Say the tens: 6 tens is 60.', [
        S('Make 65', B(65), '“How many tens? **6**. That is 60.”'), S('Find 60, then the next ten', L10((60, '60', 'b'), (70, '70', 'b')), '“60. The next ten is **70**.”'),
        S('Draw the arrow', L10((65, '65', 'r')), '“65 is halfway between **60 and 70**.”')], ('45 is between which 2 tens?', '40 and 50', '50 and 60'), use=LINE),
    W('Drew it on 60', 'Forgot the 5 ones', 'Looked only at the 6 tens and drew the arrow on 60. 65 is 5 more than 60.', 'Go to 60, then 5 more.', [
        S('Break apart 65', PW(65, 60, 5), '“65 is 60 and **5 more**.”'), S('Jump past 60', NL(60, 70, 1, j=[(60, 65, '+ 5')]), '“From 60, go 5 more. That is halfway to 70.”'),
        S('Draw the arrow', L10((65, '65', 'r')), '“Not on 60. **65** is halfway between 60 and 70.”')], ('Draw an arrow for 75 on a line from 0 to 100.', 'halfway, 70 and 80', 'on 70'), use=LINE)])]

# ================================================================ comparing and ordering
D['g1-compare-objects'] = [Q('5 tens 3 ones > 4 tens 7 ones', '>', [
    W('<', 'Compared the ones first', 'Saw that 3 ones is less than 7 ones. But the tens come first: 5 tens is more than 4 tens.', 'Compare the tens first.', [
        S('Show A and B', MM((B(53), 'A: 53'), (B(47), 'B: 47')), '“A has 5 tens. B has 4 tens.”'), S('Compare the tens', MM((B(50), '5 tens'), (B(40), '4 tens')), '“5 tens is more than 4 tens. We can stop here.”'),
        S('Write the sign', E('53 ((>)) 47'), '“53 is greater than 47. The open side is next to **53**.”')], ('6 tens 2 ones ? 5 tens 9 ones', '>', '<'), use=BLOCKS),
    W('Said B has more', 'Counted the pieces', 'Counted each block as 1: 8 pieces in A and 11 pieces in B. But 1 ten is worth 10 ones.', '1 ten is more than 7 ones.', [
        S('Compare 1 ten and 7 ones', MM((B(10), '1 ten'), (B(7), '7 ones')), '“1 piece, but it is **10**. 7 pieces is only 7.”'), S('Count in 10s and 1s', MM((B(53), '53'), (B(47), '47')), '“A: 50 and 3 is **53**. B: 40 and 7 is **47**.”'),
        S('Look on the number line', NL(40, 60, 1, big=10, m=[(47, 'B', 'b'), (53, 'A', 'r')]), '“53 comes after 47. A has more. **53 > 47**”')], ('Which is more: 4 tens 1 one, or 2 tens 8 ones?', '4 tens 1 one', '2 tens 8 ones'), show=0, use=BLOCKS)])]

D['g1-compare-numbers'] = [Q('93 > 39', '>', [
    W('<', 'Compared the ones first', 'Compared the ones: 3 is less than 9. But the tens come first, and 9 tens is more than 3 tens.', 'Compare the tens first.', [
        S('Put them in a chart', V(['9', '3'], ['3', '9'], hi=0), '“Look at the **tens**: 9 and 3.”'), S('Show the tens', MM((B(93), '93'), (B(39), '39')), '“9 tens is more than 3 tens. 93 is greater.”'),
        S('Write the sign', E('93 ((>)) 39'), '“The open side is next to the greater number. **93 > 39**”')], ('82 ? 28', '>', '<'), use=BLOCKS)]),
    Q('62 < 69', '<', [
    W('>', 'Turned the sign around', 'Often knows that 69 is greater but writes the sign the wrong way.', 'The open side is next to the greater number.', [
        S('Find the greater number', NL(60, 70, 1, m=[(62, '62', 'b'), (69, '69', 'r')]), '“69 is after 62. **69** is greater.”'), S('Put 2 dots, then 1 dot', SV(260, 120, tx(50, 74, 62, 44, INK) + tx(210, 74, 69, 44, INK) + ''.join(f"<circle cx='{x}' cy='{y}' r='7' fill='{RED}'/>" for x, y in ((98, 60), (158, 32), (158, 88))) + ln(98, 60, 158, 32, BLUE, 5) + ln(98, 60, 158, 88, BLUE, 5)), '“2 dots next to 69. 1 dot next to 62. Join them.”'),
        S('Read it', E('62 ((<)) 69'), '“62 is less than 69. **62 < 69**”')], ('71 ? 78', '<', '>'), use='a whiteboard'),
    W('=', 'Looked at the tens only', 'Saw 6 tens and 6 tens and stopped. When the tens are the same, look at the ones.', 'Same tens? Then compare the ones.', [
        S('Compare the tens', V(['6', '2'], ['6', '9'], hi=0), '“6 tens and 6 tens. The same. Go on.”'), S('Compare the ones', V(['6', '2'], ['6', '9'], hi=1), '“2 ones and 9 ones. **2** is less than 9.”'),
        S('Check with blocks', MM((B(62), '62'), (B(69), '69')), '“69 has more ones. **62 < 69**”')], ('54 ? 57', '<', '='), use=BLOCKS)])]

D['g1-order-objects-and-numbers'] = [Q('Greatest to smallest: 73, 70, 37', '73, 70, 37', [
    W('37, 70, 73', 'Started with the smallest', 'The order is good, but it goes from smallest to greatest. The question says greatest first.', 'Circle the first word: greatest.', [
        S('Show the 3 numbers', LB(('73', 73, 'b'), ('37', 37, 'y'), ('70', 70, 'g')), '“Which one is the **greatest**?”'), S('Find the first word', E('((greatest)) to smallest'), '“Greatest first. So I start with the big number.”'),
        S('Write them in order', LB(('73', 73, 'b'), ('70', 70, 'g'), ('37', 37, 'y')), '“Big, smaller, smallest: **73, 70, 37**.”')], ('Put 52, 25, 50 in order, greatest first.', '52, 50, 25', '25, 50, 52'), use='number cards')], short='Greatest to smallest'),
    Q('Smallest to greatest: 8, 58, 85', '8, 58, 85', [
    W('8, 85, 58', 'Compared the ones', 'Put 85 before 58 because 5 ones is less than 8 ones. But the tens come first.', 'Compare the tens: 5 tens, 8 tens.', [
        S('Show 58 and 85', MM((B(58), '58'), (B(85), '85')), '“Which one has more tens?”'), S('Compare the tens', V(['', '8'], ['5', '8'], ['8', '5'], hi=0), '“No tens, 5 tens, 8 tens.”'),
        S('Put them on a line', NL(0, 100, 10, t=ENDS, m=[(8, '8', 'b'), (58, '58', 'b'), (85, '85', 'r')]), '“Smallest to greatest: **8, 58, 85**.”')], ('Put 47, 74, 7 in order, smallest first.', '7, 47, 74', '7, 74, 47'), use=BLOCKS),
    W('58, 8, 85', 'Read the 8 as 8 tens', 'Looked at the first digits only: 5, 8, 8. But the number 8 is 8 ones. It has no tens.', '8 is only 8 ones. It is the smallest.', [
        S('Show 8 and 58', MM((B(8), '8'), (B(58), '58')), '“8 is only ones. 58 has 5 tens.”'), S('Line up the ones', V(['', '8'], ['5', '8'], ['8', '5'], hi=1), '“The 8 goes in the **ones**. It has no tens.”'),
        S('Put them on a line', NL(0, 100, 10, t=ENDS, m=[(8, '8', 'r'), (58, '58', 'b'), (85, '85', 'b')]), '“8 is first. **8, 58, 85**.”')], ('Put 36, 6, 63 in order, smallest first.', '6, 36, 63', '36, 6, 63'), use=BLOCKS)], short='Smallest to greatest')]

# ================================================================ counting in steps, count to 120
def seq(a, b, by, st=1, big=0, **o):
    """Jumps of by from a to b on a line that is a bit longer than the count."""
    n = abs(b - a) // abs(by); lo, hi = min(a, b), max(a, b); sg = '+ ' if by > 0 else '− '
    return NL(lo - st, hi + st, st, t=[(a + i * by, str(a + i * by)) for i in sorted(range(n + 1), key=lambda i: i * by)], j=[(a + i * by, a + (i + 1) * by, sg + str(abs(by))) for i in range(n)], **o)

D['g1-count-in-2s-5s-and-10s'] = [Q('Count in 5s: 60, 65, 70, 75, 80, 85', '75, 80', [
    W('71, 72', 'Counted in 1s', 'Counted on in 1s from 70. But the numbers go up by 5 each time.', 'Look at the jump: 60 to 65 is 5.', [
        S('Find the jump', NL(60, 65, 1, j=[(60, 65, '+ 5')]), '“60 to 65. How big is the jump? **5**.”'), S('Jump in 5s from 70', seq(70, 85, 5, 5), '“70 and 5 more is **75**. 75 and 5 more is **80**.”'),
        S('Read all the numbers', HC(60, 85, by=5, c=6, hi=[75, 80]), '“60, 65, 70, **75, 80**, 85.”')], ('Count in 5s: 20, 25, 30, ?, ?', '35, 40', '31, 32'), use=LINE),
    W('80, 90', 'Counted in 10s', 'Counted in 10s from 70. That jumps over 75.', 'The jump is 5, not 10.', [
        S('Look at the first jumps', seq(60, 70, 5, 5), '“60, 65, 70. Each jump is **5**.”'), S('Show 5 more than 70', MM((B(70), '70'), (B(75, n={'o': 5}), '75')), '“70 and 5 more is **75**. Then 80.”'),
        S('Read all the numbers', HC(60, 85, by=5, c=6, hi=[75, 80]), '“60, 65, 70, **75, 80**, 85.”')], ('Count in 5s: 40, 45, 50, ?, ?', '55, 60', '60, 70'), use=LINE)], short='Count in 5s'),
    Q('Count back in 10s: 82, 72, 62, 52', '72, 62, 52', [
    W('81, 80, 79', 'Counted back in 1s', 'Took away 1 each time. In 10s, 1 ten goes away and the ones stay the same.', 'Take away 1 ten each time.', [
        S('Make 82. Take 1 ten', B(82, x={'t': 1}), '“8 tens and 2 ones. 1 ten goes. Now it is **72**.”'), S('Go up 1 row each time', HC(51, 90, hi=[82, 72, 62, 52]), '“Each row is 10. 82, 72, 62, 52. The **2** stays.”'),
        S('Jump back in 10s', seq(82, 52, -10, 10), '“82, **72, 62, 52**.”')], ('Count back in 10s from 64.', '54, 44, 34', '63, 62, 61'), use='base-ten blocks and a 100 chart'),
    W('92, 102, 112', 'Counted on', 'Added 10 each time. Count back means the numbers get smaller.', 'Back means smaller. Take away 10.', [
        S('Say what back means', NL(50, 100, 10, t=[(50, '50'), (100, '100')], m=[(82, 'start', 'b')]), '“We start at 82. Back is this way: **to the left**.”'), S('Take away 1 ten', B(82, x={'t': 1}), '“82 take away 10 is **72**. It is smaller.”'),
        S('Jump back in 10s', seq(82, 52, -10, 10), '“82, **72, 62, 52**.”')], ('Count back in 10s from 57.', '47, 37, 27', '67, 77, 87'), use='base-ten blocks and a number line')], short='Count back in 10s')]

D['g1-count-in-3s'] = [Q('Count in 3s: 63, 66, 69, 72, 75, 78', '72, 75', [
    W('70, 71', 'Counted in 1s', 'Counted on in 1s from 69. But the numbers go up by 3 each time.', 'Look at the jump: 63 to 66 is 3.', [
        S('Find the jump', NL(62, 70, 1, j=[(63, 66, '+ 3'), (66, 69, '+ 3')]), '“63 to 66. How big is the jump? **3**.”'), S('Jump in 3s from 69', NL(68, 79, 1, j=[(69, 72, '+ 3'), (72, 75, '+ 3'), (75, 78, '+ 3')]), '“70, 71, **72**. Then 73, 74, **75**.”'),
        S('Read all the numbers', HC(63, 78, by=3, c=6, hi=[72, 75]), '“63, 66, 69, **72, 75**, 78.”')], ('Count in 3s: 33, 36, 39, ?, ?', '42, 45', '40, 41'), use=LINE),
    W('71, 73', 'Counted the start number', 'Said the first number again: 69, 70, 71. That is only 2 more, not 3.', 'Do not count 69. The first jump lands on 70.', [
        S('Touch 69', NL(68, 76, 1, m=[(69, 'start', 'b')]), '“We are on 69. I do not count it.”'), S('Count 3 jumps', NL(68, 76, 1, j=[(69, 70, '1'), (70, 71, '2'), (71, 72, '3')]), '“1, 2, 3 jumps: 70, 71, **72**.”'),
        S('Jump 3 more', NL(68, 79, 1, j=[(69, 72, '+ 3'), (72, 75, '+ 3'), (75, 78, '+ 3')]), '“69, **72, 75**, 78.”')], ('Count in 3s: 21, 24, 27, ?, ?', '30, 33', '29, 31'), use=LINE)], short='Count in 3s'),
    Q('Count back in 3s: 90, 87, 84, 81', '87, 84, 81', [
    W('89, 88, 87', 'Counted back in 1s', 'Took away 1 each time. Count back in 3s means 3 jumps back, then say the number.', '3 small jumps back, then say the number.', [
        S('Start at 90', NL(80, 91, 1, m=[(90, 'start', 'b')]), '“We are on 90. We go back.”'), S('Jump back 3', NL(80, 91, 1, j=[(90, 89, '1'), (89, 88, '2'), (88, 87, '3')]), '“89, 88, **87**. I say it out loud: **87**.”'),
        S('Do it again', NL(80, 91, 1, j=[(90, 87, '− 3'), (87, 84, '− 3'), (84, 81, '− 3')]), '“90, **87, 84, 81**.”')], ('Count back in 3s from 60.', '57, 54, 51', '59, 58, 57'), use=LINE),
    W('93, 96, 99', 'Counted on', 'Added 3 each time. Count back means the numbers get smaller.', 'Back means smaller. Take away 3.', [
        S('Say what back means', NL(80, 100, 1, big=10, m=[(90, 'start', 'b')]), '“We start at 90. Back is this way: **to the left**.”'), S('Take away 3', HC(81, 90, c=10, hi=[90, 87, 84, 81]), '“90 take away 3 is **87**. It is smaller.”'),
        S('Go on', NL(80, 91, 1, j=[(90, 87, '− 3'), (87, 84, '− 3'), (84, 81, '− 3')]), '“90, **87, 84, 81**.”')], ('Count back in 3s from 30.', '27, 24, 21', '33, 36, 39'), use=LINE)], short='Count back in 3s')]

D['g1-count-on-to-120'] = [Q('Count on: 96, 97, 98, 99, 100, 101', '98, 99, 100, 101', [
    W('200 after 100', 'Went to the next hundred', 'Said 100, then 200. But the next number is only 1 more.', '1 more than 100 is 101.', [
        S('Show 100', B(100), '“This is **100**.”'), S('Put 1 more', B(101, n={'o': 1}), '“100 and **1 more**. One hundred one: **101**.”'),
        S('Read the numbers', TB(['96', '97', '98'], ['99', '100', '101'], z=30, hi=[(0, 2), (1, None)]), '“96, 97, **98, 99, 100, 101**.”')], ('Which 3 numbers come after 99?', '100, 101, 102', '100, 200, 300'), use=BLOCKS),
    W('1001 after 100', 'Wrote 100, then 1', 'Said one hundred one and wrote what it sounds like: 100, then 1. It needs only 3 digits.', '1 hundred, 0 tens, 1 one: 101.', [
        S('Show 1 more than 100', B(101), '“1 hundred, no tens, 1 one.”'), S('Write 1 digit in each place', V(['1', '0', '1']), '“1 hundred, 0 tens, 1 one: **101**.”'),
        S('Read the numbers', TB(['96', '97', '98'], ['99', '100', '101'], z=30, hi=[(0, 2), (1, None)]), '“96, 97, **98, 99, 100, 101**.”')], ('Write the number after 103.', '104', '1004'), use=BLOCKS)], short='Count on from 96'),
    Q('11 tens and 3 ones: 113', '113', [
    W('1013', 'Wrote 10, then 13', 'Counted 100 and 13 more, but wrote 10 and 13 side by side. 113 has only 3 digits.', '100 and 13 is 113: 3 digits.', [
        S('Count the groups in 10s', straws(11, 3, 1, 6), '“10, 20, 30 ... 100, **110**. And 3 more.”'), S('10 tens make 1 hundred', B(113, n={'h': 1}), '“1 hundred, 1 ten and 3 ones.”'),
        S('Write 1 digit in each place', V(['1', '1', '3']), '“3 places, 3 digits. The number is **113**.”')], ('11 tens and 6 ones is', '116', '1016'), use='straws or blocks in 10s'),
    W('14', 'Counted a group as 1', 'Counted each group as 1 straw: **11 + 3 = 14**.', 'One group is 10 straws, not 1.', [
        S('Open 1 group', MM((straws(1, 0), '1 group'), (straws(0, 10), '10 straws')), '“How many straws are in 1 group? **10**.”'), S('Count the groups in 10s', straws(11, 0, 1, 6), '“10, 20, 30 ... 90, 100, **110**.”'),
        S('Count on the loose straws', L(113, (100, 110, '+ 10'), (110, 113, '+ 3')), '“110 ... 111, 112, **113**.”')], ('11 tens and 2 ones is', '112', '13'), use='straws or blocks in 10s')], short='Count the straws')]

# ================================================================ bonds and adding
def f1(a, b=0, **k): return F(a, b, n=1, **k)
D['g1-bonds-to-10'] = [Q('3 + 7 = 10', '7', [
    W('13', 'Added 3 and 10', 'Added the 2 numbers: **3 + 10 = 13**. But 10 is the whole, not a part.', '10 is all of it. Find the other part.', [
        S('Show the whole and the part', PW(10, 3, '?', hi='w'), '“10 is all of it. 3 is one part.”'), S('Put 3 in a ten frame', f1(3, num=1), '“Count the empty boxes: **7**.”'),
        S('Fill the frame', f1(3, 7), '“3 and 7 make 10. **3 + 7 = 10**”')], ('2 + ? = 10:', '8', '12'), use='a ten frame and counters'),
    W('8', 'Counted the 3 again', 'Counted 3, 4, 5, 6, 7, 8, 9, 10. That is 8 numbers, but we already have the 3.', 'Start with 4. We have 3 already.', [
        S('Show the 3', OB((3, 'c', 'b'), z=36), '“I have 3 already. I do not count it again.”'), S('Count on from 3', NL(0, 10, 1, j=[(i, i + 1, str(i - 2)) for i in range(3, 10)]), '“4, 5, 6, 7, 8, 9, 10. That is **7** jumps.”'),
        S('Check with a ten frame', f1(3, 7), '“3 blue, 7 yellow. **3 + 7 = 10**”')], ('5 + ? = 10:', '5', '6'), use='a ten frame and counters')]),
    Q('10 = 6 + 4', '6', [
    W('14', 'Added 10 and 4', 'Added the 2 numbers: **10 + 4 = 14**. But 10 comes first here, and it is the whole.', 'The 10 is the whole. 4 is one part.', [
        S('Show 10 in all', OB((10, 'c', 'b'), per=5), '“10 is the same as something and 4.”'), S('Cross out 4', OB((10, 'c', 'b', '', 4), per=5), '“4 is one part. How many are not crossed out? **6**.”'),
        S('Write the bond', PW(10, 6, 4), '“6 and 4 make 10. **10 = 6 + 4**”')], ('10 = ? + 1', '9', '11'), use='10 counters')])]

rek = lambda s=4: A(10, 10, s=s)
D['g1-bonds-to-100-tens'] = [Q('40 + 60 = 100', '60', [
    W('6', 'Wrote 6, not 60', 'Found **4 + 6 = 10** but forgot that these are tens. **40 + 6 = 46**, not 100.', '6 tens is 60.', [
        S('Count the first 4 rows', A(4, 10), '“Each row is 10 beads. 4 rows is **40**.”'), S('Count the other rows', A(6, 10), '“6 rows of 10: 10, 20, 30, 40, 50, **60**.”'),
        S('Put them together', PW(100, 40, 60), '“4 tens and 6 tens is 10 tens. **40 + 60 = 100**”')], ('70 + ? = 100:', '30', '3'), use='a bead frame or 10 tens'),
    W('140', 'Added 40 and 100', 'Added the 2 numbers: **40 + 100 = 140**. But 100 is the whole, not a part.', '100 is all the beads. 40 is one part.', [
        S('Show the whole', A(10, 10), '“10 rows of 10. All the beads are **100**.”'), S('Show the part', PW(100, 40, '?', hi='w'), '“100 is the whole. 40 is one part.”'),
        S('Count the other part', rek(), '“4 blue rows, 6 yellow rows. **40 + 60 = 100**”')], ('80 + ? = 100:', '20', '180'), use='a bead frame or 10 tens'),
    W('70', 'Counted 40 again', 'Counted 40, 50, 60, 70, 80, 90, 100. That is 7 numbers, but only 6 jumps.', 'Start at 40. The first jump lands on 50.', [
        S('Touch 40', NL(0, 100, 10, m=[(40, 'start', 'b')]), '“We have 40 already. I do not count it.”'), S('Count the jumps', NL(0, 100, 10, j=[(40 + 10 * i, 50 + 10 * i, str(i + 1)) for i in range(6)]), '“50, 60, 70, 80, 90, 100. That is **6** jumps of 10.”'),
        S('Check the rows', rek(), '“6 yellow rows is 60. **40 + 60 = 100**”')], ('50 + ? = 100:', '50', '60'), use='a number line in 10s')])]

D['g1-add-by-making-10'] = [Q('8 + 7 = 10 + 5 = 15', '15', [
    W('17', 'Added all of the 7', 'Made 10, then added all 7: **10 + 7 = 17**. But 2 of the 7 were used to make 10.', '2 are used. Only 5 are left.', [
        S('Make 8. Fill the frame', F(8, 2), '“8 needs **2** more to make 10.”'), S('Break apart the 7', PW(7, 2, 5), '“2 are used. **5** are left.”'),
        S('Put the 5', F(8, 7), '“10 and 5 more. **8 + 7 = 15**”')], ('8 + 6 =', '14', '16'), use=FRAMES),
    W('14', 'Counted the 8 again', 'Counted on but said 8 first: 8, 9, 10, 11, 12, 13, 14.', 'Start at 8. The first one is 9.', [
        S('Make 8', F(8), '“I have 8 already. I do not count it again.”'), S('The first one is 9', F(8, 1), '“1 more. Now I say **9**.”'),
        S('Put the other 6', F(8, 7), '“10, 11, 12, 13, 14, **15**.”')], ('9 + 5 =', '14', '13'), use=FRAMES)], short='8 + 7'),
    Q('9 + 6 = 10 + 5', '5', [
    W('6', 'Did not move 1', 'Made 9 into 10 but kept all 6: **10 + 6 = 16**. The 1 more came from the 6.', '1 moves from the 6 to the 9.', [
        S('Make 9 and 6', MM((f1(9), '9'), (f1(0, 6), '6'), v=1), '“9 needs **1** more to make 10.”'), S('Move 1 counter', MM((f1(9, 1), '10'), (f1(0, 5), '5'), v=1), '“1 moves. The 9 is now 10. The 6 is now **5**.”'),
        S('Write it', E('9 + 6', '= 10 + **5**'), '“Both are 15. **9 + 6 = 10 + 5**”')], ('9 + 4 is the same as 10 + ?', '3', '4'), use=FRAMES),
    W('15', 'Wrote the total', 'Found **9 + 6 = 15** and wrote 15. But the 10 is there already: **10 + 15 = 25**.', '15 is 10 and how many more?', [
        S('Show 15', F(9, 6), '“Yes, 9 and 6 is 15 in all.”'), S('Break apart the 15', PW(15, 10, '?'), '“10 is here already. What is the other part? **5**.”'),
        S('Check both sides', MM((F(9, 6), '9 + 6'), (F(10, 5), '10 + 5')), '“15 and 15. **9 + 6 = 10 + 5**”')], ('9 + 3 is the same as 10 + ?', '2', '12'), use=FRAMES)], short='9 + 6 and 10 + ?')]

D['g1-add-to-the-next-10'] = [Q('67 + 3 = 70', '3', [
    W('4', 'Counted the 67', 'Counted the marks 67, 68, 69, 70. That is 4 marks, but only 3 jumps.', 'Count the jumps, not the marks.', [
        S('Touch 67', NL(60, 70, 1, m=[(67, 'start', 'b')]), '“We are on 67. I do not count it.”'), S('Count the jumps', NL(60, 70, 1, j=[(66 + i, 67 + i, str(i)) for i in (1, 2, 3)]), '“68, 69, 70. That is 1, 2, **3** jumps.”'),
        S('Check with blocks', B((0, 6, 10), n={'o': 3}), '“7 ones and 3 ones make a ten. **67 + 3 = 70**”')], ('56 + ? = 60:', '4', '5'), use=LINE),
    W('2', 'Counted between', 'Counted only 68 and 69, the numbers between. The last jump to 70 was not counted.', 'Jump until you land on 70.', [
        S('Show where we stop', NL(60, 70, 1, m=[(67, 'start', 'b'), (70, 'stop', 'r')]), '“We stop **on** 70, not before it.”'), S('Count the jumps', NL(65, 70, 1, j=[(66 + i, 67 + i, str(i)) for i in (1, 2, 3)]), '“68, 69, **70**. That is 3 jumps.”'),
        S('Use a bond to 10', PW(10, 7, 3), '“7 and 3 make 10. So **67 + 3 = 70**”')], ('84 + ? = 90:', '6', '5'), use=LINE),
    W('7', 'Copied the ones', 'Wrote the 7 of 67. **67 + 7 = 74**. That goes past 70.', '7 needs 3 more to make 10.', [
        S('Look at the ones', B(67, n={'o': 7}), '“67 has 7 ones. How many more make 10?”'), S('Fill the ten frame', f1(7, 3), '“7 and **3** make 10.”'),
        S('Jump to 70', L(70, (67, 70, '+ 3')), '“3 more. **67 + 3 = 70**”')], ('38 + ? = 40:', '2', '8'), use='a ten frame and a number line')])]

D['g1-add-across-a-10'] = [Q('8 + 5 = 10 + 3 = 13', '13', [
    W('15', 'Added all of the 5', 'Made 10, then added all 5: **10 + 5 = 15**. But 2 of the 5 were used to make 10.', '2 are used. Only 3 are left.', [
        S('Hold 5 counters. Put 2', F(8, 2), '“The first frame is full. How many are in my hand? **3**.”'), S('Put the 3 that are left', F(8, 5), '“10 in this frame. **3** in the next.”'),
        S('Write it', E('10 + 3 = **13**'), '“The bond is 2. 3 are left. **8 + 5 = 13**”')], ('8 + 4 =', '12', '14'), use=FRAMES),
    W('12', 'Counted the 8 again', 'Counted on but said 8 first: 8, 9, 10, 11, 12.', 'Start at 8. Count the jumps.', [
        S('Make 8', F(8), '“We have 8 already. I do not count it again.”'), S('Count 5 jumps', NL(6, 14, 1, j=[(8 + i, 9 + i, str(i + 1)) for i in range(5)]), '“9, 10, 11, 12, **13**.”'),
        S('Check with the frames', F(8, 5), '“10 and 3 more. **8 + 5 = 13**”')], ('7 + 5 =', '12', '11'), use=FRAMES),
    W('10', 'Stopped at 10', 'Filled the first frame and stopped. Only 2 of the 5 counters were used.', 'We need to add all 5: 2 and then 3.', [
        S('Count what we used', F(8, 2), '“The frame is full. I used **2** of the 5.”'), S('Find what is left', PW(5, 2, 3), '“5 is 2 and **3**. 3 more to add.”'),
        S('Add the 3', L(13, (8, 10, '+ 2'), (10, 13, '+ 3')), '“10 and 3 more. **8 + 5 = 13**”')], ('7 + 6 =', '13', '10'), use=FRAMES)])]

D['g1-10-more-10-less'] = [Q('10 more than 13 is 23', '23', [
    W('14', 'Added 1, not 10', 'Added 1 one: **13 + 1 = 14**. 10 more is 1 more ten.', '10 more is 1 more ten.', [
        S('Make 13', B(13), '“1 ten and 3 ones.”'), S('Put 1 more ten', B(23, n={'t': 1}), '“10 more is 1 more **ten**. Now I have 2 tens.”'),
        S('Go down 1 row on the chart', HC(1, 30, hi=[13, 23]), '“13, then 10 more. **13 + 10 = 23**”')], ('10 more than 26 is', '36', '27'), use='base-ten blocks and a 100 chart')]),
    Q('10 less than 81 is 71', '71', [
    W('80', 'Took away 1, not 10', 'Took away 1 one: **81 − 1 = 80**. 10 less is 1 less ten.', 'Take away 1 ten. The ones stay.', [
        S('Make 81', B(81), '“8 tens and 1 one.”'), S('Take away 1 ten', B(81, x={'t': 1}), '“10 less: 1 **ten** goes. The 1 one stays.”'),
        S('Go up 1 row on the chart', HC(61, 90, hi=[81, 71]), '“81, then 10 less. **81 − 10 = 71**”')], ('10 less than 54 is', '44', '53'), use='base-ten blocks and a 100 chart'),
    W('91', 'Added 10', 'Found 10 more: **81 + 10 = 91**. Less means the number gets smaller.', 'Less means smaller. Take away.', [
        S('Say more and less', L(81, (81, 91, '10 more')), '“This is 10 **more**. We want 10 **less**.”'), S('Jump back 10', L(71, (81, 71, '10 less')), '“Less is back, to a smaller number: **71**.”'),
        S('Take away 1 ten', B(81, x={'t': 1}), '“7 tens and 1 one are left. **81 − 10 = 71**”')], ('10 less than 65 is', '55', '75'), use=BLOCKS)])]

D['g1-add-and-subtract-10s'] = [Q('24 + 20 = 44', '44', [
    W('26', 'Added 2 ones', 'Added 2 ones, not 2 tens: **24 + 2 = 26**.', '20 is 2 tens. Change the tens only.', tens2(24, 20, '+'), ('31 + 40 =', '71', '35'), use=BLOCKS)]),
    Q('57 − 20 = 37', '37', [
    W('55', 'Took 2 ones', 'Took away 2 ones, not 2 tens: **57 − 2 = 55**.', '20 is 2 tens. Change the tens only.', tens2(57, 20, M), ('68 − 30 =', '38', '65'), use=BLOCKS),
    W('77', 'Added', 'Added 2 tens: **57 + 20 = 77**. The sign is minus.', 'Circle the sign. Take away.', [
        S('Circle the sign', E(f'57 (({M})) 20'), '“What is this sign? Minus. We **take away**.”'), S('Take away 2 tens', B(57, x={'t': 2}), '“5 tens take away 2 tens is **3** tens.”'),
        S('Jump back to check', L(37, (57, 47, '− 10'), (47, 37, '− 10')), '“57, 47, **37**. The answer is smaller. **57 − 20 = 37**”')], ('46 − 10 =', '36', '56'), use=BLOCKS)])]

# ================================================================ shapes
D['g1-draw-2d-shapes'] = [Q('5 straight sides: a pentagon', 'pentagon', [
    W('hexagon', 'Mixed up 5 and 6 sides', 'Drew 5 sides but wrote the name for 6 sides. A pentagon has 5 sides. A hexagon has 6.', '5 sides: pentagon. 6 sides: hexagon.', [
        S('Count the sides', penta(), '“1, 2, 3, 4, **5** sides.”'), S('Compare the 2 shapes', SH(dict(t='pentagon', l='pentagon: 5', sides=1), dict(t='hexagon', c='y', l='hexagon: 6', sides=1)), '“5 sides: **pentagon**. 6 sides: hexagon.”'),
        S('Say the name', SH(dict(t='pentagon', l='pentagon', dots=1), z=120), '“5 sides and 5 corners. It is a **pentagon**.”')], ('Draw a shape with 6 straight sides. Name it.', 'hexagon', 'pentagon'), use='sticks or straws'),
    W('Drew 4 sides', 'Stopped 1 side too soon', 'Drew 4 sides and closed the shape. It needs 1 more side.', 'Count each side as you draw it.', [
        S('Count while you draw', penta(4), '“1, 2, 3, 4. I need 5. **1 more**.”'), S('Draw side 5', penta(), '“**5**. Now I am back at the start.”'),
        S('Compare 4 and 5 sides', SH(dict(t='square', c='y', l='4 sides', sides=1), dict(t='pentagon', l='5 sides', sides=1)), '“A square has 4 sides. A **pentagon** has 5.”')], ('Draw a shape with 6 straight sides. Count them.', '6 sides', '5 sides'), use='a ruler, sticks or straws'),
    W('Left a gap', 'Did not close the shape', 'Drew 5 lines, but the last line does not meet the first line. A shape has no gap.', 'The last side must touch the first side.', [
        S('Find the gap', penta(5, True), '“Can an ant walk out? Yes, here. It is **open**.”'), S('Close the gap', penta(), '“Start on the last corner. Stop on the first corner.”'),
        S('Color the inside', SH(dict(t='pentagon', c='y', l='pentagon'), z=120), '“It is closed. 5 straight sides. A **pentagon**.”')], ('Draw a triangle with 3 straight lines.', '3 sides, closed', '3 lines, a gap'), use='a ruler and a pencil')])]

TR = [[2, 2], [98, 47], [26, 98]]
D['g1-sort-2d-shapes'] = [Q('The shape with 3 sides is a triangle', 'triangle', [
    W('trapezoid', 'Did not know it when turned', 'The triangle is turned, so it does not look like the usual one. Any shape with 3 straight sides is a triangle.', 'Count the sides. 3 sides: triangle.', [
        S('Count the sides', SH(dict(p=TR, sides=1), z=150), '“1, 2, **3** straight sides.”'), S('Turn a triangle', SH('triangle', dict(t='triangle', rot=40, c='y'), dict(t='triangle', rot=90, c='g')), '“I turn it. Does it still have 3 sides? Yes. Still a **triangle**.”'),
        S('Compare with a trapezoid', SH(dict(p=TR, l='triangle: 3'), dict(t='trapezoid', c='y', l='trapezoid: 4')), '“A trapezoid has 4 sides. This one has 3. It is a **triangle**.”')], ('Draw a thin triangle that points down. Name it.', 'triangle', 'trapezoid'), use='a paper triangle'),
    W('square', 'Did not count the sides', 'Did not count the sides, or mixed up the 2 words. A square has 4 equal sides.', 'Square: 4 sides. Triangle: 3 sides.', [
        S('Touch each corner', SH(dict(p=TR, dots=1), z=150), '“1, 2, **3** corners.”'), S('Compare with a square', SH(dict(t='square', c='y', l='square: 4', sides=1), dict(p=TR, l='triangle: 3', sides=1)), '“A square has 4 sides. Our shape has **3**.”'),
        S('Say the name', SH(dict(p=TR, l='triangle'), z=130), '“3 sides and 3 corners. It is a **triangle**.”')], ('Draw a shape with 4 equal sides and 4 square corners.', 'square', 'triangle'), use='sticks or paper shapes')])]

D['g1-count-faces-on-3d-shapes'] = [Q('A rectangular prism has 6 faces', '6', [
    W('3', 'Counted the faces in view', 'Counted only the 3 faces in view. 3 more are hidden.', 'Turn the box. Count the hidden faces too.', [
        S('Count the faces we see', box3(TOP3), '“1, 2, 3. Are there more? Let us turn the box.”'), S('Open the box', net(), '“Now I see all of them: 1, 2, 3, 4, 5, **6**.”'),
        S('Count in pairs', TB(['top', 'bottom'], ['front', 'back'], ['left', 'right'], z=26), '“2, 4, **6**. The prism has 6 faces.”')], ('Show a cube. How many faces?', '6', '3'), use='a real box'),
    W('4', 'Left out 2 faces', 'Counted 4 around the box. Forgot the top and the bottom.', 'Count around, then top and bottom.', [
        S('Count around the box', TB(['front', 'right', 'back', 'left'], ['1', '2', '3', '4'], z=24), '“Front, right, back, left. That is 4.”'), S('Touch the top and the bottom', TB(['top', 'bottom'], ['5', '6'], z=30, hi=[(1, None)]), '“The top is 5. The bottom is **6**.”'),
        S('Open the box to check', net(), '“1, 2, 3, 4, 5, **6** faces.”')], ('Show a cube. How many faces?', '6', '4'), show=2, use='a real box and 6 stickers')], short='Rectangular prism'),
    Q('A cylinder has 2 faces', '2', [
    W('3', 'Counted the curved surface', 'Counted the curved part too. But a face is flat.', 'A face is flat. The curved part rolls.', [
        S('Lay the can down', cyl('', '', 'curved'), '“It rolls. This part is **curved**. It is not a face.”'), S('Look at each part', cyl('1', '2', 'not a face', roll=True), '“Flat, flat, curved. Only the **flat** parts are faces.”'),
        S('Count the flat faces', cyl('1', '2'), '“Top and bottom. A cylinder has **2** faces.”')], ('Show a cone. How many flat faces?', '1', '2'), use='a real can'),
    W('1', 'Forgot the bottom', 'Counted only the top circle, not the bottom one.', 'Pick it up. Look under it.', [
        S('Touch the top', cyl('1'), '“This is flat. 1 face. Is that all?”'), S('Pick it up. Look under it', cyl('1', '2'), '“Here is one more flat face: the **bottom**.”'),
        S('Draw around both', cyl('1', '2', 'curved', roll=True), '“2 circles. A cylinder has **2** faces.”')], ('Stand a cube on the table. How many faces?', '6', '5'), use='a real can')], short='Cylinder')]

D['g1-count-edges-on-3d-shapes'] = [Q('A triangular prism has 9 edges', '9', [
    W('6', 'Missed 3 edges', 'Counted only the edges of the 2 triangles: **3 + 3 = 6**. Or counted only the 6 lines that are not dashed.', '3 front, 3 back, 3 that join them.', [
        S('Count the front triangle', tprism([1, 2, 3]), '“1, 2, 3. The front triangle has **3** edges.”'), S('Count the back triangle', tprism([4, 5, 6], 4), '“4, 5, **6**. Some are hidden. I count them too.”'),
        S('Count the 3 that join them', tprism([7, 8, 9], 7), '“7, 8, **9**. A triangular prism has 9 edges.”')], ('Show a cube. How many edges?', '12', '8'), show=2, use='a straw or stick prism'),
    W('5', 'Counted the faces', 'Counted the 5 flat faces: 2 triangles and 3 rectangles. An edge is the line where 2 faces meet.', 'A face is flat. An edge is a line.', [
        S('Touch a face, then an edge', tprism([8]), '“This flat part is a **face**. This line is an **edge**.”'), S('Count the triangle edges', tprism([1, 2, 3, 4, 5, 6]), '“Front: 1, 2, 3. Back: 4, 5, 6.”'),
        S('Count the edges that join', tprism([7, 8, 9], 7), '“7, 8, **9**. It has 9 edges.”')], ('Show a cube. How many edges?', '12', '6'), show=0, use='a straw or stick prism')])]

D['g1-count-vertices-on-3d-shapes'] = [Q('A square-based pyramid has 5 vertices', '5', [
    W('4', 'Missed 1 vertex', 'Counted the 4 at the bottom and forgot the point at the top. Or did not count the hidden one at the back.', 'Count 4 at the bottom, then the top.', [
        S('Count the bottom', pyr('PQRS'), '“1, 2, 3, **4**. One is at the back.”'), S('Touch the top', pyr('T', 5), '“Here is one more point: **5**.”'),
        S('Count all of them', pyr('PQRST'), '“1, 2, 3, 4, 5. It has **5** vertices.”')], ('Show a pyramid with a triangle base. How many vertices?', '4', '3'), show=2, use='straws and clay balls'),
    W('8', 'Counted the edges', 'Counted the 8 lines. Lines are edges. A vertex is a point where the lines meet.', 'A vertex is a point, not a line.', [
        S('Touch 1 vertex', pyr('T'), '“This **point** is a vertex. The lines meet here.”'), S('Put a ball on each point', pyr('PQRS', 2), '“Bottom points: 2, 3, 4, 5.”'),
        S('Count all the points', pyr('TPQRS'), '“1 at the top, 4 at the bottom: **5** vertices.”')], ('Show a cube. How many vertices?', '8', '12'), use='straws and clay balls')])]

S3 = lambda **k: SH(dict(t='cube', l='A', **({'ring': 1} if k.get('r') == 'A' else {})), dict(t='prism', c='g', l='B'), dict(t='sphere', c='r', l='C', **({'ring': 1} if k.get('r') == 'C' else {})))
CURV = SH(dict(t='sphere', c='r', l='curved', ring=1), z=120)
D['g1-sort-3d-shapes'] = [Q('C is the odd one: a curved surface', 'C, the sphere', [
    W('A', 'Looked at the size', 'Picked the cube because it looks big. But size does not matter. The cube has flat faces, and so does B.', 'Ask: is it flat or curved?', [
        S('Compare A and B', SH(dict(t='cube', l='A: 6 flat'), dict(t='prism', c='g', l='B: 6 flat')), '“Both have flat faces. They go **together**.”'), S('Feel shape C', CURV, '“No flat face. It is **curved**. It rolls.”'),
        S('Circle the odd one', S3(r='C'), '“Only **C**, the sphere, has a curved surface.”')], ('Odd one out: a big cube, a small box, a small ball?', 'the ball', 'the big cube'), use='a cube, a box and a ball'),
    W('B', 'Looked at the length', 'Picked the prism because it is long and the cube is not. But both have 6 flat faces.', 'Long or short, the faces are flat.', [
        S('Touch the faces of B', box3(TOP3), '“Flat, flat, flat. All the faces of B are **flat**.”'), S('Slide or roll?', TB(['A', 'B', 'C'], ['slides', 'slides', 'rolls'], h=1, hi=[(1, 2)]), '“A slides. B slides. C **rolls**.”'),
        S('Circle the odd one', S3(r='C'), '“Only **C**, the sphere, has a curved surface.”')], ('Odd one out: a cube, a long box, a can?', 'the can', 'the long box'), use='a cube, a box and a ball'),
    W('C, it is red', 'Right shape, wrong reason', 'C is right. But color is not a reason. We sort by the faces: flat or curved.', 'If all were blue, C is still the odd one.', [
        S('Make them all blue', SH(dict(t='cube', l='A'), dict(t='prism', l='B'), dict(t='sphere', l='C')), '“Now the color is the same. Which one is odd?”'), S('Feel each shape', TB(['A', 'B', 'C'], ['flat', 'flat', 'curved'], h=1, hi=[(1, 2)]), '“Flat. Flat. **Curved**.”'),
        S('Say the reason', CURV, '“C is the only one with a **curved surface**.”')], ('Odd one out: a cube, a cone, a box? Why?', 'cone, it is curved', 'cone, the color'), use='a cube, a box and a ball')])]

SORT = SH(dict(t='triangle', c='g', l='A: 2D'), dict(t='circle', l='C: 2D'), dict(t='cylinder', c='o', l='B: 3D'), dict(t='cube', c='r', l='D: 3D'), per=2, z=58)
D['g1-recognise-2d-and-3d-shapes'] = [Q('A cube is a 3D shape', 'True', [
    W('False', 'Looked at the squares', 'Saw squares, and a square is 2D. But the squares are only the faces of the cube.', 'We can hold a cube. It is solid: 3D.', [
        S('Show a square and a cube', SH(dict(t='square', l='flat'), dict(t='cube', l='solid')), '“A square is flat. A cube is **solid**.”'), S('Hold the cube', SH('cube', z=140), '“I can hold it and turn it. It is **3D**.”'),
        S('Look at its faces', SH(dict(t='cube', l='3D'), dict(t='square', l='1 face')), '“The square is 1 face of the cube. A cube is 3D: **True**.”')], ('Show a tissue box. Is it 2D or 3D?', '3D', '2D'), use='a cube and a paper square')], short='A cube is 3D'),
    Q('2D: A and C. 3D: B and D', '2D: A, C. 3D: B, D', [
    W('C in 3D', 'Called the circle a ball', 'Thought that the circle is a ball. A circle is flat. A ball is a sphere.', 'A circle is flat. A sphere is a ball.', [
        S('Compare the 2 shapes', SH(dict(t='circle', l='circle'), dict(t='sphere', l='sphere')), '“This is flat, like a drawing. This is a **ball**.”'), S('Hold a paper circle', SH(dict(t='circle', l='C: flat'), z=130), '“It lies flat on the table. It is **2D**.”'),
        S('Put C with the flat shapes', SORT, '“2D: **A and C**. 3D: B and D.”')], ('Draw a square. Is it 2D or 3D?', '2D', '3D'), use='a ball and a paper circle'),
    W('B in 2D', 'Saw only the circle on top', 'Saw the round top of the cylinder and thought it is a circle. A cylinder is solid, like a can.', 'A cylinder is a can. We can hold it: 3D.', [
        S('Hold up a can', SH(dict(t='cylinder', c='o', l='B: cylinder'), z=130), '“I can hold it. It is **solid**.”'), S('Find the circle on it', cyl('face'), '“The top is a circle. But it is only **1 part** of the shape.”'),
        S('Put B with the solid shapes', SORT, '“2D: A and C. 3D: **B and D**.”')], ('Show a cone. Is it 2D or 3D?', '3D', '2D'), use='a real can')], short='Sort the shapes')]

T1, T2 = [[12, 12], [12, 88], [88, 88]], [[12, 12], [88, 12], [88, 88]]
def joined(num=False):
    s = f"<path d='M12 12V158H158Z' fill='#F2B8CC' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/><path d='M12 12H158V158Z' fill='{YEL}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
    if num: s += ''.join(tag(x, y, n) for x, y, n in ((85, 13, 1), (157, 85, 2), (85, 157, 3), (13, 85, 4)))
    return SV(170, 170, s)
TWO = SH(dict(p=T1, c='r'), dict(p=T2, c='y'))
D['g1-compose-and-recompose-shapes'] = [Q('2 triangles make a square', 'square', [
    W('circle', 'Did not see the straight sides', 'Did not see the 4 straight sides of the new shape. A circle has no straight sides.', 'Put them together. Count the sides.', [
        S('Slide the 2 triangles', TWO, '“The 2 long sides go together.”'), S('Count the sides outside', joined(True), '“1, 2, 3, **4** straight sides.”'),
        S('Compare with a circle', SH(dict(t='square', l='4 sides'), dict(t='circle', c='y', l='no sides')), '“A circle has no straight sides. We made a **square**.”')], ('Put 4 small squares together, 2 on 2. Square or circle?', 'square', 'circle'), use='2 paper triangles'),
    W('triangle', 'Named the parts', 'Named the 2 pieces, not the new shape they make together.', 'Look at the outside of the new shape.', [
        S('Name the parts', TWO, '“These are the parts: 2 **triangles**.”'), S('Put them together', joined(), '“Now it is 1 new shape. Look around the outside.”'),
        S('Name the new shape', SH(dict(t='square', l='square', sides=1), z=130), '“4 equal sides, 4 corners. The new shape is a **square**.”')], ('Put 2 equal squares side by side. What shape is it now?', 'rectangle', 'square'), use='2 paper triangles')])]

half = lambda *r, n=1, **k: SH(*[dict(t='semicircle', c='y', rot=a, l=str(i + n)) if a is not None else dict(t='?', l=str(i + n)) for i, a in enumerate(r)], z=70, **k)
UP, LEFT, DOWN, RIGHT = 0, -90, 180, 90
def qturn(q=1):
    """The half circle before (gray) and after q quarter turns counterclockwise, with an arrow."""
    c = 90; g = lambda a, f: f"<path transform='rotate({a} {c} {c})' d='M34 {c}A56 56 0 0 1 146 {c}Z' fill='{f}' stroke='{INK}' stroke-width='3'/>"
    s = g(0, '#EAE6DF') + g(-90 * q, YEL) if q > 1 else g(0, '#EAE6DF') + f"<g opacity='.9'>{g(-90, YEL)}</g>"
    ar = "M90 14A76 76 0 0 0 14 82" if q == 1 else "M90 14A76 76 0 0 0 86 166"
    hd = "M13 94L4 78L24 78Z" if q == 1 else "M98 167L82 176L83 156Z"
    return SV(180, 180, s + f"<path d='{ar}' fill='none' stroke='{RED}' stroke-width='5'/><path d='{hd}' fill='{RED}'/><circle cx='{c}' cy='{c}' r='5' fill='{INK}'/>")
D['g1-shape-patterns-with-turns'] = [Q('It makes a quarter turn each time', 'quarter', [
    W('half', 'Counted 2 turns', 'Looked from the 1st shape to the 3rd shape. That is 2 quarter turns, so half a turn.', 'Look from 1 shape to the next shape.', [
        S('Look at shapes 1 and 2', half(UP, LEFT), '“From shape 1 to shape 2: only **1** turn.”'), S('Turn a paper half circle', MM((qturn(1), 'quarter turn'), (qturn(2), 'half turn')), '“Up to left is a **quarter** turn. Up to down is a half turn.”'),
        S('Check the next pair', half(UP, LEFT, DOWN, RIGHT), '“1 quarter turn each time. The word is **quarter**.”')], ('An arrow points up, then left. Quarter turn or half turn?', 'quarter turn', 'half turn'), use='a paper half circle'),
    W('Drew the 1st shape', 'Started again too soon', 'Drew the half circle facing up again, like shape 1. That skips 1 quarter turn.', 'Turn the last shape one more time.', [
        S('Point to the last shape', half(UP, LEFT, DOWN, None), '“We turn **this** one, number 3. Not number 1.”'), S('Turn it a quarter turn', half(DOWN, RIGHT, n=3), '“Down, and 1 quarter turn more. Now the round side is on the **right**.”'),
        S('Draw the next shape', half(UP, LEFT, DOWN, RIGHT), '“Up, left, down, right. A **quarter** turn each time.”')], ('An arrow points up, left, down. Where does it point next?', 'right', 'up'), use='a paper half circle'),
    W('Drew the 2nd shape', 'Turned the wrong way', 'Turned the 3rd shape back, so it looks like shape 2. It must turn counterclockwise every time.', 'Counterclockwise: always the same way.', [
        S('Find the way it turns', MM((qturn(1), 'counterclockwise')), '“From up to left. This way is **counterclockwise**.”'), S('Turn shape 3 the same way', half(DOWN, RIGHT, n=3), '“The same way again: from down to **right**.”'),
        S('Draw the next shape', half(UP, LEFT, DOWN, RIGHT), '“Number 4 is not like number 2. A **quarter** turn each time.”')], ('An arrow points left, down, right. Where does it point next?', 'up', 'down'), use='a paper half circle')])]

# ================================================================ parts, halves, fourths
D['g1-introduction-to-parts-and-whole'] = [Q('The whole is 7', '7', [
    W('4', 'Picked a part', 'Picked one of the parts. 4 and 3 are the parts. They make 7 together.', 'The whole is all of it.', [
        S('Show the 2 parts', OB((4, 'c', 'b'), (3, 'c', 'y')), '“4 is one part. 3 is one part.”'), S('Put them together', OB((7, 'c', 'b'), num=1), '“Now I have all of it: **7**.”'),
        S('Find it in the picture', PW(7, 4, 3, hi='w'), '“Both lines go to the whole. The whole is **7**.”')], ('Draw it: 9 on top, 5 and 4 under it. What is the whole?', '9', '5'), use='counters'),
    W('14', 'Added all 3 numbers', 'Added all the numbers: **7 + 4 + 3 = 14**. But the 7 is 4 and 3 together. It is there already.', 'The whole is in the picture already.', [
        S('Start with 7 counters', OB((7, 'c', 'b')), '“This is all we have: 7.”'), S('Break them into 2 parts', OB((4, 'c', 'b'), (3, 'c', 'y')), '“4 here, 3 here. Do we have more now? No. Still **7**.”'),
        S('Point to the whole', PW(7, 4, 3, hi='w'), '“4 and 3 make the whole. The whole is **7**.”')], ('Draw it: 6 on top, 4 and 2 under it. What is the whole?', '6', '12'), use='counters')])]

D['g1-equal-and-unequal-parts'] = [Q('1 line makes 2 equal parts', 'a line down the middle', [
    W('Drew near the edge', 'The parts are not equal', 'Made 2 parts, but one is big and one is small. Equal parts are the same size.', 'Fold it. The 2 parts must match.', [
        S('Look at the 2 parts', cutsq([(45, 10, 45, 160)], bad=True), '“One is small. One is big. **Not** equal.”'), S('Fold a paper square', cutsq([MID], shade=[(10, 10), (85, 10), (85, 160), (10, 160)]), '“I fold edge to edge. The 2 parts **match**.”'),
        S('Draw on the fold', MM((cutsq([MID]), ''), (cutsq([(10, 85, 160, 85)]), ''), (cutsq([(10, 10, 160, 160)]), '')), '“Down, across or corner to corner **in the middle**: 2 equal parts.”')], ('Draw a circle. Split it into 2 equal parts.', 'line in the middle', 'line near the edge'), use='a paper square'),
    W('Drew 2 lines', 'Made too many parts', 'Drew a line for each part. But 1 line is enough to make 2 parts. 2 lines that cross make 4 parts.', '1 cut makes 2 parts.', [
        S('Count the parts', cutsq([MID, (10, 85, 160, 85)], [(47, 58, 1), (123, 58, 2), (47, 134, 3), (123, 134, 4)]), '“2 lines: 1, 2, 3, **4** parts. Too many.”'), S('Fold 1 time, open it', cutsq([MID], [(47, 96, 1), (123, 96, 2)]), '“1 line: 1, 2. That is **2** parts.”'),
        S('Check that they match', cutsq([MID], shade=[(10, 10), (85, 10), (85, 160), (10, 160)]), '“**1** line down the middle. 2 equal parts.”')], ('Cut a paper strip into 2 equal parts. How many cuts?', '1 cut', '2 cuts'), use='a paper square')], short='Split the square'),
    Q('The 3 parts are unequal', 'unequal', [
    W('equal', 'Counted, did not compare', 'Saw 3 parts and said equal. Equal is not about how many. All the parts must be the same size.', 'Equal means the same size.', [
        S('Count the parts', barcut([50, 150, 100], '123'), '“3 parts. Are they the same **size**?”'), S('Compare the sizes', LB(('1', 50, 'b'), ('2', 150, 'y'), ('3', 100, 'g')), '“Small, big, middle. Not the same.”'),
        S('Show equal and unequal', MM((barcut([100, 100, 100]), 'equal'), (barcut([50, 150, 100]), 'unequal'), v=1), '“Our bar has different sizes. It is **unequal**.”')], ('Draw a bar with 1 small part and 1 big part. Equal?', 'unequal', 'equal'), use='paper strips')], short='Equal or unequal?')]

HALF = dict(shade=[(10, 10), (85, 10), (85, 160), (10, 160)])
D['g1-recognise-a-half'] = [Q('1 of 2 equal parts is 1/2', '1/2', [
    W('2/1', 'Swapped top and bottom', 'Wrote the 2 on top. The bottom says how many equal parts there are. The top says how many are shaded.', 'Bottom: all the parts. Top: shaded.', [
        S('Count all the parts', cutsq([MID], [(47, 96, 1), (123, 96, 2)]), '“**2** equal parts. The 2 goes at the bottom.”'), S('Count the shaded parts', cutsq([MID], **HALF), '“**1** part is shaded. The 1 goes on top.”'),
        S('Write the fraction', FR((1, 2, '1/2')), '“1 of 2 equal parts: **1/2**.”')], ('Fold a circle in 2 equal parts. Shade 1. Write the fraction.', '1/2', '2/1'), use='a paper square'),
    W('1/1', 'Left out the shaded part', 'Wrote 1 shaded and 1 not shaded. But the bottom number counts all the parts, shaded and not shaded.', 'The bottom counts all the parts: 2.', [
        S('Look at the 2 parts', cutsq([MID], [(47, 96, 1), (123, 96, 2)], **HALF), '“1 is shaded, 1 is not. **2** parts in all.”'), S('Write the bottom number', TB(['shaded', '1'], ['all the parts', '2'], z=24, hi=[(1, None)]), '“The bottom counts **all** the parts: 2.”'),
        S('Write the fraction', FC((1, 2, '1/2')), '“1 of 2 equal parts, on any shape: **1/2**.”')], ('Fold a strip in 2 equal parts. Shade 1. Write the fraction.', '1/2', '1/1'), use='a paper square')])]

D['g1-find-a-half'] = [Q('1/2 of 14 = 7', '7', [
    W('12', 'Took away 2', 'Took away 2: **14 − 2 = 12**. The 2 in 1/2 means 2 equal groups.', '1/2: share into 2 equal groups.', [
        S('Show 14', OB((14, 'c', 'y'), per=7), '“This is 14. Half means **2 equal groups**.”'), S('Share: 1 here, 1 here', G(7, 7, w=['7', '7']), '“1 for you, 1 for you ... until all 14 are gone.”'),
        S('Count 1 group', OB((7, 'c', 'b'), (7, 'c', 'w'), num=1), '“1 group is **7**. 1/2 of 14 = **7**”')], ('1/2 of 10 =', '5', '8'), use='14 counters and 2 circles'),
    W('28', 'Doubled', 'Made 2 groups of 14: **14 + 14 = 28**. Half is a part of 14, so it must be smaller.', '14 is all we have. Share it.', [
        S('Show the whole', BM([(14, '14')], [(7, '?'), (7, '?')]), '“14 is all of it. Half is **smaller**.”'), S('Share 14 into 2 groups', G(7, 7, w=['7', '7']), '“We share 14. We do not get 14 more.”'),
        S('Check', PW(14, 7, 7), '“7 and 7 make 14. 1/2 of 14 = **7**”')], ('1/2 of 8 =', '4', '16'), use='14 counters and 2 circles'),
    W('6', 'The groups were not equal', 'Shared 14 into 6 and 8, and counted the small group. The 2 groups must be the same.', 'Match the groups. Move 1 to make them equal.', [
        S('Compare the groups', G(6, 8, w=['6', '8']), '“6 and 8. Are they the same? **No**.”'), S('Move 1 counter', G(7, 7, w=['7', '7']), '“I move 1 from the 8 to the 6. Now 7 and 7.”'),
        S('Match them', OB((7, 'c', 'b'), (7, 'c', 'y'), match=1), '“Each one has a friend. 1/2 of 14 = **7**”')], ('1/2 of 12 =', '6', '5'), use='14 counters and 2 circles')])]

D['g1-recognise-a-quarter'] = [Q('1 of 4 equal parts is 1/4', '1/4', [
    W('Colored 4 parts', 'Thinks a fourth is 4', 'Colored all 4 parts. That is the whole bar. 1 fourth is only 1 of the 4 equal parts.', '4 parts in all. Color only 1.', [
        S('Count the parts', FR((0, 4)), '“1, 2, 3, 4 equal parts. Each one is a **fourth**.”'), S('Color 1 part', FR((4, 4, 'all 4', 'y'), (1, 4, '1/4')), '“All 4 is the whole. **1 fourth** is 1 part.”'),
        S('Write the fraction', FR((1, 4, '1/4')), '“1 of 4 equal parts: **1/4**.”')], ('Fold a square into 4 equal parts. Color 1 fourth.', '1 part colored', '4 parts colored'), use='a paper strip'),
    W('1/3', 'Counted the white parts', 'Wrote 3 at the bottom, for the 3 parts that are not colored. The bottom counts all the parts.', 'The bottom counts all 4 parts.', [
        S('Count the colored part', FR((1, 4)), '“**1** part is colored. The 1 is on top.”'), S('Count all the parts', barcut([75] * 4, '1234', [FILL, '#fff', '#fff', '#fff']), '“1, 2, 3, **4**. I count the colored one too.”'),
        S('Write the fraction', FR((1, 4, '1/4')), '“1 of 4 equal parts: **1/4**.”')], ('A bar has 2 equal parts. 1 is colored. Write the fraction.', '1/2', '1/1'), use='a paper strip')])]

D['g1-find-a-quarter'] = [Q('1/4 of 24 = 6', '6', [
    W('12', 'Found half', 'Shared into 2 groups: 12 and 12. That is half. A fourth needs 4 equal groups.', '1/4: share into 4 equal groups.', [
        S('Compare half and a fourth', FR((1, 2, '1/2', 'y'), (1, 4, '1/4')), '“Half: 2 parts. A fourth: **4** parts. A fourth is smaller.”'), S('Share 24 into 4 groups', G(6, 6, 6, 6, w='6'), '“1 for each circle, again and again, until all 24 are gone.”'),
        S('Count 1 group', BM([(6, '6', 'b'), (6, '6'), (6, '6'), (6, '6')], top='24'), '“1 of the 4 groups is **6**. 1/4 of 24 = **6**”')], ('1/4 of 8 =', '2', '4'), use='24 counters and 4 circles'),
    W('20', 'Took away 4', 'Took away 4: **24 − 4 = 20**. The 4 in 1/4 means 4 equal groups.', '1/4 means 4 equal groups, not − 4.', [
        S('Draw 4 circles', G(0, 0, 0, 0), '“The 4 in 1/4 tells me: **4 groups**.”'), S('Share 24', G(6, 6, 6, 6, w='6'), '“Each circle gets the same. **6** in each.”'),
        S('Check the 4 groups', NL(0, 24, 6, j=[(i * 6, i * 6 + 6, '6') for i in range(4)]), '“6, 12, 18, 24. 1/4 of 24 = **6**”')], ('1/4 of 20 =', '5', '16'), use='24 counters and 4 circles'),
    W('4', 'Counted the groups', 'Wrote how many groups there are. The question asks how many are in 1 group.', 'Count inside 1 circle, not the circles.', [
        S('Show the 4 groups', G(6, 6, 6, 6), '“There are 4 groups. Now look **inside** 1 group.”'), S('Count inside 1 group', OB((6, 'c', 'y'), num=1), '“1, 2, 3, 4, 5, **6** in this group.”'),
        S('Write the answer', BM([(6, '6', 'b'), (6, '6'), (6, '6'), (6, '6')], top='24'), '“1 group is 6. 1/4 of 24 = **6**”')], ('1/4 of 12 =', '3', '4'), use='24 counters and 4 circles')])]

B3 = lambda a, b, t: BM([(1, '5', 'b'), (1, a), (1, b)], top=t)
D['g1-find-the-whole'] = [Q('1/3 of 15 = 5', '15', [
    W('5', 'Gave the part', 'Wrote the 5 again. But 5 is only 1 of the 3 parts. The whole is all 3 parts.', '5 is 1 part. Find all 3 parts.', [
        S('Point to 1 part', B3('?', '?', '?'), '“This part is 5. Is it all of the bar? **No**.”'), S('Put 5 in every part', G(5, 5, 5, w='5'), '“The parts are equal. So each part is **5**.”'),
        S('Count the whole', B3('5', '5', '15'), '“5, 10, **15**. The whole is 15.”')], ('1/3 of a number is 2. What is the number?', '6', '2'), use='a bar and counters'),
    W('8', 'Added 5 and 3', 'Added the 2 numbers: **5 + 3 = 8**. The 3 in 1/3 means 3 equal parts of 5.', '3 parts, and each part is 5.', [
        S('Count the parts', B3('?', '?', '?'), '“How many parts? **3**. How much is 1 part? 5.”'), S('Put 5 in every part', G(5, 5, 5, w='5'), '“3 groups of 5.”'),
        S('Count in 5s', NL(0, 15, 5, j=[(0, 5, '5'), (5, 10, '5'), (10, 15, '5')]), '“5, 10, **15**. 1/3 of **15** is 5.”')], ('1/3 of a number is 4. What is the number?', '12', '7'), use='a bar and counters'),
    W('10', 'Counted only 2 parts', 'Put 5 in the 2 empty parts: **5 + 5 = 10**. The first 5 was not counted.', 'Count all 3 parts, the first one too.', [
        S('Look at the empty parts', B3('5', '5', '?'), '“I put 5 in each empty part. Is 10 the whole?”'), S('Count all 3 parts', G(5, 5, 5, w=['5', '10', '15']), '“Start with the first part: 5, 10, **15**.”'),
        S('Write the whole', B3('5', '5', '15'), '“3 parts of 5. The whole is **15**.”')], ('1/3 of a number is 3. What is the number?', '9', '6'), use='a bar and counters')])]

NUM3 = MM((FC((0, 3)), '3 equal parts'))
D['g1-unit-fractions'] = [Q('1 of 3 equal parts is 1/3', '1/3', [
    W('3/1', 'Swapped top and bottom', 'Wrote the 3 on top. The bottom says how many equal parts there are. The top says how many are shaded.', 'Bottom: all the parts. Top: shaded.', [
        S('Count all the parts', NUM3, '“1, 2, 3 equal parts. The **3** goes at the bottom.”'), S('Count the shaded part', MM((FC((1, 3)), '1 shaded')), '“**1** part is shaded. The 1 goes on top.”'),
        S('Write the fraction', FC((1, 3, '1/3')), '“1 of 3 equal parts: **1/3**.”')], ('Draw 4 equal parts. Shade 1. Write the fraction.', '1/4', '4/1'), use='a paper circle in 3 parts'),
    W('1/2', 'Counted the white parts', 'Wrote 2 at the bottom, for the 2 parts that are not shaded. The bottom counts all the parts.', 'The bottom counts all 3 parts.', [
        S('Count all the parts', barcut([90] * 3, '123', [FILL, '#fff', '#fff']), '“1, 2, **3**. I count the shaded one too.”'), S('Compare 1/2 and 1/3', FC((1, 2, '1/2', 'y'), (1, 3, '1/3')), '“1/2 has 2 parts in all. Ours has **3**.”'),
        S('Write the fraction', FR((1, 3, '1/3')), '“1 of 3 equal parts: **1/3**.”')], ('Draw 4 equal parts. Shade 1. Write the fraction.', '1/4', '1/3'), use='a paper circle in 3 parts')])]

D['g1-recognise-three-quarters'] = [Q('3 of 4 equal parts is 3/4', '3/4', [
    W('4/3', 'Swapped top and bottom', 'Wrote the 4 on top. The bottom says how many equal parts there are. The top says how many are colored.', 'Bottom: all the parts. Top: colored.', [
        S('Count all the parts', MM((FC((0, 4)), '4 equal parts')), '“1, 2, 3, 4 equal parts. The **4** goes at the bottom.”'), S('Count the colored parts', MM((FC((3, 4)), '3 colored')), '“1, 2, **3** colored. The 3 goes on top.”'),
        S('Write the fraction', FC((3, 4, '3/4')), '“3 of 4 equal parts: **3/4**.”')], ('Draw 3 equal parts. Color 2. Write the fraction.', '2/3', '3/2'), use='a paper circle in 4 parts'),
    W('3/1', 'Counted the white part', 'Wrote 1 at the bottom, for the 1 part that is not colored. The bottom counts all the parts.', 'The bottom counts all 4 parts.', [
        S('Count the colored parts', FR((3, 4)), '“1, 2, **3** colored. The 3 is on top.”'), S('Count all the parts', barcut([75] * 4, '1234', [FILL] * 3 + ['#fff']), '“1, 2, 3, **4**. I count the white one too.”'),
        S('Write the fraction', FC((3, 4, '3/4')), '“3 of 4 equal parts: **3/4**.”')], ('Draw 3 equal parts. Color 2. Write the fraction.', '2/3', '2/1'), use='a paper circle in 4 parts'),
    W('Colored 1 part', 'Colored 1 fourth', 'Colored 1 of the 4 parts. That is 1/4. Three fourths is 3 parts.', 'Three fourths: 3 parts.', [
        S('Show 1 fourth', FC((1, 4, '1/4')), '“1 part is **1** fourth. I need **three** fourths.”'), S('Color and count', FC((1, 4, '1/4'), (2, 4, '2/4'), (3, 4, '3/4')), '“1 fourth, 2 fourths, **3** fourths.”'),
        S('Write the fraction', FR((3, 4, '3/4')), '“3 of 4 equal parts, on any shape: **3/4**.”')], ('Draw 3 equal parts. Color two thirds.', '2 parts colored', '1 part colored'), use='a paper circle in 4 parts')])]

# ================================================================ length
D['g1-measure-in-centimetres'] = [Q('The marker is 9 cubes long', '9', [
    W('10', 'Counted the lines', 'Counted the lines between the cubes and at the ends: 10 lines. But there are only 9 cubes.', 'Touch the cubes, not the lines.', [
        S('Touch 1 cube', train(9, 1, 1, 1), '“This is **1** cube. I touch the middle of it.”'), S('Count each cube', train(9, 1, 9, 1), '“1, 2, 3, 4, 5, 6, 7, 8, **9**.”'),
        S('Take the cubes apart', OB((9, 'cube', 'g'), num=1, z=28), '“One number for each cube. The marker is **9** cubes long.”')], ('Put a pencil next to 6 cubes in a row. How long is it?', '6 cubes', '7 cubes'), use=CUBES)], short='The marker'),
    Q('The line is 6 cubes long', '6', [
    W('8', 'Counted from cube 1', 'Counted all the cubes up to the end of the line. The first 2 cubes are not under the line.', 'Count only the cubes under the line.', [
        S('Find the start and the end', train(10, 3, 8), '“The line starts here and stops here.”'), S('Take away the cubes outside', OB((6, 'cube', 'g'), z=36), '“These cubes are under the line. The others go.”'),
        S('Count the cubes under it', train(10, 3, 8, 1), '“1, 2, 3, 4, 5, **6**. The line is 6 cubes long.”')], ('A line goes from cube 4 to cube 8. How many cubes long?', '5 cubes', '8 cubes'), show=2, use='cubes and a strip of paper'),
    W('9', 'Added the 3', 'Counted 6 cubes and added the 3 of cube 3: **3 + 6 = 9**. The 3 only tells where the line starts.', 'Say 1 at the first cube under the line.', [
        S('Point to cube 3', train(10, 3, 3), '“The line starts over this cube. I say **1** here, not 3.”'), S('Count on under the line', train(10, 3, 8, 1), '“1, 2, 3, 4, 5, **6**.”'),
        S('Slide the line to the start', train(10, 1, 6, 1), '“The line did not grow. It is still **6** cubes long.”')], ('A line starts over cube 3 and stops over cube 7. How long?', '5 cubes', '8 cubes'), use='cubes and a strip of paper')], short='The line over cube 3')]

LAB = LB(('A', 11, 'g', '11 cm'), ('B', 7, 'b', '7 cm'))
D['g1-compare-lengths-and-heights'] = [Q('11 cm > 7 cm', '>', [
    W('<', 'Turned the sign around', 'Often knows that A is longer but writes the sign the wrong way.', 'The open side is next to the longer one.', [
        S('Find the longer one', LAB, '“A is 11 cm. B is 7 cm. **A** is longer.”'), S('Put the open side next to A', E('11 cm ((>)) 7 cm'), '“2 ends next to 11. 1 point next to 7.”'),
        S('Read it on the line', NL(0, 12, 1, m=[(7, 'B', 'b'), (11, 'A', 'r')]), '“11 is greater than 7. **11 cm > 7 cm**”')], ('9 cm ? 4 cm', '>', '<'), use='2 strips and a ruler'),
    W('=', 'Looked only at the start', 'Saw that A and B both start at 0 and said they are the same. We must look where they stop.', 'Same start. Now look at the ends.', [
        S('Measure A', RL(12, (0, 11), w='A'), '“A starts at 0. It stops at **11**.”'), S('Measure B', RL(12, (0, 7), w='B'), '“B starts at 0. It stops at **7**.”'),
        S('Compare the ends', LAB, '“A goes past B. It is longer. **11 cm > 7 cm**”')], ('8 cm ? 5 cm', '>', '='), show=2, use='2 strips and a ruler')])]
