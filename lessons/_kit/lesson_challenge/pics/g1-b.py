"""Grade 1, second half: the pictures and marks of data/g1-b.json (see ../lc_draw.py)"""
from lc_draw import *
P = {}


def tower(x, y, k, u=34, fill='white'): return ''.join(rect(x, y + u * i, u, u, fill) for i in range(k))
def paint(x, y, w, h, c): return ['paint', f'M{x} {y}h{w}v{h}h{-w}z', c]
def face(x, y, r=17, c='#ffd94d'): return circ(x, y, r, c) + circ(x - r * .35, y - r * .25, r * .1, INK) + circ(x + r * .35, y - r * .25, r * .1, INK) + path(f'M{x - r * .5} {y + r * .2}Q{x} {y + r * .8} {x + r * .5} {y + r * .2}', sw=2.2)


def picto(rows, key, icon=face, w=110, show=True, h=52):
    """a pictogram: rows [(name, how many)], the key under it"""
    o = []
    for i, (t, k) in enumerate(rows): o += [rect(3, 3 + h * i, w, h), rect(3 + w, 3 + h * i, W - 6 - w, h), text(3 + w / 2, 3 + h * (i + .5), t, 24)] + [icon(w + 38 + 50 * j, 3 + h * (i + .5)) for j in range(k if show else 0)]
    y = h * len(rows) + 32; return S(W, y + 24, *o, text(190, y, 'Key:', 24, bold=True), icon(250, y), text(280, y, key, 24, anchor='start'))


P['g1-interpret-pictograms-1-1.y'] = lambda: (picto([('yellow', 6), ('green', 1), ('blue', 2), ('purple', 5)], '= 1 child'),
    [['ring', 118, 7, 325, 44, 'r'], ['ring', 118, 59, 62, 44, 'r'], ['ring', 118, 111, 125, 44, 'b'], ['ring', 118, 163, 270, 44, 'b']])
P['g1-introduction-to-parts-and-whole.y'] = lambda: (S(W, 280, tower(200, 4, 8), tower(406, 4, 8)),
    [paint(200, 4 + 34 * i, 34, 34, 'r' if i < 5 else 'b') for i in range(8)] + [paint(406, 4 + 34 * i, 34, 34, 'r' if i < 6 else 'b') for i in range(8)])
P['g1-introduction-to-parts-and-whole.e'] = lambda: [['paint', 'M302 235V160h36v75z', 'o'], ['paint', 'M320 170C230 185 215 105 270 95C265 30 375 30 370 95C425 105 410 185 320 170z', 'g'], ['line', 320, 170, 288, 128, 'k'], ['line', 320, 160, 352, 122, 'k']]



# ---------- helpers ----------
def cells(x, y, u, cols, rows, c): return ['paint', ''.join(f'M{n(x + u * i)} {n(y + u * j)}h{n(u)}v{n(u)}h{n(-u)}z' for i in range(cols) for j in range(rows)), c]
def pts_d(pts, close=True): return 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in pts) + ('z' if close else '')
def reg(k, cx, cy, r, turn=0): return [(cx + r * math.sin(2 * math.pi * i / k + turn), cy - r * math.cos(2 * math.pi * i / k + turn)) for i in range(k)]
def shape(pts, c): return ['paint', pts_d(pts), c]
def frame(x, y, w, h): return ['path', f'M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z', 'k']
def inner(o): return re.sub(r'^<svg[^>]*>|</svg>$', '', o.svg())
def arrow_pts(cx, cy, d, s=1):
    """a wide arrow in the middle of cx, cy that points d: u r d l"""
    A = [(0, -48), (34, -8), (14, -8), (14, 48), (-14, 48), (-14, -8), (-34, -8)]; f = {'u': lambda x, y: (x, y), 'r': lambda x, y: (-y, x), 'd': lambda x, y: (-x, -y), 'l': lambda x, y: (y, -x)}[d]
    return [(cx + s * f(x, y)[0], cy + s * f(x, y)[1]) for x, y in A]
def thing(name, x, y, s):
    import lessons
    from defs._pk_a import pkpic
    return pkpic(name, x, y, s)
def solids(row, u=128):
    """solid shapes standing on one line: row [(kind, color)]"""
    import lessons
    from defs._g1_shapes import solid
    o = []
    for i, (k, c) in enumerate(row):
        s = solid(k, size=100, color=c, hidden=True); a, b = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups()); f = min(122 / a, 128 / b); o.append(put(s, u * i + (u - a * f) / 2, 132 - b * f, w=a * f))
    return o
