"""Grade 2, first half: the pictures and marks of data/g2-a.json (see ../lc_draw.py)"""
from lc_draw import *
P = {}
HEAD, PALE = '#dbeafa', '#c3c9d2'


# ---------- small helpers ----------
def inner(svg): return re.sub(r'^<svg[^>]*>|</svg>$', '', svg)
def box(x, y, w, h, c='r'): return ['paint', f'M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z', c]
def half(x, y, r, c='r'): return ['paint', f'M{n(x)} {n(y - r)}a{n(r)} {n(r)} 0 0 0 0 {n(2 * r)}z', c]
def tick(x, y, h=16, c='r'): return ['line', x, y - h, x, y + h, c]


def frac(x, y, a, b, c='r', z=24):
    """a stacked fraction as marks, the bar at y"""
    k = max(len(str(a)), len(str(b))) * z * .32 + 4
    return [['t', x, y - z * .72, a, c, z], ['path', f'M{n(x - k)} {n(y)}h{n(2 * k)}', c], ['t', x, y + z * .78, b, c, z]]


def table(widths, rows, h=56, x0=None, size=26):
    """a table with a blue head row: (parts, place(row, col) = the middle of a cell, height)"""
    x0 = (W - sum(widths)) / 2 if x0 is None else x0; X = [x0 + sum(widths[:i]) for i in range(len(widths) + 1)]; o = []
    for r, row in enumerate(rows):
        for c, t in enumerate(row):
            o.append(rect(X[c], 3 + h * r, widths[c], h, HEAD if r == 0 else 'white', sw=2.5))
            if t not in (None, ''): o.append(text(X[c] + widths[c] / 2, 3 + h * (r + .5), t, size, bold=r == 0 or c == 0))
    return o, lambda r, c: (X[c] + widths[c] / 2, 3 + h * (r + .5)), 6 + h * len(rows)


