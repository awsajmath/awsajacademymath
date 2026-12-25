"""Grade 4, second half: the pictures and marks of data/g4-b.json (see ../lc_draw.py)"""
from lc_draw import *
P = {}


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


def turn(x, y, r, a, b, c='r'):
    """a curved arrow around x, y from a to b (degrees, clockwise from the top)"""
    p = lambda t, q=r: (x + q * math.sin(math.radians(t)), y - q * math.cos(math.radians(t))); f = lambda q: ' '.join(map(n, q)); e = 1 if b > a else -1; k = b - e * math.degrees(15 / r)
    return [['path', f'M{f(p(a))}A{r} {r} 0 {int(abs(b - a) > 180)} {int(b > a)} {f(p(b))}M{f(p(k, r - 9))}L{f(p(b))}L{f(p(k, r + 9))}', c]]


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


def table(rows, ws, h=52, size=25, head=True):
    """a table; the first row and the first column are headings. Returns (svg, box of cell r, c)"""
    x0 = (W - sum(ws)) / 2; at = lambda r, c: (x0 + sum(ws[:c]), 3 + h * r, ws[c], h)
    return S(W, h * len(rows) + 6, *[rect(*at(r, c), CARD if (head and r == 0) or c == 0 else 'white', sw=2.5) + text(at(r, c)[0] + ws[c] / 2, 3 + h * (r + .5), t, size, bold=head and r == 0) for r, R in enumerate(rows) for c, t in enumerate(R)]), at


def acute_obtuse():
    o = Blank(2); (x, y, w, h), (X, _, _, _) = o.box(0), o.box(1)
    return angle(x + 76, y + 170, 50, 150, label='50°', lr=78) + [['t', x + w / 2, y + 200, 'acute', 'k', 25]] + angle(X + 140, y + 170, 125, 145, label='125°', lr=78) + [['t', X + w / 2, y + 200, 'obtuse', 'k', 25]]
P['g4-measure-angles-up-to-180.y'] = acute_obtuse


def protractor():
    """both scales: the inside one starts at 0 on the right (arm A), the outside one at 0 on the left (arm D); a mark for each degree"""
    x, y, R = 320, 318, 270; p = lambda a, r: (x + r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a))); s = lambda a, r: ' '.join(map(n, p(a, r)))
    o = path(f'M{x - R} {y}A{R} {R} 0 0 1 {x + R} {y}V{y + 26}H{x - R}z', '#eef5fb', sw=3) + path(f'M{s(0, 198)}A198 198 0 0 0 {s(180, 198)}', stroke='#7a8794', sw=1.6)
    for d in range(181): o += line(*p(d, R), *p(d, R - (20 if d % 10 == 0 else 14 if d % 5 == 0 else 8)), sw=2.4 if d % 10 == 0 else 1.6 if d % 5 == 0 else 1)
    arms = {'A': 0, 'B': 40, 'C': 110, 'D': 180}
    for t, a in arms.items(): o += line(*p(a, 0), *p(a, 287), BLUE, 5) + text(*p(a, 304), t, 32, BLUE, bold=True)
    for d in range(0, 181, 10):                                               # each number is turned to its mark and has a white edge where an arm goes under it
        for v, r, z, f in ((180 - d, R - 32, 18, INK), (d, R - 57, 16, '#7a2e00')):
            q = d; X, Y = p(q, r)
            if d in (0, 180): Y = y - 13; X = x + (r if d == 0 else -r)
            g = 0 if d in (0, 180) else 90 - d
            o += f'<text transform="translate({n(X)} {n(Y)}) rotate({g})" y="{n(z * .36)}" {FONT} font-size="{z}" fill="{f}" stroke="#eef5fb" stroke-width="4" paint-order="stroke" text-anchor="middle">{v}</text>'
    arc = lambda a, b, r: ['path', f'M{s(a, r)}A{r} {r} 0 0 0 {s(b, r)}', 'r']
    return S(W, 352, o, circ(x, y, 7, INK)), [arc(0, 110, 62), arc(40, 180, 112), ['t', *p(18, 108), '110°', 'r', 27], ['t', *p(146, 68), '140°', 'r', 27]]
P['g4-measure-angles-up-to-180.e'] = protractor


def three_times():
    o = Two(15, 3, 35, 106); svg = S(W, o.h, o.lines(), text(50, o.at(0, .5)[1], 'Row A', 26), text(50, o.at(0, 2.5)[1], 'Row B', 26)); return svg, cells(o, [(i, 0) for i in range(4)], 'r') + cells(o, [(i, 2) for i in range(12)], 'b') + [['line', *o.at(i, 2), *o.at(i, 3), 'k'] for i in (4, 8)]
