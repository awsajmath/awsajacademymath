"""Grade 2, second half: the pictures and marks of data/g2-b.json (see ../lc_draw.py)"""
from lc_draw import *
P = {}
HEAD, PAPER = '#dbeafa', '#e6e9ee'


# ---------- small helpers ----------
def inner(svg): return re.sub(r'^<svg[^>]*>|</svg>$', '', svg)
def box(x, y, w, h, c='r'): return ['paint', f'M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z', c]
def tick(x, y, h=16, c='r'): return ['line', x, y - h, x, y + h, c]
def cells(g, i, j, w, h, c): return [box(*g.at(i + a, j + b), g.u, g.u, c) for b in range(h) for a in range(w)]
def pebbles(g, i, j, w, h, c): return [disc(*g.at(i + a + .5, j + b + .5), g.u * .33, c) for b in range(h) for a in range(w)]
def slot(x, y, w=92, h=50): return rect(x - w / 2, y - h / 2, w, h, sw=2.5, rx=6)


def table(widths, rows, h=56, size=26):
    """a table with a blue head row: (parts, place(row, col) = the middle of a cell, height)"""
    x0 = (W - sum(widths)) / 2; X = [x0 + sum(widths[:i]) for i in range(len(widths) + 1)]; o = []
    for r, row in enumerate(rows):
        for c, t in enumerate(row):
            o.append(rect(X[c], 3 + h * r, widths[c], h, HEAD if r == 0 else 'white', sw=2.5))
            if t not in (None, ''): o.append(text(X[c] + widths[c] / 2, 3 + h * (r + .5), t, size, bold=r == 0 or c == 0))
    return o, lambda r, c: (X[c] + widths[c] / 2, 3 + h * (r + .5)), 6 + h * len(rows)


class Scale:
    """a straight scale with k equal intervals; ends = words under its 2 ends (None = an empty box there)"""
    def __init__(s, k, y, ends, x0=60, x1=580, marks=True): s.k, s.y, s.ends, s.x0, s.x1, s.marks = k, y, ends, x0, x1, marks
    def at(s, i, k=None): return s.x0 + (s.x1 - s.x0) * i / (k or s.k)
    def svg(s):
        o = [line(s.x0, s.y, s.x1, s.y, INK, 3.5)]
        for i in (range(s.k + 1) if s.marks else (0, s.k)): e = i in (0, s.k); z = 18 if e else 14; o.append(line(s.at(i), s.y - z, s.at(i), s.y + z, INK, 3.5 if e else 2.6))
        return ''.join(o) + ''.join(text(x, s.y + 48, t, 28, bold=True) if t is not None else slot(x, s.y + 48) for x, t in zip((s.x0, s.x1), s.ends))
    def word(s, i, t, c='r', size=28, k=None): return ['t', s.at(i, k), s.y + 48, t, c, size]


# ---------- the problems ----------
def sticks():
    L = Line(0, 7, 1, top=176)
    return L.svg(), sum(([box(L.at(a), y, L.at(4) - L.at(0), 28, c), ['t', L.at(a + 2), y + 14, f'{a} to {a + 4}', 'k', 24]] for a, y, c in ((0, 118, 'r'), (2, 66, 'b'), (3, 14, 'g'))), [])
P['g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit.y'] = sticks


def ruler5():
    X = lambda v: 50 + 54 * v; o = [rect(24, 140, 592, 76, '#fdf3d0', rx=6)]
    for i in range(21): o.append(line(X(i / 2), 140, X(i / 2), 140 + (26 if i % 2 == 0 else 15), INK, 3 if i % 2 == 0 else 2))
    o += [text(X(i), 188, i, 26, bold=True) for i in range(11)]
    return S(W, 252, *o, text(320, 236, 'centimeters (cm)', 24), *[f'<circle cx="{X(0)}" cy="{y}" r="7" fill="{INK}"/>' for y in (36, 92)]), [['line', X(0), y, X(v), y, c] for y, v, c in ((36, 4.7, 'r'), (92, 5.3, 'b'))]
