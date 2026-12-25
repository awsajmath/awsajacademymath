"""Grade 1, first half: the pictures and marks of data/g1-a.json (see ../lc_draw.py)"""
from lc_draw import *
P = {}
WATER = '#9fd0f2'


# ---------- marks ----------
def paint(x, y, w, h, c): return ['paint', f'M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z', c]
def pts_d(pts, close=True): return 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in pts) + ('z' if close else '')
def reg(k, cx, cy, r, turn=0): return [(cx + r * math.sin(2 * math.pi * i / k + turn), cy - r * math.cos(2 * math.pi * i / k + turn)) for i in range(k)]
def shape(pts, c): return ['paint', pts_d(pts), c]
def cells(x, y, u, cols, rows, c): return ['paint', ''.join(f'M{n(x + u * i)} {n(y + u * j)}h{n(u)}v{n(u)}h{n(-u)}z' for i in range(cols) for j in range(rows)), c]
def arrow_pts(cx, cy, d, s=1):
    """a wide arrow in the middle of cx, cy that points d: u r d l"""
    A = [(0, -48), (34, -8), (14, -8), (14, 48), (-14, 48), (-14, -8), (-34, -8)]; f = {'u': lambda x, y: (x, y), 'r': lambda x, y: (-y, x), 'd': lambda x, y: (-x, -y), 'l': lambda x, y: (y, -x)}[d]
    return [(cx + s * f(x, y)[0], cy + s * f(x, y)[1]) for x, y in A]
def coin(x, y, v, r=36): return [disc(x, y, r, 'y'), ['t', x, y, f'{v} dh', 'k', 24]]


# ---------- pictures ----------
def inner(o): return re.sub(r'^<svg[^>]*>|</svg>$', '', o.svg())
def down_by(o, dy): return f'<g transform="translate(0 {n(dy)})">{inner(o)}</g>'
def named(names, h=190, w=300):
    """empty boxes side by side with a letter over each: (picture, [box])"""
    k = len(names); g = (W - 6 - w * k) / max(1, k - 1); B = [(3 + (w + g) * i, 40, w, h) for i in range(k)]
    return S(W, h + 44, *[rect(*b, rx=14) + text(b[0] + w / 2, 19, t, 30, bold=True) for b, t in zip(B, names)]), B
def things(row, y=0, u=128):
    """solid shapes in a row with their letters: row [(kind, color)]"""
    import lessons
    from defs._g1_shapes import solid
    o = []
    for i, (k, c) in enumerate(row):
        s = solid(k, size=100, color=c, hidden=True); a, b = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups()); f = min(122 / a, 128 / b)
        o.append(put(s, u * i + (u - a * f) / 2, y + 132 - b * f, w=a * f)); o.append(text(u * (i + .5), y + 152, 'ABCDE'[i], 30, bold=True))
    return o
def squares(k, s, gap): x0 = (W - s * k - gap * (k - 1)) / 2; return [(x0 + i * (s + gap), 4) for i in range(k)]
def blocks(cats):
    """an empty block diagram, 0 to 10: (picture, shade(i, k, c))"""
    u, bw = 30, 130; x0 = (W - bw * len(cats)) / 2 + 20; y0 = 16 + 10 * u
    o = [rect(x0 + bw * i, y0 - u * (j + 1), bw, u, sw=1.8, stroke='#777') for i in range(len(cats)) for j in range(10)]
    o += [line(x0, 16, x0, y0), line(x0, y0, x0 + bw * len(cats), y0)] + [text(x0 - 12, y0 - u * j, j, 23, anchor='end') for j in range(11)]
    o += [text(x0 + bw * (i + .5), y0 + 24, c, 28, bold=True) for i, c in enumerate(cats)]
    return S(W, y0 + 46, *o), lambda i, k, c: [paint(x0 + bw * i, y0 - u * (j + 1), bw, u, c) for j in range(k)]
