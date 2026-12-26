"""Grade 5, first half: the pictures and marks of data/g5-a.json (see ../lc_draw.py)"""
from lc_draw import *
P = {}
GRID, LIGHT, DARK = '#b9c0ca', '#a9d8a0', '#2f7d3a'


def pol(x, y, r, deg): a = math.radians(deg); return x + r * math.cos(a), y - r * math.sin(a)      # degrees counterclockwise from the right
def arc(x, y, r, a, b): (p, q), (s, t) = pol(x, y, r, a), pol(x, y, r, b); return f'M{n(p)} {n(q)}A{n(r)} {n(r)} 0 {int(b - a > 180)} 0 {n(s)} {n(t)}'
def lab(x, y, r, deg, s, c='r', z=26): return ['t', *pol(x, y, r, deg), s, c, z]
def P_(pts, close=True): return 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in pts) + ('z' if close else '')


def frac(x, y, a, b, w='', c='r', z=23):
    """a stacked fraction (with a whole number w) as marks, its middle at x, y"""
    k = max(len(str(a)), len(str(b))) * z * .58 + 4; ww = z * .6 + 3 if w else 0; m = x + ww / 2
    return ([['t', x - k / 2 - 1, y, w, c, z + 3]] if w else []) + [['t', m, y - z * .72, a, c, z], ['t', m, y + z * .78, b, c, z], ['line', m - k / 2 + 2, y, m + k / 2 - 2, y, c]]


def axes10(k=33):
    """the ready-made axes 0 to 10, a little smaller so that they fit the slide"""
    a = Axes(10, 10); a.k = k; a.ox = (W - k * 10) / 2 + 10; a.h = k * 10 + 62; svg = a.svg(); X = a.at(0, 0)[0]
    a.h += 10; svg = a.svg(); a.svg = lambda: svg
    return a


# ---------- angles ----------
def tri_line():
    y, h = 226, 196; xb = 400; xa = xb - h / math.tan(math.radians(60)); xc = xa - h / math.tan(math.radians(70)); A, B, C = (xa, y - h), (xb, y), (xc, y)
    o = [line(xc - 20, y, 600, y), poly([A, B, C], 'none'), path(arc(*B, 34, 0, 120), stroke=BLUE), path(arc(*B, 34, 120, 180), stroke=BLUE), path(arc(*C, 34, 0, 70), stroke=BLUE), path(arc(*A, 34, 250, 300), stroke=BLUE),
         text(*pol(*B, 76, 52), '120°', 28), text(*pol(*B, 54, 150), 'b', 28), text(*pol(*C, 54, 35), 'c', 28), text(*pol(*A, 56, 275), 'a', 28)]
    return S(W, 272, *o), [['t', xa + 72, y - h + 8, 'a = 50°', 'r', 26], ['t', xb, y + 28, 'b = 60°', 'r', 26], ['t', xc, y + 28, 'c = 70°', 'r', 26]]


def cross():
    x, y, r = 320, 140, 230; o = [line(*pol(x, y, r, t), *pol(x, y, r, t + 180)) for t in (35, 145)]; A = [(145, 215, 'a', 180, '70°'), (35, 145, 'b', 90, '110°'), (-35, 35, 'c', 0, '70°'), (215, 325, 'd', 270, '110°')]
    o += [path(arc(x, y, 36 if i % 2 else 46, a, b), stroke=BLUE) for i, (a, b, *_) in enumerate(A)] + [text(*pol(x, y, 68 if i % 2 == 0 else 56, m), t, 28) for i, (a, b, t, m, _) in enumerate(A)]
    return S(W, 280, *o), [lab(x, y, 122 if i % 2 == 0 else 100, m, v, z=28) for i, (*_, m, v) in enumerate(A)]


