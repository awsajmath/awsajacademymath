"""Grade 1, third batch: money, moving and turning, sharing, picture graphs, measuring, times-tables, fractions, time, symmetry, two-digit sums."""
import math
from kit import *

D = {}
INK, RED, BLUE, FILL, YEL = '#1A1614', '#C62828', '#0D47A1', '#7A9AC2', '#F6C96A'
COINS, CLOCK, CT = 'play money', 'a paper clock', 'counters'


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3, d=''): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def cross(x, y, w, h): return ln(x, y, x + w, y + h, RED, 5) + ln(x + w, y, x, y + h, RED, 5)
def dot(x, y, r=11, c='#E05A50'): return f"<circle cx='{x:g}' cy='{y:g}' r='{r}' fill='{c}' stroke='{INK}' stroke-width='2'/>"
def head(x, y, a, c=RED, r=13):
    """An arrow head at x, y that points to a degrees (0 = up, 90 = right)."""
    p = lambda b: (x + r * math.sin(math.radians(b)), y - r * math.cos(math.radians(b))); (u, v), (s, t) = p(a + 152), p(a - 152)
    return f"<path d='M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}L{s:.1f} {t:.1f}Z' fill='{c}'/>"


def moves(path=(), end=None, num=True, bad=None, words=()):
    """The 6 by 4 grid of the exit slide, counter in column 3, row 2 (from 0). path = letters LRUD, numbered; end = where it stops (a yellow dot)."""
    c = 42; at = lambda x, y: (8 + x * c + c / 2, 8 + y * c + c / 2); x, y = 3, 2; s = "<path d='" + ''.join(f'M{8 + i * c} 8v{4 * c}' for i in range(7)) + ''.join(f'M8 {8 + i * c}h{6 * c}' for i in range(5)) + "' fill='none' stroke='#8A8178' stroke-width='2'/>"
    if end: a, b = at(*end); s += dot(a, b, 14, YEL)
    if bad: a, b = at(*bad); s += dot(a, b, 11, '#fff') + cross(a - 11, b - 11, 22, 22)
    s += dot(*at(x, y), 14); n = {}
    for k in path:
        dx, dy = dict(L=(-1, 0), R=(1, 0), U=(0, -1), D=(0, 1))[k]; a, b = at(x, y); x += dx; y += dy; u, v = at(x, y); n[k] = n.get(k, 0) + 1
        s += ln(a + dx * 6, b + dy * 6, u - dx * 12, v - dy * 12, RED, 4) + head(u - dx * 5, v - dy * 5, dict(L=270, R=90, U=0, D=180)[k])
        if num: s += tx((a + u) / 2 + (0 if dx else 15), (b + v) / 2 + (30 if dx else 9), n[k], 25)
    return SV(268, 184, s + ''.join(tx(*q) for q in words))


def arrows(*a, z=78):
    """Big arrows side by side: (degrees, word, color)."""
    s = ''; w = z + 26
    for i, (d, t, *c) in enumerate(a):
        x = 4 + i * w + w / 2; s += f"<g transform='translate({x:g} {z / 2 + 6:g}) rotate({d}) scale({z / 100:g})'><path d='M0 -48L30 -10H12V48H-12V-10H-30Z' fill='{(c or ['#E05A50'])[0]}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/></g>" + tx(x, z + 34, t, 20, INK)
    return SV(8 + len(a) * w, z + 44, s)


def turn(q, start=0, way=1, letters='', num=True):
    """A turn of q quarters from the top (start = 1: from the right). way = -1 counterclockwise. letters = 4 words round it."""
    c = 100; pt = lambda r, a: (c + r * math.sin(a * math.pi / 180), c - r * math.cos(a * math.pi / 180)); s = f"<circle cx='{c}' cy='{c}' r='74' fill='#fff' stroke='{INK}' stroke-width='3'/>"
    for i in range(q):
        a = (start + i * way) * 90; b = a + 90 * way; (x, y), (u, v) = pt(74, a), pt(74, b)
        s += f"<path d='M{c} {c}L{x:.1f} {y:.1f}A74 74 0 0 {1 if way > 0 else 0} {u:.1f} {v:.1f}Z' fill='{YEL if i % 2 else '#CBDDF2'}' stroke='{INK}' stroke-width='2.5'/>"
        if num and q > 1: m = pt(44, (a + b) / 2); s += tx(m[0], m[1] + 9, i + 1, 26)
    if q:   # the way it goes, just outside the circle
        a, b = start * 90 + 10 * way, (start + q * way) * 90 - 12 * way; (x, y), (u, v) = pt(86, a), pt(86, b); s += f"<path d='M{x:.1f} {y:.1f}A86 86 0 {1 if q > 2 else 0} {1 if way > 0 else 0} {u:.1f} {v:.1f}' fill='none' stroke='{RED}' stroke-width='4'/>"; h = pt(86, b + 6 * way); s += head(*h, b + 90 * way + 6 * way, r=15)
    e = (start + q * way) * 90; g = lambda r, a, w, col: ln(c, c, *pt(r, a), col, w)
    s += g(58, start * 90, 6, INK) + (g(56, e, 7, RED) + head(*pt(68, e), e, r=17) if q else head(*pt(68, start * 90), start * 90, INK, 17))
    return SV(200, 200, s)


def pairs(n, ring=True):
    s = ''; k = n // 2
    for i in range(k):
        x = 20 + i * 36
        if ring: s += f"<rect x='{x - 16}' y='6' width='32' height='72' rx='16' fill='#EAF1FB' stroke='{BLUE}' stroke-width='2.5'/>"
        s += ''.join(dot(x, y, 11, FILL) for y in (25, 59)) + (tx(x, 100, i + 1, 19) if ring else '')
    if n % 2: x = 24 + k * 36; s += dot(x, 25, 11, YEL) + (f"<circle cx='{x}' cy='25' r='17' fill='none' stroke='{RED}' stroke-width='3'/>" if ring else '')
    return SV(12 + (k + n % 2) * 36 + 8, 108 if ring else 84, s)


def dial(v, top, big, small, unit, marks=()):
    """A round scale: top = the whole way round, a number every big, a mark every small; marks = [(value, word)] written outside in blue."""
    c = 118; pt = lambda r, q: (c + r * math.sin(q / top * 2 * math.pi), c - r * math.cos(q / top * 2 * math.pi)); s = f"<circle cx='{c}' cy='{c}' r='92' fill='#fff' stroke='{INK}' stroke-width='4'/>"; m = ['', '']
    for i in range(round(top / small)):
        q = i * small; b = q % big == 0; (x, y), (u, w) = pt(90, q), pt(76 if b else 82, q); m[b] += f'M{x:.0f} {y:.0f}L{u:.0f} {w:.0f}'
    s += f"<path d='{m[0]}' stroke='{INK}' stroke-width='1.6'/><path d='{m[1]}' stroke='{INK}' stroke-width='3'/>"; x, y = pt(86, v); s += ln(c, c, x, y, RED, 5) + dot(c, c, 7, INK) + tx(c, c + 32, unit, 16, INK)
    for i in range(round(top / big)): x, y = pt(62, i * big); s += tx(x, y + 6, i * big, 17, INK).replace('<text ', "<text paint-order='stroke' stroke='#fff' stroke-width='5' ")
    for q, w in marks: x, y = pt(106, q); s += tx(x, y + 6, w, 17)
    return SV(236, 236, s)


def beaker(v, top, st, lab, unit, num=()):
    """A jug with a line every st and a number every lab. num = numbers in blue on the right, one for each line."""
    H = 168; y = lambda q: 190 - q / top * H; s = f"<rect x='60' y='{y(v):.1f}' width='110' height='{190 - y(v):.1f}' fill='#9CC7E8'/>" + f"<path d='M60 8V190H170V8' fill='none' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
    for i in range(round(top / st) + 1):
        q = i * st; s += ln(60, y(q), 90 if q % lab == 0 else 80, y(q), INK, 3) + (tx(38, y(q) + 6, q, 18, INK) if q % lab == 0 else '')
    s += ''.join(ln(60, y(q), 170, y(q), RED, 3, '6 5') + tx(180, y(q) + 7, w, 22).replace("'middle'", "'start'") for q, w in num) + tx(148, 184, unit, 16, INK); return SV(250 if num else 182, 200, s)


def shape_line(kind, *lines, bad=False, l=''):
    """The rectangle or the triangle of the exit slide, or a trapezoid ('trap') or a wide rectangle ('wide'), with dashed lines (0 to 100)."""
    P = dict(rect=[(22, 4), (78, 4), (78, 96), (22, 96)], tri=[(50, 4), (94, 96), (6, 96)], trap=[(26, 22), (74, 22), (98, 78), (2, 78)], wide=[(2, 24), (98, 24), (98, 76), (2, 76)])[kind]
    s = f"<path d='M{'L'.join(f'{12 + x * 1.3:g} {12 + y * 1.3:g}' for x, y in P)}Z' fill='{dict(rect='#CBDDF2', tri='#F7D2A0', trap='#CBE6C0', wide='#FFE79A')[kind]}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
    s += ''.join(ln(12 + a * 1.3, 12 + b * 1.3, 12 + u * 1.3, 12 + v * 1.3, RED if not bad else INK, 4, '8 7') for a, b, u, v in lines) + (cross(118, 4, 28, 28) if bad else '')
    return SV(180, 182, f"<g transform='translate(13 0)'>{s}</g>" + tx(90, 174, l, 20, INK)) if l else SV(154, 154, s)
MID = (50, -8, 50, 108)


def fold_house(right='', num=()):
    """The half house on the grid. right = 'ok' the mirror half, 'copy' the copied half with a cross, 'dots' only its corners; num = numbers in the squares: [(column, row, word)]."""
    c = 28; X = lambda x: 8 + x * c; Y = lambda y: 8 + (6 - y) * c; pg = lambda p, f, d='': f"<path d='M{'L'.join(f'{X(a)} {Y(b)}' for a, b in p)}Z' fill='{f}' fill-opacity='.8' stroke='{INK}' stroke-width='3.5' stroke-linejoin='round' {d}/>"
    s = "<path d='" + ''.join(f'M{X(i)} {Y(0)}V{Y(6)}M{X(0)} {Y(i)}H{X(6)}' for i in range(7)) + "' fill='none' stroke='#B9AF9F' stroke-width='1.4'/>" + pg([(1, 1), (3, 1), (3, 5), (1, 3)], '#CBDDF2')
    if right == 'ok': s += pg([(5, 1), (3, 1), (3, 5), (5, 3)], YEL)
    if right == 'copy': s += pg([(3, 1), (5, 1), (5, 5), (3, 3)], '#fff') + cross(X(3.6), Y(2.9), 24, 24)
    if right == 'dots': s += ''.join(dot(X(a), Y(b), 7, YEL) for a, b in [(5, 1), (5, 3)]) + ''.join(dot(X(a), Y(b), 7, FILL) for a, b in [(1, 1), (1, 3)])
    s += ln(X(3), Y(6) - 4, X(3), Y(0) + 4, RED, 4, '9 6') + ''.join(tx(X(a) + c / 2, Y(b) - 7, w, 20) for a, b, w in num)
    return SV(6 * c + 16, 6 * c + 16, s)


# ---------------------------------------------------------------- reteaches for more than one question
def jumps(k, n, **o): return NL(0, k * n, k, j=[(i * k, i * k + k, str(i + 1)) for i in range(n)], **o)
def rods(n, x=0): return B((0, n, 0), **({'x': {'t': x}} if x else {}))
def bars(n, each, top='?', c='b', on=None): return BM([(1, str(each), c if on is None or i < on else 'w') for i in range(n)], top=str(top))


# ================================================================ money
_n1 = 'Count 10 riyals, 1 riyal, 50 dh and 50 dh. How many riyals?'
D['g1-count-money-notes-and-coins-us-dollars-cents'] = [Q('10, 1, 1 riyals and 50, 25, 25 dh = QR 13', 'QR 13', [
    W('QR 15', 'Counted each coin as QR 1', 'Counted 12 riyals in notes. Then counted **each** coin as 1 riyal: 13, 14, 15.', '50, 25 and 25 dirhams make 1 riyal.', [
        S('Sort the money', MM((MO('10r', '1r', '1r'), 'riyals'), (MO('50d', '25d', '25d'), 'dirhams'), v=1), '“Notes are riyals. These coins are dirhams. Make 2 groups.”'),
        S('Add the coins', L(100, (0, 50, '50'), (50, 75, '25'), (75, 100, '25')), '“50, 75, **100**. 100 dirhams is 1 riyal.”'),
        S('Add the riyals', BM([(5, 'QR 12', 'g'), (2, 'QR 1', 'y')], top='QR 13'), '“12 riyals in notes and 1 riyal in coins. **QR 13**.”')], (_n1, 'QR 12', 'QR 13'), use=COINS),
    W('QR 12', 'Left out the coins', 'Counted only the notes: **10 + 1 + 1 = 12**. The coins are money too.', 'Count the coins. They make 1 more riyal.', [
        S('Count the notes', MO('10r', '1r', '1r'), '“10, 11, **12** riyals. Is this all the money?” (No)'),
        S('Count the coins', L(100, (0, 50, '50'), (50, 75, '25'), (75, 100, '25')), '“50, 75, **100** dirhams. That is 1 more riyal.”'),
        S('Put them together', BM([(5, 'QR 12', 'g'), (2, 'QR 1', 'y')], top='QR 13'), '“12 and 1 more is 13. **QR 13**.”')], (_n1, 'QR 12', 'QR 11'), use=COINS),
    W('QR 112', 'Read dirhams as riyals', 'Added all the numbers: 12 and 100 is **112**. But 100 is dirhams, not riyals.', '100 dirhams is only 1 riyal.', [
        S('Read the words', MM((MO('1r'), 'riyal'), (MO('50d'), 'dirhams')), '“This says **riyal**. This says **dirhams**. They are not the same.”'),
        S('Exchange the coins', MM((MO('50d', '25d', '25d'), '100 dirhams'), (MO('1r'), '= 1 riyal')), '“50 + 25 + 25 = 100. 100 dirhams is **1** riyal.”'),
        S('Add the riyals', MO('10r', '1r', '1r', '1r'), '“10, 11, 12, **13**. It is **QR 13**.”')], (_n1, 'QR 12', 'QR 111'), use=COINS)])]