def squares(k, s, gap): x0 = (W - s * k - gap * (k - 1)) / 2; return [(x0 + i * (s + gap), 4) for i in range(k)]
def face_mark(x, y, r=17): return [disc(x, y, r, 'y'), ['path', f'M{n(x - r * .35)} {n(y - r * .25)}h.1M{n(x + r * .35)} {n(y - r * .25)}h.1M{n(x - r * .5)} {n(y + r * .22)}Q{n(x)} {n(y + r * .85)} {n(x + r * .5)} {n(y + r * .22)}', 'k']]
def beaker(x, w, h, name, top=100, step=10, every=20, unit='', corner='mL', y0=44, zero=True, pail=False):
    """the measuring picture of the lesson: a line at every `step`, a number at every `every`. (parts, fill(v), Y(v))"""
    bot = y0 + h; Y = lambda v: bot - (h - 22) * v / top
    o = [path(f'M{x - 4} {y0 - 8}Q{x + w / 2} {y0 - 84} {x + w + 4} {y0 - 8}', sw=4) + rect(x - 9, y0 - 8, w + 18, 14, '#c9d3de', rx=4) if pail else '', path(f'M{x - (0 if pail else 9)} {y0 - (0 if pail else 7)}L{x} {y0 + 5}V{bot}H{x + w}V{y0}', sw=4)] + [line(x, Y(v), x + 38, Y(v)) for v in range(step, top + 1, step)]
    o += [text(x - 10, Y(v), f'{v}{unit}', 24, anchor='end') for v in range(0 if zero else every, top + 1, every)] + [text(x + w - 26, bot - 18, corner, 24, '#555'), text(x + w / 2, bot + 24 if pail else 18, name, 30, bold=True)]
    return o, lambda v: [['fill', x, Y(v), w, bot - Y(v), 'b'], ['line', x + 2, Y(v), x + w - 2, Y(v), 'b']], Y
def table(heads, rows, w=230, h=52):
    """a 2-column table: (parts, height, place(row) of the 2nd column)"""
    x = W / 2 - w; o = [rect(x + w * i, 3, w, h, '#dcebfa') + text(x + w * (i + .5), 3 + h / 2, t, 28, bold=True) for i, t in enumerate(heads)]
    for r, (a, b) in enumerate(rows): y = 3 + h * (r + 1); o += [rect(x, y, w, h), rect(x + w, y, w, h), text(x + w / 2, y + h / 2, a, 28), text(x + 1.5 * w, y + h / 2, b, 30)]
    return o, h * (len(rows) + 1) + 6, lambda r: (x + 1.5 * w, 3 + h * (r + 1.5))
def clock_words(k, words):
    """clocks with no hands and a word under each"""
    c = Clock(k); return S(W, c.h + 40, inner(c), *[text(c.mid(i)[0], c.h + 18, t, 30, bold=True) for i, t in enumerate(words)]), c
def rods(x, y, k, u=16): return [cells(x + 28 * i, y, u, 1, 10, 'b') for i in range(k)]


# ---------- pictograms, tables, tally ----------
P['g1-interpret-pictograms-1-1.e'] = lambda: (picto([('red', 0), ('blue', 0)], '= 1 child', h=60), [m for r, k in enumerate((5, 3)) for j in range(k) for m in face_mark(151 + 50 * j, 33 + 60 * r, 21)])


def faces10():
    h, r = 58, 22; o = []; V = [('football', 3), ('tennis', 2), ('golf', 1.5), ('rugby', 2.5)]
    half = lambda x, y: path(f'M{x} {y - r}A{r} {r} 0 0 0 {x} {y + r}z', '#ffd94d', sw=2.5) + circ(x - r * .35, y - r * .25, r * .1, INK) + path(f'M{x - r * .5} {y + r * .2}Q{x - r * .28} {y + r * .5} {x} {y + r * .5}', sw=2.2)
    for i, (t, k) in enumerate(V):
        y = 3 + h * i; m = y + h / 2; o += [rect(60, y, 170, h), rect(230, y, 350, h), text(145, m, t, 28)] + [face(272 + 62 * j, m, r) for j in range(int(k))] + ([half(272 + 62 * int(k), m)] if k % 1 else [])
    y = 3 + h * 4 + 36; o += [text(90, y, 'Key:', 28, bold=True), face(162, y, r), text(194, y, '= 10 children', 28, anchor='start')]
    R = lambda i, c: ['ring', 67, 8 + h * i, 156, h - 10, c]
    return S(W, y + 32, *o), [R(0, 'r'), R(1, 'r'), R(3, 'b'), R(2, 'b')]
P['g1-interpret-pictograms-2-5-and-10.y'] = faces10