def para():
    h, b, x, y = 190, 300, 115, 214; s = h / math.tan(math.radians(60)); V = [(x, y, 0, 60, 'a', '60°'), (x + s, y - h, 240, 360, 'b', '120°'), (x + s + b, y - h, 180, 240, 'a', '60°'), (x + b, y, 60, 180, 'b', '120°')]
    o = [poly([v[:2] for v in V], 'none')]
    M = []
    for px, py, a, c, t, v in V: o += [path(arc(px, py, 34, a, c), stroke=BLUE), text(*pol(px, py, 56, (a + c) / 2), t, 28)]; M.append(['t', px + (38 if t == 'a' else 52) * (-1 if px < 300 else 1), py + (0 if t == 'a' else 5 if py > 100 else -5), v, 'r', 28])
    return S(W, 240, *o), M


P['g5-angles-in-a-triangle-missing-angles.y'] = tri_line
P['g5-angles-in-a-triangle-missing-angles.e'] = cross
P['g5-angles-in-quadrilaterals.e'] = para


def protractor():
    b = Blank(2); M = []
    for i, d in enumerate((60, 110)):
        x, y, w, h = b.box(i); vx, vy = x + (w * .28 if i == 0 else w * .46), y + h - 40; r = 158
        M += [['path', P_([pol(vx, vy, r if i == 0 else r * .85, 0), (vx, vy), pol(vx, vy, r, d)], False), 'k'], ['path', arc(vx, vy, 36, 0, d), 'b'], lab(vx, vy, 74, d / 2, f'{d}°', z=28)]
    return M


P['g5-measure-and-classify-angles.e'] = protractor


def two_tri():
    b = Blank(2); M = []
    for i, (p, q) in enumerate(((40, 60), (50, 50))):
        x, y, w, h = b.box(i); L = 250; x0, y0 = x + (w - L) / 2, y + h - 42; t = lambda d: math.tan(math.radians(d)); H_ = L / (1 / t(p) + 1 / t(q)); top = (x0 + H_ / t(p), y0 - H_)
        M += [['path', P_([(x0, y0), (x0 + L, y0), top]), 'k'], ['t', x0 + L / 2, y0 + 22, '6 cm', 'b', 24], lab(x0, y0, 68, p / 2, f'{p}°', z=24), lab(x0 + L, y0, 52, 180 - q / 2, f'{q}°', z=24), lab(*top, 52, 270 + (p - q) / 2, '80°', z=24)]
    return M


P['g5-draw-shapes-accurately.y'] = two_tri


# ---------- shapes on squares ----------
def words(g, i, j, t, c='k', z=24): return [['t', *g.at(i, j), t, c, z]]
def Ls(g=None):
    g = Grid(16, 7)
    return g.shape([(1, 6), (5, 6), (5, 4), (3, 4), (3, 3), (1, 3)], 'r') + words(g, 3.5, 1.5, 'perimeter 14', 'r') + g.shape([(9, 6), (13, 6), (13, 5), (11, 5), (11, 2), (9, 2)], 'b') + words(g, 11.5, 1.5, 'perimeter 16', 'b')


def right_tri():
    g = Grid(15, 6)
    return g.shape([(1, 1), (1, 4), (5, 4)], 'r') + words(g, .5, 2.5, 3) + words(g, 3, 4.5, 4) + g.shape([(8, 2), (8, 4), (14, 4)], 'b') + words(g, 7.5, 3, 2) + words(g, 11, 4.5, 6)


def any_tri():
    g = Grid(16, 6)
    return g.shape([(1, 5), (7, 5), (3, 1)], 'r') + g.shape([(3, 1), (3, 5)], 'k', False) + words(g, 3.5, 3.5, 4) + words(g, 4, 5.5, 6) + g.shape([(8, 5), (14, 5), (15, 1)], 'b') + g.shape([(15, 1), (15, 5)], 'k', False) + words(g, 15.5, 3, 4) + words(g, 11, 5.5, 6)


def two_rects():
    g = Grid(16, 7)
    return g.rect(1, 3, 6, 2, 'r') + words(g, 4, 2.5, 6) + words(g, 7.5, 4, 2) + g.rect(9, 2, 5, 3, 'b') + words(g, 11.5, 1.5, 5) + words(g, 14.5, 3.5, 3)