P['g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit.e'] = ruler5


def dial():
    """the lesson's kitchen scale: 0 g to 500 g, a number every 50 g, a mark every 10 g"""
    r = 160; cx, cy = 320, r + 42; A = lambda v: math.radians(360 * v / 500 - 90); at = lambda v, q: (cx + q * math.cos(A(v)), cy + q * math.sin(A(v)))
    o = [rect(cx - 128, 3, 256, 16, '#c9d3de', sw=2.5, rx=8), rect(cx - 12, 19, 24, 10, '#c9d3de', sw=2), circ(cx, cy, r + 16, '#dfe6ee', sw=3), circ(cx, cy, r, sw=2)]
    for v in range(0, 500, 10): b = v % 50 == 0; o.append(line(*at(v, r), *at(v, r - (18 if b else 10)), INK, 3 if b else 1.8)); o.append(text(*at(v, r - 49), v, 27, bold=True) if b else '')
    return S(W, 382, *o, text(cx, cy + 62, 'g', 28, '#555', True), circ(cx, cy, 7, INK)), [disc(*at(v, r - 3), 7.5, 'r') for v in (210, 220, 230, 240)]
P['g2-measure-mass-in-grams.y'] = dial


def kilo():
    s = Scale(10, 100, ('1 kg', '2 kg'))
    return S(W, 170, s.svg()), sum(([['arrow', s.at(i), s.y - 60, s.at(i), s.y - 18, c], ['t', s.at(i), s.y - 80, t, c, 30], s.word(i, f'1 kg {i * 100} g', c, 24)] for i, t, c in ((2, 'A', 'r'), (5, 'B', 'b'))), [])
P['g2-measure-mass-in-kilograms-and-grams.y'] = kilo
P['g2-multiplication-equal-groups.y'] = lambda: Blank(2).groups(0, 3, 4) + Blank(2).groups(1, 2, 6)


def even_up():
    R, d = 62, 27; C = lambda r, i: (120 + 200 * i, 68 + 142 * r); q = {'a': (-d, -d), 'b': (d, d), 'c': (0, 0), 'd': (d, -d), 'e': (-d, d)}; has = ('abcde', 'abc', 'abde')
    at = lambda r, i, k: (C(r, i)[0] + q[k][0], C(r, i)[1] + q[k][1])
    o = [circ(*C(r, i), R, sw=3.5) + ''.join(circ(*at(r, i, k), 12, '#2f6fd1') for k in has[i]) for r in (0, 1) for i in range(3)]
    return S(W, 278, *o), [disc(*at(0, i, k), 12, 'r') for i, k in ((1, 'd'), (1, 'e'), (2, 'c'))] + [['x', at(1, i, k)[0] - 14, at(1, i, k)[1] - 14, 28, 28] for i, k in ((0, 'd'), (0, 'e'), (2, 'd'))]
P['g2-multiplication-equal-groups.e'] = even_up