_n2 = 'Count 10 riyals, 1 riyal, 50 dh, 10 dh and 1 dh. How much?'
_sort2 = MM((MO('5r', '1r', '1r'), 'riyals'), (MO('25d', '10d', '1d'), 'dirhams'), v=1)
D['g1-count-money-pounds-and-pence'] = [Q('5, 1, 1 riyals and 25, 10, 1 dh = QR 7 and 36 dh', 'QR 7 and 36 dh', [
    W('43', 'Added riyals and dirhams', 'Added everything as one number: **7 + 36 = 43**. Riyals and dirhams are not the same.', 'Count the riyals. Then count the dirhams.', [
        S('Sort the money', _sort2, '“Notes are riyals. These coins are dirhams. Make 2 groups.”'),
        S('Count each group', TB(['riyals', 'dirhams'], ['5 + 1 + 1', '25 + 10 + 1'], ['7', '36'], h=1, hi=[(2, None)]), '“Riyals: 5, 6, **7**. Dirhams: 25, 35, **36**.”'),
        S('Write 2 numbers', E('QR **7**', 'and **36** dh'), '“7 riyals **and** 36 dirhams. We do not add them.”')], (_n2, 'QR 11 and 61 dh', '72'), use=COINS),
    W('QR 3 and 3 dh', 'Counted the pieces', 'Counted 3 notes and 3 coins. It matters what each one is **worth**.', 'Read the number on each note and coin.', [
        S('Read each number', MO('5r', '1r', '1r', '25d', '10d', '1d'), '“This is 1 note, but it is **5** riyals. This coin is **25** dirhams.”'),
        S('Count the riyals', L(7, (0, 5, '5'), (5, 6, '1'), (6, 7, '1')), '“Start with the biggest. 5, 6, **7** riyals.”'),
        S('Count the dirhams', L(36, (0, 25, '25'), (25, 35, '10'), (35, 36, '1')), '“25, 35, **36** dirhams. It is **QR 7 and 36 dh**.”')], (_n2, 'QR 11 and 61 dh', 'QR 2 and 3 dh'), use=COINS),
    W('QR 8 and 35 dh', 'Read 1 dh as 1 riyal', 'Counted the 1 dirham coin as 1 riyal. So there is 1 riyal too many and 1 dirham is missing.', 'Read the word too: riyal or dirham.', [
        S('Look at the two 1s', MM((MO('1r'), '1 riyal'), (MO('1d'), '1 dirham')), '“Both say 1. One is a **riyal**. One is a **dirham**.”'),
        S('Put it in the right group', _sort2, '“1 dirham goes with the coins.”'),
        S('Count each group', TB(['riyals', 'dirhams'], ['5 + 1 + 1', '25 + 10 + 1'], ['7', '36'], h=1, hi=[(2, None)]), '“5, 6, **7** and 25, 35, **36**. **QR 7 and 36 dh**.”')], (_n2, 'QR 11 and 61 dh', 'QR 12 and 60 dh'), use=COINS)])]

D['g1-count-money-pounds-notes-and-coins-us-dollars-cents'] = [Q('10 + 10 + 5 + 5 + 1 = 31 riyals', 'QR 31', [
    W('QR 5', 'Counted the notes', 'Counted how many notes: **5**. Each note is worth the number on it.', 'Read the number on each note.', [
        S('Look at 1 note', MM((MO('10r'), '1 note'), (MO(*['1r'] * 10), '10 riyals')), '“1 note. But it is worth **10** riyals.”'),
        S('Put the biggest first', MO('10r', '10r', '5r', '5r', '1r'), '“Read each number: 10, 10, 5, 5, 1.”'),
        S('Count on', L(31, (0, 10, '10'), (10, 20, '10'), (20, 25, '5'), (25, 30, '5'), (30, 31, '1')), '“10, 20, 25, 30, **31**. It is **QR 31**.”')], ('Count notes of 10, 10, 5 and 1 riyals. How much?', 'QR 26', 'QR 4'), use=COINS),
    W('QR 26', 'Missed one note', 'Left out one 5-riyal note. The notes are mixed, so it is easy to miss one.', 'Put the notes in a line. Touch each one.', [
        S('Put them in order', MO('10r', '10r', '5r', '5r', '1r'), '“Biggest first. Same notes together. How many notes? 5.”'),
        S('Touch and count', TB(['10', '10', '5', '5', '1'], ['10', '20', '25', '30', '31'], z=22, hi=[(1, None)]), '“Touch each note: 10, 20, 25, 30, 31.”'),
        S('Check the total', L(31, (0, 20, '20'), (20, 30, '10'), (30, 31, '1')), '“Two 10s is 20. Two 5s is 10. And 1. **QR 31**.”')], ('Count notes of 10, 5, 5 and 1 riyals. How much?', 'QR 21', 'QR 16'), use=COINS),
    W('QR 35', 'Kept counting in 5s', 'Counted 10, 20, 25, 30, **35**. The last note is 1 riyal, not 5.', 'Look at the note before you count on.', [
        S('Count the 10s and 5s', MO('10r', '10r', '5r', '5r'), '“10, 20, 25, **30**. Now stop.”'),
        S('Look at the last note', MM((MO('5r'), '+ 5'), (MO('1r'), '+ 1')), '“Is it a 5 or a 1?” (1) “Then I add only **1**.”'),
        S('Count on 1', L(31, (20, 25, '5'), (25, 30, '5'), (30, 31, '1')), '“30 and 1 more is 31. **QR 31**.”')], ('Count notes of 10, 5 and 1 riyals. How much?', 'QR 16', 'QR 20'), use=COINS)])]

_n3 = 'You have QR 1. You spend 70 dh. How much change?'
D['g1-find-change-us-dollars-cents'] = [Q('100 dh − 80 dh = 20 dh', '20 dh', [
    W('80 dh', 'Wrote the price', 'Wrote what Tariq **spends**. Change is the money he gets back.', 'Change is what is left.', [
        S('Show QR 1', rods(10), '“1 riyal is 100 dirhams. That is ten 10s.”'),
        S('Pay 80 dh', MO(*['10d'] * 10, x=8), '“8 coins go to the shop. That is 80 dirhams.”'),
        S('Count what is left', BM([(80, '80 dh', 'n'), (20, '20', 'y')], top='100 dh'), '“10, 20. The change is **20 dh**.”')], (_n3, '30 dh', '70 dh'), use=COINS),
    W('180 dh', 'Added', 'Added: **100 + 80 = 180**. He spends money, so he has less than QR 1 now.', 'Spend means take away.', [
        S('Circle the sign', E('100 ((−)) 80'), '“He **spends** 80. Does he have more or less?” (less)'),
        S('Take away 8 tens', rods(10, 8), '“100 is 10 tens. Take away 8 tens.”'),
        S('Count what is left', MO('10d', '10d'), '“2 tens are left. The change is **20 dh**.”')], (_n3, '30 dh', '170 dh'), use=BLOCKS),
    W('30 dh', 'Counted the 80', 'Counted on in 10s but counted 80 too: 80, 90, 100 is **3** numbers. There are only 2 jumps.', 'Count the jumps, not the numbers.', [
        S('Start at 80', NL(0, 100, 10, m=[(80, '80', 'r')]), '“He spent 80. I count up from 80 to 100.”'),
        S('Count the jumps', L(100, (80, 90, '+ 10'), (90, 100, '+ 10')), '“80 to 90 is 1 jump. 90 to 100 is 1 jump. **2** jumps.”'),
        S('Check', BM([(80, '80 dh', 'n'), (20, '20', 'y')], top='100 dh'), '“80 and 20 make 100. The change is **20 dh**.”')], (_n3, '30 dh', '40 dh'), use=COINS)])]

_n4 = 'You have 37 dh. How much more makes QR 1?'
D['g1-make-a-pound'] = [Q('10 coins of 10 dh make QR 1', '10', [
    W('100', 'Counted dirhams, not coins', 'Wrote how many **dirhams** are in 1 riyal. The question asks how many **coins**.', 'Count in 10s to 100. Then count the coins.', [
        S('Say what QR 1 is', MM((MO('1r'), 'QR 1'), (BM([(1, '10', 'b')] * 5, [(1, '10', 'b')] * 5), ' '), v=1), '“1 riyal is 100 dirhams. That is the money, not the coins.”'),
        S('Count in 10s', MO(*['10d'] * 10), '“10, 20, 30 ... 100. Touch each coin.”'),
        S('Count the coins', OB((10, 'c', 'y'), num=1, per=5), '“1, 2, 3 ... 10. We need **10** coins.”')], ('How many 50 dh coins make QR 1?', '2', '100'), use=COINS)], short='How many coins?'),
    Q('58 dh + 42 dh = 100 dh', '42 dh', [
    W('52 dh', 'Counted 1 ten too many', 'Added 2 to get to 60. Then counted 60 as the first ten: 60, 70, 80, 90, 100. That is **5** tens, not 4.', 'From 60 to 100 is 4 jumps of 10.', [
        S('Go to the next ten', L(60, (58, 60, '+ 2')), '“58 and **2** more is 60.”'),
        S('Jump in 10s to 100', NL(60, 100, 10, j=[(60 + 10 * i, 70 + 10 * i, str(i + 1)) for i in range(4)]), '“Start **on** 60. 70, 80, 90, 100. That is **4** jumps.”'),
        S('Add the jumps', L(100, (58, 60, '+ 2'), (60, 100, '+ 40')), '“2 and 40 is 42. He needs **42 dh** more.”')], (_n4, '63 dh', '73 dh'), use='a number line'),
    W('40 dh', 'Forgot the first jump', 'Jumped from 60 to 100, that is **40**. But the money starts at 58. The jump from 58 to 60 is missing.', 'Start at 58, not at 60.', [
        S('Show 58', B(58), '“58 is 5 tens and 8 ones. It is not 60 yet.”'),
        S('Do the first jump', L(60, (58, 60, '+ 2')), '“58, 59, 60. I need **2** first.”'),
        S('Add both jumps', L(100, (58, 60, '+ 2'), (60, 100, '+ 40')), '“2 and 40 is 42. He needs **42 dh** more.”')], (_n4, '63 dh', '60 dh'), use='a number line')], short='58 dh + ? = 100 dh')]

_n5 = '50 dh and 10 dh make 60 dh. Show 60 dh a different way.'
_way = MO('25d', '25d', '10d', '10d')
D['g1-make-the-same-amount-us-dollars-cents'] = [Q('25 + 25 + 10 + 10 = 70 dh', '25, 25, 10 and 10 dh', [
    W('50, 10, 10', 'Wrote the same coins', 'Copied the coins in the question. The amount is right, but we need **different** coins.', 'Exchange the 50 for 2 coins of 25.', [
        S('Show the first way', MO('50d', '10d', '10d'), '“This is 70 dirhams. Now we make 70 with **other** coins.”'),
        S('Exchange 1 coin', MM((MO('50d'), '50 dh'), (MO('25d', '25d'), '= 25 and 25')), '“Give away the 50. Take **25 and 25**. It is the same money.”'),
        S('Show the new way', _way, '“25, 50, 60, 70. **25, 25, 10 and 10 dh** make 70 dh.”')], (_n5, '25, 25 and 10 dh', '50 and 10 dh'), use=COINS),
    W('10, 50, 10', 'Changed only the order', 'Moved the coins. They are still one 50 and two 10s, so it is the **same** way.', 'Change the coins, not the order.', [
        S('Compare the 2 lines', MM((MO('50d', '10d', '10d'), ' '), (MO('10d', '50d', '10d'), ' '), v=1), '“Are the coins different?” (No, only the order)'),
        S('Exchange the 50', MM((MO('50d'), '50 dh'), (MO(*['10d'] * 5), '= five 10s'), v=1), '“50 is also five 10s. Now the coins are **different**.”'),
        S('Pick a new way', MM((MO('25d', '25d', '10d', '10d'), ' '), (MO(*['10d'] * 7), ' '), v=1), '“**25, 25, 10 and 10 dh**. Or 7 coins of 10. Both make 70 dh.”')], (_n5, '25, 25 and 10 dh', '10 and 50 dh'), use=COINS),
    W('50 and 25', 'Did not count the total', 'Used different coins, but **50 + 25 = 75**. That is 5 too many.', 'Count the coins to check: 70?', [
        S('Count the coins', L(75, (0, 50, '50'), (50, 75, '25')), '“50, 75. Is it 70?” (No. It is **more** than 70)'),
        S('Use two 25s', MO('25d', '25d'), '“25 and 25 is 50. I need **20** more.”'),
        S('Add two 10s', L(70, (0, 25, '25'), (25, 50, '25'), (50, 60, '10'), (60, 70, '10')), '“50, 60, 70. **25, 25, 10 and 10 dh** make 70 dh.”')], (_n5, '25, 25 and 10 dh', '50 and 25 dh'), use=COINS)])]

_n6 = 'You have QR 20. You get QR 15. You spend QR 10. How much now?'
_st1, _st2 = BM([(30, '30', 'b'), (15, '15', 'y')], top='45'), BM([(20, '20', 'n'), (25, '25', 'g')], top='45')
D['g1-two-step-problems-us-dollars-cents'] = [Q('30 + 15 = 45, then 45 − 20 = 25 riyals', 'QR 25', [
    W('QR 45', 'Stopped after step 1', 'Did step 1: **30 + 15 = 45**. Then forgot that Lina spends QR 20.', 'Read to the end. Do step 2.', [
        S('Do step 1', _st1, '“Dad gives 15. **30 + 15 = 45**. Is the story finished?” (No)'),
        S('Read the next part', E('Lina **spends**', 'QR 20'), '“Spends: the money goes away. We need step 2.”'),
        S('Do step 2', B(45, x={'t': 2}), '“Take away 2 tens. **45 − 20 = 25**. She has **QR 25**.”')], (_n6, 'QR 25', 'QR 35'), show=2, use='play money or base-ten blocks'),
    W('QR 65', 'Added 2 times', 'Added all the numbers: **45 + 20 = 65**. But Lina **spends** QR 20.', 'Gives: add. Spends: take away.', [
        S('Match word and sign', TB(['gives', '+'], ['spends', '−'], z=30), '“Dad **gives**: more money. Lina **spends**: less money.”'),
        S('Do step 1', _st1, '“**30 + 15 = 45**. Lina has 45 riyals.”'),
        S('Take away 20', _st2, '“20 goes to the shop. **45 − 20 = 25**. She has **QR 25**.”')], (_n6, 'QR 25', 'QR 45'), show=2, use='play money'),
    W('QR 10', 'Left out Dad', 'Took 20 from 30: **30 − 20 = 10**. But Dad gives Lina 15 riyals first.', 'Tell the story in order: 30, + 15, − 20.', [
        S('Tell the story in order', TB(['has', '30'], ['gets', '+ 15'], ['spends', '− 20'], hi=[(1, None)]), '“First she has 30. **Then Dad gives 15.** Then she spends 20.”'),
        S('Do step 1', _st1, '“Put Dad\'s money in. **30 + 15 = 45**.”'),
        S('Do step 2', _st2, '“Now take away 20. **45 − 20 = 25**. She has **QR 25**.”')], (_n6, 'QR 25', 'QR 10'), use='play money')])]


