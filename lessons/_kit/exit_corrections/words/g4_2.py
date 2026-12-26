"""Grade 4, second batch: order, add, subtract and multiply fractions, fractions of an amount, decimals, lines and angles, polygons, symmetry, perimeter and area."""
import math
from kit import *

D = {}
INK, RED, BLUE, FILL, YEL, PALE = '#1A1614', '#C62828', '#0D47A1', '#7A9AC2', '#F6C96A', '#CBDDF2'
STR, CIR, CTR, PRO = 'fraction strips', 'fraction circles', 'counters', 'a protractor'
PART = {2: 'halves', 3: 'thirds', 4: 'fourths', 5: 'fifths', 6: 'sixths', 7: 'sevenths', 8: 'eighths', 9: 'ninths', 10: 'tenths', 12: 'twelfths', 15: 'fifteenths', 20: 'twentieths'}


# ---------------------------------------------------------------- my own drawings
def s(h, p, say):
    """One step. 'Question?|No' puts the answer after the quotes."""
    a, _, b = say.partition('|'); return S(h, p, f'“{a}”' + (f' ({b})' if b else ''))
def tx(x, y, w, z=20, c=BLUE, an='middle'): return f"<text x='{x:g}' y='{y:g}' font-size='{z:g}' fill='{c}' text-anchor='{an}' font-family='Andika,Lexend,sans-serif' font-weight='700'>{w}</text>"
def ln(x, y, u, v, c=INK, w=3, d=''): return f"<path d='M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def rect(x, y, w, h, f='#fff', k=2, c=INK): return f"<rect x='{x:g}' y='{y:g}' width='{w:g}' height='{h:g}' fill='{f}' stroke='{c}' stroke-width='{k}'/>"
def polar(x, y, r, a): return x + r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a))


def FB(d, *parts, num=0, xp=0, xw=0):
    """Fraction bars: FB(5, (9, 'b'), (3, 'y')) = 9 fifths blue, then 3 yellow. num = 1 counts the shaded parts, xp = the last shaded parts crossed out, xw = so many whole bars crossed out."""
    C = {'b': FILL, 'y': YEL, 'w': '#fff'}; Q_ = [C[c] for k, c in parts for _ in range(k)]; N = math.ceil(len(Q_) / d); per = 1 if N < 4 else 2 if N == 4 else 3
    W = {1: 260, 2: 150, 3: 116}[per]; o = ''; k = 0; cr = lambda x, y, w, h, z: ln(x, y, x + w, y + h, RED, z) + ln(x + w, y, x, y + h, RED, z)
    for i in range(N):
        x, y = 3 + i % per * (W + 12), 3 + i // per * 68; row = Q_[i * d:i * d + d]; j = 0; w = W / d; o += rect(x, y, W, 56, '#fff', 0)
        while j < len(row):
            e = j
            while e < len(row) and row[e] == row[j]: e += 1
            o += rect(round(x + j * w, 1), y, round((e - j) * w, 1), 56, row[j], 0); j = e
        o += f"<path d='" + ''.join(f'M{x + j * w:.1f} {y}v56' for j in range(1, d)) + f"' stroke='{INK}' stroke-width='1.8'/>"
        for j in range(len(row)):
            k += 1
            if num: o += tx(round(x + (j + .5) * w, 1), y + 35, k, round(min(20, w * .72), 1), INK)
            if k > len(Q_) - xp: o += cr(x + j * w + 3, y + 10, w - 6, 36, 3)
        o += rect(x, y, W, 56, 'none', 3.5)
        if i < xw: o += cr(x + 6, y + 6, W - 12, 44, 5)
    return SV(per * (W + 12) - 6, math.ceil(N / per) * 68 - 6, o)


def PC(*rows, hi=None, heads=('Ones', 'Tenths', 'Hundredths')):
    """Place value chart with a decimal point after the ones."""
    W = 98; o = ''
    for j, h in enumerate(heads): o += rect(3 + j * W, 3, W, 33, '#FFF1C9' if hi == j else '#EAF1FB') + tx(3 + (j + .5) * W, 25, h, 16, INK)
    for i, r in enumerate(rows):
        y = 36 + i * 54
        for j, d in enumerate(r): o += rect(3 + j * W, y, W, 54, '#FFF1C9' if hi == j else '#fff') + (tx(3 + (j + .5) * W, y + 39, d, 34, BLUE if hi == j else INK) if d else '')
        o += f"<circle cx='{3 + W}' cy='{y + 42}' r='6' fill='{INK}'/>"
    return SV(len(heads) * W + 6, 36 + len(rows) * 54 + 4, o)


def fig(P, marks=(), words={}, red=(), f=PALE, k=1, more='', r=20, d_=19, z=17, ins=(), name=''):
    """A shape. marks = [(corner, word, color)]: an arc in the corner ('sq' = a right-angle mark). words = {side: word}, red = sides in red. Side i goes from corner i to the next."""
    n = len(P); P = [(x * k, y * k) for x, y in P]; cx, cy = sum(p[0] for p in P) / n, sum(p[1] for p in P) / n; m = 60 if words else 10; t = 30 if words else 10
    P = [(x + m, y + t) for x, y in P]; cx += m; cy += t; o = "<path d='M" + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in P) + f"Z' fill='{f}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
    ar = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)); sg = 1 if ar > 0 else -1
    for i in red: o += ln(*P[i], *P[(i + 1) % n], RED, 7)
    for i, w, c in marks:
        x, y = P[i]; a, b = (math.degrees(math.atan2(y - q[1], q[0] - x)) for q in (P[i - 1], P[(i + 1) % n])); d = (b - a) % 360; a, d = (b, 360 - d) if d > 180 else (a, d)
        if c == 'sq': u, v, e = polar(x, y, 15, a), polar(x, y, 15, a + 90), polar(x, y, 21.2, a + 45); o += f"<path d='M{u[0]:.1f} {u[1]:.1f}L{e[0]:.1f} {e[1]:.1f}L{v[0]:.1f} {v[1]:.1f}' fill='none' stroke='{RED}' stroke-width='3'/>"
        else: u, v = polar(x, y, r, a), polar(x, y, r, a + d); o += f"<path d='M{u[0]:.1f} {u[1]:.1f}A{r} {r} 0 0 0 {v[0]:.1f} {v[1]:.1f}' fill='none' stroke='{c}' stroke-width='5'/>"
        if w: q = polar(x, y, r + d_, a + d / 2); o += tx(round(q[0], 1), round(q[1] + 6, 1), w, z, RED if c in ('sq', RED) else BLUE)
    for i, w in words.items():
        a, b = P[i], P[(i + 1) % n]; L_ = math.dist(a, b) * (-1 if i in ins else 1); nx, ny = (b[1] - a[1]) / L_ * sg, -(b[0] - a[0]) / L_ * sg; o += tx((a[0] + b[0]) / 2 + nx * 33, (a[1] + b[1]) / 2 + ny * 16 + 7, w, 20, RED if i in red else BLUE)
    if name: o += tx(round(cx, 1), round(cy + 10, 1), name, 28, INK)
    return SV(max(p[0] for p in P) + m, max(p[1] for p in P) + t, o + more)


def row(*F, per=0, H=130):
    """Figures side by side, all 1 to 1, in the middle of their row; per = figures in a row."""
    per = per or len(F); o = ''; y = W = 0
    for i in range(0, len(F), per):
        x = 0
        for q in F[i:i + per]: o += f"<g transform='translate({x:.0f} {y + (H - q['h']) / 2:.0f})'>{q['s']}</g>"; x += q['w'] + 14
        W = max(W, x - 14); y += H
    return SV(round(W), y, o)


def prot(deg=None, side='l', hi='', two=1, tip=''):
    """A protractor with both scales. The angle opens from the left side ('l') or the right side ('r'). hi = 'out' or 'in': the scale to read, in red (the outside scale starts at the left)."""
    X, Y, R = 172, 178, 150; o = f"<path d='M{X - R} {Y}A{R} {R} 0 0 1 {X + R} {Y}Z' fill='#EAF1FB' stroke='{BLUE}' stroke-width='2'/>"
    o += "<path d='" + ''.join('M%.1f %.1fL%.1f %.1f' % (*polar(X, Y, R, i), *polar(X, Y, R - (11 if i % 10 == 0 else 6), i)) for i in range(0, 181, 5)) + f"' stroke='{BLUE}' stroke-width='1.4'/>"
    for i in range(0, 181, 10):
        lift = -5 if i in (0, 180) else 5
        x, y = polar(X, Y, R - 23, 180 - i); o += tx(round(x, 1), round(y + lift, 1), i, 13 if i < 100 else 11.5, RED if hi == 'out' else '#8A8178' if hi else INK)
        if two and i % 20 == 0: x, y = polar(X, Y, R - 50, i); o += tx(round(x, 1), round(y + lift, 1), i, 13, RED if hi == 'in' else '#8A8178' if hi else BLUE)
    if deg is not None:
        a = 180 - deg if side == 'l' else deg; e = polar(X, Y, R + 14, a); b = X - R - 14 if side == 'l' else X + R + 14; o += ln(X, Y, *e, INK, 5) + ln(X, Y, b, Y, INK, 5)
        u, v = sorted((180, a)) if side == 'l' else (0, a); u, v = polar(X, Y, 30, u), polar(X, Y, 30, v); o += f"<path d='M{u[0]:.1f} {u[1]:.1f}A30 30 0 0 0 {v[0]:.1f} {v[1]:.1f}' fill='none' stroke='{RED}' stroke-width='4'/>"
    o += f"<circle cx='{X}' cy='{Y}' r='6' fill='{RED}'/>"
    if tip: x, y = polar(X, Y, 64, 180 - deg / 2 if side == 'l' else deg / 2); o += tx(round(x, 1), round(y + 8, 1), tip, 22, RED)
    return SV(344, 190, o)


def dial(n, step=90, word=''):
    """A clock face. The minute hand starts at 12 and turns n steps (90 or 30 degrees each); each step is a colored slice."""
    c, R = 112, 104; at = lambda r, a: polar(c, c, r, 90 - a); o = f"<circle cx='{c}' cy='{c}' r='{R}' fill='#fff' stroke='{INK}' stroke-width='4'/>"
    for i in range(n):
        a, b = at(74, i * step), at(74, i * step + step); m = at(50, (i + .5) * step); o += f"<path d='M{c} {c}L{a[0]:.1f} {a[1]:.1f}A74 74 0 0 1 {b[0]:.1f} {b[1]:.1f}Z' fill='{YEL if i % 2 else PALE}' stroke='{INK}' stroke-width='2'/>" + tx(m[0], m[1] + 6, f'{step}°', 20 if step == 90 else 13, INK)
    for i in range(1, 13): p = at(89, i * 30); o += tx(p[0], p[1] + 7, i, 19, INK)
    return SV(224, 224, o + ln(c, c, *at(70, 0), '#8A8178', 6) + ln(c, c, *at(70, n * step), RED, 7) + f"<circle cx='{c}' cy='{c}' r='7' fill='{INK}'/>")


def sums(w, *rows):
    """A bar model with n equal boxes: (how many, word, color)."""
    return BM([(1, w_, c) for n, w_, c in rows for _ in range(n)], top=w)
def cop(n, a, d, w=''): return FC(*[(a, d, w)] * n)          # n circles with a/d
def bar2(a, b, c, d, w1, w2): return FR((a, b, w1), (c, d, w2, 'y'))


# ---------------------------------------------------------------- reteaches for more than one question
def rename_add(a, b, k, c, end):
    """a/b + c/(b x k): cut the big parts first."""
    d = b * k; P, Q_ = PART[b], PART[d]
    return [s('Draw both fractions', bar2(a, b, c, d, f'{a}/{b}', f'{c}/{d}'), f'{P[0].upper() + P[1:]} and {Q_}. Are the parts the same size?|No'),
            s(f'Cut the {P} into {Q_}', bar2(a, b, a * k, d, f'{a}/{b}', f'{a * k}/{d}'), f'Cut each part into {k}. The same length: **{a}/{b} = {a * k}/{d}**.'),
            s(f'Add the {Q_}', FB(d, (a * k, 'b'), (c, 'y')), end)]
def rename_sub(a, b, k, c, end):
    d = b * k; P, Q_ = PART[b], PART[d]
    return [s('Draw both fractions', bar2(a, b, c, d, f'{a}/{b}', f'{c}/{d}'), f'{P[0].upper() + P[1:]} and {Q_}. Are the parts the same size?|No'),
            s(f'Cut the {P} into {Q_}', bar2(a, b, a * k, d, f'{a}/{b}', f'{a * k}/{d}'), f'Cut each part into {k}. The same length: **{a}/{b} = {a * k}/{d}**.'),
            s(f'Take away {c}/{d}', FB(d, (a * k, 'b'), xp=c), end)]
def break_whole(w, n, d, take, end, tw=0):
    """w n/d - tw take/d when n is too small: break 1 whole."""
    return [s(f'Show {w} {n}/{d}', FB(d, (w * d + n, 'b')), f'I have {n} loose {PART[d] if n > 1 else PART[d][:-1]}. Can I take away {take}?|No'),
            s('Break 1 whole', FB(d, (w * d - d, 'b'), (d + n, 'y')), f'1 whole is {d}/{d}. Now I have {w - 1} wholes and **{d + n}/{d}**.'),
            s(f'Take away {tw} {take}/{d}' if tw else f'Take away {take}/{d}', FB(d, (w * d - d, 'b'), (d + n, 'y'), xp=take, xw=tw), end)]


