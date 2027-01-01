"""Kindergarten, second batch: sorting, size, mass, capacity, turns, position, shapes, parts and wholes, adding and subtracting within 10."""
import math
from kit import *

D = {}
INK, RED, BLUE, YEL = '#1A1614', '#C62828', '#0D47A1', '#F6C96A'
WATER, GRAY = '#8EC5EE', '#A9A29A'
COUNT = 'counters'
FRAME = 'a ten frame and counters'


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3, d=''): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def rect(x, y, w, h, f, k=2.4, r=0): return f"<rect x='{x:g}' y='{y:g}' width='{w:g}' height='{h:g}' rx='{r}' fill='{f}' stroke='{INK}' stroke-width='{k}'/>"
def circ(x, y, r, f, k=2.4, c=INK): return f"<circle cx='{x:g}' cy='{y:g}' r='{r:g}' fill='{f}' stroke='{c}' stroke-width='{k}'/>"
def path(d, f, k=2.4): return f"<path d='{d}' fill='{f}' stroke='{INK}' stroke-width='{k}' stroke-linejoin='round'/>"
def at(x, y, s, k=1): return f"<g transform='translate({x:g} {y:g}) scale({k:g})'>{s}</g>"
def cross(x, y, z): return ln(x, y, x + z, y + z, RED, 4.5) + ln(x + z, y, x, y + z, RED, 4.5)


CNT = dict(r='#DB4A4A', y='#F2C230', b='#5B8FD0', g='#6DB56F')
def item(c):
    """One thing, 40 by 40. r y b g counters, R Y B G cubes, * star, v bird, o cookie, e bear, l ball."""
    if c in CNT: return circ(20, 20, 18, CNT[c])
    if c.lower() in CNT: return rect(3, 3, 34, 34, CNT[c.lower()], 2.4, 3)
    if c in '*#':
        p = [(20 + (19 if i % 2 == 0 else 8.5) * math.sin(i * math.pi / 5), 21 - (19 if i % 2 == 0 else 8.5) * math.cos(i * math.pi / 5)) for i in range(10)]
        return path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in p) + 'Z', CNT['y' if c == '*' else 'r'], 2)
    if c == 'v': return path('M4 16L15 22Q20 12 27 12Q35 12 35 20Q34 33 20 33Q9 33 4 16Z', '#3F74C6', 2) + path('M34 17L40 20L34 22Z', '#F0A45D', 1.4) + path('M14 24Q20 20 25 25Q20 30 14 24Z', '#2B559B', 1.4) + "<circle cx='29' cy='18' r='2' fill='#fff'/>"
    if c == 'o': return circ(20, 20, 18, '#C98B4A') + ''.join(f"<circle cx='{x}' cy='{y}' r='2.6' fill='#4E2A10'/>" for x, y in ((13, 13), (25, 12), (20, 21), (11, 25), (28, 25)))
    if c == 'e': return circ(9, 9, 6, '#8A5A2B', 2) + circ(31, 9, 6, '#8A5A2B', 2) + circ(20, 21, 16, '#8A5A2B') + "<ellipse cx='20' cy='27' rx='7' ry='5.5' fill='#E2BC8C'/>" + "<circle cx='14' cy='18' r='2' fill='#1A1614'/><circle cx='26' cy='18' r='2' fill='#1A1614'/><circle cx='20' cy='25' r='2.4' fill='#1A1614'/>"
    if c == 'l': return circ(20, 20, 18, '#D9362F') + f"<path d='M4 13Q20 25 36 13M4 27Q20 15 36 27' fill='none' stroke='{INK}' stroke-width='1.8'/>"
    return ''


def P(s, n=None, x=0, hi=None, frame=0, w=None, lab=None, cap=''):
    """Things to count: '|' = a new line, '.' an empty place, ' ' a gap. n = 1 counts them all from 1; n = (6, 7) counts from the thing with number 6 (from 0) and says 7 there. w = {4: '5'} a word under one thing.
    x = the last x are crossed out. hi = (3, 6) yellow behind those things. frame = 1 a ten frame. lab = words before the lines, cap = words under it all."""
    if n == 1: n = (0, 1)
    w = w or {}; c = 48; H = c + (24 if n or w else 0); rows = s.split('|'); lw = max(len(q) for q in lab) * 14 + 12 if lab else 0
    tot = sum(ch not in '. ' for ch in s if ch != '|'); k = 0; a = b = ''; W = 0
    for j, r in enumerate(rows):
        X = 4 + lw; y = 4 + j * H
        if lab: b += tx(lw / 2, y + 31, lab[j], 23, INK)
        for ch in r:
            if ch == ' ': X += 20; continue
            if frame: a += rect(X, y, c, c, '#fff', 2.6)
            if ch != '.':
                if hi and hi[0] <= k < hi[1]: a += f"<rect x='{X}' y='{y}' width='{c}' height='{c}' rx='8' fill='#FFE79A'/>"
                b += at(X + 4, y + 4, item(ch))
                if k >= tot - x: b += cross(X + 6, y + 6, c - 12)
                t = w.get(k, k - n[0] + n[1] if n and k >= n[0] else '')
                if t != '': b += tx(X + c / 2, y + c + 19, t, 22)
                k += 1
            X += c
        W = max(W, X)
    e = 4 + len(rows) * H + 2; z = min(34, W / 6)
    return SV(W + 4, e + (z + 22 if cap else 0), a + b + (tx(W / 2 + 2, e + z + 8, cap, round(z), INK) if cap else ''))


TEN = [(i, str(i)) for i in range(11)]
def hop(a, b, lo=0, hi=10, W=240, **o):
    """Jumps of 1 from a to b on a number line, counted 1, 2, 3 over the jumps."""
    d = 1 if b > a else -1
    return NL(lo, hi, 1, W=280 if hi - lo > 8 else W, t=[(i, str(i)) for i in range(lo, hi + 1)], j=[(a + i * d, a + (i + 1) * d, str(i + 1)) for i in range(abs(b - a))], **o)


# a balance scale with things on it
BUCKET = path('M-20 -34L-15 0H15L20 -34Z', '#5AAAE0') + "<path d='M-20 -34Q0 -56 20 -34' fill='none' stroke='#1A1614' stroke-width='2.4'/>" + f"<ellipse cx='0' cy='-34' rx='20' ry='5' fill='#DCEBF7' stroke='{INK}' stroke-width='2'/>"
BALL = circ(0, -21, 20, '#F2C230') + f"<path d='M-18 -29Q0 -16 18 -29M-18 -13Q0 -26 18 -13' fill='none' stroke='{INK}' stroke-width='1.8'/>"
CAN = rect(-13, -38, 26, 38, '#D9362F', 2.4, 3) + rect(-13, -27, 26, 14, '#fff', 1.6)
BOOK = rect(-18, -42, 36, 42, '#3A6FC4', 2.4, 3) + rect(-8, -34, 19, 9, '#fff', 1.4)
def cubes(*h, num=0, c=16):
    """Cubes in towers: cubes(3, 2, 2) = 7 cubes. num = 1 counts them."""
    s = ''; k = 0
    for i, n in enumerate(h):
        for j in range(n):
            x = (i - len(h) / 2) * c; k += 1; s += rect(x, -(j + 1) * c, c, c, '#DB4A4A', 1.8) + (tx(x + c / 2, -(j + 1) * c + c * .76, k, c * .74, '#fff') if num else '')
    return s
def scale(l, r, t='', words=('', '')):
    """t = 'l' or 'r': that side is down."""
    d = 20 if t == 'l' else -20 if t == 'r' else 0; Y = 92
    s = path('M150 88L172 158H128Z', GRAY) + ln(62, Y + d, 238, Y - d, INK, 6) + circ(150, Y, 6, INK)
    for x, y, i, w in ((62, Y + d, l, words[0]), (238, Y - d, r, words[1])):
        s += path(f'M{x - 48} {y}H{x + 48}Q{x} {y + 26} {x - 48} {y}Z', '#D5D9DD') + at(x, y - 1, i, 1.2) + (tx(x, 184, w, 22, RED) if w else '')
    return SV(300, 192 if words[0] or words[1] else 164, s)
def big(i, w=70, h=66, k=1.9): return SV(w * k, h * k, at(w * k / 2, (h - 4) * k, i, k))
HOLD = SV(270, 160, at(68, 118, BUCKET, 1.9) + at(200, 118, BALL, 1.9) + tx(68, 152, 'bucket', 26, INK) + tx(200, 152, 'ball', 26, INK))


# cups, glasses, jugs
def pot(w, h, full=0, kind='glass', c=0):
    """An open container w by h, part full of water, its bottom at y = 0 and its middle at x = 0. kind: glass, cup (a handle), bucket. c = its color line."""
    a, b = w / 2, w / 2 - (7 if kind == 'bucket' else 0); y = -h * full; q = b + (a - b) * full
    s = (f"<path d='M{-q:g} {y:g}L{-b:g} 0H{b:g}L{q:g} {y:g}Z' fill='{WATER}'/>" if full else '') + f"<path d='M{-a:g} {-h}L{-b:g} 0H{b:g}L{a:g} {-h}' fill='none' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
    if kind == 'cup': s += f"<path d='M{a:g} {-h * .8:g}Q{a + 20:g} {-h * .8:g} {a + 20:g} {-h * .5:g}T{a:g} {-h * .2:g}' fill='none' stroke='{INK}' stroke-width='4'/>"
    if kind == 'bucket': s += f"<path d='M{-a:g} {-h}Q0 {-h - 32} {a:g} {-h}' fill='none' stroke='{INK}' stroke-width='3'/>"
    return s
def stand(*i, H=130, gap=26):
    """Containers side by side: (drawing, width, word)."""
    x = 8; s = ''; wd = any(q[2] for q in i)
    for d, w, t in i: s += at(x + w / 2, H, d) + (tx(x + w / 2, H + 32, t, 24, INK) if t else ''); x += w + gap
    return SV(x - gap + 10, H + (44 if wd else 8), s)
