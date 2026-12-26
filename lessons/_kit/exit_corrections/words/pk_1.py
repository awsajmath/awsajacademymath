"""PK4, first batch: matching, sorting, comparing, simple patterns, 1 to 5, zero, circles and triangles, shapes with 4 sides, position, day and night."""
import math
from kit import *

D = {}
INK, RED, BLUE = '#1A1614', '#C62828', '#0D47A1'
CL = dict(b='#3F7AD6', y='#F2C300', r='#D62828', g='#5DB04A', w='#fff', p='#8E5BC4')


# ---------------------------------------------------------------- my own drawings: things of the exit slides, each 80 by 80
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z:g}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3, d=''): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w:g}' stroke-linecap='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def rect(x, y, w, h, f, k=2, c=INK, r=0, d=''): return f"<rect x='{x:g}' y='{y:g}' width='{w:g}' height='{h:g}' rx='{r}' fill='{f}' stroke='{c}' stroke-width='{k}'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def ell(x, y, a, b, f, k=2, c=INK): return f"<ellipse cx='{x:g}' cy='{y:g}' rx='{a:g}' ry='{b:g}' fill='{f}' stroke='{c}' stroke-width='{k}'/>"
def ball(x, y, r, f, k=2, c=INK): return ell(x, y, r, r, f, k, c)
def path(d, f, k=2, c=INK): return f"<path d='{d}' fill='{f}' stroke='{c}' stroke-width='{k}' stroke-linejoin='round' stroke-linecap='round'/>"
def at(x, y, s, k=1): return f"<g transform='translate({x:g} {y:g}) scale({k:g})'>{s}</g>"
def eye(x, y, r=2.2): return f"<circle cx='{x:g}' cy='{y:g}' r='{r}' fill='{INK}'/>"
def star(x, y, r, f, k=2): return path('M' + 'L'.join(f'{x + q * math.sin(i * math.pi / 5):.1f} {y - q * math.cos(i * math.pi / 5):.1f}' for i in range(10) for q in [r if i % 2 == 0 else r * .45]) + 'Z', f, k)


FING = [(27, 52, 22, 14), (40, 50, 38, 6), (53, 50, 54, 10), (65, 54, 71, 22)]
def hnd(n, num=0):
    """A hand with n fingers up (5 = with the thumb), about 90 by 110. num = 1 counts the fingers."""
    sk = '#C98B5F'; s = ''; fat = lambda a, b, c, d: ln(a, b, c, d, INK, 14.5) + ln(a, b, c, d, sk, 10.5)
    for i, (a, b, c, d) in enumerate(FING):
        if i < n: s += fat(a, b, c, d) + (tx(c, d + 5, i + 1, 13, INK) if num else '')
    if n == 5: s += fat(28, 76, 6, 48) + (tx(7, 54, 5, 13, INK) if num else '')
    s += path('M19 54Q19 48 27 48H65Q73 48 73 56Q74 84 62 94V108H31V94Q20 84 19 66Z', sk)
    for i, (a, b, c, d) in enumerate(FING):
        if i >= n: s += rect(a - 6, 45, 12.5, 20, sk, 2, INK, 6)
    if n < 5: s += fat(28, 80, 46, 72)
    return s


SHIRT = 'M27 8Q40 17 53 8L76 21L68 36L61 31V74H19V31L12 36L4 21Z'
def pj(): return path('M22 6H58L76 20L68 30L56 22V38H24V22L12 30L4 20Z', '#9FC5E8') + path('M24 40H56L58 76H44L40 50L36 76H22Z', '#9FC5E8') + ''.join(star(x, y, 4, '#fff', .5) for x, y in ((33, 16), (47, 28), (32, 52), (49, 62)))
def shirt(k):
    s = path(SHIRT, '#9ECBE8')
    if k == 's': s += ''.join(rect(x, 17 if x != 36 else 14.5, 7, 56 if x != 36 else 58.5, CL['r'], 0, 'none') for x in (22, 36, 50))
    if k == 'd': s += ''.join(ball(x, y, 4, INK, 0) for x, y in ((28, 20), (52, 20), (40, 30), (28, 41), (52, 41), (40, 52), (28, 63), (52, 63), (14, 24), (66, 24)))
    if k == 'f': s += ''.join(''.join(ball(x + 4.6 * math.sin(a * 1.2566), y - 4.6 * math.cos(a * 1.2566), 3.2, '#fff', 1) for a in range(5)) + ball(x, y, 2.6, CL['y'], .8) for x, y in ((28, 25), (51, 27), (40, 44), (28, 62), (52, 62)))
    return s + path(SHIRT, 'none', 2.4)
def button(sh, c, big=1, holes=0):
    r = 30 if big else 17; f = CL[c]; h = holes or (4 if big else 2)
    s = ball(40, 40, r, f) + ball(40, 40, r * .76, 'none', 1) if sh == 'o' else rect(40 - r, 40 - r, 2 * r, 2 * r, f, 2, INK, 5) if sh == 'q' else star(40, 43, 36, f)
    d = r * .24; return s + ''.join(ball(40 + x * d, 40 + y * d, r * .14 if h == 4 else r * .17, '#fff', 1.4) for x, y in ([(-1, -1), (1, -1), (-1, 1), (1, 1)] if h == 4 else [(-1.2, 0), (1.2, 0)]))
def mug(k=1, fill=0):
    """A cup, bottom at y = 78. fill 0 to 1 = water."""
    w, h = 26 * k, 52 * k; y = 78 - h; a = lambda q: w * (.72 + .28 * q); s = ''
    if fill: s += path(f'M{38 - a(fill):g} {78 - h * fill:g}L{38 - a(0):g} 78H{38 + a(0):g}L{38 + a(fill):g} {78 - h * fill:g}Z', '#8CC8EE', 0)
    return s + path(f'M{38 - w:g} {y:g}L{38 - a(0):g} 78H{38 + a(0):g}L{38 + w:g} {y:g}Z', 'none', 3) + path(f'M{38 + w * .97:g} {y + h * .18:g}Q{38 + w * 1.5:g} {y + h * .3:g} {38 + w * .86:g} {y + h * .66:g}', 'none', 3)


def item(c):
    k, _, q = c.partition(':'); f = CL.get(q, CL['y'])
    if k == 'pencil': return rect(33, 24, 14, 44, CL['b']) + rect(33, 68, 14, 8, '#F4A6B8') + path('M33 24L40 4L47 24Z', '#F3D9B1') + path('M37.6 11L40 4L42.4 11Z', INK, 1)
    if k == 'ball': return ball(40, 40, 32, f) + path('M8 40Q40 20 72 40', 'none', 1.8)
    if k == 'balloon': return path('M40 62Q34 70 42 78', 'none', 2) + ell(40, 32, 26, 30, CL['r']) + path('M36 66L40 61L44 66Z', CL['r'], 1.6)
    if k == 'duck': return ell(32, 51, 28, 17, f) + ball(51, 29, 13, f) + ell(68, 31, 9, 4.4, '#F28C28', 1.6) + eye(54, 26, 2.8) + path('M18 48Q31 60 43 48', 'none', 1.8)
    if k == 'cat': return path('M14 36L18 5L35 18Z', '#9A9A9A') + path('M66 36L62 5L45 18Z', '#9A9A9A') + ball(40, 43, 28, '#9A9A9A') + eye(30, 39, 3.4) + eye(50, 39, 3.4) + path('M36 48H44L40 53Z', '#E85D9A', .6)
    if k == 'bear':
        b = '#B0743C'; return ell(40, 56, 19, 19, b) + ell(40, 58, 10, 12, '#E8C9A0', 0) + ell(20, 51, 6, 11, b) + ell(60, 51, 6, 11, b) + ell(28, 73, 9, 5, b) + ell(52, 73, 9, 5, b) + ball(26, 12, 7, b) + ball(54, 12, 7, b) + ball(40, 24, 17, b) + ell(40, 29, 7, 5, '#E8C9A0', 0) + eye(40, 27, 2.4) + eye(34, 20) + eye(46, 20)
    if k == 'car': return path('M22 34V20Q22 15 27 15H50Q55 15 55 20V34', f) + rect(6, 34, 68, 22, f, 2, INK, 5) + ball(22, 58, 9, '#333') + ball(58, 58, 9, '#333')
    if k == 'apple': return ball(40, 46, 30, CL['r']) + ln(40, 18, 44, 6, '#5A3B1A', 3) + ell(54, 10, 10, 5, '#3F9B3A', 1)
    if k == 'sand': return path('M4 72L40 12L76 72Z', '#FBE6B5', 5, '#C98A3C') + ln(8, 74, 72, 74, '#5DB04A', 6) + ln(12, 67, 68, 67, '#E5483B', 4)
    if k == 'juice': return rect(22, 22, 36, 54, '#F5A623', 2, INK, 4) + rect(22, 40, 36, 18, '#fff', 1.4) + ball(40, 49, 6, '#F28C28', 1) + path('M44 22V8L56 4', 'none', 3)
    if k == 'cookie': return ball(40, 40, 33, '#C8904A') + ''.join(eye(x, y, 4) for x, y in ((27, 28), (52, 30), (40, 44), (28, 56), (54, 54)))
    if k == 'book': return path('M14 14L22 8H66V70H22L14 76Z', '#1F4FA8') + rect(22, 8, 44, 62, CL['b']) + rect(31, 20, 26, 12, '#fff', 1.6)
    if k == 'dot': return ball(40, 40, 24, f)
    if k == 'star': return star(40, 43, 36, f)
    if k == 'cube': return rect(6, 6, 68, 68, f, 2.4, INK, 4) + rect(27, 27, 26, 26, 'none', 1.4, INK, 5)
    if k == 'bag': return rect(10, 18, 60, 46, CL['r'], 2, INK, 14) + rect(18, 26, 44, 30, 'none', 1.8, '#fff', 9, '4 4')
    if k == 'frog': return ell(40, 48, 28, 19, '#3F9B3A') + ''.join(ball(x, 27, 9, '#fff') + eye(x, 27, 4) for x in (27, 53)) + path('M28 52Q40 60 52 52', 'none')
    if k == 'shirt': return shirt(q)
    if k == 'but': return button(q[0], q[1], len(q) < 3 or q[2] == 'L', 2 if len(q) == 2 else 0)
    if k == 'pj': return pj()
    if k == 'school': return rect(8, 36, 64, 38, '#E6B980') + path('M3 36L40 14L77 36Z', '#C0504D') + rect(33, 52, 14, 22, '#7A4A24') + rect(14, 44, 11, 11, '#CFE8FB') + rect(55, 44, 11, 11, '#CFE8FB') + ln(40, 14, 40, 2) + rect(40, 2, 11, 7, '#8A1538', 1)
    if k == 'bed': return rect(4, 20, 7, 50, '#B07A3A', 2, INK, 3) + rect(69, 34, 7, 36, '#B07A3A', 2, INK, 3) + rect(8, 46, 64, 15, '#E8D3A8') + ball(24, 41, 8, '#D9A77A') + ln(20, 41, 22, 41, INK, 1.6) + ln(26, 41, 28, 41, INK, 1.6) + rect(30, 38, 41, 13, '#6FA8DC', 2, INK, 5)
    if k == 'bowl': return ln(56, 8, 48, 38, INK, 7) + ln(56, 8, 48, 38, '#BBB', 4) + ''.join(ball(x, 38, 6, '#E8C26A') for x in (17, 30, 43, 56)) + path('M5 40H71Q71 74 38 74Q5 74 5 40Z', '#F28C38')
    if k == 'moon': return rect(2, 2, 76, 76, '#1F2F5C', 2, INK, 12) + path('M48 14A27 27 0 1 0 64 54A22 22 0 1 1 48 14Z', '#FFE79A', 1) + star(62, 24, 7, '#fff', .5) + star(18, 16, 5, '#fff', .5)
    if k == 'sun': return rect(2, 2, 76, 76, '#CFE8FB', 2, INK, 12) + ''.join(ln(40 + 22 * math.cos(a * .7854), 40 + 22 * math.sin(a * .7854), 40 + 32 * math.cos(a * .7854), 40 + 32 * math.sin(a * .7854), '#E59400', 4) for a in range(8)) + ball(40, 40, 16, '#FFC928', 1.6)
    if k == 'cup': return mug(1.3 if q[:1] == 'L' else .62, float(q[1:] or 0))
    if k == 'hand': return at(4, 0, hnd(int(q)), .73)
    if k == 'date': return ell(40, 40, 15, 27, '#8A4B1E') + path('M34 22Q31 40 35 58M44 20Q48 40 45 60', 'none', 1.4)
    if k == 'plate': return ell(40, 40, 38, 38, '#fff') + ell(40, 40, 30, 30, '#FFFEF8', 1, '#BBB') + ''.join(ball(40 + (x - 50) * .8, 40 + (y - 50) * .8, 5.6, CL[c], 1.2) for x, y, c in PL[q])
    if k == 'die': return rect(6, 6, 68, 68, '#fff', 3, INK, 10) + ''.join(ball(x, y, 7, INK if q == '3' else CL['r'], 1) for x, y in {'3': ((22, 22), (40, 40), (58, 58)), '4': ((24, 24), (56, 24), (24, 56), (56, 56)), '1': ((40, 40),), '0': ()}[q])
    if k == 'num': return rect(12, 6, 56, 68, '#FDE2EF', 2.4, INK, 11) + tx(40, 56, q, 46, INK)
    if k == 'flag': return ln(2, 12, 78, 12, '#666', 3) + path('M12 12H68L40 66Z', f)
    if k == 'sign': return rect(36, 60, 8, 20, '#888') + ball(40, 34, 29, '#D9534F') + ball(40, 34, 20, 'none', 2, '#fff')
    if k == 'hoop': return ''
    raise KeyError(c)