# ================================================================ order and compare
ORD4 = FR((2, 5, '2/5', 'y'), (1, 2, '1/2'), (7, 10, '7/10'), (4, 5, '4/5'))
D['g4-order-fractions-less-than-1'] = [Q('Ascending: 2/5, 1/2, 7/10, 4/5', '2/5, 1/2, 7/10, 4/5', [
    W('1/2 first', 'Ordered by the bottom number', 'Wrote 1/2, 2/5, 4/5, 7/10: the bottom numbers 2, 5, 5, 10 go up. The top numbers 1, 2, 4, 7 give the same wrong order.', 'Make all the parts tenths. Then compare.', [
        s('Compare 1/2 and 2/5', FR((1, 2, '1/2'), (2, 5, '2/5', 'y')), 'Which bar is shorter? **2/5**. So 1/2 is not first.'),
        s('Make them all tenths', FR((4, 10, '2/5', 'y'), (5, 10, '1/2'), (7, 10, '7/10'), (8, 10, '4/5')), 'Now all the parts are tenths. Count: 4, 5, 7, 8 tenths.'),
        s('Write them in order', ORD4, 'Shortest bar first: **2/5, 1/2, 7/10, 4/5**.')],
        ('Write 3/4, 1/2, 3/8 in ascending order.', '3/8, 1/2, 3/4', '1/2, 3/4, 3/8'), use=STR),
    W('7/10 first', 'Thinks tenths are always small', 'Knows that 1/10 is a small part, but did not count the parts: 7/10, 2/5, 4/5, 1/2.', 'Look at both numbers: how big, and how many.', [
        s('Show one part of each', FR((1, 10, '1/10'), (1, 5, '1/5'), (1, 2, '1/2')), 'One tenth is the smallest **part**. That is true.'),
        s('Count the parts', FR((7, 10, '7/10', 'y'), (1, 2, '1/2')), 'But 7/10 has **7** of them. It is longer than 1/2.'),
        s('Write them in order', ORD4, 'Shortest bar first: **2/5, 1/2, 7/10, 4/5**.')],
        ('Write 1/2, 1/4, 7/8 in ascending order.', '1/4, 1/2, 7/8', '7/8, 1/4, 1/2'), use=STR),
    W('4/5 first', 'Started with the greatest', 'The order is right, but it goes down: 4/5, 7/10, 1/2, 2/5. That is descending, not ascending.', 'Ascending goes up: smallest first.', [
        s('Say what ascending means', LB(('1st', 1), ('2nd', 2), ('3rd', 3), ('4th', 4), up=1), 'Ascending goes **up**, like stairs. The smallest is first.'),
        s('Find the shortest bar', FR((4, 5, '4/5'), (7, 10, '7/10'), (1, 2, '1/2'), (2, 5, '2/5', 'y')), 'Which bar is the shortest? **2/5**. It goes first.'),
        s('Go up from the smallest', ORD4, 'Each bar is longer: **2/5, 1/2, 7/10, 4/5**.')],
        ('Write 1/4, 3/4, 1/2 in ascending order.', '1/4, 1/2, 3/4', '3/4, 1/2, 1/4'), use=STR)])]

D['g4-compare-and-order-fractions-greater-than-1'] = [Q('5/2 = 10/4, so 5/2 > 9/4', '5/2 > 9/4', [
    W('9/4', 'Compared only the tops', 'Said 9/4 is greater, because 9 is more than 5. But halves are bigger parts than fourths.', 'Make the parts the same size first.', [
        s('Draw both fractions', bar2(5, 2, 9, 4, '5/2', '9/4'), 'Which one is longer? Are the parts the same size?'),
        s('Cut the halves into fourths', bar2(5, 2, 10, 4, '5/2', '10/4'), '1 half is 2 fourths. 5 halves are **10 fourths**.'),
        s('Compare the fourths', FR((10, 4, '10/4'), (9, 4, '9/4', 'y')), '10 fourths is more than 9 fourths. **5/2 > 9/4**')],
        ('Which is greater: 3/2 or 5/4?', '3/2', '5/4'), use=STR),
    W('=', 'Compared only the wholes', 'Saw 2 wholes in each and wrote =. But 5/2 has 1/2 more and 9/4 has only 1/4 more.', 'Same wholes? Compare the parts that are left.', [
        s('Count the full bars', bar2(5, 2, 9, 4, '5/2', '9/4'), 'Both have **2** full bars. Look at what is left.'),
        s('Compare what is left', bar2(1, 2, 1, 4, '1/2', '1/4'), '1/2 is more than 1/4.'),
        s('Find them on a line', NL(0, 3, .25, t=[(0, '0'), (1, '1'), (2, '2'), (3, '3')], m=[(2.25, '9/4', 'b'), (2.5, '5/2', 'r')]), '5/2 is farther right. **5/2 > 9/4**')],
        ('Which is greater: 7/2 or 13/4?', '7/2', 'They are the same'), use=STR),
    W('5 in the box', 'Changed only the bottom', 'Changed the bottom from 2 to 4 but kept the 5. 5/4 is much smaller than 5/2.', 'Each half makes 2 fourths. Double the top too.', [
        s('Compare the lengths', FR((5, 2, '5/2'), (5, 4, '5/4', 'r')), '5 halves and 5 fourths. Are they the same length?|No'),
        s('Cut 1 half', bar2(1, 2, 2, 4, '1/2', '2/4'), '1 half makes **2** fourths.'),
        s('Cut all 5 halves', bar2(5, 2, 10, 4, '5/2', '10/4'), '5 × 2 = 10. **5/2 = 10/4**, so 5/2 > 9/4.')],
        ('Write 3/2 as fourths. What is the top number?', '6', '3'), use=STR)])]

# ================================================================ decompose, add
D['g4-decompose-a-fraction-into-a-sum-of-fractions-equations-and-drawings'] = [Q('4/6 = 1/6 + 3/6 and 4/6 = 1/6 + 1/6 + 2/6', '1/6 + 3/6', [
    W('2/3 + 2/3', 'Broke the bottom number too', 'Broke the top into 2 + 2 = 4 and the bottom into 3 + 3 = 6. But 2/3 is already as big as 4/6.', 'Break the 4 only. The parts stay sixths.', [
        s('Draw 4/6', FB(6, (4, 'b'), num=1), 'I have **4** parts. What are they? **Sixths**.'),
        s('Test 2/3 + 2/3', FR((4, 6, '4/6'), (4, 3, '4/3', 'r')), '2 thirds and 2 thirds are 4 thirds. That is too much.'),
        s('Break the 4 parts', FB(6, (1, 'b'), (3, 'y')), '1 sixth and 3 sixths. **4/6 = 1/6 + 3/6**')],
        ('Write 5/8 as a sum of 2 fractions.', '2/8 + 3/8', '2/4 + 3/4'), show=2, use=STR),
    W('1/6 + 1/6 + 1/6', 'Stopped at 3 sixths', 'Put 1/6 in each of the 3 boxes. That is only 3/6. The 3 parts can have different sizes.', 'The top numbers must add up to 4.', [
        s('Count the parts used', FR((4, 6, '4/6'), (3, 6, '3/6', 'y')), '3 boxes with 1/6 make 3/6. Is it 4/6?|No'),
        s('Find the missing part', FB(6, (3, 'y'), (1, 'b'), num=1), '1 more sixth is needed. Put it with one of the others.'),
        s('Add the tops to check', E('1 + 1 + 2 = **4**', '4/6 = 1/6 + 1/6 + 2/6'), 'The tops make 4. **4/6 = 1/6 + 1/6 + 2/6**')],
        ('Write 5/6 as a sum of 3 fractions.', '1/6 + 1/6 + 3/6', '1/6 + 1/6 + 1/6'), use=STR)])]

D['g4-add-and-subtract-fractions-with-the-same-denominator'] = [Q('7/9 + 8/9 = 15/9 = 1 6/9', '15/9 = 1 6/9', [
    W('15/18', 'Added the bottoms too', 'Added the tops and the bottoms: 7 + 8 = 15 and 9 + 9 = 18.', 'Add the tops. The parts stay ninths.', [
        s('Name the parts', bar2(7, 9, 8, 9, '7/9', '8/9'), 'What are all these parts? **Ninths**.'),
        s('Put the ninths together', FB(9, (7, 'b'), (8, 'y'), num=1), '7 ninths and 8 ninths are **15 ninths**. The parts did not change.'),
        s('Make 1 whole', FB(9, (9, 'b'), (6, 'y')), '9 ninths fill 1 whole. 6 ninths are left. **15/9 = 1 6/9**')],
        ('4/5 + 3/5 =', '1 2/5', '7/10'), use=STR),
    W('1 5/9', 'Read 15 as 1 and 5', 'Found 15/9, then used the digits 1 and 5. The 1 in 15 is 1 ten, not 1 whole.', '1 whole is 9 ninths. Take 9 from 15.', [
        s('Count 15 ninths', FB(9, (15, 'b'), num=1), '1, 2, 3 ... 15. How many ninths fill the first bar?|9'),
        s('Take out 1 whole', FB(9, (9, 'b'), (6, 'y')), 'The first 9 make 1 whole. 15 − 9 = **6**.'),
        s('Write whole and parts', PW('15/9', 1, '6/9'), '1 whole and 6 ninths. **15/9 = 1 6/9**')],
        ('8/9 + 4/9 = 12/9. Write a mixed number.', '1 3/9', '1 2/9'), use=STR)], short='7/9 + 8/9'),
    Q('3 − 5/7 = 2 2/7', '2 2/7', [
    W('3 2/7', 'Kept all 3 wholes', 'Broke 1 whole into 7/7 and took away 5/7, but still wrote 3. Only 2 full bars are left.', 'One whole is broken. Now there are 2.', [
        s('Show 3 wholes', FB(7, (21, 'b')), 'I have 3 full bars. Take the 5/7 from the last one.'),
        s('Break 1 whole', FB(7, (14, 'b'), (7, 'y')), 'The last bar is 7/7 now. **2** full bars are left.'),
        s('Take away 5/7', FB(7, (14, 'b'), (7, 'y'), xp=5), '2 full bars and 2 sevenths are left. **3 − 5/7 = 2 2/7**')],
        ('4 − 3/5 =', '3 2/5', '4 2/5'), use=STR)], short='3 − 5/7')]

D['g4-add-fractions-within-1'] = [Q('1/4 + 1/8 = 2/8 + 1/8 = 3/8', '3/8', [
    W('2/12', 'Added the tops and the bottoms', 'Added the tops and the bottoms: 1 + 1 = 2 and 4 + 8 = 12.', 'Cut the fourth into eighths. Then add the tops.', rename_add(1, 4, 2, 1, '2 eighths and 1 eighth. **1/4 + 1/8 = 3/8**'),
        ('1/3 + 1/6 =', '3/6', '2/9'), use=STR),
    W('2/8', 'Did not change 1/4', 'Wrote 8 at the bottom but kept the top of 1/4: 1 + 1 = 2.', '1/4 is 2 eighths, not 1 eighth.', [
        s('Compare 1/4 and 1/8', bar2(1, 4, 1, 8, '1/4', '1/8'), 'Is one fourth the same as one eighth?|No'),
        s('Cut the fourth in 2', bar2(1, 4, 2, 8, '1/4', '2/8'), '1 fourth makes **2** eighths.'),
        s('Add 1 more eighth', FB(8, (2, 'b'), (1, 'y'), num=1), '2 eighths and 1 eighth. **1/4 + 1/8 = 3/8**')],
        ('1/3 + 1/6 =', '3/6', '2/6'), use=STR)], short='1/4 + 1/8'),
    Q('2/3 + 2/9 = 6/9 + 2/9 = 8/9', '8/9', [
    W('8/18', 'Added the bottoms at the end', 'Changed 2/3 to 6/9 correctly, then added the bottoms too: 9 + 9 = 18.', 'The parts stay ninths. Add the tops only.', [
        s('Show the same parts', bar2(6, 9, 2, 9, '6/9', '2/9'), 'All the parts are **ninths** now. Good.'),
        s('Put them in one bar', FB(9, (6, 'b'), (2, 'y'), num=1), 'Count them: 8. Did the parts get smaller?|No'),
        s('Write the answer', FR((8, 9, '8/9'), (8, 18, '8/18', 'r')), '8/18 is less than 6/9, so it is too small. **2/3 + 2/9 = 8/9**')],
        ('3/4 + 1/8 =', '7/8', '7/16'), use=STR)], short='2/3 + 2/9')]

D['g4-add-fractions-with-total-greater-than-1'] = [Q('3/4 + 5/12 = 14/12 = 1 2/12', '14/12 = 1 2/12', [
    W('8/16', 'Added the tops and the bottoms', 'Added the tops and the bottoms: 3 + 5 = 8 and 4 + 12 = 16. But 3/4 alone is more than 8/16.', 'Make both fractions twelfths. Then add the tops.', rename_add(3, 4, 3, 5, '9 + 5 = 14 twelfths. 12 fill 1 whole. **14/12 = 1 2/12**'),
        ('2/3 + 5/6 =', '1 3/6', '7/9'), use=STR),
    W('8/12', 'Did not change the 3', 'Wrote 12 at the bottom but kept the 3 on top: 3 + 5 = 8. But 3/4 is 9 twelfths.', 'Each fourth makes 3 twelfths: 3 × 3 = 9.', [
        s('Compare 3/4 and 3/12', FR((3, 4, '3/4'), (3, 12, '3/12', 'r')), 'Are they the same length?|No'),
        s('Cut each fourth in 3', bar2(3, 4, 9, 12, '3/4', '9/12'), '3 fourths, 3 twelfths in each: 3 × 3 = **9** twelfths.'),
        s('Add 5 twelfths', FB(12, (9, 'b'), (5, 'y'), num=1), '9 + 5 = 14 twelfths. **14/12 = 1 2/12**')],
        ('2/3 + 5/6 =', '1 3/6', '7/6'), use=STR)], short='3/4 + 5/12'),
    Q('4/5 + 7/20 = 23/20 = 1 3/20', '1 3/20', [
    W('2 3/20', 'Read 23 as 2 and 3', 'Found 23/20, then used the digits 2 and 3. The 2 in 23 is 2 tens, not 2 wholes.', '1 whole is 20 twentieths. Take 20 from 23.', [
        s('Show 23 twentieths', FB(20, (16, 'b'), (7, 'y')), '16 and 7 are 23 twentieths. How many bars are full?|1'),
        s('Take out 1 whole', FB(20, (20, 'b'), (3, 'y')), '20 twentieths fill 1 bar. 23 − 20 = **3**.'),
        s('Write whole and parts', PW('23/20', 1, '3/20'), '1 whole and 3 twentieths. **23/20 = 1 3/20**')],
        ('3/4 + 9/20 = 24/20. Write a mixed number.', '1 4/20', '2 4/20'), use=STR)], short='4/5 + 7/20')]

