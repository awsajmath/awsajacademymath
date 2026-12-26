"""Kindergarten, second half: the pictures and marks of data/k-b.json (see ../lc_draw.py)"""
from lc_draw import *
P = {}
FILL = dict(r='#D62828', b='#2F6FD1', g='#3F9B3A', y='#F2C300', o='#F28C28', p='#7C4DBC')      # the same colors as the marks
GRAY = '#8a93a0'


# ---------- parts of an empty picture ----------
def kp(kind, x, y, s, col=None):
    """a thing from the lessons' own pictures, its middle at x, y"""
    import lessons
    from defs._pk_a import pkpic
    p = pkpic(kind, x, y, s, col)
    return put(S(W, 400, p), 0, 0, w=W) if '<svg' in p else p


def heart(x, y, r): return f'M{n(x)} {n(y + r)}C{n(x - 1.9 * r)} {n(y - .3 * r)} {n(x - .8 * r)} {n(y - 1.35 * r)} {n(x)} {n(y - .4 * r)}C{n(x + .8 * r)} {n(y - 1.35 * r)} {n(x + 1.9 * r)} {n(y - .3 * r)} {n(x)} {n(y + r)}z'
def star(x, y, r): return 'M' + 'L'.join(f'{n(x + q * math.sin(i * math.pi / 5))} {n(y - q * math.cos(i * math.pi / 5))}' for i in range(10) for q in [r if i % 2 == 0 else r * .45]) + 'z'
def tri(x, y, r): return f'M{n(x)} {n(y - r)}L{n(x + r * 1.1)} {n(y + r * .85)}H{n(x - r * 1.1)}z'
def box(x, y, w, h): return f'M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z'
def sq(x, y, r): return box(x - r, y - r, 2 * r, 2 * r)
def ell(x, y, a, b): return f'M{n(x - a)} {n(y)}a{n(a)} {n(b)} 0 1 0 {n(2 * a)} 0a{n(a)} {n(b)} 0 1 0 {n(-2 * a)} 0z'
def T(x, y, s, c='r', z=30): return ['t', x, y, str(s), c, z]


def glass(x, y, w, h, t=.12):
    """a glass open at the top, x = its middle, y = its top; t = how much each side leans in"""
    a, b = w / 2, w / 2 * (1 - 2 * t); return path(f'M{n(x - a)} {n(y)}L{n(x - b)} {n(y + h)}H{n(x + b)}L{n(x + a)} {n(y)}', 'white', sw=4)


def water(x, y, w, h, k, t=.12):
    """water in that glass, k = the part that is full"""
    a, b = w / 2, w / 2 * (1 - 2 * t); q = b + (a - b) * k; m = 3
    return ['paint', f'M{n(x - q + m)} {n(y + h * (1 - k))}L{n(x - b + m)} {n(y + h - m)}H{n(x + b - m)}L{n(x + q - m)} {n(y + h * (1 - k))}z', 'b']


def cup(x, y, w):
    """a small cup with a handle, x, y = its middle: path"""
    a, h = w * .36, w * .36; return f'M{n(x - a - w * .06)} {n(y - h)}h{n(2 * a)}l{n(-w * .07)} {n(2 * h)}h{n(-2 * a + w * .14)}zM{n(x + a - w * .07)} {n(y - h * .5)}c{n(w * .24)} {n(-w * .04)} {n(w * .22)} {n(w * .32)} {n(-w * .04)} {n(w * .32)}'


def scale(tip, y=120):
    """a balance with its pans on top: returns its svg and the middle of each pan floor. tip: 'left' = the left side is down"""
    d = {'left': 24, 'right': -24, 'level': 0}[tip]; o = [poly([(320 - 42, y + 106), (320 + 42, y + 106), (331, y), (309, y)], '#c9ccd1')]; P2 = []
    for x, e in ((130, d), (510, -d)):
        o += [line(x, y + e, x, y + e - 24, INK, 5), path(f'M{x - 114} {y + e - 40}H{x + 114}Q{x} {y + e - 2} {x - 114} {y + e - 40}z', '#dfe3e8')]; P2.append((x, y + e - 41))
    return ''.join(o) + line(130, y + d, 510, y - d, INK, 8) + circ(320, y, 9, INK), P2