def graph(names, key, given=()):
    """a picture graph with 8 spaces in each row: (picture, circles(row, how many))"""
    x0, u, h = 112, 65, 62; at = lambda r, j: (x0 + u * (j + .5), 3 + h * (r + .5)); o = []
    for r, t in enumerate(names): o += [rect(3, 3 + h * r, x0 - 3, h), text((x0 + 3) / 2, 3 + h * (r + .5), t, 28)] + [rect(x0 + u * j, 3 + h * r, u, h, sw=1.8, stroke='#777') for j in range(8)] + [rect(x0, 3 + h * r, u * 8, h, 'none')]
    o += [circ(*at(r, j), 22, '#f28c28') for r, k in given for j in range(k)]; y = 3 + h * len(names) + 34
    return S(W, y + 28, *o, text(200, y, 'Key:', 28, bold=True), circ(262, y, 20, '#f28c28'), text(292, y, key, 28, anchor='start')), lambda r, k: [disc(*at(r, j), 22, 'o') for j in range(k)]
def beaker(x, w, h, name, y0=44):
    """the beaker of the lesson: 0 to 100 mL, a line every 10, a number every 20. (parts, fill(v))"""
    bot = y0 + h; Y = lambda v: bot - (h - 22) * v / 100
    o = [path(f'M{x - 9} {y0 - 7}L{x} {y0 + 5}V{bot}H{x + w}V{y0}', sw=4)] + [line(x, Y(v), x + 38, Y(v)) for v in range(10, 101, 10)]
    o += [text(x - 10, Y(v), v, 24, anchor='end') for v in range(0, 101, 20)] + [text(x + w - 26, bot - 18, 'mL', 24, '#555'), text(x + w / 2, 18, name, 30, bold=True)]
    return o, lambda v: [['fill', x, Y(v), w, bot - Y(v), 'b'], ['line', x + 2, Y(v), x + w - 2, Y(v), 'b']]
def squares_grid(c, r, u):
    x0 = (W - c * u) / 2; A = lambda i, j: (x0 + u * (i + .5), 4 + u * (j + .5))
    return [line(x0 + u * i, 4, x0 + u * i, 4 + u * r, '#8a93a0', 2) for i in range(c + 1)] + [line(x0, 4 + u * j, x0 + u * c, 4 + u * j, '#8a93a0', 2) for j in range(r + 1)], A
def star(x, y, r): return poly([(x + (r if i % 2 == 0 else r * .42) * math.sin(math.pi * i / 5), y - (r if i % 2 == 0 else r * .42) * math.cos(math.pi * i / 5)) for i in range(10)], '#f2c300', sw=2.5)
def token(x, y, r=26): return circ(x, y, r, '#d62828') + poly(arrow_pts(x, y, 'u', r / 26 * .4), 'white', sw=1.5)
def house(x, y, s=1): return rect(x - 20 * s, y - 4 * s, 40 * s, 28 * s, '#f6d9a0', sw=2.5) + poly([(x - 27 * s, y - 4 * s), (x, y - 27 * s), (x + 27 * s, y - 4 * s)], '#d62828', sw=2.5) + rect(x - 6 * s, y + 8 * s, 12 * s, 16 * s, '#7a4a21', sw=2)
def route(pts, c, off=0, a=30, b=0):
    """a route through the middles of squares: starts `a` from the first, stops `b` before the last, with an arrow head"""
    q = [(x + off, y + off) for x, y in pts]; u = lambda p, r: ((r[0] - p[0]) / math.dist(p, r), (r[1] - p[1]) / math.dist(p, r))
    e = u(q[0], q[1]); q[0] = (q[0][0] + e[0] * a, q[0][1] + e[1] * a); e = u(q[-2], q[-1]); q[-1] = (q[-1][0] - e[0] * b, q[-1][1] - e[1] * b); x, y = q[-1]
    return [['path', pts_d(q, False) + f'M{n(x - 14 * e[0] - 10 * e[1])} {n(y - 14 * e[1] - 10 * e[0])}L{n(x)} {n(y)}L{n(x - 14 * e[0] + 10 * e[1])} {n(y - 14 * e[1] + 10 * e[0])}', c]]