def balls():
    h, r = 72, 26; at = lambda i, j: (158 + 64 * j, 3 + h * (i + .5)); pen = lambda x, y: reg(5, x, y, 9)
    icon = lambda x, y: circ(x, y, r, '#f28c28') + poly(pen(x, y), INK, sw=2); y = 2 * h + 42
    return S(W, y + 32, *[rect(3, 3 + h * i, 112, h) + rect(115, 3 + h * i, 522, h) + text(59, 3 + h * (i + .5), t, 30) for i, t in enumerate(('Ali', 'Sara'))], text(178, y, 'Key:', 28, bold=True), icon(252, y), text(290, y, '= 2 goals', 28, anchor='start')), \
        [m for i, k in enumerate((4, 2)) for j in range(k) for m in [disc(*at(i, j), r, 'o'), ['path', pts_d(reg(5, *at(i, j), 5)), 'k']]]
P['g1-interpret-pictograms-2-5-and-10.e'] = balls


def tally():
    h, X, V = 70, (20, 160, 480, 620), (7, 5); M = []; o = [rect(X[i], 3 + h * r, X[i + 1] - X[i], h, '#dcebfa' if r == 0 else 'white') for r in range(3) for i in range(3)]
    o += [text((X[i] + X[i + 1]) / 2, 3 + h / 2, t, 28, bold=True) for i, t in enumerate(('Color', 'Tally', 'Total'))] + [text(90, 3 + h * (r + 1.5), t, 28) for r, t in enumerate(('red', 'blue'))]
    for r, k in enumerate(V):
        y = 3 + h * (r + 1.5); x = 200; c = 'rb'[r]; M += [['line', x + 20 * i, y - 22, x + 20 * i, y + 22, c] for i in range(4)] + [['line', x - 14, y + 16, x + 74, y - 16, c]] + [['line', x + 108 + 20 * i, y - 22, x + 108 + 20 * i, y + 22, c] for i in range(k - 5)] + [['t', 550, y, str(k), c, 36]]
    return S(W, 3 * h + 6, *o), M
P['g1-make-tally-charts.e'] = tally


def fruit(vals, marks): o, h, at = table(('Fruit', 'Children'), vals); return S(W, h, *o), marks(at)
P['g1-tables.y'] = lambda: fruit([('apple', ''), ('banana', ''), ('orange', '')], lambda at: [['t', *at(i), v, 'r', 34] for i, v in enumerate('965')])
P['g1-tables.e'] = lambda: fruit([('apple', 7), ('banana', 4), ('orange', 9), ('grapes', 5)], lambda at: [['ring', at(i)[0] - 40, at(i)[1] - 21, 80, 42, c] for i, c in ((2, 'r'), (1, 'r'), (0, 'b'), (3, 'b'))])


# ---------- cubes and position ----------
def cubes(k, tops, u, gap):
    """towers with their cubes colored from top to bottom, one word of colors for each"""
    x0 = (W - u * k - gap * (k - 1)) / 2; X = [x0 + i * (u + gap) for i in range(k)]; return S(W, u * len(tops[0]) + 8, *[tower(x, 4, len(tops[0]), u) for x in X]), [paint(x, 4 + u * j, u, u, c) for x, t in zip(X, tops) for j, c in enumerate(t)]
P['g1-language-of-position.y'] = lambda: cubes(3, ('brg', 'bgr', 'gbr'), 72, 110)
P['g1-recognise-three-quarters.y'] = lambda: cubes(4, ('yggg', 'gygg', 'ggyg', 'gggy'), 60, 90)
P['g1-language-of-position.e'] = lambda: (S(W, 176, *[thing(t, 80 + 160 * i, 66, 112) + text(80 + 160 * i, 154, t, 30, bold=True) for i, t in enumerate(('cat', 'ball', 'car', 'apple'))]), [['ring', 164, 3, 152, 170, 'r'], ['ring', 324, 3, 152, 170, 'b']])


# ---------- symmetry ----------
def fold():
    u = 72; X = (14, 338); g = [rect(x + u * i, 10 + u * j, u, u, sw=2.4) for x in X for i in range(4) for j in range(3)]
    f = lambda x, i, j: ['fill', x + u * i, 10 + u * j, u, u, 'b']
    return S(W, 236, *g, *[line(x + 2 * u, 3, x + 2 * u, 233, '#d62828', 5, '12 9') for x in X]), [f(X[0], i, 0) for i in range(4)] + [f(X[1], i, j) for i in (1, 2) for j in (0, 1)]
P['g1-lines-of-symmetry-on-shapes.y'] = fold


def sq(x0, y0, c, r, u): return [line(x0 + u * i, y0, x0 + u * i, y0 + u * r, '#8a93a0', 1.8) for i in range(c + 1)] + [line(x0, y0 + u * j, x0 + u * c, y0 + u * j, '#8a93a0', 1.8) for j in range(r + 1)]
def half_house():
    u, x0, y0 = 58, 88, 12; A = lambda i, j: (x0 + u * i, y0 + u * j)
    return S(W, 372, *sq(x0, y0, 8, 6, u), line(x0 + 4 * u, 3, x0 + 4 * u, 369, '#d62828', 5, '12 9')), [['path', pts_d([A(4, 1), A(2, 3), A(2, 5), A(4, 5)], False), 'b'], ['path', pts_d([A(4, 1), A(6, 3), A(6, 5), A(4, 5)], False), 'g']]