def cups(n, num=0, full=1, per=5, frm=1, first=0):
    """n small cups; num = 1 counts them (from frm). first = so many of them stand a bit apart."""
    s = ''; H = 88 if num else 62; W = 0
    for i in range(n):
        x = 30 + i % per * 74 + (18 if first and i >= first else 0); y = 52 + i // per * H; s += at(x, y, pot(38, 42, .85 if full else 0, 'cup')) + (tx(x, y + 28, frm + i, 24) if num else ''); W = max(W, x + 46)
    return SV(W, 60 + (n - 1) // per * H + (26 if num else 0), s)


# arrows and turns
ARR = 'M-30 -9H8V-22L34 0L8 22V9H-30Z'   # points right
def arrow(x, y, deg, f=RED, k=1): return f"<g transform='translate({x:g} {y:g}) rotate({deg}) scale({k:g})'>" + path(ARR, f) + '</g>'
def turn(q, start=180, end=1):
    """Turns with the clock from the start arrow: q quarter turns are colored and counted."""
    c = 100; s = circ(c, c, 84, '#fff', 3); pt = lambda a, r: (c + r * math.cos(math.radians(a)), c + r * math.sin(math.radians(a)))
    for i in range(q):
        a, b, m = pt(start + 90 * i, 84), pt(start + 90 * i + 90, 84), pt(start + 90 * i + 45, 56)
        s += path(f'M{c} {c}L{a[0]:.1f} {a[1]:.1f}A84 84 0 0 1 {b[0]:.1f} {b[1]:.1f}Z', '#FFE79A', 2) + tx(m[0], m[1] + 10, i + 1, 28)
    for i in range(4): a = pt(start + 90 * i, 84); s += ln(c, c, *a, GRAY, 2, '5 5')
    A = lambda a, f: ln(c, c, *pt(a, 60), f, 9) + "<path d='M{:.1f} {:.1f}L{:.1f} {:.1f}L{:.1f} {:.1f}Z' fill='{}'/>".format(*pt(a, 82), *pt(a - 17, 58), *pt(a + 17, 58), f)
    if q % 4 or not end: s += A(start, '#7D8790')
    if end: s += A(start + 90 * q, RED)
    return SV(200, 200, s + circ(c, c, 6, INK))
def two(a, b, w=('Start', 'End')):
    s = rect(4, 4, 110, 100, '#fff', 3, 10) + arrow(59, 54, a, '#C3C9CE', 1.2) + tx(140, 64, '→', 30, INK) + rect(166, 4, 110, 100, '#fff', 3, 10) + arrow(221, 54, b, RED, 1.2)
    return SV(280, 136, s + tx(59, 130, w[0], 22, INK) + tx(221, 130, w[1], 22, INK))


# things in squares
def shp(k):
    return {'c': circ(35, 35, 22, '#F2C230', 3), 's': rect(15, 15, 40, 40, '#2F66C9', 3)}.get(k, '')
def car(left=0):
    s = path('M-28 8V-4L-18 -6L-10 -20H10L18 -6L28 -3V8Z', '#D9362F', 2.4) + path('M-7 -7L-4 -16H7L11 -7Z', '#CFE5F7', 1.8) + circ(-15, 10, 8, '#3a3a3a') + circ(15, 10, 8, '#3a3a3a') + circ(25, 0, 3.4, YEL, 1.4)
    return f"<g transform='scale({-1 if left else 1} 1)'>{s}</g>"
def strip(n, put=(), top='', words=(), jump=()):
    """n squares in a row. put = [(square from 0, drawing)], words = [(x, word, color)] under it, jump = (from, to) an arrow for each square moved, counted."""
    c = 56; y = 44 if jump else 4; s = ''.join(rect(4 + i * c, y, c, c, '#fff', 3) for i in range(n)) + ''.join(at(4 + i * c, y, d, .8) for i, d in put)
    if jump:
        a, b = jump; d = 1 if b > a else -1
        for i in range(abs(b - a)): u = 4 + (a + i * d + .5) * c; v = u + d * c; s += f"<path d='M{u:g} {y - 4}Q{(u + v) / 2:g} {y - 38} {v - d * 4:g} {y - 8}' fill='none' stroke='#1F4E8C' stroke-width='3'/><path d='M{v:g} {y - 2}l{-d * 13} -5l{d * 9} -9Z' fill='#1F4E8C'/>" + tx((u + v) / 2, y - 27, i + 1, 19)
    return SV(n * c + 8, y + c + (36 if words else 6), s + ''.join(tx(x, y + c + 27, w, 23, f) for x, w, f in words))
CAR = lambda i, left=0: (i, at(35, 38, car(left), 1))


def fly(z=1):
    """The butterfly of the exit slide."""
    s = ''.join(f"<g transform='scale({k} 1)'>" + path('M2 -4C8 -34 44 -38 42 -14C40 4 16 6 2 0Z', '#F08A24') + path('M2 2C16 2 34 8 30 22C24 36 8 26 2 8Z', '#F2C230') + '</g>' for k in (1, -1))
    return s + f"<ellipse cx='0' cy='2' rx='4' ry='20' fill='{INK}'/>" + ln(0, -16, -9, -32, INK, 2.4) + ln(0, -16, 9, -32, INK, 2.4)


# ================================================================ sorting
def star(c): return at(0, 0, item('*').replace(CNT['y'], c))
def hoops(*g, words=('', '')):
    """2 hoops with drawings of 40 by 40 in them."""
    s = ''
    for j, q in enumerate(g): s += f"<ellipse cx='{76 + j * 158}' cy='52' rx='73' ry='48' fill='#fff' stroke='{INK}' stroke-width='3'/>" + ''.join(at(14 + j * 158 + 42 * i, 32, d) for i, d in enumerate(q)) + (tx(76 + j * 158, 130, words[j], 23, INK) if words[j] else '')
    return SV(312, 140 if words[0] else 104, s)
ST = [star(CNT[c]) for c in 'yrb']; CI = [item(c) for c in 'ryb']; WS = [star('#fff')] * 3; WC = [item('r').replace(CNT['r'], '#fff')] * 3
D['k-sort-objects'] = [Q('The rule is shape', 'shape', [
    W('Circled color', 'Looked at the colors', 'Saw red, yellow and blue. But both hoops have all 3 colors.', 'Same colors in both hoops? Then not color.', [
        S('Look at the colors', hoops(ST, CI), '“Is red in this hoop? Is red in that hoop?” (Yes, yes)'), S('Take the color away', hoops(WS, WC), '“No color now. Are the hoops different? **Yes**.”'),
        S('Name each hoop', hoops(ST, CI, words=('stars', 'circles')), '“Stars here. Circles here. The rule is **shape**.”')], ('Hoop 1: red and blue triangles. Hoop 2: red and blue squares. The rule?', 'shape', 'color'), use='colored shapes and 2 hoops'),
    W('Circled both words', 'Thinks both are the rule', 'Sees colors and shapes in the hoops. The rule is what is the same in 1 hoop.', 'What is the same in 1 hoop?', [
        S('Look in 1 hoop', SV(200, 130, f"<ellipse cx='100' cy='65' rx='95' ry='60' fill='#fff' stroke='{INK}' stroke-width='3'/>" + ''.join(at(22 + 54 * i, 42, d, 1.2) for i, d in enumerate(ST))), '“What is the same? All **stars**.”'),
        S('Are the colors the same?', P('yrb'), '“Yellow, red, blue. **Not** the same. So color is not the rule.”'),
        S('Say 1 rule', hoops(ST, CI, words=('all stars', 'all circles')), '“All stars. All circles. The rule is **shape**.”')], ('Hoop 1: red star, red ball. Hoop 2: blue star, blue ball. The rule?', 'color', 'both'), show=1, use='colored shapes and 2 hoops')])]

D['k-sort-into-categories-count-each-group-and-find-the-total'] = [Q('Balls 4, bears 3, total 7', 'Total 7', [
    W('Total 4', 'Copied 1 group', 'Counted the balls and wrote 4 again. The bears are not in it.', 'Total means all of them.', [
        S('Count the balls', P('llll', 1), '“1, 2, 3, **4** balls. Is that all?” (No)'), S('Put the bears with them', P('llll|eee'), '“Total is **all** of them. Balls **and** bears.”'),
        S('Count them all', P('llll|eee', 1), '“1, 2, 3, 4 ... 5, 6, 7. The total is **7**.”')], ('5 cups and 2 spoons. What is the total?', '7', '5'), use='toys'),
    W('Total 6', 'Missed 1', 'Counted all the toys but missed 1. They are not in a line, so it is easy to miss one.', 'Put them in a line. Touch each one.', [
        S('Put them in a line', P('llll|eee'), '“Balls in a line. Bears in a line.”'), S('Touch and count', P('llll|eee', 1), '“1 touch, 1 number: 1, 2, 3, 4, 5, 6, **7**.”'),
        S('Fill in the table', TB(['Balls', '4'], ['Bears', '3'], ['Total', '7'], hi=[(2, 1)]), '“4 balls. 3 bears. **7** in total.”')], ('Drop 8 counters on the table. How many?', '8', '7'), use='toys'),
    W('3 balls, 4 bears', 'Wrote in the wrong row', 'The counts are right, but they are in the wrong rows. There are 4 balls and 3 bears.', 'Look at the picture in the row first.', [
        S('Touch the first row', big(at(-20, -40, item('l')), 50, 50, 2.6), '“What is in this row? **Balls**.”'), S('Count only the balls', P('llll|eee', w={0: '1', 1: '2', 2: '3', 3: '4'}, hi=(0, 4)), '“**4** balls. I write 4 in the ball row.”'),
        S('Then the bear row', TB(['Balls', '4'], ['Bears', '3'], ['Total', '7'], hi=[(0, 1), (1, 1)]), '“4 balls. 3 bears. The total is **7**.”')], ('2 cups, 6 spoons. How many in each row?', 'cups 2, spoons 6', 'cups 6, spoons 2'), use='toys')])]

# ================================================================ size, mass and capacity
WORDS = lambda *h: TB(['long', 'short'], ['heavy', 'light'], ['large', 'small'], z=26, hi=list(h))
D['k-compare-lengths-and-heights'] = [Q('The butterfly is light, small and short', 'light, small, short', [
    W('Circled only short', 'Stopped after 1 word', 'Short is right. But 2 more words are true for the butterfly.', 'Read every word. Say yes or no.', [
        S('Look at the 2 animals', XT(0), '“The butterfly is **short**. Is there more to say?”'), S('Ask 3 questions', WORDS((0, 1)), '“Long or short? Heavy or light? Large or small?”'),
        S('Circle 1 word in each row', WORDS((0, 1), (1, 1), (2, 1)), '“The butterfly is **light, small and short**.”')], ('A mouse next to a horse. Use the 6 words for the mouse.', 'short, light, small', 'short'), show=2, use='2 toy animals'),
    W('Circled large, heavy', 'Looked at the elephant', 'These words are true for the elephant. The question is about the butterfly.', 'Point to the butterfly first.', [
        S('Point to the butterfly', SV(200, 160, at(100, 84, fly(), 2)), '“We talk about **this** one.”'), S('Put it next to the elephant', XT(0), '“Which one is large? The elephant. The butterfly is **small**.”'),
        S('Say the butterfly words', TB(['Elephant', 'Butterfly'], ['long', 'short'], ['heavy', 'light'], ['large', 'small'], h=1, hi=[(1, 1), (2, 1), (3, 1)]), '“The butterfly is **light, small and short**.”')], ('An ant next to a camel. Is the ant large or small?', 'small', 'large'), show=2, use='2 toy animals')])]

D['k-heavier-and-lighter'] = [Q('The bucket is heavier than the ball', 'heavier', [
    W('Circled lighter', 'Mixed up the 2 words', 'Saw that the bucket went down, but used the wrong word.', 'Down is heavier. Up is lighter.', [
        S('Hold both things', HOLD, '“Which one pulls your hand down?” (The bucket)'), S('Say the word for each side', scale(BUCKET, BALL, 'l', ('heavier', 'lighter')), '“**Down** is heavier. **Up** is lighter.”'),
        S('Say the sentence', E('The bucket is', '**heavier**.'), '“The bucket went down. It is **heavier**.”')], ('The rock side goes down. The rock is ? than the leaf.', 'heavier', 'lighter'), use='a balance scale'),
    W('Picked the ball', 'Thinks up means heavier', 'Saw that the ball side is high and thought high means more. High means lighter.', 'The heavy side goes down.', [
        S('Start with a level scale', scale('', ''), '“Nothing on it. It is **level**.”'), S('Put the bucket on', scale(BUCKET, '', 'l'), '“The bucket pulls this side **down**.”'),
        S('Put the ball on', scale(BUCKET, BALL, 'l', ('down', 'up')), '“The bucket side is still down. The bucket is **heavier**.”')], ('The book side is down. The cup side is up. Which is heavier?', 'the book', 'the cup'), use='a balance scale')])]

D['k-measure-mass'] = [Q('The can is as heavy as 7 cubes', '7', [
    W('6', 'Missed 1 cube', 'Counted the cubes but missed 1.', 'Take the cubes off. Put them in a line.', [
        S('Look at the scale', scale(CAN, cubes(3, 2, 2)), '“The scale is **level**. The 2 sides are the same.”'), S('Put the cubes in a line', P('RRRR|RRR'), '“Now I can see every cube.”'),
        S('Touch and count', P('RRRR|RRR', 1), '“1, 2, 3, 4, 5, 6, 7. **7** cubes.”')], ('Make a pile of 9 cubes. How many cubes?', '9', '8'), show=2, use='a balance scale and cubes'),
    W('8', 'Counted 1 cube twice', 'Counted 1 cube 2 times, or counted the can too.', 'Move each cube when you count it.', [
        S('Count only this side', scale(CAN, cubes(3, 2, 2), '', ('can', 'cubes')), '“We count the **cubes**. Not the can.”'), S('Move each cube', P('RRR RRRR', w={0: '1', 1: '2', 2: '3'}, hi=(0, 3)), '“I move it, then I say the number: 1, 2, 3 ...”'),
        S('Count the towers', SV(170, 156, at(85, 152, cubes(3, 2, 2, num=1, c=48))), '“1 number on each cube. The last number is **7**.”')], ('Make a pile of 5 cubes. How many cubes?', '5', '6'), use='a balance scale and cubes')])]

def small(l, r, w):
    """A small level scale, for 2 side by side."""
    return path('M80 100L98 146H62Z', GRAY) + ln(8, 98, 152, 98, INK, 6) + at(40, 95, l, 1.35) + at(118, 95, r, 1.35) + tx(80, 176, w, 25, INK)
M48 = SV(336, 184, small(BALL, cubes(4), 'ball: 4') + at(174, 0, small(BOOK, cubes(4, 4), 'book: 8')))
D['k-compare-mass'] = [Q('The ball is lighter than the book', 'lighter', [
    W('Circled heavier', 'Thinks 4 is more than 8', 'Looked at the cubes and thought 4 is more. But 8 is more than 4.', 'More cubes means heavier.', [
        S('Make 2 towers', LB(('ball', 4, 'y', '4'), ('book', 8, 'b', '8'), up=1), '“4 cubes. 8 cubes. Which is more? **8**.”'), S('Put them on 1 scale', scale(BALL, BOOK, 'r'), '“The book has more cubes. It goes **down**.”'),
        S('Say it', TB(['ball', 'lighter'], ['book', 'heavier'], hi=[(0, 1)]), '“4 is less than 8. The ball is **lighter**.”')], ('A cup is 3 cubes. A shoe is 9 cubes. The cup is ?', 'lighter', 'heavier'), show=0, use='cubes and a balance scale'),
    W('Said the same', 'Looked only at the scales', 'Both scales are level, so it looks the same. But the number of cubes is not the same.', 'Level? Now count the cubes.', [
        S('Look at both scales', M48, '“Both scales are level. Now count the cubes.”'), S('Compare the cubes', P('RRRR|RRRRRRRR'), '“The ball: 4. The book: 8. **Not** the same.”'),
        S('Put them on 1 scale', scale(BALL, BOOK, 'r', ('lighter', 'heavier')), '“The ball goes up. The ball is **lighter**.”')], ('A key is 2 cubes. A cup is 7 cubes. The key is ? than the cup.', 'lighter', 'the same'), use='cubes and a balance scale')])]

CUPA = pot(56, 54, 0, 'cup'); BUCB = pot(92, 88, 0, 'bucket')
D['k-full-and-empty'] = [Q('The bucket can hold the most water', 'B', [
    W('A', 'Mixed up most and least', 'Picked the cup. The cup holds the least water.', 'Most is the big one.', [
        S('Show both', stand((CUPA, 80, 'A'), (BUCB, 100, 'B')), '“A cup. A bucket. Which one is big?”'), S('Fill them', stand((pot(56, 54, .9, 'cup'), 80, 'least'), (pot(92, 88, .9, 'bucket'), 100, 'most')), '“A little water: **least**. A lot of water: **most**.”'),
        S('Circle the bucket', stand((BUCB, 110, 'B')), '“The bucket holds the most. **B**.”')], ('Show a spoon and a pot. Which can hold the most water?', 'the pot', 'the spoon'), use='a cup, a bucket and water'),
    W('Said the same', 'Saw that both are empty', 'Both are empty now, so they look the same. The question is how much each one **can** hold.', 'Can hold: how much when it is full.', [
        S('Look inside', stand((CUPA, 80, 'empty'), (BUCB, 100, 'empty')), '“No water now. What if we fill them?”'), S('Pour 1 full cup in B', stand((CUPA, 80, 'A'), (pot(92, 88, .3, 'bucket'), 100, 'B: not full')), '“1 cup is in the bucket. Is it full?” (No)'),
        S('Fill the bucket', stand((pot(92, 88, .92, 'bucket'), 110, 'B')), '“It can hold more cups. **B** holds the most.”')], ('Show an empty mug and an empty pot. Which holds more?', 'the pot', 'the same'), use='a cup, a bucket and water')])]

GL = lambda a, b, u='A', v='B': stand((pot(74, 112, a), 78, u), (pot(74, 112, b), 78, v), gap=44)
D['k-compare-volume'] = [Q('A has more water than B', 'more', [
    W('Circled less', 'Mixed up more and less', 'Saw that the water is different, but used the wrong word.', 'High water is more. Low water is less.', [
        S('Point to the top of the water', GL(.86, .12), '“A is high. B is low.”'), S('Say the word for each', GL(.86, .12, 'more', 'less'), '“A lot is **more**. A little is **less**.”'),
        S('Say the sentence', E('A has **more**', 'than B.'), '“A is nearly full. A has **more** water.”')], ('2 same cups: 1 nearly empty, 1 full. The full one has ? water.', 'more', 'less'), use='2 same cups and water'),
    W('Said the same', 'Looked at the glasses', 'The 2 glasses are the same size. But the water in them is not the same.', 'Look at the water, not the glass.', [
        S('Look at the glasses', GL(0, 0), '“The glasses are the same. Now look inside.”'), S('Look at the water', GL(.86, .12), '“Is the water the same?” (No)'),
        S('Look at only the water', LB(('A', 86, '#8EC5EE'), ('B', 12, '#8EC5EE'), up=1), '“A is higher. A has **more** water than B.”')], ('2 same cups: C is full, D is half full. C has ? water than D.', 'more', 'the same'), use='2 same cups and water')])]

G1 = pot(44, 124, .92)
def pour(n, num=1): # n glasses, 2 cups for each
    s = ''
    for i in range(n): s += at(40 + i * 206, 134, G1) + ''.join(at(94 + i * 206 + k * 62, 134, pot(30, 36, .85, 'cup')) + (tx(94 + i * 206 + k * 62, 168, i * 2 + k + 1, 24) if num else '') for k in range(2))
    return SV(n * 206 + 6, 176 if num else 142, s)
D['k-measure-capacity'] = [Q('2 glasses need 4 cups', '4', [
    W('2', 'Counted only 1 glass', '2 cups fill **1** glass. The question is about 2 glasses.', '2 cups for this one. 2 cups for that one.', [
        S('Fill 1 glass', pour(1), '“1, 2 cups. **1** glass is full.”'), S('Put another glass', pour(2, 0), '“This glass needs 2 cups too.”'),
        S('Count all the cups', pour(2), '“1, 2 ... 3, 4. **4** cups.”')], ('5 cups fill 1 jug. How many cups fill 2 jugs?', '10', '5'), show=2, use='2 glasses, cups and water'),
    W('3', 'Put 1 more cup', 'Counted 1 more cup for the new glass: 2, then 3. But the new glass needs 2 cups.', '1 cup does not fill a glass.', [
        S('Pour 1 cup', stand((pot(44, 124, .46), 90, 'not full'), (pot(30, 36, 0, 'cup'), 70, '1 cup'), H=140, gap=36), '“1 cup. Is the glass full?” (No)'), S('Pour 1 more cup', stand((G1, 50, 'full'), (at(-36, 0, pot(30, 36, 0, 'cup')) + at(28, 0, pot(30, 36, 0, 'cup')), 124, '2 cups'), H=140, gap=40), '“2 cups. Now it is **full**.”'),
        S('2 cups for each glass', cups(4, 1, first=2), '“2 cups, and 2 more cups. **4** cups.”')], ('3 cups fill 1 jug. How many cups fill 2 jugs?', '6', '4'), use='2 glasses, cups and water')])]

JA = pot(84, 104, .9, 'cup'); JB = pot(50, 52, .9, 'cup')
D['k-compare-capacity'] = [Q('A fills 5 cups. B fills 2 cups.', 'A', [
    W('B', 'Picked fewer cups', 'Picked the one that fills 2 cups. Greater capacity means it holds **more**.', 'More cups means it holds more.', [
        S('Say what greater means', E('greater = **more**'), '“Greater capacity: it holds **more**.”'), S('Count the cups', OB((5, 'cup', 'l', 'A'), (2, 'cup', 'l', 'B'), num=1, z=42), '“A fills 5 cups. B fills 2. **5** is more.”'),
        S('Circle A', stand((JA, 110, 'A: 5'), (JB, 76, 'B: 2')), '“**A** has the greater capacity.”')], ('A pot fills 6 cups. A mug fills 1 cup. Greater capacity?', 'the pot', 'the mug'), use='2 jugs, cups and water'),
    W('Said the same', 'Saw that both are full', 'Both are full, so they look the same. But a small one is full with less water.', 'Pour both out. Count the cups.', [
        S('Look at both', stand((JA, 110, 'full'), (JB, 76, 'full')), '“Both are full. Do they hold the same?”'), S('Pour A out', cups(5, 1), '“1, 2, 3, 4, **5** cups.”'),
        S('Pour B out', cups(2, 1), '“1, **2** cups. 5 is more than 2. **A** is greater.”')], ('A full pot fills 8 cups. A full mug fills 1 cup. Greater capacity?', 'the pot', 'the same'), use='2 jugs, cups and water')])]

# ================================================================ turns and position
D['k-describe-turns'] = [Q('The arrow turns from left to up', 'quarter turn', [
    W('half turn', 'Did not count the quarters', 'Saw a turn and picked half. After a half turn the arrow points the **other** way.', 'Count the quarters: only 1.', [
        S('Look at the start and the end', two(180, 270), '“It points left. Then it points **up**.”'), S('Count the quarters', turn(1), '“1 small turn. That is **1 quarter**.”'),
        S('Look at a half turn', MM((turn(1), 'quarter'), (turn(2), 'half')), '“Half is 2 quarters. Ours is 1: a **quarter turn**.”')], ('An arrow points up. Then it turns to point right. What turn?', 'quarter turn', 'half turn'), use='a paper arrow'),
    W('full turn', 'Thinks a turn is a full turn', 'Thinks every turn goes all the way round. After a full turn the arrow is back at the start.', 'Full turn: back at the start.', [
        S('Do a full turn', turn(4), '“1, 2, 3, 4. The arrow is **back** at the start.”'), S('Look at our arrow', two(180, 270), '“Start: left. End: up. Is it back?” (No)'),
        S('Do our turn', turn(1), '“It stops here. It is a **quarter turn**.”')], ('An arrow points up. Then it turns to point down. What turn?', 'half turn', 'full turn'), show=0, use='a paper arrow')])]

D['k-describe-position-left-and-right'] = [Q('The circle is to the left of the square', 'left', [
    W('Circled right', 'Mixed up left and right', 'Does not know which side is left, or said where the **square** is.', 'Start at the square. Go to the circle.', [
        S('Show left and right', strip(4, words=[(46, '← left', RED), (186, 'right →', INK)]), '“This side is **left**. This side is right.”'), S('Put your finger on the square', strip(4, [(1, shp('s'))]), '“We start here, at the **square**.”'),
        S('Go to the circle', strip(4, [(0, shp('c')), (1, shp('s'))], words=[(46, '← left', RED)]), '“I go this way. The circle is to the **left**.”')], ('Put a cup to the left of a book. Where is the cup?', 'left', 'right'), show=2, use='2 toys and a left arrow card'),
    W('Said next to', 'Did not say which side', 'It is true: the circle is next to the square. But we need to say which side.', 'Next to, on which side?', [
        S('Look at the 2 sides', strip(3, [(1, shp('s'))], words=[(32, '?', RED), (144, '?', RED)]), '“2 places are next to the square. Which one?”'), S('Name the 2 sides', strip(3, [(1, shp('s'))], words=[(34, 'left', INK), (144, 'right', INK)]), '“This is left. This is right.”'),
        S('Put the circle in', strip(3, [(0, shp('c')), (1, shp('s'))], words=[(34, 'left', RED)]), '“The circle is to the **left** of the square.”')], ('Put a pen to the right of a book. Where is the pen?', 'right', 'next to'), use='2 toys')])]

D['k-describe-position-forwards-and-backwards'] = [Q('The car moves forward 3 squares', 'forward', [
    W('Circled backward', 'Did not look at the front', 'Did not look where the car faces. The front of the car goes first, so it is forward.', 'Find the front of the car.', [
        S('Find the front', SV(170, 110, at(78, 58, car(), 2.4) + arrow(0, 0, 0, RED, 0)), '“Here is the light. This is the **front**.”'), S('Show both ways', SV(300, 176, at(46, 36, car(), 1.4) + arrow(124, 32, 0, RED, .8) + tx(214, 42, 'forward', 26, RED) + at(124, 128, car(), 1.4) + arrow(46, 124, 180, GRAY, .8) + tx(236, 134, 'backward', 24, INK)), '“Front first: **forward**. Back first: backward.”'),
        S('Move the car', strip(6, [CAR(4)], jump=(1, 4)), '“1, 2, 3. The front goes first: **forward**.”')], ('A car faces left. It moves left. Forward or backward?', 'forward', 'backward'), use='a toy car'),
    W('Said right', 'Looked at the page', 'The car goes to the right on the page. But the question is: forward or backward?', 'Where does the front go?', [
        S('Turn the car around', strip(4, [CAR(3, 1)], jump=(3, 1)), '“This car goes left. The front is first. It is **forward** too.”'), S('Look at our car', strip(6, [CAR(1)]), '“Where is the front?” (This side)'),
        S('Move it 3 squares', strip(6, [CAR(4)], jump=(1, 4)), '“It goes where the front points: **forward**.”')], ('Face the window. Walk to it. Forward or backward?', 'forward', 'to the window'), show=0, use='a toy car')])]

def updown(a='heart', gap=1, words=0, only=''):
    h, st = f"<path d='M40 74C-10 40 14 -2 40 22C66 -2 90 40 40 74Z' fill='#D9362F' stroke='{INK}' stroke-width='3'/>", at(0, 0, item('*').replace(CNT['y'], '#F08A24'), 2)
    y = 88 if gap else 66; s = (h if only != 'star' else f"<rect x='4' y='4' width='72' height='72' rx='10' fill='#fff' stroke='{RED}' stroke-width='3' stroke-dasharray='6 5'/>") + at(0, y, st)
    return SV(200 if words else 84, y + 84, s + (tx(140, 48, words[0], 24, RED) + tx(140, y + 50, words[1], 24, INK) if words else ''))
D['k-describe-position-above-and-below'] = [Q('The heart is above the star', 'above', [
    W('Circled below', 'Looked at the star', 'Said where the **star** is. The star is below the heart. The question is about the heart.', 'The question starts with the heart.', [
        S('Point to the heart', updown(words=('heart', 'star')), '“The question says: The **heart** is ...”'), S('Start at the star', updown(only='star', words=('above', '')), '“I start at the star. I go **up**.”'),
        S('Say the sentence', updown(words=('above', 'below')), '“The heart is **above** the star.”')], ('Hold a cup over a book. The cup is ? the book.', 'above', 'below'), use='2 toys'),
    W('Said on', 'Mixed up on and above', 'On means it touches. The heart does not touch the star.', 'On touches. Above can have a space.', [
        S('Show on', SV(200, 130, at(100, 82, BALL, 1.7) + rect(50, 82, 100, 40, '#C9A06A', 3)), '“The ball is **on** the box. It touches.”'), S('Lift it up', SV(200, 160, at(100, 72, BALL, 1.5) + ln(40, 92, 40, 112, RED, 3) + ln(33, 92, 47, 92, RED, 3) + ln(33, 112, 47, 112, RED, 3) + rect(50, 114, 100, 40, '#C9A06A', 3)), '“Now there is a space. The ball is **above** the box.”'),
        S('Look at the heart', updown(words=('above', '')), '“It does not touch. The heart is **above** the star.”')], ('Hold a ball over a box, no touch. Where is the ball?', 'above', 'on'), use='a ball and a box')])]

# ================================================================ shapes
SO = lambda *t, **o: SH(*[dict(t=a, c=c, **({'l': l} if l else {}), **x) for a, c, l, x in t], **o)
ABC = lambda **k: SO(('cube', 'g', 'A', {}), ('cylinder', 'g', 'B', {'ring': 1} if k else {}), ('cone', 'g', 'C', {}))
D['k-recognise-and-name-3d-shapes'] = [Q('The cylinder is B', 'B', [
    W('C', 'Both have a round face', 'Picked the cone. A cone has a round face too, but it has a point.', 'A cylinder has no point.', [
        S('Touch the top of each', SO(('cylinder', 'g', 'flat top', {}), ('cone', 'g', 'point', {})), '“This top is flat. This top is a **point**.”'), S('Count the circles', SO(('cylinder', 'g', '2 circles', {}), ('cone', 'g', '1 circle', {})), '“A cylinder has 2 circles. A cone has 1.”'),
        S('Circle the cylinder', ABC(r=1), '“2 circles and no point. **B** is the cylinder.”')], ('Show a can and a party hat. Which is the cylinder?', 'the can', 'the hat'), use='a can and a party hat'),
    W('A', 'Does not know the word', 'Picked the cube. A cube has only flat faces. A cylinder has a curved side.', 'A cylinder looks like a can. It can roll.', [
        S('Hold a can', SO(('cylinder', 'r', 'can', {}), z=130), '“This is a can. It is a **cylinder**. Say it.”'), S('Try to roll each one', SO(('cube', 'g', 'does not roll', {}), ('cylinder', 'g', 'rolls', {'rot': 90})), '“The cube does not roll. On its side, the cylinder **rolls**.”'),
        S('Find the one like a can', ABC(r=1), '“Which one looks like a can? **B**.”')], ('Show a can, a box and a ball. Which is the cylinder?', 'the can', 'the box'), use='a can and a cube')])]

CCC = lambda **k: SO(('cone', 'r', 'A', {}), ('cone', 'r', 'B', {}), ('cube', 'r', 'C', {'ring': 1} if k else {}))
D['k-sort-3-d-shapes'] = [Q('The odd one out is C, the cube', 'C', [
    W('A', 'Did not compare them', 'Picked a cone (A or B). But the 2 cones are the same.', 'Find 2 that are the same first.', [
        S('Find 2 the same', SO(('cone', 'r', 'A', {}), ('cone', 'r', 'B', {})), '“A is a cone. B is a cone. **The same**.”'), S('Put them together', SO(('cone', 'r', 'A', {}), ('cone', 'r', 'B', {}), ('?', 'r', '', {})), '“The cones go together. Which one is left?”'),
        S('Circle the one left', CCC(r=1), '“The cube is not a cone. The odd one out is **C**.”')], ('Show 2 cans and 1 ball. Which is the odd one out?', 'the ball', 'a can'), use='2 cones and a cube'),
    W('Said none', 'Looked only at the color', 'All 3 are red, so they look the same. Look at the shape too.', 'Same color. Is it the same shape?', [
        S('Look at the color', P('rrr'), '“Red, red, red. The color does not help us.”'), S('Feel the top of each', SO(('cone', 'r', 'point', {}), ('cone', 'r', 'point', {}), ('cube', 'r', 'flat', {})), '“A point. A point. **Flat**.”'),
        S('Circle the different one', CCC(r=1), '“This one has no point. The odd one out is **C**.”')], ('Show 2 blue cubes and 1 blue ball. Which is the odd one out?', 'the ball', 'none'), use='2 cones and a cube')])]

def sided(pts, c, lab=''):
    """A shape with its sides counted outside."""
    n = len(pts); mx, my = sum(x for x, _ in pts) / n, sum(y for _, y in pts) / n; s = path('M' + 'L'.join(f'{x} {y}' for x, y in pts) + 'Z', c, 4)
    for i in range(n):
        (a, b), (u, v) = pts[i], pts[(i + 1) % n]; x, y = (a + u) / 2, (b + v) / 2; d = math.hypot(v - b, u - a); nx, ny = (v - b) / d, -(u - a) / d
        s += tx(x + nx * 18, y + ny * 18 + 9, i + 1, 26)
    return SV(max(x for x, _ in pts) + 32, max(y for _, y in pts) + (62 if lab else 32), s + (tx(mx, max(y for _, y in pts) + 58, lab, 24, INK) if lab else ''))
TRI = [(100, 24), (168, 142), (32, 142)]; REC = [(32, 32), (192, 32), (192, 112), (32, 112)]
SQR = lambda **k: SH(dict(t='square', c='g', **k))
D['k-recognise-and-name-2d-shapes'] = [Q('4 sides. It is a square', '4 sides, square', [
    W('Circled triangle', 'Saw a point at the top', 'The square is turned, so it has a point at the top, like a triangle. But it has 4 sides.', 'Do not look at the point. Count the sides.', [
        S('Count the sides', SQR(rot=45, sides=1), '“1, 2, 3, **4** sides.”'), S('Look at a triangle', sided(TRI, YEL), '“A triangle has **3** sides. So it is not a triangle.”'),
        S('Turn it back', SH(dict(t='square', c='g', rot=45), dict(t='square', c='g')), '“I turn it. It is a **square**. It has 4 sides.”')], ('Hold a rectangle card on 1 corner. What shape is it?', 'rectangle', 'triangle'), show=0, use='a paper square'),
    W('Said diamond', 'Thinks turning changes it', 'Thinks a turned square is a new shape. It is still a square.', 'Turn it. It is the same shape.', [
        S('Show a square', SQR(), '“What is this?” (A square)'), S('Turn it slowly', SH(dict(t='square', c='g'), dict(t='square', c='g', rot=20), dict(t='square', c='g', rot=45)), '“Is it a new shape? No. I only **turned** it.”'),
        S('Count the sides', SQR(rot=45, sides=1), '“4 sides, all the same. It is still a **square**.”')], ('Turn a square card on 1 corner. What shape is it?', 'square', 'diamond'), use='a paper square'),
    W('5 sides', 'Counted 1 side twice', 'Went round the shape and counted the first side again.', 'Put a dot on the first side. Stop there.', [
        S('Mark the first side', SQR(rot=45, sides=['●', '', '', '']), '“I start here. I put a dot.”'), S('Count and stop at the dot', SQR(rot=45, sides=1), '“1, 2, 3, 4. I see my dot. I **stop**.”'),
        S('Check with 4 sticks', E('**4** sides', 'square'), '“4 sticks make it. **4** sides. It is a square.”')], ('Draw a triangle. How many sides?', '3', '4'), use='a paper square and a marker')])]

SQS = [('square', 'p', 'B', {'rot': 45}), ('square', 'y', 'C', {}), ('square', 'o', 'E', {'rot': 20})]
TRS = [('triangle', 'b', 'A', {}), ('triangle', 'g', 'D', {'rot': -40})]
UP = lambda l, z=1: [(t, c, w, {}) for t, c, w, _ in l]
D['k-sort-2d-shapes'] = [Q('Triangles A, D. Squares B, C, E', 'triangles A, D', [
    W('Left out B and E', 'Thinks a turned one is new', 'Put only C with the squares. B and E are turned, but they are squares too.', 'Turn the paper. Is it a square now?', [
        S('Look at B and E', SO(SQS[0], SQS[2]), '“They look different. Let us turn them.”'), S('Turn them', SO(*UP([SQS[0], SQS[2]])), '“Now what are they? **Squares**.”'),
        S('Put all 3 with the squares', SO(*SQS), '“4 sides, all the same. Squares: **B, C, E**. Triangles: A, D.”')], ('Cut out 3 squares. Turn 2 of them. How many squares?', '3', '1'), use='paper shapes and 2 hoops'),
    W('Put B in triangles', 'Saw the point at the top', 'B has a point at the top, like a triangle. But B has 4 sides.', 'Count the sides of B.', [
        S('Count the sides of A', sided(TRI, '#7A9AC2', 'A'), '“1, 2, 3. A triangle has **3** sides.”'), S('Count the sides of B', SH(dict(t='square', c='p', l='B', rot=45, sides=1)), '“1, 2, 3, **4**. B is not a triangle.”'),
        S('Put B with the squares', SO(*SQS), '“B is a square. Squares: **B, C, E**. Triangles: A, D.”')], ('Hold a square card on 1 corner. Triangle or square?', 'square', 'triangle'), use='paper shapes and 2 hoops')])]

def patt(s, new=0, hi=(), bars=()):
    """Circles c, squares s, empty boxes _. new = the last ones are new (red ring), bars = lines after these things. 6 in the first line, then the next 2 at the end."""
    c = 50; o = ''; n = len(s)
    for i, k in enumerate(s):
        x = 4 + i * c + sum(14 for b in bars if i >= b)
        if i in hi or i >= n - new: o += f"<rect x='{x}' y='4' width='{c}' height='{c}' rx='9' fill='#FFE79A'/>"
        o += circ(x + 25, 29, 19, '#DB4A4A') if k == 'c' else rect(x + 7, 11, 36, 36, '#2F66C9') if k == 's' else f"<rect x='{x + 6}' y='10' width='38' height='38' rx='9' fill='#fff' stroke='{INK}' stroke-width='2.4' stroke-dasharray='6 5'/>"
    return SV(8 + n * c + 14 * len(bars), 58, o)
def rows3(*r):
    """Pattern lines one under the other."""
    return SV(max(q['w'] for q in r), sum(q['h'] + 8 for q in r), ''.join(at(0, sum(p['h'] + 8 for p in r[:i]), q['s']) for i, q in enumerate(r)))
D['k-patterns-with-2d-and-3d-shapes'] = [Q('Next: circle, circle', 'circle, circle', [
    W('Drew circle, square', 'Thinks it is 1 circle, 1 square', 'Drew 1 circle, then a square. But 2 circles come before each square.', 'Say it out loud: circle, circle, square.', [
        S('Say the pattern', rows3(patt('ccs'), patt('ccs')), '“Circle, circle, square. Circle, circle, square.”'), S('Count the circles', patt('ccs', hi=(0, 1)), '“How many circles before the square? **2**.”'),
        S('Say it again and draw', rows3(patt('ccs'), patt('ccs'), patt('cc', 2)), '“After the square: **circle, circle**.”')], ('Clap, clap, stamp, clap, clap, stamp. What are the next 2?', 'clap, clap', 'clap, stamp'), show=2, use='circles and squares'),
    W('Drew 2 squares', 'Copied the last shape', 'Drew the last shape again. The pattern starts again after the square.', 'After the square, start again.', [
        S('Find the part that repeats', patt('ccs', hi=(0, 1, 2)), '“Circle, circle, square. This part comes **again**.”'), S('Cut the pattern in parts', rows3(patt('ccs'), patt('ccs'), patt('__')), '“1 part. 2 parts. Now a **new** part starts.”'),
        S('Start the new part', rows3(patt('ccs'), patt('ccs'), patt('cc', 2)), '“A new part starts with **circle, circle**.”')], ('Red, red, blue, red, red, blue. What are the next 2?', 'red, red', 'blue, blue'), use='circles and squares')])]

def sticks(n=4, num='', k=None, balls=1, z=1):
    """A shape of n sticks and n balls. num = 's' counts the sticks, 'b' the balls, k = only the first k sticks."""
    V_ = {4: [(24, 24), (156, 24), (156, 156), (24, 156)], 3: [(90, 20), (166, 154), (14, 154)]}[n]; s = t = ''; mx = sum(x for x, _ in V_) / n; my = sum(y for _, y in V_) / n; k = n if k is None else k
    for i in range(n):
        (a, b), (c, d) = V_[i], V_[(i + 1) % n]
        if i < k:
            s += ln(a, b, c, d, INK, 13) + ln(a, b, c, d, '#D9A05B', 8); u, v = (a + c) / 2, (b + d) / 2
            if num == 's': t += tx(u + (mx - u) * (.45 if n == 3 else .32), v + (my - v) * (.62 if n == 3 else .32) + 10, i + 1, 28)
        if balls: t += circ(a, b, 13, '#F08A24') + (tx(a, b + 7, i + 1, 19, INK) if num == 'b' else '')
    return SV(180, 180, s + t)
D['k-build-and-draw-shapes'] = [Q('4 sides. It is a square', '4 sides, square', [
    W('8', 'Counted sticks and balls', 'Counted 4 sticks and 4 balls. The sticks are the sides. The balls are the corners.', 'A side is a stick. Do not count balls.', [
        S('Hold up 1 stick, 1 ball', SV(220, 110, ln(20, 40, 120, 40, INK, 15) + ln(20, 40, 120, 40, '#D9A05B', 10) + circ(180, 40, 18, '#F08A24') + tx(70, 90, 'side', 26, RED) + tx(180, 90, 'corner', 26, INK)), '“The stick is a **side**. The ball is a corner.”'), S('Take the balls away', sticks(4, balls=0), '“Now I see only sides.”'),
        S('Count the sticks', sticks(4, 's'), '“1, 2, 3, 4. **4** sides. It is a square.”')], ('Make a triangle with sticks and balls. How many sides?', '3', '6'), show=2, use='sticks and clay balls'),
    W('Circled triangle', 'Mixed up the names', 'Does not know the 2 names yet. A triangle has 3 sides. This shape has 4.', '3 sides: triangle. 4 sides: square.', [
        S('Count our sticks', sticks(4, 's'), '“1, 2, 3, **4** sides.”'), S('Build a triangle', sticks(3, 's'), '“1, 2, 3. A triangle has **3** sides.”'),
        S('Say both names', MM((sticks(3), 'triangle'), (sticks(4), 'square')), '“3 sides: triangle. 4 sides: **square**.”')], ('Build a shape with 3 sticks. Triangle or square?', 'triangle', 'square'), show=2, use='sticks and clay balls'),
    W('5', 'Counted 1 stick twice', 'Went round the shape and counted the first stick again.', 'Take each stick off when you count it.', [
        S('Touch the first stick', sticks(4, 's', 1), '“I start here: **1**. I do not count it again.”'), S('Take the sticks off', SV(200, 150, ''.join(ln(20 + i * 50, 12, 20 + i * 50, 108, INK, 15) + ln(20 + i * 50, 12, 20 + i * 50, 108, '#D9A05B', 10) + tx(20 + i * 50, 144, i + 1, 26) for i in range(4))), '“1, 2, 3, **4** sticks.”'),
        S('Build it again', sticks(4, 's'), '“4 sticks, 4 sides. It is a **square**.”')], ('Build a triangle. How many sides?', '3', '4'), use='sticks and clay balls')])]

def tris(gap=0, join=0, x0=10):
    """The 2 triangles of the exit slide; gap = how far apart, 0 = they make the rectangle (join = 1: no line between them)."""
    a, b = f'M{x0} 10H{x0 + 160}L{x0} 90Z', f'M{x0 + 160 + gap} 10V90H{x0 + gap}Z'
    return SV(180 + gap, 100, rect(x0, 10, 160, 80, '#F5CBDD', 3.4) if join else path(a, '#F5CBDD', 3.4) + path(b, '#CBDDF2', 3.4))
D['k-compose-shapes-from-smaller-shapes'] = [Q('2 triangles make this rectangle', 'rectangle', [
    W('Circled square', 'Thinks 2 always make a square', 'Thinks 2 triangles always make a square. These triangles are long, so the shape is long.', 'Put them together. Look at the sides.', [
        S('Push them together', tris(24), '“2 triangles. Push the long sides together.”'), S('Look at the sides', tris(), '“2 long sides, 2 short sides. A square has 4 sides the **same**.”'),
        S('Compare the 2 shapes', SH(dict(t='rectangle', c='p', l='rectangle'), dict(t='square', c='y', l='square')), '“Ours is long. It is a **rectangle**.”')], ('Cut a long card corner to corner. Join it. What shape?', 'rectangle', 'square'), use='2 paper triangles'),
    W('Said triangle', 'Looked at the small shapes', 'Said the name of the 2 small shapes. The question is about the new shape they make.', 'Go round the outside with a finger.', [
        S('Name the small shapes', tris(24), '“This is a triangle. This is a triangle.”'), S('Join them. Go round it', tris(0, 1), '“Go round the outside: 1, 2, 3, **4** sides.”'),
        S('Name the new shape', sided(REC, '#F5CBDD'), '“4 sides: 2 long, 2 short. A **rectangle**.”')], ('Put 2 same squares side by side. What shape do they make?', 'rectangle', 'square'), use='2 paper triangles')])]

# ================================================================ parts and wholes
BIRDS = 'vv|vvvv'
D['k-introduce-parts-and-wholes'] = [Q('2 birds and 4 birds. The whole is 6', '6', [
    W('Whole 4', 'Counted only the tree', '4 is the birds in the tree. It is only a part. The birds in the sky count too.', 'The whole is all the birds.', [
        S('Look at the tree', P(BIRDS, hi=(2, 6), lab=['sky', 'tree']), '“4 birds in the tree. This is a **part**.”'), S('Look at the sky', P(BIRDS, hi=(0, 2), lab=['sky', 'tree']), '“2 birds in the sky. This is a **part** too.”'),
        S('Count all the birds', P(BIRDS, 1), '“1, 2 ... 3, 4, 5, 6. The whole is **6**.”')], ('1 ball in the box, 5 balls out. What is the whole?', '6', '5'), show=2, use=COUNT),
    W('Whole 5', 'Counted 1 bird twice', 'Counted 1, 2 in the sky, then said 2 again in the tree: 2, 3, 4, 5.', 'After 2 comes 3.', [
        S('Count the sky', P(BIRDS, w={0: '1', 1: '2'}, hi=(0, 2)), '“1, **2**. What comes next?” (3)'), S('Go on to the tree', P(BIRDS, w={0: '1', 1: '2', 2: '3'}, hi=(2, 3)), '“The first bird here is **3**.”'),
        S('Count to the end', P(BIRDS, 1), '“3, 4, 5, 6. The whole is **6**.”')], ('3 cups here, 4 cups there. What is the whole?', '7', '6'), use=COUNT)])]

D['k-part-whole-model'] = [Q('3 and 5. The whole is 8', '8', [
    W('5', 'Wrote a part again', 'Wrote a part (3 or 5) in the top circle. The top is the whole: both parts together.', 'The whole is both parts together.', [
        S('Put counters on the parts', P('rrr|yyyyy', lab=['3', '5']), '“3 is a part. 5 is a part.”'), S('Slide them all up', P('rrr|yyyyy'), '“All together. This is the **whole**.”'),
        S('Count and write the whole', PW(8, 3, 5, hi='w'), '“1, 2, 3 ... 8. The whole is **8**.”')], ('The parts are 2 and 4. What is the whole?', '6', '4'), use=COUNT),
    W('7', 'Said 3 again', 'Counted on from 3, but said 3 for the next counter: 3, 4, 5, 6, 7.', '3 is done. The next one is 4.', [
        S('Show the first part', P('rrr', w={2: '3'}), '“Here are **3**.”'), S('Touch the next one', P('rrr|yyyyy', w={2: '3', 3: '4'}, hi=(3, 4)), '“This one is **4**. Not 3 again.”'),
        S('Count on', P('rrr|yyyyy', (3, 4)), '“4, 5, 6, 7, 8. The whole is **8**.”')], ('The parts are 5 and 4. What is the whole?', '9', '8'), use=COUNT),
    W('35', 'Put the 2 numbers together', 'Wrote 3 and 5 side by side. 35 is a very big number.', 'Put the counters together and count.', [
        S('Show 3 and 5', P('rrr yyyyy'), '“3 and 5. Is this 35?” (No)'), S('Count them all', P('rrr|yyyyy', 1), '“1, 2, 3, 4, 5, 6, 7, **8**.”'),
        S('Write the whole', PW(8, 3, 5, hi='w'), '“3 is a part. 5 is a part. The whole is **8**.”')], ('The parts are 1 and 6. What is the whole?', '7', '16'), use=COUNT)])]

D['k-write-number-sentences'] = [Q('3 + 4 = 7', '3 + 4 = 7', [
    W('34', 'No + and no =', 'Wrote the 2 parts side by side. 34 is a number, not a number sentence.', 'part + part = whole', [
        S('Show the 2 parts', P('rrr yyyy'), '“3 is a part. 4 is a part.”'), S('Put the plus card', E('3 **+** 4'), '“3 **and** 4. The plus sign says: put together.”'),
        S('Put the equals card', P('rrr|yyyy', 1, cap='3 + 4 = 7'), '“Equals 7: **3 + 4 = 7**”')], ('The parts are 2 and 5. Write the number sentence.', '2 + 5 = 7', '25'), use='counters, + and = cards'),
    W('Left out the 7', 'Stopped before the whole', 'Wrote the 2 parts, but not the whole. The last box is empty.', 'The last box is the whole.', [
        S('Point to the parts', PW('?', 3, 4), '“3 is a part. 4 is a part. What is the whole?”'), S('Count them all', P('rrr|yyyy', 1), '“1, 2, 3, 4, 5, 6, **7**.”'),
        S('Write the whole', E('3 + 4 = **7**'), '“Part, part, whole. **3 + 4 = 7**”')], ('The parts are 1 and 4. Write the number sentence.', '1 + 4 = 5', '1 + 4'), use='counters, + and = cards'),
    W('6', 'Said 3 again', 'Counted on from 3, but said 3 for the next counter: 3, 4, 5, 6.', '3 is done. The next one is 4.', [
        S('Show the first part', P('rrr', w={2: '3'}), '“Here are **3**.”'), S('Touch the next one', P('rrr|yyyy', w={2: '3', 3: '4'}, hi=(3, 4)), '“This one is **4**. Not 3 again.”'),
        S('Count on', P('rrr|yyyy', (3, 4)), '“4, 5, 6, 7. **3 + 4 = 7**”')], ('The parts are 4 and 2. What is the whole?', '6', '5'), use='counters')])]

D['k-fact-families-addition-facts'] = [Q('7 = 6 + 1 and 7 = 1 + 6', '7 = 6 + 1, 7 = 1 + 6', [
    W('Put 6 first', 'Mixed up part and whole', 'Wrote 6 in the first box, then 7 and 1. But 7 and 1 is 8, not 6.', 'The whole goes first. The whole is 7.', [
        S('Find the whole', PW(7, 6, 1, hi='w'), '“Which one is all of it? **7**.”'), S('Break the 7', P('RRRRRR Y'), '“7 cubes. I break them: 6 and 1.”'),
        S('Write the whole first', E('**7** = 6 + 1', '**7** = 1 + 6'), '“7 is 6 and 1. 7 is 1 and 6.”')], ('Parts 5 and 3. Whole 8. Put the whole first.', '8 = 5 + 3', '5 first'), use='cubes in 2 colors'),
    W('Wrote 1 fact twice', 'Did not swap the parts', 'Wrote 7 = 6 + 1 two times. The other fact has the parts the other way.', 'Turn the cubes. Now read again.', [
        S('Read the cubes', P('RRRRRRY', cap='7 = 6 + 1'), '“7 is 6 red and 1 yellow.”'), S('Turn them around', P('YRRRRRR', cap='7 = 1 + 6'), '“Now 1 is first. 7 is **1 and 6**.”'),
        S('Write both facts', E('7 = **6 + 1**', '7 = **1 + 6**'), '“Same whole. The parts **swap**.”')], ('One fact is 5 = 4 + 1. What is the other one?', '5 = 1 + 4', '5 = 4 + 1'), use='cubes in 2 colors'),
    W('6 + 1 = 7', 'Wrote the whole last', 'This is true. But the question says: put the whole **first**.', 'First means at the start.', [
        S('Circle the word first', E('Put the whole ((first)).'), '“Where does the 7 go? At the **start**.”'), S('Put down the 7', PW(7, 6, 1, hi='w'), '“I start at the top: the whole, **7**.”'),
        S('Then write the parts', E('**7** = 6 + 1', '**7** = 1 + 6'), '“7 is 6 and 1. 7 is 1 and 6.”')], ('4 + 2 = 6. Write it with the whole first.', '6 = 4 + 2', '4 + 2 = 6'), show=2, use='number cards')])]

D['k-number-bonds-within-10'] = [Q('8 is 6 and 2', '2', [
    W('14', 'Added 8 and 6', 'Put 8 and 6 together. But 8 is the whole. The 6 is in the 8.', 'The part is smaller than the whole.', [
        S('Show the whole', P('rrrr|rrrr'), '“**8** is all of it.”'), S('Find the part 6', P('rrrr|rryy', hi=(0, 6)), '“6 of them are here. How many are left?”'),
        S('Write the other part', PW(8, 6, 2, hi=1), '“**2** are left. 6 and 2 make 8.”')], ('The whole is 6. One part is 4. The other part?', '2', '10'), use=COUNT),
    W('3', 'Counted the 6', 'Counted 6, 7, 8 and said 3 numbers. But 6 is there already.', 'Put 6. Count only the new ones.', [
        S('Put 6 counters', P('rrrrr|r....', frame=1), '“I have **6**. I want 8.”'), S('Put more. Stop at 8', P('rrrrr|ryy..', w={6: '7', 7: '8'}, frame=1), '“7, 8. Stop!”'),
        S('Count the new ones', P('rrrrr|ryy..', (6, 1), hi=(6, 8), frame=1), '“1, 2. The other part is **2**.”')], ('The whole is 9. One part is 5. The other part?', '4', '5'), show=2, use=FRAME)])]

def bonds5(k):
    """The first k lines of the bonds to 5: 2 + 3, 1 + 4, 0 + 5."""
    return P('|'.join(['rryyy', 'ryyyy', 'yyyyy'][:k]))
D['k-systematic-number-bonds-within-10'] = [Q('Bonds to 5: 1 + 4 and 0 + 5', '1 + 4 and 0 + 5', [
    W('Stopped at 1 + 4', 'Left out the zero', 'Did 1 + 4 and stopped. No red is a part too: 0 red and 5 yellow.', 'No red counters? Write 0.', [
        S('Turn 1 red to yellow', bonds5(2), '“2 red, 3 yellow. 1 red, **4** yellow. Is there one more?”'), S('Turn the last red one', bonds5(3), '“How many red now? None. That is **0**.”'),
        S('Write the last bond', P('yyyyy', cap='0 + 5 = 5'), '“After **1 + 4** comes **0 + 5**.”')], ('Bonds to 4: 2 + 2, 1 + 3. What is the last one?', '0 + 4', 'no more'), use='2-color counters'),
    W('Wrote 1 + 5', 'Counted all as yellow', 'Counted all 5 counters for the yellow part. The red one is not yellow.', 'Count only the yellow ones.', [
        S('Count the red', P('ryyyy', w={0: '1'}, hi=(0, 1)), '“**1** red.”'), S('Count only the yellow', P('ryyyy', (1, 1), hi=(1, 5)), '“1, 2, 3, **4** yellow. The red is not in it.”'),
        S('Write the 2 bonds', E('**1 + 4** = 5', '**0 + 5** = 5'), '“1 red, 4 yellow. Then 0 red, 5 yellow.”')], ('Put 2 red and 2 yellow counters. Say the bond to 4.', '2 + 2', '2 + 4'), use='2-color counters')], short='Bonds to 5'),
    Q('Has Badr found all the bonds to 4?', 'No', [
    W('Yes', 'Forgot the bonds with 0', 'Did not think of 0. The bonds 4 + 0 and 0 + 4 are missing.', 'Start with all red. End with no red.', [
        S('Start with all red', P('rrrr'), '“4 red, 0 yellow. **4 + 0**. Did Badr write it?” (No)'), S('Turn 1 each time', P('rrrr|rrry|rryy|ryyy|yyyy'), '“I turn 1 each time. I stop at **no red**.”'),
        S('Count the bonds', TB(['4 + 0', 'missing'], ['3 + 1', '✓'], ['2 + 2', '✓'], ['1 + 3', '✓'], ['0 + 4', 'missing'], z=20, hi=[(0, None), (4, None)]), '“5 bonds. Badr has 3. The answer is **No**.”')], ('Bonds to 3: 2 + 1, 1 + 2. Is that all of them?', 'No', 'Yes'), use='2-color counters')], short='Did Badr find them all?')]

D['k-number-bonds-to-10'] = [Q('10 is 3 and 7', '7', [
    W('13', 'Added 10 and 3', 'Put 10 and 3 together. But 10 is the whole. The 3 is in the 10.', '10 is all of it. 3 is in the 10.', [
        S('Show the whole', P('rrrrr|rrrrr', frame=1), '“The frame is full. **10** is all of it.”'), S('Find the part 3', P('rrryy|yyyyy', hi=(0, 3), frame=1), '“3 are red. The others are yellow.”'),
        S('Count the other part', P('rrryy|yyyyy', (3, 1), frame=1), '“1, 2, 3, 4, 5, 6, 7. The other part is **7**.”')], ('The whole is 10. One part is 4. The other part?', '6', '14'), use=FRAME),
    W('8', 'Counted the 3', 'Counted from 3: 3, 4, 5, 6, 7, 8, 9, 10. That is 8 numbers. But 3 is there already.', 'Count the empty boxes only.', [
        S('Put 3 counters', P('rrr..|.....', frame=1), '“I have **3**. I want 10.”'), S('Put 1 in each empty box', P('rrry.|.....', w={3: '1'}, hi=(3, 4), frame=1), '“The first new one is **1**. I do not count the red.”'),
        S('Fill the frame', P('rrryy|yyyyy', (3, 1), frame=1), '“7 new ones. **3 + 7 = 10**”')], ('Show 6 on a ten frame. How many more to make 10?', '4', '5'), use=FRAME),
    W('6', 'Missed 1 box', 'Counted the empty boxes but missed 1. 3 and 6 make 9, not 10.', 'Fill every box. Then count.', [
        S('Look at 3 and 6', P('rrryy|yyyy.', frame=1), '“Is it full? No. There is **1** empty box.”'), S('Put 1 more', P('rrryy|yyyyy', hi=(9, 10), frame=1), '“Now it is full. That is **10**.”'),
        S('Count the yellow', P('rrryy|yyyyy', (3, 1), frame=1), '“1, 2, 3, 4, 5, 6, **7**.”')], ('Show 2 on a ten frame. How many more to make 10?', '8', '7'), use=FRAME)])]

# ================================================================ adding
D['k-addition-add-together'] = [Q('5 + 3 = 8', '8', [
    W('7', 'Said 5 again', 'Counted on from 5, but said 5 for the first yellow one: 5, 6, 7.', '5 is done. The next one is 6.', [
        S('Look at the full row', P('rrrrr|.....', frame=1, w={4: '5'}), '“A full row is **5**.”'), S('Touch the first yellow', P('rrrrr|y....', frame=1, w={4: '5', 5: '6'}), '“This one is **6**.”'),
        S('Count on', P('rrrrr|yyy..', (5, 6), frame=1), '“6, 7, 8. **5 + 3 = 8**”')], ('5 red and 4 yellow counters. How many in all?', '9', '8'), use=FRAME),
    W('5', 'Counted only the red', 'Counted the red counters and stopped. The yellow ones are a part too.', 'Red and yellow together.', [
        S('Look at the red part', P('rrrrr|yyy..', hi=(0, 5), frame=1), '“5 red. Is that all?” (No)'), S('Look at the yellow part', P('rrrrr|yyy..', hi=(5, 8), frame=1), '“3 yellow. They are a part too.”'),
        S('Count them all', P('rrrrr|yyy..', 1, frame=1), '“1, 2, 3 ... 8. **5 + 3 = 8**”')], ('4 red and 2 yellow counters. How many in all?', '6', '4'), show=2, use=FRAME)], short='5 red and 3 yellow'),
    Q('4 and 5. The whole is 9', '9', [
    W('5', 'Wrote a part again', 'Wrote a part (4 or 5) in the top circle. The top is the whole.', 'Top circle: both parts together.', [
        S('Touch each circle', PW('whole', 'part', 'part', hi='w'), '“Part. Part. The top is the **whole**.”'), S('Put the parts together', P('bbbb|yyyyy', 1), '“4 blue and 5 yellow. That is **9**.”'),
        S('Write it in the top circle', PW(9, 4, 5, hi='w'), '“4 is a part. 5 is a part. The whole is **9**.”')], ('The parts are 3 and 2. What is the whole?', '5', '3'), use=COUNT)], short='Parts 4 and 5')]

D['k-addition-add-more'] = [Q('6 + 2 = 8', '8', [
    W('7', 'Said 6 again', 'Counted “6, 7” for the 2 more. But 6 is there already.', 'Say 6. The first new one is 7.', [
        S('First there were 6', P('rrrrr|r....', frame=1, w={5: '6'}), '“First there were **6**.”'), S('Put 1 more', P('rrrrr|ry...', frame=1, w={5: '6', 6: '7'}), '“1 more. Now I say **7**.”'),
        S('Put 1 more again', P('rrrrr|ryy..', (6, 7), frame=1), '“7, 8. Now there are **8**.”')], ('First there were 4. Then 3 more. How many now?', '7', '6'), use=FRAME),
    W('2', 'Counted only the new ones', 'Wrote how many more came. The question is: how many **now**?', 'Now means all of them.', [
        S('First', P('rrrrr|r....', frame=1), '“First there were 6.”'), S('Then 2 more', P('rrrrr|ryy..', hi=(6, 8), frame=1), '“2 more came. Did the 6 go away?” (No)'),
        S('Count them all now', P('rrrrr|ryy..', 1, frame=1), '“1, 2, 3 ... 8. Now there are **8**.”')], ('First 5 cups. Then 1 more. How many now?', '6', '1'), show=2, use=FRAME)], short='6 and 2 more'),
    Q('5 + 3 = 8', '8', [
    W('7', 'Counted the 5 as a jump', 'Touched 5 and said 1, 6 and said 2, 7 and said 3. But the first jump lands on 6.', 'Stand on 5. Then jump.', [
        S('Put your finger on 5', NL(2, 10, 1, W=240, m=[(5, 'start', 'b')]), '“I am on 5. I do not count yet.”'), S('Do 1 jump', hop(5, 6, 2, 10), '“1 jump. I land on **6**.”'),
        S('Do all 3 jumps', hop(5, 8, 2, 10), '“1, 2, 3. I land on **8**.”')], ('Start on 4. Jump 2 more. Where do you land?', '6', '5'), use='a number line on the floor'),
    W('2', 'Jumped back', 'Jumped 3 the other way: 4, 3, 2. More means the numbers get bigger.', 'More: go to the bigger numbers.', [
        S('Find the way', NL(2, 10, 1, W=240, m=[(5, 'start', 'b')]), '“Which way are the big numbers? **This way**.”'), S('Put 3 more counters', P('rrrrr|yyy..', frame=1), '“5 and 3 more. Is it more than 5?” (Yes)'),
        S('Jump 3 more', hop(5, 8, 2, 10), '“6, 7, 8. I land on **8**.”')], ('Start on 6. Jump 2 more. Where do you land?', '8', '4'), show=2, use='a number line on the floor')], short='Jump 3 more')]

D['k-addition-problems'] = [Q('5 stickers and 3 stickers: 8', '8', [
    W('53', 'Put the 2 numbers together', 'Wrote 5 and 3 side by side. 53 is a very big number.', 'Put the stickers together and count.', [
        S('Show the stickers', P('*****|###'), '“5 here. 3 here. Is it 53?” (No)'), S('Count them all', P('*****|###', 1), '“1, 2, 3, 4, 5, 6, 7, **8**.”'),
        S('Write the number sentence', E('5 + 3 = **8**'), '“5 stickers and 3 stickers is **8** stickers.”')], ('2 pens and 4 pens. How many in total?', '6', '24'), use='counters or stickers'),
    W('5', 'Counted only 1 child', 'Counted Dawood’s stickers. Fatima’s stickers count too.', 'In total means both children.', [
        S('Look at Dawood’s row', P('*****|###', hi=(0, 5)), '“Dawood has 5. Is that all?” (No)'), S('Look at Fatima’s row', P('*****|###', hi=(5, 8)), '“Fatima has 3. **In total** means both.”'),
        S('Count on from 5', P('*****|###', (4, 5)), '“5 ... 6, 7, 8. **8** stickers.”')], ('6 red cars and 1 blue car. How many in total?', '7', '6'), show=2, use='counters or stickers'),
    W('2', 'Found how many more', 'Matched the 2 rows and counted the extra ones. Dawood has 2 more, but the question says in total.', 'Put together. Do not compare.', [
        S('Look at the extra ones', P('*****|###', hi=(3, 5)), '“These 2 are the extra ones. They are not **all**.”'), S('Push them together', P('*****###'), '“In total: put them **together**.”'),
        S('Count them all', P('*****|###', 1), '“1, 2, 3 ... 8. **5 + 3 = 8**”')], ('4 dates and 3 dates. How many in total?', '7', '1'), show=2, use='counters or stickers')])]

# ================================================================ subtracting
D['k-find-a-part'] = [Q('5 is 2 and 3', '3', [
    W('7', 'Added 5 and 2', 'Put 5 and 2 together. But 5 is the whole. The 2 is in the 5.', 'The part is smaller than 5.', [
        S('Make the whole', P('BBBBB'), '“5 cubes. **5** is all of it.”'), S('Break off 2', P('BB BBB', hi=(0, 2)), '“2 is one part. What is the other part?”'),
        S('Count the other part', PW(5, 2, 3, hi=1), '“1, 2, 3. The other part is **3**.”')], ('The whole is 4. One part is 1. The other part?', '3', '5'), use='cubes'),
    W('4', 'Counted the 2', 'Counted 2, 3, 4, 5 and said 4 numbers. But 2 is there already.', 'Put 2. Count only the new ones.', [
        S('Put 2 cubes', P('BB'), '“I have **2**. I want 5.”'), S('Put more. Stop at 5', P('BBYYY', w={2: '3', 3: '4', 4: '5'}), '“3, 4, 5. Stop!”'),
        S('Count the new ones', P('BBYYY', (2, 1), hi=(2, 5)), '“1, 2, 3. The other part is **3**.”')], ('The whole is 6. One part is 3. The other part?', '3', '4'), show=2, use='cubes in 2 colors')])]

D['k-fact-families-the-eight-facts'] = [Q('7 − 2 = 5 and 7 − 5 = 2', '5 and 2', [
    W('9', 'Added, did not subtract', 'Added for 7 − 2: 7 and 2 is 9. The sign says take away.', 'Take away: the answer is smaller than 7.', [
        S('Circle the sign', E('7 ((−)) 2'), '“This sign says **take away**.”'), S('Cross out 2', P('rrrr|rrr', x=2), '“7 counters. Take 2 away.”'),
        S('Count what is left', PW(7, 2, 5, hi=1), '“5 are left. **7 − 2 = 5** and **7 − 5 = 2**”')], ('6 − 1 =', '5', '7'), use=COUNT),
    W('Wrote 2, then 5', 'Wrote the part that went away', 'Wrote 2 for 7 − 2 and 5 for 7 − 5. That is what we take away, not what is left.', 'Take 1 part away. The other part is left.', [
        S('Cover the 2', PW(7, '', 5, hi=1), '“I take 2 away. What do I see? **5**.”'), S('Cover the 5', PW(7, 2, '', hi=0), '“I take 5 away. What do I see? **2**.”'),
        S('Write both facts', E('7 − 2 = **5**', '7 − 5 = **2**'), '“1 part goes. The **other** part is left.”')], ('The whole is 8. The parts are 3 and 5. 8 − 3 =', '5', '3'), show=0, use='a part-whole model and a card')])]

D['k-subtraction-find-a-part'] = [Q('6 − 2 = 4', '4', [
    W('8', 'Added 6 and 2', 'Put 6 and 2 together. But 6 is the whole, and the sign says take away.', '6 is all of it. Take 2 away.', [
        S('Show the whole', P('ggg|ggg'), '“**6** is all of it.”'), S('Take away the part 2', P('ggg|ggg', x=2), '“Take away 2. It gets **smaller**.”'),
        S('Write the other part', PW(6, 2, 4, hi=1), '“4 are left. **6 − 2 = 4**”')], ('The whole is 5. One part is 1. 5 − 1 =', '4', '6'), use=COUNT),
    W('2', 'Wrote the same part again', 'Wrote 2 again. But 2 and 2 make 4, not 6.', 'Check: do the parts make 6?', [
        S('Check 2 and 2', P('gg yy', 1), '“2 and 2 is 4. Do we have 6?” (No)'), S('Look at 6. Hide 2', P('gg yyyy', (2, 1)), '“2 is one part. The others: 1, 2, 3, **4**.”'),
        S('Write the other part', PW(6, 2, 4, hi=1), '“2 and 4 make 6. **6 − 2 = 4**”')], ('The whole is 7. One part is 3. 7 − 3 =', '4', '3'), use=COUNT),
    W('5', 'Said 6 again', 'Counted back but said 6 first: 6, 5. That is only 1 less.', 'Take 1 away, then say 5.', [
        S('Show 6', P('ggg|ggg', 1), '“I have **6**.”'), S('Take 1 away', P('ggg|ggg', x=1), '“1 is gone. Now I have **5**.”'),
        S('Take 1 more away', P('ggg|ggg', x=2), '“Now I have 4. **6 − 2 = 4**”')], ('The whole is 8. One part is 2. 8 − 2 =', '6', '7'), use=COUNT)])]

D['k-subtraction-take-away-cross-out-how-many-left'] = [Q('6 cookies, cross out 4: 2 are left', '2', [
    W('4', 'Counted the crossed-out ones', 'Counted the cookies that are gone. The question is how many are **left**.', 'Left means not crossed out.', [
        S('Cross out 4', P('oo|oooo', x=4), '“1, 2, 3, 4. These are gone.”'), S('Find the ones left', P('oo|oooo', x=4, hi=(0, 2)), '“Which ones have no cross? **These**.”'),
        S('Count the ones left', P('oo', 1), '“1, 2. Now there are **2**.”')], ('Draw 7 cookies. Cross out 5. How many are left?', '2', '5'), use=COUNT),
    W('6', 'Counted all of them', 'Counted every cookie, with a cross or with no cross.', 'Take them off the table. Then count.', [
        S('Start with 6', P('ooo|ooo', 1), '“First there are 6 cookies.”'), S('Eat 4', P('oooooo', x=4), '“4 are gone. We do not count them.”'),
        S('Count what is on the table', P('oo', 1), '“1, 2. Now there are **2**.”')], ('Draw 5 cookies. Cross out 2. How many are left?', '3', '5'), use=COUNT)])]

D['k-subtraction-take-away-how-many-left'] = [Q('8 − 2 = 6', '8 − 2 = 6', [
    W('2 − 8', 'Put the part first', 'Wrote the 2 first. We start with all 8 counters, so 8 goes first.', 'Start with all of them: 8.', [
        S('First: how many?', P('rrrrr|rrr..', 1, frame=1), '“First there are **8**. I write 8.”'), S('Then cross out 2', P('rrrrr|rrr..', x=2, frame=1), '“I take 2 away. I write **− 2**.”'),
        S('Count what is left', E('8 − 2 = **6**'), '“First 8, take away 2. **6** are left.”')], ('7 counters. Cross out 3. Write the subtraction.', '7 − 3 = 4', '3 − 7'), use=FRAME),
    W('8 + 2 = 10', 'Used the plus sign', 'Added 2. But cross out means take away, so there are fewer.', 'Cross out is take away: −', [
        S('Show 8. Cross out 2', P('rrrrr|rrr..', x=2, frame=1), '“Do I have more now, or fewer?” (Fewer)'), S('Pick the sign', E('8 ((−)) 2'), '“This sign says **take away**.”'),
        S('Count the ones left', P('rrrrr|r....', 1, frame=1), '“1, 2, 3, 4, 5, 6. **8 − 2 = 6**”')], ('5 counters. Cross out 1. Write the subtraction.', '5 − 1 = 4', '5 + 1 = 6'), show=0, use=FRAME),
    W('8 − 6 = 2', 'Mixed up gone and left', 'It is true, but it is not this story. 2 are crossed out and 6 are left.', 'After the − write how many go away.', [
        S('Count the ones that go', P('rrrrr|rrr..', x=2, hi=(6, 8), frame=1), '“2 are crossed out. **2** go away.”'), S('Say the story', TB(['first', '8'], ['go away', '2'], ['left', '6'], hi=[(1, 1)]), '“First 8. Then **2** go away. 6 are left.”'),
        S('Write it in this order', E('8 − 2 = **6**'), '“First, go away, left. **8 − 2 = 6**”')], ('9 counters. Cross out 4. Write the subtraction.', '9 − 4 = 5', '9 − 5 = 4'), use=FRAME)])]

D['k-subtraction-on-a-number-line'] = [Q('9 − 3 = 6', '6', [
    W('7', 'Counted the 9 as a jump', 'Touched 9 and said 1, 8 and said 2, 7 and said 3. But the first jump lands on 8.', 'Stand on 9. Then jump.', [
        S('Find 9', NL(0, 10, 1, W=280, t=TEN, m=[(9, 'start', 'b')]), '“I am on 9. I do not count yet.”'), S('Do 1 jump back', hop(9, 8), '“1 jump. I land on **8**.”'),
        S('Do all 3 jumps', hop(9, 6), '“1, 2, 3. I land on 6. **9 − 3 = 6**”')], ('Start on 7. Jump 2 back. Where do you land?', '5', '6'), use='a number line on the floor'),
    W('12', 'Went on, not back', 'Counted on 3: 10, 11, 12. Take away means go back.', 'Take away: go to the smaller numbers.', [
        S('Circle the sign', E('9 ((−)) 3'), '“Take away. The answer is **smaller** than 9.”'), S('Find the way back', NL(0, 10, 1, W=280, t=TEN, m=[(9, 'start', 'b')]), '“Which way are the small numbers? **This way**.”'),
        S('Jump back 3', hop(9, 6), '“8, 7, 6. **9 − 3 = 6**”')], ('Start on 6. Take away 2. Where do you land?', '4', '8'), show=2, use='a number line on the floor')])]

D['k-add-or-subtract-1-or-2'] = [Q('4 − 2 = 2', '2', [
    W('6', 'Added, did not subtract', 'Added 4 and 2. The sign says take away.', 'Look at the sign first.', [
        S('Circle the sign', E('4 ((−)) 2'), '“Plus or minus? **Minus**. Take away.”'), S('Take 2 away', P('bbbb', x=2), '“4 counters. 2 go away.”'),
        S('Count what is left', P('bb', 1), '“1, 2. **4 − 2 = 2**”')], ('5 − 2 =', '3', '7'), use=COUNT),
    W('3', 'Said 4 again', 'Counted back but said 4 first: 4, 3. That is only 1 less.', 'Stand on 4. Jump back 2 times.', [
        S('Put your finger on 4', NL(0, 6, 1, W=240, m=[(4, 'start', 'b')]), '“I am on 4. I do not count yet.”'), S('Do 1 jump back', hop(4, 3, 0, 6), '“1 jump. I land on 3. 1 more jump to go.”'),
        S('Do 2 jumps back', hop(4, 2, 0, 6), '“1, 2. I land on 2. **4 − 2 = 2**”')], ('6 − 2 =', '4', '5'), show=2, use='a number line')]),
    Q('3 + 2 = 5', '5', [
    W('4', 'Said 3 again', 'Counted on but said 3 first: 3, 4. That is only 1 more.', '3 is done. Say 4, 5.', [
        S('Show 3', P('bbb', w={2: '3'}), '“I have **3**.”'), S('Put 1 more', P('bbby', w={2: '3', 3: '4'}), '“1 more. Now I say **4**.”'),
        S('Put 1 more again', P('bbbyy', w={2: '3', 3: '4', 4: '5'}), '“4, 5. **3 + 2 = 5**”')], ('6 + 2 =', '8', '7'), use=COUNT),
    W('1', 'Subtracted, did not add', 'Took 2 away from 3. The sign says add.', 'Plus: put more.', [
        S('Circle the sign', E('3 ((+)) 2'), '“Plus or minus? **Plus**. Put more.”'), S('Show 3. Put 2 more', P('bbb yy'), '“3, and 2 more.”'),
        S('Count them all', P('bbbyy', 1), '“1, 2, 3, 4, 5. **3 + 2 = 5**”')], ('4 + 1 =', '5', '3'), use=COUNT)])]

def col(a, b, ans=''): return C(a, b, '+', ans=ans)
D['k-add-and-subtract-within-5-written-vertically-column-form'] = [Q('4 + 1 = 5', '5', [
    W('41', 'Copied the 2 numbers', 'Wrote 4 and 1 side by side. 41 is a very big number.', 'Count the cookies. Write 1 number.', [
        S('Show the cookies', P('oooo o'), '“4 cookies and 1 cookie. Is it 41?” (No)'), S('Count them all', P('oooo o', 1), '“1, 2, 3, 4, **5**.”'),
        S('Write 1 number', col(4, 1, '5'), '“4 and 1 make **5**.”')], ('Write 3 and 2, one under the other, with +. Add.', '5', '32'), use=COUNT),
    W('4', 'Forgot the 1 more', 'Counted the 4 cookies and stopped. The cookie at the side was not counted.', 'Look at both numbers: 4 and 1.', [
        S('Point to the 4', P('oooo o', hi=(0, 4)), '“These are the **4**. Is that all?” (No)'), S('Point to the 1', P('oooo o', hi=(4, 5)), '“This is the **1** more.”'),
        S('Count on', P('oooo o', w={3: '4', 4: '5'}), '“4 ... 5. The answer is **5**.”')], ('Draw 2 balls, then 1 more ball. How many?', '3', '2'), show=2, use=COUNT),
    W('3', 'Took 1 away', 'Saw the plus sign as minus, and took 1 away from 4.', 'Plus: put together.', [
        S('Circle the sign', E('4 ((+)) 1'), '“This is **plus**. We put together.”'), S('Put 1 more cookie', P('oooo o'), '“4, and 1 more. Is it more than 4?” (Yes)'),
        S('Count and write', col(4, 1, '5'), '“1, 2, 3, 4, 5. The answer is **5**.”')], ('Write 2 and 2, one under the other, with +. Add.', '4', '0'), use=COUNT)])]

D['k-add-by-counting-on-within-20'] = [Q('7 + 3 = 10', '10', [
    W('9', 'Counted the 7', 'Counted 3 numbers but started with 7: 7, 8, 9.', 'Say 7. The first jump lands on 8.', [
        S('Put your finger on 7', NL(6, 11, 1, W=240, m=[(7, 'start', 'b')]), '“I am on 7. I do not count yet.”'), S('Do 1 jump', hop(7, 8, 6, 11), '“1 jump. I land on **8**.”'),
        S('Do all 3 jumps', hop(7, 10, 6, 11), '“8, 9, 10. **7 + 3 = 10**”')], ('Start on 5. Count on 4. Where do you land?', '9', '8'), use='a number line on the floor'),
    W('3', 'Counted only the jumps', 'Counted the 3 jumps and wrote 3. The answer is where we land.', 'Look where you land, not how many jumps.', [
        S('Count the jumps', hop(7, 10, 6, 11), '“1, 2, 3 jumps. Now stop. Where am I?”'), S('Look where we land', NL(6, 11, 1, W=240, m=[(10, 'here', 'r')]), '“I land on **10**.”'),
        S('Check with counters', P('rrrrr|rryyy', (7, 8), frame=1), '“7, and 3 more: 8, 9, 10. **7 + 3 = 10**”')], ('Start on 6. Count on 2. Where do you land?', '8', '2'), use='a number line on the floor')])]
