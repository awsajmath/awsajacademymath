"""Grade 3, third batch: decimals, angles, symmetry, money, 11 and 12 times-tables, 4-digit numbers, mixed numbers, coordinates, dividing by 10 and 100, line graphs."""
import math
from kit import *

D = {}
INK, RED, BLUE, FILL, YEL = '#1A1614', '#C62828', '#0D47A1', '#7A9AC2', '#F6C96A'
OTH = ['Ones', 'Tenths', 'Hundredths']


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE, an='middle'): return f"<text x='{x:g}' y='{y:g}' font-size='{z}' fill='{c}' text-anchor='{an}' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3, d=''): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def rect(x, y, w, h, f='#fff', k=2, c=INK): return f"<rect x='{x:g}' y='{y:g}' width='{w:g}' height='{h:g}' fill='{f}' stroke='{c}' stroke-width='{k}'/>"
def poly(P, f, c=INK, w=3, d=''): return "<path d='M" + 'L'.join(f'{x:g} {y:g}' for x, y in P) + f"Z' fill='{f}' stroke='{c}' stroke-width='{w}' stroke-linejoin='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'


def PC(heads, *rows, pt=None, hi=None, mv=0):
    """Place value chart. pt = the decimal point stands after this column. mv = every digit of row 1 moves this many places to the right (arrows; 1 row more: where they land)."""
    n = len(heads); W = 96 if max(map(len, heads)) > 6 else 76; gap = 34 if mv else 0; s = ''; Y = [36 + i * (50 + gap) for i in range(len(rows))]
    for j, h in enumerate(heads): s += rect(3 + j * W, 3, W, 33, '#FFF1C9' if hi == j else '#EAF1FB') + tx(3 + j * W + W / 2, 25, h, 16, INK)
    for r, y in zip(rows, Y):
        for j, d in enumerate(r): s += rect(3 + j * W, y, W, 50, '#FFF1C9' if hi == j else '#fff') + (tx(3 + j * W + W / 2, y + 37, d, 34, BLUE if hi == j or (mv and y != Y[0]) else INK) if d else '')
        if pt is not None: s += f"<circle cx='{3 + (pt + 1) * W}' cy='{y + 39}' r='6' fill='{INK}'/>"
    if mv:
        for j, d in enumerate(rows[0]):
            if d and 0 <= j + mv < n:
                x, u, y, v = 3 + j * W + W / 2, 3 + (j + mv) * W + W / 2, Y[0] + 48, Y[1] - 3; a = math.atan2(v - y, u - x); p = lambda t: (u + 13 * math.cos(a + t), v + 13 * math.sin(a + t))
                s += ln(x, y, u - 8 * math.cos(a), v - 8 * math.sin(a), RED, 4) + f"<path d='M{u:g} {v:g}L{p(2.7)[0]:.1f} {p(2.7)[1]:.1f}L{p(-2.7)[0]:.1f} {p(-2.7)[1]:.1f}Z' fill='{RED}'/>"
    return SV(n * W + 6, Y[-1] + 53, s)


