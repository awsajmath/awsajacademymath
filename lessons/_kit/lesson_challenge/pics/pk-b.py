"""PK4, second half: the pictures and marks of data/pk-b.json (see ../lc_draw.py).
Children cannot read yet: few, large things. What a child draws is made with the small mark drawings below (m_...)."""
from lc_draw import *
P = {}
GRASS, WOOD, GREY = '#6fb54a', '#b07a3a', '#9aa3ad'
BL = '#4a90d9'


# ---------- pictures ----------
def pk(kind, cx, cy, s, col=None):
    """a picture of the PK4 lessons (defs/_pk_a.py pkpic), its middle at cx, cy"""
    import lessons  # noqa: F401  (first: the def files need it)
    from defs._pk_a import pkpic
    import defs._pk_b9d  # noqa: F401  (hen, hay)
    return put(f'<svg viewBox="0 0 120 120" width="120" height="120" xmlns="http://www.w3.org/2000/svg">{pkpic(kind, 60, 60, 100, col)}</svg>', cx - s * .6, cy - s * .6, w=s * 1.2)


def solid(kind, cx, base, h, w=999):
    """a solid shape standing on base, h high (or w wide): (svg, its place x, y, w, h)"""
    import lessons  # noqa: F401
    from defs._g1_shapes import solid as sol
    s = sol(kind, size=150, color='blue', hidden=False, pad=3); a, b, vw, vh = map(float, re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([\d.]+) ([\d.]+)"', s).groups())
    k = min(h / vh, w / vw); vw, vh = vw * k, vh * k
    return put(s, cx - vw / 2, base - vh, w=vw), (cx - vw / 2, base - vh, vw, vh)


def cyl(cx, base, w, h):
    """a cylinder of any size standing up"""
    r, e = w / 2, w * .16; t = base - h + e; b = base - e
    return path(f'M{n(cx - r)} {n(t)}V{n(b)}A{n(r)} {n(e)} 0 0 0 {n(cx + r)} {n(b)}V{n(t)}z', '#4a96dd', sw=3) + oval(cx, t, r, e, '#a0c6ee', sw=3)


def round_(box, c='r', g=9): x, y, w, h = box; return ['ring', x - g, y - g, w + 2 * g, h + 2 * g, c]
def hand(k, cx, cy, h, side='R'):
    import hands
    return put(hands.hand_svg(k, tone='brown', side=side, h=160), cx - h * .375, cy - h / 2, h=h)


def tree(x, base, s):
    w = s * .72; return rect(x - w * .09, base - s * .5, w * .18, s * .5, '#8a5a2b', sw=2.5) + oval(x, base - s * .66, w * .5, s * .34, '#4caf50')
def house(x, base, s):
    w = s * .86; return rect(x - w / 2, base - s * .6, w, s * .6, '#f0b070', sw=2.5) + poly([(x - w * .6, base - s * .6), (x, base - s), (x + w * .6, base - s * .6)], '#c0392b', sw=2.5) + rect(x - w * .13, base - s * .36, w * .26, s * .36, '#7a4a1f', sw=2.5)
def ground(x1, x2, y): return line(x1, y, x2, y, GRASS, 6)
def plate(cx, cy, r): return circ(cx, cy, r, sw=3) + circ(cx, cy, r * .82, stroke='#c9ccd1', sw=2)
def oplate(cx, cy, rx, ry): return oval(cx, cy, rx, ry, sw=3) + oval(cx, cy, rx * .8, ry * .74, stroke='#c9ccd1', sw=2)
def starpts(x, y, r): return [(x + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)]
def dots(pts, r=11, c=INK): return ''.join(circ(x, y, r, c, sw=1.5) for x, y in pts)
def tri(cx, cy, s, a=0):
    """3 equal sides of length s around cx, cy; a = how far it is turned (0: point up)"""
    R = s / math.sqrt(3); return [(cx + R * math.sin(math.radians(a + 120 * i)), cy - R * math.cos(math.radians(a + 120 * i))) for i in range(3)]


# ---------- things a child draws (marks), all around x, y; k = 1 is about 100 wide ----------
def tr(d, x, y, k, f=1):
    """a path in capital letters M L Q C z, moved to x, y and k times as big (f = -1: looks the other way)"""
    v = iter(range(9999)); return re.sub(r'-?[\d.]+', lambda m: n(x + f * k * float(m[0])) if next(v) % 2 == 0 else n(y + k * float(m[0])), d).replace('Z', 'z')
def pt(pts, c): return ['paint', 'M' + 'L'.join(f'{n(a)} {n(b)}' for a, b in pts) + 'z', c]
def ln(pts, c='k', close=False): return ['path', 'M' + 'L'.join(f'{n(a)} {n(b)}' for a, b in pts) + ('z' if close else ''), c]
def box_(x, y, w, h, c): return ['paint', f'M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z', c]
def el(x, y, rx, ry, c): return ['paint', f'M{n(x - rx)} {n(y)}a{n(rx)} {n(ry)} 0 1 0 {n(2 * rx)} 0a{n(rx)} {n(ry)} 0 1 0 {n(-2 * rx)} 0z', c]
def eye(x, y): return ['path', f'M{n(x)} {n(y)}h.1', 'k']
def kit(L): return lambda x, y, k=1, c=None, f=1: [[t, tr(d, x, y, k, f), c if c and q == '*' else (w if q == '*' else q)] for t, d, q, w in L]


O = lambda x, y, rx, ry: f'M{x - rx} {y}C{x - rx} {n(y - ry * .552)} {n(x - rx * .552)} {y - ry} {x} {y - ry}C{n(x + rx * .552)} {y - ry} {x + rx} {n(y - ry * .552)} {x + rx} {y}C{x + rx} {n(y + ry * .552)} {n(x + rx * .552)} {y + ry} {x} {y + ry}C{n(x - rx * .552)} {y + ry} {x - rx} {n(y + ry * .552)} {x - rx} {y}Z'
m_fish = kit([('paint', 'M-18 0L-48 -27L-48 27Z', '*', 'o'), ('paint', O(8, 0, 38, 26), '*', 'o'), ('path', 'M26 -6L26.2 -6', 'k', '')])
m_cup = kit([('path', 'M20 -20C52 -24 48 22 16 18', '*', 'b'), ('paint', 'M-36 -36L24 -36L18 38L-30 38Z', '*', 'b')])
m_spoon = kit([('path', 'M0 -8L0 46', 'k', ''), ('paint', O(0, -26, 14, 21), '*', 'y')])
m_hen = kit([('path', 'M-8 22L-8 46M8 22L8 46', 'o', ''), ('paint', 'M-24 0L-50 -26L-44 16Z', '*', 'o'), ('paint', O(-3, 8, 32, 23), '*', 'o'), ('paint', 'M18 -34L22 -48L28 -38L34 -48L36 -32Z', 'r', ''), ('paint', O(26, -20, 16, 16), '*', 'o'), ('paint', 'M40 -24L54 -17L40 -12Z', 'y', ''), ('path', 'M28 -22L28.2 -22', 'k', '')])
m_cow = kit([('path', 'M-30 12L-30 42M-16 12L-16 42M14 12L14 42M27 12L27 42M-38 -14C-52 -8 -48 8 -48 14', 'k', ''), ('paint', 'M-38 -20L30 -20L30 18L-38 18Z', '*', 'o'), ('path', 'M-22 -8L-12 -8M-22 -3L-12 -3M6 4L14 4M6 9L14 9', 'k', ''), ('path', 'M26 -36L22 -46M44 -36L48 -46', 'k', ''), ('paint', 'M22 -36L48 -36L46 -4L26 -4Z', '*', 'o'), ('path', 'M30 -24L30.2 -24M41 -24L41.2 -24', 'k', '')])
m_cat = kit([('path', 'M-32 8C-52 0 -50 -20 -42 -30M-22 18L-22 40M12 18L12 40', 'k', ''), ('paint', O(-6, 12, 30, 17), '*', 'o'), ('paint', 'M10 -14L10 -40L24 -28L38 -40L38 -14Z', '*', 'o'), ('paint', O(24, -12, 20, 18), '*', 'o'), ('path', 'M17 -15L17.2 -15M31 -15L31.2 -15M22 -5L26 -5', 'k', '')])
m_tree = kit([('paint', 'M-7 50L-7 0L7 0L7 50Z', 'o', ''), ('paint', O(0, -16, 35, 34), 'g', '')])
m_leaf = kit([('paint', 'M-44 28C-40 -26 6 -44 46 -34C40 10 4 40 -44 28Z', '*', 'g'), ('path', 'M-52 36L18 -16', 'k', '')])
m_stone = kit([('paint', 'M-46 8C-48 -20 -18 -30 8 -26C36 -22 52 -4 46 12C40 32 -40 34 -46 8Z', '*', 'p'), ('path', 'M-22 -8C-14 -14 -6 -15 2 -14', 'k', '')])
m_shell = kit([('paint', 'M0 34L-44 -8C-34 -46 34 -46 44 -8Z', '*', 'y'), ('path', 'M0 30L-22 -28M0 30L0 -34M0 30L22 -28', 'k', '')])
m_car = kit([('paint', 'M-24 -4L-14 -30L18 -30L28 -4Z', 'y', ''), ('paint', 'M-48 -4L48 -4L48 20L-48 20Z', '*', 'r'), ('paint', O(-26, 22, 12, 12), 'p', ''), ('paint', O(26, 22, 12, 12), 'p', '')])
m_banana = kit([('paint', 'M-40 -26C-34 18 4 36 46 14C44 6 40 2 40 2C10 12 -16 2 -26 -32Z', 'y', '')])
m_sandwich = kit([('paint', 'M-48 30L48 30L48 42L-48 42Z', 'o', ''), ('paint', 'M-52 20L52 20L52 30L-52 30Z', 'g', ''), ('paint', 'M-48 9L48 9L48 20L-48 20Z', 'y', ''), ('paint', 'M-48 9L0 -46L48 9Z', 'o', '')])
m_juice = kit([('path', 'M8 -34L18 -56L30 -56', 'k', ''), ('paint', 'M-26 -34L26 -34L26 44L-26 44Z', '*', 'r'), ('paint', O(0, 6, 14, 14), 'o', '')])
m_flower = lambda x, y, k=1: [disc(x + 27 * k * math.sin(i * 1.2566), y - 27 * k * math.cos(i * 1.2566), 19 * k, 'p') for i in range(5)] + [disc(x, y, 15 * k, 'y')]
def m_star(x, y, r, c='y'): return [pt(starpts(x, y, r), c)]
def curve(x, y, r): return ['path', f'M{n(x - r * .95)} {n(y - r * .3)}Q{n(x)} {n(y - r * .8)} {n(x + r * .95)} {n(y - r * .3)}', 'k']
def m_ball(x, y, r, c='r'): return [disc(x, y, r, c), curve(x, y, r)]
def m_date(x, y, k=1): return [el(x, y, 12 * k, 20 * k, 'o')]
def m_cookie(x, y, r): return [disc(x, y, r, 'o')] + [eye(x + r * a, y + r * b) for a, b in ((-.4, -.3), (.35, -.4), (0, .1), (-.35, .5), (.45, .4))]
def m_clock(x, y, r, face=True): return ([['path', disc(x, y, r)[1], 'k']] if face else []) + [eye(x + r * .8 * math.sin(i * math.pi / 6), y - r * .8 * math.cos(i * math.pi / 6)) for i in range(12)] + [['line', x, y, x, y - r * .58, 'r'], ['line', x, y, x + r * .4, y, 'b']]
def m_child(x, base, h, c='b', kick=0):
    """a child with round head; kick: one leg out to the right"""
    r = h * .16; y = base - h + r; a = base - h * .34
    return [ln([(x, a), (x - h * .12, base)]), ln([(x, a), (x + h * .3, a + h * .2)] if kick else [(x, a), (x + h * .12, base)]), ln([(x - h * .24, base - h * .5), (x, base - h * .62), (x + h * .24, base - h * .5)]), pt([(x - h * .09, y + r), (x + h * .09, y + r), (x + h * .13, a), (x - h * .13, a)], c), disc(x, y, r, 'y'), eye(x - r * .35, y - r * .1), eye(x + r * .35, y - r * .1), ['path', f'M{n(x - r * .4)} {n(y + r * .4)}Q{n(x)} {n(y + r * .75)} {n(x + r * .4)} {n(y + r * .4)}', 'k']]
def sq(x, y, s, c, a=0):
    """a square with sides s around x, y, turned by a"""
    q = s / math.sqrt(2); return pt([(x + q * math.sin(math.radians(a + 45 + 90 * i)), y - q * math.cos(math.radians(a + 45 + 90 * i))) for i in range(4)], c)


def at(b, i, fx=.5, fy=.5): x, y, w, h = b.box(i); return x + w * fx, y + h * fy
B1, B2, B3 = Blank(1), Blank(2), Blank(3)
def many(b, i, pts, r=17, c='r'):
    """dots at pts (steps from the middle of box i)"""
    x, y = at(b, i); return [disc(x + a, y + d, r, c) for a, d in pts]


# ---------- 1, 2: T-shirts ----------
SB, ST = 92, 30          # half the width of the body, the height of one stripe
def shirt(cx, top=8, stripes=False, k=1):
    b, t = SB * k, ST * k; H = 6 * t; o = ''
    for s in (-1, 1): o += poly([(cx + s * b, top), (cx + s * (b + 52 * k), top + 62 * k), (cx + s * (b + 14 * k), top + 88 * k), (cx + s * b, top + 66 * k)])
    o += path(f'M{n(cx - b)} {top}H{n(cx - 44 * k)}Q{n(cx)} {n(top + 40 * k)} {n(cx + 44 * k)} {top}H{n(cx + b)}V{n(top + H)}H{n(cx - b)}z', 'white')
    return o + ''.join(line(cx - b, top + t * i, cx + b, top + t * i, sw=1.8) for i in range(1, 6) if stripes)
def band(cx, i, c, top=8, k=1):
    b, t = SB * k, ST * k
    if i: return box_(cx - b, top + t * i, 2 * b, t, c)
    return ['paint', f'M{n(cx - b)} {top}H{n(cx - 44 * k)}Q{n(cx)} {n(top + 40 * k)} {n(cx + 44 * k)} {top}H{n(cx + b)}V{n(top + t)}H{n(cx - b)}z', c]
P['pk-explore-simple-patterns.y'] = lambda: (S(W, 204, shirt(160), shirt(480)), [band(160, i, 'r') for i in (1, 3, 5)] +
    [disc(480 + x, y, 14, 'b') for x, y in ((-60, 44), (60, 44), (0, 68), (-60, 104), (60, 104), (0, 128), (-60, 162), (60, 162))])
P['pk-explore-simple-patterns.e'] = lambda: (S(W, 204, shirt(160, stripes=True), shirt(480, stripes=True)), [band(160, i, 'r') for i in (0, 2, 4)] + [band(480, i, 'by'[i % 2]) for i in range(6)])


# ---------- 3, 4: buttons ----------
def button(x, y, r, col, square=False):
    return (rect(x - r, y - r, 2 * r, 2 * r, col, rx=r * .16) if square else circ(x, y, r, col, sw=3)) + circ(x - r * .32, y, r * .15) + circ(x + r * .32, y, r * .15)
def buttons():
    R, U = '#D62828', '#2F6FD1'; big, sm = 56, 30; T = [(110, 72, big, R, 0), (320, 72, sm, R, 0), (530, 72, sm, R, 1), (110, 218, big, U, 0), (320, 218, big, U, 1), (530, 218, sm, U, 1)]
    return S(W, 290, *[button(x, y, r, c, q) for x, y, r, c, q in T]), [['ring', x - r - 11, y - r - 11, 2 * r + 22, 2 * r + 22, 'g'] for x, y, r, c, q in T if c == R]
P['pk-explore-sorting-techniques.y'] = buttons
def m_button(x, y, r, c): return [disc(x, y, r, c)] + [disc(x + s * r * .32, y, r * .15, 'y') for s in (-1, 1)]
P['pk-explore-sorting-techniques.e'] = lambda: m_button(*at(B2, 0), 82, 'b') + m_button(*at(B2, 1), 34, 'b')


# ---------- 5 to 8, 13 to 17: find numbers ----------
DICE = {3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}
def die(k, u): return [(a * u, b * u) for a, b in DICE[k]]
def row(k, u): return [(u * (i - (k - 1) / 2), 0) for i in range(k)]
def card6(h=132, gap=16):
    """6 cards in 2 rows of 3: their places"""
    w = 200; return [(3 + (w + 17) * (i % 3), 3 + (h + gap) * (i // 3), w, h) for i in range(6)], 2 * h + gap + 6
def mid(b): return b[0] + b[2] / 2, b[1] + b[3] / 2
def find4():
    C, H = card6(); c = [mid(b) for b in C]
    o = [rect(*b, rx=14) for b in C] + [dots([(c[0][0] + a, c[0][1] + b) for a, b in row(4, 42)], 14), dots([(c[1][0] + a, c[1][1] + b) for a, b in die(4, 29)], 14)]
    o += [pk('duck', c[2][0] + a * 42, c[2][1] + b * 30, 58) for a, b in DICE[4]] + [dots([(c[3][0] + a, c[3][1] + b) for a, b in die(5, 36)], 14)] + [pk('fish', c[4][0] + a, c[4][1] + b, 62) for a, b in ((0, -30), (-42, 30), (42, 30))]
    return S(W, H, *o), [['ring', *C[i], 'r'] for i in range(3)]
P['pk-find-0-to-5.y'] = lambda: many(B1, 0, die(4, 52), 26)
P['pk-find-0-to-5.e'] = find4
P['pk-find-1-2-and-3.y'] = lambda: many(B2, 0, row(2, 110), 32) + m_fish(at(B2, 1)[0], 68, 1.05) + m_fish(at(B2, 1)[0], 162, 1.05)
def apple(x, y, r): return line(x, y - r, x + 5, y - r - 15, sw=4) + oval(x + 17, y - r - 11, 12, 6) + circ(x, y, r, sw=3)
def ball(x, y, r, col='white'): return circ(x, y, r, col, sw=3) + path(f'M{n(x - r * .95)} {n(y - r * .3)}Q{n(x)} {n(y - r * .8)} {n(x + r * .95)} {n(y - r * .3)}')
def groups23():
    X = [165, 475]; o = [line(320, 14, 320, 296, '#c9ccd1', 2), line(20, 155, 620, 155, '#c9ccd1', 2)]
    o += [ball(X[0] + d, 78, 40) for d in (-55, 55)] + [pk('car', X[1] + d, 78, 82, 'white') for d in (-95, 0, 95)] + [pk('duck', X[0] + d, 232, 108, 'white') for d in (-66, 66)] + [apple(X[1] + d, 240, 38) for d in (-95, 0, 95)]
    return S(W, 310, *o), [['ring', X[0] - 116, 18, 232, 120, 'b']] + [disc(X[1] + d, 240, 38, 'r') for d in (-95, 0, 95)]
P['pk-find-1-2-and-3.e'] = groups23
P['pk-find-4-and-5.y'] = lambda: many(B2, 0, row(5, 56), 20) + many(B2, 1, die(5, 60), 20)
def stars5():
    X = [92 + 114 * i for i in range(5)]; Y = [68, 200]
    return S(W, 268, *[rect(20, y - 62, 600, 124, rx=16) for y in Y], *[poly(starpts(x, y + 4, 48)) for y in Y for x in X]), sum([m_star(x, Y[q] + 4, 48) for q in (0, 1) for i, x in enumerate(X) if i != (4, 0)[q]], [])
P['pk-find-4-and-5.e'] = stars5
def tenf(cx, cy, k, u=36): return ''.join(rect(cx + u * (i % 5 - 2.5), cy + u * (i // 5 - 1), u, u, sw=2.5) + (circ(cx + u * (i % 5 - 2), cy + u * (i // 5 - .5), u * .36, '#D62828', sw=2) if i < k else '') for i in range(10))
def find7():
    C, H = card6(140); c = [mid(b) for b in C]; o = [rect(*b, rx=14) for b in C] + [tenf(*c[0], 7), hand(5, c[1][0] - 46, c[1][1], 116, 'L'), hand(2, c[1][0] + 46, c[1][1], 116)]
    o += [pk('fish', c[2][0] + x, c[2][1] + y, 44) for x, y in [(-68, -42), (0, -42), (68, -42), (-34, 0), (34, 0), (-68, 42), (0, 42)]]
    o += [tenf(*c[3], 6)] + [poly(starpts(c[4][0] + 46 * (i % 4 - 1.5), c[4][1] + (30 if i > 3 else -28), 21), '#F2C300', sw=2) for i in range(8)] + [rect(c[5][0] - 54, c[5][1] - 54, 108, 108, rx=16), dots([(c[5][0] + a * 26, c[5][1] + b * 32) for a, b in DICE[6]], 11)]
    return S(W, H, *o), [['ring', *C[i], 'r'] for i in range(3)]
P['pk-find-6-7-and-8.e'] = find7
def nine(): T = Tens(2); return T.svg(), [disc(*T.at(i), T.u * .36, 'r') for i in range(20) if i not in (9, 10)]
P['pk-find-9-and-10.y'] = nine
P['pk-find-9-and-10.e'] = lambda: sum([m_cookie(at(B1, 0)[0] + 84 * (i % 5 - 2), 78 + 94 * (i // 5), 35) for i in range(9)], [])


# ---------- 9 to 12, 53, 54, 81, 86: solid shapes ----------
def prints():
    X = [110, 310, 520]; g = [solid('cube', X[0], 122, 112), solid('cylinder', X[1], 122, 112), solid('cuboid', X[2], 122, 112, 190)]
    return S(W, 262, *[q[0] for q in g], *[rect(x - 62, 142, 124, 114, rx=12, dash='9 7', stroke='#555') for x in X]), [round_(g[0][1], g=6), round_(g[1][1], g=6), ['path', f'M{X[0] - 37} 162h74v74h-74z', 'b'], ['path', disc(X[1], 199, 39)[1], 'b']]
P['pk-find-2-d-shapes-within-3-d-shapes.y'] = prints
def circleprint():
    g = [solid('cube', 68, 190, 110), None, solid('cuboid', 325, 190, 110, 160), None, solid('cube', 594, 190, 72)]
    return S(W, 206, *[q[0] for q in g if q], cyl(188, 190, 54, 172), cyl(478, 190, 112, 66)), [['ring', 150, 9, 76, 190, 'r'], ['ring', 412, 113, 132, 86, 'r']]
P['pk-find-2-d-shapes-within-3-d-shapes.e'] = circleprint
def drawface():
    X = [234, 344, 456, 576]; g = [solid(k, x, 160, 124, 102) for k, x in zip(('cube', 'cylinder', 'pyramid', 'cone'), X)]
    return S(W, 212, rect(3, 16, 166, 180, rx=16), *[q[0] for q in g]), [ln(tri(86, 122, 124), 'b', True), round_(g[2][1], g=7)]
P['pk-find-2-d-shapes-within-3-d-shapes-summer.y'] = drawface
def feelybag():
    import lessons  # noqa: F401
    from defs._pk_a import feely
    T = [('cube', 290, 128), ('cylinder', 430, 128), ('pyramid', 562, 128), ('cone', 350, 276), ('cuboid', 510, 276)]; g = [solid(k, x, y, 108, 140) for k, x, y in T]
    return S(W, 288, put(feely(200), 4, 40, w=200), *[q[0] for q in g]), [round_(g[1][1], g=7), round_(g[3][1], g=7)]
P['pk-find-2-d-shapes-within-3-d-shapes-summer.e'] = feelybag
def solids_and_box(kinds, pick, draw):
    k = len(kinds); g = [solid(q, W * (i + .5) / k, 106, 92, 118) for i, q in enumerate(kinds)]
    return S(W, 316, *[q[0] for q in g], rect(90, 124, 460, 188, rx=16)), [round_(g[pick][1], g=7)] + draw
def soccer(x, y, r):
    q = lambda R, a=0: [(x + R * math.sin(math.radians(a + 72 * i)), y - R * math.cos(math.radians(a + 72 * i))) for i in range(5)]
    return [['path', disc(x, y, r)[1], 'k'], pt(q(r * .4), 'p')] + [ln([a, b]) for a, b in zip(q(r * .4), q(r * .97))]
P['pk-recognise-and-name-3-d-shapes.y'] = lambda: solids_and_box(('cube', 'sphere', 'cylinder', 'cone', 'cuboid'), 1, soccer(320, 218, 74))
P['pk-recognise-and-name-3-d-shapes.e'] = lambda: m_ball(*at(B2, 0), 70, 'r') + [pt([(400, 92), (440, 58), (570, 58), (530, 92)], 'y'), pt([(530, 92), (570, 58), (570, 142), (530, 180)], 'o'), box_(400, 92, 130, 88, 'y')]
P['pk-use-3-d-shapes-for-tasks.y'] = lambda: solids_and_box(('sphere', 'cylinder', 'cube', 'cuboid'), 0, m_child(230, 296, 156, 'b', 1) + m_ball(318, 256, 28, 'r') + [['arrow', 362, 242, 440, 210, 'k']])
P['pk-visualise-from-different-positions.e'] = lambda: [box_(at(B2, 0)[0] - 65, 50, 130, 130, 'y'), ['line', at(B2, 0)[0] - 65, 84, at(B2, 0)[0] + 65, 84, 'k']] + [['path', f'M{n(at(B2, 1)[0] - 65)} 50h130v130h-130z', 'k']]


# ---------- 18, 19: scales ----------
def scale(cx, y, w, h):
    """a level scale: pans at cx - w and cx + w on height y, its foot h under"""
    o = poly([(cx - 8, y + 6), (cx + 8, y + 6), (cx + 30, y + h), (cx - 30, y + h)], '#8a93a0', sw=2.5) + line(cx - w, y + 16, cx + w, y + 16, sw=7) + circ(cx, y + 16, 8, INK)
    return o + ''.join(path(f'M{n(cx + s * w - w * .8)} {y}H{n(cx + s * w + w * .8)}Q{n(cx + s * w)} {y + 34} {n(cx + s * w - w * .8)} {y}z', '#c9ccd1', sw=2.5) for s in (-1, 1))
def cubes(cx, y, k, u, per=3): return [(cx + u * (i % per - (min(k, per)) / 2), y - u * (i // per + 1)) for i in range(k)]
def balance():
    X = [160, 480]; w, y, u = 78, 150, 38
    o = [scale(x, y, w, 72) for x in X] + [pk('plum', X[0] - w, y - 44, 92), pk('mug', X[1] - w, y - 50, 104)] + [rect(a, b, u, u, '#F2C300', sw=2.5) for a, b in cubes(X[0] + w, y, 3, u)] + [line(320, 10, 320, 224, '#c9ccd1', 2)]
    return S(W, 230, *o), [box_(a, b, u, u, 'y') for a, b in cubes(X[1] + w, y, 5, u)]
P['pk-find-a-balance.y'] = balance
def lighter():
    T = [('teddy', 4, 160, 112), ('ball', 2, 480, 112), ('book', 6, 160, 286), ('mug', 3, 480, 286)]; w, u, o = 82, 38, [line(320, 8, 320, 336, '#c9ccd1', 2), line(20, 172, 620, 172, '#c9ccd1', 2)]
    for t, k, x, y in T: o += [scale(x, y, w, 46), pk(t, x - w, y - (48 if t == 'teddy' else 40 if t == 'ball' else 47), 98)] + [rect(a, b, u, u, '#F2C300', sw=2.5) for a, b in cubes(x + w, y, k, u, 2 if k == 4 else 3)]
    return S(W, 342, *o), [['ring', x - w - (54 if t == 'mug' else 58), y - 102, 118, 110, 'r'] for t, k, x, y in T if t in ('ball', 'mug')]
P['pk-find-a-balance.e'] = lighter


# ---------- 20, 21, 36, 55, 56, 64, 65, 85: scenes ----------
def fence(x1, x2, base, h=70): return ''.join(rect(x1, base - h * f, x2 - x1, 10, WOOD, sw=2) for f in (.78, .42)) + ''.join(poly([(x, base), (x, base - h), (x + 8, base - h - 10), (x + 16, base - h), (x + 16, base)], WOOD, sw=2) for x in [x1 + (x2 - x1 - 16) * i / 3 for i in range(4)])
def hay(cx, base, w): return rect(cx - w / 2, base - w * .6, w, w * .6, '#f2c94c', rx=6) + ''.join(line(cx + w * f, base - w * .53, cx + w * f, base - w * .07, '#c99a1e', 2) for f in (-.38, -.14, 0, .14, .38)) + ''.join(line(cx + w * f, base - w * .59, cx + w * f, base - 2, '#9c5a1e', 4) for f in (-.26, .26))
P['pk-give-instructions-to-build.y'] = lambda: (S(W, 256, ground(4, 636, 244), tree(100, 242, 220), hay(330, 242, 150), fence(490, 630, 242, 80)), m_hen(330, 106, 1))
def two(f, h=230):
    """2 pictures, the same, each in a frame 310 wide: f(x of its left side)"""
    return S(W, h, *[rect(x + 2, 2, 306, h - 4, rx=14, sw=2.5) + f(x) for x in (0, 330)])
P['pk-give-instructions-to-build.e'] = lambda: (two(lambda x: ground(x + 12, x + 298, 186) + hay(x + 155, 184, 104), 206), m_cow(58, 152, .76, f=1) + m_cow(330 + 252, 152, .76, f=-1))
P['pk-introduce-zero.e'] = lambda: (S(W, 256, ground(4, 636, 244), tree(82, 242, 216), tree(560, 242, 216), pk('cow', 235, 178, 132), *[pk('duck', 345 + 66 * i, 220, 58) for i in range(3)]), [])
P['pk-replicate-and-build-scenes-and-constructions.y'] = lambda: (two(lambda x: ground(x + 12, x + 298, 188) + house(x + 78, 186, 130) + tree(x + 232, 186, 160)), m_ball(232, 190, 21) + m_ball(562, 190, 21))
def bench(cx, base, w, h): return rect(cx - w / 2, base - h, w, 14, WOOD, sw=2.5) + ''.join(rect(cx + s * (w / 2 - 14) - 6, base - h + 14, 12, h - 14, WOOD, sw=2.5) for s in (-1, 1))
P['pk-replicate-and-build-scenes-and-constructions.e'] = lambda: (two(lambda x: ground(x + 12, x + 298, 218) + tree(x + 236, 216, 180) + bench(x + 94, 216, 140, 88), 236), m_cat(94, 128 - 32, .78) + m_cat(330 + 94, 216 - 27, .66))
def mapmodel():
    import lessons  # noqa: F401
    from defs._pk_b10 import scene
    it = [('house', .24, .3, 92), ('pond', .72, .76, 110)]; h = 232
    return S(W, h + 34, put(scene(it, 310, h, 'map'), 2, 2, w=308), put(scene(it, 310, h, 'model'), 330, 2, w=308), text(157, h + 18, 'map', 26, bold=True), text(485, h + 18, 'model', 26, bold=True)), m_tree(168, 74, .86) + m_tree(496, 74, .86)
P['pk-represent-maps-with-models.y'] = mapmodel
P['pk-represent-maps-with-models.e'] = lambda: m_tree(230, 70, 1.05) + m_cow(350, 80, 1.05) + [el(330, 192, 94, 36, 'b')]
def person(cx, base, h, f, col, scarf=None):
    """a child from the side who looks to the right (f = 1) or to the left (-1)"""
    r = h * .15; y = base - h + r; sh = base - h * .68; o = ''
    for d in (-.05, .05): o += rect(cx + d * h - h * .035, base - h * .32, h * .07, h * .29, '#2f3f66', sw=2) + oval(cx + d * h + f * h * .025, base - h * .025, h * .06, h * .028, '#333', sw=1.5)
    if scarf: o += path(f'M{n(cx - f * r * .9)} {n(y)}L{n(cx - f * r * 1.05)} {n(sh + h * .1)}H{n(cx + f * r * .5)}V{n(y)}z', scarf, sw=2)
    o += poly([(cx - h * .09, sh), (cx + h * .09, sh), (cx + h * .13, base - h * .3), (cx - h * .13, base - h * .3)], col, sw=2.5) + poly([(cx + f * r * .85, y - r * .15), (cx + f * r * 1.28, y + r * .2), (cx + f * r * .85, y + r * .35)], '#e9b98f', sw=2) + circ(cx, y, r, '#e9b98f')
    o += path(f'M{n(cx + f * r * .55)} {n(y - r * .84)}Q{n(cx - f * r * .1)} {n(y - r * .5)} {n(cx - f * r * .35)} {n(y + r * .94)}A{n(r)} {n(r)} 0 0 {1 if f > 0 else 0} {n(cx - f * r)} {n(y)}A{n(r)} {n(r)} 0 0 {1 if f > 0 else 0} {n(cx + f * r * .55)} {n(y - r * .84)}z', scarf or '#4a2f1b', sw=2)
    return o + circ(cx + f * r * .5, y - r * .08, r * .12, INK, sw=0) + path(f'M{n(cx + f * r * .45)} {n(y + r * .5)}L{n(cx + f * r * .82)} {n(y + r * .42)}', sw=2) + path(f'M{n(cx)} {n(sh + h * .07)}L{n(cx + f * h * .04)} {n(sh + h * .28)}', stroke='#e9b98f', sw=h * .055)
P['pk-visualise-from-different-positions.y'] = lambda: (S(W, 296, line(4, 250, 636, 250, GREY, 4), poly([(256, 40), (284, 14), (412, 14), (384, 40)], '#e8c07a'), poly([(384, 40), (412, 14), (412, 224), (384, 249)], '#c08c45'), rect(256, 40, 128, 209, '#d9a85b'), person(62, 249, 170, 1, '#3f9b3a'), person(578, 249, 170, -1, '#7C4DBC', '#7C4DBC'), text(62, 274, 'Ali', 28, bold=True), text(578, 274, 'Sara', 28, bold=True)), m_ball(190, 226, 23))


# ---------- 22, 23, 24, 78, 79, 82: groups and taking away ----------
def group(cx, cy, k): return [['oval', cx - 82, cy - 74, 164, 148, 'b']] + [disc(cx + a, cy + b, 19, 'p') for a, b in ((0, -32), (-34, 24), (34, 24))[:k]]
P['pk-grouping.y'] = lambda: group(215, 125, 3) + group(425, 125, 3)
P['pk-grouping.e'] = lambda: (S(W, 306, *[pk('apple', 125 + 130 * i, 54 + 98 * j, 80) for i in range(4) for j in range(3)]), [['ring', 125 + 130 * i - 50, 4, 100, 298, 'b'] for i in range(4)])
def cross(x, y, r): return ['x', x - r, y - r, 2 * r, 2 * r]
def m_x(x, y, r, c='b'): return ['path', f'M{n(x - r)} {n(y - r)}l{n(2 * r)} {n(2 * r)}m0 {n(-2 * r)}l{n(-2 * r)} {n(2 * r)}', c]
P['pk-how-many-did-i-take-away.y'] = lambda: (S(W, 90, *[circ(40 + 80 * i, 45, 33, '#D62828', sw=3) for i in range(8)]), [m_x(40 + 80 * i, 45, 33, 'k') for i in (5, 6, 7)])
P['pk-take-away.y'] = lambda: (S(W, 214, *[pk('bun', 72 + 124 * (i % 5), 58 + 104 * (i // 5), 98) for i in range(10)]), [m_x(72 + 124 * i, 160, 38, 'r') for i in (1, 2, 3, 4)])
P['pk-take-away.e'] = lambda: sum([m_fish(x, y, .95) for x, y in ((180, 72), (320, 72), (460, 72), (250, 176), (390, 176))], []) + [m_x(250, 176, 40, 'r'), m_x(390, 176, 40, 'r')]
P['pk-verbal-counting-beyond-20.y'] = lambda: (S(W, 304, *[pk('fish', 96 + 112 * (i % 5), 26 + 52 * (i // 5), 62) for i in range(20)], rect(24, 218, 592, 82, rx=14, stroke='#555', dash='9 7')), sum([m_fish(96 + 112 * i, 259, .64, 'b') for i in range(3)], []))


# ---------- 26, 27, 40 to 43: sets that match ----------
def lunch():
    o = [path('M40 96L60 12Q62 5 70 5H570Q578 5 580 12L600 96z', '#cfe6b0'), rect(20, 96, 600, 168, '#8cc63f', rx=20)] + [rect(38 + 192 * i, 112, 180, 136, rx=12, sw=2.5) for i in range(3)]
    return S(W, 268, *o), m_banana(128, 178, 1.35) + m_sandwich(320, 180, 1.2) + m_juice(512, 186, .98)
P['pk-identify-a-set.y'] = lunch
def sets3(): X = [[60 + 96 * i + 326 * b for i in range(3)] for b in (0, 1)]; return S(W, 130, *[rect(3 + 326 * b, 3, 308, 124, rx=16) for b in (0, 1)], *[circ(x, 65, 40, sw=3) for q in X for x in q]), [disc(x, 65, 40, c) for q in X for x, c in zip(q, 'rby')]
P['pk-identify-a-set.e'] = sets3
P['pk-match-objects.y'] = lambda: m_ball(*at(B2, 0), 70) + m_ball(*at(B2, 1), 70)
P['pk-match-objects.e'] = lambda: (S(W, 152, *[ball(83 + 158 * i, 76, 68) for i in range(4)]), sum([m_ball(83 + 158 * i, 76, 68, c) for i, c in enumerate('rbrg')], []))
P['pk-match-pictures-and-objects.y'] = lambda: m_cup(at(B1, 0)[0] - 4, 125, 1.9)
def snap():
    C, H = card6(); K = ['ball', 'car', 'mug', 'car', 'fish', 'ball']
    return S(W, H, *[rect(*b, rx=14) + pk(k, *mid(b), 104, {'ball': '#F2C300', 'mug': '#7C4DBC'}.get(k)) for b, k in zip(C, K)]), [['ring', *b, 'r' if k == 'ball' else 'b'] for b, k in zip(C, K) if k in ('ball', 'car')]
P['pk-match-pictures-and-objects.e'] = snap


# ---------- 28 to 30, 38, 39, 66 to 71: flat shapes ----------
P['pk-identify-and-name-circles-and-triangles.y'] = lambda: [disc(320, 160, 72, 'y'), pt([(256, 96), (320, 14), (384, 96)], 'r'), disc(294, 146, 10, 'b'), disc(346, 146, 10, 'b'), ['path', 'M288 184Q320 212 352 184', 'k']]
def dottri(): D = Dots(12, 6); return D.shape([(1, 1), (1, 4), (4, 4)], 'r') + D.shape([(8, 0), (6, 5), (10, 5)], 'b')
P['pk-identify-and-name-circles-and-triangles.e'] = dottri
def dotrect(): D = Dots(14, 7); q = lambda x, y, w, h: [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]; return D.shape(q(1, 2, 3, 3), 'r') + D.shape(q(5, 2, 4, 2), 'b') + D.shape(q(11, 1, 1, 5), 'g')
P['pk-identify-and-name-shapes-with-4-sides.y'] = dotrect
P['pk-manipulate-shapes.y'] = lambda: [sq(240, 170, 104, 'y'), pt([(172, 118), (240, 34), (308, 118)], 'r'), ['line', 430, 176, 430, 222, 'k'], pt([(366, 176), (430, 48), (494, 176)], 'g')]
def puzzle():
    s = 92; T = [(330, 78, 180), (455, 78, 's'), (572, 78, 90), (392, 206, 'c'), (520, 212, 0)]
    o = [rect(8, 38, 210, 210, '#e3c08c', rx=14), poly(tri(113, 158, s + 6), 'white')] + [rect(x - 40, y - 40, 80, 80, '#9ecbe8') if a == 's' else circ(x, y, 44, '#9ecbe8', sw=3) if a == 'c' else poly(tri(x, y, s, a), '#9ecbe8') for x, y, a in T]
    return S(W, 282, *o), [['oval', x - 63, y - 63, 126, 126, 'r'] for x, y, a in T if a not in ('s', 'c')]
P['pk-manipulate-shapes.e'] = puzzle
def turntri():
    X = [340, 540]; s = 116
    return S(W, 200, poly(tri(110, 118, s), '#9ecbe8'), *[rect(x - 93, 4, 186, 192, rx=16) for x in X]), [pt(tri(X[0], 84, s, 180), 'b'), pt(tri(X[1] - 14, 100, s, 90), 'b')]
P['pk-rotate-shapes.y'] = turntri
P['pk-rotate-shapes.e'] = lambda: [['path', 'M320 157C290 184 356 196 326 236', 'k'], sq(320, 86, 100, 'r', 45), ['line', 320, 16, 320, 156, 'k'], ['line', 250, 86, 390, 86, 'k']]
P['pk-select-shapes-for-a-purpose.y'] = lambda: [disc(185, 125, 52, 'b'), disc(320, 125, 52, 'b'), pt(tri(456, 140, 108), 'b')]
P['pk-select-shapes-for-a-purpose.e'] = lambda: [sq(320, 160, 140, 'y'), pt([(232, 90), (320, 14), (408, 90)], 'r'), box_(268, 144, 44, 86, 'o'), disc(353, 146, 22, 'b')]
P['pk-shapes-in-the-environment.y'] = lambda: m_clock(320, 125, 100)
P['pk-shapes-in-the-environment.e'] = lambda: (S(W, 270, circ(160, 146, 112, sw=5), poly([(480, 52), (606, 256), (354, 256)], sw=5)), m_clock(160, 146, 112, False) + [pt([(480, 156), (516, 256), (444, 256)], 'o'), ['line', 480, 50, 480, 8, 'k'], pt([(480, 8), (520, 20), (480, 32)], 'r')])


# ---------- 31, 32, 33, 34, 49, 50: patterns ----------
P['pk-identify-more-complex-patterns.y'] = lambda: (S(W, 84, line(4, 42, 636, 42, '#8a5a2b', 5), *[circ(48 + 68 * i, 42, 31, sw=3) for i in range(9)]), [disc(48 + 68 * i, 42, 31, 'rrb'[i % 3]) for i in range(9)])
def missing():
    X, Y = [3 + 107 * i for i in range(6)], [3, 122]; o = []
    for y in Y: o += [rect(x, y, 98, 98, rx=12) for x in X] + [poly(starpts(X[i] + 49, y + 53, 40), '#F2C300') for i in (0, 3)] + [''.join(circ(X[i] + 49 + 24.3 * math.sin(j * 1.2566), y + 50 - 24.3 * math.cos(j * 1.2566), 17.1, '#7C4DBC') for j in range(5)) + circ(X[i] + 49, y + 50, 13.5, '#F2C300') for i in (2, 5)]
    return S(W, 224, *o), sum([m_star(X[i] + 49, Y[0] + 53, 40) + m_flower(X[i] + 49, Y[1] + 50, .9) for i in (1, 4)], [])
P['pk-identify-more-complex-patterns.e'] = missing
P['pk-identify-units-of-repeating-patterns.y'] = lambda: sum([m_stone(at(B2, i, .27)[0], 118, 1.15) + m_shell(at(B2, i, .73)[0], 118, 1.15) for i in (0, 1)], [])
def rows6(): X = [50 + 98 * i + (50 if i > 2 else 0) for i in range(6)]; Y = [46, 150]; return S(W, 196, *[circ(x, y, 41, sw=3) for y in Y for x in X]), [disc(x, y, 41, c) for y, q in zip(Y, ('rrbrrb', 'brrbrr')) for x, c in zip(X, q)]
P['pk-identify-units-of-repeating-patterns.e'] = rows6
P['pk-patterns-in-the-environment.y'] = lambda: (S(W, 146, *[line(6, 18 + 22 * j, 34, 18 + 22 * j, sw=4) + line(606, 18 + 22 * j, 634, 18 + 22 * j, sw=4) for j in range(6)], *[rect(32 + 72 * i, 5, 72, 136) for i in range(8)]), [box_(32 + 72 * i, 5, 72, 136, 'r') for i in (0, 2, 4, 6)])
def shirtmarks(cx, top, k):
    b, H = SB * k, 6 * ST * k; o = [ln([(cx + s * b, top), (cx + s * (b + 52 * k), top + 62 * k), (cx + s * (b + 14 * k), top + 88 * k), (cx + s * b, top + 66 * k)]) for s in (-1, 1)]
    return [band(cx, i, 'b', top, k) for i in (0, 2, 4)] + o + [['path', f'M{n(cx - b)} {top}H{n(cx - 44 * k)}Q{n(cx)} {n(top + 40 * k)} {n(cx + 44 * k)} {top}H{n(cx + b)}V{n(top + H)}H{n(cx - b)}z', 'k']]
P['pk-patterns-in-the-environment.e'] = lambda: shirtmarks(320, 26, 1.1)


# ---------- 35, 60, 61, 72, 76, 77: plates, cakes, teddies ----------
P['pk-introduce-zero.y'] = lambda: (S(W, 210, *[plate(107 + 213 * i, 105, 98) for i in range(3)]), sum([m_date(107 + d, 105, 1.4) for d in (-44, 0, 44)] + [m_date(533 + d, 105, 1.4) for d in (-28, 28)], []))
def cakes():
    X = [107, 320, 533]; o = [oval(x, 190, 100, 18, '#eee') + rect(x - 76, 104, 152, 84, c, rx=10) + path(f'M{x - 70} 126' + ''.join('q17.5 20 35 0' for _ in range(4)), stroke='white', sw=6) for x, c in zip(X, ('#f6b8d0', '#ffe27a', '#9ecbe8'))]
    return S(W, 212, *o), sum([[['line', x + d, 98, x + d, 58, c], el(x + d, 41, 9, 14, 'y')] for x, k, c in zip(X, (2, 3, 1), 'brg') for d in [44 * (i - (k - 1) / 2) for i in range(k)]], [])
P['pk-represent-1-2-and-3.e'] = cakes
P['pk-represent-6-7-and-8.e'] = lambda: (S(W, 288, plate(160, 144, 140), plate(480, 144, 140)), sum([m_date(160 + 44 * (i % 4 - 1.5), 144 + (34 if i > 3 else -34), 1.3) for i in range(8)] + [m_date(480 + 80 * math.sin(i * math.pi / 4), 144 - 80 * math.cos(i * math.pi / 4), 1.3) for i in range(8)], []))
P['pk-sharing.y'] = lambda: (S(W, 268, *[pk('teddy', 107 + 213 * i, 92, 176) + oplate(107 + 213 * i, 226, 92, 36) for i in range(3)]), sum([m_button(107 + 213 * i + d, 226, 21, 'b') for i in range(3) for d in (-30, 30)], []))
def fiveplates():
    X = [66 + 127 * i for i in range(5)]; Q = [row(2, 44), row(3, 32), [(0, 0)], [(-20, 20), (20, -20)], [(0, -22), (-24, 18), (24, 18)]]
    return S(W, 146, *[plate(x, 73, 56) + dots([(x + a, 73 + b) for a, b in q], 11, '#D62828') for x, q in zip(X, Q)]), [['oval', x - 63, 10, 126, 126, 'b'] for x in (X[0], X[3])]
P['pk-subitise-1-2-and-3.e'] = fiveplates
P['pk-subitise-4-and-5.y'] = lambda: (S(W, 268, plate(160, 134, 130), plate(480, 134, 130)), [disc(160 + a, 134 + b, 19, 'r') for a, b in die(4, 42)] + [disc(480 + a, 134, 19, 'r') for a, _ in row(4, 50)])


# ---------- 37: even groups (balls spread out, never touching) ----------
def evens():
    T = {4: (108, 78, '#D62828', [(-38, -26), (30, -34), (-14, 26), (44, 18)]), 5: (320, 78, '#2F6FD1', [(-52, -10), (-8, -38), (44, -22), (-22, 30), (32, 26)]), 6: (532, 78, '#3F9B3A', [(-54, -22), (-6, -38), (46, -26), (-40, 26), (8, 10), (54, 24)]),
         7: (190, 234, '#F2C300', [(-66, -14), (-24, -38), (24, -24), (68, -34), (-44, 30), (4, 24), (54, 16)]), 8: (450, 234, '#F28C28', [(-72, -24), (-26, -36), (22, -30), (68, -18), (-58, 24), (-12, 12), (34, 18), (76, 30)])}
    return S(W, 312, *[ball(x + a, y + b, 18, c) for x, y, c, q in T.values() for a, b in q]), [['oval', T[k][0] - w, T[k][1] - 72, 2 * w, 144, 'k'] for k, w in ((4, 92), (6, 100), (8, 124))]
P['pk-make-pairs-odd-and-even.e'] = evens


# ---------- 44, 45: day and night, a story ----------
def daynight():
    x, y = at(B2, 0)[0], 0; a = [disc(52, 50, 24, 'y')] + [ln([(52 + 32 * math.sin(i * .7854), 50 - 32 * math.cos(i * .7854)), (52 + 40 * math.sin(i * .7854), 50 - 40 * math.cos(i * .7854))], 'o') for i in range(8)]
    a += [['line', 208, 66, 208, 18, 'k'], pt([(208, 16), (246, 28), (208, 40)], 'p'), box_(126, 104, 164, 106, 'o'), pt([(114, 104), (208, 62), (302, 104)], 'r'), box_(190, 154, 36, 56, 'b'), box_(140, 126, 32, 30, 'y'), box_(244, 126, 32, 30, 'y')] + m_child(62, 212, 104, 'g')
    x = 329; b = [['paint', f'M{x + 262} 22C{x + 222} 26 {x + 222} 82 {x + 268} 82C{x + 244} 70 {x + 244} 36 {x + 262} 22z', 'y']] + m_star(x + 190, 44, 15) + m_star(x + 60, 40, 15)
    b += [['line', x + 28, 96, x + 28, 208, 'k'], ['line', x + 284, 150, x + 284, 208, 'k'], box_(x + 28, 164, 256, 26, 'o'), disc(x + 66, 138, 25, 'y'), ['path', f'M{x + 54} 136q5 6 10 0M{x + 70} 136q5 6 10 0', 'k'], ['paint', f'M{x + 94} 164C{x + 96} 118 {x + 150} 122 {x + 280} 142V164z', 'b']]
    return a + b
P['pk-my-day-and-night.y'] = daynight
BREAD = 'M-52 44L-52 -8C-76 -30 -52 -52 -30 -48L30 -48C52 -52 76 -30 52 -8L52 44Z'
def story():
    a, b, c = [at(B3, i)[0] for i in range(3)]; y = 100; hx = c - 28
    return [['paint', tr(BREAD, a, y, 1.15), 'o'], ['paint', tr(BREAD, b, y, 1.15), 'o'], sq(b, y + 6, 78, 'y')] + [disc(hx, y, 60, 'y'), eye(hx - 20, y - 22), eye(hx + 18, y - 22), ['path', f'M{n(hx - 8)} {y + 22}Q{n(hx + 18)} {y + 40} {n(hx + 44)} {y + 14}', 'k']] + m_sandwich(c + 52, y + 24, .74)
P['pk-order-and-sequence-time.y'] = story


# ---------- 46, 47, 48, 51, 58, 63: squares, rods, doubles ----------
def cells(g, L, c): return [box_(*g.at(i, j), g.u, g.u, c) for i, j in L]
P['pk-order-and-sequence-time.e'] = lambda: (lambda g: cells(g, [(2, 6)], 'r') + cells(g, [(5, j) for j in (4, 5, 6)], 'b') + cells(g, [(8, j) for j in range(1, 7)], 'g'))(Grid(11, 7))
def rods():
    u = 54; X = [6, 258]; o = [line(496, 10, 496, 158, '#c9ccd1', 2), rect(540, 24, u, u), rect(513, 100, 2 * u, u, '#D62828')]
    for x in X: o += [rect(x, 24, 4 * u, u, '#7C4DBC'), rect(x, 24 + u + 12, 4 * u, u, stroke=GREY, sw=2, dash='7 6')] + [line(x + u * i, 24 + u + 12, x + u * i, 24 + 2 * u + 12, GREY, 2, '7 6') for i in (1, 2, 3)]
    y = 24 + u + 12; return S(W, 168, *o), [['path', f'M{X[0] + u * i + 2} {y + 2}h{u - 4}v{u - 4}h{4 - u}z', 'k'] for i in range(4)] + [box_(X[1] + 2 * u * i, y, 2 * u, u, 'r') for i in (0, 1)]
P['pk-patterns-and-relationships.y'] = rods
P['pk-patterns-and-relationships.e'] = lambda: (lambda g: [box_(*g.at(1, 0), 3 * g.u, g.u, 'g'), box_(*g.at(1, 2), 6 * g.u, g.u, 'b')])(Grid(12, 4))
def butterfly():
    wing = lambda s: path(f'M{320 + s * 16} 130C{320 + s * 60} 10 {320 + s * 250} -30 {320 + s * 262} 70C{320 + s * 266} 120 {320 + s * 220} 150 {320 + s * 190} 156C{320 + s * 250} 190 {320 + s * 220} 288 {320 + s * 140} 284C{320 + s * 80} 282 {320 + s * 40} 220 {320 + s * 16} 170z', '#fdf3d0', sw=4)
    o = [path('M314 66Q300 24 276 20M326 66Q340 24 364 20', sw=4), wing(-1), wing(1), oval(320, 156, 18, 88, '#8a5a2b', sw=3), circ(320, 72, 20, '#8a5a2b', sw=3)]
    return S(W, 296, *o), [disc(320 + s * a, b, 20, 'r') for s in (-1, 1) for a, b in ((120, 82), (206, 74), (112, 210), (178, 226))]
P['pk-play-with-and-build-doubles.y'] = butterfly
def fives(): u = 84; x = (W - 5 * u) / 2; Y = [3, 113]; return S(W, 200, *[rect(x + u * i, y, u, u) for y in Y for i in range(5)]), [disc(x + u * (i + .5), y + u / 2, 31, 'r') for y, q in zip(Y, ((0, 1, 2), (0, 2, 4))) for i in q]
P['pk-represent-0-to-5.e'] = fives
P['pk-represent-9-and-10.e'] = lambda: (lambda g: cells(g, [(i, j) for j in (2, 3) for i in range(3, 8)], 'b'))(Grid(12, 6))


# ---------- 57, 59, 62, 73 to 75, 80 ----------
def fingers(cx, base, k=1):
    """a hand with 3 fingers up, and the thumb folded in"""
    y = base - 96 * k; F = [['paint', tr(f'M{a - 12} 20L{a - 12} {t}C{a - 12} {t - 18} {a + 12} {t - 18} {a + 12} {t}L{a + 12} 20Z', cx, y, k), 'y'] for a, t in ((-27, -44), (0, -56), (27, -44))]
    return F + [['paint', tr('M-41 14L41 14L41 56L28 78L28 96L-28 96L-28 78L-41 56Z', cx, y, k), 'y'], ['path', tr('M-41 40C-20 30 0 34 10 42C14 52 0 56 -14 54', cx, y, k), 'k']]
P['pk-represent-0-to-5.y'] = lambda: many(B2, 0, row(3, 84), 28) + fingers(at(B2, 1)[0] + 8, 212, 1.05)
P['pk-represent-1-2-and-3.y'] = lambda: m_cup(170, 125, 1.05) + m_spoon(258, 125, 1.05) + m_cup(396, 125, 1.05) + m_spoon(484, 125, 1.05)
P['pk-represent-9-and-10.y'] = lambda: many(B2, 0, [(a, -30) for a, _ in row(5, 54)] + [(a, 30) for a, _ in row(4, 54)], 19) + many(B2, 1, [(a, b) for b in (-58, 0, 58) for a, _ in row(3, 58)], 19)
P['pk-sort-objects-to-a-type.y'] = lambda: m_leaf(at(B2, 0, .27)[0], 115, 1.2, 'g') + m_leaf(at(B2, 0, .75)[0], 115, 1.2, 'r') + m_stone(at(B2, 1, .25)[0], 120, 1.15) + m_car(at(B2, 1, .72)[0], 118, 1.35, 'b')
P['pk-subitise-0-to-5.y'] = lambda: many(B1, 0, die(4, 52), 26)
P['pk-subitise-1-2-and-3.y'] = lambda: many(B2, 0, row(3, 84), 28) + many(B2, 1, [(0, -46), (-56, 42), (56, 42)], 28)
P['pk-talk-about-time.y'] = lambda: (S(W, 112, *[rect(5 + 91 * i, 10, 84, 92, rx=10) + text(47 + 91 * i, 56, d, 32, bold=True) for i, d in enumerate(('Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'))]), [['fill', 189, 12, 80, 88, 'y'], ['ring', 91, 5, 94, 102, 'r'], ['t', 229, 56, 'Tue', 'k', 32]])