P['g1-use-lines-of-symmetry-to-complete-shapes.y'] = half_house


def two_grids():
    u, y0 = 50, 12; A = lambda g, i, j: (8 + 324 * g + u * i, y0 + u * j)
    return S(W, 274, *sq(8, y0, 6, 5, u), *sq(332, y0, 6, 5, u)), [['path', pts_d([A(0, 1, 1), A(0, 5, 1), A(0, 5, 4), A(0, 1, 4)]), 'b'], ['path', pts_d([A(1, 2, 1), A(1, 4, 1), A(1, 5, 4), A(1, 1, 4)]), 'b']] + [['line', *A(g, 3, .4), *A(g, 3, 4.6), 'r'] for g in (0, 1)]
P['g1-use-lines-of-symmetry-to-complete-shapes.e'] = two_grids


# ---------- groups ----------
def twelve():
    o = Blank(2, 200); M = []; pic = []; p, q = 62, 56
    for b in (0, 1):
        x, y, w, h = o.box(b); at = lambda i, j: (x + w / 2 + p * (i - 1.5), y + h / 2 + q * (j - 1)); pic += [circ(*at(i, j), 18, '#ffd94d') for i in range(4) for j in range(3)]
        for i, k in (((0, 1), (1, 1), (2, 1), (3, 1)) if b == 0 else ((0, 2), (2, 2))): M.append(['ring', at(i, 0)[0] - 27, at(0, 0)[1] - 28, 54 + p * (k - 1), 56 + 2 * q, 'r' if b == 0 else 'b'])
    return S(W, 200, inner(o), *pic), M
P['g1-make-equal-groups.y'] = twelve


def ringed(o, b, ks, r=43, c='r'):
    """groups of ks[0], ks[1] .. dots in rings in a row (or 2 rows) in box b"""
    x, y, w, h = o.box(b); M = []; D = {2: [(-1, 0), (1, 0)], 3: [(0, -1), (-1, .8), (1, .8)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)]}
    for i, k in enumerate(ks): cx, cy = x + w * (i + .5) / len(ks), y + h / 2; M += [['oval', cx - r, cy - r, 2 * r, 2 * r, 'b']] + [disc(cx + r * .42 * a, cy + r * .42 * d, r * .22, c) for a, d in D[k]]
    return M
P['g1-recognise-equal-groups.e'] = lambda: (lambda o: ringed(o, 0, (3, 3, 3)) + ringed(o, 1, (2, 3, 4)))(Blank(2))
P['g1-make-equal-groups.e'] = lambda: (lambda b: (lambda s, dy: (s, down(ringed(b, 0, (5, 5, 5), 66), dy)))(*cards_and(['2', '3', '5'], b)))(Blank(1, 200))
P['g1-recognise-a-half.e'] = lambda: (S(W, 236, *[oval(x, 118, 150, 112, sw=4) + oval(x, 118, 116, 84, stroke='#9aa3ad') for x in (162, 478)]), [paint(x + 58 * i - 22, 96, 44, 44, 'r') for x in (162, 478) for i in (-1, 0, 1)])
P['g1-unit-fractions.e'] = lambda: (S(W, 226, *[circ(320 + 76 * (i - 1.5), 40 + 73 * j, 25, '#ffd94d') for i in range(4) for j in range(3)]), [['ring', 166, 6, 308, 68, 'r']])
P['g1-use-arrays.y'] = lambda: (lambda o: [disc(*o.at(i, j), 18, 'r') for i in range(4) for j in range(1, 4)] + [disc(*o.at(i, j), 18, 'b') for i in range(6, 12) for j in (1, 2)])(Dots(12, 6))


# ---------- patterns, 2D and 3D shapes ----------
def six():
    X = [6 + 106 * i for i in range(6)]; return S(W, 146, *[rect(x, 4, 98, 98, rx=8) + text(x + 49, 126, i + 1, 28, bold=True) for i, x in enumerate(X)]), [paint(x + 19, 23, 60, 60, 'b') if i % 2 == 0 else disc(x + 49, 53, 32, 'r') for i, x in enumerate(X)]
