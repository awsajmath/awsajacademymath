"""The pictures of the problems written again after the second audit (27 Dec): data with "redo" in PICTURES of ../lc_draw.py.
They come after the other files and take the place of a picture with the same name there. ".e2" and ".y2" are older problems."""
from lc_draw import *
import importlib.util, os
P = {}
FILL = dict(r='#D62828', b='#2F6FD1', y='#F2C300')
RED = '#C62828'


def _other(name):
    """the helpers of another picture file"""
    s = importlib.util.spec_from_file_location('lc_of_' + name.replace('-', '_'), os.path.join(os.path.dirname(os.path.abspath(__file__)), name + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
PA, PB, KA, G1, G2, G3, G4 = map(_other, ('pk-a', 'pk-b', 'k-a', 'g1-b', 'g2-a', 'g3-b', 'g4-b'))


def T(x, y, s, c='r', z=30): return ['t', x, y, str(s), c, z]
def way(o, pts, c): return o.shape(pts, c)
def squares(o, L, c): return [['paint', f'M{n(x)} {n(y)}h{n(o.u)}v{n(o.u)}h{n(-o.u)}z', c] for i, j in L for x, y in [o.at(i, j)]]
def bar(x, y, w, h, k, shade=0, fill='#f6b3b3'): return ''.join(rect(x + w * i / k, y, w / k, h, fill if i < shade else 'white') for i in range(k))


# ---------- pre-k ----------
def balance():
    w, y, u = 86, 176, 42; x = 160; b = (356, 128, 272, 116)
    return S(W, 262, PB.scale(x, y, w, 76), PB.pk('plum', x - w, y - 48, 100), *[rect(a, c, u, u, FILL['y'], sw=2.5) for a, c in PB.cubes(x + w, y, 3, u)], line(322, 10, 322, 252, '#c9ccd1', 2), PB.pk('mug', 492, 62, 112), rect(*b, rx=16)), [PB.box_(b[0] + 25 + 45 * i, b[1] + 37, 42, 42, 'y') for i in range(5)]
P['pk-find-a-balance.y'] = balance


def same_solid():
    s, _ = PA._solids(); return s, [['ring', 110 - 70, 84 - 70, 140, 140, 'r'], ['ring', 110 - 70, 232 - 66, 140, 134, 'r']]
P['pk-3-d-shapes-in-the-environment.e2'] = same_solid


def cups():
    X, K = [58, 172, 306, 520], [92, 56, 176, 126]; c = [PA.cup(x, 242, h) for x, h in zip(X, K)]
    return S(W, 256, line(10, 246, 630, 246, '#9aa3ad', 3), *[path(b, sw=6) + path(a, 'white', sw=3.5) for a, b in c]), [['paint', c[1][0], 'b'], ['ring', 224, 58, 218, 192, 'r']]
P['pk-compare-capacity.e2'] = cups


def two_plates():
    V = [5, 7, 8]; X = ((110, 2), (320, 3), (530, 5))
    return S(W, 250, *[PA.plate(x, 86, 78) + PA.spots(PA.dice(k, x, 86, 32), 12) for x, k in X], PA.nums(V, 212)), [['oval', x - 84, 2, 168, 168, 'r'] for x, _ in X[:2]] + [PA.numring(V, 5, 212)]
P['pk-composition-to-10.y'] = two_plates


def house_copy():
    b = Blank(2, 290); (x0, y0, w, h), (x1, *_) = b.box(0), b.box(1); m = x0 + w / 2; q = x1 - x0
    body, roof = (m - 90, 128, 180, 144), [(m - 118, 128), (m, 22), (m + 118, 128)]
    more = lambda d: [['path', PA.R(m - 66 + d, 188, 54, 84), 'b'], ['path', PA.E(m + 42 + d, 180, 28), 'g']]
    return S(W, 290, *[rect(*b.box(i), rx=16) for i in (0, 1)], rect(*body), poly(roof)), more(0) + [['path', PA.R(body[0] + q, *body[1:]), 'k'], ['path', PA.G(*[(x + q, y) for x, y in roof]), 'r']] + more(q)
P['pk-copy-2-d-shape-pictures.e2'] = house_copy


def four_shapes():
    top = rect(60, 12, 70, 70) + poly([(190, 82), (232, 12), (274, 82)]) + circ(372, 47, 34, sw=3) + rect(460, 26, 116, 44); y = 104
    a = [['path', PA.R(116, 190, 92, 92), 'b'], ['path', PA.G((104, 190), (162, 118), (220, 190)), 'r'], ['path', PA.R(212, 238, 92, 44), 'g'], ['path', PA.E(262, 146, 26), 'o']]
    b = [['path', PA.R(396, 232, 176, 44), 'g'], ['path', PA.R(400, 160, 72, 72), 'b'], ['path', PA.G((482, 232), (524, 162), (566, 232)), 'r'], ['path', PA.E(524, 134, 24), 'o']]
    return S(W, 304, top, *[rect(x, y, 304, 196, rx=16) for x in (6, 330)]), a + b
P['pk-copy-2-d-shape-pictures.e'] = four_shapes


def two_ways():
    tree = lambda x, y: rect(x - 7, y, 14, 40, '#a9713c', sw=2.5) + circ(x, y - 16, 32, '#7fbf6a', sw=2.5)
    return S(W, 290, rect(2, 2, 636, 286, '#e9f5df', '#8a9a7c', rx=12), PA.kid(74, 214, 'stand'), *[tree(x, y) for x, y in ((250, 146), (320, 126), (390, 146))], PA.pics(('house', 560, 146, 130))), [['path', 'M108 120C200 30 420 20 498 118', 'r'], ['path', 'M108 180C200 270 420 280 498 180', 'b']]
P['pk-create-own-maps-and-plans-from-story-situations.e2'] = two_ways


def towers():
    o = Grid(11, 7); x, y = o.at(5, 7)
    return o.svg().replace('</svg>', ''.join(rect(x, y - o.u * (i + 1), o.u, o.u, '#7C4DBC') for i in range(4)) + '</svg>'), squares(o, [(2, j) for j in range(1, 7)], 'r') + squares(o, [(8, 5), (8, 6)], 'b')
P['pk-explore-height.e2'] = towers


def four_sides():
    y = 78; sh = [[(12, 38), (92, 38), (92, 118), (12, 118)], [(110, 118), (154, 38), (198, 118)], [(222, 20), (274, 20), (274, 136), (222, 136)], None, [(438, 22), (494, 78), (438, 134), (382, 78)]]
    return S(W, 160, *[poly(p) for p in sh if p], circ(330, y, 40, sw=3), rect(508, 8, 128, 140, rx=14)), [['paint', PA.G(*sh[i]), 'y'] for i in (0, 2, 4)] + [['path', PA.R(524, 52, 96, 50), 'r']]
P['pk-identify-and-name-shapes-with-4-sides.e2'] = four_sides


def night():
    o = Boxes(['first', 'then']); (a, y, w, h), (b, *_) = o.b.box(0), o.b.box(1); m = a + w / 2; q = b + 28
    brush = [['paint', PA.RR(m - 100, 92, 170, 20, 10), 'b'], ['paint', PA.R(m + 34, 64, 50, 28), 'y'], ['line', m + 46, 66, m + 46, 90, 'k'], ['line', m + 59, 66, m + 59, 90, 'k'], ['line', m + 72, 66, m + 72, 90, 'k']]
    bed = [['line', q, 70, q, 166, 'k'], ['line', q + 246, 116, q + 246, 166, 'k'], ['paint', PA.R(q, 126, 246, 24), 'o'], disc(q + 38, 102, 23, 'y'), ['path', f'M{n(q + 26)} 100q5 6 10 0M{n(q + 42)} 100q5 6 10 0', 'k'], ['paint', f'M{n(q + 64)} 126C{n(q + 66)} 84 {n(q + 120)} 88 {n(q + 242)} 106V126z', 'b']] + PB.m_star(q + 200, 40, 14)
    return brush + bed
P['pk-my-day-and-night.e2'] = night


def go_together():
    at = [(110, 66), (320, 66), (530, 66), (110, 196), (320, 196), (530, 196)]; leaf = lambda x, y: PA.path(f'M{x - 52} {y + 34}C{x - 48} {y - 34} {x + 6} {y - 52} {x + 56} {y - 42}C{x + 48} {y + 14} {x + 6} {y + 50} {x - 52} {y + 34}z', 'white', sw=3.5) + line(x - 62, y + 44, x + 20, y - 18)
    car = lambda x, y: path(f'M{x - 32} {y - 2}L{x - 18} {y - 34}H{x + 22}L{x + 36} {y - 2}z', 'white', sw=3.5) + rect(x - 60, y - 2, 120, 30, rx=8, sw=3.5) + circ(x - 32, y + 30, 15, sw=3.5) + circ(x + 32, y + 30, 15, sw=3.5)
    L = [0, 2, 4]; mark = lambda x, y: [['paint', f'M{x - 52} {y + 34}C{x - 48} {y - 34} {x + 6} {y - 52} {x + 56} {y - 42}C{x + 48} {y + 14} {x + 6} {y + 50} {x - 52} {y + 34}z', 'g'], ['line', x - 62, y + 44, x + 20, y - 18, 'k']]
    return S(W, 256, *[(leaf if i in L else car)(*p) for i, p in enumerate(at)]), sum((mark(*at[i]) for i in L), [])
P['pk-sort-objects-to-a-type.e2'] = go_together
P['pk-subitise-0-to-5.e2'] = lambda: (S(W, 268, PB.plate(160, 134, 130), PB.plate(480, 134, 130)), [disc(160 + a, 134 + b, 19, 'r') for a, b in PB.die(4, 42)] + [disc(480 + a, 134, 19, 'r') for a, _ in PB.row(4, 48)])
P['pk-make-arrangements-of-10.e2'] = lambda: PB.many(Blank(2), 0, [(a, b) for b in (-30, 30) for a, _ in PB.row(5, 54)], 19) + PB.many(Blank(2), 1, [(0, -72)] + [(a, -24) for a, _ in PB.row(2, 54)] + [(a, 24) for a, _ in PB.row(3, 54)] + [(a, 72) for a, _ in PB.row(4, 54)], 19)
P['pk-verbal-counting-beyond-20.e'] = lambda: pick(['21', '24', '26', '22'], '21')
P['pk-verbal-counting-patterns.e'] = lambda: pick(['19', '20', '29', '30', '31'], '29', '30')


# ---------- kindergarten ----------
P['k-1-more-1-less.e2'] = lambda: pick(['32', '35', '36', '38', '39'], '35', '36')
P['k-understand-20.e'] = lambda: pick(['2 tens', '2 ones', '20 ones', '1 ten', '10 + 10'], '2 tens', '20 ones', '10 + 10')


def track():
    u = 62; x = (W - 10 * u) / 2; r = lambda i, c: ['ring', x + u * i + 4, 10, u - 8, u - 8, c]
    return S(W, 74, *[rect(x + u * i, 6, u, u, CARD) + text(x + u * (i + .5), 37, 11 + i, 32) for i in range(10)]), [r(2, 'r'), r(3, 'r'), r(6, 'b'), r(7, 'b')]
P['k-1-more-and-1-less.e2'] = track


def heavier():
    o = Boxes(['can', 'book']); m = lambda i, k: [['paint', f'M{n(o.b.box(i)[0] + (o.b.box(i)[2] - 50 * k) / 2 + 50 * j)} 72h46v46h-46z', 'y'] for j in range(k)]; return m(0, 2) + m(1, 5)
P['k-compare-mass.y'] = lambda: (Boxes(['can', 'book']).svg(), heavier())


def week():
    D = 'Sun Mon Tue Wed Thu Fri Sat'.split(); q = lambda i: 4 + 91 * i
    return S(W, 100, *[rect(q(i), 10, 84, 80, '#eef4fb', rx=10) + text(q(i) + 42, 50, d, 32) for i, d in enumerate(D)]), [m for i in (1, 3) for m in (['paint', PA.RR(q(i), 10, 84, 80, 10), 'y'], T(q(i) + 42, 50, D[i], 'k', 32))] + [['ring', q(2) - 3, 5, 90, 90, 'r']]
P['k-days-of-the-week.y'] = week


def turns():
    A = [('half turn', 180), ('quarter turn', 90), ('half turn', 180), ('three-quarter turn', 270)]; X = [80 + 160 * i for i in range(4)]; o = []
    for x, (t, d) in zip(X, A):
        e = math.radians(d); r = 52; ex, ey = x + r * math.sin(e), 72 - r * math.cos(e); w = t.rsplit(' ', 1); tx, ty = math.cos(e), math.sin(e); hx, hy = ex, ey
        o += [rect(x - 75, 4, 150, 196, rx=12), circ(x, 72, r, stroke='#9aa3ad', sw=3), path(f'M{n(x)} 72V{72 - r}A{r} {r} 0 {int(d > 180)} 1 {n(ex)} {n(ey)}z', '#cfe3f5', '#2F6FD1', 4), poly([(hx + 13 * tx, hy + 13 * ty), (hx - 9 * tx + 11 * ty, hy - 9 * ty - 11 * tx), (hx - 9 * tx - 11 * ty, hy - 9 * ty + 11 * tx)], '#2F6FD1', '#2F6FD1', 1), text(x, 148, w[0], 20, bold=True), text(x, 174, w[1], 20, bold=True)]
    return S(W, 204, *o), [['ring', X[i] - 77, 2, 154, 200, 'r'] for i in (0, 2)]
P['k-describe-turns.e'] = turns


def near_40():
    o = Line(30, 50, 10, top=112); return o.svg(), [['arrow', o.at(38) - 14, 46, o.at(38), 98, 'r'], T(o.at(38) - 22, 28, 38, 'r'), ['arrow', o.at(42) + 14, 46, o.at(42), 98, 'b'], T(o.at(42) + 22, 28, 42, 'b')]
P['k-estimate-on-a-number-line-to-50.e2'] = near_40


def sets():
    X = [6, 176, 386]; w = [150, 190, 248]; K = [4, 6, 8]; q = lambda i, j: (X[i] + w[i] / 2 + 56 * (j // 2 - (K[i] / 2 - 1) / 2), 58 + 58 * (j % 2))
    return S(W, 222, *[rect(X[i], 6, w[i], 160, rx=16) + text(X[i] + w[i] / 2, 194, 'ABC'[i], 34, bold=True) + ''.join(circ(*q(i, j), 21, FILL['r']) for j in range(K[i])) for i in range(3)]), [['ring', X[i] - 3, 3, w[i] + 6, 166, 'b'] for i in (0, 2)]
P['k-find-a-quarter-of-a-quantity.e'] = sets
P['k-missing-number-problems.e'] = lambda: (S(W, 170, *[circ(60 + 92 * i, 88, 38, FILL['r'], sw=3) for i in range(3)], text(322, 88, '+', 60, bold=True), rect(392, 32, 200, 118, '#e7c79a', sw=4), rect(380, 14, 224, 30, '#d8b17c', sw=4), text(492, 66, '?', 40, bold=True)), [disc(457 + 70 * i, 116, 24, 'r') for i in (0, 1)])


def quarter_cards():
    a = ['1', '2', '4', '8']; c = cards(a); i = re.sub(r'^<svg[^>]*>|</svg>$', '', c); X = [80 + 160 * j for j in range(4)]
    return S(W, 250, i, *[circ(x, 172, 72, '#f4f6f9', sw=3.5) for x in X]), pick(a, '8', '2') + [disc(x + d, 172, 16, 'b') for x in X for d in (-24, 24)]
P['k-recognise-a-quarter-of-a-quantity.y'] = quarter_cards


def values():
    X = [70 + 100 * i for i in range(6)]; c = lambda x, y, t, f, k: circ(x, y, 41, f, sw=3) + text(x, y, t, 40, k, True)
    return S(W, 206, *[c(x, 52, 2, FILL['y'], INK) for x in X], *[c(x, 154, 5, '#a9cdf5', INK) for x in X[:4]]), [['ring', X[0] - 47, 5, 494, 94, 'r'], ['ring', X[0] - 47, 107, 194, 94, 'r']]
P['k-unitising.e'] = values


# ---------- grade 1 ----------
def third():
    o = Boxes(['red', 'blue', 'blue']); return sum((o.dots(i, 2, c) for i, c in enumerate('rbb')), [])
P['g1-find-a-third.e'] = third


def whole():
    x, w, h = 20, 600, 68; q = lambda i: x + w * (i + .5) / 4
    return S(W, 172, bar(x, 6, w, h, 4), bar(x, 96, w, h, 4)), [T(q(i), y, v, c, 38) for y, v, c in ((40, 2, 'r'), (130, 3, 'b')) for i in range(4)]
P['g1-find-the-whole.e'] = whole


def half_bar():
    x, w, h = 20, 600, 104; return S(W, 124, bar(x, 10, w, h, 4), line(x + w / 2, 3, x + w / 2, 121, RED, 7)), [disc(x + w * (i + .5) / 4 + d, 62, 17, 'b') for i in range(4) for d in (-44, 0, 44)]
P['g1-recognise-the-equivalence-of-a-half-and-two-quarters.e'] = half_bar


def groups12():
    b = Blank(2); return b.groups(0, 3, 4) + b.groups(1, 2, 6)
P['g1-introduce-the-multiplication-symbol.e2'] = groups12


def two_lines():
    u, y0 = 50, 14; A = lambda g, i, j: (8 + 324 * g + u * i, y0 + u * j)
    m = ''.join(line(*A(g, 3, -.2), *A(g, 3, 5.2), RED, 5, '12 9') for g in (0, 1))
    return S(W, 278, *G1.sq(8, y0, 6, 5, u), *G1.sq(332, y0, 6, 5, u), m, line(*A(0, 1, 1), *A(0, 5, 1), INK, 6)), [['path', G1.pts_d([A(0, 1, 1), A(0, 1, 4), A(0, 5, 4), A(0, 5, 1)], False), 'b'], ['path', G1.pts_d([A(1, 2, 1), A(1, 4, 1), A(1, 5, 4), A(1, 1, 4)]), 'b']]
P['g1-use-lines-of-symmetry-to-complete-shapes.e'] = two_lines


def more_dots():
    b = Blank(3); at = lambda i, j: (b.box(i)[0] + b.box(i)[2] / 2 + (j % 3 - 1) * 54, 72 + 58 * (j // 3)); K = [2, 5, 3]
    return S(W, 200, *[rect(*b.box(i), rx=16) + ''.join(circ(*at(i, j), 19, INK) for j in range(k)) for i, k in enumerate(K)]), [disc(*at(i, j), 19, 'r') for i, k in enumerate(K) for j in range(k, 5)]
P['g1-add-equal-groups.e'] = more_dots


# ---------- grade 2 ----------
def not_rectangles():
    o = Dots(13, 6); return o.shape([(1, 4), (6, 4), (4, 1), (2, 1)], 'r') + o.shape([(7, 4), (10, 4), (12, 1), (9, 1)], 'b')
P['g2-draw-polygons.y2'] = not_rectangles


def middle_500():
    o = Line(0, 1000, 100, top=112); return o.svg(), [['dot', o.at(500), o.Y, 'k']] + o.jump(500, 400, '100') + o.jump(500, 600, '100') + [['arrow', o.at(500), 40, o.at(300), 40, 'b'], ['arrow', o.at(500), 40, o.at(700), 40, 'b'], T(o.at(400), 20, 200, 'b', 24), T(o.at(600), 20, 200, 'b', 24)] + o.ring(400) + o.ring(600) + o.ring(300, 'b') + o.ring(700, 'b')
P['g2-estimate-on-a-number-line-to-1000.e2'] = middle_500


def quarters():
    o = Line(0, 1, .25, [0, 1]); return o.svg().replace('>0.00<', '>0<').replace('>1.00<', '>1<'), [m for i in range(4) for m in (['path', f'M{n(o.at(i / 4) + 5)} 50Q{n(o.at(i / 4 + .125))} 22 {n(o.at(i / 4 + .25) - 5)} 50', 'r'], T(o.at(i / 4 + .125), 20, '1/4', 'r', 24))]
P['g2-fractions-on-a-number-line.e'] = quarters


def tens_rows():
    return Blank(1).svg(), [m for r in range(2) for c in range(3) for m in (disc(210 + 110 * c, 72 + 106 * r, 42, 'y'), T(210 + 110 * c, 72 + 106 * r, 10, 'k', 36))]
P['g2-link-multiplication-and-division.e2'] = tens_rows


def pitchers():
    a = G2.Jug(128, 10, 120, 300, 1000, 10, {5: '500 mL', 10: '1,000 mL'}, 25); b = G2.Jug(448, 10, 120, 300, 1000, 1, {1: '1,000 mL'}, 25)
    return S(W, 316, a.svg(), b.svg()), [m for i in range(1, 5) for m in (['line', 448, b.at(200 * i), 492, b.at(200 * i), 'r'], T(530, b.at(200 * i), 200 * i, 'r', 24))]
P['g2-measure-capacity-and-volume-in-millilitres.y'] = pitchers


def glue():
    import lessons
    from defs.g2_measure_in_cm_and_mm import meas
    s = meas('glue', 64, n=8, start=10, ppc=48); w, h = map(float, re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', s).groups()); k = W / w
    return S(W, h * k, put(s, 0, 0, w=W)), []
P['g2-measure-in-centimetres-and-millimetres.y2'] = glue


def two_parts():
    u, x = 96, 80; q = lambda i: x + u * (i + .5)
    return S(W, 176, bar(x, 6, 3 * u, 68, 3, 2), *[text(q(i), 40, 3, 36, bold=True) for i in range(3)]), [['paint', PA.R(x + u * i, 102, u, 68), 'r'] for i in (0, 1)] + [['path', PA.R(x + u * i, 102, u, 68), 'k'] for i in (2, 3)] + [T(q(i), 136, 3, 'k', 36) for i in range(4)]
P['g2-non-unit-fractions-of-a-set-of-objects.e'] = two_parts
P['g2-unit-fractions-of-a-set-of-objects.e'] = lambda: pick(['8', '12', '15', '24'], '12', '24')


# ---------- grade 3 ----------
def after_midpoint():
    s, at = G3.nline(4, 5, 8, 80, (4, 5)); x = at(4.5)
    return S(W, 140, s, line(x, 58, x, 102, RED, 6), text(x, 34, 'midpoint', 26, RED, bold=True)), sum(([['dot', at(4 + q / 8), 80, 'b'], T(at(4 + q / 8), 119, f'4 {q}/8', 'b', 19)] for q in (5, 6, 7)), [])
P['g3-number-lines-with-mixed-numbers.y'] = after_midpoint


def mirror_down():
    o = Grid(8, 5); L = [(3, 0), (2, 1), (2, 2), (0, 3)]
    return o.svg().replace('</svg>', line(*o.at(4, 0), *o.at(4, 5), RED, 5, '14 10') + '</svg>'), squares(o, L, 'b') + squares(o, [(7 - i, j) for i, j in L], 'r')
P['g3-complete-a-symmetric-figure.y'] = mirror_down


def stickers():
    x, a, b = 120, 270, 170; return S(W, 186, text(x - 14, 44, 'Noor', 30, bold=True, anchor='end'), text(x - 14, 140, 'Huda', 30, bold=True, anchor='end'), rect(x, 10, a, 68, '#cfe3f5'), rect(x, 106, a, 68, '#cfe3f5'), rect(x + a, 106, b, 68, '#fdf3d0'), text(x + a + b / 2, 140, 125, 34, bold=True)), [T(x + a / 2, 44, 200, 'r', 34), T(x + a / 2, 140, 200, 'r', 34), T(x + a + b + 42, 140, 325, 'r', 34)]
P['g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models.e'] = stickers


def ninths():
    x, w = 14, 612; y = (6, 66, 126); u = w / 9
    return S(W, 178, bar(x, y[0], w, 46, 9, 9), bar(x, y[1], w, 46, 9, 9), bar(x, y[2], w, 46, 9, 1)), [['x', x + u * (8 - i) + 14, y[1] + 6, u - 28, 34] for i in range(6)]
P['g3-subtract-from-mixed-numbers.e'] = ninths


def lined_up_wrong():
    import lessons
    from defs.g3_subtract_two_4_digit_numbers_no_exchange import S as column
    s = column(7586, 314, shift_b=1, ans=4446); w, h = map(float, re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', s).groups()); k = 270 / h; return S(W, 274, put(s, (W - w * k) / 2, 2, h=270)), []
P['g3-subtract-two-4-digit-numbers-no-exchange.e2'] = lined_up_wrong
P['g3-round-to-the-nearest-1000.e'] = lambda: []


# ---------- grade 4 and 5 ----------
def roomy(s): return s.replace('viewBox="0 0 640 ', 'viewBox="0 -8 640 ', 1)      # the y at the top of the graph stays whole


def rectangle_side():
    o = Axes(10, 7); f = lambda X: [(2, 1), (X, 1), (X, 5), (2, 5)]; (x, y), (_, z) = o.at(2, 1), o.at(2, 5)
    s = o.svg().replace('</svg>', line(x, y, x, z, '#1565C0', 6) + circ(x, y, 7, '#1565C0') + circ(x, z, 7, '#1565C0') + text(x + 8, y + 22, '(2, 1)', 23, '#1565C0', True) + text(x + 8, z - 24, '(2, 5)', 23, '#1565C0', True) + '</svg>')
    return roomy(s), o.shape(f(9), 'g') + o.shape(f(6), 'r') + [q for X, c in ((6, 'r'), (9, 'g')) for Y, d in ((1, 24), (5, -24)) for q in (['dot', *o.at(X, Y), c], T(o.at(X, Y)[0], o.at(X, Y)[1] + d, f'({X}, {Y})', c, 23))]
P['g4-problem-solving-with-coordinates.e2'] = rectangle_side


def irregular():
    o = Grid(14, 7); return o.shape([(1, 2), (6, 2), (6, 5), (1, 5)], 'r') + o.shape([(8, 6), (8, 3), (10, 1), (12, 3), (12, 6)], 'b')
P['g4-regular-and-irregular-polygons.y2'] = irregular


def move_a():
    o = Axes(8, 6); p = [(1, 1), (3, 1), (1, 4)]; q = [(x + 4, y + 2) for x, y in p]; a = o.at(1, 1)
    s = o.svg().replace('</svg>', poly([o.at(*v) for v in p], '#cfe3f5', '#1565C0', 5) + circ(*a, 7, '#1565C0') + text(a[0] - 20, a[1] - 14, 'A', 28, '#1565C0', True) + '</svg>')
    return roomy(s), o.shape(q, 'r') + [['dot', *o.at(5, 3), 'r'], T(o.at(5, 3)[0] + 62, o.at(5, 3)[1] + 26, 'A (5, 3)', 'r', 24)] + G4.go(o, (1, 1), (5, 3), 'k')
P['g4-translation-with-coordinates.e'] = move_a


def eight_a():
    x, y, w, h = 150, 46, 340, 150; return S(W, 212, rect(x, y, w, h, '#eef4fb', sw=4), text(x + w / 2, 22, 'length', 28, bold=True), text(x - 14, y + h / 2, 'width', 28, bold=True, anchor='end'), text(x + w / 2, y + h / 2, 'perimeter = 8a', 32)), [T(x + w / 2, y + 26, '3a', 'r', 30), T(x + w / 2, y + h - 24, '3a', 'r', 30), T(x + 26, y + h / 2, 'a', 'r', 30), T(x + w - 26, y + h / 2, 'a', 'r', 30)]
P['g5-form-expressions.e'] = eight_a


def tens_area():
    o = Grid(14, 6); a = [(1 + i, 2 + j) for i in range(4) for j in range(2)] + [(1, 4), (2, 4)]; b = [(8 + i, 1) for i in range(5)] + [(8, 2), (8, 3), (8, 4), (9, 4), (10, 4)]
    return squares(o, a, 'y') + squares(o, b, 'b')
P['g5-shapes-same-area.e2'] = tens_area
P['g4-equivalent-fractions-and-decimals-tenths.e'] = lambda: []