# ================================================================ moving and turning
_m = 'Put a counter on squared paper. Move it 3 left and 1 up. Where is it?'
D['g1-describe-movement'] = [Q('2 squares left and 1 square up', '2 left and 1 up', [
    W('Moved 2 right', 'Mixed up left and right', 'Moved the counter 2 squares to the **right**, then 1 up. Left is the other way.', 'Show left with your left hand. Then move.', [
        S('Find left', moves('L', num=False, words=[(54, 170, 'left'), (222, 170, 'right', 20, INK)]), '“Hold up your **left** hand. Point left. Now point on the grid.”'),
        S('Move 2 left', moves('LL'), '“1, **2** squares to the left.”'),
        S('Move 1 up', moves('LLU', end=(1, 1)), '“Now 1 up. It stops **2 left and 1 up**. Draw the dot here.”')], (_m, '3 left, 1 up', '3 right, 1 up'), use='a grid and a counter'),
    W('Moved 1 left, 2 up', 'Swapped the numbers', 'Used the 1 for left and the 2 for up. The number comes **before** its word.', '2 goes with left. 1 goes with up.', [
        S('Match number and word', TB(['left', '2'], ['up', '1'], z=32), '“2 squares to the **left**. 1 square **up**.”'),
        S('Do the first move', moves('LL'), '“Left first: 1, **2**.”'),
        S('Do the second move', moves('LLU', end=(1, 1)), '“Then up: **1**. It stops **2 left and 1 up**.”')], (_m, '3 left, 1 up', '1 left, 3 up'), use='a grid and a counter'),
    W('Moved 1 left, 1 up', 'Counted the start square', 'Said 1 on the square where the counter **starts**, so it moved only 1 square left.', 'The first jump is 1. The start is not 1.', [
        S('Point to the start', moves(words=[(155, 162, 'start')]), '“The counter is here. I did not move yet. This is **not** 1.”'),
        S('Count the jumps', moves('LL'), '“Jump: 1. Jump: **2**. I say the number when I land.”'),
        S('Move 1 up', moves('LLU', end=(1, 1)), '“1 jump up. It stops **2 left and 1 up**.”')], (_m, '3 left, 1 up', '2 left, 1 up'), use='a grid and a counter')])]

D['g1-describe-movement-and-turns'] = [Q('A left turn is a quarter turn counterclockwise', 'counter\u00adclockwise', [
    W('clockwise', 'Mixed up the 2 ways', 'Thinks a left turn goes the way the clock hands go. A left turn goes the **other** way.', 'Clock hands go to the right. Left is the other way.', [
        S('Watch the clock', CK((None, 0, 'start'), (None, 15, 'clockwise')), '“The hand goes from 12 to 3. That is a turn to the **right**: clockwise.”'),
        S('Turn left', turn(1, way=-1), '“Stand up. Turn **left**. Did we go like the clock?” (No)'),
        S('Look at both ways', MM((turn(1), 'clockwise'), (turn(1, way=-1), 'counterclockwise')), '“Left is the other way. The word is **counterclockwise**.”')], ('Stand up. Make a right turn. Clockwise or counterclockwise?', 'clockwise', 'counterclockwise'), use='a clock and your body'),
    W('Circled both words', 'Thinks the words mean the same', 'Thinks both words mean a turn. They do, but each one goes a **different** way.', '2 words, 2 ways to turn.', [
        S('See the 2 ways', MM((turn(1), 'clockwise'), (turn(1, way=-1), 'counterclockwise')), '“Both start at the top. Do they end in the same place?” (No)'),
        S('Look at the arrows', arrows((0, 'Before'), (270, 'After')), '“The arrow points up. After the turn it points **left**.”'),
        S('Find the way it went', turn(1, way=-1), '“Up to left is not like the clock. It is **counterclockwise**.”')], ('Turn the same way as the clock hands. What is the word?', 'clockwise', 'both words'), show=0, use='a clock and your body')])]

D['g1-describe-turns'] = [Q('Up, then a half turn: the arrow points down', 'C', [
    W('B', 'Made a quarter turn', 'Turned the arrow only a **quarter**, so it points right. A half turn is 2 quarters.', 'A half turn is 2 quarter turns.', [
        S('Make 1 quarter turn', turn(1), '“Up to right. This is only a **quarter** turn.”'),
        S('Make 1 more', turn(2), '“1 quarter, 2 quarters. That is a **half** turn.”'),
        S('Look at the arrow', arrows((0, 'Before'), (180, 'After')), '“It points **down**, the opposite way. The answer is **C**.”')], ('An arrow points right. It makes a half turn. Where now?', 'left', 'down'), use='a paper arrow'),
    W('A', 'Made no turn or a full turn', 'The arrow still points up. That is how it **starts**, or how it ends after a **full** turn.', 'After a half turn it points the opposite way.', [
        S('See the start', turn(0), '“The arrow points up. Now it must turn.”'),
        S('Turn half of the way', turn(2), '“All the way round is a full turn. **Half** of the way stops here.”'),
        S('Do it with your body', arrows((0, 'Before'), (180, 'After')), '“Face the door. Half turn. Your back is to it. **Down** is **C**.”')], ('An arrow points right. It makes a half turn. Where now?', 'left', 'right'), use='a paper arrow')], short='A half turn'),
    Q('A full turn ends where it started', 'True', [
    W('False', 'Thinks a turn ends in a new place', 'Thinks that after a turn we always face a new way. After a **full** turn we are back.', 'Go all the way round: back to the start.', [
        S('Turn 3 quarters', turn(3), '“1, 2, 3 quarters. Is it a full turn?” (No, not yet)'),
        S('Turn the last quarter', turn(4), '“1, 2, 3, **4** quarters. Now it is a **full** turn.”'),
        S('Look at the arrow', arrows((0, 'Before'), (0, 'After')), '“It points up again. It ends where it started. **True**.”')], ('Face the door. Make a full turn. What do you face?', 'the door', 'the back wall'), use='a paper arrow and your body')], short='A full turn')]

def side(*it, hands=False):
    """The apple and the banana, left and right. it = words under them (red = look here)."""
    ap = f"<path d='M62 52C28 22 4 92 62 122C120 92 96 22 62 52' fill='#E05A50' stroke='{INK}' stroke-width='3'/><path d='M62 52q0 -16 10 -24' fill='none' stroke='#5a3417' stroke-width='4'/>"
    ba = f"<path d='M192 34C188 88 214 114 262 108C266 104 264 98 258 96C226 92 208 72 206 34Z' fill='{YEL}' stroke='{INK}' stroke-width='3' stroke-linejoin='round'/>"
    s = ap + ba + tx(62, 150, 'apple', 21, INK) + tx(226, 150, 'banana', 21, INK)
    if hands: s += tx(62, 20, 'LEFT', 20) + tx(226, 20, 'RIGHT', 20) + ln(143, 6, 143, 156, '#8A8178', 2.5, '6 6')
    if it: a, b, w = it; d = 1 if b > a else -1; s += ln(a, 172, b - 8 * d, 172, RED, 4) + head(b, 172, 90 * d) + tx(143, 196, w, 20, RED)
    return SV(286, 202 if it else 160, s)
D['g1-language-of-position'] = [Q('“The apple is to the right of the banana.” False', 'False', [
    W('True', 'Mixed up left and right', 'Thinks the apple is on the right side. The apple is on the **left** side.', 'Hold up your left hand. The apple is on that side.', [
        S('Find left and right', side(hands=True), '“Left hand up. Right hand up. Point to each side of the board.”'),
        S('Go from banana to apple', side(210, 78, 'left'), '“Start at the banana. Which way do I go to the apple?” (**left**)'),
        S('Say it again', E('The apple is to', 'the **left** of', 'the banana.'), '“Maha said **right**. That is not true. **False**.”')], ('Draw a star. Draw a circle to its right. Is the star left or right?', 'left', 'right'), use='2 things from the classroom'),
    W('Switched the 2 fruits', 'Looked at the banana', 'Looked for the **banana**. The banana is on the right, so the student circled True. The sentence is about the apple.', 'Point to the first word: the apple.', [
        S('Find who it is about', E('((The apple)) is to', 'the right of the', 'banana.'), '“Who is this sentence about? The **apple**. Put a finger on it.”'),
        S('Look at the apple', side(210, 78, 'left'), '“Start at the banana. Go to the **apple**. I go left.”'),
        S('Compare 2 sentences', TB(['banana: right', 'True'], ['apple: right', 'False'], z=22, hi=[(1, None)]), '“The banana is on the right. The apple is not. **False**.”')], ('Put a pen left of a cup. True or false: the pen is right of the cup.', 'False', 'True'), use='2 things from the classroom')])]


# ================================================================ sharing, times and picture graphs
_d = '12 ÷ 2 ='
D['g1-divide-by-2'] = [Q('16 ÷ 2 = 8', '8', [
    W('14', 'Took away 2', 'Took away 2: **16 − 2 = 14**. The sign is ÷, not −.', '÷ 2 means: make 2s. How many 2s?', [
        S('Circle the sign', E('16 ((÷)) 2'), '“This says **divide by 2**. How many 2s are in 16?”'),
        S('Put 16 in 2s', pairs(16), '“Take 2, take 2, take 2 ... until all are gone.”'),
        S('Count the 2s', jumps(2, 8), '“1, 2, 3 ... **8** jumps of 2. 16 ÷ 2 = **8**.”')], (_d, '6', '10'), use='16 counters'),
    W('32', 'Doubled', 'Did times 2: **16 × 2 = 32**. We start with 16 and share it, so the answer is less than 16.', 'Share 16 in 2 equal groups.', [
        S('Show 16', OB((16, 'c', 'b'), per=8), '“I have 16. I **share** it by 2. Will each part be more or less?” (less)'),
        S('Share by 2', G(8, 8, w='8'), '“1 here, 1 there ... until all are gone.”'),
        S('Check with a times fact', E('**8** × 2 = 16', '16 ÷ 2 = **8**'), '“8 and 8 make 16. So 16 ÷ 2 = **8**.”')], (_d, '6', '24'), use='16 counters'),
    W('9', 'Counted the 0', 'Counted the numbers 0, 2, 4 ... 16. That is **9** numbers, but only 8 jumps.', 'Count the jumps, not the numbers.', [
        S('Start at 0', NL(0, 16, 2, m=[(0, 'start', 'r')]), '“0 is the start. I did not jump yet.”'),
        S('Count the jumps', jumps(2, 8), '“Jump: 1. Jump: 2 ... stop at 16. **8** jumps.”'),
        S('Check with counters', pairs(16), '“Count the 2s: 1, 2, 3 ... 8. 16 ÷ 2 = **8**.”')], (_d, '6', '7'), use='a number line, 16 counters')])]

PIC = lambda *r, key=5, t='c', **o: BG(*r, g='pic', key=key, t=t, **o)
D['g1-draw-pictograms-2-5-and-10'] = [Q('1 circle = 5 votes: tennis 2, football 5', 'tennis 2, football 5', [
    W('Drew 10 and 25', 'Drew 1 circle for each vote', 'Drew **10** circles for tennis and **25** for football. The key says 1 circle is 5 votes.', 'Read the key. Count in 5s.', [
        S('Read the key', TB(['1 circle', '5 votes'], ['2 circles', '10 votes'], z=24, hi=[(0, None)]), '“1 circle is **5** votes, not 1.”'),
        S('Draw tennis: 10 votes', G(5, 5, w=['5', '10']), '“5 votes, 1 circle. 10 votes, **2** circles. Stop.”'),
        S('Draw football: 25 votes', PIC(('tennis', 10), ('football', 25)), '“5, 10, 15, 20, 25. Tennis **2** circles, football **5** circles.”')], ('1 circle = 5 votes. How many circles for 15 votes?', '3', '15'), use=CT)], short='1 circle = 5'),
    Q('1 circle = 2, so 6 circles show 12', '6', [
    W('12', 'Drew 1 circle for each', 'Used 1 circle for each one: **12** circles. But 1 circle is **2**, so 12 circles is 24.', '1 circle is 2. Put the 12 in 2s.', [
        S('Read the key', TB(['1 circle', '2'], ['2 circles', '4'], ['3 circles', '6'], z=24, hi=[(0, None)]), '“1 circle is **2**, not 1.”'),
        S('Put 12 in 2s', pairs(12), '“2 things, 1 circle. How many 2s? 1, 2, 3, 4, 5, **6**.”'),
        S('Draw the circles', PIC(('12', 12), key=2), '“2, 4, 6, 8, 10, 12. **6** circles.”')], ('1 circle = 2. How many circles show 8?', '4', '8'), use=CT),
    W('10', 'Took away 2', 'Took away: **12 − 2 = 10**. We need to know how many **2s** are in 12.', 'Count in 2s to 12.', [
        S('Draw 1 circle at a time', PIC(('1 circle', 2), ('2 circles', 4), ('3 circles', 6), key=2), '“1 circle is 2. 2 circles is 4. 3 circles is 6.”'),
        S('Count in 2s to 12', jumps(2, 6), '“2, 4, 6, 8, 10, 12. How many jumps? **6**.”'),
        S('Count the circles', OB((6, 'c', 'y'), num=1), '“6 circles, and each one is 2. **6** circles show 12.”')], ('1 circle = 2. How many circles show 8?', '4', '6'), use=CT)], short='1 circle = 2')]