P['g1-make-patterns-with-2d-and-3d-shapes.y'] = six
P['g1-recognise-2d-and-3d-shapes.y'] = lambda: (lambda o: [shape(reg(k, o.box(i)[0] + o.box(i)[2] / 2, 118 if k == 5 else 113, 88, 0 if k == 5 else math.pi / 6), c) for i, (k, c) in enumerate(((5, 'b'), (6, 'y')))])(Blank(2))
P['g1-sort-2d-shapes.y'] = lambda: (S(W, 300, *[text(x, 20, t, 28, bold=True) + oval(x, 168, 152, 126, sw=4) for x, t in ((162, '4 sides'), (478, 'not 4 sides'))]),
    [paint(62, 126, 84, 84, 'b'), paint(168, 136, 106, 64, 'g'), shape(reg(3, 422, 178, 52), 'r'), shape(reg(5, 536, 170, 50), 'y')])
P['g1-sort-3d-shapes.e'] = lambda: (S(W, 206, *solids([('cube', 'blue'), ('cylinder', 'purple'), ('cone', 'orange'), ('cuboid', 'green'), ('sphere', 'yellow')]), *[text(64 + 128 * i, 152 + 26 * j, w, 22) for i, t in enumerate(('cube', 'cylinder', 'cone', 'rectangular prism', 'sphere')) for j, w in enumerate(t.split())]),
    [['ring', 6, 4, 116, 192, 'r'], ['ring', 377, 4, 142, 192, 'r'], ['ring', 262, 4, 110, 192, 'b'], ['ring', 524, 4, 112, 192, 'b']])
P['g1-shape-patterns-with-turns.y'] = lambda: (S(W, 292, *[rect(110 + 150 * i, 4 + 146 * r, 120, 134, rx=10) for r in (0, 1) for i in range(3)], *[shape_svg(arrow_pts(170 + 300 * i, 71 + 146 * r, d, 1.1)) for r in (0, 1) for i, d in ((0, 'u'), (1, 'd'))], *[text(282, 26 + 146 * r, '?', 30, '#1f5fbf', True) for r in (0, 1)]),
    [shape(arrow_pts(320, 74, 'r', 1.05), 'r'), shape(arrow_pts(320, 220, 'l', 1.05), 'r')])
def shape_svg(p): return poly(p, '#2f6fd1')


# ---------- length ----------
def cube_rows():
    u = 62; o = []; M = []
    for r, (a, b) in enumerate(((2, 6), (4, 8))):
        y = 64 + 142 * r; o += [rect(10 + u * i, y, u, u, '#fdf3d0') + text(10 + u * (i + .5), y + u / 2, i + 1, 30) for i in range(10)]; x, X, t = 10 + u * (a - 1), 10 + u * b, y - 28; c = 'rb'[r]; M += [['line', x, t, X, t, c], ['line', x, t - 13, x, t + 13, c], ['line', X, t - 13, X, t + 13, c]]
    return S(W, 272, *o), M
P['g1-measure-in-centimetres.y'] = cube_rows


def rope():
    X = lambda v: 44 + 92 * v; o = [line(X(0), 92, X(6), 92, INK, 20), line(X(0), 92, X(6), 92, '#e0a95a', 14)] + [line(X(0) + 23 * i + 6, 97, X(0) + 23 * i + 16, 87, '#8a5a1e', 3) for i in range(24)]
    o += [line(X(0), 146, X(6), 146, INK, 3.5)] + [line(X(v), 134, X(v), 158) + text(X(v), 182, f'{v} m', 28) for v in range(7)]
    return S(W, 206, *o), [m for v, c in ((4, 'r'), (1, 'b'), (3, 'g')) for m in [['line', X(v), 58, X(v), 128, c], ['t', X(v), 36, f'{v} + {6 - v}', c, 30]]]
P['g1-measure-in-metres.y'] = rope
P['g1-order-lengths-and-heights.y'] = lambda: (lambda o: [m for t, k, j, c in (('A', 3, 1, 'r'), ('B', 6, 3, 'b'), ('C', 10, 5, 'g')) for m in [['line', *o.at(3, j), *o.at(3 + k, j), c], ['t', o.at(2.4, j)[0], o.at(2.4, j)[1], t, c, 32]]])(Grid(15, 6))


def three_towers():
    k, b = 12, 292; o = [line(20, b, 620, b, INK, 4)]
    for x, t, v, m in ((60, 'A', 16, '16 m'), (260, 'B', 20, '20 m'), (460, 'C', 18, '?')): o += [rect(x, b - k * v, 120, k * v, '#dcebfa' if t != 'C' else CARD, sw=4), text(x + 60, b - k * v / 2, m, 36, bold=True), text(x + 60, b + 26, t, 32, bold=True)]
    return S(W, 338, *o), [['t', 520, b - k * 18 - 30, '17, 18 or 19 m', 'r', 28]]
P['g1-order-lengths-and-heights.e'] = three_towers


