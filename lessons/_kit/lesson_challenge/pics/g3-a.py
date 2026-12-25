"""Grade 3, first half: the pictures and marks of data/g3-a.json (see ../lc_draw.py)"""
from lc_draw import *
P = {}


RED = '#C62828'


class ax(Axes):
    """Axes no higher than the slide has room for; the letter y stands over the numbers, not on the top one"""
    def __init__(s, x, y, H=316): s.x, s.y, s.st = x, y, 1; s.k = H / y; s.ox = (W - s.k * x) / 2 + 10; s.w, s.h = W, H + 80
    def at(s, a, b): return s.ox + s.k * a, 40 + s.k * (s.y - b)
    def svg(s):
        (x, y), X, Y = s.at(0, 0), s.at(s.x, 0)[0], s.at(0, s.y)[1]
        o = [line(s.at(i, 0)[0], y, s.at(i, 0)[0], Y, '#b9c0ca', 1.5) for i in range(1, s.x + 1)] + [line(x, s.at(0, j)[1], X, s.at(0, j)[1], '#b9c0ca', 1.5) for j in range(1, s.y + 1)]
        o += [line(x, y, X + 12, y, sw=3.5), line(x, y, x, Y - 12, sw=3.5), text(x - 16, y + 18, 0, 22), text(X + 26, y, 'x', 24, bold=True), text(x, Y - 28, 'y', 24, bold=True)]
        return S(s.w, s.h, *o, *[text(s.at(i, 0)[0], y + 21, i, 22) for i in range(1, s.x + 1)], *[text(x - 20, s.at(0, j)[1], j, 22) for j in range(1, s.y + 1)])


def pt(o, a, b, label='', c='r', dx=0, dy=-26):
    """a point on the axes, its label over it"""
    x, y = o.at(a, b); return [['dot', x, y, c]] + ([['t', x + dx, y + dy, label, c, 23]] if label else [])


def go(o, p, q, c='r', cut=13):
    """an arrow from crossing p to crossing q; it stops just before the dots"""
    (x, y), (X, Y) = o.at(*p), o.at(*q); d = math.hypot(X - x, Y - y); u, v = (X - x) / d, (Y - y) / d
    return [['arrow', x + u * cut, y + v * cut, X - u * cut, Y - v * cut, c]]


def cells(o, L, c='b'):
    """shaded squares of a grid"""
    return [['fill', *o.at(i, j), o.u, o.u, c] for i, j in L]


def area(o, pts, c='r', f='y'):
    """a shape on the grid lines: its squares shaded, its outline drawn"""
    def inn(x, y): return sum(1 for (a, b), (d, e) in zip(pts, pts[1:] + pts[:1]) if (b > y) != (e > y) and x < a + (y - b) * (d - a) / (e - b)) % 2
    X, Y = [p[0] for p in pts], [p[1] for p in pts]
    return cells(o, [(i, j) for i in range(min(X), max(X)) for j in range(min(Y), max(Y)) if inn(i + .5, j + .5)], f) + o.shape(pts, c)


def box(x, y, w, h): return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]


def sides(o, pts, unit='', off=20, size=22):
    """the length of each side, outside the shape (points clockwise)"""
    M = []
    for (a, b), (c, d) in zip(pts, pts[1:] + pts[:1]):
        L = round(math.hypot(c - a, d - b)); (x, y), (X, Y) = o.at(a, b), o.at(c, d); k = math.hypot(X - x, Y - y); t = f'{L}{unit}'; r = off + (len(t) * size * .24 - 4 if a == c else 0)
        M.append(['t', (x + X) / 2 + (Y - y) / k * r, (y + Y) / 2 - (X - x) / k * r, t, 'k', size])
    return M