P['g5-area-and-perimeter.e'] = Ls
P['g5-area-of-a-right-angled-triangle.y'] = right_tri
P['g5-area-of-any-triangle.e'] = any_tri
P['g5-draw-shapes-accurately.e'] = two_rects
P['g5-classify-two-dimensional-figures-in-a-hierarchy.y'] = lambda: (lambda g: g.rect(1, 1, 4, 4, 'r', 'rhombus') + g.rect(7, 1, 7, 3, 'b', 'not a rhombus'))(Grid(15, 6))


def percent_grid():
    g = Grid(10, 10); M = []
    for i, w, c, t in ((0, 3, 'r', '30%'), (3, 4, 'b', '40%'), (7, 3, 'g', '30%')): x, y = g.at(i, 0); M += [['fill', x, y, g.u * w, g.u * 10, c], ['t', x + g.u * w / 2, y + g.u * 5, t, 'k', 30]]
    return M


P['g5-fractions-to-percentages.e'] = percent_grid


def unit_squares():
    q = 216; X = (84, 412); y = 38; cw, rh = q / 4, q / 3; o = []; M = []
    for x, c, r in zip(X, (3, 2), (2, 1)):
        o += [line(x + cw * i, y, x + cw * i, y + q, '#6b7480', 2) for i in (1, 2, 3)] + [line(x, y + rh * j, x + q, y + rh * j, '#6b7480', 2) for j in (1, 2)] + [rect(x, y, q, q, 'none', sw=4), text(x + q / 2, 16, '1 unit', 24), text(x - 38, y + q / 2, '1 unit', 24)]
        M += [['fill', x, y, cw * c, rh * r, 'y'], ['path', f'M{n(x)} {y}h{n(cw * c)}v{n(rh * r)}h{n(-cw * c)}z', 'r']]
    return S(W, y + q + 6, *o), M


P['g5-find-the-area-of-a-rectangle-with-fractional-side-lengths.e'] = unit_squares


# ---------- circles ----------
def circles():
    k = 22; a, b = 4 * k, 6 * k; x0 = (W - 20 * k) / 2; y = 4 + b; xe = x0 + 20 * k; yb = y + b + 26; c1, c2 = x0 + a, x0 + 2 * a + b
    o = [circ(c1, y, a, sw=3), circ(c2, y, b, sw=3), line(x0, y, xe, y, BLUE, 3.5), circ(c1, y, 6, INK), circ(c2, y, 6, INK), line(x0, yb, xe, yb, INK, 2.5), line(x0, yb - 9, x0, yb + 9, INK, 2.5), line(xe, yb - 9, xe, yb + 9, INK, 2.5), rect(W / 2 - 46, yb - 16, 92, 32, 'white', 'none', 0), text(W / 2, yb, '20 cm', 28)]
    return S(W, yb + 22, *o), [['line', x0 + 4, y, x0 + 2 * a - 4, y, 'r'], ['line', x0 + 2 * a + 4, y, xe - 4, y, 'g'], ['t', c1, y - 28, '8 cm', 'r', 28], ['t', c2, y - 28, '12 cm', 'g', 28]]


def pie():
    x, y, r = 320, 158, 150; M = []; at = 0
    for d in (90, 120, 100, 50): M += [['line', x, y, *pol(x, y, r, 90 - at), 'r'], lab(x, y, r * .62, 90 - at - d / 2, f'{d}°', 'k', 28)]; at += d
    return S(W, 316, circ(x, y, r, sw=3.5), line(x, y, x, y - r), circ(x, y, 6, INK)), M


P['g5-circles.e'] = circles
P['g5-draw-pie-charts.e'] = pie


# ---------- graphs ----------
class Chart:
    """axes with a scale: X(i) and Y(v) are the places"""
    def __init__(s, top, step, ylab, x0, w, h, y0): s.top, s.st, s.yl, s.x0, s.w, s.hh, s.y0 = top, step, ylab, x0, w, h, y0; s.yb = y0 + h
    def Y(s, v): return s.yb - s.hh * v / s.top
    def base(s):
        o = [line(s.x0, s.Y(v), s.x0 + s.w, s.Y(v), GRID, 1.6) + text(s.x0 - 10, s.Y(v), f'{v:,}', 22, anchor='end') for v in range(0, s.top + 1, s.st)]
        return o + [line(s.x0, s.y0 - 6, s.x0, s.yb), line(s.x0, s.yb, s.x0 + s.w, s.yb), f'<g transform="translate(16 {n(s.y0 + s.hh / 2)}) rotate(-90)">{text(0, 0, s.yl, 24, bold=True)}</g>']