D['g4-add-to-a-mixed-number'] = [Q('3 4/7 + 2/7 = 3 6/7', '3 6/7', [
    W('6/7', 'Forgot the 3 wholes', 'Added only the sevenths, 4 + 2 = 6, and left out the 3 wholes.', 'Keep the 3 wholes in the answer.', [
        s('Show 3 4/7', FB(7, (25, 'b')), 'How many full bars? **3**. They are part of the number.'),
        s('Add 2 sevenths', FB(7, (25, 'b'), (2, 'y')), 'Only the last bar changes: 4 sevenths, now 6 sevenths.'),
        s('Write wholes and parts', PW('3 6/7', 3, '6/7', hi=0), '3 wholes and 6 sevenths. **3 4/7 + 2/7 = 3 6/7**')],
        ('2 1/5 + 3/5 =', '2 4/5', '4/5'), use=STR),
    W('3 6/14', 'Added the bottoms too', 'Added the bottoms: 7 + 7 = 14. The parts are still sevenths.', 'Add the tops. The bottom stays 7.', [
        s('Name the parts', bar2(4, 7, 2, 7, '4/7', '2/7'), 'What are these parts? **Sevenths**.'),
        s('Put them in one bar', FB(7, (4, 'b'), (2, 'y'), num=1), '4 sevenths and 2 sevenths are **6 sevenths**.'),
        s('Put back the 3 wholes', FB(7, (25, 'b'), (2, 'y')), '3 wholes and 6 sevenths. **3 6/7**')],
        ('2 1/5 + 3/5 =', '2 4/5', '2 4/10'), use=STR)], short='3 4/7 + 2/7'),
    Q('2 1/3 + 4/9 = 2 3/9 + 4/9 = 2 7/9', '2 7/9', [
    W('2 5/9', 'Did not change 1/3', 'Wrote 9 at the bottom but kept the 1 on top: 1 + 4 = 5. But 1/3 is 3 ninths.', '1/3 is 3 ninths. Change it first.', [
        s('Compare 1/3 and 4/9', bar2(1, 3, 4, 9, '1/3', '4/9'), 'Thirds and ninths. Are the parts the same size?|No'),
        s('Cut the third in 3', bar2(1, 3, 3, 9, '1/3', '3/9'), '1 third makes **3** ninths.'),
        s('Add 4 ninths', FB(9, (21, 'b'), (4, 'y')), '2 wholes, 3 ninths and 4 ninths. **2 1/3 + 4/9 = 2 7/9**')],
        ('3 1/2 + 1/8 =', '3 5/8', '3 2/8'), use=STR)], short='2 1/3 + 4/9')]

D['g4-add-two-mixed-numbers'] = [Q('2 2/5 + 2 3/10 = 4 7/10', '4 7/10', [
    W('4 5/15', 'Added the bottoms too', 'Added the wholes correctly, then added tops and bottoms: 2 + 3 = 5 and 5 + 10 = 15.', 'Change the fifths to tenths. Then add the tops.', rename_add(2, 5, 2, 3, '7 tenths, and 2 + 2 = 4 wholes. The answer is **4 7/10**.'),
        ('1 1/4 + 2 3/8 =', '3 5/8', '3 4/12'), use=STR),
    W('4 5/10', 'Did not change 2/5', 'Wrote 10 at the bottom but kept the 2 on top: 2 + 3 = 5. But 2/5 is 4 tenths.', '2/5 is 4 tenths. Change it first.', [
        s('Compare 2/5 and 2/10', FR((2, 5, '2/5'), (2, 10, '2/10', 'r')), 'Are they the same length?|No'),
        s('Cut each fifth in 2', bar2(2, 5, 4, 10, '2/5', '4/10'), '2 fifths, 2 tenths in each: **4** tenths.'),
        s('Add wholes and tenths', FB(10, (20, 'b'), (20, 'b'), (4, 'b'), (3, 'y')), '2 + 2 = 4 wholes. 4 + 3 = 7 tenths. **4 7/10**')],
        ('1 1/4 + 2 3/8 =', '3 5/8', '3 4/8'), use=STR)], short='2 2/5 + 2 3/10'),
    Q('3 2/3 + 2 7/12 = 5 15/12 = 6 3/12', '6 3/12', [
    W('5 3/12', 'Forgot the new whole', 'Took 12 from 15 twelfths and got 3, but did not add the new whole to 5.', '12 twelfths make 1 more whole: 5 + 1 = 6.', [
        s('Add the twelfths', FB(12, (8, 'b'), (7, 'y')), '8 + 7 = 15 twelfths. One bar is full.'),
        s('Take out the new whole', FB(12, (12, 'y'), (3, 'b')), '12 twelfths are **1 new whole**. 3 twelfths are left.'),
        s('Add it to the 5', TB(['Wholes', 'Twelfths'], ['5', '15/12'], ['5 + 1', '3/12'], ['6', '3/12'], h=1, hi=[(3, 0)]), '5 wholes and 1 more is 6. The answer is **6 3/12**.')],
        ('1 3/4 + 2 5/8 =', '4 3/8', '3 3/8'), use=STR)], short='3 2/3 + 2 7/12')]

# ================================================================ subtract
D['g4-subtract-fractions'] = [Q('4/6 − 1/3 = 4/6 − 2/6 = 2/6', '2/6', [
    W('3/3', 'Subtracted the bottoms too', 'Subtracted the tops and the bottoms: 4 − 1 = 3 and 6 − 3 = 3. But 3/3 is 1 whole, more than 4/6.', 'Make the parts the same. Subtract the tops only.', [
        s('Draw both fractions', bar2(4, 6, 1, 3, '4/6', '1/3'), 'I have 4/6 and take some away. Can the answer be 1 whole?|No'),
        s('Cut the third into sixths', bar2(1, 3, 2, 6, '1/3', '2/6'), 'Cut the third into 2. The same length: **1/3 = 2/6**.'),
        s('Take away 2 sixths', FB(6, (4, 'b'), xp=2), '4 sixths take away 2 sixths. **4/6 − 1/3 = 2/6**')],
        ('5/8 − 1/4 =', '3/8', '4/4'), use=STR),
    W('3/6', 'Did not change 1/3', 'Took away 1 sixth, not 1 third: 4 − 1 = 3.', '1/3 is 2 sixths. Take away 2.', [
        s('Compare 1/3 and 1/6', bar2(1, 3, 1, 6, '1/3', '1/6'), 'Is one third the same as one sixth?|No'),
        s('Cut the third in 2', bar2(1, 3, 2, 6, '1/3', '2/6'), '1 third makes **2** sixths. I must take away 2.'),
        s('Take away 2 sixths', FB(6, (4, 'b'), xp=2), '2 sixths are left. **4/6 − 1/3 = 2/6**')],
        ('5/8 − 1/4 =', '3/8', '4/8'), use=STR)], short='4/6 − 1/3'),
    Q('3/5 − 1/10 = 6/10 − 1/10 = 5/10', '5/10, not 2/5', [
    W('2/5', 'Took away 1 fifth', 'Used 3 − 1 = 2 and kept the fifths. But 1/10 is only half of 1/5.', 'Tenths are smaller than fifths. Change 3/5 to tenths.', [
        s('Compare 1/5 and 1/10', bar2(1, 5, 1, 10, '1/5', '1/10'), 'The parts have **different sizes**. 1/10 is smaller.'),
        s('Cut the fifths into tenths', bar2(3, 5, 6, 10, '3/5', '6/10'), 'Now I can take away 1 tenth. **3/5 = 6/10**'),
        s('Take away 1 tenth', FB(10, (6, 'b'), xp=1), '5 tenths are left. **3/5 − 1/10 = 5/10**, not 2/5.')],
        ('3/4 − 1/8 =', '5/8', '2/4'), use=STR)], short='Why not 2/5?')]

D['g4-subtract-two-mixed-numbers'] = [Q('3 3/5 − 1 8/15 = 2 1/15', '2 1/15', [
    W('2 5/15', 'Did not change 3/5', 'Wrote 15 at the bottom but kept the 3. Then took the small top from the big top: 8 − 3 = 5.', '3/5 is 9 fifteenths. Change it first.', [
        s('Compare 3/5 and 8/15', bar2(3, 5, 8, 15, '3/5', '8/15'), 'Which bar is longer? **3/5**. So I can take 8/15 from it.'),
        s('Cut each fifth in 3', bar2(3, 5, 9, 15, '3/5', '9/15'), '3 fifths, 3 parts in each: 3 × 3 = **9** fifteenths.'),
        s('Take away 1 8/15', FB(15, (45, 'b'), (9, 'y'), xp=8, xw=1), '3 − 1 = 2 wholes. 9 − 8 = 1 fifteenth. **2 1/15**')],
        ('4 2/3 − 1 5/9 =', '3 1/9', '3 3/9'), use=STR),
    W('2 5/10', 'Subtracted the bottoms too', 'Took the smaller number from the bigger one, top and bottom: 8 − 3 = 5 and 15 − 5 = 10.', 'Make both fifteenths. Subtract the tops only.', rename_sub(3, 5, 3, 8, '1 fifteenth is left, and 3 − 1 = 2 wholes. The answer is **2 1/15**.'),
        ('4 2/3 − 1 5/9 =', '3 1/9', '3 3/6'), use=STR)], short='3 3/5 − 1 8/15'),
    Q('3 1/4 − 2 3/4 = 2 5/4 − 2 3/4 = 2/4', '2/4', [
    W('1 2/4', 'Did not use a whole', 'Took 1/4 from 3/4: 3 − 1 = 2. Or broke a whole, but forgot that only 2 are left. Both give 1 2/4.', 'Break 1 whole. Then 2 wholes are left, not 3.', break_whole(3, 1, 4, 3, 'No full bars are left. 5 − 3 = 2 fourths. The answer is **2/4**.', tw=2),
        ('4 1/8 − 1 5/8 =', '2 4/8', '3 4/8'), use=STR)], short='3 1/4 − 2 3/4')]

D['g4-subtract-from-a-mixed-number-breaking-the-whole'] = [Q('3 1/5 − 4/5 = 2 6/5 − 4/5 = 2 2/5', '2 2/5', [
    W('3 3/5', 'Took the 1 from the 4', 'Turned it around: 4 − 1 = 3. We start with 1/5 and must take away 4/5.', '1/5 is not enough. Break 1 whole.', break_whole(3, 1, 5, 4, '2 wholes and 2 fifths are left. **3 1/5 − 4/5 = 2 2/5**'),
        ('4 1/7 − 3/7 =', '3 5/7', '4 2/7'), use=STR),
    W('3 2/5', 'Kept all 3 wholes', 'Broke 1 whole and got 6 − 4 = 2 fifths, but still wrote 3 wholes.', 'One whole is broken. Write 2.', [
        s('Break 1 whole', FB(5, (10, 'b'), (6, 'y')), '1 whole is 5 fifths now. How many full blue bars are left?|2'),
        s('Cross out the 3', E('3 1/5 = **2** 6/5'), 'I used 1 whole. **3** wholes are now **2**.'),
        s('Take away 4/5', FB(5, (10, 'b'), (6, 'y'), xp=4), '2 wholes and 2 fifths are left. **2 2/5**')],
        ('4 1/7 − 3/7 =', '3 5/7', '4 5/7'), show=0, use=STR)], short='3 1/5 − 4/5'),
    Q('3 1/4 − 7/8 = 2 10/8 − 7/8 = 2 3/8', '2 3/8', [
    W('2 2/8', 'Used 1/8 for 1/4', 'Changed the 4 to 8 but kept the 1. Then 8 + 1 = 9 eighths and 9 − 7 = 2.', '1/4 is 2 eighths. Change it first.', [
        s('Change 1/4 to eighths', bar2(1, 4, 2, 8, '1/4', '2/8'), 'Cut the fourth into 2. **1/4 = 2/8**'),
        s('Break 1 whole', FB(8, (16, 'b'), (10, 'y')), '8 eighths and 2 eighths. Now I have 2 wholes and **10/8**.'),
        s('Take away 7/8', FB(8, (16, 'b'), (10, 'y'), xp=7), '10 − 7 = 3 eighths. **2 3/8** bags are left.')],
        ('4 1/2 − 5/8 =', '3 7/8', '3 4/8'), use=STR)], short='3 1/4 − 7/8')]

