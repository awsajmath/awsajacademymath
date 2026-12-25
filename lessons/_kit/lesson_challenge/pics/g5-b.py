"""Grade 5, second half: the pictures and marks of data/g5-b.json (see ../lc_draw.py)"""
from lc_draw import *
P = {}


def pol(x, y, r, deg): a = math.radians(deg); return x + r * math.cos(a), y - r * math.sin(a)      # degrees counterclockwise from the right
def arc(x, y, r, a, b): (p, q), (s, t) = pol(x, y, r, a), pol(x, y, r, b); return f'M{n(p)} {n(q)}A{n(r)} {n(r)} 0 {int(b - a > 180)} 0 {n(s)} {n(t)}'
def box(x, y, w, h, c): return ['paint', f'M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z', c]


class Quad:
    """axes with four quadrants, lo to hi both ways, one square = k: at(x, y) = the point.
    Names of the scale stand under the x-axis and left of the y-axis, as in the lessons; shape() writes again the ones its sides cross."""
    def __init__(s, lo=-5, hi=5, k=36, z=21): s.lo, s.hi, s.k, s.z = lo, hi, k, z; s.x0 = (W - k * (hi - lo)) / 2; s.y0 = 30; s.w, s.h = W, 30 + k * (hi - lo) + 10
    def at(s, a, b): return s.x0 + s.k * (a - s.lo), s.y0 + s.k * (s.hi - b)
    def names(s):
        """[(x, y, words)]: the middle of every number on the axes"""
        X, Y = s.at(0, 0); t = lambda v: str(v).replace('-', '−'); V = [v for v in range(s.lo, s.hi + 1) if v]
        return [(s.at(v, 0)[0] - (3 if v < 0 else 0), Y + 18, t(v)) for v in V] + [(X - (13 if v > 0 else 18), s.at(0, v)[1], t(v)) for v in V] + [(X - 12, Y + 16, '0')]
    def svg(s, *more):
        lo, hi = s.lo, s.hi; X, Y = s.at(0, 0); L, R, T, B = s.at(lo, 0)[0], s.at(hi, 0)[0], s.at(0, hi)[1], s.at(0, lo)[1]; R_ = range(lo, hi + 1)
        o = [line(s.at(i, 0)[0], T, s.at(i, 0)[0], B, '#c3cad3', 1.5) for i in R_] + [line(L, s.at(0, j)[1], R, s.at(0, j)[1], '#c3cad3', 1.5) for j in R_]
        o += [rect(x - (7 if len(t) < 2 else 13), y - 9, 14 if len(t) < 2 else 26, 18, 'white', 'none', 0) for x, y, t in s.names()]
        o += [line(L - 12, Y, R + 12, Y, INK, 3.5), line(X, T - 14, X, B + 7, INK, 3.5)] + [text(x, y, t, s.z) for x, y, t in s.names()]
        return S(s.w, s.h, *o, text(R + 26, Y, 'x', 25, bold=True), text(X + 18, T - 18, 'y', 25, bold=True), *more)
    def dots(s, pts, c='r'): return [['dot', *s.at(*p), c] for p in pts]
    def shape(s, pts, c='r'):
        """a closed shape through points, its vertices as dots"""
        Q = [s.at(*p) for p in pts]; M = [['path', 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in Q) + 'z', c]]
        def near(x, y):
            for (a, b), (d, e) in zip(Q, Q[1:] + Q[:1]):
                t = max(0, min(1, ((x - a) * (d - a) + (y - b) * (e - b)) / ((d - a) ** 2 + (e - b) ** 2)))
                if math.hypot(x - a - t * (d - a), y - b - t * (e - b)) < 11: return True
        return M + [['t', x, y, t, 'k', s.z] for x, y, t in s.names() if near(x, y)] + s.dots(pts, c)


def quad(f, *more): q = Quad(); return q.svg(*[g(q) for g in more]), f(q)


P['g5-read-and-plot-points-in-four-quadrants.y'] = lambda: quad(lambda q: q.shape([(4, 2), (-3, 2), (-3, -1), (4, -1)]))
P['g5-reflections.e'] = lambda: quad(lambda q: q.shape([(-3, 1), (3, 1), (3, 4), (-3, 4)]))
P['g5-translations.e'] = lambda: quad(lambda q: q.shape([(-4, 1), (-2, 1), (-4, 4)], 'r') + q.shape([(1, -1), (3, -1), (1, 2)], 'b'))


