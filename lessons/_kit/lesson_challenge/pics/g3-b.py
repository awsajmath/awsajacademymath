"""Grade 3, second half: the pictures and marks of data/g3-b.json (see ../lc_draw.py)"""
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


def turn(x, y, r, a, b, c='r'):
    """a curved arrow around x, y from a to b (degrees, clockwise from the top)"""
    p = lambda t, q=r: (x + q * math.sin(math.radians(t)), y - q * math.cos(math.radians(t))); f = lambda q: ' '.join(map(n, q)); e = 1 if b > a else -1; k = b - e * math.degrees(15 / r)
    return [['path', f'M{f(p(a))}A{r} {r} 0 {int(abs(b - a) > 180)} {int(b > a)} {f(p(b))}M{f(p(k, r - 9))}L{f(p(b))}L{f(p(k, r + 9))}', c]]


def span(o, a, b, tier=0, c='r', label='', at=None):
    """2 numbers on a number line joined by a bracket over it (at: where its label stands)"""
    x, y, h = o.at(a), o.at(b), o.Y - 34 - 34 * tier
    return [['path', f'M{n(x)} {n(o.Y - 12)}V{n(h)}H{n(y)}V{n(o.Y - 12)}', c], ['dot', x, o.Y, c], ['dot', y, o.Y, c]] + ([['t', o.at((a + b) / 2 if at is None else at), h, label, c, 24]] if label else [])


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


class Two(Grid):
    """a grid of any size at any place: a picture may hold more than 1"""
    def __init__(s, c, r, u, x, y=3): s.c, s.r, s.u, s.x, s.y = c, r, u, x, y; s.w, s.h = W, y + u * r + 3
    def at(s, i, j): return s.x + s.u * i, s.y + s.u * j
    def lines(s): return re.sub(r'^<svg[^>]*>|</svg>$', '', s.svg())


def one_line_of_symmetry():
    o = Blank(2); (x, y, w, h), (X, Y, _, _) = o.box(0), o.box(1); c, C = x + w / 2, X + w / 2
    return [['path', f'M{n(c)} 78C{n(c - 14)} 34 {n(c - 92)} 30 {n(c - 92)} 92C{n(c - 92)} 138 {n(c - 34)} 164 {n(c)} 196C{n(c + 34)} 164 {n(c + 92)} 138 {n(c + 92)} 92C{n(c + 92)} 30 {n(c + 14)} 34 {n(c)} 78z', 'r'], ['line', c, 18, c, 212, 'b'],
            ['path', f'M{n(C)} 38L{n(C + 58)} 194L{n(C - 58)} 194z', 'r'], ['line', C, 18, C, 212, 'b']]
P['g3-lines-of-symmetry.y'] = one_line_of_symmetry
P['g3-lines-of-symmetry.e'] = lambda: cells(o := Grid(15, 6), [(2, 2), (3, 3), (4, 3), (5, 2)]) + [['line', *o.at(4, 1), *o.at(4, 5), 'r']] + cells(o, [(10, 1), (10, 2), (10, 3), (11, 2)]) + [['line', *o.at(9, 2.5), *o.at(13, 2.5), 'r']]


P['g3-make-a-whole-with-tenths.y'] = lambda: [disc(*(o := Tens(1)).at(i), o.u * .36, 'r' if i < 6 else 'b') for i in range(10)]


def two_shapes():
    o = Grid(15, 6); return area(o, [(1, 1), (4, 1), (4, 2), (3, 2), (3, 3), (1, 3)]) + area(o, box(7, 1, 4, 2)) + [['t', *o.at(2, 3.6), 'A = 5', 'r', 26], ['t', *o.at(9, 3.6), 'B = 8', 'r', 26]]
P['g3-make-shapes.y'] = two_shapes
P['g3-make-shapes.e'] = lambda: area(o := Grid(15, 6), box(1, 2, 4, 1)) + area(o, [(6, 1), (7, 1), (7, 3), (8, 3), (8, 4), (6, 4)]) + area(o, [(10, 2), (13, 2), (13, 3), (12, 3), (12, 4), (11, 4), (11, 3), (10, 3)])