CHEESE = [('tuna', 25), ('cheese', 20), ('egg', 10)]
D['g1-interpret-pictograms-2-5-and-10'] = [Q('Cheese: 4 triangles of 5 is 20 children', '20', [
    W('4', 'Counted the triangles', 'Counted **4** triangles and did not use the key. Each triangle is 5 children.', 'Read the key. Say 5 for each triangle.', [
        S('Read the key', PIC(('1 triangle', 5), t='tri'), '“Is 1 triangle 1 child?” (No) “It is **5** children.”'),
        S('Count in 5s', G(5, 5, 5, 5, w=['5', '10', '15', '20']), '“5, 10, 15, **20**. 5 for each triangle.”'),
        S('Look at the graph', PIC(*CHEESE, t='tri', hi=1), '“4 triangles: 5, 10, 15, 20. **20** children.”')], ('1 triangle = 5 children. How many is 3 triangles?', '15', '3'), use='paper triangles'),
    W('9', 'Added the 4 and the 5', 'Added: **4 + 5 = 9**. But there are 5 children for **each** triangle.', '4 triangles: 5 + 5 + 5 + 5.', [
        S('Look at 1 triangle', PIC(('1 triangle', 5), t='tri'), '“1 triangle is 5 children.”'),
        S('Do all 4', G(5, 5, 5, 5, w='5'), '“4 triangles. I add 5 **four times**.”'),
        S('Jump in 5s', jumps(5, 4), '“5, 10, 15, 20. **20** children chose cheese.”')], ('1 triangle = 5 children. How many is 3 triangles?', '15', '8'), use='paper triangles'),
    W('25', 'Read the wrong row', 'Read the first row, tuna: 5 triangles is **25**. The question asks for cheese.', 'Find the word cheese first.', [
        S('Circle the word', E('How many chose', '((cheese))?'), '“What are we looking for? **Cheese**.”'),
        S('Find the row', PIC(*CHEESE, t='tri', hi=1), '“Put your finger on **cheese**. Go across.”'),
        S('Count in 5s', TB(['1', '2', '3', '4'], ['5', '10', '15', '20'], z=26, hi=[(1, None)]), '“4 triangles: 5, 10, 15, 20. **20** children.”')], ('1 dot = 5. Draw blue: 3 dots. Red: 2 dots. How many for red?', '10', '15'), use='a ruler under the row')])]

_t = 'Find a third of 18.'
G3 = G(8, 8, 8, w='8')
D['g1-find-a-third'] = [Q('1/3 of 24 = 8', '8', [
    W('12', 'Found half', 'Shared 24 into **2** groups: 12 and 12. That is half. A third needs 3 groups.', 'A third: 3 equal groups.', [
        S('Read the 3', FC((1, 2, 'half'), (1, 3, 'third')), '“Half: 2 equal parts. Third: **3** equal parts.”'),
        S('Share into 3 groups', G3, '“1 here, 1 here, 1 here ... until all 24 are gone.”'),
        S('Look at 1 group', bars(3, 8, '24', on=1), '“1 of the 3 groups is a third. 1/3 of 24 is **8**.”')], (_t, '6', '9'), use='24 counters, 3 hoops'),
    W('21', 'Took away 3', 'Took away 3: **24 − 3 = 21**. The 3 tells how many equal **groups** to make.', 'Do not take 3 away. Make 3 groups.', [
        S('Show all 24', bars(3, '?', '24'), '“This is all 24. I cut it into **3 equal parts**.”'),
        S('Share into 3 groups', G3, '“Share 24. How many in each group? **8**.”'),
        S('Check', E('8 + 8 + 8 = 24'), '“3 groups of 8 is 24. So 1/3 of 24 is **8**.”')], (_t, '6', '15'), use='24 counters, 3 hoops'),
    W('3', 'Counted the groups', 'Counted the **3** circles, not the counters in 1 circle.', 'A third is what is in 1 group.', [
        S('Count the groups', G3, '“How many groups? 3. That is not the answer yet.”'),
        S('Look inside 1 group', G(8, w='1 group'), '“How many in **1** group? Count them: 1, 2, 3 ... **8**.”'),
        S('Color 1 part', bars(3, 8, '24', on=1), '“1 part of 3 is a third. 1/3 of 24 is **8**.”')], (_t, '6', '3'), use='24 counters, 3 hoops')])]

_q = 'Find 3/4 of 16.'
D['g1-find-three-quarters'] = [Q('3/4 of 8 = 6', '6', [
    W('2', 'Found only 1 fourth', 'Found 1 group: **8 ÷ 4 = 2**, and stopped. That is 1 fourth. We need 3 fourths.', '1 fourth is 2. Take 3 of them.', [
        S('Find 1 fourth', bars(4, 2, '8', on=1), '“4 equal groups. 1 group is 1 fourth. It has 2.”'),
        S('Take 3 groups', bars(4, 2, '8', on=3), '“**3** fourths is 3 groups. Color 3.”'),
        S('Count them', OB((2, 'c', 'r'), (2, 'c', 'r'), (2, 'c', 'r')), '“2, 4, 6. 3/4 of 8 is **6**.”')], (_q, '12', '4'), use='8 counters, 4 plates'),
    W('5', 'Took away 3', 'Took away 3 counters: **8 − 3 = 5**. The 3 means 3 **groups**, not 3 counters.', 'Make 4 groups. Then take 3 groups.', [
        S('Read the 2 numbers', E('**3** groups', 'of the **4**'), '“The bottom 4: make 4 groups. The top 3: take 3 groups.”'),
        S('Make 4 equal groups', G(2, 2, 2, 2, c='r', w='2'), '“8 in 4 groups is **2** in each.”'),
        S('Take 3 groups', bars(4, 2, '8', on=3), '“3 groups of 2: 2, 4, 6. 3/4 of 8 is **6**.”')], (_q, '12', '13'), use='8 counters, 4 plates'),
    W('3', 'Counted groups, not counters', 'Took 3 groups. Then wrote how many **groups**, not how many counters are in them.', 'Count the counters in the 3 groups.', [
        S('Take 3 groups', bars(4, 2, '8', on=3), '“I color 3 groups. Good. What is in them?”'),
        S('Look inside', G(2, 2, 2, c='r', w=['2', '4', '6']), '“2 in each group. Count the **counters**: 2, 4, 6.”'),
        S('Count to check', OB((6, 'c', 'r'), num=1), '“1, 2, 3, 4, 5, 6. 3/4 of 8 is **6**.”')], (_q, '12', '3'), use='8 counters, 4 plates')])]


# ================================================================ lengths and mass
_r = 'A ribbon is 34 cm. Another is 20 cm. Length altogether?'
LONG = BM([(45, '45 cm', 'b'), (30, '30 cm', 'y')], top='?')
D['g1-four-operations-with-lengths-and-heights'] = [Q('45 cm + 30 cm = 75 cm', '75 cm', [
    W('15 cm', 'Subtracted', 'Took away: **45 − 30 = 15**. Altogether means put the 2 ribbons together.', 'Altogether means add.', [
        S('Put the ribbons end to end', LONG, '“How long is all of it? More than 45 or less?” (more)'),
        S('Circle the sign', E('45 ((+)) 30'), '“**Altogether** tells me to add.”'),
        S('Add the tens', B(75, n={'t': 3}), '“4 tens and 3 tens is 7 tens. And 5 ones. **75 cm**.”')], (_r, '54 cm', '14 cm'), show=0, use='2 paper strips'),
    W('48 cm', 'Added 3 ones', 'Added 3, not 30: **45 + 3 = 48**. 30 is 3 **tens**.', '30 is 3 tens. Add to the tens.', [
        S('Make both numbers', {'k': 'b2', 'a': B(45), 'b': B(30)}, '“30 is **3 tens**. It has no ones.”'),
        S('Count on in tens', L(75, (45, 55, '+ 10'), (55, 65, '+ 10'), (65, 75, '+ 10')), '“45 ... 55, 65, **75**.”'),
        S('Look at the tens', V(['4', '5'], ['+ 3', '0'], ['7', '5'], hi=0), '“4 + 3 = 7 tens. The ones stay 5. **75 cm**.”')], (_r, '54 cm', '36 cm'), use=BLOCKS),
    W('65 cm', 'Counted 45 as the first ten', 'Counted 3 numbers and said 45 first: 45, 55, 65. That is only **2** jumps.', 'The first jump lands on 55.', [
        S('Start at 45', B(45), '“I have 45. I add 3 more tens.”'),
        S('Make 3 jumps', L(75, (45, 55, '1'), (55, 65, '2'), (65, 75, '3')), '“Jump 1: **55**. Jump 2: 65. Jump 3: 75.”'),
        S('Check with blocks', B(75, n={'t': 3}), '“3 new tens. 7 tens and 5 ones. **75 cm**.”')], (_r, '54 cm', '44 cm'), use=BLOCKS)])]

_k1, _k2 = 'A cup is 30 g. A spoon is 20 g. Find the total mass.', '4 bags of rice. Each bag is 2 kg. Find the total mass.'
BAGS = G(2, 2, 2, 2, 2, 2, t='sq', w='2 kg')
D['g1-four-operations-with-mass'] = [Q('40 g + 50 g = 90 g', '90 g', [
    W('10 g', 'Subtracted', 'Took away: **50 − 40 = 10**. That is how much more the bus is, not the total.', 'Total means put both together.', [
        S('Put both on the scale', BS('car + bus', '?'), '“The car **and** the bus. Is the total more than 50?” (yes)'),
        S('Join the 2 parts', BM([(4, '40 g', 'b'), (5, '50 g', 'y')], top='?'), '“Total means add. 40 **+** 50.”'),
        S('Add the tens', B(90, n={'t': 5}), '“4 tens and 5 tens is 9 tens. The total is **90 g**.”')], (_k1, '50 g', '10 g'), use='a scale, 2 toys'),
    W('9 g', 'Forgot the tens', 'Added **4 + 5 = 9** and wrote 9. But it is 9 **tens**.', '4 tens and 5 tens is 9 tens.', [
        S('Make both numbers', {'k': 'b2', 'a': B(40), 'b': B(50)}, '“40 is 4 **tens**. 50 is 5 **tens**.”'),
        S('Put them together', B(90, n={'t': 5}), '“How many tens? 9 tens. Count: 10, 20, 30 ... 90.”'),
        S('Write tens and ones', V(['9', '0'], hi=0), '“9 tens and 0 ones is 90. The total is **90 g**.”')], (_k1, '50 g', '5 g'), use=BLOCKS)], short='40 g and 50 g'),
    Q('6 bags of 2 kg is 12 kg', '12 kg', [
    W('8 kg', 'Added 6 and 2', 'Added: **6 + 2 = 8**. The 6 is how many **bags**. Each one is 2 kg.', '6 bags: add 2 six times.', [
        S('Read the 2 numbers', TB(['6', 'bags'], ['2 kg', 'in each bag'], z=24), '“6 is bags. 2 is kilograms. I cannot add bags and kilograms.”'),
        S('Draw the bags', BAGS, '“6 bags. Write **2 kg** under each one.”'),
        S('Count in 2s', jumps(2, 6), '“2, 4, 6, 8, 10, 12. The total is **12 kg**.”')], (_k2, '8 kg', '6 kg'), use='6 bags or cubes'),
    W('3 kg', 'Shared 6 by 2', 'Divided: **6 ÷ 2 = 3**. But 2 bags are already 4 kg. All 6 bags must be more.', 'Each bag adds 2 kg more.', [
        S('Put on 1 bag at a time', BM([(1, '2 kg', 'y')], [(1, '2 kg', 'y'), (1, '2 kg', 'y')], [(1, '2 kg', 'y'), (1, '2 kg', 'y'), (1, '2 kg', 'y')]), '“1 bag: 2 kg. 2 bags: 4 kg. 3 bags: 6 kg. It gets **more**.”'),
        S('Put on all 6', BAGS, '“2, 4, 6, 8, 10, **12**.”'),
        S('Write it', E('6 × 2 = **12**'), '“6 groups of 2. The total is **12 kg**.”')], (_k2, '8 kg', '2 kg'), use='6 bags or cubes')], short='6 bags of 2 kg')]


# ================================================================ measuring: scales, jugs, meters
G44 = lambda **o: dial(44, 100, 10, 1, 'g', **o)
def ten44(**o): return NL(40, 50, 1, **o)
_g = 'The pointer is 3 small marks after 20 g. What is the mass?'
D['g1-measure-in-grams'] = [Q('The pointer is 4 marks after 40: 44 g', '44 g', [
    W('40 g', 'Stopped at the big number', 'Read **40**, the number before the pointer. The pointer is a little more than 40.', 'Start at 40. Count the small marks.', [
        S('Find the number before', G44(), '“The pointer has passed **40**. It is not at 50 yet.”'),
        S('Count the small marks', ten44(j=[(40 + i, 41 + i, str(i + 1)) for i in range(4)]), '“Each small mark is 1 g. 1, 2, 3, **4** marks after 40.”'),
        S('Count on from 40', TB(['40', '41', '42', '43', '44'], z=24, hi=[(0, 4)]), '“40 ... 41, 42, 43, **44**. The mass is **44 g**.”')], (_g, '23 g', '20 g'), use='a scale with small marks'),
    W('4 g', 'Counted only the small marks', 'Counted **4** small marks and forgot the 40 that comes before them.', '40 and 4 more is 44.', [
        S('Read the big number', G44(), '“Which number did the pointer pass last? **40**.”'),
        S('Put them together', PW(44, 40, 4), '“**40** and 4 small marks. We need both parts.”'),
        S('Show it', ten44(m=[(44, '44', 'r')]), '“40, and 4 more. The mass is **44 g**.”')], (_g, '23 g', '3 g'), use='a scale with small marks'),
    W('56 g', 'Counted from 50 the wrong way', 'Counted 6 marks from 50 to the pointer and added them to 50. But the pointer is **before** 50.', 'The numbers go up from 0, 10, 20 ... Follow them.', [
        S('Follow the numbers', G44(), '“Start at 0. 10, 20, 30, 40 ... stop at the pointer. Not 50 yet.”'),
        S('Find it between 2 numbers', ten44(m=[(44, '?', 'r')]), '“It is between **40** and **50**. So it cannot be 56.”'),
        S('Count on from 40', ten44(j=[(40 + i, 41 + i, str(i + 1)) for i in range(4)]), '“41, 42, 43, **44**. The mass is **44 g**.”')], ('The pointer is between 20 and 30, 3 marks after 20. Mass?', '23 g', '37 g'), use='a scale with small marks')])]