# ---------- marks: things a child draws ----------
def spot(x, y): return ['line', x, y, x + .6, y, 'k']
def cookie(x, y, r): return [disc(x, y, r, 'o')] + [spot(x + r * a, y + r * b) for a, b in ((-.4, -.3), (.35, -.42), (.05, .1), (-.35, .45), (.45, .4))]
def ball(x, y, r, c='b'): return [disc(x, y, r, c), ['path', f'M{n(x - r + 4)} {n(y)}Q{n(x)} {n(y - r * .7)} {n(x + r - 4)} {n(y)}', 'k']]
def apple(x, y, r, c='r'): return [['path', f'M{n(x)} {n(y - r * .7)}L{n(x + r * .2)} {n(y - r * 1.35)}', 'k'], ['paint', f'M{n(x)} {n(y - r * .72)}C{n(x + r * .9)} {n(y - r * 1.25)} {n(x + r * 1.35)} {n(y + r * .1)} {n(x + r * .6)} {n(y + r * .85)}Q{n(x + r * .3)} {n(y + r * 1.1)} {n(x)} {n(y + r * .9)}Q{n(x - r * .3)} {n(y + r * 1.1)} {n(x - r * .6)} {n(y + r * .85)}C{n(x - r * 1.35)} {n(y + r * .1)} {n(x - r * .9)} {n(y - r * 1.25)} {n(x)} {n(y - r * .72)}z', c]]
def balloon(x, y, r): return f'M{n(x)} {n(y + r)}C{n(x - r * 1.1)} {n(y + r * .5)} {n(x - r * 1.05)} {n(y - r)} {n(x)} {n(y - r)}C{n(x + r * 1.05)} {n(y - r)} {n(x + r * 1.1)} {n(y + r * .5)} {n(x)} {n(y + r)}z'
def plate(x, y, a, b): return [['oval', x - a, y - b, 2 * a, 2 * b, 'b']]


def pencil(x, y, L, h=26, c='y'):
    """a pencil lying down, its left end at x, its point L to the right, y = its middle"""
    q = L - h * 1.1; return [['paint', box(x, y - h / 2, q, h), c], ['paint', box(x, y - h / 2, h * .6, h), 'r'], ['paint', f'M{n(x + q)} {n(y - h / 2)}L{n(x + L)} {n(y)}L{n(x + q)} {n(y + h / 2)}z', 'o']]


def book(x, y, w, h, c='b'): return [['paint', box(x - w / 2, y - h / 2, w, h), c], ['line', x - w / 2 + w * .14, y - h / 2 + 3, x - w / 2 + w * .14, y + h / 2 - 3, 'k'], ['paint', box(x - w * .16, y - h * .28, w * .46, h * .22), 'y']]


def hand(x, y, k=1, a=0, flip=1, c='o'):
    """an open hand, x, y = the middle of the palm; k = its size, a = degrees turned"""
    pts = [(-26, 62), (-26, 40), (-34, 22), (-58, 2), (-62, -8), (-54, -15), (-44, -11), (-28, 4)]
    for i, t in enumerate((-62, -76, -72, -52)):
        l = -28 + 15 * i; pts += [(l, -8), (l, t + 6), (l + 3, t + 1), (l + 7, t), (l + 11, t + 1), (l + 14, t + 6), (l + 14, -8)]
    pts += [(32, 14), (26, 40), (26, 62)]; s, q = math.sin(math.radians(a)), math.cos(math.radians(a))
    return ['paint', 'M' + 'L'.join(f'{n(x + k * (flip * u * q - v * s))} {n(y + k * (flip * u * s + v * q))}' for u, v in pts) + 'z', c]


def cubes(x, y, k, u, c, up=False): return [['paint', box(x if up else x + u * i, y - u * (i + 1) if up else y, u, u), c] for i in range(k)]