D['g4-subtract-from-a-mixed-number'] = [Q('5 3/8 − 3 = 2 3/8', '2 3/8', [
    W('5 0/8', 'Took 3 from the top number', 'Took away 3 eighths: 3 − 3 = 0. But the 3 is 3 wholes.', '3 is 3 whole bars. Take it from the 5.', [
        s('Show 5 3/8', FB(8, (43, 'b')), 'I have 5 full bars and 3 eighths.'),
        s('Compare 3 and 3/8', TB(['Take away', 'What it is'], ['3', '3 full bars'], ['3/8', '3 small parts'], h=1, hi=[(1, None)]), 'The question says 3. Is it 3 bars or 3 small parts?|3 bars'),
        s('Cross out 3 bars', FB(8, (43, 'b'), xw=3), '2 full bars and 3 eighths are left. **5 3/8 − 3 = 2 3/8**')],
        ('6 2/5 − 2 =', '4 2/5', '6 0/5'), show=2, use=STR),
    W('2', 'Forgot the 3/8', 'Did 5 − 3 = 2 and left out the 3/8. No one took it away.', 'The 3/8 is still there. Write it.', [
        s('Show 5 3/8', FB(8, (43, 'b')), 'I have 5 full bars **and** 3 eighths.'),
        s('Cross out 3 bars', FB(8, (43, 'b'), xw=3), 'Did I take away the 3 eighths?|No'),
        s('Write all that is left', FB(8, (19, 'b')), '2 bars and 3 eighths. **5 3/8 − 3 = 2 3/8**')],
        ('6 2/5 − 2 =', '4 2/5', '4'), use=STR)], short='5 3/8 − 3'),
    Q('2 2/3 − 1/6 = 2 4/6 − 1/6 = 2 3/6', '2 3/6', [
    W('2 1/6', 'Did not change 2/3', 'Wrote 6 at the bottom but kept the 2: 2 − 1 = 1. But 2/3 is 4 sixths.', '2/3 is 4 sixths. Change it first.', [
        s('Compare 2/3 and 1/6', bar2(2, 3, 1, 6, '2/3', '1/6'), 'Thirds and sixths. Are the parts the same size?|No'),
        s('Cut each third in 2', bar2(2, 3, 4, 6, '2/3', '4/6'), '2 thirds, 2 sixths in each: **4** sixths.'),
        s('Take away 1 sixth', FB(6, (12, 'b'), (4, 'y'), xp=1), '2 wholes and 3 sixths are left. **2 2/3 − 1/6 = 2 3/6**')],
        ('3 3/4 − 1/8 =', '3 5/8', '3 2/8'), use=STR)], short='2 2/3 − 1/6')]

# ================================================================ tenths and hundredths
D['g4-add-tenths-and-hundredths-rename-tenths-as-hundredths'] = [Q('5/10 + 9/100 = 50/100 + 9/100 = 59/100', '59/100', [
    W('14/100', 'Added 5 and 9', 'Used 5 tenths as 5 hundredths: 5 + 9 = 14.', '5 tenths are 50 hundredths. Change them first.', [
        s('Color 5 tenths', DG((50, '5/10')), '1 tenth is 1 full column. Color 5 columns.'),
        s('Count the small squares', TB(['Tenths', 'Hundredths'], ['1/10', '10/100'], ['5/10', '50/100'], h=1, hi=[(2, None)]), '10 squares in each column. 5 columns are **50** squares.'),
        s('Color 9 more squares', DG((50, '59/100', 9)), '50 and 9 more. **5/10 + 9/100 = 59/100**')],
        ('4/10 + 3/100 =', '43/100', '7/100'), show=2, use='a hundred grid'),
    W('14/110', 'Added the tops and the bottoms', 'Added the tops and the bottoms: 5 + 9 = 14 and 10 + 100 = 110.', 'Make both hundredths. Add the tops only.', [
        s('Compare the parts', DG((10, '1/10'), (1, '1/100')), 'A tenth is a column. A hundredth is 1 small square.'),
        s('Change the tenths', MM((DG((50, ''), t=1), '5/10'), (DG((50, '')), '50/100')), 'The same amount. **5/10 = 50/100**'),
        s('Color 9 more squares', DG((50, '59/100', 9)), '59 squares out of 100. **5/10 + 9/100 = 59/100**')],
        ('4/10 + 3/100 =', '43/100', '7/110'), show=2, use='a hundred grid')], short='5/10 + 9/100'),
    Q('2/100 + 6/10 = 2/100 + 60/100 = 62/100', '62/100', [
    W('26/100', 'Wrote the digits in order', 'Wrote 2, then 6, as in the question. That uses 2 as tenths and 6 as hundredths.', '6 is the tenths. It makes 60 hundredths.', [
        s('Name each number', TB(['Tenths', 'Hundredths'], ['6', '2'], h=1, z=32), 'Which number is the tenths? **6**. Which is the hundredths? **2**.'),
        s('Color 6 tenths', DG((60, '60/100')), '6 columns are **60** squares.'),
        s('Color 2 more squares', DG((60, '62/100', 2)), '60 and 2 more. **2/100 + 6/10 = 62/100**')],
        ('3/100 + 7/10 =', '73/100', '37/100'), show=2, use='a hundred grid')], short='2/100 + 6/10')]

# ================================================================ multiply
D['g4-multiply-a-unit-fraction-by-an-integer'] = [Q('5 × 1/3 = 5/3 = 1 2/3', '5/3 = 1 2/3', [
    W('5/15', 'Multiplied the bottom too', 'Multiplied the top and the bottom: 5 × 1 = 5 and 5 × 3 = 15. 5/15 is only 1/3 again.', '5 copies of 1 third are 5 thirds.', [
        s('Make 5 copies of 1/3', cop(5, 1, 3, '1/3'), '5 × 1/3 is 1/3, five times.'),
        s('Count the thirds', FB(3, (5, 'b'), num=1), '1, 2, 3, 4, **5** thirds. The parts are still thirds: **5/3**.'),
        s('Make 1 whole', FB(3, (3, 'b'), (2, 'y')), '3 thirds fill 1 whole. 2 thirds are left. **5/3 = 1 2/3**')],
        ('4 × 1/3 =', '4/3 = 1 1/3', '4/12'), use=CIR),
    W('5 1/3', 'Joined 5 and 1/3', 'Wrote the 5 next to 1/3. That is 5 wholes and 1/3, not 5 copies of 1/3.', '× means copies. Count the thirds.', [
        s('Look at 5 1/3', FC((1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 3)), '5 1/3 is 5 full circles and 1/3. That is too much.'),
        s('Make 5 copies of 1/3', cop(5, 1, 3, '1/3'), 'Each circle has only 1 third. Count them: **5 thirds**.'),
        s('Put the thirds together', FB(3, (3, 'b'), (2, 'y')), '1 whole and 2 thirds. **5 × 1/3 = 5/3 = 1 2/3**')],
        ('4 × 1/3 =', '4/3 = 1 1/3', '4 1/3'), use=CIR)], short='5 × 1/3'),
    Q('3 × 3/4 = 9/4 = 2 1/4', '9/4 = 2 1/4', [
    W('6/4', 'Added 3 and 3', 'Added the 3 and the top number: 3 + 3 = 6. We need 3 copies of 3 fourths.', '3 copies of 3 fourths: 3 × 3 = 9.', [
        s('Make 3 copies of 3/4', cop(3, 3, 4, '3/4'), '3 circles. Each one has 3 fourths.'),
        s('Count the fourths', FB(4, (9, 'b'), num=1), '3, 6, **9** fourths. 3 × 3 = 9.'),
        s('Make the wholes', FB(4, (8, 'b'), (1, 'y')), '8 fourths fill 2 wholes. 1 fourth is left. **9/4 = 2 1/4**')],
        ('4 × 3/5 =', '12/5 = 2 2/5', '7/5'), use=CIR)], short='3 × 3/4')]

D['g4-multiply-a-non-unit-fraction-by-an-integer'] = [Q('2/9 × 4 = 8/9', '8/9', [
    W('6/9', 'Added 2 and 4', 'Added the top number and the 4: 2 + 4 = 6. We need 4 groups of 2 ninths.', '4 groups of 2 ninths: 4 × 2 = 8.', [
        s('Make 4 groups of 2/9', FR((2, 9, '2/9'), (2, 9, '2/9', 'y'), (2, 9, '2/9'), (2, 9, '2/9', 'y')), '2/9 × 4 is 2 ninths, 4 times.'),
        s('Put them in one bar', FB(9, (2, 'b'), (2, 'y'), (2, 'b'), (2, 'y'), num=1), 'Count in 2s: 2, 4, 6, **8** ninths.'),
        s('Write the answer', E('4 × 2 = **8**', '2/9 × 4 = **8/9**'), 'Multiply the top by 4. The bottom stays 9. **8/9**')],
        ('2/7 × 3 =', '6/7', '5/7'), use=STR)], short='2/9 × 4'),
    Q('4/5 × 3 = 12/5 = 2 2/5', '12/5 = 2 2/5', [
    W('12/15', 'Multiplied the bottom too', 'Multiplied the top and the bottom by 3: 4 × 3 = 12 and 5 × 3 = 15. 12/15 is less than 1 whole.', 'The parts stay fifths. Multiply the top only.', [
        s('Make 3 groups of 4/5', cop(3, 4, 5, '4/5'), 'Each circle has 4 fifths. Is 3 times that more than 1 whole?|Yes'),
        s('Count the fifths', FB(5, (12, 'b'), num=1), '4, 8, **12** fifths. The parts are still fifths: **12/5**.'),
        s('Make the wholes', FB(5, (10, 'b'), (2, 'y')), '10 fifths fill 2 wholes. 2 fifths are left. **12/5 = 2 2/5**')],
        ('3/4 × 3 =', '9/4 = 2 1/4', '9/12'), use=CIR),
    W('1 7/5', 'Took out only 1 whole', 'The amount is right, but 7/5 is still more than 1 whole. There is one more whole in it.', 'Take out wholes until the top is smaller.', [
        s('Show 1 whole and 7/5', FB(5, (5, 'b'), (7, 'y')), 'Is 7 fifths more than 1 whole?|Yes'),
        s('Take out one more whole', FB(5, (10, 'b'), (2, 'y')), '5 more fifths fill the second bar. 7 − 5 = **2**.'),
        s('Write wholes and parts', PW('12/5', 2, '2/5'), '2 wholes and 2 fifths. **4/5 × 3 = 2 2/5**')],
        ('3/4 × 3 = 9/4. Write a mixed number.', '2 1/4', '1 5/4'), use=STR)], short='4/5 × 3')]

D['g4-multiply-a-mixed-number-by-an-integer'] = [Q('1 1/7 × 3 = 3 3/7', '3 3/7', [
    W('3 1/7', 'Multiplied only the whole', 'Did 1 × 3 = 3 and copied 1/7. But there are 3 groups, so there are 3 sevenths.', 'Multiply the whole and the fraction.', [
        s('Make 3 groups of 1 1/7', FR((8, 7, '1st'), (8, 7, '2nd'), (8, 7, '3rd')), 'Each group has 1 whole and 1 seventh.'),
        s('Multiply both parts', GM([1, '1/7'], ['× 3'], [[3, '3/7']]), '1 × 3 = 3. And 1/7 × 3 = **3/7**.'),
        s('Put them together', FB(7, (21, 'b'), (3, 'y')), '3 wholes and 3 sevenths. **1 1/7 × 3 = 3 3/7**')],
        ('2 1/5 × 3 =', '6 3/5', '6 1/5'), use=STR),
    W('1 3/7', 'Multiplied only the fraction', 'Did 1/7 × 3 = 3/7 and copied the 1. But there are 3 groups, so there are 3 wholes.', 'Multiply the whole and the fraction.', [
        s('Make 3 groups of 1 1/7', FR((8, 7, '1st'), (8, 7, '2nd'), (8, 7, '3rd')), 'How many full bars do you see? **3**, not 1.'),
        s('Multiply both parts', GM([1, '1/7'], ['× 3'], [[3, '3/7']]), '1 × 3 = **3** wholes. And 1/7 × 3 = 3/7.'),
        s('Put them together', FB(7, (21, 'b'), (3, 'y')), '3 wholes and 3 sevenths. **1 1/7 × 3 = 3 3/7**')],
        ('2 1/5 × 3 =', '6 3/5', '2 3/5'), use=STR),
    W('3 3/21', 'Multiplied the bottom too', 'Multiplied everything by 3: 1 × 3 = 3, 1 × 3 = 3 and 7 × 3 = 21. The parts are still sevenths.', '3 copies of 1 seventh are 3 sevenths.', [
        s('Make 3 copies of 1/7', cop(3, 1, 7, '1/7'), 'What are these parts? **Sevenths**.'),
        s('Count the sevenths', FB(7, (3, 'y'), num=1), '1, 2, **3** sevenths. The parts did not get smaller: **3/7**.'),
        s('Add the 3 wholes', FB(7, (21, 'b'), (3, 'y')), '1 × 3 = 3 wholes. **1 1/7 × 3 = 3 3/7**')],
        ('2 1/5 × 3 =', '6 3/5', '6 3/15'), use=STR)])]

# ================================================================ fractions of an amount
D['g4-calculate-a-fraction-of-a-quantity'] = [Q('1/5 of 15 is 3, so 2/5 of 15 is 6', '6', [
    W('3', 'Found only 1 part', 'Wrote 3, the value of 1/5. The question asks for 2/5, so we need 2 parts.', '1 part is 3. 2 parts are 3 + 3.', [
        s('Share 15 into 5 parts', G(3, 3, 3, 3, 3), '15 in 5 equal groups. 1/5 is 1 group: **3**.'),
        s('Color 2 parts', sums('15', (2, '3', 'y'), (3, '3', 'w')), 'The top number is 2. I need **2** parts, not 1.'),
        s('Add the 2 parts', G(3, 3, w=['1/5', '1/5']), '3 and 3. **2/5 of 15 is 6**.')],
        ('1/6 of 18 is 3. Find 2/6 of 18.', '6', '3'), use=CTR),
    W('5', 'Added 3 and 2', 'Added the 2 to the 3: 3 + 2 = 5. The 2 means 2 parts of 3, not 2 more.', '2 parts of 3: 2 × 3.', [
        s('Share 15 into 5 parts', G(3, 3, 3, 3, 3), '15 in 5 equal groups. Each group has **3**.'),
        s('Take 2 groups', G(3, 3, w='1/5'), 'The 2 tells me to take 2 **groups**.'),
        s('Count them', sums('15', (2, '3', 'y'), (3, '3', 'w')), '2 × 3 = 6. **2/5 of 15 is 6**.')],
        ('1/4 of 20 is 5. Find 3/4 of 20.', '15', '8'), use=CTR),
    W('30', 'Multiplied 15 by 2', 'Did 15 × 2 = 30. But 2/5 of 15 is only a part of 15, so it must be less than 15.', '2 parts of 3, not 2 times 15.', [
        s('Look at the whole', sums('15', (5, '3', 'w')), 'All 5 parts are 15. Can 2 parts be 30?|No'),
        s('Color 2 parts', sums('15', (2, '3', 'y'), (3, '3', 'w')), '2/5 is 2 of the 5 parts. Each part is **3**.'),
        s('Add the 2 parts', G(3, 3, w=['1/5', '1/5']), '3 and 3. **2/5 of 15 is 6**.')],
        ('1/6 of 18 is 3. Find 2/6 of 18.', '6', '36'), use=CTR)])]