#            the plates: dots at x, y (0 to 100) and color; the order is the order of counting
PL = {'0': [], '3': [(50, 24, 'r'), (50, 50, 'r'), (50, 76, 'r')], '4s': [(27, 27, 'r'), (42, 42, 'r'), (58, 58, 'r'), (73, 73, 'r')],
      '5s': [(28, 36, 'r'), (56, 24, 'r'), (76, 46, 'r'), (42, 60, 'r'), (64, 74, 'r')], '5d': [(30, 30, 'r'), (70, 30, 'r'), (30, 70, 'r'), (70, 70, 'r'), (50, 50, 'r')],
      '5c': [(30, 30, 'y'), (70, 30, 'y'), (30, 70, 'y'), (70, 70, 'y'), (50, 50, 'r')]}
def plate(k, num=0, loop=(), hide=(), words=''):
    """A big plate. num = 1 counts the dots, loop = [(cx, cy, rx, ry, turn, word)] rings round some dots (0 to 100), hide = dots that are pale."""
    s = ball(90, 90, 86, '#fff', 3) + ball(90, 90, 72, '#FFFEF8', 1.4, '#BBB')
    for i, (x, y, c) in enumerate(PL[k]):
        X, Y = 90 + (x - 50) * 1.5, 90 + (y - 50) * 1.5; s += ball(X, Y, 13, '#EDE7DC' if i in hide else CL[c], 2) + (tx(X, Y + 6, i + 1, 17, '#fff' if CL[c] == CL['r'] else INK) if num else '')
    for a, b, p, q, t, w in loop:
        X, Y = 90 + (a - 50) * 1.5, 90 + (b - 50) * 1.5; s += f"<ellipse cx='{X:g}' cy='{Y:g}' rx='{p * 1.5:g}' ry='{q * 1.5:g}' fill='none' stroke='{BLUE}' stroke-width='4' transform='rotate({t} {X:g} {Y:g})'/>"
    return SV(180, 214 if words else 180, s + (tx(90, 206, words, 25, INK) if words else ''))