# ---------- mass, volume, temperature ----------
def dials():
    """the dial scale of the lesson (0 at the top, 100 g around, a small mark at every 2 g) with no pointer"""
    import lessons
    from defs._yb46 import dial2
    o = []; M = []; r = 120
    for i, (t, v) in enumerate((('A', 60), ('B', 80))):
        x = 16 + 320 * i; cx, cy = x + r + 24, r + 44; a = math.radians(3.6 * v); o += [put(dial2(None, maxv=100, major=10, minor=2, label_every=10, r=r, fs=24), x, 0, w=2 * r + 48), text(x + 14, 24, t, 34, bold=True)]; M.append(['arrow', cx, cy, cx + (r - 60) * math.sin(a), cy - (r - 60) * math.cos(a), 'r'])
    return S(W, 2 * r + 66, *o), M
P['g1-measure-in-grams.e'] = dials


def pails(): J = [beaker(x, 180, 220, t, 10, 2, 2, ' L', '', 56, False, True) for x, t in ((96, 'A'), (420, 'B'))]; return S(W, 316, *J[0][0], *J[1][0]), J[0][1](6) + J[1][1](4)
P['g1-measure-in-litres.y'] = pails
def one_pail(): o, _, Y = beaker(200, 210, 230, '', 10, 2, 2, ' L', '', 56, False, True); return S(W, 294, *o), [m for v in (3, 5, 9) for m in [['line', 203, Y(v), 407, Y(v), 'b'], ['t', 446, Y(v), f'{v} L', 'b', 30]]]
P['g1-measure-in-litres.e'] = one_pail
def jars(vals, w, X): J = [beaker(x, w, 250, t) for x, t in zip(X, 'ABC')]; return S(W, 312, *[p for j in J for p in j[0]]), [m for j, v in zip(J, vals) for m in j[1](v)]
P['g1-measure-in-millilitres.y'] = lambda: jars((45, 50), 190, (84, 410))
P['g1-measure-in-millilitres.e'] = lambda: jars((20, 45, 80), 140, (58, 276, 494))


def thermo(hi, step, every, y, name=''):
    """the lesson's thermometer (it lies flat): (parts, X(v), color(v))"""
    x0, w = 110, 440; X = lambda v: x0 + w * v / hi; bx, t, h = 62, y, 32; m = t + h / 2
    o = [rect(bx, t, X(hi) - bx + 24, h, rx=16), circ(bx, m, 32, sw=3), rect(bx, t + 1.5, 36, h - 3, 'white', 'none', 0)] + [line(X(v), t + h, X(v), t + h + (24 if v % every == 0 else 15), INK, 3 if v % every == 0 else 2.4) for v in range(0, hi + 1, step)]
    o += [text(X(v), t + h + 42, v, 30) for v in range(0, hi + 1, every)] + [text(604, m, '°C', 30, '#555'), text(18, m - 40, name, 32, bold=True)]; a = 9; r = 23; d = math.sqrt(r * r - a * a)
    return o, X, lambda v: ['paint', f'M{n(X(v))} {n(m - a)}H{n(bx + d)}A{r} {r} 0 1 0 {n(bx + d)} {n(m + a)}H{n(X(v))}z', 'r']
def two_thermo(): a, _, f = thermo(50, 10, 10, 42, 'A'); b, _, g = thermo(50, 10, 10, 192, 'B'); return S(W, 286, *a, *b), [f(20), g(30)]
P['g1-temperature.y'] = two_thermo
def marks2(): o, X, _ = thermo(20, 2, 10, 76); return S(W, 214, *o, text(330, 194, '1 mark = 2 °C', 30, bold=True)), [m for v in (12, 14, 16, 18) for m in [['arrow', X(v), 40, X(v), 72, 'r'], ['t', X(v), 20, str(v), 'r', 28]]]
P['g1-temperature.e'] = marks2


# ---------- parts of a whole ----------
def cut(k, s, gap, L): X = squares(k, s, gap); return S(W, s + 8, *[rect(x, y, s, s, sw=4) for x, y in X]), [['line', X[i][0] + s * a, 4 + s * b, X[i][0] + s * c, 4 + s * d, 'r'] for i, a, b, c, d in L]
P['g1-recognise-a-half.y'] = lambda: cut(3, 190, 28, [(0, .5, 0, .5, 1), (1, 0, .5, 1, .5), (2, 0, 1, 1, 0)])
def bar(x, y, w, h, k, on, c='r'): return [paint(x + w * i / k, y, w / k, h, c) for i in range(on)] + [['path', ''.join(f'M{n(x + w * i / k)} {y}h{n(w / k)}v{h}h{n(-w / k)}z' for i in range(k)), 'k']]
P['g1-non-unit-fractions.e'] = lambda: (Blank(1, 200).svg(), bar(120, 50, 400, 100, 5, 3))