D['g4-fraction-of-an-amount'] = [Q('40 ÷ 5 = 8, so 4/5 of 40 is 32', '8 and 32', [
    W('8 in both', 'Found only 1 part', 'Did 40 ÷ 5 = 8 and stopped. 8 is 1/5 of 40. We need 4/5.', '1 part is 8. 4 parts are 4 × 8.', [
        s('Share 40 into 5 parts', sums('40', (5, '8', 'w')), '40 ÷ 5 = 8. One part is **8**.'),
        s('Color 4 parts', sums('40', (4, '8', 'y'), (1, '8', 'w')), 'The top number is 4. I need **4** parts.'),
        s('Multiply by 4', L(32, (0, 8, '8'), (8, 16, '8'), (16, 24, '8'), (24, 32, '8')), '4 × 8 = 32. **4/5 of 40 is 32**.')],
        ('Find 3/4 of 20.', '15', '5'), use=CTR),
    W('50', 'Swapped the 4 and the 5', 'Divided by 4 and multiplied by 5: 40 ÷ 4 = 10 and 10 × 5 = 50. A part cannot be more than 40.', 'Divide by the bottom. Multiply by the top.', [
        s('Look at the bottom number', sums('40', (5, '?', 'w')), 'The 5 says: cut 40 into **5** equal parts.'),
        s('Find 1 part', sums('40', (5, '8', 'w')), '40 ÷ 5 = **8**.'),
        s('Take 4 parts', sums('40', (4, '8', 'y'), (1, '8', 'w')), 'The 4 says: take 4 parts. 4 × 8 = 32. **4/5 of 40 is 32**.')],
        ('Find 2/3 of 18.', '12', '27'), use=CTR)], short='4/5 of 40'),
    Q('2/3 of 60 is 40 and 1/3 of 120 is 40', 'True', [
    W('False', 'Looked at one number only', 'Saw that 2/3 is more than 1/3, or that 120 is more than 60, and did not work out the 2 answers.', 'Work out both sides. Then compare.', [
        s('Work out 2/3 of 60', sums('60', (2, '20', 'y'), (1, '20', 'w')), '60 ÷ 3 = 20. Two parts are **40**.'),
        s('Work out 1/3 of 120', sums('120', (1, '40', 'y'), (2, '40', 'w')), '120 ÷ 3 = 40. One part is **40**.'),
        s('Compare the 2 answers', BS('40', '40'), 'Both sides are 40. It is **true**.')],
        ('True or false? 3/4 of 20 is the same as 1/4 of 60.', 'True (15 and 15)', 'False'), use='bars on paper')], short='True or false?')]

D['g4-find-the-whole'] = [Q('1/5 of a number is 9. The whole is 45', '45', [
    W('9 ÷ 5', 'Divided, not multiplied', 'Shared the 9 into 5 parts. But 9 is already 1 of the 5 parts. The whole must be more than 9.', '9 is 1 part. The whole is 5 parts: 5 × 9.', [
        s('Draw 5 equal parts', sums('?', (1, '9', 'y'), (4, '?', 'w')), '1/5 is 1 part. This part is **9**. Is the whole bigger than 9?|Yes'),
        s('Fill all the parts', sums('?', (1, '9', 'y'), (4, '9', 'w')), 'The parts are equal. So each part is **9**.'),
        s('Multiply', sums('45', (5, '9', 'y')), '5 parts of 9: 5 × 9 = 45. The whole is **45**.')],
        ('1/4 of a number is 8. What is the whole?', '32', '2'), use='bars on paper'),
    W('14', 'Added 9 and 5', 'Added the two numbers: 9 + 5 = 14. The 5 is how many parts, not 5 more.', '5 equal parts of 9.', [
        s('Say what the 5 means', sums('?', (5, '', 'w')), 'The 5 says: the whole has **5** equal parts.'),
        s('Fill all the parts', sums('?', (1, '9', 'y'), (4, '9', 'w')), 'One part is 9, so each part is **9**.'),
        s('Count in 9s', L(45, (0, 9, '9'), (9, 18, '9'), (18, 27, '9'), (27, 36, '9'), (36, 45, '9')), '9, 18, 27, 36, 45. The whole is **45**.')],
        ('1/4 of a number is 8. What is the whole?', '32', '12'), use='bars on paper')], short='1/5 is 9'),
    Q('2/7 of a number is 8. The whole is 28', '4 and 28', [
    W('56', 'Used 8 as 1 part', 'Did 8 × 7 = 56. But 8 is the value of 2 parts, not of 1 part.', 'Find 1 part first: 8 ÷ 2 = 4.', [
        s('Draw 7 parts, color 2', BM([(2, '8', 'y')] + [(1, '', 'w')] * 5, [(1, '', 'y'), (1, '', 'y')] + [(1, '', 'w')] * 5, top='?'), '2/7 is 2 parts. **Together** they are 8.'),
        s('Find 1 part', sums('?', (2, '4', 'y'), (5, '?', 'w')), '8 ÷ 2 = 4. One part is **4**.'),
        s('Fill all 7 parts', sums('28', (2, '4', 'y'), (5, '4', 'w')), '7 × 4 = 28. The whole is **28**.')],
        ('2/5 of a number is 6. What is the whole?', '15', '30'), use='bars on paper')], short='2/7 is 8')]

D['g4-use-fractions-as-operators'] = [Q('3/5 of 10 is 6. 10 × 3/5 is 6. Same', 'Same: both are 6', [
    W('Different', 'Thinks × and "of" differ', 'Thinks that × always makes a number bigger, or that × and "of" are two different jobs.', 'With a fraction, × and "of" mean the same.', [
        s('Find 3/5 of 10', sums('10', (3, '2', 'y'), (2, '2', 'w')), '10 ÷ 5 = 2. Three parts are 3 × 2 = **6**.'),
        s('Find 10 × 3/5', FB(5, (30, 'b')), '10 groups of 3 fifths are 30 fifths. They fill **6** bars.'),
        s('Compare the answers', BS('6', '6'), 'Both are 6. They are the **same**.')],
        ('3/4 of 8 and 8 × 3/4. Same or different?', 'Same (6 and 6)', 'Different'), use=CTR),
    W('30/50', 'Multiplied the bottom too', 'Multiplied both numbers by 10: 10 × 3 = 30 and 10 × 5 = 50. 30/50 is less than 1.', '10 groups of 3 fifths are 30 fifths.', [
        s('Name the parts', cop(3, 3, 5, '3/5'), 'Here are 3 of the 10 groups. The parts are **fifths**.'),
        s('Count 10 groups', TB(['Groups', '1', '2', '3', '10'], ['Fifths', '3', '6', '9', '30'], h=1, z=22, hi=[(1, 4)]), '10 × 3 = 30. The parts are still fifths: **30/5**.'),
        s('Make the wholes', FB(5, (30, 'b')), '5 fifths fill 1 bar. 30 ÷ 5 = 6. **10 × 3/5 = 6**. Same.')],
        ('8 × 3/4 =', '6', '24/32'), use=STR),
    W('2', 'Found only 1 part', 'Did 10 ÷ 5 = 2 and stopped. That is 1/5 of 10. We need 3/5.', '1 part is 2. 3 parts are 3 × 2.', [
        s('Share 10 into 5 parts', G(2, 2, 2, 2, 2), '10 in 5 equal groups. 1/5 is 1 group: **2**.'),
        s('Take 3 groups', sums('10', (3, '2', 'y'), (2, '2', 'w')), 'The top number is 3. I need **3** groups.'),
        s('Count them', G(2, 2, 2, w='1/5'), '2, 4, 6. **3/5 of 10 is 6**, the same as 10 × 3/5.')],
        ('Find 2/3 of 12.', '8', '4'), use=CTR)])]

# ================================================================ decimals
D['g4-decimals-up-to-2-decimal-places'] = [Q('0 ones, 5 tenths, 6 hundredths = 0.56', '0.56', [
    W('0.65', 'Put the digits in wrong places', 'Put the 6 in the tenths and the 5 in the hundredths.', 'Tenths come first after the point.', [
        s('Name the places', PC(['', '', '']), 'Read with me: ones, point, **tenths**, **hundredths**.'),
        s('Put each digit in its place', PC(['0', '5', '6'], hi=1), '5 tenths: put the 5 under **Tenths**. 6 goes under Hundredths.'),
        s('Check with a grid', DG((50, '0.56', 6)), '5 full columns and 6 small squares. The number is **0.56**.')],
        ('Write 0 ones, 3 tenths and 8 hundredths.', '0.38', '0.83'), use='a place value chart'),
    W('5.6', 'Left out the 0 ones', 'Skipped the 0 and put the 5 in the ones: that is 5 ones and 6 tenths.', '0 ones: write 0 before the point.', [
        s('Start with the ones', PC(['0', '', ''], hi=0), 'How many ones? **0**. I write 0, then the point.'),
        s('Put in the other digits', PC(['0', '5', '6'], hi=1), '5 tenths, then 6 hundredths.'),
        s('Check the size', DG((50, '0.56', 6)), 'It is a part of 1 grid, less than 1. The number is **0.56**.')],
        ('Write 0 ones, 3 tenths and 8 hundredths.', '0.38', '3.8'), use='a place value chart')], short='Write the number'),
    Q('The 7 in 3.07 is worth 0.07', '0.07', [
    W('0.7', 'Said 7 tenths', 'Forgot the 0 in the tenths and used the 7 as 7 tenths.', 'The 7 is in the hundredths.', [
        s('Put 3.07 in the chart', PC(['3', '0', '7'], hi=2), 'Which place is the 7 in? **Hundredths**.'),
        s('Compare the two sizes', DG((70, '0.7'), (7, '0.07')), '7 tenths are 7 columns. 7 hundredths are **7 small squares**.'),
        s('Write the value', PC(['0', '0', '7'], hi=2), '0 ones, 0 tenths, 7 hundredths. The value is **0.07**.')],
        ('What is the value of the 4 in 6.04?', '0.04', '0.4'), show=0, use='a place value chart'),
    W('7', 'Read the digit only', 'Gave the digit, not its value. 7 is more than the number 3.07.', 'Say the digit and its place.', [
        s('Put 3.07 in the chart', PC(['3', '0', '7'], hi=2), 'The digit is 7. Its place is **hundredths**.'),
        s('Show 7 hundredths', DG((7, '7/100')), '7 small squares out of 100. Is that 7 ones?|No'),
        s('Write the value', PC(['0', '0', '7'], hi=2), 'Seven hundredths. The value is **0.07**.')],
        ('What is the value of the 4 in 6.04?', '0.04', '4'), use='a place value chart')], short='Value of the 7')]

D['g4-equivalent-fractions-and-decimals-tenths'] = [Q('3/10 = 0.3', '0.3', [
    W('3.10', 'Copied the 3 and the 10', 'Wrote both numbers with a point in the middle: 3.10. That is more than 3 wholes.', '3/10 is 0 wholes and 3 tenths.', [
        s('Color 3 tenths', DG((30, '3/10'), t=1), 'Is it more than 1 whole or less than 1 whole?|Less'),
        s('Put it in the chart', PC(['0', '3'], hi=1, heads=('Ones', 'Tenths')), '0 ones and 3 tenths. The place tells us "tenths", so no 10.'),
        s('Find it on a line', NL(0, 1, .1, t=[(0, '0'), (.5, '0.5'), (1, '1')], m=[(.3, '0.3', 'r')]), '3 jumps of 1 tenth from 0. **3/10 = 0.3**')],
        ('Write 7/10 as a decimal.', '0.7', '7.10'), use='a place value chart'),
    W('0.03', 'Wrote hundredths', 'Put the 3 one place too far to the right. 0.03 is 3 hundredths.', 'Tenths is the first place after the point.', [
        s('Name the places', PC(['', '', ''], hi=1), 'The **first** place after the point is tenths.'),
        s('Compare the two', DG((30, '0.3'), (3, '0.03')), '3 tenths are 3 columns. 0.03 is only 3 small squares.'),
        s('Put in the 3', PC(['0', '3', ''], hi=1), '3 tenths. **3/10 = 0.3**')],
        ('Write 7/10 as a decimal.', '0.7', '0.07'), use='a place value chart')], short='3/10'),
    Q('2 7/10 = 2.7', '2.7', [
    W('0.7', 'Forgot the 2 wholes', 'Changed only the fraction: 7/10 = 0.7. The 2 wholes are missing.', 'The 2 wholes go before the point.', [
        s('Show 2 7/10', FB(10, (20, 'b'), (7, 'y')), '2 full bars and 7 tenths. Is it more than 1?|Yes'),
        s('Put it in the chart', PC(['2', '7'], hi=0, heads=('Ones', 'Tenths')), 'The 2 wholes go in the **ones**. The 7 goes in the tenths.'),
        s('Find it on a line', NL(0, 3, .1, big=1, t=[(0, '0'), (1, '1'), (2, '2'), (3, '3')], m=[(2.7, '2.7', 'r')]), '2 wholes, then 7 tenths more. **2 7/10 = 2.7**')],
        ('Write 3 9/10 as a decimal.', '3.9', '0.9'), use='a place value chart')], short='2 7/10')]

