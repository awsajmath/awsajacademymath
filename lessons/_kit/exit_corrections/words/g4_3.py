"""Grade 4, third batch: area, angles, converting units, schedules, multiples and factors, comparing, tables, patterns, decimals, volume, coordinates, line graphs."""
from kit import *

D = {}
INK, RED, BLUE, FILL, YEL = '#1A1614', '#C62828', '#0D47A1', '#7A9AC2', '#F6C96A'


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'/>"


def tl(pts, words, sz=None, end=None):
    """A time line, not to scale: pts from left to right, words over the jumps, sz = how wide each jump is; a word that starts with < jumps back."""
    sz = sz or [1] * len(words); X = [34]; W = 320
    for v in sz: X.append(X[-1] + v / sum(sz) * (W - 68))
    s = ln(8, 92, W - 8, 92)
    for i, w in enumerate(words):
        x, y = X[i], X[i + 1]; b = w[0] == '<'; w = w.lstrip('<'); x, y = (y, x) if b else (x, y); d = -1 if b else 1
        s += f"<path d='M{x:.1f} 88Q{(x + y) / 2:.1f} 22 {y - 4 * d:.1f} 80' fill='none' stroke='#1F4E8C' stroke-width='3.5'/><path d='M{y:.1f} 90L{y - 13 * d:.1f} 82L{y - 2 * d:.1f} 73Z' fill='#1F4E8C'/>" + tx((x + y) / 2, 38, w, 20)
    return SV(W, 130, s + ''.join(ln(x, 84, x, 100) + tx(x, 123, p, 20, RED if p == end else INK) for x, p in zip(X, pts)))


def seats(n, full, num=False):
    """A table with n seats, full of them taken; num = the empty seats are counted in red."""
    k = n // 2; W = k * 40 + 24; s = f"<rect x='8' y='44' width='{W - 16}' height='46' rx='8' fill='#F2C8A0' stroke='{INK}' stroke-width='3'/>"
    for i in range(n):
        x, y = 32 + i % k * 40, 22 if i < k else 112; on = i < full
        s += f"<circle cx='{x}' cy='{y}' r='15' fill='{FILL if on else '#fff'}' stroke='{INK if on else RED}' stroke-width='2.6'/>" + (tx(x, y + 7, i - full + 1, 19, RED) if num and not on else '')
    return SV(W, 134, s)


def mach(a, p, b, q, c, hi=None):
    """The 2 steps of the slide: a -p-> b -q-> c. hi = 1 or 2, the step to look at."""
    s = ''; X = [3, 121, 239]
    for i, v in enumerate((a, b, c)): s += f"<rect x='{X[i]}' y='34' width='78' height='54' rx='9' fill='{'#FFF1C9' if hi == i else '#EAF1FB'}' stroke='{INK}' stroke-width='3'/>" + tx(X[i] + 39, 70, v, 24 if len(v) < 6 else 19, RED if v == '?' else INK)
    for i, w in enumerate((p, q)): x = X[i] + 78; col = RED if hi == i + 1 else '#1F4E8C'; s += ln(x + 3, 61, x + 30, 61, col, 4) + f"<path d='M{x + 38} 61l-12 -8v16Z' fill='{col}'/>" + tx(x + 20, 24, w, 21, col)
    return SV(320, 94, s)


def cubes(cells, y=(), num=False):
    """Unit cubes at (across, back, up). y = the yellow ones, num = 1, 2, 3 on the front faces in the order of the list."""
    c, d, e = 36, 17, 14; b = max(q[1] for q in cells); h = max(q[2] for q in cells); w = max(q[0] for q in cells); Y0 = 6 + (h + 1) * c + (b + 1) * e; s = ''
    P = lambda *p: 'M' + 'L'.join(f'{u:g} {v:g}' for u, v in p) + 'Z'
    for q in sorted(cells, key=lambda q: (-q[1], q[2], q[0])):
        u, v = 6 + q[0] * c + q[1] * d, Y0 - q[2] * c - q[1] * e; A3 = ('#F6C96A', '#FFF1C9', '#D9A53F') if q in y else ('#9AD38B', '#CDEAC4', '#6AA95C')
        for p, k in ((P((u, v), (u + c, v), (u + c, v - c), (u, v - c)), A3[0]), (P((u, v - c), (u + c, v - c), (u + c + d, v - c - e), (u + d, v - c - e)), A3[1]), (P((u + c, v), (u + c + d, v - e), (u + c + d, v - e - c), (u + c, v - c)), A3[2])):
            s += f"<path d='{p}' fill='{k}' stroke='{INK}' stroke-width='1.8' stroke-linejoin='round'/>"
        if num: s += tx(u + c / 2, v - c / 2 + 7, cells.index(q) + 1, 20, INK)
    return SV(12 + (w + 1) * c + (b + 1) * d, Y0 + 6, s)