def threes(i, g, c):
    """g rings with 3 dots in a row, 2 rings across, in box i of 3"""
    x, y, w, h = Blank(3).box(i); M = []
    for q in range(g): a, b = x + w / 2 + (47 if q % 2 else -47), y + h / 2 + 62 * (q // 2 - (-(-g // 2) - 1) / 2); M += [['oval', a - 43, b - 25, 86, 50, 'k']] + [disc(a + 25 * j, b, 10, c) for j in (-1, 0, 1)]
    return M
P['g2-multiply-by-3.y'] = lambda: threes(0, 4, 'r') + threes(1, 5, 'b') + threes(2, 6, 'g')


def nine3():
    u = 68; x0 = (W - 9 * u) / 2; X = lambda i: x0 + u * i
    return S(W, 150, *[rect(X(i), 26, u, 68, CARD) + text(X(i + .5), 60, 3, 34) for i in range(9)]), [['line', X(5), 10, X(5), 110, 'r'], ['t', X(2.5), 126, '5 × 3', 'r', 30], ['t', X(7), 126, '4 × 3', 'r', 30]]
P['g2-multiply-by-3.e'] = nine3
P['g2-multiply-by-4.e'] = lambda: pebbles(Grid(14, 5), 4, 0, 6, 4, 'r')


def to50(): s = Scale(5, 30, ('0', None)); return S(W, 108, s.svg()), [s.word(i, 10 * i, 'r' if i == 5 else 'b') for i in range(1, 6)]
def near70():
    L = Line(0, 100, 10, top=92); a, b, y = L.at(66), L.at(69), L.Y
    return L.svg(), [['line', a, y, b, y, 'r'], ['path', f'M{n(a)} {y - 12}V{y - 32}H{n(b)}V{y - 12}', 'r'], ['t', (a + b) / 2, y - 56, '66, 67, 68, 69', 'r', 28]]
P['g2-number-line-to-100.y'] = to50
P['g2-number-line-to-100.e'] = near70


def mid500(): s = Scale(2, 30, (None, None)); return S(W, 108, s.svg(), text(s.at(1), s.y + 48, 500, 28, bold=True)), [s.word(0, 400), s.word(2, 600)]
def by50(): s = Scale(10, 30, (None, None)); return S(W, 108, s.svg()), [s.word(0, 200), s.word(10, 700)]
P['g2-number-line-to-1000.y'] = mid500
P['g2-number-line-to-1000.e'] = by50


def pairs(i, k, c):
    """k pairs with a ring round each, and 1 dot left over, in box i"""
    x, y, w, h = Blank(2).box(i); p = 50; a = x + w / 2 - p * k / 2; m = y + h / 2; M = []
    for j in range(k): M += [['oval', a + p * j - 19, m - 48, 38, 96, 'k'], disc(a + p * j, m - 23, 13, c), disc(a + p * j, m + 23, 13, c)]
    return M + [disc(a + p * k, m - 23, 13, 'y')]
P['g2-odd-and-even-numbers.y'] = lambda: pairs(0, 5, 'r') + pairs(1, 3, 'b')


def square_lines():
    d = Dots(12, 7); M = d.shape([(2, 1), (9, 1)], 'b', False) + d.shape([(2, 4), (9, 4)], 'b', False) + d.shape([(5, 0), (5, 6)], 'r', False)
    return M + sum((d.shape([(5, j + .35), (5.35, j + .35), (5.35, j)], 'k', False) for j in (1, 4)), [])
P['g2-parallel-and-perpendicular.y'] = square_lines
P['g2-parallel-and-perpendicular.e'] = lambda: Dots(14, 6).shape([(1, 1), (5, 1), (5, 4), (1, 4)]) + Dots(14, 6).shape([(7, 4), (12, 4), (11, 1), (8, 1)], 'b')


def named(g, i, j, w, h, c, t): return g.rect(i, j, w, h, c) + [['t', *g.at(i + w / 2, j + h + .55), t, 'k', 26]]
P['g2-partition-a-rectangle-into-rows-and-columns-of-squares.y'] = lambda: named(Grid(16, 8), 1, 1, 8, 2, 'r', '2 rows of 8') + named(Grid(16, 8), 11, 1, 4, 4, 'b', '4 rows of 4')
P['g2-partition-a-rectangle-into-rows-and-columns-of-squares.e'] = lambda: Grid(8, 3).rect(0, 0, 3, 3, 'r', '3 rows of 3') + Grid(8, 3).rect(4, 0, 4, 3, 'b', '3 rows of 4')


def face(R, under=''):
    """one big clock with no hands; `under` lies under the marks and numbers"""
    c = Clock(1); c.R = R; c.h = 2 * R + 8; s = inner(c.svg()); k = s.index('/>') + 2; return c, s[:k] + under + s[k:]
def hand(c, minutes, k, col, sw): x, y = c.mid(0); a = minutes * math.pi / 30; return line(x, y, x + c.R * k * math.sin(a), y - c.R * k * math.cos(a), col, sw)
def on4(): c, s = face(140); return S(W, c.h, s, hand(c, 20, .66, INK, 7)), []
def after3():
    R = 180; c = Clock(1); c.R = R; x, y = c.mid(0); q = lambda m, r: (x + r * math.sin(m * math.pi / 30), y - r * math.cos(m * math.pi / 30))
    c, s = face(R, f'<path d="M{n(x)} {n(y)}L{n(q(15, R - 2)[0])} {n(q(15, R - 2)[1])}A{R - 2} {R - 2} 0 0 1 {n(q(20, R - 2)[0])} {n(q(20, R - 2)[1])}z" fill="#fff0b3"/>')
    return S(W, c.h, s, hand(c, (2 + 17 / 60) * 5, .5, INK, 9)), [disc(*q(m, R - 8), 7.5, 'r') for m in (16, 17, 18, 19)]
P['g2-read-time-on-a-digital-clock.e'] = on4
P['g2-tell-the-time-to-the-minute.e'] = after3


def nine_sides():
    d = Dots(16, 6); X = lambda i: d.at(i, 0)[0]; y = d.h + 14
    return S(W, d.h + 34, inner(d.svg())), d.shape([(0, 4), (3, 4), (0, 1)]) + d.shape([(5, 0), (6, 0), (7, 2), (6, 4), (5, 4), (4, 2)]) + d.shape([(9, 2), (11, 2), (11, 4), (9, 4)], 'b') + d.shape([(13, 4), (13, 2), (14, 0), (15, 2), (15, 4)], 'b') + [['t', X(i), y, t, c, 24] for i, t, c in ((1.4, 'triangle', 'r'), (5.5, 'hexagon', 'r'), (10, 'square', 'b'), (13.9, 'pentagon', 'b'))]
P['g2-recognise-and-describe-2d-shapes.y'] = nine_sides


def desk():
    o, at, h = table([190, 210], [['Name', 'Length (in)']] + [[t, ''] for t in ('Ali', 'Sara', 'Noor', 'Hamad', 'Mona')], 50)
    return S(W, h, *o), [['t', *at(i + 1, 1), v, 'r', 30] for i, v in enumerate((24, 24, 24, 23, 25))]
P['g2-record-the-measurement-data-in-a-table.y'] = desk


def two_lengths():
    o, at, h = table([170, 200, 200], [['Object', 'Way 1 (in)', 'Way 2 (in)'], ['brush', '', ''], ['key', '', '']], 76)
    return S(W, h, *o), [['t', *at(i + 1, j + 1), v, 'r', 36] for i, r in enumerate(((5, 7), (2, 4))) for j, v in enumerate(r)]
P['g2-record-the-measurement-data-in-a-table.e'] = two_lengths


def tens_ones(i, t, o, c):
    """t lines (tens) and o dots (ones) in box i, the number under them"""
    x, y, w, h = Blank(2).box(i); a = x + w / 2 - (28 * t + 34 * min(o, 3)) / 2 + 14; b = a + 28 * t + 6
    return [['line', a + 28 * j, y + 30, a + 28 * j, y + 140, c] for j in range(t)] + [disc(b + 34 * (j % 3), y + 60 + 40 * (j // 3), 12, c) for j in range(o)] + [['t', x + w / 2, y + 186, 10 * t + o, 'k', 38]]
P['g2-represent-numbers-to-100.y'] = lambda: tens_ones(0, 4, 2, 'r') + tens_ones(1, 2, 4, 'b')


def flat(x, y, s): return rect(x, y, 10 * s, 10 * s, '#8cc63f', sw=2) + ''.join(line(x + i * s, y, x + i * s, y + 10 * s, '#4d7a1c', .9) + line(x, y + i * s, x + 10 * s, y + i * s, '#4d7a1c', .9) for i in range(1, 10))
def rod(x, y, s): return rect(x, y, s, 10 * s, '#f2c300', sw=2) + ''.join(line(x, y + i * s, x + s, y + i * s, '#8a6d00', 1) for i in range(1, 10))
def hidden():
    s = 12.5; y = 46; o = [flat(6, y, s), flat(143, y, s)] + [rod(284 + 21 * i, y, s) for i in range(3)]
    o += [path('M372 12Q440 2 500 12T630 10Q638 100 630 196Q560 206 500 196T370 198Q364 100 372 12z', '#cfe0f3', '#5b7ea6', 3), text(430, 36, '?', 42, bold=True), text(572, 36, '?', 42, bold=True)]
    k = 246; o += [text(70, k, 'Key:', 26, bold=True), flat(118, k - 25, 5), text(178, k, '= 100', 26, anchor='start'), rod(300, k - 25, 5), text(316, k, '= 10', 26, anchor='start'), rect(420, k - 6, 12, 12, '#d62828', sw=2), text(442, k, '= 1', 26, anchor='start')]
    rods = [m for x in (424, 566) for m in [box(x, 62, s, 10 * s, 'y')]]
    return S(W, 280, *o), rods + [['t', 501, 124, 250, 'r', 42]]
P['g2-represent-numbers-to-1000.y'] = hidden


def times3(i, k):
    """k red dots in the top row, 3 rows of k blue dots"""
    x, y, w, h = Blank(2).box(i); p = 48; return [disc(x + w / 2 + p * (j - (k - 1) / 2), y + 34 + p * r + (12 if r else 0), 17, 'b' if r else 'r') for r in range(4) for j in range(k)]
P['g2-scaling.e'] = lambda: times3(0, 2) + times3(1, 4)


def plot(lo, hi, X):
    """a line plot lo to hi: X = {number: how many X}"""
    y = 196; u = min(110, 540 / (hi - lo)); at = lambda v: W / 2 + u * (v - (lo + hi) / 2); o = [line(at(lo) - 36, y, at(hi) + 36, y, INK, 3.5)]
    for v in range(lo, hi + 1): o += [line(at(v), y - 11, at(v), y + 11), text(at(v), y + 34, v, 28)]
    return S(W, 280, *o, text(W / 2, y + 66, 'Length (inches)', 26, bold=True)), [['path', f'M{n(at(v) - 13)} {y - 50 - 42 * i}l26 26m0 -26l-26 26', 'r'] for v, k in X.items() for i in range(k)]
P['g2-show-measurement-data-on-a-line-plot.y'] = lambda: plot(4, 8, {5: 1, 6: 2, 7: 3, 8: 2})
P['g2-show-measurement-data-on-a-line-plot.e'] = lambda: plot(3, 8, {4: 1, 5: 2, 6: 2, 7: 1, 8: 1})


def ribbons():
    x, u, h = 104, 11.6, 76; b, r = x + 30 * u, x + 45 * u; Y = 40
    o = [text(50, Y + h / 2, 'blue', 28, bold=True), text(50, Y + h * 1.5 + 14, 'red', 28, bold=True), rect(x, Y, b - x, h, '#bcd6f5'), rect(x, Y + h + 14, r - x, h, '#f6c3c3')]
    o += [line(b, Y + h, b, Y + 2 * h + 14, INK, 2.5, '7 7'), path(f'M{n(b + 6)} {Y + h - 4}v-16H{n(r)}v16', sw=3), text((b + r) / 2, Y + 32, '15 cm', 28, bold=True), slot((x + b) / 2, Y + h / 2), slot((x + r) / 2, Y + h * 1.5 + 14)]
    return S(W, 222, *o), [['t', (x + b) / 2, Y + h / 2, 30, 'b', 32], ['t', (x + r) / 2, Y + h * 1.5 + 14, 45, 'r', 32]]
P['g2-solve-longer-by-problems-using-bar-models.y'] = ribbons


def whole60():
    x, w, h = 30, 580, 80; m = x + w * 38 / 60
    return S(W, 172, rect(x, 4, w, h, CARD), text(W / 2, 4 + h / 2, 60, 36, bold=True), rect(x, 4 + h, w, h), line(m, 4 + h, m, 4 + 2 * h), slot((x + m) / 2, 4 + 1.5 * h), slot((m + x + w) / 2, 4 + 1.5 * h)), [['t', (x + m) / 2, 4 + 1.5 * h, 38, 'r', 32], ['t', (m + x + w) / 2, 4 + 1.5 * h, 22, 'r', 32]]
P['g2-solve-one-step-word-problems-using-bar-models.y'] = whole60


def back42(): L = Line(36, 47, 1, top=100); return L.svg(), L.jump(42, 40, '−2') + L.jump(40, 37, '−3', 'b') + L.dot(42) + L.ring(37, 'b')
P['g2-subtract-1s-across-a-10.y'] = back42
P['g2-tell-the-time-to-5-minutes.e'] = lambda: Clock(2).hands(0, 7, 35) + Clock(2).hands(1, 7, 50)


def compass(turns):
    """the lesson's compass, the arrow to N; turns = [(from degree, to degree, radius, color)], degrees clockwise from N"""
    r, cx, cy = 128, 320, 172; at = lambda a, q: (cx + q * math.sin(math.radians(a)), cy - q * math.cos(math.radians(a))); M = []
    o = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f4f8fc" stroke="#9fb3c8" stroke-width="3" stroke-dasharray="10 8"/>'] + [text(*at(a, r + 24), t, 32, bold=True) for a, t in ((0, 'N'), (90, 'E'), (180, 'S'), (270, 'W'))]
    o.append(poly([(cx - 9, cy), (cx - 9, cy - 38), (cx - 24, cy - 38), (cx, cy - 74), (cx + 24, cy - 38), (cx + 9, cy - 38), (cx + 9, cy)], '#555', sw=2.5) + circ(cx, cy, 7, INK))
    for a, b, q, c in turns:
        s = 1 if b > a else -1; a, b = a + 5 * s, b - 5 * s; (x1, y1), (x2, y2) = at(a, q), at(b, q); (p1, p2), (p3, p4) = at(b - 11 * s, q - 13), at(b - 11 * s, q + 13)
        M.append(['path', f'M{n(x1)} {n(y1)}A{q} {q} 0 {int(abs(b - a) > 180)} {int(s > 0)} {n(x2)} {n(y2)}M{n(p1)} {n(p2)}L{n(x2)} {n(y2)}L{n(p3)} {n(p4)}', c])
    return S(W, 344, *o), M
P['g2-turns-and-angles.y'] = lambda: compass([(0, 90, 104, 'r'), (0, -270, 104, 'b')])
P['g2-turns-and-angles.e'] = lambda: compass([(0, 90, 104, 'r'), (90, 180, 104, 'r')])


def pets():
    o, at, h = table([150, 130, 130, 130], [['', 'Boys', 'Girls', 'Total'], ['Cats', '', '', 9], ['Dogs', '', '', 7], ['Total', 7, 9, 16]], 58)
    return S(W, h, *o), [['t', *at(r, c), v, 'r', 32] for r, c, v in ((1, 1, 5), (1, 2, 4), (2, 1, 2), (2, 2, 5))]
def fruit():
    o, at, h = table([150, 140, 140, 140], [['', 'Class 1', 'Class 2', 'Total'], ['Apple', '', '', ''], ['Banana', '', '', '']], 64)
    return S(W, h, *o), [['t', *at(r + 1, c + 1), v, 'r', 32] for r, row in enumerate(((5, 4, 9), (2, 4, 6))) for c, v in enumerate(row)]
P['g2-two-way-tables.y'] = pets
P['g2-two-way-tables.e'] = fruit


def shaded(bars, h=70, gap=22, split=True):
    """bars one under the other: [(parts, shaded, color)]; split = the parts are there already"""
    x, w = 20, 600; o, M = [], []
    for i, (k, q, c) in enumerate(bars):
        y = 4 + (h + gap) * i; u = w / k; o.append(rect(x, y, w, h)); M += [box(x + u * j, y, u, h, c) for j in range(q)]
        if split: o += [line(x + u * j, y, x + u * j, y + h, INK, 2.5) for j in range(1, k)]
        else: M += [['line', x + u * j, y, x + u * j, y + h, 'k'] for j in range(1, k)]
    return S(W, 8 + h * len(bars) + gap * (len(bars) - 1), *o), M
P['g2-understand-the-denominators-of-unit-fractions.y'] = lambda: shaded([(3, 1, 'r'), (6, 1, 'b')], 84, 28, False)
P['g2-understand-the-numerators-of-non-unit-fractions.y'] = lambda: shaded([(6, 2, 'r'), (6, 4, 'b'), (6, 5, 'g')])
P['g2-understand-the-whole.e'] = lambda: cells(Grid(14, 5), 1, 1, 4, 1, 'r') + cells(Grid(14, 5), 8, 1, 2, 2, 'b')
P['g2-use-arrays.y'] = lambda: pebbles(Grid(12, 8), 3, 2, 5, 3, 'r')


def under_paper():
    p = 54; at = lambda r, c: (W / 2 + p * (c - 1.5), 28 + p * r)
    return S(W, 330, *[circ(*at(r, c), 18, '#2f6fd1') for r in range(3) for c in range(4)], rect(160, 164, 320, 162, PAPER, '#6b7480', rx=4), path('M452 164v28h28', '#cfd4db', '#6b7480', 2.5)), [disc(*at(r, c), 18, 'r') for r in (3, 4) for c in range(4)]
P['g2-use-arrays.e'] = under_paper


def point3():
    s = Scale(4, 90, ('0', None)); x = s.at(3); return S(W, 168, s.svg(), path(f'M{n(x)} 20V68M{n(x - 11)} 54L{n(x)} 68L{n(x + 11)} 54', stroke='#c62828', sw=5)), [s.word(4, 200, 'b'), s.word(3, 150)]
def cut200():
    A, B = Scale(1, 34, ('0', '200'), marks=False), Scale(1, 164, ('0', '200'), marks=False)
    return S(W, 238, A.svg(), B.svg()), [tick(A.at(i, 4), A.y) for i in (1, 2, 3)] + [A.word(i, 50 * i, k=4) for i in (1, 2, 3)] + [tick(B.at(i, 10), B.y, c='b') for i in range(1, 10)] + [B.word(i, 20 * i, 'b', 22, 10) for i in range(1, 10)]
P['g2-use-scales.y'] = point3
P['g2-use-scales.e'] = cut200
P['g2-what-is-perimeter.y'] = lambda: cells(Grid(14, 6), 2, 1, 2, 2, 'y') + named(Grid(14, 6), 2, 1, 2, 2, 'r', '8 cm') + cells(Grid(14, 6), 7, 1, 4, 1, 'y') + named(Grid(14, 6), 7, 1, 4, 1, 'b', '10 cm')


def months():
    """the lesson's months chart, 4 months in a row"""
    D = [('January', 31), ('February', 28), ('March', 31), ('April', 30), ('May', 31), ('June', 30), ('July', 31), ('August', 31), ('September', 30), ('October', 31), ('November', 30), ('December', 31)]
    w, h = 158, 78; at = lambda i: (4 + w * (i % 4), 4 + h * (i // 4)); o = []
    for i, (m, d) in enumerate(D): x, y = at(i); o += [rect(x, y, w, h, '#fff8e1' if d != 28 else '#fde2e2', sw=2.2), text(x + 10, y + 22, m, 25, bold=True, anchor='start'), text(x + w - 12, y + 54, f'{d} days' if d != 28 else '28 or 29', 25, anchor='end')]
    ring = lambda i, k, c: ['ring', at(i)[0] + 4, at(i)[1] + 4, w * k - 8, h - 8, c]
    return S(W, 8 + 3 * h, *o), [ring(6, 2, 'r'), ring(11, 1, 'b'), ring(0, 1, 'b')]
P['g2-years-months-and-days.e'] = months