D['g4-equivalent-fractions-and-decimals-hundredths'] = [Q('3/100 = 0.03 and 0.06 = 6/100', '0.03 and 6/100', [
    W('0.3', 'Put the 3 in the tenths', 'Wrote the 3 just after the point. 0.3 is 3 tenths, 10 times as big as 3/100.', 'Hundredths is the second place. Write 0 tenths.', [
        s('Color 3 squares', DG((3, '3/100'), (30, '3/10')), '3 hundredths are 3 small squares, not 3 columns.'),
        s('Put it in the chart', PC(['0', '0', '3'], hi=2), 'The 3 goes under **Hundredths**. There are 0 tenths.'),
        s('Write the decimal', E('3/100 = **0.03**'), 'Zero point zero three. **3/100 = 0.03**')],
        ('Write 7/100 as a decimal.', '0.07', '0.7'), use='a place value chart'),
    W('3.100', 'Copied the 3 and the 100', 'Wrote both numbers with a point in the middle. 3.100 is more than 3 wholes.', '3/100 is 0 ones, 0 tenths, 3 hundredths.', [
        s('Color 3 hundredths', DG((3, '3/100')), 'Is it more than 1 whole or less than 1 whole?|Less'),
        s('Put it in the chart', PC(['0', '0', '3'], hi=2), 'The place says "hundredths", so we do not write 100.'),
        s('Write the decimal', E('3/100 = **0.03**'), '0 ones, 0 tenths, 3 hundredths. **3/100 = 0.03**')],
        ('Write 7/100 as a decimal.', '0.07', '7.100'), use='a place value chart'),
    W('6/10', 'Read 0.06 as 6 tenths', 'Did not look at the 0 in the tenths. 6/10 is 0.6, not 0.06.', 'Find the place of the 6.', [
        s('Put 0.06 in the chart', PC(['0', '0', '6'], hi=2), 'Which place is the 6 in? **Hundredths**.'),
        s('Compare the two', DG((60, '6/10'), (6, '6/100')), '6 tenths are 6 columns. 6 hundredths are 6 small squares.'),
        s('Write the fraction', E('0.06 = **6/100**'), 'Say the decimal: 6 hundredths. **0.06 = 6/100**')],
        ('Write 0.08 as a fraction.', '8/100', '8/10'), show=0, use='a place value chart')])]

D['g4-equivalent-fractions-and-decimals'] = [Q('7/20 = 0.35 and 4/5 = 0.8', '0.35 and 0.8', [
    W('0.7', 'Copied the 7', 'Wrote the top number after the point. 0.7 is 7 tenths, but these are twentieths.', 'Change 7/20 to hundredths first.', [
        s('Compare 7/20 and 7/10', bar2(7, 20, 7, 10, '7/20', '7/10'), 'Are 7 twentieths as long as 7 tenths?|No'),
        s('Change to hundredths', TB(['Twentieths', 'Hundredths'], ['1/20', '5/100'], ['7/20', '35/100'], h=1, hi=[(2, None)]), '20 × 5 = 100, so 7 × 5 = 35. **7/20 = 35/100**'),
        s('Write the decimal', DG((30, '0.35', 5)), '35 squares: 3 tenths and 5 hundredths. **7/20 = 0.35**')],
        ('Write 9/20 as a decimal.', '0.45', '0.9'), use='a hundred grid'),
    W('7.20', 'Copied the 7 and the 20', 'Wrote both numbers with a point in the middle. 7.20 is more than 7 wholes, but 7/20 is less than 1.', 'Make the bottom 100. Then read the hundredths.', [
        s('Draw 7/20', FB(20, (7, 'b')), 'Is it more than 1 whole or less than 1 whole?|Less'),
        s('Change to hundredths', TB(['Twentieths', 'Hundredths'], ['1/20', '5/100'], ['7/20', '35/100'], h=1, hi=[(2, None)]), '20 × 5 = 100, so 7 × 5 = 35. **7/20 = 35/100**'),
        s('Write the decimal', PC(['0', '3', '5']), '35 hundredths are 3 tenths and 5 hundredths. **0.35**')],
        ('Write 9/20 as a decimal.', '0.45', '9.20'), use='a hundred grid'),
    W('0.45', 'Used the digits of 4/5', 'For 4/5, wrote the 4 and the 5 after the point. 0.45 is less than half, but 4/5 is more than half.', 'Change 4/5 to tenths first.', [
        s('Draw 4/5', FR((4, 5, '4/5'), (1, 2, '1/2', 'y')), 'Is 4/5 more than half?|Yes'),
        s('Cut the fifths into tenths', bar2(4, 5, 8, 10, '4/5', '8/10'), '1 fifth is 2 tenths. 4 fifths are **8 tenths**.'),
        s('Write the decimal', PC(['0', '8'], hi=1, heads=('Ones', 'Tenths')), '0 ones and 8 tenths. **4/5 = 0.8**')],
        ('Write 3/5 as a decimal.', '0.6', '0.35'), use=STR)])]

# ================================================================ lines
RAY3 = dict(w=[(18, 37, 'A'), (18, 87, 'B'), (18, 137, 'C')], W=250, H=160)
def L3(a='k', b='k', c='k'): return LN((52, 30, 232, 30, a, 'a'), (52, 80, 232, 80, b, 'd'), (52, 130, 232, 130, c, 'r'), **RAY3)
def RS(end, c='b', far=0): return LN((40 - far, 110 + far / 3, 200 + far, 56 - far / 3, c, end), w=[(40, 92, 'R'), (200, 40, 'S')], W=250, H=140)
D['g4-points-lines-line-segments-and-rays'] = [Q('C is the ray: 1 end point, 1 arrow', 'C', [
    W('A', 'Picked the line', 'Picked A because it has arrows. Two arrows mean it goes on both ways: that is a line.', 'A ray starts at a point and has only 1 arrow.', [
        s('Say what an arrow means', LN((30, 60, 220, 60, 'k', 'a'), W=250, H=110), 'An arrow means: it goes on and on. This goes on **both** ways: a line.'),
        s('Think of a flashlight', LN((30, 60, 220, 60, 'r', 'r'), w=[(30, 98, 'start')], W=250, H=110), 'Light starts at 1 point and goes on **one** way: a ray.'),
        s('Count the arrows', L3(c='r'), 'A has 2 arrows. B has 0. C has 1 arrow and a start. The ray is **C**.')],
        ('Draw a line, a segment and a ray. Which is the ray?', 'the one with 1 arrow', 'the one with 2 arrows'), use='a flashlight'),
    W('B', 'Picked the line segment', 'Picked B because it has 2 end points. It stops at both ends: that is a line segment.', 'A ray does not stop. Look for 1 arrow.', [
        s('Look at the ends of B', LN((30, 60, 220, 60, 'k', 'd'), w=[(30, 98, 'stop'), (220, 98, 'stop')], W=250, H=110), 'A point at each end. It **stops** both ways: a line segment.'),
        s('Look for start and go', LN((30, 60, 220, 60, 'r', 'r'), w=[(34, 98, 'start'), (212, 98, 'go on')], W=250, H=110), 'A ray starts at a point and goes on **one** way.'),
        s('Find it', L3(c='r'), 'C has a start and 1 arrow. The ray is **C**.')],
        ('Draw a line, a segment and a ray. Which is the ray?', 'the one with 1 arrow', 'the one with no arrows'), use='a flashlight')], short='Circle the ray'),
    Q('A straight line segment from R to S, no arrows', 'R to S, no arrows', [
    W('Drew 2 arrows', 'Drew a line, not a segment', 'Drew past R and S and put arrows. That goes on both ways: it is a line.', 'A segment stops at both points. No arrows.', [
        s('Look at the arrows', RS('a', 'k', 24), 'The arrows say: it goes on. Does a segment go on?|No'),
        s('Put a finger on R and S', LN((40, 110, 200, 56, 'x', 'd'), w=[(40, 92, 'stop'), (200, 40, 'stop')], W=250, H=140), 'Start at one point. **Stop** at the other.'),
        s('Draw from R to S', RS('d'), 'Use a ruler. Start at R, stop at S. **No arrows**.')],
        ('Mark points K and L. Draw a line segment KL.', 'stops at K and at L', 'arrows past K and L'), show=2, use='a ruler')], short='Draw a segment')]

# ================================================================ angles in shapes
HEX = [polar(75, 65, 62, a) for a in (120, 60, 0, 300, 240, 180)]; PEN = [polar(70, 70, 66, a) for a in (90, 18, 306, 234, 162)]
PAR = [(40, 0), (165, 0), (125, 90), (0, 90)]; OBT = [(34, 0), (150, 40), (0, 40)]; RCT = [(0, 0), (150, 0), (150, 90), (0, 90)]; EQT = [(60, 0), (120, 104), (0, 104)]; RTR = [(0, 0), (120, 95), (0, 95)]
def obt(P, *i, **o): return fig(P, [(k, '', RED) for k in i], **o)
def sqs(P, *i, **o): return fig(P, [(k, '', 'sq') for k in i], **o)
BB, DD, FF, HH, GG, EE = obt(HEX, 0, 1, 2, 3, 4, 5, name='B'), obt(PAR, 0, 2, name='D'), fig(OBT, [(0, '', RED)], k=1.1, more=''), obt(PEN, 0, 1, 2, 3, 4, name='H'), sqs(RCT, 0, 1, 2, 3, name='G'), fig(EQT, [(i, '', BLUE) for i in range(3)], name='E')
FF['s'] += tx(96, 50, 'F', 22, INK); FOUR = row(BB, DD, FF, HH, per=2, H=145)
D['g4-classify-angles'] = [Q('Obtuse angle: shapes B, D, F and H', 'B, D, F and H', [
    W('B, D and H', 'Missed the triangle F', 'Saw the 2 small angles of F and stopped. The angle at the top of F is obtuse.', 'Check every corner. One obtuse angle is enough.', [
        s('Use a paper corner', AN((90, 'right'), (120, 'obtuse')), 'A paper corner is 90°. An **obtuse** angle opens wider.'),
        s('Check each corner of F', fig(OBT, [(0, 'wide', RED)], k=1.6, r=18), 'Put the corner at the top. The angle is **wider**. It is obtuse.'),
        s('Count F too', FOUR, 'One obtuse angle is enough. **B, D, F and H**.')],
        ('Draw a triangle with a 120° angle. An obtuse angle?', 'yes', 'no'), use='a paper corner'),
    W('Picked G', 'Thinks a right angle is obtuse', 'Picked the rectangle. All 4 of its angles are right angles: 90°, not more.', 'Obtuse is more than 90°.', [
        s('Put a paper corner on G', sqs(RCT, 0, 1, 2, 3), 'The paper corner **fits**. All 4 angles are right angles.'),
        s('Compare right and obtuse', AN((90, '90°'), (130, 'more than 90°')), 'Obtuse is **wider** than the paper corner.'),
        s('Find a wide corner', row(DD, GG), 'D has 2 wide corners. G has none. **B, D, F and H**.')],
        ('Does a square have an obtuse angle?', 'no', 'yes'), use='a paper corner'),
    W('Picked E', 'Thinks slanted means obtuse', 'Picked the triangle with 3 equal sides. Its sides are slanted, but all 3 angles are smaller than 90°.', 'Look at how wide the corner opens.', [
        s('Look at the corners of E', fig(EQT, [(0, '', BLUE), (1, '', BLUE), (2, '', BLUE)]), 'Each corner is **smaller** than a paper corner. They are acute.'),
        s('Compare E and F', row(EE, FF), 'Which triangle has a wide corner? **F**.'),
        s('Name the shapes', FOUR, 'These 4 have a wide corner. **B, D, F and H**.')],
        ('Draw a triangle with 3 equal sides. An obtuse angle?', 'no', 'yes'), use='a paper corner')])]

D['g4-understand-and-use-degrees'] = [Q('12 to 6 is 180°. A three-quarter turn is 270°', '180° and 270°', [
    W('30', 'Gave the minutes', 'From 12 to 6 is 30 **minutes**. The question asks for degrees, the size of the turn.', 'Count quarter turns. Each one is 90°.', [
        s('Show 1 quarter turn', dial(1), 'From 12 to 3 is a square corner: **90°**.'),
        s('Turn to the 6', dial(2), 'One more quarter turn. 90 + 90 = **180**. It turns **180°**.'),
        s('Turn to the 9', dial(3), 'Three quarter turns: 180 + 90 = 270. It is **270°**.')],
        ('The minute hand turns from 12 to 3. How many degrees?', '90°', '15°'), use='a big clock'),
    W('90', 'Stopped at a quarter turn', 'Gave 90°, a right angle. That is the turn from 12 to 3, not to 6.', '12 to 6 is 2 quarter turns: 90 + 90.', [
        s('Show 90°', dial(1), '90° stops at the **3**. Are we at the 6?|No'),
        s('Add one more', dial(2), '90 + 90 = 180. From 12 to 6 is **180°**, a half turn.'),
        s('Now three quarters', dial(3), '90 + 90 + 90 = 270. A three-quarter turn is **270°**.')],
        ('The minute hand turns from 12 to 9. How many degrees?', '270°', '90°'), use='a big clock'),
    W('6', 'Read the number on the clock', 'Gave the number where the hand stops. From one number to the next is 30°.', 'Each number is a turn of 30°.', [
        s('Turn to the 1', dial(1, 30), 'From 12 to 1 the hand turns **30°**, not 1°.'),
        s('Turn to the 6', dial(6, 30), '6 turns of 30: 6 × 30 = 180. It turns **180°**.'),
        s('Check with quarters', dial(3), 'Two quarters are 180°. Three quarters are **270°**.')],
        ('The minute hand turns from 12 to 3. How many degrees?', '90°', '3°'), use='a big clock')])]