def flags():
    w, h, X = 296, 180, (6, 338); return S(W, h + 8, *[rect(x, 4, w, h, sw=4) for x in X]), [paint(X[0], 4, w / 4, h, 'r'), paint(X[1], 4, w / 2, h / 2, 'r')] + [['line', X[0] + w * i / 4, 4, X[0] + w * i / 4, 4 + h, 'k'] for i in (1, 2, 3)] + [['line', X[1] + w / 2, 4, X[1] + w / 2, 4 + h, 'k'], ['line', X[1], 4 + h / 2, X[1] + w, 4 + h / 2, 'k']]
P['g1-recognise-a-quarter.e'] = flags
P['g1-recognise-a-third.e'] = lambda: (S(W, 252, *[rect(65 + 170 * i, 4 + 86 * r, 170, 70, sw=4) for r in range(3) for i in range(3)]), [paint(65 + 170 * i, 4 + 86 * r, 170, 70, c) for r, t in enumerate(('rb.', 'r.b', 'b.r')) for i, c in enumerate(t) if c != '.'])
P['g1-recognise-the-equivalence-of-a-half-and-two-quarters.y'] = lambda: (S(W, 188, *[rect(x + 90 * i, y + 90 * j, 90, 90, sw=4) for x, y in squares(3, 180, 44) for i in (0, 1) for j in (0, 1)]), [paint(x + 90 * i, y + 90 * j, 90, 90, 'b') for (x, y), q in zip(squares(3, 180, 44), (((0, 0), (1, 0)), ((0, 0), (0, 1)), ((0, 0), (1, 1)))) for i, j in q])


def fourths():
    o = Blank(2); x, y, w, h = o.box(0); cx, cy, r = x + w / 2, y + h / 2, 88; Q = [(0, -r, r, 0), (r, 0, 0, r), (0, r, -r, 0)]
    return o.svg(), [['paint', f'M{n(cx)} {n(cy)}L{n(cx + a)} {n(cy + b)}A{r} {r} 0 0 1 {n(cx + c)} {n(cy + d)}z', 'g'] for a, b, c, d in Q] + [['oval', cx - r, cy - r, 2 * r, 2 * r, 'k'], ['line', cx - r, cy, cx + r, cy, 'k'], ['line', cx, cy - r, cx, cy + r, 'k']] + bar(o.box(1)[0] + 24, 70, o.box(1)[2] - 48, 90, 4, 3, 'g')
P['g1-recognise-three-quarters.e'] = fourths
P['g1-unit-fractions.y'] = lambda: (lambda o: (o.svg(), bar(o.box(0)[0] + 24, 70, 263, 90, 3, 1) + bar(o.box(1)[0] + 24, 70, 263, 90, 6, 1, 'b')))(Blank(2))


# ---------- bar models ----------
def wholes():
    X = (6, 338); o = []; M = []
    for x, a, b, c in zip(X, (15, 12), (7, 4), 'rb'): o += [rect(x, 4, 296, 76, sw=4), rect(x, 80, 148, 76, sw=4), rect(x + 148, 80, 148, 76, CARD, sw=4), text(x + 222, 118, 8, 40, bold=True)]; M += [['t', x + 148, 42, str(a), c, 40], ['t', x + 74, 118, str(b), c, 40]]
    return S(W, 160, *o), M
P['g1-solve-one-step-word-problems-within-20-using-bar-models.y'] = wholes


def more():
    x, u, h = 120, 34, 70; a, b = 7 * u, 6 * u
    return S(W, 238, text(56, 39, 'Mona', 32, bold=True), rect(x, 4, a, h, sw=4), text(56, 133, 'Omar', 32, bold=True), rect(x, 98, a + b, h, sw=4), line(x + a, 98, x + a, 98 + h, INK, 3, '9 8'), text(x + a + b / 2, 133, 6, 40, bold=True), path(f'M{x} 178v14h{a + b}v-14', sw=3)), \
        [['t', x + a / 2, 39, '7', 'r', 40], ['t', x + (a + b) / 2, 218, '13', 'r', 40]]
P['g1-solve-one-step-word-problems-within-20-using-bar-models.e'] = more