def key(y, *a): return ''.join(rect(x, y - 12, 32, 24, c, sw=2) + text(x + 42, y, t, 24, anchor='start') for x, c, t in a)


def tennis():
    c = Chart(16, 2, 'Students', 200, 260, 272, 52); w = 70; x = c.x0 + c.w / 2; bar = lambda x, v: f'M{n(x)} {c.yb}V{n(c.Y(v))}h{w}V{c.yb}z'
    o = c.base() + [key(18, (180, LIGHT, 'Grade 4'), (350, DARK, 'Grade 5')), text(x, c.yb + 24, 'Tennis', 26)]
    return S(W, c.yb + 44, *o), [['fill', x - w, c.Y(8), w, c.yb - c.Y(8), 'g'], ['paint', bar(x, 12), 'g'], ['path', bar(x - w, 8), 'k'], ['path', bar(x, 12), 'k'], ['t', x - w / 2, c.Y(8) - 18, 8, 'r', 26], ['t', x + w / 2, c.Y(12) - 18, 12, 'r', 26]]


MUS = [('Jan', 500, 300), ('Feb', 800, 400), ('Mar', 400, 600), ('Apr', 900, 600), ('May', 1000, 800)]
def museum():
    c = Chart(1000, 200, 'Visitors', 98, 536, 250, 78); p = c.w / 5; w = 46; o = c.base() + [key(18, (190, DARK, 'Adults'), (350, LIGHT, 'Children'))]; M = []
    for i, (m, a, b) in enumerate(MUS):
        x = c.x0 + p * (i + .5); o += [rect(x - w, c.Y(a), w, c.yb - c.Y(a), DARK, sw=2), rect(x, c.Y(b), w, c.yb - c.Y(b), LIGHT, sw=2), text(x, c.yb + 25, m, 26)]
        o += [text(x + dx, c.Y(v) - 14, f'{v:,}', 22, bold=True) for dx, v in ((-w / 2, a), (w / 2, b))]
        if abs(a - b) == 200: M.append(['ring', x - 36, c.yb + 6, 72, 38, 'r'])
    return S(W, c.yb + 50, *o), M


P['g5-dual-bar-charts.y'] = tennis
P['g5-dual-bar-charts.e'] = museum


def lgraph(title, xl, yl, top, step):
    c = Chart(top, step, yl, 90, 500, 240, 44); X = lambda i: c.x0 + 96 * i
    return c, X, c.base() + [line(X(i), c.y0, X(i), c.yb, GRID, 1.6) + text(X(i), c.yb + 22, i, 22) for i in range(6)] + [line(c.x0, c.yb, c.x0 + c.w, c.yb), line(c.x0, c.y0 - 6, c.x0, c.yb), text(c.x0 + 240, 16, title, 26, bold=True), text(c.x0 + 240, c.yb + 54, xl, 24, bold=True)]


def bike():
    c, X, o = lgraph('A bike ride', 'Time (hours)', 'Distance (km)', 20, 4); p = [(X(i), c.Y(v)) for i, v in enumerate((0, 4, 8, 8, 16, 20))]
    return S(W, c.yb + 72, *o), [['path', P_(p, False), 'r']] + [['dot', *q, 'r'] for q in p]


def plant():
    c, X, o = lgraph('A bean plant', 'Time (weeks)', 'Height (cm)', 16, 2); p = [(X(i), c.Y(v)) for i, v in enumerate((2, 4, 8, 10, 12, 14))]
    return S(W, c.yb + 72, *o, path(P_(p, False), stroke=DARK, sw=4), *[circ(*q, 7, DARK, DARK) for q in p]), []