def angle(x, y, deg, R=130, start=0, label='', c='b', r=38, lr=None):
    """an angle with its vertex at x, y: 1 arm at `start` degrees, 1 arm `deg` more (counterclockwise)"""
    p = lambda a, q: (x + q * math.cos(math.radians(a)), y - q * math.sin(math.radians(a))); s = lambda a, q: ' '.join(map(n, p(a, q)))
    M = [['line', x, y, *p(start, R), c], ['line', x, y, *p(start + deg, R), c]]
    M.append(['path', f'M{s(start, 26)}L{n(p(start, 26)[0] + p(start + 90, 26)[0] - x)} {n(p(start, 26)[1] + p(start + 90, 26)[1] - y)}L{s(start + 90, 26)}' if deg == 90 else f'M{s(start, r)}A{r} {r} 0 0 0 {s(start + deg, r)}', 'r'])
    return M + ([['t', *p(start + deg / 2, lr or r + 34), label, 'r', 24]] if label else [])


def nline(a, b, k, Y, ends, x0=40, x1=600):
    """a number line from a to b in k equal intervals, only the 2 ends labeled. Returns (svg, at)"""
    at = lambda v: x0 + (x1 - x0) * (v - a) / (b - a); o = line(x0 - 26, Y, x1 + 26, Y, sw=3.5)
    for i in range(k + 1): e = i in (0, k); q = 15 if e else 11; x = x0 + (x1 - x0) * i / k; o += line(x, Y - q, x, Y + q, sw=3 if e else 2.4)
    return o + text(x0, Y + 38, ends[0], 26) + text(x1, Y + 38, ends[1], 26), at


def point(x, Y, label='', c='r', h=48):
    """an arrow down to a number line, its words on top"""
    return [['arrow', x, Y - h, x, Y - 14, c]] + ([['t', x, Y - h - 16, label, c, 24]] if label else [])