SMALL = lambda *m: NL(50, 60, 1, big=5, t=[(50, '50'), (55, '55'), (60, '60')], m=list(m))
D['g4-measure-angles-up-to-180'] = [Q('The angle is 55°', '55°', [
    W('125°', 'Read the wrong scale', 'Read the scale that starts on the other side. 125° is obtuse, but this angle is acute.', 'Start at the 0 on the arm of the angle.', [
        s('Acute or obtuse?', AN((55, 'our angle'), (90, '90°')), 'Our angle is smaller than a square corner. So it is **less** than 90°.'),
        s('Find 0 on the arm', prot(55, hi='out'), 'The arm lies on the left. Read the scale with **0 on the left**.'),
        s('Follow that scale', prot(55, hi='out', two=0, tip='55°'), '0, 10, 20 ... 50, and 5 more. The angle is **55°**.')],
        ('The angle is acute. The 2 scales say 40 and 140. Which?', '40°', '140°'), use=PRO),
    W('50°', 'Skipped the small lines', 'Read the last number, 50, and stopped. The arm goes past it by 5 small lines.', 'Read the number, then count the small lines.', [
        s('Read the last number', prot(55, hi='out', two=0), 'The arm passes **50** but does not get to 60.'),
        s('Count the small lines', SMALL((50, '50', 'b'), (55, '?', 'r')), 'Each small line is 1°. From 50: 51, 52, 53, 54, **55**.'),
        s('Write the size', prot(55, hi='out', two=0, tip='55°'), '50 and 5 more. The angle is **55°**.')],
        ('The arm is 5 small lines past 30. What is the angle?', '35°', '30°'), use=PRO),
    W('65°', 'Counted on from 60', 'Used the 60 and counted 5 more: 60 + 5 = 65. But the arm comes before 60.', 'The arm is between 50 and 60. Start at 50.', [
        s('Which 2 numbers?', prot(55, hi='out', two=0), 'The arm is between **50** and **60**.'),
        s('Start at the smaller one', SMALL((55, '55', 'r')), 'From 50, count up to the arm: 5 lines. 60 is too far.'),
        s('Write the size', prot(55, hi='out', two=0, tip='55°'), '50 and 5 more. The angle is **55°**.')],
        ('The arm is halfway between 30 and 40. What is the angle?', '35°', '45°'), use=PRO)])]

D['g4-draw-lines-and-angles-accurately'] = [Q('Draw a 75° angle: it is acute', '75°', [
    W('Drew 105°', 'Used the wrong scale', 'Marked 75 on the scale that starts on the other side. The angle came out as 105°, obtuse.', 'Use the scale with 0 on your line.', [
        s('Think first', AN((75, '75°'), (90, '90°')), '75° is less than 90°. My angle must be **acute**.'),
        s('Find 0 on the line', prot(0, 'r', hi='in'), 'The line goes to the right. Use the scale with **0 on the right**.'),
        s('Count up to 75', prot(75, 'r', hi='in', tip='75°'), '10, 20 ... 70, and 5 more. Make a dot. Join it: **75°**.')],
        ('Draw a 60° angle. Is it acute or obtuse?', 'acute', 'obtuse (120°)'), use=PRO),
    W('Drew 70°', 'Stopped at 70', 'Made the dot at 70 and forgot the 5 small lines after it.', '75 is 5 small lines after 70.', [
        s('Find 70', prot(70, 'r', hi='in'), 'Here is 70. I need 75. How many more?|5'),
        s('Count 5 small lines', NL(70, 80, 1, big=5, t=[(70, '70'), (75, '75'), (80, '80')], m=[(75, 'dot', 'r')]), 'Each small line is 1°. 71, 72, 73, 74, **75**. Make the dot here.'),
        s('Join and check', prot(75, 'r', hi='in', tip='75°'), 'Draw from the end of the line to the dot. **75°**')],
        ('Draw a 45° angle. How many small lines after 40?', '5', '0 (drew 40°)'), use=PRO)], short='Draw 75°'),
    Q('A 110° angle is obtuse', 'obtuse', [
    W('acute', 'Read the wrong scale', 'Read 70 on the other scale, so called it acute. Or mixed up the words acute and obtuse.', 'Acute is less than 90°. Obtuse is more.', [
        s('Compare with 90°', AN((90, '90°'), (110, '110°')), 'Is 110 more than 90 or less than 90?|More'),
        s('Say the 2 words', AN((45, 'acute'), (130, 'obtuse')), 'Acute: smaller than a square corner. **Obtuse**: wider.'),
        s('Look at the angle', prot(110, 'r', hi='in', tip='110°'), 'It opens past 90. A 110° angle is **obtuse**.')],
        ('A 130° angle. Is it acute or obtuse?', 'obtuse', 'acute'), show=0, use='a paper corner')], short='110°: acute or obtuse?')]

HOUSE = [(40, 0), (80, 69.3), (80, 149.3), (0, 149.3), (0, 69.3)]
def same_sides(P, **o): return fig(P, red=range(len(P)), **o)
def regs(P, w, c=RED, **o): return fig(P, [(i, x, c) for i, x in enumerate(w)], r=13, d_=27, z=16, **o)
D['g4-regular-and-irregular-polygons'] = [Q('Regular: equal sides and equal angles', 'equal sides, equal angles', [
    W('Wrote only 1 rule', 'Forgot the angles', 'Knows that all the sides are equal, but left out the angles. There are 2 rules.', 'Check the sides. Then check the angles.', [
        s('Check the sides', same_sides(PEN), 'Rule 1: all the sides are **equal**.'),
        s('Check the angles', regs(PEN, ['108°'] * 5, k=1.5), 'Rule 2: all the angles are **equal**.'),
        s('Say both rules', TB(['Sides', 'Angles', 'Name'], ['equal', 'equal', 'regular'], h=1), 'Equal sides **and** equal angles. Then it is regular.')],
        ('What are the 2 things to check in a regular polygon?', 'sides and angles', 'only the sides'), use='a ruler and a protractor'),
    W('straight', 'Wrote a rule for all polygons', 'Wrote that the sides are straight. That is true for every polygon, not only for regular ones.', 'Regular means equal, not straight.', [
        s('Look at this polygon', fig([(0, 20), (70, 0), (160, 40), (110, 100), (20, 90)]), 'The sides are straight. Are they all the same length?|No'),
        s('Now look at this one', same_sides(PEN), 'All 5 sides are the same length: **equal**.'),
        s('Say both rules', TB(['Sides', 'Angles', 'Name'], ['equal', 'equal', 'regular'], h=1), 'All the sides are equal. All the angles are **equal**.')],
        ('A rectangle is 6 cm by 3 cm. Regular or irregular?', 'irregular', 'regular (straight)'), use='a ruler')], short='The 2 rules'),
    Q('5 equal sides, angles not equal: irregular', 'irregular', [
    W('regular', 'Looked only at the sides', 'Saw 5 equal sides and stopped. The angles must be equal too.', 'Equal sides are not enough. Check the angles.', [
        s('Check the sides', same_sides(HOUSE), 'All 5 sides are the same length. That is the first rule.'),
        s('Check the angles', regs(HOUSE, ['60°', '150°', '90°', '90°', '150°'], k=1.5), '60°, 150°, 90°. Are the angles all equal?|No'),
        s('Write the name', TB(['Sides', 'Angles', 'Name'], ['equal', 'not equal', 'irregular'], h=1, hi=[(1, 1)]), 'One rule is missing. The shape is **irregular**.')],
        ('4 equal sides, but not equal angles. What is it?', 'irregular', 'regular'), use='a protractor')], short='5 equal sides')]

def par(red): return fig(PAR, red=red, name='B')
D['g4-sort-shapes-by-lines-and-angles'] = [Q('Parallel sides and no right angles: B', 'B', [
    W('A', 'Checked only 1 thing', 'A has parallel sides, but it also has 4 right angles. The shape must fit both things.', 'Check both things: parallel sides, then angles.', [
        s('Look for parallel sides', row(fig(RCT, red=(0, 2), name='A'), par((0, 2))), 'The red sides never meet. A and B have parallel sides.'),
        s('Look for right angles', row(sqs(RCT, 0, 1, 2, 3, name='A'), fig(PAR, name='B')), 'A has 4 square corners. B has **none**.'),
        s('Check both things', TB(['', 'Parallel', 'No right angles'], ['A', 'yes', 'no'], ['B', 'yes', 'yes'], ['C', 'no', 'no'], h=1, z=21, hi=[(2, None)]), 'Only **B** has yes and yes.')],
        ('Draw a square and a slanted shape like B. Which one fits?', 'the slanted shape', 'the square'), use='a paper corner'),
    W('C', 'Saw the slanted side', 'Picked C because one side is slanted. But C has a square corner, and no 2 of its sides are parallel.', 'Slanted is not the rule. Check both things.', [
        s('Check C for parallel sides', fig(RTR, name='C'), 'Make the sides longer. All the sides meet. **No** parallel sides.'),
        s('Check C for right angles', sqs(RTR, 2, name='C'), 'The paper corner fits here. C **has** a right angle.'),
        s('Check B', par((0, 2)), 'Parallel sides: yes. Square corners: none. The answer is **B**.')],
        ('Draw a triangle and a slanted shape like B. Which one fits?', 'the slanted shape', 'the triangle'), show=2, use='a paper corner')])]

# ================================================================ symmetry
HS = [(10, 70), (85, 14), (160, 70), (160, 150), (10, 150)]
def house(line='', flip=False, no=False, half=False):
    """The house of the exit slide. line = 'v', 'h' or 'd' (corner to corner), flip = the folded half dashed, half = the left half colored, no = a red cross beside it."""
    P = lambda Q_: 'M' + 'L'.join(f'{x} {y}' for x, y in Q_) + 'Z'; o = f"<path d='{P(HS)}' fill='#FBE0DE' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
    if half: o += f"<path d='{P([(10, 70), (85, 14), (85, 150), (10, 150)])}' fill='{YEL}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
    if flip: o += f"<path d='{P([(10, 94), (10, 82), (160, 82), (160, 94), (85, 150)])}' fill='{YEL}' fill-opacity='.75' stroke='{RED}' stroke-width='3' stroke-dasharray='6 5'/>"
    o += {'v': ln(85, 2, 85, 162, RED, 4, '9 6'), 'h': ln(0, 82, 172, 82, RED, 4, '9 6'), 'd': ln(4, 153.2, 166, 66.8, RED, 4, '9 6'), '': ''}[line]
    if no: o += ln(196, 60, 232, 96, RED, 7) + ln(232, 60, 196, 96, RED, 7)
    return SV(240 if no else 174, 166, o)
D['g4-lines-of-symmetry'] = [Q('The house shape has 1 line of symmetry', '1', [
    W('2', 'Added a line across', 'Drew a line up and down, and one across. When we fold across, the roof does not match the flat base.', 'Fold on the line. Both halves must match.', [
        s('Fold up and down', house('v', half=True), 'Fold on the line. The two sides match. **Yes**.'),
        s('Fold across', house('h', flip=True, no=True), 'The roof is a point and the base is flat. They do **not** match.'),
        s('Count the lines that work', house('v'), 'Only the line up and down works. The answer is **1**.')],
        ('Draw a heart. How many lines of symmetry?', '1', '2'), use='a paper shape to fold'),
    W('5', 'Drew a line from each corner', 'Drew 1 line for each of the 5 corners. A regular pentagon has 5 lines. This shape does not.', 'Test each line: fold it.', [
        s('Test a line from a corner', house('d', no=True), 'Fold on this line. Do the two halves match?|No'),
        s('Test the line from the top', house('v', half=True), 'Fold on this line. The left side lands on the right side. **Yes**.'),
        s('Count the lines that work', house('v'), 'Only 1 line works. The answer is **1**.')],
        ('A triangle has sides 6, 6 and 4 cm. How many lines?', '1', '3'), use='a paper shape to fold')])]