P['g4-multiplicative-comparison-times-as-many.y'] = three_times


def land_on_2():
    o, M = '', []
    for j, (d, c) in enumerate(((2, 'r'), (3, 'b'), (4, 'g'))):
        Y = 78 + 112 * j; at = lambda v: 60 + 260 * v; o += line(34, Y, 606, Y, sw=3.5) + ''.join(line(at(v), Y - 14, at(v), Y + 14) + text(at(v), Y + 32, v, 26) for v in range(3))
        for i in range(2 * d):
            a, b = at(i / d), at((i + 1) / d); M += [['line', b, Y - 9, b, Y + 9, 'k']] if (i + 1) % d else []
            M += [['path', f'M{n(a)} {Y - 5}Q{n((a + b) / 2)} {Y - 55} {n(b)} {Y - 5}M{n(b - 15)} {Y - 10}L{n(b)} {Y - 5}L{n(b - 3)} {Y - 21}', c], ['t', (a + b) / 2, Y - 48, f'1/{d}', c, 23]]
    return S(W, 356, o), M
P['g4-multiply-a-unit-fraction-by-an-integer.e'] = land_on_2
P['g4-numbers-to-10000.e'] = lambda: (S(W, 200, (o := Chart(['Th', 'H', 'T', 'O'], size=28)).svg()), o.counters(0, 3) + o.counters(1, 2) + o.counters(2, 1))


def six_columns():
    o = Chart(['H', 'T', 'O'] * 2, y=48, h=170, size=27); D = [2, 4, 0, 3, 1, 0]
    c = ''.join(circ(x, y, 17, '#a9cdf2') for i, k in enumerate(D) for x, y in ([(X, Y - 38) for X, Y in o.spots(i, k, 17)] if k else []))
    return S(W, 268, rect(2, 2, 318, 46, CARD), rect(320, 2, 318, 46, CARD), text(161, 25, 'Thousands', 26, bold=True), text(479, 25, 'Ones', 26, bold=True), o.svg(), c, line(320, 2, 320, 262, sw=5)), [disc(X, Y + 38, 17, 'r') for X, Y in o.spots(0, 3, 17)]
P['g4-numbers-to-1000000.y'] = six_columns


def two_L():
    o = Grid(16, 8); a, b = [(1, 1), (3, 1), (3, 5), (5, 5), (5, 7), (1, 7)], [(8, 2), (11, 2), (11, 4), (15, 4), (15, 5), (8, 5)]
    return area(o, a) + sides(o, a) + area(o, b) + sides(o, b)
P['g4-perimeter-of-rectilinear-shapes.y'] = two_L


def one_step():
    k, x, y = 34, 200, 10; w, h = 6 * k, 8 * k; m = 2.6 * k; o = poly([(x, y), (x + m, y), (x + m, y + 3 * k), (x + w, y + 3 * k), (x + w, y + h), (x, y + h)], '#eaf2fb', sw=4)
    return S(W, y + h + 48, o, text(x - 46, y + h / 2, '8 cm', 28), text(x + w / 2, y + h + 26, '6 cm', 28), text(x + m + 22, y + 1.5 * k, 'a', 30, bold=True), text(x + w + 22, y + 5.5 * k, 'b', 30, bold=True)), [['t', x + m + 84, y + 1.5 * k, '= 3 cm', 'r', 27], ['t', x + w + 86, y + 5.5 * k, '= 5 cm', 'r', 27]]
P['g4-perimeter-of-rectilinear-shapes.e'] = one_step


def line_ray_segment():
    o = Dots(12, 6); a, b, c = o.at(3, 4), o.at(8, 4), o.at(6, 2); T = lambda p, dx, dy, t, k='k', z=30: ['t', p[0] + dx, p[1] + dy, t, k, z]
    return [['arrow', *a, *o.at(10.6, 4), 'r'], ['arrow', *b, *o.at(.4, 4), 'r'], ['arrow', *b, *o.at(4.4, .4), 'b'], ['line', *a, *c, 'g']] + [['dot', *p, 'k'] for p in (a, b, c)] + [T(a, 0, 32, 'A'), T(b, 0, 32, 'B'), T(c, 26, -14, 'C')]
P['g4-points-lines-line-segments-and-rays.y'] = line_ray_segment