K6 = dial(6, 20, 2, 1, 'kg')
D['g1-measure-in-kilograms'] = [Q('The pointer is on 6: 6 kg', '6 kg', [
    W('7 kg', 'Read the mark next to it', 'Read the small mark **next to** the pointer. The pointer is exactly on 6.', 'Put a finger on the end of the pointer.', [
        S('Follow the pointer', K6, '“Start in the middle. Go along the red line to the **end**.”'),
        S('Look at the marks', NL(4, 8, 1, m=[(6, 'pointer', 'r')]), '“The small marks are 5 and 7. The pointer is on the **6**.”'),
        S('Say the mass', E('**6** kg'), '“The pointer is on 6. The mass is **6 kg**.”')], ('A scale has a mark for each kg. The pointer is on 4. Mass?', '4 kg', '5 kg'), show=0, use='a scale'),
    W('3 kg', 'Counted the numbers', 'Counted the numbers 2, 4, 6 as 1, 2, **3**. The scale goes up in 2s.', 'Read the numbers: 2, 4, 6.', [
        S('Read the numbers', K6, '“What are the numbers after 0? 2, 4, 6. They go up in **2s**.”'),
        S('Jump in 2s', NL(0, 10, 2, j=[(0, 2, '+ 2'), (2, 4, '+ 2'), (4, 6, '+ 2')]), '“2, 4, **6**. Say the number you see, not 1, 2, 3.”'),
        S('Read the pointer', NL(0, 10, 1, big=2, m=[(6, '6 kg', 'r')]), '“The pointer is on 6. The mass is **6 kg**.”')], ('A scale says 0, 2, 4, 6, 8. The pointer is on 8. Mass?', '8 kg', '4 kg'), use='a scale'),
    W('12 kg', 'Counted each mark as 2', 'Counted **6** marks and said 2 for each one: 2, 4, 6, 8, 10, 12. Each small mark is only 1 kg.', 'From 0 to 2 there are 2 spaces: 1 kg each.', [
        S('Look between 0 and 2', NL(0, 4, 1, j=[(0, 1, '1 kg'), (1, 2, '1 kg')]), '“From 0 to 2 there are 2 small spaces. Each one is **1** kg.”'),
        S('Count all the marks', jumps(1, 6), '“1, 2, 3, 4, 5, **6**.”'),
        S('Check the number', K6, '“The pointer is on the number 6. The mass is **6 kg**.”')], ('A scale has a mark for each kg. The pointer is on 8. Mass?', '8 kg', '16 kg'), use='a scale')])]

JL = lambda **o: beaker(4, 10, 2, 2, 'L', **o)
D['g1-measure-in-litres'] = [Q('Each line is 2 L. The water is at 4 L', '4 L', [
    W('2 L', 'Counted each line as 1', 'Counted **2** lines: 1, 2. But each line is worth 2 L.', 'Say 2 for each line: 2, 4.', [
        S('Count the lines', JL(num=[(2, '1'), (4, '2')]), '“The water is at line 2. How much is **each** line?” (2 L)'),
        S('Count in 2s', L(4, (0, 2, '+ 2'), (2, 4, '+ 2')), '“Line 1 is 2 L. Line 2 is **4** L.”'),
        S('Read the number', JL(num=[(4, '4 L')]), '“The top of the water is level with 4. It is **4 L**.”')], ('Each line is 2 L. The water is at line 3. How much?', '6 L', '3 L'), use='a jug and water'),
    W('10 L', 'Read the top of the jug', 'Read **10**, the top number. That is how much the jug can hold, not how much water is in it.', 'Read where the water stops.', [
        S('Compare full and not full', JG((10, 10, 'full'), (4, 10, 'this jug')), '“Is the jug full?” (No)'),
        S('Find the top of the water', JL(), '“Put a finger on the top of the **water**. Go across.”'),
        S('Read the number', JL(num=[(4, '4 L')]), '“It is level with 4. The volume is **4 L**.”')], ('A jug goes up to 10 L. The water is level with 6. How much?', '6 L', '10 L'), use='a jug and water')], short='Read the volume'),
    Q('We measure a bath in liters', 'liters', [
    W('milliliters', 'Mixed up the 2 units', 'Chose the **small** unit. 1 mL is only a few drops. A bath holds a lot of water.', 'Big things: liters. Small things: milliliters.', [
        S('Show the 2 units', TB(['1 liter', 'a big bottle'], ['1 milliliter', 'a few drops'], z=22), '“1 liter is a big bottle. 1 milliliter is a few drops.”'),
        S('Match things and units', TB(['spoon', 'milliliters'], ['cup', 'milliliters'], ['bath', 'liters'], z=22, hi=[(2, None)]), '“Small things: milliliters. Big things: **liters**.”'),
        S('Think of the bath', LB(('cup', 1, 'y'), ('bath', 14, 'b')), '“A bath holds much more than a cup. We use **liters**.”')], ('Liters or milliliters: the water in a swimming pool?', 'liters', 'milliliters'), use='a 1 liter bottle, a small spoon')], short='The bath')]

ROPE = lambda **o: RL(5, (0, 4), u='m', **o)
D['g1-measure-in-metres'] = [Q('4 meter sticks end to end: the rope is 4 m', '4 m', [
    W('5 m', 'Counted the ends', 'Counted the **5** ends of the meter sticks. There are only 4 sticks.', 'Count the sticks, not the ends.', [
        S('Show the sticks', bars(4, '1 m', '? m', c='y'), '“Each stick is 1 meter. Where does the rope start? Here is **0**.”'),
        S('Count the jumps', NL(0, 5, 1, j=[(i, i + 1, str(i + 1)) for i in range(4)]), '“1 stick, 1 jump. 1, 2, 3, **4**.”'),
        S('Write the length', ROPE(w='4 m'), '“From 0 to 4. The rope is **4 m** long.”')], ('3 meter sticks are end to end. How long is it?', '3 m', '4 m'), use='meter sticks'),
    W('1 m', 'Read only 1 stick', 'Read the words 1 m under one stick. The rope is as long as **all** the sticks.', 'Add all the sticks.', [
        S('Look at 1 stick', RL(5, (0, 1), u='m', w='1 m'), '“1 stick is 1 m. Is the rope this short?” (No)'),
        S('Look at all the sticks', bars(4, '1 m', '4 m', c='y'), '“1 + 1 + 1 + 1. How many sticks? **4**.”'),
        S('Write the length', ROPE(w='4 m'), '“4 sticks of 1 m. The rope is **4 m**.”')], ('3 meter sticks are end to end. How long is it?', '3 m', '1 m'), use='meter sticks')], short='The rope'),
    Q('We measure the classroom door in m', 'm', [
    W('cm', 'Thinks the door is small', 'Chose **cm**, the unit for small things. The door is big: about 2 meters high.', 'Small things: cm. Big things: m.', [
        S('Show 1 cm and 1 m', TB(['1 cm', 'as wide as a finger'], ['1 m', 'a big step'], z=22), '“Show me 1 cm with your finger. Show me 1 m with your arms.”'),
        S('Match things and units', TB(['pencil', 'cm'], ['book', 'cm'], ['door', 'm'], z=26, hi=[(2, None)]), '“Small things: cm. Big things: **m**.”'),
        S('Measure the door', LB(('1 m stick', 1, 'y'), ('door', 2, 'r', '2 m'), up=1), '“The door is about 2 meter sticks high. We use **m**.”')], ('Better unit for the length of the playground: cm or m?', 'm', 'cm'), use='a meter stick, the door')], short='The door')]

JM = lambda **o: beaker(20, 100, 10, 20, 'mL', **o)
_ml = 'A jug has a line for each 10 mL. The water is at line 4. Volume?'
D['g1-measure-in-millilitres'] = [Q('The water is level with 20: 20 mL', '20 mL', [
    W('2 mL', 'Counted the lines', 'Counted **2** lines above 0. Each line is worth 10 mL, not 1 mL.', 'Say 10 for each line: 10, 20.', [
        S('Count the lines', JM(num=[(10, '1'), (20, '2')]), '“The water is at line 2. Is each line 1 mL?” (No)'),
        S('Count in 10s', L(20, (0, 10, '+ 10'), (10, 20, '+ 10')), '“Each line is **10** mL. 10, **20**.”'),
        S('Read the number', JM(num=[(20, '20 mL')]), '“The water is level with 20. The volume is **20 mL**.”')], (_ml, '40 mL', '4 mL'), use='a jug and water'),
    W('100 mL', 'Read the top of the jug', 'Read **100**, the top number. That is a full jug. This jug has only a little water.', 'Read where the water stops.', [
        S('Compare full and not full', JG((100, 100, 'full'), (20, 100, 'this jug')), '“Is the jug full?” (No)'),
        S('Find the top of the water', JM(), '“Put a finger on the top of the **water**. Go across to the number.”'),
        S('Read the number', JM(num=[(20, '20 mL')]), '“It is level with 20. The volume is **20 mL**.”')], ('A jug goes up to 100 mL. The water is level with 60. Volume?', '60 mL', '100 mL'), use='a jug and water'),
    W('40 mL', 'Counted each line as 20', 'Counted 2 lines and said 20 for each one: 20, **40**. But there is a line at 10 too.', '0 to 20 is 2 spaces: 10 mL each.', [
        S('Look between 0 and 20', JM(num=[(10, '?')]), '“There is a line between 0 and 20 with no number.”'),
        S('Find its number', NL(0, 40, 10, j=[(0, 10, '+ 10'), (10, 20, '+ 10')]), '“2 jumps to 20. Each jump is **10**. This line is 10.”'),
        S('Read the jug', JM(num=[(10, '10'), (20, '20 mL')]), '“10, 20. The volume is **20 mL**.”')], ('A jug shows 0, 20, 40 with a line between them. Water: 3 lines above 0?', '30 mL', '60 mL'), use='a jug and water')])]


# ================================================================ sums, multiplication, odd and even
_x = '26 + 12 = ? and 26 − 12 = ?'
D['g1-mixed-addition-and-subtraction'] = [Q('45 + 13 = 58 and 45 − 13 = 32', '58 and 32', [
    W('58 and 58', 'Read − as +', 'Added 2 times. In the second one the sign is **−**: 45 − 13.', 'Circle the sign before you start.', [
        S('Circle both signs', E('45 ((+)) 13', '45 ((−)) 13'), '“Same numbers. Are the **signs** the same?” (No)'),
        S('Add', B(58, n={'t': 1, 'o': 3}), '“Plus: put 13 more. **45 + 13 = 58**.”'),
        S('Take away', B(45, x={'t': 1, 'o': 3}), '“Minus: take 13 away. 3 tens and 2 ones. **45 − 13 = 32**.”')], (_x, '38 and 14', '38 and 38'), show=2, use=BLOCKS),
    W('32 and 32', 'Read + as −', 'Took away 2 times. In the first one the sign is **+**: 45 + 13.', '+ gets more. − gets less.', [
        S('Match sign and word', TB(['+', 'more'], ['−', 'less'], z=36), '“Plus: put more. Minus: take away.”'),
        S('Do the plus', B(58, n={'t': 1, 'o': 3}), '“1 ten and 3 ones **more**. **45 + 13 = 58**.”'),
        S('Do the minus', B(45, x={'t': 1, 'o': 3}), '“Now take 13 away. **45 − 13 = 32**. The answers are **58** and **32**.”')], (_x, '38 and 14', '14 and 14'), use=BLOCKS),
    W('48 and 42', 'Forgot the ten in 13', 'Used only the 3 ones: **45 + 3 = 48** and **45 − 3 = 42**. But 13 is 1 ten and 3 ones.', '13 is 1 ten and 3 ones. Use both.', [
        S('Show 13', B(13), '“13 is **1 ten** and 3 ones.”'),
        S('Add the ten too', B(58, n={'t': 1, 'o': 3}), '“1 ten and 3 ones more. **45 + 13 = 58**.”'),
        S('Take the ten away too', B(45, x={'t': 1, 'o': 3}), '“Take 1 ten and 3 ones. **45 − 13 = 32**.”')], (_x, '38 and 14', '28 and 24'), use=BLOCKS)])]

FIVE4 = lambda **o: G(4, 4, 4, 4, 4, c='b', **o)
_y = 'Draw 3 groups of 5. How many altogether?'
D['g1-multiplication-sentences'] = [Q('5 × 4 = 20', '5 × 4 = 20', [
    W('9', 'Added 5 and 4', 'Added: **5 + 4 = 9**. The 5 is the groups. The 4 is how many in **each** group.', '5 groups of 4: 4 + 4 + 4 + 4 + 4.', [
        S('Circle the sign', E('5 ((×)) 4'), '“This says 5 **groups of** 4. It is not plus.”'),
        S('Make 5 groups of 4', FIVE4(w='4'), '“How many groups? 5. How many in each? **4**.”'),
        S('Jump in 4s', jumps(4, 5), '“4, 8, 12, 16, **20**. **5 × 4 = 20**”')], (_y, '15', '8'), use=CT),
    W('5', 'Counted the groups', 'Counted the **5** circles, not the counters in them.', 'Count all the counters.', [
        S('Count the groups', FIVE4(), '“5 groups. Now look **inside** them.”'),
        S('Count in 4s', FIVE4(w=['4', '8', '12', '16', '20']), '“4 in each group: 4, 8, 12, 16, **20**.”'),
        S('Write the multiplication', E('5 × 4 = **20**'), '“5 groups of 4 is 20. **5 × 4 = 20**”')], (_y, '15', '3'), use=CT)], short='5 groups of 4'),
    Q('3 × 4 = 12 (or 2 × 6, 6 × 2, 4 × 3)', '3 × 4 or 2 × 6', [
    W('6 × 6', 'Thought of 6 + 6', 'Knows that **6 + 6 = 12** and wrote × for +. But 6 × 6 is 6 groups of 6. That is 36.', '6 + 6 is 2 groups of 6: 2 × 6.', [
        S('Draw 6 + 6', G(6, 6, c='b', w='6'), '“6 and 6 is 12. How many **groups**?” (2)'),
        S('See 6 × 6', A(6, 6, lb=1), '“This is 6 × 6: **6 rows** of 6. Is it 12?” (No, it is 36)'),
        S('Write 2 groups of 6', A(2, 6, lb=1), '“2 rows of 6 is 12. **2 × 6 = 12**. Yes!”')], ('The answer is 10. Write a multiplication.', '2 × 5', '5 × 5'), show=2, use='12 counters')], short='The answer is 12')]