BLOB = 'M109.2,75.2 C125.3,53.9 188.4,51.7 214.8,62.0 C241.2,72.3 266.1,113.3 267.6,136.8 C269.1,160.3 248.5,194.0 223.6,202.8 C198.7,211.6 137.1,210.9 118.0,189.6 C98.9,168.3 93.1,96.5 109.2,75.2 Z'
WHOLE = [(1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (2, 3)]
PAIRS = [((0, 1), (1, 0)), ((0, 2), (2, 0)), ((3, 1), (2, 4)), ((3, 2), (1, 4)), ((3, 3), (0, 3))]
def blob(whole=0, parts=0, touch=0):
    """The shape of the exit slide on its grid. whole = the 6 whole squares numbered, parts = parts that make 1 square together get the same color and number (7 to 11), touch = every square it touches is marked."""
    at = lambda r, c: (74 + 44 * c, 40 + 44 * r); s = "<rect x='74' y='40' width='220' height='176' fill='#fff'/>"; COLS = ['#F6C96A', '#A8D3AA', '#EDA9A4', '#CDB6E0', '#F0B27A']
    cell = lambda r, c, k: f"<rect x='{at(r, c)[0]}' y='{at(r, c)[1]}' width='44' height='44' fill='{k}'/>"
    s += f"<path d='{BLOB}' fill='#CFE6F6'/>"
    if whole: s += ''.join(cell(r, c, '#7FB4DC') for r, c in WHOLE)
    if parts: s += "<clipPath id='g43b'><path d='" + BLOB + "'/></clipPath><g clip-path='url(#g43b)'>" + ''.join(cell(r, c, COLS[i]) for i, p in enumerate(PAIRS) for r, c in p) + '</g>'
    s += ''.join(ln(74 + 44 * i, 40, 74 + 44 * i, 216, '#8f99a5', 1.5) for i in range(6)) + ''.join(ln(74, 40 + 44 * i, 294, 40 + 44 * i, '#8f99a5', 1.5) for i in range(5)) + f"<path d='{BLOB}' fill='none' stroke='#1F4E8C' stroke-width='4'/>"
    if whole: s += ''.join(tx(at(r, c)[0] + 22, at(r, c)[1] + 30, i, 22, INK) for i, (r, c) in enumerate(WHOLE, 1))
    if parts:
        off = {(0, 1): (26, 36), (1, 0): (34, 28), (0, 2): (22, 34), (2, 0): (35, 28), (3, 1): (24, 24), (2, 4): (9, 26), (3, 2): (22, 24), (1, 4): (6, 38), (3, 3): (16, 22), (0, 3): (12, 40)}
        s += ''.join(tx(at(*q)[0] + off[q][0], at(*q)[1] + off[q][1], i, 18, INK) for i, p in enumerate(PAIRS, 7) for q in p)
    return SV(236, 192, f"<g transform='translate(-66 -32)'>{s}</g>")


def LG(v, step, top, names=None, upto=9, join=True, hi=None, red=(), x0=False):
    """A line graph: v = values at 1, 2, 3 ..., scale 0 to top in steps; upto = how many points are drawn, hi = the point with red guide lines; red = [(x, y)] wrong points; x0 = a red dashed line from 0."""
    H, W, L0 = 170, 58, 44; X, Y = (lambda i: L0 + i * W), (lambda q: 10 + H - q / top * H); n = len(v); s = ''; every = 1 if top / step <= 13 else 2
    for i in range(top // step + 1): s += ln(L0, Y(i * step), X(n), Y(i * step), '#C9C0B0', 1.2) + (tx(L0 - 17, Y(i * step) + 5, i * step, 14 if top / step > 10 else 16, INK) if i % every == 0 else '')
    for i in range(n + 1): s += ln(X(i), Y(0), X(i), Y(top), '#C9C0B0', 1.2) + tx(X(i), H + 32, i if names is None else names[i], 17, INK)
    s += ln(L0, Y(0), X(n), Y(0)) + ln(L0, Y(0), L0, Y(top)); p = [(X(i + 1), Y(q)) for i, q in enumerate(v[:upto])]
    if hi is not None: a, b = p[hi]; s += ln(a, Y(0), a, b, RED, 3) + ln(L0, b, a, b, RED, 3)
    if join: s += ''.join(ln(*a, *b, '#1F4E8C', 4) for a, b in zip(p, p[1:]))
    if x0: s += f"<path d='M{X(0)} {Y(0)}L{p[0][0]} {p[0][1]}' stroke='{RED}' stroke-width='4' stroke-dasharray='7 6'/>" + tx(X(0) + 34, Y(0) - 32, '✗', 26, RED)
    s += ''.join(f"<circle cx='{a:g}' cy='{b:g}' r='6.5' fill='#1F4E8C'/>" for a, b in p) + ''.join(f"<circle cx='{X(a):g}' cy='{Y(b):g}' r='7' fill='none' stroke='{RED}' stroke-width='3'/>" + tx(X(a), Y(b) - 11, '✗', 20, RED) for a, b in red)
    return SV(X(n) + 14, H + 40, s)


def pairs(n):
    """n counters in pairs; the one with no partner is yellow in a red ring."""
    k = n // 2; s = ''
    for i in range(k): x = 20 + i * 36; s += f"<rect x='{x - 16}' y='6' width='32' height='72' rx='16' fill='#EAF1FB' stroke='{BLUE}' stroke-width='2.5'/>" + ''.join(f"<circle cx='{x}' cy='{y}' r='11' fill='{FILL}' stroke='{INK}' stroke-width='1.6'/>" for y in (25, 59))
    if n % 2: x = 24 + k * 36; s += f"<circle cx='{x}' cy='25' r='11' fill='{YEL}' stroke='{INK}' stroke-width='1.6'/><circle cx='{x}' cy='25' r='17' fill='none' stroke='{RED}' stroke-width='3'/>"
    return SV(12 + (k + n % 2) * 36 + 8, 84, s)


# ---------------------------------------------------------------- pictures and steps for more than one question
def unit(n, big, small): return BM([(1, big, 'b')] * n, [(1, small, 'y')] * n)
def hops(k, n, a=0, **o): return NL(a, a + k * n, k, j=[(a + i * k, a + i * k + k, str(i + 1)) for i in range(n)], **o)
def PV(*rows, hi=None): return TB(['Ones', 'Tenths', 'Hundredths'], *rows, h=1, z=30, **({'hi': [(None, hi)]} if hi is not None else {}))
def PV3(*rows, hi=None): return TB(['O', 'Tenths', 'Hundredths', 'Thousandths'], *rows, h=1, z=26, **({'hi': [(None, hi)]} if hi is not None else {}))
TILES, CUBES, GRID, CLOCK = 'square tiles or grid paper', 'unit cubes', 'a hundred grid', 'a paper clock'


# ================================================================ area
LP = [(0, 0), (28.5, 0), (28.5, 50), (76, 50), (76, 100), (0, 100)]; LW = ['3 cm', '4 cm', '5 cm', '4 cm', '8 cm', '8 cm']
LSQ = SQ(*['bbb     '] * 4, *['bbbyyyyy'] * 4, num=1)
CUT = [(28.5, 50, 28.5, 100)]
RP, RW = [(0, 0), (62.5, 0), (62.5, 66.7), (100, 66.7), (100, 100), (0, 100)], ['', '4 m', '3 m', '', '8 m', '6 m']

D['g4-area-of-compound-shapes'] = [Q('Area of the L shape = 44 cm²', '44 cm²', [
    W('64', 'Forgot the missing corner', 'Multiplied **8 × 8 = 64**. That is a full square, but one corner is missing.', 'Split the shape into 2 rectangles first.', [
        S('Look for the missing corner', MS(LP, ['3 cm', '', '', '4 cm', '8 cm', '8 cm'], ln=[(28.5, 0, 76, 0), (76, 0, 76, 50)], in_=[(52, 25, '✗')]), '“8 × 8 is the full square. Is this corner part of our shape?” (No)'),
        S('Split it into 2 rectangles', MS(LP, LW, ln=CUT, in_=[(14, 50, 'A'), (52, 75, 'B')]), '“I cut here. Now I see rectangle A and rectangle B.”'),
        S('Find each area. Add', MS(LP, LW, ln=CUT, in_=[(14, 50, '24'), (52, 75, '20')]), '“3 × 8 = 24 and 5 × 4 = 20. 24 + 20 = **44 cm²**”')],
        ('A square is 6 cm by 6 cm. A 2 cm by 3 cm corner is cut out. Find the area.', '30 cm²', '36 cm²'), use=TILES),
    W('56', 'Counted one part twice', 'Added **3 × 8 = 24** and **8 × 4 = 32**. The bottom corner is in both rectangles.', 'Rectangle B starts at the cut. It is 5 cm wide, not 8 cm.', [
        S('Cut the shape', MS(LP, LW, ln=CUT, in_=[(14, 50, 'A'), (52, 75, 'B')]), '“Rectangle A is 3 cm wide and goes all the way down.”'),
        S('Find the sides of B', MS([(0, 0), (100, 0), (100, 70), (0, 70)], ['5 cm', '4 cm', '', ''], in_='B', c='y'), '“B starts at the cut. 8 − 3 = 5, so B is **5 cm** wide.”'),
        S('Count every square 1 time', LSQ, '“A has 24 squares. B has 20. 24 + 20 = **44 cm²**”')],
        ('An L shape: left part 2 by 7, right part 4 by 3. It is 6 wide. Area?', '26', '32'), use=TILES)], short='The L shape'),
    Q('8 m by 6 m, corner cut out: 36 m²', '36 m²', [
    W('60', 'Added the corner', 'Found **48** and **12**, then added: 48 + 12 = 60. But the corner is gone.', 'Cut out means take away: 48 − 12.', [
        S('Draw the full rectangle', MS([(0, 0), (100, 0), (100, 100), (0, 100)], ['8 m', '6 m', '', ''], in_='48 m²'), '“8 × 6 = 48. The full rectangle is 48 m².”'),
        S('Cut out the corner', MS(RP, ['', '', '', '', '8 m', '6 m'], ln=[(62.5, 0, 100, 0), (100, 0, 100, 66.7)], in_=[(81, 34, '12 m²')]), '“3 × 4 = 12. This piece is **gone**. Is the area bigger or smaller?” (Smaller)'),
        S('Take it away', MS(RP, RW, in_=[(30, 55, '36 m²')]), '“48 − 12 = 36. The area is **36 m²**.”')],
        ('A rectangle is 7 m by 5 m. A 2 m by 3 m corner is cut out. Find the area.', '29 m²', '41 m²'), use='paper and scissors')], short='The cut corner')]


# ================================================================ schedules
def bus(hi): return TB(['Bus station', '12:30', '13:30', '14:30'], ['School', '12:37', '13:37', '14:37'], ['Pool', '13:03', '14:03', '15:03'], ['Health center', '13:20', '14:20', '15:20'], ['Library', '13:35', '14:35', '15:35'], z=21, hi=hi)
D['g4-read-and-interpret-timetables'] = [Q('The 13:30 bus gets to the Health center at 14:20', '14:20', [
    W('13:20', 'Read the wrong column', 'Found the Health center row, but read the **12:30** bus. Each column is one bus.', 'One column is one bus. Stay in the 13:30 column.', [
        S('Find the 13:30 bus', bus([(0, 2)]), '“The bus leaves at 13:30. Put your finger on **13:30**.”'),
        S('Color its column', bus([(None, 2)]), '“This column is one bus. My finger stays in this column.”'),
        S('Go down to Health center', bus([(3, 0), (3, 2)]), '“13:30, 13:37, 14:03, **14:20**. It gets there at 14:20.”')],
        ('Same table. The 14:30 bus leaves. When is it at the School?', '14:37', '13:37'), use='the schedule and a ruler'),
    W('14:03', 'Read the wrong row', 'Used the right bus, but stopped one row too early. **14:03** is the Pool.', 'Put a ruler under the Health center row.', [
        S('Find the place first', bus([(3, 0)]), '“Where do we want to go? **Health center**.”'),
        S('Put a ruler under the row', bus([(3, None)]), '“All these times are at the Health center.”'),
        S('Find the 13:30 column', bus([(0, 2), (3, 2)]), '“Down from 13:30, across from Health center: **14:20**.”')],
        ('Same table. The 12:30 bus leaves. When is it at the Library?', '13:35', '13:20'), use='the schedule and a ruler'),
    W('13:30', 'Wrote the start time', 'Copied the time in the question. **13:30** is when the bus leaves, not when it arrives.', 'Leaves is the start. Arrives is the end.', [
        S('Show leaves and arrives', tl(['13:30', '?'], ['on the bus']), '“13:30 is when it **leaves**. We want when it **arrives**.”'),
        S('Go down the column', bus([(None, 2)]), '“The bus stops at the School, the Pool, then the Health center.”'),
        S('Read the time it arrives', tl(['13:30', '14:20'], ['on the bus'], end='14:20'), '“It leaves at 13:30 and arrives at **14:20**.”')],
        ('Same table. The 14:30 bus leaves. When does it arrive at the Pool?', '15:03', '14:30'), use='the schedule')])]


# ================================================================ angles
D['g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle'] = [Q('45° + 25° = 70°', '70°', [
    W('20°', 'Subtracted', 'Subtracted: **45 − 25 = 20**. We want the whole angle.', 'Put the parts together. Add.', [
        S('Show the 2 parts', AP(45, 25), '“Here are 2 small angles. They are next to each other.”'),
        S('Trace the whole angle', AP(70, w=['?']), '“The whole is both parts together. Is it bigger than 45°?” (Yes)'),
        S('Add the parts', PW('70°', '45°', '25°', hi='w'), '“45 + 25 = 70. The whole angle is **70°**.”')],
        ('2 parts: 50° and 35°. Whole angle?', '85°', '15°'), use='2 paper angles'),
    W('60°', 'Forgot the new ten', 'Added **5 + 5 = 10**, wrote the 0 and forgot the new ten.', '5 + 5 makes 1 more ten.', [
        S('Show the 2 parts', AP(45, 25), '“I add the parts: 45 and 25.”'),
        S('Add the ones', B((0, 6, 10), r=1), '“5 + 5 = 10 ones. That is **1 more ten**.”'),
        S('Exchange 10 ones for 1 ten', B(70, n={'t': 1}), '“6 tens and 1 ten is 7 tens. The whole angle is **70°**.”')],
        ('2 parts: 38° and 24°. Whole angle?', '62°', '52°'), use=BLOCKS)], short='The whole angle'),
    Q('90° − 30° = 60°', '60°', [
    W('120°', 'Added', 'Added: **90 + 30 = 120**. But 90° is the whole. A part is smaller.', '90° is the whole. Take away 30°.', [
        S('Find the whole', AN((90, '90°')), '“This is a right angle. The **whole** is 90°.”'),
        S('Find the part we know', AP(30, 60, w=['30°', '?']), '“30° is one part. Is the other part more than 90°?” (No)'),
        S('Take away the part', AP(30, 60), '“90 − 30 = 60. The missing angle is **60°**.”')],
        ('A right angle has 2 parts: 40° and ?', '50°', '130°'), use='a paper corner'),
    W('150°', 'Used 180°', 'Used a straight line: **180 − 30 = 150**. This is a right angle, 90°.', 'A square corner is 90°.', [
        S('Compare the 2 wholes', AN((90, '90°'), (180, '180°')), '“A square corner is 90°. A straight line is 180°.”'),
        S('Look at our angle', AP(30, 60, w=['30°', '?']), '“It fits a square corner. The whole is **90°**, not 180°.”'),
        S('Take away the part', AP(30, 60), '“90 − 30 = 60. The missing angle is **60°**.”')],
        ('A right angle has 2 parts: 20° and ?', '70°', '160°'), show=0, use='a paper corner')], short='The missing angle')]


# ================================================================ line plots
EI = ['0'] + [f'{i}/8' for i in range(1, 8)] + ['1']
def plot(c, hi=None): return BG(*[(w, c.get(i, 0)) for i, w in enumerate(EI)], g='dots', **({'hi': hi} if hi is not None else {}))
E8 = [(i / 8, w) for i, w in enumerate(EI)]
D['g4-line-plots-with-fractions'] = [Q('Pins: 1/8, 4/8, 4/8, 6/8', '2 Xs at 4/8', [
    W('Drew 1 X at 4/8', 'Drew each number 1 time', 'Drew 3 Xs. But there are 4 pins, and 2 of them are 4/8 inch long.', '1 X for each pin. 4 pins need 4 Xs.', [
        S('Count the pins', TB(['1/8', '4/8', '4/8', '6/8'], hi=[(0, 1), (0, 2)]), '“1, 2, 3, 4. There are 4 pins. Two pins are **4/8** inch.”'),
        S('Draw 1 X for each pin', plot({1: 1, 4: 2}, 4), '“Another pin is 4/8, so I draw another X **on top**.”'),
        S('Check: 4 pins, 4 Xs', plot({1: 1, 4: 2, 6: 1}), '“1, 2, 3, 4 Xs for 4 pins. There are **2 Xs at 4/8**.”')],
        ('Pins: 2/8, 2/8, 2/8, 5/8. How many Xs do we draw at 2/8?', '3', '1'), use='a line plot, 4 counters')], short='Draw the Xs'),
    Q('6/8 − 2/8 = 4/8', '4/8 inch', [
    W('8/8', 'Added', 'Added the longest and the shortest: **6/8 + 2/8 = 8/8**.', 'Difference means how far apart. Subtract.', [
        S('Find the longest and shortest', plot({2: 1, 3: 2, 6: 1}), '“The last X is at 6/8. The first X is at 2/8.”'),
        S('Show the difference', FR((6, 8, '6/8'), (2, 8, '2/8', 'y')), '“How much longer is the blue bar?”'),
        S('Take away', FR((6, 8, '6/8', 'b', 2)), '“6 eighths take away 2 eighths. The difference is **4/8** inch.”')],
        ('The longest pin is 7/8 inch. The shortest is 3/8 inch. Difference?', '4/8 inch', '10/8 inch'), use='fraction strips'),
    W('5/8', 'Counted the marks', 'Counted the marks 2/8, 3/8, 4/8, 5/8, 6/8. That is 5 marks, but only **4** jumps.', 'Count the jumps, not the marks.', [
        S('Mark the 2 ends', NL(0, 1, .125, t=E8, m=[(.25, '2/8', 'b'), (.75, '6/8', 'r')]), '“From the shortest, 2/8, to the longest, 6/8.”'),
        S('Count the jumps', NL(0, 1, .125, t=E8, j=[(i / 8, (i + 1) / 8, str(i - 1)) for i in range(2, 6)]), '“2/8 is the start. I do not count it. 1, 2, 3, **4** jumps.”'),
        S('Say the size of a jump', FR((4, 8, '4/8', 'g')), '“Each jump is 1/8. 4 jumps is **4/8** inch.”')],
        ('The longest pin is 5/8 inch. The shortest is 2/8 inch. Difference?', '3/8 inch', '4/8 inch'), use='a number line')], short='The difference')]


# ================================================================ converting units
D['g4-kilograms-and-kilometres'] = [Q('5 kg = 5,000 g', '5,000 g', [
    W('500', 'Multiplied by 100', 'Used 100 g in 1 kg: **5 × 100 = 500**. But 1 kg is 1,000 g.', '1 kg is 1,000 g. Multiply by 1,000.', [
        S('Show 1 kg', BS('1 kg', '1,000 g'), '“Kilo means 1,000. 1 kilogram is **1,000** grams.”'),
        S('Make 5 kg', unit(5, '1 kg', '1,000'), '“5 kilograms. Each one is 1,000 grams.”'),
        S('Count in thousands', hops(1000, 5), '“1,000, 2,000, 3,000, 4,000, 5,000. **5 kg = 5,000 g**”')],
        ('7 kg = ? g', '7,000 g', '700 g'), use='a 1 kg bag of rice or sugar')]),
    Q('3,000 m = 3 km', '3 km', [
    W('30', 'Divided by 100', 'Divided by 100: **3,000 ÷ 100 = 30**. But 1 km is 1,000 m.', 'How many thousands are in 3,000? 3.', [
        S('Show 1 km', NL(0, 1000, 100, big=1000, t=[(0, '0'), (1000, '1 km')], m=[(1000, '1,000 m', 'r')]), '“Kilo means 1,000. 1 kilometer is **1,000** meters.”'),
        S('Make groups of 1,000 m', BM([(1, '1,000', 'y')] * 3, top='3,000 m'), '“How many thousands are in 3,000? **3**.”'),
        S('Each group is 1 km', unit(3, '1 km', '1,000 m'), '“3,000 ÷ 1,000 = 3. **3,000 m = 3 km**”')],
        ('8,000 m = ? km', '8 km', '80 km'), use='a number line'),
    W('3,000,000', 'Multiplied', 'Multiplied: **3,000 × 1,000 = 3,000,000**. But a km is long, so we need fewer of them.', 'Meters to kilometers: a smaller number. Divide.', [
        S('Which unit is longer?', LB(('1 km', 10, 'b', 'long'), ('1 m', .5, 'y')), '“A kilometer is very long. A meter is one big step.”'),
        S('More or fewer?', BM([(1, '1,000', 'y')] * 3, top='3,000 m'), '“1,000 m make only 1 km. So the number of km is **smaller**.”'),
        S('Divide by 1,000', unit(3, '1 km', '1,000 m'), '“3,000 ÷ 1,000 = 3. **3,000 m = 3 km**”')],
        ('6,000 m = ? km', '6 km', '6,000,000 km'), show=1)])]

D['g4-millimetres-and-millilitres'] = [Q('15 L = 15,000 mL', '15,000 mL', [
    W('1,500', 'Multiplied by 100', 'Used 100 mL in 1 L: **15 × 100 = 1,500**. But 1 L is 1,000 mL.', '1 L is 1,000 mL. Multiply by 1,000.', [
        S('Fill 1 liter', JG((1000, 1000, '1 L', 250)), '“Milli means one part of 1,000. 1 liter is **1,000** milliliters.”'),
        S('Start with 10 liters', NL(0, 15000, 1000, big=5000, t=[(0, '0'), (5000, '5,000'), (10000, '10,000'), (15000, '15,000')], j=[(0, 10000, '10 L')]), '“10 liters is 10,000 mL.”'),
        S('Add 5 more liters', NL(0, 15000, 1000, big=5000, t=[(0, '0'), (5000, '5,000'), (10000, '10,000'), (15000, '15,000')], j=[(0, 10000, '10 L'), (10000, 15000, '5 L')]), '“10,000 + 5,000. **15 L = 15,000 mL**”')],
        ('12 L = ? mL', '12,000 mL', '1,200 mL'), use='a 1 L bottle, a measuring jug'),
    W('1,015', 'Added 1,000', 'Added: **15 + 1,000 = 1,015**. But every liter has 1,000 mL, so we multiply.', '15 groups of 1,000, not 15 and 1,000.', [
        S('Show 2 liters', JG((1000, 1000, '1 L', 250), (1000, 1000, '1 L')), '“1 liter is 1,000 mL. 2 liters is 2,000 mL, not 1,002.”'),
        S('Make a table', TB(['L', 'mL'], ['1', '1,000'], ['2', '2,000'], ['3', '3,000'], h=1), '“**Every** liter gives 1,000 more.”'),
        S('Go to 15 liters', TB(['L', 'mL'], ['5', '5,000'], ['10', '10,000'], ['15', '15,000'], h=1, hi=[(3, None)]), '“15 × 1,000 = 15,000. **15 L = 15,000 mL**”')],
        ('4 L = ? mL', '4,000 mL', '1,004 mL'), use='a 1 L bottle, a measuring jug')]),
    Q('47,500 mm = 47.5 m', '47.5 m', [
    W('475', 'Divided by 100', 'Divided by 100: **47,500 ÷ 100 = 475**. But 1 m is 1,000 mm.', '1 m is 1,000 mm. Divide by 1,000.', [
        S('Show 1 meter', NL(0, 1000, 100, m=[(1000, '1 m', 'r')], big=500, t=[(0, '0'), (500, '500'), (1000, '1,000 mm')]), '“1 meter is **1,000** millimeters. Half a meter is 500.”'),
        S('Find the thousands', BM([(3, '47,000', 'b'), (1, '500', 'y')], top='47,500 mm'), '“47,500 is 47 thousands and 500 more.”'),
        S('Change each part to meters', BM([(3, '47,000 mm', 'b'), (1, '500', 'y')], [(3, '47 m', 'b'), (1, '0.5 m', 'y')]), '“47 meters and half a meter. **47,500 mm = 47.5 m**”')],
        ('23,500 mm = ? m', '23.5 m', '235 m'), use='a meter stick'),
    W('4,750', 'Changed to centimeters', 'Divided by 10: **47,500 ÷ 10 = 4,750**. That is centimeters.', '10 mm is 1 cm. 1,000 mm is 1 m.', [
        S('Look at 1 cm', RL(3, (0, 1), sub=10), '“10 millimeters make 1 **centimeter**. That is small.”'),
        S('Look at 1 m', NL(0, 1000, 100, m=[(1000, '1 m', 'r')], big=500, t=[(0, '0'), (500, '500'), (1000, '1,000 mm')]), '“1,000 millimeters make 1 **meter**. We want meters.”'),
        S('Divide by 1,000', BM([(3, '47,000 mm', 'b'), (1, '500', 'y')], [(3, '47 m', 'b'), (1, '0.5 m', 'y')]), '“47 thousands and a half. **47,500 mm = 47.5 m**”')],
        ('18,500 mm = ? m', '18.5 m', '1,850 m'), use='a ruler and a meter stick')])]

D['g4-convert-units-of-length'] = [Q('16.5 m = 1,650 cm', '1,650 cm', [
    W('165', 'Multiplied by 10', 'Used 10 cm in 1 m: **16.5 × 10 = 165**. But 1 m is 100 cm.', '1 m is 100 cm. Multiply by 100.', [
        S('Show 1 meter', NL(0, 100, 10, m=[(100, '1 m', 'r')]), '“Look at a meter stick. 1 meter is **100** centimeters.”'),
        S('Change the 16 meters', TB(['m', 'cm'], ['1', '100'], ['10', '1,000'], ['16', '1,600'], h=1, hi=[(3, None)]), '“Each meter is 100 cm. 16 meters is 1,600 cm.”'),
        S('Change the half meter', BM([(3, '16 m', 'b'), (1, '0.5 m', 'y')], [(3, '1,600 cm', 'b'), (1, '50 cm', 'y')]), '“Half a meter is 50 cm. **16.5 m = 1,650 cm**”')],
        ('13.5 m = ? cm', '1,350 cm', '135 cm'), use='a meter stick'),
    W('1,605', 'Read 0.5 m as 5 cm', 'Changed 16 m to 1,600 cm, then added **5** cm. But 0.5 m is half a meter, 50 cm.', '0.5 m is half of 100 cm: 50 cm.', [
        S('Break apart 16.5', BM([(3, '16 m', 'b'), (1, '0.5 m', 'y')], top='16.5 m'), '“16 whole meters and **0.5** of a meter.”'),
        S('Find 0.5 m', NL(0, 100, 10, m=[(50, '0.5 m', 'r'), (100, '1 m', 'b')]), '“0.5 is a half. Half of 100 cm is **50 cm**.”'),
        S('Add the 2 parts', BM([(3, '16 m', 'b'), (1, '0.5 m', 'y')], [(3, '1,600 cm', 'b'), (1, '50 cm', 'y')]), '“1,600 + 50 = 1,650. **16.5 m = 1,650 cm**”')],
        ('12.5 m = ? cm', '1,250 cm', '1,205 cm'), use='a meter stick')]),
    Q('52,000 mm = 52 m', '52 m', [
    W('520', 'Divided by 100', 'Divided by 100: **52,000 ÷ 100 = 520**. But 1 m is 1,000 mm.', '1 m is 1,000 mm. Count the thousands.', [
        S('Show 1 meter', NL(0, 1000, 100, m=[(1000, '1 m', 'r')], big=500, t=[(0, '0'), (500, '500'), (1000, '1,000 mm')]), '“1 meter is **1,000** millimeters.”'),
        S('Make a table', TB(['mm', 'm'], ['1,000', '1'], ['10,000', '10'], ['50,000', '50'], h=1), '“1,000 mm is 1 m, so 50,000 mm is 50 m.”'),
        S('Count the thousands', BM([(5, '50,000', 'b'), (2, '2,000', 'y')], [(5, '50 m', 'b'), (2, '2 m', 'y')]), '“52,000 is 52 thousands. **52,000 mm = 52 m**”')],
        ('34,000 mm = ? m', '34 m', '340 m'), use='a meter stick'),
    W('5,200', 'Changed to centimeters', 'Divided by 10: **52,000 ÷ 10 = 5,200**. That is centimeters, not meters.', 'Go on: 100 cm is 1 m.', [
        S('Look at 1 cm', RL(3, (0, 1), sub=10), '“10 mm is 1 centimeter. So 52,000 mm is 5,200 **cm**.”'),
        S('Go on to meters', NL(0, 100, 10, m=[(100, '1 m', 'r')]), '“100 centimeters make 1 **meter**. I divide by 100 too.”'),
        S('Do both steps', mach('52,000', '÷ 10', '5,200', '÷ 100', '52', hi=2), '“mm, then cm, then m. **52,000 mm = 52 m**”')],
        ('17,000 mm = ? m', '17 m', '1,700 m'), use='a ruler and a meter stick')])]

D['g4-convert-units-of-time'] = [Q('7 minutes = 420 seconds', '420', [
    W('700', 'Used 100 seconds', 'Did **7 × 100 = 700**. But 1 minute is 60 seconds.', '1 minute is 60 seconds.', [
        S('Watch 1 minute', CK((12, 0, '60 seconds'), five=2), '“The second hand goes round 1 time. That is **60** seconds.”'),
        S('Make 7 minutes', BM([(1, '60', 'y')] * 7, top='7 minutes'), '“7 minutes. Each minute is 60 seconds.”'),
        S('Count in 60s', hops(60, 7), '“7 × 6 = 42, so 7 × 60 = 420. **7 minutes = 420 seconds**”')],
        ('5 minutes = ? seconds', '300', '500'), use='a clock with a second hand'),
    W('67', 'Added 60', 'Added: **7 + 60 = 67**. But every minute has 60 seconds, so we multiply.', '7 groups of 60, not 7 and 60.', [
        S('Show 1 minute, then 2', hops(60, 2), '“1 minute is 60 seconds. 2 minutes is **120** seconds, not 62.”'),
        S('Every minute gives 60 more', BM([(1, '60', 'y')] * 7, top='7 minutes'), '“7 minutes is **7 groups of 60**.”'),
        S('Multiply', TB(['min', 'seconds'], ['1', '60'], ['2', '120'], ['7', '420'], h=1, hi=[(3, None)]), '“7 × 60 = 420. **7 minutes = 420 seconds**”')],
        ('4 minutes = ? seconds', '240', '64'), use='a clock with a second hand')], short='Minutes to seconds'),
    Q('45 days = 6 weeks and 3 days', '6 weeks and 3 days', [
    W('4 weeks 5 days', 'Used 10 days in a week', 'Used groups of 10: 4 tens and 5 ones. A week has **7** days.', 'Make groups of 7 days.', [
        S('Say the days of 1 week', HC(1, 7, c=7), '“Sunday, Monday ... Saturday. 1 week is **7** days.”'),
        S('Make rows of 7', HC(1, 42, c=7), '“Each row is 1 week. 1, 2, 3, 4, 5, **6** weeks is 42 days.”'),
        S('Count the days left', HC(1, 45, c=7, hi=[43, 44, 45]), '“43, 44, 45: 3 more days. 45 days is **6 weeks and 3 days**.”')],
        ('38 days in weeks and days?', '5 weeks 3 days', '3 weeks 8 days'), use='a calendar'),
    W('6 weeks', 'Forgot the days left', 'Found 6 weeks, but **6 × 7 = 42** is only 42 days. 3 days are left.', '42 days. Count on to 45.', [
        S('Show 6 weeks', HC(1, 42, c=7), '“6 rows of 7 is 42 days. We need 45 days.”'),
        S('Put the days left', HC(1, 45, c=7, hi=[43, 44, 45]), '“43, 44, 45. **3 days** do not make a full week.”'),
        S('Write both parts', BM([(6, '6 weeks: 42 days', 'b'), (2, '3 days', 'y')], top='45 days'), '“42 + 3 = 45. 45 days is **6 weeks and 3 days**.”')],
        ('30 days in weeks and days?', '4 weeks 2 days', '4 weeks'), use='a calendar')], short='Days to weeks')]

QT = lambda n, w='1 quart': G(*[2] * n, t='cup', c='b', w=w)
D['g4-customary-capacity-cups-pints-quarts-and-gallons'] = [Q('6 quarts = 12 pints', '12 pints', [
    W('3', 'Divided', 'Divided: **6 ÷ 2 = 3**. But a pint is smaller, so we need more.', 'Smaller unit, bigger number.', [
        S('Which is bigger?', LB(('1 quart', 2, 'b'), ('1 pint', 1, 'y'), up=1), '“1 quart holds the same as **2** pints. A pint is smaller.”'),
        S('Fill 6 quarts', QT(6), '“Each quart is 2 pints. Do I need more than 6 pints?” (Yes)'),
        S('Count in 2s', hops(2, 6), '“2, 4, 6, 8, 10, 12. **6 quarts = 12 pints**”')],
        ('Change 8 quarts to pints.', '16 pints', '4 pints'), use='a quart jug and a pint cup'),
    W('8', 'Added 2', 'Added: **6 + 2 = 8**. But every quart has 2 pints, not only one of them.', '6 groups of 2, not 6 and 2.', [
        S('Show 1 quart, then 2', QT(2), '“1 quart is 2 pints. 2 quarts is **4** pints.”'),
        S('Every quart gives 2 more', QT(6), '“6 quarts is **6 groups of 2** pints.”'),
        S('Multiply', TB(['quarts', 'pints'], ['1', '2'], ['2', '4'], ['6', '12'], h=1, hi=[(3, None)]), '“6 × 2 = 12. **6 quarts = 12 pints**”')],
        ('Change 5 quarts to pints.', '10 pints', '7 pints'), use='a quart jug and a pint cup')], short='Quarts to pints'),
    Q('2 gallons = 8 quarts, 3 gallons = 12 quarts', '8 and 12', [
    W('5 and 6', 'Added 1 each time', 'Counted on from 4: 4, 5, 6. But 1 more gallon is **4** more quarts, not 1 more.', '1 more gallon is 4 more quarts.', [
        S('Show 1 gallon', G(4, t='cup', c='b', w='1 gallon'), '“1 gallon is 4 quarts.”'),
        S('Put 1 more gallon', G(4, 4, t='cup', c='b', w='1 gallon'), '“1 more gallon. That is **4 more** quarts: 4 + 4 = 8.”'),
        S('Put 1 more gallon again', G(4, 4, 4, t='cup', c='b', w='1 gallon'), '“8 + 4 = 12. The table is 4, **8**, **12**.”')],
        ('How many quarts are 5 gallons?', '20', '8'), use='a gallon jug, a quart jug'),
    W('8 and 16', 'Doubled each time', 'Doubled: 4, 8, 16. But 3 gallons is only 1 more gallon than 2: **8 + 4 = 12**.', 'Add 4 each time. Do not double.', [
        S('Show 2 gallons', G(4, 4, t='cup', c='b', w='1 gallon'), '“2 gallons is 8 quarts. That is right.”'),
        S('Put only 1 more gallon', G(4, 4, 4, t='cup', c='b', w='1 gallon'), '“3 gallons is **1 more** gallon. I add 4, not 8.”'),
        S('Read the table', TB(['gallons', 'quarts'], ['1', '4'], ['2', '8'], ['3', '12'], h=1, hi=[(3, None)]), '“1 × 4, 2 × 4, 3 × 4. The answers are **8 and 12**.”')],
        ('1 week is 7 days, 2 weeks 14. And 3 weeks?', '21', '28'), use='a gallon jug, a quart jug')], short='The table')]

D['g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds'] = [Q('5 feet = 60 inches', '60', [
    W('17', 'Added 12', 'Added: **5 + 12 = 17**. But every foot has 12 inches, so we multiply.', '5 groups of 12, not 5 and 12.', [
        S('Show 1 foot, then 2', hops(12, 2), '“1 foot is 12 inches. 2 feet is **24** inches. That is more than 17 already.”'),
        S('Every foot gives 12 more', BM([(1, '12', 'y')] * 5, top='5 feet'), '“5 feet is **5 groups of 12**.”'),
        S('Count in 12s', hops(12, 5), '“12, 24, 36, 48, 60. **5 feet = 60 inches**”')],
        ('3 feet = ? inches', '36', '15'), use='a 1 foot ruler'),
    W('50', 'Used 10 inches', 'Used 10 inches in a foot: **5 × 10 = 50**. But 1 foot is 12 inches.', '1 foot is 12 inches, not 10.', [
        S('Look at 1 foot', RL(12, (0, 12), u='in', w='1 foot'), '“Read the last number on the ruler. 1 foot is **12** inches.”'),
        S('Split 12 into 10 and 2', GM([10, 2], [5], [[50, 10]]), '“5 × 10 = 50. I still need 5 × 2 = **10**.”'),
        S('Add the 2 parts', BM([(1, '12', 'y')] * 5, top='60 inches'), '“50 + 10 = 60. **5 feet = 60 inches**”')],
        ('4 feet = ? inches', '48', '40'), use='a 1 foot ruler')]),
    Q('3 pounds = 48 ounces', '48', [
    W('36', 'Used 12 ounces', 'Used the number for feet: **3 × 12 = 36**. But 1 pound is 16 ounces.', 'Feet use 12. Pounds use 16.', [
        S('Match unit and number', TB(['1 foot', '12 inches'], ['1 pound', '16 ounces'], hi=[(1, None)]), '“Feet and inches: 12. Pounds and ounces: **16**.”'),
        S('Make 3 pounds', BM([(1, '16', 'y')] * 3, top='3 pounds'), '“3 pounds. Each pound is 16 ounces.”'),
        S('Count in 16s', hops(16, 3), '“16, 32, 48. **3 pounds = 48 ounces**”')],
        ('2 pounds = ? ounces', '32', '24'), use='the table of units'),
    W('38', 'Forgot the new ten', 'Multiplied **3 × 6 = 18**, wrote the 8 and forgot the new ten: 3 × 1 ten is 3 tens.', '3 × 6 = 18 gives 1 more ten.', [
        S('Split 16 into 10 and 6', GM([10, 6], [3], [[30, 18]]), '“3 × 10 = 30 and 3 × 6 = 18.”'),
        S('Look at the 18', B(18, n={'t': 1}), '“18 is **1 ten** and 8 ones. Do not lose the ten.”'),
        S('Add the 2 parts', B(48, n={'t': 1}), '“30 + 18 = 48. **3 pounds = 48 ounces**”')],
        ('4 pounds = ? ounces', '64', '44'), use=BLOCKS)])]

D['g4-convert-between-metric-and-imperial-units'] = [Q('8 inches is about 20 cm', '20 cm', [
    W('10.5', 'Added 2.5', 'Added: **8 + 2.5 = 10.5**. But every inch is about 2.5 cm, so we multiply.', '8 groups of 2.5', [
        S('Show 1 inch', NL(0, 5, 2.5, j=[(0, 2.5, '1 inch')]), '“1 inch is about 2.5 cm.”'),
        S('Show 2 inches', NL(0, 5, 2.5, j=[(0, 2.5, '1 inch'), (2.5, 5, '1 inch')]), '“2 inches is 2.5 + 2.5 = 5 cm. **Every** inch gives 2.5 more.”'),
        S('Count to 8 inches', NL(0, 20, 5, j=[(i * 5, i * 5 + 5, '2 inches') for i in range(4)]), '“2 inches is 5 cm. 4 fives are 20. 8 inches is about **20 cm**.”')],
        ('6 inches is about ? cm', '15 cm', '8.5 cm'), use='a ruler with inches and cm'),
    W('16.5', 'Forgot 8 halves', 'Did **8 × 2 = 16**, then added one 0.5. We need 8 halves.', '8 halves make 4. 16 + 4 = 20.', [
        S('Split 2.5 into 2 and 0.5', BM([(4, '2 cm', 'b'), (1.6, '0.5', 'y')], top='1 inch'), '“1 inch is 2 cm and a **half** cm.”'),
        S('Do both parts 8 times', GM([2, 0.5], [8], [[16, 4]]), '“8 × 2 = 16. 8 halves make **4**.”'),
        S('Add the 2 parts', BM([(16, '16', 'b'), (5, '4', 'y')], top='20 cm'), '“16 + 4 = 20. 8 inches is about **20 cm**.”')],
        ('4 inches is about ? cm', '10 cm', '8.5 cm'), use='a ruler with inches and cm')]),
    Q('2 kg is about 4.4 lb', '4.4 lb', [
    W('4.2', 'Forgot to double the 0.2', 'Doubled only the 2, and kept 0.2. Or added: **2 + 2.2 = 4.2**.', 'Double both parts: 2 × 2 and 2 × 0.2.', [
        S('Show 1 kg', BM([(4, '2 lb', 'b'), (1.6, '0.2', 'y')], top='1 kg'), '“1 kg is about 2 pounds and **0.2** more.”'),
        S('Put 1 more kg', BM([(4, '2 lb', 'b'), (1.6, '0.2', 'y')], [(4, '2 lb', 'b'), (1.6, '0.2', 'y')], l=['1 kg', '1 kg']), '“2 kg is **2 of everything**: two 2s and two 0.2s.”'),
        S('Add it all', C('2.2', '2.2', '+', ans='4.4'), '“2 × 2.2 = 4.4. 2 kg is about **4.4 lb**.”')],
        ('3 kg is about ? lb', '6.6 lb', '5.2 lb or 6.2 lb'), use='a 1 kg bag of rice or sugar'),
    W('44', 'Lost the decimal point', 'Worked out **2 × 22 = 44** and did not write the decimal point.', 'The answer is near 2 × 2 = 4.', [
        S('Make a guess first', NL(0, 5, 1, j=[(0, 2, '1 kg'), (2, 4, '1 kg')]), '“1 kg is about 2 pounds. So 2 kg is about **4** pounds.”'),
        S('Check 44', BM([(1, '2.2', 'b'), (1, '2.2', 'b')], top='near 4, not 44'), '“Can 2 small bags be 44 pounds?” (No)'),
        S('Write the point', C('2.2', '2.2', '+', hi=1, ans='4.4'), '“The point stays under the point. 2 kg is about **4.4 lb**.”')],
        ('4 kg is about ? lb', '8.8 lb', '88 lb'), use='a 1 kg bag of rice or sugar')])]

CUPS = lambda n: [(200, '200', 'b')] * n
D['g4-measurement-word-problems-distance-time-mass-money-and-capacity'] = [Q('1,000 − 600 = 400 mL left', '400', [
    W('997', 'Took away 3, not 600', 'Took away 3 cups as 3 mL: **1,000 − 3 = 997**.', '3 cups is 3 × 200 mL.', [
        S('Show 1 cup', JG((200, 1000, '1 cup', 200), (1000, 1000, '1 L', 200)), '“1 cup is not 1 mL. 1 cup is **200 mL**.”'),
        S('Pour 3 cups', BM(CUPS(3) + [(400, '?', 'w')], top='1,000 mL'), '“200, 400, 600. 3 cups is **600 mL**.”'),
        S('Take away 600', BM([(600, '600', 'b'), (400, '400', 'y')], top='1,000 mL'), '“1,000 − 600 = 400. **400 mL** is left.”')],
        ('1 L. Pour 2 cups of 300 mL. Left?', '400 mL', '998 mL'), use='a 1 L bottle and 3 cups'),
    W('600', 'Stopped too soon', '**3 × 200 = 600** is in the cups. We want the juice left.', 'How much is left? 1 more step.', [
        S('Show the juice in the cups', BM(CUPS(3) + [(400, '?', 'w')], top='1,000 mL'), '“600 mL is in the cups. Is this what we want?” (No)'),
        S('Look in the pitcher', JG((400, 1000, 'left', 200)), '“What is still in the pitcher? This is the juice **left**.”'),
        S('Do the last step', BM([(600, '600', 'b'), (400, '400', 'y')], top='1,000 mL'), '“1,000 − 600 = 400. **400 mL** is left.”')],
        ('1 L. Pour 4 cups of 200 mL. Left?', '200 mL', '800 mL'), use='a 1 L bottle and 3 cups')], short='The juice'),
    Q('20 minutes before 7:15 is 6:55', '6:55 a.m.', [
    W('6:95', 'Subtracted like numbers', 'Did **715 − 20 = 695**. But an hour has only 60 minutes.', 'Go back to 7:00 first.', [
        S('Look at the minutes', CK((7, 15, '7:15'), hi='m'), '“The minutes go from 0 to 59. There is no 95 on a clock.”'),
        S('Go back to 7:00', tl(['6:55', '7:00', '7:15'], ['<5 min', '<15 min'], [1, 1.6], end='7:00'), '“15 minutes back is 7:00. 20 is 15 and 5, so **5** more.”'),
        S('Go back 5 more', CK((6, 55, '6:55')), '“5 minutes before 7:00 is **6:55 a.m.**”')],
        ('What time is 20 minutes before 8:10?', '7:50', '7:90'), use=CLOCK),
    W('7:35', 'Went forward', 'Added 20 minutes. But **early** means before 7:15.', 'Early means before. Go back in time.', [
        S('Say what early means', tl(['early', '7:15', 'late'], ['before', 'after']), '“School starts at 7:15. Early is **before** 7:15.”'),
        S('Jump back, not forward', tl(['6:55', '7:00', '7:15'], ['<5 min', '<15 min'], [1, 1.6]), '“Back 15 minutes is 7:00. Back 5 more is 6:55.”'),
        S('Read the clock', CK((6, 55, '6:55')), '“6:55 is before 7:15. Fatima comes at **6:55 a.m.**”')],
        ('What time is 25 minutes before 4:15?', '3:50', '4:40'), show=0, use=CLOCK)], short='The time')]

def sq(hi=()): return TB(['', 'Bus A', 'Bus B', 'Bus C'], ['School', '07:45', '08:10', '08:40'], ['Souq', '07:58', '08:23', ''], ['Park', '08:12', '08:37', '09:06'], ['Library', '08:30', '08:55', '09:20'], h=1, z=21, hi=hi)
TR, TJ, TZ = ['10:48', '11:00', '12:00', '12:05'], ['12 min', '1 h', '5 min'], [1.1, 1.5, .9]
D['g4-calculate-with-timetables'] = [Q('10:48 to 12:05 is 1 h 17 min', '1 h 17 min', [
    W('1 h 57 min', 'Subtracted like numbers', 'Did **1,205 − 1,048 = 157**. But 1 hour is 60 minutes, not 100.', 'Jump to the next hour first.', [
        S('Jump to 11:00', tl(TR[:2], TJ[:1]), '“10:48 and what is 11:00? 48 + 12 = 60. **12 minutes**.”'),
        S('Jump to 12:00, then 12:05', tl(TR, TJ, TZ), '“1 hour more, and then 5 minutes more.”'),
        S('Add the jumps', BM([(1.5, '1 h', 'b'), (1.2, '12 min', 'y'), (1, '5 min', 'y')], top='1 h 17 min'), '“12 + 5 = 17. The trip is **1 h 17 min**.”')],
        ('How long: 9:50 to 11:10?', '1 h 20 min', '1 h 60 min'), use=CLOCK),
    W('2 h 17 min', 'Subtracted the hours', 'Did **12 − 10 = 2** for the hours. But only 1 hour is full.', '2 hours is too long. Jump and see.', [
        S('Jump 2 hours', tl(['10:48', '11:48', '12:48'], ['1 h', '1 h']), '“2 hours after 10:48 is 12:48. Our train is there at 12:05, **before** that.”'),
        S('Jump on the time line', tl(TR, TJ, TZ), '“12 minutes, **1 hour**, 5 minutes. I see 1 full hour.”'),
        S('Add the jumps', BM([(1.5, '1 h', 'b'), (1.2, '12 min', 'y'), (1, '5 min', 'y')], top='1 h 17 min'), '“12 + 5 = 17. The trip is **1 h 17 min**.”')],
        ('How long: 8:45 to 10:10?', '1 h 25 min', '2 h 25 min'), use=CLOCK)], short='How long?'),
    Q('At 08:20 the next bus is 08:23', '08:23', [
    W('07:58', 'Chose a bus that is gone', 'It is 08:20 now. The **07:58** bus is gone.', 'Next means after 08:20.', [
        S('Find the Souq row', sq([(2, None)]), '“We are at the Souq. We look only at this row.”'),
        S('Put the time now', tl(['07:58', '08:20', '08:23'], ['gone', 'next'], [1.5, 1], end='08:20'), '“It is **08:20** now. 07:58 is before. That bus is gone.”'),
        S('Read the next bus', sq([(2, 2)]), '“08:23 is after 08:20. The next bus is **08:23**, Bus B.”')],
        ('08:15 at the Park. Next bus?', '08:37', '08:12'), use='the schedule and a ruler'),
    W('08:37', 'Read the Park row', 'Found a time after 08:20, but in the **Park** row.', 'Put a ruler under the Souq row.', [
        S('Where are we?', sq([(2, 0)]), '“Read the question. We are at the **Souq**.”'),
        S('Put a ruler under the row', sq([(2, None)]), '“These are the times at the Souq: 07:58 and 08:23.”'),
        S('Find the first one after 08:20', sq([(2, 2)]), '“The next bus is at **08:23**. It is Bus B.”')],
        ('08:15 at the School. Next bus?', '08:40', '08:23'), use='the schedule and a ruler')], short='The next bus')]


# ================================================================ multiples, factors, primes
SIX = [6, 12, 18, 24, 30]
D['g4-multiples'] = [Q('Multiples of 6: 6, 12, 18, 24, 30', '6, 12, 18, 24, 30', [
    W('Started at 0', 'Started at 0', 'Wrote 0, 6, 12, 18, 24. The first multiple is **1 × 6 = 6**.', 'Start with 1 group: 1 × 6.', [
        S('Make 1 group of 6', A(1, 6), '“I start with 1 group of 6. The first multiple is **6**.”'),
        S('Put 1 more row each time', A(5, 6), '“6, 12, 18, 24, 30. 5 rows, 5 multiples.”'),
        S('Color them on the chart', HC(1, 30, hi=SIX), '“The first 5 multiples of 6 are **6, 12, 18, 24, 30**.”')],
        ('First 5 multiples of 4?', '4, 8, 12, 16, 20', '0, 4, 8, 12, 16'), use='counters'),
    W('Skipped 24', 'Missed one jump', 'Wrote 6, 12, 18, 30, 36. From 18 to 30 is 12, not 6.', 'Every jump is 6. 18 + 6 = 24.', [
        S('Check each jump', NL(0, 36, 6, j=[(0, 6, '6'), (6, 12, '6'), (12, 18, '6'), (18, 30, '12')]), '“6, 6, 6, 12. Which jump is **too big**?” (18 to 30)'),
        S('Put the missing jump', hops(6, 5), '“18 + 6 = **24**. Then 24 + 6 = 30.”'),
        S('Color them on the chart', HC(1, 30, hi=SIX), '“5 multiples: **6, 12, 18, 24, 30**.”')],
        ('First 5 multiples of 7?', '7, 14, 21, 28, 35', '7, 14, 21, 35, 42'), use='a number line'),
    W('1, 2, 3, 6', 'Wrote the factors', 'These are the **factors** of 6. For multiples we count in 6s.', 'Multiples: count in 6s.', [
        S('Show what factors are', A(2, 3, lb=1), '“2 × 3 = 6 and 1 × 6 = 6. 1, 2, 3 and 6 are **factors** of 6.”'),
        S('Count in 6s', hops(6, 5), '“**Multiples** go on and on: 6, 12, 18 ...”'),
        S('Color them on the chart', HC(1, 30, hi=SIX), '“The first 5 multiples of 6 are **6, 12, 18, 24, 30**.”')],
        ('First 4 multiples of 8?', '8, 16, 24, 32', '1, 2, 4, 8'), use='a number line')], short='Multiples of 6'),
    Q('Is 57 a multiple of 6? No', 'No', [
    W('Yes', 'Did not check 57', 'Thinks 57 is in the 6s. But **9 × 6 = 54**, then 60.', '57 is between 54 and 60.', [
        S('Count in 6s to 60', HC(1, 60, hi=[6 * i for i in range(1, 11)]), '“54, then 60. Is 57 colored?” (No)'),
        S('Look between 54 and 60', NL(48, 60, 1, big=6, t=[(48, '48'), (54, '54'), (60, '60')], m=[(57, '57', 'r')]), '“57 is between 54 and 60. A jump of 6 goes **over** it.”'),
        S('Check odd or even', pairs(57 - 50), '“Multiples of 6 are even. 57 ends in 7: it is odd. The answer is **No**.”')],
        ('Is 45 a multiple of 6?', 'No', 'Yes'), use='a number chart')], short='Is 57 one?')]

def ftab(*r, hi=None): return TB(*r, **({'hi': hi} if hi else {}))
D['g4-factors'] = [Q('Factors of 54: 1, 2, 3, 6, 9, 18, 27, 54', '1, 2, 3, 6, 9, 18, 27, 54', [
    W('Missed 6 and 9', 'Missed a pair', 'Found 1, 2, 3, 18, 27, 54 and stopped. But **6 × 9 = 54** too.', 'Try 1, 2, 3 ... in order.', [
        S('Write the pairs in order', ftab(['1', '54'], ['2', '27'], ['3', '18']), '“1 × 54, 2 × 27, 3 × 18. 4 and 5 do not work. Go on.”'),
        S('Try 6', A(6, 9, lb=1), '“6 rows of 9 make 54. **6 and 9** are a pair.”'),
        S('Stop when the pairs meet', ftab(['1', '54'], ['2', '27'], ['3', '18'], ['6', '9'], hi=[(3, None)]), '“7 and 8 do not work. 9 is here already. 54 has **8 factors**.”')],
        ('Find all the factors of 28.', '1, 2, 4, 7, 14, 28', '1, 2, 14, 28'), use='counters'),
    W('54, 108, 162', 'Wrote the multiples', 'Counted in 54s. Those are multiples. Factors are 54 or smaller.', 'Factors multiply to make 54.', [
        S('Say what a factor is', A(6, 9, lb=1), '“6 × 9 = 54, so 6 and 9 are **factors** of 54.”'),
        S('Bigger or smaller?', NL(0, 162, 54, m=[(54, 'factors stop here', 'r')]), '“Can a factor of 54 be bigger than 54?” (No)'),
        S('Write the pairs', ftab(['1', '54'], ['2', '27'], ['3', '18'], ['6', '9']), '“1, 2, 3, 6, 9, 18, 27, 54. These are the **factors** of 54.”')],
        ('Find all the factors of 10.', '1, 2, 5, 10', '10, 20, 30'), use='counters'),
    W('Missed 1 and 54', 'Forgot 1 and the number', 'Forgot the first pair: **1 × 54 = 54**.', 'Start with 1 × the number.', [
        S('Make 1 row', BM([(1, '54', 'b')], top='1 row of 54'), '“1 row of 54 is 54. So **1 and 54** are factors.”'),
        S('Write this pair first', ftab(['1', '54'], ['2', '27'], ['3', '18'], ['6', '9'], hi=[(0, None)]), '“1 and the number itself are **always** factors.”'),
        S('Read all the factors', E('**1**, 2, 3, 6,', '9, 18, 27, **54**'), '“Down one side, up the other side. 54 has 8 factors.”')],
        ('Find all the factors of 12.', '1, 2, 3, 4, 6, 12', '2, 3, 4, 6'), use='counters')], short='Factors of 54'),
    Q('Has 17 no factors? Amal is not right', 'No', [
    W('Yes', 'Forgot 1 and 17', 'Tried 2, 3, 4 ... and found nothing. But **1 × 17 = 17**.', '1 and 17 are factors of 17.', [
        S('Try 2 rows', A(2, 9, x=1), '“2 rows are not equal: 9 and 8. So 2 is not a factor of 17.”'),
        S('Try 1 row', A(1, 17), '“1 row of 17 works. **1 × 17 = 17**”'),
        S('Write the factors', ftab(['1', '17']), '“17 has 2 factors, 1 and 17. **No**, Amal is not right.”')],
        ('Which factors does 13 have?', '1 and 13', 'No factors'), use='17 counters')], short='Is Amal right?')]

D['g4-prime-numbers'] = [Q('Factors of 15: 1, 3, 5, 15. Is 15 prime? No', 'No', [
    W('Yes: it is odd', 'Thinks odd means prime', '15 is odd, but it is not prime. **3 × 5 = 15**, so it has more than 2 factors.', 'Do not look at odd or even. Count the factors.', [
        S('Make equal rows', A(3, 5, lb=1), '“I can make 3 rows of 5. So 3 and 5 are factors of 15.”'),
        S('Write every pair', TB(['1', '15'], ['3', '5']), '“1 × 15 and 3 × 5. 15 has **4 factors**.”'),
        S('Prime or not?', TB(['prime', '2 factors'], ['15', '4 factors'], hi=[(1, None)]), '“A prime number has only 2 factors. **No**, 15 is not prime.”')],
        ('Is 21 prime?', 'No: 3 × 7 = 21', 'Yes: it is odd'), use='15 counters'),
    W('1, 15: Yes', 'Missed 3 and 5', 'Found only 1 and 15. With 2 factors 15 looks prime. But **3 × 5 = 15** too.', 'Try 2, 3, 4 before you say prime.', [
        S('Try 2 rows', A(2, 8, x=1), '“2 rows are not equal: 8 and 7. 2 is not a factor.”'),
        S('Try 3 rows', A(3, 5, lb=1), '“3 rows of 5 are equal. **3 and 5** are factors.”'),
        S('Count the factors', TB(['1', '15'], ['3', '5'], hi=[(1, None)]), '“1, 3, 5, 15. That is 4 factors. **No**, 15 is not prime.”')],
        ('Write all the factors of 35.', '1, 5, 7, 35', '1, 35'), use='15 counters'),
    W('3, 5: Yes', 'Forgot 1 and 15', 'Wrote only 3 and 5, and counted 2 factors. But **1 × 15 = 15** too.', 'Always start with 1 and the number.', [
        S('Make 1 row', A(1, 15), '“1 row of 15. So **1 and 15** are factors.”'),
        S('Make 3 rows', A(3, 5, lb=1), '“3 rows of 5. So 3 and 5 are factors too.”'),
        S('Count the factors', TB(['1', '15'], ['3', '5'], hi=[(0, None)]), '“1, 3, 5, 15. That is 4 factors. **No**, 15 is not prime.”')],
        ('Write all the factors of 21.', '1, 3, 7, 21', '3, 7'), show=2, use='15 counters')])]

D['g4-multiples-of-10-100-and-1000'] = [Q('13 × 300: 1,300, then 3,900', '3,900', [
    W('390', 'Multiplied by 30', 'Did 13 × 10 × 3, so **13 × 30 = 390**. But 300 is 100 × 3.', '300 is 3 hundreds: × 100, then × 3.', [
        S('Show 300', B(300), '“300 is **3 hundreds**. 300 = 100 × 3.”'),
        S('First × 100', mach('13', '× 100', '1,300', '× 3', '?', hi=1), '“13 × 100 = **1,300**. 13 hundreds.”'),
        S('Then × 3', mach('13', '× 100', '1,300', '× 3', '3,900', hi=2), '“3 × 1,300 = 3,900. **13 × 300 = 3,900**”')],
        ('12 × 400 =', '4,800', '480'), use=BLOCKS),
    W('1,303', 'Added the 3', 'The first step is right, 1,300. Then added: **1,300 + 3 = 1,303**.', 'Step 2 is × 3, not + 3.', [
        S('Do step 1', mach('13', '× 100', '1,300', '× 3', '?', hi=1), '“13 × 100 = 1,300. This is right.”'),
        S('Make 3 groups', BM([(1, '1,300', 'b')] * 3, top='?'), '“× 3 means **3 groups** of 1,300.”'),
        S('Add the 3 groups', NL(0, 3900, 1300, j=[(0, 1300, '1'), (1300, 2600, '2'), (2600, 3900, '3')]), '“1,300, 2,600, 3,900. **13 × 300 = 3,900**”')],
        ('14 × 200 =', '2,800', '1,402'), use=BLOCKS)]),
    Q('4,200 ÷ 70: 420, then 60', '60', [
    W('2,940', 'Multiplied by 7', 'Divided by 10, then multiplied: **420 × 7 = 2,940**. Both steps are ÷.', '÷ 70 is ÷ 10, then ÷ 7.', [
        S('Do step 1', mach('4,200', '÷ 10', '420', '÷ 7', '?', hi=1), '“4,200 ÷ 10 = 420. We share, so the answer gets smaller.”'),
        S('Share 420 into 7 parts', BM([(1, '?', 'l')] * 7, top='420'), '“Share again. 42 ÷ 7 = 6, so 420 ÷ 7 = **60**.”'),
        S('Check the 2 steps', mach('4,200', '÷ 10', '420', '÷ 7', '60', hi=2), '“Divide, then divide. **4,200 ÷ 70 = 60**”')],
        ('5,400 ÷ 90 =', '60', '4,860')),
    W('6', 'Divided by 700', 'Took off two 0s: 4,200 ÷ 100 = 42, then **42 ÷ 7 = 6**.', '70 is 7 tens. ÷ 10 only 1 time.', [
        S('Show 70', B(70), '“70 is **7 tens**. 70 = 10 × 7.”'),
        S('Divide by 10', mach('4,200', '÷ 10', '420', '÷ 7', '?', hi=1), '“4,200 ÷ 10 = **420**. One 0 goes, not two.”'),
        S('Divide by 7', BM([(1, '60', 'y')] * 7, top='420'), '“420 ÷ 7 = 60. **4,200 ÷ 70 = 60**”')],
        ('3,500 ÷ 50 =', '70', '7'), use=BLOCKS)])]


# ================================================================ comparing and missing numbers
def times(w1, w2, n, v, q=None): return BM([(1, str(v), 'y')], [(1, str(v), 'b')] * n, l=[w1, w2])
D['g4-multiplicative-comparison-times-as-many'] = [Q('30 is 6 times as many as 5', '6', [
    W('Swapped 6 and 5', 'Swapped the numbers', 'Wrote 30 is 5 times as many as 5. But **5 × 5 = 25**.', 'Count the groups of 5. There are 6.', [
        S('Show 5', A(1, 5), '“This is **5**. How many of these rows make 30?”'),
        S('Make 30 in rows of 5', A(6, 5, lb=1), '“1, 2, 3, 4, 5, **6** rows of 5.”'),
        S('Say the 2 sentences', MM((A(6, 5), '6 × 5'), (A(5, 6), '5 × 6')), '“30 is **6** times as many as 5. 30 is 5 times as many as 6.”')],
        ('24 = 4 × 6. 24 is ? times as many as 6.', '4', '6'), use='counters'),
    W('25', 'Subtracted', 'Found how many more: **30 − 5 = 25**. Times as many is about groups.', 'How many 5s are in 30?', [
        S('Compare 5 and 30', BM([(5, '5', 'y')], [(30, '30', 'b')]), '“25 is how many **more**. We want how many **times**.”'),
        S('Cut 30 into 5s', BM([(5, '5', 'y')], [(5, '5', 'b')] * 6), '“How many 5s are in 30? 1, 2, 3, 4, 5, **6**.”'),
        S('Say the sentence', A(6, 5, lb=1), '“6 × 5 = 30. 30 is **6 times** as many as 5.”')],
        ('18 is ? times as many as 6.', '3', '12'), use='counters')], short='30 = 6 × 5'),
    Q('4 times as much as 9 pounds: d = 4 × 9 = 36', '36', [
    W('13', 'Added', 'Added: **9 + 4 = 13**. That is 4 pounds more, not 4 times as much.', '4 times means 4 groups of 9.', [
        S('Draw the puppy', BM([(9, '9', 'y'), (27, '', 'x')], l=['puppy']), '“The puppy weighs 9 pounds. I draw 1 bar.”'),
        S('Draw the big dog', times('puppy', 'dog', 4, 9), '“4 times as much: **4 bars** of 9.”'),
        S('Multiply', hops(9, 4), '“9, 18, 27, 36. d = 4 × 9 = **36** pounds.”')],
        ('A cat weighs 5 kg. A dog weighs 3 times as much. The dog?', '15 kg', '8 kg'), use='paper strips'),
    W('45', 'Counted the puppy too', 'Added the puppy to the 4 groups: **9 + 36 = 45**.', 'The dog is 4 bars, not 5.', [
        S('Draw both animals', times('puppy', 'dog', 4, 9), '“This row is the puppy. This row is the dog.”'),
        S('Look only at the dog', BM([(1, '9', 'b')] * 4, l=['dog'], top='?'), '“How many 9s has the dog? **4**. We do not count the puppy.”'),
        S('Multiply', BM([(1, '9', 'b')] * 4, l=['dog'], top='36'), '“d = 4 × 9 = 36. The big dog weighs **36** pounds.”')],
        ('A bag is 8 kg. A box is 2 times as heavy. The box?', '16 kg', '24 kg'), use='paper strips')], short='The big dog')]

D['g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier'] = [Q('45 = n × 9, so n = 5', '5', [
    W('36', 'Subtracted', 'Found how much longer: **45 − 9 = 36**. We want how many times.', 'How many 9s are in 45?', [
        S('Draw both', BM([(45, '45', 'b')], [(9, '9', 'y')], l=['rope', 'string']), '“36 feet is how much **more**. We want how many **times**.”'),
        S('Put the string again and again', BM([(1, '9', 'y')] * 5, l=['rope'], top='45'), '“How many strings fit on the rope? 1, 2, 3, 4, **5**.”'),
        S('Count in 9s', hops(9, 5), '“5 × 9 = 45, so n = 5. The rope is **5 times** as long.”')],
        ('Rope: 24 feet. String: 6 feet. How many times as long?', '4', '18'), use='paper strips'),
    W('405', 'Multiplied', 'Multiplied: **45 × 9 = 405**. But 45 is already the big number.', '45 = n × 9. Divide to find n.', [
        S('Find the big number', BM([(45, '45', 'b')], [(9, '9', 'y')], l=['rope', 'string']), '“The rope is the long one: 45. The string is 9.”'),
        S('Read the equation', E('45 = ((n)) × 9'), '“45 is some number of 9s. Can n be bigger than 45?” (No)'),
        S('Divide', BM([(1, '9', 'y')] * 5, l=['rope'], top='45'), '“45 ÷ 9 = 5, so n = **5**. 5 times as long.”')],
        ('Rope: 30 feet. String: 5 feet. How many times as long?', '6', '150'), use='paper strips')], short='The rope'),
    Q('28 = 4 × s, so s = 7', '7', [
    W('112', 'Multiplied', 'Saw “times” and did **28 × 4 = 112**. But Lily has more, so Saad has less.', 'Lily has the bigger number.', [
        S('Who has more?', times('Saad', 'Lily', 4, '?'), '“Lily has 4 times as much. **Lily** has more. Saad has less than 28.”'),
        S('Share 28 into 4 parts', BM([(1, '?', 'b')] * 4, l=['Lily'], top='28'), '“4 equal parts make 28. What is 1 part?”'),
        S('Find 1 part', times('Saad', 'Lily', 4, 7), '“28 ÷ 4 = 7. s = 7. Saad has **QR 7**.”')],
        ('Lily has QR 20. That is 5 times what Saad has. Saad?', 'QR 4', 'QR 100'), use='28 counters'),
    W('24', 'Subtracted 4', 'Did **28 − 4 = 24**. That is 4 riyals less, not 4 times.', '4 equal parts make 28. Divide.', [
        S('Draw 4 equal parts', BM([(1, '?', 'b')] * 4, l=['Lily'], top='28'), '“4 times as much: Lily has **4 equal parts**.”'),
        S('Share 28', G(7, 7, 7, 7), '“I share 28 into 4 groups. Each group has **7**.”'),
        S('Check it', times('Saad', 'Lily', 4, 7), '“4 × 7 = 28. It works. Saad has **QR 7**.”')],
        ('Lily has QR 18. That is 3 times what Saad has. Saad?', 'QR 6', 'QR 15'), use='28 counters')], short='Lily and Saad')]

D['g4-find-missing-numbers'] = [Q('536 + 275 = 540 + 271', '271', [
    W('279', 'Added 4 to both', '536 to 540 is 4 more. Then added 4 to 275 too: **275 + 4 = 279**. Now one side is 8 too much.', 'One number goes up 4, so the other goes down 4.', [
        S('Look at the first numbers', BM([(6, '536', 'b'), (3, '275', 'y')], [(6.4, '540', 'b'), (2.6, '?', 'y')]), '“The 2 bars are the same length. 540 is 4 more than 536.”'),
        S('Move 4', E('536 **+ 4** = 540', '275 **− 4** = 271'), '“I **move** 4 from 275 to 536. So 275 loses 4.”'),
        S('Check both sides', BS('536 + 275', '540 + 271'), '“Both sides are 811. The missing number is **271**.”')],
        ('347 + 168 = 350 + ?', '165', '171'), use='counters on 2 plates'),
    W('811', 'Wrote the total', 'Added the left side: **536 + 275 = 811**. The = sign means both sides are the same.', '= means the same on both sides.', [
        S('Look at the = sign', BS('536 + 275', '540 + ?'), '“= is a balance. Both sides must be the **same**.”'),
        S('Put 811 in', BS('811', '540 + 811', 'r'), '“540 + 811 is too heavy. So 811 is not the missing number.”'),
        S('Move 4', E('536 **+ 4** = 540', '275 **− 4** = 271'), '“4 more here, 4 less there. The missing number is **271**.”')],
        ('248 + 136 = 250 + ?', '134', '384'), show=0, use='counters on 2 plates')]),
    Q('3,000 − 513 = 2,999 − 512', '512', [
    W('514', 'Added 1', '3,000 to 2,999 is 1 less. Then made 513 bigger by 1: **513 + 1 = 514**. That works for +, not for −.', 'In −, both numbers go down by 1.', [
        S('Show how far apart', tl(['513', '3,000'], ['the difference']), '“3,000 − 513 is how **far apart** the 2 numbers are.”'),
        S('Slide both numbers 1 back', tl(['512', '2,999'], ['the same']), '“3,000 goes back 1. So 513 goes back 1 too: **512**.”'),
        S('Check both sides', E('3,000 − 513 = 2,487', '2,999 − **512** = 2,487'), '“The difference is the same. The missing number is **512**.”')],
        ('2,000 − 356 = 1,999 − ?', '355', '357'), use='a paper strip on a number line')])]


# ================================================================ problems with multiplication and division
D['g4-solve-problems-with-multiplication'] = [Q('51 × 99 = 5,100 − 51 = 5,049', '5,049', [
    W('5,099', 'Took away 1', 'Did 51 × 100, then **5,100 − 1 = 5,099**. 99 is 1 group less, not 1 less.', 'Take away 1 group of 51.', [
        S('Show 100 groups of 51', BM([(6, '99 groups of 51', 'b'), (1, '51', 'y')], top='100 groups: 5,100'), '“51 × 100 = 100 × 51 = 5,100. That is 100 groups of 51.”'),
        S('Take away 1 group', BM([(6, '99 groups of 51', 'b'), (1, '51', 'd')], top='100 groups: 5,100'), '“I want 99 groups. I take away **1 group: 51**.”'),
        S('Subtract 51', L(5049, (5100, 5049, '− 51')), '“5,100 − 51 = 5,049. **51 × 99 = 5,049**”')],
        ('34 × 99 =', '3,366', '3,399')),
    W('5,151', 'Added 51', 'Did **5,100 + 51 = 5,151**. That is 101 groups of 51.', '99 is less than 100. Take away.', [
        S('More or less than 100?', NL(98, 101, 1, m=[(99, '99', 'r'), (100, '100', 'b')]), '“99 is 1 **less** than 100.”'),
        S('Take away 1 group', BM([(6, '99 groups of 51', 'b'), (1, '51', 'd')], top='100 groups: 5,100'), '“So the answer is less than 5,100. I take 1 group away.”'),
        S('Subtract 51', L(5049, (5100, 5049, '− 51')), '“5,100 − 51 = 5,049. **51 × 99 = 5,049**”')],
        ('42 × 99 =', '4,158', '4,242'))], short='51 × 99'),
    Q('1,462 × 28 = 39,474 + 1,462 = 40,936', '40,936', [
    W('39,475', 'Added 1', 'Did **39,474 + 1 = 39,475**. 28 is 1 more group, not 1 more.', 'Add 1 group of 1,462.', [
        S('Show 27 groups', BM([(1, '27 groups of 1,462', 'b')], top='39,474'), '“27 groups of 1,462 make 39,474.”'),
        S('Put 1 more group', BM([(5, '27 groups', 'b'), (2, '1,462', 'y')], top='28 groups'), '“28 groups is **1 more group**. One group is 1,462.”'),
        S('Add the group', tl(['39,474', '40,936'], ['+ 1,462']), '“39,474 + 1,462 = **40,936**”')],
        ('215 × 14 = 3,010. Find 215 × 15.', '3,225', '3,011')),
    W('39,502', 'Added 28', 'Did **39,474 + 28 = 39,502**. But 28 is the number of groups.', 'The groups are 1,462 big.', [
        S('What is in 1 group?', TB(['groups', '1 group'], ['27', '1,462'], ['28', '1,462'], h=1, hi=[(None, 1)]), '“28 is **how many** groups. Each group is 1,462.”'),
        S('Put 1 more group', BM([(5, '27 groups', 'b'), (2, '1,462', 'y')], top='28 groups'), '“From 27 to 28 groups I add one group: **1,462**.”'),
        S('Add the group', tl(['39,474', '40,936'], ['+ 1,462']), '“39,474 + 1,462 = **40,936**”')],
        ('124 × 12 = 1,488. Find 124 × 13.', '1,612', '1,501'))], short='1,462 × 28')]

D['g4-solve-problems-with-multiplication-and-division'] = [Q('259 ÷ 8 = 32 r 3: 33 tables, 5 empty seats', '33 tables, 5 empty seats', [
    W('32 tables', 'Forgot the last 3 people', '32 tables seat **32 × 8 = 256** people. 3 people have no seat.', '3 people are left. They need 1 more table.', [
        S('Fill 32 tables', MM((seats(8, 8), '32 full tables'),), '“32 × 8 = 256. 256 people have a seat.”'),
        S('Who is left?', BM([(5, '256', 'b'), (1, '3', 'y')], top='259 people'), '“259 − 256 = **3** people. They need a table too.”'),
        S('Put 1 more table', MM((seats(8, 8), '32 tables'), (seats(8, 3), '1 more')), '“32 + 1 = **33 tables**. The last table has 5 empty seats.”')],
        ('100 people. 8 seats at each table. How many tables?', '13', '12'), show=2, use='counters'),
    W('3 empty seats', 'Wrote the remainder', '**3** is the remainder: 3 people sit at the last table. The question asks for the empty seats.', 'Remainder = people. Empty seats = 8 − 3.', [
        S('Put 3 people at the table', seats(8, 3), '“The remainder is 3. That is 3 **people** at the last table.”'),
        S('Count the empty seats', seats(8, 3, num=True), '“1, 2, 3, 4, 5. **5** seats have no person.”'),
        S('Subtract: 8 seats, 3 people', BM([(3, '3 people', 'b'), (5, '5 empty', 'w')], top='8 seats'), '“8 − 3 = 5. There are 33 tables and **5 empty seats**.”')],
        ('50 people. 8 seats at each table. Empty seats at the last table?', '6', '2'), use='counters')])]

D['g4-multi-step-word-problems-divide-and-interpret-the-remainder'] = [Q('51 ÷ 6 = 8 r 3, so 9 tables', '9 tables', [
    W('8', 'Forgot the last 3 people', 'Dropped the remainder. 8 tables seat **8 × 6 = 48** people. 3 people have no seat.', 'The last 3 people need a table too.', [
        S('Fill 8 tables', MM((seats(6, 6), '8 full tables'),), '“8 × 6 = 48. 48 people have a seat.”'),
        S('Who is left?', BM([(4, '48', 'b'), (1, '3', 'y')], top='51 people'), '“51 − 48 = **3** people. Can they stand at the party?” (No)'),
        S('Put 1 more table', MM((seats(6, 6), '8 tables'), (seats(6, 3), '1 more')), '“8 + 1 = 9. They need **9 tables**.”')],
        ('40 people. 6 seats at each table. How many tables?', '7', '6'), show=2, use='counters'),
    W('8 r 3', 'Did not finish', 'The division is right. But the question asks for a number of **tables**.', 'What does r 3 mean? 3 people with no table.', [
        S('Say what each number is', TB(['8', 'full tables'], ['r 3', 'people left']), '“8 is tables. 3 is **people**, not tables.”'),
        S('Give the 3 people a table', seats(6, 3), '“3 people need 1 more table.”'),
        S('Write the answer', MM((seats(6, 6), '8 tables'), (seats(6, 3), '1 more')), '“8 + 1 = 9. The answer is **9 tables**.”')],
        ('27 people. 6 seats at each table. How many tables?', '5', '4 r 3'), use='counters'),
    W('11', 'Added the remainder', 'Added **8 + 3 = 11**. But 3 is people, not tables.', '3 people sit at 1 table, not at 3 tables.', [
        S('Say what the 3 is', TB(['8', 'full tables'], ['r 3', 'people left'], hi=[(1, None)]), '“The remainder is 3 **people**.”'),
        S('How many tables for 3?', seats(6, 3), '“3 people fit at **1** table. There are even 3 empty seats.”'),
        S('Add 1 table', MM((seats(6, 6), '8 tables'), (seats(6, 3), '1 more')), '“8 + 1 = 9. They need **9 tables**.”')],
        ('33 people. 6 seats at each table. How many tables?', '6', '8'), use='counters')])]


# ================================================================ tables
def col3(hi=()): return TB(['Color', 'Children'], ['blue', '17'], ['red', '3'], ['green', '9'], h=1, hi=hi)
D['g4-read-and-interpret-tables'] = [Q('14 more chose blue than red', '14', [
    W('20', 'Added', 'Added blue and red: **17 + 3 = 20**. That is how many in all.', 'How many more: find the difference.', [
        S('Find blue and red', col3([(1, None), (2, None)]), '“Blue is 17. Red is 3.”'),
        S('Draw both bars', BM([(17, '17', 'b')], [(3, '3', 'r'), (14, '?', 'd')], l=['blue', 'red']), '“How many **more** does blue have? Look at the empty part.”'),
        S('Subtract', BM([(17, '17', 'b')], [(3, '3', 'r'), (14, '14', 'd')], l=['blue', 'red']), '“17 − 3 = 14. **14 more** children chose blue.”')],
        ('15 children chose milk, 6 chose juice. How many more chose milk?', '9', '21'), use='cubes in 2 colors'),
    W('17', 'Read only blue', 'Wrote how many chose blue. We must compare blue with red.', 'Compare 2 numbers: blue and red.', [
        S('Read the question', E('((blue)) than ((red))'), '“Two colors are in the question. I need **2 numbers**.”'),
        S('Find both numbers', col3([(1, 1), (2, 1)]), '“Blue 17, red 3.”'),
        S('Compare them', BM([(17, '17', 'b')], [(3, '3', 'r'), (14, '14', 'd')], l=['blue', 'red']), '“17 − 3 = 14. **14 more** children chose blue.”')],
        ('12 children chose dogs, 5 chose cats. How many more chose dogs?', '7', '12'), use='cubes in 2 colors'),
    W('8', 'Used the green row', 'Compared blue with green: **17 − 9 = 8**. The question says red.', 'Put a finger on blue and on red.', [
        S('Find the 2 colors', E('((blue)) than ((red))'), '“Which colors do we compare? Blue and **red**.”'),
        S('Mark the 2 rows', col3([(1, None), (2, None)]), '“Red is 3. Green is not in this question.”'),
        S('Subtract', BM([(17, '17', 'b')], [(3, '3', 'r'), (14, '14', 'd')], l=['blue', 'red']), '“17 − 3 = 14. **14 more** children chose blue.”')],
        ('Same table. How many more chose blue than green?', '8', '14'), use='the table and a ruler')])]

def tw1(hi=()): return TB(['', 'Bus', 'Car', 'Total'], ['Boys', '18', '7', '25'], ['Girls', '13', '12', '25'], ['Total', '31', '19', '50'], h=1, hi=hi)
def tw2(a='a', b='b', hi=()): return TB(['', 'Running', 'Swimming', 'Total'], ['Boys', '13', '7', '20'], ['Girls', '9', a, '22'], ['Total', '22', b, '42'], h=1, hi=hi)
D['g4-two-way-tables'] = [Q('18 boys go by bus', '18', [
    W('13', 'Read the Girls row', 'Found the Bus column, but read the **Girls** row.', 'Boys row, Bus column.', [
        S('Find the Boys row', tw1([(1, None)]), '“Boys. My finger stays in this row.”'),
        S('Find the Bus column', tw1([(None, 1)]), '“Bus. My other finger goes down this column.”'),
        S('Stop where they meet', tw1([(1, 1)]), '“My 2 fingers meet at **18**. 18 boys go by bus.”')],
        ('Same table. How many girls go by car?', '12', '7'), use='the table and 2 paper strips'),
    W('31', 'Read the total', '**31** is all the children on the bus: 18 boys and 13 girls.', 'Total means boys and girls together.', [
        S('What is in the total?', PW('31', '18', '13', hi='w'), '“31 is boys **and** girls. We want only the boys.”'),
        S('Cover the Total row', tw1([(1, None)]), '“I look only at the Boys row.”'),
        S('Go to the Bus column', tw1([(1, 1)]), '“Boys and Bus meet at **18**.”')],
        ('Same table. How many boys go by car?', '7', '19'), use='the table and 2 paper strips')], short='Boys by bus'),
    Q('a = 13 and b = 20', 'a = 13, b = 20', [
    W('a = 31', 'Added the total', 'Added **9 + 22 = 31**. But 22 is the total: 9 is already in it.', '22 is the whole. Take away 9.', [
        S('Look at the Girls row', tw2(hi=[(2, None)]), '“9 run, a swim. 22 girls in all.”'),
        S('Draw it', R(22, 9, 'a', 'w', v=[9, 13]), '“22 is the **whole**. a is one part.”'),
        S('Take away the part', tw2('13', hi=[(2, 2)]), '“22 − 9 = 13. **a = 13**”')],
        ('Girls: 8 run, a swim. The total is 21. Find a.', '13', '29'), use='counters'),
    W('b = 6', 'Subtracted', 'Did **13 − 7 = 6**. But b is a total, so we add.', 'b is a total. Add boys and girls.', [
        S('Look at the column', tw2('13', hi=[(None, 2)]), '“7 boys swim. 13 girls swim. b is the **total**.”'),
        S('Put them together', R('b', 7, 13, 'w', v=[7, 13]), '“The total is more than 13. I **add**.”'),
        S('Write the total', tw2('13', '20', hi=[(3, 2)]), '“7 + 13 = 20. **b = 20**”')],
        ('9 boys and 15 girls swim. The total is b. Find b.', '24', '6'), use='counters')], short='Find a and b')]


# ================================================================ patterns
def strip(*n, last=3):
    """Rows of squares, one row for each step; the last squares are yellow (the new ones)."""
    m = max(n); r = []
    for i, k in enumerate(n): r += ([' ' * m] if i else []) + [('b' * (k - (last if i else 0)) + 'y' * (last if i else 0)).ljust(m)]
    return SQ(*r)
D['g4-extend-growing-shape-patterns'] = [Q('2, 5, 8, so step 4 has 11 squares', '11', [
    W('10', 'Added 2, not 3', 'Added 2: **8 + 2 = 10**. But 3 new squares come each time.', 'Look what is new in each step: 3.', [
        S('Compare step 1 and 2', strip(2, 5), '“2 squares, then 5. How many are **new**? 3.”'),
        S('Compare step 2 and 3', strip(2, 5, 8), '“5, then 8. 3 new squares again. The rule is **+ 3**.”'),
        S('Draw step 4', strip(2, 5, 8, 11), '“8 + 3 = 11. Step 4 has **11 squares**.”')],
        ('Steps: 3, 7, 11. How many squares in step 4?', '15', '14'), use='square tiles'),
    W('16', 'Doubled', 'Doubled step 3: **8 + 8 = 16**. But 2 to 5 is not a double.', 'Add 3 each time. Do not double.', [
        S('Is it a double?', strip(2, 5), '“2 and 2 is 4. Step 2 has 5. It does **not** double.”'),
        S('Count the new squares', strip(2, 5, 8), '“3 new squares, then 3 new squares. We **add 3**.”'),
        S('Draw step 4', strip(2, 5, 8, 11), '“8 + 3 = 11. Step 4 has **11 squares**.”')],
        ('Steps: 3, 7, 11. How many squares in step 4?', '15', '22'), use='square tiles'),
    W('12', 'Did 4 × 3', 'Used the + 3 as a times table: **4 × 3 = 12**. But step 1 has 2 squares, not 3.', 'Start from step 3 and add 3.', [
        S('Check with step 1', strip(2, 5), '“1 × 3 is 3. Step 1 has only **2**. So 4 × 3 does not work.”'),
        S('Go to step 3', strip(2, 5, 8), '“Step 3 has 8 squares. The next step has 3 more.”'),
        S('Draw step 4', strip(2, 5, 8, 11), '“8 + 3 = 11. Step 4 has **11 squares**.”')],
        ('Steps: 3, 7, 11. How many squares in step 4?', '15', '16'), use='square tiles')])]

OE = lambda n, hi=None: TB(['2', '5', '8', '11', '14'][:n], ['E', 'O', 'E', 'O', 'E'][:n], **({'hi': hi} if hi else {}))
D['g4-find-emergent-features-e-g-units-digit-cycle'] = [Q('2, 5, 8, 11, 14: odd and even alternate', 'Alternate', [
    W('All even', 'Looked only at 2', 'Saw that 2 is even and stopped. But 5 and 11 are odd.', 'Check every number, not only the first.', [
        S('Make 2 in pairs', pairs(2), '“2 makes a pair. 2 is **even**.”'),
        S('Make 5 in pairs', pairs(5), '“5 has one left with no partner. 5 is **odd**.”'),
        S('Write O or E for each one', OE(5), '“Even, odd, even, odd, even. They take turns: **alternate**.”')],
        ('4, 9, 14, 19. All odd, all even or alternate?', 'Alternate', 'All even'), use='counters'),
    W('All odd', 'Looked at the rule', 'Saw + 3 and said odd, because 3 is odd. We look at the numbers in the pattern.', 'Look at the numbers, not at the + 3.', [
        S('Start at 2', pairs(2), '“The pattern starts at 2. 2 is **even**. So it is not all odd.”'),
        S('Add 3 each time', NL(2, 14, 3, j=[(2 + 3 * i, 5 + 3 * i, '+ 3') for i in range(4)]), '“The numbers are 2, 5, 8, 11, 14.”'),
        S('Write O or E for each one', OE(5), '“Even, odd, even, odd, even. They take turns: **alternate**.”')],
        ('3, 7, 11, 15 (+ 4). All odd, all even or alternate?', 'All odd', 'All even'), show=2, use='counters')])]

D['g4-follow-a-given-rule-to-extend-a-number-pattern'] = [Q('Start at 9, add 6: 15, 21, 27, 33', '15, 21, 27, 33', [
    W('15, 20, 25, 30', 'Added 5, not 6', 'The first jump is right. Then added 5: **15 + 5 = 20**.', 'Every jump is + 6.', [
        S('Do the first jump', NL(9, 33, 6, j=[(9, 15, '+ 6')]), '“9 + 6 = 15. That is right.”'),
        S('The rule stays the same', NL(9, 33, 6, j=[(9, 15, '+ 6'), (15, 21, '+ 6')]), '“15 + 6 = **21**. The rule is still + 6.”'),
        S('Go on', NL(9, 33, 6, j=[(9 + 6 * i, 15 + 6 * i, '+ 6') for i in range(4)]), '“21 + 6 = 27, 27 + 6 = 33. **15, 21, 27, 33**”')],
        ('Start at 8. Add 7 each time. Write the next 3 numbers.', '15, 22, 29', '15, 21, 27'), use='a number line')], short='Add 6'),
    Q('50, 46, 42, 38, then 34: subtract 4', '34', [
    W('42', 'Went up', 'Found the 4, but added: **38 + 4 = 42**. The numbers get smaller.', 'Up or down? Down: subtract.', [
        S('Up or down?', LB(('50', 50, 'b'), ('46', 46, 'b'), ('42', 42, 'b'), ('38', 38, 'b'), up=1), '“Do the numbers go up or down?” (Down)'),
        S('Find each jump', NL(34, 50, 4, j=[(50, 46, '− 4'), (46, 42, '− 4'), (42, 38, '− 4')]), '“50 to 46 is 4 less. The rule is **subtract 4**.”'),
        S('Do 1 more jump', NL(34, 50, 4, j=[(50 - 4 * i, 46 - 4 * i, '− 4') for i in range(4)]), '“38 − 4 = **34**”')],
        ('40, 35, 30, 25. What is the next number?', '20', '30'), use='a number line'),
    W('35', 'Counted the start number', 'Counted back 4 but said 38 first: 38, 37, 36, 35.', 'The first jump back lands on 37.', [
        S('Start at 38', NL(32, 40, 1, m=[(38, 'start', 'b')]), '“I am at 38 already. I do not count it.”'),
        S('Count the jumps', NL(32, 40, 1, j=[(38 - i, 37 - i, str(i + 1)) for i in range(4)]), '“37, 36, 35, **34**. That is 4 jumps.”'),
        S('Check the pattern', NL(34, 50, 4, j=[(50 - 4 * i, 46 - 4 * i, '− 4') for i in range(4)]), '“50, 46, 42, 38, **34**. Every jump is 4.”')],
        ('30, 27, 24, 21. What is the next number?', '18', '19'), use='a number line')], short='Find the rule')]


# ================================================================ estimate area, long multiplication
D['g4-estimate-area'] = [Q('The area is about 11 cm²', '11', [
    W('19', 'Counted every part as 1', 'Counted each square the shape touches as 1 whole square. Some are only small parts.', 'Put small parts together to make 1 square.', [
        S('Count the whole squares', blob(whole=1), '“1, 2, 3, 4, 5, **6**. These are full, or nearly full.”'),
        S('Put parts together', blob(whole=1, parts=1), '“The 2 parts with a 7 make about 1 square. Then 8, 9, 10, 11.”'),
        S('Say about', BM([(6, '6 whole', 'b'), (5, '5 from parts', 'y')], top='about 11'), '“6 and 5 is 11. The area is **about 11 cm²**.”')],
        ('8 whole squares. 9 part squares make about 4 more. Area?', 'about 12', '17'), use='grid paper'),
    W('6', 'Counted only whole squares', 'Counted the full squares and forgot the parts. The parts are inside the shape too.', 'The parts count too. They make about 5 more.', [
        S('Count the whole squares', blob(whole=1), '“6 whole squares. Is all of the shape counted?” (No)'),
        S('Color the parts', blob(parts=1), '“These parts are inside too. 2 parts with the same color make about 1 square.”'),
        S('Put all together', blob(whole=1, parts=1), '“6 whole and 5 from parts. The area is **about 11 cm²**.”')],
        ('8 whole squares. The parts make about 4 more. Area?', 'about 12', '8'), use='grid paper'),
    W('20', 'Counted the whole grid', 'Counted all the squares of the grid: **5 × 4 = 20**. We want only the shape.', 'Stay inside the curved line.', [
        S('Trace the shape', blob(), '“Move your finger on the line. We count only what is **inside**.”'),
        S('Count the whole squares', blob(whole=1), '“6 whole squares are inside.”'),
        S('Put the parts together', blob(whole=1, parts=1), '“The parts make 7, 8, 9, 10, 11. The area is **about 11 cm²**.”')],
        ('A 4 by 4 grid. The shape: 7 whole, parts make 3 more. Area?', 'about 10', '16'), show=2, use='grid paper')])]

GRID3 = GM([200, 30, 1], [10, 3], [['2,000', '300', '10'], ['600', '90', '3']])
D['g4-multiply-a-3-digit-number-by-a-2-digit-number'] = [Q('231 × 13 = 693 + 2,310 = 3,003', '3,003', [
    W('924', 'Forgot the 0', 'Wrote 231, not 2,310, in the second row: **693 + 231 = 924**. The 1 in 13 is 1 ten.', 'The 1 is 1 ten: 231 × 10 = 2,310.', [
        S('Look at the 13', B(13), '“13 is **1 ten** and 3 ones. The 1 is worth 10.”'),
        S('Multiply by 10', TB(['Th', 'H', 'T', 'O'], ['', '2', '3', '1'], ['2', '3', '1', '0'], h=1, hi=[(2, None)]), '“231 × 10 = **2,310**. Every digit moves. I write the 0 first.”'),
        S('Add the 2 rows', C('693', '2310', '+', ans='3003'), '“693 + 2,310 = 3,003. **231 × 13 = 3,003**”')],
        ('122 × 14 =', '1,708', '610'), use='a place value chart'),
    W('693', 'Did only × 3', 'Multiplied by the ones: **231 × 3 = 693**. The ten is missing.', '13 is 10 and 3. Do both.', [
        S('Break 13 apart', GM(['231'], [10, 3], [['?'], ['693']]), '“3 rows are done. **10 rows** are missing.”'),
        S('Find the other part', GM(['231'], [10, 3], [['2,310'], ['693']]), '“231 × 10 = 2,310.”'),
        S('Add the 2 rows', C('693', '2310', '+', ans='3003'), '“693 + 2,310 = 3,003. **231 × 13 = 3,003**”')],
        ('213 × 12 =', '2,556', '426'), use='grid paper'),
    W('2,903', 'Forgot the new hundred', 'Both rows are right. Then added **9 + 1 = 10** tens, wrote 0 and forgot the new hundred.', '10 tens make 1 hundred. Write the 1.', [
        S('Add the ones and tens', C('693', '2310', '+', hi=2, ans='  03'), '“3 + 0 = 3. 9 + 1 = **10** tens.”'),
        S('Write the new hundred', C('693', '2310', '+', top={1: '1'}, hi=1, ans=' 003'), '“10 tens is 1 hundred. 6 + 3 + **1** = 10 hundreds.”'),
        S('Write the new thousand', C('693', '2310', '+', top={0: '1', 1: '1'}, hi=0, ans='3003'), '“10 hundreds is 1 thousand. 2 + 1 = 3. **3,003**”')],
        ('142 × 12 =', '1,704', '1,604'), use=BLOCKS)])]


# ================================================================ decimals
D['g4-order-and-compare-any-decimals-with-up-to-3-decimal-places'] = [Q('2.7 > 2.55', '>', [
    W('<', 'Read 55 as more than 7', 'Thinks 55 is more than 7. But the 7 is 7 tenths, and that is **70** hundredths.', 'Compare the tenths first: 7 and 5.', [
        S('Line up the places', PV(['2', '7', ''], ['2', '5', '5'], hi=1), '“The ones are the same. Tenths: **7** is more than 5.”'),
        S('Color the parts', DG((70, '0.7'), (55, '0.55')), '“7 tenths is 70 squares. 55 is only 55 squares.”'),
        S('Write the sign', E('2.7**0** > 2.55'), '“2.70 is more than 2.55. The sign is **>**.”')],
        ('Which sign? 3.8 ? 3.45', '>', '<'), use=GRID)], short='2.7 and 2.55'),
    Q('46.30 = 46.3', '=', [
    W('>', 'Read 30 as more than 3', 'Thinks 30 is more than 3. But the 0 is **0 hundredths**: it adds nothing.', '30 hundredths is the same as 3 tenths.', [
        S('Line up the places', PV(['46', '3', '0'], ['46', '3', ''], hi=2), '“Both have 46 ones and 3 tenths. 0 hundredths is nothing more.”'),
        S('Color the parts', MM((DG((30, '')), '0.30'), (DG((30, ''), t=1), '0.3')), '“30 hundredths and 3 tenths: the **same** size.”'),
        S('Write the sign', BS('46.30', '46.3'), '“They are equal. **46.30 = 46.3**”')],
        ('Which sign? 5.60 ? 5.6', '=', '>'), use=GRID)], short='46.30 and 46.3'),
    Q('In order: 0.405, 0.45, 0.546, 0.654', '0.405, 0.45, 0.546, 0.654', [
    W('0.45 first', 'Fewer digits is smaller', 'Put 0.45 first because it has only 2 digits after the point.', 'Write a 0 at the end: 0.450.', [
        S('Line up the places', PV3(['0', '4', '5', ''], ['0', '4', '0', '5'], hi=1), '“Both have 4 tenths. Look at the next place.”'),
        S('Compare the hundredths', PV3(['0', '4', '5', '0'], ['0', '4', '0', '5'], hi=2), '“5 and 0. So **0.405** is smaller than 0.450.”'),
        S('Put all 4 in order', NL(.4, .7, .05, t=[(.4, '0.4'), (.5, '0.5'), (.6, '0.6'), (.7, '0.7')], m=[(.405, '1', 'r'), (.45, '2', 'b'), (.546, '3', 'b'), (.654, '4', 'b')]), '“**0.405**, 0.45, 0.546, 0.654”')],
        ('Which is smaller: 0.37 or 0.308?', '0.308', '0.37'), use='a place value chart')], short='The order')]

D['g4-add-decimals-with-the-same-number-of-decimal-places'] = [Q('4.45 + 3.78 = 8.23', '8.23', [
    W('7.1113', 'Did not exchange', 'Wrote every sum in full: 7 ones, **11** tenths, **13** hundredths. One place holds only one digit.', '13 hundredths is 1 tenth and 3 hundredths.', [
        S('Add each column', PV(['7', '11', '13']), '“7, 11 and 13. Can 13 stay in one place?” (No)'),
        S('Exchange 10 hundredths', PV(['7', '12', '3'], hi=1), '“13 hundredths is **1 tenth** and 3 hundredths. 11 + 1 = 12 tenths.”'),
        S('Exchange 10 tenths', PV(['8', '2', '3'], hi=0), '“12 tenths is **1 one** and 2 tenths. **4.45 + 3.78 = 8.23**”')],
        ('2.56 + 4.67 =', '7.23', '6.1113'), use='place value counters'),
    W('8.13', 'Forgot the new tenth', 'Added **5 + 8 = 13**, wrote the 3 and forgot the new tenth.', 'Write the 1 over the tenths and add it.', [
        S('Add the hundredths', C('4.45', '3.78', '+', hi=3, ans='   3'), '“5 + 8 = 13. I write 3 and keep 1 tenth.”'),
        S('Write the new tenth', C('4.45', '3.78', '+', top={2: '1'}, hi=2, ans='  23'), '“4 + 7 + **1** = 12 tenths. I write 2 and keep 1 one.”'),
        S('Add the ones', C('4.45', '3.78', '+', top={0: '1', 2: '1'}, hi=0, ans='8.23'), '“4 + 3 + 1 = 8. **4.45 + 3.78 = 8.23**”')],
        ('3.28 + 1.45 =', '4.73', '4.63'), use='place value counters'),
    W('823', 'Lost the decimal point', 'The digits are right, but the point is missing.', 'The answer is near 4 + 4 = 8.', [
        S('Make a guess first', NL(0, 9, 1, j=[(0, 4, 'about 4'), (4, 8, 'about 4')]), '“4.45 is about 4. 3.78 is about 4. The answer is **about 8**.”'),
        S('Write the point first', C('4.45', '3.78', '+', hi=1, ans=' .  '), '“The point goes **under** the other points.”'),
        S('Read the answer', C('4.45', '3.78', '+', ans='8.23'), '“8.23 is near 8. **4.45 + 3.78 = 8.23**”')],
        ('1.36 + 2.47 =', '3.83', '383'), use='grid paper')])]

D['g4-subtract-decimals-with-the-same-number-of-decimal-places'] = [Q('7.43 − 2.18 = 5.25', '5.25', [
    W('5.35', 'Did not exchange', 'Did **8 − 3 = 5**, the wrong way. Or exchanged, but forgot to make the 4 tenths a 3.', 'Exchange 1 tenth for 10 hundredths.', [
        S('Look at the hundredths', C('7.43', '2.18', M, hi=3), '“I have 3 hundredths. Can I take away 8?” (No)'),
        S('Exchange 1 tenth', C('7.43', '2.18', M, top={2: '3', 3: '13'}, cr=[2, 3], hi=2), '“1 tenth is 10 hundredths. 4 tenths is now **3**.”'),
        S('Subtract each column', C('7.43', '2.18', M, top={2: '3', 3: '13'}, cr=[2, 3], ans='5.25'), '“13 − 8 = 5, 3 − 1 = 2, 7 − 2 = 5. **5.25**”')],
        ('6.72 − 2.35 =', '4.37', '4.43 or 4.47'), use='place value counters')]),
    Q('QR 4.50 − QR 1.75 = QR 2.75', '2.75', [
    W('3.25', 'Took small from big', 'In each column took the small digit from the big one: 5 − 0, 7 − 5, 4 − 1.', '50 dirhams is not enough. Exchange 1 riyal.', [
        S('Show QR 4.50', MO('1r', '1r', '1r', '1r', '50d'), '“I pay 75 dirhams. I have only 50 dirhams. Not enough.”'),
        S('Exchange 1 riyal', MO('1r', '1r', '1r', '50d', '50d', '50d'), '“1 riyal is 100 dirhams. Now I have 3 riyals and **150** dirhams.”'),
        S('Take away QR 1.75', MO('1r', '1r', '50d', '25d', '1r', '50d', '25d', x=3), '“150 − 75 = 75 and 3 − 1 = 2. **QR 2.75** is left.”')],
        ('Ali has QR 5.30. He spends QR 2.65. How much is left?', 'QR 2.65', 'QR 3.35'), use='play money'),
    W('6.25', 'Added', 'Added: **4.50 + 1.75 = 6.25**. But he spends money, so he has less.', 'He spends: take away.', [
        S('More or less?', MO('1r', '1r', '1r', '1r', '50d'), '“Ali **spends** money. Has he more or less now?” (Less)'),
        S('Draw it', BM([(2.75, '?', 'w'), (1.75, '1.75', 'y')], top='4.50'), '“4.50 is all his money. 1.75 goes away.”'),
        S('Take away', BM([(2.75, '2.75', 'b'), (1.75, '1.75', 'd')], top='4.50'), '“4.50 − 1.75 = 2.75. **QR 2.75** is left.”')],
        ('Sara has QR 6.50. She spends QR 2.25. How much is left?', 'QR 4.25', 'QR 8.75'), use='play money')], short='Ali has QR 4.50')]

D['g4-use-known-facts-to-add-and-subtract-decimals-within-1'] = [Q('0.56 + 0.12 = 0.68', '0.68', [
    W('6.8', 'Point in the wrong place', 'Used the fact 68, but wrote the point after the 6. 6.8 is more than 6 wholes.', '68 hundredths is 0.68.', [
        S('Show 0.56', DG((56, '0.56')), '“56 **hundredths**. It is less than 1 whole.”'),
        S('Put 0.12 more', DG((56, '56 + 12', 12)), '“56 + 12 = 68. Now **68 hundredths**. Still less than 1.”'),
        S('Write 68 hundredths', PV(['0', '6', '8']), '“0 ones, 6 tenths, 8 hundredths: **0.68**”')],
        ('I know 34 + 25 = 59. So 0.34 + 0.25 is ?', '0.59', '5.9'), use=GRID),
    W('68', 'Forgot the point', 'Wrote the whole number fact. But we add **hundredths**, not ones.', '68 hundredths, not 68 ones.', [
        S('Is it more than 1?', DG((56, '0.56'), (12, '0.12')), '“Both are less than 1 whole. Can they make 68 wholes?” (No)'),
        S('Put them together', DG((56, '68 squares', 12)), '“68 of 100 squares. That is 68 **hundredths**.”'),
        S('Write it with the point', C('0.56', '0.12', '+', hi=1, ans='0.68'), '“The point stays in its column. **0.56 + 0.12 = 0.68**”')],
        ('I know 41 + 36 = 77. So 0.41 + 0.36 is ?', '0.77', '77'), use=GRID),
    W('0.44', 'Subtracted', 'Took away: 56 − 12 = 44. The sign is **+**.', 'Circle the sign: +.', [
        S('Circle the sign', E('0.56 ((+)) 0.12'), '“Plus. The answer is **more** than 0.56.”'),
        S('Put 0.12 more', DG((56, '56 + 12', 12)), '“56 hundredths and 12 more is 68 hundredths.”'),
        S('Write the answer', PV(['0', '5', '6'], ['0', '1', '2'], ['0', '6', '8']), '“**0.56 + 0.12 = 0.68**”')],
        ('I know 53 + 24 = 77. So 0.53 + 0.24 is ?', '0.77', '0.29'), use=GRID)])]


# ================================================================ volume and coordinates
ROW = lambda y, n: [(x, 0, y) for x in range(n)]
TEN = ROW(0, 4) + ROW(1, 4) + ROW(2, 2); BASE = [(x, b, 0) for b in (0, 1) for x in range(4)]; TOP = [(x, 1, 1) for x in range(3)]
D['g4-cubic-centimetres'] = [Q('The volume is 10 cm³', '10 cm³', [
    W('17', 'Counted the squares', 'Counted all the squares in the picture: 10 at the front, 4 on top, 3 at the side.', 'Count cubes, not squares.', [
        S('Look at 1 cube', cubes([(0, 0, 0)]), '“I see 3 squares, but this is only **1 cube**.”'),
        S('Number the cubes', cubes(TEN, num=True), '“I touch each cube 1 time. 1, 2, 3 ... **10**.”'),
        S('Count by layers', TB(['top', '2'], ['middle', '4'], ['bottom', '4']), '“4 + 4 + 2 = 10. The volume is **10 cm³**.”')],
        ('Put 5 cubes in a row. What is the volume?', '5 cm³', '11 cm³'), use=CUBES),
    W('8', 'Missed the top cubes', 'Counted the 2 full layers: **4 + 4 = 8**. The 2 cubes on top are part of the solid.', 'Count every layer, also the top one.', [
        S('Count the bottom layer', cubes(ROW(0, 4), num=True), '“1, 2, 3, 4. The bottom layer has 4 cubes.”'),
        S('Put the next layer', cubes(ROW(0, 4) + ROW(1, 4), num=True), '“4 more. That is 8. Is the solid finished?” (No)'),
        S('Put the top layer', cubes(TEN, y=ROW(2, 2), num=True), '“2 more on top: 9, 10. The volume is **10 cm³**.”')],
        ('Bottom layer: 6 cubes. Top layer: 3 cubes. Volume?', '9 cm³', '6 cm³'), show=2, use=CUBES)], short='Find the volume'),
    Q('Draw a solid of 11 unit cubes', '11 unit cubes', [
    W('Drew too many cubes', 'Forgot the hidden cubes', 'Drew 11 cubes that we can see. With the hidden cubes the solid has more than 11.', 'Build it. Count the hidden cubes too.', [
        S('Build the bottom layer', cubes(BASE), '“2 rows of 4. This layer has **8** cubes.”'),
        S('Put 3 cubes on top', cubes(BASE + TOP, y=TOP), '“3 yellow cubes hide the cubes **under** them. They are still there.”'),
        S('Count by layers', MM((cubes(BASE), '8 cubes'), (cubes([(x, 0, 0) for x in range(3)], y=[(x, 0, 0) for x in range(3)]), '3 cubes')), '“8 + 3 = 11. This solid has **11 cubes**.”')],
        ('Build a box: 3 long, 2 wide, 2 high. How many cubes?', '12', '10'), use=CUBES)], short='Draw 11 cubes')]

D['g4-read-and-plot-coordinates'] = [Q('A is at (6, 3)', '(6, 3)', [
    W('(3, 6)', 'Went up first', 'Wrote the up number first: 3 up, then 6 across. The **across** number comes first.', 'Across first, then up.', [
        S('Start at 0. Go across', CO(8, 6, pt=[(6, 3, 'A', 'r')], ar=[(0, 0, 6, 0)]), '“Always go **across** first. 6 across.”'),
        S('Then go up', CO(8, 6, pt=[(6, 3, 'A', 'r')], ar=[(0, 0, 6, 0), (6, 0, 6, 3)]), '“Then go **up**: 3 up.”'),
        S('Write across, up', TB(['across', 'up'], ['6', '3'], h=1), '“Across, then up. A is at **(6, 3)**.”')],
        ('A point is 5 across and 2 up. Write its coordinates.', '(5, 2)', '(2, 5)'), use='grid paper'),
    W('(7, 4)', 'Counted 0 as 1', 'Counted the lines and said 1 at the 0 line. Each number is 1 too big.', 'Count the jumps. The first line is 0.', [
        S('Put a finger on 0', CO(8, 6, pt=[(0, 0, 'start', 'b'), (6, 3, 'A', 'r')]), '“I start at **0**, not at 1.”'),
        S('Count the jumps', CO(8, 6, pt=[(6, 3, 'A', 'r')], ar=[(i, 0, i + 1, 0) for i in range(6)]), '“1, 2, 3, 4, 5, **6** jumps across.”'),
        S('Count the jumps up', CO(8, 6, pt=[(6, 3, 'A', 'r')], ar=[(0, 0, 6, 0)] + [(6, i, 6, i + 1) for i in range(3)]), '“1, 2, **3** jumps up. A is at **(6, 3)**.”')],
        ('A point is 4 jumps across and 1 jump up from 0. Coordinates?', '(4, 1)', '(5, 2)'), use='grid paper'),
    W('(6, 0)', 'Forgot to go up', 'Went 6 across and stopped. But A is not on the bottom line.', 'Two numbers: across and up.', [
        S('Go across', CO(8, 6, pt=[(6, 3, 'A', 'r')], ar=[(0, 0, 6, 0)]), '“6 across. Am I at A?” (No)'),
        S('Go up to A', CO(8, 6, pt=[(6, 3, 'A', 'r')], ar=[(0, 0, 6, 0), (6, 0, 6, 3)]), '“Now 3 **up**. Now I am at A.”'),
        S('Write across, up', TB(['across', 'up'], ['6', '3'], h=1), '“6 across, 3 up. A is at **(6, 3)**.”')],
        ('A point is 2 across and 8 up. Write its coordinates.', '(2, 8)', '(2, 0)'), use='grid paper')])]

R3 = [(1, 2, '', 'b'), (6, 2, '', 'b'), (6, 5, '', 'b')]; REC = [([(1, 2), (6, 2), (6, 5), (1, 5)], 'l')]
D['g4-problem-solving-with-coordinates'] = [Q('The 4th vertex is (1, 5)', '(1, 5)', [
    W('(5, 1)', 'Swapped x and y', 'Found the right corner, but wrote the up number first.', 'Across first, then up.', [
        S('Find the corner', CO(8, 7, pg=REC, pt=R3 + [(1, 5, '?', 'r')]), '“The missing corner is here, at the top left.”'),
        S('Go across, then up', CO(8, 7, pg=REC, pt=R3 + [(1, 5, '?', 'r')], ar=[(0, 0, 1, 0), (1, 0, 1, 5)]), '“**Across 1**, then **up 5**.”'),
        S('Write across, up', TB(['across', 'up'], ['1', '5'], h=1), '“1 comes first. The 4th vertex is **(1, 5)**.”')],
        ('A rectangle: (2, 1), (7, 1), (7, 4). Find the 4th vertex.', '(2, 4)', '(4, 2)'), use='grid paper'),
    W('(1, 3)', 'Used the height', 'The side is 3 long, from 2 to 5. Wrote the length, **3**, not the place, 5.', 'Coordinates start at 0, not at the corner.', [
        S('Look at the side', CO(8, 7, pt=R3, ar=[(1, 2, 1, 5)]), '“The side goes up 3, but it starts at **2**.”'),
        S('Go up from 0', CO(8, 7, pg=REC, pt=R3 + [(1, 5, '?', 'r')], ar=[(1, 0, 1, 5)]), '“From 0, the corner is **5** up. 2 + 3 = 5.”'),
        S('Check the top corners', CO(8, 7, pg=REC, pt=R3[:2] + [(6, 5, '(6, 5)', 'b'), (1, 5, '(1, 5)', 'r')]), '“Both top corners are 5 up. The 4th vertex is **(1, 5)**.”')],
        ('A rectangle: (2, 1), (7, 1), (7, 4). Find the 4th vertex.', '(2, 4)', '(2, 3)'), use='grid paper'),
    W('(0, 5)', 'Went to the side line', 'Went across from (6, 5) to the edge of the grid. That shape is not a rectangle.', 'Stop over the corner (1, 2).', [
        S('Try (0, 5)', CO(8, 7, pg=[([(1, 2), (6, 2), (6, 5), (0, 5)], 'r')], pt=R3 + [(0, 5, '✗', 'r')]), '“Is this side straight up?” (No) “It is **not** a rectangle.”'),
        S('Go straight up from (1, 2)', CO(8, 7, pt=R3, ar=[(1, 2, 1, 5)]), '“The corner is **over** (1, 2). So across is 1.”'),
        S('Read the corner', CO(8, 7, pg=REC, pt=R3 + [(1, 5, '(1, 5)', 'r')]), '“1 across, 5 up. The 4th vertex is **(1, 5)**.”')],
        ('A rectangle: (2, 1), (7, 1), (7, 4). Find the 4th vertex.', '(2, 4)', '(0, 4)'), use='grid paper')])]

CAR = [3, 5, 4, 8]
D['g4-draw-line-graphs'] = [Q('Data 4, 7, 9, 12: the best scale is 1s', 'a) 1s', [
    W('b) 10s', 'Scale is too big', 'Chose 10s. The biggest number is only 12, so all the points are close together.', 'Small numbers need small steps.', [
        S('Find the biggest number', NL(0, 12, 1, m=[(4, '4', 'b'), (7, '7', 'b'), (9, '9', 'b'), (12, '12', 'r')]), '“The biggest number is **12**. Is it more than 100?” (No)'),
        S('Try 10s', LG([4, 7, 9, 12], 10, 100), '“All the points are at the bottom. Can you read 7 or 9?” (No)'),
        S('Try 1s', LG([4, 7, 9, 12], 1, 12), '“Now I can read 4, 7, 9 and 12. The best scale is **1s**.”')],
        ('The data is 3, 6, 8 and 11. Best scale: 1s, 10s or 100s?', '1s', '10s'), show=2, use='grid paper')], short='The scale'),
    Q('Points (1, 3), (2, 5), (3, 4), (4, 8), joined', '(1, 3), (2, 5) ...', [
    W('Plotted (3, 1)', 'Swapped hour and cars', 'Went 3 across and 1 up. But hour 1 is **across** and 3 cars is **up**.', 'Hour goes across. Cars go up.', [
        S('Read row 1 of the table', TB(['Hour', 'Cars'], ['1', '3'], ['2', '5'], ['3', '4'], ['4', '8'], h=1, hi=[(1, None)]), '“Hour **1**, **3** cars.”'),
        S('Across 1, up 3', LG(CAR, 1, 10, upto=1, hi=0, red=[(3, 1)]), '“Hour 1 across. 3 cars up. The point is at **(1, 3)**.”'),
        S('Plot all the points. Join them', LG(CAR, 1, 10), '“(1, 3), (2, 5), (3, 4), (4, 8). Now I join them in order.”')],
        ('Hour 2 has 6 cars. Which point do you plot?', '(2, 6)', '(6, 2)'), use='grid paper and a ruler'),
    W('Started the line at 0', 'Joined 0 to the first point', 'Drew a line from (0, 0) to (1, 3). The table has no hour 0.', 'Start at the first point, (1, 3).', [
        S('Look for hour 0', TB(['Hour', 'Cars'], ['1', '3'], ['2', '5'], ['3', '4'], ['4', '8'], h=1), '“Is there an hour 0 in the table?” (No) “We do not know it.”'),
        S('Take the extra line away', LG(CAR, 1, 10, x0=True), '“The line starts at the **first point**, not at 0.”'),
        S('Join only the 4 points', LG(CAR, 1, 10), '“From (1, 3) to (2, 5), to (3, 4), to **(4, 8)**. 3 lines.”')],
        ('Hours 1, 2, 3 have 4, 6, 5 cars. Where does the line start?', '(1, 4)', '(0, 0)'), use='grid paper and a ruler')], short='The line graph')]