def AB(q):
    (a, b), (c, d) = q.at(-3, 1), q.at(1, 1)
    return circ(a, b, 8, BLUE, BLUE) + circ(c, d, 8, BLUE, BLUE) + text(a - 20, b - 18, 'A', 26, BLUE, True) + text(c + 20, d - 18, 'B', 26, BLUE, True)


P['g5-solve-problems-with-coordinates.y'] = lambda: quad(lambda q: q.shape([(-3, 1), (1, 1), (1, 5), (-3, 5)], 'r') + q.shape([(-3, 1), (1, 1), (1, -3), (-3, -3)], 'g')
    + [['line', *q.at(-3, 1), *q.at(1, 1), 'b'], ['t', *q.names()[15][:2], '1', 'k', 21]] + q.dots([(-3, 1), (1, 1)], 'b'), AB)


def axes10(k=33):
    """the ready-made axes 0 to 10, a little smaller so that they fit the slide"""
    a = Axes(10, 10); a.k = k; a.ox = (W - k * 10) / 2 + 10; a.h = k * 10 + 62; svg = a.svg(); X = a.at(0, 0)[0]
    a.h += 10; svg = a.svg(); a.svg = lambda: svg
    return a


def corners():
    a = axes10(); M = []
    for p, c in (([(4, 4), (7, 4), (7, 7), (4, 7)], 'r'), ([(4, 4), (2, 4), (2, 2), (4, 2)], 'b')): M += a.shape(p, c) + [['dot', *a.at(*q), c] for q in p[1:]]
    return a.svg(), M + [['dot', *a.at(4, 4), 'k']]


def fives():
    a = axes10(); M = []
    for i in range(6): x, y = a.at(i, 5 - i); M += [['dot', x, y, 'r'], ['t', x + 40, y - 18, f'({i}, {5 - i})', 'r', 22]]
    return a.svg(), M


P['g5-the-first-quadrant.y'] = corners
P['g5-the-first-quadrant.e'] = fives


# ---------- number line, net, bars, pie ----------
def jumps():
    l = Line(-10, 10, 1, top=124); t = l.Y - 6; M = []
    for a, b, h, s, c in ((-2, 3, 150, '+ 5', 'r'), (3, 1, 70, '− 2', 'b')):
        x, y = l.at(a), l.at(b); g = 1 if y > x else -1; e = y - g * 3
        M += [['path', f'M{n(x)} {t}Q{n((x + y) / 2)} {n(t - h)} {n(e)} {t}M{n(e - g * 15)} {t - 6}L{n(e)} {t}L{n(e + g * 3)} {t - 17}', c], ['t', (x + y) / 2 if c == 'r' else x + 36, t - h / 2 - 18 if c == 'r' else t - 36, s, c, 26], ['t', y, l.Y + 36, b, c, 24]]
    return l.svg(), M + l.dot(1, 'b')


P['g5-negative-numbers.e'] = jumps


def nets():
    u = 48; X = (8, W - 8 - 6 * u); o = []; M = []
    for x, k in zip(X, (0, 2)):
        o += [line(x + u * i, 4, x + u * i, 4 + 5 * u, '#c3cad3', 1.6) for i in range(7)] + [line(x, 4 + u * j, x + 6 * u, 4 + u * j, '#c3cad3', 1.6) for j in range(6)]
        o += [rect(x + u * i, 4 + u * j, u, u, '#dcebfa', sw=3.5) for i, j in ((1, 1), (1, 2), (2, 2), (3, 2), (4, 2))]; M.append(box(x + u * (1 + k), 4 + 3 * u, u, u, 'r'))
    return S(W, 5 * u + 8, *o), M


def sevens():
    u, h, Y = 86, 70, (4, 100); x0 = (W - 7 * u) / 2
    return S(W, 174, *[rect(x0 + u * i, y, u, h) for y in Y for i in range(7)]), [box(x0 + u * i, y, u, h, 'r' if i < r else 'b') for y, r in zip(Y, (3, 2)) for i in range(7)]


