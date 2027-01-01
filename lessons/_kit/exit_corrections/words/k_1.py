"""Kindergarten, first batch: counting, comparing and ordering to 10, 20, 50 and 100, 1 more and 1 less, number lines, tens and ones."""
from kit import *

D = {}
INK, RED, BLUE, GRN = '#1A1614', '#C62828', '#0D47A1', '#8DBB8F'
_NL = NL
def NL(a, b, st, **o):
    """Kit number line, but short lines are drawn narrower, so their numbers are bigger."""
    if (b - a) / st <= 6: o.setdefault('W', 230)
    return _NL(a, b, st, **o)
CL = dict(b='#7A9AC2', y='#F6C96A', r='#E58A84', g='#8DBB8F', w='#fff')
FR1, FR2, FRS = 'a ten frame and counters', '2 ten frames and counters', 'full ten frames'
CUBES, LINE, TRACK, CARDS = 'cubes', 'a number line', 'a number track', 'number cards and cubes'


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z:g}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3, d=''): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def rect(x, y, w, h, f, k=2.4, c=INK, r=0): return f"<rect x='{x:g}' y='{y:g}' width='{w:g}' height='{h:g}' rx='{r}' fill='{f}' stroke='{c}' stroke-width='{k}'/>"
def ball(x, y, r, f, k=2): return f"<circle cx='{x:g}' cy='{y:g}' r='{r:g}' fill='{f}' stroke='{INK}' stroke-width='{k}'/>"