def two_lines(lo, hi, m1, m2):
    """the number line twice, one under the other, for 2 ways"""
    o = Line(lo, hi, 1, top=74); return S(W, 2 * o.h, inner(o), down_by(o, o.h)), m1(o) + down(m2(o), o.h)


# ---------- number lines ----------
P['g1-10s-and-1s-on-the-number-line-to-100.y'] = lambda: (lambda o: o.arrow(70, 'b') + [m for v in (67, 68, 69, 71, 72, 73) for m in o.dot(v)])(Line(60, 80, 1))
P['g1-10s-on-the-number-line-to-100.y'] = lambda: (lambda o: o.arrow(20) + o.arrow(50) + o.arrow(60, 'b') + o.arrow(90, 'b'))(Line(0, 100, 10))
P['g1-10s-on-the-number-line-to-100.e'] = lambda: (lambda o: [m for v in (50, 60, 70, 80) for m in o.arrow(v)])(Line(0, 100, 10))
P['g1-add-across-a-10.e'] = lambda: two_lines(22, 34, lambda o: o.jump(27, 30, '+3') + o.jump(30, 32, '+2'), lambda o: o.jump(24, 30, '+6', 'b') + o.jump(30, 32, '+2', 'b'))
P['g1-count-on-to-120.e'] = lambda: two_lines(90, 110, lambda o: o.jump(98, 103, '5'), lambda o: o.jump(95, 103, '8', 'b'))
P['g1-compare-lengths-and-heights.y'] = lambda: (lambda o: [m for v in (9, 10, 11) for m in o.dot(v)])(Line(0, 15, 1))
P['g1-count-in-2s-5s-and-10s.y'] = lambda: (lambda o: [m for v in range(0, 30, 5) for m in o.jump(v, v + 5)] + [m for v in (10, 20, 30) for m in o.ring(v, 'b', 35)])(Line(0, 30, 1))


def zoom():
    a, b = Line(0, 100, 10, top=30), Line(60, 70, 1, [60, 70], top=54); dy = 128
    return S(W, dy + b.h, inner(a), line(a.at(60), 96, b.at(60), dy + 34, '#777', 2.5, '8 7'), line(a.at(70), 96, b.at(70), dy + 34, '#777', 2.5, '8 7'), down_by(b, dy)), \
        a.part(66, 69) + down([m for v in (66, 67, 68, 69) for m in b.dot(v) + [['t', b.at(v), b.Y + 36, str(v), 'r', 26]]], dy)
P['g1-estimate-numbers-on-a-number-line.y'] = zoom


# ---------- draw in empty boxes ----------
P['g1-add-equal-groups.y'] = lambda: (lambda o: o.groups(0, 2, 6) + o.groups(1, 3, 4))(Blank(2))
P['g1-compare-lengths-and-heights.e'] = lambda: [['line', 140, 90, 140 + 40 * 9, 90, 'r'], ['line', 140, 190, 140 + 40 * 7, 190, 'b'], ['t', 116, 90, 'A', 'r', 30], ['t', 116, 190, 'B', 'b', 30], ['t', 320, 56, '9 cm', 'r', 28], ['t', 280, 156, '7 cm', 'b', 28]]
P['g1-count-money-pounds-and-pence.e'] = lambda: [m for i, v in enumerate((5, 1)) for m in [paint(112 + 146 * i, 90, 130, 70, 'g'), ['t', 177 + 146 * i, 125, f'QR {v}', 'k', 30]]] + coin(464, 125, 25, 44)


