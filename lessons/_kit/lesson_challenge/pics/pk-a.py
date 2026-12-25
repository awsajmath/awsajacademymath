"""PK4, first half: the pictures and marks of data/pk-a.json (see ../lc_draw.py). Big and plain: the children are 4 and do not read.
A drawn thing ("item") is a list of (path, kind): fill = the part to color, line = a thin line, eye = a small dot, a color letter = that color.
art(item) puts it on the empty picture, ink(item, color) draws the same thing as marks, so both always fit."""
from lc_draw import *
P = {}
HEX = dict(r='#d62828', b='#2f6fd1', g='#3f9b3a', y='#f2c300', o='#f28c28', p='#7c4dbc', w='white', n='#a9713c', k=INK, s='#cfe3f5', e='#c9ccd2')
sin, cos, pi = math.sin, math.cos, math.pi


# ---------- shapes as path words ----------
def E(x, y, a, b=None, hole=False): b = b or a; f = 0 if hole else 1; return f'M{n(x - a)} {n(y)}a{n(a)} {n(b)} 0 1 {f} {n(2 * a)} 0a{n(a)} {n(b)} 0 1 {f} {n(-2 * a)} 0z'
def R(x, y, w, h): return f'M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z'
def RR(x, y, w, h, r): q = lambda a, b: f'a{n(r)} {n(r)} 0 0 1 {n(a)} {n(b)}'; return f'M{n(x + r)} {n(y)}h{n(w - 2 * r)}{q(r, r)}v{n(h - 2 * r)}{q(-r, r)}h{n(2 * r - w)}{q(-r, -r)}v{n(2 * r - h)}{q(r, -r)}z'
def G(*p, close=True): return 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in p) + ('z' if close else '')
def seg(*p): return G(*p, close=False)
def star(x, y, r): return G(*[(x + (r if i % 2 == 0 else r * .42) * sin(i * pi / 5), y - (r if i % 2 == 0 else r * .42) * cos(i * pi / 5)) for i in range(10)])


# ---------- items ----------
def art(it, fill='white', sw=3):
    o = ''
    for d, k in it: o += path(d + 'h.1', sw=6) if k == 'eye' else path(d, 'none' if k == 'line' else fill if k == 'fill' else HEX[k], sw=sw)
    return o
def ink(it, c='r'): return [['path', d + 'h.1', 'k'] if k == 'eye' else ['paint', d, c if k in ('fill', 'line') else k] for d, k in it]


def fish(x, y, s): return [(G((x - .24 * s, y), (x - .5 * s, y - .24 * s), (x - .5 * s, y + .24 * s)), 'fill'), (E(x + .08 * s, y, .4 * s, .27 * s), 'fill'), (f'M{n(x + .28 * s)} {n(y - .06 * s)}', 'eye')]
def duck(x, y, s): return [(E(x - .08 * s, y + .16 * s, .4 * s, .25 * s), 'fill'), (G((x + .34 * s, y - .24 * s), (x + .52 * s, y - .13 * s), (x + .34 * s, y - .06 * s)), 'o'), (E(x + .2 * s, y - .16 * s, .2 * s), 'fill'), (f'M{n(x - .28 * s)} {n(y + .12 * s)}q{n(.16 * s)} {n(.18 * s)} {n(.32 * s)} 0', 'line'), (f'M{n(x + .25 * s)} {n(y - .2 * s)}', 'eye')]
def bird(x, y, s): return [(G((x + .34 * s, y - .32 * s), (x + .52 * s, y - .22 * s), (x + .34 * s, y - .15 * s)), 'o'), (E(x - .06 * s, y + .02 * s, .36 * s, .24 * s), 'fill'), (E(x + .2 * s, y - .24 * s, .19 * s), 'fill'), (f'M{n(x + .25 * s)} {n(y - .28 * s)}', 'eye')]
def birdlegs(x, y, s, c='o'): return [['line', x + a * s, y + .25 * s, x + a * s, y + .52 * s, c] for a in (-.16, .06)]
def ball(x, y, r): return [(E(x, y, r), 'fill'), (f'M{n(x - r)} {n(y)}Q{n(x)} {n(y - .7 * r)} {n(x + r)} {n(y)}', 'line'), (f'M{n(x - r)} {n(y)}Q{n(x)} {n(y + .7 * r)} {n(x + r)} {n(y)}', 'line')]
def bag(x, y, s): return [(RR(x - s / 2, y - .36 * s, s, .72 * s, .16 * s), 'fill'), (RR(x - .36 * s, y - .23 * s, .72 * s, .46 * s, .08 * s), 'line')]
def shell(x, y, s):
    b = y + .32 * s; a = [(x + .5 * s * sin(t), b - .72 * s * cos(t)) for t in (-.95, -.45, 0, .45, .95)]
    return [(R(x - .13 * s, b - .06 * s, .26 * s, .14 * s), 'fill'), (f'M{n(x)} {n(b)}L{n(a[0][0])} {n(a[0][1])}Q{n(x)} {n(y - .78 * s)} {n(a[4][0])} {n(a[4][1])}z', 'fill')] + [(seg((x, b), (x + .82 * (p - x), b + .82 * (q - b))), 'line') for p, q in a[1:4]]
def tree(x, y, s): return [(R(x - .08 * s, y, .16 * s, .5 * s), 'o'), (E(x, y - .14 * s, .36 * s), 'fill')]
def apple(x, y, s): return [(E(x, y + .06 * s, .42 * s, .4 * s), 'fill'), (seg((x, y - .3 * s), (x + .05 * s, y - .5 * s)), 'line')]
def banana(x, y, s): return [(f'M{n(x - .46 * s)} {n(y - .22 * s)}Q{n(x - .1 * s)} {n(y + .12 * s)} {n(x + .4 * s)} {n(y - .2 * s)}L{n(x + .48 * s)} {n(y - .12 * s)}Q{n(x)} {n(y + .58 * s)} {n(x - .5 * s)} {n(y - .12 * s)}z', 'fill')]
def car(x, y, s): return [(f'M{n(x - .27 * s)} {n(y)}l{n(.1 * s)} {n(-.2 * s)}h{n(.3 * s)}l{n(.12 * s)} {n(.2 * s)}z', 'y'), (RR(x - .5 * s, y - .02 * s, s, .24 * s, .07 * s), 'fill'), (E(x - .26 * s, y + .22 * s, .1 * s), 'p'), (E(x + .26 * s, y + .22 * s, .1 * s), 'p')]
def house(x, y, s, wall='o'): return [(R(x - .36 * s, y - .06 * s, .72 * s, .5 * s), wall), (G((x - .48 * s, y - .06 * s), (x, y - .46 * s), (x + .48 * s, y - .06 * s)), 'r'), (R(x - .09 * s, y + .16 * s, .18 * s, .28 * s), 'b')]
def shop(x, y, s): return [(R(x - .42 * s, y - .2 * s, .84 * s, .62 * s), 'y')] + [(R(x - .48 * s + .16 * s * i, y - .38 * s, .16 * s, .2 * s), 'ro'[i % 2]) for i in range(6)] + [(R(x - .32 * s, y - .04 * s, .28 * s, .24 * s), 'b'), (R(x + .08 * s, y - .04 * s, .22 * s, .46 * s), 'o')]
def brick(x, y, w, h): return [(R(x - w / 2, y - h / 2, w, h), 'fill'), (seg((x - w / 2, y), (x + w / 2, y)), 'line'), (seg((x, y - h / 2), (x, y)), 'line'), (seg((x - w / 4, y), (x - w / 4, y + h / 2)), 'line'), (seg((x + w / 4, y), (x + w / 4, y + h / 2)), 'line')]
def feather(x, y, s): a = lambda p, q: f'{n(x + p * s)} {n(y + q * s)}'; return [(f'M{a(-.36, .3)}Q{a(-.3, -.2)} {a(.14, -.38)}L{a(.16, -.31)}L{a(.24, -.42)}Q{a(.34, -.46)} {a(.44, -.46)}Q{a(.42, -.3)} {a(.36, -.2)}L{a(.24, -.16)}L{a(.31, -.09)}Q{a(.14, .24)} {a(-.36, .3)}z', 'fill'), (f'M{a(-.48, .44)}L{a(.3, -.28)}', 'line')] + [(f'M{a(t, -.92 * t)}L{a(t + .02 + p, -.92 * t - .16 + q)}', 'line') for t in (-.2, -.06, .08, .2) for p, q in ((0, 0), (.16, .15))]
def pencil(x, y, L, h): a = x - L / 2; return [(R(a, y - h / 2, L - h, h), 'fill'), (R(a, y - h / 2, h * .5, h), 'r'), (G((a + L - h, y - h / 2), (a + L, y), (a + L - h, y + h / 2)), 'o')]
def cat(x, y, s): return [(R(x + a * s, y + .1 * s, .07 * s, .34 * s), 'fill') for a in (-.36, -.24, .08, .2)] + [(f'M{n(x - .36 * s)} {n(y)}Q{n(x - .56 * s)} {n(y - .1 * s)} {n(x - .46 * s)} {n(y - .36 * s)}L{n(x - .4 * s)} {n(y - .34 * s)}Q{n(x - .44 * s)} {n(y - .14 * s)} {n(x - .3 * s)} {n(y - .06 * s)}z', 'fill'), (E(x - .05 * s, y + .04 * s, .36 * s, .17 * s), 'fill'),
    (G((x + .14 * s, y - .2 * s), (x + .15 * s, y - .44 * s), (x + .29 * s, y - .32 * s)), 'fill'), (G((x + .33 * s, y - .32 * s), (x + .47 * s, y - .44 * s), (x + .48 * s, y - .2 * s)), 'fill'), (E(x + .31 * s, y - .14 * s, .19 * s), 'fill'), (f'M{n(x + .24 * s)} {n(y - .17 * s)}', 'eye'), (f'M{n(x + .38 * s)} {n(y - .17 * s)}', 'eye')]