_e = 'Is 14 odd or even?'
D['g1-odd-and-even-numbers'] = [Q('18 is 9 pairs, none left over: even', 'even', [
    W('Odd', 'Looked at the 1 in 18', 'Saw the 1 in 18. 1 is odd, so said odd. But the 1 is a **ten**. Look at the ones digit: 8.', 'Look at the ones: 8 is even.', [
        S('Make pairs', pairs(18), '“Does every counter have a partner?” (Yes)'),
        S('Look at the ones', V(['1', '8'], hi=1), '“The 1 is 1 ten: 5 pairs. Look only at the **8**.”'),
        S('Find 8 in the list', TB(['even', '0 2 4 6 8'], ['odd', '1 3 5 7 9'], z=24, hi=[(0, None)]), '“8 is even, so 18 is **even**.”')], (_e, 'even', 'odd'), use='18 counters'),
    W('Odd, 9 pairs', 'Looked at the number of pairs', 'Made **9** pairs. 9 is odd, so said 18 is odd. But we look for 1 **left over**.', 'None left over means even.', [
        S('Make pairs', pairs(18), '“9 pairs. Is there 1 counter alone?” (No)'),
        S('Compare with 17', pairs(17), '“Look at 17. **1** has no partner. 17 is odd.”'),
        S('Say the rule', TB(['0 left over', 'even'], ['1 left over', 'odd'], z=24, hi=[(0, None)]), '“18 has none left over. 18 is **even**.”')], (_e, 'even', 'odd, 7 pairs'), use='18 counters'),
    W('9', 'Wrote how many pairs', 'Counted **9** pairs well. But the question asks: odd or even?', 'None left over means even.', [
        S('Read the question', E('Is 18 ((odd)) or', '((even))?'), '“The answer is a **word**: odd or even.”'),
        S('Look for 1 left over', pairs(18), '“9 pairs. Is 1 left over?” (No)'),
        S('Say the sentence', E('18 is **even**'), '“Every counter has a partner. 18 is **even**.”')], (_e, 'even', '7'), use='18 counters')])]

_z = 'Draw 4 equal groups of 2. How many altogether?'
D['g1-recognise-equal-groups'] = [Q('3 equal groups of 2 make 6', '3, 2 and 6', [
    W('Drew 2 groups of 3', 'Swapped the 2 numbers', 'Drew 2 circles with 3 in each. It is also 6, but we need **3 groups** with 2 in each.', 'First number: groups. Then: in each group.', [
        S('Read the 2 numbers', E('**3** groups', 'of **2**'), '“3 is how many circles. 2 is how many in **each** circle.”'),
        S('Draw 3 circles', G(0, 0, 0), '“1, 2, **3** circles. They are empty now.”'),
        S('Put 2 in each', G(2, 2, 2, w='2'), '“2, 4, 6. **3** equal groups of **2**. **6** altogether.”')], (_z, '4 groups of 2: 8', '2 groups of 4: 8'), show=2, use='counters and 3 hoops'),
    W('5', 'Added 3 and 2', 'Added: **3 + 2 = 5**. The 3 is the groups, not things to count.', 'Count the counters: 2, 4, 6.', [
        S('Make 1 group', G(2, w='2'), '“1 group has **2**.”'),
        S('Make 3 groups', G(2, 2, 2, w=['2', '4', '6']), '“2 and 2 and 2. Count in 2s: 2, 4, **6**.”'),
        S('Write it', E('2 + 2 + 2 = **6**'), '“3 groups of 2. **6** altogether.”')], (_z, '8', '6'), use='counters and 3 hoops'),
    W('Drew 3 in each', 'Used the 3 two times', 'Drew 3 groups with 3 in each. That is **9**. There must be 2 in each group.', '3 circles. 2 in each circle.', [
        S('Match number and word', TB(['3', 'groups'], ['2', 'in each group'], z=26, hi=[(1, None)]), '“3 tells me the groups. **2** tells me what goes inside.”'),
        S('Put 2 in each', G(2, 2, 2, w='2'), '“2 here, 2 here, 2 here. Is it the same in each?” (Yes)'),
        S('Count them all', OB((6, 'c', 'y'), num=1), '“3 equal groups of 2. **6** altogether.”')], (_z, '8', '16'), use='counters and 3 hoops')])]


# ================================================================ fractions
_w = '4 equal parts. 3 are shaded. Write the fraction.'
D['g1-non-unit-fractions'] = [Q('4 of 5 equal parts are shaded: 4/5', '4/5', [
    W('5/4', 'Swapped the numbers', 'Wrote the total on top. The total number of parts goes at the **bottom**. The shaded parts go on top.', 'Bottom: all the parts. Top: the shaded parts.', [
        S('Count all the parts', FR((0, 5)), '“1, 2, 3, 4, 5 equal parts. Write **5** at the bottom.”'),
        S('Count the shaded parts', FR((4, 5)), '“1, 2, 3, 4 are shaded. Write **4** on top.”'),
        S('Read the fraction', FR((4, 5, '4/5')), '“4 of the 5 parts. **4/5**, four fifths.”')], (_w, '3/4', '4/3'), use='fraction strips'),
    W('4/1', 'Counted shaded and white', 'Wrote 4 shaded and 1 white. The bottom number is **all** the parts, not only the white one.', 'The bottom number counts all the parts.', [
        S('Look at the white part', BM([(1, '', 'b')] * 4 + [(1, '', 'w')], top='5 parts'), '“4 blue and 1 white. How many parts in **all**? 5.”'),
        S('Number every part', BM([(1, str(i + 1), 'b' if i < 4 else 'w') for i in range(5)]), '“Count the blue **and** the white: 1, 2, 3, 4, **5**.”'),
        S('Write the fraction', FR((4, 5, '4/5')), '“5 at the bottom. 4 on top. **4/5**”')], (_w, '3/4', '3/1'), use='fraction strips'),
    W('1/5', 'Named the white part', 'Wrote the part that is **not** shaded: 1 of 5 parts is white. The question asks for the shaded parts.', 'Count the shaded parts: 4.', [
        S('Point to the shaded parts', FR((4, 5)), '“Which parts do we want? The **shaded** parts.”'),
        S('Compare the 2 fractions', FR((4, 5, '4/5'), (1, 5, '1/5', 'y')), '“4/5 is the 4 blue parts. 1/5 is only 1 part.”'),
        S('Count the fifths', TB(['1/5', '2/5', '3/5', '4/5'], z=24, hi=[(0, 3)]), '“1 fifth, 2 fifths, 3 fifths, **4** fifths: **4/5**.”')], (_w, '3/4', '1/4'), use='fraction strips')])]

def mid3(on=1, n=3, w='', top=''): return BM([(1, w if i == on else '', 'b' if i == on else 'w') for i in range(n)], **({'top': top} if top else {}))
D['g1-recognise-a-third'] = [Q('3 equal parts, 1 is shaded: 1/3', 'Yes', [
    W('No', 'Thinks it must be at the end', 'Thinks the shaded part must be first or last. It can be **any** 1 of the 3 equal parts.', 'Any 1 of 3 equal parts is a third.', [
        S('Check the parts', mid3(-1), '“How many parts? 3. Are they **equal**? Yes.”'),
        S('Shade a different part', BM([(1, '1/3', 'b'), (1, '', 'w'), (1, '', 'w')], [(1, '', 'w'), (1, '1/3', 'b'), (1, '', 'w')], [(1, '', 'w'), (1, '', 'w'), (1, '1/3', 'b')]), '“First, middle, last. Each time **1 of 3** is shaded.”'),
        S('Answer the question', mid3(1, w='1/3'), '“3 equal parts, 1 is shaded. **Yes**, it is 1 third.”')], ('Draw 4 equal parts. Shade part 2. Is it 1 fourth?', 'Yes', 'No'), use='a paper strip in 3 parts'),
    W('1/2', 'Counted only the white parts', 'Wrote 1 shaded on top and **2** white at the bottom. The bottom number is **all** the parts, white and blue.', 'Count all the parts: 3.', [
        S('Count all the parts', BM([(1, '1', 'w'), (1, '2', 'b'), (1, '3', 'w')]), '“Count the white **and** the blue: 1, 2, **3**.”'),
        S('Compare half and third', FR((1, 2, '1/2', 'y'), (1, 3, '1/3')), '“A half has 2 parts. Our bar has **3** parts.”'),
        S('Write the number', mid3(1, w='1/3', top='3 equal parts'), '“3 goes at the bottom: 1/3. **Yes**, it is 1 third.”')], ('A bar has 4 equal parts. 1 is shaded. Which fraction?', '1/4', '1/3'), use='a paper strip in 3 parts')])]

D['g1-recognise-the-equivalence-of-a-half-and-two-quarters'] = [Q('1/2 = 2/4: the same amount', 'same amount', [
    W('not the same', 'Thinks more parts is more', 'Saw 1 part and 2 parts and said 2 is more. But the fourths are **smaller** parts.', 'Look where the color stops.', [
        S('Compare 1 part', FR((1, 2, '1/2'), (1, 4, '1/4', 'y')), '“Which part is bigger? A half. The fourths are **small**.”'),
        S('Color 1/2 and 2/4', FR((1, 2, '1/2'), (2, 4, '2/4', 'y')), '“Put a ruler at the end of the color. Does it stop at the **same** place?” (Yes)'),
        S('Fold to check', FC((1, 2, '1/2'), (2, 4, '2/4', 'y')), '“2 fourths cover 1 half. It is the **same amount**.”')], ('Eat 1/2 of a pizza. Eat 2/4 of a pizza. Same amount?', 'Yes', 'No'), use='2 paper strips the same size'),
    W('Colored 1 of 4 parts', 'Colored 1/4, not 2/4', 'Colored 1 part in each bar. 2/4 means **2** of the 4 parts.', 'The top number says how many to color.', [
        S('Read the 2', E('Color **2**', 'of the 4 parts'), '“The top number is **2**. I color 2 parts.”'),
        S('Color 1, then 2', FR((1, 4, '1/4', 'y'), (2, 4, '2/4', 'y')), '“1 part is 1/4. 1 more: **2/4**.”'),
        S('Compare with 1/2', FR((1, 2, '1/2'), (2, 4, '2/4', 'y')), '“Now they stop at the same place. **Same amount**.”')], ('Draw a circle in 4 equal parts. Color 3/4. How many parts?', '3', '1'), use='2 paper strips the same size')])]


# ================================================================ shapes: symmetry and patterns
D['g1-lines-of-symmetry-on-shapes'] = [Q('A vertical line down the middle', 'a line down the middle', [
    W('Drew it side to side', 'Mixed up the direction', 'Drew a line across. That line is **horizontal**. Vertical goes from top to bottom.', 'Vertical goes up and down.', [
        S('Show vertical', LN((60, 20, 60, 125, 'r', 'a'), (120, 75, 225, 75, 'k', 'a'), w=[(60, 148, 'vertical', 'r'), (172, 110, 'horizontal')], H=156), '“Put your arm up and down: **vertical**. Now side to side: horizontal.”'),
        S('Draw it on both shapes', MM((shape_line('rect', MID), ' '), (shape_line('tri', MID), ' ')), '“Start at the top. Go down the **middle**.”'),
        S('Fold the triangle', shape_line('tri', MID, l='both sides match'), '“Fold on the line. Both sides are the **same**.”')], ('Draw a door shape. Draw its vertical line of symmetry.', 'line top to bottom', 'line side to side'), use='paper shapes to fold'),
    W('Drew corner to corner', 'Cut it from corner to corner', 'Drew a slanted line on the rectangle. The 2 parts look the same size, but they do not **fold** to match.', 'Fold it. Do the sides match?', [
        S('Fold corner to corner', shape_line('rect', (22, 4, 78, 96), bad=True), '“Fold a paper rectangle here. Do the edges match?” (No)'),
        S('Fold down the middle', shape_line('rect', MID), '“Fold side to side. Now the edges match. Open it. See the line.”'),
        S('Draw it on both shapes', MM((shape_line('rect', MID), ' '), (shape_line('tri', MID), ' ')), '“A line **down the middle**. Both sides are the same.”')], ('Fold a long rectangle corner to corner. Do the edges match?', 'No', 'Yes'), use='a paper rectangle to fold'),
    W('Drew it off center', 'Not in the middle', 'Drew a vertical line, but too near one side. One part is **bigger** than the other.', 'Find the middle first.', [
        S('Look at both parts', shape_line('rect', (38, -8, 38, 108), bad=True), '“Is this side the same as that side?” (No, one is bigger)'),
        S('Find the middle', shape_line('rect', MID), '“Fold it to find the middle. Draw on the fold.”'),
        S('Do the triangle', shape_line('tri', MID, l='both sides match'), '“Start at the top point. Go **down the middle**. Both sides are the same.”')], ('Draw a heart. Draw its vertical line of symmetry.', 'down the middle', 'near one side'), use='paper shapes to fold')])]

P2 = [dict(t='circle'), dict(t='triangle', c='y'), dict(t='square', c='g')]
P3 = [dict(t='cone', c='g', l='cone'), dict(t='prism', c='r', l='prism'), dict(t='pyramid', c='y', l='pyramid')]
def pat(n, hi=(), q=0):
    """The 3D pattern with its place numbers; hi = the ringed places, q = 1: the last one is a box with ?."""
    k = [dict(P3[i % 3], l=str(i + 1), **({'ring': 1} if i + 1 in hi else {})) for i in range(n)]
    if q: k[-1] = dict(t='?', l=str(n))
    return SH(*k, per=5, z=50)
