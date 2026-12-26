"""Kindergarten, first half: the pictures and marks of data/k-a.json (see ../lc_draw.py)"""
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
P['k-1-less.y'] = lambda: jumps(Line(0, 10, 1, top=96), (8, 7, 34, 'r', '1 less'), (5, 4, 34, 'b', '1 less'))
P['k-1-more.e'] = lambda: (lambda L: L.ring(6) + L.ring(7) + L.ring(2, 'b') + L.ring(3, 'b'))(Line(0, 10, 1))


def both_sides():
    L = Line(10, 20, 1, top=96); s, M = jumps(L, (13, 12, 30, 'r', '−1'), (13, 14, 30, 'r', '+1'), (18, 17, 30, 'b', '−1'), (18, 19, 30, 'b', '+1'))
    return s, M + L.ring(13) + L.ring(18, 'b')


P['k-1-more-and-1-less.y'] = both_sides
P['k-add-by-counting-on-within-20.e'] = lambda: jumps(Line(0, 10, 1, top=196), (5, 7, 34, 'r', '+2', 26), (5, 8, 90, 'b', '+3', 26), (5, 10, 156, 'g', '+5'))
P['k-add-or-subtract-1-or-2.y'] = lambda: jumps(Line(0, 10, 1, top=96), (4, 5, 40, 'r', '+1'), (7, 5, 40, 'b', '−2'))
P['k-add-or-subtract-1-or-2.e'] = lambda: jumps(Line(0, 10, 1, top=96), (3, 5, 40, 'r', '+2'), (6, 8, 40, 'b', '+2'))
P['k-addition-add-more.y'] = lambda: jumps(Line(0, 10, 1, top=142), (5, 9, 100, 'r', '+4'), (7, 9, 34, 'b', '+2', -22))


def back_to_6():
    L = Line(0, 10, 1, top=120); s, M = jumps(L, (9, 6, 92, 'r', ''), (7, 6, 32, 'b', '')); return s, M + L.ring(9) + L.ring(7, 'b')


P['k-count-backwards-within-10.e'] = back_to_6
P['k-count-on-from-any-number.y'] = lambda: jumps(Line(0, 10, 1, top=162), (4, 9, 120, 'b', '+5'), (6, 9, 48, 'r', '+3', -14))
P['k-estimate-on-a-number-line-to-20.y'] = lambda: at_marks(Line(10, 20, 5), (16, 'r'), (17, 'r'), (19, 'r'))
P['k-estimate-on-a-number-line-to-50.y'] = lambda: at_marks(Line(40, 50, 5), (41, 'r'), (43, 'b'), (44, 'g'))
P['k-estimate-on-a-number-line-to-50.e'] = lambda: arrows(Line(20, 30, 5, top=96), (21, 'r'), (28, 'b'))


# ---------- boxes to draw in ----------
P['k-20-30-40-and-50.y'] = lambda: frame10(113, 24, 40, 10) + frame10(327, 24, 40, 10) + frame10(113, 134, 40, 10)
P['k-add-equal-groups.e'] = lambda: (lambda b: b.groups(0, 2, 5) + b.groups(1, 5, 2))(Blank(2))
P['k-addition-problems.e'] = lambda: sum((cookie(x, y, 34) for x, y in ((150, 80), (230, 80), (190, 155), (400, 80), (480, 80))), []) + [T(190, 218, 'Mona', 'k', 28), T(440, 218, 'Omar', 'k', 28)]


def bed():
    b = Blank(2); (x, y, w, h), (X, _, _, _) = b.box(0), b.box(1); c, C = x + w / 2, X + w / 2
    dinner = [disc(c, 118, 60, 'y'), ['oval', c - 40, 78, 80, 80, 'k'], disc(c - 14, 112, 14, 'r'), disc(c + 14, 122, 14, 'g'), ['line', c - 92, 70, c - 92, 166, 'k'], ['path', f'M{n(c - 104)} 66v22q12 14 24 0v-22', 'k'], ['line', c + 92, 100, c + 92, 166, 'k'], ['paint', ell(c + 92, 84, 12, 18), 'b']]
    brush = [['paint', box(C - 108, 128, 160, 20), 'b'], ['paint', box(C + 52, 124, 58, 28), 'b'], ['paint', box(C + 58, 96, 46, 28), 'g'], *[['line', C + 58 + 11.5 * i, 98, C + 58 + 11.5 * i, 122, 'k'] for i in range(1, 4)]]
    return dinner + brush + [T(x + 26, 32, 1, 'r', 40), T(X + 26, 32, 2, 'r', 40), T(c, 204, 'dinner', 'k', 26), T(C, 204, 'brush teeth', 'k', 26)]