def fr(*fs, lab=(), num=0, per=0, c=0):
    """Ten frames side by side: fr('rrrrrrr') has 7 red counters, . = an empty box. lab = words under each frame, num = writes num, num + 1 ... on the counters."""
    n = len(fs); per = per or (n if n < 3 else 2 if n < 5 else 3); c = c or (34 if n == 1 else 28 if n == 2 else 19); W, H = 5 * c + 14, 2 * c + (30 if lab else 12); s = ''; k = num
    for i, f in enumerate(fs):
        x0, y0 = 4 + i % per * W, 4 + i // per * H
        for j in range(10):
            x, y = x0 + j % 5 * c, y0 + j // 5 * c; s += rect(x, y, c, c, '#fff', 1.8); q = f[j] if j < len(f) else '.'
            if q != '.': s += ball(x + c / 2, y + c / 2, c * .38, CL[q], 1.6) + (tx(x + c / 2, y + c * .68, k, c * .46, INK) if num else ''); k += 1
        if lab: s += tx(x0 + 2.5 * c, y0 + 2 * c + 22, lab[i], 21)
    return SV(min(n, per) * W - 6, ((n - 1) // per + 1) * H - (0 if lab else 4), s)
def T10(t, **k): return fr(*['r' * 10] * t, lab=[(i + 1) * 10 for i in range(t)], **k)
def teen(o, lab=1, **k): return fr('r' * 10, 'y' * o, lab=['10', str(o)] if lab else (), **k)


def track(v, hi=(), arr=(), z=0):
    """A number track. hi = boxes in yellow (places from 0), arr = [(from, to, word)] jumps over the boxes, '?' is red."""
    W = 58 if len(v) < 7 else 46; up = 46 if arr else 4; s = ''; at = lambda i: 4 + (i + .5) * W
    for i, n in enumerate(v): s += rect(4 + i * W, up, W, 50, CL['y'] if i in hi else '#fff', 2.6) + tx(at(i), up + 34, n, 26, RED if n == '?' else INK)
    for a, b, w in arr:
        x, y = at(a), at(b); d = 1 if y > x else -1; m = (x + y) / 2
        s += f"<path d='M{x:g} {up - 3}Q{m:g} {up - 40} {y - d * 5:g} {up - 8}' fill='none' stroke='#1F4E8C' stroke-width='3.5'/><path d='M{y:g} {up - 1}l{-d * 14} -5l{d * 9} -10Z' fill='#1F4E8C'/>" + (tx(m, up - 27, w, 17) if w else '')
    return SV(8 + len(v) * W, up + 54, s)


def towers(*t, num=0):
    """Towers of cubes on one line: towers((2, '2'), (5, '5', 'y')). num = 1 counts the cubes."""
    m = max(a[0] for a in t); c = min(24, 150 / m); s = ''
    for i, a in enumerate(t):
        x = 20 + i * 74
        for k in range(a[0]): y = 6 + (m - k - 1) * c; s += rect(x, y, c, c, CL[a[2] if len(a) > 2 else 'b'], 1.8) + (tx(x + c / 2, y + c * .76, k + 1, c * .68, INK) if num else '')
        s += tx(x + c / 2, 6 + m * c + 27, a[1], 25, INK)
    return SV(len(t) * 74 + 4, m * c + 42, s + ln(6, 6 + m * c, len(t) * 74 - 4, 6 + m * c, INK, 3))


def cmpr(a, b, sign=''):
    """2 towers of cubes with the sign between them: the point is next to the small one, the open side next to the big one."""
    m = max(a, b); c = min(22, 140 / m); s = ''; H = m * c
    for n, x, k in ((a, 14, 'b'), (b, 176, 'y')):
        s += ''.join(rect(x, 6 + (m - i - 1) * c, c + 6, c, CL[k], 1.8) for i in range(n)) + tx(x + c / 2 + 3, H + 35, n, 27, INK)
    y = 6 + H / 2
    if sign == '=': s += ln(74, y - 14, 142, y - 14, RED, 7) + ln(74, y + 14, 142, y + 14, RED, 7)
    elif sign: p, q = (74, 142) if sign == '<' else (142, 74); s += ln(p, y, q, y - 36, RED, 7) + ln(p, y, q, y + 36, RED, 7)
    return SV(216, H + 44, s + ln(6, 6 + H, 50, 6 + H) + ln(166, 6 + H, 212, 6 + H))


def pen(k=5, num=0, hi=0, ends=False):
    """The pencil of the exit slide over k cubes. num = numbers on the first num cubes, hi = 1 cube in yellow, ends = lines at the 2 ends."""
    c = 48; W = k * c; s = rect(8, 12, 14, 34, '#E58AB4') + rect(22, 12, W - 48, 34, '#5FA463') + f"<path d='M{W - 26} 12L{W + 8} 29L{W - 26} 46Z' fill='#F2D7A6' stroke='{INK}' stroke-width='2.4'/><path d='M{W - 4} 23L{W + 8} 29L{W - 4} 35Z' fill='{INK}'/>"
    for i in range(k): s += rect(8 + i * c, 56, c, c, CL['y'] if not hi or i + 1 == hi else '#fff') + (tx(8 + (i + .5) * c, 90, i + 1, 27, INK) if i < num else '')
    if ends: s += ln(8, 2, 8, 110, RED, 3.4, '7 6') + ln(8 + W, 2, 8 + W, 110, RED, 3.4, '7 6')
    return SV(W + 18, 112, s)


def crays(n, per=4, num=0, done=99, ring=0):
    """n crayons, per in a line. num = 1 counts them (only the first done), ring = 1 puts a ring round each full line."""
    big = per < 8; w, h, g = (18, 46, 48) if big and per < 7 else (17, 48, 34) if big else (9, 22, 24); H = h + (28 if num else 14); s = ''
    for i in range(n):
        x, y = 16 + i % per * g, 8 + i // per * H; f = '#D9413C' if i < done else '#EDE7DC'
        s += f"<path d='M{x} {y}h{w}v{h * .72:g}l{-w * .3:g} {h * .28:g}h{-w * .4:g}l{-w * .3:g} {-h * .28:g}Z' fill='{f}' stroke='{INK}' stroke-width='1.8'/>" + (rect(x, y + h * .16, w, h * .4, '#F6D9D6' if i < done else '#fff', 1.4) if big else '') + (tx(x + w / 2, y + h + 20, i + 1, 19) if num and i < done else '')
    if ring: s += ''.join(rect(8, 3 + k * H, per * g - 2, h + 9, 'none', 3, BLUE, 12) for k in range(n // per)) + (''.join(tx(per * g + 24, 8 + k * H + h * .8, (k + 1) * 10, 21) for k in range(n // per)) if ring == 2 else '')
    return SV(min(n, per) * g + (44 if ring == 2 else 12), ((n - 1) // per + 1) * H + 4, s)


def app(x, y, z=30, f='#D9413C'): return f"<path d='M{x:g} {y - z * .3:g}C{x - z * .5:g} {y - z * .6:g} {x - z * .7:g} {y + z * .35:g} {x:g} {y + z * .5:g}C{x + z * .7:g} {y + z * .35:g} {x + z * .5:g} {y - z * .6:g} {x:g} {y - z * .3:g}' fill='{f}' stroke='{INK}' stroke-width='2'/>" + ln(x, y - z * .3, x + 4, y - z * .62, '#2E7D32', 3)
def apples(n, num=0, ring=0, gray=0):
    """n apples in a line. num = numbers under the first num, ring = 1 big ring round the first ring apples, gray = the last gray ones are pale."""
    s = ''.join(app(28 + i * 44, 36, 32, '#EDE7DC' if i >= n - gray else '#D9413C') + (tx(28 + i * 44, 84, i + 1, 22) if i < num else '') for i in range(n))
    return SV(n * 44 + 12, 94 if num else 66, s + (rect(5, 6, ring * 44, 58, 'none', 4, BLUE, 22) if ring else ''))


def cars(n, num=0, match=0):
    """n cars. num = 1 counts them, match = 1 puts a counter under each car with a line."""
    s = ''
    for i in range(n):
        x = 6 + i * 44; s += (ln(x + 18, 40, x + 18, 66, '#1F4E8C', 3) + ball(x + 18, 80, 14, CL['r']) if match else '')
        s += f"<path d='M{x} 32V21h7l5 -11h13l5 11h7v11Z' fill='#D9413C' stroke='{INK}' stroke-width='2'/>" + ball(x + 9, 33, 5, INK) + ball(x + 28, 33, 5, INK) + (tx(x + 18, 60, i + 1, 21) if num else '')
    return SV(n * 44 + 6, 98 if match else 68 if num else 42, s)


def bear(x, y):
    f = '#A9713F'; return ball(x - 14, y - 14, 7, f) + ball(x + 14, y - 14, 7, f) + ball(x, y, 19, f) + ball(x - 7, y - 4, 1.8, INK) + ball(x + 7, y - 4, 1.8, INK) + f"<ellipse cx='{x}' cy='{y + 6}' rx='4.5' ry='3' fill='{INK}'/>"
def bears(n, a, lines=(), left=()):
    """n bears over a apples. lines = [(bear, apple)] from 1, left = bears with a red ring."""
    s = ''.join(ln(33 + (b - 1) * 62, 50, 33 + (q - 1) * 62, 108, '#1F4E8C', 4) for b, q in lines)
    s += ''.join(bear(33 + i * 62, 34) for i in range(n)) + ''.join(app(33 + i * 62, 124, 34) for i in range(a)) + ''.join(f"<circle cx='{33 + (b - 1) * 62}' cy='31' r='29' fill='none' stroke='{RED}' stroke-width='4'/>" for b in left)
    return SV(n * 62 + 4, 148, s)


PA, PB = [(20, 14), (60, 20), (30, 48), (68, 48), (16, 80), (68, 78)], [(14, 14), (42, 12), (72, 20), (14, 46), (44, 54), (80, 48), (16, 80), (50, 82), (80, 82)]
def boxes(num=0, ring=''):
    """Boxes A (6 balls) and B (9 balls)."""
    s = ''
    for q, P, x0, l in ((0, PA, 6, 'A'), (1, PB, 142, 'B')):
        s += rect(x0, 6, 120, 116, '#F4F8FC', 2.6, INK, 8) + ''.join(ball(x0 + 13 + x, 19 + y, 11, CL['y']) + (tx(x0 + 13 + x, 25 + y, i, 16, INK) if num else '') for i, (x, y) in enumerate(P, 1)) + tx(x0 + 60, 150, l, 27, INK)
        if ring == l: s += f"<ellipse cx='{x0 + 60}' cy='141' rx='26' ry='19' fill='none' stroke='{BLUE}' stroke-width='4'/>"
    return SV(268, 164, s)


def beads(t, o, num=0):
    """t red beads and o white ones on a string. num = 1 counts all, 2 writes 10 and then 11, 12 ..."""
    c = 24; s = ln(2, 18, (t + o) * c + 14, 18, INK, 3)
    for i in range(t + o): s += ball(16 + i * c, 18, 11, '#D9413C' if i < t else '#fff') + (tx(16 + i * c, 50, i + 1, 17) if num == 1 or num == 2 and i >= t - 1 else '')
    return SV((t + o) * c + 18, 58 if num else 36, s)


def arr(r, c, row=0, col=0, num=0):
    """r rows of c counters. row = 1 rings round the rows, col = 1 rings round the columns, num = 1 counts all."""
    g = 50; s = ''.join(ball(32 + j * g, 32 + i * g, 17, CL['r']) + (tx(32 + j * g, 39 + i * g, i * c + j + 1, 20, INK) if num else '') for i in range(r) for j in range(c))
    if row: s += ''.join(rect(8, 9 + i * g, c * g - 2, 46, 'none', 3.4, BLUE, 22) for i in range(r))
    if col: s += ''.join(rect(9 + j * g, 8, 46, r * g - 2, 'none', 3.4, BLUE, 22) for j in range(c))
    return SV(c * g + 14, r * g + 14, s)


PEN = {1: 'M38 38L64 18V112', 3: 'M28 30Q58 4 82 28Q94 56 52 62Q102 64 90 96Q66 130 24 106', 7: 'M24 20H92L50 112'}
def digit(d, back=False, dot=None):
    """A big 1, 3 or 7; back = turned round, with a red cross; dot = where the pencil starts."""
    t = f"<path d='{PEN[d]}' fill='none' stroke='{INK}' stroke-width='11' stroke-linecap='round' stroke-linejoin='round'/>"
    s = f"<g transform='translate(120 0) scale(-1 1)'>{t}</g>" + ln(12, 8, 108, 122, RED, 5) + ln(108, 8, 12, 122, RED, 5) if back else t
    return SV(120, 130, s + (ball(*dot, 9, RED) if dot else ''))


def nums(a, b, *gap): return [(i, '?' if i in gap else str(i)) for i in range(a, b + 1)]
def hops(a, n, st=1, first=None): return [(a + i * st, a + (i + 1) * st, str((first if first is not None else a + st) + i * st)) for i in range(n)]
def tb2(t, o, hi=None): return V([str(t), str(o)], hi=hi)


# ================================================================ length, rows, counting to 10
D['k-measure-length-using-objects'] = [Q('The pencil is 5 cubes long', '5', [
    W('6', 'Counted a cube twice', 'Touched 1 cube two times and said 2 numbers for it. There are only 5 cubes.', '1 touch, 1 number.', [
        S('Touch 1 cube', pen(5, 1, 1), '“I touch this cube. I say **1**.”'), S('Touch the next cube each time', pen(5, 5), '“1, 2, 3, 4, **5**.”'),
        S('Take the cubes apart', OB((5, 'cube', 'y'), num=1, z=44), '“1 number for each cube. **5** cubes long.”')], ('Put a book next to 7 cubes. How many cubes long is it?', '7 cubes', '8 cubes'), use='a pencil and cubes'),
    W('4', 'Missed the last cube', 'Stopped 1 cube too soon. The last cube is under the tip of the pencil.', 'Count from end to end.', [
        S('Find the 2 ends', pen(5, ends=True), '“Start here. Stop here, at the tip.”'), S('Look at the last cube', pen(5, 5, 5), '“This cube counts too. It is number **5**.”'),
        S('Count all the cubes', pen(5, 5), '“1, 2, 3, 4, **5**. It is 5 cubes long.”')], ('Put a marker next to 6 cubes. How many cubes long is it?', '6 cubes', '5 cubes'), use='a pencil and cubes'),
    W('1', 'Counted the pencil', 'Counted 1 pencil. But “how long” asks for the cubes next to it.', 'How long? Count the cubes.', [
        S('Point to the pencil', pen(5, ends=True), '“**1** pencil. But how **long** is it?”'), S('Point to the cubes', OB((5, 'cube', 'y'), z=44), '“The cubes tell us. We count the cubes.”'),
        S('Count the cubes', pen(5, 5), '“1, 2, 3, 4, **5**. It is 5 cubes long.”')], ('Put a book next to 8 cubes. How many cubes long is it?', '8 cubes', '1'), show=2, use='a pencil and cubes')])]

D['k-make-arrays'] = [Q('2 rows of 4. 8 in all.', '2 rows of 4, 8 in all', [
    W('4 rows of 2', 'Mixed up rows and columns', 'Looked up and down. That is a column. A row goes across.', 'A row goes across, like a bed.', [
        S('Show a row with your arm', arr(2, 4, row=1), '“A row goes **across**.”'), S('Count the rows', OB((4, 'c', 'r', 'row 1'), (4, 'c', 'r', 'row 2'), z=38), '“Row 1. Row 2. There are **2** rows.”'),
        S('Count 1 row', arr(1, 4, num=1), '“1, 2, 3, 4. So it is **2 rows of 4**. 8 in all.”')], ('Put 5 counters in a row and 5 under them. _ rows of _?', '2 rows of 5', '5 rows of 2'), show=0, use='counters'),
    W('2 rows of 8', 'Counted all, not 1 row', 'Found 2 rows. Then counted all the counters. 8 is all of them.', '“Rows of” means: how many in 1 row?', [
        S('Hide row 2 with paper', arr(1, 4), '“I see **1** row. How many?”'), S('Count 1 row', arr(1, 4, num=1), '“1, 2, 3, **4**. 4 in 1 row.”'),
        S('Show both rows', arr(2, 4, row=1), '“2 rows of **4**. There are 8 in all.”')], ('Put 3 counters in a row and 3 under them. _ rows of _?', '2 rows of 3', '2 rows of 6'), use='counters and paper'),
    W('4 in all', 'Counted only 1 row', 'Counted the top row and stopped. “In all” means both rows.', '“In all” means every one.', [
        S('Say what “in all” means', arr(2, 4), '“In all: **every** counter.”'), S('Count on into row 2', arr(2, 4, num=1), '“1, 2, 3, 4. Do not stop! 5, 6, 7, **8**.”'),
        S('Say the sentence', arr(2, 4, row=1), '“2 rows of 4. **8** in all.”')], ('Make 2 rows of 5 counters. How many in all?', '10', '5'), use='counters')])]

D['k-count-objects'] = [Q('There are 7 crayons', '7', [
    W('8', 'Counted a crayon twice', 'Touched 1 crayon two times. The last number was 8, but there are 7.', 'Count it, then move it away.', [
        S('Put the crayons in a line', crays(7, 7), '“Where do I start? **Here**.”'), S('Move 1, say 1 number', crays(7, 7, 1, 3), '“1, 2, 3. I moved these. I do not count them again.”'),
        S('Count to the end', crays(7, 7, 1), '“1, 2, 3, 4, 5, 6, **7**. The last number is 7.”')], ('Put 9 crayons on the table. How many?', '9', '10'), use='7 crayons'),
    W('6', 'Missed 1 crayon', 'Did not touch every crayon. 1 crayon got no number.', 'Every crayon gets 1 number.', [
        S('Look at all the crayons', crays(7), '“4 on top. 3 below.”'), S('Give each crayon a number', crays(7, 4, 1), '“1, 2, 3, 4 ... 5, 6, **7**. No one is left.”'),
        S('Count again in a line', crays(7, 7, 1), '“The last number is **7**. There are 7.”')], ('Put 8 pencils on the table. How many?', '8', '7'), use='7 crayons'),
    W('4', 'Counted only the top row', 'Counted the first row and stopped. There are 3 more below.', 'Go on to the next row.', [
        S('Count the top row', crays(7, 4, 1, 4), '“1, 2, 3, **4**. Are we done? No!”'), S('Count on', crays(7, 4, 1), '“4 ... 5, 6, **7**.”'),
        S('Say how many', crays(7, 7, 1), '“The last number is **7**. There are 7 in total.”')], ('Draw 5 dots. Draw 4 dots under them. How many?', '9', '5'), use='7 crayons')])]

D['k-count-objects-from-a-larger-group'] = [Q('Circle 5 of the 7 apples', '5 apples circled', [
    W('Circled 7 apples', 'Did not stop at 5', 'Counted all the apples, up to 7. We need only 5.', 'Say 5. Stop.', [
        S('Show 5 fingers', E('**5**'), '“How many do I want? **5**.”'), S('Count and stop', apples(7, 5, gray=2), '“1, 2, 3, 4, 5. **Stop!** 2 apples stay out.”'),
        S('Circle the 5 apples', apples(7, 5, 5), '“5 in the ring. The last number I said was **5**.”')], ('Put out 9 cubes. Ask for 6.', '6 cubes', '9 cubes'), use='7 apples or cubes'),
    W('Circled 1 apple', 'Circled only the last one', 'Counted to 5 and circled only apple number 5. 5 means all of them, 1 to 5.', '5 is all of them, not the last one.', [
        S('Count to 5', apples(7, 5), '“1, 2, 3, 4, 5. Is **this one** 5? No.”'), S('Pick up all 5', OB((5, 'apple'), num=1, z=42), '“**All** of these are 5.”'),
        S('Circle the 5 apples', apples(7, 5, 5), '“1 big ring. **5** apples in it.”')], ('Put out 8 cubes. Ask for 4.', '4 cubes', '1 cube'), use='7 apples or cubes'),
    W('Circled 4 apples', 'Counted an apple twice', 'Said 1 to 5, but touched 1 apple two times. So only 4 are in the ring.', 'Move 1 apple for each number.', [
        S('Count the ring', apples(7, 4, 4), '“1, 2, 3, 4. Is it 5? **No**. 1 more.”'), S('Move 1, say 1 number', OB((5, 'apple'), num=1, z=42), '“1, 2, 3, 4, **5**. 1 number for each.”'),
        S('Circle the 5 apples', apples(7, 5, 5), '“Now there are **5** in the ring.”')], ('Put out 9 cubes. Ask for 7.', '7 cubes', '6 cubes'), use='7 apples or cubes')])]

D['k-represent-objects'] = [Q('7 cars, so 7 counters', '7: 5 on top, 2 below', [
    W('Put them anywhere', 'Left gaps in the frame', 'There can be 7 counters, but they are not in order. We cannot see 5 and 2.', 'Fill the top row first.', [
        S('Look at the gaps', fr('r.r.rrr.rr'), '“How many? It is hard to see fast.”'), S('Fill the top row', fr('rrrrr'), '“No gaps. The top row is **5**.”'),
        S('Put 2 below', fr('rrrrrrr'), '“5 on top. 2 below. That is **7**.”')], ('Put 8 counters on a ten frame.', '5 on top, 3 below', '8 with gaps'), use=FR1),
    W('Drew 10 counters', 'Filled every box', 'Put a counter in all 10 boxes. But there are only 7 cars.', '1 counter for each car.', [
        S('Count the cars', cars(7, num=1), '“1, 2, 3, 4, 5, 6, **7** cars.”'), S('Put 1 counter for each car', cars(7, match=1), '“1 car, 1 counter. No more cars? **Stop**.”'),
        S('Count the counters', fr('rrrrrrr', num=1), '“**7** counters. 3 boxes stay empty.”')], ('Show 6 toys. Draw 6 counters on a ten frame.', '6 counters', '10 counters'), use='7 toy cars, a ten frame, counters'),
    W('Drew 5 counters', 'Stopped after the top row', 'Filled the top row and stopped. 7 is 5 and 2 more.', 'After 5, go on: 6, 7.', [
        S('Count the top row', fr('rrrrr', num=1), '“1, 2, 3, 4, **5**. I need 7.”'), S('Go on in the next row', fr('rrrrryy', num=1), '“5 ... 6, **7**. Stop.”'),
        S('Check with the cars', cars(7, match=1), '“Every car has a counter. **7** and 7.”')], ('Draw 9 counters on a ten frame.', '9 counters', '5 counters'), use='7 toy cars, a ten frame, counters')])]

D['k-recognise-numbers-as-words'] = [Q('eight is 8, three is 3', '8 and 3', [
    W('3 and 8', 'Guessed the words', 'Wrote 3 for eight and 8 for three. Did not read the letters.', 'Look at the first letter.', [
        S('Point to the first letter', TB(['eight'], ['three'], z=40), '“This word starts with **e**. This one with **th**.”'), S('Say it and show it', MM((OB((8, 'c', 'b'), per=4, z=30), 'eight'), (OB((3, 'c', 'y'), z=30), 'three')), '“Eight. Three. Show me on your fingers.”'),
        S('Write the numbers', TB(['eight', '8'], ['three', '3'], z=36, hi=[(None, 1)]), '“eight is **8**. three is **3**.”')], ('Write the words four and nine. What numbers?', '4 and 9', '9 and 4'), use='word cards and counters'),
    W('8 and 2', 'Mixed up two and three', 'Wrote 2 for three. Both words start with t.', 'three: th. two: tw.', [
        S('Put the 2 words together', TB(['two'], ['three'], z=40), '“Both start with t. Look at the **next** letter.”'), S('Show how many', MM((OB((2, 'c', 'y'), z=36), 'two'), (OB((3, 'c', 'b'), z=36), 'three')), '“**th**, three. **tw**, two.”'),
        S('Write the number', TB(['three', '3'], z=40, hi=[(0, 1)]), '“three is **3**. And eight is 8.”')], ('Write the word two. What number is it?', '2', '3'), use='word cards and counters'),
    W('Wrote 3 backward', 'Turned the 3 around', 'Knows that three is 3, but the 3 looks the wrong way.', 'Start at the red dot.', [
        S('Look at the 2 shapes', MM((digit(3, True), ''), (digit(3), '')), '“Which one is 3? **This** one.”'), S('Trace the 3 with a finger', digit(3, dot=(28, 30)), '“Start here. Go around, and around again.”'),
        S('Write it for 3 things', MM((OB((3, 'c', 'y'), z=40), ''), (digit(3), '')), '“three is **3**.”')], ('Say seven. The student writes it.', '7', '7 turned around'), use='a finger, sand or a whiteboard')])]

D['k-count-on-from-any-number'] = [Q('2, then 3, 4, 5, 6', '3, 4, 5, 6', [
    W('1, 2, 3, 4', 'Went back to 1', 'Started again at 1. But the track starts at 2.', 'Start at 2. What is next?', [
        S('Touch the first box', track(['2', '', '', '', ''], [0]), '“What number is it? **2**.”'), S('Say 2, then the next one', track(['2', '3', '', '', ''], [1], [(0, 1, '')]), '“2 ... **3**. I do not go back to 1.”'),
        S('Go on', track('23456', [1, 2, 3, 4]), '“2 ... **3, 4, 5, 6**.”')], ('Start at 4. What are the next 4 numbers?', '5, 6, 7, 8', '1, 2, 3, 4'), use=TRACK),
    W('2, 3, 4, 5', 'Wrote the 2 again', 'Wrote 2 in the first empty box. But 2 is on the track already.', '2 is there. Say the next one.', [
        S('Touch the 2', track(['2', '?', '', '', ''], [0]), '“2 is **here**. What goes next to it?”'), S('Add 1 cube', towers((2, '2'), (3, '3', 'y')), '“2 and 1 more is **3**.”'),
        S('Fill the track', track('23456', [1, 2, 3, 4]), '“2 ... **3, 4, 5, 6**.”')], ('Start at 5. What are the next 4 numbers?', '6, 7, 8, 9', '5, 6, 7, 8'), use=TRACK + ' and cubes'),
    W('3, 4, 6, 7', 'Skipped 5', 'Jumped from 4 to 6. The number 5 is missing.', '1 step each time.', [
        S('Build steps', towers((2, '2'), (3, '3'), (4, '4'), (6, '6', 'r')), '“Look at the steps. This one is **too big**.”'), S('Put in 5', towers((2, '2'), (3, '3'), (4, '4'), (5, '5', 'y'), (6, '6')), '“4, then **5**, then 6.”'),
        S('Fill the track', track('23456', [3]), '“2 ... **3, 4, 5, 6**.”')], ('Start at 3. What are the next 4 numbers?', '4, 5, 6, 7', '4, 6, 7, 8'), use=CUBES)])]

D['k-1-more'] = [Q('1 more than 9 is 10', '10', [
    W('9', 'Did not count the new one', 'Wrote the number we had before. Now there is 1 more.', 'Draw 1. Say the next number.', [
        S('Count the red counters', fr('r' * 9), '“How many? **9**. 1 box is empty.”'), S('Put 1 more', fr('r' * 9 + 'y'), '“9 ... **10**.”'),
        S('Check with cubes', towers((9, '9'), (10, '10', 'y')), '“1 more than 9 is **10**.”')], ('Show 6 counters. What is 1 more?', '7', '6'), use=FR1),
    W('11', 'Put 2 more', 'Drew 2 counters. 2 more than 9 is 11. We want 1 more.', '1 more is 1 counter.', [
        S('Show 1 finger', E('1 more'), '“How many more? Only **1**.”'), S('Put only 1', fr('r' * 9 + 'y'), '“1 counter. Stop. The frame is **full**.”'),
        S('Count them', fr('r' * 9 + 'y', num=1), '“A full frame is **10**.”')], ('Show 7 counters. What is 1 more?', '8', '9'), use=FR1),
    W('8', 'Took 1 away', 'Went back from 9 to 8. That is 1 less.', 'More: the tower grows.', [
        S('Show 9', towers((9, '9')), '“This is **9**.”'), S('Put 1 cube on top', towers((9, '9'), (10, '10', 'y')), '“**More**: it gets bigger.”'),
        S('Step on, not back', track('7 8 9 10'.split(), [3], [(2, 3, '1 more')]), '“1 more than 9 is **10**.”')], ('Show 5 cubes. What is 1 more?', '6', '4'), use=CUBES)])]

D['k-count-backwards-within-10'] = [Q('Count back from 5: 4, 3, 2, 1, 0', '4, 3, 2, 1, 0', [
    W('4, 3, 2, 1', 'Stopped at 1', 'Counted back well but left the last box empty. After 1 comes 0.', 'After 1 comes 0: no cubes.', [
        S('Show 1 cube', towers((1, '1')), '“I have **1**. Take it away.”'), S('Look at the empty hand', towers((2, '2'), (1, '1'), (0, '0')), '“2, 1 ... nothing. That is **0**.”'),
        S('Fill the last box', track('543210', [5]), '“4, 3, 2, 1, **0**.”')], ('Count back from 3 to 0.', '2, 1, 0', '2, 1'), show=2, use=CUBES),
    W('6, 7, 8, 9, 10', 'Counted on', 'Went up from 5. Back means the numbers get smaller.', 'Back: 1 cube away each time.', [
        S('Make a tower of 5', towers((5, '5')), '“**Back**: I take cubes away.”'), S('Take 1 away each time', towers((5, '5'), (4, '4'), (3, '3'), (2, '2'), (1, '1')), '“5, 4, 3, 2, 1. It gets **smaller**.”'),
        S('Fill the track', track('543210', [1, 2, 3, 4, 5]), '“5 ... **4, 3, 2, 1, 0**.”')], ('Count back from 4 to 0.', '3, 2, 1, 0', '5, 6, 7, 8'), use=CUBES)], short='Count back from 5'),
    Q('Before 8 is 7', '7', [
    W('9', 'Said the one after', '9 comes after 8. Before is the one we say first.', 'Before 8: we say it first.', [
        S('Count up to 8', track('678', [2]), '“6, 7, 8. What did I say **before** 8?”'), S('Step back from 8', track('6789', [1], [(2, 1, 'before')]), '“1 step back. **7**.”'),
        S('Check with cubes', towers((7, '7', 'y'), (8, '8')), '“1 less than 8. Before 8 is **7**.”')], ('What comes before 6?', '5', '7'), use=TRACK)], short='Before 8')]

D['k-1-less'] = [Q('1 less than 6 is 5', '5', [
    W('7', 'Added 1 cube', 'Put 1 cube on. That is 1 more. Less means take away.', 'Less: the tower gets smaller.', [
        S('Make 6', towers((6, '6')), '“This is **6**.”'), S('Take 1 off', OB((6, 'cube', 'g', '', 1), z=42), '“**Less**: 1 cube goes away.”'),
        S('Count what is left', towers((6, '6'), (5, '5', 'y')), '“1 less than 6 is **5**.”')], ('Make a tower of 8. What is 1 less?', '7', '9'), use=CUBES),
    W('6', 'Did not take 1 away', 'Counted all 6 cubes, also the cube that goes away.', 'Do not count the cube that is gone.', [
        S('Count the cubes', OB((6, 'cube', 'g'), num=1, z=42), '“There are **6**.”'), S('Hide 1 cube', OB((6, 'cube', 'g', '', 1), z=42), '“This one is **gone**.”'),
        S('Count again', OB((5, 'cube', 'g'), num=1, z=42), '“1, 2, 3, 4, **5**. 1 less than 6 is 5.”')], ('Make a tower of 4. What is 1 less?', '3', '4'), use=CUBES),
    W('1', 'Counted the cube taken away', 'Wrote how many went away. We want how many are left.', 'Count what is left.', [
        S('Take 1 cube away', MM((OB((5, 'cube', 'g'), z=30), 'left'), (OB((1, 'cube', 'r'), z=30), 'gone')), '“1 is gone. How many are **left**?”'), S('Count what is left', OB((5, 'cube', 'g'), num=1, z=42), '“1, 2, 3, 4, **5**.”'),
        S('Step back on the track', track('4567', [1], [(2, 1, '1 less')]), '“1 less than 6 is **5**.”')], ('Make a tower of 9. What is 1 less?', '8', '1'), use=CUBES)])]

# ================================================================ comparing and ordering to 10
D['k-compare-groups-by-matching'] = [Q('Can each bear have an apple?', 'No', [
    W('Yes', 'Did not see who is left over', 'Saw bears and apples and said Yes. But 2 bears have no apple.', 'Is a bear left with no line?', [
        S('Look at the 2 rows', bears(4, 2), '“4 bears. 2 apples.”'), S('Draw 1 line for each apple', bears(4, 2, [(1, 1), (2, 2)]), '“This bear gets 1. This bear gets 1.”'),
        S('Find who has no line', bears(4, 2, [(1, 1), (2, 2)], [3, 4]), '“These bears have **no** apple. The answer is **No**.”')], ('Put out 5 cups and 3 spoons. A spoon for each cup?', 'No', 'Yes'), show=2, use='toys and cubes'),
    W('Gave 2 bears 1 apple', 'Drew 2 lines to 1 apple', 'Made the bears share. Each bear needs its own apple.', '1 apple, 1 line.', [
        S('Give 1 apple to 1 bear', bears(4, 2, [(1, 1)]), '“This apple is **taken**. 1 line only.”'), S('Give the next apple', bears(4, 2, [(1, 1), (2, 2)]), '“1 bear, 1 apple. No more apples.”'),
        S('Look at the bears left', bears(4, 2, [(1, 1), (2, 2)], [3, 4]), '“2 bears have no apple. The answer is **No**.”')], ('Put out 3 dolls and 2 hats. A hat for each doll?', 'No', 'Yes, 2 dolls share'), use='toys and cubes')])]

D['k-fewer-more-same'] = [Q('Box A has fewer balls', 'A', [
    W('B', 'Picked the box with more', 'Circled the box with more balls. Fewer means not as many.', 'Fewer: not as many.', [
        S('Count the balls', boxes(1), '“A has **6**. B has **9**.”'), S('Match them', OB((6, 'c', 'y', 'A'), (9, 'c', 'y', 'B'), match=1, z=26), '“A stops first. A has **fewer**.”'),
        S('Circle the box', boxes(0, 'A'), '“Fewer balls: box **A**.”')], ('Put 5 cubes in box A and 8 in box B. Which has fewer?', 'A', 'B'), use='2 boxes and cubes'),
    W('Said the same', 'Looked at the boxes only', 'The 2 boxes are the same size. But we count the balls in them.', 'Count the balls, not the box.', [
        S('Look at the boxes', boxes(), '“Same boxes. Are the **balls** the same?”'), S('Count the balls', boxes(1), '“A: 6 balls. B: **9** balls. Not the same.”'),
        S('Find fewer', towers((6, 'A', 'y'), (9, 'B')), '“6 is fewer than 9. The answer is **A**.”')], ('Put 4 cubes in 1 cup, 7 in the other. Which has fewer?', 'The cup with 4', 'The same'), use='2 boxes and cubes')])]

D['k-less-than-greater-than-equal-to'] = [Q('3 < 7', '<', [
    W('>', 'Turned the sign around', 'Put the open side next to 3. The open side goes next to the big number.', 'The open side is next to 7.', [
        S('Find the big number', cmpr(3, 7), '“Which one is more? **7**.”'), S('Open the sign to 7', cmpr(3, 7, '<'), '“The **open** side is next to 7.”'),
        S('Read it', E('3 ((<)) 7'), '“3 is **less than** 7.”')], ('2 ? 6', '<', '>'), use='cubes and 2 straws'),
    W('=', 'Looked at how long the rows are', 'Spread out the 3 counters so both rows look the same. But 3 is not 7.', 'Match 1 to 1.', [
        S('Put them close, 1 to 1', OB((3, 'c', 'b', '3'), (7, 'c', 'y', '7'), match=1, z=32), '“1 for 1. Who has some left? **7**.”'), S('Is it the same?', cmpr(3, 7), '“No. 3 is **less**.”'),
        S('Write the sign', cmpr(3, 7, '<'), '“3 is less than 7. I write **<**.”')], ('4 ? 9', '<', '='), show=0, use='counters')], short='3 and 7'),
    Q('4 = 4', '=', [
    W('<', 'Did not see they are the same', 'Looked for a bigger number. But both are 4.', 'Same number: write =.', [
        S('Make both numbers', cmpr(4, 4), '“4 cubes. 4 cubes.”'), S('Match them', OB((4, 'c', 'b', '4'), (4, 'c', 'y', '4'), match=1, z=36), '“No one is left. They are the **same**.”'),
        S('Write =', cmpr(4, 4, '='), '“4 is **equal to** 4.”')], ('6 ? 6', '=', '<'), use=CUBES)], short='4 and 4')]

D['k-less-than-greater-than-equal-to'].reverse()   # 4 and 4 is first on the slide

D['k-compare-numbers'] = [Q('3 < 8', '<', [
    W('>', 'Turned the sign around', 'Put the open side next to 3. It goes next to 8, the greater number.', 'The open side is next to 8.', [
        S('Make 3 and 8', cmpr(3, 8), '“Which is greater? **8**.”'), S('Make the sign with your arms', cmpr(3, 8, '<'), '“Open to the **8**. The point is next to 3.”'),
        S('Read it', E('3 ((<)) 8'), '“3 is **less than** 8.”')], ('4 ? 7', '<', '>'), use='cubes and 2 straws'),
    W('3', 'Wrote a number', 'Wrote the smaller number in the box. The box needs a sign.', 'The box needs a sign.', [
        S('Show the 3 signs', TB(['<', '>', '='], z=44), '“These are **signs**. 1 of them goes in the box.”'), S('Compare 3 and 8', cmpr(3, 8), '“3 is less. 8 is greater.”'),
        S('Put in the sign', cmpr(3, 8, '<'), '“3 is less than 8. I write **<**.”')], ('2 ? 9', '<', '2'), show=2, use='cubes and sign cards')], short='3 and 8'),
    Q('7 = 7', '=', [
    W('>', 'Did not see they are the same', 'Thinks 1 number must be greater. But both are 7.', 'Same number: write =.', [
        S('Make both towers', towers((7, '7'), (7, '7', 'y')), '“Is one higher? **No**.”'), S('Match them', OB((7, 'c', 'b', '7'), (7, 'c', 'y', '7'), match=1, z=32), '“No one is left. They are the **same**.”'),
        S('Write =', cmpr(7, 7, '='), '“7 is **equal to** 7.”')], ('5 ? 5', '=', '>'), use=CUBES)], short='7 and 7')]

D['k-order-objects-and-numbers'] = [Q('Smallest to greatest: 2, 5, 8', '2, 5, 8', [
    W('5, 2, 8', 'Copied the cards', 'Wrote the numbers as they are on the page.', 'Find the smallest first.', [
        S('Make the 3 towers', towers((5, '5'), (2, '2'), (8, '8')), '“Are these steps going up? **No**.”'), S('Move the smallest first', towers((2, '2', 'y'), (5, '5'), (8, '8')), '“**2** is the smallest. It goes first.”'),
        S('Write the numbers', track('258'), '“Up, up: **2, 5, 8**.”')], ('Put in order, smallest first: 6, 3, 9.', '3, 6, 9', '6, 3, 9'), use=CARDS),
    W('8, 5, 2', 'Started with the greatest', 'Put the numbers in order, but from big to small.', 'Smallest goes first.', [
        S('Point to the smallest', towers((8, '8'), (5, '5'), (2, '2', 'y')), '“These steps go **down**. We want up.”'), S('Turn it around', towers((2, '2', 'y'), (5, '5'), (8, '8')), '“Start with the **smallest**: 2.”'),
        S('Check on the line', NL(0, 10, 1, m=[(2, '2', 'r'), (5, '5', 'r'), (8, '8', 'r')]), '“**2, 5, 8**. We go this way.”')], ('Put in order, smallest first: 4, 7, 1.', '1, 4, 7', '7, 4, 1'), use=CARDS)])]

D['k-the-number-line'] = [Q('Circle 7 on the number line', '7', [
    W('6', 'Said 1 at the 0', 'Counted the marks and said 1 at the 0. So the count stopped at 6.', 'The first mark is 0.', [
        S('Touch the first mark', NL(0, 10, 1, m=[(0, '0', 'r')]), '“This is **0**, not 1.”'), S('Hop and count', NL(0, 10, 1, j=hops(0, 7)), '“1, 2, 3, 4, 5, 6, **7**.”'),
        S('Read the number', NL(0, 10, 1, m=[(7, '7', 'r')]), '“Here it says **7**.”')], ('Draw a 0 to 10 line. Circle 5.', '5', '4'), use=LINE),
    W('8', 'Skipped a mark', 'Counted to 7 but jumped over 1 mark. So the finger stopped at 8.', 'Hop to every mark.', [
        S('Hop slowly', NL(0, 10, 1, j=hops(0, 3)), '“1, 2, 3. I touch **every** mark.”'), S('Hop to 7', NL(0, 10, 1, j=hops(0, 7)), '“4, 5, 6, **7**. Stop.”'),
        S('Check the next one', NL(0, 10, 1, m=[(7, '7', 'r')]), '“7 comes **before** 8. This is 7.”')], ('Draw a 0 to 10 line. Circle 3.', '3', '4'), use=LINE),
    W('1', 'Mixed up 1 and 7', 'Circled 1. The digits 1 and 7 look almost the same.', '7 has a line on top.', [
        S('Look at 1 and 7', MM((digit(1), ''), (digit(7), '')), '“7 has a **flat** line on top.”'), S('Show how many', MM((OB((1, 'c', 'y'), z=30), '1'), (OB((7, 'c', 'b'), per=4, z=30), '7')), '“1 is one. **7** is a lot more.”'),
        S('Find 7', NL(0, 10, 1, m=[(7, '7', 'r')]), '“1 is near 0. **7** is here.”')], ('Draw a 0 to 10 line. Circle 1.', '1', '7'), use='number cards and a number line')])]

# ================================================================ numbers to 20
D['k-count-within-20'] = [Q('16, 17, then 18, 19, 20', '18 and 19', [
    W('19 and 18', 'Counted back', 'Wrote 19 first. We count on: the numbers go up.', 'After 17 comes 18.', [
        S('Count to 17', track(['16', '17', '?', '?', '20'], [1]), '“16, 17 ... what is **next**?”'), S('Step on 1 each time', track(['16', '17', '18', '19', '20'], [2, 3], [(1, 2, ''), (2, 3, '')]), '“17, **18**, **19**.”'),
        S('Check on the line', NL(16, 20, 1, m=[(18, '18', 'r'), (19, '19', 'r')]), '“16, 17, **18, 19**, 20.”')], ('Fill in: 12, 13, _, _, 16.', '14 and 15', '15 and 14'), use=TRACK),
    W('21 and 22', 'Went on from 20', 'Saw 20 and counted on after it. The empty boxes are before 20.', 'Go on from 17.', [
        S('Point to the empty boxes', track(['16', '17', '?', '?', '20'], [2, 3]), '“They are **between** 17 and 20.”'), S('Start at 17', track(['16', '17', '18', '?', '20'], [2], [(1, 2, '')]), '“17 ... **18**.”'),
        S('Go on to 20', track(['16', '17', '18', '19', '20'], [2, 3]), '“17, **18, 19**, 20. It fits!”')], ('Fill in: 11, 12, _, _, 15.', '13 and 14', '16 and 17'), use=TRACK),
    W('80 and 90', 'Mixed up teen and ty', 'Wrote eighty and ninety. Eigh**teen** and eigh**ty** sound almost the same.', 'Teen: 1 ten and some more.', [
        S('Show eighteen', teen(8), '“Eigh-**teen**: 10 and 8.”'), S('Write 1 ten first', tb2(1, 8), '“1 ten. 8 ones. **18**.”'),
        S('Fill the track', track(['16', '17', '18', '19', '20'], [2, 3]), '“17, **18, 19**, 20.”')], ('Fill in: 13, 14, _, _, 17.', '15 and 16', '50 and 60'), use=FR2)])]

D['k-1-more-and-1-less'] = [Q('1 more than 17 is 18', '18', [
    W('16', 'Went back', 'Stepped back from 17. That is 1 less.', 'More: go to the big numbers.', [
        S('Find 17', track('15 16 17 18 19'.split(), [2]), '“Finger on **17**.”'), S('Step on 1', track('15 16 17 18 19'.split(), [3], [(2, 3, '1 more')]), '“**More**: we go this way.”'),
        S('Check with counters', fr('r' * 10, 'r' * 7 + 'y'), '“17 and 1 more. It is **18**.”')], ('What is 1 more than 12?', '13', '11'), use=TRACK)], short='1 more than 17'),
    Q('1 less than 20 is 19', '19', [
    W('21', 'Went on', 'Stepped on from 20. That is 1 more.', 'Less: go to the small numbers.', [
        S('Find 20', track('17 18 19 20'.split(), [3]), '“Finger on **20**.”'), S('Step back 1', track('17 18 19 20'.split(), [2], [(3, 2, '1 less')]), '“**Less**: we go this way.”'),
        S('Check with counters', fr('r' * 10, 'r' * 9), '“20, take 1 away. It is **19**.”')], ('What is 1 less than 15?', '14', '16'), use=TRACK),
    W('10', 'Took a full ten away', 'Took 1 from the 2 in 20. That 2 is 2 tens. We take 1 counter only.', 'Take 1 counter, not 1 frame.', [
        S('Show 20', fr('r' * 10, 'r' * 10), '“2 full frames: **20**.”'), S('Take 1 counter', fr('r' * 10, 'r' * 9), '“Only **1** goes away.”'),
        S('Find it on the track', track('17 18 19 20'.split(), [2], [(3, 2, '1 less')]), '“1 less than 20 is **19**.”')], ('What is 1 less than 30?', '29', '20'), use=FR2)], short='1 less than 20')]

D['k-the-number-line-to-20'] = [Q('8, 9, 10, 11, 12, 13', '9, 10, 12', [
    W('9, 10, 11', 'Did not see the 11', 'Counted 9, 10, 11 in the 3 boxes. But 11 is on the line already.', 'Read the numbers on the line too.', [
        S('Read what is there', NL(8, 13, 1, t=nums(8, 13, 9, 10, 12)), '“8 ... 11 ... 13. The **11** is here.”'), S('Touch every mark and say it', NL(8, 13, 1, t=nums(8, 13, 12), j=hops(8, 3)), '“9, 10, **11**. What comes after 11?”'),
        S('Fill the last box', NL(8, 13, 1, m=[(12, '12', 'r')]), '“9, 10, 11, **12**, 13.”')], ('Fill in: 5, _, _, 8, _, 10.', '6, 7, 9', '6, 7, 8'), use=LINE)], short='The line 8 to 13'),
    Q('17, 18, 19, 20', '18, 19', [
    W('21, 22', 'Counted past 20', 'Wrote the numbers after 20. Before 20 is on the left.', 'Before 20: count on from 17.', [
        S('Point to 20', NL(17, 20, 1, t=nums(17, 20, 18, 19), m=[(20, '20', 'r')]), '“The boxes are **before** 20.”'), S('Start at 17', NL(17, 20, 1, j=hops(17, 2), t=nums(17, 20, 18, 19)), '“17 ... **18, 19**.”'),
        S('Say all the numbers', track('17 18 19 20'.split(), [1, 2]), '“17, **18, 19**, 20.”')], ('Fill in: 12, _, _, 15.', '13, 14', '16, 17'), use=LINE),
    W('19, 18', 'Counted back from 20', 'Found the right numbers but in the wrong boxes. The line goes up.', 'Start at 17. Go up.', [
        S('Touch 17', NL(17, 20, 1, t=nums(17, 20, 18, 19), m=[(17, 'start', 'r')]), '“What comes after **17**?”'), S('Hop on', NL(17, 20, 1, j=hops(17, 2)), '“**18**, then **19**.”'),
        S('Check the steps', towers((17, '17'), (18, '18', 'y'), (19, '19', 'y'), (20, '20')), '“Up, up, up: 17, **18, 19**, 20.”')], ('Fill in: 10, _, _, 13.', '11, 12', '12, 11'), use=LINE)], short='2 numbers before 20')]

E10 = [(0, '0'), (10, '10')]
D['k-use-a-number-line-to-20'] = [Q('The arrow points to 7', '7', [
    W('8', 'Counted the start mark', 'Said 1 at the first mark. But that mark is 0.', 'Say 0 at the first mark.', [
        S('Touch the first mark', NL(0, 10, 1, t=E10, m=[(0, 'start', 'b')]), '“This is **0**. I do not say 1.”'), S('Count the hops', NL(0, 10, 1, t=E10, j=hops(0, 7)), '“1, 2, 3, 4, 5, 6, **7**.”'),
        S('Write the number', NL(0, 10, 1, m=[(7, '7', 'r')]), '“The arrow points to **7**.”')], ('Line 0 to 10, only the ends have numbers. Point to 4. What is it?', '4', '5'), use=LINE),
    W('6', 'Skipped a mark', 'Jumped over 1 mark. So the count was 1 too small.', '1 hop, 1 number.', [
        S('Hop to every mark', NL(0, 10, 1, t=E10, j=hops(0, 3)), '“1, 2, 3. I miss **no** mark.”'), S('Hop to the arrow', NL(0, 10, 1, t=E10, j=hops(0, 7)), '“4, 5, 6, **7**.”'),
        S('Write the number', NL(0, 10, 1, m=[(7, '7', 'r')]), '“The arrow points to **7**.”')], ('Line 0 to 10, only the ends have numbers. Point to 8. What is it?', '8', '7'), use=LINE),
    W('3', 'Counted from the 10', 'Started at 10 and counted 3 hops back. We start at 0.', 'Start at 0.', [
        S('Find the start', NL(0, 10, 1, t=E10, m=[(0, 'start', 'b'), (7, '?', 'r')]), '“Where is **0**? We start here.”'), S('Hop from 0', NL(0, 10, 1, t=E10, j=hops(0, 7)), '“1, 2, 3, 4, 5, 6, **7**.”'),
        S('Write all the numbers', NL(0, 10, 1, m=[(7, '7', 'r')]), '“The arrow points to **7**.”')], ('Line 0 to 10, only the ends have numbers. Point to 6. What is it?', '6', '4'), use=LINE)])]

E1020 = [(10, '10'), (20, '20')]; H15 = [(10, '10'), (15, '15'), (20, '20')]
D['k-estimate-on-a-number-line-to-20'] = [Q('Arrow A shows 14', 'A', [
    W('B', 'Did not use halfway', 'Picked the arrow after halfway. Halfway is 15, and 14 comes before 15.', 'Halfway is 15. 14 is before it.', [
        S('Find halfway', NL(10, 20, 5, t=H15), '“10 here. 20 here. Halfway is **15**.”'), S('Say before or after', NL(10, 20, 1, t=H15, m=[(14, '14', 'r')]), '“14, 15. 14 is **before** 15.”'),
        S('Look at A and B', NL(10, 20, 5, t=H15, m=[(14, 'A', 'r'), (17.5, 'B', 'b')]), '“Before 15 there is **A**. A shows 14.”')], ('Draw a 10 to 20 line. Is 12 before or after halfway?', 'Before', 'After'), use=LINE),
    W('Circled halfway', 'Thinks 14 is halfway', '14 is close to halfway. But halfway from 10 to 20 is 15.', 'Halfway is 15, not 14.', [
        S('Hop 5 from 10', NL(10, 20, 1, t=H15, j=hops(10, 5)), '“11, 12, 13, 14, **15**. This is halfway.”'), S('Go back 1 hop', NL(10, 20, 1, t=H15, j=[(15, 14, '14')]), '“14 is **1 before** halfway.”'),
        S('Find the arrow', NL(10, 20, 5, t=H15, m=[(14, 'A', 'r')]), '“Close to 15, but before it: arrow **A**.”')], ('Draw a 10 to 20 line. Is 16 at or after halfway?', 'After', 'At halfway'), use=LINE)])]

D['k-compare-numbers-to-20'] = [Q('15 > 13', '>', [
    W('<', 'Turned the sign around', 'Put the point next to 15. The open side goes next to the greater number.', 'The open side is next to 15.', [
        S('Make 15 and 13', cmpr(15, 13), '“Which is greater? **15**.”'), S('Open the sign to 15', cmpr(15, 13, '>'), '“The **open** side is next to 15.”'),
        S('Read it', E('15 ((>)) 13'), '“15 is **greater than** 13.”')], ('18 ? 14', '>', '<'), use='cubes and 2 straws'),
    W('=', 'Looked at the tens only', 'Both numbers have 1 ten. But the ones are not the same: 5 and 3.', 'Same ten? Look at the ones.', [
        S('Show 15 and 13', MM((B(15), '15'), (B(13), '13')), '“1 ten here. 1 ten here. **Same**.”'), S('Compare the ones', OB((5, 'cube', 'b', '15'), (3, 'cube', 'y', '13'), z=36), '“5 ones and 3 ones. **5** is more.”'),
        S('Write the sign', cmpr(15, 13, '>'), '“15 is greater than 13. I write **>**.”')], ('17 ? 12', '>', '='), use=BLOCKS)], short='15 and 13'),
    Q('12 is less than 15', 'less than', [
    W('greater than', 'Mixed up the 2 words', 'Greater means more. 12 is not more than 15.', 'Less is smaller. Greater is bigger.', [
        S('Make 12 and 15', cmpr(12, 15), '“Which one is smaller? **12**.”'), S('Say the 2 words', TB(['less', 'smaller'], ['greater', 'bigger'], z=28), '“**Less**: make small hands. **Greater**: big hands.”'),
        S('Check on the line', NL(10, 20, 1, m=[(12, '12', 'r'), (15, '15', 'b')]), '“12 comes first. 12 is **less than** 15.”')], ('11 is (greater than / less than) 16.', 'less than', 'greater than'), show=0, use=CUBES)], short='12 and 15')]

D['k-order-numbers-to-20'] = [Q('Smallest first: 16, 17, 18', '16, 17, 18', [
    W('16, 18, 17', 'Copied the cards', 'Wrote the numbers as they are on the page.', 'Which is smaller, 17 or 18?', [
        S('Make 3 towers', towers((16, '16'), (18, '18', 'r'), (17, '17')), '“Up, then **down**. This is not in order.”'), S('Swap 18 and 17', towers((16, '16'), (17, '17', 'y'), (18, '18')), '“17 is smaller. It goes **before** 18.”'),
        S('Check on the line', NL(15, 20, 1, m=[(16, '16', 'r'), (17, '17', 'r'), (18, '18', 'r')]), '“**16, 17, 18**.”')], ('Put in order, smallest first: 12, 15, 13.', '12, 13, 15', '12, 15, 13'), use=CARDS),
    W('18, 17, 16', 'Started with the greatest', 'Put the numbers in order, but from big to small.', 'Smallest goes first.', [
        S('Find the smallest', NL(15, 20, 1, m=[(16, 'first', 'r')]), '“Which do we say first? **16**.”'), S('Build the steps up', towers((16, '16', 'y'), (17, '17'), (18, '18')), '“Start small. Go **up**.”'),
        S('Write the numbers', track('16 17 18'.split()), '“**16, 17, 18**.”')], ('Put in order, smallest first: 14, 11, 13.', '11, 13, 14', '14, 13, 11'), use=CARDS)])]

D['k-understand-20'] = [Q('20 is 2 tens and 0 ones', '2 tens and 0 ones', [
    W('0 tens and 2 ones', 'Swapped the boxes', 'Put the 2 with the ones. 2 ones is only 2 counters.', 'A full frame is 1 ten.', [
        S('Compare 2 and 20', MM((B(2), '2 ones'), (B(20), '2 tens')), '“Is 20 only 2 counters? **No**.”'), S('Count the full frames', T10(2), '“1 ten, **2 tens**.”'),
        S('Look for more ones', tb2(2, 0), '“No more counters: **0** ones. 20 is 2 tens and 0 ones.”')], ('Show 3 full ten frames. 30 is _ tens and _ ones.', '3 tens and 0 ones', '0 tens and 3 ones'), use='ten frames and base-ten blocks'),
    W('2 tens and 20 ones', 'Counted them all again', 'Found 2 tens. Then counted the same 20 counters as ones.', 'Ones are the ones left over.', [
        S('Count the tens', T10(2), '“2 full frames. **2** tens.”'), S('Look outside the frames', fr('r' * 10, 'r' * 10, '..........', lab=['1 ten', '2 tens', '0 ones']), '“Are any left over? None. **0**.”'),
        S('Write it', tb2(2, 0, 1), '“20 is 2 tens and **0** ones.”')], ('Show 1 full ten frame. 10 is _ ten and _ ones.', '1 ten and 0 ones', '1 ten and 10 ones'), use=FR2)])]

# ================================================================ numbers to 50
D['k-count-from-20-to-50'] = [Q('38, 39, then 40, 41, 42', '40 and 41', [
    W('310', 'Said thirty-ten', 'After thirty-nine said “thirty-ten” and wrote 310. After 39 comes a new ten: 40.', 'After 39 comes 40.', [
        S('Show 39', B(39), '“3 tens and 9 ones.”'), S('Add 1 more', B(40, n={'t': 1}), '“9 ones and 1 more make a new ten. **4 tens**.”'),
        S('Fill the track', track('38 39 40 41 42'.split(), [2, 3], [(1, 2, '')]), '“39, **40, 41**, 42.”')], ('What comes after 29?', '30', '210'), use=BLOCKS),
    W('30 and 31', 'Went back to 30', 'After 39 started the thirties again. The next ten is 40.', '30s are done. Now the 40s.', [
        S('Count the tens', NL(0, 50, 10, j=hops(0, 4, 10)), '“10, 20, **30, 40**.”'), S('Go from 39 to 40', HC(31, 42, hi=[39, 40]), '“39 is the last thirty. Then **40**.”'),
        S('Fill the track', track('38 39 40 41 42'.split(), [2, 3]), '“39, **40, 41**, 42.”')], ('What comes after 49?', '50', '40'), use='a number chart'),
    W('41 and 42', 'Skipped 40', 'Jumped from 39 to 41. Then 42 is there two times.', 'Do not jump over 40.', [
        S('Hop from 39', NL(38, 42, 1, t=nums(38, 42, 40, 41)), '“39 ... 1 hop. What is **here**?”'), S('Say 40', NL(38, 42, 1, j=[(39, 40, '40')]), '“39, **40**.”'),
        S('Fill the track', track('38 39 40 41 42'.split(), [2, 3]), '“39, **40, 41**, 42.”')], ('Fill in: 28, 29, _, 31.', '30', '31'), use=TRACK)])]

D['k-20-30-40-and-50'] = [Q('4 tens = 40', '4 tens, 40', [
    W('4 and 4', 'Wrote 4 in both boxes', '4 is how many tens. The number of counters is 40.', '4 tens is 40, not 4.', [
        S('Show 4 and 4 tens', MM((B(4), '4'), (B(40), '4 tens')), '“Is it the same? **No**.”'), S('Count in 10s', T10(4), '“10, 20, 30, **40**.”'),
        S('Write the number', tb2(4, 0), '“4 tens is **40**.”')], ('Show 3 full ten frames. What number?', '30', '3'), use='ten frames and base-ten blocks'),
    W('40 tens', 'Counted counters, not tens', 'Counted all 40 counters. “How many tens” asks for the full frames.', 'How many tens? Count the frames.', [
        S('Show 1 ten', fr('r' * 10), '“1 full frame is **1 ten**.”'), S('Count the frames', fr(*['r' * 10] * 4, lab=['1 ten', '2 tens', '3 tens', '4 tens']), '“1, 2, 3, **4** tens.”'),
        S('Say both', T10(4), '“**4** tens. That is **40**.”')], ('Show 2 full ten frames. How many tens?', '2 tens', '20 tens'), use=FRS),
    W('4 tens, 14', 'Mixed up forty and fourteen', 'For**ty** and four**teen** sound almost the same. 14 has only 1 ten.', 'Forty: 4 tens.', [
        S('Show both numbers', MM((B(14), '14'), (B(40), '40')), '“Four-**teen**: 1 ten. For-**ty**: 4 tens.”'), S('Count our tens', T10(4), '“10, 20, 30, **40**.”'),
        S('Write 4 tens', tb2(4, 0, 0), '“4 tens, 0 ones. **40**.”')], ('Show 5 full ten frames. What number?', '50', '15'), show=0, use=FRS)])]

D['k-the-number-line-to-50'] = [Q('30, 31, 32, 33, 34, 35', '32, 33, 34', [
    W('33, 34, 35', 'Skipped 32', 'Jumped from 31 to 33. Then 35 is there two times.', 'After 31 comes 32.', [
        S('Touch 31', NL(30, 35, 1, t=nums(30, 35, 32, 33, 34), m=[(31, '31', 'r')]), '“1 hop from **31**. What is it?”'), S('Hop on', NL(30, 35, 1, t=nums(30, 35, 32, 33, 34), j=hops(31, 3)), '“**32, 33, 34**.”'),
        S('Check the end', NL(30, 35, 1), '“30, 31, **32, 33, 34**, 35. It fits!”')], ('Fill in: 40, 41, _, _, _, 45.', '42, 43, 44', '43, 44, 45'), use=LINE),
    W('302, 303, 304', 'Wrote 30, then 2', 'Wrote thirty and then two, side by side. 32 has only 2 digits.', '3 tens and 2 ones: 32.', [
        S('Show thirty-two', MM((B(30), '30'), (B(2), '2')), '“30 and 2 more.”'), S('Write tens and ones', tb2(3, 2), '“3 tens. 2 ones. **32**.”'),
        S('Fill the line', NL(30, 35, 1), '“31, **32, 33, 34**, 35.”')], ('Say forty-three. The student writes it.', '43', '403'), use=BLOCKS)])]

H35 = [(30, '30'), (35, '35'), (40, '40')]
D['k-estimate-on-a-number-line-to-50'] = [Q('38 goes right of 35', 'right of 35', [
    W('left of 35', 'Thinks 38 is less than 35', 'Both numbers start with 3. Did not look at the 8 and the 5.', '38 is more than 35.', [
        S('Make 35 and 38', MM((B(35), '35'), (B(38), '38')), '“3 tens and 3 tens. Now the ones: 5 and **8**.”'), S('Count on from 35', NL(30, 40, 1, t=H35, j=hops(35, 3)), '“35 ... 36, 37, **38**.”'),
        S('Look where 38 is', NL(30, 40, 5, t=H35, m=[(38, '38', 'r')]), '“38 is close to 40. It is **right of 35**.”')], ('Draw a 20 to 30 line with 25 halfway. Where is 27?', 'right of 25', 'left of 25'), use=LINE),
    W('Pointed to the left', 'Mixed up left and right', 'Knows that 38 is more than 35, but went the wrong way on the line.', 'More: go to the right.', [
        S('Show left and right', NL(30, 40, 5, t=H35, m=[(31.5, 'left', 'b'), (38.5, 'right', 'r')]), '“Left. **Right**. Show me with your hand.”'), S('Walk to the big numbers', NL(30, 40, 1, m=[(35, '35', 'b')]), '“36, 37, 38 ... we go **right**.”'),
        S('Put 38 on the line', NL(30, 40, 5, t=H35, m=[(38, '38', 'r')]), '“38 is **right of 35**.”')], ('Draw a 10 to 20 line with 15 halfway. Where is 19?', 'right of 15', 'left of 15'), use=LINE)])]

D['k-count-in-10s'] = [Q('10, 20, 30, 40, 50', '20, 30', [
    W('11, 12', 'Counted in 1s', 'Went on by 1. In this track each step is 10.', '1 step is 1 full ten.', [
        S('Show 10', fr('r' * 10, lab=['10']), '“This is **10**.”'), S('Put 1 more ten each time', T10(3), '“10, **20, 30**.”'),
        S('Fill the track', track('10 20 30 40 50'.split(), [1, 2]), '“10, **20, 30**, 40, 50.”')], ('Count in 10s: 30, _, _, 60.', '40, 50', '31, 32'), use=FRS),
    W('15, 20', 'Counted in 5s', 'Went 10, 15, 20. That is only half a frame each time.', 'A full frame each time.', [
        S('Compare 5 and 10', fr('rrrrr', 'r' * 10, lab=['5', '10']), '“We count **full** frames.”'), S('Hop in 10s', NL(0, 50, 10, j=hops(10, 2, 10)), '“10 ... **20, 30**.”'),
        S('Fill the track', track('10 20 30 40 50'.split(), [1, 2]), '“10, **20, 30**, 40, 50. It fits!”')], ('Count in 10s: 20, _, _, 50.', '30, 40', '25, 30'), use=FRS)])]

T40 = '37 38 39 40 41 42'.split()
D['k-1-more-1-less'] = [Q('1 less than 40 is 39', '39', [
    W('41', 'Went the wrong way', 'Stepped on to 41. That is 1 more. Less goes back.', 'Less: 1 step back.', [
        S('Find 40', track(T40, [3]), '“Finger on **40**.”'), S('Step back 1', track(T40, [2], [(3, 2, '1 less')]), '“**Less**: back to the small numbers.”'),
        S('Check with blocks', MM((B(40), '40'), (B(39), '39')), '“1 less than 40 is **39**.”')], ('What is 1 less than 30?', '29', '31'), use=TRACK),
    W('30', 'Took a full ten away', 'Took 1 from the 4 in 40. That is 1 ten less, not 1 less.', 'Take away 1 one, not 1 ten.', [
        S('Show 40', T10(4), '“4 full frames: **40**.”'), S('Take 1 counter', fr(*['r' * 10] * 3, 'r' * 9), '“Only **1** counter goes. 1 box is empty.”'),
        S('Find it on the track', track(T40, [2], [(3, 2, '1 less')]), '“1 less than 40 is **39**.”')], ('What is 1 less than 50?', '49', '40'), use=FRS),
    W('40', 'Did not take a step', 'Said 1 at the 40 and stopped there. The step goes to the next box.', 'Move 1 box back.', [
        S('Put a toy on 40', track(T40, [3]), '“The toy is on 40. It did not **move** yet.”'), S('Jump back 1 box', track(T40, [2], [(3, 2, '1')]), '“1 jump. Now it is on **39**.”'),
        S('Hop on the line', NL(37, 42, 1, j=[(40, 39, '1 less')]), '“1 less than 40 is **39**.”')], ('What is 1 less than 20?', '19', '20'), use='a number track and a toy')])]

# ================================================================ numbers to 100
T60 = '57 58 59 60 61 62 63'.split()
D['k-count-from-50-to-100'] = [Q('57, 58, then 59 to 63', '59, 60, 61, 62, 63', [
    W('Skipped 60', 'Went from 59 to 61', 'Wrote 59, 61, 62, 63, 64. The new ten, 60, is missing.', 'After 59 comes 60.', [
        S('Hop from 59', NL(57, 63, 1, t=nums(57, 63, 60)), '“59 ... 1 hop. What is **here**?”'), S('Make the new ten', MM((B(59), '59'), (B(60, n={'t': 1}), '60')), '“1 more makes 6 tens: **60**.”'),
        S('Fill the track', track(T60, [3]), '“**59, 60, 61, 62, 63**.”')], ('Fill in: 68, 69, _, _.', '70, 71', '71, 72'), use=TRACK),
    W('Went back to 50', 'Started the 50s again', 'Wrote 59, 50, 51, 52, 53. After the 50s come the 60s.', 'The next ten is 60.', [
        S('Count the tens', NL(0, 70, 10, j=hops(0, 6, 10)), '“40, 50, **60**.”'), S('Look at the chart', HC(51, 70, hi=[59, 60]), '“59 is the last one with 5 tens. Then **60**.”'),
        S('Fill the track', track(T60, [3, 4, 5, 6]), '“59, **60, 61, 62, 63**.”')], ('Fill in: 78, 79, _, _.', '80, 81', '70, 71'), use='a number chart'),
    W('Wrote 510', 'Said fifty-ten', 'After fifty-nine said “fifty-ten”. 10 more than 50 has its own name: 60.', '5 tens and 1 ten: 6 tens.', [
        S('Show 59', B(59), '“5 tens and 9 ones.”'), S('Add 1 more', B(60, n={'t': 1}), '“A new ten! **6 tens** is 60.”'),
        S('Fill the track', track(T60, [3]), '“**59, 60, 61, 62, 63**.”')], ('What comes after 89?', '90', '810'), use=BLOCKS)])]

D['k-tens-to-100'] = [Q('7 tens is 70', '7 tens, 70', [
    W('7', 'Counted a ten as 1', 'Wrote 7 for the number. 7 is how many frames. Each frame has 10.', '7 tens is 70, not 7.', [
        S('Show 7 and 7 tens', MM((B(7), '7'), (B(70), '7 tens')), '“Is it the same? **No**.”'), S('Count in 10s', T10(7), '“10, 20, 30, 40, 50, 60, **70**.”'),
        S('Write the number', tb2(7, 0), '“7 tens is **70**.”')], ('Show 6 full ten frames. What number?', '60', '6'), use='ten frames and base-ten blocks'),
    W('17', 'Mixed up 70 and 17', 'Seven**ty** and seven**teen** sound almost the same. 17 has only 1 ten.', 'Seventy: 7 tens.', [
        S('Show both numbers', MM((B(17), '17'), (B(70), '70')), '“Seven-**teen**: 1 ten. Seven-**ty**: 7 tens.”'), S('Count our tens', T10(7), '“10, 20, 30, 40, 50, 60, **70**.”'),
        S('Write 7 tens', tb2(7, 0, 0), '“7 tens, 0 ones. **70**.”')], ('Show 8 full ten frames. What number?', '80', '18'), show=0, use=FRS),
    W('70 tens', 'Counted counters, not tens', 'Counted all 70 counters. “How many tens” asks for the full frames.', 'How many tens? Count the frames.', [
        S('Show 1 ten', fr('r' * 10), '“1 full frame is **1 ten**.”'), S('Count the frames', fr(*['r' * 10] * 7, lab=range(1, 8)), '“1, 2, 3, 4, 5, 6, **7** tens.”'),
        S('Say both', T10(7), '“**7** tens. That is **70**.”')], ('Show 9 full ten frames. How many tens?', '9 tens', '90 tens'), use=FRS)])]

E78 = [(70, '70'), (80, '80')]
D['k-the-number-line-to-100'] = [Q('The arrow is at 75', '75', [
    W('76', 'Counted the start mark', 'Said 71 at the first mark. But that mark is 70.', 'Say 70 at the first mark.', [
        S('Touch the first mark', NL(70, 80, 1, t=E78, m=[(70, 'start', 'b')]), '“This is **70**.”'), S('Hop to the arrow', NL(70, 80, 1, t=E78, j=hops(70, 5)), '“71, 72, 73, 74, **75**.”'),
        S('Write the number', NL(70, 80, 1, t=E78, m=[(75, '75', 'r')]), '“The arrow is at **75**.”')], ('Line 50 to 60, only the ends have numbers. Point to 54. What is it?', '54', '55'), use=LINE),
    W('74', 'Skipped a mark', 'Jumped over 1 mark. So the count was 1 too small.', '1 hop, 1 number.', [
        S('Hop to every mark', NL(70, 80, 1, t=E78, j=hops(70, 2)), '“71, 72. I miss **no** mark.”'), S('Hop to the arrow', NL(70, 80, 1, t=E78, j=hops(70, 5)), '“73, 74, **75**.”'),
        S('Check: it is halfway', NL(70, 80, 5, m=[(75, '75', 'r')]), '“Halfway from 70 to 80 is **75**.”')], ('Line 50 to 60, only the ends have numbers. Point to 58. What is it?', '58', '57'), use=LINE),
    W('5', 'Started at 0', 'Counted 5 hops: 1, 2, 3, 4, 5. But this line starts at 70.', 'Read the first number: 70.', [
        S('Read the 2 ends', NL(70, 80, 10, m=[(70, 'start', 'b')]), '“We start at **70**, not at 0.”'), S('Count on from 70', NL(70, 80, 1, t=E78, j=hops(70, 5)), '“70 ... 71, 72, 73, 74, **75**.”'),
        S('Show it with blocks', B(75), '“70 and 5 more. The arrow is at **75**.”')], ('Line 80 to 90, only the ends have numbers. Point to 83. What is it?', '83', '3'), use=LINE)])]

# ================================================================ tens and ones
MIX = 'rr' + 'y' * 8
D['k-understand-10'] = [Q('Does the ten frame show 10?', 'yes', [
    W('no', 'Thinks 2 colors cannot be 10', 'Saw red and yellow and said no. The color does not matter. All boxes are full.', 'Is it full? Then it is 10.', [
        S('Show a red frame', fr('r' * 10), '“Full. This is **10**.”'), S('Turn some over', fr(MIX), '“2 red, 8 yellow. Did I take any away? **No**.”'),
        S('Count them all', fr(MIX, num=1), '“1, 2, 3 ... **10**. The answer is **yes**.”')], ('Fill a ten frame with 4 red and 6 blue. Is it 10?', 'yes', 'no'), use='a ten frame and 2-color counters'),
    W('Said 8', 'Counted 1 color only', 'Counted the yellow counters and said it is not 10. The 2 red ones count too.', 'Count both colors.', [
        S('Count the red ones', fr('rr........', num=1), '“1, **2**. Now go on.”'), S('Count on in yellow', fr(MIX, num=1), '“2 ... 3, 4, 5, 6, 7, 8, 9, **10**.”'),
        S('Look: no empty box', PW(10, 2, 8), '“2 and 8 make 10. The answer is **yes**.”')], ('Put 3 red and 7 blue on a ten frame. How many?', '10', '7'), use='a ten frame and 2-color counters')])]

D['k-understand-11-12-and-13'] = [Q('1 ten and 3 ones: 13 beads', '13', [
    W('12', 'Guessed', 'Said a number that is close. Did not look at the beads.', 'Look: 10 red. Then count on.', [
        S('Look at the red beads', beads(10, 0, 1), '“How many red? **10**.”'), S('Count on in white', beads(10, 3, 2), '“10 ... 11, 12, **13**.”'),
        S('Show it on frames', teen(3), '“10 and 3. There are **13**.”')], ('Show 10 beads and 1 more. How many?', '11', 'A guess, like 13'), use='beads or counters'),
    W('3', 'Counted the white beads', 'Counted only the 3 ones. The 10 red beads count too.', 'All the beads: 10 and 3.', [
        S('Look at the string', beads(10, 3), '“Red **and** white. We count all.”'), S('Start at 10', beads(10, 3, 2), '“10 ... 11, 12, **13**.”'),
        S('Write the number', tb2(1, 3), '“1 ten and 3 ones. There are **13**.”')], ('Show 10 red and 2 white beads. How many?', '12', '2'), use='beads or counters')], short='The beads'),
    Q('1 ten and 3 ones is 13', '13', [
    W('31', 'Wrote the ones first', 'Wrote 3, then 1. 31 is 3 tens and 1 one.', 'The ten goes first.', [
        S('Show 1 ten and 3 ones', B(13), '“**1** ten. **3** ones.”'), S('Look at 13 and 31', MM((B(13), '13'), (B(31), '31')), '“31 has 3 tens. We have **1**.”'),
        S('Write the ten first', tb2(1, 3, 0), '“1 ten, 3 ones: **13**.”')], ('1 ten and 5 ones is', '15', '51'), use=BLOCKS),
    W('103', 'Wrote 10, then 3', 'Wrote 10 and 3 side by side. That is too big.', '1 ten, 3 ones: 2 digits.', [
        S('Show 10 and 3', teen(3), '“10 and 3 more.”'), S('Write 1 digit in each box', tb2(1, 3), '“**1** ten. **3** ones.”'),
        S('Find it on the track', track('10 11 12 13 14'.split(), [3], [(0, 3, '3 more')]), '“11, 12, 13. It is **13**.”')], ('1 ten and 2 ones is', '12', '102'), use=FR2)], short='1 ten and 3 ones')]

D['k-understand-14-15-and-16'] = [Q('1 ten and 4 ones is 14', '14', [
    W('41', 'Wrote the ones first', 'We say **four** first in fourteen. So the 4 was written first.', 'The ten goes first.', [
        S('Look at the frames', teen(4), '“**1** full frame. **4** more.”'), S('Look at 14 and 41', MM((B(14), '14'), (B(41), '41')), '“41 has 4 tens. We have **1** ten.”'),
        S('Write the ten first', tb2(1, 4, 0), '“1 ten, 4 ones: **14**.”')], ('Show 1 ten and 6 ones. What number?', '16', '61'), use=FR2),
    W('40', 'Mixed up fourteen and forty', 'Four**teen** and for**ty** sound almost the same. 40 is 4 tens.', 'Teen: 1 ten and some more.', [
        S('Show both numbers', MM((B(14), '14'), (B(40), '40')), '“Four-**teen**. For-**ty**.”'), S('Count on from 10', teen(4, lab=0, num=1), '“10 ... 11, 12, 13, **14**.”'),
        S('Write the number', tb2(1, 4), '“1 ten, 4 ones: **14**.”')], ('Say sixteen. The student writes it.', '16', '60'), show=0, use=FR2),
    W('104', 'Wrote 10, then 4', 'Wrote 10 and 4 side by side. 14 has only 2 digits.', '1 ten, 4 ones: 2 digits.', [
        S('Show 10 and 4', teen(4), '“10 and 4 more.”'), S('Write 1 digit in each box', tb2(1, 4), '“**1** ten. **4** ones.”'),
        S('Find it on the track', track('10 11 12 13 14'.split(), [4], [(0, 4, '4 more')]), '“11, 12, 13, 14. It is **14**.”')], ('Show 1 ten and 5 ones. What number?', '15', '105'), use=FR2)])]

D['k-understand-17-18-and-19'] = [Q('19 is 1 ten and 9 ones', '1 ten and 9 ones', [
    W('9 and 1', 'Swapped the ten and the ones', 'Wrote 9 tens and 1 one. We say **nine** first in nineteen, but the 9 is ones.', '1 full frame: 1 ten.', [
        S('Count the full frames', fr('r' * 10, lab=['1 ten']), '“How many are full? **1**.”'), S('Look at the other frame', fr('r' * 10, 'y' * 9, lab=['1 ten', '9 ones']), '“This is not full. It is **9** ones.”'),
        S('Say the sentence', tb2(1, 9), '“19 is **1** ten and **9** ones.”')], ('17 is _ ten and _ ones.', '1 and 7', '7 and 1'), use=FR2),
    W('10 and 9', 'Wrote 10 for 1 ten', 'Counted the 10 counters. The box asks how many **tens**: 1.', 'A full frame is 1 ten.', [
        S('Join 10 ones', MM((B((0, 0, 10)), '10 ones'), (B(10), '1 ten')), '“10 ones together: **1** ten.”'), S('Say tens and ones', B(19), '“**1** ten. **9** ones.”'),
        S('Fill the boxes', tb2(1, 9, 0), '“19 is **1** ten and 9 ones.”')], ('18 is _ ten and _ ones.', '1 and 8', '10 and 8'), use=BLOCKS),
    W('1 and 10', 'Counted the empty box', 'Counted all 10 boxes of frame 2. But 1 box is empty.', 'Count the counters, not the boxes.', [
        S('Find the empty box', fr('y' * 9), '“Is it full? **No**. 1 box is empty.”'), S('Count the counters', fr('y' * 9, num=1), '“1, 2, 3 ... **9**.”'),
        S('Say the sentence', fr('r' * 10, 'y' * 9, lab=['1 ten', '9 ones']), '“19 is 1 ten and **9** ones.”')], ('Show 17 on 2 ten frames. _ ten and _ ones?', '1 and 7', '1 and 10'), use=FR2)])]

D['k-count-by-making-groups-of-tens'] = [Q('3 tens and 4 ones: 34', '34', [
    W('7', 'Added 3 and 4', 'Counted each group of ten as 1: **3 + 4 = 7**.', '1 group is 10 crayons.', [
        S('Look in 1 group', crays(10, 10, ring=1), '“How many are in the ring? **10**, not 1.”'), S('Count the groups in 10s', crays(30, 10, ring=2), '“10, 20, **30**.”'),
        S('Count on the 4', crays(34, 10, ring=2), '“30 ... 31, 32, 33, **34**.”')], ('Make 2 tens and 5 ones with sticks. How many?', '25', '7'), use='34 crayons or sticks'),
    W('43', 'Swapped tens and ones', 'Wrote the 4 ones first. 43 is 4 tens and 3 ones.', 'The tens go first.', [
        S('Count the rings', crays(34, 10, ring=1), '“**3** rings. **4** are left.”'), S('Write the tens first', tb2(3, 4, 0), '“3 tens, then 4 ones.”'),
        S('Check with blocks', MM((B(34), '34'), (B(43), '43')), '“3 tens and 4 ones is **34**.”')], ('Make 4 tens and 1 one with sticks. How many?', '41', '14'), use='34 crayons or sticks'),
    W('30', 'Forgot the 4 left over', 'Counted the 3 groups and stopped. 4 crayons are not in a group.', 'Count the ones outside too.', [
        S('Count the groups', crays(30, 10, ring=2), '“10, 20, **30**. Are we done?”'), S('Look for more', crays(34, 10, ring=2), '“No! **4** are left.”'),
        S('Count on', NL(28, 36, 1, j=hops(30, 4)), '“30 ... 31, 32, 33, **34**.”')], ('Put out 23 sticks. Make tens. How many in all?', '23', '20'), use='34 crayons or sticks')])]

D['k-groups-of-tens-and-ones'] = [Q('2 tens and 4 ones = 24', '24', [
    W('6', 'Counted each rod as 1', 'Counted 2 rods and 4 cubes: **2 + 4 = 6**. But 1 rod is 10.', '1 rod is 10.', [
        S('Touch 1 rod', MM((B(10), '1 rod'), (B((0, 0, 10)), '10 cubes')), '“It is the **same**. 1 rod is 10.”'), S('Count the rods in 10s', NL(0, 30, 10, j=hops(0, 2, 10)), '“10, **20**.”'),
        S('Count on the cubes', B(24, n={'o': 4}), '“20 ... 21, 22, 23, **24**.”')], ('Show 3 rods and 2 cubes. What number?', '32', '5'), show=0, use=BLOCKS),
    W('42', 'Swapped tens and ones', 'Wrote the 4 first. 42 is 4 tens and 2 ones.', 'The tens go first.', [
        S('Say the blocks', B(24), '“**2** tens. **4** ones.”'), S('Look at 24 and 42', MM((B(24), '24'), (B(42), '42')), '“42 has 4 rods. We have **2**.”'),
        S('Write the tens first', tb2(2, 4, 0), '“2 tens, 4 ones: **24**.”')], ('Show 5 rods and 1 cube. What number?', '51', '15'), use=BLOCKS),
    W('204', 'Wrote 20, then 4', 'Wrote 20 and 4 side by side. 24 has only 2 digits.', '2 tens, 4 ones: 2 digits.', [
        S('Show 20 and 4', MM((B(20), '20'), (B(4), '4')), '“20 and 4 more.”'), S('Write 1 digit in each box', tb2(2, 4), '“**2** tens. **4** ones.”'),
        S('Put them together', B(24), '“21, 22, 23, 24. It is **24**.”')], ('Show 3 rods and 5 cubes. What number?', '35', '305'), use=BLOCKS)])]

D['k-partition-into-tens-and-ones'] = [Q('35 is 30 and 5', '30 and 5', [
    W('3 and 5', 'Wrote 3, not 30', 'Wrote the digits in the circles. But the 3 is 3 tens, so that part is 30.', '3 tens is 30.', [
        S('Make 35', B(35), '“3 tens and 5 ones.”'), S('Count the tens', T10(3), '“10, 20, **30**. 3 tens is 30.”'),
        S('Fill the circles', PW(35, 30, 5), '“35 is **30** and **5**.”')], ('Break apart 42.', '40 and 2', '4 and 2'), use=BLOCKS),
    W('50 and 3', 'Swapped tens and ones', 'Made 5 tens and 3 ones. That is 53, not 35.', 'The first digit is the tens.', [
        S('Look at 35 and 53', MM((B(35), '35'), (B(53), '53')), '“35 has **3** tens. 53 has 5 tens.”'), S('Pull 35 apart', MM((B(30), '30'), (B(5), '5')), '“3 tens here. 5 ones here.”'),
        S('Fill the circles', PW(35, 30, 5), '“35 is **30** and **5**.”')], ('Break apart 26.', '20 and 6', '60 and 2'), use=BLOCKS)])]
