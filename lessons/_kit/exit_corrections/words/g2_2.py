"""Grade 2, second batch: measuring, graphs, shapes, turns, times-tables and division, fractions, scales, mass, volume, time, picture graphs."""
import math
from kit import *

D = {}
INK, RED, BLUE, FILL, YEL = '#1A1614', '#C62828', '#0D47A1', '#7A9AC2', '#F6C96A'


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3, d=''): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def tag(x, y, s): return f"<circle cx='{x:g}' cy='{y:g}' r='11' fill='#fff' stroke='{RED}' stroke-width='2'/>" + tx(x, y + 6, s, 16)
def cross(w, h): return ln(8, 8, w - 8, h - 8, RED, 5) + ln(w - 8, 8, 8, h - 8, RED, 5)


def l_shape(num=(), red=()):
    """The L of the exit slide. num = sides that get a number, red = sides drawn in red (1 to 6, from the left side, clockwise)."""
    P = [(20, 150), (20, 14), (96, 14), (96, 82), (190, 82), (190, 150)]; at = [(36, 88), (58, 36), (80, 54), (138, 104), (174, 122), (105, 143)]
    s = "<path d='M" + 'L'.join(f'{x} {y}' for x, y in P) + f"Z' fill='#CBDDF2' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
    s += ''.join(ln(*P[i - 1], *P[i % 6], RED, 7) for i in red)
    return SV(210, 164, s + ''.join(tx(*at[i - 1], i, 21) for i in num))