def GZ(n, w='', m=0, tens=0):
    """A hundred grid, n squares blue and m yellow (down each column). tens = 10, 20, 30 ... over the first columns."""
    c = 15; t = 22 if tens else 3; s = ''.join(rect(3 + k // 10 * c, t + k % 10 * c, c, c, FILL if k < n else YEL if k < n + m else '#fff', 1) for k in range(100)) + rect(3, t, 150, 150, 'none', 3)
    s += ''.join(tx(3 + c / 2 + i * c, 15, (i + 1) * 10, 9.5) for i in range(tens)) + (tx(78, t + 178, w, 24, INK) if w else '')
    return SV(156, t + (188 if w else 154), s)


def Q4(k):
    """A hundred grid cut in 4 equal parts of 25 squares, k parts shaded."""
    c = 15; s = ''
    for r in range(10):
        for q in range(10): i = [0, 3, 1, 2][(r > 4) * 1 + (q > 4) * 2]; s += rect(3 + q * c, 3 + r * c, c, c, FILL if i < k else '#fff', .8)
    s += rect(3, 3, 150, 150, 'none', 3) + ln(78, 3, 78, 153, RED, 5) + ln(3, 78, 153, 78, RED, 5)
    for i, (x, y) in enumerate([(40, 50), (116, 50), (116, 125), (40, 125)]): s += f"<rect x='{x - 21}' y='{y - 23}' width='42' height='30' rx='6' fill='#fff' stroke='{INK}'/>" + tx(x, y, 25, 24, BLUE if i < k else INK)
    return SV(156, 156, s)


def FB(d, *parts, n=0, num=0):
    """Fraction bars in one row: FB(5, (9, 'b'), (3, 'y')) = 9 fifths blue, then 3 yellow. n = at least so many wholes. num = 1 counts the shaded parts."""
    C = {'b': FILL, 'y': YEL, 'w': '#fff'}; L = [C[c] for k, c in parts for _ in range(k)]; N = max(n, math.ceil(len(L) / d)); W = {1: 260, 2: 150, 3: 116}.get(N, 88); s = ''; k = 0
    for i in range(N):
        x = 3 + i * (W + 12)
        for j in range(d):
            s += rect(x + j * W / d, 3, W / d, 56, L[k] if k < len(L) else '#fff', 1.8); k += 1
            if num and k <= len(L): s += tx(x + (j + .5) * W / d, 38, k, min(20, W / d * .72), INK)
        s += rect(x, 3, W, 56, 'none', 3.5)
    return SV(N * (W + 12) - 6, 62, s)


def turn(q, start=0, letters=False, way=1, num=False):
    """A turn of q quarter turns clockwise (way = -1: the other way) from up or north (start = 1: from the right)."""
    c = 104; pt = lambda r, a: (c + r * math.sin(a * math.pi / 180), c - r * math.cos(a * math.pi / 180)); s = f"<circle cx='{c}' cy='{c}' r='70' fill='#fff' stroke='{INK}' stroke-width='3'/>"
    for i in range(q):
        a = (start + i * way) * 90; b = a + 90 * way; (x, y), (u, v) = pt(70, a), pt(70, b)
        s += f"<path d='M{c} {c}L{x:.1f} {y:.1f}A70 70 0 0 {1 if way > 0 else 0} {u:.1f} {v:.1f}Z' fill='{YEL if i % 2 else '#CBDDF2'}' stroke='{INK}' stroke-width='2.5'/>"
        if num: m = pt(44, (a + b) / 2); s += tx(m[0], m[1] + 10, i + 1, 28)
    a0 = start * 90; e = a0 + q * 90 * way; g = lambda r, a, w, col: ln(c, c, *pt(r, a), col, w); s += g(64, a0, 5, INK)
    if q:
        s += g(58, e, 7, RED); x, y = pt(68, e); p1, p2 = pt(50, e - 11), pt(50, e + 11); s += f"<path d='M{x:.1f} {y:.1f}L{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}Z' fill='{RED}'/>"
        w1, w2 = pt(84, a0 + 10 * way), pt(84, e - 14 * way); s += f"<path d='M{w1[0]:.1f} {w1[1]:.1f}A84 84 0 {1 if q > 2 else 0} {1 if way > 0 else 0} {w2[0]:.1f} {w2[1]:.1f}' fill='none' stroke='{BLUE}' stroke-width='5'/>"
        t, r1, r2 = pt(84, e - 3 * way), pt(93, e - 17 * way), pt(75, e - 17 * way); s += poly([t, r1, r2], BLUE, BLUE, 1)
    if letters: s += ''.join(tx(x, y, k, 26, RED if q and i == (start + q * way) % 4 else INK) for i, (x, y, k) in enumerate([(c, 14, 'N'), (208, 113, 'E'), (c, 218, 'S'), (2, 113, 'W')]))
    return SV(236, 238, f"<g transform='translate(14 14)'>{s}</g>") if letters else SV(192, 192, f"<g transform='translate(-8 -8)'>{s}</g>")


def ang(*r, mark=True):
    """Angles that open upward: ang((90, 'A', 80), (40, 'C', 80)) = (degrees, word, length of the lines)."""
    s = ''; x = 0; H = max(l * math.cos(d * math.pi / 360) for d, w, l in r) + 12
    for d, w, l in r:
        h = d * math.pi / 360; k = l * math.sin(h); W = max(k * 2 + 20, 50); cx = x + W / 2; u = l * math.cos(h); q = min(26, l * .5)
        if mark and d == 90: s += f"<path d='M{cx + 15:g} {H - 15:.1f}L{cx:g} {H - 30:.1f}L{cx - 15:g} {H - 15:.1f}' fill='none' stroke='{RED}' stroke-width='3.5'/>"
        elif mark: s += f"<path d='M{cx + q * math.sin(h):.1f} {H - q * math.cos(h):.1f}A{q:g} {q:g} 0 0 0 {cx - q * math.sin(h):.1f} {H - q * math.cos(h):.1f}' fill='none' stroke='{RED}' stroke-width='3.5'/>"
        s += f"<path d='M{cx - k:.1f} {H - u:.1f}L{cx:g} {H:.1f}L{cx + k:.1f} {H - u:.1f}' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'/>" + tx(cx, H + 28, w, 22, INK); x += W + 14
    return SV(x - 14, H + 38, s)


SHAPES = {'A': ([(5, 25), (95, 25), (95, 78), (5, 78)], '#FDE2C8'), 'B': ([(32, 8), (97, 92), (3, 92)], '#E2ECD8'), 'C': ([(50, 2), (84, 34), (50, 98), (16, 34)], '#D8F0EE'), 'D': ([(27, 24), (98, 24), (73, 78), (2, 78)], '#FDE2E2'),
          'heart': ([(50, 94)], '#E58A84')}
def fold(k, line=True, flip=True, w='', across=False):
    """A shape of the exit slide with an up and down fold line; flip = the left half folded over (dashed red)."""
    P, f = SHAPES[k]; s = poly(P, f, INK, 3); L = []
    for i, (x, y) in enumerate(P):
        u, v = P[(i + 1) % len(P)]
        if x <= 50: L.append((x, y))
        if (x < 50) != (u < 50) and 50 not in (x, u): L.append((50, y + (50 - x) / (u - x) * (v - y)))
    if across: return SV(150, 116, f"<g transform='translate(25 8)'>{s}" + poly([(50, 98), (84, 66), (75.5, 50), (24.5, 50), (16, 66)], 'none', RED, 3.5, '7 5') + ln(-14, 50, 114, 50, BLUE, 3.5, '3 7') + '</g>')
    if flip: s += poly([(100 - x, y) for x, y in L], 'none', RED, 3.5, '7 5')
    if line: s += ln(50, -6, 50, 106, BLUE, 3.5, '3 7')
    return SV(150, 142 if w else 116, f"<g transform='translate(25 8)'>{s}</g>" + (tx(75, 137, w, 20, INK) if w else ''))


SYL = [(0, 3), (1, 2), (2, 1), (3, 3)]
def sym(right=(), look=None, num=0, x=0):
    """The pattern of the exit slide: blue on the left, right = yellow squares (row, squares from the line). look = only this row is in color. num = squares counted from the line in that row. x = 1 a red cross on the yellow ones."""
    c = 34; s = ''.join(rect(4 + j * c, 14 + i * c, c, c, '#fff', 1, '#B9AF9F') for i in range(4) for j in range(8))
    s += ''.join(rect(4 + j * c, 14 + i * c, c, c, FILL if look is None or look == i else '#DDE6F1', 2) for i, j in SYL)
    for i, k in right:
        X, Y = 4 + (3 + k) * c, 14 + i * c; s += rect(X, Y, c, c, YEL, 2) + (ln(X + 5, Y + 5, X + c - 5, Y + c - 5, RED, 5) + ln(X + c - 5, Y + 5, X + 5, Y + c - 5, RED, 5) if x else '')
    if num:
        for k in range(1, num + 1): s += tx(4 + (4 - k) * c + c / 2, 14 + look * c + 25, k, 22, INK) + tx(4 + (3 + k) * c + c / 2, 14 + look * c + 25, k, 22, INK)
    return SV(280, 164, s + ln(4 + 4 * c, 4, 4 + 4 * c, 160, RED, 5, '9 8'))
MIRROR = [(0, 1), (1, 2), (2, 3), (3, 1)]

def TH(*rows, hi=None): return TB(['Th', 'H', 'T', 'O'], *rows, h=1, z=32, **({'hi': [(None, hi)]} if hi is not None else {}))


# ---------------------------------------------------------------- decimals
LAB = lambda *k: [(i / 10, f'{i / 10:g}') for i in k]
D['g3-tenths-on-a-number-line'] = [Q('After 1.2: 1.3, 1.4, 1.5', '1.3, 1.4, 1.5', [
    W('0.3, 0.4, 0.5', 'Forgot the 1 one', 'Counted the tenths but left out the 1 one. This line starts at **1**, not at 0.', 'Every number between 1 and 2 has 1 one.', [
        S('Look at the start', NL(1, 2, .1, t=LAB(10, 12, 20), m=[(1, 'start', 'r')]), '“Where does this line start? At **1**.”'),
        S('Show 1 and 3 tenths', FB(10, (10, 'b'), (3, 'y')), '“1 whole and 3 tenths. We write **1.3**.”'),
        S('Count on', NL(1.2, 1.6, .1, t=LAB(12, 13, 14, 15, 16), m=[(1.3, '1.3', 'r'), (1.4, '1.4', 'r'), (1.5, '1.5', 'r')]), '“1.2, **1.3, 1.4, 1.5**, 1.6.”')],
        ('A number line goes from 2 to 3. What comes after 2.6?', '2.7', '0.7'), use='a number line'),
    W('2.2, 3.2, 4.2', 'Changed the ones', 'Added 1 one each time, not 1 tenth: 1.2, 2.2, 3.2. But 2.2 is past the end of this line.', 'Each small jump is 1 tenth. Change the tenths.', [
        S('Find the size of a jump', NL(1, 1.5, .1, t=LAB(10, 11, 12), j=[(1, 1.1, ''), (1.1, 1.2, '')]), '“From 1.1 to 1.2. How much more? **1 tenth**.”'),
        S('Change the tenths only', PC(OTH[:2], ['1', '2'], ['1', '3'], pt=0, hi=1), '“The ones stay the same. 2 tenths, then **3 tenths**.”'),
        S('Count on', NL(1.2, 1.6, .1, t=LAB(12, 13, 14, 15, 16), m=[(1.3, '1.3', 'r'), (1.4, '1.4', 'r'), (1.5, '1.5', 'r')]), '“1.2, **1.3, 1.4, 1.5**, 1.6.”')],
        ('Count on in tenths: 2.4, 2.5, ?', '2.6', '3.5'), use='a number line'),
    W('13, 14, 15', 'Left out the point', 'Counted 13, 14, 15 tenths and left out the point. **13** is thirteen ones.', 'The point goes after the ones.', [
        S('Find the two ends', NL(1, 2, .1, t=LAB(10, 12, 20), m=[(1, '1', 'r'), (2, '2', 'r')]), '“Our numbers are between 1 and 2. Is 13 between 1 and 2?” (No)'),
        S('Put the point after the ones', PC(OTH[:2], ['1', '3'], pt=0), '“1 one and 3 tenths. The point is after the ones: **1.3**.”'),
        S('Read them all', NL(1.2, 1.6, .1, t=LAB(12, 13, 14, 15, 16), m=[(1.3, '1.3', 'r'), (1.4, '1.4', 'r'), (1.5, '1.5', 'r')]), '“One point three, one point four, one point five.”')],
        ('Write 2 ones and 6 tenths as a number.', '2.6', '26'), use='a place value chart')])]

D['g3-hundredths-as-fractions'] = [Q('7 of the 100 squares: 7/100', '7 hundredths', [
    W('7/10', 'Thinks 1 square is a tenth', 'Counted 7 squares and called each one a tenth. But a tenth is a whole column.', '1 column is a tenth. 1 square is a hundredth.', [
        S('Count all the squares', GZ(7, tens=10), '“10 in each column. 10, 20, 30 ... **100** squares.”'),
        S('Compare 1 tenth and 1 square', MM((GZ(10), '1/10'), (GZ(1), '1/100')), '“A column is 1 tenth. One small square is **1 hundredth**.”'),
        S('Name the shaded part', GZ(7, '7 of 100'), '“7 squares out of 100. **7/100**”')],
        ('A grid has 100 squares. 3 are shaded. What fraction?', '3/100', '3/10'), use='a hundred grid'),
    W('7/93', 'Shaded over not shaded', 'Put the white squares on the bottom: 100 − 7 = 93. The bottom number is **all** the squares.', 'The bottom number counts all the squares.', [
        S('Count all the squares', GZ(7, tens=10), '“Count the columns in tens. How many squares in all? **100**.”'),
        S('Write the bottom number', TB(['shaded', '7'], ['white', '93'], ['all', '100'], hi=[(2, None)]), '“7 and 93 make 100. The bottom is **all** of them.”'),
        S('Write the top number', GZ(7, '7 of 100'), '“7 are shaded. **7/100**”')],
        ('100 squares, 9 are shaded. What fraction is shaded?', '9/100', '9/91'), use='a hundred grid'),
    W('93/100', 'Counted the white squares', 'Counted the squares that are **not** shaded: 100 − 7 = 93.', 'Read the question. Count the shaded squares.', [
        S('Circle the word', E('What fraction is', '((shaded))?'), '“Which squares do we count? The **shaded** ones.”'),
        S('Count the shaded squares', GZ(7), '“Touch each blue square: 1, 2, 3, 4, 5, 6, **7**.”'),
        S('Write the fraction', GZ(7, '7 of 100'), '“7 shaded, 100 in all. **7/100**”')],
        ('100 squares, 5 are shaded. What fraction is shaded?', '5/100', '95/100'), use='a hundred grid')])]

D['g3-hundredths-as-decimals'] = [Q('82 hundredths = 0.82', '0.82', [
    W('8.2', 'Put the 8 in the ones', 'Wrote 8 ones and 2 tenths. But 82 hundredths is less than 1 whole.', '82 hundredths is less than 1. Write 0 ones.', [
        S('Show 82 hundredths', GZ(82, tens=8), '“Is the whole grid full? (No) It is **less than 1**.”'),
        S('Put the digits in the chart', PC(OTH, ['0', '8', '2'], pt=0, hi=0), '“0 ones. 8 full columns are 8 tenths. 2 more are 2 hundredths.”'),
        S('Read the number', GZ(82, '0.82'), '“82 hundredths is **0.82**.”')],
        ('Write 47 hundredths as a decimal.', '0.47', '4.7'), use='a hundred grid'),
    W('82', 'Wrote 82 ones', 'Wrote only the number 82. That is 82 whole ones, not 82 small parts of 1.', 'Hundredths are parts of 1. The number starts with 0.', [
        S('Show 1 hundredth', GZ(1, '1 hundredth'), '“1 small square is **1 hundredth** of the grid.”'),
        S('Show 82 of them', GZ(82, tens=8), '“82 small squares. The grid is not full. We have **0** ones.”'),
        S('Write it in the chart', PC(OTH, ['0', '8', '2'], pt=0), '“0 ones, 8 tenths, 2 hundredths. **0.82**”')],
        ('Write 35 hundredths as a decimal.', '0.35', '35'), use='a hundred grid')], short='82 hundredths'),
    Q('0.36 = 0.3 + 0.06', '0.3', [
    W('0.03', 'Put 3 in the hundredths', 'Wrote 3 hundredths. The 3 in 0.36 is in the tenths place.', 'The first place after the point is tenths.', [
        S('Shade 0.36', GZ(30, m=6), '“3 full columns and 6 more squares.”'),
        S('Find the place of the 3', PC(OTH, ['0', '3', '6'], pt=0, hi=1), '“The 3 is in the **tenths**. 3 tenths is 0.3.”'),
        S('Put the parts together', MM((GZ(30), '0.3'), (GZ(6), '0.06')), '“**0.36 = 0.3 + 0.06**”')],
        ('0.58 = ? + 0.08', '0.5', '0.05'), use='a hundred grid'),
    W('3', 'Wrote 3 ones', 'Read the 3 as 3 ones. But 0.36 has 0 ones, so no part can be 3.', 'The 3 is 3 tenths: 0.3.', [
        S('Shade 0.36', GZ(30, m=6), '“Is it more than 1 or less than 1? **Less than 1**.”'),
        S('Say each place', PC(OTH, ['0', '3', '6'], pt=0, hi=1), '“0 ones, **3 tenths**, 6 hundredths.”'),
        S('Break it apart', PW('0.36', '0.3', '0.06', hi=0), '“3 tenths is **0.3**. 6 hundredths is 0.06.”')],
        ('0.74 = ? + 0.04', '0.7', '7'), use='a hundred grid')], short='0.36 = ? + 0.06')]

D['g3-hundredths-on-a-place-value-chart'] = [Q('3 ones, 0 tenths, 8 hundredths = 3.08', '3.08', [
    W('3.8', 'Missed the empty tenths', 'Wrote 3 and 8 next to each other. Now the 8 is 8 tenths, not 8 hundredths.', 'No counters in the tenths: write 0.', [
        S('Look at the tenths', XT(0), '“How many counters are in the tenths? **None**.”'),
        S('Write a digit in every place', PC(OTH, ['3', '0', '8'], pt=0, hi=1), '“3 ones. **0** tenths. 8 hundredths.”'),
        S('Compare the two', MM((GZ(80), '0.8'), (GZ(8), '0.08')), '“8 hundredths is 0.08. The number is **3.08**.”')],
        ('Write 5 ones, 0 tenths and 2 hundredths as a number.', '5.02', '5.2'), use='a place value chart, counters'),
    W('308', 'Left out the point', 'Wrote the 3 digits but no point. **308** is 3 hundreds and 8 ones.', 'Put the point after the ones.', [
        S('Say the first place', XT(0), '“3 counters are in the **ones**. The number is a little more than 3.”'),
        S('Put the point after the ones', PC(OTH, ['3', '0', '8'], pt=0, hi=0), '“3 ones, then the **point**.”'),
        S('Read the number', E('3 + 0.08', '= **3.08**'), '“Three point zero eight.”')],
        ('Write 2 ones, 0 tenths and 6 hundredths as a number.', '2.06', '206'), use='a place value chart, counters')], short='Write the number'),
    Q('7 tenths and 4 hundredths = 74 hundredths', '74', [
    W('11', 'Added 7 and 4', 'Added the digits: **7 + 4 = 11**. But 7 tenths is 70 hundredths.', '1 tenth is 10 hundredths. Exchange first.', [
        S('Exchange 1 tenth', GZ(10, tens=1), '“1 tenth is a full column. It has **10 hundredths**.”'),
        S('Exchange 7 tenths', GZ(70, tens=7), '“10, 20, 30, 40, 50, 60, **70** hundredths.”'),
        S('Add the 4 hundredths', GZ(70, '70 + 4', m=4), '“70 and 4 more is **74** hundredths.”')],
        ('5 tenths and 3 hundredths = how many hundredths?', '53', '8'), use='a hundred grid'),
    W('47', 'Mixed up the places', 'Took the 4 as tenths and the 7 as hundredths: 40 + 7 = 47.', 'Match each number to its own word.', [
        S('Match number and word', TB(['7', 'tenths'], ['4', 'hundredths']), '“How many tenths? **7**. How many hundredths? **4**.”'),
        S('Put them in the chart', PC(OTH, ['0', '7', '4'], pt=0, hi=1), '“7 goes under tenths. 4 goes under hundredths.”'),
        S('Count the hundredths', GZ(70, '70 + 4', m=4), '“7 columns are 70. 4 more is **74** hundredths.”')],
        ('6 tenths and 2 hundredths = how many hundredths?', '62', '26'), use='a hundred grid')], short='7 tenths and 4 hundredths')]

D['g3-halves-and-quarters-as-decimals'] = [Q('1/2 = 0.5, 1/4 = 0.25, 3/4 = 0.75', '0.5, 0.25, 0.75', [
    W('0.4 for 1/4', 'Copied the bottom number', 'Copied the 4. But 0.4 is 4 tenths, and 1/4 is 1 of 4 equal parts.', 'Cut 100 squares into 4 equal parts.', [
        S('Cut 100 into 4 equal parts', Q4(0), '“100 squares in 4 equal parts. Each part has **25**.”'),
        S('Shade 1 part', Q4(1), '“1/4 is 25 hundredths. That is **0.25**.”'),
        S('Compare it with 0.4', MM((GZ(25), '0.25'), (GZ(40), '0.4')), '“0.4 is 40 squares. Too many. **1/4 = 0.25**”')],
        ('Write 2/4 as a decimal.', '0.5', '0.4'), use='a hundred grid'),
    W('0.34 for 3/4', 'Copied both numbers', 'Put the 3 and the 4 after the point. 0.34 is 34 squares, less than half of the grid.', '3/4 is 3 parts of 25 squares.', [
        S('Cut 100 into 4 equal parts', Q4(0), '“Each fourth has **25** squares.”'),
        S('Shade 3 parts', Q4(3), '“25, 50, **75**. 3 parts are 75 squares.”'),
        S('Write the decimal', E('3/4 = 75/100', '75/100 = **0.75**'), '“75 hundredths is **0.75**.”')],
        ('Write 1 1/4 as a decimal.', '1.25', '1.14'), use='a hundred grid')], short='Write as decimals'),
    Q('0.25 = 1/4', '1/4', [
    W('2/5', 'Used the digits 2 and 5', 'Used the digits 2 and 5 as top and bottom. But 0.25 is 25 hundredths.', 'Say the decimal in words first.', [
        S('Say it in words', PC(OTH, ['0', '2', '5'], pt=0), '“2 tenths and 5 hundredths. That is **25 hundredths**.”'),
        S('Shade 25 of 100', Q4(1), '“25 squares is 1 of 4 equal parts.”'),
        S('Write the fraction', E('0.25 = 25/100', '25/100 = **1/4**'), '“25 hundredths is the same as **1/4**.”')],
        ('Write 0.75 as a fraction.', '3/4 (or 75/100)', '7/5'), use='a hundred grid'),
    W('25/10', 'Used tenths', 'Wrote 25 tenths. There are 2 digits after the point, so the last digit is hundredths.', '2 digits after the point: hundredths.', [
        S('Name the last place', PC(OTH, ['0', '2', '5'], pt=0, hi=2), '“The 5 is in the **hundredths**. So we have 25 hundredths.”'),
        S('Shade 25 of 100', GZ(25, '25 of 100'), '“25 out of **100** squares. It is less than 1.”'),
        S('Find the simple name', Q4(1), '“It is 1 of 4 equal parts. **0.25 = 1/4**”')],
        ('Write 0.37 as a fraction.', '37/100', '37/10'), show=0, use='a hundred grid')], short='0.25 as a fraction')]

D['g3-compare-decimals'] = [Q('0.43 < 0.6, 7.04 < 7.09, 0.4 = 0.40', '<, <, =', [
    W('> for 0.43 and 0.6', 'Thinks more digits is more', 'Read 43 and 6 as whole numbers: 43 is bigger than 6. But 4 tenths is less than 6 tenths.', 'Compare the tenths first.', [
        S('Shade both', MM((GZ(43), '0.43'), (GZ(60), '0.6')), '“Which one has more blue? **0.6**.”'),
        S('Compare the tenths first', PC(OTH, ['0', '4', '3'], ['0', '6', ''], pt=0, hi=1), '“4 tenths and 6 tenths. 6 tenths is **more**.”'),
        S('Write the sign', E('0.43 (( < )) 0.6'), '“0.43 is less than 0.6.”')],
        ('Which is greater: 0.27 or 0.5?', '0.5', '0.27'), use='a hundred grid'),
    W('< for 0.4 and 0.40', 'Thinks 40 is more than 4', 'Read them as 4 and 40. But 4 tenths and 40 hundredths are the same amount.', 'A 0 at the end changes nothing.', [
        S('Shade both', MM((GZ(40), '0.4'), (GZ(40), '0.40')), '“4 full columns. 40 squares. **The same**.”'),
        S('Look at each place', PC(OTH, ['0', '4', ''], ['0', '4', '0'], pt=0, hi=2), '“4 tenths and 4 tenths. Then 0 hundredths: nothing more.”'),
        S('Write the sign', E('0.4 (( = )) 0.40'), '“0.4 is equal to 0.40.”')],
        ('Write <, > or = between 0.7 and 0.70.', '=', '<'), show=0, use='a hundred grid'),
    W('= for 7.04 and 7.09', 'Stopped at the tenths', 'Compared the ones and the tenths, 7.0 and 7.0, and did not look at the hundredths.', 'Same ones, same tenths: look at the hundredths.', [
        S('Compare the ones', PC(OTH, ['7', '0', '4'], ['7', '0', '9'], pt=0, hi=0), '“7 and 7. The same. Go on to the next place.”'),
        S('Go on to the hundredths', PC(OTH, ['7', '0', '4'], ['7', '0', '9'], pt=0, hi=2), '“0 tenths and 0 tenths. 4 hundredths and **9 hundredths**.”'),
        S('Check on a number line', NL(7, 7.1, .01, t=[(7, '7'), (7.1, '7.1')], m=[(7.04, '7.04'), (7.09, '7.09', 'r')]), '“7.04 comes first. **7.04 < 7.09**”')],
        ('Write <, > or = between 3.02 and 3.06.', '<', '='), use='a place value chart')])]

D['g3-order-decimals'] = [Q('3.56, 3.65, 5.63, 6.53 (ascending)', '3.56, 3.65, 5.63, 6.53', [
    W('Put 3.65 first', 'Looked at the last digit', 'Both have 3 ones. Then compared the last digits: 5 is less than 6.', 'Same ones? Compare the tenths.', [
        S('Find the smallest ones', PC(OTH, ['3', '6', '5'], ['3', '5', '6'], pt=0, hi=0), '“Two numbers have 3 ones. They come first.”'),
        S('Compare the tenths', PC(OTH, ['3', '6', '5'], ['3', '5', '6'], pt=0, hi=1), '“6 tenths and 5 tenths. **5 tenths** is less.”'),
        S('Write the order', E('**3.56**, 3.65,', '5.63, 6.53'), '“**3.56, 3.65, 5.63, 6.53**”')],
        ('Ascending order: is 4.71 or 4.17 first?', '4.17', '4.71'), use='a place value chart'),
    W('Put 6.53 first', 'Started with the greatest', 'Wrote them in descending order. Ascending goes up.', 'Ascending: start with the smallest.', [
        S('Show the word', LB(('1st', 3.56), ('2nd', 3.65), ('3rd', 5.63), ('4th', 6.53), up=1), '“**Ascending** goes up, like stairs. Small to big.”'),
        S('Find the smallest', TB(['3.65', '6.53'], ['3.56', '5.63'], hi=[(1, 0)]), '“Look at the ones, then the tenths. **3.56** is the smallest.”'),
        S('Go up', LB(('3.56', 3.56), ('3.65', 3.65), ('5.63', 5.63), ('6.53', 6.53)), '“**3.56, 3.65, 5.63, 6.53**. Each number is more.”')],
        ('Ascending order: is 5.1 or 2.3 first?', '2.3', '5.1'), show=0, use='number cards')], short='Ascending order'),
    Q('0.82, 0.8, 0.28 (descending)', '0.82, 0.8, 0.28', [
    W('Put 0.8 last', 'Thinks fewer digits is less', 'Thought 0.8 is the smallest: 8 is less than 28 and 82.', 'Compare the tenths first.', [
        S('Shade 0.8 and 0.28', MM((GZ(80), '0.8'), (GZ(28), '0.28')), '“Which one has more blue? **0.8**.”'),
        S('Compare the tenths', PC(OTH, ['0', '8', '2'], ['0', '8', '0'], ['0', '2', '8'], pt=0, hi=1), '“8 tenths, 8 tenths, 2 tenths. **0.28** is the smallest.”'),
        S('Write the order', E('0.82, 0.8, **0.28**'), '“Descending goes down. 0.28 is last.”')],
        ('Descending order: is 0.6 or 0.16 last?', '0.16', '0.6'), use='a hundred grid'),
    W('Put 0.8 first', 'Thinks fewer digits is more', 'Thought tenths are always more. But 0.82 has 8 tenths too.', '0.82 is 0.8 and 2 more hundredths.', [
        S('Shade 0.8', GZ(80, '0.8'), '“8 tenths. 80 small squares.”'),
        S('Shade 0.82', GZ(80, '0.82', m=2), '“8 tenths and **2 more** squares. 0.82 is greater than 0.8.”'),
        S('Write the order', E('**0.82**, 0.8, 0.28'), '“Start with the greatest: 0.82.”')],
        ('Descending order: is 0.53 or 0.5 first?', '0.53', '0.5'), use='a hundred grid')], short='Descending order')]

# ---------------------------------------------------------------- angles and symmetry
D['g3-understand-angles-as-turns'] = [Q('Up to left: a quarter turn counterclockwise', 'quarter, counter\u00adclockwise', [
    W('clockwise', 'Mixed up the directions', 'Named the other way. Clockwise goes up to right.', 'Think of the hands of a clock.', [
        S('Watch the long hand', CK((12, 15), hi='m', five=1), '“The long hand goes 12, 1, 2, 3. This way is **clockwise**.”'),
        S('Show both ways', MM((turn(1), 'clockwise'), (turn(1, way=-1), 'counterclockwise')), '“From up to the right: clockwise. To the left: the other way.”'),
        S('Name our turn', turn(1, way=-1), '“Up to left. A quarter turn **counterclockwise**.”')],
        ('From up to right, a quarter turn. Which way?', 'clockwise', 'the other way'), use='a paper clock, your arm'),
    W('three-quarter turn', 'Measured the long way', 'Measured the other side of the circle, not the arrow.', 'Follow the arrow.', [
        S('Cut the circle in quarters', FC((0, 4)), '“A whole turn has 4 quarter turns.”'),
        S('Compare the two sides', MM((turn(1, way=-1), '1 quarter'), (turn(3), '3 quarters')), '“Our arrow went the short way, to the left.”'),
        S('Count the quarters', turn(1, way=-1, num=True), '“1 part. It is a **quarter turn** counterclockwise.”')],
        ('Up to right, short way. How far?', '1 quarter', '3 quarters'), use='a paper circle folded in 4')], short='The arrow turned'),
    Q('Face north, make a half turn: face south', 'south', [
    W('east', 'Made a quarter turn', 'Turned 1 quarter. A half turn is **2** quarters.', 'A half turn is 2 quarter turns.', [
        S('Start at north', turn(0, letters=True), '“Stand up. Face the front of the room. That is north.”'),
        S('Make 1 quarter turn', turn(1, letters=True, num=True), '“1 quarter. Now I face east. **Not finished yet**.”'),
        S('Make 1 more quarter turn', turn(2, letters=True, num=True), '“2 quarters is a half turn. I face **south**.”')],
        ('I face west. Half turn. Which way now?', 'east', 'north'), show=2, use='room to stand and turn'),
    W('north', 'Made a whole turn', 'Turned back to the start: a whole turn.', 'Stop on the other side.', [
        S('Start at north', turn(0, letters=True), '“Stand up. Point to the front. That is north.”'),
        S('Stop at half', FC((2, 4, 'half'), (4, 4, 'whole')), '“A half turn is **2** of the 4 parts. Stop there.”'),
        S('Look at the opposite side', turn(2, letters=True), '“North, half turn, **south**. I face the opposite way.”')],
        ('I face east. Half turn. Which way now?', 'west', 'east'), show=2, use='room to stand and turn')], short='A half turn from north')]

ABC = AN((40, 'A'), (90, 'B'), (130, 'C'))
D['g3-identify-angles'] = [Q('A acute, B right, C obtuse', 'A acute, B right, C obtuse', [
    W('A obtuse, C acute', 'Mixed up the two words', 'Can see the angles, but changed the names. **Acute** is small. **Obtuse** is wide.', 'Acute: smaller than a square corner. Obtuse: wider.', [
        S('Start with the right angle', AN((90, 'right angle')), '“This is a square corner. We compare with it.”'),
        S('Give each word a picture', AN((40, 'acute'), (130, 'obtuse')), '“**Acute** is smaller. **Obtuse** is wider.” Show both with your arms.'),
        S('Name A, B and C', ABC, '“**A acute, B right, C obtuse.**”')],
        ('Open your arms very wide. What is this angle called?', 'obtuse', 'acute'), use='the corner of a piece of paper'),
    W('C right', 'Did not check the corner', 'Did not compare C with a square corner. C is wider than a right angle.', 'Put the corner of a paper on the angle.', [
        S('Take a square corner', AN((90, 'right angle')), '“The corner of a paper is a right angle.”'),
        S('Put the corner on C', AP(90, 40, w=['corner', '+']), '“The corner fits, and there is **more**. C is wider.”'),
        S('Name C', AN((90, 'right'), (130, 'obtuse')), '“C is wider than a right angle. **C is obtuse**.”')],
        ('Draw an angle a little wider than a square corner. Its name?', 'obtuse', 'right'), use='the corner of a piece of paper'),
    W('B acute', 'Did not see the square mark', 'Did not use the small square in the corner. It means: exactly a right angle.', 'A small square in the corner means right angle.', [
        S('Look at the corners', ABC, '“Two angles have a curved mark. **B** has a square mark.”'),
        S('Check with a paper corner', AN((90, 'fits')), '“The paper corner fits exactly. No space, nothing more.”'),
        S('Compare B with A', AN((40, 'acute'), (90, 'right')), '“A is smaller than the corner. **B is right**.”')],
        ('Look at the corner of a book. Acute, right or obtuse?', 'right', 'acute'), use='the corner of a piece of paper')])]

D['g3-lines-of-symmetry'] = [Q('A and C have a line of symmetry', 'A and C', [
    W('Circled D', 'Thinks a slanted shape folds', 'D has equal sides across from each other, but the two halves do not match when we fold it.', 'Fold it. Do the two halves match?', [
        S('Fold a shape that works', fold('A', w='A'), '“Fold on the line. The halves match. **Yes**.”'),
        S('Fold D', fold('D', w='D'), '“The corners do not land on each other. **No** match.”'),
        S('Name the shapes', MM((fold('A', flip=False), 'A'), (fold('C', flip=False), 'C')), '“Only **A and C** have a line of symmetry.”')],
        ('Cut out a slanted shape like D. Can you fold it so it matches?', 'no', 'yes'), use='paper shapes to fold'),
    W('Circled B', 'Thinks every triangle folds', 'Some triangles have a line of symmetry. B does not: its 3 sides have 3 different lengths.', 'Sides that match must be the same length.', [
        S('Look at the sides of B', fold('B', line=False, flip=False, w='B'), '“Is the left side as long as the right side?” (No)'),
        S('Fold B', fold('B', w='B'), '“One half sticks out. The halves do **not** match.”'),
        S('Name the shapes', MM((fold('A', flip=False), 'A'), (fold('C', flip=False), 'C')), '“Only **A and C** have a line of symmetry.”')],
        ('A triangle has 3 different sides. A line of symmetry?', 'no', 'yes'), use='paper shapes to fold'),
    W('Left out C', 'Folded C only one way', 'Folded C across, so top and bottom did not match. The line can go up and down too.', 'Try more than one fold.', [
        S('Fold C across', fold('C', across=True), '“Top and bottom do not match. Try another fold.”'),
        S('Fold C up and down', fold('C', w='C'), '“Left and right match. **Yes**, this is a line of symmetry.”'),
        S('Name the shapes', MM((fold('A', flip=False), 'A'), (fold('C', flip=False), 'C')), '“**A and C** have a line of symmetry.”')],
        ('Draw a heart. Does it have a line of symmetry?', 'yes', 'no'), use='paper shapes to fold')])]

# ---------------------------------------------------------------- money and times-tables
RD = ['Riyals', '10 dh', '1 dh']
D['g3-write-money-using-decimals'] = [Q('QR 6 and 30 dh = QR 6.30', 'QR 6.30', [
    W('QR 6.03', 'Put the 3 in the wrong place', 'Wrote 3 dirhams, not 30. The 3 is 3 tens of dirhams, so it comes first after the point.', '30 dh is 3 tens and 0 ones.', [
        S('Show the money', MO('5r', '1r', '10d', '10d', '10d'), '“6 riyals. 10, 20, **30** dirhams.”'),
        S('Put it in the chart', PC(RD, ['6', '3', '0'], pt=0, hi=1), '“**3** tens of dirhams. 0 more dirhams.”'),
        S('Write it', E('QR 6 and 30 dh', '= QR **6.30**'), '“Six riyals and thirty dirhams.”')],
        ('Write QR 8 and 50 dh as a decimal.', 'QR 8.50', 'QR 8.05'), use='play money'),
    W('QR 630', 'Left out the point', 'Wrote the digits with no point. QR 630 is six hundred thirty riyals.', 'The point is between riyals and dirhams.', [
        S('Show the money', MO('5r', '1r', '10d', '10d', '10d'), '“Is this more than 600 riyals?” (No) “It is a little more than 6.”'),
        S('Put the point after the riyals', PC(RD, ['6', '3', '0'], pt=0, hi=0), '“Riyals come first. Then the **point**. Then dirhams.”'),
        S('Write it', E('QR 6 and 30 dh', '= QR **6.30**'), '“Six riyals and thirty dirhams.”')],
        ('Write QR 4 and 25 dh as a decimal.', 'QR 4.25', 'QR 425'), use='play money')], short='QR 6 and 30 dh'),
    Q('QR 9 and 4 dh = QR 9.04', 'QR 9.04', [
    W('QR 9.4', 'Left out the 0', 'Wrote the 4 right after the point. That is 4 tenths of a riyal: 40 dirhams, not 4.', 'Dirhams need 2 places. Write 04.', [
        S('Show 4 dh and 40 dh', MM((MO('1d', '1d', '1d', '1d'), '4 dh'), (MO('10d', '10d', '10d', '10d'), '40 dh'), v=1), '“Are they the same?” (No) “We have only **4 dh**.”'),
        S('Put it in the chart', PC(RD, ['9', '0', '4'], pt=0, hi=1), '“No tens of dirhams, so write **0**. Then 4.”'),
        S('Write it', E('QR 9 and 4 dh', '= QR **9.04**'), '“Nine riyals and four dirhams.”')],
        ('Write QR 7 and 5 dh as a decimal.', 'QR 7.05', 'QR 7.5'), use='play money'),
    W('QR 9.40', 'Put the 0 at the end', 'Knew that there are 2 places, but filled the wrong one. QR 9.40 is 9 riyals and 40 dirhams.', '4 dh is 0 tens and 4 ones.', [
        S('Count the dirhams', MO('5r', '1r', '1r', '1r', '1r', '1d', '1d', '1d', '1d'), '“9 riyals. 1, 2, 3, **4** dirhams.”'),
        S('Put it in the chart', PC(RD, ['9', '0', '4'], pt=0, hi=2), '“The 4 is under **1 dh**. No tens: write 0.”'),
        S('Read it back', E('QR 9.40: 40 dh', 'QR **9.04**: 4 dh'), '“Four dirhams is zero four. **9.04**”')],
        ('Write QR 3 and 8 dh as a decimal.', 'QR 3.08', 'QR 3.80'), use='play money')], short='QR 9 and 4 dh')]

D['g3-11-times-table-and-division-facts'] = [Q('10 × 9 = 90, so 11 × 9 = 99', '90, 99', [
    W('90 for 11 × 9', 'Forgot 1 group of 9', 'Used **10 × 9 = 90** and stopped. 11 groups is 1 more group of 9.', '11 groups is 10 groups and 1 more.', [
        S('Make 10 rows of 9', A(10, 9), '“10 groups of 9 is **90**.”'),
        S('Add 1 more row', A(11, 9, s=10), '“11 groups is 10 groups and **1 more** group of 9.”'),
        S('Add the new 9', E('90 + 9 = **99**', '11 × 9 = **99**'), '“90 and 9 more is 99.”')],
        ('11 × 6 =', '66', '60'), use='counters'),
    W('91 for 11 × 9', 'Added 1, not 1 group', 'Added 1 to 90: **90 + 1 = 91**. But the extra row has 9 counters, not 1.', 'The new row has 9 in it.', [
        S('Make 10 rows of 9', A(10, 9), '“10 groups of 9 is **90**.”'),
        S('Count the new row', A(11, 9, s=10), '“How many in the yellow row? Not 1. **9**.”'),
        S('Add 9', E('90 **+ 9** = 99', '11 × 9 = **99**'), '“1 more group is 9 more. 99.”')],
        ('11 × 7 =', '77', '71'), use='counters')], short='Use 10 and 1'),
    Q('55 ÷ 11 = 5, 44 ÷ 11 = 4', '5, 4', [
    W('44 for 55 ÷ 11', 'Subtracted', 'Took 11 away one time: **55 − 11 = 44**. Divide asks: how many 11s are in 55?', 'Count how many 11s make 55.', [
        S('Circle the sign', E('55 ((÷)) 11'), '“Divide. How many groups of 11 are in 55?”'),
        S('Count in 11s', NL(0, 55, 11, j=[(11 * i, 11 * i + 11, str(i + 1)) for i in range(5)]), '“11, 22, 33, 44, 55. That is **5** jumps.”'),
        S('Check with rows', A(5, 11, lb=1), '“5 rows of 11 make 55. **55 ÷ 11 = 5**”')],
        ('33 ÷ 11 =', '3', '22'), use='counters'),
    W('6 for 55 ÷ 11', 'Counted the 0', 'Counted the numbers 0, 11, 22, 33, 44, 55. That is 6 numbers, but only 5 jumps.', 'Count the jumps, not the numbers.', [
        S('Start at 0', NL(0, 55, 11, m=[(0, 'start', 'r')]), '“0 is the start. We have no groups yet.”'),
        S('Count the jumps', NL(0, 55, 11, j=[(11 * i, 11 * i + 11, str(i + 1)) for i in range(5)]), '“The first jump lands on 11. 1, 2, 3, 4, **5**.”'),
        S('Check with rows', A(5, 11, lb=1), '“5 rows of 11 make 55. **55 ÷ 11 = 5**”')],
        ('66 ÷ 11 =', '6', '7'), use='a number line')], short='Divide by 11')]

D['g3-12-times-table-and-division-facts'] = [Q('5 × 7 = 35, 24 ÷ 8 = 3, 12 × 10 = 120, 90 ÷ 9 = 10', '35, 3, 120, 10', [
    W('22 for 12 × 10', 'Added', 'Added the two numbers: **12 + 10 = 22**.', '12 × 10 is 12 groups of 10.', [
        S('Circle the sign', E('12 ((×)) 10'), '“Times. 12 **groups** of 10.”'),
        S('Make 12 tens', B((0, 12, 0)), '“Count in tens: 10, 20, 30 ... Stop at the 12th ten.”'),
        S('Exchange 10 tens', B(120, n={'h': 1}), '“10 tens are 1 hundred. 2 tens more. **12 × 10 = 120**”')],
        ('9 × 10 =', '90', '19'), use=BLOCKS),
    W('1 for 90 ÷ 9', 'Divided only the 9', 'Did **9 ÷ 9 = 1** and forgot that the 9 is 9 tens.', '90 is 9 tens. Share the tens.', [
        S('Make 90', B(90), '“90 is **9 tens**.”'),
        S('Share into 9 groups', TB([f'group {i}' for i in (1, 2, 3)], [f'group {i}' for i in (4, 5, 6)], [f'group {i}' for i in (7, 8, 9)]), '“9 tens, 9 groups. Put 1 **ten** in each group.”'),
        S('Look at 1 group', B(10), '“1 ten is 10. **90 ÷ 9 = 10**”')],
        ('80 ÷ 8 =', '10', '1'), show=0, use=BLOCKS)], short='Multiply or divide'),
    Q('11 × 12 = 110 + 22 = 132', '132', [
    W('112', 'Added only 2', 'Did 11 × 10 = 110, then added 2. But each of the 11 rows has 2 more.', 'Every row has 2 more: 11 × 2 = 22.', [
        S('Make 11 rows of 10', A(11, 10), '“11 rows of 10 is **110**.”'),
        S('Put 2 more in every row', A(11, 12, s=10, by='c'), '“How many yellow? 11 rows of 2 is **22**, not 2.”'),
        S('Add the two parts', GM([10, 2], [' 11'], [['110', '22']]), '“110 + 22 = 132. **11 × 12 = 132**”')],
        ('Find 6 × 12. Break apart 12.', '72', '62'), use='counters or squared paper'),
    W('121', 'Added only one 11', 'Did 11 × 10 = 110 and added 11 one time. That is 11 × 11.', '12 is 10 and 2. Add two 11s.', [
        S('Break apart 12', PW(12, 10, 2, hi=1), '“12 is 10 and **2**.”'),
        S('Count the yellow columns', A(11, 12, s=10, by='c'), '“2 yellow columns, 11 in each. 11 + 11 = **22**.”'),
        S('Add the two parts', GM([10, 2], [' 11'], [['110', '22']]), '“110 + 22 = 132. **11 × 12 = 132**”')],
        ('Find 7 × 12. Break apart 12.', '84', '77'), use='counters or squared paper')], short='11 × 12')]

# ---------------------------------------------------------------- 4-digit numbers
D['g3-add-and-subtract-1s-10s-100s-and-1000s'] = [Q('3,825 + 400 = 4,225', '4,225', [
    W('3,225', 'Lost the new thousand', 'Added 8 + 4 = 12 hundreds, wrote the 2 and forgot 1 new thousand.', '12 hundreds is 1 thousand, 2 hundreds.', [
        S('Add the hundreds', TH(['3', '8', '2', '5'], ['', '+ 4', '', ''], hi=1), '“8 hundreds + 4 hundreds = **12 hundreds**.”'),
        S('Exchange 10 hundreds', TH(['3', '12', '2', '5'], ['4', '2', '2', '5'], hi=0), '“10 hundreds make 1 new thousand. 3 thousands, now **4**.”'),
        S('Check with jumps', L(4225, (3825, 4025, '+ 200'), (4025, 4225, '+ 200')), '“We pass 4,000. **3,825 + 400 = 4,225**”')],
        ('2,730 + 500 =', '3,230', '2,230'), use='a place value chart, counters'),
    W('3,865', 'Added 4 tens', 'Put the 4 in the tens: 3,825 + 40 = 3,865.', '400 is 4 hundreds.', [
        S('Say what 400 is', B(400), '“400 is **4 hundreds**.”'),
        S('Find the hundreds', TH(['3', '8', '2', '5'], ['', '+ 4', '', ''], hi=1), '“The 4 goes under the **hundreds**. 8 + 4 = 12.”'),
        S('Jump in hundreds', L(4225, (3825, 4025, '+ 200'), (4025, 4225, '+ 200')), '“**3,825 + 400 = 4,225**”')],
        ('5,217 + 300 =', '5,517', '5,247'), use='a place value chart, counters')]),
    Q('3,825 − 50 = 3,775', '3,775', [
    W('3,875', 'Added', 'Added: **3,825 + 50 = 3,875**. The sign says take away.', 'Circle the sign. Jump back.', [
        S('Circle the sign', E('3,825 ((−)) 50'), '“Take away. The answer is **smaller** than 3,825.”'),
        S('Jump back', L(3775, (3825, 3800, '− 25'), (3800, 3775, '− 25')), '“50 is 25 and 25. Jump **back** to 3,800, then 25 more.”'),
        S('Check the size', NL(3750, 3850, 25, m=[(3775, '3,775', 'r'), (3825, '3,825')]), '“3,775 is smaller. **3,825 − 50 = 3,775**”')],
        ('4,518 − 30 =', '4,488', '4,548'), use='a number line'),
    W('3,835', 'Took 2 from 5', 'Took the small digit from the big digit in the tens: 5 − 2 = 3.', '2 tens is not enough. Exchange.', [
        S('Look at the tens', TH(['3', '8', '2', '5'], ['', '', '− 5', ''], hi=2), '“I have 2 tens. Can I take away 5 tens?” (No)'),
        S('Exchange 1 hundred', TH(['3', '8', '2', '5'], ['3', '7', '12', '5'], hi=2), '“1 hundred is 10 tens. Now I have **12 tens**.”'),
        S('Take away 5 tens', TH(['3', '7', '12', '5'], ['3', '7', '7', '5'], hi=2), '“12 − 5 = 7 tens. **3,825 − 50 = 3,775**”')],
        ('4,537 − 70 =', '4,467', '4,547'), use='a place value chart, counters')])]

D['g3-add-up-to-two-4-digit-numbers-no-exchange'] = [Q('4,135 + 2,614 = 6,749', '6,749', [
    W('2,521', 'Subtracted', 'Took the smaller digit from the bigger digit in every column: 4 − 2, 6 − 1, 3 − 1 and 5 − 4.', 'Circle the plus sign. Add every column.', [
        S('Circle the sign', C(4135, 2614, '+', hi=3), '“What is this sign? (plus) We put together.”'),
        S('Add the ones and tens', C(4135, 2614, '+', hi=3, ans='  49'), '“5 + 4 = **9**. 3 + 1 = **4**.”'),
        S('Add the hundreds and thousands', C(4135, 2614, '+', ans='6749'), '“1 + 6 = 7. 4 + 2 = 6. **6,749**”')],
        ('3,246 + 1,531 =', '4,777', '2,315'), use='a place value chart, counters')]),
    Q('6,214 + 573 = 6,787', '6,787', [
    W('11,944', 'Lined up on the left', 'Put the 5 of 573 under the 6. That adds 5,730: **6,214 + 5,730 = 11,944**.', 'Ones under ones. Start on the right.', [
        S('Say the parts of 573', B(573), '“5 hundreds, 7 tens, 3 ones. It has **no thousands**.”'),
        S('Line up the ones', C(6214, ' 573', '+', hi=3), '“The 3 goes under the 4. **Ones under ones**.”'),
        S('Add each column', C(6214, ' 573', '+', ans='6787'), '“4 + 3, 1 + 7, 2 + 5, then 6. **6,787**”')],
        ('4,325 + 261 =', '4,586', '6,935'), use='squared paper'),
    W('787', 'Left out the thousands', 'Added 3 columns and stopped. Nothing is under the 6, so the 6 was forgotten.', 'Nothing to add? Bring the 6 down.', [
        S('Look at the thousands', C(6214, ' 573', '+', hi=0, ans=' 787'), '“What is in this column? 6 thousands and **nothing**.”'),
        S('Add nothing to the 6', TH(['6', '2', '1', '4'], ['0', '5', '7', '3'], hi=0), '“6 + 0 = **6**. The 6 thousands stay.”'),
        S('Write the 6', C(6214, ' 573', '+', ans='6787'), '“Is it more than 6,214? Yes. **6,787**”')],
        ('5,142 + 236 =', '5,378', '378'), use='squared paper')])]

D['g3-checking-strategies'] = [Q('4,647 − 3,215 = 1,432 checks the sum', '4,647 − 3,215 = 1,432', [
    W('3,215 − 1,432', 'Took a part from a part', 'Subtracted one part from the other part. To check, start with the **whole**, 4,647.', 'Whole − part = other part.', [
        S('Find the whole', R('4,647', '3,215', '1,432', 'w', v=(3215, 1432)), '“3,215 and 1,432 are parts. **4,647** is the whole.”'),
        S('Take away one part', R('4,647', '3,215', '?', 'wa', v=(3215, 1432)), '“Start with the whole: 4,647 − 3,215.”'),
        S('Look for the other part', C(4647, 3215, M, ans='1432'), '“We get the other part, **1,432**. The sum is right.” (4,647 − 1,432 is right too.)')],
        ('Check 240 + 130 = 370 with a subtraction.', '370 − 130 = 240', '240 − 130'), show=0, use='paper bars'),
    W('1,432 + 3,215', 'Swapped the add', 'Changed the order and added again. That can check too, but the question asks for a **subtraction**.', 'Use the opposite: − undoes +.', [
        S('Circle the word', E('Write a', '((subtraction))'), '“Which sign do we need? **Minus**.”'),
        S('Go forward, then back', L(4647, (3215, 4647, '+ 1,432')), '“Plus goes forward. To go **back** to 3,215 we use minus.”'),
        S('Start with the whole', C(4647, 1432, M, ans='3215'), '“4,647 − 1,432 = 3,215. Or **4,647 − 3,215 = 1,432**.”')],
        ('Check 512 + 236 = 748 with a subtraction.', '748 − 236 = 512', '236 + 512'), show=2, use='a number line')], short='Write a subtraction'),
    Q('3,412 − 1,195 = 2,217, so Mo is not right', 'No', [
    W('Yes', 'Lost a new hundred, or guessed', 'Added 2,317 + 1,195 but forgot the new hundred and got 3,412. Or did not add at all.', 'Add and write every new ten and hundred.', [
        S('Add the ones and tens', C(2317, 1195, '+', top={1: '1', 2: '1'}, hi=2, ans='  12'), '“7 + 5 = 12. Then 1 + 9 + 1 = 11 tens: **1 new hundred**.”'),
        S('Add the new hundred', C(2317, 1195, '+', top={1: '1', 2: '1'}, hi=1, ans='3512'), '“3 + 1 + 1 = **5** hundreds. The sum is 3,512.”'),
        S('Compare with the start', TB(['we need', '3,412'], ['we got', '3,512'], hi=[(1, None)]), '“Not the same. **No**, Mo is not right. It is 2,217.”')],
        ('Someone says 526 − 183 is 443. Right? Add to check.', 'No, it is 343', 'Yes'), use='squared paper')], short='Is Mo right?')]

# ---------------------------------------------------------------- mixed numbers and fractions
D['g3-add-fractions-and-mixed-numbers'] = [Q('1 4/5 + 3/5 = 2 2/5', '2 2/5', [
    W('1 7/5', 'Did not make a new whole', 'The amount is right, but 7 fifths is more than 1 whole.', '5 fifths make 1 more whole.', [
        S('Show 1 4/5', FB(5, (9, 'b')), '“1 whole and 4 fifths. How many to fill it? **1 fifth**.”'),
        S('Fill the whole first', FB(5, (9, 'b'), (3, 'y')), '“1 yellow fifth fills the whole. **2** yellow fifths are left.”'),
        S('Count the wholes', FB(5, (10, 'b'), (2, 'y')), '“2 wholes and 2 fifths. **2 2/5**”')],
        ('1 3/4 + 2/4 =', '2 1/4', '1 5/4'), use='fraction strips'),
    W('1 2/5', 'Forgot the new whole', 'Filled the whole, but still wrote 1. Now there are **2**.', 'The full bar counts as 1 more.', [
        S('Fill the whole first', FB(5, (9, 'b'), (3, 'y')), '“4 fifths and 1 fifth fill the second bar.”'),
        S('Count the full bars', FB(5, (10, 'b')), '“How many full bars now? 1, **2**.”'),
        S('Add what is left', FB(5, (10, 'b'), (2, 'y')), '“2 full bars and 2 fifths. **2 2/5**”')],
        ('1 5/6 + 3/6 =', '2 2/6', '1 2/6'), use='fraction strips')], short='1 4/5 + 3/5'),
    Q('2 3/10 + 6/10 = 2 9/10', '2 9/10', [
    W('2 9/20', 'Added the bottoms', 'Added the bottoms too: 10 + 10 = 20.', 'Add the tops. The bottom stays.', [
        S('Name the parts', FB(10, (3, 'b')), '“What are these parts? **Tenths**. 3 tenths.”'),
        S('Put 6 more tenths', FB(10, (3, 'b'), (6, 'y'), num=1), '“3 tenths and 6 tenths. Still tenths: **9 tenths**.”'),
        S('Put back the 2 wholes', FB(10, (23, 'b'), (6, 'y')), '“2 wholes and 9 tenths. **2 9/10**”')],
        ('1 2/8 + 5/8 =', '1 7/8', '1 7/16'), use='fraction strips'),
    W('9/10', 'Forgot the 2 wholes', 'Added only the tenths: 3 + 6 = 9.', 'Keep the 2 wholes.', [
        S('Show 2 3/10', FB(10, (23, 'b')), '“How many full bars? **2**. They are part of the number.”'),
        S('Add 6 tenths', FB(10, (23, 'b'), (6, 'y')), '“The full bars do not change. 3 tenths, now 9 tenths.”'),
        S('Write both parts', PW('2 9/10', 2, '9/10', hi=0), '“2 wholes and 9 tenths. **2 9/10**”')],
        ('3 1/5 + 2/5 =', '3 3/5', '3/5'), use='fraction strips')], short='2 3/10 + 6/10')]

D['g3-compare-amounts-of-money'] = [Q('QR 40 and 7 dh > QR 40 and 3 dh', '>', [
    W('=', 'Looked only at the riyals', 'Saw 40 and 40 and stopped. The dirhams are different.', 'Same riyals? Compare the dirhams.', [
        S('Compare the riyals', TB(['riyals', 'dirhams'], ['40', '7'], ['40', '3'], h=1, hi=[(None, 0)]), '“40 and 40. The same. Go on.”'),
        S('Compare the dirhams', MM((OB((7, 'c', 'n')), '7 dh'), (OB((3, 'c', 'n')), '3 dh'), v=1), '“7 dirhams is **more** than 3 dirhams.”'),
        S('Write the sign', E('40 and 7 dh', '(( > ))', '40 and 3 dh'), '“QR 40 and 7 dh is greater.”')],
        ('Which is more: QR 5 and 8 dh or QR 5 and 2 dh?', 'QR 5 and 8 dh', 'the same'), use='play money'),
    W('<', 'Mixed up the signs', 'Knew that 7 dh is more, but turned the sign the wrong way.', 'Open side to the greater one.', [
        S('Find the greater amount', MM((OB((7, 'c', 'n')), '7 dh'), (OB((3, 'c', 'n')), '3 dh'), v=1), '“40 and 40 are the same. 7 dh is **more**.”'),
        S('Open to the greater one', LN((40, 25, 200, 75, 'r'), (200, 75, 40, 125, 'r'), w=[(18, 82, '7'), (224, 82, '3')]), '“The big open side is next to the **greater** number.”'),
        S('Read it', E('40 and 7 dh', '(( > ))', '40 and 3 dh'), '“Say: is greater than.”')],
        ('Write < or >: 2 dh, 9 dh', '<', '>'), use='play money')], short='Write <, > or ='),
    Q('B, A, D, C: smallest to greatest', 'B, A, D, C', [
    W('B, A, C, D', 'Thinks more digits is more', 'D has more numbers. But QR 20 and 7 dh is less than QR 27.', 'Compare the riyals first.', [
        S('Show C and D', MM((MO('20r', '5r', '1r', '1r'), 'C'), (MO('20r', '5d', '1d', '1d'), 'D'), v=1), '“C has 27 riyals. D has 20 riyals and 7 **dirhams**.”'),
        S('Compare the riyals', LB(('B', 2.7), ('A', 7.2), ('D', 20.07), ('C', 27)), '“2, 7, 20, 27. **27 riyals** is the greatest.”'),
        S('Write the letters', E('B, A, D, **C**'), '“C is last.”')],
        ('Is QR 30 and 5 dh more than QR 35?', 'no', 'yes'), use='play money'),
    W('C, D, A, B', 'Ordered by the dirhams', 'Compared only the dirhams: 0, 7, 20, 70.', 'Riyals first, then dirhams.', [
        S('Compare 1 riyal and 70 dh', LB(('1 riyal', 100, 'b', '100 dh'), ('70 dh', 70, 'y')), '“1 riyal is 100 dirhams. That is more than 70 dirhams.”'),
        S('Look at the riyals', TB(['', 'riyals', 'dirhams'], ['A', '7', '20'], ['B', '2', '70'], ['C', '27', '0'], ['D', '20', '7'], h=1, hi=[(None, 1)]), '“Start here: 2, 7, 20, 27.”'),
        S('Write the letters', LB(('B', 2.7), ('A', 7.2), ('D', 20.07), ('C', 27)), '“**B, A, D, C**”')],
        ('Is QR 3 and 90 dh more than QR 8?', 'no', 'yes'), use='play money')], short='Smallest to greatest')]

T3 = lambda: ang((90, 'A', 80), (140, 'B', 80), (40, 'C', 80))
D['g3-compare-and-order-angles'] = [Q('C, A, B: smallest angle first', 'C, A, B', [
    W('B, A, C', 'Started with the greatest', 'Put the angles in order, but from greatest to smallest.', 'Smallest first: the one that is most closed.', [
        S('Circle the word', E('Start with the', '((smallest)) angle'), '“Which one do we write first? The **smallest**.”'),
        S('Look at the openings', T3(), '“Which one is the most closed? **C**. Which one is the most open? B.”'),
        S('Write the order', ang((40, 'C', 80), (90, 'A', 80), (140, 'B', 80)), '“Closed, then more open, then very open. **C, A, B**”')],
        ('Which is first, smallest to greatest: a right or acute angle?', 'acute', 'right'), use='two craft sticks to open and close'),
    W('A, B, C', 'Wrote the letters in ABC order', 'Wrote the letters in the order of the alphabet. The letters are only names.', 'Look at the openings, not at the letters.', [
        S('Find the right angle', ang((90, 'A', 90)), '“A is a square corner. Compare the others with it.”'),
        S('Compare B and C with A', T3(), '“C is **smaller** than the corner. B is **wider**.”'),
        S('Write the order', ang((40, 'C', 80), (90, 'A', 80), (140, 'B', 80)), '“Smallest, middle, greatest. **C, A, B**”')],
        ('X is a right angle. Y is acute. Which is first, smallest first?', 'Y', 'X'), use='the corner of a piece of paper')], short='Order the angles'),
    Q('Longer lines, greater angle? False', 'False', [
    W('True', 'Looked at the lengths', 'Thinks long lines make a big angle. An angle is how much the lines **open**, not how long they are.', 'Make the lines longer. The opening stays.', [
        S('Compare two angles', ang((110, 'X', 45), (40, 'Y', 110)), '“Y has longer lines. Which one is more open? **X**.”'),
        S('Make the lines longer', ang((60, 'short', 45), (60, 'long', 105)), '“I made the lines longer. Did the opening change?” (No)'),
        S('Say it', E('long lines', 'do **not** make', 'a greater angle'), '“The sentence is **false**.”')],
        ('Make a right angle longer with a ruler. Is it greater now?', 'no, the same', 'yes'), use='craft sticks, a ruler')], short='True or false?')]

D['g3-compare-and-order-mixed-numbers'] = [Q('2 3/5 < 2 4/5 and 4 1/2 > 2 1/2', '<, >', [
    W('= for 4 1/2 and 2 1/2', 'Compared only the halves', 'Saw 1/2 and 1/2. But 4 wholes and 2 wholes are not equal.', 'Compare the wholes first.', [
        S('Show both numbers', MM((FB(2, (9, 'b')), '4 1/2'), (FB(2, (5, 'b'), n=5), '2 1/2'), v=1), '“Count the full bars. 4 and 2.”'),
        S('Compare the wholes', TB(['wholes', 'part'], ['4', '1/2'], ['2', '1/2'], h=1, hi=[(None, 0)]), '“**Wholes first**. 4 is more than 2. We can stop here.”'),
        S('Write the sign', E('4 1/2 (( > )) 2 1/2'), '“4 1/2 is greater than 2 1/2.”')],
        ('Which is greater: 3 1/4 or 5 1/4?', '5 1/4', 'equal'), use='fraction strips'),
    W('> for 2 3/5 and 2 4/5', 'Mixed up the signs', 'Turned the sign the wrong way.', 'Same wholes? Compare the fifths.', [
        S('Show both numbers', MM((FB(5, (13, 'b')), '2 3/5'), (FB(5, (14, 'b')), '2 4/5'), v=1), '“The wholes are the same. Look at the last bar.”'),
        S('Compare the fifths', FR((3, 5, '3/5'), (4, 5, '4/5', 'y')), '“4 fifths is **more** than 3 fifths.”'),
        S('Write the sign', E('2 3/5 (( < )) 2 4/5'), '“The open side is next to the greater number.”')],
        ('Write < or >: 3 1/6, 3 5/6', '<', '>'), use='fraction strips')], short='Write < or >'),
    Q('1 1/4, 1 3/4, 2 1/4: smallest to greatest', '1 1/4 first', [
    W('Put 1 3/4 last', 'Ordered by the fractions', 'Looked at 3/4. But 1 3/4 has only 1 whole.', 'Wholes first, then fourths.', [
        S('Show 1 3/4 and 2 1/4', MM((FB(4, (7, 'b'), n=3), '1 3/4'), (FB(4, (9, 'b')), '2 1/4'), v=1), '“Which one has more blue? **2 1/4**.”'),
        S('Put them on a line', NL(1, 2.5, .25, t=[(1, '1'), (2, '2')], m=[(1.25, '1 1/4'), (1.75, '1 3/4'), (2.25, '2 1/4', 'r')]), '“1 3/4 comes before 2. 2 1/4 comes **after** 2.”'),
        S('Write the order', E('1 1/4 < 1 3/4', '1 3/4 < **2 1/4**'), '“1 1/4, 1 3/4, then **2 1/4**.”')],
        ('Which is greater: 2 1/5 or 1 4/5?', '2 1/5', '1 4/5'), use='fraction strips'),
    W('Put 2 1/4 first', 'Started with the greatest', 'Went from greatest to smallest.', 'Start with the smallest.', [
        S('Read the arrow', E('((smallest))', '→ greatest'), '“Which one do we write first? The **smallest**.”'),
        S('Compare the wholes', TB(['wholes', 'part'], ['1', '3/4'], ['2', '1/4'], ['1', '1/4'], h=1, hi=[(None, 0)]), '“2 wholes is the most. It goes **last**.”'),
        S('Go up the line', NL(1, 2.5, .25, t=[(1, '1'), (2, '2')], m=[(1.25, '1 1/4'), (1.75, '1 3/4'), (2.25, '2 1/4', 'r')]), '“**1 1/4, 1 3/4, 2 1/4**”')],
        ('Smallest first: is 3 1/3 or 1 1/3 first?', '1 1/3', '3 1/3'), use='a number line')], short='Smallest to greatest')]

D['g3-compare-and-order-non-unit-fractions'] = [Q('5/6 > 2/6 and 3/7 = 3/7', '>, =', [
    W('< for 3/7 and 3/7', 'Did not use =', 'Thinks one side must be greater. But the tops are the same and the bottoms are the same.', 'Same top and same bottom: equal.', [
        S('Show both', FR((3, 7, '3/7'), (3, 7, '3/7', 'y')), '“Count the parts. 3 of 7, and 3 of 7.”'),
        S('Compare top and bottom', TB(['top', '3', '3'], ['bottom', '7', '7']), '“Same top. Same bottom. The **same** amount.”'),
        S('Write the sign', E('3/7 (( = )) 3/7'), '“3/7 is equal to 3/7.”')],
        ('Write <, > or = between 4/9 and 4/9.', '=', '<'), show=0, use='fraction strips'),
    W('< for 5/6 and 2/6', 'Turned the sign the wrong way', 'Wrote the sign the wrong way, or thinks more parts means a smaller fraction.', 'Same size parts: more parts is more.', [
        S('Show both', FR((5, 6, '5/6'), (2, 6, '2/6', 'y')), '“Which one has more parts in color? **5/6**.”'),
        S('Open to the greater one', LN((40, 25, 200, 75, 'r'), (200, 75, 40, 125, 'r'), w=[(18, 82, '5/6'), (222, 82, '2/6')]), '“The big open side is next to the **greater** one.”'),
        S('Read it', E('5/6 (( > )) 2/6'), '“5/6 is greater than 2/6.”')],
        ('Write <, > or = between 7/8 and 3/8.', '>', '<'), show=0, use='fraction strips'),
    W('= for 5/6 and 2/6', 'Looked only at the bottoms', 'Saw 6 and 6. The parts are the same size, but there are 5 parts and 2 parts.', 'Same bottoms? Now compare the tops.', [
        S('Look at the bottoms', TB(['top', '5', '2'], ['bottom', '6', '6'], hi=[(1, None)]), '“6 and 6. The parts are the same **size**.”'),
        S('Count the parts', FR((5, 6, '5/6'), (2, 6, '2/6', 'y')), '“**5** parts and **2** parts. Is that the same?” (No)'),
        S('Write the sign', E('5/6 (( > )) 2/6'), '“5 sixths is more than 2 sixths.”')],
        ('Which is greater: 1/5 or 4/5?', '4/5', 'they are equal'), use='fraction strips')])]

def C2(a, b, c): return TH(list(a), list(b), hi=c)
D['g3-compare-numbers-to-10000'] = [Q('3,867 < 3,876', '<', [
    W('>', 'Compared the ones', 'Looked at the last digits: 7 is more than 6. Or turned the sign the wrong way.', 'Start on the left. Find the first different digit.', [
        S('Start on the left', C2('3867', '3876', 0), '“3 and 3: same. 8 and 8: same. Go on.”'),
        S('Stop at the first different place', C2('3867', '3876', 2), '“6 tens and 7 tens. **7 tens is more**. Stop here.”'),
        S('Check on a number line', NL(3860, 3880, 1, big=10, t=[(3860, '3,860'), (3870, '3,870'), (3880, '3,880')], m=[(3867, '3,867'), (3876, '3,876', 'r')]), '“3,867 comes first. **3,867 < 3,876**”')],
        ('Write < or >: 4,529 and 4,592', '<', '>'), use='a place value chart')], short='Write <, > or ='),
    Q('7,050 is greater than 7,005', '7,050', [
    W('They are equal', 'Saw the same digits', 'Both numbers have 7, 0, 0 and 5. But the 5 is in a different place.', 'The place of the 5 changes its value.', [
        S('Find the 5 in each number', C2('7050', '7005', None), '“In the first number the 5 is in the tens. In the second it is in the ones.”'),
        S('Show the two 5s', MM((B(50), '5 tens'), (B(5), '5 ones')), '“5 tens is **50**. 5 ones is 5.”'),
        S('Compare', E('5 tens > 0 tens', '**7,050** > 7,005'), '“7,050 is greater because it has 5 tens.”')],
        ('Which is greater: 3,080 or 3,008?', '3,080', 'they are equal'), use=BLOCKS),
    W('7,005', 'Read it as 7,500', 'Read 7,005 as seven thousand five **hundred**. The 5 is only 5 ones.', 'Say each number by its places.', [
        S('Say the places', C2('7050', '7005', 1), '“How many hundreds in 7,005? **0**. It is not 7,500.”'),
        S('Look at the tens', C2('7050', '7005', 2), '“5 tens and 0 tens. **5 tens** is more.”'),
        S('Read both numbers', E('**7,050**: fifty', '7,005: five'), '“Seven thousand fifty is greater than seven thousand five.”')],
        ('Which is greater: 6,070 or 6,007?', '6,070', '6,007'), use='a place value chart')], short='7,050 or 7,005')]

D['g3-complete-a-symmetric-figure'] = [Q('The mirror image: 4 more squares on the right', '4 more squares', [
    W('Moved the pattern', 'Slid, did not flip', 'Copied the pattern so it looks the same on the right. A mirror turns it the other way.', 'Same distance from the line, on the other side.', [
        S('Count to the line', sym(look=2, num=3), '“Row 3: the blue square is 3 squares from the line. Count **3** on the right.”'),
        S('Shade the match', sym([(2, 3)], look=2), '“Same row, same distance. The line is in the middle.”'),
        S('Do every row', sym(MIRROR), '“Fold on the red line. Each yellow square lands on a blue one.”')],
        ('4 columns each side. Blue is 3rd left of the line. Its match?', '3rd right', '2nd right'), use='squared paper, a mirror'),
    W('Put all at the line', 'Did not count the distance', 'Shaded the 4 squares next to the line. Only rows 1 and 4 have a square next to the line.', 'Count the squares from the line in each row.', [
        S('Look at row 1', sym([(0, 1)], look=0), '“The blue square touches the line. Its match touches the line too.”'),
        S('Look at row 2', sym(look=1, num=2), '“This one is **2** squares from the line. Count 2 on the right.”'),
        S('Do every row', sym(MIRROR), '“1, 2, 3 and 1 squares from the line. Both sides match.”')],
        ('Blue is 2nd left of the line. Where is its match?', '2nd right', '1st right'), use='squared paper, a mirror'),
    W('Shaded only 2', 'Stopped at the easy rows', 'Shaded only rows 1 and 4, where the blue square touches the line. Rows 2 and 3 need a match too.', 'Every blue square needs 1 match.', [
        S('Count the blue squares', sym(), '“1, 2, 3, **4** blue squares. We need 4 matches.”'),
        S('Find the rows with no match', sym([(0, 1), (3, 1)]), '“Rows 2 and 3 have no match yet. Count from the line.”'),
        S('Finish rows 2 and 3', sym(MIRROR), '“4 blue, **4 yellow**. Now both sides match.”')],
        ('There are 5 blue squares on the left. How many on the right?', '5', 'fewer than 5'), use='squared paper, a mirror')])]

D['g3-convert-between-pounds-and-pence'] = [Q('QR 7 and 45 dh = 745 dh', '745 dh', [
    W('52 dh', 'Added 7 and 45', 'Added the numbers: **7 + 45 = 52**. But 7 is riyals, not dirhams.', 'Change the riyals first.', [
        S('Show 1 riyal', LB(('1 riyal', 100, 'b', '100 dh'), ('1 dh', 1, 'y')), '“1 riyal is **100 dirhams**.”'),
        S('Change 7 riyals', TB(['QR 1', '100 dh'], ['QR 2', '200 dh'], ['QR 7', '700 dh'], hi=[(2, None)]), '“100, 200, 300 ... 7 riyals is **700 dirhams**.”'),
        S('Add the dirhams', BM([(7, '700'), (3, '45')], top='745 dh'), '“700 and 45. **745 dirhams**”')],
        ('Change QR 3 and 20 dh to dirhams.', '320 dh', '23 dh'), use='play money'),
    W('115 dh', 'Used 10 dh in 1 riyal', 'Changed 7 riyals to 70 dirhams: **70 + 45 = 115**.', '1 riyal is 100 dh, not 10.', [
        S('Make 1 riyal', MO(*['50d'] * 2), '“50 and 50. **100** dirhams make 1 riyal.”'),
        S('Change 7 riyals', TB(['QR 1', '100 dh'], ['QR 2', '200 dh'], ['QR 7', '700 dh'], hi=[(2, None)]), '“7 hundreds. 7 riyals is **700 dirhams**.”'),
        S('Add the dirhams', BM([(7, '700'), (3, '45')], top='745 dh'), '“700 and 45. **745 dirhams**”')],
        ('Change QR 5 and 60 dh to dirhams.', '560 dh', '110 dh'), use='play money')], short='QR 7 and 45 dh'),
    Q('458 dh = QR 4 and 58 dh', 'QR 4 and 58 dh', [
    W('QR 45 and 8 dh', 'Split at the tens', 'Made riyals from tens: 45 tens and 8. A riyal is 100 dh.', 'Take out the hundreds.', [
        S('Show 458', B(458), '“How many **hundreds**? 4. Each hundred is 1 riyal.”'),
        S('Split after the hundreds', BM([(5, '400 dh'), (3, '58 dh')], top='458 dh'), '“400 dirhams and 58 dirhams.”'),
        S('Change the hundreds', BM([(5, 'QR 4'), (3, '58 dh')], top='458 dh'), '“400 dh is 4 riyals. **QR 4 and 58 dh**”')],
        ('Change 267 dh to riyals and dirhams.', 'QR 2 and 67 dh', 'QR 26 and 7 dh'), use=BLOCKS),
    W('QR 400 and 58 dh', 'Did not change the 400', 'Split 458 well, but kept 400. 400 **dirhams** is 4 riyals.', '100 dh is 1 riyal, so 400 dh is 4.', [
        S('Split 458', BM([(5, '400 dh'), (3, '58 dh')], top='458 dh'), '“400 dirhams and 58 dirhams. That is a good start.”'),
        S('Change 100 at a time', TB(['100 dh', 'QR 1'], ['200 dh', 'QR 2'], ['400 dh', 'QR 4'], hi=[(2, None)]), '“100 dirhams is 1 riyal. 400 dirhams is **4 riyals**.”'),
        S('Write it', E('458 dh =', '**QR 4 and 58 dh**'), '“4 riyals and 58 dirhams.”')],
        ('Change 315 dh to riyals and dirhams.', 'QR 3 and 15 dh', 'QR 300 and 15 dh'), use='play money')], short='458 dh')]

D['g3-convert-improper-fractions-to-mixed-numbers'] = [Q('11/4 = 2 3/4', '2 3/4', [
    W('3 2/4', 'Swapped the numbers', 'Found 2 wholes and 3 left, but wrote them in the wrong places.', 'Wholes in front. Left over on top.', [
        S('Make 11 fourths', FB(4, (11, 'b'), num=1), '“4 fourths fill 1 bar. Count to 11.”'),
        S('Count the full bars', FB(4, (8, 'b'), (3, 'y')), '“**2** full bars: write 2 in front. **3** yellow: write 3 on top.”'),
        S('Write the number', PW('2 3/4', 2, '3/4'), '“2 wholes and 3 fourths. **2 3/4**”')],
        ('Write 9/4 as a mixed number.', '2 1/4', '1 2/4'), use='fraction strips'),
    W('2 1/4', 'Counted the empty part', 'Counted the 1 white part of the last bar, not the 3 shaded parts.', 'Count the shaded parts.', [
        S('Make 11 fourths', FB(4, (11, 'b'), num=1), '“We have 11 fourths. The white part is not ours.”'),
        S('Look at the last bar', FB(4, (3, 'y')), '“How many are shaded? **3** fourths.”'),
        S('Write the number', FB(4, (8, 'b'), (3, 'y')), '“2 full bars and 3 fourths. **2 3/4**”')],
        ('Write 8/3 as a mixed number.', '2 2/3', '2 1/3'), use='fraction strips')], short='11/4'),
    Q('24/6 = 4, a whole number', 'Yes, 4', [
    W('No', 'Thinks a fraction is never whole', 'Thinks a number with a top and a bottom cannot be a whole number.', 'Nothing left over: a whole number.', [
        S('Show 6 sixths', FB(6, (6, 'b')), '“6 sixths fill 1 bar. **6/6 = 1**”'),
        S('Fill bars with 24 sixths', FB(6, (24, 'b')), '“6, 12, 18, 24. Is any part white? (No) Nothing is left over.”'),
        S('Write the whole number', E('24 ÷ 6 = 4', '24/6 = **4**'), '“4 full bars. **Yes, 4**.”')],
        ('Is 15/5 equal to a whole number?', 'Yes, 3', 'No'), use='fraction strips'),
    W('18', 'Subtracted', 'Did **24 − 6 = 18**. The line in a fraction means divide.', 'Divide: how many 6s are in 24?', [
        S('Read the line as divide', E('24/6 = 24 ((÷)) 6'), '“How many groups of 6 are in 24?”'),
        S('Fill bars with 24 sixths', FB(6, (24, 'b')), '“6 in each bar: 6, 12, 18, 24. That is **4** bars.”'),
        S('Write the whole number', G(6, 6, 6, 6), '“4 groups of 6. **24/6 = 4**”')],
        ('Write 20/5 as a whole number.', '4', '15'), use='fraction strips')], short='24/6')]

D['g3-convert-mixed-numbers-to-improper-fractions'] = [Q('2 3/5 = 10/5 + 3/5 = 13/5', '13 fifths', [
    W('10/5', 'Forgot the extra 3 fifths', 'Changed only the 2 wholes: 2 × 5 = 10 fifths. The last bar has 3 more fifths.', 'Count the last bar too: 10 and 3 more.', [
        S('Count the full bars', FB(5, (10, 'b'), num=1), '“2 full bars. 5 and 5 is **10 fifths**.”'),
        S('Add the last bar', FB(5, (10, 'b'), (3, 'y')), '“Are we finished?” (No) “There are **3 more** fifths.”'),
        S('Count them all', FB(5, (10, 'b'), (3, 'y'), num=1), '“10, 11, 12, **13**. 2 3/5 is **13/5**.”')],
        ('Write 2 1/4 as an improper fraction.', '9/4', '8/4'), use='fraction strips'),
    W('5/5', 'Added 2 and 3', 'Added the whole number and the top: **2 + 3 = 5**. But each whole is 5 fifths, not 1.', '1 whole is 5 fifths.', [
        S('Cut 1 whole', FB(5, (5, 'b'), num=1), '“1 whole is **5 fifths**.”'),
        S('Cut 2 wholes', FB(5, (10, 'b'), num=1), '“2 wholes are **10 fifths**, not 2.”'),
        S('Add 3 fifths', FB(5, (10, 'b'), (3, 'y'), num=1), '“10 fifths and 3 fifths. 2 3/5 is **13/5**.”')],
        ('Write 3 1/4 as an improper fraction.', '13/4', '4/4'), use='fraction strips'),
    W('13/15', 'Counted all the parts', 'Counted 13 shaded parts, then all 15 parts in 3 bars. The bottom says how many parts are in **1** whole.', 'The bottom is the parts in 1 bar.', [
        S('Count the shaded parts', FB(5, (13, 'b'), num=1), '“**13** parts are shaded. That is the top.”'),
        S('Look at 1 bar', FB(5, (5, 'b')), '“How many parts are in **1** whole? 5. They are fifths.”'),
        S('Write the fraction', E('2 3/5 = **13/5**'), '“13 fifths. It is more than 1, so the top is bigger.”')],
        ('Draw 1 2/3. Write it as an improper fraction.', '5/3', '5/6'), use='fraction strips')])]

EI = lambda *m: NL(.75, 1.375, .125, t=[(.75, '6/8'), (.875, '7/8'), (1, '1')], **({'m': [(1 + k / 8, f'1 {k}/8', 'r') for k in m]} if m else {}))
D['g3-count-beyond-1'] = [Q('6/8, 7/8, 1, then 1 1/8, 1 2/8, 1 3/8', '1 and 1 eighth', [
    W('2, 3, 4', 'Counted in ones after 1', 'Changed to ones after 1.', 'Each jump is still 1 eighth.', [
        S('Look at the jumps', NL(.75, 1.375, .125, t=[(.75, '6/8'), (.875, '7/8'), (1, '1')], j=[(.75, .875, ''), (.875, 1, '')]), '“From 7/8 to 1. How big is the jump? **1 eighth**.”'),
        S('Jump 1 eighth past 1', FB(8, (8, 'b'), (1, 'y')), '“1 whole and 1 more eighth: **1 1/8**.”'),
        S('Count on', EI(1, 2, 3), '“**1 1/8, 1 2/8, 1 3/8**”')],
        ('Count on in fourths: 3/4, 1, ?', '1 1/4', '2'), use='a number line'),
    W('1/8, 2/8, 3/8', 'Forgot the whole', 'Started again at 1/8 after 1.', 'Keep the 1 whole.', [
        S('Show 1', FB(8, (8, 'b')), '“8 eighths. **1 whole**. Keep it.”'),
        S('Add 1 more eighth', FB(8, (8, 'b'), (1, 'y')), '“Now I have 1 whole and 1 eighth: **1 1/8**.”'),
        S('Count on', EI(1, 2, 3), '“**1 1/8, 1 2/8, 1 3/8**”')],
        ('Count on in fifths: 4/5, 1, ?', '1 1/5', '1/5'), use='fraction strips')], short='Count on in eighths'),
    Q('1 1/7, 1 4/7, then 2, 2 3/7', '2', [
    W('1 7/7, 1 10/7', 'Did not name the new whole', 'The amounts are right. But 1 7/7 is **2**.', '7 sevenths is 1 whole.', [
        S('Show 1 4/7', FB(7, (11, 'b')), '“1 whole and 4 sevenths. We add 3 more.”'),
        S('Add 3 sevenths', FB(7, (11, 'b'), (3, 'y')), '“The second bar is full. How many wholes? **2**.”'),
        S('Add 3 sevenths again', FB(7, (14, 'b'), (3, 'y')), '“2 wholes and 3 sevenths. **2, 2 3/7**”')],
        ('Count on in 2/6: 1 2/6, 1 4/6, ?', '2', '1 6/6'), use='fraction strips'),
    W('1 5/7, 1 6/7', 'Counted 1 seventh each time', 'Added 1 seventh each time, not 3.', 'Each jump is 3 sevenths.', [
        S('Find the jump', NL(1, 2.5715, 1 / 7, t=[(1 + 1 / 7, '1 1/7'), (1 + 4 / 7, '1 4/7')], j=[(1 + 1 / 7, 1 + 4 / 7, '+ 3/7')]), '“From 1 1/7 to 1 4/7. That is **3** sevenths.”'),
        S('Jump 3 more', FB(7, (11, 'b'), (3, 'y')), '“4 sevenths and 3 sevenths fill the bar. **2**.”'),
        S('Jump 3 again', NL(1, 2.5715, 1 / 7, t=[(1 + 1 / 7, '1 1/7'), (1 + 4 / 7, '1 4/7'), (2, '2'), (2 + 3 / 7, '2 3/7')], j=[(1 + 4 / 7, 2, ''), (2, 2 + 3 / 7, '')]), '“**2**, then **2 3/7**.”')],
        ('Count on in 2/5: 1 1/5, 1 3/5, ?', '2', '1 4/5'), show=0, use='a number line')], short='Count on in 3/7')]

# ---------------------------------------------------------------- coordinates
D['g3-describe-position-using-coordinates'] = [Q('P is at (5, 3)', '(5, 3)', [
    W('(3, 5)', 'Went up first', 'Wrote the up number first. The first number is always how far **right**.', 'Right first, then up.', [
        S('Go right first', CO(6, 6, pt=[(5, 3, 'P')], ar=[(0, 0, 5, 0)]), '“Start at 0. Walk **right** until I am under P. 1, 2, 3, 4, **5**.”'),
        S('Then go up', CO(6, 6, pt=[(5, 3, 'P')], ar=[(0, 0, 5, 0), (5, 0, 5, 3)]), '“Now climb **up**: 1, 2, **3**.”'),
        S('Write the numbers', TB(['right', 'up'], ['5', '3'], h=1, z=34, hi=[(1, 0)]), '“Right 5, then up 3. **(5, 3)**”')],
        ('Go 2 right and 6 up from 0. Write the coordinates.', '(2, 6)', '(6, 2)'), use='a big grid on the floor'),
    W('(6, 4)', 'Counted the 0 as 1', 'Counted lines and started with the 0 line, so both numbers are 1 too big.', '0 is the start. Count the jumps.', [
        S('Put a finger on 0', CO(6, 6, pt=[(0, 0, '', 'r'), (5, 3, 'P')]), '“This is the start. We say **zero** here.”'),
        S('Count the jumps', CO(6, 6, pt=[(5, 3, 'P')], ar=[(i, 0, i + 1, 0) for i in range(5)]), '“1 jump: 1. Keep going: 2, 3, 4, **5**.”'),
        S('Count up', CO(6, 6, pt=[(5, 3, 'P')], ar=[(5, i, 5, i + 1) for i in range(3)]), '“Up: 1, 2, **3**. P is at **(5, 3)**.”')],
        ('Go 4 right and 1 up from 0. Write the coordinates.', '(4, 1)', '(5, 2)'), use='a big grid on the floor')], short='Coordinates of P'),
    Q('The point at (2, 4) is B', 'B', [
    W('A', 'Went 4 right and 2 up', 'Used the numbers in the wrong order. A is at (4, 2).', 'The first number goes right.', [
        S('Read the first number', E('( ((2)) , 4 )'), '“The first number is 2. Go **2 right**.”'),
        S('Go 2 right, then 4 up', CO(6, 6, pt=[(4, 2, 'A'), (2, 4, 'B')], ar=[(0, 0, 2, 0), (2, 0, 2, 4)]), '“2 right. Then 4 up. Which point is here? **B**.”'),
        S('Compare A and B', TB(['', 'right', 'up'], ['A', '4', '2'], ['B', '2', '4'], h=1, hi=[(2, None)]), '“A is (4, 2). **B is (2, 4)**.”')],
        ('Where is (5, 1): 5 right, 1 up or 1 right, 5 up?', '5 right, 1 up', '1 right, 5 up'), use='a big grid on the floor')], short='Find (2, 4)')]

AB = lambda *ar: CO(6, 3, pt=[(1, 1, 'A'), (3, 1, 'B')], ar=list(ar))
D['g3-describe-translation-on-a-grid'] = [Q('A to B is 2 squares right', '2 squares right', [
    W('3 squares right', 'Counted the lines', 'Counted the lines 1, 2 and 3. Or read the 3 under B. Count the **jumps** from A.', 'Start at A. Count the jumps.', [
        S('Put a finger on A', AB(), '“This is the start. I have not moved: **0**.”'),
        S('Count the jumps', AB((1, 1, 2, 1), (2, 1, 3, 1)), '“Jump: 1. Jump: **2**. Now I am at B.”'),
        S('Say how it moved', L(3, (1, 2, '1'), (2, 3, '2')), '“2 jumps. **2 squares right**.”')],
        ('C is at (2, 1). D is at (6, 1). How far right from C to D?', '4 squares', '5 squares'), use='squared paper, a counter'),
    W('2 squares left', 'Went from B to A', 'Counted well, but started at B. The question says from A **to** B.', 'Start at the first letter.', [
        S('Circle the start', E('from ((A)) to B'), '“Where do we start? At **A**. Where do we end? At B.”'),
        S('Move from A to B', AB((1, 1, 3, 1)), '“Which way does the arrow go? **Right**.”'),
        S('Say both parts', TB(['how far', 'which way'], ['2', 'right'], h=1, z=30), '“**2 squares right**.”')],
        ('E is at (5, 2). It moves to (2, 2). Which way?', '3 squares left', '3 squares right'), use='squared paper, a counter'),
    W('1 square right', 'Counted the line between', 'Counted only the 1 line between A and B. The jump that lands on B counts too.', 'Count until you land on B.', [
        S('Jump 1 time', AB((1, 1, 2, 1)), '“1 jump. Am I at B?” (No) “Go on.”'),
        S('Jump until B', AB((1, 1, 2, 1), (2, 1, 3, 1)), '“2 jumps. Now I land on **B**. Stop.”'),
        S('Say how it moved', L(3, (1, 2, '1'), (2, 3, '2')), '“**2 squares right**.”')],
        ('A counter moves from (1, 2) to (4, 2). How far?', '3 squares right', '2 squares right'), use='squared paper, a counter')])]

PV4 = ['T', 'O', 'Tth', 'Hth']
# ---------------------------------------------------------------- dividing by 10 and 100
D['g3-divide-a-1-digit-number-by-10'] = [Q('9 ÷ 10 = 0.9 and 4 ÷ 10 = 0.4', '0.9 and 4', [
    W('0.04 in box 2', 'Divided 0.4 again', 'Did 0.4 ÷ 10. But 0.4 is the answer. The box asks for the **start** number.', 'Go back: undo ÷ 10 with × 10.', [
        S('Find the start and the end', TB(['start', '÷ 10', 'end'], ['?', '→', '0.4'], h=1, z=30), '“0.4 is at the end. What was at the **start**?”'),
        S('Go back 1 place', PC(['Ones', 'Tenths'], ['4', ''], ['0', '4'], pt=0, mv=1), '“÷ 10 moved the 4 to the tenths. Before, it was **4 ones**.”'),
        S('Check it', E('**4** ÷ 10 = 0.4'), '“4 ones divided by 10 is 4 tenths. Yes.”')],
        ('? ÷ 10 = 0.7', '7', '0.07'), use='a place value chart, counters'),
    W('90 for 9 ÷ 10', 'Multiplied', 'Made the number 10 times bigger: **9 × 10 = 90**. Divide makes it smaller.', '÷ 10 moves the digit 1 place right.', [
        S('Circle the sign', E('9 ((÷)) 10'), '“Divide. Will the answer be bigger or smaller than 9? **Smaller**.”'),
        S('Move the 9', PC(['Ones', 'Tenths'], ['9', ''], ['0', '9'], pt=0, mv=1), '“9 ones move 1 place right. Now they are **9 tenths**.”'),
        S('Show 9 tenths', FB(10, (9, 'b')), '“Less than 1 whole. **9 ÷ 10 = 0.9**”')],
        ('3 ÷ 10 =', '0.3', '30'), use='a place value chart, counters')], short='9 ÷ 10 and ? ÷ 10'),
    Q('6 ones ÷ 10 = 6 tenths = 0.6', '6 tenths, 0.6', [
    W('60 tenths', 'Exchanged, did not divide', '6 ones is the same as 60 tenths. But then we must share them by 10.', '1 one ÷ 10 is 1 tenth.', [
        S('Divide 1 whole by 10', FB(10, (1, 'y')), '“1 one in 10 equal parts. Each part is **1 tenth**.”'),
        S('Divide 6 ones by 10', PC(['Ones', 'Tenths'], ['6', ''], ['0', '6'], pt=0, mv=1), '“1 one gives 1 tenth. 6 ones give **6 tenths**.”'),
        S('Write the decimal', FB(10, (6, 'b')), '“6 tenths is 0.6. **6 ÷ 10 = 0.6**”')],
        ('8 ones divided by 10 is how many tenths?', '8', '80'), use='a place value chart, counters')], short='6 ÷ 10')]

D['g3-divide-a-1-or-2-digit-number-by-100'] = [Q('45 ÷ 100 = 0.45', '0.45', [
    W('4.5', 'Moved only 1 place', 'Divided by 10, not by 100: **45 ÷ 10 = 4.5**.', '÷ 100 moves 2 places right.', [
        S('Count the places', E('÷ 10: 1 place', '÷ 100: **2 places**'), '“100 is 10 × 10. So we move 1 place, and 1 more.”'),
        S('Move 2 places right', PC(PV4, ['4', '5', '', ''], ['', '0', '4', '5'], pt=1, mv=2), '“4 tens go to the tenths. 5 ones go to the **hundredths**.”'),
        S('Show the answer', GZ(45, '0.45'), '“45 hundredths. **45 ÷ 100 = 0.45**”')],
        ('63 ÷ 100 =', '0.63', '6.3'), use='a place value chart, counters'),
    W('4,500', 'Multiplied', 'Moved the digits to the left: **45 × 100 = 4,500**. Divide makes the number smaller.', 'Divide: move right. The answer is smaller.', [
        S('Circle the sign', E('45 ((÷)) 100'), '“Divide. 45 is less than 100, so the answer is **less than 1**.”'),
        S('Move 2 places right', PC(PV4, ['4', '5', '', ''], ['', '0', '4', '5'], pt=1, mv=2), '“Every digit moves 2 places **right**.”'),
        S('Show the answer', GZ(45, '0.45'), '“Is it less than 1? Yes. **0.45**”')],
        ('27 ÷ 100 =', '0.27', '2,700'), use='a place value chart, counters')]),
    Q('50 ÷ 100 = 0.5', '50', [
    W('5', 'Went back only 1 place', 'Did **0.5 × 10 = 5**. To undo ÷ 100 we go back 2 places.', 'Undo ÷ 100: go back 2 places.', [
        S('Start at the end', TB(['start', '÷ 100', 'end'], ['?', '→', '0.5'], h=1, z=30), '“0.5 is the end. We go back to the **start**.”'),
        S('Look at the 2 places', PC(PV4, ['5', '0', '', ''], ['', '0', '5', '0'], pt=1, mv=2), '“The 5 is in the tenths. 2 places back it is in the **tens**.”'),
        S('Check it', GZ(50, '50 of 100'), '“50 out of 100 is half: 0.5. **50 ÷ 100 = 0.5**”')],
        ('? ÷ 100 = 0.3', '30', '3'), use='a place value chart, counters')])]

D['g3-divide-a-2-digit-number-by-10'] = [Q('52 ÷ 10 = 5.2', '5.2', [
    W('520', 'Moved the digits left', 'Moved each digit 1 place left. That is **52 × 10 = 520**.', 'Divide: every digit moves 1 place right.', [
        S('Circle the sign', E('52 ((÷)) 10'), '“Divide. Is the answer bigger or smaller than 52? **Smaller**.”'),
        S('Move 1 place right', PC(['Tens', 'Ones', 'Tenths'], ['5', '2', ''], ['', '5', '2'], pt=1, mv=1), '“5 tens are now 5 ones. 2 ones are now **2 tenths**.”'),
        S('Read the number', FB(10, (52, 'b')), '“5 wholes and 2 tenths. **5.2**”')],
        ('74 ÷ 10 =', '7.4', '740'), use='a place value chart, counters'),
    W('0.52', 'Moved 2 places', 'Moved each digit 2 places right. That is ÷ 100.', '10 has one 0: move 1 place.', [
        S('Share 5 tens by 10', MM((B(50), '5 tens'), (B(5), '5 ones')), '“1 ten ÷ 10 is 1 one. 5 tens ÷ 10 is **5 ones**.”'),
        S('Move 1 place right', PC(['Tens', 'Ones', 'Tenths'], ['5', '2', ''], ['', '5', '2'], pt=1, mv=1), '“Every digit moves **1** place. Then stop.”'),
        S('Read the number', FB(10, (52, 'b')), '“5 wholes and 2 tenths. **52 ÷ 10 = 5.2**”')],
        ('38 ÷ 10 =', '3.8', '0.38'), use='a place value chart, counters'),
    W('42', 'Subtracted 10', 'Took 10 away: **52 − 10 = 42**. The sign says divide.', 'Circle the sign. Move the digits.', [
        S('Circle the sign', E('52 ((÷)) 10'), '“This is divide, not take away.”'),
        S('Move 1 place right', PC(['Tens', 'Ones', 'Tenths'], ['5', '2', ''], ['', '5', '2'], pt=1, mv=1), '“÷ 10: every digit moves 1 place right.”'),
        S('Read the number', FB(10, (52, 'b')), '“5 wholes and 2 tenths. **52 ÷ 10 = 5.2**”')],
        ('63 ÷ 10 =', '6.3', '53'), use='a place value chart, counters')])]

BOXES = G(6, 6, 6, 6, 6, 6, 6, 6, 2, w=['1', '2', '3', '4', '5', '6', '7', '8', 'left'])
D['g3-divide-a-2-digit-number-by-a-1-digit-number-2'] = [Q('47 ÷ 3 = 15 r 2', '15 r 2', [
    W('12 r 1', 'Lost the left over ten', 'Shared 3 tens, then only the 7 ones. 1 ten was left and it was forgotten.', 'Exchange the ten that is left.', [
        S('Share the tens', TB(['group 1', '1 ten'], ['group 2', '1 ten'], ['group 3', '1 ten'], ['left', '1 ten'], hi=[(3, None)]), '“4 tens in 3 groups. 1 ten each, and **1 ten is left**.”'),
        S('Exchange the ten', B((0, 0, 17), n={'o': 10}, g={'t': 1}), '“1 ten is 10 ones. 7 and 10 is **17 ones**.”'),
        S('Share 17 ones', G(5, 5, 5, 2, w=['1', '2', '3', 'left']), '“5 each and 2 left. 1 ten and 5 ones: **15 r 2**”')],
        ('53 ÷ 3 =', '17 r 2', '11'), use=BLOCKS),
    W('14 r 5', 'Left too many', 'Used 3 × 14 = 42 and left 5. With 5 left, each group can get 1 more.', 'The remainder is less than 3.', [
        S('Look at the 5 left', OB((5, 'c', 'y', 'left')), '“We share by 3. Can each group get 1 more from 5? **Yes**.”'),
        S('Share 3 more', OB((5, 'c', 'y', 'left', 3)), '“1 more for each group: 15 each. Now **2** are left.”'),
        S('Check it', E('15 × 3 = 45', '45 + 2 = **47**'), '“2 is less than 3. We stop. **15 r 2**”')],
        ('50 ÷ 4 =', '12 r 2', '11 r 6'), use=BLOCKS)]),
    Q('50 dates, 6 in a box: 8 full boxes', '8 full boxes', [
    W('9', 'Counted the 2 dates as a box', 'Did 50 ÷ 6 = 8 r 2 and counted 1 more box. That box has only 2 dates.', 'Count only the full boxes.', [
        S('Circle the word', E('How many boxes', 'can Sara ((fill))?'), '“Fill means full: **6** dates in the box.”'),
        S('Fill the boxes', BOXES, '“6 in each. Is the last one full? (No) Only 2.”'),
        S('Count the full boxes', G(6, 6, 6, 6, 6, 6, 6, 6), '“**8 full boxes**. 2 dates are left.”')],
        ('30 eggs, 4 in a box. How many full boxes?', '7', '8'), use='counters'),
    W('2', 'Wrote the remainder', 'Wrote the dates that are left. The question asks for **boxes**.', '8 is boxes. 2 is dates.', [
        S('Fill the boxes', BOXES, '“6 in each box until we cannot fill one more.”'),
        S('Name the two numbers', TB(['8', 'full boxes'], ['2', 'dates left'], hi=[(0, None)]), '“8 is the **boxes**. 2 is the dates that are left.”'),
        S('Answer the question', G(6, 6, 6, 6, 6, 6, 6, 6), '“How many boxes? **8 full boxes**.”')],
        ('38 dates, 5 in a box. How many full boxes?', '7', '3'), use='counters')], short='Full boxes')]

HTO = ['Hundreds', 'Tens', 'Ones']
D['g3-divide-by-10'] = [Q('480 ÷ 10 = 48 and 840 ÷ 10 = 84', '48 and 84', [
    W('408 for 480 ÷ 10', 'Moved only one digit', 'Moved the 8 but left the 4 in the hundreds.', 'Every digit moves 1 place right.', [
        S('Put 480 in the chart', PC(HTO, ['4', '8', '0']), '“4 hundreds, 8 tens, 0 ones.”'),
        S('Move every digit', PC(HTO, ['4', '8', '0'], ['', '4', '8'], mv=1), '“4 hundreds, now 4 **tens**. 8 tens, now 8 **ones**.”'),
        S('Check with blocks', B(48), '“4 tens and 8 ones. **480 ÷ 10 = 48**”')],
        ('650 ÷ 10 =', '65', '605'), use='a place value chart, counters'),
    W('4,800 for 480 ÷ 10', 'Multiplied', 'Put a 0 at the end: **480 × 10 = 4,800**.', 'Divide makes it smaller.', [
        S('Circle the sign', E('480 ((÷)) 10'), '“Divide. The answer is **smaller** than 480.”'),
        S('Move every digit right', PC(HTO, ['4', '8', '0'], ['', '4', '8'], mv=1), '“÷ 10: every digit goes 1 place **right**.”'),
        S('Check with blocks', B(48), '“480 is 48 tens. **480 ÷ 10 = 48**”')],
        ('720 ÷ 10 =', '72', '7,200'), use='a place value chart, counters')], short='Divide by 10'),
    Q('360 ÷ 10 = 36', '360', [
    W('3.6', 'Divided 36', 'Did **36 ÷ 10 = 3.6**. But 36 is the answer, not the start.', 'Undo ÷ 10 with × 10.', [
        S('Find the start and the end', TB(['start', '÷ 10', 'end'], ['?', '→', '36'], h=1, z=30), '“36 is at the end. The start is **bigger**.”'),
        S('Go back', PC(HTO, ['3', '6', '0'], ['', '3', '6']), '“Move 3 and 6 back 1 place **left**. 0 ones.”'),
        S('Check it', E('**360** ÷ 10 = 36'), '“360 is 36 tens. Yes.”')],
        ('? ÷ 10 = 52', '520', '5.2'), use='a place value chart, counters'),
    W('46', 'Added 10', 'Did **36 + 10 = 46**. The opposite of ÷ 10 is × 10.', '36 groups of 10, not 10 more.', [
        S('Read it', E('? ((÷)) 10 = 36'), '“There are 36 groups of **10**. How many in all?”'),
        S('Count the tens', TB(['1 ten', '10'], ['10 tens', '100'], ['36 tens', '360'], hi=[(2, None)]), '“36 tens is **360**.”'),
        S('Check it', PC(HTO, ['3', '6', '0'], ['', '3', '6'], mv=1), '“Every digit moves right: **360 ÷ 10 = 36**”')],
        ('? ÷ 10 = 24', '240', '34'), use=BLOCKS)], short='? ÷ 10 = 36')]

TH4 = ['Th', 'H', 'T', 'O']
D['g3-divide-by-100'] = [Q('2,300 ÷ 100 = 23', '23', [
    W('230', 'Divided by 10', 'Moved the digits 1 place: **2,300 ÷ 10 = 230**.', '÷ 100 moves 2 places.', [
        S('Count the places', E('÷ 10: 1 place', '÷ 100: **2 places**'), '“100 has two zeros. Move **2** places.”'),
        S('Move 2 places right', PC(TH4, ['2', '3', '0', '0'], ['', '', '2', '3'], mv=2), '“2 thousands, now 2 tens. 3 hundreds, now 3 ones.”'),
        S('Check with blocks', B(23), '“2 tens and 3 ones. **2,300 ÷ 100 = 23**”')],
        ('4,700 ÷ 100 =', '47', '470'), use='a place value chart, counters'),
    W('2,200', 'Subtracted 100', 'Took 100 away: **2,300 − 100 = 2,200**.', 'How many hundreds are in 2,300?', [
        S('Circle the sign', E('2,300 ((÷)) 100'), '“Divide. How many **hundreds** are in 2,300?”'),
        S('Count the hundreds', TB(['1,000', '10 hundreds'], ['2,000', '20 hundreds'], ['300', '3 hundreds']), '“20 hundreds and 3 hundreds. **23** hundreds.”'),
        S('Check with the chart', PC(TH4, ['2', '3', '0', '0'], ['', '', '2', '3'], mv=2), '“2 places right. **2,300 ÷ 100 = 23**”')],
        ('1,500 ÷ 100 =', '15', '1,400'), use='a place value chart, counters')]),
    Q('600 ÷ 10 = 60 and 600 ÷ 100 = 6', '60 and 6', [
    W('60 for both', 'Moved 1 place each time', 'Did ÷ 10 for both. ÷ 100 moves 2 places.', 'Look at the 100: 2 places.', [
        S('Divide by 10', PC(HTO, ['6', '0', '0'], ['', '6', '0'], mv=1), '“÷ 10: **1** place. 6 hundreds, now 6 tens: 60.”'),
        S('Divide by 100', PC(HTO, ['6', '0', '0'], ['', '', '6'], mv=2), '“÷ 100: **2** places. 6 hundreds, now 6 ones: 6.”'),
        S('Compare', E('600 ÷ 10 = **60**', '600 ÷ 100 = **6**'), '“100 is bigger than 10, so there are fewer groups.”')],
        ('800 ÷ 100 =', '8', '80'), use='a place value chart, counters'),
    W('6 and 60', 'Swapped the answers', 'Thought ÷ 100 gives more than ÷ 10. Bigger groups means **fewer** groups.', 'Bigger groups, fewer groups.', [
        S('Make hundreds', B(600), '“How many hundreds are in 600? **6**.”'),
        S('Exchange 1 hundred', MM((B(100), '1 hundred'), (B((0, 10, 0)), '10 tens')), '“1 hundred is 10 tens. So 600 is **60** tens.”'),
        S('Write both', E('600 ÷ 10 = **60**', '600 ÷ 100 = **6**'), '“60 small groups or 6 big groups.”')],
        ('Which is greater: 400 ÷ 10 or 400 ÷ 100?', '400 ÷ 10', '400 ÷ 100'), use=BLOCKS)], short='÷ 10 and ÷ 100')]

# ---------------------------------------------------------------- shapes on a grid, line graphs
def SEG(*l, gap=None):
    """The points A, B, C with some sides drawn (blue) and one side that is missing (red, dashed)."""
    c = 26; X = lambda x: 24 + x * c; Y = lambda y: 8 + (6 - y) * c; P = {'A': (1, 1), 'B': (3, 4), 'C': (6, 1)}
    s = ''.join(ln(X(i), Y(0), X(i), Y(6), '#B9AF9F', 1) + tx(X(i), Y(0) + 17, i, 13, INK) for i in range(9)) + ''.join(ln(X(0), Y(i), X(8), Y(i), '#B9AF9F', 1) + (tx(X(0) - 10, Y(i) + 5, i, 13, INK) if i else '') for i in range(7))
    s += ln(X(0), Y(0), X(8), Y(0), INK, 3) + ln(X(0), Y(0), X(0), Y(6), INK, 3)
    for e in l: s += ln(X(P[e[0]][0]), Y(P[e[0]][1]), X(P[e[1]][0]), Y(P[e[1]][1]), '#1F4E8C', 5)
    if gap: s += ln(X(P[gap[0]][0]), Y(P[gap[0]][1]), X(P[gap[1]][0]), Y(P[gap[1]][1]), RED, 5, '9 9')
    for k, (x, y) in P.items(): s += f"<circle cx='{X(x)}' cy='{Y(y)}' r='6' fill='#1F4E8C' stroke='{INK}'/>" + tx(X(x) + (12 if k != 'A' else -10), Y(y) - 8, k, 17)
    return SV(240, 186, s)
D['g3-draw-2-d-shapes-on-a-grid'] = [Q('A (1, 1), B (3, 4), C (6, 1) make a triangle', 'a triangle', [
    W('Put B at (4, 3)', 'Went up first', 'Used 3 as the up number and 4 as the right number. B is 3 **right** and 4 **up**.', 'Right first, then up.', [
        S('Read the first number', E('B ( ((3)) , 4 )'), '“The first number is 3. Go **3 right**.”'),
        S('Go right, then up', CO(8, 6, pt=[(3, 4, 'B')], ar=[(0, 0, 3, 0), (3, 0, 3, 4)]), '“3 right, then 4 **up**. Put B here.”'),
        S('Plot, join and name', SEG('AB', 'BC', 'CA'), '“A, B, C and back to A. **A triangle**.”')],
        ('To plot (2, 5), do you go 2 right or 5 right first?', '2 right', '5 right'), use='squared paper, a ruler'),
    W('Left one side open', 'Did not go back to A', 'Joined A to B and B to C, then stopped. A shape must be closed.', 'Join the last point to the first one.', [
        S('Join A to B to C', SEG('AB', 'BC'), '“Is the shape closed?” (No) “Show me the open side.”'),
        S('Go back to A', SEG('AB', 'BC', gap='CA'), '“Draw the last side from C back to **A**.”'),
        S('Count and name', SEG('AB', 'BC', 'CA'), '“3 corners, 3 sides, closed. **A triangle**.”')],
        ('Join 4 corners in order and close the shape. How many sides?', '4', '3'), use='squared paper, a ruler'),
    W('Put A at (0, 0)', 'Counted the start as 1', 'Said 1 at the 0 line, so A is 1 square too low and 1 square too far left.', 'Say 0 at the start.', [
        S('Put a finger on 0', CO(8, 6, pt=[(0, 0, '', 'r')]), '“This is the start. We say **zero** here.”'),
        S('Go 1 right and 1 up', CO(8, 6, pt=[(1, 1, 'A')], ar=[(0, 0, 1, 0), (1, 0, 1, 1)]), '“1 jump right. 1 jump up. **A** is here.”'),
        S('Plot, join and name', SEG('AB', 'BC', 'CA'), '“A, B, C and back to A. **A triangle**.”')],
        ('Plot (2, 3). Which number is under your point?', '2', '1'), use='squared paper, a ruler')])]

LG = lambda st, mx: BG(('Day 1', 10), ('Day 2', 30), ('Day 3', 50), ('Day 4', 60), g='line', step=st, max=mx)
D['g3-draw-line-graphs'] = [Q('The data is 10, 30, 50, 60: count in 10s', 'b) 10s', [
    W('a) 1s', 'Always counts in 1s', 'A scale in 1s needs 60 lines to get to 60. The graph does not fit on the paper.', 'Count to the greatest number. How many lines?', [
        S('Find the greatest number', LB(('10', 10), ('30', 30), ('50', 50), ('60', 60)), '“How high must the graph go? To **60**.”'),
        S('Try 1s, then 10s', MM((NL(0, 60, 1, t=[(0, '0'), (60, '60')]), '1s'), (NL(0, 60, 10), '10s'), v=1), '“1s: 60 jumps. Too many. 10s: only **6** jumps.”'),
        S('Draw it in 10s', LG(10, 60), '“Every number is on a line. **10s** is the best scale.”')],
        ('The data is 20, 40, 70 and 80. Count in 1s, 10s or 100s?', '10s', '1s'), use='squared paper'),
    W('c) 100s', 'Chose the biggest jump', 'In 100s the only lines are 0 and 100. All the data is between them, so it is hard to read.', 'The numbers must be easy to read.', [
        S('Try a scale in 100s', LG(100, 100), '“Can you read 30 and 50 on this graph?” (No, only 0 and 100)'),
        S('Look at the data', NL(0, 100, 10, m=[(10, '10', 'r'), (30, '30', 'r'), (50, '50', 'r'), (60, '60', 'r')], t=[(0, '0'), (100, '100')]), '“10, 30, 50, 60. We can count to all of them in **10s**.”'),
        S('Draw it in 10s', LG(10, 60), '“Every number is on a line. **10s** is the best scale.”')],
        ('The data is 30, 50, 80 and 90. Count in 1s, 10s or 100s?', '10s', '100s'), show=2, use='squared paper')])]