# ---------- number lines, clocks, cards, things ----------
P['g1-order-objects-and-numbers.y'] = lambda: (lambda o: [m for v in (61, 64, 68) for m in o.dot(v)])(Line(60, 70, 1))
P['g1-subtract-a-1-digit-number-from-a-2-digit-number-across-a-10.y'] = lambda: (lambda o: (o.svg(), [m for v, c in ((34, 'g'), (37, 'r'), (39, 'b')) for m in o.jump(43, v, '', c) + [['t', o.at((43 + v) / 2), o.Y - min(o.Y - 34, 16 + (o.at(43) - o.at(v)) * .28) + 18, f'−{43 - v}', c, 26]]]))(Line(33, 43, 1, top=196))
P['g1-o-clock-and-half-past.y'] = lambda: (lambda s, c: (s, c.hands(0, 12, 30) + c.hands(1, 8, 0)))(*clock_words(2, ('lunch', 'bed')))
P['g1-tell-the-time-to-5-minutes.y'] = lambda: Clock(2).hands(0, 3, 10) + Clock(2).hands(1, 2, 50)
P['g1-tell-time-past-the-hour.y'] = lambda: (Clock(3).svg(), [m for i, k in enumerate((5, 10, 15)) for m in Clock(3).hands(i, 8, k)])
P['g1-tell-time-past-the-hour.e'] = lambda: Clock(2).hands(0, 4, 15) + Clock(2).hands(1, 8, 30)
P['g1-tell-time-to-the-hour.y'] = lambda: Clock(2).hands(0, 4, 40) + Clock(2).hands(1, 4, 55)


def no_hour():
    c = Clock(1); x, y = c.mid(0); a = math.radians(300); H = lambda h, col: ['line', x, y, x + 62 * math.sin(math.radians(30 * h + 25)), y - 62 * math.cos(math.radians(30 * h + 25)), col]
    return S(W, c.h, inner(c), line(x, y, x + 101 * math.sin(a), y - 101 * math.cos(a), INK, 7), circ(x, y, 7, INK)), [H(3, 'r'), H(8, 'b'), H(11, 'g')]
P['g1-tell-time-to-the-hour.e'] = no_hour


def shop():
    X = [80 + 160 * i for i in range(4)]; tag = lambda x, v: rect(x - 48, 150, 96, 44, CARD, rx=8) + text(x, 172, f'QR {v}', 28, bold=True)
    cap = path(f'M{X[1] - 48} 100Q{X[1] - 46} 38 {X[1] + 4} 38Q{X[1] + 40} 40 {X[1] + 42} 100z', '#d62828') + path(f'M{X[1] + 10} 100Q{X[1] + 62} 92 {X[1] + 66} 112Q{X[1] + 40} 106 {X[1] + 10} 108z', '#a81f1f') + circ(X[1], 37, 5, '#a81f1f')
    game = rect(X[2] - 50, 28, 100, 90, '#3f9b3a', rx=6) + ''.join(rect(X[2] - 32 + 32 * (i % 2), 41 + 32 * (i // 2), 32, 32, 'white' if i in (0, 3) else '#222', sw=2) for i in range(4))
    bag = path(f'M{X[3] - 18} 40V28Q{X[3]} 8 {X[3] + 18} 28V40', sw=6) + rect(X[3] - 44, 38, 88, 86, '#7c4dbc', rx=18) + rect(X[3] - 28, 78, 56, 36, '#b9a1dd', rx=6) + line(X[3] - 28, 62, X[3] + 28, 62)
    o = [thing('book', X[0], 74, 100), cap, game, bag] + [text(x, 217, t, 28, bold=True) + tag(x, v) for x, t, v in zip(X, ('book', 'cap', 'game', 'bag'), (6, 9, 12, 20))]
    R = lambda i, c, d=0: ['ring', X[i] - 72 + d, 4 + d, 144 - 2 * d, 246 - 2 * d, c]
    return S(W, 254, *o), [R(0, 'r'), R(2, 'r'), R(0, 'b', 8), R(1, 'b')]
P['g1-two-step-problems-us-dollars-cents.e'] = shop


def chart():
    return S(W, 256, *[rect(50 + 270 * i, 4, 270, 50, c) + rect(50 + 270 * i, 54, 270, 198) + text(185 + 270 * i, 29, t, 30, bold=True) for i, (t, c) in enumerate((('Tens', '#dcebfa'), ('Ones', CARD)))]), rods(163, 73, 2) + [cells(395 + 46 * (i % 3), 110 + 46 * (i // 3), 28, 1, 1, 'y') for i in range(5)]
P['g1-use-a-place-value-chart.y'] = chart
P['g1-write-numbers-to-100-in-expanded-form.e'] = lambda: (S(W, 112, *[rect(76 + 126 * i, 4, 110, 100, f, c, 5, 12) + text(131 + 126 * i, 54, v, 48, c, True) for i, (v, c, f) in enumerate(((30, '#1f5fbf', '#dcebfa'), (50, '#1f5fbf', '#dcebfa'), (4, '#c62828', '#fbdcdc'), (8, '#c62828', '#fbdcdc')))]), [])


def teen():
    o = Tens(2); return S(W, o.h, inner(o), *[circ(*o.at(i), o.u * .36, '#d62828') for i in range(10)]), [disc(*o.at(i), o.u * .36, 'y') for i in range(10, 14)]
P['g1-numbers-to-20.y'] = teen   # the first ten frame is full: the ready-made picture is empty