def bags():
    M = []
    for i in range(3): x = 104 + 122 * i; M += [['oval', x, 14, 112, 222, 'b']] + [disc(x + 38 + 36 * (j % 2), 57 + 34 * (j // 2), 12) for j in range(10)]
    return M + [disc(500, 57 + 44 * j, 12) for j in range(4)]
P['g1-count-objects-to-100-by-making-10s.y'] = bags


def sides(a, b, word=None, r=74):
    o = Blank(2); M = []
    for i, k in enumerate((a, b)):
        x, y, w, h = o.box(i); q = reg(k, x + w / 2, y + 92 + (14 if k == 3 else 0), r, math.pi / k if k % 2 == 0 else 0); M.append(shape(q, 'yb'[i]))
        if word == 'vertices': M += [['dot', *p, 'r'] for p in q]
        M.append(['t', x + w / 2, y + h - 24, f'{k} {word}', 'k', 28])
    return M
P['g1-count-sides-on-2d-shapes.y'] = lambda: sides(3, 5, 'sides')
P['g1-count-vertices-on-2d-shapes.e'] = lambda: sides(4, 6, 'vertices')
P['g1-compose-and-recompose-shapes.y'] = lambda: (lambda o: [m for q in ((1, 2), (2, 2), (3, 2), (4, 2)) for m in o.rect(*q, 1, 1)] + [m for q in ((7, 2), (8, 2), (7, 3), (8, 3)) for m in o.rect(*q, 1, 1, 'b')])(Grid(12, 6))
P['g1-draw-2d-shapes.e'] = lambda: (lambda o: o.shape([(2, 0), (4, 2), (2, 5), (0, 2)]) + o.shape([(7, 1), (9, 1), (11, 4), (5, 4)], 'b'))(Dots(12, 6))
P['g1-hours-in-a-day.e'] = lambda: Clock(1).hands(0, 8, 0)


# ---------- graphs ----------
def bd(cats, vals, cols): s, f = blocks(cats); return s, [m for i, (k, c) in enumerate(zip(vals, cols)) for m in f(i, k, c)]
P['g1-block-diagrams.y'] = lambda: bd(['cat', 'dog'], (3, 5), 'ob')
P['g1-block-diagrams.e'] = lambda: bd(['red', 'blue', 'green'], (5, 3, 2), 'rbg')
P['g1-draw-pictograms-1-1.y'] = lambda: (lambda g: (g[0], g[1](0, 5) + g[1](1, 3)))(graph(['blue', 'red'], '= 1 vote'))
P['g1-draw-pictograms-1-1.e'] = lambda: (lambda g: (g[0], g[1](1, 6) + g[1](2, 3)))(graph(['cats', 'dogs', 'birds'], '= 1 animal', [(0, 4)]))


# ---------- compare ----------
P['g1-compare-amounts-of-money.e'] = lambda: (lambda s, B: (s, [m for i in range(3) for m in coin(B[0][0] + 150 + 92 * (i - 1), 135, 5, 38)] + coin(B[1][0] + 150, 135, 25, 48)))(*named('AB'))
def rods(x, y, t, o, u=16): return [cells(x + 28 * i, y, u, 1, 10, 'b') for i in range(t)] + [cells(x + 28 * t + 18 + 26 * (i % 3), y + 160 - u - 26 * (i // 3), u, 1, 1, 'y') for i in range(o)]
P['g1-compare-objects.y'] = lambda: (lambda s, B: (s, rods(B[0][0] + 90, 55, 3, 1) + rods(B[1][0] + 96, 55, 1, 7)))(*named('AB'))


def belt():
    x, y = 40, 200; o = [line(x, 6, x, 268, '#777', 3, '9 8'), text(320, 20, 'string', 24), line(x, 48, 600, 48, '#d62828', 7), rect(x, 86, 187, 74, '#2f6fd1', rx=4), line(x + 16, 88, x + 16, 158, 'white', 3), text(x + 100, 123, 'book', 28, 'white', True)]
    return S(W, 274, *o), [paint(x, y, 373, 40, 'o'), ['path', f'M{x + 26} {y - 7}h32v54h-32z', 'k']] + [['path', f'M{x + 373 - 34 * i} {y + 20}h.1', 'k'] for i in range(1, 5)]
P['g1-compare-lengths-with-a-string.y'] = belt
P['g1-compare-lengths-with-a-string.e'] = lambda: (S(W, 300, line(70, 150, 570, 150, '#999', 16), line(70, 150, 570, 150, '#f2c300', 6), text(320, 122, 'string', 24), circ(70, 150, 11, INK), circ(570, 150, 11, INK), text(46, 184, 'start', 26, bold=True), text(596, 184, 'end', 26, bold=True)),
    [['path', 'M70 138C110 -8 530 -8 570 138', 'r'], ['path', 'M82 160L230 264L410 264L558 160', 'b']])


def scale():
    """a balance, the left side down; the pans stand on the ends of the beam"""
    cx, cy, off, d = 320, 170, 200, 32; o = [poly([(cx - 46, 272), (cx + 46, 272), (cx + 12, cy), (cx - 12, cy)], '#9aa3ad'), line(cx - off, cy + d, cx + off, cy - d, INK, 8), circ(cx, cy, 11, INK)]
    for x, y in ((cx - off, cy + d), (cx + off, cy - d)): o.append(path(f'M{x - 105} {y - 26}H{x + 105}Q{x} {y + 26} {x - 105} {y - 26}z', '#c9ccd1'))
    x, y = cx - off, cy + d - 26; X, Y = cx + off, cy - d - 26
    return S(W, 278, *o), [['paint', f'M{x - 74} {y - 54}a74 54 0 1 0 148 0a74 54 0 1 0 -148 0z', 'g'], ['path', f'M{x} {y - 104}V{y - 4}M{x - 34} {y - 97}Q{x - 50} {y - 54} {x - 34} {y - 11}M{x + 34} {y - 97}Q{x + 50} {y - 54} {x + 34} {y - 11}', 'k'],
        ['path', f'M{X - 4} {Y - 12}H{X + 74}', 'k'], ['paint', f'M{X - 74} {Y - 14}a36 13 0 1 0 72 0a36 13 0 1 0 -72 0z', 'y'], ['t', x, 256, 'melon', 'k', 28], ['t', X, 200, 'spoon', 'k', 28]]
P['g1-compare-mass.e'] = scale


def glasses():
    w, h, y = 120, 190, 10; X = [70 + 190 * i for i in range(3)]; b = y + h
    f = lambda i, v: [['fill', X[i], b - h * v, w, h * v, 'b'], ['line', X[i] + 2, b - h * v, X[i] + w - 2, b - h * v, 'b']]
    return S(W, 246, rect(X[0], b - h / 2, w, h / 2, WATER, 'none', 0), line(X[0], b - h / 2, X[0] + w, b - h / 2, '#2f7fc0'), *[path(f'M{x} {y}V{b}H{x + w}V{y}', sw=4) + text(x + w / 2, 224, t, 30, bold=True) for x, t in zip(X, 'ABC')]), f(1, .85) + f(2, .2)
P['g1-compare-volume-and-capacity.y'] = glasses


def holds():
    b = 236; cup = path(f'M108 {b - 46}q34 0 30 18q-4 16 -34 14', sw=4) + poly([(46, b - 62), (112, b - 62), (104, b), (54, b)], '#cfe6f7')
    pail = path(f'M414 60Q510 -50 606 60', sw=4) + poly([(404, 58), (616, 58), (586, b), (434, b)], '#d9dee5', sw=4); x = 262
    return S(W, 276, line(8, b, 632, b, '#777', 3), cup, pail, text(79, 258, 'cup', 26), text(510, 258, 'bucket', 26)), [
        ['paint', f'M{x - 32} {b}V{b - 92}Q{x - 32} {b - 116} {x - 13} {b - 122}V{b - 140}h26V{b - 122}Q{x + 32} {b - 116} {x + 32} {b - 92}V{b}z', 'b'], paint(x - 17, b - 154, 34, 14, 'r'), ['t', x, 258, 'bottle', 'k', 26]]
P['g1-compare-volume-and-capacity.e'] = holds


def jars():
    a, f = beaker(84, 190, 240, 'A'); b, g = beaker(410, 190, 240, 'B'); return S(W, 300, *a, *b), f(50) + g(20)
P['g1-four-operations-with-volume-and-capacity.y'] = jars


# ---------- shapes and parts ----------
def cut(k, s, gap, lines): X = squares(k, s, gap); return S(W, s + 8, *[rect(x, y, s, s, sw=4) for x, y in X]), [['line', X[i][0] + s * a, 4 + s * b, X[i][0] + s * c, 4 + s * d, 'r'] for i, a, b, c, d in lines]
P['g1-compose-and-recompose-shapes.e'] = lambda: cut(2, 220, 90, [(0, 0, 0, 1, 1), (0, 0, 1, 1, 0), (1, 0, .5, 1, .5), (1, .5, 0, .5, 1)])
P['g1-equal-and-unequal-parts.e'] = lambda: cut(3, 190, 28, [(0, .5, 0, .5, 1), (1, 0, .5, 1, .5), (2, 0, 1, 1, 0)])
P['g1-count-edges-on-3d-shapes.y'] = lambda: (S(W, 176, *things([('cube', 'blue'), ('pyramid', 'orange'), ('prism', 'green'), ('cuboid', 'purple'), ('sphere', 'yellow')])), [['ring', 128 * i + 2, 4, 124, 168, 'r'] for i in (0, 2, 3)])
P['g1-count-faces-on-3d-shapes.y'] = lambda: (S(W, 250, *things([('cube', 'blue'), ('pyramid', 'orange'), ('cylinder', 'purple'), ('prism', 'green'), ('tetra', 'yellow')]), *[rect(128 * i + 34, 184, 60, 60, rx=6) for i in range(5)]),
    [m for i, k in ((1, 5), (3, 5), (4, 4)) for m in [['ring', 128 * i + 2, 4, 124, 168, 'r'], ['t', 128 * i + 64, 214, str(k), 'r', 36]]])
P['g1-count-in-fractions-up-to-a-whole.y'] = lambda: (S(W, 116, *[rect(20 + 120 * i, 8, 120, 100, sw=4) for i in range(5)]), [paint(20 + 120 * i, 8, 120, 100, 'r') for i in range(2)])


def halves():
    u = 72; X = (14, 338); return S(W, 152, *[rect(x + u * i, 4 + u * j, u, u) for x in X for i in range(4) for j in range(2)]), [cells(X[0], 4, u, 4, 1, 'r'), cells(X[1], 4, u, 2, 2, 'b')]
P['g1-find-a-half.e'] = halves


# ---------- moves and turns ----------
def move():
    g, A = squares_grid(6, 4, 74); a, b = A(1, 3), A(3, 2)
    return S(W, 304, *g, circ(*a, 24, '#d62828'), star(*b, 27)), route([a, A(3, 3), b], 'r', b=30) + route([a, A(1, 2), b], 'b', b=32)
P['g1-describe-movement.y'] = move


def stops(): g, A = squares_grid(7, 7, 54); return S(W, 386, *g, circ(*A(3, 3), 19, '#d62828')), [disc(*A(*q), 13, 'b') for q in ((1, 3), (5, 3), (3, 1), (3, 5))]
P['g1-describe-movement.e'] = stops


def home():
    g, A = squares_grid(5, 4, 76); a, b = A(0, 3), A(2, 1)
    return S(W, 312, *g, token(*a, 28), house(*b)), route([a, A(0, 1), b], 'r', a=32, b=34) + route([a, A(2, 3), b], 'b', a=32, b=34)
P['g1-describe-movement-and-turns.y'] = home
P['g1-describe-movement-and-turns.e'] = lambda: (lambda g, A: (S(W, 338, *g, token(*A(4, 4), 26)), route([A(4, 4), A(4, 2), A(7, 2)], 'r', a=30)))(*squares_grid(9, 5, 66))
P['g1-describe-turns.e'] = lambda: (S(W, 216, *[text(x + 88, 18, t, 28, bold=True) for x, t in ((8, 'Before'), (244, 'After'), (456, 'After'))], poly(arrow_pts(96, 124, 'u', 1.4), '#2f6fd1'), *[rect(x, 38, 172, 172, rx=12) for x in (246, 458)]),
    [shape(arrow_pts(332, 124, 'r', 1.4), 'r'), shape(arrow_pts(544, 124, 'l', 1.4), 'r')])