def frame10(x, y, u, k, c='r'):
    """a ten frame, its corner at x, y, with k counters"""
    return [['path', f'M{n(x)} {n(y)}h{n(5 * u)}v{n(2 * u)}h{n(-5 * u)}zM{n(x)} {n(y + u)}h{n(5 * u)}' + ''.join(f'M{n(x + u * i)} {n(y)}v{n(2 * u)}' for i in range(1, 5)), 'k']] + [disc(x + u * (i % 5 + .5), y + u * (i // 5 + .5), u * .3, c) for i in range(k)]


# ---------- number lines with jumps ----------
def arc(x, y, t, h, c='r', label='', sh=0, z=26, under=False):
    """a jump from x to y (h high) that starts and ends at height t, with an arrow head that follows it"""
    s = 1 if under else -1; m = (x + y) / 2; q = t + s * 2 * h; A = math.atan2(t - q, y - m)
    if abs(y - x) < 70: A = math.atan2(t - q, (y - m) * 1.9)
    head = ''.join(f'M{n(y)} {n(t)}L{n(y - 17 * math.cos(A + e))} {n(t - 17 * math.sin(A + e))}' for e in (-.5, .5))
    return [['path', f'M{n(x)} {n(t)}Q{n(m)} {n(q)} {n(y)} {n(t)}{head}', c]] + ([T(m + sh, t + s * (h + 20), label, c, z)] if label else [])


def jumps(L, *J):
    """the number line L and its jumps (from, to, height, color, words, words moved right by)"""
    return L.svg(), sum((arc(L.at(a), L.at(b), L.Y - 5, *q) for a, b, *q in J), [])


def at_marks(L, *V):
    """a dot on the line and its number over it"""
    return L.svg(), sum(([['dot', L.at(v), L.Y, c], T(L.at(v), L.Y - 34, v, c, 28)] for v, c in V), [])


def arrows(L, *V): return L.svg(), sum((L.arrow(v, c, str(v)) for v, c in V), [])


# ---------- number lines ----------
P['k-missing-number-problems.y'] = lambda: jumps(Line(0, 10, 1, top=132), (8, 5, 90, 'r', '−3', 16), (6, 5, 30, 'b', '−1', -48))
P['k-subtraction-counting-back.y'] = lambda: jumps(Line(3, 10, 1, top=166), (7, 4, 50, 'r', '−3', 26), (10, 4, 124, 'b', '−6'))
P['k-subtraction-on-a-number-line.y'] = lambda: jumps(Line(0, 10, 1, top=104), (8, 5, 54, 'r', '−3'), (5, 2, 54, 'b', '−3'))
P['k-subtraction-on-a-number-line.e'] = lambda: jumps(Line(0, 10, 1, top=170), (8, 3, 64, 'r', '−5'), (8, 1, 126, 'b', '−7'))
P['k-the-number-line.y'] = lambda: (lambda L: [m for v in (5, 6, 7, 8) for m in L.ring(v)])(Line(0, 10, 1))
P['k-the-number-line.e'] = lambda: jumps(Line(0, 10, 1, top=104), (5, 8, 54, 'r', '3 jumps'), (5, 2, 54, 'b', '3 jumps'))
P['k-the-number-line-to-100.y'] = lambda: at_marks(Line(0, 100, 50), (64, 'r'), (84, 'b'), (94, 'g'))
P['k-the-number-line-to-100.e'] = lambda: arrows(Line(80, 90, 1, labels=[80, 90], top=96), (83, 'r'), (87, 'b'))
P['k-use-a-number-line-to-20.e'] = lambda: arrows(Line(0, 10, 1, labels=[0, 10], top=96), (6, 'r'), (9, 'b'))
P['k-use-a-number-line-to-20.y'] = lambda: (lambda L: [['fill', L.at(15) - 26, L.Y + 17, L.at(17) - L.at(15) + 52, 38, 'y'], ['ring', L.at(15) - 26, L.Y + 17, L.at(17) - L.at(15) + 52, 38, 'r']])(Line(10, 20, 1))


# ---------- boxes to draw in ----------
def middle(k, i): x, y, w, h = Blank(k).box(i); return x + w / 2


P['k-make-arrays.y'] = lambda: (lambda b: b.array(0, 3, 4) + b.array(1, 2, 6))(Blank(2))
P['k-make-arrays.e'] = lambda: [disc(320 + 74 * (j % 5 - 2), 88 + 74 * (j // 5), 25) for j in range(10)]
P['k-make-equal-groups-sharing.y'] = lambda: [m for i in range(3) for x in [172 + 148 * i] for m in [['oval', x - 68, 57, 136, 136, 'b']] + [q for a in (-26, 26) for b in (-26, 26) for q in cookie(x + a, 125 + b, 22)]]
P['k-measure-capacity.e'] = lambda: [m for i in range(3) for x in [178 + 142 * i] for m in [['paint', f'M{x - 42} 22H{x + 42}L{x + 32} 138H{x - 32}z', 'b'], ['path', cup(x - 31, 198, 58), 'r'], ['path', cup(x + 31, 198, 58), 'r']]]


def measured():
    a, b, u = middle(2, 0), middle(2, 1), 27; M = [['paint', f'M{n(a - 2 * u)} 70h{4 * u}v44h{-4 * u}z', 'r'], ['line', a - 2 * u + 30, 72, a - 2 * u + 30, 112, 'k']]
    L = 9 * u; x = b - L / 2; M += [['paint', box(x, 74, L - 36, 36), 'g'], ['line', x + 24, 76, x + 24, 108, 'k'], ['line', x + L - 60, 76, x + L - 60, 108, 'k'], ['paint', f'M{n(x + L - 36)} 79L{n(x + L)} 88v8L{n(x + L - 36)} 105z', 'g']]
    for c, k, w in ((a, 4, 'eraser'), (b, 9, 'crayon')): M += [['line', c - k * u / 2, 142, c + k * u / 2, 142, 'k'], ['line', c - k * u / 2, 132, c - k * u / 2, 152, 'k'], ['line', c + k * u / 2, 132, c + k * u / 2, 152, 'k'], T(c, 178, f'about {k} cm', 'r', 28), T(c, 40, w, 'k', 26)]
    return M


P['k-measure-length-in-centimetres.e'] = measured
P['k-order-objects-and-numbers.y'] = lambda: [m for i, (k, c) in enumerate(((2, 'r'), (4, 'b'), (7, 'g'))) for x in [middle(3, i)] for m in cubes(x - 13 * k, 74, k, 26, c) + [T(x, 142, k, 'k', 36)]]


def triangles():
    d = Dots(14, 6); A = d.at; q = lambda *p: 'M' + 'L'.join(f'{n(A(*i)[0])} {n(A(*i)[1])}' for i in p) + 'z'; return [['path', q((1, 4), (3, 4), (1, 2)), 'r'], ['path', q((6, 5), (12, 5), (9, 0)), 'b']]


P['k-recognise-and-name-2d-shapes.y'] = triangles
P['k-recognise-and-name-2d-shapes.e'] = lambda: [['paint', box(230, 104, 128, 128), 'y'], ['paint', 'M214 104L294 20L374 104z', 'r'], ['paint', box(248, 158, 38, 74), 'b'], ['paint', box(304, 134, 40, 26), 'b'], disc(480, 60, 34, 'o')]
P['k-recognise-and-name-3d-shapes.y'] = lambda: ball(middle(2, 0), 98, 66, 'r') + (lambda x: [['paint', f'M{n(x - 48)} 44V146a48 16 0 0 0 96 0V44z', 'g'], ['paint', ell(x, 44, 48, 16), 'y']])(middle(2, 1)) + [T(middle(2, 0), 200, 'ball', 'k', 26), T(middle(2, 1), 200, 'can', 'k', 26)]
P['k-recognise-coins.e'] = lambda: [m for x, v in ((210, 10), (320, 10), (430, 10), (265, 5), (375, 5)) for y in [72 if v == 10 else 178] for m in [disc(x, y, 46 if v == 10 else 42, 'y' if v == 10 else 'o'), T(x, y, f'{v} dh', 'k', 28)]]
P['k-recognise-equal-groups.y'] = lambda: [disc(middle(2, 0) + 64 * (i - 1.5), 115, 23, 'r') for i in range(4)] + [disc(middle(2, 1) + 36 * a, 115 + 36 * b, 23, 'b') for a in (-1, 1) for b in (-1, 1)]
P['k-recognise-notes-us-dollars-cents.e'] = lambda: [m for x, y in ((210, 72), (430, 72), (320, 178)) for m in [['path', box(x - 88, y - 44, 176, 88), 'g'], T(x, y, 'QR 1', 'k', 42)]]
P['k-sort-into-categories-count-each-group-and-find-the-total.y'] = lambda: [m for i in range(5) for m in apple(140 + 90 * i, 74, 30)] + [m for i in range(3) for m in ball(140 + 90 * i, 176, 34)]


def pops():
    M = []
    for i in range(8): x, y = 158 + 108 * (i % 4), 62 + 112 * (i // 4); M += [['line', x, y + 40, x, y + 62, 'k'], ['paint', balloon(x, y, 40), 'b']] + ([['x', x - 32, y - 32, 64, 64]] if i >= 3 else [])
    return M


P['k-subtraction-take-away-how-many-left.e'] = pops
P['k-systematic-number-bonds-within-10.e'] = lambda: [T(320, 34 + 45 * i, f'{4 - i} + {i}', 'r', 36) for i in range(5)]
P['k-tell-the-time-to-the-half-hour.y'] = lambda: (lambda c: c.hands(0, 3, 30) + c.hands(1, 9, 30))(Clock(2))
P['k-tell-the-time-to-the-hour.y'] = lambda: (lambda c: c.hands(0, 9, 0) + c.hands(1, 11, 0))(Clock(2))


def twelve():
    a, b = middle(2, 0), middle(2, 1); u = 46; s = 21
    return frame10(a - 2.5 * u, 26, u, 10) + [disc(a - 2 * u + u * i, 168, u * .3, 'r') for i in (0, 1)] + cubes(b - 50, 220, 10, s, 'b', True) + [['paint', box(b + 14, 199, s, s), 'y'], ['paint', box(b + 14 + 34, 199, s, s), 'y']]


P['k-understand-11-12-and-13.y'] = twelve
P['k-unitising.y'] = lambda: [m for i in (-1, 0, 1) for m in [disc(320 + 140 * i, 125, 58, 'y'), T(320 + 140 * i, 125, 5, 'k', 50)]]


# ---------- pictures of their own ----------
def in_boxes(h, f, k=2):
    """k boxes: f(i, middle x) gives what is in box i and its marks"""
    b = Blank(k, h); o, M = [], []
    for i in range(k): x, y, w, hh = b.box(i); a, m = f(i, x + w / 2); o += [rect(x, y, w, hh, rx=16), a]; M += m
    return S(W, h, *o), M


def grouping(i, c):
    X = lambda j: c + 48 * (j - 2.5); Y = (52, 104); a = ''.join(circ(X(j), y, 17, FILL['y']) for j in range(6) for y in Y)
    return a, [['ring', X(j) - 21, 28, 42, 100, 'r'] for j in range(6)] if i == 0 else [['ring', X(j) - 22, y - 23, 140, 46, 'b'] for y in Y for j in (0, 3)]


P['k-make-equal-groups-grouping.y'] = lambda: in_boxes(156, grouping)


def jug():
    J = path('M14 30L30 12H122V176H26V52z', 'white', sw=4) + path('M122 50C164 50 164 134 122 134', sw=4); X = [240 + 45 * i for i in range(9)]
    cp = lambda x: f'M{n(x - 19)} 72H{n(x + 19)}L{n(x + 14)} 122H{n(x - 14)}z'
    return S(W, 190, J, text(186, 98, '=', 48), *[path(cp(x), 'white') for x in X]), [['paint', cp(x), 'b'] for x in X[:7]]


P['k-measure-capacity.y'] = jug


def rulers():
    o, M = [], []; X = lambda v: 46 + 53 * v
    for y, t, k, c in ((60, 'A', 7, 'r'), (186, 'B', 4, 'b')):
        o += [text(16, y - 26, t, 32, bold=True), rect(28, y, 606, 58, CARD)] + [line(X(v / 2), y, X(v / 2), y + (18 if v % 2 == 0 else 10), INK, 3 if v % 2 == 0 else 2) for v in range(21)] + [text(X(v), y + 36, v, 25) for v in range(11)]
        M.append(['path', f'M{X(0)} {y - 24}H{X(k)}M{X(0)} {y - 34}v20M{X(k)} {y - 34}v20', c])
    return S(W, 250, *o, text(612, 97, 'cm', 22), text(612, 223, 'cm', 22)), M


P['k-measure-length-in-centimetres.y'] = rulers


def straw():
    x, u = 40, 56; row = lambda y, k, c: ''.join(rect(x + u * i, y, u, u, c) for i in range(k))
    cr = path(f'M{x} 22h{4 * u - 46}v46h{-4 * u + 46}z', FILL['o']) + path(f'M{x + 4 * u - 46} 30L{x + 4 * u} 39v12L{x + 4 * u - 46} 60z', FILL['o']) + line(x + 28, 22, x + 28, 68) + line(x + 4 * u - 76, 22, x + 4 * u - 76, 68)
    return S(W, 292, cr, row(76, 4, '#cfe3f8'), row(224, 10, '#cfe3f8'), line(x, 4, x, 288, INK, 5)), [['paint', box(x, 178, 6 * u, 26), 'r']]


P['k-measure-length-using-objects.y'] = straw


def ball_side():
    s, (a, b) = scale('left', 132); u = 34
    return (S(W, 284, s, circ(a[0], a[1] - 56, 56, FILL['y'], sw=3), text(a[0], a[1] - 56, '6 cubes', 25, bold=True), text(a[0], 264, 'side A', 30, bold=True), text(b[0], 264, 'side B', 30, bold=True)), cubes(b[0] - 2 * u, b[1] - u, 4, u, 'r'))


P['k-measure-mass.y'] = ball_side
MONTHS = 'January February March April May June July August September October November December'.split()
P['k-months-of-the-year.y'] = lambda: (S(W, 172, *[rect(2 + 106 * (i % 6), 8 + 84 * (i // 6), 106, 72, CARD, sw=2.5) + text(55 + 106 * (i % 6), 44 + 84 * (i // 6), m, 19.5) for i, m in enumerate(MONTHS)]), [['paint', box(320, 8, 106, 72), 'y'], T(373, 44, 'April', 'k', 21), ['ring', 432, 14, 94, 60, 'r']])


def april():
    c, h, x0, y0 = 90, 46, 5, 78; at = lambda d: (x0 + c * ((d + 2) % 7), y0 + h * ((d + 2) // 7))       # April 1 is a Wednesday, as in the lesson
    o = [rect(x0, 3, 7 * c, 40, '#d6ecd0'), text(320, 23, 'April', 30, bold=True)] + [rect(x0 + c * i, 43, c, 35, '#f3f3f3', sw=2) + text(x0 + c * (i + .5), 60, d, 24) for i, d in enumerate('Sun Mon Tue Wed Thu Fri Sat'.split())] + [rect(x0 + c * (i % 7), y0 + h * (i // 7), c, h, sw=2) for i in range(35)]
    return S(W, y0 + 5 * h + 4, *o, *[text(at(d)[0] + c / 2, at(d)[1] + h / 2, d, 27) for d in range(1, 31)]), [['ring', at(d)[0] + 16, at(d)[1] + 4, c - 32, h - 8, 'r'] for d in (3, 10, 17, 24)]


P['k-months-of-the-year.e'] = april


def shape(k, x, y, r=32, q=None):
    return {'c': disc(x, y, r, q or 'r'), 's': ['paint', sq(x, y, r * .92), q or 'b'], 't': ['paint', tri(x, y + 3, r), q or 'y']}[k]


P['k-ordinal-numbers.y'] = lambda: (S(W, 112, text(4, 56, 'front', 30, bold=True, anchor='start'), *[rect(100 + 108 * i, 6, 100, 100, rx=8) for i in range(5)]), [shape(k, 150 + 108 * i, 56) for i, k in enumerate('sctsc')])


def parts(whole, r=74, a=(180, 460)):
    return ''.join(line(320, 60, x, 200) for x in a) + circ(320, 56, 52, CARD if whole else 'white', sw=3.5) + (text(320, 56, whole, 46, bold=True) if whole else '') + ''.join(circ(x, 200, r, sw=3.5) for x in a)


P['k-part-whole-model.y'] = lambda: (S(W, 280, parts(8)), [disc(180 + a, 200 + b, 14, 'r') for a, b in ((-28, -28), (28, -28), (0, 0), (-28, 28), (28, 28))] + [disc(460 + a, 200 + b, 14, 'b') for a, b in ((-28, 20), (28, 20), (0, -26))])
P['k-write-number-sentences.y'] = lambda: (S(W, 250, parts('', 48).replace('200', '196')), [T(320, 56, 7, 'r', 48), T(180, 196, 4, 'r', 48), T(460, 196, 3, 'r', 48)])


def patterns():
    X = lambda i: 57 + 105 * i; Y = (52, 162); o = [rect(X(i) - 47, y - 47, 94, 94, rx=8) for y in Y for i in range(6)] + [circ(X(0), y, 30, FILL['r']) + rect(X(1) - 28, y - 28, 56, 56, FILL['b']) for y in Y]
    return S(W, 214, *o), [shape(k, X(i), y, 30) for y, w in zip(Y, ('cscscs', 'csscss')) for i, k in enumerate(w) if i > 1]


P['k-patterns-with-2d-and-3d-shapes.y'] = patterns
P['k-recognise-a-half-of-a-quantity.e'] = lambda: (S(W, 252, *[circ(x, 106, 100, sw=3.5) + text(x, 230, t, 30, bold=True) for x, t in ((170, 'A'), (470, 'B'))], *[circ(170 + a, 106 + b, 19, FILL['r']) for a, b in ((-44, -36), (44, -36), (0, 0), (-44, 36), (44, 36))], *[circ(470 + a, 106 + b, 19, FILL['r']) for a, b in ((-44, -36), (44, -36), (0, 0))]), [disc(470 + a, 142, 19, 'b') for a in (-44, 44)])
SQ = ((75, 6), (365, 6)); two_squares = lambda s=200, more='': S(W, s + 12, *[rect(x, y, s, s, sw=4) for x, y in SQ], more)
P['k-recognise-a-half-of-an-object-or-a-shape.y'] = lambda: (two_squares(), [['line', 175, 6, 175, 206, 'r'], ['line', 365, 6, 565, 206, 'r']])
CUT = ''.join(line(x + 100, y, x + 100, y + 200) + line(x, y + 100, x + 200, y + 100) for x, y in SQ)
P['k-recognise-a-half-of-an-object-or-a-shape.e'] = lambda: (two_squares(more=CUT), [['paint', box(75, 6, 100, 100), 'r'], ['paint', box(175, 6, 100, 100), 'r'], ['paint', box(365, 6, 100, 100), 'b'], ['paint', box(365, 106, 100, 100), 'b']])
P['k-recognise-a-quarter-of-an-object-or-a-shape.y'] = lambda: (two_squares(), [['line', 175, 6, 175, 206, 'r'], ['line', 75, 106, 275, 106, 'r']] + [['line', 365 + 50 * i, 6, 365 + 50 * i, 206, 'r'] for i in (1, 2, 3)])
P['k-recognise-a-quarter-of-an-object-or-a-shape.e'] = lambda: (S(W, 238, *[rect(100 + 110 * i, 6 + 80 * j, 110, 64) for i in range(4) for j in range(3)]), [['paint', box(100 + 110 * i, 6 + 80 * j, 110, 64), c] for j, (i, c) in enumerate(((0, 'r'), (1, 'b'), (3, 'g')))])


def plates(ks, r, more, cross=()):
    """plates with ks counters; more = {plate: how many to draw}; cross = [(plate, counter)]"""
    k = len(ks); X = [W * (i + .5) / k for i in range(k)]; q = r * .36; spot5 = ((-1, -1), (1, -1), (-1, 1), (1, 1), (0, 0)) if max(ks) > 4 else ((-1, -1), (1, -1), (-1, 1), (1, 1)); at = lambda i, j: (X[i] + q * spot5[j][0], r + 4 + q * spot5[j][1]); s = r * .22
    return S(W, 2 * r + 8, *[circ(x, r + 4, r, '#f4f6f9', sw=3.5) for x in X], *[circ(*at(i, j), s, FILL['y']) for i, c in enumerate(ks) for j in range(c)]), [disc(*at(i, ks[i] + j), s, 'b') for i, m in more.items() for j in range(m)] + [['x', at(i, j)[0] - s - 2, at(i, j)[1] - s - 2, 2 * s + 4, 2 * s + 4] for i, j in cross]


P['k-recognise-a-quarter-of-a-quantity.e'] = lambda: plates((3, 2, 3, 1), 74, {1: 1, 3: 2})
P['k-recognise-equal-groups.e'] = lambda: plates((4, 2, 5), 98, {1: 2}, [(2, 4)])


def sol(kind, x, base, size, col):
    """a solid that stands at height `base`, its middle at x"""
    import lessons
    from defs._g1_shapes import solid
    s = solid(kind, size=size, color=col, hidden=False, pad=3); w, h = map(float, re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', s).groups()); return put(s, x - w / 2, base - h, w=w)


def solids(L, ring, cross=(), size=92, h=150):
    k = len(L); u = W / k; X = [u * (i + .5) for i in range(k)]
    return S(W, h, *[text(x, 20, chr(65 + i), 30, bold=True) + sol(q, x, h - 12, size, c) for i, (x, (q, c)) in enumerate(zip(X, L))]), [['ring', X[i] - u / 2 + 3, 3, u - 6, h - 6, 'r'] for i in ring] + [['x', X[i] - 30, h - 12 - size / 2 - 30, 60, 60] for i in cross]


P['k-recognise-and-name-3d-shapes.e'] = lambda: solids([(q, 'blue') for q in ('cube', 'sphere', 'cylinder', 'cone', 'pyramid')], (0, 2, 3, 4))
P['k-sort-3d-shapes.y'] = lambda: solids([(q, '#b4bac2') for q in ('cube', 'sphere', 'cylinder', 'cuboid', 'sphere', 'cube', 'cylinder')], (0, 3, 5), (1,), 66, 124)


def odd():
    o, M = [], []; X = (170, 340, 510)
    for r, y in enumerate((4, 130)):
        o += [rect(3, y, W - 6, 116, rx=14), text(44, y + 58, r + 1, 34, bold=True)]
        for i, (q, c) in enumerate((('sphere', 'red'), ('cube', 'red'), ('sphere', 'blue'))): o += [text(X[i] - 58, y + 34, 'ABC'[i], 30, bold=True), sol(q, X[i] + 8, y + 104, 86, c)]
        M.append(['ring', X[r + 1] - 78, y + 5, 146, 106, 'k'])
    return S(W, 250, *o), M


P['k-sort-3-d-shapes.e'] = odd


def coin_row():
    from lessons import _coin, _COIN
    V = (10, 1, 50, 5, 25, 10); X = [W * (i + .5) / 6 for i in range(6)]
    return S(W, 110, *[_coin(n(x), 55, _COIN[v] * 1.36, v, f'{v} dh') for x, v in zip(X, V)]), [['ring', x - 51, 4, 102, 102, 'r'] for x, v in zip(X, V) if v > 5]


P['k-recognise-coins.y'] = coin_row


def counted():
    Y = (36, 98, 160); o = []; x0, y0, u = 428, 56, 42
    for (t, k, s, c), y in zip((('bird', 4, 43, None), ('car', 6, 46, None), ('star', 9, 46, None)), Y): o += [rect(3, y - 29, 412, 58, sw=2, rx=8)] + [kp(t, 29 + 45 * i, y, s * .92, c) for i in range(k)]
    return S(W, 196, *o, *[rect(x0 + u * (j % 5), y0 + u * (j // 5), u, u) for j in range(10)]), [['ring', 8, 74, 402, 48, 'b']] + [disc(x0 + u * (j % 5 + .5), y0 + u * (j // 5 + .5), 15, 'r') for j in range(6)]


P['k-represent-objects.y'] = counted


def ways():
    o, M = [], []
    for i, (k, c) in enumerate((('t', 'r'), ('c', 'r'), ('t', 'b'), ('c', 'b'))): x = 110 + 140 * i; o += [text(x - 48, 24, 'ABCD'[i], 30, bold=True), path(tri(x + 6, 50, 38), FILL[c]) if k == 't' else circ(x + 6, 46, 38, FILL[c], sw=3)]
    for y, t, w in ((150, 'Way 1', ('A, B', 'C, D')), (246, 'Way 2', ('A, C', 'B, D'))):
        o += [text(60, y, t, 30, bold=True)] + [oval(x, y, 112, 42, sw=3.5) for x in (256, 508)]; M += [T(x, y, q, 'r', 36) for x, q in zip((256, 508), w)]
    return S(W, 292, *o), M


P['k-sort-2d-shapes.y'] = ways
P['k-sort-3-d-shapes.y'] = lambda: (S(W, 250, *[text(x, 20, t, 28, bold=True) + oval(x, 142, 148, 102, sw=3.5) for x, t in ((158, 'only flat faces'), (482, 'curved surface'))]),
    [['paint', 'M98 124h84v76h-84z', 'o'], ['paint', 'M98 124l34 -34h84l-34 34z', 'y'], ['paint', 'M182 124l34 -34v76l-34 34z', 'o']] + ball(482, 142, 58, 'b'))


def toys():
    L = [('car', 'r', 70, 50), ('ball', 'b', 190, 60), ('car', 'r', 310, 46), ('ball', 'r', 430, 62), ('car', 'b', 560, 52), ('ball', 'r', 110, 160), ('car', 'r', 250, 158), ('ball', 'b', 390, 164), ('car', 'r', 530, 156)]
    return S(W, 212, *[kp(t, x, y, 84 if t == 'car' else 78, FILL[c]) for t, c, x, y in L]), []


P['k-sort-into-categories-count-each-group-and-find-the-total.e'] = toys


def fruit():
    L = (('apple', 'r', 88), ('apple', 'r', 50), ('apple', 'g', 50), ('pear', 'g', 88), ('pear', 'r', 88), ('pear', 'g', 50)); o = []; M = []; u = W / 6
    for i, (t, c, s) in enumerate(L): x = u * (i + .5); o += [text(x, 18, 'ABCDEF'[i], 30, bold=True), kp(t, x, 134 - s / 2, s, FILL[c])]
    return S(W, 206, *o, *[text(x, 180, t, 32) for x, t in ((140, 'color'), (320, 'size'), (500, 'kind'))]), [['ring', u * i + 4, 2, u - 8, 140, 'r'] for i in range(3)] + [['ring', 452, 156, 96, 48, 'b']]


P['k-sort-objects.y'] = fruit


def balloons():
    X = [W * (i + .5) / 7 for i in range(7)]; return S(W, 146, *[path(f'M{n(x)} 92q10 20 0 46', sw=2.5) + path(balloon(x, 50, 42), 'white') for x in X]), [['paint', balloon(x, 50, 42), 'r'] for x in X[:3]]


P['k-subtraction-find-a-part.y'] = balloons
P['k-subtraction-take-away-cross-out-how-many-left.y'] = lambda: (S(W, 104, *[kp('apple', 40 + 80 * i, 52, 66, '#a6d854') for i in range(8)]), [['x', 40 + 80 * i - 30, 24, 60, 60] for i in (5, 6, 7)])
