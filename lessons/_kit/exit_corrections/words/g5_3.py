"""Grade 5, third batch: ratio, percent, equations, end-of-year review, angles, area, circles, factors and multiples, comparing fractions, pie charts, dual bar charts, algebra."""
import math
from kit import *

D = {}
INK, RED, BLUE, FILL, YEL, LT, GR = '#1A1614', '#C62828', '#0D47A1', '#7A9AC2', '#F6C96A', '#CBDDF2', '#B9AF9F'
CNT, PROT, STRIP, SQP = 'counters', 'a paper triangle and scissors', 'fraction strips', 'squared paper'


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=22, c=BLUE, an='middle'): return f"<text x='{x:.1f}' y='{y:.1f}' font-size='{z}' fill='{c}' text-anchor='{an}' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3, d=''): return f"<path d='M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def pg(pts, f=LT, w=4, c=INK, d=''): return "<path d='M" + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + f"Z' fill='{f}' stroke='{c}' stroke-width='{w}' stroke-linejoin='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def rc(x, y, w, h, f='#fff', k=2, c=INK): return f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h:.1f}' fill='{f}' stroke='{c}' stroke-width='{k}'/>"


def PLY(pts, words, sq=(), lines=(), tick=(), far=None, z=22, only=None, pad=8):
    """A shape with a word in each corner (? is red). sq = corners with a right-angle mark, tick = sides with an equal mark, far = {corner: how far the word is}."""
    n = len(pts); cx, cy = sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n; s = pg(pts)
    for a, b in lines: s += ln(*pts[a], *pts[b], RED, 3, '8 6')
    for i, (x, y) in enumerate(pts):
        if not words[i]: continue
        (a, b), (c, d) = pts[i - 1], pts[(i + 1) % n]; u = math.atan2(b - y, a - x); v = math.atan2(d - y, c - x); t = (v - u) % (2 * math.pi)
        if t > math.pi: u, v = v, u; t = 2 * math.pi - t
        red = '?' in words[i] or words[i] in 'adx'; col = RED if red else '#1F5FA8'; at = lambda r, q: (x + r * math.cos(q), y + r * math.sin(q)); r = 24
        if i in sq: p, q, k = at(17, u), at(17, v), at(24, u + t / 2); s += f"<path d='M{p[0]:.1f} {p[1]:.1f}L{k[0]:.1f} {k[1]:.1f}L{q[0]:.1f} {q[1]:.1f}' fill='none' stroke='{col}' stroke-width='3'/>"
        else: p, q = at(r, u), at(r, v); s += f"<path d='M{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 0 1 {q[0]:.1f} {q[1]:.1f}' fill='none' stroke='{col}' stroke-width='3'/>"
        k = at((far or {}).get(i, max(42, min(66, 26 / math.sin(t / 2)))), u + t / 2); s += tx(k[0], k[1] + 8, words[i], z, RED if red else INK)
    for i in tick:
        (a, b), (c, d) = pts[i], pts[(i + 1) % n]; m = ((a + c) / 2, (b + d) / 2); L = math.hypot(c - a, d - b); s += ln(m[0] - (d - b) / L * 9, m[1] + (c - a) / L * 9, m[0] + (d - b) / L * 9, m[1] - (c - a) / L * 9, INK, 4)
    x0, x1, y0, y1 = min(p[0] for p in pts) - pad, max(p[0] for p in pts) + pad, min(p[1] for p in pts) - pad, max(p[1] for p in pts) + pad
    return SV(round(x1 - x0), round(y1 - y0), f"<g transform='translate({-x0:.1f} {-y0:.1f})'>{s}</g>")


def TRI(A, B, wa, wb, wc, W=250, **o):
    """A triangle with true angles A (left) and B (right) at the base."""
    p, q = math.tan(math.radians(A)), math.tan(math.radians(B)); x = W * q / (p + q)
    return PLY([(0, x * p), (x, 0), (W, x * p)], [wa, wc, wb], **o)


def LIN(d, w1, w2, full=False):
    """An angle of d degrees and the rest, on a straight line."""
    c, y, R = 130, 112, 104; e = math.radians(d); ex, ey = c + R * math.cos(e), y - R * math.sin(e); s = ln(12, y, 248, y, INK, 5) + ln(c, y, ex, ey, INK, 5) + f"<circle cx='{c}' cy='{y}' r='6' fill='{INK}'/>"
    for a, b, w in ((0, d, w1), (d, 180, w2)):
        r = 34; m = math.radians((a + b) / 2); p, q = math.radians(a), math.radians(b); col = RED if '?' in w else '#1F5FA8'; k = 66 if b - a > 45 else 78
        s += f"<path d='M{c + r * math.cos(p):.1f} {y - r * math.sin(p):.1f}A{r} {r} 0 0 0 {c + r * math.cos(q):.1f} {y - r * math.sin(q):.1f}' fill='none' stroke='{col}' stroke-width='3.5'/>" + tx(c + k * math.cos(m), y - k * math.sin(m) + 8, w, 23, RED if '?' in w else INK)
    return SV(260, 124, s)


def PB(n, k, val, top, bot):
    """The percent bar: n parts, k shaded, a number in every part, words over and under it at a share from 0 to 1."""
    W, x0 = 300, 26; s = ''.join(rc(x0 + i * W / n, 36, W / n, 52, YEL if i < k else '#fff', 2) + tx(x0 + (i + .5) * W / n, 70, val, 20 if n > 5 else 26, INK) for i in range(n)) + rc(x0, 36, W, 52, 'none', 3.5)
    return SV(W + 52, 122, s + ''.join(tx(x0 + v * W, 26, w, 19) for v, w in top) + ''.join(tx(x0 + v * W, 114, w, 21, RED if '?' in w else INK) for v, w in bot))


def JMP(a, b, end, ring):
    """Jumps of a on one line and jumps of b on the next line. ring = the numbers that are on both."""
    s = ''
    for r, (k, c) in enumerate(((a, '#1F5FA8'), (b, '#2E7D32'))):
        y = 46 + r * 88; at = lambda v: 22 + v / end * 290; s += ln(10, y, 330, y, INK, 3)
        for v in range(0, end + 1, k):
            if v in ring: s += f"<circle cx='{at(v):.1f}' cy='{y + 20}' r='16' fill='#FFF1C9' stroke='{RED}' stroke-width='3'/>"
            s += ln(at(v), y - 6, at(v), y + 6, INK, 3) + tx(at(v), y + 27, v, 19, INK)
            if v + k <= end: s += f"<path d='M{at(v):.1f} {y - 5}Q{at(v + k / 2):.1f} {y - 52} {at(v + k):.1f} {y - 6}' fill='none' stroke='{c}' stroke-width='3.5'/>"
    return SV(340, 176, s)