P['k-before-and-after.y'] = bed


def car(x, y, k, c='r'):
    """a car, x = its middle, y = the ground"""
    p = lambda *q: ' '.join(n(v) for v in q); return [['paint', f'M{p(x - 95 * k, y - 18 * k)}v{n(-34 * k)}h{n(38 * k)}l{p(26 * k, -34 * k)}h{n(60 * k)}l{p(26 * k, 34 * k)}h{n(40 * k)}v{n(34 * k)}z', c], ['paint', f'M{p(x - 44 * k, y - 52 * k)}l{p(17 * k, -24 * k)}h{n(46 * k)}l{p(18 * k, 24 * k)}z', 'y'], *[m for a in (-52, 52) for m in [['path', ell(x + a * k, y - 18 * k, 12, 12), 'k'], ['dot', x + a * k, y - 18 * k, 'k']]]]


def two(a, b, wa, wb):
    """two drawings with their names, one in each box"""
    q = Blank(2); m = [q.box(i)[0] + q.box(i)[2] / 2 for i in (0, 1)]; return a(m[0]) + b(m[1]) + [T(m[0], 200, wa, 'k', 26), T(m[1], 200, wb, 'k', 26)]


def chair(x): return [['paint', box(x - 50, 24, 14, 146), 'o'], ['paint', box(x - 50, 24, 14, 80), 'o'], ['paint', box(x - 50, 94, 100, 16), 'o'], ['paint', box(x + 36, 110, 14, 60), 'o']]
def bucket(x): return [['path', f'M{n(x - 76)} 60Q{n(x)} -30 {n(x + 76)} 60', 'k'], ['paint', f'M{n(x - 80)} 60H{n(x + 80)}L{n(x + 58)} 176H{n(x - 58)}z', 'b']]
def lunch(x): return [disc(x, 104, 70, 'y'), ['oval', x - 46, 58, 92, 92, 'k'], disc(x - 16, 98, 17, 'r'), disc(x + 17, 112, 17, 'g'), ['line', x - 100, 52, x - 100, 160, 'k'], ['path', f'M{n(x - 112)} 46v22q12 14 24 0v-22', 'k'], ['line', x + 100, 88, x + 100, 160, 'k'], ['paint', ell(x + 100, 68, 13, 20), 'b']]
def clap(x): return [hand(x - 34, 112, .95, 16, -1), hand(x + 34, 112, .95, -16, 1), *[['line', x + a, b, x + c, d, 'k'] for a, b, c, d in ((0, 16, 0, 34), (-34, 14, -26, 30), (34, 14, 26, 30))]]


def ringed(M, i):
    x, y, w, h = Blank(2).box(i); return M + [['ring', x + 8, y + 7, w - 16, h - 14, 'r']]