BOX = dict(A=(12, 66), B=(196, 66), C=(196, 164), D=(12, 164), E=(72, 18), F=(256, 18), G=(256, 116), H=(72, 116))
BE = ['AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'GH', 'HE', 'AE', 'BF', 'CG', 'DH']
def box3(red=(), num=True, dots=False, faces=()):
    """A rectangular prism with its hidden edges. red = numbers of edges in red (1 to 12: front, back, joining), dots = the 8 corners numbered."""
    P = lambda k: 'M' + 'L'.join(f'{BOX[c][0]} {BOX[c][1]}' for c in k) + 'Z'
    s = f"<path d='{P('ABCD')}' fill='#A9C3E3'/><path d='{P('AEFB')}' fill='#DCE8F5'/><path d='{P('BFGC')}' fill='#7A9AC2'/>"
    for i, e in enumerate(BE, 1):
        if i not in red: s += ln(*BOX[e[0]], *BOX[e[1]], INK, 3, '6 6' if 'H' in e else '')
    for i in red: e = BE[i - 1]; s += ln(*BOX[e[0]], *BOX[e[1]], RED, 6, '2 9' if 'H' in e else '')
    if num:
        for i in red: a, b = (BOX[c] for c in BE[i - 1]); s += tag((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, i)
    if dots: s += ''.join(tag(*BOX[c], i) for i, c in enumerate('ABCDEFGH', 1))
    s += ''.join(tx(x, y, w, 26) for x, y, w in faces)
    return SV(270, 180, s)


def net():
    s = ''; R = [(76, 4, 96, 44, 1), (76, 48, 96, 64, 2), (76, 112, 96, 44, 3), (32, 48, 44, 64, 4), (172, 48, 44, 64, 5), (216, 48, 96, 64, 6)]
    for x, y, w, h, n in R: s += f"<rect x='{x - 26}' y='{y}' width='{w}' height='{h}' fill='{['#DCE8F5', '#A9C3E3', '#7A9AC2'][n % 3]}' stroke='{INK}' stroke-width='3'/>" + tx(x - 26 + w / 2, y + h / 2 + 9, n, 26, INK)
    return SV(292, 160, s)


PY = dict(P=(16, 142), Q=(134, 164), R=(206, 116), S=(88, 98), T=(110, 14)); PE_ = ['PQ', 'QR', 'RS', 'SP', 'TP', 'TQ', 'TR', 'TS']
def pyr(red=(), balls=''):
    """A square-based pyramid. red = straws (1 to 4 round the base, 5 to 8 to the top), balls = corners numbered: PQRS base, T top."""
    P = lambda k: 'M' + 'L'.join(f'{PY[c][0]} {PY[c][1]}' for c in k) + 'Z'
    s = f"<path d='{P('PQT')}' fill='#CBDDF2'/><path d='{P('QRT')}' fill='#A9C3E3'/>"
    for i, e in enumerate(PE_, 1):
        on = i in red; s += ln(*PY[e[0]], *PY[e[1]], RED if on else INK, 6 if on else 3, ('2 9' if on else '6 6') if 'S' in e else '')
    for i in red: a, b = (PY[c] for c in PE_[i - 1]); k = .5 if i < 5 else .56; s += tag(a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, i)
    return SV(224, 180, s + ''.join(tag(*PY[c], i) for i, c in enumerate(balls, 1)))


def turn(q, start=0, letters=True, num=False, way=1):
    """A turn of q quarter turns clockwise (way = -1: the other way) from N (start = 1: from E). num = a number and a right-angle mark in each quarter."""
    c = 104; pt = lambda r, a: (c + r * math.sin(a * math.pi / 180), c - r * math.cos(a * math.pi / 180)); s = f"<circle cx='{c}' cy='{c}' r='70' fill='#fff' stroke='{INK}' stroke-width='3'/>"
    for i in range(q):
        a = (start + i * way) * 90; b = a + 90 * way; (x, y), (u, v) = pt(70, a), pt(70, b)
        s += f"<path d='M{c} {c}L{x:.1f} {y:.1f}A70 70 0 0 {1 if way > 0 else 0} {u:.1f} {v:.1f}Z' fill='{YEL if i % 2 else '#CBDDF2'}' stroke='{INK}' stroke-width='2.5'/>"
        if num: m = pt(42, (a + b) / 2); k = pt(23, (a + b) / 2); x, y = pt(16, a); u, v = pt(16, b); s += tx(m[0], m[1] + 10, i + 1, 26) + f"<path d='M{x:.1f} {y:.1f}L{k[0]:.1f} {k[1]:.1f}L{u:.1f} {v:.1f}' fill='none' stroke='{RED}' stroke-width='3'/>"
    a0 = start * 90; e = a0 + q * 90 * way; g = lambda r, a, w, col: ln(c, c, *pt(r, a), col, w)
    s += g(64, a0, 5, INK)
    if q:
        s += g(58, e, 7, RED); x, y = pt(68, e); p1, p2 = pt(50, e - 11), pt(50, e + 11)
        s += f"<path d='M{x:.1f} {y:.1f}L{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}Z' fill='{RED}'/>"
    if letters: s += ''.join(tx(x, y, k, 24, RED if q and i == (start + q * way) % 4 else INK) for i, (x, y, k) in enumerate([(c, 26, 'N'), (192, 112, 'E'), (c, 200, 'S'), (15, 112, 'W')]))
    return SV(208, 208, s)


def pairs(n, ring=True):
    s = ''; k = n // 2
    for i in range(k):
        x = 20 + i * 36
        if ring: s += f"<rect x='{x - 16}' y='6' width='32' height='72' rx='16' fill='#EAF1FB' stroke='{BLUE}' stroke-width='2.5'/>"
        s += ''.join(f"<circle cx='{x}' cy='{y}' r='11' fill='{FILL}' stroke='{INK}' stroke-width='1.6'/>" for y in (25, 59)) + (tx(x, 100, i + 1, 19) if ring else '')
    if n % 2: x = 24 + k * 36; s += f"<circle cx='{x}' cy='25' r='11' fill='{YEL}' stroke='{INK}' stroke-width='1.6'/>" + (f"<circle cx='{x}' cy='25' r='17' fill='none' stroke='{RED}' stroke-width='3'/>" if ring else '')
    return SV(12 + (k + n % 2) * 36 + 8, 108 if ring else 84, s)


def tl(pts, js, W=300):
    """A time line: pts = [(minute, word)], js = [(from, to, word)]."""
    a, b = pts[0][0], pts[-1][0]; at = lambda v: 34 + (v - a) / (b - a) * (W - 68); s = ln(8, 92, W - 8, 92)
    for f1, t1, w in js:
        x, y = at(f1), at(t1); s += f"<path d='M{x:.1f} 88Q{(x + y) / 2:.1f} 26 {y - 4:.1f} 80' fill='none' stroke='#1F4E8C' stroke-width='3.5'/><path d='M{y:.1f} 90L{y - 13:.1f} 82L{y - 2:.1f} 73Z' fill='#1F4E8C'/>" + tx((x + y) / 2, 40, w, 20)
    return SV(W, 130, s + ''.join(ln(at(v), 84, at(v), 100) + tx(at(v), 123, w, 20, INK) for v, w in pts))


def circle_cut(lines, bad=False, fill=True):
    """A circle (center 90, 90, radius 76) with straight cuts."""
    s = f"<circle cx='90' cy='90' r='76' fill='{'#CBDDF2' if fill else '#fff'}' stroke='{INK}' stroke-width='4'/><circle cx='90' cy='90' r='4.5' fill='{INK}'/>" + ''.join(ln(*q, INK, 4) for q in lines)
    return SV(180, 180, s + (cross(180, 180) if bad else ''))
def cut(a): x, y = 76 * math.sin(math.radians(a)), 76 * math.cos(math.radians(a)); return (round(90 - x, 1), round(90 + y, 1), round(90 + x, 1), round(90 - y, 1))


# ---------------------------------------------------------------- reteaches for more than one question
def jumps(k, n, **o): return NL(0, k * n, k, j=[(i * k, i * k + k, str(i + 1)) for i in range(n)], **o)


# ================================================================ measuring and graphs
D['g2-measure-and-draw-accurately'] = [Q('The line is 7 cm long', '7 cm', [
    W('8 cm', 'Counted the marks', 'Counted the marks 0, 1, 2 ... 7. That is **8** marks, but only 7 spaces.', 'Count the spaces, not the marks.', [
        S('Start at 0', RL(9, (0, 7)), '“The line starts at **0**. 0 is the start, not 1 cm.”'),
        S('Count the jumps', NL(0, 9, 1, j=[(i, i + 1, str(i + 1)) for i in range(7)]), '“Each jump is 1 cm. 1, 2, 3, 4, 5, 6, **7** jumps.”'),
        S('Read the end', RL(9, (0, 7), w='7 cm'), '“It starts at 0 and stops at 7. The line is **7 cm**.”')],
        ('Draw a line from 0 to 5 on a ruler. How long is it?', '5 cm', '6 cm'), use='a ruler'),
    W('9 cm', 'Read the end of the ruler', 'Read **9**, the last number on the ruler, not the number where the line stops.', 'Put a finger where the line stops.', [
        S('Trace the line', RL(9, (0, 7)), '“Move your finger along the line. Stop when it stops.”'),
        S('Go down to the ruler', NL(0, 9, 1, m=[(0, 'start', 'b'), (7, 'stop', 'r')]), '“Go down from the end of the line. What number? **7**.”'),
        S('Write the length', RL(9, (0, 7), w='7 cm'), '“The ruler goes to 9. The line stops at 7. It is **7 cm**.”')],
        ('Use a 10 cm ruler. Draw a line from 0 to 6. How long is it?', '6 cm', '10 cm'), use='a ruler'),
    W('70 cm', 'Counted the small spaces', 'Counted the small spaces. 10 small spaces make 1 cm, so **70** small spaces are 7 cm.', 'The big numbers count cm.', [
        S('Look at 1 cm', RL(3, (0, 1), sub=10), '“From 0 to 1 is 1 cm. It has 10 small spaces in it.”'),
        S('Jump on the big numbers', NL(0, 9, 1, j=[(i, i + 1, str(i + 1)) for i in range(7)]), '“Jump from big number to big number. **7** jumps.”'),
        S('Write the length', RL(9, (0, 7), w='7 cm'), '“7 big jumps. The line is **7 cm**.”')],
        ('Draw a line from 0 to 4 on a ruler. How many cm?', '4 cm', '40 cm'), use='a ruler')])]

PT3 = (('Saad', 8), ('Ali', 6), ('Talal', 3))
D['g2-interpret-bar-charts'] = [Q('Ali got 6 points', '6', [
    W('8 or 3', 'Read the wrong bar', 'Read the bar for Saad (**8**) or Talal (**3**), not the bar for Ali.', 'Find the name first. Then go up its bar.', [
        S('Find the name', BG(*PT3, max=10), '“Read the names under the bars. Point to **Ali**.”'),
        S('Go up the bar, then across', BG(*PT3, max=10, hi=1), '“Go up to the top of the bar. Go across to the number.”'),
        S('Say it in a sentence', TB(['Name', 'Points'], ['Ali', '6'], h=1, hi=[(1, 1)]), '“Ali got **6** points.”')],
        ('Draw bars: Red 4, Blue 7, Green 2. How many for Blue?', '7', '4 or 2'), use='a ruler to go across'),
    W('7', 'Counted 0 as 1', 'Counted the lines up to the top of the bar, and counted the 0 line too: **7** lines.', '0 is the start. Count the jumps up.', [
        S('Start at 0', BG(('Ali', 6), max=10), '“The bar starts at **0**. 0 means no points yet.”'),
        S('Count the jumps up', NL(0, 10, 1, j=[(i, i + 1, str(i + 1)) for i in range(6)]), '“From 0, jump 1, 2, 3, 4, 5, **6**.”'),
        S('Read across to check', BG(*PT3, max=10, hi=1), '“The top is level with 6. Ali got **6** points.”')],
        ('Draw a bar from 0 up to 4. How many does it show?', '4', '5'), use='a ruler to go across'),
    W('17', 'Added all the bars', 'Added every bar: **8 + 6 + 3 = 17**. The question asks for Ali only.', 'Circle the name in the question.', [
        S('Circle the name', E('How many points', 'did ((Ali)) get?'), '“Who is the question about? Only **Ali**.”'),
        S('Look at 1 bar', BG(*PT3, max=10, hi=1), '“Cover the other bars. Read across from the top.”'),
        S('Write the number', TB(['Saad', 'Ali', 'Talal'], ['8', '6', '3'], h=1, hi=[(1, 1)]), '“Ali got **6** points.”')],
        ('Draw bars: Red 4, Blue 7, Green 2. How many for Blue?', '7', '13'), use='paper to cover the other bars')])]

AP2 = lambda n, **o: BG(('Apple', 3), ('Pear', n), max=6, **o)
D['g2-draw-bar-charts'] = [Q('The bar for Pear goes up to 5', 'a bar up to 5', [
    W('Bar up to 4', 'Counted 0 as 1', 'Counted 5 lines but started with the 0 line: 0, 1, 2, 3, 4. The bar stops at **4**.', '0 is the start. Go up 5 jumps.', [
        S('Start at 0', AP2(0), '“The bar for Pear starts at **0**. Nobody is counted yet.”'),
        S('Go up 5 jumps', NL(0, 6, 1, j=[(i, i + 1, str(i + 1)) for i in range(5)]), '“1 jump for each child: 1, 2, 3, 4, **5**.”'),
        S('Draw the top at 5', AP2(5, hi=1), '“The top of the bar is level with **5**.”')],
        ('Draw a bar for 4 children. Where is the top?', 'at 4', 'at 3'), use='squared paper, a ruler'),
    W('Bar up to 6', 'Went to the top of the graph', 'Drew the bar to the top line of the graph, **6**. Pear has only 5 children.', 'Find 5 first. Then draw.', [
        S('Read the number', OB((5, 'c', 'b', 'Pear')), '“5 children chose pear. How high is the bar? **5**.”'),
        S('Find 5 at the side', NL(0, 6, 1, m=[(5, '5', 'r')]), '“Find 5. It is not the last number. Mark it.”'),
        S('Stop at 5', AP2(5, hi=1), '“Draw the top line at **5**. Then draw the sides.”')],
        ('A graph goes up to 6. Draw a bar for 2. Where is the top?', 'at 2', 'at 6'), use='squared paper, a ruler'),
    W('Bar up to 3', 'Copied the Apple bar', 'Made the bar the same as Apple: **3**. Each bar has its own number.', 'Each bar has its own number.', [
        S('Match name and number', TB(['Fruit', 'Children'], ['Apple', '3'], ['Pear', '5'], h=1, hi=[(2, 1)]), '“Apple has 3. Pear has **5**. Not the same.”'),
        S('Start at 0, go up 5', NL(0, 6, 1, j=[(i, i + 1, str(i + 1)) for i in range(5)]), '“Count 5 jumps up from 0.”'),
        S('Draw the Pear bar', AP2(5, hi=1), '“The Pear bar goes up to **5**. It is taller than Apple.”')],
        ('Red is 2. Draw the bar for Blue: 4 children. Top?', 'at 4', 'at 2'), show=2, use='squared paper, a ruler')])]

def TY(n):
    """Tally marks, every 5th one across."""
    s = ''; g = lambda k: 14 + k // 5 * 74 + k % 5 * 13
    for k in range(n): x = g(k); s += ln(x - 58, 62, x - 6, 22, RED if n == 5 else INK, 5) if k % 5 == 4 else ln(x, 12, x, 72, INK, 5)
    return SV(14 + (n - 1) // 5 * 74 + 58, 84, s)
D['g2-collect-and-represent-data'] = [Q('13 in tally marks', '2 groups of 5 and 3 more', [
    W('13 in a row', 'No groups of 5', 'Drew 13 single marks. The number is right, but it is hard to count.', 'Every mark number 5 goes across.', [
        S('Count 13 things', OB((13, 'c', 'b'), per=5), '“Put the counters in rows of 5. 5, 10, 11, 12, **13**.”'),
        S('Make 1 group of 5', TY(5), '“1, 2, 3, 4. Number **5** goes across.”'),
        S('Show 13', TY(13), '“5, 10, 11, 12, **13**. 2 groups of 5 and 3 more.”')],
        ('Show 8 with tally marks.', '1 group of 5 and 3 more', '8 marks in a row'), use='craft sticks'),
    W('6 in each group', '5 marks and 1 across', 'Drew 5 marks and then 1 across. That group is **6**, not 5.', '4 marks up, then 1 across. That is 5.', [
        S('Draw 4 marks', TY(4), '“1, 2, 3, 4. Now **stop**.”'), S('Number 5 goes across', TY(5), '“The line across is number **5**. It is not an extra one.”'),
        S('Show 13', TY(13), '“5, 10, 11, 12, **13**. 2 groups of 5 and 3 more.”')],
        ('Show 6 with tally marks.', '1 group of 5 and 1 more', '5 up, 1 across, 1 more'), use='craft sticks')], short='Show 13'),
    Q('1 circle = 1 child, so 5 circles show 5 children', '5', [
    W('1', 'Used 1 circle for all 5', 'Thought 1 circle shows all 5 children. The key says 1 circle is only **1** child.', 'Read the key. Draw 1 circle for each child.', [
        S('Read the key', OB((1, 'c', 'y', '1 child =')), '“1 circle is **1** child.”'),
        S('Match them', OB((5, 'heart', 'r', 'children'), (5, 'c', 'y', 'circles'), match=1), '“1 child, 1 circle. 1 child, 1 circle ...”'),
        S('Count the circles', OB((5, 'c', 'y'), num=1), '“1, 2, 3, 4, **5**. 5 circles show 5 children.”')],
        ('1 circle = 1 child. How many circles show 8 children?', '8', '1'), use='counters')], short='How many circles?')]

FR_T = lambda hi: TB(['', 'Class 3', 'Class 4', 'Total'], ['Football', '22', '18', '40'], ['Rugby', '12', '8', '20'], h=1, z=20, hi=hi)
D['g2-two-way-tables'] = [Q('Football 40, Rugby 20: 20 more', '20', [
    W('10', 'Used only 1 class', 'Used only one class: **22 − 12 = 10** (or **18 − 8 = 10**). The question asks about all the children.', 'Use the Total column.', [
        S('Find the Total column', FR_T([(None, 3)]), '“All the children are in the **Total**. That is both classes.”'),
        S('Compare the 2 totals', LB(('Football', 40, 'b', '40'), ('Rugby', 20, 'y', '20')), '“Football 40. Rugby 20. How many **more**?”'),
        S('Subtract', BM([(20, '20', 'y'), (20, '?', 'd')], top='40'), '“**40 − 20 = 20**. 20 more children chose Football.”')],
        ('Red: 14 and 16, total 30. Blue: 4 and 6, total 10. How many more red?', '20', '10'), show=0),
    W('60', 'Added the totals', 'Added: **40 + 20 = 60**. "How many more" asks for the difference.', '"How many more" means subtract.', [
        S('Circle the words', E('How many **more**', 'chose Football?'), '“How many **more**? We compare 2 numbers.”'),
        S('Put the bars side by side', LB(('Football', 40, 'b', '40'), ('Rugby', 20, 'y', '20')), '“Football is longer. How much longer?”'),
        S('Find the gap', BM([(20, '20', 'y'), (20, '?', 'd')], top='40'), '“**40 − 20 = 20**. 20 more chose Football.”')],
        ('50 children like cats. 30 like dogs. How many more like cats?', '20', '80'), use='linking cubes')], short='How many more?'),
    Q('12 − 7 = 5', '5', [
    W('19', 'Added the total and the part', 'Added: **12 + 7 = 19**. But 12 is the total. A part cannot be more than the total.', 'The total is the whole. Take away the part.', [
        S('Show the total', R(12, 7, '?', 'w', (7, 5)), '“12 is all of it. 7 is one part.”'),
        S('Take away the part you know', OB((12, 'c', 'b', '', 7), per=6), '“I have 12. I take away 7. **5** are left.”'),
        S('Check the parts', E('12 − 7 = **5**', '7 + 5 = 12'), '“7 and 5 make 12. The missing part is **5**.”')],
        ('A row total is 15. One part is 9. Find the other part.', '6', '24'), use='12 counters')], short='The missing part')]


# ================================================================ shapes and turns
def rect24(lines=False):
    s = f"<rect x='6' y='6' width='240' height='120' fill='#FFF1C9' stroke='{INK}' stroke-width='5'/>"
    for x in (66, 126, 186): s += ln(x, 8, x, 20) + ln(x, 112, x, 124)
    s += ln(8, 66, 20, 66) + ln(232, 66, 244, 66)
    if lines: s += ''.join(ln(x, 8, x, 124, RED, 4) for x in (66, 126, 186)) + ln(8, 66, 244, 66, RED, 4)
    return SV(252, 132, s)
D['g2-partition-a-rectangle-into-rows-and-columns-of-squares'] = [Q('2 rows and 4 columns make 8 squares', '8 squares', [
    W('Different sizes', 'Did not use the small marks', 'Drew the lines without using the small marks, so some squares are big and some are small.', 'Join each mark to the mark across from it.', [
        S('Find the small marks', rect24(), '“Each small mark shows where a line goes.”'),
        S('Join mark to mark', rect24(True), '“Put the ruler on 2 marks. Draw. 3 lines down, 1 line across.”'),
        S('Check and count', A(2, 4, sq=1, num=1), '“All the same size? Yes. 2 rows, 4 columns, **8 squares**.”')],
        ('Draw a rectangle. Make 2 rows and 3 columns. Count.', '6 equal squares', 'big and small squares'), use='a ruler'),
    W('6', 'Added rows and columns', 'Added the 2 numbers: **2 + 4 = 6**. Rows and columns are not squares.', '2 rows of 4 is 4 + 4.', [
        S('Show 1 row', A(1, 4, sq=1, num=1), '“1 row has **4** squares.”'), S('Show 2 rows', A(2, 4, sq=1, s=1), '“Another row of 4. **4 + 4**, not 2 + 4.”'),
        S('Count every square', A(2, 4, sq=1, num=1), '“**4 + 4 = 8**. There are **8 squares**.”')],
        ('A rectangle has 2 rows and 5 columns. How many squares?', '10', '7'), use='square tiles'),
    W('4', 'Counted only 1 row', 'Counted the squares in the top row, **4**, and stopped. There are 2 rows.', 'Count all the rows.', [
        S('Count the top row', A(2, 4, sq=1, s=1), '“The top row has 4. Is that all of them?” (No)'), S('Keep counting', A(2, 4, sq=1, num=1), '“1, 2, 3, 4 ... now the next row: 5, 6, 7, **8**.”'),
        S('Write the sum', E('4 + 4 = **8**'), '“2 rows of 4. There are **8 squares**.”')],
        ('A rectangle has 2 rows and 5 columns. How many squares?', '10', '5'), use='square tiles')])]

D['g2-understand-the-whole'] = [Q('3 thirds = 1 whole', '3 thirds', [
    W('1', 'Counted the whole bar', 'Counted the bar as **1**. The question asks how many thirds are in it.', 'Count the parts: 1 third, 2 thirds, 3 thirds.', [
        S('Look at 1 part', FR((1, 3)), '“3 equal parts. This is 1 part. It is **1 third**.”'), S('Count the thirds', FR((1, 3, '1'), (2, 3, '2'), (3, 3, '3')), '“1 third, 2 thirds, **3 thirds**.”'),
        S('See the whole', FR((3, 3), (1, 1, '', 'y')), '“All 3 parts are shaded. **3 thirds** = 1 whole.”')],
        ('A bar has 4 equal parts. All are shaded. How many fourths?', '4', '1'), use='fraction strips')], short='How many thirds?'),
    Q('1 half and 1 half make 1 whole', '1 half', [
    W('2 halves', 'Forgot 1 half is shaded', 'Said how many halves make a whole: **2**. But 1 half is shaded already.', '1 half is there. Add only what is missing.', [
        S('See what we have', FR((1, 2)), '“How much is shaded? **1 half**.”'), S('Find the empty part', BM([(1, '1 half', 'b'), (1, '?', 'w')], top='1 whole'), '“How many parts are still white? **1** part.”'),
        S('Fill it', BM([(1, '1 half', 'b'), (1, '1 half', 'y')], top='1 whole'), '“1 half and **1 half** more make 1 whole.”')],
        ('1 third is shaded. How much more makes 1 whole?', '2 thirds', '3 thirds'), use='fraction strips'),
    W('1 third', 'Used the wrong name', 'Used the name for 3 equal parts. This bar has 2 equal parts, so each part is **1 half**.', 'Count the equal parts. Then name them.', [
        S('Count the equal parts', FR((1, 2)), '“How many equal parts? **2**.”'), S('Match the name', FR((1, 2, 'half'), (1, 3, 'third')), '“2 equal parts are **halves**. 3 equal parts are thirds.”'),
        S('Fill the bar', BM([(1, '1 half', 'b'), (1, '1 half', 'y')], top='1 whole'), '“1 half and **1 half** more make 1 whole.”')],
        ('A bar has 3 equal parts. What do we call 1 part?', '1 third', '1 fourth'), use='fraction strips')], short='How much more?')]

D['g2-recognise-and-describe-2d-shapes'] = [Q('It is a hexagon. It has 6 straight sides', 'hexagon, 6 sides', [
    W('Pentagon', 'Missed a side', 'Counted **5** sides. The short sides inside the corner are easy to miss.', 'Mark the start. Number every side.', [
        S('Mark where you start', l_shape([1], [1]), '“Put a mark on the first side. Go round from here.”'), S('Look inside the corner', l_shape([3, 4], [3, 4]), '“There are **2** sides here. Count both of them.”'),
        S('Number every side', l_shape(range(1, 7)), '“1, 2, 3, 4, 5, **6**. 6 straight sides is a **hexagon**.”')],
        ('Draw a big letter T as a shape. How many straight sides?', '8', '7'), use='a pencil to mark each side'),
    W('L shape', 'Named what it looks like', 'Said what it looks like. In math, the name comes from the number of **sides**.', 'Count the sides. The number gives the name.', [
        S('Count the sides', l_shape(range(1, 7)), '“It looks like an L. How many straight sides? **6**.”'), S('Find the name', TB(['Sides', 'Name'], ['4', 'quadrilateral'], ['5', 'pentagon'], ['6', 'hexagon'], h=1, z=19, hi=[(3, None)]), '“6 sides is a **hexagon**.”'),
        S('Compare 2 hexagons', SH(dict(t='hexagon', l='6 sides'), dict(t='L', c='y', l='6 sides')), '“They look different. Both have 6 sides. Both are **hexagons**.”')],
        ('Draw a house shape with 5 straight sides. Math name?', 'pentagon', 'house'), use='shape cards'),
    W('Rectangle', 'Saw the square corners', 'Saw square corners and said rectangle. A rectangle has only **4** sides.', 'A rectangle has 4 sides. Count them.', [
        S('Count a rectangle', MS([(0, 0), (90, 0), (90, 80), (0, 80)], w=['1', '2', '3', '4'], c='b'), '“A rectangle has square corners and **4** sides.”'), S('Count this shape', l_shape(range(1, 7)), '“This has square corners too. How many sides? **6**.”'),
        S('Name it', TB(['Sides', 'Name'], ['4', 'quadrilateral'], ['6', 'hexagon'], h=1, z=19, hi=[(2, None)]), '“It has 6 straight sides. It is a **hexagon**.”')],
        ('A shape has square corners and 8 straight sides. Name it.', 'octagon', 'rectangle'), use='shape cards')])]

D['g2-recognise-and-describe-3d-shapes'] = [Q('6 faces, 12 edges, 8 vertices', '6, 12 and 8', [
    W('3 faces', 'Counted only what we see', 'Counted the 3 faces we can see. **3** more are at the back, the bottom and the side.', 'Count the faces in pairs.', [
        S('Count what we see', box3(faces=((136, 150, '1'), (134, 51, '2'), (226, 100, '3'))), '“In the picture we see 3 faces. Can a box have only 3?” (No)'),
        S('Count in pairs', TB(['front', 'back'], ['top', 'bottom'], ['left', 'right']), '“Turn a real box. Each face has a partner. 2, 4, **6**.”'),
        S('Open the box', net(), '“Now I see them all. A rectangular prism has **6 faces**.”')],
        ('Hold up a cube. How many faces does it have?', '6', '3'), use='a real box'),
    W('9 edges', 'Missed the hidden edges', 'Counted the 9 edges we can see. The **3** dashed edges are at the back.', '4 in front, 4 at the back, 4 joining.', [
        S('Count the front', box3([1, 2, 3, 4]), '“The front face has **4** edges.”'), S('Count the back', box3([5, 6, 7, 8]), '“The back face has 4 too. Some are hidden. 5, 6, 7, **8**.”'),
        S('Count the joining edges', box3([9, 10, 11, 12]), '“4 more join front and back. 9, 10, 11, 12. **12 edges**.”')],
        ('Hold up a cube. How many edges does it have?', '12', '9'), use='a real box'),
    W('12 vertices', 'Mixed up the 2 words', 'Wrote **8** edges and **12** vertices: the numbers changed places. An edge is a line. A vertex is a **corner point**.', 'Edge: a line. Vertex: a corner.', [
        S('Touch the vertices', box3(dots=True), '“A vertex is a corner point. Touch each one. **8 vertices**.”'), S('Run along the edges', box3(range(1, 13)), '“An edge is a line where 2 faces meet. **12 edges**.”'),
        S('Match word and number', TB(['faces', 'flat', '6'], ['edges', 'lines', '12'], ['vertices', 'corners', '8'], hi=[(None, 2)]), '“**6 faces, 12 edges, 8 vertices**.”')],
        ('A pyramid with a square base: how many edges and vertices?', '8 edges, 5 vertices', '5 edges, 8 vertices'), show=2, use='a real box')])]

D['g2-turns-and-angles'] = [Q('A quarter turn clockwise from N ends at E', 'E', [
    W('W', 'Turned the other way', 'Made a quarter turn **counterclockwise**, to the left. Clockwise goes the other way.', 'Clockwise: the way the clock hands go.', [
        S('Watch the clock', CK((None, 0, 'start'), (None, 15, 'clockwise')), '“The hand goes from 12 to 3. This way is **clockwise**.”'), S('Turn the same way', turn(1), '“Start at N. Turn like the clock, 1 quarter.”'),
        S('Do it with your body', TB(['N', 'E', 'S', 'W'], hi=[(0, 1)], z=30), '“Stand up. Face N. Turn right. You face **E**.”')],
        ('Face E. Make a quarter turn clockwise. Where do you face?', 'S', 'N'), use='a clock, N E S W cards on the walls'),
    W('S', 'Made a half turn', 'Turned too far: 2 quarter turns. That is a **half** turn.', 'A quarter turn stops at the next letter.', [
        S('See a half turn', turn(2), '“2 quarters is a half turn. It goes from N to S. Too far.”'), S('See a quarter turn', turn(1), '“1 quarter turn stops at the **next** letter.”'),
        S('Say the letters', TB(['N', 'E', 'S', 'W'], hi=[(0, 1)], z=30), '“From N, clockwise, the next letter is **E**.”')],
        ('Face E. Make a quarter turn clockwise. Where do you face?', 'S', 'W'), use='N E S W cards on the walls'),
    W('N', 'Wrote where the turn starts', 'Circled where Aisha faces **before** the turn. The question asks where she faces now.', 'Start is N. Now turn, then look.', [
        S('Find the start', turn(0), '“Before the turn, Aisha faces **N**.”'), S('Make the turn', turn(1), '“Now make a quarter turn clockwise.”'),
        S('Say start and end', TB(['Start', 'Now'], ['N', 'E'], h=1, z=32, hi=[(1, 1)]), '“She starts at N. **Now** she faces **E**.”')],
        ('Face S. Make a quarter turn clockwise. Where do you face?', 'W', 'S'), use='N E S W cards on the walls')])]

D['g2-make-3d-shapes'] = [Q('Square-based pyramid: 8 straws, 5 clay balls', '8 straws, 5 balls', [
    W('4 straws', 'Counted only the base', 'Counted only the **4** straws round the square base. The pyramid needs straws that go up too.', '4 round the base and 4 to the top.', [
        S('Make the base', pyr([1, 2, 3, 4]), '“The square base needs **4** straws.”'), S('Go up to the top', pyr([5, 6, 7, 8]), '“1 straw from each corner to the top. **4** more.”'),
        S('Add them', pyr(range(1, 9)), '“**4 + 4 = 8**. We need **8 straws**. And 5 clay balls.”')],
        ('The base is a triangle. How many straws for this pyramid?', '6', '3'), use='straws and clay'),
    W('4 clay balls', 'Forgot the top', 'Counted the **4** corners of the base and forgot the point at the top.', '4 corners at the base and 1 at the top.', [
        S('Put balls at the base', pyr(balls='PQRS'), '“The square base has 4 corners. **4** balls.”'), S('Join the top', pyr([5, 6, 7, 8]), '“These 4 straws meet at the top. What holds them?” (a ball)'),
        S('Count all the balls', pyr(balls='PQRST'), '“1, 2, 3, 4 and **5** at the top. **5 clay balls**. And 8 straws.”')],
        ('The base is a triangle. How many balls for this pyramid?', '4', '3'), show=2, use='straws and clay')], short='The pyramid'),
    Q('A rectangular prism needs 12 straws', 'True', [
    W('False', 'Missed the hidden edges', 'Counted 9 edges we can see, or the 8 corners. A straw is an **edge**. There are 12.', '4 in front, 4 at the back, 4 joining.', [
        S('Make the front', box3([1, 2, 3, 4]), '“1 straw for each edge. The front needs **4**.”'), S('Make the back', box3([5, 6, 7, 8]), '“The back needs 4 too. That is **8**.”'),
        S('Join them', box3([9, 10, 11, 12]), '“4 more straws join them. That is **12**. It is **True**.”')],
        ('True or false: a cube needs 12 straws.', 'True', 'False'), show=2, use='straws and clay')], short='True or false?')]

D['g2-right-angles'] = [Q('Half turn: 2 right angles. Three-quarter turn: 3', '2 and 3', [
    W('2 and 4', 'Counted a full turn', 'Wrote 4 for the three-quarter turn. **4** right angles is a full turn.', 'Three quarters: count 3 of the 4 parts.', [
        S('Count a full turn', turn(4, letters=False, num=True), '“All the way round is **4** right angles. That is a full turn.”'), S('Stop after 3 quarters', turn(3, letters=False, num=True), '“Three-quarter turn: 1, 2, **3**. One part is empty.”'),
        S('Write both', TB(['Turn', 'Right angles'], ['half', '2'], ['three-quarter', '3'], h=1, z=20, hi=[(1, 1), (2, 1)]), '“A half turn is **2**. A three-quarter turn is **3**.”')],
        ('Clockwise from 12 to 9 on a clock. How many right angles?', '3', '4'), use='a paper right angle'),
    W('1 and 3', 'Counted a half turn as 1', 'Counted the half turn as 1 turn. A half turn has **2** right angles in it.', 'Put the right angle in the turn 2 times.', [
        S('Show 1 right angle', turn(1, letters=False, num=True), '“A quarter turn is **1** right angle.”'), S('Make a half turn', turn(2, letters=False, num=True), '“A half turn is 2 quarters. **2** right angles.”'),
        S('Make a three-quarter turn', turn(3, letters=False, num=True), '“1 more quarter. The answers are **2 and 3**.”')],
        ('Clockwise from 12 to 6 on a clock. How many right angles?', '2', '1'), use='a paper right angle')])]

G52 = ('bbbbb..', 'bbbbb..', '.......')
D['g2-draw-polygons'] = [Q('A rectangle 5 squares long and 2 squares wide', '5 long, 2 wide', [
    W('4 squares long', 'Counted dots, not squares', 'Counted 5 **corners** of the squares along the line. That is only 4 squares long.', 'Count the squares, not the corners.', [
        S('Count the squares', SQ('bbbbb..', num=1), '“Put a finger **in** each square: 1, 2, 3, 4, 5.”'), S('Count the jumps', NL(0, 7, 1, t=[(0, 'start')], j=[(i, i + 1, str(i + 1)) for i in range(5)]), '“The first corner is the start. Then make **5** jumps.”'),
        S('Draw 5 long, 2 wide', SQ(*G52), '“**5** squares long and **2** squares wide.”')],
        ('On squared paper, draw a rectangle 4 squares long, 3 wide.', '4 by 3 squares', '3 by 2 squares'), use='squared paper, a ruler'),
    W('3 squares wide', 'Filled the whole height', 'Drew the rectangle from the top of the grid to the bottom: **3** squares wide, not 2.', 'Count 2 squares down, then stop.', [
        S('Count along', SQ('bbbbb..', '.......', '.......', num=1), '“5 squares long. 1, 2, 3, 4, **5**.”'), S('Count down', SQ('b......', 'b......', '.......', num=1), '“2 squares wide. 1, **2**. Stop. 1 row stays empty.”'),
        S('Draw 5 long, 2 wide', SQ(*G52), '“**5** squares long and **2** squares wide.”')],
        ('The grid is 4 squares high. Draw a rectangle 6 long, 2 wide.', '6 by 2 squares', '6 by 4 squares'), use='squared paper, a ruler'),
    W('Not closed', 'Did not close the shape', 'The last side does not meet the first side. A rectangle has **4** sides that all join.', 'Finish where you started.', [
        S('Mark 4 corners', CO(7, 3, nonum=1, pt=[(1, 0, ''), (6, 0, ''), (6, 2, ''), (1, 2, '')]), '“Put 4 dots: 5 squares apart, then 2 squares apart.”'), S('Join them in order', CO(7, 3, nonum=1, ar=[(1, 0, 6, 0), (6, 0, 6, 2), (6, 2, 1, 2), (1, 2, 1, 0)]), '“Use a ruler. Go round and come back to the **first** dot.”'),
        S('Check: no gaps', CO(7, 3, nonum=1, pg=[([(1, 0), (6, 0), (6, 2), (1, 2)], 'b')]), '“4 sides, 4 corners, no gaps. **5** long and **2** wide.”')],
        ('Draw a triangle. Do all the sides join?', 'Yes, 3 sides that join', 'a gap in a corner'), use='squared paper, a ruler')])]


# ================================================================ groups, odd and even, bar models
D['g2-multiplication-equal-groups'] = [Q('4 equal groups of 3 make 12', '12', [
    W('4', 'Counted the groups', 'Counted the **4** circles, not the things in them.', 'Altogether means all the things.', [
        S('Count the groups', G(3, 3, 3, 3), '“How many groups? 4. How many in each group? 3.”'), S('Count the things', G(3, 3, 3, 3, w=['3', '6', '9', '12']), '“Count in 3s: 3, 6, 9, **12**.”'),
        S('Write it', E('3 + 3 + 3 + 3 = **12**'), '“4 groups. **12** altogether.”')],
        ('Draw 5 equal groups of 2. How many altogether?', '10', '5'), use='counters'),
    W('7', 'Added the 2 numbers', 'Added: **4 + 3 = 7**. The 4 tells how many groups, not how many things.', '4 groups of 3 is 3 + 3 + 3 + 3.', [
        S('Make 1 group', G(3), '“1 group has 3 things.”'), S('Make 4 groups', G(3, 3, 3, 3, w='3'), '“4 groups. I add **3 four times**, not 4 + 3.”'),
        S('Jump in 3s', jumps(3, 4), '“4 jumps of 3: 3, 6, 9, **12**.”')],
        ('Draw 5 equal groups of 2. How many altogether?', '10', '7'), use='counters'),
    W('16', 'Put 4 in each group', 'Drew **4** in each circle, so 4 groups of 4. There should be 3 in each.', '4 circles. 3 in each circle.', [
        S('Read the 2 numbers', E('**4** groups', 'of **3**'), '“The first number is the groups. The second is in each group.”'), S('Put 3 in each circle', G(3, 3, 3, 3, w='3'), '“How many circles? 4. How many in each? **3**.”'),
        S('Count in 3s', jumps(3, 4), '“3, 6, 9, 12. There are **12** altogether.”')],
        ('Draw 5 equal groups of 2. How many altogether?', '10', '25'), use='counters')])]

D['g2-odd-and-even-numbers'] = [Q('15: 7 pairs, 1 left over, so 15 is odd', 'odd', [
    W('7', 'Wrote the number of pairs', 'Counted **7** pairs well, but the question asks: odd or even?', '1 left over means odd.', [
        S('Make the pairs', pairs(15), '“7 pairs. That is not the answer yet.”'), S('Look for 1 left over', TB(['0 left over', 'even'], ['1 left over', 'odd'], hi=[(1, None)]), '“Is there 1 left over? Yes. That is **odd**.”'),
        S('Say the sentence', E('15 is **odd**'), '“15 has 7 pairs and 1 left over. 15 is **odd**.”')],
        ('Is 13 odd or even?', 'odd', '6'), use='15 counters'),
    W('Even', 'Forgot the one left over', 'Saw many pairs and said even. But **1** counter has no partner.', 'Even: every counter has a partner.', [
        S('Look at an even number', pairs(14), '“14: every counter has a partner. 14 is **even**.”'), S('Put 1 more', pairs(15), '“15: this one has **no partner**. 1 is left over.”'),
        S('Name it', E('14 is even', '15 is **odd**'), '“1 left over, so 15 is **odd**.”')],
        ('Is 13 odd or even?', 'odd', 'even'), use='15 counters'),
    W('8 pairs', 'Counted 1 alone as a pair', 'Counted the last counter as a pair. A pair is **2**, so there are 7 pairs.', 'A pair has 2. 1 alone is left over.', [
        S('Show a pair', OB((2, 'c', 'b', '1 pair')), '“A pair is **2** counters.”'), S('Circle only the pairs', pairs(15), '“1, 2, 3, 4, 5, 6, **7** pairs. The last one is alone.”'),
        S('Write it', TB(['Pairs', 'Left over'], ['7', '1'], h=1, z=30, hi=[(1, 1)]), '“7 pairs and 1 left over. 15 is **odd**.”')],
        ('Put 11 counters in pairs. How many pairs? How many left?', '5 pairs, 1 left', '6 pairs, 0 left'), use='15 counters')])]

D['g2-solve-one-step-word-problems-using-bar-models'] = [Q('63 − 28 = 35 fish are left', '35', [
    W('91', 'Added', 'Added the 2 numbers: **63 + 28 = 91**. But 63 is all the fish, so 63 goes on top.', '63 is the whole. 28 is one part.', [
        S('Tell the story', E('63 fish', '28 are **sold**'), '“Are there more fish now, or fewer?” (fewer)'), S('Fill in the bar', R(63, 28, '?', 'w', (28, 35)), '“63 is **all** the fish. It goes on top. 28 is a part.”'),
        S('Subtract', B((0, 5, 13), n={'o': 10}, x={'t': 2, 'o': 8}), '“Take 28 from 63. 3 tens and 5 ones are left. **63 − 28 = 35**”')],
        ('54 birds are in a tree. 17 fly away. How many are left?', '37', '71'), use=BLOCKS),
    W('45', 'A mistake in the ones or tens', 'Took the small digit from the big digit: **8 − 3 = 5**. Or did not take off the ten that was exchanged.', 'Exchange 1 ten for 10 ones first.', sub_exchange(63, 28),
        ('72 − 37 =', '35', '45'), use=BLOCKS)])]

D['g2-solve-two-step-word-problems-identifying-both-operations'] = [Q('46 − 18 = 28, then 28 + 25 = 53 books', '53', [
    W('28', 'Stopped after step 1', 'Did step 1: **46 − 18 = 28**. Then stopped. 25 books are put back.', 'Read to the end. Then do step 2.', [
        S('Do step 1', BM([(18, '18', 'y'), (28, '?', 'l')], top='46'), '“18 are taken. **46 − 18 = 28**. Is the story finished?” (No)'), S('Read the next part', BM([(28, '28', 'b'), (25, '25', 'y')], top='?'), '“Then 25 are **put back**. More books.”'),
        S('Do step 2', L(53, (28, 33, '+ 5'), (33, 53, '+ 20')), '“**28 + 25 = 53**. There are **53** books now.”')],
        ('30 cars are parked. 12 leave. Then 10 come. How many now?', '28', '18')),
    W('3', 'Subtracted 2 times', 'Subtracted again: **28 − 25 = 3**. But the 25 books are put **back**.', 'Put back means add.', [
        S('Act it out', TB(['taken', '−'], ['put back', '+'], hi=[(1, None)]), '“Taken: fewer books. Put back: **more** books.”'), S('Draw step 2', BM([(28, '28', 'b'), (25, '25', 'y')], top='?'), '“28 are on the shelf. 25 come back.”'),
        S('Add', L(53, (28, 33, '+ 5'), (33, 53, '+ 20')), '“**28 + 25 = 53**. There are **53** books now.”')],
        ('30 cars are parked. 12 leave. Then 10 come. How many now?', '28', '8')),
    W('89', 'Added 2 times', 'Added both numbers: **46 + 18 = 64** and **64 + 25 = 89**. But 18 books are taken away.', 'Taken means subtract.', [
        S('Act it out', TB(['taken', '−'], ['put back', '+'], hi=[(0, None)]), '“18 books are **taken**. Are there more or fewer?” (fewer)'), S('Do step 1', BM([(18, '18', 'y'), (28, '28', 'l')], top='46'), '“Take 18 away. **46 − 18 = 28**”'),
        S('Do step 2', L(53, (28, 33, '+ 5'), (33, 53, '+ 20')), '“25 are put back. **28 + 25 = 53** books.”')],
        ('30 cars are parked. 12 leave. Then 10 come. How many now?', '28', '52'))])]

D['g2-sharing-and-grouping'] = [Q('20 ÷ 4 = 5 groups', '5', [
    W('20', 'Counted the counters', 'Counted all **20** counters. The question asks how many groups.', 'Count the rings, not the counters.', [
        S('Ring 4 counters', G(4), '“4 counters. This is **1 group**.”'), S('Ring them all', G(4, 4, 4, 4, 4, w=['1', '2', '3', '4', '5']), '“Count the **rings**: 1, 2, 3, 4, 5.”'),
        S('Write it', E('20 ÷ 4 = **5**'), '“20 counters, 4 in each group, **5** groups.”')],
        ('Circle groups of 3 in 12 counters. How many groups?', '4', '12'), use='20 counters'),
    W('4', 'Wrote how many in a group', 'Wrote the number **in** each group, 4. The question asks how many groups.', '4 is in each group. Count the groups.', [
        S('Name the 4', G(4, w='4'), '“4 is how many are **in** 1 group. We know this already.”'), S('Make all the groups', G(4, 4, 4, 4, 4, w=['1', '2', '3', '4', '5']), '“How many groups can we make? **5**.”'),
        S('Check with jumps', jumps(4, 5), '“5 jumps of 4 make 20. **20 ÷ 4 = 5**”')],
        ('Circle groups of 3 in 12 counters. How many groups?', '4', '3'), use='20 counters')], short='20 ÷ 4'),
    Q('15 ÷ 3 = 5 candies in each bag', '5', [
    W('12', 'Took away 3', 'Subtracted: **15 − 3 = 12**. Sharing into 3 bags is not taking away 3.', 'Give 1 to each bag until none are left.', [
        S('Give 1 to each bag', G(1, 1, 1), '“1 for you, 1 for you, 1 for you. 3 are used.”'), S('Keep sharing', G(3, 3, 3, w='3'), '“Again: 6, 9 are used. Keep going until 15.”'),
        S('Count 1 bag', G(5, 5, 5, w='5'), '“All 15 are shared. **5** in each bag. **15 ÷ 3 = 5**”')],
        ('Share 12 candies equally into 2 bags. How many in each?', '6', '10'), show=2, use='15 counters, 3 cups')], short='15 ÷ 3')]


# ================================================================ times-tables and division
D['g2-link-multiplication-and-division'] = [Q('80 ÷ 2 = 40 and 80 ÷ 4 = 20', '40 and 20', [
    W('4 and 2', 'Forgot that 80 is 8 tens', 'Used 8, not 80: **8 ÷ 2 = 4** and **8 ÷ 4 = 2**. But 80 is 8 **tens**.', '80 is 8 tens. The answer is in tens too.', [
        S('Show 80', B((0, 8, 0)), '“80 is **8 tens**.”'), S('Share into 2', MM((B((0, 4, 0)), '40'), (B((0, 4, 0)), '40')), '“8 tens shared by 2 is 4 **tens**. **80 ÷ 2 = 40**”'),
        S('Share into 4', MM(*[(B((0, 2, 0)), '20')] * 4), '“8 tens shared by 4 is 2 **tens**. **80 ÷ 4 = 20**”')],
        ('Use 6 ÷ 2 = 3. Find 60 ÷ 2.', '30', '3'), use=BLOCKS),
    W('40 and 80', 'Doubled the second answer', 'Saw that 4 is double 2, so doubled 40 to **80**. But more groups means less in each.', 'More groups, so each group is smaller.', [
        S('Share into 2', BM([(40, '40', 'b'), (40, '40', 'b')], top='80'), '“80 in 2 parts. Each part is **40**.”'), S('Cut each part in 2', BM([(20, '20', 'y')] * 4, top='80'), '“Now there are 4 parts. Is each part bigger or smaller?” (smaller)'),
        S('Halve the answer', E('80 ÷ 2 = 40', '80 ÷ 4 = **20**'), '“Half of 40 is 20. The answers are **40 and 20**.”')],
        ('40 ÷ 2 = 20. Find 40 ÷ 4.', '10', '40'), use=BLOCKS)], short='80 ÷ 2 and 80 ÷ 4'),
    Q('120 ÷ 4 is 30, not 3', 'False', [
    W('True', 'Forgot the 0', 'Thought of **12 ÷ 4 = 3**. But 120 is 12 **tens**, so the answer is 3 tens.', '120 is 12 tens. Tens shared give tens.', [
        S('Show 120 in tens', B((0, 12, 0)), '“120 is **12 tens**.”'), S('Share into 4', MM(*[(B((0, 3, 0)), '30')] * 4), '“12 tens shared by 4 is 3 **tens** each. That is 30.”'),
        S('Check', E('30 + 30 + 30 + 30', '= **120**'), '“4 thirties make 120. **120 ÷ 4 = 30**. So 3 is **False**.”')],
        ('True or False: 160 ÷ 4 is 4.', 'False', 'True'), use=BLOCKS)], short='True or false?')]


def total_first(r, c, a, b, by=''):
    """Wrote a ÷ total. a × b = total."""
    t = r * c; one = 'row' if by != 'c' else 'column'
    return [S('Find the total', A(r, c, num=1), f'“How many altogether? **{t}**. This is the whole.”'),
            S(f'Share the total into {a}', A(r, c, lb=1) if by != 'c' else G(*[b] * a, w=str(b)), f'“I share {t} into {a} {one}s. Each {one} has **{b}**.”'),
            S('Start with the total', E(f'{a} × {b} = {t}', f'**{t}** ÷ {a} = {b}'), f'“Division starts with **all** of them. **{t} ÷ {a} = {b}**”')]
D['g2-the-4-times-table'] = [Q('4 × 7 = 28 and 28 ÷ 4 = 7', '28 and 28 ÷ 4 = 7', [
    W('4 ÷ 28', 'Did not start with the total', 'Wrote the numbers in the wrong order. We share the **28** counters, so 28 comes first.', 'Division starts with the total.', total_first(4, 7, 4, 7),
        ('An array has 4 rows of 5. Write a ÷ fact.', '20 ÷ 4 = 5', '4 ÷ 20'), show=2, use='28 counters'),
    W('11', 'Added 4 and 7', 'Added: **4 + 7 = 11**. The array has 4 **rows** of 7.', '4 rows of 7 is 7 + 7 + 7 + 7.', [
        S('Show 1 row', A(1, 7, num=1), '“1 row has **7**.”'), S('Show 4 rows', A(4, 7, lb=1), '“4 rows. Each row has 7. I add 7 **four times**.”'),
        S('Count in 7s', NL(0, 28, 7, j=[(7 * i, 7 * i + 7, str(i + 1)) for i in range(4)]), '“7, 14, 21, **28**. **4 × 7 = 28**, so 28 ÷ 4 = 7.”')],
        ('4 × 5 =', '20', '9'), use='28 counters'),
    W('21', 'Stopped 1 row early', 'Counted 7, 14, **21** and stopped. That is only 3 rows.', 'Say one number for each row.', [
        S('Point to 3 rows', A(4, 7, s=3), '“7, 14, 21. Is there a row left?” (Yes)'), S('Count row by row', TB(['1 row', '7'], ['2 rows', '14'], ['3 rows', '21'], ['4 rows', '28'], hi=[(3, None)], z=20), '“One number for each row: 7, 14, 21, **28**.”'),
        S('Write both facts', E('4 × 7 = **28**', '28 ÷ 4 = 7'), '“4 rows of 7 is **28**. 28 ÷ 4 = 7.”')],
        ('4 × 5 =', '20', '15'), use='28 counters')])]

D['g2-divide-by-4'] = [Q('44 ÷ 4 = 11 for both sentences', '11 and 11', [
    W('11 and 4', 'Gave 2 different answers', 'Got 11, then wrote the size of the groups, **4**. Both sentences are 44 ÷ 4.', 'Both sentences are 44 ÷ 4.', [
        S('Share into 4 groups', BM([(11, '11', 'b')] * 4, top='44'), '“44 in 4 equal groups. Each group has **11**.”'), S('Make groups of 4', A(4, 11, num=1), '“Look down. Each column is a group of 4. **11** columns.”'),
        S('Write 1 division', E('44 ÷ 4 = **11**'), '“Sharing or grouping: the same division. **11 and 11**.”')],
        ('24 shared into 4 groups is 6. How many groups of 4 in 24?', '6', '4'), use=BLOCKS),
    W('40', 'Took away 4', 'Subtracted: **44 − 4 = 40**. That takes away only one group of 4.', 'Share all of the 44 into 4 groups.', [
        S('Make 44', B(44), '“44 is 4 tens and 4 ones.”'), S('Share into 4 groups', MM(*[(B(11), '11')] * 4), '“Each group gets 1 ten and 1 one. That is **11**.”'),
        S('Check', E('11 + 11 + 11 + 11', '= **44**'), '“4 groups of 11 make 44. **44 ÷ 4 = 11**”')],
        ('36 ÷ 4 =', '9', '32'), use=BLOCKS),
    W('1', 'Divided only one digit', 'Did **4 ÷ 4 = 1** one time. 44 has 4 tens **and** 4 ones.', 'Share the tens. Then share the ones.', [
        S('Share the 4 tens', MM(*[(B((0, 1, 0)), '10')] * 4), '“4 tens shared by 4. Each group gets **1 ten**.”'), S('Share the 4 ones', MM(*[(B((0, 1, 1), n={'o': 1}), '11')] * 4), '“4 ones shared by 4. Each group gets **1 one** more.”'),
        S('Read 1 group', B(11), '“1 ten and 1 one is 11. **44 ÷ 4 = 11**”')],
        ('48 ÷ 4 =', '12', '1'), use=BLOCKS)])]


def one_less(n, k):
    """10 × k is known, find 9 × k."""
    return [S('Show 10 groups', A(10, k), f'“10 rows of {k} is **{10 * k}**.”'), S('Take away 1 group', A(10, k, x=k), f'“9 rows. I take away **1 row**. How many in a row? **{k}**.”'),
            S('Subtract 1 group', E(f'10 × {k} = {10 * k}', f'{10 * k} − **{k}** = **{9 * k}**'), f'“1 less {k}. **9 × {k} = {9 * k}**”')]
D['g2-the-8-times-table'] = [Q('8 × 6 = 48', '48', [
    W('14', 'Added 8 and 6', 'Added: **8 + 6 = 14**. 8 × 6 has the same answer as 6 × 8: 6 groups of 8.', '6 groups of 8, not 8 and 6 more.', [
        S('Show 1 group of 8', A(1, 8), '“1 group has **8**.”'), S('Show 6 groups', A(6, 8, lb=1), '“6 rows of 8. 6 × 8 and 8 × 6 have the **same** answer.”'),
        S('Count in 8s', jumps(8, 6), '“8, 16, 24, 32, 40, **48**. **8 × 6 = 48**”')],
        ('8 × 4 =', '32', '12'), use='counters'),
    W('40', 'Stopped 1 group early', 'Counted 8, 16, 24, 32, **40**. That is only 5 groups of 8.', 'Put up 1 finger for each 8.', [
        S('Look at 5 groups', A(6, 8, s=5), '“5 rows of 8 is 40. Is there a row left?” (Yes)'), S('Count the jumps', jumps(8, 6), '“1 finger for each jump. **6** jumps.”'),
        S('Add the last 8', E('40 + 8 = **48**'), '“40 and 1 more 8 is 48. **8 × 6 = 48**”')],
        ('8 × 4 =', '32', '24'), use='counters')], short='8 × 6'),
    Q('9 × 8 = 72', '72', [
    W('79', 'Took away 1, not 8', 'Took away 1: **80 − 1 = 79**. But 1 less **group** is 8 less.', '1 less group is 8 less.', one_less(9, 8), ('10 × 4 = 40. Find 9 × 4.', '36', '39'), use='counters'),
    W('70', 'Took away 10, not 8', 'Took away 10: **80 − 10 = 70**. The groups are groups of **8**, not 10.', 'Each row has 8. Take away 8.', [
        S('Look at 1 row', A(10, 8, s=9), '“10 rows. How many in the yellow row? **8**.”'), S('Take away 1 row', A(10, 8, x=8), '“I take away 1 row of 8. **9** rows are left.”'),
        S('Jump back 8', L(72, (80, 72, '− 8')), '“**80 − 8 = 72**, so **9 × 8 = 72**.”')],
        ('10 × 6 = 60. Find 9 × 6.', '54', '50'), use='counters')], short='9 × 8')]

D['g2-divide-by-8'] = [Q('48 ÷ 8 = 6 coins each', '6', [
    W('8', 'Wrote the number of people', 'Wrote **8**. That is how many people there are, not how many coins each person gets.', '8 is the people. How many for 1 person?', [
        S('Name the numbers', TB(['coins', '48'], ['people', '8'], ['each gets', '?'], hi=[(2, None)]), '“We know 48 and 8. We need: **coins for each person**.”'), S('Share the coins', G(*[6] * 8, w='6'), '“8 people. Each one gets the same. **6** coins each.”'),
        S('Check', E('8 × 6 = 48', '48 ÷ 8 = **6**'), '“8 people with 6 coins is 48. The answer is **6**.”')],
        ('24 coins are shared between 8 people. How many each?', '3', '8'), use='counters, 8 cups'),
    W('7', 'Counted 0 as a jump', 'Counted the numbers 0, 8, 16, 24, 32, 40, 48. That is **7** numbers but only 6 jumps.', 'Count the jumps, not the numbers.', [
        S('Start at 0', NL(0, 48, 8, m=[(0, 'start', 'r')]), '“0 is the start. No jump yet.”'), S('Count the jumps', jumps(8, 6), '“8, 16, 24, 32, 40, 48. That is **6** jumps.”'),
        S('Check with groups', G(*[6] * 8, w='6'), '“8 people with 6 coins is 48. **48 ÷ 8 = 6**”')],
        ('32 ÷ 8 =', '4', '5'), use='a number line')], short='48 ÷ 8'),
    Q('40 ÷ 8 = 5', '5', [
    W('32', 'Took away 8', 'Subtracted: **40 − 8 = 32**. That takes away only one group of 8.', 'How many groups of 8 are in 40?', [
        S('Take away 1 group', A(5, 8, x=8), '“40 − 8 is 32. I still have counters. I am not finished.”'), S('Find all the groups', A(5, 8, lb=1), '“Rows of 8: how many rows? **5**.”'),
        S('Use the fact', E('5 × 8 = 40', '40 ÷ 8 = **5**'), '“5 groups of 8 make 40, so **40 ÷ 8 = 5**.”')],
        ('7 × 8 = 56. Find 56 ÷ 8.', '7', '48'), use='counters')], short='40 ÷ 8')]

D['g2-the-2-4-and-8-times-tables'] = [Q('6 × 4 = 24 and 6 × 8 = 48', '24 and 48', [
    W('36', 'Added 12 again', 'Added the 2 answers: **24 + 12 = 36**. That is 6 × 6. For × 8, double the 24.', '8 is double 4. Double 24.', [
        S('Double the 2s', LB(('× 2', 12, 'b', '12'), ('× 4', 24, 'b', '24')), '“4 is double 2. Double 12 is **24**.”'), S('Double the 4s', LB(('× 2', 12, 'b', '12'), ('× 4', 24, 'b', '24'), ('× 8', 48, 'y', '48')), '“8 is double 4. Double **24** is 48, not 36.”'),
        S('Write it', E('24 + 24 = **48**', '6 × 8 = **48**'), '“**6 × 4 = 24** and **6 × 8 = 48**.”')],
        ('Use 3 × 2 = 6. Find 3 × 4, then 3 × 8.', '12 and 24', '12 and 18'), use='linking cubes'),
    W('14', 'Added 2, did not double', 'Added 2 to 12: **12 + 2 = 14**. From × 2 to × 4 we **double** the answer.', 'Double 12 means 12 + 12.', [
        S('Show 6 × 2', A(6, 2, lb=1), '“6 rows of 2 is **12**.”'), S('Put 2 more in every row', A(6, 4, s=2, by='c'), '“**Every** row gets 2 more. That is 12 more, not 2.”'),
        S('Double, then double again', E('12 + 12 = **24**', '24 + 24 = **48**'), '“**6 × 4 = 24** and **6 × 8 = 48**.”')],
        ('7 × 2 = 14. Find 7 × 4.', '28', '16'), use='counters')], short='6 × 4 and 6 × 8'),
    Q('5 × 8 = 40', '40', [
    W('80', 'Doubled 1 time too many', 'Started at 10 and doubled 3 times: 20, 40, **80**. But the first double is 5 to 10.', 'Start at 5. Double 3 times.', [
        S('Start at 5', E('5 → **10**', '1 double'), '“5 × 2 is 10. That is the **first** double.”'), S('Match each double', TB(['5 × 2', '10'], ['5 × 4', '20'], ['5 × 8', '40'], hi=[(2, None)]), '“Double 1: 10. Double 2: 20. Double 3: **40**. Stop.”'),
        S('Check with 8s', jumps(8, 5), '“5 jumps of 8: 8, 16, 24, 32, 40. **5 × 8 = 40**”')],
        ('Find 4 × 8. Double 3 times.', '32', '64'), use='linking cubes')], short='5 × 8')]

D['g2-the-3-times-table'] = [Q('6 × 3 = 18 and 18 ÷ 3 = 6', '18 and 18 ÷ 3 = 6', [
    W('3 ÷ 18', 'Did not start with the total', 'Wrote the numbers in the wrong order. We share the **18** counters, so 18 comes first.', 'Division starts with the total.', [
        S('Find the total', A(3, 6, num=1), '“How many altogether? **18**. This is the whole.”'), S('Make groups of 3', G(*[3] * 6, w=[str(i) for i in range(1, 7)]), '“18 in groups of 3. How many groups? **6**.”'),
        S('Start with the total', E('6 × 3 = 18', '**18** ÷ 3 = 6'), '“Division starts with **all** of them. **18 ÷ 3 = 6**”')],
        ('An array has 5 groups of 3. Write a ÷ fact.', '15 ÷ 3 = 5', '3 ÷ 15'), show=2, use='18 counters'),
    W('9', 'Added 6 and 3', 'Added: **6 + 3 = 9**. The array has 6 **groups** of 3.', '6 groups of 3: add 3 six times.', [
        S('Show 1 group', G(3), '“1 group has **3**.”'), S('Show 6 groups', G(*[3] * 6, w='3'), '“6 groups. I add 3 **six times**.”'),
        S('Count in 3s', jumps(3, 6), '“3, 6, 9, 12, 15, **18**. **6 × 3 = 18**, so 18 ÷ 3 = 6.”')],
        ('4 × 3 =', '12', '7'), use='18 counters'),
    W('15', 'Stopped 1 group early', 'Counted 3, 6, 9, 12, **15** and stopped. That is only 5 groups.', 'Say one number for each group.', [
        S('Look at 5 groups', A(3, 6, s=5, by='c'), '“5 columns of 3 is 15. Is there one left?” (Yes)'), S('Count group by group', G(*[3] * 6, w=['3', '6', '9', '12', '15', '18']), '“One number for each group: 3, 6, 9, 12, 15, **18**.”'),
        S('Write both facts', E('6 × 3 = **18**', '18 ÷ 3 = 6'), '“6 groups of 3 is **18**. 18 ÷ 3 = 6.”')],
        ('4 × 3 =', '12', '9'), use='18 counters')])]

D['g2-divide-by-3'] = [Q('12 ÷ 3 = 4 balloons in each bag', '4', [
    W('9', 'Took away 3', 'Subtracted: **12 − 3 = 9**. Sharing into 3 bags is not taking away 3.', 'Give 1 to each bag until none are left.', [
        S('Give 1 to each bag', G(1, 1, 1), '“1, 2, 3. I used 3. I still have 9 to share.”'), S('Keep sharing', G(3, 3, 3), '“Give again: 6 are used, then 9. Keep going until 12.”'),
        S('Count 1 bag', G(4, 4, 4, w='4'), '“All 12 are shared. **4** in each bag. **12 ÷ 3 = 4**”')],
        ('Share 15 balloons into 3 bags. How many in each bag?', '5', '12'), show=2, use='12 counters, 3 cups'),
    W('3', 'Wrote the number of bags', 'Wrote **3**. That is how many bags there are, not how many balloons in each bag.', '3 is the bags. How many in 1 bag?', [
        S('Name the numbers', TB(['balloons', '12'], ['bags', '3'], ['in each', '?'], hi=[(2, None)]), '“We know 12 and 3. We need: **how many in each bag**.”'), S('Share 12', G(4, 4, 4, w='bag'), '“3 bags. Look inside **1** bag. How many?”'),
        S('Write it', E('12 ÷ 3 = **4**'), '“12 balloons, 3 bags, **4** in each bag.”')],
        ('Share 15 balloons into 3 bags. How many in each bag?', '5', '3'), use='12 counters, 3 cups')], short='12 ÷ 3'),
    Q('33 ÷ 3 = 11 groups', '11', [
    W('10', 'Forgot the last 3', 'Knew **30 ÷ 3 = 10** and stopped. 3 more are left: that is 1 more group.', '33 is 30 and 3. Divide both.', [
        S('Break apart 33', PW(33, 30, 3), '“33 is **30** and **3**.”'), S('Divide both parts', TB(['30 ÷ 3', '10'], ['3 ÷ 3', '1'], hi=[(1, None)]), '“30 makes 10 groups. The last 3 makes **1** more.”'),
        S('Add the groups', A(3, 11, s=10, by='c'), '“10 groups and 1 group is **11**. **33 ÷ 3 = 11**”')],
        ('36 ÷ 3 =', '12', '10'), use=BLOCKS)], short='33 ÷ 3')]


# ================================================================ fractions
C4 = [cut(0), cut(90)]
D['g2-understand-the-denominators-of-unit-fractions'] = [Q('A circle cut into 4 equal parts', '4 equal parts', [
    W('Not equal', 'Parts of different sizes', 'Drew 4 parts, but some are bigger. Fourths must all be the **same size**.', 'Cut through the middle both times.', [
        S('Look: is it fair?', circle_cut([(90, 14, 90, 166), (26, 49, 154, 49)], bad=True), '“4 people share this. Is it fair?” (No, 2 parts are small)'), S('Fold in half', circle_cut([cut(0)]), '“Fold the circle. The line goes through the **middle**. 2 halves.”'),
        S('Fold in half again', circle_cut(C4), '“Fold again, through the middle. **4 equal parts**. Fourths.”')],
        ('Draw a circle. Split it into 2 equal parts.', '2 equal halves', '1 big, 1 small part'), use='paper circles to fold'),
    W('4 strips', 'Cut side by side', 'Drew 3 lines side by side. That is good for a rectangle. In a circle, the end strips are smaller.', 'In a circle, every line goes through the middle.', [
        S('Compare 2 strips', circle_cut([(52, 24.2, 52, 155.8), (90, 14, 90, 166), (128, 24.2, 128, 155.8)], bad=True), '“Look at the end strip and the middle strip. The same size?” (No)'), S('Find the middle', circle_cut([cut(0)]), '“Put a dot in the middle. Draw a line through it.”'),
        S('Cross it', circle_cut(C4), '“Draw 1 line across, through the dot. **4 equal parts**.”')],
        ('Split a circle into 2 equal parts. Where does the line go?', 'through the middle', 'near the side'), use='paper circles to fold'),
    W('8 parts', 'Drew 4 lines', 'Drew **4** lines through the middle, one for each part. That makes 8 parts.', '2 lines through the middle make 4 parts.', [
        S('Draw 1 line', circle_cut([cut(0)]), '“1 line through the middle. How many parts? **2**.”'), S('Draw 1 more line', circle_cut(C4), '“Now how many parts? 1, 2, 3, **4**. Stop.”'),
        S('Check the parts', FC((1, 4, '1/4')), '“4 equal parts. Each one is **1 fourth**.”')],
        ('Split a circle into 2 equal parts. How many lines?', '1 line', '2 lines'), use='paper circles to fold')])]

D['g2-understand-the-numerators-of-non-unit-fractions'] = [Q('5 of 7 equal parts are shaded: 5/7', '5/7', [
    W('5/2', 'Shaded over white', 'Wrote the shaded parts over the white parts: 5 shaded, 2 white. The bottom number must be **all** the parts, 7.', 'Bottom number: count all the parts.', [
        S('Count all the parts', FR((7, 7, '', 'l')), '“How many equal parts altogether? **7**. That goes at the bottom.”'), S('Count the shaded parts', FR((5, 7)), '“How many are shaded? **5**. That goes at the top.”'),
        S('Write the fraction', FR((5, 7, '5/7')), '“5 of the 7 parts are shaded. The fraction is **5/7**.”')],
        ('A bar has 8 equal parts. 3 are shaded. What fraction?', '3/8', '3/5'), show=0, use='fraction strips'),
    W('2/7', 'Counted the white parts', 'Counted the **2** white parts and wrote 2 at the top. The question asks for the shaded parts, and there are 5.', 'Top number: count the shaded parts.', [
        S('Read the question', E('What fraction', 'is **shaded**?'), '“Point to the shaded parts. Not the white ones.”'), S('Count the shaded parts', FR((5, 7)), '“1, 2, 3, 4, **5** shaded parts. 5 goes at the top.”'),
        S('Write the fraction', FR((5, 7, '5/7')), '“5 parts are shaded. 7 parts altogether. It is **5/7**.”')],
        ('A bar has 8 equal parts. 3 are shaded. What fraction?', '3/8', '5/8'), use='fraction strips')], short='What fraction?'),
    Q('5/6 is 5 groups of 1/6', '5', [
    W('6', 'Counted all the parts', 'Wrote **6**, the number of all the parts. Only 5 of them are shaded.', 'Count the shaded sixths.', [
        S('Name 1 part', FR((1, 6, '1/6')), '“6 equal parts. 1 part is **1/6**.”'), S('Count the shaded sixths', BM([(1, '1/6', 'b')] * 5 + [(1, '', 'w')]), '“How many sixths are shaded? 1, 2, 3, 4, **5**.”'),
        S('Write it', FR((5, 6, '5/6')), '“5/6 is **5** groups of 1/6.”')],
        ('3/4 is how many groups of 1/4?', '3', '4'), use='fraction strips')], short='5/6 = ? groups of 1/6')]

J01 = lambda n, **o: NL(0, 1, 1 / n, t=[(0, '0'), (1, '1')], **o)
IV = lambda n: [(i / n, (i + 1) / n, str(i + 1)) for i in range(n)]
D['g2-fractions-on-a-number-line'] = [Q('4 equal parts, so each interval is 1/4', '1/4', [
    W('1/5', 'Counted all the marks', 'Counted every mark, also the marks at 0 and 1. That is **5** marks. But an interval is a space, and there are 4 spaces.', 'Count the spaces, not the marks.', [
        S('Point to a space', J01(4, j=[(0, .25, '1')]), '“An interval is a **space** from one mark to the next.”'), S('Count the spaces', J01(4, j=IV(4)), '“1, 2, 3, **4** equal spaces.”'),
        S('Name 1 space', BM([(1, '1/4', 'y')] + [(1, '1/4', 'w')] * 3, top='0 to 1'), '“4 equal parts. Each interval is **1/4**.”')],
        ('Draw 0 to 1 with 2 lines inside. What is each interval?', '1/3', '1/4'), use='a paper strip to fold'),
    W('1/3', 'Counted the lines inside', 'Counted the **3** lines between 0 and 1. But an interval is a space between marks, and 3 lines make 4 spaces.', '3 lines inside make 4 spaces.', [
        S('Look at a bar', FR((0, 4)), '“How many lines inside? 3. How many **parts**? 4.”'), S('Count the spaces', J01(4, j=IV(4)), '“Jump from 0 to 1. **4** jumps.”'),
        S('Name 1 space', BM([(1, '1/4', 'y')] + [(1, '1/4', 'w')] * 3, top='0 to 1'), '“4 equal parts. Each interval is **1/4**.”')],
        ('Draw 0 to 1 with 2 lines inside. What is each interval?', '1/3', '1/2'), use='a paper strip to fold')], short='Each interval'),
    Q('4 lines make 5 equal parts', '4 lines', [
    W('5 lines', '1 line for each part', 'Drew one line for each part. But 5 lines inside make **6** parts.', 'A line goes between 2 parts.', [
        S('Try 2 parts', MM((FR((0, 2)), '1 line, 2 parts'), (FR((0, 3)), '2 lines, 3 parts'), v=1), '“2 parts need 1 line. 3 parts need 2 lines.”'), S('Count 5 parts', J01(5, j=IV(5)), '“I want **5** jumps from 0 to 1.”'),
        S('Count the lines inside', J01(5, m=[(i / 5, str(i), 'r') for i in range(1, 5)]), '“Do not count 0 and 1. 1, 2, 3, **4** lines inside.”')],
        ('To make 3 equal parts, how many lines go inside 0 and 1?', '2 lines', '3 lines'), show=2, use='a paper strip to fold')], short='How many lines?')]

D['g2-compare-and-order-unit-fractions'] = [Q('1/7 > 1/8 and 1/10 < 1/8', '>, <', [
    W('<, >', 'Bigger number, bigger part', 'Looked at 7, 8 and 10 only. But **more** parts means each part is **smaller**.', 'More parts, smaller parts.', [
        S('Share with more people', FC((1, 2, '1/2'), (1, 4, '1/4'), (1, 8, '1/8')), '“More parts. Is each part bigger or smaller?” (smaller)'), S('Compare 1/7 and 1/8', FR((1, 7, '1/7'), (1, 8, '1/8', 'y')), '“Sevenths are bigger than eighths. **1/7 > 1/8**”'),
        S('Compare 1/10 and 1/8', FR((1, 10, '1/10'), (1, 8, '1/8', 'y')), '“**1/10 < 1/8**: tenths are smaller. The signs are **>**, **<**.”')],
        ('Write < or >: 1/3 and 1/5, then 1/9 and 1/5.', '>, <', '<, >'), use='fraction strips'),
    W('=, =', 'Looked only at the tops', 'Saw 1 at the top of every fraction and said equal. But the parts are not the **same size**.', '1 part each, but not the same size.', [
        S('Read the bottom numbers', E('1/7  and  1/8'), '“Both have 1 part. Cut into 7 parts. Cut into 8 parts.”'), S('See 1 part of each', FR((1, 7, '1/7'), (1, 8, '1/8', 'y')), '“The same size? No. **1/7 > 1/8**”'),
        S('Do the next one', FR((1, 10, '1/10'), (1, 8, '1/8', 'y')), '“**1/10 < 1/8**: tenths are smaller. The signs are **>**, **<**.”')],
        ('Write < or >: 1/3 and 1/5, then 1/9 and 1/5.', '>, <', '=, ='), use='fraction strips'),
    W('>, >', 'Same sign 2 times', 'The first one is right. The second pair is new: tenths are **smaller** than eighths.', 'Look at each pair again.', [
        S('Say the rule', FC((1, 2, '1/2'), (1, 4, '1/4'), (1, 8, '1/8')), '“More parts, smaller parts.”'), S('Compare 1/10 and 1/8', FR((1, 10, '1/10'), (1, 8, '1/8', 'y')), '“Which one is longer? **1/8**. So 1/10 is smaller.”'),
        S('Open the sign to the bigger', E('1/7 > 1/8', '1/10 **<** 1/8'), '“The open side looks at the bigger one. The signs are **>**, **<**.”')],
        ('Write < or >: 1/3 and 1/5, then 1/9 and 1/5.', '>, <', '>, >'), use='fraction strips')])]

D['g2-compare-and-order-non-unit-fractions'] = [Q('6/8 > 3/8 and 4/9 = 4/9', '>, =', [
    W('>, >', 'Forgot the = sign', 'Wrote > for 4/9 and 4/9. They are the **same**, so the sign is =.', 'The same fraction: use =.', [
        S('Read both fractions', E('4/9  and  4/9'), '“The same top. The same bottom.”'), S('Put them together', FR((4, 9, '4/9'), (4, 9, '4/9', 'y')), '“Is one longer? No. They are **equal**.”'),
        S('Write both signs', E('6/8 > 3/8', '4/9 **=** 4/9'), '“6/8 is bigger, so >. The other two are the same, so **=**.”')],
        ('Write <, > or =: 2/5 and 2/5.', '=', '>'), use='fraction strips'),
    W('<, =', 'Turned the sign around', 'May know that 6/8 is bigger, but wrote the sign the wrong way.', 'The open side looks at the bigger one.', [
        S('Find the bigger one', FR((6, 8, '6/8'), (3, 8, '3/8', 'y')), '“Which one has more shaded? **6/8**.”'), S('Look at the sign', E('bigger **>** smaller'), '“The open side is next to the **bigger** one.”'),
        S('Write both signs', E('6/8 **>** 3/8', '4/9 = 4/9'), '“6/8 is **greater than** 3/8. The other two are the same.”')],
        ('Write <, > or =: 5/6 and 2/6.', '>', '<'), use='fraction strips'),
    W('=, =', 'Looked only at the bottoms', 'Saw 8 and 8 and said equal. The parts are the same size, but **how many** parts?', 'Same size parts: count how many.', [
        S('Look at the parts', FR((1, 8), (1, 8, '', 'y')), '“Eighths and eighths. The parts are the same size.”'), S('Count the shaded parts', FR((6, 8, '6/8'), (3, 8, '3/8', 'y')), '“6 parts or 3 parts. Which is more? **6/8 > 3/8**”'),
        S('Do the next one', FR((4, 9, '4/9'), (4, 9, '4/9', 'y')), '“4 parts and 4 parts: the same. The signs are **>**, **=**.”')],
        ('Write <, > or =: 5/6 and 2/6.', '>', '='), use='fraction strips')])]

D['g2-equivalent-fractions-as-bar-models'] = [Q('1/4 = 2/8', '2/8', [
    W('1/8', 'Kept the 1', 'Kept the 1 at the top. But the shaded fourth is cut in 2, so now there are **2** small shaded parts, not 1.', 'Count the shaded eighths.', [
        S('Shade 1 fourth', FR((1, 4, '1/4')), '“1 of 4 parts is shaded.”'), S('Cut every part in 2', FR((1, 4, '1/4'), (2, 8, '?')), '“The shaded part is cut too. How many small shaded parts? **2**.”'),
        S('Write the fraction', FR((1, 4, '1/4'), (2, 8, '2/8')), '“2 out of 8 are shaded. **1/4 = 2/8**”')],
        ('Cut each third of a bar in 2. 1/3 = ?/6', '2/6', '1/6'), use='fraction strips'),
    W('5/8', 'Added 4 to both numbers', 'Added 4 at the bottom, **4 + 4 = 8**, and at the top, **1 + 4 = 5**. Look at the bars: not the same length.', 'The shaded length must stay the same.', [
        S('Compare the lengths', FR((1, 4, '1/4'), (5, 8, '5/8', 'r')), '“Is 5/8 the same length as 1/4?” (No, it is too long)'), S('Cut each fourth in 2', FR((1, 4, '1/4'), (2, 8, '2/8')), '“Each fourth becomes **2** eighths. Same length.”'),
        S('Write it', E('1/4 = **2/8**'), '“2 times as many parts, 2 times as many shaded. **1/4 = 2/8**”')],
        ('Cut each third of a bar in 2. 1/3 = ?/6', '2/6', '4/6'), use='fraction strips'),
    W('8/8', 'Counted all the parts', 'Counted all **8** small parts and wrote 8 at the top. The top number counts only the shaded parts, and there are 2.', 'Top number: only the shaded parts.', [
        S('Count all the parts', FR((8, 8, '', 'l')), '“8 small parts altogether. 8 is at the **bottom** already.”'), S('Count the shaded parts', FR((2, 8)), '“How many are **shaded**? 1, 2.”'),
        S('Check the length', FR((1, 4, '1/4'), (2, 8, '2/8')), '“The same length. **1/4 = 2/8**”')],
        ('Cut each third of a bar in 2. 1/3 = ?/6', '2/6', '6/6'), use='fraction strips')])]


# ================================================================ perimeter, scales, mass, volume
def path(n):
    """The square of the exit slide with its first n sides in red."""
    P = [(60, 34), (180, 34), (180, 154), (60, 154)]; at = [(120, 24), (212, 100), (120, 180), (28, 100)]; s = f"<path d='M60 34H180V154H60Z' fill='#EAF1FB' stroke='{INK}' stroke-width='4'/>"
    s += ''.join(ln(*P[i], *P[(i + 1) % 4], RED, 7) + tx(*at[i], '4 cm', 21) for i in range(n))
    return SV(242, 190, s + (f"<circle cx='60' cy='34' r='8' fill='{INK}'/>"))
D['g2-what-is-perimeter'] = [Q('4 sides of 4 cm: the perimeter is 16 cm', '16 cm', [
    W('8 cm', 'Added only 2 sides', 'Added 2 sides: **4 + 4 = 8**. The perimeter goes all the way round: 4 sides.', 'Go all the way round. Add 4 sides.', [
        S('Start at a corner', path(2), '“I walk 2 sides: 8 cm. Am I back at the start?” (No)'), S('Go all the way round', path(4), '“Walk back to the dot. 4 sides.”'),
        S('Add every side', E('4 + 4 + 4 + 4', '= **16**'), '“4, 8, 12, 16. The perimeter is **16 cm**.”')],
        ('A square has sides of 3 cm. Find the perimeter.', '12 cm', '6 cm'), use='string or a paper square'),
    W('12 cm', 'Missed 1 side', 'Added 3 sides: **4 + 4 + 4 = 12**. The last side is missing.', 'Mark each side when you add it.', [
        S('Mark each side', path(3), '“4, 8, 12. Is there a side left?” (Yes, 1)'), S('Mark the last side', path(4), '“Add the last 4 cm. Now I am back at the start.”'),
        S('Add every side', E('12 + 4 = **16**'), '“4 sides are marked. The perimeter is **16 cm**.”')],
        ('A square has sides of 5 cm. Find the perimeter.', '20 cm', '15 cm'), use='string or a paper square'),
    W('4 cm', 'Wrote 1 side', 'Wrote the length of **1** side. The perimeter is the length of all the sides together.', 'Perimeter: all the sides together.', [
        S('Look at 1 side', path(1), '“This is 1 side. It is 4 cm.”'), S('Go all the way round', path(4), '“Perimeter is **all** the way round.”'),
        S('Put the sides in a line', BM([(4, '4', 'b'), (4, '4', 'y')] * 2, top='16'), '“**4 + 4 + 4 + 4 = 16**. The perimeter is **16 cm**.”')],
        ('A square has sides of 2 cm. Find the perimeter.', '8 cm', '2 cm'), use='string or a paper square')])]

N100 = lambda n, **o: NL(0, 100, 100 / n, **{'t': [(0, '0'), (100, '100')], **o})
J5 = [(i * 20, i * 20 + 20, str(i + 1)) for i in range(5)]
D['g2-use-scales'] = [Q('0 to 100 in 5 equal intervals: 20 each', '20', [
    W('5', 'Counted the gaps only', 'Counted the gaps, **5**, and stopped. How much is each gap worth?', 'Count the gaps. Then share 100.', [
        S('Count the gaps', N100(5, j=J5), '“5 gaps. That is how **many**, not how much.”'), S('Share 100', BM([(20, '20', 'b')] * 5, top='100'), '“100 shared by 5. Each gap is **20**.”'),
        S('Count to check', NL(0, 100, 20), '“0, 20, 40, 60, 80, 100. Yes! Each interval is **20**.”')],
        ('Draw a line 0 to 100 with 4 equal gaps. What is each worth?', '25', '4'), use='a number line'),
    W('25', 'Counted the marks inside', 'Counted the 4 marks between 0 and 100: **100 ÷ 4 = 25**. But 4 marks make 5 gaps.', 'Count the gaps, not the marks.', [
        S('Count the jumps', N100(5, j=J5), '“Jump from 0 to 100. **5** jumps.”'), S('Test 25', NL(0, 125, 25, m=[(100, 'too soon', 'r')]), '“5 jumps of 25 go to 125. Too far. 25 is not right.”'),
        S('Share 100 by 5', NL(0, 100, 20), '“**100 ÷ 5 = 20**. 20, 40, 60, 80, 100. Each interval is **20**.”')],
        ('Draw a line 0 to 60 with 2 marks inside. What is each gap?', '20', '30'), show=0, use='a number line'),
    W('10', 'Thought every gap is 10', 'Counted in 10s without a check. 5 gaps of 10 is only **50**, not 100.', 'Test it: do you land on 100?', [
        S('Test 10', NL(0, 50, 10, m=[(50, 'end', 'r')]), '“10, 20, 30, 40, 50. We need 100. Too small.”'), S('Share 100', BM([(20, '20', 'b')] * 5, top='100'), '“5 gaps make 100. Each gap is **20**.”'),
        S('Count to check', NL(0, 100, 20), '“20, 40, 60, 80, **100**. Each interval is **20**.”')],
        ('Draw a line 0 to 100 with 2 equal gaps. What is each worth?', '50', '10'), use='a number line')])]

KG = lambda **o: NL(0, 10, 1, **{'t': [(0, '1 kg'), (10, '2 kg')], **o})
KJ = [(i, i + 1, str(i + 1)) for i in range(6)]
D['g2-measure-mass-in-kilograms-and-grams'] = [Q('The arrow shows 1 kg 600 g', '1 kg 600 g', [
    W('1 kg 6 g', 'Counted each gap as 1 g', 'Counted 6 gaps after 1 kg and wrote 6 g. Each gap is **100 g**, not 1 g.', '10 gaps make 1,000 g. Each gap is 100 g.', [
        S('Count all the gaps', KG(j=[(i, i + 1, str(i + 1)) for i in range(10)]), '“From 1 kg to 2 kg there are **10** gaps.”'), S('Share 1,000 g', BM([(1, '100', 'b')] * 5, [(1, '100', 'y')] * 5), '“1 kg is 1,000 g. 10 gaps, so each gap is **100 g**.”'),
        S('Count in 100s', NL(0, 6, 1, t=[(0, '1 kg'), (2, '200'), (4, '400'), (6, '600')], j=[(i, i + 1, '') for i in range(6)]), '“100, 200, 300, 400, 500, **600**. It is **1 kg 600 g**.”')],
        ('2 kg to 3 kg has 10 gaps. The arrow is 4 gaps after 2 kg. Mass?', '2 kg 400 g', '2 kg 4 g'), use='a scale with grams'),
    W('600 g', 'Forgot the 1 kg', 'Counted **600 g** well, but the line starts at 1 kg, not 0.', 'Read the number at the start first.', [
        S('Read the start', KG(m=[(0, 'start', 'r')]), '“The line does not start at 0. It starts at **1 kg**.”'), S('Count on from 1 kg', KG(j=KJ), '“6 gaps of 100 g is 600 g **more**.”'),
        S('Put them together', BM([(1, '1 kg', 'b'), (.8, '600 g', 'y')], top='1 kg 600 g'), '“1 kg and 600 g. The mass is **1 kg 600 g**.”')],
        ('2 kg to 3 kg has 10 gaps. The arrow is 4 gaps after 2 kg. Mass?', '2 kg 400 g', '400 g'), use='a scale with grams'),
    W('1 kg 700 g', 'Counted the start mark', 'Counted the marks and called the 1 kg mark number 1. That gives **7** marks but only 6 gaps.', 'The first jump lands on 100 g.', [
        S('Start at 1 kg', KG(m=[(0, 'start', 'b'), (6, '?', 'r')]), '“At 1 kg we have 0 g more. Do not count this mark.”'), S('Count the jumps', KG(j=KJ), '“1, 2, 3, 4, 5, **6** jumps to the arrow.”'),
        S('Write the mass', TB(['kg', 'g'], ['1', '600'], h=1, z=32, hi=[(1, 1)]), '“6 jumps of 100 g is 600 g. It is **1 kg 600 g**.”')],
        ('2 kg to 3 kg has 10 gaps. The arrow is 4 gaps after 2 kg. Mass?', '2 kg 400 g', '2 kg 500 g'), use='a scale with grams')])]

ML = lambda **o: NL(0, 5, 1, **{'t': [(0, '500'), (5, '1 L')], **o})
JUG = JG((700, 1000, '', 100))
D['g2-measure-capacity-and-volume-in-litres-and-millilitres'] = [Q('The volume is 700 mL', '700 mL', [
    W('520 mL', 'Counted each gap as 10', 'Counted 2 gaps after 500 as 10 each: **500 + 20 = 520**. Each gap is 100 mL.', 'From 500 to 1,000 is 5 gaps: 100 each.', [
        S('Count the gaps', ML(j=[(i, i + 1, str(i + 1)) for i in range(5)]), '“1 L is 1,000 mL. From 500 to 1,000 there are **5** gaps.”'), S('Share 500 mL', BM([(1, '100', 'b')] * 5, top='500 mL'), '“500 more in 5 gaps. Each gap is **100 mL**.”'),
        S('Count on from 500', L(700, (500, 600, '+ 100'), (600, 700, '+ 100')), '“500, 600, **700**. The volume is **700 mL**.”')],
        ('500 mL to 1 L is 5 gaps. The water is 3 gaps above 500 mL. Volume?', '800 mL', '530 mL'), show=2, use='a jug and water'),
    W('200 mL', 'Forgot the 500', 'Counted 2 gaps of 100 above the 500 mark, but did not add the **500**.', 'Start at 500. Then count on.', [
        S('Find the number below', JUG, '“The water is **above** the 500 mL mark. It is more than 500.”'), S('Count on from 500', L(700, (500, 600, '+ 100'), (600, 700, '+ 100')), '“Start at 500. 600, **700**.”'),
        S('Put them together', PW('700', '500', '200'), '“500 and 200 more is 700. The volume is **700 mL**.”')],
        ('500 mL to 1 L is 5 gaps. The water is 3 gaps above 500 mL. Volume?', '800 mL', '300 mL'), use='a jug and water'),
    W('800 mL', 'Counted the 500 mark', 'Counted the 500 mark as the first 100: that is **3** marks, but only 2 gaps.', 'The first jump lands on 600.', [
        S('Start at 500', ML(m=[(0, 'start', 'b'), (2, 'water', 'r')]), '“500 is the start. Do not count this mark.”'), S('Jump up', L(700, (500, 600, '+ 100'), (600, 700, '+ 100')), '“First jump: 600. Second jump: **700**. Stop at the water.”'),
        S('Read the jug', JUG, '“The water is level with 700. The volume is **700 mL**.”')],
        ('500 mL to 1 L is 5 gaps. The water is 3 gaps above 500 mL. Volume?', '800 mL', '900 mL'), use='a jug and water')])]

KGT = lambda t: TB(['', 'kg', 'g'], ['book', '2', '300'], ['bag', '1', '500'], *([['total', *t]] if t else []), h=1, z=22, hi=[(3, None)] if t else [])
D['g2-add-and-subtract-mass'] = [Q('2 kg 300 g + 1 kg 500 g = 3 kg 800 g', '3 kg 800 g', [
    W('1 kg 200 g', 'Subtracted', 'Took away: **2 − 1 = 1** and **500 − 300 = 200**. Total means put together.', 'Total means add.', [
        S('Put both on the scale', BS('book + bag', '?'), '“The total is the book **and** the bag together. More than 2 kg.”'), S('Write kg and g', KGT(None), '“kg under kg. g under g.”'),
        S('Add each column', KGT(('3', '800')), '“**2 + 1 = 3** and **300 + 500 = 800**. The total is **3 kg 800 g**.”')],
        ('A box is 3 kg 600 g. A bag is 1 kg 200 g. Find the total.', '4 kg 800 g', '2 kg 400 g'), show=2, use='a scale, 2 things from the classroom'),
    W('3 kg 8 g', 'Lost the hundreds', 'Added **3 + 5 = 8** and wrote 8 g. But they are 3 hundreds and 5 hundreds.', '3 hundreds + 5 hundreds = 8 hundreds.', [
        S('Say what 300 is', B(300), '“300 is **3 hundreds**.”'), S('Add the hundreds', B((8, 0, 0), n={'h': 5}), '“3 hundreds and 5 hundreds is **8 hundreds**. That is 800 g.”'),
        S('Write kg and g', KGT(('3', '800')), '“3 kg and 800 g. The total is **3 kg 800 g**.”')],
        ('A box is 3 kg 600 g. A bag is 1 kg 200 g. Find the total.', '4 kg 800 g', '4 kg 8 g'), use=BLOCKS)], short='The total mass'),
    Q('700 g − 300 g = 400 g', '400 g', [
    W('1,000 g', 'Added', 'Added: **300 + 700 = 1,000**. The difference is how much **more** one is.', 'Difference means subtract.', [
        S('Compare the 2', LB(('700 g', 700, 'b'), ('300 g', 300, 'y')), '“Which one is more? How much longer is it?”'), S('Find the gap', BM([(300, '300', 'y'), (400, '?', 'd')], top='700'), '“The difference is the **gap**.”'),
        S('Subtract', B((7, 0, 0), x={'h': 3}), '“7 hundreds take away 3 hundreds. **700 − 300 = 400**. It is **400 g**.”')],
        ('Find the difference between 200 g and 900 g.', '700 g', '1,100 g'), use=BLOCKS)], short='The difference')]


# ================================================================ time
D['g2-tell-the-time-to-the-minute'] = [Q('The clock shows 18 minutes past 6', '18 minutes past 6', [
    W('15 or 20', 'Stopped at a big number', 'Went to the nearest big number: 3 is **15**, 4 is **20**. The hand is between them.', 'Start at 15. Count the small marks.', [
        S('Count in 5s', CK((None, 15), five=1, hi='m'), '“5, 10, **15**. The hand goes a little past the 3.”'), S('Count on in 1s', TB(['15', '16', '17', '18'], hi=[(0, 3)], z=28), '“Now count the small marks: 16, 17, **18**.”'),
        S('Read the time', CK((6, 18), five=1, hi='m'), '“18 minutes. The short hand is after 6. **18 minutes past 6**.”')],
        ('Show 4:23 on a clock. How many minutes past 4?', '23', '20 or 25'), use='a paper clock'),
    W('3', 'Read the 3 as 3 minutes', 'Read the number **3** near the long hand. For minutes, the 3 means 15.', 'For the long hand, each number is 5 minutes.', [
        S('Count the small marks', CK((None, 5), five=1, hi='m'), '“From 12 to 1 there are **5** minutes, not 1.”'), S('Count in 5s to the 3', CK((None, 15), five=1, hi='m'), '“5, 10, **15**. The 3 is 15 minutes.”'),
        S('Count 3 more', CK((6, 18), five=1, hi='m'), '“15, then 16, 17, 18. It is **18 minutes past 6**.”')],
        ('Show 8:10 on a clock. How many minutes past 8?', '10', '2'), use='a paper clock'),
    W('30 past 3', 'Mixed up the hands', 'Read the short hand as minutes (6 is **30**) and the long hand as the hour (**3**).', 'Short hand: hour. Long hand: minutes.', [
        S('Find the short hand', CK((6, 18), hi='h'), '“The **short** hand is the hour. It has just passed 6.”'), S('Find the long hand', CK((6, 18), five=1, hi='m'), '“The **long** hand is the minutes. 15, 16, 17, **18**.”'),
        S('Say minutes, then hour', TB(['minutes', 'past'], ['18', '6'], h=1, z=32), '“It is **18 minutes past 6**.”')],
        ('Show 1:20 on a clock. What time is it?', '20 minutes past 1', '5 minutes past 4'), use='a paper clock')])]

T1 = [(0, '7:35'), (25, '8:00'), (46, '8:21')]
D['g2-hours-and-minutes-use-start-and-end-times'] = [Q('7:35 a.m. to 8:21 a.m. is 46 minutes', '46', [
    W('86', 'Subtracted like numbers', 'Subtracted the times as numbers: **821 − 735 = 86**. But 1 hour is **60** minutes, not 100.', 'Jump to 8:00 first. Then jump on.', [
        S('Jump to the next hour', tl([(0, '7:35'), (25, '8:00')], [(0, 25, '25 min')]), '“From 7:35 to 8:00. 35 and **25** make 60.”'), S('Jump to the end', tl(T1, [(0, 25, '25 min'), (25, 46, '21 min')]), '“From 8:00 to 8:21 is **21** minutes.”'),
        S('Add the jumps', E('25 + 21 = **46**'), '“25 and 21 is 46. The duration is **46 minutes**.”')],
        ('Find the minutes from 9:50 a.m. to 10:15 a.m.', '25', '65'), use='a paper clock'),
    W('14', 'Subtracted only the minutes', 'Used only the minutes: **35 − 21 = 14**. But the time goes past 8:00.', 'Count forward from 7:35, past 8:00.', [
        S('Show start and end', CK((7, 35, 'start 7:35'), (8, 21, 'end 8:21')), '“The long hand goes up to 12 and then on to 21.”'), S('Make 2 jumps', tl(T1, [(0, 25, '25 min'), (25, 46, '21 min')]), '“25 minutes to 8:00. Then **21** more.”'),
        S('Add the jumps', E('25 + 21 = **46**'), '“The duration is **46 minutes**.”')],
        ('Find the minutes from 9:50 a.m. to 10:15 a.m.', '25', '35'), use='a paper clock')], short='The duration'),
    Q('A is 40 minutes. B is 35 minutes', 'A', [
    W('B', 'Looked at the later end', 'Chose B because it ends later, at **3:45**. But B also starts later.', 'Find both durations. Then compare.', [
        S('Find how long A is', tl([(0, '3:00'), (40, '3:40')], [(0, 40, '40 min')]), '“A starts at 3:00 and ends at 3:40. **40** minutes.”'), S('Find how long B is', tl([(0, '3:10'), (35, '3:45')], [(0, 35, '35 min')], 266), '“B starts at 3:10 and ends at 3:45. **35** minutes.”'),
        S('Compare', LB(('A', 40, 'b', '40 min'), ('B', 35, 'y', '35 min')), '“40 is more than 35. **A** is longer.”')],
        ('A is 2:00 to 2:30. B is 2:20 to 2:40. Which is longer?', 'A', 'B'), show=2, use='a paper clock')], short='The longer time')]

D['g2-solve-problems-with-time'] = [Q('9:45 a.m. and 30 minutes more is 10:15 a.m.', '10:15', [
    W('9:75', 'Did not pass the hour', 'Added the minutes: **45 + 30 = 75**. But 1 hour has only 60 minutes.', 'Go to 10:00. Then 15 more.', [
        S('Start at 9:45', CK((9, 45, '9:45'), five=1, hi='m'), '“How many minutes to 10:00? **15**.”'), S('Break apart the 30', PW(30, 15, 15), '“30 is 15 and 15. 15 takes me to 10:00.”'),
        S('Jump past the hour', tl([(0, '9:45'), (15, '10:00'), (30, '10:15')], [(0, 15, '15 min'), (15, 30, '15 min')]), '“10:00, then 15 more. The end time is **10:15 a.m.**”')],
        ('8:50 a.m. and 20 minutes more?', '9:10 a.m.', '8:70'), show=2, use='a paper clock'),
    W('9:15', 'Forgot to change the hour', 'The minutes are right, but the hour is still **9**. The long hand passed 12: new hour.', 'Past 12: the hour changes.', [
        S('Go to the next hour', CK((9, 45, '9:45'), (10, 0, '10:00')), '“15 minutes later the long hand is at 12. A **new hour**: 10.”'), S('Go 15 more', CK((10, 0, '10:00'), (10, 15, '10:15')), '“The short hand is after **10** now, not 9.”'),
        S('Check: is it later?', tl([(0, '9:45'), (15, '10:00'), (30, '10:15')], [(0, 15, '15 min'), (15, 30, '15 min')]), '“9:15 is before 9:45. The end must be later: **10:15 a.m.**”')],
        ('8:50 a.m. and 20 minutes more?', '9:10 a.m.', '8:10 a.m.'), use='a paper clock')], short='The end time'),
    Q('1:30 p.m. to 2:45 p.m. is 75 minutes', '75', [
    W('115', 'Subtracted like numbers', 'Subtracted like numbers: **245 − 130 = 115**. But 1 hour is **60** minutes, not 100.', '15 minutes, then 1 hour. 1 hour is 60 minutes.', [
        S('Jump the minutes', tl([(0, '1:30'), (60, '1:45')], [(0, 60, '15 min')]), '“1:30 to 1:45 is **15** minutes.”'), S('Jump 1 hour', tl([(0, '1:30'), (25, '1:45'), (85, '2:45')], [(0, 25, '15 min'), (25, 85, '60 min')]), '“1:45 to 2:45 is 1 hour. That is **60** minutes.”'),
        S('Add the jumps', E('15 + 60 = **75**'), '“15 and 60 is 75. The answer is **75 minutes**.”')],
        ('Minutes from 2:20 to 3:40 p.m.?', '80', '120'), use='a paper clock'),
    W('15', 'Forgot the hour', 'Used only the minutes: **45 − 30 = 15**. The hour changed too, from 1 to 2.', 'Count the hour too: 60 minutes.', [
        S('Look at both clocks', CK((1, 30, '1:30'), (2, 45, '2:45')), '“The hour changes from 1 to 2. That is 1 hour more.”'), S('Jump the minutes, then the hour', tl([(0, '1:30'), (25, '1:45'), (85, '2:45')], [(0, 25, '15 min'), (25, 85, '60 min')]), '“15 minutes to 1:45. Then **60** more.”'),
        S('Add the jumps', E('15 + 60 = **75**'), '“1 hour and 15 minutes is **75 minutes**.”')],
        ('Minutes from 2:20 to 3:40 p.m.?', '80', '20'), use='a paper clock')], short='The minutes')]


# ================================================================ picture graphs
PIC = lambda *r, key=2, t='c': BG(*r, g='pic', key=key, t=t)
D['g2-draw-pictograms'] = [Q('1 circle = 2 pets: 7 fish is 3 and a half', '3 and a half circles', [
    W('3 circles', 'Left out the half circle', 'Drew 3 circles. That is only **6** fish. 1 fish is missing.', '1 pet is half of a circle.', [
        S('Put the fish in 2s', OB((7, 'c', 'b'), per=2), '“2, 4, 6. **1** fish has no partner.”'), S('Match circles and fish', TB(['1 circle', '2 pets'], ['half a circle', '1 pet'], hi=[(1, None)], z=22), '“A circle is 2 pets. 1 pet is **half** a circle.”'),
        S('Draw 7 fish', PIC(('fish', 7)), '“2, 4, 6, 7. **3 and a half** circles.”')],
        ('1 circle = 2 pets. Draw circles for 5 pets.', '2 and a half circles', '2 circles'), show=2, use='paper circles to fold'),
    W('7 circles', 'Drew 1 circle for each', 'Drew 1 circle for each fish. The key says 1 circle is **2** pets, so 7 circles is 14 fish.', 'Read the key: 1 circle is 2 pets.', [
        S('Read the key', TB(['1 circle', '2 pets'], ['2 circles', '4 pets'], ['3 circles', '6 pets'], z=22, hi=[(0, None)]), '“1 circle is **2** pets, not 1.”'), S('Count in 2s', G(2, 2, 2, 1, w=['2', '4', '6', '7']), '“2 fish, 1 circle. 2, 4, 6, and 1 more.”'),
        S('Draw 7 fish', PIC(('cats', 4), ('dogs', 10), ('fish', 7)), '“Fish: **3 and a half** circles.”')],
        ('1 circle = 2 pets. Draw circles for 6 pets.', '3 circles', '6 circles'), use='counters')], short='Draw 7 fish'),
    Q('5 squares show 50 children: 1 square = 10', '10', [
    W('50', 'Wrote the total', 'Wrote **50**. That is all 5 squares together, not 1 square.', 'Share 50 between the 5 squares.', [
        S('Show 5 squares', OB((5, 'sq', 'y')), '“All 5 squares together are **50** children.”'), S('Share 50', BM([(10, '10', 'y')] * 5, top='50'), '“50 shared by 5 is 10. Each square is **10**.”'),
        S('Count to check', TB(['10', '20', '30', '40', '50'], z=22, hi=[(0, 4)]), '“5 squares: 10, 20, 30, 40, 50. 1 square = **10** children.”')],
        ('4 squares show 20 children. 1 square is how many?', '5', '20'), use='5 square tiles')], short='Write the key')]

STAR = lambda *r: PIC(*r, key=10, t='star')
D['g2-interpret-pictograms'] = [Q('Friday: 2 and a half stars is 25 ice creams', '25', [
    W('21', 'Counted half a star as 1', 'Counted 2 stars as 20 and the half star as **1**. Half of 10 is 5.', 'Half a star is half of 10: 5.', [
        S('Read the key', STAR(('1 star', 10)), '“1 star is **10** ice creams.”'), S('Look at half a star', BM([(5, '5', 'y'), (5, '5', 'w')], top='1 star = 10'), '“Cut 10 in half. Half a star is **5**.”'),
        S('Count Friday', STAR(('Friday', 25)), '“10, 20, and 5 more is **25** ice creams.”')],
        ('1 star = 10. How many is 3 stars and half a star?', '35', '31'), use='paper stars to cut'),
    W('3', 'Counted the pictures', 'Counted 3 pictures and did not use the key. Each full star is **10** ice creams.', 'Read the key. Count in 10s.', [
        S('Read the key', STAR(('1 star', 10)), '“Is 1 star 1 ice cream? No. It is **10**.”'), S('Count in 10s', TB(['star', '10'], ['star', '10'], ['half star', '5'], z=22, hi=[(None, 1)]), '“Say 10 for each star: 10, 20. Then half: 5 more.”'),
        S('Say the total', STAR(('Friday', 25)), '“**10 + 10 + 5 = 25**. **25** ice creams on Friday.”')],
        ('1 star = 10. How many is 3 stars and half a star?', '35', '4'), use='paper stars to cut'),
    W('30', 'Counted half as a full star', 'Counted 3 full stars: 10, 20, **30**. The last star is only a half.', 'The last one is half: add 5, not 10.', [
        S('Look at the last star', STAR(('Friday', 25)), '“Are all the stars full?” (No, the last one is **half**)'), S('Compare full and half', TB(['full star', '10'], ['half star', '5'], z=24, hi=[(1, None)]), '“A full star is 10. Half a star is **5**.”'),
        S('Count on', L(25, (0, 10, '+ 10'), (10, 20, '+ 10'), (20, 25, '+ 5')), '“10, 20, 25. **25** ice creams on Friday.”')],
        ('1 star = 10. How many is 3 stars and half a star?', '35', '40'), use='paper stars to cut')])]