def ODD(*ns, join=False):
    """Odd numbers as pairs and 1 more (yellow). join = the extra ones are put together."""
    x = 14; s = ''; dot = lambda x, y, f: f"<circle cx='{x}' cy='{y}' r='9' fill='{f}' stroke='{INK}' stroke-width='1.6'/>"
    def pair(x, f): return f"<rect x='{x - 12}' y='6' width='24' height='54' rx='12' fill='#EAF1FB' stroke='#1F5FA8' stroke-width='2.2'/>" + dot(x, 20, f) + dot(x, 46, f)
    if join:
        for i in range(sum(n // 2 for n in ns)): s += pair(x, FILL); x += 28
        x += 8
        for i in range(len(ns) // 2): s += pair(x, YEL); x += 28
        if len(ns) % 2: x += 20; s += dot(x, 20, YEL) + f"<circle cx='{x}' cy='20' r='15' fill='none' stroke='{RED}' stroke-width='3'/>" + tx(x, 60, '1 left', 16, RED); x += 36
        return SV(x, 72, s)
    for n in ns:
        a = x
        for i in range(n // 2): s += pair(x, FILL); x += 28
        s += dot(x, 20, YEL) + tx((a + x) / 2, 92, n, 26); x += 44
    return SV(x - 18, 100, s)


def CUT(mode):
    """The 9 by 4 parallelogram (slanted side 5). 0 = as it is, 1 = a triangle is cut off, 2 = it is moved: a rectangle."""
    x, y, k = 46, 12, 20; b, h, o = 9 * k, 4 * k, 3 * k; T1 = [(x, y + h), (x + o, y + h), (x + o, y)]; T2 = [(a + b, c) for a, c in T1]
    if mode == 2: s = pg([(x + o, y), (x + o, y + h), (x + b, y + h), (x + b + o, y)]) + pg(T2, YEL) + pg([(x + o, y), (x + o + b, y), (x + o + b, y + h), (x + o, y + h)], 'none') + tx(x + o - 34, y + h / 2 + 8, '4 cm') + tx(x + o + b / 2, y + h + 28, '9 cm')
    else:
        s = pg([(x, y + h), (x + o, y), (x + o + b, y), (x + b, y + h)]) + (pg(T1, YEL) if mode else '') + ln(x + o, y, x + o, y + h, RED, 4, '8 6') + f"<path d='M{x + o} {y + h - 14}h14v14' fill='none' stroke='{RED}' stroke-width='3'/>" + tx(x + o + 32, y + h / 2 + 8, '4 cm', 22, RED) + tx(x + b / 2 + 20, y + h + 28, '9 cm') + tx(x + o / 2 - 32, y + h / 2 + 2, '5 cm', 22, INK)
    return SV(x + b + o + 8, y + h + 38, s)


def HR(b, h, ax, box=False, slant='', k=20, u=' cm', hw=True):
    """A triangle with base b, height h and the top at ax. box = the rectangle round it, slant = a word on the right side."""
    x, y = 62, 10; W, H, X = b * k, h * k, ax * k; s = (rc(x, y, W, H, '#fff', 3) if box else '') + pg([(x, y + H), (x + X, y), (x + W, y + H)], '#F2C8A0')
    if ax: s += ln(x + X, y, x + X, y + H, RED, 4, '8 6') + f"<path d='M{x + X} {y + H - 14}h14v14' fill='none' stroke='{RED}' stroke-width='3'/>" + (tx(x + X - 30, y + H - 22, f'{h}{u}', 22, RED) if hw else '')
    else: s += f"<path d='M{x} {y + H - 15}h15v15' fill='none' stroke='{RED}' stroke-width='3'/>" + (tx(x - 32, y + H / 2 + 8, f'{h}{u}', 22, RED) if hw else '')
    if ax and box and hw: s = s.replace(f'{h}{u}', '') + tx(x - 32, y + H / 2 + 8, f'{h}{u}', 22, RED)
    return SV(x + W + (52 if slant else 10), y + H + 38, s + tx(x + W / 2, y + H + 28, f'{b}{u}') + (tx(x + (X + W) / 2 + 40, y + H / 2 - 4, slant, 22, INK) if slant else ''))


def GT(mode):
    """The 10 by 5 triangle on squares. full = the full squares are numbered, half = the halves are numbered, box = the rectangle round it."""
    c = 28; s = ''; n = m = 0
    for r in range(5):
        for q in range(10):
            f = 5 - r <= q <= 4 + r; hf = q in (4 - r, 5 + r); s += rc(4 + q * c, 4 + r * c, c, c, YEL if f and mode != 'half' else '#fff', 1.4, GR)
            if f: n += 1; s += rc(4 + q * c, 4 + r * c, c, c, YEL if mode != 'half' else '#fff', 1.4, INK if mode == 'full' else GR) + (tx(4 + (q + .5) * c, 4 + (r + .7) * c, n, 15, INK) if mode == 'full' else '')
    for r in range(5):
        for i, q in enumerate((4 - r, 5 + r)):
            x, y = 4 + q * c, 4 + r * c; s += pg([(x + (c if not i else 0), y), (x, y + c), (x + c, y + c)], '#F0A45D' if mode == 'half' else YEL, 1.4)
            if mode == 'half': m += 1; s += tx(x + (c * .66 if not i else c * .34), y + c * .9, m, 13, INK)
    s += pg([(4, 4 + 5 * c), (4 + 5 * c, 4), (4 + 10 * c, 4 + 5 * c)], 'none', 3.5)
    if mode == 'box': s += pg([(4, 4), (4 + 10 * c, 4), (4 + 10 * c, 4 + 5 * c), (4, 4 + 5 * c)], 'none', 4, RED)
    return SV(10 * c + 8, 5 * c + 8, s)


LUN = [('Sun', 12, 8), ('Mon', 9, 11), ('Tue', 13, 7), ('Wed', 10, 10), ('Thu', 15, 5)]
def DB(day=None, bar=None, only=None):
    """The graph of the exit ticket. day, bar = the bar to read (red line to the numbers). only = the days that are drawn in color."""
    H, x0, W = 160, 34, 56; y = lambda v: 30 + H - v / 16 * H; s = rc(x0 + 8, 2, 15, 15, FILL) + tx(x0 + 28, 16, 'School', 16, INK, 'start') + rc(x0 + 120, 2, 15, 15, '#F0A45D') + tx(x0 + 140, 16, 'Home', 16, INK, 'start')
    for v in range(17): s += ln(x0, y(v), x0 + 5 * W, y(v), GR if v % 2 == 0 else '#E4DDD0', 1.5 if v % 2 == 0 else 1.2) + (tx(x0 - 6, y(v) + 5, v, 14, INK, 'end') if v % 2 == 0 else '')
    for i, (d, a, b) in enumerate(LUN):
        for j, v in enumerate((a, b)):
            f = '#fff' if only and d not in only else (FILL, '#F0A45D')[j]; s += rc(x0 + i * W + 8 + j * 20, y(v), 20, v / 16 * H, f, 1.8)
            if d == day and j == bar: s += ln(x0, y(v), x0 + i * W + 8 + j * 20 + 20, y(v), RED, 3.5, '7 5') + tx(x0 + i * W + 18 + j * 20, y(v) - 7, v, 19, RED)
        s += tx(x0 + i * W + 28, y(0) + 20, d, 16, RED if d == day else INK)
    return SV(x0 + 5 * W + 6, H + 56, s + ln(x0, 30, x0, y(0)) + ln(x0, y(0), x0 + 5 * W, y(0)))


def CIR(r='', d='', two=()):
    """A circle. r = the word on a radius (red), d = the word on the diameter, two = words on its 2 halves."""
    c, R = 80, 72; s = f"<circle cx='{c}' cy='{c}' r='{R}' fill='#EAF1FB' stroke='{INK}' stroke-width='4'/>"
    if d or two: s += ln(c - R, c, c + R, c, '#2E7D32', 5)
    if d: s += tx(c, c - 12, d, 24, '#2E7D32')
    if two: s += ln(c, c, c + R, c, RED, 5) + tx(c - 36, c - 12, two[0], 22, '#2E7D32') + tx(c + 36, c - 12, two[1], 22, RED)
    if r: s += ln(c, c, c + R * math.cos(.7), c - R * math.sin(.7), RED, 5) + tx(c + 2, c + 30, r, 24, RED)
    return SV(160, 160, s + f"<circle cx='{c}' cy='{c}' r='6' fill='{INK}'/>")


def FAN(n, tri=True, a='', one=False):
    """A regular shape with n sides. tri = cut into triangles from one corner, a = a word in every corner (one = 1: in 1 corner only)."""
    R, c = 92, 98; P = [(c + R * math.cos(math.radians(90 + 180 / n + i * 360 / n)), c + R * math.sin(math.radians(90 + 180 / n + i * 360 / n))) for i in range(n)]; s = pg(P)
    if tri:
        for i in range(2, n - 1): s += ln(*P[0], *P[i], RED, 3)
        for i in range(1, n - 1): s += tx((P[0][0] + P[i][0] + P[i + 1][0]) / 3 + (P[i][0] + P[i + 1][0] - 2 * P[0][0]) * .05, (P[0][1] + P[i][1] + P[i + 1][1]) / 3 + (P[i][1] + P[i + 1][1] - 2 * P[0][1]) * .05 + 7, i, 19, INK)
        s += f"<circle cx='{P[0][0]:.1f}' cy='{P[0][1]:.1f}' r='6' fill='{RED}'/>"
    if a: s += ''.join(tx(c + (x - c) * .74, c + (y - c) * .74 + 7, a, 20, RED if '?' in a else INK) for x, y in (P[:1] if one else P))
    return SV(196, 196, s)


def ARC(d, w, W=270):
    """The angles of a shape put round a point or on a line, with words."""
    return AP(*d, w=w)
def COL3(rows, tot, new='', hi=None): return TB(['Hundreds', 'Tens', 'Ones'], *([['', new, '']] if new else []), *rows, tot, h=1, z=30, **({'hi': [(None, hi)]} if hi is not None else {}))


# ================================================================ ratio, percent, equations
RT = ['3', '6', '9', '12', '15']
D['g5-solve-ratio-problems-with-a-ratio-table'] = [Q('3 red for 4 yellow, so 15 red for 20 yellow', '20 yellow', [
    W('16', 'Added the same number', 'Added 12 to both: 3 + 12 = 15 and 4 + 12 = 16. A ratio table multiplies.', 'Do not add. Multiply both by 5.', [
        S('Make 1 group', OB((3, 'cube', 'r', 'red'), (4, 'cube', 'y', 'yellow')), '“For every 3 red cubes there are 4 yellow cubes. This is **1 group**.”'),
        S('Make more groups', TB(['red', *RT], ['yellow', '4', '8', '12', '16', '20'], z=27, hi=[(None, 5)]), '“Each new group is 3 more red and **4** more yellow.”'),
        S('Multiply both by 5', TB(['red', '3', '× 5', '15'], ['yellow', '4', '× 5', '20'], z=30, hi=[(None, 2)]), '“3 × 5 = 15, so 4 × 5 = 20. There are **20 yellow**.”')],
        ('For every 2 red cubes there are 5 yellow. How many yellow for 8 red?', '20', '11'), use='red and yellow cubes'),
    W('60', 'Did not find the groups', 'Multiplied the 2 numbers they saw: **15 × 4 = 60**. But 15 red cubes are 5 groups, not 15 groups.', 'Find how many groups first: 15 ÷ 3 = 5.', [
        S('Make groups of 3 red', G(3, 3, 3, 3, 3, t='cube', c='r'), '“15 red cubes. How many groups of 3? **5** groups.”'),
        S('Give 4 yellow to each group', G(4, 4, 4, 4, 4, t='cube', c='y'), '“Each group gets 4 yellow cubes. 5 groups of 4.”'),
        S('Fill in the table', TB(['red', '3', '× 5', '15'], ['yellow', '4', '× 5', '20'], z=30, hi=[(None, 2)]), '“5 × 4 = 20. There are **20 yellow**.”')],
        ('For every 2 red cubes there are 5 yellow. How many yellow for 8 red?', '20', '40'), show=0, use='red and yellow cubes')], short='Yellow cubes'),
    Q('5 stickers for 2 stars, so 20 stickers for 8 stars', '20 stickers', [
    W('4', 'Wrote the × number', 'Found the × number, **8 ÷ 2 = 4**, and stopped. 4 is how many groups, not how many stickers.', 'There are 4 groups. Now do 4 × 5.', [
        S('Find the groups', G(2, 2, 2, 2, t='star'), '“8 stars. How many groups of 2? **4** groups. So we multiply by 4.”'),
        S('Use it on the stickers', TB(['stickers', '5', '× 4', '?'], ['stars', '2', '× 4', '8'], z=30, hi=[(0, None)]), '“We did × 4 for the stars. Now do **× 4** for the stickers too.”'),
        S('Count the stickers', G(5, 5, 5, 5, c='b'), '“4 groups of 5 stickers. 4 × 5 = 20. **20 stickers**”')],
        ('For every 3 cups there are 2 plates. How many cups for 10 plates?', '15', '5'), use=CNT)], short='Stickers')]

D['g5-find-a-percent-of-a-number-with-a-percent-bar'] = [Q('30% of 90 = 27', '27', [
    W('9', 'Stopped at 10%', 'Found 10% of 90: **90 ÷ 10 = 9**. Then stopped. 30% is 3 of these parts.', '9 is 10%. Take 3 parts: 3 × 9.', [
        S('Cut 90 into 10 parts', PB(10, 0, '9', [(0, '0%'), (1, '100%')], [(0, '0'), (1, '90')]), '“90 ÷ 10 = 9. Each part is 10%, and each part is 9.”'),
        S('Shade 30%', PB(10, 3, '9', [(.1, '10%'), (.3, '30%'), (1, '100%')], [(.1, '9'), (.3, '?'), (1, '90')]), '“One part is 10%. How many parts make 30%? **3** parts.”'),
        S('Add the 3 parts', PB(10, 3, '9', [(0, '0%'), (.3, '30%'), (1, '100%')], [(.1, '9'), (.2, '18'), (.3, '27')]), '“9, 18, 27. **30% of 90 = 27**”')],
        ('Find 40% of 80.', '32', '8'), use='a percent bar'),
    W('30', 'Thought 30% is 30', 'Wrote 30 because it says 30%. 30% is 30 only when the whole is 100. Here the whole is 90.', '100% is 90 here, so 10% is 9.', [
        S('Look at the whole', PB(10, 3, '', [(0, '0%'), (.3, '30%'), (1, '100%')], [(0, '0'), (.3, '?'), (1, '90')]), '“The top line is percent. The other line is the amount. 100% is **90**.”'),
        S('Find 10%', PB(10, 1, '9', [(.1, '10%'), (1, '100%')], [(.1, '9'), (1, '90')]), '“10 equal parts make 90. 90 ÷ 10 = 9, so 10% is **9**.”'),
        S('Take 3 parts', PB(10, 3, '9', [(.3, '30%'), (1, '100%')], [(.3, '27'), (1, '90')]), '“3 × 9 = 27. **30% of 90 = 27**”')],
        ('Find 20% of 60.', '12', '20'), use='a percent bar')]),
    Q('25% of 60 = 15', '15', [
    W('30', 'Halved only once', 'Halved one time: **60 ÷ 2 = 30**. That is 50%. 25% is half of that.', '25% is 1 of 4 equal parts. Do 60 ÷ 4.', [
        S('Show 50%', PB(2, 1, '30', [(0, '0%'), (.5, '50%'), (1, '100%')], [(0, '0'), (.5, '30'), (1, '60')]), '“Half of 60 is 30. Half is 50%.”'),
        S('Cut each half in 2', PB(4, 1, '15', [(.25, '25%'), (.5, '50%'), (1, '100%')], [(.25, '?'), (.5, '30'), (1, '60')]), '“Now there are **4** equal parts. Each part is 25%.”'),
        S('Read 1 part', PB(4, 1, '15', [(.25, '25%'), (1, '100%')], [(.25, '15'), (1, '60')]), '“60 ÷ 4 = 15. **25% of 60 = 15**”')],
        ('Find 25% of 80.', '20', '40'), use='a strip of paper to fold')])]

D['g5-solve-one-step-equations-with-a-bar-model'] = [Q('n + 9 = 20, so n = 11', '11', [
    W('29', 'Added', 'Saw the plus sign and added: **20 + 9 = 29**. But 20 is the whole bar and n is a part of it.', '20 is the whole. Take away the part, 9.', [
        S('Show the whole', BM([(20, '20', 'l')], [(11, 'n', 'o'), (9, '9', 'b')]), '“20 is the whole bar. Can n be greater than 20?” (No)'),
        S('Take away the 9', OB((10, 'c', 'o'), (10, 'c', 'b', '', 9), per=10), '“Start with 20. Take away the 9. What is left is **n**.”'),
        S('Check it', BM([(20, '20', 'l')], [(11, '11', 'o'), (9, '9', 'b')]), '“20 − 9 = 11 and 11 + 9 = 20. **n = 11**”')],
        ('Solve n + 6 = 15.', 'n = 9', 'n = 21'), use='20 counters'),
    W('12', 'Counted the 9 too', 'Counted up from 9 but counted 9 too: 9, 10, 11 ... 20 is 12 numbers.', 'Count the jumps, not the numbers.', [
        S('Show the bar', BM([(20, '20', 'l')], [(11, 'n', 'o'), (9, '9', 'b')]), '“9 and how many more make 20?”'),
        S('Jump from 9 to 20', L(20, (9, 10, '+ 1'), (10, 20, '+ 10')), '“9 to 10 is **1**. 10 to 20 is **10**.”'),
        S('Check it', BM([(20, '20', 'l')], [(11, '11', 'o'), (9, '9', 'b')]), '“1 + 10 = 11 and 11 + 9 = 20. **n = 11**”')],
        ('Solve n + 8 = 15.', 'n = 7', 'n = 8'), use='a number line')]),
    Q('7 × n = 56, so n = 8', '8', [
    W('49', 'Subtracted', 'Took away 7: **56 − 7 = 49**. But 7 × n is 7 equal parts, so we divide.', '7 equal parts make 56. Divide by 7.', [
        S('Count the parts', BM([(56, '56', 'l')], [(8, 'n', 'o')] * 7), '“How many parts say n? **7** equal parts make 56.”'),
        S('Share 56 into 7 rows', A(7, 8, lb=['7', 'n']), '“56 counters in 7 equal rows. How many are in 1 row?”'),
        S('Check it', BM([(56, '56', 'l')], [(8, '8', 'o')] * 7), '“56 ÷ 7 = 8 and 7 × 8 = 56. **n = 8**”')],
        ('Solve 6 × n = 42.', 'n = 7', 'n = 36'), use=CNT)])]


# ================================================================ end of the year
AR = GM([40, 7], [20, 3], [[800, 140], [120, 21]])
D['g5-consolidation-of-arithmetic'] = [Q('(6 + 9) ÷ 3 = 5', '5', [
    W('9', 'Divided first', 'Did 9 ÷ 3 = 3 first. Then **6 + 3 = 9**.', 'Do the brackets first.', [
        S('Circle the brackets', E('((6 + 9)) ÷ 3'), '“Brackets mean: do this part **first**.”'),
        S('Put 6 and 9 together', OB((6, 'c', 'b'), (9, 'c', 'y')), '“6 + 9 = 15. Now I have 15.”'),
        S('Share all 15', G(5, 5, 5), '“15 ÷ 3 = 5. **(6 + 9) ÷ 3 = 5**”')],
        ('(4 + 8) ÷ 2 =', '6', '8'), use=CNT),
    W('15', 'Stopped too soon', 'Did the brackets, **6 + 9 = 15**, and stopped.', '15 is not the end. Now divide by 3.', [
        S('Do the brackets', OB((6, 'c', 'b'), (9, 'c', 'y')), '“6 + 9 = 15.”'),
        S('Write what is left to do', E('((6 + 9)) ÷ 3', '15 ÷ 3'), '“The brackets are now 15. We still have **÷ 3**.”'),
        S('Share 15 into 3 groups', G(5, 5, 5), '“15 ÷ 3 = 5. The answer is **5**.”')],
        ('(4 + 8) ÷ 2 =', '6', '12'), use=CNT)]),
    Q('47 × 23 = 1,081', '1,081', [
    W('235', 'Used 2, not 20', 'Did 47 × 3 = 141 and 47 × 2 = 94. **141 + 94 = 235**. The 2 is 20.', 'The 2 in 23 is 2 tens. Do 47 × 20.', [
        S('Say the parts of 23', B(23), '“23 is **2 tens** and 3 ones. The 2 is 20.”'),
        S('Fill in the 20 row', GM([40, 7], [20, 3], [[800, 140], ['?', '?']]), '“40 × 20 = 800 and 7 × 20 = 140.”'),
        S('Add the 4 parts', AR, '“800 + 140 + 120 + 21 = 1,081. **47 × 23 = 1,081**”')],
        ('34 × 12 =', '408', '102'), use=SQP),
    W('821', 'Missed 2 of the 4 parts', 'Did only 40 × 20 = 800 and 7 × 3 = 21. **800 + 21 = 821**.', 'Fill in all 4 boxes.', [
        S('Find the 2 parts', GM([40, 7], [20, 3], [[800, '?'], ['?', 21]]), '“Two boxes are done. Two are **empty**.”'),
        S('Fill in the empty boxes', AR, '“7 × 20 = 140 and 40 × 3 = 120.”'),
        S('Add all 4', E('800 + 140 = 940', '120 + 21 = 141', '940 + 141 = **1,081**'), '“4 parts make the whole. **47 × 23 = 1,081**”')],
        ('34 × 12 =', '408', '308'), use=SQP)])]

D['g5-problem-solving-across-strands'] = [Q('3 × QR 7.50 = QR 22.50', '22.50', [
    W('21.50', 'Forgot the new riyal', 'Did 3 × 7 = 21, and 3 × 50 = 150 dirhams. Wrote the 50 but forgot that 100 dirhams is 1 riyal.', '150 dirhams is 1 riyal and 50 dirhams.', [
        S('Make 1 ticket', MO('5r', '1r', '1r', '50d'), '“One ticket is 7 riyals and 50 dirhams. We need **3** tickets.”'),
        S('Put the 3 halves together', MM((MO('50d', '50d', '50d'), '150 dirhams'), (MO('1r', '50d'), '1.50')), '“3 × 50 = 150 dirhams. 100 dirhams is **1 riyal**.”'),
        S('Add the riyals', MO('10r', '10r', '1r', '1r', '50d'), '“21 + 1.50 = 22.50. The tickets cost **QR 22.50**.”')],
        ('4 pens cost QR 3.50 each. Find the total cost.', 'QR 14', 'QR 12'), use='play money')], short='The tickets'),
    Q('2 m − 35 cm = 165 cm', '165 cm', [
    W('65 cm', 'Used 1 m, not 2 m', 'Knew 1 m is 100 cm, but forgot there are 2 m: **100 − 35 = 65**.', '2 m is 200 cm.', [
        S('Draw 2 meters', BM([(100, '1 m', 'b'), (100, '1 m', 'b')], [(100, '100 cm'), (100, '100 cm')]), '“1 m is 100 cm. How many cm is 2 m? **200 cm**”'),
        S('Cut off 35 cm', BM([(165, '?', 'b'), (35, '35', 'd')], top='200 cm'), '“The whole ribbon is 200 cm. We cut 35 cm off the end.”'),
        S('Find what is left', L(165, (200, 170, '− 30'), (170, 165, '− 5')), '“200 − 35 = 165. **165 cm** is left.”')],
        ('A rope is 3 m long. 40 cm is cut off. How much is left in cm?', '260 cm', '60 cm'), use='a meter stick'),
    W('33 cm', 'Did not change m to cm', 'Took the numbers as they are: **35 − 2 = 33**. But the 2 is meters and the 35 is centimeters.', 'Change 2 m to 200 cm first.', [
        S('Circle the units', E('2 ((m))', '35 ((cm))'), '“Are the units the same?” (No) “Change meters to centimeters first.”'),
        S('Change 2 m to cm', TB(['m', 'cm'], ['1', '100'], ['2', '200'], h=1, z=32, hi=[(2, None)]), '“1 m is 100 cm, so 2 m is **200 cm**.”'),
        S('Take away 35 cm', BM([(165, '165', 'b'), (35, '35', 'd')], top='200 cm'), '“200 − 35 = 165. **165 cm** is left.”')],
        ('A rope is 3 m long. 40 cm is cut off. How much is left in cm?', '260 cm', '37 cm'), use='a meter stick')], short='The ribbon')]

D['g5-end-of-year-investigation-projects'] = [Q('A box 3 cm by 2 cm by 5 cm is 30 cm³', '30 cm³', [
    W('10', 'Added the 3 lengths', 'Added: **3 + 2 + 5 = 10**. Volume counts cubes, so we multiply.', 'Count the cubes: 3 × 2 × 5.', [
        S('Build the first layer', CU(3, 2, 1, lb=['3', '2', '1']), '“3 long and 2 wide. **6** cubes in 1 layer.”'),
        S('Put 5 layers', CU(3, 2, 5, lb=['3', '2', '5']), '“5 tall is 5 layers. 6, 12, 18, 24, 30.”'),
        S('Multiply', E('3 × 2 = 6', '6 × 5 = **30**'), '“3 × 2 × 5 = 30. The volume is **30 cm³**.”')],
        ('A box is 4 cm long, 2 cm wide and 3 cm tall. Find the volume.', '24 cm³', '9'), use='centimeter cubes'),
    W('6', 'Counted 1 layer only', 'Did **3 × 2 = 6**. That is 1 layer. The box has 5 layers.', '1 layer is 6 cubes. There are 5 layers.', [
        S('Look at 1 layer', CU(3, 2, 1, top=1), '“This is 1 layer: 6 cubes. It is 1 cm tall.”'),
        S('Count the layers', CU(3, 2, 5, top=1, lb=['3', '2', '5']), '“The box is 5 cm tall. How many layers? **5**”'),
        S('Count all the cubes', TB(['layers', '1', '2', '3', '4', '5'], ['cubes', '6', '12', '18', '24', '30'], z=27, hi=[(None, 5)]), '“5 layers of 6 cubes. The volume is **30 cm³**.”')],
        ('A box is 4 cm long, 2 cm wide and 3 cm tall. Find the volume.', '24 cm³', '8'), use='centimeter cubes')], short='The volume'),
    Q('5 of 20 students chose red: 1/4', '1/4', [
    W('5/15', 'Compared red with the rest', 'Put 5 red over the 15 who did not choose red. The bottom number is the whole: 20.', 'The bottom number is all the students, 20.', [
        S('Show all the students', A(4, 5, fill=5), '“How many students in all? **20**. The 5 who chose red are students too.”'),
        S('Write part over whole', TB(['chose red', '5'], ['all students', '20'], z=32, hi=[(1, None)]), '“Top: how many chose red. Bottom: **all** the students. 5/20”'),
        S('Simplify', FR((5, 20, '5/20'), (1, 4, '1/4')), '“5 ÷ 5 = 1 and 20 ÷ 5 = 4. **1/4** chose red.”')],
        ('12 students chose a pet. 4 chose a cat. What fraction chose a cat?', '4/12 = 1/3', '4/8'), use=CNT)], short='The fraction')]

D['g5-reasoning-tasks'] = [Q('The sum of 3 odd numbers is odd: always', 'always', [
    W('never', 'Used the rule for 2 numbers', 'Knew that 2 odd numbers make an even sum, and used it for 3 numbers. A third odd number makes it odd again.', '2 odds are even. The third odd makes it odd.', [
        S('Make 3 odd numbers', ODD(3, 5, 7), '“Make pairs. Each odd number has **1 extra**.”'),
        S('Pair the extras', ODD(3, 5, 7, join=True), '“3 extras. 2 of them make a pair. **1 is left**.”'),
        S('Try other numbers', E('1 + 3 + 5 = **9**', '7 + 9 + 11 = **27**'), '“1 is left every time. The sum is **always** odd.”')],
        ('The sum of 5 odd numbers is odd. Always, sometimes or never?', 'always', 'never'), use=CNT),
    W('sometimes', 'Did not find the reason', 'Tried a few sums and was not sure about the others. We need a reason that works for every number.', 'Every odd number is pairs and 1 extra.', [
        S('Try 3 sums', TB(['1 + 1 + 3', '5'], ['3 + 5 + 7', '15'], ['9 + 1 + 5', '15'], z=28), '“Are the sums odd or even? All **odd**. But will it work every time?”'),
        S('Look for the reason', ODD(3, 5, 7), '“Any odd number is pairs and **1 extra**. 3 numbers have 3 extras.”'),
        S('Pair the extras', ODD(3, 5, 7, join=True), '“2 extras make a pair and 1 is left. It is **always** odd.”')],
        ('The sum of 2 odd numbers is even. Always, sometimes or never?', 'always', 'sometimes'), use=CNT)], short='3 odd numbers'),
    Q('0.6 is greater than 0.58: True', 'True', [
    W('False', 'Compared 6 and 58', 'Read the numbers after the point as 6 and 58, and 58 is greater than 6. But 0.6 is 6 tenths.', 'Write 0.6 as 0.60. Compare the tenths.', [
        S('Shade both numbers', DG((60, '0.6'), (58, '0.58')), '“0.6 is 6 full columns. 0.58 is 5 full columns and 8 squares.”'),
        S('Compare the tenths first', TB(['Ones', 'Tenths', 'Hundredths'], ['0', '6', '0'], ['0', '5', '8'], h=1, z=30, hi=[(None, 1)]), '“6 tenths or 5 tenths: which is greater? **6 tenths**”'),
        S('Write them the same way', E('0.6 = 0.**60**', '0.60 > 0.58'), '“60 hundredths is more than 58 hundredths. It is **True**.”')],
        ('True or false? 0.7 is greater than 0.64.', 'True', 'False'), use='2 hundred grids')], short='0.6 and 0.58')]

D['g5-add-and-subtract-integers'] = [Q('46,729 + 28,456 = 75,185', '75,185', [
    W('64,175', 'Forgot the new tens', 'Added each column but forgot to write the 1 for the next column. It happened 3 times.', 'When a column makes 10 or more, write the 1.', [
        S('Add the ones', C(46729, 28456, '+', hi=4, top={3: '1'}, ans='    5'), '“9 + 6 = 15. I write 5 and give **1 ten** to the tens.”'),
        S('Look at each full column', C(46729, 28456, '+', top={1: '1', 3: '1'}, ans='  185', hi=1), '“7 + 4 = 11 hundreds. I write 1 and give **1** to the thousands.”'),
        S('Add every small 1', C(46729, 28456, '+', top={0: '1', 1: '1', 3: '1'}, ans='75185'), '“6 + 8 + 1 = 15 and 4 + 2 + 1 = 7. The answer is **75,185**.”')],
        ('35,628 + 27,845 =', '63,473', '52,463'), use='place value counters')]),
    Q('625,300 − 199,999 = 425,301', '425,301', [
    W('425,299', 'Took 1 more away', 'Picked b): − 200,000, then − 1. But 200,000 is already 1 too many, so we give 1 back.', 'We took 1 too many. Add 1 back.', [
        S('Look at 199,999', L(200000, (199999, 200000, '+ 1')), '“199,999 is 1 less than 200,000.”'),
        S('Think of money', TB(['Must pay', '199,999'], ['I pay', '200,000'], ['I get back', '1'], z=28, hi=[(2, None)]), '“I pay 200,000. That is 1 too many. I **get 1 back**.”'),
        S('Take away, then add 1', E('625,300 − 200,000 = 425,300', '425,300 + 1 = **425,301**'), '“Take 200,000. Give 1 back. The answer is **425,301**.”')],
        ('Use a quick way: 452,700 − 99,999', '352,701', '352,699'), use='a number line'),
    W('425,300', 'Forgot to add 1', 'Took away 200,000 and stopped. That is 1 more than 199,999.', '200,000 is 1 too many. Give 1 back.', [
        S('Compare the 2 numbers', TB(['take away', '199,999'], ['I took', '200,000'], z=30, hi=[(1, None)]), '“Did I take the right number?” (No) “I took **1 too many**.”'),
        S('Try a small one', L(11, (20, 10, '− 10'), (10, 11, '+ 1')), '“20 − 9: take 10, then give 1 back. 20 − 9 = 11.”'),
        S('Give 1 back', E('625,300 − 200,000 = 425,300', '425,300 + 1 = **425,301**'), '“Same way here. The answer is **425,301**.”')],
        ('Use a quick way: 452,700 − 99,999', '352,701', '352,700'), use='a number line')])]


# ================================================================ angles
def quad1(w='a', c='64°'): return PLY([(0, 84), (238, 3), (324, 180), (214, 180)], ['43°', w, c, '156°'], far={0: 60, 2: 48, 3: 42}, z=24)
def quad2(w='x', **o): return PLY([(0, 148), (178, 0), (178, 245), (0, 245)], ['130°', w, '90°', '90°'], sq=(2, 3), far={0: 50, 1: 56, 2: 46, 3: 46}, z=22, **o)

D['g5-angles-in-a-triangle'] = [Q('58° + 37° + x = 180°, so x = 85°', '85', [
    W('122°', 'Took away only 1 angle', 'Did **180 − 58 = 122** and forgot the 37° angle. All 3 angles make 180°.', 'Take away both angles, 58° and 37°.', [
        S('Touch the 3 angles', TRI(58, 37, '58°', '37°', 'x'), '“3 angles. Two we know: 58° **and 37°**.”'),
        S('Put the 3 corners together', AP(58, 37, 85, w=['58°', '37°', 'x']), '“Tear off the corners. They make a straight line: 180°.”'),
        S('Take away both', E('58 + 37 = 95', '180 − 95 = **85**'), '“**x = 85°** because angles in a triangle add to 180°.”')],
        ('Two angles of a triangle are 70° and 45°. Find the third angle.', '65°', '110°'), use=PROT),
    W('95°', 'Stopped at the sum', 'Added the two angles, **58 + 37 = 95**, and stopped. 95° is what we know, not x.', 'Now do 180 − 95.', [
        S('Put the 2 angles together', AP(58, 37, 85, w=['58°', '37°', '?']), '“58 + 37 = 95. This part is done. What is still missing?”'),
        S('Find the rest of the line', AP(95, 85, w=['95°', '?']), '“The straight line is 180°. 95° is used. How much is left?”'),
        S('Write x', TRI(58, 37, '58°', '37°', '85°'), '“180 − 95 = 85. **x = 85°**”')],
        ('Two angles of a triangle are 52° and 48°. Find the third angle.', '80°', '100°'), use=PROT),
    W('265°', 'Used 360°', 'Took the sum from 360: **360 − 95 = 265**. 360° is for 4-sided shapes. A triangle has 180°.', 'Angles in a triangle add to 180°.', [
        S('Is it possible?', AN((85, 'x'), (180, '180°')), '“x is smaller than a straight line. Can it be 265°?” (No)'),
        S('Put the 3 corners together', AP(58, 37, 85, w=['58°', '37°', 'x']), '“The corners make a **straight line**. That is 180°, not 360°.”'),
        S('Take from 180', E('180 − 95 = **85**'), '“58 + 37 = 95 and 180 − 95 = 85. **x = 85°**”')],
        ('Two angles of a triangle are 61° and 39°. Find the third angle.', '80°', '260°'), use=PROT)])]

D['g5-angles-in-a-triangle-missing-angles'] = [Q('118° + d = 180° on a straight line, so d = 62°', '62', [
    W('118°', 'Copied the angle', 'Thought the 2 angles on the line are the same. They are the same only when both are 90°.', 'The 2 angles add to 180°. They are not the same.', [
        S('Look at the 2 angles', LIN(118, '118°', 'd'), '“Which angle is greater? 118°. So d is **smaller**.”'),
        S('Fill the straight line', AP(118, 62, w=['118°', 'd']), '“Both angles together make a straight line: **180°**.”'),
        S('Find d', E('180 − 118 = **62**'), '“**d = 62°** because angles on a straight line add to 180°.”')],
        ('Two angles make a straight line. One is 105°. Find the other.', '75°', '105°'), use='a folded strip of paper'),
    W('242°', 'Used 360°', 'Took from 360: **360 − 118 = 242**. 360° is all the way round a point. A straight line is 180°.', 'A straight line is 180°, not 360°.', [
        S('Compare 180° and 360°', MM((AP(180, w=['180°']), 'line'), (AP(180, 180, w=['', '']), 'all round: 360°')), '“A straight line is **half** a turn. How many degrees? 180°”'),
        S('Fill the straight line', AP(118, 62, w=['118°', 'd']), '“118° and d are on the line. They add to **180°**.”'),
        S('Find d', LIN(118, '118°', '62°'), '“180 − 118 = 62. **d = 62°**”')],
        ('Two angles make a straight line. One is 130°. Find the other.', '50°', '230°'), use='a folded strip of paper'),
    W('72°', 'Forgot the exchange', 'Exchanged 1 ten to do 10 − 8 = 2, but still used 8 tens: 8 − 1 = 7. There are only 7 tens left.', '1 ten is gone. 8 tens are now 7 tens.', cross_out(180, 118, 1),
        ('Two angles make a straight line. One is 126°. Find the other.', '54°', '64°'), use=BLOCKS)])]

D['g5-angles-in-a-triangle-special-cases'] = [Q('Isosceles, the top angle is 50°: a = 65°', '65', [
    W('130°', 'Forgot to halve', 'Did **180 − 50 = 130** and stopped. 130° is for the 2 equal angles together.', '130° is 2 equal angles. Halve it.', [
        S('Find the equal angles', TRI(65, 65, 'a', '? ', '50°', W=170, tick=(0, 1)), '“The marks show 2 equal sides. The 2 angles at the bottom are **equal**.”'),
        S('Take away the 50', AP(50, 130, w=['50°', '130°']), '“180 − 50 = 130. This is for **2** equal angles.”'),
        S('Halve it', AP(50, 65, 65, w=['50°', '65°', '65°']), '“130 ÷ 2 = 65. **a = 65°**”')],
        ('The 2 equal sides of a triangle meet at 40°. Find another angle.', '70°', '140°'), use=PROT),
    W('50°', 'Picked the wrong equal angle', 'Thought a is equal to the 50° angle. The equal angles are at the 2 ends of the third side.', 'The 2 bottom angles are equal, not the top one.', [
        S('Trace the equal sides', TRI(65, 65, 'a', '? ', '50°', W=170, tick=(0, 1)), '“These 2 sides are equal. They meet at the **50°** angle.”'),
        S('Fold it in half', SH(dict(p=[[50, 2], [94, 96], [6, 96]], sym=[90])), '“Fold it. Which angles fit on top of each other? The **2 at the bottom**.”'),
        S('Share what is left', TRI(65, 65, '65°', '65°', '50°', W=170, tick=(0, 1)), '“180 − 50 = 130 and 130 ÷ 2 = 65. **a = 65°**”')],
        ('The 2 equal sides of a triangle meet at 80°. Find another angle.', '50°', '80°'), use='a paper triangle to fold')], short='Isosceles'),
    Q('Equilateral: each angle is 60°', '60', [
    W('120°', 'Used 360°', 'Shared 360 by 3: **360 ÷ 3 = 120**. The angles of a triangle add to 180°.', 'Share 180° by 3, not 360°.', [
        S('Look at the angles', TRI(60, 60, '? ', '? ', '? ', W=180, tick=(0, 1, 2)), '“3 equal sides, so 3 **equal** angles.”'),
        S('Put the corners together', AP(60, 60, 60, w=['?', '?', '?']), '“The 3 corners make a straight line. That is **180°**.”'),
        S('Share 180 by 3', TRI(60, 60, '60°', '60°', '60°', W=180, tick=(0, 1, 2)), '“180 ÷ 3 = 60. Each angle is **60°**.”')],
        ('A triangle has a 90° angle and 2 equal angles. Find 1 equal angle.', '45°', '135°'), use=PROT)], short='Equilateral')]

D['g5-angles-in-polygons'] = [Q('Octagon: 6 × 180° = 1,080°', '1,080', [
    W('1,440°', 'Used 8 triangles', 'Used 1 triangle for each side: **8 × 180 = 1,440**. From one corner we get only 6 triangles.', '8 sides, 6 triangles: 8 − 2 = 6.', [
        S('Pick 1 corner', FAN(8), '“Draw lines from **one** corner to all the other corners.”'),
        S('Count the triangles', TB(['sides', '4', '5', '6', '7', '8'], ['triangles', '2', '3', '4', '5', '6'], z=27, hi=[(None, 5)]), '“The number of triangles is always **2 less** than the sides.”'),
        S('Multiply', E('8 − 2 = 6', '6 × 180 = **1,080**'), '“6 triangles, each 180°. The sum is **1,080°**.”')],
        ('Find the sum of the angles in a hexagon (6 sides).', '720°', '1,080°'), use='a ruler'),
    W('360°', 'Thought every shape is 360°', 'Used the sum for 4-sided shapes. A shape with more sides has a greater sum.', 'Count the triangles. Each one is 180°.', [
        S('Start with 4 sides', FAN(4), '“4 sides make 2 triangles. 2 × 180 = 360. So 360° is for **4** sides.”'),
        S('Now 8 sides', FAN(8), '“How many triangles are in the octagon? **6**”'),
        S('Multiply', E('6 × 180 = **1,080**'), '“6 triangles, each 180°. The sum is **1,080°**.”')],
        ('Find the sum of the angles in a pentagon (5 sides).', '540°', '360°'), use='a ruler')], short='The sum'),
    Q('Regular octagon: 1,080° ÷ 8 = 135°', '135', [
    W('180°', 'Divided by the triangles', 'Divided by the 6 triangles: **1,080 ÷ 6 = 180**. But we share the sum between the 8 angles.', 'There are 8 equal angles. Divide by 8.', [
        S('Count the angles', FAN(8, tri=False, a='a'), '“Regular means all the angles are equal. How many angles? **8**”'),
        S('Is 180° possible?', AN((135, 'a'), (180, '180°')), '“180° is a straight line. Is a corner straight?” (No)'),
        S('Share by 8', E('1,080 ÷ 8 = **135**'), '“8 equal angles share 1,080°. **a = 135°**”')],
        ('Angles in a regular pentagon (5 sides) add to 540°. Find 1 angle.', '108°', '180°'), show=0, use='a protractor')], short='One angle')]

D['g5-angles-in-quadrilaterals'] = [Q('156° + 64° + 43° + a = 360°, so a = 97°', '97', [
    W('107°', 'Forgot 1 ten in the sum', 'Wrote the sum as 253, not 263. The ones make 13: write 3 and give 1 ten. Then **360 − 253 = 107**.', '6 + 4 + 3 = 13. Do not forget the new ten.', [
        S('Touch the 3 angles', quad1(), '“We add 156°, 64° and 43°. What is left of 360° is **a**.”'),
        S('Add the ones, then the tens', TB(['H', 'T', 'O'], ['1', '5', '6'], ['', '6', '4'], ['', '4', '3'], ['2', '6', '3'], h=1, z=25, hi=[(4, None)]), '“6 + 4 + 3 = 13. Write 3, give 1 ten. 5 + 6 + 4 + 1 = 16 tens. **263**”'),
        S('Take from 360', AP(156, 64, 43, 97, w=['156°', '64°', '43°', '97°']), '“360 − 263 = 97. **a = 97°**”')],
        ('3 angles of a quadrilateral are 148°, 67° and 52°. Find the fourth.', '93°', '103°'), use='place value counters'),
    W('263°', 'Stopped at the sum', 'Added the 3 angles, **156 + 64 + 43 = 263**, and stopped. That is what we know, not a.', 'Now do 360 − 263.', [
        S('Put the 3 angles together', AP(156, 64, 43, 97, w=['156°', '64°', '43°', '?']), '“3 angles make 263°. The gap is the angle we want.”'),
        S('Find the gap', L(360, (263, 300, '+ 37'), (300, 360, '+ 60')), '“4 angles make 360°. From 263 to 360 is 37 + 60 = **97**.”'),
        S('Write a', quad1('97°'), '“**a = 97°** because the 4 angles add to 360°.”')],
        ('3 angles of a quadrilateral are 120°, 95° and 70°. Find the fourth.', '75°', '285°'), use='a paper quadrilateral and scissors')], short='Angle a'),
    Q('90° + 90° + 130° + x = 360°, so x = 50°', '50', [
    W('140°', 'Used 1 right angle only', 'Took away 90 and 130: **360 − 220 = 140**. But there are 2 right angles.', 'Take away both right angles.', [
        S('Count the angles', quad2(), '“4 angles. How many right angles? **2**. Each one is 90°.”'),
        S('Add the 3 we know', TB(['right angle', '90'], ['right angle', '90'], ['big angle', '130'], ['sum', '310'], z=24, hi=[(3, None)]), '“90 + 90 + 130 = **310**”'),
        S('Take from 360', quad2('50°'), '“360 − 310 = 50. **x = 50°**”')],
        ('A quadrilateral has angles of 90°, 90° and 115°. Find the fourth.', '65°', '155°'), use='the corner of a sheet of paper')], short='Angle x')]


# ================================================================ area
def rect(*w, **o): return MS([(0, 0), (100, 0), (100, 80), (0, 80)], w, **o)
D['g5-area-and-perimeter'] = [Q('7 cm by 4 cm: area 28, perimeter 22', 'Area 28, perimeter 22', [
    W('Perimeter 11', 'Added only 2 sides', 'Added the 2 numbers in the picture: **7 + 4 = 11**. A rectangle has 4 sides.', 'Go all the way round: 7 + 4 + 7 + 4.', [
        S('Trace the edge', rect('', '4 cm', '7 cm', ''), '“Put your finger on a corner. Go **all the way round**.”'),
        S('Write all 4 sides', rect('7 cm', '4 cm', '7 cm', '4 cm'), '“Opposite sides are the same. How many sides? **4**”'),
        S('Add the 4 sides', BM([(7, '7', 'b'), (4, '4', 'y'), (7, '7', 'b'), (4, '4', 'y')], top='22 cm'), '“7 + 4 + 7 + 4 = 22. The perimeter is **22 cm**.”')],
        ('Find the perimeter of a rectangle 8 cm by 5 cm.', '26 cm', '13 cm'), use='string and a ruler'),
    W('Area 11', 'Added to find the area', 'Added the 2 sides: **7 + 4 = 11**. Area counts the squares inside, so we multiply.', 'Area is rows of squares: 4 × 7.', [
        S('Look inside', rect('', '4 cm', '7 cm', '', in_='area'), '“Area is the space **inside**. We count squares.”'),
        S('Make 1 row', A(4, 7, sq=1, fill=7, lb=['4', '7']), '“1 row has **7** squares. How many rows? 4”'),
        S('Count all the rows', A(4, 7, sq=1, lb=['4', '7']), '“4 rows of 7. 4 × 7 = 28. The area is **28 square cm**.”')],
        ('Find the area of a rectangle 8 cm by 5 cm.', '40 square cm', '13'), use=SQP),
    W('Swapped the answers', 'Mixed up the 2 words', 'Wrote 22 for the area and 28 for the perimeter. The sums are right but the names are mixed up.', 'Perimeter goes round. Area is inside.', [
        S('Go round it', rect('7', '4', '7', '4', c='w'), '“**Perimeter** is the way round. 7 + 4 + 7 + 4 = 22 cm”'),
        S('Fill the inside', A(4, 7, sq=1, lb=['4', '7']), '“**Area** is the space inside. 4 × 7 = 28 square cm”'),
        S('Match word and number', TB(['round it', '22 cm'], ['inside', '28 square cm'], z=26), '“Area is **28 square cm**. Perimeter is **22 cm**.”')],
        ('A rectangle is 8 cm by 5 cm. Find the area and the perimeter.', 'Area 40, perimeter 26', 'Area 26, perimeter 40'), use='string and squared paper')])]

D['g5-area-of-a-parallelogram'] = [Q('9 × 4 = 36 cm²', '36 cm²', [
    W('45', 'Used the slanted side', 'Did base × slanted side: **9 × 5 = 45**. The height goes straight up from the base: 4 cm.', 'Use the height with the square corner: 4.', [
        S('Find the height', CUT(0), '“Which line makes a **square corner** with the base? The 4 cm line.”'),
        S('Cut and move', CUT(2), '“Cut off the triangle. Move it to the other side. Now it is a **rectangle**.”'),
        S('Multiply', E('9 × 4 = **36**'), '“The rectangle is 9 by 4. The area is **36 cm²**.”')],
        ('A parallelogram: base 8 cm, height 3 cm, slanted side 4 cm. Area?', '24 cm²', '32'), use='a paper parallelogram and scissors'),
    W('18', 'Halved it', 'Did 9 × 4 = 36 and then **36 ÷ 2 = 18**. We halve for a triangle, not for a parallelogram.', 'Do not halve. It makes a full rectangle.', [
        S('Cut off a triangle', CUT(1), '“Cut along the height. We do not throw it away.”'),
        S('Move it', CUT(2), '“It fits on the other side. The rectangle is **full**. Nothing is lost.”'),
        S('Multiply', E('9 × 4 = **36**'), '“No halving. The area is **36 cm²**.”')],
        ('A parallelogram has a base of 7 cm and a height of 4 cm. Area?', '28 cm²', '14'), use='a paper parallelogram and scissors')], short='The area'),
    Q('Area 45 cm², base 9 cm: height 5 cm', '5 cm', [
    W('36', 'Subtracted the base', 'Did **45 − 9 = 36**. But base × height makes the area, so we divide.', '9 × what = 45? Do 45 ÷ 9.', [
        S('Write what we know', E('9 × ? = 45'), '“Base × height = area. 9 times **what** makes 45?”'),
        S('Make rows of 9', A(5, 9, sq=1, lb=['?', '9']), '“45 squares, 9 in each row. How many rows? **5**”'),
        S('Check it', E('45 ÷ 9 = 5', '9 × **5** = 45'), '“The height is **5 cm**.”')],
        ('A parallelogram has an area of 42 cm² and a base of 7 cm. Height?', '6 cm', '35'), use=SQP)], short='The height')]

HALF = '“The triangle is **half** of the rectangle.”'
D['g5-area-of-a-right-angled-triangle'] = [Q('10 × 6 ÷ 2 = 30 square cm', '30', [
    W('60', 'Forgot to halve', 'Did only **10 × 6 = 60**. That is the area of the whole rectangle.', 'The triangle is half: 60 ÷ 2.', [
        S('Look at the triangle', HR(10, 6, 0, k=19), '“The base is 10 cm. The height is 6 cm.”'),
        S('Draw the rectangle', HR(10, 6, 0, box=True, k=19), HALF),
        S('Halve it', E('10 × 6 = 60', '60 ÷ 2 = **30**'), '“The rectangle is 60. Half is 30. The area is **30 square cm**.”')],
        ('A right triangle has a base of 8 cm and a height of 5 cm. Area?', '20 square cm', '40'), use='a paper rectangle to cut in half'),
    W('15', 'Halved both sides', 'Halved the base and the height, 5 and 3: **5 × 3 = 15**. That halves 2 times.', 'Halve only 1 time.', [
        S('Draw the rectangle', HR(10, 6, 0, box=True, k=19), '“10 × 6 = 60. This is the whole rectangle.”'),
        S('Halve one time', TB(['rectangle', '60'], ['÷ 2', '30'], z=32, hi=[(1, None)]), '“1 cut makes 2 triangles. So we halve **1 time**.”'),
        S('Write the area', HR(10, 6, 0, k=19), '“10 × 6 ÷ 2 = 30. The area is **30 square cm**.”')],
        ('A right triangle has a base of 8 cm and a height of 6 cm. Area?', '24 square cm', '12'), use='a paper rectangle to cut in half')], short='10 cm and 6 cm'),
    Q('5 × 4 ÷ 2 = 10 square cm', '10', [
    W('9', 'Added the 2 sides', 'Added: **5 + 4 = 9**. Area counts squares, so we multiply and then halve.', 'Multiply, then halve: 5 × 4 ÷ 2.', [
        S('Fill the rectangle', A(4, 5, sq=1, lb=['4', '5']), '“4 rows of 5 squares. 4 × 5 = **20**”'),
        S('Cut it in half', HR(5, 4, 0, box=True, k=30), '“The triangle is **half** of the 20 squares.”'),
        S('Halve it', E('5 × 4 = 20', '20 ÷ 2 = **10**'), '“The area is **10 square cm**.”')],
        ('A right triangle has a base of 6 cm and a height of 4 cm. Area?', '12 square cm', '10'), use=SQP)], short='5 cm and 4 cm')]

D['g5-area-of-a-triangle-counting-squares'] = [Q('20 full squares and 10 halves = 25 square cm', '25', [
    W('30', 'Counted halves as full', 'Counted every piece as 1: **20 + 10 = 30**. 2 halves make 1 full square.', '10 halves make 5 full squares.', [
        S('Count the full squares', GT('full'), '“Count only the full squares. **20**”'),
        S('Count the halves', GT('half'), '“10 halves. 2 halves make 1 square, so 10 halves make **5** squares.”'),
        S('Add them', SQ('bbbbbbbbbb', 'bbbbbbbbbb', 'yyyyy     '), '“20 full squares and 5 more. The area is **25 square cm**.”')],
        ('A triangle has 12 full squares and 8 half squares. Find the area.', '16 square cm', '20'), use='squared paper and scissors'),
    W('20', 'Counted only full squares', 'Counted the 20 full squares and left out the halves. The halves are inside the triangle too.', 'Add the halves: 20 + 5.', [
        S('Shade the triangle', GT(''), '“Is every part of the triangle in a full square?” (No)'),
        S('Look at the edge', GT('half'), '“These 10 halves are part of the area too. 10 halves make **5** squares.”'),
        S('Add them', SQ('bbbbbbbbbb', 'bbbbbbbbbb', 'yyyyy     '), '“20 + 5 = 25. The area is **25 square cm**.”')],
        ('A triangle has 6 full squares and 6 half squares. Find the area.', '9 square cm', '6'), use='squared paper and scissors'),
    W('50', 'Found the rectangle', 'Did **10 × 5 = 50**. That is the rectangle round the triangle. The triangle is half of it.', 'The triangle is half of 50.', [
        S('Draw the rectangle', GT('box'), '“The red rectangle has 5 rows of 10. That is **50** squares.”'),
        S('Compare inside and outside', TB(['inside the triangle', '25'], ['outside', '25'], ['rectangle', '50'], z=25, hi=[(0, None)]), '“The outside parts fit on the triangle. It is **half**.”'),
        S('Halve it', E('50 ÷ 2 = **25**'), '“Half of 50 is 25. The area is **25 square cm**.”')],
        ('Draw a triangle 6 squares long and 4 squares tall. Find the area.', '12 square cm', '24'), use='squared paper')])]

D['g5-area-of-any-triangle'] = [Q('8 × 6 ÷ 2 = 24 square cm', '24', [
    W('48', 'Forgot to halve', 'Did only **8 × 6 = 48**. That is the area of the whole rectangle.', 'The triangle is half: 48 ÷ 2.', [
        S('Find base and height', HR(8, 6, 4.4, slant='7 cm', k=21), '“The base is 8 cm. The height goes straight up: 6 cm.”'),
        S('Draw the rectangle', HR(8, 6, 4.4, box=True, k=21), HALF),
        S('Halve it', E('8 × 6 = 48', '48 ÷ 2 = **24**'), '“Half of 48 is 24. The area is **24 square cm**.”')],
        ('A triangle has a base of 9 cm and a height of 4 cm. Area?', '18 square cm', '36'), use='a paper rectangle to cut'),
    W('28', 'Used the slanted side', 'Used 7 cm, the slanted side: 8 × 7 = 56 and **56 ÷ 2 = 28**. The height is 6 cm.', 'Use the height with the square corner: 6.', [
        S('Look for the square corner', HR(8, 6, 4.4, slant='7 cm', k=21), '“Which line makes a **square corner** with the base? The 6 cm line.”'),
        S('Draw the rectangle', HR(8, 6, 4.4, box=True, k=21), '“The rectangle is 8 by **6**. We do not need the 7.”'),
        S('Multiply and halve', E('8 × 6 = 48', '48 ÷ 2 = **24**'), '“The area is **24 square cm**.”')],
        ('A triangle: base 10 cm, height 4 cm, slanted side 5 cm. Area?', '20 square cm', '25'), use='the corner of a sheet of paper')], short='8 cm and 6 cm'),
    Q('5 × 4 ÷ 2 = 10 square cm', '10', [
    W('4.5', 'Added, then halved', 'Added the sides and halved: 5 + 4 = 9 and **9 ÷ 2 = 4.5**. Area needs multiplying.', 'Multiply first: 5 × 4. Then halve.', [
        S('Fill the rectangle', A(4, 5, sq=1, lb=['4', '5']), '“4 rows of 5 squares. Do we add or multiply? **Multiply**. 20 squares”'),
        S('Draw the triangle', HR(5, 4, 2, box=True, k=30), HALF),
        S('Halve it', E('5 × 4 = 20', '20 ÷ 2 = **10**'), '“The area is **10 square cm**.”')],
        ('A triangle has a base of 6 cm and a height of 5 cm. Area?', '15 square cm', '5.5'), use=SQP)], short='5 cm and 4 cm')]

D['g5-calculate-angles'] = [Q('58° + a = 180° on a straight line, so a = 122°', '122°', [
    W('32°', 'Used 90°', 'Took from a right angle: **90 − 58 = 32**. Here the 2 angles are on a straight line, 180°.', 'A straight line is 180°, not 90°.', [
        S('Look at angle a', LIN(58, '58°', 'a'), '“Is a smaller or greater than a right angle?” (Greater) “So it is not 32°.”'),
        S('Count the right angles', AP(90, 90, w=['90°', '90°']), '“A straight line is **2** right angles. 90 + 90 = 180”'),
        S('Take from 180', AP(58, 122, w=['58°', '122°']), '“180 − 58 = 122. **a = 122°**”')],
        ('Two angles make a straight line. One is 47°. Find the other.', '133°', '43°'), use='the corner of a sheet of paper'),
    W('302°', 'Used 360°', 'Took from a full turn: **360 − 58 = 302**. A straight line is half a turn, 180°.', 'A straight line is half a turn: 180°.', [
        S('Compare', MM((AP(180, w=['180°']), 'line'), (AP(180, 180, w=['', '']), 'all round: 360°')), '“Our angles are on a line, not all the way round. **180°**”'),
        S('Fill the straight line', AP(58, 122, w=['58°', 'a']), '“58° and a fill the line. Together they are 180°.”'),
        S('Find a', LIN(58, '58°', '122°'), '“180 − 58 = 122. **a = 122°**”')],
        ('Two angles make a straight line. One is 65°. Find the other.', '115°', '295°'), use='a folded strip of paper'),
    W('132°', 'Forgot the exchange', 'Exchanged 1 ten to do 10 − 8 = 2, but still used 8 tens: 8 − 5 = 3. There are only 7 tens left.', '1 ten is gone. 8 tens are now 7 tens.', cross_out(180, 58, 1),
        ('Two angles make a straight line. One is 36°. Find the other.', '144°', '154°'), use=BLOCKS)])]

D['g5-circles'] = [Q('Radius 9 cm, so diameter 18 cm', '18', [
    W('4.5', 'Halved the radius', 'Halved: **9 ÷ 2 = 4.5**. The diameter is longer than the radius, so we double.', 'The diameter is 2 radii. Double 9.', [
        S('Trace the radius', CIR(r='9 cm'), '“From the center to the edge. This is the **radius**.”'),
        S('Go all the way across', CIR(two=('9', '9')), '“Edge to edge through the center is 2 radii. 9 and 9.”'),
        S('Double it', CIR(d='18 cm'), '“9 + 9 = 18. The diameter is **18 cm**.”')],
        ('The radius of a circle is 6 cm. Find the diameter.', '12 cm', '3 cm'), use='a paper circle to fold')], short='The diameter'),
    Q('Diameter 7 m, so radius 3.5 m', '3.5', [
    W('14', 'Doubled the diameter', 'Doubled: **7 × 2 = 14**. The radius is shorter than the diameter, so we halve.', 'The radius is half. Do 7 ÷ 2.', [
        S('Trace the diameter', CIR(d='7 m'), '“Edge to edge through the center. This is the **diameter**, 7 m.”'),
        S('Fold it in half', CIR(two=('?', '?')), '“The center cuts it into 2 equal parts. 1 part is the **radius**.”'),
        S('Halve it', CIR(two=('3.5', '3.5')), '“7 ÷ 2 = 3.5. The radius is **3.5 m**.”')],
        ('The diameter of a circle is 10 m. Find the radius.', '5 m', '20 m'), use='a paper circle to fold'),
    W('3', 'Left out the half', 'Knew to halve, but dropped the 1 left over: 2 × 3 = 6, and 1 m is still there.', 'Share the last 1 m too: 0.5 and 0.5.', [
        S('Share 7 m in 2', BM([(3, '3', 'b'), (3, '3', 'y'), (1, '1', 'o')], top='7 m'), '“3 and 3 make 6. **1 m** is left.”'),
        S('Cut the last 1 m', BM([(3, '3', 'b'), (.5, '', 'b'), (.5, '', 'y'), (3, '3', 'y')], top='7 m'), '“Half of 1 m is 0.5 m. Each side gets **0.5** more.”'),
        S('Write the radius', CIR(two=('3.5', '3.5')), '“3 + 0.5 = 3.5. The radius is **3.5 m**.”')],
        ('The diameter of a circle is 9 m. Find the radius.', '4.5 m', '4 m'), use='a paper strip to fold')], short='The radius')]


# ================================================================ factors and multiples
def pairs_table(n, up, hi=None): return TB(*[[a, '×', n // a] for a in up], z=27, **({'hi': [(hi, None)]} if hi is not None else {}))
D['g5-common-factors'] = [Q('Factors of 24: 1, 2, 3, 4, 6, 8, 12, 24', '1, 2, 3, 4, 6, 8, 12, 24', [
    W('Missed 3 and 8', 'Skipped a number', 'Wrote 1, 2, 4, 6, 12, 24. Did not try 3, so the pair **3 × 8 = 24** is missing.', 'Try 1, 2, 3, 4 ... in order.', [
        S('Try 3', A(3, 8, lb=1), '“Can 24 counters make 3 equal rows? **Yes**, 3 rows of 8.”'),
        S('Write pairs in order', pairs_table(24, (1, 2, 3, 4), 2), '“Try 1, 2, 3, 4. Do not skip. **3 × 8** is a pair too.”'),
        S('Write the list', E('1, 2, **3**, 4, 6, **8**, 12, 24'), '“5 does not work, and 6 is on the list already. **8 factors**”')],
        ('List all the factors of 18.', '1, 2, 3, 6, 9, 18', '1, 2, 9, 18'), use='24 counters'),
    W('24, 48, 72', 'Wrote multiples', 'Counted by 24. Those are multiples of 24. Factors are the numbers that multiply to make 24.', 'Factors make 24. Multiples come from 24.', [
        S('Make rows with 24', A(4, 6, lb=1), '“4 rows of 6 make 24. So 4 and 6 are **factors** of 24.”'),
        S('Say the 2 words', TB(['Factors', 'go into 24'], ['Multiples', '24, 48, 72 ...'], z=24, hi=[(0, None)]), '“Factors are 24 or smaller. We want the **factors**.”'),
        S('Find all the pairs', pairs_table(24, (1, 2, 3, 4)), '“The factors are **1, 2, 3, 4, 6, 8, 12 and 24**.”')],
        ('List all the factors of 18.', '1, 2, 3, 6, 9, 18', '18, 36, 54'), use='24 counters')], short='Factors of 24'),
    Q('Common factors of 24 and 30: 1, 2, 3, 6', '1, 2, 3, 6', [
    W('6', 'Wrote only the greatest', '6 is the greatest common factor. The question asks for **all** the common factors.', 'Circle every number that is on both lists.', [
        S('Write both lists', TB(['24', '1, 2, 3, 4, 6, 8, 12, 24'], ['30', '1, 2, 3, 5, 6, 10, 15, 30']), '“Common means it is on **both** lists.”'),
        S('Check each small number', TB(['', '1', '2', '3', '4', '5', '6'], ['24', '✓', '✓', '✓', '✓', '', '✓'], ['30', '✓', '✓', '✓', '', '✓', '✓'], h=1, z=27, hi=[(None, 1), (None, 2), (None, 3), (None, 6)]), '“Which numbers have 2 checks? Not only 6. **1, 2 and 3** too.”'),
        S('Write them all', E('**1, 2, 3, 6**'), '“The common factors are **1, 2, 3 and 6**.”')],
        ('What are the common factors of 12 and 18?', '1, 2, 3, 6', '6'), use='2 lists on paper')], short='24 and 30')]

D['g5-common-multiples'] = [Q('Common multiples of 4 and 8: 8, 16, 24', '8, 16, 24', [
    W('1, 2, 4', 'Wrote common factors', 'Wrote the numbers that go into 4 and 8. Multiples are what we say when we count by 4 and by 8.', 'Multiples: count by 4 and count by 8.', [
        S('Count by 4 and by 8', TB(['by 4', '4', '8', '12', '16', '20', '24'], ['by 8', '8', '16', '24', '', '', ''], z=25), '“Count by 4. Then count by 8. These are **multiples**.”'),
        S('Jump on 2 lines', JMP(4, 8, 24, (8, 16, 24)), '“Where do both lines land? **8, 16, 24**”'),
        S('Write them', E('**8, 16, 24**'), '“The first three common multiples are **8, 16 and 24**.”')],
        ('Find the first three common multiples of 3 and 6.', '6, 12, 18', '1, 3'), use='a number line')], short='4 and 8'),
    Q('Every 4 days and every 6 days: together in 12 days', '12 days', [
    W('24', 'Multiplied the numbers', 'Did **4 × 6 = 24**. On day 24 they do play together, but not for the first time.', 'List both. Find the first number on both.', [
        S('Jump by 4 and by 6', JMP(4, 6, 24, (12, 24)), '“Nia is on the top line. Khadija is on the other line.”'),
        S('Find the first match', TB(['by 4', '4', '8', '12', '16', '20', '24'], ['by 6', '6', '12', '18', '24', '', ''], z=25, hi=[(0, 3), (1, 2)]), '“12 and 24 are on both lists. Which comes **first**?”'),
        S('Answer the question', JMP(4, 6, 12, (12,)), '“Both land on 12. They play together in **12 days**.”')],
        ('One bell rings every 6 min, one every 8 min. Both ring now. When next?', 'in 24 min', 'in 48 min'), use='a number line'),
    W('10', 'Added the numbers', 'Added: **4 + 6 = 10**. Nia plays on days 4, 8 and 12. Day 10 is not one of them.', 'Count by 4 and by 6. Do not add.', [
        S('Check day 10', HC(1, 12, c=6, hi=[4, 8, 12]), '“The yellow days are Nia’s days. Does Nia play on day 10?” (No)'),
        S('Find Khadija’s days', HC(1, 12, c=6, hi=[6, 12]), '“Now the yellow days are Khadija’s days. **6 and 12**”'),
        S('Find the same day', JMP(4, 6, 12, (12,)), '“12 is a day for both. They play together in **12 days**.”')],
        ('Bus A comes every 3 days, bus B every 5 days. Both come today. When next?', 'in 15 days', 'in 8 days'), use='a calendar')], short='The 2 players')]

D['g5-factors'] = [Q('Factors of 32: 1, 2, 4, 8, 16, 32', '1, 2, 4, 8, 16, 32', [
    W('Missed 4 and 8', 'Stopped too soon', 'Wrote 1, 2, 16, 32. Stopped after 2 × 16, so the pair **4 × 8 = 32** is missing.', 'Go on: try 3, 4, 5.', [
        S('Try 4', A(4, 8, lb=1), '“Can 32 counters make 4 equal rows? **Yes**, 4 rows of 8.”'),
        S('Write pairs in order', TB(['1', '× 32', 'yes'], ['2', '× 16', 'yes'], ['3', '', 'no'], ['4', '× 8', 'yes'], z=26, hi=[(3, None)]), '“3 does not work. Do not stop there. Try **4**.”'),
        S('Write the list', E('1, 2, **4, 8**, 16, 32'), '“5, 6 and 7 do not work. 8 is on the list. **6 factors**”')],
        ('List all the factors of 28.', '1, 2, 4, 7, 14, 28', '1, 2, 14, 28'), use='32 counters'),
    W('2, 4, 8, 16', 'Left out 1 and 32', 'Forgot the pair **1 × 32 = 32**. 1 and the number itself are always factors.', 'Start with 1 × 32.', [
        S('Make 1 row', BM([(32, '32', 'b')], l=['1 row']), '“32 counters in 1 row: 1 × 32. So 1 and 32 are **factors**.”'),
        S('Start the pairs at 1', pairs_table(32, (1, 2, 4), 0), '“Always start with **1 × the number**.”'),
        S('Write the list', E('**1**, 2, 4, 8, 16, **32**'), '“1 and 32 go at the 2 ends. **6 factors**”')],
        ('List all the factors of 10.', '1, 2, 5, 10', '2, 5'), use='32 counters')], short='Factors of 32'),
    Q('Is 0.5 a factor of 11? No', 'No', [
    W('Yes', 'Used a decimal', 'Knew that **0.5 × 22 = 11**. That is true, but factors are whole numbers.', 'Factors are whole numbers only.', [
        S('Try to make rows', OB((11, 'c', 'b')), '“11 counters. Can we make a row of half a counter?” (No) “We use **whole** counters.”'),
        S('Sort the numbers', TB(['whole numbers', '1, 11, 3'], ['not whole', '0.5, 1.2'], z=25, hi=[(0, None)]), '“Only a whole number can be a factor. Is 0.5 whole?” (No)'),
        S('Write the factors of 11', A(1, 11, lb=1), '“1 × 11 = 11. The factors are 1 and 11. The answer is **No**.”')],
        ('Is 0.5 a factor of 7?', 'No', 'Yes'), use=CNT)], short='0.5 and 11')]


# ================================================================ fractions, decimals, percent
def ft(rows, hi): return FR(*rows)
D['g5-compare-and-order-denominator'] = [Q('3/5 = 9/15, 2/3 = 10/15, so 3/5 < 2/3', '3/5 < 2/3', [
    W('>', 'Compared only the tops', 'Looked at the tops: 3 is greater than 2. But fifths are smaller pieces than thirds.', 'Make the same bottom number first: 15.', [
        S('Draw both', FR((3, 5, '3/5'), (2, 3, '2/3', 'y')), '“Same size bars. The pieces are different. Which is longer?”'),
        S('Cut both into 15', FR((9, 15, '9/15'), (10, 15, '10/15', 'y')), '“3/5 = 9/15 and 2/3 = 10/15. Now the pieces are the **same size**.”'),
        S('Compare', E('9/15 < 10/15', '3/5 **<** 2/3'), '“9 pieces is less than 10 pieces. 3/5 is **less than** 2/3.”')],
        ('Write < or >: 3/7 or 1/2. Which sign goes between them?', '<', '>'), use=STRIP),
    W('3/15 and 2/15', 'Changed only the bottoms', 'Wrote 15 at the bottom but kept the tops, 3 and 2. That makes the fractions much smaller.', 'Multiply the top and the bottom.', [
        S('See what changed', FR((3, 5, '3/5'), (3, 15, '3/15', 'r')), '“Are these the same length?” (No) “The top must change too.”'),
        S('Cut each fifth into 3', FR((3, 5, '3/5'), (9, 15, '9/15')), '“5 × 3 = 15, so 3 × 3 = 9. 3/5 = **9/15**”'),
        S('Do the same for 2/3', FR((9, 15, '3/5'), (10, 15, '2/3', 'y')), '“3 × 5 = 15 and 2 × 5 = 10. 9/15 < 10/15, so **3/5 < 2/3**.”')],
        ('Change 2/5 to fifteenths.', '6/15', '2/15'), use=STRIP)], short='3/5 and 2/3'),
    Q('Same denominator: greater numerator is greater. True', 'True', [
    W('False', 'Mixed up 2 rules', 'Used “a greater number makes a smaller fraction”. That is for the bottom number, not the top.', 'Same size pieces: more pieces is more.', [
        S('Draw 2/5 and 3/5', FR((2, 5, '2/5'), (3, 5, '3/5', 'y')), '“The bottom numbers are the same, so the pieces are the **same size**.”'),
        S('Try another pair', FR((3, 8, '3/8'), (7, 8, '7/8', 'y')), '“3 pieces or 7 pieces: which is more? **7 pieces**”'),
        S('Say the rule', TB(['same bottom'], ['more pieces'], ['greater fraction'], z=28, hi=[(2, None)]), '“3/5 > 2/5 and 7/8 > 3/8. The answer is **True**.”')],
        ('True or false? 5/8 is greater than 3/8.', 'True', 'False'), use=STRIP)], short='True or false')]

D['g5-compare-and-order-numerator'] = [Q('4/7 < 4/5 and 3/10 > 3/11', '< and >', [
    W('Wrote = both times', 'Looked only at the tops', 'Saw 4 and 4, then 3 and 3, and wrote “equal”. But the pieces are not the same size.', 'Same number of pieces, different size.', [
        S('Draw 4/7 and 4/5', FR((4, 7, '4/7'), (4, 5, '4/5', 'y')), '“4 pieces in each. Are they the same length?” (No)'),
        S('Look at 1 piece', FR((1, 7, '1/7'), (1, 5, '1/5', 'y')), '“Cut a bar into 7 or into 5. When are the pieces **smaller**? 7”'),
        S('Write both signs', FR((3, 10, '3/10'), (3, 11, '3/11', 'y')), '“4/7 **<** 4/5. And tenths are bigger than elevenths: 3/10 **>** 3/11.”')],
        ('Write <, > or =: 5/9 or 5/6. Which sign goes between them?', '<', '='), use=STRIP),
    W('Swapped the signs', 'Mixed up < and >', 'Knew that 4/5 is greater, but read < and > the wrong way. The open side goes to the greater number.', 'The open side is next to the greater one.', [
        S('Draw 4/7 and 4/5', FR((4, 7, '4/7'), (4, 5, '4/5', 'y')), '“Which is greater? **4/5**”'),
        S('Try with whole numbers', E('2 **<** 9', '9 **>** 2'), '“Where is the open, wide side? Next to the **greater** number.”'),
        S('Write the signs', E('4/7 **<** 4/5', '3/10 **>** 3/11'), '“Open side to 4/5. Open side to 3/10.”')],
        ('Write < or >: 5/9 or 5/6. Which sign goes between them?', '<', '>'), use=STRIP)], short='The signs'),
    Q('Smallest to greatest: 3/11, 3/8, 3/5', '3/11, 3/8, 3/5', [
    W('3/5, 3/8, 3/11', 'Ordered the bottom numbers', 'Thought 11 is greater, so 3/11 is greater. (Or put the greatest first.) More pieces means smaller pieces.', 'A greater bottom number means smaller pieces.', [
        S('Cut 3 bars', FR((1, 5, '1/5'), (1, 8, '1/8', 'y'), (1, 11, '1/11', 'g')), '“11 people share 1 bar. Is each piece big or small? **Small**”'),
        S('Take 3 pieces of each', FR((3, 5, '3/5'), (3, 8, '3/8', 'y'), (3, 11, '3/11', 'g')), '“3 pieces each time. Which is the shortest? **3/11**”'),
        S('Put them in order', FR((3, 11, '3/11', 'g'), (3, 8, '3/8', 'y'), (3, 5, '3/5')), '“Smallest first: **3/11, 3/8, 3/5**.”')],
        ('Order 2/3, 2/9 and 2/5 from smallest to greatest.', '2/9, 2/5, 2/3', '2/3, 2/5, 2/9'), use=STRIP)], short='The order')]

D['g5-equivalent-fractions-and-simplifying'] = [Q('9/12 = 3/4', '3/4', [
    W('3/12', 'Divided only the top', 'Did 9 ÷ 3 = 3 but left the 12. That is a smaller fraction.', 'Divide the top and the bottom by 3.', [
        S('Compare', FR((9, 12, '9/12'), (3, 12, '3/12', 'r')), '“Are these the same length?” (No) “So 3/12 is not equal to 9/12.”'),
        S('Make groups of 3', FR((9, 12, '9/12'), (3, 4, '3/4', 'y')), '“3 small pieces make 1 big piece. 9 ÷ 3 = 3 **and** 12 ÷ 3 = 4.”'),
        S('Write it', TB(['9', '÷ 3', '3'], ['12', '÷ 3', '4'], z=32, hi=[(None, 1)]), '“Both ÷ 3. **9/12 = 3/4**”')],
        ('Simplify 6/8.', '3/4', '3/8'), use=STRIP),
    W('6/9', 'Subtracted 3', 'Took 3 from both: 9 − 3 = 6 and 12 − 3 = 9. That is a new, smaller fraction.', 'Divide by 3. Do not subtract 3.', [
        S('Compare', FR((9, 12, '9/12'), (6, 9, '6/9', 'r')), '“Are these the same length?” (No) “Subtracting changed it.”'),
        S('Find a common factor', TB(['9', '1, 3, 9'], ['12', '1, 2, 3, 4, 6, 12'], z=26), '“Which number goes into both 9 and 12? **3**”'),
        S('Divide both by 3', FR((9, 12, '9/12'), (3, 4, '3/4', 'y')), '“9 ÷ 3 = 3 and 12 ÷ 3 = 4. **9/12 = 3/4**”')],
        ('Simplify 10/15.', '2/3', '5/10'), use=STRIP)], short='Simplify 9/12'),
    Q('Can 7/10 be simplified? No', 'No', [
    W('Yes', 'Used the factor 1', 'Saw 1 on both lists of factors. But dividing by 1 changes nothing.', 'We need a common factor greater than 1.', [
        S('Look at both lists', TB(['7', '1', '7', '', ''], ['10', '1', '2', '5', '10'], z=30, hi=[(None, 1)]), '“Which number is on both lists? Only **1**.”'),
        S('Divide by 1', TB(['7', '÷ 1', '7'], ['10', '÷ 1', '10'], z=32), '“7 ÷ 1 = 7 and 10 ÷ 1 = 10. Did it change?” (No)'),
        S('Look at the bar', FR((7, 10, '7/10')), '“We cannot make bigger equal pieces. The answer is **No**.”')],
        ('Can 5/8 be simplified?', 'No', 'Yes'), use='2 lists of factors')], short='7/10')]

D['g5-equivalent-fractions-decimals-and-percentages'] = [Q('36% = 0.36 = 36/100', '0.36 = 36/100', [
    W('3.6', 'Divided by 10', 'Did **36 ÷ 10 = 3.6**. Percent means out of 100, so 36% is less than 1.', '36% is 36 out of 100: 0.36.', [
        S('Shade 36%', DG((36, '36%')), '“Percent means out of **100**. 36 squares of 100.”'),
        S('Is it more than 1?', MM((DG((36, '')), '36%'), (DG((100, '')), '1 whole')), '“36% is less than 1 whole. Can it be 3.6?” (No)'),
        S('Write the decimal', TB(['Ones', 'Tenths', 'Hundredths'], ['0', '3', '6'], h=1, z=32), '“36 hundredths: **0.36 = 36/100**”')],
        ('Write 47% as a decimal.', '0.47', '4.7'), use='a hundred grid')], short='36%'),
    Q('0.6 = 60%, so 0.6 is greater than 35%', '0.6', [
    W('35%', 'Compared 35 and 6', 'Saw that 35 is greater than 6. But 0.6 is 6 tenths, and that is 60%.', 'Change 0.6 to a percent first: 60%.', [
        S('Shade both', DG((35, '35%'), (60, '0.6')), '“Each is part of 100 squares. Which has more shaded?”'),
        S('Change 0.6 to percent', TB(['0.6', '6 tenths'], ['0.60', '60 hundredths'], ['60%', '60 of 100'], z=25, hi=[(2, None)]), '“6 tenths is 60 hundredths. That is **60%**.”'),
        S('Compare', E('60% > 35%'), '“60 is greater than 35. **0.6** is greater.”')],
        ('Which is greater, 42% or 0.7?', '0.7', '42%'), use='2 hundred grids'),
    W('0.6 = 6%', 'Read 6 tenths as 6%', 'Wrote 6%, but 6% is 6 hundredths, 0.06. In 0.6 the 6 is **tenths**.', '1 tenth is 10%. So 6 tenths is 60%.', [
        S('Shade 6%', DG((6, '6%'), (60, '0.6')), '“6% is 6 squares. 0.6 is 6 **columns**.”'),
        S('Count the columns', NL(0, 1, .1, t=[(0, '0'), (.6, '60%'), (1, '100%')], j=[(i / 10, (i + 1) / 10, '') for i in range(6)]), '“Each tenth is 10%. 10, 20, 30, 40, 50, **60**.”'),
        S('Write it', E('0.6 = 0.60 = **60%**'), '“0.6 is 60%. 60% is greater than 35%, so circle **0.6**.”')],
        ('Write 0.3 as a percent.', '30%', '3%'), use='a hundred grid')], short='35% or 0.6')]

ninths = lambda **o: NL(0, 9, 1, t=[(0, '0'), (9, '1')], **o)
D['g5-equivalent-fractions-on-a-number-line'] = [Q('The point is 6/9 and 2/3', '6/9 = 2/3', [
    W('7/10 and 3/4', 'Counted the marks', 'Counted the marks, with the mark at 0. We count the **spaces**: 9 on line A and 3 on line B.', 'Count the spaces, not the marks.', [
        S('Count all the spaces', ninths(j=[(i, i + 1, str(i + 1)) for i in range(9)]), '“Jump from 0 to 1. How many spaces? **9**. So these are ninths.”'),
        S('Count to the point', ninths(j=[(i, i + 1, str(i + 1)) for i in range(6)]), '“Jump from 0 to the point. **6** jumps. The point is 6/9.”'),
        S('Do the same on line B', NL(0, 3, 1, t=[(0, '0'), (2, '2/3'), (3, '1')], j=[(0, 1, '1'), (1, 2, '2')]), '“3 spaces, 2 jumps: 2/3. Same place, so **6/9 = 2/3**.”')],
        ('Draw a line 0 to 1 in 5 equal parts. Mark the end of part 2. Name it.', '2/5', '3/6'), use='a paper number line'),
    W('6/3 and 2/1', 'Used the spaces left over', 'Put the spaces before the point over the spaces after it. The bottom number is **all** the spaces.', 'The bottom number is all the spaces: 9.', [
        S('Is it more than 1?', ninths(m=[(6, 'point', 'r')]), '“The point is before 1. Can it be 6/3, which is 2?” (No)'),
        S('Count all the spaces', FR((6, 9, '6/9'), (2, 3, '2/3', 'y')), '“6 of **9** parts. 2 of **3** parts. The bottom is all the parts.”'),
        S('Write it two ways', NL(0, 9, 1, t=[(0, '0'), (6, '6/9'), (9, '1')], m=[(6, 'point', 'r')]), '“The point is 6/9. It is also 2/3. **6/9 = 2/3**”')],
        ('Draw a line 0 to 1 in 8 equal parts. Mark the end of part 5. Name it.', '5/8', '5/3'), use='a paper number line')], short='The point'),
    Q('6/10 = 3/5', '3/5', [
    W('3/10', 'Divided only the top', 'Did 6 ÷ 2 = 3 but left the 10. That is half as much.', 'Divide the top and the bottom by 2.', [
        S('Compare', FR((6, 10, '6/10'), (3, 10, '3/10', 'r')), '“Are these the same length?” (No) “So they are not equal.”'),
        S('Make groups of 2', FR((6, 10, '6/10'), (3, 5, '3/5', 'y')), '“2 small pieces make 1 big piece. 6 ÷ 2 = 3 **and** 10 ÷ 2 = 5.”'),
        S('Write it', TB(['6', '÷ 2', '3'], ['10', '÷ 2', '5'], z=32, hi=[(None, 1)]), '“Both ÷ 2. **6/10 = 3/5**”')],
        ('Write 4/10 in its simplest form.', '2/5', '2/10'), use=STRIP)], short='Simplify 6/10')]


# ================================================================ graphs and drawing
PIE = AP(120, 150, 90, w=['red', 'blue', 'green'])
PIED = AP(120, 150, 90, w=['120°', '150°', '90°'])
D['g5-draw-pie-charts'] = [Q('360° ÷ 24 = 15° for each child', '15°', [
    W('10°', 'Divided by 36, not 24', 'Did **360 ÷ 36 = 10**. There are 24 children, so we share 360° between 24.', 'Share 360° between 24 children.', [
        S('Find the total', TB(['red', '8'], ['blue', '10'], ['green', '6'], ['Total', '24'], z=25, hi=[(3, None)]), '“How many children in all? **24**”'),
        S('Check 10°', TB(['24 × 10°', '240°', 'not full'], ['24 × 15°', '360°', 'full'], z=26, hi=[(1, None)]), '“A full circle is 360°. 24 children with 10° make only 240°.”'),
        S('Fill in the degrees', PIED, '“360 ÷ 24 = **15**. Red 8 × 15 = 120, blue 10 × 15 = 150, green 6 × 15 = 90.”')],
        ('18 children chose a pet. How many degrees is 1 child in a pie chart?', '20°', '10°'), use='a paper circle'),
    W('8°, 10°, 6°', 'Copied the children', 'Wrote the number of children as degrees. **8 + 10 + 6 = 24**, but a circle has 360°.', '1 child is 15°, not 1°.', [
        S('Add the degrees', AN((24, '24°'), (90, '90°')), '“8° + 10° + 6° is only 24°. Does it fill a circle of 360°?” (No)'),
        S('Find 1 child', TB(['children', 'degrees'], ['24', '360°'], ['1', '15°'], h=1, z=28, hi=[(2, None)]), '“360 ÷ 24 = 15. Each child gets **15°**.”'),
        S('Multiply', PIED, '“Red 8 × 15 = **120**. Blue 10 × 15 = **150**. Green 6 × 15 = **90**.”')],
        ('12 children chose a pet. 5 chose a cat. How many degrees for cats?', '150°', '5°'), use='a paper circle'),
    W('120° for each color', 'Shared by 3 colors', 'Did **360 ÷ 3 = 120**. The colors do not have the same number of children.', 'Share by the children, not by the colors.', [
        S('Compare the colors', BG(('red', 8), ('blue', 10), ('green', 6), step=2), '“Do all colors have the same number?” (No) “So the parts are not equal.”'),
        S('Find 1 child', TB(['children', 'degrees'], ['24', '360°'], ['1', '15°'], h=1, z=28, hi=[(2, None)]), '“There are 24 children. 360 ÷ 24 = **15**. Each child gets 15°.”'),
        S('Multiply', PIED, '“Red **120°**, blue **150°**, green **90°**. More children, bigger part.”')],
        ('12 children: 6 chose red, 4 blue, 2 green. How many degrees for red?', '180°', '120°'), use='a paper circle')])]

D['g5-draw-shapes-accurately'] = [Q('45° + 70° + 65° = 180°', '65', [
    W('115°', 'Stopped at the sum', 'Added the two angles, **45 + 70 = 115**, and stopped. The 3rd angle is what is left of 180°.', 'Now do 180 − 115.', [
        S('Look at the triangle', TRI(45, 70, '45°', '70°', '? ', W=200), '“We know 2 angles. We want the angle at the **top**.”'),
        S('Put the corners together', AP(45, 70, 65, w=['45°', '70°', '?']), '“45 + 70 = 115. How much is left on the straight line?”'),
        S('Take from 180', TRI(45, 70, '45°', '70°', '65°', W=200), '“180 − 115 = 65. The 3rd angle is **65°**.”')],
        ('Two angles of a triangle are 50° and 60°. Find the 3rd angle.', '70°', '110°'), use='a protractor'),
    W('75°', 'Forgot the exchange', 'Exchanged 1 ten to do 10 − 5 = 5, but still used 8 tens: 8 − 1 = 7. There are only 7 tens left.', '1 ten is gone. 8 tens are now 7 tens.', cross_out(180, 115, 1),
        ('Two angles of a triangle are 48° and 65°. Find the 3rd angle.', '67°', '77°'), use=BLOCKS)], short='The 3rd angle'),
    Q('Draw a 45° angle with a protractor', 'b) a protractor', [
    W('a) a ruler', 'Thought of lines only', 'A ruler draws straight lines and measures length. It cannot measure how wide an angle opens.', 'Ruler for length. Protractor for angles.', [
        S('Draw a line with a ruler', RL(6, (0, 5), w='5 cm'), '“The ruler measures **length** in cm.”'),
        S('Measure with a protractor', AN((45, '45°'), pro=1), '“The protractor measures **degrees**. Find 45 on it.”'),
        S('Match tool and job', TB(['5 cm line', 'ruler'], ['45° angle', 'protractor'], z=26, hi=[(1, None)]), '“We want 45 degrees, so we use **b) a protractor**.”')],
        ('Which tool measures a 120° angle: a ruler or a protractor?', 'a protractor', 'a ruler'), use='a ruler and a protractor')], short='The tool')]

D['g5-dual-bar-charts'] = [Q('School lunch on Thursday: 15 children', '15', [
    W('14 or 16', 'Read the nearest number', 'Read a number on the side, 14 or 16. The bar stops at the line **between** them.', 'The line between 14 and 16 is 15.', [
        S('Find the bar', DB(only=('Thu',)), '“Thursday. School lunch is the **blue** bar.”'),
        S('Look between 14 and 16', NL(12, 16, 1, t=[(12, '12'), (14, '14'), (16, '16')], m=[(15, '?', 'r')]), '“The numbers go up by 2. The small lines go up by 1. Halfway is **15**.”'),
        S('Go across from the top', DB('Thu', 0), '“From the top of the bar go straight across. **15** children.”')],
        ('Same graph: how many had school lunch on Tuesday?', '13', '12 or 14'), use='a ruler'),
    W('5', 'Read the other bar', 'Read the orange bar for Thursday. That is home lunch. The question asks for school lunch.', 'Look at the key first. School is blue.', [
        S('Read the key', TB(['blue', 'School lunch'], ['orange', 'Home lunch'], z=26, hi=[(0, None)]), '“Home lunch is orange. School lunch is **blue**.”'),
        S('Find both bars', DB(only=('Thu',)), '“Two bars for Thursday. Which one do we want? The **blue** one.”'),
        S('Read the blue bar', DB('Thu', 0), '“Go across from the top. School lunch on Thursday is **15**.”')],
        ('Same graph: how many had home lunch on Monday?', '11', '9'), show=2, use='a ruler'),
    W('20', 'Added both bars', 'Added school lunch and home lunch: **15 + 5 = 20**. The question asks only for school lunch.', 'Read 1 bar only: school lunch.', [
        S('Circle the words', E('((school lunch))', '((Thursday))'), '“What do we count? Only **school lunch**, only on Thursday.”'),
        S('Find 1 bar', DB(only=('Thu',)), '“Cover the orange bar with your finger. We read **1** bar.”'),
        S('Read it', DB('Thu', 0), '“The blue bar stops at 15. **15** children.”')],
        ('Same graph: how many had home lunch on Sunday?', '8', '20'), show=2, use='a ruler')])]


# ================================================================ algebra
D['g5-find-pairs-of-values'] = [Q('a + b = 8: b is 8, 7, 6, 5, 4, 3, 2, 1, 0', '8, 7, 6, 5, 4, 3, 2, 1, 0', [
    W('Missed 0 and 8', 'Started at 1', 'Started with a = 1 and b = 7. But a can be 0: **0 + 8 = 8**.', 'Start with 0: 0 and 8.', [
        S('Start with 0', OB((8, 'c', 'y')), '“a has 0 counters. b has all **8**. 0 + 8 = 8”'),
        S('Move 1 counter each time', MM((OB((0, 'c', 'b'), (8, 'c', 'y')), '0 + 8'), (OB((1, 'c', 'b'), (7, 'c', 'y')), '1 + 7'), v=1), '“Move 1 from b to a. Now a is 1 and b is 7.”'),
        S('Fill in the table', TB(['a', *range(9)], ['b', *range(8, -1, -1)], z=26, hi=[(None, 1)]), '“b goes **8, 7, 6, 5, 4, 3, 2, 1, 0**.”')],
        ('a + b = 5. How many pairs of whole numbers are there?', '6 pairs', '5 pairs'), use='8 counters'),
    W('8, 9, 10', 'Added 8 to a', 'Did **0 + 8 = 8**, then **1 + 8 = 9**, then **2 + 8 = 10**. But 8 is the total of a and b.', '8 is the whole. a and b are the parts.', [
        S('Show the whole', PW(8, 2, '?'), '“8 is the total. Can b be greater than 8?” (No)'),
        S('Keep 8 counters', OB((8, 'c', 'b', '', 2)), '“a is 2. Take 2 from the 8. What is left is b: **6**.”'),
        S('Fill in the table', TB(['a', *range(9)], ['b', *range(8, -1, -1)], z=26, hi=[(None, 3)]), '“a goes up 1, b goes **down 1**: 8, 7, 6, 5, 4, 3, 2, 1, 0.”')],
        ('a + b = 6. a is 2. What is b?', '4', '8'), use='8 counters')], short='a + b = 8'),
    Q('ab = 24: 1 × 24, 2 × 12, 3 × 8', '1 × 24, 2 × 12, 3 × 8', [
    W('20 and 4', 'Added to make 24', 'Found **20 + 4 = 24**. But ab means a × b.', 'ab means a × b. Multiply to make 24.', [
        S('Read ab', E('ab = a **×** b'), '“Two letters side by side means **times**.”'),
        S('Make equal rows', A(3, 8, lb=['a', 'b']), '“24 counters in 3 equal rows of 8. 3 × 8 = 24”'),
        S('Write 3 pairs', pairs_table(24, (1, 2, 3)), '“**1 × 24, 2 × 12, 3 × 8**. 4 × 6 is right too.”')],
        ('ab = 18. Write 1 pair.', '3 and 6, or 2 and 9', '10 and 8'), use='24 counters')], short='ab = 24')]

D['g5-form-equations'] = [Q('5 bars of b make 35: 5b = 35', '5b = 35', [
    W('b + 5 = 35', 'Added 5', 'Wrote 5 more than b. The picture has **5 groups of b**, so it is 5 × b.', 'Count the b’s: 5 of them. 5b.', [
        S('Count the b’s', BM([(35, '35', 'l')], [(7, 'b', 'b')] * 5), '“How many parts say b? **5** parts.”'),
        S('Draw b + 5', BM([(7, 'b', 'b'), (5, '5', 'y')]), '“This is b + 5: one b and 5 more. Is it our picture?” (No)'),
        S('Write the equation', E('b + b + b + b + b = 35', '**5b = 35**'), '“5 groups of b is 5 × b. We write **5b = 35**.”')],
        ('A bar of 24 is cut into 3 equal parts. Each part is p. Equation?', '3p = 24', 'p + 3 = 24'), show=0, use='strips of paper')], short='The bar model'),
    Q('4 times m, add 3, makes 23: 4m + 3 = 23', '4m + 3 = 23', [
    W('4(m + 3) = 23', 'Added 3 before × 4', 'Added 3 first, then multiplied all of it by 4. The story says: multiply first, then add 3.', 'Follow the story: × 4, then + 3.', [
        S('Tell the story in order', TB(['1', 'number', 'm'], ['2', '× 4', '4m'], ['3', '+ 3', '4m + 3'], z=26, hi=[(None, 2)]), '“First × 4. **Then** + 3.”'),
        S('Draw it', BM([(5, 'm', 'b')] * 4 + [(3, '3', 'y')], top='23'), '“4 groups of m and only **one** 3.”'),
        S('Write the equation', E('**4m + 3 = 23**'), '“4 times m, add 3, is 23. **4m + 3 = 23**”')],
        ('I multiply n by 5. I add 2. The answer is 17. Write the equation.', '5n + 2 = 17', '5(n + 2) = 17'), use='strips of paper'),
    W('7m = 23', 'Put 4 and 3 together', 'Added 4 and 3 to make 7m. But 4 counts the m’s and 3 is 3 ones. They are different things.', '4m and 3 are different. Keep them apart.', [
        S('Draw 4m', BM([(5, 'm', 'b')] * 4), '“This is 4m: **4** bars of m.”'),
        S('Add 3 ones', BM([(5, 'm', 'b')] * 4 + [(3, '3', 'y')], top='23'), '“We add 3 ones, not 3 more m’s. How many m’s? Still **4**.”'),
        S('Write the equation', E('**4m + 3 = 23**'), '“4m and 3 more is 23. **4m + 3 = 23**”')],
        ('I multiply p by 6. I add 4. The answer is 22. Write the equation.', '6p + 4 = 22', '10p = 22'), use='strips of paper')], short='The number story')]

D['g5-form-expressions'] = [Q('5 more than y = y + 5, double y = 2y', 'y + 5 and 2y', [
    W('5y', 'Multiplied by 5', 'Wrote 5 times y for “5 more than y”. “More than” means add.', '“5 more than” means + 5.', [
        S('Try with y = 10', BM([(10, '10', 'b'), (5, '5', 'y')]), '“5 more than 10 is 15. Did we add or multiply? **Add**”'),
        S('Compare the 2 pictures', BM([(8, 'y', 'b')] * 5, [(8, 'y', 'b'), (5, '5', 'y')], l=['5y', 'y + 5']), '“5y is 5 bars of y. We want **1** bar of y and 5 more.”'),
        S('Write it', E('**y + 5**'), '“5 more than y is **y + 5**. Double y is **2y**.”')],
        ('Write as an expression: 4 more than n.', 'n + 4', '4n'), use='strips of paper'),
    W('y + 2', 'Added 2 to double', 'Wrote 2 more than y for “double y”. Double means 2 times.', 'Double means 2 of them: 2y.', [
        S('Try with y = 10', OB((10, 'c', 'b'), (10, 'c', 'y')), '“Double 10 is 20. That is **2 times** 10, not 2 more.”'),
        S('Draw double y', BM([(8, 'y', 'b'), (8, 'y', 'b')], [(8, 'y', 'b'), (2, '2', 'y')], l=['2y', 'y + 2']), '“Double y is 2 bars of y. y + 2 is much shorter.”'),
        S('Write it', E('y + y = **2y**'), '“Double y is **2y**. 5 more than y is **y + 5**.”')],
        ('Write as an expression: double p.', '2p', 'p + 2'), use='strips of paper')], short='y + 5 and 2y'),
    Q('3a + 2 + a + a = 5a + 2', '5a + 2', [
    W('7a', 'Added the 2 to the a’s', 'Counted 3 + 2 + 1 + 1 = 7 and wrote 7a. But the 2 is 2 ones, not 2 a’s.', 'Count the a’s. Keep the 2 apart.', [
        S('Draw it', BM([(4, 'a', 'b')] * 3 + [(2, '2', 'y')] + [(4, 'a', 'b')] * 2), '“3a, then 2, then a, then a. Which part is not an a?”'),
        S('Put the a’s together', BM([(4, 'a', 'b')] * 5 + [(2, '2', 'y')]), '“How many a’s? 3 + 1 + 1 = **5**. The 2 stays alone.”'),
        S('Write it', E('**5a + 2**'), '“5 a’s and 2 ones. The answer is **5a + 2**.”')],
        ('Simplify 2b + 3 + b.', '3b + 3', '6b'), use='strips of paper')], short='Simplify')]

D['g5-formulae'] = [Q('QR 3 to start, QR 2 for each km: c = 2k + 3', 'c = 2k + 3', [
    W('c = 3k + 2', 'Swapped the 2 and the 3', 'Used QR 3 for each km. But we pay the QR 3 only **one time**. The QR 2 is for each km.', '“For each km” goes with k: 2k.', [
        S('Pay for 1 km and 2 km', TB(['km', 'cost'], ['1', '2 + 3 = 5'], ['2', '4 + 3 = 7'], ['3', '6 + 3 = 9'], h=1, z=25), '“What changes when we go further? The **QR 2 for each km**.”'),
        S('Draw 3 km', BM([(3, '3', 'y'), (2, '2', 'b'), (2, '2', 'b'), (2, '2', 'b')], top='3 km costs QR 9'), '“One 3 at the start. Then a 2 for **each** km.”'),
        S('Write the formula', TB(['QR 2 for each km', '2k'], ['QR 3 one time', '+ 3'], z=25), '“2 times k, add 3. **c = 2k + 3**”')],
        ('A bike costs QR 10, then QR 4 for each hour (h). Formula for c?', 'c = 4h + 10', 'c = 10h + 4'), use='play money')], short='The taxi'),
    Q('c = 9h + 3 and h = 5, so c = 48', '48', [
    W('72', 'Added before multiplying', 'Did 5 + 3 = 8 first, then **9 × 8 = 72**. Multiply comes before add.', '9h first: 9 × 5. Then + 3.', [
        S('Read 9h', E('((9h)) + 3', '((9 × 5)) + 3'), '“9h means 9 × h. The 9 goes with the **h** only.”'),
        S('Draw it', BM([(5, '5', 'b')] * 9 + [(3, '3', 'y')], top='?'), '“9 groups of 5, and **one** 3.”'),
        S('Multiply, then add', E('9 × 5 = 45', '45 + 3 = **48**'), '“Multiply first, then add 3. **c = 48**”')],
        ('c = 6h + 2. Find c when h = 4.', '26', '36'), use=CNT),
    W('98', 'Put 5 next to the 9', 'Put 5 in place of h and read 9h as 95: **95 + 3 = 98**. But 9h means 9 × h.', '9h is 9 times h, not 95.', [
        S('Say what 9h means', TB(['9h', '9 × h'], ['h = 5', '9 × 5'], z=30, hi=[(1, None)]), '“No sign between 9 and h means **times**.”'),
        S('Make 9 groups of 5', A(9, 5, lb=1), '“9 rows of 5. That is **45**, not 95.”'),
        S('Add 3', L(48, (0, 45, '9 × 5'), (45, 48, '+ 3')), '“45 + 3 = 48. **c = 48**”')],
        ('c = 6h + 2. Find c when h = 4.', '26', '66'), use=CNT)], short='Find c')]


# ================================================================ "n = 11" stays on one line
def _glue(v):
    if isinstance(v, str): return re.sub(r'(?<![\w)] )(?<![\w])([a-z]) = (?=\d+(?:°)?\*\*)', '\\1\u00a0=\u00a0', v)
    return v
import re
for _q in D.values():
    for _x in _q:
        for _w in _x['wrong']:
            for _s in _w['steps']: _s['say'] = _glue(_s['say'])