D['g1-make-patterns-with-2d-and-3d-shapes'] = [Q('circle, triangle, square, then circle', 'circle', [
    W('Drew a square', 'Copied the last shape', 'Drew the **last** shape again. The pattern starts again after the square.', 'After the square, start again.', [
        S('Say the pattern', SH(*P2, *P2, per=6), '“Say it with me: circle, triangle, square, circle, triangle, square ...”'),
        S('Find the part that repeats', SH(*[dict(x, l=w) for x, w in zip(P2, ['circle', 'triangle', 'square'])]), '“These **3** shapes repeat. Then we start again.”'),
        S('Start again', SH(*P2, dict(P2[0], ring=1), per=4), '“Square ... and back to the start: **circle**.”')], ('Draw: star, heart, star, heart. What is next?', 'star', 'heart'), use='shape cards'),
    W('Drew a new shape', 'Did not follow the pattern', 'Drew a shape that is not in the pattern, like a star. A pattern uses the **same** shapes again.', 'Use only the shapes in the pattern.', [
        S('Name the shapes', SH(*[dict(x, l=w) for x, w in zip(P2, ['circle', 'triangle', 'square'])]), '“Which shapes do we have? Only these **3**.”'),
        S('Match the 2 lines', SH(*P2, *P2, per=3), '“Line 1 and line 2 are the same. What starts the next line?”'),
        S('Draw the next one', SH(*P2, dict(P2[0], ring=1), per=4), '“Each line starts with a **circle**. The next shape is a **circle**.”')], ('Draw: star, heart, star, heart. What is next?', 'star', 'a new shape'), use='shape cards')], short='The next shape'),
    Q('Cones are at 1, 4, 7 and 10', 'cone', [
    W('Pyramid', 'Lost count', 'Lost count and stopped at shape **9**. Or named the last shape in the picture, number 6.', 'Write a number under each shape.', [
        S('Number the shapes', pat(6), '“1, 2, 3, 4, 5, 6. The picture stops at 6. We go on to 10.”'),
        S('Make it longer', pat(10, q=1), '“7 cone, 8 prism, 9 pyramid. Now number **10**.”'),
        S('Look at the cones', pat(10, hi=(1, 4, 7, 10)), '“Cones are at 1, 4, 7, **10**. The 10th shape is a **cone**.”')], ('Red, blue, yellow, red, blue, yellow ... Color number 7?', 'red', 'yellow'), use='3D shapes, number cards 1 to 10')], short='The 10th shape')]

D['g1-use-lines-of-symmetry-to-complete-shapes'] = [Q('The other half makes a house shape', 'a house shape', [
    W('Copied the half', 'Did not flip it', 'Drew the same half again, facing the **same** way. In a mirror, the shape is flipped.', 'Flip it: like a mirror.', [
        S('Look at the copy', fold_house('copy'), '“If I fold on the red line, do the 2 halves match?” (No)'),
        S('Mark the corners', fold_house('dots', num=[(2, 1, '1'), (1, 1, '2'), (3, 1, '1'), (4, 1, '2')]), '“2 squares to the left. So 2 squares to the **right** of the line.”'),
        S('Join the dots', fold_house('ok'), '“Now both halves match. It is **a house shape**.”')], ('Draw half a heart at a fold. What is the other half like?', 'flipped', 'the same way round'), use='a small mirror, squared paper'),
    W('Drew it 1 square wide', 'Counted from the line', 'Said 1 **on** the red line, so the new half is 1 square wide. The first half is 2 squares wide.', 'Count the squares, not the lines.', [
        S('Count the first half', fold_house(num=[(2, 1, '1'), (1, 1, '2')]), '“Start at the red line. Count the **squares**: 1, 2.”'),
        S('Count the same on the right', fold_house('dots', num=[(2, 1, '1'), (1, 1, '2'), (3, 1, '1'), (4, 1, '2')]), '“1, **2** squares to the right. Put a dot.”'),
        S('Join the dots', fold_house('ok'), '“2 squares on each side. It is **a house shape**.”')], ('Half a shape is 3 squares wide. How wide is the other half?', '3 squares', '2 squares'), use='squared paper')], short='Complete the shape'),
    Q('Trapezoid, rectangle: a line down the middle', 'a line down the middle', [
    W('Drew it off center', 'Not in the middle', 'Drew the line too near one side. One part is **bigger**, so the 2 sides do not match.', 'Fold it to find the middle.', [
        S('Look at both parts', shape_line('wide', (32, 6, 32, 94), bad=True), '“Is this side the same as that side?” (No)'),
        S('Find the middle', shape_line('wide', (50, 6, 50, 94)), '“Fold it so the edges match. The fold is the **middle**.”'),
        S('Do both shapes', MM((shape_line('trap', (50, 4, 50, 96)), ' '), (shape_line('wide', (50, 6, 50, 94)), ' ')), '“**A line down the middle**. Both sides are the same.”')], ('Draw a square. Draw a line of symmetry. Are both sides equal?', 'Yes', 'No, one is bigger'), use='paper shapes to fold')], short='Lines of symmetry')]


# ================================================================ taking away
_s1 = '45 − 7 ='
_b1, _b2 = L(30, (36, 30, '− 6')), L(28, (36, 30, '− 6'), (30, 28, '− 2'))
D['g1-subtract-a-1-digit-number-from-a-2-digit-number-across-a-10'] = [Q('36 − 8 = 28', '28', [
    W('32', 'Took 6 from 8', 'Took the small digit from the big digit: **8 − 6 = 2**. But we take 8 away from 36.', 'Take 6 to get to 30. Then take 2 more.', [
        S('Can I take 8 from 6 ones?', B(36), '“I have 6 ones. I need to take away 8. Not enough.”'),
        S('Take 6 first', _b1, '“8 is 6 and 2. Take 6. I am at **30**.”'),
        S('Take 2 more', _b2, '“30 − 2 = 28. **36 − 8 = 28**”')], (_s1, '38', '42'), show=2, use='a number line'),
    W('30', 'Stopped after step 1', 'Took 6 to get to **30** and stopped. We must take away 8. There are 2 more to take.', '8 is 6 and 2. Take the 2 too.', [
        S('Break apart the 8', PW(8, 6, 2), '“8 is **6** and **2**. I must take both parts.”'),
        S('Take 6', _b1, '“36 − 6 = 30. Am I finished?” (No. 2 are left to take)'),
        S('Take 2 more', _b2, '“30 − 2 = 28. **36 − 8 = 28**”')], (_s1, '38', '40'), use='a number line'),
    W('22', 'Took all of the 8 again', 'Took 6 to get to 30. Then took all 8: **30 − 8 = 22**. But 6 of the 8 are already gone.', 'Only 2 are left to take.', [
        S('Show the 8', OB((8, 'c', 'b', '', 6)), '“I took 6 of the 8. How many are left to take? **2**.”'),
        S('Break apart the 8', PW(8, 6, 2, hi=1), '“6 are used. Now take only the **2**.”'),
        S('Do both jumps', _b2, '“36, 30, 28. **36 − 8 = 28**”')], (_s1, '38', '33'), use='a number line, 8 counters')])]

_s2 = '40 − 7 ='
_ex = B((0, 4, 10), n={'o': 10}, g={'t': 1})
_ex2 = B((0, 4, 10), n={'o': 10}, x={'o': 6})
D['g1-subtract-from-a-10'] = [Q('10 − 6 = 4, so 50 − 6 = 44', '44', [
    W('56', 'Added', 'Added: **50 + 6 = 56**. The sign is −, so the answer must be less than 50.', 'Circle the sign. Take away.', [
        S('Circle the sign', E('50 ((−)) 6'), '“Take away. Is the answer more or less than 50?” (less)'),
        S('Open 1 ten', _ex, '“Exchange 1 ten for 10 ones. It is still 50.”'),
        S('Take away 6', _ex2, '“10 − 6 = 4. 4 tens and 4 ones. **50 − 6 = 44**”')], (_s2, '33', '47'), show=2, use=BLOCKS),
    W('54', 'Forgot a ten was used', 'Used **10 − 6 = 4** well. Then wrote 5 tens and 4 ones. But 1 ten was opened, so only 4 tens are left.', '1 ten is opened. 4 tens are left.', [
        S('Show 50', B(50), '“5 tens. I take 6 from **one** of the tens.”'),
        S('Open 1 ten', _ex, '“Now I have **4 tens** and 10 ones.”'),
        S('Take away 6', _ex2, '“4 tens and 4 ones. **50 − 6 = 44**”')], (_s2, '33', '43'), use=BLOCKS),
    W('46', 'Wrote the 6 in the ones', 'Knew that 4 tens are left, but copied the **6**. We need what is left of the ten: 10 − 6.', '10 − 6 = 4. So 4 ones are left.', [
        S('Use a ten frame', F(4, n=1), '“A full frame is 10. Take away 6. **4** are left.”'),
        S('Take 6 from 1 ten', _ex2, '“4 tens did not change. The last ten has **4** ones left.”'),
        S('Write both facts', E('10 − 6 = **4**', '50 − 6 = 4**4**'), '“4 tens and 4 ones. **50 − 6 = 44**”')], (_s2, '33', '37'), use='ten frames and counters')])]

_s3 = '46 − 13 ='
D['g1-subtract-two-2-digit-numbers-not-across-a-10'] = [Q('47 − 12 = 35', '35', [
    W('59', 'Added', 'Added: **47 + 12 = 59**. The sign is −, so the answer must be less than 47.', 'Circle the sign. Take away.', [
        S('Circle the sign', E('47 ((−)) 12'), '“Take away. The answer is **less** than 47.”'),
        S('Make 47', B(47), '“4 tens and 7 ones. I do **not** make 12. I take it away.”'),
        S('Take away 12', B(47, x={'t': 1, 'o': 2}), '“Take 2 ones and 1 ten. **47 − 12 = 35**”')], (_s3, '33', '59'), show=2, use=BLOCKS),
    W('45', 'Forgot the ten in 12', 'Took away only the 2 ones: **47 − 2 = 45**. 12 is 1 ten and 2 ones.', '12 is 1 ten and 2 ones. Take both.', [
        S('Show 12', B(12), '“12 is **1 ten** and 2 ones.”'),
        S('Take away the ones', B(47, x={'o': 2}), '“7 − 2 = **5** ones. Am I finished?” (No, the ten)'),
        S('Take away the ten', V(['4', '7'], ['− 1', '− 2'], ['3', '5'], hi=0), '“4 − 1 = **3** tens. **47 − 12 = 35**”')], (_s3, '33', '43'), show=2, use=BLOCKS),
    W('37', 'Forgot the 2 ones', 'Took away only the ten: **47 − 10 = 37**. The 2 ones must go too.', 'Take the ones. Then take the ten.', [
        S('Show 12', B(12), '“12 is 1 ten and **2 ones**.”'),
        S('Do the ones', V(['4', '7'], ['− 1', '− 2'], ['', '5'], hi=1), '“Start with the ones. 7 − 2 = **5**.”'),
        S('Take away both', B(47, x={'t': 1, 'o': 2}), '“3 tens and 5 ones are left. **47 − 12 = 35**”')], (_s3, '33', '36'), use=BLOCKS)])]


# ================================================================ time
def past(h, m, Q2, A2, same, n):
    """'m minutes past h' on a clock with the long hand on n. same = the 3 wrong answers of the check."""
    ans = f'{m} minutes past {h}'; fives = ', '.join(str(5 * i) for i in range(1, n)) + f', **{m}**'; sw, sh = h * 5, n
    end = CK((h, m, f'{h}:{m:02d}'), five=1, hi='m')
    return [W(f'{n} past {h}', f'Read the {n} as {n} minutes', f'Read the number **{n}** next to the long hand. For minutes, each number is worth **5** minutes.', 'For the long hand, count in 5s from 12.', [
        S('Count the small marks', CK((None, 5), five=1, hi='m'), '“From 12 to 1 there are **5** minutes, not 1.”'),
        S(f'Count in 5s to the {n}', CK((None, m), five=1, hi='m'), f'“{fives}. The {n} is {m} minutes.”'),
        S('Read the time', CK((h, m), hi='h'), f'“The short hand passed {h}. It is **{ans}**.”')], (Q2, A2, same[0]), use=CLOCK),
    W(f'{sw} past {n}', 'Mixed up the 2 hands', f'Read the short hand as minutes: near {h} is **{sw}**. Read the long hand as the hour: **{n}**.', 'Short hand: hour. Long hand: minutes.', [
        S('Name the hands', CK((h, None, 'hour'), (None, m, 'minutes')), '“The **short** hand is the hour. The **long** hand is the minutes.”'),
        S('Read the short hand', CK((h, m), hi='h'), f'“The short hand has just passed {h}. The hour is **{h}**.”'),
        S('Read the long hand', end, f'“{fives}. It is **{ans}**.”')], (Q2, A2, same[1]), use=CLOCK),
    W(f'{m} past {h + 1}', 'Read the next hour', f'Read the minutes well, but wrote **{h + 1}** for the hour. The short hand is between {h} and {h + 1}. It is not {h + 1} yet.', 'The hour is the number it has passed.', [
        S(f'Show {h}:00', CK((h, 0, f'{h}:00'), hi='h'), f'“At {h}:00 the short hand is exactly on {h}.”'),
        S('Move the hands', CK((h, 0, f'{h}:00'), (h, m, f'{h}:{m:02d}'), (h + 1, 0, f'{h + 1}:00'), hi='h'), f'“It moves slowly to {h + 1}. The hour is still **{h}**.”'),
        S('Read the time', end, f'“{m} minutes. The hour is {h}. It is **{ans}**.”')], (Q2, A2, same[2]), use=CLOCK)]
D['g1-tell-the-time-to-5-minutes'] = [Q('The clock shows 20 minutes past 3', '20 minutes past 3',
    past(3, 20, 'Show 5:10 on a clock. What time is it?', '10 minutes past 5', ('2 minutes past 5', '25 minutes past 2', '10 minutes past 6'), 4))]