def rays():
    y = 60; X = {'P': 150, 'Q': 310, 'R': 470}; o = line(24, y, 616, y, sw=4) + path(f'M42 {y - 15}L24 {y}L42 {y + 15}M598 {y - 15}L616 {y}L598 {y + 15}', sw=4) + ''.join(circ(x, y, 8, INK) + text(x, y + 38, t, 32, bold=True) for t, x in X.items())
    return S(W, 122, o), [['arrow', 310, y, 616, y, 'r'], ['dot', 310, y, 'r'], ['dot', 470, y, 'r'], ['t', 540, y - 32, 'ray QR', 'r', 26]]
P['g4-points-lines-line-segments-and-rays.e'] = rays


def week():
    o = Graph(['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'], 40, 5, ylab='temperature (°C)', xlab='day', H=290); D = [20, 25, 30, 30, 25, 35, 20]
    return o.svg(pts=list(enumerate(D))), [['oval', o.at(i, D[i])[0] - 18, o.at(i, D[i])[1] - 18, 36, 36, 'r'] for i in (0, 2)]
P['g4-read-and-interpret-line-graphs.y'] = week


def week_4():
    o = Graph(range(6), 90, 10, ylab='height (cm)', xlab='week', H=300, edge=True); return o.svg(pts=[(0, 10), (1, 20), (2, 30), (3, 40)]), [['line', *o.at(3, 40), *o.at(4, 60), 'r'], ['dot', *o.at(4, 60), 'r'], ['t', o.at(4, 60)[0] + 6, o.at(4, 60)[1] - 26, '60 cm', 'r', 25]]
P['g4-read-and-interpret-line-graphs.e'] = week_4
P['g4-read-and-interpret-tables.y'] = lambda: (table([('Food', 'Price'), ('sandwich', 'QR 6'), ('juice', 'QR 3'), ('fruit cup', 'QR 4')], [230, 190], 54, 28)[0], [])


def bus():
    s, at = table([('Palm Street', '06:40', '07:00', '07:20'), ('Sports Club', '06:52', '07:12', '07:32'), ('Market', '07:05', '07:25', '07:45'), ('School', '07:15', '07:35', '07:55')], [204, 136, 136, 136], 56, 28, head=False)
    x, y, w, h = at(0, 2); return s, [['fill', x, y, w, 4 * h, 'y'], ['path', f'M{n(x)} {n(y)}h{w}v{4 * h}h{-w}z', 'r']] + [['t', x + w / 2, y + h * (i + .5), t, 'k', 28] for i, t in enumerate(('07:00', '07:12', '07:25', '07:35'))]
P['g4-read-and-interpret-timetables.y'] = bus


def two_rectangles():
    o = ax(10, 10); M = o.shape([(3, 4), (7, 4), (7, 8), (3, 8)], 'r') + o.shape([(3, 4), (7, 4), (7, 1), (3, 1)], 'b') + o.shape([(3, 4), (7, 4)], 'k', False)
    for x, y, t, c, dx in ((3, 4, 'A', 'k', -24), (7, 4, 'B', 'k', 24), (7, 8, 'C', 'r', 24), (3, 8, 'D', 'r', -24), (7, 1, 'C', 'b', 24), (3, 1, 'D', 'b', -24)): M += pt(o, x, y, t, c, dx, -14)
    return o.svg(), M
P['g4-read-and-plot-coordinates.y'] = two_rectangles


def reflect_A():
    o = ax(10, 6, 300); M = [['line', *o.at(6, 0), *o.at(6, 6), 'r'], ['line', *o.at(3, 0), *o.at(3, 6), 'b'], ['t', *o.at(6, 5.5), 'x = 6', 'r', 24], ['t', *o.at(3, 5.5), 'x = 3', 'b', 24]]
    return o.svg(), M + pt(o, 4, 3, 'A', 'k') + pt(o, 8, 3, 'A′', 'r') + pt(o, 2, 3, 'A′', 'b')
P['g4-reflection-in-horizontal-and-vertical-lines.y'] = reflect_A


def reflect_triangle():
    o = ax(10, 10); return o.svg(), [['line', *o.at(0, 5), *o.at(10, 5), 'k'], ['t', o.at(10, 5)[0] + 44, o.at(10, 5)[1], 'y = 5', 'k', 24]] + o.shape([(2, 3), (6, 3), (6, 1)], 'b') + o.shape([(2, 7), (6, 7), (6, 9)], 'r') + pt(o, 2, 3, '(2, 3)', 'b', -16, 26) + pt(o, 2, 7, '(2, 7)', 'r', -16)