P['g5-line-graphs.y'] = bike
P['g5-line-graphs.e'] = plant


def pairs():
    a = axes10(); M = a.shape([(0, 0), (3, 9)], 'b', False)
    for i in range(4): x, y = a.at(i, 3 * i); M += [['dot', x, y, 'r'], ['t', x + 48, y - (22 if i == 0 else 0), f'({i}, {3 * i})', 'r', 24]]
    return a.svg(), M


P['g5-form-ordered-pairs-from-corresponding-terms.e'] = pairs


# ---------- number lines ----------
def fline(hi, d, dots, h=140):
    """0 to hi with a mark at every 1/d; dots: [(numerator, marks of its name)]"""
    y, X = 92, lambda v: 34 + 572 * v / (hi * d); o = [line(8, y, W - 8, y, INK, 3.5)]
    for i in range(hi * d + 1): b = i % d == 0; o.append(line(X(i), y - (16 if b else 10), X(i), y + (16 if b else 10), INK, 3.5 if b else 2)); o.append(text(X(i), y + 38, i // d, 28) if b else '')
    M = []
    for i in dots: M += [['dot', X(i), y, 'r']] + frac(X(i) + 5 * ((i - 1 in dots) - (i + 1 in dots)), 44, i % d, d, i // d or '')
    return S(W, h - 4 + 16, *o), M


P['g5-equivalent-fractions-on-a-number-line.y'] = lambda: fline(2, 6, (9, 10))
P['g5-equivalent-fractions-on-a-number-line.e'] = lambda: fline(1, 12, (3, 4, 8, 9))


def plot(hi, title, xs):
    """a line plot 0 to hi in fourths; xs: {fourths: how many X's}"""
    y, X = 104, lambda i: 40 + 560 * i / (hi * 4); L = {0: '', 1: '1/4', 2: '1/2', 3: '3/4'}; o = [line(12, y, W - 12, y, INK, 3.5)]
    for i in range(hi * 4 + 1): w, f = i // 4, L[i % 4]; o += [line(X(i), y - 11, X(i), y + 11, INK, 3), text(X(i), y + 44, (f'{w} {f}' if w and f else f or w), 27)]
    return S(W, 212, *o, text(W / 2, 194, title, 25, bold=True)), [['x', X(i) - 13, y - 44 - 36 * j, 26, 26] for i, k in xs.items() for j in range(k)]


P['g5-fraction-line-plots.y'] = lambda: plot(1, 'Water in cups (liters)', {1: 1, 2: 2, 3: 1})
P['g5-fraction-line-plots.e'] = lambda: plot(2, 'Ribbon length (inches)', {2: 1, 4: 2, 5: 2, 7: 1})


# ---------- in the empty boxes ----------
def bars25():
    b = Blank(2); M = []
    for i, (k, x_, r) in enumerate(((2, 10, 5), (3, 7, 4))):
        x, y, w, h = b.box(i); L = 270; u = L / 25; x0, y0 = x + (w - L) / 2, y + 100; at = x0; M += [['path', f'M{n(x0)} {y0 - 14}v-12h{L}v12', 'k'], ['t', x0 + L / 2, y0 - 48, 25, 'k', 30]]
        for v, t, c in [(x_, 'x', 'y')] * k + [(r, r, 'b')]: M += [['fill', at, y0, u * v, 60, c], ['path', f'M{n(at)} {y0}h{n(u * v)}v60h{n(-u * v)}z', 'k'], ['t', at + u * v / 2, y0 + 30, t, 'k', 28]]; at += u * v
        M.append(['t', x + w / 2, y0 + 92, f'{k}x + {r} = 25', 'r', 28])
    return M


def nine():
    b = Blank(2); M = []
    for i, r in enumerate((5, 7)):
        x, y, w, h = b.box(i)
        M += [disc(x + w / 2 + 54 * (j % 5 - 2), y + h / 2 + 64 * (j // 5 - .5), 21, 'r' if j < r else 'b') for j in range(9)]
    return M


P['g5-form-equations.e'] = bars25
P['g5-introduction-to-the-ratio-symbol.y'] = nine