def T(n, w='', **k): return {'i': n, 'w': w, **k}
def row(*it, per=0, gap=12, num=0, first=1):
    """Things in a row: a name or T(name, word, ring = 1 blue ring, x = 1 red cross, card = 1 on a card, z = size, pale = 1). num = 1 counts them, num = n only the first n (-1 = only the first). per = things in a line."""
    it = [T(i) if isinstance(i, str) else i for i in it]; per = per or len(it); m = max(len(str(i['w'])) for i in it); c = max(88 + gap, m * 14 if per < 3 else 0); e = (c - 88 - gap) / 2; lab = num or any(i['w'] for i in it); H = 92 + (34 if lab else 0); s = ''
    for j, i in enumerate(it):
        x, y = 8 + e + j % per * c, 8 + j // per * H; z = i.get('z', 1)
        if i.get('card'): s += rect(x - 2, y - 2, 84, 84, '#FFF7D6' if i['card'] == 2 else '#fff', 2.2, '#777', 12)
        k = (.86 if i.get('card') else 1) * z; g = at(x + 40 - 40 * k, y + 40 - 40 * k, item(i['i']), k); s += f"<g opacity='.25'>{g}</g>" if i.get('pale') else g
        if i.get('x'): s += ln(x + 6, y + 6, x + 74, y + 74, RED, 6) + ln(x + 74, y + 6, x + 6, y + 74, RED, 6)
        if i.get('ring'): s += rect(x - 5, y - 5, 90, 90, 'none', 4.5, BLUE, 26)
        w = j + first if num == 1 or j < abs(num) else i['w']
        if w != '': s += tx(x + 40, y + 111, w, 28 if num else 23 if e else min(23, 152 / max(len(str(w)), 1)), BLUE if num else RED if i.get('x') else INK)
    return SV(per * c - gap + 12, ((len(it) - 1) // per + 1) * H + 6, s)
def grp(*g, per=0, ring=()):
    """Sorted groups, each in its own box: (things, word). ring = these boxes have a blue edge (circled cards)."""
    x = 4; s = ''; m = max(len(a) for a, _ in g); per = per or m; h = (m - 1) // per + 1
    for n, (a, w) in enumerate(g):
        c = min(len(a), per); W = max(c * 74 + 14, len(w) * 12 + 14); s += rect(x, 4, W, h * 74 + 12, '#F4F8FC', 6 if n in ring else 2.4, BLUE if n in ring else INK, 12) + ''.join(at(x + (W - c * 74) / 2 + 3 + i % per * 74, 12 + i // per * 74, item(n), .85) for i, n in enumerate(a)) + tx(x + W / 2, h * 74 + 44, w, 23, INK); x += W + 14
    return SV(x - 10, h * 74 + 56, s)
def f5(s, num=0, hi=()):
    """A five frame: f5('rrr..'). num = 1 counts the counters, 2 counts the boxes, -3 counts only the first 3. hi = yellow boxes."""
    o = ''; c = 58
    for i, q in enumerate(s):
        o += rect(4 + i * c, 4, c, c, '#FFE79A' if i in hi else '#fff', 2.8) + (ball(4 + (i + .5) * c, 4 + c / 2, 21, CL[q]) if q != '.' else '') + (tx(4 + (i + .5) * c, 92, i + 1, 27) if num and (q != '.' or num == 2) and (num > 0 or i < -num) else '')
    return SV(5 * c + 8, 104 if num else c + 8, o)
def track(v, hi=(), ring=None, arr=None):
    """A number track. hi = yellow boxes, ring = this place in a blue ring, arr = (from, to, word) an arrow over it."""
    W = 58; up = 46 if arr else 6; s = ''; q = lambda i: 6 + (i + .5) * W
    for i, n in enumerate(v): s += rect(6 + i * W, up, W, 54, '#FFE79A' if i in hi else '#fff', 2.6) + tx(q(i), up + 38, n, 30, INK)
    if ring is not None: s += rect(8 + ring * W, up + 2, W - 4, 50, 'none', 5, BLUE, 22)
    if arr:
        a, b, w = arr; x, y = q(a), q(b); d = 1 if y > x else -1
        s += path(f'M{x:g} {up - 4}Q{(x + y) / 2:g} {up - 34} {y - d * 7:g} {up - 11}', 'none', 4, BLUE) + path(f'M{y:g} {up - 3}l{-d * 16} -3l{d * 9} -13Z', BLUE, 1, BLUE) + (tx((x + y) / 2, up - 26, w, 18) if w else '')
    return SV(12 + len(v) * W, up + 60, s)
def train(s, hi=None, words=(), q=None):
    """Cubes in a train; '?' an empty box. hi = this cube has a blue ring under the word 'next'."""
    c = 56; o = ''
    for i, k in enumerate(s):
        x = 6 + i * c; o += at(x - 4, 2, item('cube:' + k), .82) if k not in '?.' else rect(x + 2, 8, c - 4, c - 4, '#fff', 2.4, INK, 4, '6 5') + (tx(x + c / 2, 46, '?', 32, RED) if k == '?' else '')
        if words: o += tx(x + c / 2, 88, words[i], 19, BLUE if i == hi else INK)
    if hi is not None: o += rect(6 + hi * c - 1, 5, c + 2, c + 2, 'none', 5, BLUE, 16)
    return SV(len(s) * c + 14, 98 if words else 70, o)
def two(a, b, kind='dot', w=('', ''), x=None, hoop='#E8A317', c=('r', 'r')):
    """2 hoops with a and b things."""
    s = ''; pos = {0: [], 1: [(0, 0)], 2: [(-26, 0), (26, 0)], 3: [(-34, 0), (0, 0), (34, 0)], 4: [(-26, -20), (26, -20), (-26, 20), (26, 20)], 5: [(-34, -20), (0, -20), (34, -20), (-18, 20), (18, 20)]}
    for j, n in enumerate((a, b)):
        X = 84 + j * 168; s += ell(X, 58, 78, 52, '#fff', 6, hoop) + ''.join(at(X + p - 20, 58 + q - 20, item(kind + (':' + c[j][min(i, len(c[j]) - 1)] if kind == 'dot' else '')), .5) for i, (p, q) in enumerate(pos[n])) + (tx(X, 142, w[j], 28, INK) if w[j] != '' else '')
        if x == j or x == 2: s += ln(X - 50, 16, X + 50, 100, RED, 7) + ln(X + 50, 16, X - 50, 100, RED, 7)
    return SV(336, 154 if w != ('', '') else 116, s)
def scale(l, r, t='', words=('', '')):
    d = 20 if t == 'l' else -20 if t == 'r' else 0; Y = 100; s = path('M150 96L170 166H130Z', '#9AA3AD') + ln(62, Y + d, 238, Y - d, INK, 6) + ball(150, Y, 6, INK)
    for x, y, i, w in ((62, Y + d, l, words[0]), (238, Y - d, r, words[1])): s += path(f'M{x - 46} {y}H{x + 46}Q{x} {y + 24} {x - 46} {y}Z', '#D5D9DD') + (at(x - 40, y - 78, item(i)) if i else '') + (tx(x, 194, w, 24, INK) if w else '')
    return SV(300, 202 if any(words) else 172, s)
def chair(p, word=''):
    """The chair of the exit slide with teddy: on, under, or none ('')."""
    b = CL['b']; s = ln(2, 178, 238, 178, '#9AA3AD', 3) + rect(40, 30, 18, 148, b) + rect(40, 92, 160, 14, b, 2, INK, 3) + rect(182, 92, 18, 86, b)
    if p: s += at(84, 100 if p == 'under' else 16, item('bear'), .96)
    return SV(240, 216 if word else 184, s + (tx(120, 210, word, 26, INK) if word else ''))
def box(p, word=''):
    """A box with teddy in it, on it, under it or behind it."""
    b = '#D8A867'; t = {'in': (80, 46), 'on': (80, 12), 'behind': (80, 40)}[p]; s = ln(2, 178, 238, 178, '#9AA3AD', 3); f = rect(62, 92, 116, 86, b, 2.6)
    if p == 'in': s += path('M62 92L78 78H162L178 92Z', '#A87C42') + at(*t, item('bear')) + f
    else: s += (at(*t, item('bear')) + f if p == 'behind' else f + at(*t, item('bear')))
    return SV(240, 216 if word else 184, s + (tx(120, 210, word, 26, INK) if word else ''))
def pool(log=2, water=0, num=0):
    """The frogs of the exit slide. num = 1 counts the frogs in the water."""
    s = rect(4, 4, 292, 76, '#D6ECFA', 0, 'none') + rect(4, 80, 292, 116, '#BFE3A0', 0, 'none') + ell(150, 144, 134, 44, '#7CC4F0') + rect(40, 58, 220, 22, '#A0672F', 2, INK, 10) + rect(4, 4, 292, 192, 'none')
    s += ''.join(at(150 - log * 29 + i * 58, 6, item('frog'), .72) for i in range(log)) + ''.join(at(150 - water * 36 + i * 72 + 5, 106, item('frog'), .76) + (tx(150 - water * 36 + i * 72 + 36, 180, i + 1, 23, INK) if num else '') for i in range(water))
    return SV(300, 200, s)
def tri(P, c, num=0, dots=0, st=''):
    """Any triangle with corners P. num = 1 numbers its 3 sides, dots = 1 its 3 corners, st = 'side' or 'dot': a mark at the start."""
    s = path('M' + 'L'.join(f'{x} {y}' for x, y in P) + 'Z', c, 4); tag = lambda x, y, t: ball(x, y, 14, '#fff', 2.4, RED) + tx(x, y + 7, t, 20, RED)
    if num: s += ''.join(tag((P[i][0] + P[(i + 1) % 3][0]) / 2, (P[i][1] + P[(i + 1) % 3][1]) / 2, i + 1) for i in range(3))
    if dots: s += ''.join(tag(x, y, i + 1) for i, (x, y) in enumerate(P))
    if st == 'side': s += ln(*P[0], *P[1], '#FFD23F', 12)
    if st == 'dot': s += ball(*P[0], 14, '#FFD23F', 2.4)
    return SV(210, 170, s)
DOWN, UP, TURN = [(26, 20), (184, 20), (105, 152)], [(26, 150), (184, 150), (105, 18)], [(30, 20), (184, 20), (30, 152)]
GR, PU = '#7CC45A', '#8E5BC4'
def quad(w, h, c, num=0, x=0):
    """A square or rectangle with its 4 sides numbered."""
    X, Y = 20, 20; s = rect(X, Y, w, h, c, 4); P = [(X + w / 2, Y), (X + w, Y + h / 2), (X + w / 2, Y + h), (X, Y + h / 2)]
    return SV(w + 40, h + 40, s + (''.join(ball(a, b, 14, '#fff', 2.4, RED) + tx(a, b + 7, i + 1, 20, RED) for i, (a, b) in enumerate(P)) if num else ''))
def fold(k):
    """The square of the exit slide: open, half (edge to edge), diag (corner to corner), done."""
    f = '#F4B183'; g = '#E58F55'
    if k == 'open': s = rect(20, 14, 140, 140, f, 3.4) + ln(90, 14, 90, 154, INK, 3.4, '9 8')
    if k == 'half': s = rect(20, 14, 70, 140, f, 3.4) + rect(90, 14, 70, 140, '#fff', 2.4, '#999', 0, '6 6') + path('M144 62Q112 34 66 56', 'none', 5, BLUE) + path('M58 62l18 -15l3 19Z', BLUE, 1, BLUE)
    if k == 'diag': s = path('M20 14L160 154H20Z', f, 3.4) + path('M20 14H160V154', 'none', 2.4, '#999') + ln(20, 14, 160, 154, INK, 2) + ln(26, 20, 154, 148, RED, 7) + ln(154, 20, 26, 148, RED, 7)
    if k == 'done': s = rect(55, 14, 70, 140, g, 3.4) + ''.join(ball(x, y, 14, '#fff', 2.4, RED) + tx(x, y + 7, i, 20, RED) for i, (x, y) in enumerate(((90, 14), (125, 84), (90, 154), (55, 84)), 1))
    return SV(180, 172, s)
def duo(a, w, b, v, up=0):
    """2 of my drawings side by side (up = 1: one under the other) with big words."""
    W = max(a['w'], b['w']) + 14; H = max(a['h'], b['h']) + (6 if up else 0); g = lambda q: f"<g transform='translate({(W - q['w']) / 2:g} 0)'>{q['s']}</g>"
    if up: return SV(W + 40, 2 * H, g(a) + tx(W + 16, a['h'] / 2 + 14, w, 40, INK) + at(0, H, g(b) + tx(W + 16, b['h'] / 2 + 14, v, 40, INK)))
    z = min(44, W * 1.55 / max(len(w), len(v))); return SV(2 * W, H + z + 6, g(a) + tx(W / 2, H + z * .85, w, z, INK) + at(W, 0, g(b) + tx(W / 2, H + z * .85, v, z, INK)))
def hand(n, num=0, cap=''): return SV(100, 146 if cap else 116, at(8, 2, hnd(n, num)) + (tx(50, 140, cap, 24, INK) if cap else ''))
def dates(n, word=''):
    s = ell(140, 74, 134, 68, '#fff', 3) + ell(140, 74, 108, 50, '#FFFEF8', 1.4, '#BBB') + ''.join(at(140 - n * 24 + i * 48 - 9, 40, item('date'), .84) for i in range(n))
    return SV(280, 184 if word != '' else 150, s + (tx(140, 176, word, 30, INK) if word != '' else ''))
def cards(a, b, ring): return row(*[T(f'num:{i}', ring=i == ring) for i in range(a, b + 1)], gap=2, per=3 if b - a > 3 else 0)
NEW = 'Right, not finished'


# ================================================================ match and sort
D['pk-match-objects'] = [Q('The pencil matches the pencil', 'the pencil', [
    W('Pointed to the teddy', 'Did not look for the same', 'Picked the toy they like. They did not look for the same thing.', 'Look here. Find the same.', [
        S('Look at the top card', row(T('pencil', 'pencil', card=2)), '“What is this? A **pencil**.”'), S('Ask: the same?', row(T('bear', 'no', card=1, x=1), T('pencil', 'yes', card=1), T('ball:y', 'no', card=1, x=1)), '“Teddy. Is it the same? **No**.”'),
        S('Put the 2 pencils together', row(T('pencil', card=2), T('pencil', card=1)), '“The **pencil** matches the **pencil**.”')], ('Hold up a spoon. Put out a teddy, a spoon and a cup. Find the match.', 'the spoon', 'the teddy'), use='2 pencils, a teddy, a ball'),
    W('Pointed to the ball', 'Matched the color', 'The top card is yellow. The ball is yellow too. They matched the color.', 'Look at the thing, not the color.', [
        S('Touch the thing on the card', row(T('pencil', 'pencil', card=2)), '“What is **on** the card? A pencil.”'), S('Hold it next to each one', row(T('pencil', card=2), T('ball:y', 'not the same', card=1, x=1)), '“A pencil and a ball. Not the same!”'),
        S('Find the pencil', row(T('bear', card=1), T('pencil', card=1, ring=1), T('ball:y', card=1)), '“Same, same! The **pencil** matches the **pencil**.”')], ('Put a spoon on yellow paper. Put out a spoon and a yellow cup. Match.', 'the spoon', 'the yellow cup'), use='2 pencils, a ball, yellow paper'),
    W('Said only pencil', NEW, 'Found the right card. Now they need the full sentence.', 'Say it with me: “The _ matches the _.”', [
        S('Touch the first pencil', row(T('pencil', 'The pencil', card=2, ring=1), T('pencil', card=1)), '“The **pencil** ...”'), S('Clap the word matches', row(T('pencil', card=2), T('pencil', card=1), gap=50), '“... **matches** ...” (Clap 1 time.)'),
        S('Touch the second pencil', row(T('pencil', card=2), T('pencil', 'the pencil', card=1, ring=1)), '“... the **pencil**. Say it all with me.”')], ('Hold up 2 cups. Ask: What matches?', 'The cup matches the cup', 'cup'), show=2, use='2 pencils')])]

D['pk-match-pictures-and-objects'] = [Q('The ball matches the picture of the ball', 'the ball card', [
    W('Pointed to the duck', 'Matched the color', 'The ball is yellow and the duck is yellow. But a duck is not a ball.', 'Same thing, not same color.', [
        S('Hold up the ball', row(T('ball:y', 'ball')), '“What is it? A **ball**.”'), S('Look at the duck', row(T('ball:y', 'ball'), T('duck:y', 'duck', card=1, x=1)), '“Yellow, yellow. But is a duck a ball? **No**.”'),
        S('Find the ball card', row(T('cat', card=1), T('duck:y', card=1), T('ball:y', card=1, ring=1)), '“The **ball** matches the picture.”')], ('Hold up a red block. Show pictures: a red apple, a cup, a block.', 'the block picture', 'the red apple'), use='a ball and 3 picture cards'),
    W('Pointed to the cat', 'Took the first card', 'Took the first card. They did not look at all 3 cards.', 'Look at every card first.', [
        S('Touch each card', row(T('cat', 'cat', card=1), T('duck:y', 'duck', card=1), T('ball:y', 'ball', card=1)), '“Cat. Duck. Ball.”'), S('Put the ball by the cat', row(T('ball:y'), T('cat', 'not the same', card=1, x=1)), '“A ball and a cat. The same? **No**.”'),
        S('Go on to the ball card', row(T('ball:y'), T('ball:y', 'the same', card=1, ring=1)), '“Yes! The **ball** matches the picture.”')], ('Hold up a spoon. Put 3 pictures in a line: cup, book, spoon.', 'the spoon picture', 'the cup picture'), use='a ball and 3 picture cards'),
    W('Said only ball', NEW, 'Found the right card. Now they need the full sentence.', 'Say: “The ball matches the picture.”', [
        S('Hold up the ball', row(T('ball:y', 'The ball')), '“The **ball** ...”'), S('Move it to the card', row(T('ball:y'), T('ball:y', card=1), gap=56), '“... **matches** ...”'),
        S('Put it on the card', row(T('ball:y', 'the picture', card=1, ring=1)), '“... the **picture**. Say it all with me.”')], ('Hold up a cup. Show the picture of a cup. Ask: What matches?', 'matches the picture', 'cup'), show=1, use='a ball and its picture')])]

D['pk-identify-a-set'] = [Q('Is it a set? No. The pencil does not belong.', 'No, not the pencil', [
    W('Said yes', 'Did not see the pencil', 'Saw 3 things in a box and said yes. They did not ask: does each one belong?', 'Ask for each one: food or drink?', [
        S('Take the things out', row(T('sand'), T('apple'), T('pencil')), '“What do you see?”'), S('Ask 1 question 3 times', row(T('sand', 'yes'), T('apple', 'yes'), T('pencil', 'no', x=1)), '“Food or drink? Yes. Yes. **No!**”'),
        S('Change the pencil', row(T('sand'), T('apple'), T('juice', ring=1)), '“The pencil was **not** in the set. Now it is a set.”')], ('Put 2 toy cars and a spoon in a box. Is it a set of cars?', 'No, not the spoon', 'yes'), use='a lunch box, toy food, a pencil'),
    W('Said only no', NEW, 'No is right. But they did not say why.', 'Say why: “The _ does not belong.”', [
        S('Name the things', row(T('sand', 'sandwich'), T('apple', 'apple'), T('pencil', 'pencil')), '“A sandwich. An apple. A pencil.”'), S('Point to the one that is wrong', row(T('sand', 'food'), T('apple', 'food'), T('pencil', 'not food', x=1)), '“Food. Food. **Not** food.”'),
        S('Say why', row(T('pencil', 'does not belong', x=1)), '“No. The **pencil** does not belong.”')], ('Put 2 books and a shoe on the table. Is it a set? Why?', 'No, not the shoe', 'no'), use='a lunch box, toy food, a pencil'),
    W('Took out the apple', 'Took what they do not like', 'Thought: I do not like apples. But an apple is food, so it belongs.', 'Not “I like it”. Ask: is it food?', [
        S('Say what the set is', row(T('sand'), T('juice'), T('apple')), '“This box is for **food and drinks**.”'), S('Check the apple', row(T('apple', 'food: yes', ring=1)), '“Is an apple food? **Yes**. It stays.”'),
        S('Check the pencil', row(T('sand', 'yes'), T('apple', 'yes'), T('pencil', 'no', x=1)), '“Is a pencil food? **No**. The pencil goes out.”')], ('Put a hat, a sock and a cup in a bag. Clothes: which one goes out?', 'the cup', 'the one they do not like'), use='a lunch box, toy food, a pencil')])]

ALL6 = ['bear', 'car:r', 'car:r', 'duck:y', 'car:r', 'ball:y']
D['pk-sort-objects-to-a-type'] = [Q('Circle the 3 cars', 'the 3 cars', [
    W('Said no rule', NEW, 'Circled the 3 cars. But they did not say how they sorted.', 'Say: “These are cars. These are not cars.”', [
        S('Make 2 groups', grp((['car:r'] * 3, ''), (['bear', 'duck:y', 'ball:y'], ''), per=2), '“What do you see here? And here?”'), S('Point to the cars', row(T('car:r', ring=1), T('car:r', ring=1), T('car:r', ring=1)), '“These are **cars**.”'),
        S('Point to the rest', grp((['car:r'] * 3, 'cars'), (['bear', 'duck:y', 'ball:y'], 'not cars'), per=2), '“These are cars. These are **not** cars.”')], ('Sort 3 blocks and 2 balls. Ask: What is in each group?', 'blocks and not blocks', 'no words'), show=2, use='3 toy cars and 3 other toys'),
    W('Circled all the toys', 'Did not use the word car', 'Circled every toy. We want only the cars.', 'Ask each time: is it a car?', [
        S('Show 1 car', row(T('car:r', 'car')), '“This is a **car**. It has wheels.”'), S('Ask: is it a car?', row(T('bear', 'no', x=1), T('car:r', 'yes'), T('duck:y', 'no', x=1), T('car:r', 'yes'), per=2), '“Is teddy a car? **No**.”'),
        S('Circle only the cars', row(*[T(i, ring=i == 'car:r') for i in ALL6], per=3), '“1, 2, 3 **cars**.”')], ('Put out 2 spoons, a cup and a ball. Ask for the spoons.', '2 spoons', 'all 4 things'), use='3 toy cars and 3 other toys'),
    W('Circled 2 cars', 'Missed 1 car', 'Found 2 cars and stopped. There is 1 more car.', 'Look again. Is there 1 more?', [
        S('Look at 2 cars', row(*[T(i, ring=j in (1, 2)) for j, i in enumerate(ALL6)], per=3), '“2 cars. Are there **more**?”'), S('Point to every toy', row(T('duck:y', 'no'), T('car:r', 'yes!', ring=1), T('ball:y', 'no')), '“Duck, no. **Car, yes!** Ball, no.”'),
        S('Take all the cars out', row('car:r', 'car:r', 'car:r', num=1), '“1, 2, 3. All **3 cars**.”')], ('Mix 4 red blocks with 3 blue blocks. Ask for all the red ones.', '4 red blocks', '3 red blocks'), use='3 toy cars and 3 other toys')])]

BU = dict(a='but:orL', b='but:qbS', c='but:orS', d='but:oyL', e='but:qrL', f='but:obS')
bu = lambda s: [BU[x] for x in s]
D['pk-explore-sorting-techniques'] = [Q('Sort the buttons by color. Then by shape.', 'color, then shape', [
    W('Sorted only 1 way', NEW, 'Sorted by color, and that is right. But they could not find a second way.', 'Mix them up. Look at the shape now.', [
        S('Look at the first way', grp((bu('ace'), 'red'), (bu('bf'), 'blue'), (bu('d'), 'yellow'), per=2), '“I sorted by **color**.”'), S('Mix them. Pick up 2.', row(T(BU['a'], 'round'), T(BU['e'], 'square')), '“Both are red. What is **not** the same?”'),
        S('Sort by shape', grp((bu('acdf'), 'round'), (bu('be'), 'square'), per=2), '“Now I sorted by **shape**.”')], ('4 blocks: big, small red; big, small blue. Sort by color. Another way?', 'by size', 'no other way'), show=2, use='buttons'),
    W('Mixed 2 rules', 'Changed the rule', 'Made a red group and a square group. The red square fits in both!', '1 rule for all the buttons.', [
        S('Look at the red square', row(T(BU['e'], 'red? square?')), '“Is it red? Yes. Is it square? Yes. Oh no!”'), S('Pick 1 rule', row(T(BU['c'], 'red'), T(BU['b'], 'blue'), T(BU['d'], 'yellow')), '“1 rule: **color**.”'),
        S('Use it for all the buttons', grp((bu('ace'), 'red'), (bu('bf'), 'blue'), (bu('d'), 'yellow'), per=2), '“I sorted by **color**.”')], ('Give a red ball, a red block and a blue block. Sort by color.', 'red group, blue group', 'red group, block group'), show=2, use='buttons'),
    W('Put all in 1 line', 'Did not make groups', 'Made a long line. Sorting means: put the same ones together.', 'Same ones together, in a group.', [
        S('Hold up 1 red button', row(T(BU['a'], 'red')), '“What color? **Red**.”'), S('Find more red', row(T(BU['a']), T(BU['c']), T(BU['e'])), '“Same color. They go **together**.”'),
        S('Make the other groups', grp((bu('ace'), 'red'), (bu('bf'), 'blue'), (bu('d'), 'yellow'), per=2), '“3 groups. I sorted by **color**.”')], ('Give 3 red and 3 blue cubes. Ask the child to sort them.', 'a red and a blue group', '1 long line'), show=2, use='buttons')])]

ST = ['but:sy', 'but:sr', 'but:ob', 'but:sg']
D['pk-create-sorting-rules'] = [Q('The round button is the odd one. The rest are stars.', 'the round button', [
    W('Picked the red star', 'Picked by color', 'Looked at the color. But every button here has a different color.', 'Look at the shape, not the color.', [
        S('Say the colors', row(T(ST[0], 'yellow'), T(ST[1], 'red'), T(ST[2], 'blue'), T(ST[3], 'green'), per=2), '“4 colors, all different. Color does not help.”'), S('Say the shapes', row(T(ST[0], 'star'), T(ST[1], 'star'), T(ST[2], 'round'), T(ST[3], 'star'), per=2), '“Star, star, **round**, star.”'),
        S('Take the odd one out', row(T(ST[0]), T(ST[1]), T(ST[2], x=1), T(ST[3]), per=2), '“The **round** button is the odd one.”')], ('Put out a red, a blue and a green block and a yellow ball. Odd one?', 'the ball', 'the red block'), use='star buttons and 1 round button'),
    W('Said all are buttons', 'The rule fits all 4', 'It is true: all 4 are buttons. So this rule does not find the odd one.', 'What do only 3 of them have?', [
        S('Try the rule “buttons”', row(T(ST[0], 'yes'), T(ST[1], 'yes'), T(ST[2], 'yes'), T(ST[3], 'yes'), per=2), '“Button? Yes, yes, yes, yes. No odd one.”'), S('Try the rule “stars”', row(T(ST[0], 'yes'), T(ST[1], 'yes'), T(ST[2], 'no', x=1), T(ST[3], 'yes'), per=2), '“Star? Yes, yes, **no**, yes.”'),
        S('Say the rule', row(T(ST[0], ring=1), T(ST[1], ring=1), T(ST[3], ring=1)), '“My rule is: all the buttons are **stars**. The round one is odd.”')], ('Put out 3 round blocks and 1 square block. What is the rule?', 'all are round', 'all are blocks'), use='star buttons and 1 round button'),
    W('Said it is blue', 'Right button, wrong reason', 'It is the only blue one. But there is also only 1 yellow, 1 red and 1 green.', 'Look at what is the same in the other 3.', [
        S('Hide the round button', row(T(ST[0]), T(ST[1]), T(ST[3])), '“What is the same here? The color? **No**.”'), S('Trace each shape', row(T(ST[0], 'star'), T(ST[1], 'star'), T(ST[3], 'star')), '“Star, star, star. The **shape** is the same.”'),
        S('Put the round one back', row(T(ST[0]), T(ST[1]), T(ST[2], 'round', x=1), T(ST[3]), per=2), '“It is **round**. It is not a star.”')], ('Put out a red, a blue and a green cup and a pink spoon. Why is it odd?', 'it is not a cup', 'it is pink'), use='star buttons and 1 round button')])]


# ================================================================ compare
D['pk-compare-amounts'] = [Q('5 ducks is more. 2 ducks is fewer.', '5 is more, 2 is fewer', [
    W('Said 2 ducks are more', 'Mixed up more and fewer', 'They see 2 different sets, but they mix up the words.', 'More: some are left over.', [
        S('Put them in 2 lines', row(*['duck:y'] * 5, *['duck:b'] * 2, per=5, gap=0), '“What do you see?”'), S('Match 1 to 1', row(*['duck:y'] * 2, *[T('duck:y', ring=1)] * 3, *['duck:b'] * 2, per=5, gap=0), '“1 for you, 1 for you. 3 are left over: **more**!”'),
        S('Say it with your arms', grp((['duck:y'] * 5, 'more'), (['duck:b'] * 2, 'fewer'), per=3), '“Big arms: **more**. Small arms: **fewer**.”')], ('Give 1 child 4 cubes and 1 child 1 cube. Who has more?', 'the child with 4', 'the child with 1'), use='ducks or cubes in 2 colors'),
    W('Pointed to 1 duck', 'Showed a duck, not a set', 'Pointed to 1 duck. More is about the whole group.', 'Show the whole group with your hand.', [
        S('Draw a ring round a set', grp((['duck:y'] * 5, '1 set'), per=3), '“All of these: 1 **set**.”'), S('Draw a ring round the other', grp((['duck:y'] * 5, 'this set'), (['duck:b'] * 2, 'and this set'), per=3), '“2 sets. Put your hand on a set.”'),
        S('Ask again', grp((['duck:y'] * 5, 'more'), (['duck:b'] * 2, 'fewer'), per=3), '“**This set** has more. This set has fewer.”')], ('Put 5 cups here and 3 cups there. Show me the set with more.', 'all 5 cups', '1 cup'), use='ducks or cubes, 2 hoops'),
    W('Said both are the same', 'Saw only: all are ducks', 'All are ducks, so they said the same. They did not look at how many.', 'Not what. How many?', [
        S('Say what is the same', row(T('duck:y', 'duck'), T('duck:b', 'duck')), '“A duck and a duck. Yes, the same thing.”'), S('Count each set', row(*[T('duck:y', i) for i in range(1, 6)], *[T('duck:b', i) for i in (1, 2)], per=5, gap=0), '“How many? **5**. And here? **2**.”'),
        S('Say more and fewer', grp((['duck:y'] * 5, '5: more'), (['duck:b'] * 2, '2: fewer'), per=3), '“5 is **more**. 2 is **fewer**.”')], ('Put 5 red cubes here and 1 red cube there. Same or more?', '5 is more', 'the same'), use='ducks or cubes in 2 colors')])]

AP2 = lambda a='', b='', **k: row(T('apple', a, z=1.05, ring=k.get('l')), T('apple', b, z=.5, ring=k.get('r')))
D['pk-compare-size'] = [Q('Bigger: the left apple. Smaller: the right apple.', 'the left apple is bigger', [
    W('Picked the small apple', 'Mixed up bigger and smaller', 'Showed the small apple for bigger. They mix up the 2 words.', 'Big arms: bigger. Small hands: smaller.', [
        S('Show with your arms', AP2('big', 'small'), '“Big! (Open your arms.) Small. (Close your hands.)”'), S('Put 1 on top of the other', SV(120, 116, at(0, 0, item('apple'), 1.45) + at(34, 40, item('apple'), .6)), '“The small one hides on the big one.”'),
        S('Say the sentence', AP2('bigger', 'smaller', l=1), '“This apple is **bigger** than this apple.”')], ('Hold up a big book and a small book. Show me the bigger one.', 'the big book', 'the small book'), use='a big and a small apple'),
    W('Said both are the same', 'Saw only: both are apples', 'Both are red apples. That is the same. But the size is different.', 'Same thing? Yes. Same size? No.', [
        S('Say what is the same', AP2('apple', 'apple'), '“Apple. Apple. Both are red.”'), S('Put them side by side', SV(170, 116, at(0, 6, item('apple'), 1.3) + at(116, 60, item('apple'), .6) + ln(2, 13, 168, 13, BLUE, 3, '8 6') + ln(2, 108, 168, 108, INK, 3)), '“Look at the top. Do they reach the same line? **No**.”'),
        S('Say bigger and smaller', AP2('bigger', 'smaller'), '“This one is **bigger**. This one is **smaller**.”')], ('Hold up a big shoe and a small shoe. Same size?', 'No, one is bigger', 'the same'), use='a big and a small apple'),
    W('Picked 1 apple 2 times', 'Used the big one for both', 'Showed the big apple for bigger and for smaller.', 'Bigger: this one. Smaller: the other.', [
        S('Give each hand 1 apple', AP2('hand 1', 'hand 2'), '“2 apples. 1 in each hand.”'), S('Lift the big one', AP2('bigger', '', l=1), '“Lift the **bigger** one. Put it down.”'),
        S('Lift the other one', AP2('bigger', 'smaller', r=1), '“Now lift the **smaller** one. It is the other one!”')], ('Put a big cup and a small cup on the table. Bigger? Smaller?', 'big cup, small cup', 'big cup, big cup'), show=2, use='a big and a small apple')])]

D['pk-compare-mass'] = [Q('The book is heavier than the pencil', 'the book', [
    W('Circled the pencil', 'Thinks long or up is heavier', 'The pencil is long, and its side is up. But the heavy side goes down.', 'Heavy goes down.', [
        S('Hold 1 in each hand', row(T('book', 'heavy'), T('pencil', 'light')), '“Which hand goes **down**?”'), S('Put them on the scale', scale('book', 'pencil', 'l', ('down', 'up')), '“The book goes **down**. Down is heavy.”'),
        S('Say the sentence', scale('book', 'pencil', 'l', ('heavier', 'lighter')), '“The **book** is heavier than the pencil.”')], ('Put a long ribbon and a stone on the scale. Which one is heavier?', 'the stone', 'the ribbon'), use='a scale, a book, a pencil'),
    W('Said the book is big', 'Right thing, wrong reason', 'Picked the book because it is big. A big thing can be light.', 'Do not look at big. Look at down.', [
        S('Lift a big light thing', row(T('balloon', 'big, light')), '“A big balloon. Is it heavy? **No!**”'), S('Look at the 2 sides', scale('book', 'balloon', 'l', ('down', 'up')), '“Do not look at big. Which side is **down**?”'),
        S('Look at the book', scale('book', 'pencil', 'l', ('down', 'up')), '“The book is **down**. So the **book** is heavier.”')], ('Put a big balloon and a small stone on the scale. Which is heavier?', 'the stone', 'the balloon'), use='a scale, a book, a balloon'),
    W('Circled both', 'Did not pick 1', 'Circled the book and the pencil. “Heavier” is only 1 of them.', 'Pick 1: the side that is down.', [
        S('Look at a level scale', scale('', ''), '“Nothing on it. Both sides are the same.”'), S('Put the 2 things on it', scale('book', 'pencil', 'l'), '“Oh! Is it still the same? **No**.”'),
        S('Point to the side that is down', scale('book', 'pencil', 'l', ('heavier', '')), '“Only 1 is heavier: the **book**.”')], ('Put a full bottle and a feather on the scale. Which is heavier?', 'the bottle', 'both'), use='a scale, a book, a pencil')])]

D['pk-compare-capacity'] = [Q('The big cup holds more', 'the big cup', [
    W('Picked the small cup', 'Mixed up more and less', 'Mixed up “holds more” and “holds less”. The small cup is full very soon.', 'Pour it. Which cup has room for more?', [
        S('Fill the small cup', row(T('cup:L0', 'big'), T('cup:S.9', 'small: full')), '“The small cup is **full**.”'), S('Pour it into the big cup', row(T('cup:L.25', 'not full'), T('cup:S0', 'empty')), '“Is the big cup full? **No!** It can hold more.”'),
        S('Fill the big cup', row(T('cup:L.95', 'holds more', ring=1), T('cup:S.9', '')), '“The **big cup** holds more.”')], ('Show a bucket and a cup. Which one holds more?', 'the bucket', 'the cup'), use='a big cup, a small cup, water'),
    W('Said both are the same', 'Saw only: both are cups', 'Both are cups. But they do not hold the same.', 'Same thing? Yes. Holds the same? No.', [
        S('Look at the 2 cups', row(T('cup:L0', 'cup'), T('cup:S0', 'cup')), '“A cup. A cup. What is different?”'), S('Fill both to the top', row(T('cup:L.95', 'a lot'), T('cup:S.9', 'a little')), '“A **lot** of water. A **little** water.”'),
        S('Point to the one with more', row(T('cup:L.95', 'more', ring=1), T('cup:S.9', 'less')), '“The **big cup** holds more.”')], ('Show a big box and a small box. Which holds more blocks?', 'the big box', 'the same'), use='a big cup, a small cup, water'),
    W('Said it is big', NEW, 'It is the right cup. Now they need the words “holds more”.', 'Holds: how much goes in.', [
        S('Say the word cup', row(T('cup:L0', 'big cup')), '“This is the **big cup**.”'), S('Pour water in', row(T('cup:L.35', ''), T('cup:L.95', '')), '“Water goes in. The cup **holds** the water.”'),
        S('Say the sentence', row(T('cup:L.95', 'holds more', ring=1), T('cup:S.9', '')), '“The big cup **holds more**.”')], ('Show a bucket and a cup. Say it with “holds more”.', 'The bucket holds more', 'The bucket is big'), show=2, use='a big cup, a small cup, water')])]


# ================================================================ patterns
SHI = lambda *w, **k: row(*[T('shirt:' + a, b, card=1, ring=k.get('ring') == a) for a, b in zip('sdf', w)])
D['pk-explore-simple-patterns'] = [Q('This is a striped (spotted, flower) pattern', 'striped, spotted, flower', [
    W('Said shirt', 'No pattern word', 'Said what the thing is. They did not say what is on it.', 'What is on the shirt? Lines? Dots?', [
        S('Touch the lines', row(T('shirt:s', card=1)), '“It is a shirt. What is **on** it? Lines!”'), S('Give the word', row(T('shirt:s', 'striped', card=1, ring=1)), '“Lines like this are **stripes**. Say: **striped**.”'),
        S('Say all 3 words', SHI('striped', 'spotted', 'flower'), '“This is a **striped** pattern.”')], ('Show a sock with stripes. Ask: What pattern is it?', 'a striped pattern', 'a sock'), use='clothes with patterns'),
    W('Said blue', 'Said the color', 'Said the color. A pattern word tells what comes again and again.', 'Not the color. What comes again?', [
        S('Show 2 blue shirts', row(T('shirt:d', card=1), T('shirt:f', card=1)), '“Blue and blue. Are they the same? **No**.”'), S('Touch the dots', row(T('shirt:d', 'dot, dot, dot', card=1)), '“Dot, dot, dot. The dots come **again and again**.”'),
        S('Say the pattern word', row(T('shirt:d', 'spotted', card=1, ring=1), T('shirt:f', 'flower', card=1)), '“This is a **spotted** pattern.”')], ('Show a red cloth with dots. Ask: What pattern is it?', 'a spotted pattern', 'red'), use='clothes with patterns'),
    W('Mixed up the words', 'Mixed up stripes and spots', 'Showed the lines and said spotted. Lines are stripes. Dots are spots.', 'Draw it in the air: a line or a dot.', [
        S('Draw a line in the air', row(T('shirt:s', 'lines', card=1)), '“Down, down, down: **stripes**.”'), S('Poke dots in the air', row(T('shirt:d', 'dots', card=1)), '“Poke, poke, poke: **spots**.”'),
        S('Point and say', SHI('striped', 'spotted', 'flower'), '“**Striped**. **Spotted**. **Flower**.”')], ('Draw 5 lines on the board. Striped or spotted?', 'striped', 'spotted'), use='clothes with patterns')])]

BYW = ['blue', 'yellow', 'blue', 'yellow', 'blue']
D['pk-copy-and-continue-simple-patterns'] = [Q('Blue, yellow, blue, yellow. Next: blue.', 'blue', [
    W('Added yellow', 'Yellow after yellow', 'The last cube is yellow, so they put yellow again. The colors take turns.', 'Say the colors. Stop. What comes next?', [
        S('Touch and say', train('byby', words=BYW), '“Blue, yellow, blue, yellow ...”'), S('Look at a yellow cube', train('byby?', words=BYW[:4] + ['?']), '“After yellow comes ... **blue**!”'),
        S('Add the blue cube', train('bybyb', hi=4, words=BYW), '“Blue, yellow, blue, yellow, **blue**.”')], ('Build a train: red, green, red, green. What comes next?', 'red', 'green'), use='blue and yellow cubes'),
    W('Added red', 'Took a new color', 'Took a color they like. This train has only blue and yellow.', 'Only the colors that are in the train.', [
        S('Name the 2 colors', row(T('cube:b', 'blue'), T('cube:y', 'yellow')), '“Only 2 colors: **blue** and **yellow**.”'), S('Clap and stamp', train('byby', words=['clap', 'stamp', 'clap', 'stamp', 'clap']), '“Clap, stamp, clap, stamp ... **clap**!”'),
        S('Add the blue cube', train('bybyb', hi=4, words=BYW), '“Clap is blue. The **blue** comes next.”')], ('Build a train: green, white, green, white. What comes next?', 'green', 'red'), show=2, use='blue and yellow cubes'),
    W('Copied only 4 cubes', NEW, 'Copied the 4 cubes. But they did not add the next one.', 'Copy it. Then add 1 more.', [
        S('Look at the empty box', train('byby.'), '“1 box is empty. What goes here?”'), S('Say the colors', train('byby?', words=BYW[:4] + ['?']), '“Blue, yellow, blue, yellow ... **blue**!”'),
        S('Add the blue cube', train('bybyb', hi=4, words=BYW), '“The **blue** comes next. Done!”')], ('Build a train: red, blue, red, blue. Copy it. Add the next.', '5 cubes, the last is red', '4 cubes'), show=2, use='blue and yellow cubes')])]

RYW = ['red', 'yellow'] * 3
D['pk-create-simple-patterns'] = [Q('Color a pattern: red, yellow, red, yellow', 'red, yellow, red, yellow', [
    W('Colored in any order', 'No turns', 'Used both colors, but the colors do not take turns.', 'Red, then yellow. Red, then yellow.', [
        S('Say: my turn, your turn', row(T('dot:r', 'my turn'), T('dot:y', 'your turn')), '“Red. Yellow. Red. Yellow. We take **turns**.”'), S('Start with 2 boxes', train('ry....'), '“**Red, yellow**. Now do it again.”'),
        S('Go on to the end', train('ryryry', words=RYW), '“Red, yellow, red, yellow, red, yellow. A **pattern**!”')], ('Give blue and green cubes. Ask for a pattern.', 'blue, green, blue, green', 'blue, blue, green, blue'), use='red and yellow cubes'),
    W('Colored 3 red, then 3', 'Made 2 groups', 'All the reds first, then all the yellows. Nothing comes again.', 'A pattern comes again and again.', [
        S('Say the colors', train('rrryyy'), '“Red, red, red, yellow, yellow, yellow. The end.”'), S('Clap red, stamp yellow', train('ryry??'), '“Clap, stamp, clap, stamp. It comes **again**.”'),
        S('Build it with cubes', train('ryryry', words=RYW), '“**Red, yellow** again and again.”')], ('Give 3 white and 3 black cubes. Ask for a pattern.', 'white, black, white ...', '3 white, then 3 black'), show=2, use='red and yellow cubes'),
    W('Colored all red', 'Used only 1 color', 'Filled every box with red. We need 2 colors that take turns.', 'Use both colors.', [
        S('Show the 2 colors', row(T('dot:r', 'red'), T('dot:y', 'yellow')), '“How many colors? **2**.”'), S('Red here. Then change.', train('r?....'), '“Red. Now change! **Yellow**.”'),
        S('Change every time', train('ryryry', words=RYW), '“Red, yellow, red, yellow. Now it is a **pattern**.”')], ('Give red and green blocks. Ask for a pattern.', 'red, green, red, green', 'red, red, red, red'), use='red and yellow cubes')])]


# ================================================================ 1, 2, 3
def die(d, w='', **k): return T('die:' + d, w, **k)
D['pk-find-1-2-and-3'] = [Q('2 stars and 2 fingers show 2', '2 stars and 2 fingers', [
    W('Circled the 3 dots', 'Did not count the dots', 'Saw some dots and circled the card. It has 3 dots, not 2.', 'Touch and count: stop at 2?', [
        S('Show 2 fingers', hand(2, 1), '“We look for **2**.”'), S('Count the dots', row(T('dot:p', 1), T('dot:p', 2), T('dot:p', 3, x=1)), '“1, 2, **3**. Is it 2? No!”'),
        S('Circle the cards with 2', grp((('star', 'star'), '2'), (('hand:2',), '2'), ring=(0, 1)), '“**2** stars. **2** fingers.”')], ('Put out 2 cups in one place and 3 spoons in another. Find 2.', 'the cups', 'the spoons'), use='number cards, counters'),
    W('Circled only the stars', NEW, 'Found the 2 stars. But the hand shows 2 too.', 'Fingers can show 2 too.', [
        S('Count the stars', row('star', 'star', num=1), '“1, 2. **2** stars.”'), S('Count the fingers', hand(2, 1), '“1, 2. **2** fingers. This card shows 2 too!”'),
        S('Match them', grp((('star', 'star'), '2'), (('hand:2',), '2'), ring=(0, 1)), '“**2** stars. **2** fingers. Circle both cards.”')], ('Put out 2 cups, 1 ball and 2 spoons. Show me every 2.', 'the cups and the spoons', 'only the cups'), use='number cards, counters'),
    W('Circled the cat', 'Counted the 2 ears', 'Saw 2 ears or 2 eyes. But the card shows 1 cat.', 'Count the cats, not the ears.', [
        S('Touch the cat', row(T('cat', 1)), '“How many **cats**? **1**.”'), S('Touch the stars', row('star', 'star', num=1), '“How many **stars**? 1, **2**.”'),
        S('Circle the cards with 2', grp((('cat',), '1'), (('star', 'star'), '2'), (('hand:2',), '2'), ring=(1, 2)), '“1 cat. 2 fingers. **2 stars and 2 fingers** show 2.”')], ('Show 1 teddy. Ask: How many teddies?', '1', '2'), use='number cards, a toy cat')])]

HIDE = lambda n: SV(180, 180, rect(6, 6, 168, 168, '#EADFCB', 3, INK, 12) + tx(90, 112, n, 62, INK))
D['pk-subitise-1-2-and-3'] = [Q('Look at the dots: 3', '3', [
    W('Counted each dot', 'Counted, did not look', 'The answer 3 is right. But they touched each dot. Here we look and say it.', 'Look fast. Hands behind your back.', [
        S('Show it, then hide it', plate('3'), '“Hands behind your back. **Look!**” (Count to 2 in your head.)'), S('Hide the plate', HIDE('?'), '“What did you **see**?”'),
        S('Show 3 fingers', hand(3), '“I saw **3**. I did not count.”')], ('Hold up 2 fingers fast. Then hide them. How many?', '2, with no counting', 'touches each finger'), show=0, use='a dot plate, a cloth'),
    W('Said 2', 'Looked too fast', 'Saw the top dot and the bottom dot. They missed the dot in the middle.', '3 in a line: top, middle, bottom.', [
        S('Look again', plate('3'), '“Look at the **middle** too.”'), S('Say where the dots are', plate('3', 1), '“Top, **middle**, bottom.”'),
        S('Show the line with fingers', hand(3, 1), '“Top, middle, bottom. That is **3**.”')], ('Put 3 cubes in a line. Show them fast. How many?', '3', '2'), use='a dot plate, counters'),
    W('Said 1', 'Saw 1 line, not 3 dots', 'Saw 1 line of dots. We ask how many dots.', 'How many dots? Not how many lines.', [
        S('Move the dots apart', row('dot:r', 'dot:r', 'dot:r'), '“Is this 1 dot? **No**. There are more.”'), S('Push them in a line', plate('3'), '“They made a line. Did a dot go away? **No**.”'),
        S('Count the dots', plate('3', 1), '“1, 2, 3. There are **3** dots.”')], ('Put 2 counters very close together. How many counters?', '2', '1'), use='a dot plate, counters')])]

D['pk-represent-1-2-and-3'] = [Q('Put 3 counters on the five frame', '3 counters', [
    W('Put 4 counters', 'Did not stop at 3', 'Put counters down and did not stop at 3.', 'Say 3. Stop. Hands up!', [
        S('Show 3 fingers', hand(3, 1), '“How many do I want? **3**.”'), S('1 counter, 1 number', f5('rrr..', 1), '“1, 2, 3. **Stop!** Hands up!”'),
        S('Touch and count', f5('rrr..', 1, hi=(0, 1, 2)), '“1, 2, 3. There are **3** in all.”')], ('Give the child a box of cubes. Say: Give me 2.', '2 cubes', '3 cubes'), use='a five frame and counters'),
    W('Filled all 5 boxes', 'Thinks it must be full', 'Put a counter in every box. A box can stay empty.', 'Empty boxes are OK.', [
        S('Look at the empty frame', f5('.....'), '“5 boxes. Do I fill them all? **No**.”'), S('Put 3 counters', f5('rrr..', 1), '“1, 2, 3. **Stop**.”'),
        S('Touch the empty boxes', f5('rrr..', hi=(3, 4)), '“These 2 stay empty. That is OK! **3** counters.”')], ('Put out 5 cups. Say: Put 1 block in each of 2 cups.', '2 blocks', '5 blocks'), use='a five frame and counters'),
    W('Put 1 in the third box', 'Counted boxes, not counters', 'Counted the boxes 1, 2, 3. Then put 1 counter in box 3.', '3 means 3 counters.', [
        S('Take 3 counters first', row('dot:r', 'dot:r', 'dot:r', num=1), '“1, 2, 3. I have **3** in my hand.”'), S('Put down each counter', f5('rr...', 1), '“1 here. 2 here. I still have **1 more**.”'),
        S('Put down the last one', f5('rrr..', 1), '“1, 2, 3. There are **3** in all.”')], ('Put out 5 plates. Say: Put 2 cookies out, 1 on each plate.', '2 cookies', '1 cookie on plate 2'), use='a five frame and counters')])]

N5 = ['1', '2', '3', '4', '5']
D['pk-1-more'] = [Q('1 more than 3 is 4', '4', [
    W('Pointed to 3', 'Did not count the new one', 'Put the new counter. But they still said the old number.', 'Count the new counter too.', [
        S('Count the old ones', f5('rrr..', 1), '“1, 2, 3. I have 3.”'), S('Put 1 more. Touch it.', f5('rrry.', 1, hi=(3,)), '“1 more! 3 ... **4**.”'),
        S('Point on the track', track(N5, ring=3, arr=(2, 3, '1 more')), '“1 more than 3 is **4**.”')], ('Put 2 cubes in a cup. Add 1 more. How many now?', '3', '2'), use='a five frame, a number track'),
    W('Pointed to 5', 'Put 2 more', 'Filled the frame. They put 2 more counters, not 1.', '1 more: take only 1.', [
        S('Hold up 1 counter', row(T('dot:y', '1')), '“1 more. How many do I take? **1**.”'), S('Put it down. Stop.', f5('rrry.', 1), '“3, and **1 more**. 1 box stays empty.”'),
        S('Hop 1 time', track(N5, ring=3, arr=(2, 3, '1 more')), '“1 hop. 1 more than 3 is **4**.”')], ('Put 2 blocks on the table. Say: Put 1 more. How many now?', '3', '4'), use='a five frame, a number track'),
    W('Pointed to 1', 'Heard only the 1', 'Heard “1 more” and pointed to the number 1.', '1 more, then how many in all?', [
        S('Put the new counter', f5('rrry.'), '“This is the 1 more. Now, how many **in all**?”'), S('Count them all', f5('rrry.', 1), '“1, 2, 3, **4**.”'),
        S('Find 4 on the track', track(N5, ring=3), '“There are **4**. 1 more than 3 is 4.”')], ('1 child stands up. 1 more child stands up. How many children?', '2', '1'), use='a five frame, a number track')])]

D['pk-1-less'] = [Q('Show 5 fingers. Fold 1 down: 4', '4', [
    W('Said 5', 'Said the old number', 'Folded 1 finger down. But they still said 5.', 'Look at the hand again.', [
        S('Show 5 fingers', hand(5, 1), '“**5** fingers.”'), S('Fold 1 down', row(T('hand:5', '5'), T('hand:4', '?')), '“1 finger sleeps. Is it still 5? **No**.”'),
        S('Count the fingers up', hand(4, 1), '“1, 2, 3, 4. 1 less than 5 is **4**.”')], ('Show 3 fingers. Fold 1 down. How many now?', '2', '3'), use='your hands'),
    W('Said 3', 'Folded 2 fingers down', 'Folded 2 fingers, not 1. It is hard to fold 1 finger.', 'Fold only the thumb.', [
        S('Show 5 fingers', hand(5), '“Hello, thumb!”'), S('Fold only the thumb', hand(4), '“Only the **thumb** goes down. 1 less.”'),
        S('Count the fingers up', hand(4, 1), '“1, 2, 3, **4**. 4 fingers.”')], ('Put 4 cubes on the table. Take 1 away. How many now?', '3', '2'), use='your hands')], 'Fold 1 finger'),
  Q('The number before 3 is 2', '2', [
    W('Pointed to 4', 'Mixed up before and after', '4 comes after 3. Before is the other way.', 'Before: 1 step back.', [
        S('Stand on 3', track(N5, hi=(2,)), '“We are on **3**.”'), S('Step back 1', track(N5, hi=(2,), arr=(2, 1, '1 less')), '“**Before**: 1 step back.”'),
        S('Read the number', track(N5, hi=(2,), ring=1), '“**2** is before 3. 1 less than 3 is 2.”')], ('Put number cards 1 to 5 on the floor. What is before 4?', '3', '5'), use='number cards on the floor'),
    W('Pointed to 1', 'Went back to the start', '1 is the first number. We want the one next to 3.', 'Before: right next to it.', [
        S('Put a finger on 3', track(N5, hi=(2,)), '“Here is **3**.”'), S('Go back only 1', track(N5, hi=(2,), arr=(2, 1, '1 hop')), '“**1 hop** back. Stop!”'),
        S('Count to check', track(['1', '2', '3'], ring=1), '“1, **2**, 3. 2 comes before 3.”')], ('Put number cards 1 to 5 on the floor. What is before 5?', '4', '1'), use='number cards on the floor')], 'Before 3')]

D['pk-composition-of-1-2-and-3'] = [Q('Draw 3 dots in the 2 hoops: 1 and 2', '1 and 2', [
    W('Drew 3 in each hoop', 'Used 3 two times', 'Thinks each hoop needs 3. We have only 3 dots for both hoops.', '3 for both hoops together.', [
        S('Take only 3 counters', row('dot:r', 'dot:r', 'dot:r', num=1), '“I have **3**. No more!”'), S('Put 1 here', two(1, 0), '“1 goes here. I still have **2**.”'),
        S('Put the rest here', two(1, 2, w=(1, 2)), '“3 is made up of **1 and 2**.”')], ('Give 2 cubes and 2 cups. Put the 2 cubes in the 2 cups.', '1 and 1', 'wants 2 for each cup'), use='2 hoops, 3 counters'),
    W('Drew 1 in each hoop', 'Made 2, not 3', 'Put 1 dot in each hoop and stopped. That is only 2 dots.', 'Count both hoops: is it 3?', [
        S('Count all the dots', two(1, 1, w=(1, 1)), '“1, 2. Is it 3? **Not yet**.”'), S('Put 1 more', two(1, 2, c=('r', 'ry')), '“1 more dot. Put it here.”'),
        S('Count again', two(1, 2, w=(1, 2)), '“1, 2, 3. 3 is made up of **1 and 2**.”')], ('Put 1 cube in this cup. Make 3 cubes in the 2 cups.', '1 and 2', '1 and 1'), use='2 hoops, 3 counters'),
    W('Drew 3 in 1 hoop', '1 hoop is empty', 'There are 3 dots, but all in 1 hoop. We want 2 parts.', 'Some here, some there.', [
        S('Look at the empty hoop', two(3, 0), '“3 dots. This hoop has **no** dots.”'), S('Move 1 dot', two(2, 1), '“1 dot jumps over. Now there are **2 parts**.”'),
        S('Say the parts', two(2, 1, w=(2, 1)), '“2 and 1. Or **1 and 2**. It is 3 in all.”')], ('Give 2 cubes. Say: Some in this hand, some in that hand.', '1 and 1', '2 in 1 hand'), use='2 hoops, 3 counters')])]


# ================================================================ circles and triangles, position
D['pk-identify-and-name-circles-and-triangles'] = [Q('The middle shape is the triangle', 'the middle shape', [
    W('Picked a circle', 'Thinks it must point up', 'The triangle points down, so they think it is not a triangle.', 'Turn it. It is still a triangle.', [
        S('Show it pointing up', tri(UP, GR), '“What shape is it? A **triangle**.”'), S('Turn it slowly', tri(DOWN, GR), '“I turn it. Did it change? **No**.”'),
        S('Count the sides', tri(DOWN, GR, 1), '“1, 2, 3 straight sides. It is a **triangle**.”')], ('Hold up a paper triangle. It points to the side. What is it?', 'a triangle', 'not a triangle'), show=2, use='a paper triangle and circle'),
    W('Said it is green', 'Right shape, wrong reason', 'Color does not make a triangle. A circle can be green too.', 'Say: 3 straight sides, 3 corners.', [
        S('Show 2 green shapes', SH(dict(t='circle', c='g'), dict(t='triangle', c='g')), '“Green and green. Are both triangles? **No**.”'), S('Touch the corners', tri(DOWN, GR, dots=1), '“1, 2, 3 **corners**.”'),
        S('Touch the sides', tri(DOWN, GR, 1), '“It has **3 straight sides and 3 corners**.”')], ('Hold up a red triangle. How do you know it is a triangle?', '3 sides and 3 corners', 'it is red'), use='a paper triangle and circle')])]

D['pk-compare-circles-and-triangles'] = [Q('Is this a triangle? Yes.', 'Yes', [
    W('Said no', 'It is turned', 'It is turned, so it looks new to them. Turning does not change a shape.', 'Turn the paper. Count the sides.', [
        S('Trace it with a finger', tri(TURN, PU), '“Straight, corner, straight, corner, straight, corner.”'), S('Turn it', tri([(26, 160), (158, 160), (26, 6)], PU), '“I turn it. It is the **same** shape.”'),
        S('Count the sides', tri(TURN, PU, 1), '“1, 2, 3 sides, all straight. **Yes**, it is a triangle.”')], ('Cut out a long thin triangle. Turn it. Is it a triangle?', 'Yes', 'no'), show=2, use='a paper triangle'),
    W('Said it is purple', 'Yes, but wrong reason', 'Color does not tell us the shape. We need the sides and corners.', 'Say: 3 straight sides, 3 corners.', [
        S('Show a purple circle', SH(dict(t='circle', c='p')), '“This is purple. Is it a triangle? **No**.”'), S('Touch the corners', tri(TURN, PU, dots=1), '“1, 2, 3 **corners**.”'),
        S('Touch the sides', tri(TURN, PU, 1), '“**Yes**. It has 3 straight sides and 3 corners.”')], ('Hold up a blue triangle. How do you know it is a triangle?', '3 sides and 3 corners', 'it is blue'), show=2, use='a paper triangle and circle'),
    W('Counted 2 sides', 'Missed the slanted side', 'Counted the top side and the left side. The slanted side counts too.', 'Go all the way round.', [
        S('Put a dot at the start', tri(TURN, PU, st='dot'), '“I start at this corner. I go **all the way round**.”'), S('Put a stick on each side', tri(TURN, PU, 1), '“1 stick, 2 sticks, **3** sticks.”'),
        S('Count the corners too', tri(TURN, PU, dots=1), '“3 sides, 3 corners. **Yes**, it is a triangle.”')], ('Make a triangle with 3 sticks. How many sides?', '3', '2'), use='a paper triangle, 3 sticks')])]

FS = lambda a='', b='', **k: row(T('flag:y', a, ring=k.get('l')), T('sign', b, ring=k.get('r')), gap=30)
D['pk-shapes-in-the-environment'] = [Q('Triangle: a flag. Circle: the sign.', 'a flag and the sign', [
    W('Mixed up the names', 'Says circle for triangle', 'Points to the right things. But they say the wrong shape names.', 'Corners: triangle. Round: circle.', [
        S('Touch the corners', tri(DOWN, CL['y'], dots=1), '“Corner, corner, corner: **triangle**.”'), S('Trace the round shape', row(T('sign', 'round')), '“Round and round, no corners: **circle**.”'),
        S('Point and say', FS('triangle', 'circle'), '“I see a **triangle**. I see a **circle**.”')], ('Hold up a plate. Say: Is it a circle or a triangle?', 'a circle', 'a triangle'), use='a paper flag, a plate'),
    W('Said flag and sign', 'Said the thing, not the shape', 'Named the things. We ask for the shape of the thing.', 'What is it? What shape is it?', [
        S('Ask 2 questions', row(T('flag:y', 'flag')), '“What is it? A flag. What **shape** is it?”'), S('Put a paper shape on it', tri(DOWN, CL['y'], 1), '“3 straight sides. It is a **triangle**.”'),
        S('Do the same for the sign', FS('triangle', 'circle'), '“The flag is a **triangle**. The sign is a **circle**.”')], ('Hold up a clock with a round face. What shape is it?', 'a circle', 'a clock'), use='paper shapes, a paper flag'),
    W('Circled only a flag', NEW, 'Found the triangle. They did not find the circle yet.', '2 jobs: a triangle and a circle.', [
        S('Look at job 1', FS('triangle', '', l=1), '“A **triangle**. Done!”'), S('Do job 2', SH(dict(t='circle', c='r', l='circle')), '“Job 2: find a **circle**. It is round.”'),
        S('Find it in the picture', FS('triangle', 'circle', l=1, r=1), '“The **flag** is a triangle. The **sign** is a circle.”')], ('In the room: find 1 circle and 1 triangle.', 'both shapes', 'only 1 shape'), show=2, use='paper shapes')])]

D['pk-describe-position'] = [Q('Teddy is under the chair', 'under the chair', [
    W('Said on the chair', 'Mixed up on and under', 'On is on top of the seat. Teddy is below the seat.', 'On: on top. Under: below.', [
        S('Put teddy on the chair', chair('on', 'on'), '“Teddy is **on** the chair.”'), S('Move teddy down', chair('under', 'under'), '“Teddy is **under** the chair.”'),
        S('Hands: on top, then below', chair('under'), '“Hand on top: on. Hand below: under. Teddy is **under** the chair.”')], ('Put a ball under the table. Where is the ball?', 'under the table', 'on the table'), use='a teddy and a chair'),
    W('Said in the chair', 'Used in for every place', 'In is for inside a thing, like a box. Teddy is not inside.', 'In: inside. Under: below.', [
        S('Put teddy in a box', box('in', 'in'), '“Teddy is **in** the box. Inside!”'), S('Put teddy below the chair', chair('under', 'under'), '“Is teddy inside? **No**. Teddy is **under** the chair.”'),
        S('Say the sentence', chair('under'), '“Teddy is **under the chair**.”')], ('Put a sock under a chair. Where is the sock?', 'under the chair', 'in the chair'), use='a teddy, a chair, a box'),
    W('Said there', 'No position word', 'Points and says “there”. The word tells us where: on, in, under, behind.', 'Say the word: on, in, under, behind.', [
        S('Play 2 places', duo(chair('on'), 'on', box('behind'), 'behind'), '“**On**. **Behind**. The word tells us where.”'), S('Put teddy under', chair('under', 'under'), '“Close your eyes. I say **under**. You know where!”'),
        S('Say the sentence', chair('under'), '“Teddy is **under the chair**.”')], ('Put a book on a chair. Ask: Where is the book?', 'on the chair', 'there'), use='a teddy, a chair, a box')])]


# ================================================================ 4 and 5
CK5 = lambda num=1, **k: row(*['cookie'] * 5, gap=4, num=num, per=5, **k)
D['pk-find-4-and-5'] = [Q('Count the cookies: 5', '5', [
    W('Said 6', 'Touched 1 cookie 2 times', 'Touched the same cookie again and said 6.', '1 touch, 1 number. Then stop.', [
        S('Touch 1 cookie', CK5(3), '“1 touch, **1** number. 1, 2, 3 ...”'), S('Move each cookie away', row(*[T('cookie', pale=1)] * 3, 'cookie', 'cookie', gap=4), '“I counted it. I **move** it. I do not touch it again.”'),
        S('Count to the end', CK5(), '“1, 2, 3, 4, 5. There are **5** in all.”')], ('Put 4 blocks in a line. How many?', '4', '5'), use='5 cookies or counters'),
    W('Said 4', 'Missed 1 cookie', 'Did not touch every cookie. 1 cookie got no number.', 'Every cookie gets a number.', [
        S('Start at the first cookie', CK5(-1), '“Start **here**. 1.”'), S('Do not stop too soon', CK5(4), '“1, 2, 3, 4. Is there **1 more**? Yes!”'),
        S('Count the last cookie', CK5(), '“... **5**. There are 5 in all.”')], ('Put 5 cups in a line. How many?', '5', '4'), use='5 cookies or counters'),
    W('Counted but no total', NEW, 'Counted 1, 2, 3, 4, 5. But they did not answer “How many?”.', 'The last number tells how many.', [
        S('Count together', CK5(), '“1, 2, 3, 4, 5.”'), S('Say the last number again', row(T('num:5', 'the last number')), '“The last number is **5**. 5! Say it big.”'),
        S('Draw a ring in the air', SV(480, 110, ''.join(at(24 + i * 88, 14, item('cookie')) for i in range(5)) + rect(4, 4, 472, 100, 'none', 5, BLUE, 46)), '“All of these: **5** in all.”')], ('Put 3 toys in a line. The child counts. Ask: How many?', '3', 'counts 1, 2, 3 again'), use='5 cookies or counters')])]

PL2 = duo(plate('4s'), '4', plate('5s'), '5')
D['pk-subitise-4-and-5'] = [Q('Look at the dots: 4, then 5', '4, then 5', [
    W('Counted each dot', 'Counted, did not look', 'Touched each dot. Here we look at small groups and say how many.', 'Look for 2 and 2.', [
        S('Show it, then hide it', plate('4s'), '“Hands behind your back. **Look!**”'), S('Look for 2 and 2', plate('4s', loop=[(34.5, 34.5, 23, 11, 45, ''), (65.5, 65.5, 23, 11, 45, '')]), '“I see 2. I see 2. That is **4**.”'),
        S('Do the same for plate 2', plate('5s', loop=[(42, 30, 26, 14, -23, ''), (61, 60, 31, 27, 0, '')]), '“I see 2. I see 3. That is **5**. First 4, then 5.”')], ('Show 4 fingers fast. Then hide them. How many?', '4, with no counting', 'touches each finger'), use='dot plates, a cloth'),
    W('Said 3, then 5', 'Missed a dot in the line', 'A long line is hard to see. They missed 1 dot on plate 1.', 'Cut the line: 2 and 2.', [
        S('Look at the line', plate('4s'), '“A line of dots. How many?”'), S('Put a finger in the middle', plate('4s', loop=[(34.5, 34.5, 23, 11, 45, ''), (65.5, 65.5, 23, 11, 45, '')]), '“2 on this side. 2 on this side.”'),
        S('Count to check', PL2, '“1, 2, 3, 4. This plate has **4**. The other plate has **5**.”')], ('Put 4 cubes in a line. Show them fast. How many?', '4', '3'), use='dot plates, counters'),
    W('Said 4, then 4', 'Missed 1 dot on plate 2', 'The dots on plate 2 are all over the plate. They missed 1.', 'See 2. See 3. That is 5.', [
        S('Look at plate 2', plate('5s'), '“The dots are all over the plate.”'), S('Find 2 and 3', plate('5s', loop=[(42, 30, 26, 14, -23, ''), (61, 60, 31, 27, 0, '')]), '“I see **2**. I see **3**.”'),
        S('Count to check', PL2, '“2 and 3 is 5. First **4**, then **5**.”')], ('Drop 5 counters on a plate. Show them fast. How many?', '5', '4'), use='dot plates, counters')])]

D['pk-represent-4-and-5'] = [Q('The five frame is full: 5 counters', '5', [
    W('Circled 6', 'Counted a counter 2 times', 'Touched 1 counter 2 times. A five frame can never show 6.', '1 touch, 1 number.', [
        S('Count the boxes', f5('.....', 2), '“5 boxes. 1 counter in each box.”'), S('Touch each counter 1 time', f5('rrrrr', -3), '“1, 2, 3 ... Move your finger on.”'),
        S('Stop at the last one', f5('rrrrr', 1), '“4, **5**. Stop! The frame is full: **5**.”')], ('Put 4 counters on a five frame. How many?', '4', '5'), use='a five frame and counters'),
    W('Circled 4', 'Missed 1 counter', 'Stopped 1 counter too soon.', 'Full frame: 5. Look at the last box.', [
        S('Look at a frame with 4', f5('rrrr.', 1, hi=(4,)), '“4 counters. 1 box is **empty**.”'), S('Look at our frame', f5('rrrrr', hi=(4,)), '“Is a box empty? **No**. It is full!”'),
        S('Count them all', f5('rrrrr', 1), '“1, 2, 3, 4, **5**. Full is 5.”')], ('Hold up 1 full hand. How many fingers?', '5', '4'), use='a five frame and counters'),
    W('Showed 4 fingers', 'Right number, not the hand', 'Circled 5. Then they showed 4 fingers. They forgot the thumb.', '1 full hand is 5.', [
        S('Look at the full frame', f5('rrrrr', 1), '“**5** counters.”'), S('Look at 4 fingers', hand(4, 1), '“1, 2, 3, 4. Where is the **thumb**?”'),
        S('Open the hand', hand(5, 1), '“1 full hand is **5**.”')], ('Say: Show me 5 fingers.', '5 with the thumb', '4 fingers'), show=2, use='a five frame, your hands')])]

D['pk-composition-of-4-and-5'] = [Q('5 frogs. 2 on the log. 3 in the pool.', '3', [
    W('Said 2', 'Said the part on the log', 'Said the 2 frogs we can see. The question is about the pool.', 'Where? In the pool.', [
        S('Point to the log', pool(2), '“**2** on the log. How many in the **pool**?”'), S('Look at the 5 boxes', f5('rr...', hi=(2, 3, 4)), '“2 are here. **3** boxes are empty.”'),
        S('Put frogs in the pool', pool(2, 3, 1), '“1, 2, 3. **3** in the pool.”')], ('4 toy cars. 1 on the table, the rest in a box. How many in the box?', '3', '1'), use='5 toy frogs or counters'),
    W('Said 5', 'Said the whole', '5 is all the frogs. 2 are on the log, so not all 5 are in the pool.', '5 is all. 2 are not in the pool.', [
        S('Show all 5', row(*['frog'] * 5, gap=2, num=1), '“**5** frogs in all.”'), S('Put 2 on the log', row(*[T('frog', 'log')] * 2, *['frog'] * 3, gap=2), '“2 sit on the log. Now look at the rest.”'),
        S('Count the rest', pool(2, 3, 1), '“1, 2, 3. **3** in the pool. The whole is 5.”')], ('4 cubes. 2 in my hand, the rest in a cup. How many in the cup?', '2', '4'), use='5 toy frogs or counters'),
    W('Circled 4', 'Counted 1 frog again', 'Counted on from 2: they put up a finger for 2, 3, 4 and 5. That is 4 fingers.', '2 are there. Start with 3.', [
        S('Say 2 for the log', f5('rr...', 1), '“1, **2**. They are on the log.”'), S('Put the new counters', f5('rryyy', 1), '“3, 4, 5. How many did I put? 1, 2, **3**.”'),
        S('Look at the pool', pool(2, 3, 1), '“**3** in the pool. 2 and 3 is 5.”')], ('5 cubes. 1 in my hand, the rest in a cup. How many in the cup?', '4', '5'), use='5 toy frogs or counters')])]

BAG = lambda n, num=0, all=0: SV(380, 178, ell(96, 78, 86, 68, '#fff', 8, '#E8A317') + at(68, 50, item('bag'), .72) + ''.join(at(200 + i % 2 * 88, 6 + i // 2 * 82, item('bag'), .72) + (tx(273 + i % 2 * 88, 44 + i // 2 * 82, i + 1, 25) if num else '') for i in range(n)) + tx(96, 172, 'inside', 22, INK) + tx(272, 172, 'outside', 22, INK))
D['pk-composition-of-1-5'] = [Q('5 beanbags. 1 inside. 4 outside.', '4', [
    W('Said 1', 'Said the part inside', 'Said the 1 bag we can see inside. The question is about outside.', 'Where? Outside the hoop.', [
        S('Point inside', BAG(0), '“**1** is inside. How many **outside**?”'), S('Look at the 5 boxes', f5('r....', hi=(1, 2, 3, 4)), '“1 is here. How many boxes are empty? **4**.”'),
        S('Count outside', BAG(4, 1), '“1, 2, 3, 4. **4** are outside.”')], ('3 cubes. 1 in the cup, the rest on the table. How many on the table?', '2', '1'), use='a hoop and 5 beanbags'),
    W('Circled 5', 'Said the whole', '5 is all the bags. But 1 is inside, so not all 5 are outside.', '5 is all. 1 is inside.', [
        S('Count all the bags', row(*['bag'] * 5, gap=2, num=1), '“**5** in all.”'), S('Throw 1 in the hoop', BAG(4), '“1 is inside. Are 5 still outside? **No**.”'),
        S('Count outside', BAG(4, 1), '“1, 2, 3, 4. **4** outside. The whole is 5.”')], ('3 blocks. 1 in a box, the rest outside. How many outside?', '2', '3'), use='a hoop and 5 beanbags'),
    W('Circled 3', 'Missed 1 bag', 'Lost 1 bag. 1 inside and 3 outside is only 4 bags.', 'Check: is it 5 in all?', [
        S('Show 5 fingers', hand(5, 1), '“5 bags. 5 fingers.”'), S('Fold 1 finger for inside', hand(4, 1), '“1 is inside. Fold **1** down. **4** are up.”'),
        S('Check with the bags', BAG(4, 1), '“**4** outside and 1 inside. That is 5.”')], ('4 cubes. 1 in the cup, the rest on the table. How many on the table?', '3', '2'), use='a hoop and 5 beanbags')])]


# ================================================================ shapes with 4 sides
B4 = '#5B8CF0'; G4 = '#3FAE5A'
D['pk-identify-and-name-shapes-with-4-sides'] = [Q('Shapes with 4 sides: the square and the rectangle', 'square and rectangle', [
    W('Circled only a square', 'Missed the rectangle', 'Thinks only a square has 4 sides. A long shape can have 4 sides too.', 'Count the sides on every shape.', [
        S('Count on the square', quad(120, 120, B4, 1), '“1, 2, 3, **4** sides.”'), S('Count on the rectangle', quad(200, 110, G4, 1), '“1, 2, 3, **4** sides. This one too!”'),
        S('Circle both', SH(dict(t='square', c='b', l='4', ring=1), dict(t='rectangle', c='g', l='4', ring=1)), '“The **square and the rectangle** have 4 sides.”')], ('Hold up a sheet of paper. Does it have 4 sides?', 'Yes', 'no, it is not a square'), use='paper shapes'),
    W('Circled the triangle', 'Counted 1 side 2 times', 'Went round the triangle and counted the first side again: 4.', 'Mark the first side. Stop there.', [
        S('Mark the first side', tri(UP, '#E8504A', st='side'), '“I put a sticker on this side. I **start** here.”'), S('Count and stop', tri(UP, '#E8504A', 1), '“1, 2, 3. The sticker! **Stop**. It has only 3.”'),
        S('Count the other shapes', duo(quad(110, 110, B4, 1), 'square', quad(180, 110, G4, 1), 'rectangle'), '“4 and 4. The **square and the rectangle**.”')], ('Make a triangle with 3 sticks. How many sides?', '3', '4'), use='paper shapes, stickers'),
    W('Circled all 4 shapes', 'Counted shapes, not sides', 'Heard “4” and circled 4 shapes. We want 4 sides on 1 shape.', 'Sides: the lines round 1 shape.', [
        S('Touch 1 side', SV(160, 160, rect(20, 20, 120, 120, B4, 4) + ln(20, 20, 140, 20, RED, 11)), '“This line is a **side**.”'), S('Look at the round shape', SH(dict(t='circle', c='y', x=1)), '“Does it have 4 straight sides? **No**.”'),
        S('Circle the ones with 4 sides', SH(dict(t='square', c='b', l='4', ring=1), dict(t='rectangle', c='g', l='4', ring=1)), '“4 sides. 4 sides. The **square and the rectangle**.”')], ('Put out a square, a circle, a triangle. Which has 4 sides?', 'the square', 'all of them'), use='paper shapes')])]

D['pk-combine-shapes-with-4-sides'] = [Q('Fold the square on the line. You make a rectangle.', 'the rectangle', [
    W('Circled the triangle', 'Folded corner to corner', 'Folded from corner to corner. That makes a triangle. The line is in the middle.', 'Fold on the line, side to side.', [
        S('Find the line', fold('open'), '“Here is the **line**. We fold on it.”'), S('Fold side to side', fold('half'), '“This side goes on **that side**. Press it.”'),
        S('Count the sides', fold('done'), '“1, 2, 3, 4 sides. It is a **rectangle**.”')], ('Give a paper napkin with a line down the middle. Fold on the line.', 'a rectangle', 'a triangle'), use='square paper with a line'),
    W('Said a square', 'Thinks it stays a square', 'The paper was a square. After the fold it is half as wide.', 'Look at the new shape.', [
        S('Look before the fold', fold('open'), '“4 sides, all the **same**. A square.”'), S('Fold on the line', fold('half'), '“Fold it. Is it the same shape now? **No**.”'),
        S('Look after the fold', fold('done'), '“2 long sides, 2 short sides. It is a **rectangle**.”')], ('Fold a square cloth on its middle line. What shape is it now?', 'a rectangle', 'a square'), show=2, use='square paper with a line'),
    W('Circled the circle', 'Guessed, did not fold', 'Picked a shape they like. They did not fold the paper.', 'Fold first. Then look.', [
        S('Give the child paper', fold('open'), '“Your turn. Fold on the **line**.”'), S('Touch the sides', fold('done'), '“Straight, straight, straight, straight. Is it round? **No**.”'),
        S('Match it to the cards', SH(dict(p=[[28, 0], [72, 0], [72, 100], [28, 100]], c='o', l='A', ring=1), dict(t='circle', c='y', l='B'), dict(t='triangle', c='r', l='C')), '“It looks like this card. It is the **rectangle**.”')], ('Fold a square napkin on its middle line. Round or straight sides?', 'straight sides', 'round'), use='square paper with a line')])]


# ================================================================ day and night
DN = ['pj', 'school', 'bed', 'bowl']
D['pk-my-day-and-night'] = [Q('At night: the pajamas and the bed', 'the pajamas and the bed', [
    W('Circled only 1 picture', NEW, 'Found 1 night picture and stopped. There are 2.', 'Ask for each picture: day or night?', [
        S('Look at the moon', row(T('moon', 'night')), '“The moon is up. It is **night**.”'), S('Ask 4 times', row(T('pj', 'night'), T('school', 'day'), T('bed', 'night'), T('bowl', 'day'), per=2), '“Night? Yes. Night? No. Night? **Yes!** Night? No.”'),
        S('Circle 2 pictures', row(T('pj', ring=1), T('bed', ring=1)), '“The **pajamas** and the **bed**.”')], ('Act: brush teeth for bed, sleep, play outside. Which are at night?', 'brush teeth and sleep', 'only sleep'), use='day and night picture cards'),
    W('Circled the school', 'Mixed up day and night', 'We go to school in the day. The sun is up.', 'Sun: day. Moon: night.', [
        S('Show the sun and the moon', row(T('sun', 'day'), T('moon', 'night')), '“Sun: **day**. Moon: **night**.”'), S('Put the school under the sun', row(T('sun', 'day'), T('school', 'school')), '“Is the sun up at school? **Yes**. It is day.”'),
        S('Put the rest under the moon', row(T('moon', 'night'), T('pj', 'pajamas'), T('bed', 'bed')), '“At night: the **pajamas and the bed**.”')], ('Hold up a school bag. Day or night?', 'day', 'night'), use='day and night picture cards'),
    W('Circled the bowl', 'Thinks of dinner', 'We eat at night too. But this bowl is cereal for breakfast. Ask the child why.', 'Breakfast is in the morning.', [
        S('Ask about the bowl', row(T('bowl', 'breakfast')), '“This is **breakfast**. We eat it when we wake up.”'), S('Put it under the sun', row(T('sun', 'day'), T('bowl', 'breakfast')), '“We wake up. The sun comes up. It is **day**.”'),
        S('Find the night pictures', row(T('moon', 'night'), T('pj', 'pajamas'), T('bed', 'bed')), '“At night: the **pajamas and the bed**.”')], ('Act: you wake up and eat breakfast. Day or night?', 'day', 'night'), use='day and night picture cards')])]


# ================================================================ zero to 5
D['pk-introduce-zero'] = [Q('The empty plate shows zero', 'the empty plate', [
    W('Circled the full plate', 'Zero means nothing there', 'Picked the plate with dates. They think a number needs things to count.', 'Zero: none left.', [
        S('Count the dates', dates(4), '“1, 2, 3, 4 dates.”'), S('Eat them all', duo(dates(2), '2', dates(1), '1', up=1), '“Yum! 2 left. 1 left ...”'),
        S('Look at the plate', dates(0, '0'), '“All gone! **Zero** dates.”')], ('Put 2 cubes in 1 cup and nothing in another cup. Show me zero.', 'the empty cup', 'the cup with 2'), show=2, use='a plate and 4 dates or counters'),
    W('Said 1', 'Counted the plate', 'Counted 1 plate. We count the dates, not the plate.', 'Count the dates, not the plate.', [
        S('Point to 1 date', dates(1, '1'), '“**1** date.”'), S('Take it away', dates(0, '?'), '“How many **dates** now? Not the plate.”'),
        S('Say zero', dates(0, '0'), '“There are **zero** dates.”')], ('Show an empty box. Ask: How many balls are in the box?', 'zero', '1'), show=2, use='a plate and dates or counters'),
    W('Said nothing there', NEW, 'It is true. Now give them the number word: zero.', 'The number for nothing is zero.', [
        S('Look at the plate', dates(0), '“Nothing there. Yes! We have a **number** for that.”'), S('Show the number', row(T('num:0', 'zero')), '“This is **zero**.”'),
        S('Say the sentence', dates(0, '0'), '“There are **zero** dates.”')], ('Show an empty cup. Ask: How many cubes?', 'zero', 'nothing'), use='a plate, the number card 0')])]

D['pk-find-0-to-5'] = [Q('The empty card shows zero', 'the empty card', [
    W('Said 1', 'Counted the card', 'Counted 1 card. We count what is on the card.', 'Count the dots, not the card.', [
        S('Show 1 dot on a card', row(die('1', '1')), '“1 dot is **1**.”'), S('Take the dot away', row(die('0', '0')), '“How many **dots** are on this card? None: **0**.”'),
        S('Say each card', row(die('4', '4'), die('0', '0', ring=1), T('hand:2', '2')), '“4. **Zero**. 2. The empty card shows zero.”')], ('Show an empty plate. Ask: How many cookies?', 'zero', '1'), use='dot cards, counters'),
    W('Circled the 4 dots', 'Looked for dots', 'Thinks a number card must have dots. Zero has no dots.', 'Zero: no dots at all.', [
        S('Count the 4 dots', row(die('4', '4')), '“1, 2, 3, 4. This is **4**, not zero.”'), S('Show a closed hand', hand(0, cap='0'), '“No fingers up: **zero**.”'),
        S('Find the card with no dots', row(die('4', '4'), die('0', '0', ring=1), T('hand:2', '2')), '“No dots. The **empty card** shows zero.”')], ('Put 3 cubes in 1 hand and none in the other. Which hand shows zero?', 'the empty hand', 'the hand with 3'), use='dot cards, your hands'),
    W('Said no card has it', 'Thinks empty is no number', 'Thinks the empty card is not a number card. But empty is a number: 0.', 'Empty has a number: 0.', [
        S('Count down with fingers', row(T('hand:2', '2'), T('hand:1', '1'), T('hand:0', '0')), '“2, 1, **zero**.”'), S('Put 0 under the card', row(die('0', '0')), '“No dots. I write **0**.”'),
        S('Say each card', row(die('4', '4'), die('0', '0', ring=1), T('hand:2', '2')), '“4, **0**, 2. The empty card shows zero.”')], ('Put a cup with 2 cubes and an empty cup. Which cup shows zero?', 'the empty cup', 'no cup'), use='dot cards, number cards')])]

PZ = duo(plate('5d'), '5', plate('0'), '0')
D['pk-subitise-0-to-5'] = [Q('How many dots? 5, then 0', '5, then 0', [
    W('Showed 1 finger', 'Counted the empty plate', 'Counted 1 plate. No dots is zero: a closed hand.', 'No dots: closed hand.', [
        S('Look at the empty plate', plate('0'), '“How many **dots**? None.”'), S('Show it with your hand', hand(0, cap='0'), '“No dots, no fingers. **Zero**.”'),
        S('Do both plates', PZ, '“5: open hand. **0**: closed hand.”')], ('Show an empty cup. Ask: Show me how many cubes.', 'a closed hand', '1 finger'), use='2 dot plates, your hands'),
    W('Said 4, then 0', 'Missed the middle dot', 'Saw the 4 dots at the corners. They missed the dot in the middle.', '4 and 1 in the middle.', [
        S('Look at the corners', plate('5d', hide=(4,)), '“I see **4** at the corners.”'), S('Look in the middle', plate('5d', loop=[(50, 50, 14, 14, 0, '')]), '“And **1** in the middle!”'),
        S('Say how many', PZ, '“4 and 1 is **5**. The other plate has **0**.”')], ('Put 4 cubes in a square and 1 in the middle. How many?', '5', '4'), use='2 dot plates, counters'),
    W('Said 6, then 0', 'Counted a dot 2 times', 'Went round the plate and counted the first dot again.', 'Look: 4 and 1. That is 5.', [
        S('Touch each dot 1 time', plate('5d', 1), '“1, 2, 3, 4, 5. **Stop**.”'), S('Now do not touch. Look.', plate('5d', loop=[(50, 50, 14, 14, 0, '')]), '“4 corners and 1 in the middle: **5**.”'),
        S('Look at both plates', PZ, '“This plate has **5**. This plate has **0**.”')], ('Put 4 cubes in a circle. How many?', '4', '5'), use='2 dot plates, counters')])]

APN = lambda num=1, **k: row(*['apple'] * 3, num=num)
D['pk-represent-0-to-5'] = [Q('Count the apples: 3', '3', [
    W('Circled 4', 'Counted 1 apple 2 times', 'Touched 1 apple 2 times and said 4.', '1 touch, 1 number.', [
        S('Touch 1 apple', APN(-1), '“1 touch: **1**.”'), S('Move your finger on', APN(2), '“Next apple: **2**. I do not go back.”'),
        S('Stop at the last apple', APN(), '“1, 2, 3. Stop! There are **3**.”')], ('Put 2 cups on the table. How many?', '2', '3'), use='3 apples or counters, number cards'),
    W('Circled 2', 'Missed 1 apple', 'Stopped too soon. The last apple got no number.', 'Every apple gets a number.', [
        S('Look at all the apples', row('apple', 'apple', 'apple'), '“Look here, here and **here**.”'), S('Put a counter on each', row(*[T('dot:y')] * 3, *['apple'] * 3, per=3), '“1 counter for each apple.”'),
        S('Count to the end', APN(), '“1, 2, **3**. There are 3.”')], ('Put 4 blocks on the table. How many?', '4', '3'), use='3 apples or counters, number cards'),
    W('Circled 5', 'Counted the number cards', 'Said the numbers on the cards up to 5. We count the apples.', 'Count the apples, then find the card.', [
        S('Hide the number cards', row('apple', 'apple', 'apple'), '“Only look at the **apples**.”'), S('Count the apples', APN(), '“1, 2, **3**.”'),
        S('Find the card', cards(0, 5, 3), '“3 apples. Circle the **3**.”')], ('Put 2 balls out. Put cards 0 to 5 under them. Which card?', '2', '5'), show=2, use='3 apples or counters, number cards')])]


# ================================================================ 2 parts of 5
R5 = lambda s, **k: row(*['dot:' + c for c in s], gap=0, per=5, **k)
D['pk-composition'] = [Q('2 parts of 5: 3 red and 2 yellow', '3 red and 2 yellow', [
    W('Colored all 5 red', 'Made only 1 part', 'Colored every circle red. We want 2 parts: some red, the rest yellow.', 'Some red. The rest yellow.', [
        S('Show 2 colors', row(T('dot:r', 'some'), T('dot:y', 'the rest')), '“**2** colors, 2 parts.”'), S('Color some. Stop.', R5('rrrww'), '“Red, red, red. **Stop!** Leave some white.”'),
        S('Color the rest', R5('rrryy'), '“3 is a part and 2 is a part. **3 red and 2 yellow**.”')], ('Give 4 cubes and 2 cups. Say: Some here, the rest there.', '3 and 1, or 2 and 2', 'all 4 in 1 cup'), use='5 counters with 2 colors'),
    W('Colored only 3 red', NEW, 'Made the first part. 2 circles are still white.', 'The rest: all that are left.', [
        S('Look at what is left', R5('rrrww'), '“3 are red. How many are still white? **2**.”'), S('Color the rest yellow', R5('rrryw'), '“Yellow ... 1 more! No white left.”'),
        S('Say the 2 parts', grp((['dot:r'] * 3, '3'), (['dot:y'] * 2, '2'), per=3), '“**3 red and 2 yellow**. The whole is 5.”')], ('4 cubes: put 2 in a red cup, the rest in a blue cup.', '2 and 2', 'leaves 2 on the table'), use='5 counters with 2 colors'),
    W('Said 5 and 2', 'Said the whole as a part', 'Counted all 5, then the 2 yellow. 5 is the whole, not a part.', 'Count only the red. Then the yellow.', [
        S('Pull the 2 colors apart', grp((['dot:r'] * 3, 'red'), (['dot:y'] * 2, 'yellow'), per=3), '“Red here. Yellow here. 2 **parts**.”'), S('Count each part', grp((['dot:r'] * 3, '3'), (['dot:y'] * 2, '2'), per=3), '“1, 2, **3** red. 1, **2** yellow.”'),
        S('Push them together', R5('rrryy', num=1), '“**3 red and 2 yellow**. The whole is 5.”')], ('Show 1 red and 3 blue cubes. What are the 2 parts?', '1 and 3', '4 and 3'), use='5 counters with 2 colors')])]

ONE = (50, 50, 13, 13, 0, '')
D['pk-conceptual-subitising-to-5'] = [Q('I see 1 and 4. There are 5 in all.', '1 and 4, 5 in all', [
    W('Counted one by one', 'Counted, did not see parts', '5 is right. But here we look for 2 small groups and put them together.', 'Look for the colors: 1 and 4.', [
        S('Show it, then hide it', plate('5c'), '“Hands behind your back. What **colors** did you see?”'), S('Look for the parts', grp((['dot:r'], '1'), (['dot:y'] * 4, '4'), per=2), '“I see **1** red. I see **4** yellow.”'),
        S('Put them together', plate('5c', loop=[ONE]), '“**1 and 4**. There are **5** in all.”')], ('Show 3 fingers and 1 finger, fast. What do you see?', '3 and 1, 4 in all', 'counts each finger'), use='a plate, red and yellow counters'),
    W('Said 4 in all', 'Missed the red dot', 'Saw the 4 yellow dots. “In all” means the red one too.', 'In all: every color.', [
        S('Look at the yellow dots', plate('5c', hide=(4,)), '“**4** yellow.”'), S('Look in the middle', plate('5c', loop=[ONE]), '“And **1** red. It counts too!”'),
        S('Count to check', plate('5c', 1), '“**1 and 4**. There are **5** in all.”')], ('Put 1 blue cube with 3 red cubes. How many in all?', '4', '3'), use='a plate, red and yellow counters'),
    W('Said red and yellow', 'Said colors, not numbers', 'Said the 2 colors. We want how many of each color.', 'How many red? How many yellow?', [
        S('Say the colors', row(T('dot:r', 'red'), T('dot:y', 'yellow')), '“I see red and yellow. **How many** of each?”'), S('Say the numbers', grp((['dot:r'], '1'), (['dot:y'] * 4, '4'), per=2), '“**1** red. **4** yellow.”'),
        S('Say the sentence', plate('5c'), '“I see **1 and 4**. There are **5** in all.”')], ('Show 2 red cubes and 1 blue cube. Say: I see _ and _.', '2 and 1', 'red and blue'), use='a plate, red and yellow counters')])]