P['g4-reflection-in-horizontal-and-vertical-lines.e'] = reflect_triangle


def parallel_pairs():
    o = Dots(18, 6); M = []
    for p, x, t, c in (([(1, 0), (4, 1), (5, 4), (0, 3)], 2.5, '0 pairs', 'r'), ([(7, 1), (9, 1), (11, 4), (6, 4)], 8.5, '1 pair', 'b'), ([(14, 1), (17, 1), (16, 4), (13, 4)], 15, '2 pairs', 'g')): M += o.shape(p, c) + [['t', *o.at(x, 5), t, c, 26]]
    return M
P['g4-sort-shapes-by-lines-and-angles.y'] = parallel_pairs
P['g4-thousandths-on-a-place-value-chart.y'] = lambda: (S(W, 200, (o := Chart(['Ones', 'Tenths', 'Hundredths', 'Thousandths'], [130, 142, 174, 190], size=26)).svg()), o.counters(1, 2, '0.1') + o.counters(3, 1, '0.001', r=36, size=23))


def two_moves():
    o = Grid(12, 8); M = []
    for way in ([(1, 1), (2, 1), (2, 2), (4, 2), (4, 3)], [(6, 3), (11, 3), (11, 6), (9, 6), (9, 5)]):
        for i in (0, 2): a, b, c = way[i:i + 3]; k = 'rb'[i // 2]; x, y = o.at(*c); M += [['line', *o.at(*a), *o.at(*b), k], ['arrow', *o.at(*b), x, y + (11 if c[1] < b[1] else -11), k]]
        M += [['dot', *o.at(*way[0]), 'k'], ['t', o.at(*way[0])[0] - 22, o.at(*way[0])[1] - 16, 'A', 'k', 28], ['dot', *o.at(*way[2]), 'k'], ['dot', *o.at(*way[4]), 'k']]
    return M
P['g4-translation.y'] = two_moves


def slide_triangle():
    o = Grid(16, 8); p = [(2, 1), (6, 4), (2, 4)]; q = [(x + 6, y + 2) for x, y in p]
    return o.shape(p, 'b') + o.shape(q, 'r') + go(o, (2, 1), (8, 3), 'k', 6) + [['t', *o.at(3.2, 3.2), 1, 'b', 30], ['t', *o.at(9.2, 5.2), 2, 'r', 30]]
P['g4-translation.e'] = slide_triangle


def slide_4_2():
    o = ax(8, 6); p = [(1, 1), (3, 1), (1, 4)]; M = o.shape(p, 'b') + o.shape([(x + 4, y + 2) for x, y in p], 'r') + go(o, (3, 1), (7, 3), 'k')
    for (x, y), DX, DY in zip(p, (-36, 46, 44), (18, 18, 0)): M += pt(o, x, y, c='b') + pt(o, x + 4, y + 2, f'({x + 4}, {y + 2})', 'r', DX, DY)
    return o.svg(), M
P['g4-translation-with-coordinates.e'] = slide_4_2


def two_way():
    s, at = table([('', 'Cat', 'Dog', 'Total'), ('Boys', '', '', 18), ('Girls', '', '', 12), ('Total', 14, 16, 30)], [150, 140, 140, 140], 56, 28)
    return s, [['t', at(r, c)[0] + 70, at(r, c)[1] + 28, v, 'r', 32] for r, c, v in ((1, 1, 8), (1, 2, 10), (2, 1, 6), (2, 2, 6))]
P['g4-two-way-tables.y'] = two_way


def quarter_past():
    o = Clock(1); x, y = o.mid(0); return [['line', x, y, x, y - 82, 'b'], ['line', x, y, x + 82, y, 'r']] + turn(x, y, 62, 6, 84, 'g') + [['t', x + 176, y - 88, '90°', 'g', 30]]
P['g4-understand-and-use-degrees.y'] = quarter_past


def six_degrees():
    o = Line(-6, 6, 1, top=150); return o.svg(), span(o, -2, 4, 0, 'r', '6°', .5) + span(o, -1, 5, 1, 'b', '6°', 3.5) + span(o, -4, 2, 2, 'g', '6°')
P['g4-understand-negative-numbers.y'] = six_degrees
P['g4-understand-percentages.y'] = lambda: cells(o := Grid(10, 10), [(i // 10, i % 10) for i in range(50)], 'r') + cells(o, [(i, j) for i in range(5, 10) for j in range(5)], 'b') + cells(o, [(i, j) for i in range(5, 10) for j in range(5, 10)], 'g')