D['g1-tell-time-past-the-hour'] = [Q('The clock shows 20 minutes past 2', '20 minutes past 2',
    past(2, 20, 'Show 7:15 on a clock. What time is it?', '15 minutes past 7', ('3 minutes past 7', '35 minutes past 3', '15 minutes past 8'), 4))]

_c = 'Show 4:40 on a clock. How many minutes to which hour?'
TO8 = CK((7, 50, 'now'), (8, 0, '8:00'))
D['g1-tell-time-to-the-hour'] = [Q('The clock shows 10 minutes to 8', '10 minutes to 8', [
    W('10 to 7', 'Used the hour it passed', 'The minutes are right. But the short hand has **passed** 7. It is going to 8.', 'Minutes to: look at the next hour.', [
        S('Look at the short hand', CK((7, 50), hi='h'), '“It is between 7 and 8. Which number is **next**? 8.”'),
        S('See the next hour', TO8, '“Soon it is 8:00. The clock is going **to 8**, not to 7.”'),
        S('Say the time', TB(['minutes', 'to'], ['10', '8'], h=1, z=32, hi=[(1, 1)]), '“10 minutes before 8. It is **10 minutes to 8**.”')], (_c, '20 minutes to 5', '20 minutes to 4'), use=CLOCK),
    W('50 to 8', 'Counted from 12 all the way', 'Counted 5, 10, 15 ... **50** from 12. That is minutes **past** 7. For minutes **to**, count what is left.', 'Count from the long hand up to 12.', [
        S('Find the long hand', CK((7, 50), hi='m'), '“The long hand is on 10. How far is it **to** 12?”'),
        S('Count what is left', NL(45, 60, 5, t=[(45, '9'), (50, '10'), (55, '11'), (60, '12')], j=[(50, 55, '5'), (55, 60, '5')]), '“From 10 to 11 is 5. From 11 to 12 is 5. That is **10**.”'),
        S('Say the time', TO8, '“10 minutes are left. It is **10 minutes to 8**.”')], (_c, '20 minutes to 5', '40 minutes to 5'), use=CLOCK),
    W('10 past 8', 'Mixed up past and to', 'Found 10 minutes and the 8, but said **past**. It is not 8:00 yet.', 'Past: after 8:00. To: before 8:00.', [
        S('Compare the 2 clocks', CK((7, 50, 'before 8'), (8, 10, 'after 8')), '“Our clock is this one. Is it before 8:00 or after?” (**before**)'),
        S('Cut the clock in half', TB(['12 to 6', 'past'], ['6 to 12', 'to'], z=26, hi=[(1, None)]), '“Long hand going up on the left side: we say **to**.”'),
        S('Say the time', TO8, '“8:00 comes in 10 minutes. It is **10 minutes to 8**.”')], (_c, '20 minutes to 5', '20 minutes past 5'), use=CLOCK)])]

_v = 'Show quarter past 5. Where is the long hand?'
D['g1-quarter-past-and-quarter-to'] = [Q('Quarter past 12: long hand on 3', 'Long hand on 3', [
    W('Put long hand on 12', 'Used the 12 for the long hand', 'Heard 12 and put the long hand on 12. That shows **12:00**. The 12 is the hour.', '12 is for the short hand. A quarter is for the long hand.', [
        S('Match word and hand', TB(['12', 'short hand'], ['quarter past', 'long hand'], z=22, hi=[(1, None)]), '“12 is the hour: **short** hand. Quarter past: **long** hand.”'),
        S('Start at 12:00', CK((12, 0, '12:00'), (12, 15, 'quarter past')), '“12:00. Now the long hand goes a **quarter** of the way: to 3.”'),
        S('Draw both hands', CK((12, 15), five=1, hi='m'), '“**Long hand on 3**. Short hand a little past 12.”')], (_v, 'on 3', 'on 5'), use=CLOCK),
    W('Put long hand on 9', 'Showed quarter to', 'Put the long hand on 9. That is quarter **to**. Past starts at 12 and goes to the right.', 'Past: go from 12 to the right.', [
        S('Compare past and to', CK((None, 15, 'quarter past'), (None, 45, 'quarter to')), '“Quarter past is on 3. Quarter to is on 9.”'),
        S('Turn from 12', turn(1), '“Start at the top. Go **1 quarter**, the way the clock goes.”'),
        S('Draw both hands', CK((12, 15), five=1, hi='m'), '“5, 10, 15. **Long hand on 3**. Short hand a little past 12.”')], (_v, 'on 3', 'on 9'), use=CLOCK),
    W('Put long hand on 4', 'Thinks quarter is the number 4', 'A quarter is 1 of 4 parts, so put the long hand on **4**. The 4 is 20 minutes.', 'A quarter of the clock ends at 3.', [
        S('Cut the clock in 4 parts', FC((1, 4)), '“4 equal parts. 1 part is a **quarter**.”'),
        S('Count the numbers', TB(['12', '1', '2', '3'], z=30, hi=[(0, 3)]), '“From 12: 1, 2, **3**. The first quarter ends at 3.”'),
        S('Draw both hands', CK((12, 15), five=1, hi='m'), '“15 minutes. **Long hand on 3**. Short hand a little past 12.”')], (_v, 'on 3', 'on 4'), use='a paper clock to fold in 4')])]


# ================================================================ times-tables and arrays
_j1, _j2 = 'How many are 7 groups of 10?', 'A pen costs QR 4. A bag costs 10 times as much. How much?'
D['g1-the-10-times-table'] = [Q('9 × 10 = 90', '90', [
    W('9', 'Counted the jars', 'Counted **9** jars. But there are 10 cookies in each jar.', 'Say 10 for each jar.', [
        S('Look in 1 jar', B(10), '“1 jar has **10** cookies.”'),
        S('Count all the jars in 10s', rods(9), '“10, 20, 30 ... 80, **90**. 10 for each jar.”'),
        S('Write it', E('9 × 10 = **90**'), '“9 groups of 10 is 90. **90** cookies.”')], (_j1, '70', '7'), use=BLOCKS),
    W('80', 'Counted one 10 too few', 'Lost count and stopped at **80**. That is only 8 jars.', 'Touch each 10 when you say it.', [
        S('Count 8 tens', rods(8), '“10, 20 ... 80. This is **8** tens. We have 9 jars.”'),
        S('Put 1 more ten', B(90, n={'t': 1}), '“1 more ten: **90**.”'),
        S('Match jars and numbers', TB(list('123456789'), [str(10 * i) for i in range(1, 10)], z=18, hi=[(None, 8)]), '“Jar 1 is 10, jar 2 is 20 ... jar 9 is **90**. **9 × 10 = 90**”')], (_j1, '70', '60'), use=BLOCKS)], short='Cookies'),
    Q('6 × 10 = 60 years old', '60', [
    W('16', 'Added 10', 'Added: **6 + 10 = 16**. 10 **times** as old is 10 groups of 6, not 10 more.', 'Times means groups, not 10 more.', [
        S('Compare more and times', TB(['10 more', '6 + 10'], ['10 times', '6 × 10'], z=24, hi=[(1, None)]), '“Which words are in the question? **10 times**.”'),
        S('Draw 10 bars of 6', BM([(1, '6', 'y'), (9, '', 'x')], [(1, '6', 'b')] * 10, l=['Khadija', 'Grandma']), '“Khadija is 1 bar. Grandma is **10** bars.”'),
        S('Count it in 10s', rods(6), '“Ten 6s is the same as six 10s: 10, 20, 30, 40, 50, **60**. She is 60.”')], (_j2, 'QR 40', 'QR 14'), use=BLOCKS)], short='Grandma')]

_t2, _t2b = '5 × 2 =', '? × 2 = 12. What is the missing number?'
D['g1-the-2-times-table'] = [Q('6 × 2 = 12', '12', [
    W('8', 'Added 6 and 2', 'Added: **6 + 2 = 8**. The sign is ×: 6 groups of 2.', '6 groups of 2. Count in 2s.', [
        S('Circle the sign', E('6 ((×)) 2'), '“This says 6 **groups of** 2.”'),
        S('Make 6 groups of 2', pairs(12), '“How many groups? 6. How many in each? 2.”'),
        S('Jump in 2s', jumps(2, 6), '“2, 4, 6, 8, 10, **12**. 6 × 2 = **12**”')], (_t2, '10', '7'), use=CT),
    W('10', 'Counted the 0', 'Said 6 numbers but started with 0: 0, 2, 4, 6, 8, **10**. That is only 5 jumps.', 'The first number to say is 2.', [
        S('Start at 0', NL(0, 12, 2, m=[(0, 'start', 'r')]), '“0 is the start. I say it, but I do not count it.”'),
        S('Count 6 jumps', jumps(2, 6), '“Jump 1 is **2**. Jump 2 is 4 ... jump 6 is **12**.”'),
        S('Check with counters', pairs(12), '“6 groups of 2: 2, 4, 6, 8, 10, 12. 6 × 2 = **12**”')], (_t2, '10', '8'), use='a number line')], short='6 × 2'),
    Q('8 × 2 = 16', '8', [
    W('32', 'Doubled the 16', 'Did 16 × 2 = 32. But 16 is the **answer** already. We need how many 2s make it.', '16 is the total. How many 2s?', [
        S('Find the total', E('? × 2 = ((16))'), '“16 is **all** of it. The missing number is smaller.”'),
        S('Put 16 in 2s', pairs(16), '“Make 2s until all 16 are gone. How many 2s? **8**.”'),
        S('Check', jumps(2, 8), '“8 jumps of 2 is 16. **8 × 2 = 16**”')], (_t2b, '6', '24'), use='16 counters'),
    W('14', 'Took away 2', 'Took away: **16 − 2 = 14**. The sign is ×, so we look for groups of 2.', 'How many groups of 2 make 16?', [
        S('Circle the sign', E('? ((×)) 2 = 16'), '“How many **groups of 2** make 16?”'),
        S('Count in 2s to 16', jumps(2, 8), '“2, 4, 6 ... 16. How many jumps? **8**.”'),
        S('Check', A(8, 2, num=1), '“8 rows of 2 is 16. **8 × 2 = 16**”')], (_t2b, '6', '10'), use='16 counters')], short='? × 2 = 16')]

_f1, _f2 = '6 × 5 =', '? × 5 = 20. What is the missing number?'
D['g1-the-5-times-table'] = [Q('10 × 5 = 50 and 3 × 5 = 15', '50 and 3', [
    W('15 and 3', 'Added 10 and 5', 'Added: **10 + 5 = 15**. The sign is ×: 10 groups of 5.', '10 groups of 5. Count in 5s.', [
        S('Circle the sign', E('10 ((×)) 5'), '“This says 10 **groups of** 5.”'),
        S('Make 10 groups of 5', A(10, 5), '“10 rows. 5 in each row. Count in 5s.”'),
        S('Count in 5s', HC(5, 50, by=5, c=5, hi=[50]), '“5, 10, 15 ... **50**. **10 × 5 = 50**. And the other answer is 3.”')], (_f1, '30', '11'), use=CT),
    W('50 and 10', 'Took 5 from 15', 'Took away: **15 − 5 = 10**. We need how many 5s make 15.', 'How many 5s make 15?', [
        S('Circle the sign', E('? ((×)) 5 = 15'), '“How many **groups of 5** make 15?”'),
        S('Jump in 5s to 15', jumps(5, 3), '“5, 10, 15. How many jumps? **3**.”'),
        S('Check', A(3, 5, lb=1), '“3 rows of 5 is 15. **3 × 5 = 15**. The answers are 50 and 3.”')], (_f2, '4', '15'), use=CT),
    W('50 and 75', 'Multiplied 15 by 5', 'Did 15 × 5 = 75. But 15 is the **answer** already. We need how many 5s make it.', '15 is the total. How many 5s?', [
        S('Find the total', E('? × 5 = ((15))'), '“15 is **all** of it. The missing number is smaller.”'),
        S('Put 15 in 5s', G(5, 5, 5, w=['5', '10', '15']), '“Make groups of 5 until all 15 are gone. **3** groups.”'),
        S('Check', jumps(5, 3), '“3 jumps of 5 is 15. **3 × 5 = 15**. The answers are 50 and 3.”')], (_f2, '4', '100'), use='15 counters')])]

_a = 'Draw 4 rows of 3 counters. How many counters?'
D['g1-use-arrays'] = [Q('3 rows of 6: 3 × 6 = 18', '18', [
    W('9', 'Added the rows and the row size', 'Added: **3 + 6 = 9**. 3 is how many rows. 6 is how many in **each** row.', '3 rows of 6 is 6 + 6 + 6.', [
        S('Look at 1 row', A(1, 6, num=1), '“1 row has **6** counters.”'),
        S('Look at all the rows', A(3, 6, lb=1), '“3 rows. I add 6 **three times**, not 3 + 6.”'),
        S('Jump in 6s', L(18, (0, 6, '+ 6'), (6, 12, '+ 6'), (12, 18, '+ 6')), '“6, 12, 18. **3 × 6 = 18** counters.”')], (_a, '12', '7'), use=CT),
    W('12', 'Added only two 6s', 'Stopped at **6 + 6 = 12**. There is 1 more row. In 6 + 6 + 6 we see 2 plus signs but three 6s.', 'Count the 6s, not the plus signs.', [
        S('Count the rows', A(3, 6, lb=1), '“How many rows? **3**. So I need three 6s.”'),
        S('Add the last row', A(3, 6, s=2), '“2 rows is 12. The yellow row is 6 more.”'),
        S('Count to check', A(3, 6, num=1), '“13, 14, 15, 16, 17, **18**. **3 × 6 = 18** counters.”')], (_a, '12', '9'), use=CT),
    W('6', 'Counted only 1 row', 'Counted the top row, **6**, and stopped. There are 3 rows.', 'Count all the rows.', [
        S('Count the top row', A(3, 6, s=1), '“The top row is 6. Is that all?” (No)'),
        S('Count row by row', G(6, 6, 6, c='b', w=['6', '12', '18']), '“Row 1: 6. Row 2: 12. Row 3: **18**.”'),
        S('Write both sentences', E('6 + 6 + 6 = **18**', '3 × 6 = **18**'), '“3 rows of 6. **18** counters.”')], (_a, '12', '3'), use=CT)])]