P['k-compare-mass.e'] = lambda: two(lambda x: pencil(x - 90, 110, 180, 30), lambda x: car(x, 160, 1.2), 'pencil', 'car')
P['k-full-and-empty.e'] = lambda: ringed(two(lambda x: [['path', cup(x + 6, 120, 110), 'k'], ['paint', cup(x + 6, 120, 110).split('zM')[0] + 'z', 'y']], bucket, 'cup', 'bucket'), 1)
P['k-heavier-and-lighter.y'] = lambda: ringed(two(chair, lambda x: pencil(x - 90, 110, 180, 30), 'chair', 'pencil'), 0)
P['k-hours-minutes-and-seconds.y'] = lambda: two(clap, lunch, 'clap', 'eat lunch')
P['k-less-than-greater-than-equal-to.y'] = lambda: (lambda b: cubes(b.box(0)[0] + b.box(0)[2] / 2 - 20, 215, 2, 40, 'r', True) + cubes(b.box(1)[0] + b.box(1)[2] / 2 - 20, 215, 5, 40, 'b', True))(Blank(2))
P['k-count-by-making-groups-of-tens.y'] = lambda: [m for i in (0, 1) for m in [['ring', 110, 20 + 108 * i, 236, 98, 'b']] + [disc(142 + 43 * (j % 5), 48 + 108 * i + 42 * (j // 5), 14, 'r') for j in range(10)]] + [disc(410 + 56 * (j % 2), 98 + 56 * (j // 2), 14, 'r') for j in range(4)]


def bag(x, y): return [['paint', f'M{x - 26} {y - 60}Q{x - 74} {y - 10} {x - 58} {y + 52}Q{x} {y + 72} {x + 58} {y + 52}Q{x + 74} {y - 10} {x + 26} {y - 60}L{x + 38} {y - 84}H{x - 38}z', 'y'], ['line', x - 26, y - 60, x + 26, y - 60, 'k'], T(x, y + 8, 10, 'k', 44)]


P['k-count-in-10s.y'] = lambda: bag(174, 130) + bag(320, 130) + bag(466, 130)
P['k-count-in-2s.e'] = lambda: [m for i in range(4) for x in [155 + 110 * i] for m in [['oval', x - 44, 50, 88, 146, 'b'], disc(x, 92, 22), disc(x, 152, 22)]]
P['k-count-in-5s.y'] = lambda: [m for i in range(3) for x in [184 + 142 * i] for m in [hand(x, 110, 1.05), T(x + 1, 208, 5 * (i + 1), 'b', 32)]]
P['k-count-in-coins.e'] = lambda: [m for i in range(4) for x in [158 + 108 * i] for m in [disc(x, 125, 46, 'y'), T(x, 125, '5 dh', 'k', 30)]]


def seven():
    b = Blank(2); (x, y, w, h), (X, _, _, _) = b.box(0), b.box(1); c = X + w / 2
    return [disc(x + w / 2 + 40 * (i - 3), 115, 14) for i in range(7)] + [disc(c + 72 * math.sin(i * math.tau / 7), 115 - 72 * math.cos(i * math.tau / 7), 14) for i in range(7)]


P['k-count-objects.y'] = seven
P['k-describe-position-above-and-below.y'] = lambda: [['paint', star(320, 70, 56), 'y'], disc(320, 184, 46, 'b')]
P['k-find-a-quarter-of-an-object-or-a-shape.y'] = lambda: [['paint', box(180, 35, 140, 90), 'r'], ['path', box(180, 35, 280, 180) + 'M320 35v180M180 125h280', 'k']]
P['k-compose-shapes-from-smaller-shapes.e'] = lambda: (lambda g: [['paint', box(*g.at(i, j), g.u, g.u), c] for i, j, c in ((2, 1, 'r'), (3, 1, 'r'), (2, 2, 'r'), (3, 2, 'r'), (7, 2, 'b'), (8, 2, 'b'), (9, 2, 'b'), (10, 2, 'b'))])(Grid(14, 5))


# ---------- pictures of their own ----------
def column(sign, bottom, ways):
    o, M = [], []
    for x, (a, b) in zip((170, 470), ways):
        o += [rect(x - 10, 4, 66, 66, sw=3, rx=8), rect(x - 10, 82, 66, 66, sw=3, rx=8), text(x - 48, 115, sign, 48), line(x - 76, 164, x + 66, 164, INK, 4), text(x + 23, 196, bottom, 48)]; M += [T(x + 23, 37, a, 'r', 46), T(x + 23, 115, b, 'r', 46)]
    return S(W, 226, *o), M


P['k-add-and-subtract-within-5-written-vertically-column-form.y'] = lambda: column('+', 5, ((2, 3), (4, 1)))
P['k-add-and-subtract-within-5-written-vertically-column-form.e'] = lambda: column('−', 2, ((5, 3), (4, 2)))
P['k-compare-capacity.y'] = lambda: (S(W, 262, glass(155, 6, 130, 150), text(155, 84, 'A', 40, bold=True), glass(480, 66, 84, 90), text(480, 114, 'B', 40, bold=True), *[path(cup(35 + 60 * i, 216, 56), CARD) for i in range(5)], rect(330, 176, 300, 82, rx=16)), [['path', cup(x, 217, 56), 'r'] for x in (420, 480, 540)])


def match(kind, k, thing, m):
    """k animals in a row, an empty space under them; m things in the space and lines to them"""
    X = [W * (i + .5) / k for i in range(k)]; s = 88; Y = 232
    XX = X[:m] if m <= k else [70 + 125 * i for i in range(m)]
    M = [['line', a, 100, b, Y - 38, 'k'] for a, b in zip(X, XX)] + [q for x in XX for q in thing(x, Y)]
    return S(W, 290, *[kp(kind, x, 50, s) for x in X], rect(3, 176, W - 6, 110, rx=16)), M


def fish(x, y): return [['paint', f'M{n(x - 20)} {n(y)}L{n(x - 48)} {n(y - 22)}V{n(y + 22)}z', 'o'], ['paint', ell(x + 8, y, 38, 26), 'o'], spot(x + 28, y - 6)]


P['k-compare-groups-by-matching.y'] = lambda: match('bear', 3, lambda x, y: cookie(x, y, 34), 5)
P['k-compare-groups-by-matching.e'] = lambda: match('cat', 5, fish, 3)


def flower(x, top, col): return line(x, top + 40, x, 286, FILL['g'], 8) + (path(f'M{x} 262Q{x + 44} 256 {x + 46} 226Q{x + 8} 226 {x} 262z', FILL['g'], sw=2.5) if top < 100 else '') + kp('flower', x, top + 38, 84, col)


def flowers():
    x, t = 320, 100; c = t + 34; pet = [disc(x + 21 * math.cos(a), c + 21 * math.sin(a), 15, 'r') for a in [i * math.tau / 5 - math.pi / 2 for i in range(5)]]
    return (S(W, 330, line(10, 288, 630, 288, INK, 4), flower(110, 170, '#e85d9a'), flower(530, 8, '#b69be0'), text(110, 311, 'A', 30, bold=True), text(530, 311, 'B', 30, bold=True)),
            [['path', f'M{x} {c + 30}V284', 'g'], ['paint', f'M{x} 262Q{x + 44} 256 {x + 46} 226Q{x + 8} 226 {x} 262z', 'g'], *pet, disc(x, c, 13, 'y')])


P['k-compare-lengths-and-heights.y'] = flowers
P['k-compare-volume.y'] = lambda: (S(W, 246, *[glass(x, 6, 130, 190) + text(x, 222, t, 32, bold=True) for x, t in zip((110, 320, 530), 'ABC')]), [water(x, 6, 130, 190, k) for x, k in zip((110, 320, 530), (.18, .5, .88))])
P['k-compose-shapes-from-smaller-shapes.y'] = lambda: (S(W, 226, rect(70, 8, 210, 210, sw=4), rect(360, 8, 210, 210, sw=4)), [['line', 70, 113, 280, 113, 'r'], ['line', 360, 218, 570, 8, 'r']])
P['k-count-objects-from-a-larger-group.y'] = lambda: (S(W, 104, *[kp('apple', 40 + 80 * i, 52, 64) for i in range(8)]), [['ring', 4, 6, 392, 92, 'b']])


def six_balls():
    o, M = [], []; b = Blank(2, 210)
    for i in (0, 1):
        x, y, w, h = b.box(i); o += [rect(x, y, w, h, rx=16)]
        for j, c in enumerate(('r', 'b', 'g', 'y', 'o', 'p')): o.append(kp('ball', x + w / 2 + 92 * (j % 3 - 1), 57 + 96 * (j // 3), 76, FILL[c]))
        M.append(['ring', x + 12, 11 + 96 * i, w - 24, 92, 'k'])
    return S(W, 210, *o), M


P['k-count-objects-from-a-larger-group.e'] = six_balls
P['k-days-of-the-week.e'] = lambda: (S(W, 100, *[rect(4 + 91 * i, 10, 84, 80, '#cfe3f8' if i < 5 else 'white', rx=10) + text(46 + 91 * i, 50, d, 32) for i, d in enumerate('Sun Mon Tue Wed Thu Fri Sat'.split())]), [['ring', 90, 4, 185, 92, 'r']])
P['k-describe-position-above-and-below.e'] = lambda: (S(W, 252, line(200, 246, 440, 246, GRAY, 4), *[rect(281, 6 + 79 * i, 78, 78) for i in range(3)]), [['paint', box(281, 6 + 79 * i, 78, 78), c] for i, c in enumerate('rbg')])


def squares(y, items=''): return ''.join(rect(8 + 78 * i, y, 78, 78) for i in range(8)) + items
def mid(i): return 8 + 78 * (i - .5)


def track_car(y):
    import lessons
    from defs._yb40 import car as side
    return side(mid(2), y + 70, 64)


P['k-describe-position-forwards-and-backwards.y'] = lambda: (S(W, 146, squares(62, track_car(62))), [m for i in (2, 3, 4) for m in arc(mid(i), mid(i + 1), 56, 34, 'b')] + [disc(mid(5), 101, 15, 'r')])
P['k-describe-position-forwards-and-backwards.e'] = lambda: (S(W, 270, squares(94, track_car(94) + circ(mid(4), 133, 14, INK))),
    arc(mid(2), mid(5) + 14, 88, 52, 'r', '3 forward') + arc(mid(5) - 14, mid(4) - 8, 88, 28, 'r', '') + [T(mid(5) + 66, 50, '1 back', 'r', 26)] + arc(mid(2), mid(6) + 14, 178, 56, 'b', '4 forward', under=True) + arc(mid(6) - 14, mid(4), 178, 24, 'b', '', under=True) + [T(mid(6) + 66, 216, '2 back', 'b', 26)])
LR = lambda y, a, b: text(a, y, '← left', 28, anchor='start') + text(b, y, 'right →', 28, anchor='end')
P['k-describe-position-left-and-right.y'] = lambda: (S(W, 128, squares(4, path(heart(mid(2), 43, 24), FILL['r']) + path(star(mid(6), 45, 30), FILL['y'])), LR(106, 8, 632)), [disc(mid(4), 43, 25, 'b')])
P['k-describe-position-left-and-right.e'] = lambda: (S(W, 172, *[rect(140 + 120 * i, 4, 120, 120) for i in range(3)], LR(150, 140, 500)), [disc(200, 64, 38, 'r'), ['paint', sq(320, 64, 36), 'b'], ['paint', tri(440, 66, 40), 'y']])
P['k-describe-turns.y'] = lambda: (S(W, 262, text(200, 20, 'Start', 30, bold=True), text(440, 20, 'End', 30, bold=True), rect(125, 42, 150, 150, rx=12), rect(365, 42, 150, 150, rx=12), poly([(200, 58), (236, 100), (212, 100), (212, 176), (188, 176), (188, 100), (164, 100)], '#c9ced4'),
    *[text(x, 232, t, 30) for x, t in ((110, 'quarter turn'), (330, 'half turn'), (530, 'full turn'))]), [['paint', 'M440 176L476 134H452V58H428V134H404z', 'r'], ['ring', 254, 208, 152, 48, 'r']])


def half_counters():
    b = Blank(2, 170); o, M = [], []
    for i in (0, 1):
        x, y, w, h = b.box(i); o.append(rect(x, y, w, h, rx=16))
        for j in range(8):
            X, Y = x + w / 2 + 68 * (j % 4 - 1.5), 48 + 74 * (j // 4); o.append(circ(X, Y, 28))
            if (j < 4 if i == 0 else j % 4 < 2): M.append(disc(X, Y, 28, 'r'))
    return S(W, 170, *o), M


P['k-find-a-half-of-a-quantity.e'] = half_counters


def full():
    o, M = [], []; WD = (('empty', -86, 194), ('nearly empty', 62, 194), ('full', -86, 240), ('nearly full', 62, 240))
    for x, k, w in ((160, .12, 'nearly empty'), (480, .86, 'nearly full')):
        o += [glass(x, 6, 110, 158)] + [text(x + a, y, t, 26) for t, a, y in WD]; M.append(water(x, 6, 110, 158, k)); a, y = next((a, y) for t, a, y in WD if t == w); M.append(['ring', x + a - 90, y - 20, 180, 42, 'r'] if w == 'nearly empty' else ['ring', x + a - 74, y - 20, 148, 42, 'r'])
    return S(W, 266, *o, line(320, 10, 320, 250, '#c9ced4', 2)), M


P['k-full-and-empty.y'] = full


def heavy():
    s, (a, b) = scale('left', 124); return S(W, 276, s, text(a[0], 256, 'side A', 30, bold=True), text(b[0], 256, 'side B', 30, bold=True)), book(a[0], a[1] - 34, 116, 68) + pencil(b[0] - 70, b[1] - 13, 140, 24)


P['k-heavier-and-lighter.e'] = heavy
