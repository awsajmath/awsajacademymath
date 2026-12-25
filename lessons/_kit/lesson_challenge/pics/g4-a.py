"""Grade 4, first half: the pictures and marks of data/g4-a.json (see ../lc_draw.py)"""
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


def cells(o, L, c='b'):
    """shaded squares of a grid"""
    return [['fill', *o.at(i, j), o.u, o.u, c] for i, j in L]


def area(o, pts, c='r', f='y'):
    """a shape on the grid lines: its squares shaded, its outline drawn"""
    def inn(x, y): return sum(1 for (a, b), (d, e) in zip(pts, pts[1:] + pts[:1]) if (b > y) != (e > y) and x < a + (y - b) * (d - a) / (e - b)) % 2
    X, Y = [p[0] for p in pts], [p[1] for p in pts]
    return cells(o, [(i, j) for i in range(min(X), max(X)) for j in range(min(Y), max(Y)) if inn(i + .5, j + .5)], f) + o.shape(pts, c)


def box(x, y, w, h): return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]


def angle(x, y, deg, R=130, start=0, label='', c='b', r=38, lr=None):
    """an angle with its vertex at x, y: 1 arm at `start` degrees, 1 arm `deg` more (counterclockwise)"""
    p = lambda a, q: (x + q * math.cos(math.radians(a)), y - q * math.sin(math.radians(a))); s = lambda a, q: ' '.join(map(n, p(a, q)))
    M = [['line', x, y, *p(start, R), c], ['line', x, y, *p(start + deg, R), c]]
    M.append(['path', f'M{s(start, 26)}L{n(p(start, 26)[0] + p(start + 90, 26)[0] - x)} {n(p(start, 26)[1] + p(start + 90, 26)[1] - y)}L{s(start + 90, 26)}' if deg == 90 else f'M{s(start, r)}A{r} {r} 0 0 0 {s(start + deg, r)}', 'r'])
    return M + ([['t', *p(start + deg / 2, lr or r + 34), label, 'r', 24]] if label else [])


def span(o, a, b, tier=0, c='r', label='', at=None):
    """2 numbers on a number line joined by a bracket over it (at: where its label stands)"""
    x, y, h = o.at(a), o.at(b), o.Y - 34 - 34 * tier
    return [['path', f'M{n(x)} {n(o.Y - 12)}V{n(h)}H{n(y)}V{n(o.Y - 12)}', c], ['dot', x, o.Y, c], ['dot', y, o.Y, c]] + ([['t', o.at((a + b) / 2 if at is None else at), h, label, c, 24]] if label else [])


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


def times_2():
    o = Grid(16, 7); return area(o, box(3, 1, 3, 2)) + area(o, box(9, 1, 3, 4)) + [['t', *o.at(4.5, 5.6), 'A = 6', 'r', 26], ['t', *o.at(10.5, 5.6), 'B = 12', 'r', 26]]
P['g4-area-of-rectangles.e'] = times_2


def hop(o, a, b, tier, c, label, at):
    """from a to b on a number line: up, across, and an arrow down (at: where the label stands)"""
    x, y, h = o.at(a), o.at(b), o.Y - 40 - 40 * tier; return [['line', x, o.Y, x, h, c], ['line', x, h, y, h, c], ['arrow', y, h, y, o.Y - 6, c], ['dot', x, o.Y, c], ['t', o.at(at), h, label, c, 23]]


def back_5():
    o = Line(-5, 5, 1, top=150); return o.svg(), hop(o, 3, -2, 0, 'r', 'back 5', 0) + hop(o, 1, -4, 1, 'b', 'back 5', -2.5) + hop(o, 4, -1, 2, 'g', 'back 5', 1.5)
P['g4-count-through-zero-in-1s.y'] = back_5
P['g4-decimals-up-to-2-decimal-places.y'] = lambda: (S(W, 272, (o := Chart(['Ones', 'Tenths', 'Hundredths'])).svg(), *[circ(320 + 74 * (i - 1.5), 236, 29, '#F2C300') for i in range(4)]), o.counters(1, 1) + o.counters(2, 3) + [['x', 320 + 74 * (i - 1.5) - 24, 212, 48, 48] for i in range(4)])


def up_flat_down():
    o = ax(10, 10, H=310); return o.svg(), o.shape([(2, 2), (4, 6), (6, 6), (8, 3)], 'r', False) + [['dot', *o.at(*p), 'r'] for p in ((2, 2), (4, 6), (6, 6), (8, 3))] + [['t', o.at(10, 0)[0] + 90, o.at(0, 0)[1] + 1, 'Time (h)', 'b', 24], ['t', 78, o.at(0, 5.5)[1], 'Distance', 'b', 24], ['t', 78, o.at(0, 5.5)[1] + 30, '(km)', 'b', 24]]
P['g4-draw-line-graphs.y'] = up_flat_down


def two_angles(a, b, about=''):
    """2 angles side by side, their sizes written in them"""
    o = Blank(2); M = []
    for i, d in enumerate((a, b)):
        x, y, w, h = o.box(i); p = x + w * (.24 if d < 88 else .42); M += angle(p, y + 180, d, 150) + [['t', p + (124 if about else 88) * math.cos(math.radians(d / 2)), y + 180 - 80 * math.sin(math.radians(d / 2)), f'{about}{d}°', 'r', 26]]
    return M
P['g4-draw-lines-and-angles-accurately.y'] = lambda: two_angles(50, 80) + [['t', 34, 34, 'A', 'k', 30], ['t', 366, 34, 'B', 'k', 30]]