def jugs():
    o, M, k = '', [], .23                                                     # k: the height of 1 mL
    for i, v in enumerate((200, 300, 500)):
        x, b = 74 + 208 * i, 284; w = 104; Y = lambda q: b - q * k
        o += path(f'M{x + w} {n(Y(840))}h18q14 0 14 14v90q0 14 -14 14h-18', sw=4) + path(f'M{x} {n(Y(1090))}V{b}H{x + w}V{n(Y(1090))}', 'white', sw=4) + text(x - 8, Y(1130), 'mL', 22, anchor='end')
        o += ''.join(line(x, Y(q), x + (38 if q % 200 == 0 else 20), Y(q), sw=3 if q % 200 == 0 else 2.4) + (text(x - 8, Y(q), q, 22, anchor='end') if q % 200 == 0 else '') for q in range(100, 1001, 100))
        M += [['fill', x + 2, Y(v), w - 4, v * k - 2, 'b'], ['line', x + 2, Y(v), x + w - 2, Y(v), 'b'], ['t', x + w / 2, b + 26, f'{v} mL', 'r', 26]]
    return S(W, 326, o), M
P['g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l.e'] = jugs


def inch_ruler():
    u, x0, y = 144, 32, 84; o = rect(10, y, 620, 92, CARD, rx=6)
    for q in range(17): x = x0 + u * q / 4; o += line(x, y, x, y + (42 if q % 4 == 0 else 30 if q % 2 == 0 else 18), sw=3 if q % 4 == 0 else 2.4) + (text(x, y + 64, q // 4, 30) if q % 4 == 0 else '')
    return S(W, 190, o, text(x0 + u / 2, y + 64, 'inches', 22)), [['arrow', x0 + u * q / 4, y - 58, x0 + u * q / 4, y - 7, 'r'] for q in (9, 10, 11)]
P['g3-measure-to-the-half-and-quarter-inch.y'] = inch_ruler


def two_lengths():
    x, u = 150, 136; o = Blank(1); M = []
    for y, k, t, w in ((80, 2, 'A', '2 inches'), (178, 2.5, 'B', '2½ inches')): M += [['line', x, y, x + u * k, y, 'rb'[t == 'B']], ['line', x, y - 11, x, y + 11, 'k'], ['line', x + u * k, y - 11, x + u * k, y + 11, 'k'], ['t', x - 28, y, t, 'k', 30], ['t', x + u * k / 2, y - 26, w, 'k', 25]]
    return M
P['g3-measure-to-the-half-and-quarter-inch.e'] = two_lengths


def halfway_750():
    o = Line(0, 1000, 100, top=150); o.pad = 42; return o.svg(), span(o, 500, 1000, 2.4, 'g') + span(o, 600, 900, 1.4, 'b') + span(o, 700, 800, .4, 'r') + [['dot', o.at(750), o.Y, 'k'], ['t', o.at(750), o.Y - 20, 750, 'k', 22]]
P['g3-number-line-to-1000.y'] = halfway_750


def arrows_3000():
    o = Line(0, 10000, 1000, top=104); o.pad = 44; return o.svg(), sum((point(o.at(v), o.Y, f'{v:,}', c, 54) for v, c in ((2000, 'r'), (5000, 'r'), (6500, 'b'), (9500, 'b'))), [])
P['g3-number-line-to-10000.y'] = arrows_3000


def after_midpoint():
    s, at = nline(4, 5, 8, 80, (4, 5)); x = at(4.5)
    return S(W, 134, s, line(x, 58, x, 102, RED, 6), text(x, 34, 'midpoint', 26, RED, bold=True)), sum(([['dot', at(4 + q / 8), 80, 'b'], ['t', at(4 + q / 8), 118, f'{q}/8', 'b', 24]] for q in (5, 6, 7)), [])
P['g3-number-lines-with-mixed-numbers.y'] = after_midpoint


def fifths():
    o = Line(2, 3, 1, top=100); return o.svg(), [['line', o.at(2 + i / 5), o.Y - 13, o.at(2 + i / 5), o.Y + 13, 'b'] for i in range(1, 5)] + point(o.at(2.6), o.Y, '2 3/5', h=60)
P['g3-number-lines-with-mixed-numbers.e'] = fifths


def two_charts():
    ws = [82, 88, 136]; a, b = (Chart(['Ones', 'Tenths', 'Hundredths'], ws, x=x, h=150, size=22) for x in (2, 332)); k = dict(r=17)
    return S(W, 200, a.svg(), b.svg()), a.counters(0, 3, **k, per=1) + a.counters(2, 2, **k) + b.counters(0, 1, **k) + b.counters(2, 4, **k)
P['g3-partition-decimals.e'] = two_charts


def fourths():
    a, b = Two(4, 4, 58, 50), Two(4, 4, 58, 358); f = ''.join(rect(*o.at(0, 0), 232, 232, 'none', sw=4) for o in (a, b))
    M = cells(a, [(i, 0) for i in range(4)], 'r') + [['line', *a.at(0, j), *a.at(4, j), 'b'] for j in (1, 2, 3)]
    return S(W, 240, a.lines(), b.lines(), f), M + cells(b, [(0, 0), (1, 0), (0, 1), (1, 1)], 'r') + [['line', *b.at(2, 0), *b.at(2, 4), 'b'], ['line', *b.at(0, 2), *b.at(4, 2), 'b']]
P['g3-partition-shapes-into-equal-areas.y'] = fourths


def times_chart():
    w, h, x0, y0 = 57, 35, 6, 3; o, M = '', []
    for r in range(11):
        for c in range(11):
            x, y = x0 + w * c, y0 + h * r; head = r == 0 or c == 0; v = '×' if r == c == 0 else (r or 1) * (c or 1)
            o += rect(x, y, w, h, CARD if head else '#d5e8fa' if c in (2, 3) else 'white', sw=1.6) + text(x + w / 2, y + h / 2, v, 23, bold=head)
            if c in (2, 3) and r and r * c in (6, 12, 18): M.append(['oval', x + 5, y + 2, w - 10, h - 4, 'r'])
    return S(W, y0 + h * 11 + 3, o), M
P['g3-patterns-on-the-multiplication-table.e'] = times_chart


def measured(o, *shapes):
    """shapes on the grid, each side with its length"""
    return sum((area(o, p) + sides(o, p) for p in shapes), [])
P['g3-perimeter-of-a-rectangle.y'] = lambda: measured(Grid(16, 7), box(1, 2, 6, 2), box(10, 2, 5, 3))
P['g3-perimeter-of-rectilinear-shapes.y'] = lambda: measured(Grid(15, 6), [(1, 1), (3, 1), (3, 3), (6, 3), (6, 4), (1, 4)], [(10, 1), (11, 1), (11, 3), (14, 3), (14, 5), (10, 5)])


def pentagon():
    L = [6, 5, 7, 5.2, 6.8]; lo, hi = 3.6, 9                                  # a pentagon in a circle: find the circle where the 5 sides close
    for _ in range(60): R = (lo + hi) / 2; lo, hi = (R, hi) if sum(2 * math.asin(q / 2 / R) for q in L) > 2 * math.pi else (lo, R)
    k = 128 / R; a, p = math.pi * 1.27, []
    for q in L: p.append((320 + 128 * math.sin(a), 142 - 128 * math.cos(a))); a += 2 * math.asin(q / 2 / R)
    o, M = '', []
    for i, ((x, y), (X, Y)) in enumerate(zip(p, p[1:] + p[:1])):
        mx, my = (x + X) / 2, (y + Y) / 2; d = math.hypot(mx - 320, my - 142); u, v = (mx - 320) / d, (my - 142) / d
        o += text(mx + u * 44, my + v * 24, ['6 cm', '5 cm', '7 cm', '? cm', '? cm'][i], 26)
        if i > 2: M.append(['t', mx - u * 42, my - v * 22, ['4 cm', '8 cm'][i - 3], 'r', 27])
    return S(W, 290, poly(p, '#eaf2fb', sw=4), o), M
P['g3-perimeter-of-polygons.y'] = pentagon


def one_more_square():
    o = Grid(12, 5); L = lambda x: ''.join(rect(*o.at(i, j), o.u, o.u, '#a9cdf2') for i, j in ((x, 1), (x, 2), (x + 1, 2)))
    new = lambda x, y: [['paint', 'M' + 'L'.join(' '.join(map(n, o.at(*p))) for p in box(x, y, 1, 1)) + 'z', 'y']]
    return o.svg().replace('</svg>', L(2) + L(7) + '</svg>'), new(3, 1) + new(9, 2) + [['t', *o.at(3, 3.5), '8 cm', 'r', 28], ['t', *o.at(8.5, 3.5), '10 cm', 'r', 28]]
P['g3-perimeter-of-rectilinear-shapes.e'] = one_more_square


def a_and_b():
    o = Grid(16, 7); return measured(o, box(2, 2, 3, 2), box(8, 2, 5, 2)) + [['t', *o.at(3.5, 5.5), 'A = 10 cm', 'r', 25], ['t', *o.at(10.5, 5.5), 'B = 14 cm', 'r', 25]]
P['g3-perimeter-on-a-grid.y'] = a_and_b


def polygons():
    o = Blank(2); M = []
    reg = lambda x, y, r, k, a=0: 'M' + 'L'.join(f'{n(x + r * math.sin(a + 2 * math.pi * i / k))} {n(y - r * math.cos(a + 2 * math.pi * i / k))}' for i in range(k)) + 'z'
    for i, two in enumerate(((('triangle', 3, 66, 104), ('hexagon', 6, 60, 95)), (('quadrilateral', 4, 60, 95), ('pentagon', 5, 62, 99)))):
        x, y, w, h = o.box(i)
        for j, (t, k, r, cy) in enumerate(two):
            cx = x + w * (.27 + .49 * j)
            M += [['path', f'M{n(cx - 62)} {cy - 40}h108l18 84h-126z' if k == 4 else reg(cx, cy, r, k), 'rb'[j]], ['t', cx, 190, t, 'k', 22]]
    return M
P['g3-polygons.e'] = polygons


def notes_and_coins():
    o = Blank(2); M = []
    for i, coins in enumerate(((50,), (25, 25))):
        x, y, w, h = o.box(i)
        for j, v in enumerate((5, 1)): a = x + w / 2 - 134 + 140 * j; M += [['paint', f'M{n(a)} {y + 28}h128v70h-128z', 'og'[j]], ['t', a + 64, y + 63, f'QR {v}', 'k', 28]]
        for j, v in enumerate(coins): cx = x + w / 2 + 104 * (j - (len(coins) - 1) / 2); r = 43 if v == 50 else 42; M += [disc(cx, y + 160, r, 'y'), ['t', cx, y + 160, f'{v} dh', 'k', 22]]
    return M
P['g3-pounds-tens-ones-and-pence-us-dollars-cents.y'] = notes_and_coins


def turned_array():
    o = Blank(2); M = []
    for i, (r, c) in enumerate(((3, 4), (4, 3))):
        x, y, w, h = o.box(i); M += [disc(x + w / 2 + 42 * (b - (c - 1) / 2), y + 96 + 42 * (a - (r - 1) / 2), 15, 'rb'[i]) for a in range(r) for b in range(c)] + [['t', x + w / 2, y + 200, f'{r} × {c} = 12', 'k', 27]]
    return M
P['g3-properties-of-multiplication-commutative-identity-and-distributive.y'] = turned_array
P['g3-represent-numbers-to-1000.y'] = lambda: (S(W, 200, (o := Chart(['Hundreds', 'Tens', 'Ones'])).svg()), o.counters(0, 2) + o.counters(1, 1) + o.counters(2, 1))


def bar_500():
    k, y, h = 1.22, 78, 104; o, M, x = path(f'M15 {y - 10}q0 -16 16 -16H304q16 0 16 -14q0 14 16 14H609q16 0 16 16') + text(320, 18, 500, 30, bold=True), [], 15
    for v, t, f in ((200, 'Monday ?', '#d6e7f8'), (150, 'Tuesday ?', '#fbe3c8'), (150, '150 left', '#dcefd8')):
        o += rect(x, y, v * k, h, f) + text(x + v * k / 2, y + (h / 2 if v == 150 and 'left' in t else 34), t, 28)
        if '?' in t: M.append(['t', x + v * k / 2, y + 74, v, 'r', 32])
        x += v * k
    return S(W, y + h + 6, o), M
P['g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models.y'] = bar_500


def bars(k, rows, h=74):
    """2 bars of k equal parts, one under the other; rows: (how many shaded, how many of them crossed out)"""
    U = 624 / k; o, M = '', []
    for i, (s, x) in enumerate(rows):
        y = 4 + (h + 26) * i; o += ''.join(rect(8 + U * j, y, U, h) for j in range(k)); M += [['fill', 8 + U * j, y, U, h, 'b'] for j in range(s)] + [['x', 8 + U * j + 14, y + 12, U - 28, h - 24] for j in range(s - x, s)]
    return S(W, 2 * h + 34, o), M
P['g3-subtract-two-fractions.y'] = lambda: bars(8, [(7, 4), (5, 2)])
P['g3-tenths-as-decimals.y'] = lambda: bars(10, [(7, 0), (8, 0)])
P['g3-tenths-as-fractions.e'] = lambda: (S(W, 70, *[circ(35.5 + 63.2 * i, 35, 28, sw=3) for i in range(10)]), [disc(35.5 + 63.2 * i, 35, 28, 'rrrrrbbbgg'[i]) for i in range(10)])


def three_tenths_apart():
    s, at = nline(4, 5, 10, 104, (4, 5)); return S(W, 158, s), sum((point(at(v), 104, v, c, 54) for v, c in ((4.2, 'r'), (4.5, 'r'), (4.6, 'b'), (4.9, 'b'))), [])
P['g3-tenths-on-a-number-line.y'] = three_tenths_apart


def four_moves():
    o = ax(8, 6); M = pt(o, 3, 4, c='k')
    for x, y, dx, dy in ((5, 4, 46, 0), (1, 4, 0, -26), (3, 6, 46, 0), (3, 2, 46, 0)): M += go(o, (3, 4), (x, y)) + pt(o, x, y, f'({x}, {y})', 'r', dx, dy)
    return o.svg(), M
P['g3-translate-on-a-grid.y'] = four_moves


def three_starts():
    o = ax(8, 6); M = pt(o, 7, 5, '(7, 5)', 'k')
    for x, y, c, dx, dy in ((4, 3, 'r', 6, 26), (6, 1, 'b', 46, 0), (2, 4, 'g', 0, -26)): M += go(o, (x, y), (7, 5), c) + pt(o, x, y, f'({x}, {y})', c, dx, dy)
    return o.svg(), M
P['g3-translate-on-a-grid.e'] = three_starts


def compass():
    x, y, r = 320, 160, 108; o = line(x - r, y, x + r, y, sw=4) + line(x, y, x, y + r, sw=4) + line(x, y, x, y - r + 20, BLUE, 9) + poly([(x, y - r - 6), (x - 16, y - r + 24), (x + 16, y - r + 24)], BLUE, BLUE) + circ(x, y, 8, INK)
    for t, a, b in (('N', 0, -1), ('E', 1, 0), ('S', 0, 1), ('W', -1, 0)): o += text(x + a * (r + 26), y + b * (r + 30), t, 32, bold=True)
    return S(W, 320, o), turn(x, y, 76, 8, 86, 'r') + turn(x, y, 76, 94, 174, 'g') + [['t', x + 150, y - 78, 'quarter turn', 'r', 25], ['t', x + 150, y + 78, 'quarter turn', 'g', 25]]
P['g3-understand-angles-as-turns.y'] = compass


def four_sixths():
    x, y, w, h = Blank(1).box(0); u = 68; a = x + w / 2 - 3 * u; return [['paint', f'M{n(a + u * i)} {y + 78}h{u}v88h{-u}z', 'b'] for i in range(4)] + [['path', f'M{n(a)} {y + 78}h{6 * u}v88h{-6 * u}z' + ''.join(f'M{n(a + u * i)} {y + 78}v88' for i in range(1, 6)), 'k']]
P['g3-understand-the-numerators-of-non-unit-fractions.e'] = four_sixths


def longer_or_greater():
    o = Grid(15, 6); return area(o, box(1, 2, 6, 1)) + area(o, box(9, 1, 4, 2)) + [['t', *o.at(4, 3.6), 'A = 6', 'r', 26], ['t', *o.at(11, 3.6), 'B = 8', 'r', 26]]
P['g3-what-is-area.e'] = longer_or_greater