# ================================================================ missing lengths and angles
LS = [(0, 0), (4, 0), (4, 2), (9, 2), (9, 6), (0, 6)]
def LX(words, red=()): return fig(LS, words=words, red=red, k=23, ins=(1,))
ALLW = {0: '4 cm', 1: '2 cm', 2: 'a', 3: 'b', 4: '9 cm', 5: '6 cm'}
D['g4-lengths-and-angles-in-shapes'] = [Q('Corner of a rectangle: 90° − 28° = 62°', '62', [
    W('152', 'Took 28 from 180', 'Did 180 − 28 = 152, as on a straight line. But the corner of a rectangle is only 90°.', 'A square corner is 90°. Take 28 from 90.', [
        s('Look at the corner', sqs(RCT, 3, more=ln(10, 100, 160, 10, INK, 4)), 'A rectangle has square corners. The whole corner is **90°**.'),
        s('Show the 2 parts', AP(28, 62, w=['28°', 'a']), '28° and a fill the corner. Together they are 90°.'),
        s('Subtract', PW('90°', '28°', '62°'), '90 − 28 = 62. Angle a is **62°**.')],
        ('A square corner is cut into 35° and b. Find b.', '55°', '145°'), use='a paper corner'),
    W('72', 'Forgot the exchange', 'Used the right rule, 90 − 28. Did 10 − 8 = 2 in the ones, but did 9 − 2 in the tens, not 8 − 2.', 'You exchanged 1 ten. 9 tens are now 8 tens.', [
        s('Write the rule', AP(28, 62, w=['28°', 'a']), 'The corner is 90°. I do 90 − 28.'),
        s('Exchange 1 ten', C(90, 28, M, top={0: '8', 1: '10'}, cr=[0, 1], hi=0), '0 ones is not enough. 1 ten makes 10 ones. **8** tens are left.'),
        s('Subtract each column', C(90, 28, M, top={0: '8', 1: '10'}, cr=[0, 1], ans='62'), '10 − 8 = 2 and 8 − 2 = 6. Angle a is **62°**.')],
        ('90 − 35 =', '55', '65'), use=BLOCKS)], short='Find angle a'),
    Q('a = 9 − 4 = 5 cm and b = 6 − 2 = 4 cm', '5 and 4', [
    W('a = 13', 'Added the lengths', 'Added 9 + 4 = 13. But 9 cm is the whole length. Side a is only a part of it.', 'The long side is the whole. Subtract.', [
        s('Find the whole length', LX(ALLW, red=(4,)), 'The bottom goes all the way across: **9 cm**.'),
        s('Find its 2 parts', BM([(9, '9 cm', 'b')], [(4, '4 cm', 'y'), (5, 'a', 'w')]), '4 cm and a together are as long as 9 cm.'),
        s('Subtract', LX({**ALLW, 2: '5 cm', 3: '4 cm'}, red=(2,)), '9 − 4 = 5, so a is **5 cm**. 6 − 2 = 4, so b is **4 cm**.')],
        ('An L shape is 10 cm long. One part is 3 cm. The other part?', '7 cm', '13 cm'), use='squared paper')], short='Find a and b')]

D['g4-estimate-angles'] = [Q('The best estimate is 140°', 'c) 140°', [
    W('a) 40°', 'Did not see it is obtuse', 'Looked at the space on the other side of the arm, or did not see that the angle is wider than 90°.', 'Compare with a square corner first.', [
        s('Look at the arc', AN((140, '')), 'The arc shows the angle. Put your finger on it.'),
        s('Compare with 90°', AN((90, '90°'), (140, 'our angle')), 'Is our angle wider than a square corner? **Yes**. So it is more than 90°.'),
        s('Look at 40°', AN((40, '40°'), (140, '140°')), '40° is narrow. Our angle is wide. The best estimate is **140°**.')],
        ('Open 2 pencils wider than a square corner. 50° or 130°?', '130°', '50°'), use='a paper corner'),
    W('b) 90°', 'Thinks it is a right angle', 'Gave the angle we know best. But a paper corner does not fit: the arm goes far past it.', 'Lay a paper corner on the angle.', [
        s('Lay a paper corner on it', AP(90, 50, 40, w=['90°', 'more', '']), 'The corner covers 90°. There is still **more** to cover.'),
        s('Think about the extra', AN((90, '90°'), (140, 'our angle')), 'The extra part is about half of a square corner, about 50°.'),
        s('Choose', AN((140, '140°')), '90 + 50 = 140. The best estimate is **140°**.')],
        ('Open 2 pencils almost to a straight line. 90° or 160°?', '160°', '90°'), use='a paper corner')])]

# ================================================================ calculate angles
D['g4-calculate-angles-around-a-point'] = [Q('360 − 90 − 90 = 180, so x is 180°', '180', [
    W('90', 'Copied the 90', 'Wrote the same size as the other 2 angles. But x is much bigger than 90°.', 'All the angles together make 360°.', [
        s('Look at the 3 parts', AP(90, 180, 90, w=['90°', 'x', '90°']), 'Is x the same size as the others?|No, it is bigger'),
        s('Say the whole turn', BM([(360, '360°', 'b')], [(90, '90°', 'y'), (90, '90°', 'y'), (180, 'x', 'w')]), 'All the way around a point is **360°**.'),
        s('Subtract what we know', AP(90, 180, 90, w=['90°', '180°', '90°']), '90 + 90 = 180, and 360 − 180 = 180. x is **180°**.')],
        ('Around a point: 100°, 100° and x. Find x.', '160°', '100°'), use='a paper circle')], short='90°, 90° and x'),
    Q('360 − 115 − 95 = 150, so x is 150°', '150', [
    W('245', 'Took away only 1 angle', 'Did 360 − 115 = 245 and forgot the 95°.', 'Take away both angles.', [
        s('Color the angles we know', AP(115, 150, 95, w=['115°', 'x', '95°']), 'We know **2** angles: 115° and 95°.'),
        s('Add the 2 angles', BM([(360, '360°', 'b')], [(115, '115°', 'y'), (95, '95°', 'y'), (150, 'x', 'w')]), '115 + 95 = **210**. Both must go.'),
        s('Subtract from 360', AP(115, 150, 95, w=['115°', '150°', '95°']), '360 − 210 = 150. x is **150°**.')],
        ('Around a point: 100°, 120° and x. Find x.', '140°', '260°'), use='a paper circle'),
    W('210', 'Stopped after adding', 'Did 115 + 95 = 210 and stopped. That is the size of the 2 angles we know, not of x.', 'Now subtract: 360 − 210.', [
        s('Add the angles we know', AP(115, 150, 95, w=['115°', '', '95°']), '115 + 95 = 210. This is not x yet.'),
        s('Find what is missing', BM([(360, '360°', 'b')], [(210, '210°', 'y'), (150, 'x', 'w')]), '210 and x together make **360**.'),
        s('Subtract from 360', AP(115, 150, 95, w=['115°', '150°', '95°']), '360 − 210 = 150. x is **150°**.')],
        ('Around a point: 100°, 120° and x. Find x.', '140°', '220°'), use='a paper circle')], short='115°, 95° and x')]

def LA(w): return LN((10, 130, 230, 130, 'k'), (120, 130, 120, 14, 'k'), (120, 130, 34, 53, 'k'), sq=[(120, 130)], w=[(162, 96, '90°'), (90, 74, w), (62, 116, '42°')], H=140)
D['g4-calculate-angles-on-a-straight-line'] = [Q('180 − 65 = 115, so a is 115°', '115', [
    W('295', 'Used 360, not 180', 'Did 360 − 65 = 295. 360° is all the way around a point. A straight line is only half of that.', 'A straight line is 180°.', [
        s('Show 180°', AP(90, 90), 'Two square corners make a straight line. 90 + 90 = **180**.'),
        s('Show our 2 angles', AP(115, 65, w=['a', '65°']), 'a and 65° sit on a straight line. Together they are **180°**.'),
        s('Subtract from 180', PW('180°', '115°', '65°', hi=0), '180 − 65 = 115. Angle a is **115°**.')],
        ('On a straight line: 70° and a. Find a.', '110°', '290°'), use='a ruler'),
    W('25', 'Used 90, not 180', 'Did 90 − 65 = 25, as in a square corner. But angle a is wide, more than 90°.', 'No square corner here. A straight line is 180°.', [
        s('Look at angle a', AP(115, 65, w=['a', '65°']), 'Is a wider than a square corner? **Yes**. So it is not 25°.'),
        s('Look at the whole line', BM([(180, '180°', 'b')], [(115, 'a', 'w'), (65, '65°', 'y')]), 'a and 65° fill a straight line: **180°**.'),
        s('Subtract from 180', AP(115, 65, w=['115°', '65°']), '180 − 65 = 115. Angle a is **115°**.')],
        ('On a straight line: 70° and a. Find a.', '110°', '20°'), use='a ruler')], short='65° and a'),
    Q('180 − 90 − 42 = 48, so a is 48°', '48', [
    W('138', 'Forgot the right angle', 'Did 180 − 42 = 138. The small square shows one more angle: 90°.', 'The small square means 90°. Take it away too.', [
        s('Find the small square', LA('a'), 'The small square means **90°**. There are 3 angles on the line.'),
        s('Add what we know', BM([(180, '180°', 'b')], [(90, '90°', 'y'), (42, '42°', 'y'), (48, 'a', 'w')]), '90 + 42 = **132**.'),
        s('Subtract from 180', LA('48°'), '180 − 132 = 48. Angle a is **48°**.')],
        ('On a line: 35°, a right angle and a. Find a.', '55°', '145°'), use='a paper corner')], short='42°, 90° and a')]

# ================================================================ perimeter and area
def P74(words=(0, 1, 2, 3), red=()): return fig([(0, 0), (7, 0), (7, 4), (0, 4)], words={i: ('7 cm', '4 cm')[i % 2] for i in words}, red=red, k=24)
def SQ9(w): return fig([(0, 0), (100, 0), (100, 100), (0, 100)], words={i: w for i in range(4)})
D['g4-perimeter-of-rectangles'] = [Q('7 + 4 + 7 + 4 = 22 cm', '22', [
    W('11', 'Added only 2 sides', 'Added the 2 numbers on the picture: 7 + 4 = 11. A rectangle has 4 sides.', 'Go all the way around: 4 sides.', [
        s('Trace the 2 sides', P74((1, 2), red=(1, 2)), 'We added these 2 sides. Are we all the way around?|No'),
        s('Write all 4 sides', P74(red=(0, 1, 2, 3)), 'Opposite sides are equal. Write 7 and 4 again.'),
        s('Add the 4 sides', BM([(7, '7', 'b'), (4, '4', 'y'), (7, '7', 'b'), (4, '4', 'y')], top='22 cm'), '7 + 4 + 7 + 4 = 22. The perimeter is **22 cm**.')],
        ('A rectangle is 8 cm by 5 cm. Find the perimeter.', '26 cm', '13 cm'), use='a ruler and string'),
    W('28', 'Found the area', 'Multiplied: 7 × 4 = 28. That counts the squares inside. Perimeter is the way around.', 'Perimeter is around. Add the sides.', [
        s('Look at the inside', A(4, 7, sq=1), 'The squares **inside** are the area: 28 squares.'),
        s('Trace around it', P74(red=(0, 1, 2, 3)), 'Perimeter is the way **around**. Walk along the 4 sides.'),
        s('Add the 4 sides', BM([(7, '7', 'b'), (4, '4', 'y'), (7, '7', 'b'), (4, '4', 'y')], top='22 cm'), '7 + 4 + 7 + 4 = 22. The perimeter is **22 cm**.')],
        ('A rectangle is 8 cm by 5 cm. Find the perimeter.', '26 cm', '40 cm'), use='squared paper')], short='7 cm by 4 cm'),
    Q('Square: 36 ÷ 4 = 9 cm for 1 side', '9', [
    W('144', 'Multiplied, not divided', 'Did 36 × 4 = 144. But 36 cm is already all 4 sides together, so 1 side must be less than 36.', '36 is all 4 sides. Share it by 4.', [
        s('Show the 4 sides', SQ9('?'), 'All 4 sides together are 36 cm. Is 1 side more or less than 36?|Less'),
        s('Share 36 into 4', sums('36 cm', (4, '?', 'w')), '4 equal sides. 36 ÷ 4 = **9**.'),
        s('Check: add the sides', SQ9('9 cm'), '9 + 9 + 9 + 9 = 36. One side is **9 cm**.')],
        ('A square has a perimeter of 20 cm. How long is 1 side?', '5 cm', '80 cm'), use='string')], short='A square, 36 cm around')]

D['g4-area-of-rectangles'] = [Q('7 × 6 = 42 square cm', '42 square cm', [
    W('13', 'Added the 2 sides', 'Added the length and the width: 7 + 6 = 13. Area is how many squares cover the inside.', 'Count rows of squares: multiply.', [
        s('Cover it with squares', A(6, 7, sq=1, lb=['6', '7']), 'Each small square is 1 square cm. Is it only 13 squares?|No'),
        s('Count 1 row', A(6, 7, sq=1, lb=['6', '7'], s=1), '7 squares in 1 row. There are **6** rows.'),
        s('Multiply', A(6, 7, sq=1, num=1), '6 rows of 7: 6 × 7 = 42, the same as 7 × 6. The area is **42 square cm**.')],
        ('A rectangle is 5 cm by 4 cm. Find the area.', '20 square cm', '9'), use='squared paper'),
    W('42 cm', 'Wrote cm, not square cm', 'The number is right. But cm measures a length. Area is measured in squares.', 'Area counts squares: write square cm.', [
        s('Show 1 cm', RL(3, (0, 1), w=''), '1 cm is a **length**. It is a short line.'),
        s('Show 1 square cm', fig([(0, 0), (90, 0), (90, 90), (0, 90)], words={2: '1 cm', 1: '1 cm'}, f=YEL), '1 **square cm** is a square, 1 cm on each side.'),
        s('Say what we counted', A(6, 7, sq=1, num=1), 'We counted 42 squares. The area is **42 square cm**.')],
        ('A rectangle is 5 cm by 4 cm. Find the area.', '20 square cm', '20 cm'), use='squared paper')], short='7 cm by 6 cm'),
    Q('Garden: 10 × 3 = 30 square m', '30 square m', [
    W('26', 'Found the perimeter', 'Went around the garden: 10 + 3 + 10 + 3 = 26. That is the fence, not the ground.', 'Area is the ground inside. Multiply.', [
        s('Fence or ground?', fig([(0, 0), (10, 0), (10, 3), (0, 3)], words={0: '10 m', 1: '3 m', 2: '10 m', 3: '3 m'}, red=(0, 1, 2, 3), k=19), 'The red line is the fence: the perimeter. Area is the ground **inside**.'),
        s('Cover the ground', A(3, 10, sq=1, lb=['3', '10']), '3 rows. Each row has **10** squares.'),
        s('Multiply', A(3, 10, sq=1, num=1), '10 × 3 = 30. The area is **30 square m**.')],
        ('A room is 8 m long and 4 m wide. Find the area.', '32 square m', '24'), use='squared paper')], short='The garden')]