def triangle_6cm():
    x, y, b = 200, 206, 226; h = b / (1 / math.tan(math.radians(50)) + 1 / math.tan(math.radians(70))); X = x + h / math.tan(math.radians(50)); o = Blank(1)
    arc = lambda c, s, d: ['path', f'M{n(c + 36 * math.cos(math.radians(s)))} {n(y - 36 * math.sin(math.radians(s)))}A36 36 0 0 0 {n(c + 36 * math.cos(math.radians(s + d)))} {n(y - 36 * math.sin(math.radians(s + d)))}', 'r']
    return [['line', x, y, X, y - h, 'b'], ['line', x + b, y, X, y - h, 'b'], ['line', x, y, x + b, y, 'k'], arc(x, 0, 50), arc(x + b, 110, 70), ['t', x + 68, y - 27, '50°', 'r', 25], ['t', x + b - 62, y - 32, '70°', 'r', 25], ['t', x + b / 2, y + 22, '6 cm', 'k', 25]]
P['g4-draw-lines-and-angles-accurately.e'] = triangle_6cm
P['g4-equivalent-fractions-and-decimals-hundredths.e'] = lambda: cells(o := Grid(10, 10), [(i // 10, i % 10) for i in range(43)])
P['g4-equivalent-fractions-and-decimals-tenths.e'] = lambda: cells(o := Grid(10, 1), [(i, 0) for i in range(3)], 'r') + cells(o, [(i, 0) for i in range(3, 10)], 'b')
P['g4-estimate-angles.y'] = lambda: two_angles(80, 105, 'about ')


def three_more():
    o = Grid(18, 7); M = []
    for s, x in ((1, 1), (2, 6), (3, 13)):
        old = [(x, 4)] + [q for i in range(1, s) for q in ((x - i, 4), (x + i, 4), (x, 4 - i))]; new = [(x - s, 4), (x + s, 4), (x, 4 - s)]; M += cells(o, old, 'b') + cells(o, new, 'r') + [['t', *o.at(x + .5, 5.55), f'Step {s}', 'k', 25]]
    return M
P['g4-extend-growing-shape-patterns.e'] = three_more


def eight_apart():
    o = Line(-10, 10, 1, top=150); return o.svg(), span(o, -3, 5, 0, 'r', 8, .5) + span(o, -1, 7, 1, 'b', 8, 4.5) + span(o, -6, 2, 2, 'g', 8)
P['g4-find-the-difference.y'] = eight_apart


def six_each_way():
    o = Line(-10, 10, 1, top=100); return o.svg(), hop(o, -3, 3, .4, 'r', '6', 0) + hop(o, -3, -9, .4, 'b', '6', -6) + [['dot', o.at(-3), o.Y, 'k']]
P['g4-find-the-difference.e'] = six_each_way


def six_sides():
    o = Blank(2); (x, y, w, h), (X, Y, _, _) = o.box(0), o.box(1); u = 100; a, b = x + w / 2 - u, y + 66; v = 104; t = v * math.sqrt(3) / 2; A, B = X + w / 2 - 1.25 * v, Y + 164; P4 = [(A, B), (A + v / 2, B - t), (A + v, B), (A + 1.5 * v, B - t), (A + 2 * v, B), (A + 2.5 * v, B - t)]
    L = lambda *p: ''.join(('M' if i == 0 else 'L') + f'{n(q[0])} {n(q[1])}' for i, q in enumerate(p)); T = lambda p, q, s='5 cm': ['t', p, q, s, 'k', 24]
    return [['path', f'M{n(a)} {b}h{2 * u}v{u}h{-2 * u}zM{n(a + u)} {b}v{u}', 'r'], T(a + u / 2, b - 24), T(a + 1.5 * u, b - 24), T(a + u / 2, b + u + 24), T(a + 1.5 * u, b + u + 24), ['path', L(P4[0], P4[1], P4[5], P4[4]) + 'z' + L(*P4[1:5]), 'b'], T(A + v, B - t - 24), T(A + 2 * v, B - t - 24), T(A + v / 2, B + 24), T(A + 1.5 * v, B + 24)]
P['g4-lengths-and-angles-in-shapes.y'] = six_sides


def cut_corner():
    x, y, w, h = 120, 12, 400, 270; b = y + h; c = lambda r, a: (x + r * math.cos(math.radians(a)), b - r * math.sin(math.radians(a))); s = lambda r, a: ' '.join(map(n, c(r, a)))
    o = rect(x, y, w, h, sw=4) + line(x, b, x + h / math.tan(math.radians(50)), y, sw=4) + path(f'M{s(62, 0)}A62 62 0 0 0 {s(62, 50)}', stroke=BLUE) + path(f'M{s(78, 50)}A78 78 0 0 0 {s(78, 90)}', stroke=RED)
    return S(W, 292, o, text(*c(90, 24), 'a', 32, BLUE, bold=True), text(*c(104, 70), 'b', 32, RED, bold=True)), [['t', c(90, 24)[0] + 66, c(90, 24)[1], '= 50°', 'b', 28], ['t', *c(152, 71), '40°', 'r', 28]]
P['g4-lengths-and-angles-in-shapes.e'] = cut_corner


def eighths_plot():
    o = Plot([0, *[f'{i}/8' for i in range(1, 8)], 1], 'Length (inches)', high=3); return o.svg(), o.x(3) + o.x(4, 0, 2) + o.x(6) + o.x(7)
P['g4-line-plots-with-fractions.y'] = eighths_plot
P['g4-lines-of-symmetry.e'] = lambda: cells(o := Grid(6, 6), [(2, 0), (3, 0), (1, 2), (4, 2), (1, 3), (4, 3), (2, 5), (3, 5)]) + [['line', *o.at(3, 0), *o.at(3, 6), 'r'], ['line', *o.at(0, 3), *o.at(6, 3), 'r']]