class Chart:
    """a place value chart: counters(col, k, label) = k counters in a column (0 is the first)"""
    def __init__(s, cols, ws=None, x=2, w=636, y=2, head=44, h=150, size=24):
        s.cols, s.y, s.head, s.h, s.z = cols, y, head, h, size; s.ws = ws or [w / len(cols)] * len(cols); s.xs = [x + sum(s.ws[:i]) for i in range(len(cols) + 1)]
    def svg(s): return ''.join(rect(s.xs[i], s.y, s.ws[i], s.head, CARD) + rect(s.xs[i], s.y + s.head, s.ws[i], s.h) + text(s.xs[i] + s.ws[i] / 2, s.y + s.head / 2, t, s.z) for i, t in enumerate(s.cols))
    def spots(s, i, k, r, per=2, dx=0):
        rows = -(-k // per); p = 2 * r + 8; X = s.xs[i] + s.ws[i] / 2 + dx; Y = s.y + s.head + s.h / 2
        return [(X + p * (j % per - (min(per, k - j // per * per) - 1) / 2), Y + p * (j // per - (rows - 1) / 2)) for j in range(k)]
    def counters(s, i, k, label='', c='y', r=30, per=2, dx=0, size=22):
        return sum(([disc(x, y, r, c)] + ([['t', x, y, label, 'k', size]] if label else []) for x, y in s.spots(i, k, r, per, dx)), [])


class Plot:
    """a line plot: X marks over a number line. labs: the words under the marks"""
    def __init__(s, labs, title, high=3, u=36, x0=50, x1=590): s.labs, s.title, s.u, s.x0, s.x1 = labs, title, u, x0, x1; s.Y = high * (u + 6) + 14; s.h = s.Y + 108
    def at(s, i): return s.x0 + (s.x1 - s.x0) * i / (len(s.labs) - 1)
    def svg(s, X=()):
        o = [line(s.x0 - 30, s.Y, s.x1 + 30, s.Y, sw=3.5)] + [line(s.at(i), s.Y - 11, s.at(i), s.Y + 11) + text(s.at(i), s.Y + 40, t, 26) for i, t in enumerate(s.labs)]
        for i, k in enumerate(X):
            for j in range(k): x, y, w, h = s.spot(i, j); o.append(line(x, y, x + w, y + h, sw=5) + line(x, y + h, x + w, y, sw=5))
        return S(W, s.h, *o, text(320, s.Y + 90, s.title, 24, bold=True))
    def spot(s, i, j): u = s.u - 8; return s.at(i) - u / 2, s.Y - 18 - (s.u + 6) * j - u, u, u
    def x(s, i, j=0, k=1): return [['x', *s.spot(i, q)] for q in range(j, j + k)]


BARS = ['#5aa9e6', '#f5a142', '#8fd18b', '#f7d84a', '#a98bd9']


class Graph:
    """a graph with a scale 0 to top, a line every `step`, a number every `every`. at(i, v) = the point of place i.
    edge: the first place is on the axis (a number scale across)"""
    def __init__(s, xs, top, step, every=None, ylab='', xlab='', title='', H=200, edge=False):
        s.xs, s.top, s.step, s.every, s.yl, s.xl, s.title, s.H, s.edge = xs, top, step, every or step, ylab, xlab, title, H, edge
        s.x0, s.x1, s.y0 = 92 if ylab else 60, 630, 16 + (32 if title else 0); s.h = s.y0 + H + 40 + (32 if xlab else 0)
        s.dx = (s.x1 - 24 - s.x0) / (len(xs) - 1) if edge else (s.x1 - s.x0) / len(xs)
    def at(s, i, v): return s.x0 + s.dx * (i if s.edge else i + .5), s.y0 + s.H * (1 - v / s.top)
    def bar(s, i, v, w=.62): x, y = s.at(i, v); b = s.dx * w; return x - b / 2, y, b, s.y0 + s.H - y
    def paint(s, i, v, c): x, y, w, h = s.bar(i, v); return [['paint', f'M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z', c]]
    def svg(s, bars=(), pts=(), join=True):
        b = s.y0 + s.H; o = [text((s.x0 + s.x1) / 2, 18, s.title, 25, bold=True)] if s.title else []
        for v in range(0, s.top + 1, s.step): y = s.at(0, v)[1]; o += [line(s.x0, y, s.x1, y, '#b9c0ca', 1.8), text(s.x0 - 10, y, v, 22, anchor='end') if v % s.every == 0 else '']
        if s.edge or pts: o += [line(s.at(i, 0)[0], s.y0, s.at(i, 0)[0], b, '#b9c0ca', 1.4) for i in range(len(s.xs))]
        o += [rect(*s.bar(i, v), BARS[i % 5], sw=2.5) for i, v in enumerate(bars) if v]
        o += [line(s.x0, s.y0 - 6, s.x0, b), line(s.x0, b, s.x1, b)] + [text(s.at(i, 0)[0], b + 22, t, 24) for i, t in enumerate(s.xs)]
        P = [s.at(*p) for p in pts]; o += [line(*p, *q, BLUE, 4) for p, q in zip(P, P[1:]) if join] + [circ(x, y, 7, BLUE, BLUE) for x, y in P]
        if s.yl: y = s.y0 + s.H / 2; o.append(f'<g transform="rotate(-90 18 {n(y)})">{text(18, y, s.yl, 23, bold=True)}</g>')
        return S(W, s.h, *o, text((s.x0 + s.x1) / 2, b + 54, s.xl, 23, bold=True) if s.xl else '')


class Two(Grid):
    """a grid of any size at any place: a picture may hold more than 1"""
    def __init__(s, c, r, u, x, y=3): s.c, s.r, s.u, s.x, s.y = c, r, u, x, y; s.w, s.h = W, y + u * r + 3
    def at(s, i, j): return s.x + s.u * i, s.y + s.u * j
    def lines(s): return re.sub(r'^<svg[^>]*>|</svg>$', '', s.svg())


P['g3-area-as-multiplication.y'] = lambda: (o := Grid(15, 7)).rect(1, 0, 6, 3, label='3 × 6') + o.rect(1, 4, 9, 2, label='2 × 9')

CRAYON = lambda: Plot(['2', '2 1/2', '3', '3 1/2', '4'], 'Length (inches)', high=4)
P['g3-build-a-line-plot-from-inch-measurements.y'] = lambda: ((o := CRAYON()).svg(), o.x(0, 0, 1) + o.x(2, 0, 3) + o.x(4, 0, 2))
P['g3-build-a-line-plot-from-inch-measurements.e'] = lambda: ((o := Plot(['4', '4 1/2', '5', '5 1/2', '6'], 'Pencil lengths (inches)', high=4)).svg([1, 3, 2, 1, 1]), o.x(2, 2) + o.x(4, 1))


def perimeter20():
    o = Grid(15, 7); p = [(4, 1), (7, 1), (7, 3), (10, 3), (10, 5), (4, 5)]; return area(o, p) + sides(o, p)
P['g3-calculate-the-perimeter-of-rectilinear-shapes.y'] = perimeter20


def order_angles():
    o = Blank(3); M = []
    for i, (d, x, t) in enumerate([(50, .22, 'acute'), (90, .3, 'right'), (130, .54, 'obtuse')]): a, y, w, h = o.box(i); M += angle(a + w * x, y + 142, d, 112 if d < 100 else 66) + [['t', a + w / 2, y + 172, t, 'r', 24]]
    return M
P['g3-compare-and-order-angles.e'] = order_angles

P['g3-compare-areas.y'] = lambda: (o := Grid(15, 8)).rect(2, 1, 6, 2, label='A = 12') + o.rect(2, 4, 3, 3, label='B = 9')
P['g3-comparison-sum-and-difference.y'] = lambda: (Graph(['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], 8, 1, title='Hours of sun', H=256).svg(bars=[7, 4, 5, 0, 3]), [])
P['g3-comparison-sum-and-difference.e'] = lambda: (Graph(['Apple', 'Banana', 'Grape', 'Orange'], 20, 2, 4, ylab='Children', H=260).svg(bars=[12, 20, 6, 8]), [])


def mirror_diagonal():
    o = Grid(6, 6); L = [(2, 0), (3, 1), (4, 1)]
    return o.svg().replace('</svg>', line(*o.at(0, 0), *o.at(6, 6), RED, 4.5, '14 10') + '</svg>'), cells(o, L, 'b') + cells(o, [(j, i) for i, j in L], 'r')
P['g3-complete-a-symmetric-figure.y'] = mirror_diagonal


def mirror_shapes():
    a, b = Two(6, 5, 49, 4, 6), Two(6, 5, 49, 342, 6); m = ''.join(line(o.at(3, 0)[0], 3, o.at(3, 0)[0], o.at(0, 5)[1] + 3, RED, 4.5, '14 10') for o in (a, b))
    return S(W, a.h + 3, a.lines(), b.lines(), m), a.shape([(1, 1), (5, 1), (5, 3), (1, 3)], 'b') + b.shape([(3, 0.5), (4, 2.5), (3, 4.5), (2, 2.5)], 'b')
P['g3-complete-a-symmetric-figure.e'] = mirror_shapes

P['g3-convert-between-analogue-and-digital-times.e'] = lambda: (o := Clock(2)).hands(0, 6, 50) + o.hands(1, 8, 50)


def five_squares():
    o = Grid(12, 6); D = lambda *p: 'M' + 'L'.join(' '.join(map(n, o.at(*q))) for q in p) + 'z'; Q = [(5, 2), (6, 2), (5, 3), (6, 3)]
    M = [['paint', D(*box(x, y, 1, 1)), 'y'] for x, y in Q] + [['paint', D((5, 2), (6, 1), (6, 2)), 'y'], ['paint', D((6, 1), (7, 2), (6, 2)), 'y']]
    return M + o.shape([(5, 2), (6, 1), (7, 2), (7, 4), (5, 4)]) + [['t', *o.at(x + .5, y + .5), i + 1, 'k', 26] for i, (x, y) in enumerate(Q)]
P['g3-count-squares.y'] = five_squares

P['g3-describe-position-using-coordinates.y'] = lambda: ((o := ax(6, 6)).svg(), sum((pt(o, x, 4, f'({x}, 4)') for x in (1, 3, 5)), []))
P['g3-describe-position-using-coordinates.e'] = lambda: ((o := ax(6, 6)).svg(), sum((pt(o, y + 2, y, f'({y + 2}, {y})', dx=48, dy=-16) for y in range(5)), []))


def moves(o, ways, names):
    """each way: a list of points, joined by arrows"""
    M = []
    for (L, c), t in zip(ways, names):
        for p, q in zip(L, L[1:]): M += go(o, p, q, c)
        for p, s in zip(L, t): M += pt(o, *p, s, c, dy=-24)
    return M
P['g3-describe-translation-on-a-grid.y'] = lambda: ((o := ax(8, 6)).svg(), moves(o, [([(6, 1), (2, 3)], 'r'), ([(7, 4), (3, 6)], 'b')], [('A', 'B'), ('A', 'B')]))
P['g3-describe-translation-on-a-grid.e'] = lambda: ((o := ax(8, 6)).svg(), moves(o, [([(1, 1), (3, 4), (7, 5)], 'r'), ([(1, 1), (6, 3), (7, 5)], 'b')], [('', '', ''), ('', '', '')]) + pt(o, 1, 1, 'A', 'k', -20, -16) + pt(o, 7, 5, 'B', 'k', 20, -18))


def split_L():
    o = Grid(12, 8); p = [(3, 1), (5, 1), (5, 5), (9, 5), (9, 7), (3, 7)]; T = lambda x, y, t: ['t', *o.at(x, y), t, 'k', 25]
    return area(o, p) + [['line', *o.at(5, 5), *o.at(5, 7), 'b'], T(4, 3.6, 'A'), T(4, 4.4, 12), T(7, 6, 'B = 8')]
P['g3-distributive-and-additive-area.e'] = split_L


def rectangle_4_points():
    o = ax(8, 6); return o.svg(), o.shape([(4, 3), (1, 3), (1, 1), (4, 1)]) + pt(o, 4, 3, '(4, 3)', 'k', 40) + pt(o, 1, 3, '(1, 3)', dx=36) + pt(o, 1, 1, '(1, 1)', dx=40, dy=-22) + pt(o, 4, 1, '(4, 1)', dx=44, dy=-22)
P['g3-draw-2-d-shapes-on-a-grid.e'] = rectangle_4_points


def plant():
    o = Graph([0, 1, 2, 3, 4], 12, 2, ylab='height (cm)', xlab='day', H=270, edge=True); D = [(0, 2), (1, 4), (2, 6), (3, 9), (4, 12)]
    return o.svg(pts=[D[0], D[4]], join=False), [['path', 'M' + 'L'.join(' '.join(map(n, o.at(*p))) for p in D), 'r']] + [['dot', *o.at(*p), 'r'] for p in D[1:4]]
P['g3-draw-line-graphs.y'] = plant


def picture_graph():
    o = Blank(2); M = []
    for i, (k, v) in enumerate([(4, 10), (8, 5)]):
        x, y, w, h = o.box(i); X = lambda j: x + w / 2 + 62 * (j % 4 - 1.5); M += [disc(X(j), y + (76 if k == 4 else 46 + 62 * (j // 4)), 24, 'y') for j in range(k)]
        M += [['line', x + 20, y + 158, x + w - 20, y + 158, 'k'], disc(x + 74, y + 192, 18, 'y'), ['t', x + 172, y + 192, f'= {v} riyals', 'r', 25]]
    return M
P['g3-draw-scaled-picture-and-bar-graphs.y'] = picture_graph
P['g3-draw-scaled-picture-and-bar-graphs.e'] = lambda: ((o := Graph(['Red', 'Blue', 'Green'], 30, 5, title='Votes', H=250)).svg(), o.paint(0, 25, 'r') + o.paint(1, 15, 'b') + o.paint(2, 10, 'g'))


def left_of_middle():
    o = Line(0, 10000, 5000, top=126); o.pad = 50; return o.svg(), point(o.at(3000), o.Y, '3,000') + point(o.at(4000), o.Y, '4,000', h=84) + point(o.at(4800), o.Y, '4,800')
P['g3-estimate-on-a-number-line-to-10000.y'] = left_of_middle


def big_L():
    o = Grid(14, 8); p = [(2, 1), (6, 1), (6, 3), (11, 3), (11, 7), (2, 7)]; return area(o, p) + sides(o, p)
P['g3-find-missing-lengths-in-rectilinear-shapes.y'] = big_L


def stairs():
    k, x, y = 25, 190, 10; X = [x + 120, x + 210, x + 300]; Y = [y, y + 2 * k, y + 6 * k, y + 11 * k]; p = [(x, Y[0])]; M = []; o = ''
    for i in range(3): p += [(X[i], Y[i]), (X[i], Y[i + 1])]; m = (Y[i] + Y[i + 1]) / 2; o += text(X[i] + 22, m, 'abc'[i], 30, bold=True); M.append(['t', X[i] + 84, m, f'= {(2, 4, 5)[i]} cm', 'r', 27])
    return S(W, Y[3] + 10, poly(p + [(x, Y[3])], '#eaf2fb', sw=4), text(x - 50, (Y[0] + Y[3]) / 2, '11 cm', 28), o), M
P['g3-find-missing-lengths-in-rectilinear-shapes.e'] = stairs


def two_lines():
    o, M = '', []
    for Y, k in ((60, 4), (180, 5)):
        s, at = nline(0, 1, 1, Y, (0, 1)); o += s; x = at((k - 1) / k); M += [['line', at(i / k), Y - 13, at(i / k), Y + 13, 'r'] for i in range(1, k)] + [['t', x, Y - 32, 'A', 'b', 30], ['t', x, Y + 38, f'{k - 1}/{k}', 'b', 26]]
    return S(W, 240, o), M
P['g3-fractions-on-a-number-line.y'] = two_lines

P['g3-hundredths-as-fractions.y'] = lambda: ((o := Grid(10, 10)).svg(), cells(o, [(i // 10, i % 10) for i in range(35)]))
P['g3-hundredths-on-a-place-value-chart.y'] = lambda: (S(W, 210, (o := Chart(['Ones', 'Tenths', 'Hundredths'], h=160)).svg()), o.counters(0, 4, '1') + o.counters(2, 2, '0.01'))


def two_right_angles():
    o = Dots(12, 6); x, y = o.at(3, 1); X, Y = o.at(3, 5); u = o.u
    return o.shape([(3, 1), (7, 1), (9, 5), (3, 5)], 'b') + [['path', f'M{n(x + 24)} {n(y)}v24h-24', 'r'], ['path', f'M{n(X + 24)} {n(Y)}v-24h-24', 'r'], ['t', o.at(8, 0)[0] - 40, o.at(0, 4.6)[1], 'acute', 'r', 24], ['t', o.at(6, 0)[0] + 10, o.at(0, 1.45)[1], 'obtuse', 'r', 24]]
P['g3-identify-angles.y'] = two_right_angles


def two_rows():
    o = Blank(2); M = []
    for i, (r, b) in enumerate([(5, 2), (4, 1)]):
        x, y, w, h = o.box(i)
        for j, (t, k, c) in enumerate([('Red', r, 'r'), ('Blue', b, 'b')]): M += [['t', x + 40, y + 70 + 84 * j, t, c, 27]] + [disc(x + 98 + 45 * q, y + 70 + 84 * j, 18, c) for q in range(k)]
    return M
P['g3-interpret-charts.e'] = two_rows
P['g3-interpret-line-graphs.e'] = lambda: (Graph([8, 9, 10, 11, 12, 1], 40, 5, 10, ylab='temperature (°C)', xlab="time (o'clock)", H=280).svg(pts=list(enumerate([20, 25, 30, 30, 35, 25]))), [])