def pie8():
    x, y, r = 320, 144, 138; p = lambda i: pol(x, y, r, 90 - 45 * i); sec = lambda i: f'M{x} {y}L{n(p(i)[0])} {n(p(i)[1])}A{r} {r} 0 0 1 {n(p(i + 1)[0])} {n(p(i + 1)[1])}z'
    return S(W, 288, circ(x, y, r, sw=3.5), *[line(*p(i), *p(i + 4)) for i in range(4)]), [['paint', sec(i), c] for i, c in enumerate('rrrbbbbg')]


def bars24():
    x0, L, h = 20, 600, 58; o = []; M = []
    for y, k in ((56, 3), (188, 4)):
        o += [path(f'M{x0} {y - 8}v-14h{L}v14', sw=2.5), rect(x0 + L / 2 - 28, y - 40, 56, 36, 'white', 'none', 0), text(x0 + L / 2, y - 24, 24, 30), rect(x0, y, L, h)]
        w = L / k; M += [['line', x0 + w * i, y, x0 + w * i, y + h, 'r'] for i in range(1, k)] + [['t', x0 + w * (i + .5), y + h / 2, f'n = {24 // k}', 'r', 28] for i in range(k)]
    return S(W, 252, *o), M


P['g5-nets-of-3d-shapes.y'] = nets
P['g5-ratio-and-fractions.y'] = sevens
P['g5-read-and-interpret-pie-charts.y'] = pie8
P['g5-solve-one-step-equations-with-a-bar-model.y'] = bars24


# ---------- on squares ----------
def words(g, i, j, t, c='k', z=24): return [['t', *g.at(i, j), t, c, z]]
P['g5-scale-drawing.y'] = lambda: (lambda g: g.rect(1, 2, 4, 2, 'r') + words(g, 3, 1.5, '20 cm') + words(g, 6.15, 3, '10 cm') + g.rect(8, 2, 5, 1, 'b') + words(g, 10.5, 1.5, '25 cm') + words(g, 14, 2.5, '5 cm'))(Grid(15, 6))
P['g5-similar-shapes.e'] = lambda: (lambda g: g.rect(1, 3, 3, 2, 'r') + words(g, 2.5, 2.5, 3) + words(g, 4.5, 4, 2) + g.rect(7, 1, 6, 4, 'b') + words(g, 10, .5, 6) + words(g, 13.5, 3, 4))(Grid(15, 6))


# ---------- in the empty box, and crossing lines ----------
def counters():
    x, y, w, h = Blank(1).box(0); M = []
    for i in (0, 1):
        cy = y + h * (.27 + .46 * i); M += [['ring', x + w / 2 - 170, cy - 44, 340, 88, 'b']] + [disc(x + w / 2 + 62 * (j - 2), cy, 24, 'r' if j < 2 else 'y') for j in range(5)]
    return M


def crossed():
    x, y, w, h = Blank(1).box(0); x += w / 2; y += h / 2; r = 185; M = [['line', *pol(x, y, r, t), *pol(x, y, r, t + 180), 'k'] for t in (35, 145)]
    return M + [['t', *pol(x, y, q, m), v, 'r', 28] for m, v, q in ((0, '70°', 72), (90, '110°', 46), (180, '70°', 72), (270, '110°', 46))]


def flat():
    x, y, r = 320, 122, 305; o = [line(*pol(x, y, r, t), *pol(x, y, r, t + 180)) for t in (10, 170)] + [path(arc(x, y, 34, 10, 170), stroke=BLUE), path(arc(x, y, 34, 190, 350), stroke=BLUE), path(arc(x, y, 84, -10, 10), stroke=BLUE)]
    o += [text(x, y - 56, 'a', 30), text(x, y + 54, 'a', 30), text(x + 108, y, 'b', 30), text(W - 6, 226, 'Not drawn to size', 22, anchor='end')]
    return S(W, 244, *o), [['t', x, y - 92, '160°', 'r', 28], ['t', x, y + 92, '160°', 'r', 28], ['t', x + 158, y, '20°', 'r', 28]]


P['g5-use-ratio-language.y'] = counters
P['g5-vertically-opposite-angles.y'] = crossed
P['g5-vertically-opposite-angles.e'] = flat