def button(x, y, r, square, holes):
    h = [(0, -.32), (0, .32)] if holes == 2 else [(-.3, -.3), (.3, -.3), (-.3, .3), (.3, .3)]
    return [((RR(x - r, y - r, 2 * r, 2 * r, r * .2) if square else E(x, y, r)) + ''.join(E(x + a * r, y + b * r, r * .15, hole=True) for a, b in h), 'fill')]


# ---------- other helpers ----------
DICE = {0: [], 1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}
def dice(k, x, y, u): return [(x + a * u, y + b * u) for a, b in DICE[k]]
def spots(pts, r, fill=INK): return ''.join(circ(x, y, r, fill) for x, y in pts)
def black(pts, r=12): return [['path', ''.join(E(x, y, q) for q in ([r - 3, r - 8] if r > 9 else [r - 3])) + f'M{n(x)} {n(y)}h.1', 'k'] for x, y in pts]
def nums(a, y, x0=0, w=W, size=46): p = w / len(a); return ''.join(text(x0 + p * (i + .5), y, v, size, bold=True) for i, v in enumerate(a))
def numring(a, v, y, x0=0, w=W, size=46, c='r'): p = w / len(a); q = max(62, len(str(v)) * size * .62 + 26); return ['ring', x0 + p * (a.index(v) + .5) - q / 2, y - 31, q, 62, c]
def cells(g, L, c): return [['paint', R(*g.at(i, j), g.u, g.u), c] for i, j in L]
def frame10(x, y, u, k=0): return ''.join(rect(x + u * (i % 5), y + u * (i // 5), u, u) for i in range(10)) + ''.join(circ(*at10(x, y, u, i), u * .36, HEX['r']) for i in range(k))
def at10(x, y, u, i): return x + u * (i % 5 + .5), y + u * (i // 5 + .5)
def tower(x, base, k, u): return ''.join(rect(x, base - u * (i + 1), u, u) for i in range(k))
def L(x1, y1, x2, y2, c='r'): return ['line', x1, y1, x2, y2, c]


def _kit():
    import render_sheet2, defs._pk_a, defs._pk_b10, defs._pk_b9d, defs._pk_b4
    return defs._pk_a, defs._pk_b10, defs._pk_b9d, defs._pk_b4
def pics(*a):
    """pictures of the lessons, (name, x, y, size)"""
    A, B, _, _ = _kit(); o = ''.join(B.draw(k, x, y, s) for k, x, y, s in a); return put(f'<svg viewBox="0 0 640 400" xmlns="http://www.w3.org/2000/svg">{o}</svg>', 0, 0, w=640)


# ---------- 1 more, 1 less ----------
def _less():
    b = Blank(1); at = [(195, 70), (320, 70), (445, 70), (255, 180), (385, 180)]
    return b.svg(), sum((ink(fish(x, y, 105), 'o') for x, y in at), []) + [['x', 337, 140, 96, 80]]
P['pk-1-less.y'] = _less
def _less_e():
    u, X, K = 46, [70, 218, 366, 514], [4, 1, 5, 2]
    return S(W, 252, line(20, 240, 620, 240), *[tower(x, 240, k, u) for x, k in zip(X, K)]), [['ring', X[i] - 14, 240 - u * K[i] - 7, u + 28, u * K[i] + 14, 'r'] for i in (0, 2)]
P['pk-1-less.e'] = _less_e
P['pk-1-more.y'] = lambda: cells(Grid(5, 1), [(0, 0), (1, 0), (2, 0)], 'r') + cells(Grid(5, 1), [(3, 0)], 'b')


# ---------- 3-D shapes ----------
def cube(x, y, s, extra=()): a, d = s * .74, s * .26; X, Y = x - s / 2, y - s / 2; return [(G((X, Y + d), (X + d, Y), (X + s, Y), (X + a, Y + d)), 'fill'), (G((X + a, Y + d), (X + s, Y), (X + s, Y + a), (X + a, Y + s)), 'fill'), (R(X, Y + d, a, a), 'fill')] + list(extra)
def cyl(x, y, w, h, e): return [(f'M{n(x - w / 2)} {n(y - h / 2)}v{n(h)}a{n(w / 2)} {n(e)} 0 0 0 {n(w)} 0v{n(-h)}z', 'fill'), (E(x, y - h / 2, w / 2, e), 'fill')]
def _solids():
    X, Y, s = [110, 320, 530], [80, 232], 124; a, d = s * .74, s * .26; gx, gy = X[1] - s / 2, Y[0] - s / 2 + 6
    gift = cube(X[1], Y[0] + 6, s, [(R(gx + a / 2 - 8, gy + d, 16, a), 'r'), (G((gx + a / 2 - 8, gy + d), (gx + a / 2 - 8 + d, gy), (gx + a / 2 + 8 + d, gy), (gx + a / 2 + 8, gy + d)), 'r'), (E(gx + a / 2 + d / 2 - 15, gy + 5, 15, 9), 'r'), (E(gx + a / 2 + d / 2 + 15, gy + 5, 15, 9), 'r')])
    can = cyl(X[2], Y[0], 92, 104, 15); cy = Y[0]
    can += [(f'M{X[2] - 46} {cy - 28}a46 15 0 0 0 92 0v44a46 15 0 0 1 -92 0z', 'fill'), (E(X[2] + 8, cy - 52, 15, 5), 'line')]
    o = E(X[0], Y[1], 58); orange = art([(o, 'fill'), (f'M{X[0]} {Y[1] - 50}q8 -30 38 -24q-8 26 -38 24z', 'g')]) + ''.join(circ(X[0] + p, Y[1] + q, 1.6, INK, sw=1) for p, q in [(-28, -8), (-10, 20), (22, 6), (8, -16), (-24, 26), (28, 30), (4, 40), (-40, 8)])
    x, y = X[1], Y[1]; drum = art(cyl(x, y + 8, 138, 70, 22)) + path(G(*[(x - 69 + 23 * i, y - 12 + 14 * sin(pi * i / 6) + (0 if i % 2 == 0 else 48 + 6 * sin(pi * i / 6))) for i in range(7)], close=False), sw=2.5) + ''.join(line(x + p, y - 34, x + q, y - 62, HEX['n'], 6) + circ(x + p, y - 32, 6, HEX['n']) for p, q in ((-14, -58), (14, 58)))
    c = cube(X[2], Y[1], 112); X0, Y0, A, D = X[2] - 56, Y[1] - 56, 112 * .74, 112 * .26
    die = art(c) + spots(dice(5, X0 + A / 2, Y0 + D + A / 2, 23), 7) + f'<ellipse cx="{n(X0 + (A + D) / 2)}" cy="{n(Y0 + D / 2)}" rx="8" ry="5" fill="{INK}"/>' + ''.join(f'<ellipse cx="{n(X0 + A + D * q)}" cy="{n(Y0 + D + A * t - D * q)}" rx="4.5" ry="7" fill="{INK}"/>' for q, t in ((.3, .25), (.7, .75)))
    B = ball(X[0], Y[0] + 4, 58)
    return S(W, 304, art(B), art(gift), art(can), orange, drum, die), ink(B, 'b') + ink(gift, 'y') + ink(can, 'g')
P['pk-3-d-shapes-in-the-environment.y'] = _solids


# ---------- adding, bonds ----------
def _add():
    b = lambda x: rect(x, 40, 290, 150, rx=16); pt = lambda x, i: (x + 60 + 85 * (i % 3), 82 + 66 * (i // 3))
    return S(W, 262, text(158, 20, 'First', 28), text(482, 20, 'Then more', 28), b(13), b(337), *[art(ball(*pt(13, i), 27), HEX['o']) for i in range(6)], nums([7, 8, 9], 228, 120, 400)), ink(ball(*pt(337, 0), 27), 'r') + ink(ball(*pt(337, 1), 27), 'r') + [numring([7, 8, 9], 8, 228, 120, 400)]
P['pk-add-more.e'] = _add
def _parts3():
    x = lambda i: 34 + 63.5 * i; ln = lambda i: (x(i - 1) + x(i)) / 2
    return S(W, 150, *[art(duck(x(i), 60, 54), HEX['y'], 2.5) for i in range(10)]), [L(ln(5), 8, ln(5), 142), L(ln(8), 8, ln(8), 142)] + [['t', (x(a) + x(b)) / 2, 122, t, 'r', 32] for a, b, t in ((0, 4, 5), (5, 7, 3), (8, 9, 2))]
P['pk-bonds-to-10-3-parts.y'] = _parts3
P['pk-build-numbers-beyond-10-10-13.e'] = lambda: (S(W, 206, frame10(5, 6, 60, 10), frame10(335, 6, 60), nums([11, 12, 13], 170, 100, 440)), [disc(*at10(335, 6, 60, i), 21.6, 'y') for i in range(3)] + [numring([11, 12, 13], 13, 170, 100, 440)])
def _teens():
    u, x0, a = 60, 20, [4, 6, 7, 9]; X = [100 + 120 * i for i in range(4)]
    return S(W, 246, *[rect(x, 8, 80, 82, CARD, rx=10) + text(x + 40, 49, k, 46, bold=True) for x, k in zip(X, a)], *[rect(x0 + u * i, y, u, u) for i in range(10) for y in (108, 180)]), [['ring', X[1] - 7, 2, 94, 94, 'r']] + [['paint', R(x0 + u * i, 108, u, u), 'y'] for i in range(10)] + [['paint', R(x0 + u * i, 180, u, u), 'b'] for i in range(6)]
P['pk-build-numbers-beyond-10-14-20.y'] = _teens
def _join(cont, h=126):
    """4 cards, 2 and 2: a red line joins the 2 on the left, a blue line the 2 on the right. cont(i, x, y) = what is on card i"""
    X, Y = [168, 472], [3 + h / 2, 57 + 1.5 * h]; pt = [(X[i % 2], Y[i // 2]) for i in range(4)]
    return S(W, 2 * h + 60, *[rect(x - 118, y - h / 2, 236, h, rx=22) + cont(i, x, y) for i, (x, y) in enumerate(pt)]), [L(X[0], Y[0] + h / 2, X[0], Y[1] - h / 2, 'r'), L(X[1], Y[0] + h / 2, X[1], Y[1] - h / 2, 'b')]
P['pk-combine-2-groups.e'] = lambda: _join(lambda i, x, y: ''.join(art(shell(x + 55 * (j - ([3, 1, 2, 4][i] - 1) / 2), y + 4, 50), '#f7c59f', 2.5) for j in range([3, 1, 2, 4][i])))
P['pk-composition.e'] = lambda: _join(lambda i, x, y: spots(dice([2, 1, 2, 3][i], x, y, 32), 13))


# ---------- shapes ----------
P['pk-combine-shapes-with-4-sides.y'] = lambda: cells(Grid(10, 4), [(1, 1), (2, 1)], 'r') + cells(Grid(10, 4), [(5 + i, 1 + j) for i in range(3) for j in range(2)], 'b')
P['pk-combine-shapes-with-4-sides.e'] = lambda: (S(W, 256, rect(40, 8, 240, 240), rect(360, 8, 240, 240)), [L(160, 8, 160, 248), L(360, 128, 600, 128)])
P['pk-compare-circles-and-triangles.y'] = lambda: Dots(12, 6).shape([(1, 1), (1, 3), (3, 3)], 'r') + Dots(12, 6).shape([(6, 5), (10, 5), (8, 0)], 'b')
P['pk-compare-circles-and-triangles.e'] = lambda: [['path', E(170, 75, 44), 'r'], ['path', E(420, 180, 50), 'r'], ['path', G((250, 115), (350, 115), (300, 28)), 'b'], ['path', G((420, 105), (510, 105), (510, 28)), 'b'], ['path', G((135, 225), (325, 225), (210, 150)), 'b']]
def _tri2():
    w, h, y = 280, 236, 246; t = lambda x: poly([(x, y), (x + w, y), (x + w / 2, y - h)]); q = .5
    return S(W, 252, t(20), t(340)), [L(20 + w / 2, y - h, 20 + w / 2, y), L(340 + w / 2 - w / 2 * q, y - h + h * q, 340 + w / 2 + w / 2 * q, y - h + h * q)]
P['pk-compose-shapes.y'] = _tri2
def _strips():
    s = 166; h = s * 3 ** .5 / 2; x0 = (W - 3.5 * s) / 2; tri = lambda i, y: [(x0 + i * s / 2, y + (h if i % 2 == 0 else 0)), (x0 + (i + 2) * s / 2, y + (h if i % 2 == 0 else 0)), (x0 + (i + 1) * s / 2, y + (0 if i % 2 == 0 else h))]
    return S(W, 2 * h + 40, *[poly(tri(i, y)) for y in (6, h + 34) for i in range(6)]), [['paint', G(*tri(i, 6)), 'r'] for i in (0, 1)] + [['paint', G(*tri(i, h + 34)), 'b'] for i in (0, 1, 2)]
P['pk-compose-shapes.e'] = _strips
P['pk-decompose-shapes.y'] = lambda: (S(W, 206, rect(10, 8, 290, 190), rect(340, 8, 290, 190)), [L(10, 198, 300, 8), L(485, 8, 485, 198)])
P['pk-decompose-shapes.e'] = lambda: (S(W, 256, rect(80, 8, 480, 240)), [L(240, 8, 240, 248), L(400, 8, 400, 248)])


# ---------- compare amounts, capacity, height, length, mass, size ----------
def plate(x, y, r): return circ(x, y, r, sw=3) + circ(x, y, r * .8, stroke='#9aa3ad', sw=2)
def _plates():
    o = lambda k, x, y, u: dice(k, x, y, u); date = lambda p: oval(*p, 8.5, 14, '#7a3e1d'); X = [66 + 127 * i for i in range(5)]; K = [2, 5, 3, 4, 1]; r = 59
    return S(W, 266, text(222, 68, 'Ali', 32, anchor='end'), plate(320, 68, 64), *[date(p) for p in o(4, 320, 68, 23)], line(20, 140, 620, 140, '#9aa3ad', 2.5, '10 8'), *[plate(x, 204, r) + ''.join(date(p) for p in o(k, x, 204, 23)) for x, k in zip(X, K)]), [['paint', E(X[i], 204, r) + ''.join(E(*p, 10, 15.5, hole=True) for p in o(K[i], X[i], 204, 23)), 'y'] for i in (0, 2, 4)]
P['pk-compare-amounts.e'] = _plates


def cup(x, base, h):
    """a cup with a handle, h high (w = h)"""
    w = h * .84; T = base - h; return [f'M{n(x - w / 2)} {n(T)}L{n(x + w / 2)} {n(T)}L{n(x + w * .34)} {n(base)}L{n(x - w * .34)} {n(base)}z', f'M{n(x + w * .47)} {n(T + h * .16)}q{n(h * .3)} {n(-h * .02)} {n(h * .25)} {n(h * .27)}q{n(-h * .04)} {n(h * .2)} {n(-h * .29)} {n(h * .21)}']
P['pk-compare-capacity.y'] = lambda: (S(W, 256, line(20, 246, 620, 246, '#9aa3ad', 3), path(cup(300, 245, 124)[1], sw=7), path(cup(300, 245, 124)[0], '#cfe3f5', sw=3.5)), [['path', d, 'r'] for d in cup(105, 242, 66)] + [['path', d, 'b'] for d in cup(498, 242, 206)])
def vess(kind, x, base):
    G_ = '#eaf4fd'; p = lambda d, f=G_: path(d, f, sw=3.5)
    if kind == 'glass': return p(G((x - 34, base - 92), (x + 34, base - 92), (x + 26, base), (x - 26, base)))
    if kind == 'tall': return p(G((x - 23, base - 128), (x + 23, base - 128), (x + 18, base), (x - 18, base)))
    if kind == 'bowl': return p(f'M{x - 56} {base - 58}h112q-4 58 -40 58h-32q-36 0 -40 -58z')
    if kind == 'mug': return path(f'M{x + 26} {base - 52}q30 0 26 20q-2 18 -28 18', sw=6) + p(RR(x - 40, base - 66, 68, 66, 7))
    if kind == 'vase': return p(f'M{x - 24} {base - 122}h48q-14 26 2 48q34 44 -6 74h-40q-40 -30 -6 -74q16 -22 2 -48z')
    return path(f'M{x + 36} {base - 96}q30 0 24 34q-4 30 -28 30', sw=7) + p(f'M{x - 54} {base - 124}L{x - 32} {base - 112}H{x + 40}L{x + 36} {base}H{x - 40}L{x - 38} {base - 100}z')
def scoop(x, y, w=40): h = w * .84; return G((x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w * .34, y + h / 2), (x - w * .34, y + h / 2))
def scoops(x, y, k, c='#a9d3f2'): return ''.join(path(scoop(x + 44 * (j - (k - 1) / 2), y), c, sw=2.5) for j in range(k))
P['pk-compare-capacity-spring.y'] = lambda: (S(W, 226, vess('glass', 90, 134), vess('bowl', 290, 134), vess('jug', 508, 134), scoops(90, 178, 2), scoops(290, 178, 3), rect(394, 148, 240, 66, rx=12)), [['paint', scoop(514 + 45 * (j - 2), 181), 'b'] for j in range(5)])
def _hold():
    X, K = [52, 176, 304, 430, 566], [2, 4, 1, 3, 5]; o = ''
    for x, k in zip(X, K): o += ''.join(path(scoop(x + 38 * (j % 3 - (min(3, k - j // 3 * 3) - 1) / 2), 176 + 40 * (j // 3), 34), '#a9d3f2', sw=2.5) for j in range(k))
    return S(W, 246, *[vess(k, x, 144) for k, x in zip(('tall', 'bowl', 'mug', 'vase', 'jug'), X)], o), [['ring', X[i] - 62 - 5 * (i == 4), 6, 124 + 12 * (i == 4), 234, 'r'] for i in (1, 3, 4)]
P['pk-compare-capacity-spring.e'] = _hold
P['pk-compare-height.y'] = lambda: [['path', G(*[Grid(11, 7).at(*p) for p in ((i, 7), (i, 7 - h), (i + 1, 7 - h), (i + 1, 7))]), 'b'] for i, h in ((1, 2), (5, 4))] + cells(Grid(11, 7), [(9, j) for j in range(1, 7)], 'r')
P['pk-explore-height.y'] = lambda: cells(Grid(11, 7), [(i, j) for i in (2, 5) for j in range(2, 7)], 'r') + cells(Grid(11, 7), [(8, 5), (8, 6)], 'b')
def _ribbons():
    u, x, K = 72, 24, [5, 7, 3, 6, 5, 8]; r = lambda i: R(x, 8 + 48 * i, u * K[i], 34)
    return S(W, 296, *[path(r(i), HEX['r'] if i == 0 else 'white') for i in range(6)], line(x, 3, x, 293, INK, 6)), [['paint', r(i), 'y'] for i in (1, 3, 5)]
P['pk-compare-length.y'] = _ribbons
def _light(): b = Blank(2); (x, y, w, h), (X, *_) = b.box(0), b.box(1); return ink(feather(x + w / 2, y + h / 2, 170), 'b') + ink(pencil(X + w / 2, y + h / 2, 230, 38), 'y')
P['pk-compare-mass.y'] = _light
def _balance():
    pan = lambda x, y: path(f'M{x - 108} {y}h216q-14 24 -50 24h-116q-36 0 -50 -24z', '#c9ccd2')
    leaf = [('M440 104Q470 44 560 66Q540 128 440 104z', 'fill'), ('M424 110L520 80', 'line')]
    return S(W, 300, poly([(320, 166), (276, 290), (364, 290)], '#c9ccd2'), line(130, 212, 510, 128, INK, 9), circ(320, 170, 10, INK), pan(130, 200), pan(510, 116), line(20, 292, 620, 292, '#9aa3ad', 3)), ink(brick(130, 164, 150, 68), 'o') + ink(leaf, 'g')
P['pk-compare-mass-spring.y'] = _balance
P['pk-compare-size.y'] = lambda: ink(ball(145, 125, 28), 'r') + ink(ball(245, 125, 54), 'r') + ink(ball(420, 125, 94), 'r')
def _stars():
    K = [24, 62, 28, 42, 58, 22]; gap = (W - 8 - 2 * .951 * sum(K)) / 5; X, x = [], 4
    for r in K: X.append(x + .951 * r); x += 2 * .951 * r + gap
    return S(W, 266, rect(258, 4, 124, 112, CARD, rx=14), path(star(320, 64, 42), HEX['r']), *[path(star(a, 202, r), 'white') for a, r in zip(X, K)]), [['paint', star(X[i], 202, K[i]), 'y'] for i in (0, 2, 5)]
P['pk-compare-size.e'] = _stars


# ---------- dominoes, dots, parts ----------
def dom(x, y, a, fill='white'): return rect(x, y, 2 * a, a, fill, rx=a * .13) + line(x + a, y + a * .1, x + a, y + a * .9)
def halves(x, y, a, p, q): return dice(p, x + a / 2, y + a / 2, a * .27) + dice(q, x + 1.5 * a, y + a / 2, a * .27)
P['pk-compare-numbers-to-10.y'] = lambda: (S(W, 162, dom(5, 6, 150), dom(335, 6, 150)), black(halves(5, 6, 150, 5, 3) + halves(335, 6, 150, 4, 4), 14))
def _doubles():
    a = 98; at = [(9 + 213 * (i % 3), 6 + 118 * (i // 3)) for i in range(6)]; V = [(1, 1), (2, 3), (3, 3), (1, 3), (4, 4), (2, 4)]
    return S(W, 230, *[dom(*p, a) + spots(halves(*p, a, *v), 9) for p, v in zip(at, V)]), [m for i in (0, 2, 4) for m in (['paint', RR(*at[i], 2 * a, a, a * .13) + ''.join(E(*q, 10.5, hole=True) for q in halves(*at[i], a, *V[i])), 'y'], ['paint', seg((at[i][0] + a, at[i][1] + a * .1), (at[i][0] + a, at[i][1] + a * .9)), 'y'])]
P['pk-double-to-8-find-a-double.y'] = _doubles
def _dbl(): t = _kit()[3].thumbs; return S(W, 230, put(t(True), 34, 2, w=62), text(106, 34, 'Double', 30, anchor='start'), put(t(False), 344, 2, w=62), text(416, 34, 'Not double', 30, anchor='start'), dom(5, 74, 150), dom(335, 74, 150)), black(halves(5, 74, 150, 2, 2) + halves(335, 74, 150, 1, 4), 14)
P['pk-double-to-8-find-a-double.e'] = _dbl


def hoop(x, y, a, b): return oval(x, y, a, b, 'white', HEX['b'], 9)
P['pk-composition-of-1-5.y'] = lambda: (S(W, 270, hoop(230, 135, 180, 126)), sum((ink(bag(x, y, 74), 'r') for x, y in ((160, 95), (290, 95), (228, 185), (500, 85), (550, 185))), []))
P['pk-composition-of-1-5.e'] = lambda: (S(W, 300, hoop(230, 115, 180, 106), *[art(bag(x, y, 74), HEX['r']) for x, y in ((500, 70), (550, 160))], nums([3, 4, 5], 264, 120, 400)), ink(bag(170, 115, 74), 'r') + ink(bag(290, 115, 74), 'r') + [numring([3, 4, 5], 4, 264, 120, 400)])
def _frogs():
    x = lambda i: 76 + 122 * i; f = lambda k: x(k) - 61
    return S(W, 236, rect(4, 4, 632, 108, rx=16), rect(4, 124, 632, 108, rx=16), pics(*[('frog', x(i), y, 88) for y in (58, 178) for i in range(5)])), [L(f(1), 8, f(1), 108), L(f(3), 128, f(3), 228)]
P['pk-composition-of-4-and-5.y'] = _frogs


def bug(x, y, r):
    o = ''.join(line(x + k * r * .8, y + r * d, x + k * r * 1.3, y + r * (d + (j - 1) * .12), INK, 6) for k in (-1, 1) for j, d in enumerate((-.4, .05, .5)))
    return o + circ(x, y - r * .92, r * .42, INK) + ''.join(line(x + k * r * .2, y - r * 1.2, x + k * r * .42, y - r * 1.46, INK, 5) for k in (-1, 1)) + circ(x, y, r, '#f9c9c4', sw=4) + line(x, y - r, x, y + r, INK, 4)
def wing(x, y, r, k, m): return [(x + k * r * a, y + r * b) for a, b in {2: [(.42, -.35), (.42, .35)], 3: [(.35, -.5), (.62, 0), (.35, .5)], 4: [(.3, -.45), (.68, -.25), (.3, .45), (.68, .25)], 5: [(.26, -.55), (.72, -.32), (.46, 0), (.26, .55), (.72, .32)]}[m]]
P['pk-composition-of-6-7-and-8.y'] = lambda: (S(W, 350, nums([6, 7, 8], 36, 120, 400), bug(320, 232, 108)), [numring([6, 7, 8], 7, 36, 120, 400)] + black(wing(320, 232, 108, -1, 4) + wing(320, 232, 108, 1, 3), 14))
P['pk-doubles-to-10-make-a-double.y'] = lambda: (S(W, 286, bug(165, 168, 110), bug(475, 168, 110)), black([p for x, m in ((165, 2), (475, 5)) for k in (-1, 1) for p in wing(x, 168, 110, k, m)], 14))
P['pk-composition-to-10.y'] = lambda: (S(W, 246, *[plate(x, 84, 78) + spots(dice(k, x, 84, 32), 12) for x, k in ((110, 2), (320, 3), (530, 5))], nums(list(range(4, 11)), 208)), [numring(list(range(4, 11)), v, 208) for v in (5, 7, 8)])


def _seven():
    o, M = '', []; X = lambda b, i: 5 + 326 * b + 50 + 68 * i; Y = (62, 142)
    for b in (0, 1): o += rect(5 + 326 * b, 5, 304, 194, rx=16) + spots([(X(b, i), Y[0]) for i in range(4)] + [(X(b, i), Y[1]) for i in range(3)], 17)
    return S(W, 204, o), [['ring', X(0, 0) - 32, 30, 268, 64, 'r'], ['ring', X(0, 0) - 32, 110, 200, 64, 'b'], ['ring', X(1, 0) - 32, 28, 59, 148, 'r'], ['ring', X(1, 1) - 29, 28, 197, 148, 'b']]
P['pk-conceptual-subitising.y'] = _seven
def _sevens():
    X = [4 + 128 * i for i in range(5)]; V = [(5, 2), (3, 3), (4, 3), (6, 2), (6, 1)]; at = lambda i: dice(V[i][0], X[i] + 60, 66, 27) + dice(V[i][1], X[i] + 60, 176, 27)
    return S(W, 232, *[rect(x, 5, 120, 222, rx=12) + spots(at(i), 11) for i, x in enumerate(X)]), [['paint', RR(X[i], 5, 120, 222, 12) + ''.join(E(*p, 12.5, hole=True) for p in at(i)), 'y'] for i in (0, 2, 4)]
P['pk-conceptual-subitising.e'] = _sevens
def _nine():
    at = lambda x: [(x + 58 * (i % 3 - 1), 132 + 58 * (i // 3 - 1)) for i in range(9)]
    return S(W, 264, *[circ(x, 132, 126, sw=3.5) + spots(at(x), 23, 'white') for x in (160, 480)]), [disc(*p, 23, 'r' if i < k else 'b') for x, k in ((160, 6), (480, 5)) for i, p in enumerate(at(x))]
P['pk-conceptual-subitising-to-10.e'] = _nine
P['pk-conceptual-subitising-to-5.e'] = lambda: (S(W, 292, oval(320, 110, 230, 104, sw=3.5), oval(320, 110, 190, 78, stroke='#9aa3ad', sw=2), nums([3, 4, 5], 256, 120, 400)), [disc(x, y, 19, 'r') for x, y in ((205, 135), (240, 80), (275, 135), (420, 110))] + [numring([3, 4, 5], 4, 256, 120, 400)])


# ---------- number patterns ----------
P['pk-continue-patterns-beyond-10-10-13.e'] = lambda: (S(W, 288, *[text(x + 153, 20, t, 28) + rect(x, 42, 306, 242, rx=14) + frame10(x + 18, 54, 54, 10) + frame10(x + 18, 172, 54) for x, t in ((3, 'My number'), (331, 'The number after'))]), [disc(*at10(21, 172, 54, 0), 19.4, 'y')] + [disc(*at10(349, 172, 54, i), 19.4, 'y') for i in (0, 1)])
def _stairs():
    u, base, X = 17.6, 356, [46 + 91.3 * i for i in range(7)]
    return S(W, 398, line(10, base, 630, base), *[tower(x - u / 2, base, 14 + i, u) + line(x - u / 2 - 6, base - 10 * u, x + u / 2 + 6, base - 10 * u, INK, 4) + text(x, 378, 14 + i, 32, bold=True) for i, x in enumerate(X)]), [['paint', R(X[i] - u / 2, base - u * (j + 1), u, u), 'b'] for i in (1, 3) for j in range(14 + i)] + [['ring', X[2] - 30, base - 16 * u - 10, 60, 16 * u + 48, 'r']]
P['pk-continue-patterns-beyond-10-14-20.y'] = _stairs


# ---------- shape pictures, patterns ----------
def _mine(): b = Blank(2); return sum(([['path', R(x + 86, 100, 130, 118), 'b'], ['path', G((x + 86, 100), (x + 151, 18), (x + 216, 100)), 'r'], ['path', E(x + 151, 159, 32), 'g']] for x in (b.box(0)[0], b.box(1)[0])), [])
P['pk-copy-2-d-shape-pictures.y'] = _mine
def _house2():
    H = lambda x: [(R(x - 100, 116, 200, 164), 'y'), (G((x - 130, 116), (x, 8), (x + 130, 116)), 'r'), (R(x - 72, 180, 62, 100), 'b'), (E(x + 48, 192, 30), 'g')]
    return S(W, 288, *[path(d, 'white') for x in (155, 485) for d, _ in H(x)]), [['paint', d, c] for x in (155, 485) for d, c in H(x)]
P['pk-copy-2-d-shape-pictures.e'] = _house2
P['pk-copy-and-continue-patterns.y'] = lambda: [m for i in range(9) for m in cells(Grid(9, 1), [(i, 0)], 'rbb'[i % 3])]
P['pk-explore-own-pattern-rules.y'] = lambda: [m for i in range(12) for m in cells(Grid(12, 1), [(i, 0)], 'rrg'[i % 3])]
P['pk-copy-and-continue-patterns.e'] = lambda: (S(W, 196, *[line(4, y, 636, y, '#777', 5) + ''.join(circ(40 + 70 * i, y, 32, HEX['rbw'[i % 3]]) for i in range(9)) for y in (46, 150)]), [disc(40 + 70 * i, y, 32, c) for y, c in ((46, 'b'), (150, 'r')) for i in (2, 5, 8)])


def kid(x, base, kind):
    """a child, about 130 high, doing one action"""
    skin, top, leg = '#e9b98f', HEX['b'], '#4a4f57'; limb = lambda d, c, w: path(d, sw=w + 4) + path(d, stroke=c, sw=w); o = ''; b = base
    if kind == 'jump': b = base - 24; o += limb(f'M{x - 9} {b - 48}L{x - 26} {b - 28}L{x - 18} {b - 8}', leg, 12) + limb(f'M{x + 9} {b - 48}L{x + 26} {b - 28}L{x + 18} {b - 8}', leg, 12) + limb(f'M{x - 14} {b - 82}L{x - 42} {b - 112}', skin, 9) + limb(f'M{x + 14} {b - 82}L{x + 42} {b - 112}', skin, 9)
    elif kind == 'stomp': o += limb(f'M{x - 9} {b - 48}V{b - 5}', leg, 12) + limb(f'M{x + 8} {b - 48}L{x + 38} {b - 46}L{x + 36} {b - 20}', leg, 12) + limb(f'M{x - 14} {b - 82}L{x - 36} {b - 62}', skin, 9) + limb(f'M{x + 14} {b - 82}L{x + 38} {b - 70}', skin, 9) + ''.join(line(x + 36 + q * 12, b - 6 + abs(q) * -2, x + 36 + q * 18, b + 2 - abs(q) * 2, HEX['r'], 4) for q in (-1, 1)) + line(x + 36, b - 8, x + 36, b + 2, HEX['r'], 4)
    else: o += limb(f'M{x - 9} {b - 48}V{b - 5}', leg, 12) + limb(f'M{x + 9} {b - 48}V{b - 5}', leg, 12)
    if kind == 'turn': o += limb(f'M{x - 14} {b - 82}L{x - 44} {b - 76}', skin, 9) + limb(f'M{x + 14} {b - 82}L{x + 44} {b - 76}', skin, 9)
    o += path(f'M{x - 15} {b - 92}h30l5 50h-40z', top)
    if kind == 'clap': o += limb(f'M{x - 15} {b - 84}L{x - 27} {b - 62}L{x - 4} {b - 66}', skin, 9) + limb(f'M{x + 15} {b - 84}L{x + 27} {b - 62}L{x + 4} {b - 66}', skin, 9) + ''.join(line(x + p, b - 80, x + p * 1.7, b - 88, HEX['y'], 4) for p in (-6, 6)) + line(x, b - 80, x, b - 90, HEX['y'], 4)
    o += circ(x, b - 110, 21, skin) + path(f'M{x - 21} {b - 112}Q{x} {b - 152} {x + 21} {b - 112}Q{x} {b - 128} {x - 21} {b - 112}z', '#4a2f1b', sw=2) + circ(x - 7, b - 109, 2, INK, sw=1) + circ(x + 7, b - 109, 2, INK, sw=1) + path(f'M{x - 7} {b - 101}q7 6 14 0', sw=2)
    if kind == 'jump': o += line(x - 22, base + 2, x + 22, base + 2, '#9aa3ad', 5) + ''.join(path(f'M{x + q * 52} {base - 18}v-34m-8 10l8 -10l8 10', stroke=HEX['r'], sw=4) for q in (-1, 1))
    if kind == 'turn': o += path(f'M{x - 44} {base - 26}a48 15 0 1 0 84 -4m-13 -3l13 3l-4 13', stroke=HEX['r'], sw=5)
    return o
def _acts():
    X = [4 + 160 * i for i in range(4)]
    return S(W, 226, *[rect(x, 4, 152, 178, rx=12) + kid(x + 76, 166, k) + text(x + 76, 204, k, 28) for x, k in zip(X, ('clap', 'jump', 'stomp', 'turn'))]), [['fill', X[i] + 3, 7, 146, 172, 'y'] for i in (0, 2)]
P['pk-copy-and-continue-simple-patterns.y'] = _acts
def _train():
    X = [98 + 68 * i for i in range(8)]; w = lambda x: circ(x, 108, 10, '#555')
    return S(W, 124, line(80, 92, 630, 92, INK, 6), rect(4, 50, 80, 48, HEX['r'], rx=8), rect(44, 10, 40, 60, HEX['r'], rx=6), rect(52, 20, 24, 22, 'white'), rect(12, 24, 16, 26, '#555'), w(24), w(64), *[rect(x, 38, 60, 60) + w(x + 15) + w(x + 45) for x in X]), [['paint', R(x, 38, 60, 60), 'gy'[i % 2]] for i, x in enumerate(X)]
P['pk-copy-and-continue-simple-patterns.e'] = _train


# ---------- maps ----------
def _story():
    X, Y = [190, 320, 450], [170, 90, 170]; d = 'M62 196C100 260 150 200 190 170S270 90 320 90S400 140 450 170S540 260 578 196'
    river = [(f'M{X[2] - 34} {Y[2] - 42}C{X[2] + 10} {Y[2] - 20} {X[2] - 40} {Y[2] + 10} {X[2] - 6} {Y[2] + 42}h36C{X[2] + 0} {Y[2] + 10} {X[2] + 48} {Y[2] - 20} {X[2] + 4} {Y[2] - 42}z', 'fill')]
    return S(W, 260, rect(2, 2, 636, 256, '#e9f5df', '#8a9a7c', rx=12), path(d, stroke='#d9c49a', sw=26), pics(('house', 62, 146, 104), ('granny', 578, 146, 104), ('grandma', 578, 60, 58)), *[rect(x - 50, y - 50, 100, 100, rx=10) for x, y in zip(X, Y)]), ink(tree(X[0], Y[0] + 2, 88), 'g') + ink(duck(X[1], Y[1], 82), 'y') + ink(river, 'b')
P['pk-create-own-maps-and-plans-from-story-situations.y'] = _story
def _roads():
    Y = [96, 206, 316]; way = lambda y: G((96, 206), (150, 206), (150, y), (490, y), (490, 206), (544, 206), close=False); ds = [way(Y[0]), seg((96, 206), (544, 206)), way(Y[2])]
    return S(W, 340, rect(2, 2, 636, 336, '#e9f5df', '#8a9a7c', rx=12), *[path(d, stroke='#8f959e', sw=30) for d in ds], *[path(d, stroke='#d3d6db', sw=24) for d in ds], pics(('palm', 260, 44, 72), ('palm', 320, 44, 72), ('palm', 380, 44, 72), ('park', 320, 152, 86), ('shop', 320, 258, 92), ('house', 58, 192, 100), ('school', 582, 192, 104))), [['path', G((100, 199), (146, 199), (146, Y[0]), (494, Y[0]), (494, 199), (526, 199), close=False), 'r'], ['path', G((100, 213), (146, 213), (146, Y[2]), (494, Y[2]), (494, 213), (526, 213), close=False), 'b']]
P['pk-create-own-maps-from-familiar-places.y'] = _roads
def _map(x, y=0): return put(_kit()[2].school_map(), x, y, h=400)
K_ = 400 / 520
def _go(): f = lambda a, b: (166 + K_ * a, K_ * b); a, b, c = f(104, 330), f(300, 330), f(300, 470); return S(W, 400, _map(166)), [['dot', *a, 'r'], L(*a, *b), ['arrow', *b, *c, 'r']]
P['pk-explore-mapping.y'] = _go
def _newshop():
    y, h = K_ * 138, K_ * 60; green = rect(1.5, 1.5, 637, 397, '#cfe8b4'); road = rect(0, y, W, h, '#55595f', '#55595f', 1) + ''.join(rect(x, y + h / 2 - 2.5, 24, 5, 'white', 'white', 0) for x in (12, 56, 100, 500, 544, 588))
    return S(W, 400, green, road, rect(1.5, 1.5, 637, 397, 'none'), _map(166)), ink(shop(555, 52, 92))
P['pk-explore-mapping.e'] = _newshop


# ---------- sorting ----------
def _buttons():
    V = [('r', 0, 2), ('r', 1, 4), ('b', 0, 4), ('b', 1, 2), ('r', 0, 4), ('b', 0, 2)]; at = [(120 + 200 * (i % 3), 68 + 132 * (i // 3)) for i in range(6)]
    return S(W, 268, *[art(button(*p, 48, s, h), HEX[c]) for p, (c, s, h) in zip(at, V)]), [['ring', at[i][0] - 61, at[i][1] - 61, 122, 122, 'g'] for i in (0, 1, 4)]
P['pk-create-sorting-rules.y'] = _buttons
P['pk-create-sorting-rules.e'] = lambda: sum((ink(button(x, 125, 46, s, 4), 'b') for x, s in ((152, 0), (264, 0), (376, 0), (488, 1))), [])


# ---------- boats, legs, places ----------
def hull(x, y, a, b, h): return G((x - a, y - h), (x + a, y - h), (x + b, y), (x - b, y))
def _boats():
    r = 16; row = lambda x, y, k: [(x + 37 * (i - (k - 1) / 2), y) for i in range(k)]
    return S(W, 190, path('M4 168q20 -14 40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t32 0', stroke=HEX['b'], sw=4), path(hull(115, 158, 105, 82, 74), '#e3e6ea', sw=3.5), *[circ(*p, r, HEX[c]) for p, c in zip(row(115, 134, 4), 'rbgy')]), [['path', hull(440, 158, 185, 145, 116), 'r']] + [disc(*p, r, c) for p, c in zip(row(440, 134, 7), 'rbgyopr')]
P['pk-deepen-understanding.y'] = _boats
def _legs():
    b = Blank(2); x, y, w, h = b.box(0); X = b.box(1)[0]
    return ink(cat(x + w / 2 + 6, 120, 220), 'o') + sum((birdlegs(a, 110, 126) + ink(bird(a, 110, 126), 'b') for a in (X + 78, X + 224)), [])
P['pk-deepen-understanding.e'] = _legs


WOOD = '#d9a066'
def table(x, y, w, base): return rect(x + 12, y, 14, base - y, WOOD) + rect(x + w - 26, y, 14, base - y, WOOD) + rect(x, y, w, 18, WOOD, rx=4)
def box(x, base, w, h): d = 24; return poly([(x, base - h), (x + d, base - h - d), (x + w + d, base - h - d), (x + w, base - h)], '#f0d9ad') + poly([(x + w, base - h), (x + w + d, base - h - d), (x + w + d, base - d), (x + w, base)], '#c9a062') + rect(x, base - h, w, h, '#e3bd80')
P['pk-describe-position.y'] = lambda: (S(W, 270, line(10, 260, 630, 260, '#9aa3ad', 4), table(40, 112, 330, 260), box(450, 260, 120, 96)), ink(ball(205, 74, 36), 'r') + ink(ball(205, 220, 36), 'b'))
def _room():
    b, s = 262, 64; low = lambda y: y - .41 * s - 2; at = [(98, low(b)), (98, low(120)), (260, low(b)), (398, low(180)), (552, low(b))]; D = [duck(x, y, s) for x, y in at]
    chair = rect(208, 82, 13, b - 82, WOOD) + rect(301, 168, 13, b - 168, WOOD) + rect(208, 160, 106, 15, WOOD, rx=3)
    bed = rect(468, 112, 14, b - 112, WOOD) + rect(622, 150, 14, b - 150, WOOD) + rect(482, 158, 140, 26, '#a9d3f2') + rect(486, 138, 40, 20, 'white', rx=7) + rect(482, 184, 140, 12, WOOD)
    return S(W, 274, line(4, b, 636, b, '#9aa3ad', 4), table(8, 120, 182, b), chair, box(344, b, 84, 70), bed, *[art(d, sw=2.5) for d in D]), sum((ink(D[i], 'y') for i in (0, 2, 4)), [])
P['pk-describe-position.e'] = _room
P['pk-describe-positions.y'] = lambda: ink(tree(165, 120, 150), 'g') + ink(car(310, 160, 130), 'r') + ink([(seg((465, 74), (465, 14)), 'line'), (G((465, 14), (497, 25), (465, 36)), 'p'), (G((395, 116), (465, 66), (535, 116)), 'r'), (R(398, 116, 134, 79), 'y'), (R(451, 152, 28, 43), 'b')] + [(R(x, 134, 22, 22), 'b') for x in (414, 494)])
def _shelves():
    Y = [118, 214, 310]; X = [190, 277, 364, 451]
    return S(W, 330, *[rect(x, 30, 14, 296, WOOD) for x in (118, 508)], *[rect(108 + 53 * i, 4, 53, 36, HEX['r'] if i % 2 == 0 else 'white') for i in range(8)], *[rect(118, y, 404, 14, WOOD) for y in Y]), sum((ink(banana(x, Y[0] - 23, 74), 'y') for x in X[:4]), []) + sum((ink(apple(x, Y[2] - 30, 60), 'r') for x in X), [])
P['pk-describe-positions.e'] = _shelves


# ---------- hands, sharing, even and odd, grouping ----------
def hand(x, k):
    """an open hand (k = 1: the thumb points right): the palm and the 5 fingers, first the thumb"""
    skin = '#f3d3b3'; T = 150
    def f(bx, by, w, L_, a): r = w / 2; U = lambda p, q: (bx + k * (p * cos(a) + q * sin(a)), by + p * sin(a) - q * cos(a)); p = [U(-r, 0), U(-r, L_ - r), U(r, L_ - r), U(r, 0)]; return f'M{n(p[0][0])} {n(p[0][1])}L{n(p[1][0])} {n(p[1][1])}A{n(r)} {n(r)} 0 0 {1 if k > 0 else 0} {n(p[2][0])} {n(p[2][1])}L{n(p[3][0])} {n(p[3][1])}z'
    F = [f(x + k * 62, T + 62, 36, 92, .85)] + [f(x + k * q, T + d, 34, L_, a) for q, d, L_, a in ((54, 4, 106, .1), (18, 0, 124, .03), (-18, 0, 114, -.04), (-54, 6, 86, -.14))]
    palm = path(f'M{x - 73} {T}H{x + 73}V{T + 92}Q{x + 66} {T + 118} {x + 42} {T + 124}V{T + 148}H{x - 42}V{T + 124}Q{x - 66} {T + 118} {x - 73} {T + 92}z', skin, sw=3.5)
    return palm + ''.join(path(d, 'white', sw=3.5) for d in F), F
def _hands(): (a, A), (b, B) = hand(140, 1), hand(500, -1); return S(W, 304, a, b), [['paint', d, 'r'] for F in (A, B) for d in F[1:]]
P['pk-doubles-to-10-find-a-double.y'] = _hands
P['pk-even-and-odd-sharing.y'] = lambda: (S(W, 266, plate(108, 102, 98), plate(326, 102, 98), text(544, 40, 'Left over', 30), rect(474, 62, 140, 108, rx=14), nums(['even', 'odd'], 232, 100, 440, 40)), [disc(*p, 21, 'r') for x in (108, 326) for p in ((x, 72), (x - 32, 124), (x + 32, 124))] + [disc(544, 116, 21, 'r'), ['ring', 370, 203, 120, 58, 'r']])
P['pk-explain-shape-arrangements.y'] = lambda: [['path', E(165, 125, 54), 'r'], ['path', R(262, 68, 114, 114), 'b'], ['path', G((408, 182), (532, 182), (470, 68)), 'g']]
P['pk-explain-shape-arrangements.e'] = lambda: (S(W, 300, rect(2, 2, 636, 296, 'white', '#9aa3ad', 3, rx=16), rect(265, 118, 110, 110, HEX['b'])), [['path', G((265, 104), (375, 104), (320, 14)), 'r'], ['path', E(450, 173, 52), 'g']])


def _jars():
    big = 46; small = big * 2 / 3; base = 206; hw = 2 * big + 5; top = base - 4 * big - 8
    jar = lambda x: path(f'M{x - hw - 9} {top}H{x + hw + 9}M{x - hw} {top}V{base - 8}q0 8 8 8H{x + hw - 8}q8 0 8 -8V{top}', '#eef6fd', sw=4); st = lambda x, y, r: E(x, y, r - 1.5, r - 2.5)
    return S(W, base + 8, jar(209), jar(530), path(st(48, base - big + 2, big), HEX['e']), path(st(390, base - small + 2, small), HEX['e'])), [['paint', st(209 + (2 * i - 1) * big, base - 3 - big * (2 * j + 1), big), 'o'] for i in (0, 1) for j in (0, 1)] + [['paint', st(530 + 2 * small * (i - 1), base - 3 - small * (2 * j + 1), small), 'o'] for i in range(3) for j in range(3)]
P['pk-explore-capacity.y'] = _jars
def _pitchers():
    def jug(x, w, h, base=290): T = base - h; return f'M{n(x - w / 2 - 16)} {n(T - 12)}L{n(x - w / 2 + 6)} {n(T)}H{n(x + w / 2)}V{n(base)}H{n(x - w / 2)}V{n(T + 14)}z', f'M{n(x + w / 2)} {n(T + h * .16)}q{n(w * .42)} 0 {n(w * .38)} {n(h * .3)}q{n(-w * .05)} {n(h * .26)} {n(-w * .38)} {n(h * .26)}'
    a, b = jug(120, 88, 168), jug(430, 170, 250)
    return S(W, 300, path(a[1], sw=7), path(a[0], '#eef6fd', sw=3.5), *[art(shell(120, 262 - 54 * j, 58), '#f7c59f', 2.5) for j in range(3)]), [['path', d, 'b'] for d in b] + sum((ink(shell(430 + 70 * (i - .5), 260 - 58 * j, 58), 'o') for i in (0, 1) for j in range(3)), [])
P['pk-explore-capacity.e'] = _pitchers


def _alien():
    X = [246, 295, 345, 394]
    return [['path', 'M214 160L160 120M426 160L480 120M280 215V240M360 215V240', 'g'], ['paint', 'M212 216V120Q212 14 320 14Q428 14 428 120V216z', 'g']] + [disc(x, 92, 21, 'y') for x in X] + black([(x, 92) for x in X], 8) + [['path', 'M280 152Q320 184 360 152', 'k']]
P['pk-explore-even-and-odd.y'] = _alien
def _odd():
    K = [4, 3, 7, 6, 5]; s = 50; A = [[apple(4 + 128 * g + 60 + 54 * (i % 2 - .5), 196 - 54 * (i // 2), s) for i in range(k)] for g, k in enumerate(K)]
    return S(W, 234, *[rect(4 + 128 * g, 4, 120, 226, rx=12) for g in range(5)], *[art(a, sw=2.5) for G_ in A for a in G_]), [m for g in (1, 2, 4) for a in A[g] for m in ink(a, 'r')]
P['pk-explore-even-and-odd.e'] = _odd
def _sheep():
    X = lambda b, i: 5 + 326 * b + 41 + 74 * i; Y = (62, 154)
    return S(W, 216, *[rect(5 + 326 * b, 4, 304, 208, rx=16) for b in (0, 1)], pics(*[('sheep', X(b, i), y, 64) for b in (0, 1) for y in Y for i in range(4)])), [['ring', X(0, i) - 34, 20, 68, 176, 'r'] for i in range(4)] + [['ring', X(1, 0) - 35, y - 38, 292, 76, 'b'] for y in Y]
P['pk-explore-grouping.y'] = _sheep
def _longshort():
    b = Blank(2); x, y, w, h = b.box(0); X = b.box(1)[0] + w / 2; a = x + 16
    return [['paint', R(a, 88, 270, 56), 'y']] + [['paint', seg((a + 27 * i, 88), (a + 27 * i, 112 if i % 5 else 122)), 'y'] for i in range(1, 10)] + [['path', f'M{n(X - 16)} 104H{n(X + 22)}a12 12 0 0 1 0 24H{n(X - 26)}a18 18 0 0 1 0 -36H{n(X + 22)}', 'b']]
P['pk-explore-length.y'] = _longshort