def tally(x, y, k, c='r', g=15, h=17):
    """k tally marks round x, a line through every 5th"""
    gs = [5] * (k // 5) + ([k % 5] if k % 5 else []); ws = [g * (min(q, 4) - 1) for q in gs]; a = x - (sum(ws) + 34 * (len(gs) - 1)) / 2; M = []
    for q, w in zip(gs, ws):
        M += [['line', a + g * i, y - h, a + g * i, y + h, c] for i in range(min(q, 4))]
        if q == 5: M.append(['line', a - 9, y + h - 6, a + w + 9, y - h + 6, c])
        a += w + 34
    return M


class Picto:
    """a picture graph: rows [(name, how many circles are there already)], room for `slots` circles; at(row, i) = the middle of space i"""
    def __init__(s, rows, slots, key, w=130, h=58, color='#f2c300'):
        s.rows, s.slots, s.key, s.lw, s.rh, s.color = rows, slots, key, w, h, color; s.u = min(64, (W - 6 - w) / slots); s.r = min(21, s.u * .41)
    def at(s, r, i): return 3 + s.lw + s.u * (i + .5), 3 + s.rh * (r + .5)
    def svg(s):
        o = []; full = s.lw + s.u * s.slots
        for r, (t, k) in enumerate(s.rows):
            o += [rect(3, 3 + s.rh * r, s.lw, s.rh, HEAD, sw=2.5), rect(3 + s.lw, 3 + s.rh * r, full - s.lw, s.rh, sw=2.5), text(3 + s.lw / 2, 3 + s.rh * (r + .5), t, 26, bold=True)]
            o += [line(3 + s.lw + s.u * i, 7 + s.rh * r, 3 + s.lw + s.u * i, s.rh * (r + 1) - 1, PALE, 1.4, '5 6') for i in range(1, s.slots)] + [circ(*s.at(r, i), s.r, s.color) for i in range(k)]
        y = 3 + s.rh * len(s.rows) + 32; s.ky = y; o += [text(150, y, 'Key:', 26, bold=True), circ(212, y, s.r, s.color), text(244, y, s.key, 26, anchor='start')]
        return f'<g transform="translate({n((W - 6 - full) / 2)} 0)">' + ''.join(o) + '</g>'
    def pic(s): g = s.svg(); return S(W, s.ky + 26, g)
    def draw(s, r, k, c='r'):
        d = (W - 6 - s.lw - s.u * s.slots) / 2; M = [disc(s.at(r, i)[0] + d, s.at(r, i)[1], s.r, c) for i in range(int(k))]
        return M + ([half(s.at(r, int(k))[0] + d + s.r * .4, s.at(r, int(k))[1], s.r, c)] if k % 1 else [])


class Bars:
    """a bar chart, 0 to top in steps: draw(values) = the bars as marks, nums(values) = the heights as words over the bars"""
    COL = ['#2f6fd1', '#f2c300', '#3f9b3a', '#d62828']
    def __init__(s, names, top, step, vals=None, title='', ylab='', u=None):
        s.names, s.top, s.st, s.vals, s.title, s.ylab = names, top, step, vals, title, ylab; s.y0 = 44 if title else 16; s.u = u or 250 / top; s.x0, s.x1 = 110, 610; s.g = (s.x1 - s.x0) / len(names); s.bw = s.g * .56; s.h = s.y0 + s.u * top + 44
    def y(s, v): return s.y0 + s.u * (s.top - v)
    def x(s, i): return s.x0 + s.g * (i + .5)
    def pic(s):
        o = [text((s.x0 + s.x1) / 2, 18, s.title, 27, bold=True)] if s.title else []
        for v in range(0, s.top + 1, s.st): o += [line(s.x0 - 8, s.y(v), s.x1, s.y(v), '#b9c4d0', 1.8), text(s.x0 - 26, s.y(v), v, 24, bold=True)]
        if s.vals: o += [rect(s.x(i) - s.bw / 2, s.y(v), s.bw, s.u * v, s.COL[i], sw=2.5) for i, v in enumerate(s.vals)]
        o += [line(s.x0, s.y(s.top) - 6, s.x0, s.y(0), INK, 3.5), line(s.x0, s.y(0), s.x1, s.y(0), INK, 3.5)] + [text(s.x(i), s.y(0) + 24, t, 26, bold=True) for i, t in enumerate(s.names)]
        if s.ylab: o.append(f'<g transform="translate(34 {n(s.y(s.top / 2))}) rotate(-90)">{text(0, 0, s.ylab, 24, bold=True)}</g>')
        return S(W, s.h, *o)
    def draw(s, vals): return [box(s.x(i) - s.bw / 2, s.y(v), s.bw, s.u * v, 'brg'[i % 3]) for i, v in enumerate(vals)]
    def nums(s, vals): return [['t', s.x(i), s.y(v) - 17, v, 'r', 28] for i, v in enumerate(vals)]


class Jug:
    """the lesson's measuring pitcher: a scale 0 to top on its left side, n equal intervals; lab = {mark number: words}"""
    def __init__(s, x, y, w, h, top, k, lab, size=26): s.x, s.y, s.w, s.h, s.top, s.k, s.lab, s.size = x, y, w, h, top, k, lab, size
    def at(s, v): return s.y + s.h - (s.h - 26) * v / s.top
    def svg(s):
        x, y, w, h = s.x, s.y, s.w, s.h; hd = f'M{n(x + w)} {n(y + 40)}C{n(x + w + 56)} {n(y + 40)} {n(x + w + 56)} {n(y + h * .55)} {n(x + w)} {n(y + h * .6)}'
        o = [path(hd, sw=10), path(hd, stroke='#eef3f8', sw=5), path(f'M{n(x - 9)} {n(y - 4)}L{n(x)} {n(y + 14)}V{n(y + h)}H{n(x + w)}V{n(y - 4)}', sw=4)]
        for i in range(1, s.k + 1):
            q = s.at(s.top * i / s.k); o.append(line(x, q, x + (36 if i in s.lab else 24), q, INK, 3 if i in s.lab else 2.2))
            if i in s.lab: o.append(text(x - 12, q, s.lab[i], s.size, bold=True, anchor='end'))
        return ''.join(o)
    def water(s, v):
        """see-through water, so that the marks stay to be seen"""
        q = s.at(v); return [['fill', s.x + 2, q, s.w - 4, s.y + s.h - q - 2, 'b'], ['line', s.x + 3, q, s.x + s.w - 3, q, 'b']]


class Scale:
    """a straight scale with k equal intervals from x0 to x1; ends = its 2 labels"""
    def __init__(s, k, y, ends, x0=60, x1=580, marks=True): s.k, s.y, s.ends, s.x0, s.x1, s.marks = k, y, ends, x0, x1, marks
    def at(s, i, k=None): return s.x0 + (s.x1 - s.x0) * i / (k or s.k)
    def svg(s):
        o = [line(s.x0, s.y, s.x1, s.y, INK, 3.5)]
        for i in (range(s.k + 1) if s.marks else (0, s.k)): e = i in (0, s.k); z = 18 if e else 14; o.append(line(s.at(i), s.y - z, s.at(i), s.y + z, INK, 3.5 if e else 2.6))
        return ''.join(o) + text(s.x0, s.y + 38, s.ends[0], 27, bold=True) + text(s.x1, s.y + 38, s.ends[1], 27, bold=True)


def measured(b, i, cm, u, words, y=None):
    """a line of `cm` in box i of Blank b (u units for 1 cm) with end marks and its length over it"""
    x, t, w, h = b.box(i); y = y or t + h / 2 + 14; a = x + (w - cm * u) / 2
    return [['line', a, y, a + cm * u, y, 'r'], tick(a, y, 11), tick(a + cm * u, y, 11), ['t', x + w / 2, y - 36, words, 'k', 28]]


def ones(L, a, k, d, words, c='b'):
    """k small jumps of 1 from a (d = 1 or -1) with one label"""
    t = L.Y - 4; M = []
    for i in range(k): p, q = L.at(a + d * i), L.at(a + d * (i + 1)); M.append(['path', f'M{n(p)} {n(t)}Q{n((p + q) / 2)} {n(t - 36)} {n(q)} {n(t)}', c])
    return M + [['t', (L.at(a) + L.at(a + d * k)) / 2, t - 40, words, c, 24]]


# ---------- the problems ----------
def back77():
    L = Line(30, 80, 10, top=96)
    return L.svg(), L.jump(77, 67, '−10') + L.jump(67, 57, '−10') + L.jump(57, 47, '−10') + ones(L, 47, 1, -1, '−1') + L.dot(77) + L.dot(46, 'b') + [['t', L.at(77), L.Y + 36, 77, 'r', 24], ['t', L.at(46), L.Y + 36, 46, 'b', 24]]
def on43():
    L = Line(30, 70, 10, top=104)
    return L.svg(), L.jump(43, 53, '+10') + L.jump(53, 63, '+10') + ones(L, 63, 4, 1, '4 ones') + L.dot(43) + L.dot(67, 'b') + [['t', L.at(43), L.Y + 36, 43, 'r', 24], ['t', L.at(67), L.Y + 36, 67, 'b', 24]]
P['g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones.y'] = back77
P['g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones.e'] = on43


def cells(g, i, j, w, h, c): return [box(*g.at(i + a, j + b), g.u, g.u, c) for b in range(h) for a in range(w)]
P['g2-add-fractions.y'] = lambda: cells(Grid(10, 1), 0, 0, 4, 1, 'r') + cells(Grid(10, 1), 4, 0, 5, 1, 'b')
P['g2-calculate-perimeter.y'] = lambda: Grid(16, 7).rect(1, 2, 6, 3, label='6 cm by 3 cm') + Grid(16, 7).rect(8, 2, 7, 2, 'b', '7 cm by 2 cm')


def votes():
    o, at, h = table([170, 270, 150], [['Choice', 'Tally', 'Total'], ['Cat', '', ''], ['Dog', '', ''], ['Fish', '', '']], 58)
    return S(W, h, *o), sum((tally(*at(r, 1), k) + [['t', *at(r, 2), k, 'r', 30]] for r, k in ((1, 3), (2, 5), (3, 2))), [])
P['g2-collect-and-represent-data.y'] = votes


def graph(rows, slots, key, finish, w=130, **k): p = Picto(rows, slots, key, w, **k); return p.pic(), sum((p.draw(r, v, c) for r, v, c in finish), [])
P['g2-collect-and-represent-data.e'] = lambda: graph([('Red', 0), ('Blue', 0), ('Green', 0)], 10, '= 1 vote', [(0, 5, 'r'), (1, 2, 'b'), (2, 4, 'g')], 110, color='white')
P['g2-compare-angles.e'] = lambda: Clock(2).hands(0, 1, 0) + Clock(2).hands(1, 2, 0)


def two_jugs():
    lab = {2 * i: f'{200 * i}' for i in range(1, 6)}; A, B = Jug(90, 10, 150, 290, 1000, 10, lab), Jug(410, 10, 150, 290, 1000, 10, lab)
    return S(W, 344, A.svg(), B.svg(), *[text(j.x + 75, 324, t, 30, bold=True) + text(j.x - 14, 298, 'mL', 24, anchor='end') for j, t in ((A, 'A'), (B, 'B'))]), A.water(800) + B.water(600)
P['g2-compare-capacity-and-volume.e'] = two_jugs
P['g2-compare-units-inches-feet-yards-and-centimetres.e'] = lambda: measured(Blank(1), 0, 6, 62, '6 cm')


def by4(): g = Grid(14, 10); return cells(g, 0, 0, 5, 4, 'r') + cells(g, 0, 5, 7, 4, 'b') + [['t', *g.at(10.5, 2), '20 ÷ 4 = 5', 'r', 32], ['t', *g.at(10.5, 7), '28 ÷ 4 = 7', 'b', 32]]
P['g2-divide-by-4.y'] = by4


def chart(names, top, step, vals): b = Bars(names, top, step, ylab='Votes'); return b.pic(), b.draw(vals)
P['g2-draw-bar-charts.y'] = lambda: chart(['Cat', 'Dog', 'Fish'], 8, 1, [4, 6, 1])
P['g2-draw-bar-charts.e'] = lambda: chart(['Run', 'Swim', 'Bike'], 10, 2, [4, 6, 5])


def keys20():
    b = Blank(2); M = []
    for i, (k, q, c) in enumerate(((5, 4, 'r'), (10, 2, 'b'))):
        x, y, w, h = b.box(i); M += [['t', x + w / 2, y + 44, f'1 circle = {k} children', 'k', 23]] + [disc(x + w / 2 + 62 * (j - (q - 1) / 2), y + 138, 26, c) for j in range(q)]
    return M
P['g2-draw-pictograms.y'] = keys20
P['g2-draw-pictograms.e'] = lambda: graph([('cats', 0), ('dogs', 0), ('fish', 0)], 8, '= 2 pets', [(0, 2, 'r'), (1, 4, 'b'), (2, 3.5, 'g')], 120, color='white')
P['g2-draw-polygons.e'] = lambda: Dots(14, 7).shape([(1, 5), (5, 5), (3, 1)]) + Dots(14, 7).shape([(8, 1), (10, 1), (12, 3), (10, 5), (8, 5), (6, 3)], 'b')


def about():
    L = Line(500, 1000, 500, top=110); return L.svg(), sum(([['arrow', L.at(v), L.Y - 58, L.at(v), L.Y - 8, c], ['t', L.at(v), L.Y - 80, t, c, 28], ['t', L.at(v), L.Y + 34, v, c, 24]] for v, t, c in ((600, 'A', 'r'), (900, 'B', 'b'))), [])
P['g2-estimate-on-a-number-line-to-1000.e'] = about


def fifths():
    s = Scale(5, 50, ('0', '1 kg')); return S(W, 150, s.svg()), sum(([['oval', s.at(i) - 17, s.y - 26, 34, 52, 'r']] + frac(s.at(i), s.y + 62, i, 5) for i in (2, 3, 4)), [])
def bags():
    A, B = Scale(4, 74, ('0', '1 kg'), 100, 580), Scale(4, 224, ('0', '1 kg'), 100, 580)
    return S(W, 292, A.svg(), B.svg(), text(40, 74, 'A', 32, bold=True), text(40, 224, 'B', 32, bold=True)), sum(([['arrow', s.at(i), s.y - 66, s.at(i), s.y - 18, c]] + frac(s.at(i), s.y + 42, i, 4, c, 22) for s, i, c in ((A, 1, 'r'), (B, 3, 'b'))), [])
P['g2-fractions-and-scales.y'] = fifths
P['g2-fractions-and-scales.e'] = bags


def parts():
    A, B = Scale(1, 70, ('0', '1'), 40, 600), Scale(1, 210, ('0', '1'), 40, 600)
    return S(W, 268, A.svg(), B.svg()), sum(([tick(s.at(i, k), s.y, 17, c) for i in range(1, k)] + sum((frac(s.at(i + .5, k), s.y - 36, 1, k, c, 22) for i in range(k)), []) for s, k, c in ((A, 4, 'r'), (B, 5, 'b'))), [])
P['g2-fractions-on-a-number-line.y'] = parts
P['g2-horizontal-and-vertical.e'] = lambda: Grid(14, 7).shape([(1, 1), (1, 5), (5, 5)]) + Grid(14, 7).shape([(7, 1), (7, 5), (12, 5), (11, 2)], 'b')


def lesson_time():
    c = Clock(2); return S(W, c.h + 40, inner(c.svg()), *[text(c.mid(i)[0], c.h + 20, t, 28, bold=True) for i, t in enumerate(('start', 'finish'))]), c.hands(0, 2, 10)[::-1] + c.hands(1, 2, 45)
P['g2-hours-and-minutes-use-start-and-end-times.e'] = lesson_time


def read_bars(names, top, step, vals, title, ylab): b = Bars(names, top, step, vals, title, ylab); return b.pic(), b.nums(vals)
P['g2-interpret-bar-charts.y'] = lambda: read_bars(['cat', 'dog', 'fish', 'bird'], 8, 1, [4, 7, 3, 2], 'Our pets', 'Children')
P['g2-interpret-bar-charts.e'] = lambda: read_bars(['Noor', 'Hamad', 'Sara', 'Ali'], 10, 2, [4, 8, 7, 5], 'Points in a game', 'Points')


def red_cars():
    X = [205 + 104 * i for i in range(4)]
    return S(W, 146, rect(3, 3, 130, 84, HEAD, sw=2.5), rect(133, 3, 504, 84, sw=2.5), text(68, 45, 'red', 30, bold=True), *[circ(x, 45, 32, '#d62828') for x in X]), [['t', x, 122, 2 * (i + 1), 'r', 32] for i, x in enumerate(X)]
P['g2-interpret-pictograms.y'] = red_cars
P['g2-interpret-pictograms.e'] = lambda: graph([('Wednesday', 4), ('Thursday', 2), ('Friday', 0)], 5, '= 10 ice creams', [(2, 2.5, 'r')], 180)


def oblong():
    x, y, w, h = Blank(1).box(0); u = 38; a, b = x + w / 2 - 3 * u - 20, y + h / 2 - 2 * u + 16
    return [['path', f'M{n(a)} {n(b)}h{6 * u}v{4 * u}h{-6 * u}z', 'r'], ['t', a + 3 * u, b - 24, '6 cm', 'k', 28], ['t', a + 6 * u + 48, b + 2 * u, '4 cm', 'k', 28]]
P['g2-measure-and-draw-accurately.y'] = oblong
P['g2-measure-and-draw-accurately.e'] = lambda: measured(Blank(2), 0, 6, 44, '6 cm') + measured(Blank(2), 1, 4, 44, '4 cm')


def one_jug(top, k, lab, v): j = Jug(250, 10, 190, 310, top, k, lab, 28); return S(W, 326, j.svg()), j.water(v)
P['g2-measure-capacity-and-volume-in-litres-and-millilitres.y'] = lambda: one_jug(1000, 5, {1: '200 mL', 2: '400 mL', 3: '600 mL', 4: '800 mL', 5: '1 L'}, 500)
P['g2-measure-capacity-and-volume-in-litres-and-millilitres.e'] = lambda: one_jug(2000, 10, {5: '1 L', 10: '2 L'}, 1400)


def beaker():
    x, w, at = 240, 220, lambda v: 290 - 2.5 * (v - 100); o = [line(q, 24, q, 306, INK, 4) + line(q, 4, q, 14, INK, 4, '3 9') + line(q, 316, q, 328, INK, 4, '3 9') for q in (x, x + w)]
    for v in range(100, 201, 20): e = v in (100, 200); o.append(line(x, at(v), x + (52 if e else 36), at(v), INK, 3.5 if e else 2.8)); o.append(text(x - 16, at(v), f'{v} mL', 30, bold=True, anchor='end') if e else '')
    return S(W, 332, *o), sum(([['oval', x - 10, at(v) - 17, 62, 34, 'r'], ['t', x + 92, at(v), v, 'r', 28]] for v in (120, 140, 160, 180)), [])
P['g2-measure-capacity-and-volume-in-millilitres.e'] = beaker

P['g2-measure-in-centimetres-and-millimetres.y'] = lambda: measured(Blank(1), 0, 6.4, 62, '6 cm and 4 mm')
P['g2-measure-in-centimetres-and-millimetres.e'] = lambda: measured(Blank(2), 0, 4.2, 58, 'A: 4 cm and 2 mm') + measured(Blank(2), 1, 4.7, 58, 'B: 4 cm and 7 mm')


def straws():
    L = Line(0, 15, 1, top=134); return L.svg(), sum(([box(L.at(a), y, L.at(a + 9) - L.at(a), 26, c), ['t', L.at(a + 4.5), y - 18, f'from {a} cm to {a + 9} cm', 'k', 23]] for a, y, c in ((2, 26, 'g'), (6, 88, 'b'))), [])
P['g2-measure-in-metres-and-centimetres.e'] = straws


def arrows_mm():
    L = Line(0, 60, 1, labels=range(0, 61, 10), top=110); return L.svg(), sum(([['arrow', L.at(v), L.Y - 62, L.at(v), L.Y - 12, c], ['t', L.at(v), L.Y - 82, t, c, 28]] for v, t, c in ((15, 'A', 'r'), (25, 'B', 'b'))), [])
P['g2-measure-in-millimetres.e'] = arrows_mm


def cards_lines():
    """number cards, and a box to draw the 2 lines in"""
    b = Blank(2, 130); svg, dy = cards_and(['2', '5', '7'], b); return svg, down(measured(b, 0, 2.5, 46, '25 mm', 78) + measured(b, 1, 5.7, 46, '57 mm', 78), dy)
P['g2-measure-in-millimetres.y'] = cards_lines
