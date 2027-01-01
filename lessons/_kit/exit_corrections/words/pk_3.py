"""PK4, third batch: counting past 10, adding and taking away, shapes, sharing and grouping, doubles, repeating patterns, position words, maps."""
import math
from kit import *

D = {}
INK, RED, BLUE = '#1A1614', '#C62828', '#0D47A1'
CUBES, FRAME = 'cubes', 'a ten frame and counters'


# ---------------------------------------------------------------- my own drawings
_SV = SV
def SV(w, h, s): return _SV(w, h, f"<g font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</g>")
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z:g}' fill='{c}' text-anchor='middle'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3, d=''): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def rect(x, y, w, h, f, k=2.4, r=0, c=INK, d=''): return f"<rect x='{x:g}' y='{y:g}' width='{w:g}' height='{h:g}' rx='{r}' fill='{f}' stroke='{c}' stroke-width='{k}'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def circ(x, y, r, f, k=2.4, c=INK, d=''): return f"<circle cx='{x:g}' cy='{y:g}' r='{r:g}' fill='{f}' stroke='{c}' stroke-width='{k}'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def oval(x, y, a, b, f, k=2.4, c=INK): return f"<ellipse cx='{x:g}' cy='{y:g}' rx='{a:g}' ry='{b:g}' fill='{f}' stroke='{c}' stroke-width='{k}'/>"
def path(d, f, k=2.4, c=INK): return f"<path d='{d}' fill='{f}' stroke='{c}' stroke-width='{k}' stroke-linejoin='round' stroke-linecap='round'/>"
def dot(x, y, r=2, c=INK): return f"<circle cx='{x:g}' cy='{y:g}' r='{r:g}' fill='{c}'/>"
def at(x, y, s, k=1): return f"<g transform='translate({x:g} {y:g}) scale({k:g})'>{s}</g>"
def cross(x, y, z): return ln(x, y, x + z, y + z, RED, 4.5) + ln(x + z, y, x, y + z, RED, 4.5)
def ring(x, y, r, c=BLUE): return circ(x, y, r, 'none', 5, c)


CNT = dict(r='#DB4A4A', y='#F2C230', b='#5B8FD0', g='#6DB56F', p='#8E62C4', a='#EF8E38')
def item(c):
    """One thing, 40 by 40. r y b g p a counters, R Y B G cubes, q a counter that is gone, n an empty box, o cookie, e bear, u bun, s sheep, t stone, h shell, w strawberry, i raisin."""
    if c in CNT: return circ(20, 20, 18, CNT[c])
    if c.lower() in CNT: return rect(3, 3, 34, 34, CNT[c.lower()], 2.4, 3)
    if c == 'q': return circ(20, 20, 17, '#fff', 2.4, '#8A8178', '5 5')
    if c == 'n': return rect(3, 3, 34, 34, '#fff', 2.4, 3, '#8A8178', '5 5')
    if c == 'o': return circ(20, 20, 18, '#C98B4A') + ''.join(dot(x, y, 2.6, '#4E2A10') for x, y in ((13, 13), (25, 12), (20, 21), (11, 25), (28, 25)))
    if c == 'e': return circ(9, 9, 6, '#8A5A2B', 2) + circ(31, 9, 6, '#8A5A2B', 2) + circ(20, 21, 16, '#8A5A2B') + "<ellipse cx='20' cy='27' rx='7' ry='5.5' fill='#E2BC8C'/>" + dot(14, 18) + dot(26, 18) + dot(20, 25, 2.4)
    if c == 'u': return path('M4 25Q4 8 20 8Q36 8 36 25Z', '#D98B3A') + path('M6 25H34L30 35H10Z', '#F3D9A4') + circ(20, 7, 4, RED, 1.6) + dot(13, 17, 1.8) + dot(21, 16, 1.8) + dot(28, 19, 1.8)
    if c == 's': return ln(14, 28, 14, 37, INK, 4) + ln(28, 28, 28, 37, INK, 4) + path('M10 28Q2 24 8 18Q6 9 15 11Q21 4 27 10Q37 8 35 18Q40 26 31 28Q25 33 20 29Q15 33 10 28Z', '#fff', 2) + oval(8, 17, 6, 7.5, '#4A4A4A', 1.6) + dot(6, 15, 1.4, '#fff')
    if c == 't': return path('M4 26Q4 11 19 11Q35 11 36 25Q36 32 29 32H11Q4 32 4 26Z', '#A7ABB2')
    if c == 'h': return path('M20 34L3 16Q7 6 13 9Q20 2 27 9Q33 6 37 16Z', '#F2B48A', 2) + ln(20, 33, 11, 12, INK, 1.6) + ln(20, 33, 20, 9, INK, 1.6) + ln(20, 33, 29, 12, INK, 1.6)
    if c == 'w': return path('M20 37Q3 24 6 13Q12 6 20 11Q28 6 34 13Q37 24 20 37Z', '#DB3B3B') + path('M12 10L20 4L28 10L20 14Z', '#4CAF50', 1.6) + dot(14, 19, 1.5, '#fff') + dot(25, 18, 1.5, '#fff') + dot(20, 26, 1.5, '#fff')
    if c == 'i': return oval(20, 20, 13, 9, '#4A2814', 1.6)
    return ''


def P(s, n=None, x=0, hi=None, frame=0, w=None, words=None):
    """Things to count: '|' = a new line, '.' an empty place, ' ' a gap. n = 1 counts them all from 1; n = (6, 7) counts from the thing with number 6 (from 0) and says 7 there. w = {4: '5'} a word under one thing.
    x = the last x are crossed out. hi = (3, 6) yellow behind those things. frame = 1 draws the boxes. words = a word at the right of each line."""
    if n == 1: n = (0, 1)
    w = w or {}; c = 48; H = c + (24 if n or w else 0); rows = s.split('|'); tot = sum(ch not in '. |' for ch in s); k = 0; a = b = ''; W = 0
    for j, r in enumerate(rows):
        X = 4; y = 4 + j * H
        for ch in r:
            if ch == ' ': X += 20; continue
            if frame: a += rect(X, y, c, c, '#fff', 2.6)
            if ch != '.':
                if hi and hi[0] <= k < hi[1]: a += f"<rect x='{X}' y='{y}' width='{c}' height='{c}' rx='8' fill='#FFE79A'/>"
                b += at(X + 4, y + 4, item(ch)); t = w.get(k, k - n[0] + n[1] if n and k >= n[0] else '')
                if k >= tot - x: b += cross(X + 6, y + 6, c - 12)
                if t != '': b += tx(X + c / 2, y + c + 19, t, 22)
                k += 1
            X += c
        if words: b += tx(X + 26, y + 34, words[j], 28); X += 50
        W = max(W, X)
    return SV(W + 4, 6 + len(rows) * H, a + b)


def U(s, n, done=9, words=0):
    """A pattern with a blue ring round each part of n things (only the first done rings). words = 1 writes 1, 2, 3 under the rings."""
    X = 6; o = ''
    for i, ch in enumerate(s):
        if i % n == 0 and i // n < done: o += rect(X, 5, n * 46 + 6, 54, '#EAF1FB', 4, 14, BLUE) + (tx(X + n * 23 + 3, 84, i // n + 1, 24) if words else '')
        o += at(X + 6, 12, item(ch)); X += 46 + (20 if i % n == n - 1 else 0)
    return SV(X - (4 if len(s) % n == 0 else -8), 92 if words else 64, o)


def track(v, hi=(), arr=()):
    """A number track. hi = boxes in yellow (places from 0), arr = [(from, to, word)] jumps over the boxes, '?' is red."""
    W = 58 if len(v) < 7 else 46; up = 46 if arr else 4; s = ''; pl = lambda i: 4 + (i + .5) * W
    for i, n in enumerate(v): s += rect(4 + i * W, up, W, 50, '#F6C96A' if i in hi else '#fff', 2.6) + tx(pl(i), up + 34, n, 26, RED if n == '?' else INK)
    for a, b, w in arr:
        x, y = pl(a), pl(b); d = 1 if y > x else -1; m = (x + y) / 2
        s += f"<path d='M{x:g} {up - 3}Q{m:g} {up - 40} {y - d * 5:g} {up - 8}' fill='none' stroke='#1F4E8C' stroke-width='3.5'/><path d='M{y:g} {up - 1}l{-d * 14} -5l{d * 9} -10Z' fill='#1F4E8C'/>" + (tx(m, up - 27, w, 17) if w else '')
    return SV(8 + len(v) * W, up + 54, s)


def towers(*t, last=()):
    """Towers of cubes past 10: 10 yellow cubes and the others blue. t = numbers, 0 = a gap with ?. last = numbers whose top cube is red."""
    c = 11.5; m = max(t); g = 58; s = ''; B0 = 8 + m * c
    for i, n in enumerate(t):
        x = 14 + i * g; q = n or t[i - 1] + 1
        if not n: s += rect(x, B0 - q * c, 26, q * c, '#fff', 2.4, 0, '#8A8178', '5 5') + tx(x + 13, B0 - q * c / 2 + 10, '?', 28, RED)
        y = lambda k: B0 - k * c
        if n: s += rect(x, y(min(n, 10)), 26, min(n, 10) * c, '#F2C230', 1.6) + rect(x, y(n), 26, (n - 10) * c, '#5B8FD0', 1.6) * (n > 10) + rect(x, y(n), 26, c, '#DB4A4A', 1.6) * (n in last) + path(''.join(f'M{x} {y(k):g}h26' for k in range(1, n)), 'none', 1.6)
        s += tx(x + 13, B0 + 27, n or '?', 25, INK if n else RED)
    return SV(len(t) * g + 6, B0 + 34, s + ln(6, B0, len(t) * g - 2, B0))


def groups(*g, kind='plate', num=0, w=(), who='', per=0, gap=''):
    """Things in groups: groups('oooo', 'oooo', kind='plate' | 'field' | 'cookie' | 'ring'). num = 1 counts in each group, 2 counts on through all of them. w = a word under each. who = a thing over each. gap = things left outside."""
    n = len(g); per = per or (n if n < 4 else 2); most = max(1, *map(len, g)); cols = 2 if most < 5 and kind != 'cookie' else 3; z = 34; W, R = cols * z + 34, max(1, math.ceil(most / cols)); H = 104 if kind == 'cookie' else max(R * z + 26, 66); up = 42 if who else 14 if kind == 'field' else 0; dn = 30 if w else 0; s = ''; tot = 0
    for i, r in enumerate(g):
        x, y = 6 + i % per * (W + 14), 6 + up + i // per * (H + up + dn + 8); cx, cy = x + W / 2, y + H / 2
        if who: s += at(cx - 22, y - 42, item(who), 1.1)
        if kind == 'plate': s += oval(cx, cy, W / 2, H / 2, '#fff', 2.8) + oval(cx, cy, W / 2 - 8, H / 2 - 7, 'none', 1.2, '#A9A29A')
        elif kind == 'field': s += ''.join(rect(cx - 36 + 16 * k, y - 10, 6, 22, '#A9713F', 1.4) for k in range(5)) + rect(cx - 42, y - 4, 82, 5, '#A9713F', 1.2) + oval(cx, cy, W / 2, H / 2, '#C3E6A0', 2.8)
        elif kind == 'cookie': s += oval(cx, cy, W / 2, H / 2, '#E0A55A', 2.8)
        else: s += rect(x, y, W, H, '#EAF1FB', 3.4, 26, BLUE)
        rows = [r[k:k + cols] for k in range(0, len(r), cols)]; k = 0 if num == 1 else tot
        for j, q in enumerate(rows):
            for m, ch in enumerate(q):
                X, Y = cx - len(q) * z / 2 + m * z, cy - len(rows) * z / 2 + j * z; k += 1
                s += at(X + 1, Y + 1, item(ch), .8) + (f"<g stroke='#4A2814' stroke-width='4' paint-order='stroke'>{tx(X + z / 2, Y + 24, k, 21, '#fff')}</g>" if num and ch in 'io' else tx(X + z / 2, Y + 24, k, 20, INK) if num else '')
        tot += len(r)
        if w: s += tx(cx, y + H + 25, w[i], 23, INK)
    W1 = 6 + min(n, per) * (W + 14) - 8; H1 = 6 + math.ceil(n / per) * (H + up + dn + 8)
    gc = 3 if len(gap) > 4 else 2
    for i, ch in enumerate(gap): s += at(W1 + 10 + i % gc * 40, H1 / 2 - math.ceil(len(gap) / gc) * 21 + i // gc * 42, item(ch), .9)
    return SV(W1 + (10 + 40 * min(gc, len(gap)) if gap else 0), H1, s)


# places and animals: the middle of the bottom is at 0, 0
G1 = '#9FD67A'
TREE = rect(-6, -38, 12, 38, '#8A5A2B', 2) + circ(0, -62, 31, '#4CAF50', 2)
HOUSE = rect(-28, -40, 56, 40, '#F0A06A', 2) + path('M-36 -40L0 -68L36 -40Z', '#D9443C', 2) + rect(-7, -23, 14, 23, '#7A4A1F', 2) + rect(-23, -32, 12, 11, '#CFE8FF', 1.6) + rect(11, -32, 12, 11, '#CFE8FF', 1.6)
SCHOOL = rect(-33, -42, 66, 42, '#F6D774', 2) + path('M-39 -42L0 -68L39 -42Z', '#5B8FD0', 2) + circ(0, -51, 6, '#fff', 1.6) + rect(-7, -20, 14, 20, '#7A4A1F', 2) + ''.join(rect(x, y, 11, 10, '#fff', 1.6) for x in (-27, 16) for y in (-35, -18))
SHOP = rect(-29, -46, 58, 46, '#CFE6F5', 2) + ''.join(rect(-29 + i * 11.6, -46, 11.6, 14, RED if i % 2 == 0 else '#fff', 1.4) for i in range(5)) + rect(-23, -26, 22, 15, '#fff', 1.6) + rect(7, -27, 14, 27, '#7A4A1F', 2)
PALM = ''.join(path(f'M{x} 0Q{x + 5} -26 {x + 2} -46', 'none', 6, '#8A5A2B') + ''.join(path(f'M{x + 2} -47Q{x + 2 + a / 2} {-47 + b - 10} {x + 2 + a} {-47 + b}', 'none', 5, '#3E9A44') for a, b in ((-22, 12), (-18, -8), (18, -8), (22, 12))) for x in (-16, 14))
POND = oval(0, -16, 38, 17, '#7CC3EE', 2) + ''.join(oval(x, -14, 8, 5, '#F2C230', 1.4) + circ(x + 7, -21, 4, '#F2C230', 1.4) for x in (-15, 9))
PARK = oval(0, -13, 40, 14, G1, 2) + path('M-30 -8L-22 -48H-6L2 -8', 'none', 4, RED) + ln(-17, -48, -17, -22, INK, 1.8) + ln(-10, -48, -10, -22, INK, 1.8) + rect(-20, -23, 13, 4, '#F2C230', 1.4) + ln(12, -10, 12, -44, '#2F6FD1', 4) + path('M12 -44Q20 -20 34 -9', 'none', 6, '#2F6FD1')
CAT = path('M-19 -28L-15 -50L-3 -40ZM19 -28L15 -50L3 -40Z', '#9A9A9A', 2) + circ(0, -22, 21, '#9A9A9A', 2) + dot(-7, -25, 2.8) + dot(7, -25, 2.8) + path('M-3 -17H3L0 -13Z', '#E85D9A', 1)
CAMEL = "<g transform='translate(-64 -121) scale(4)' stroke='#222' stroke-width='.6' stroke-linejoin='round'><path d='M13.3 18H16.3L18.9 30H16ZM25.4 19.3H22.4L20.1 30H23Z' fill='#D3883E'/><path d='M30 12.2C30 12 29.9 11.9 29.8 11.8L24.7 6.3C23.8 5.5 22.7 5 21.5 5C19.8 5 18.4 5.9 17.6 7.2L13.9 12.6C13.7 12.8 13.4 13 13.1 13C12.5 13 12.1 12.6 12.1 12V3.3C12 3.1 11.9 3 11.7 3C10.8 3 10 3.8 10 4.7C10 4.9 9.9 5 9.7 5H5.5C3.6 5 2 6.6 2 8.5V8.9C2 9.5 2.5 10 3.1 10H6.1C6.6 10 7 10.4 7 10.9V13.8C7 16.5 8.5 18.8 10.6 20.1C10.9 20.2 11 20.4 11 20.7V30H14V21H22C22.8 21 23.5 20.8 24.2 20.5C24.3 21.4 24.6 22.2 25 23L25.9 24.8C26 24.9 26 25.1 26 25.3V30H29V12.9C29.5 13.1 30 12.8 30 12.2Z' fill='#F3AD61'/></g>" + dot(-34, -91, 3)
LOG = rect(-100, -46, 200, 46, '#A0622D', 2.4, 22) + oval(80, -23, 15, 20, '#E2B07A', 2.2) + ln(-70, -26, 20, -26, '#6B3D16', 2)
HAY = rect(-28, -36, 56, 36, '#F2C94C', 2.4, 4) + ln(-14, -34, -16, -2, '#B8860B', 2) + ln(2, -34, 0, -2, '#B8860B', 2) + ln(17, -34, 15, -2, '#B8860B', 2)
HEN = path('M-20 -22Q-24 -34 -28 -38Q-10 -34 -2 -26Q4 -30 6 -40Q18 -44 19 -32Q22 -6 0 -6Q-18 -6 -20 -22Z', '#fff', 2) + path('M8 -40Q9 -48 13 -43Q17 -48 18 -39Z', RED, 1.4) + path('M19 -34L28 -31L19 -28Z', '#F0A040', 1.4) + dot(14, -34) + ln(-3, -6, -3, 0, '#D98B3A', 2.6) + ln(5, -6, 5, 0, '#D98B3A', 2.6)
def fence(w, y=0, h=34): return ''.join(rect(-w / 2 + i * w / 5 - 4, y - h, 8, h, '#A9713F', 1.8) for i in range(6)) + rect(-w / 2 - 6, y - h + 6, w + 12, 7, '#A9713F', 1.6) + rect(-w / 2 - 6, y - 13, w + 12, 7, '#A9713F', 1.6)
SHEEP = at(-34, -63, item('s'), 1.7)
SLIDE = ''.join(ln(x, 0, x, -76, '#2F6FD1', 5) for x in (-34, -14)) + ''.join(ln(-34, y, -14, y, '#2F6FD1', 4) for y in (-18, -38, -58)) + path('M-14 -76Q14 -40 42 -4', 'none', 10, '#E8524A')
SWING = path('M-38 0L-26 -80H26L38 0', 'none', 5, '#7B4BB7') + ln(-12, -80, -12, -26, INK, 2.4) + ln(12, -80, 12, -26, INK, 2.4) + rect(-18, -27, 36, 7, '#F2C230', 2)
BALL = circ(0, -15, 15, '#F2C230', 2.4) + path('M-15 -15Q0 -24 15 -15', 'none', 1.8)
CHAIR = path('M-13 0V-22H13V0M-13 -22V-46H-4V-22', '#B8D3EE', 2.6)
def scene(*i, W=300, H=170, ground=1, over=''):
    """scene((TREE, 80, 140, 1.2), ...) = things on the grass at x, y (their feet) with a size; the last one is in front."""
    s = oval(W / 2, H - 40, W / 2 - 4, 36, G1, 2, '#6FB54A') if ground else ''
    return SV(W, H, s + ''.join(at(x, y, d, k[0] if k else 1) for d, x, y, *k in i) + over)


# shapes
def pg(*p): return 'M' + 'L'.join(f'{x:g} {y:g}' for x, y in p) + 'Z'
TA, TB_, TC = (100, 6), (10, 162), (190, 162); TD, TE, TF = (55, 84), (145, 84), (100, 162)
def big(*p, gap=''):
    """The big triangle with blocks in it: big('red', 'top'). red = 3 small triangles along the bottom, blue = 2 at the bottom left, top / left / right = 1 green triangle. gap = a red word in the empty top."""
    q = dict(red=((TD, TB_, TC, TE), '#E8524A'), blue=((TD, TB_, TF, TE), '#4F7FD6'), top=((TA, TD, TE), '#4CAF50'), left=((TD, TB_, TF), '#4CAF50'), right=((TE, TF, TC), '#4CAF50'))
    return SV(200, 170, path(pg(TA, TB_, TC), '#fff', 3.4) + ''.join(path(pg(*q[k][0]), q[k][1], 2.6) for k in p) + (tx(100, 68, gap, 21, RED) if gap else ''))
def door(inside='', turn=''):
    """The house of the slide with an empty door. inside = 1 the brown rectangle stands in it, turn = the rectangle lies next to it with an arrow."""
    s = path('M10 62L80 8L150 62Z', '#D9362F') + rect(20, 62, 120, 102, '#E8B878') + circ(48, 92, 15, '#7CC3EE') + rect(88, 88, 38, 76, '#7A4A1F' if inside else '#fff', 3, 0, INK, '' if inside else '6 5')
    if turn: s += rect(178, 106, 76, 38, '#7A4A1F') + path('M250 92Q250 60 216 60', 'none', 4, BLUE) + path('M216 60l14 -9v18Z', BLUE, 1, BLUE)
    return SV(264 if turn else 160, 170, s)
def half(p='', cut=0, two='#8E62C4'):
    """A long box cut from corner to corner. p = 'low' only the low piece and an empty place, 'both' both pieces, 'apart' the pieces apart, 'whole' the uncut rectangle with a line."""
    x, y, u, v = 8, 8, 208, 118; L, H = pg((x, y), (x, v), (u, v)), pg((x, y), (u, y), (u, v)); V1 = '#8E62C4'
    if p == 'whole': return SV(216, 126, rect(x, y, 200, 110, '#EF8E38') + ln(x, v, u, y, INK, 3, '8 6'))
    if p == 'apart': return SV(270, 160, path(pg((8, 34), (8, 144), (208, 144)), V1) + path(pg((58, 8), (258, 8), (258, 118)), '#EF8E38'))
    return SV(216, 126, (path(H, '#fff', 3) if p == 'low' else path(H, '#EF8E38')) + path(L, V1) + (tx(150, 52, '?', 34, RED) if p == 'low' else ''))
SIDES = SV(300, 130, rect(6, 16, 96, 96, '#EF8E38') + path(pg((130, 14), (130, 114), (292, 114)), '#8E62C4') + ''.join(tx(x, y, n, 24, c) for x, y, n, c in ((54, 42, 1, INK), (88, 72, 2, INK), (54, 104, 3, INK), (20, 72, 4, INK), (144, 84, 1, '#fff'), (200, 107, 2, '#fff'), (182, 78, 3, '#fff'))))
def cutrect(k):
    """The orange rectangle: 0 = the line from corner to corner, 1 = the 2 triangles moved apart, 2 = the 2 triangles with 1, 2, 3 on their sides."""
    if not k: return half('whole')
    a, b = ((8, 8), (188, 8), (8, 108)), ((250, 44), (250, 144), (70, 144)); s = path(pg(*a), '#EF8E38') + path(pg(*b), '#EF8E38')
    if k == 2: s += tx(98, 29, 1, 22) + tx(20, 62, 2, 22) + tx(68, 62, 3, 22) + tx(160, 140, 1, 22) + tx(238, 106, 2, 22) + tx(190, 106, 3, 22)
    return SV(258, 152, s)
def home(roof='top', win=1, body=1):
    """The house picture: an orange square, a red roof ('top', 'low' = wrong place, '' = none) and a round window."""
    s = rect(40, 66, 120, 90, '#EF8E38') if body else ''
    if roof == 'top': s += path(pg((28, 66), (100, 8), (172, 66)), '#D9362F')
    if roof == 'low': s += path(pg((28, 214), (100, 156), (172, 214)), '#F6D3CE') + cross(80, 170, 38)
    if win: s += circ(74, 100, 16, '#7CC3EE')
    return SV(200, 222 if roof == 'low' else 162, s)
FACE = path('M66 32L196 74L66 116Z', '#F0A45D') + circ(66, 74, 44, '#F6D774', 3.4)   # a cone on its side: the flat face looks at us
STAMP = SV(250, 170, path(pg((66, 10), (106, 104), (26, 104)), '#F0A45D') + oval(66, 104, 40, 11, '#F0A45D') + rect(6, 126, 120, 34, '#C9A5DD', 2.4, 14) + path('M134 100H156', 'none', 4, BLUE) + path('M166 100l-13 -8v16Z', BLUE, 1, BLUE) + rect(172, 58, 74, 84, '#C9A5DD', 2.4, 16) + circ(209, 100, 28, '#EBDDF3', 3))
BOARD = {'t': (62, 50), 'c': (178, 50), 's': (62, 140), 'r': (178, 140)}
def board(hi='', arrow='', only=''):
    """The 4 shapes of the slide: triangle and circle on top, square and rectangle below. hi = letters with a blue ring, arrow = 'down' or 'side' (from the triangle, or from the rectangle, to the square)."""
    d = dict(t=path(pg((0, -30), (32, 27), (-32, 27)), '#D9362F'), c=circ(0, 0, 30, '#F2C230'), s=rect(-27, -27, 54, 54, '#38A3DC'), r=rect(-42, -25, 84, 50, '#4CAF50')); s = rect(4, 4, 232, 184, '#FCF7EC', 2, 14)
    for k in d: s += at(*BOARD[k], d[k]) if not only or k in only else ''
    for k in hi: s += rect(BOARD[k][0] - 49, BOARD[k][1] - 40, 98, 80, 'none', 4.5, 20, BLUE)
    if arrow == 'down': s += path('M62 82V100', 'none', 6, RED) + path('M62 110l-10 -13h20Z', RED, 1, RED)
    if arrow == 'side': s += path('M134 140H104', 'none', 6, RED) + path('M94 140l13 -10v20Z', RED, 1, RED)
    return SV(240, 192, s)


def neck(s, hi=0):
    """A necklace with 12 beads; the first bead is at the top, then round to the right. hi = a line between the parts of hi beads."""
    o = circ(90, 90, 70, 'none', 3); f = dict(r='#DB4A4A', b='#5B8FD0', y='#F2C230', g='#6DB56F')
    for i, c in enumerate(s):
        a = math.radians(i * 30 - 90); o += circ(90 + 70 * math.cos(a), 90 + 70 * math.sin(a), 16, f.get(c, '#fff'))
        if hi and i % hi == 0: a -= math.radians(15); o += ln(90 + 44 * math.cos(a), 90 + 44 * math.sin(a), 90 + 88 * math.cos(a), 90 + 88 * math.sin(a), BLUE, 4)
    return SV(180, 180, o)


def rods(n, num=0, brown=1, end=0):
    """1 brown rod and n red rods under it (4 red are as long as the brown one). num = 1 counts the red ones, end = lines at the 2 ends."""
    s = rect(10, 8, 280, 40, '#8A5A2B', 2.6, 4) if brown else ''
    for i in range(n): s += rect(10 + i * 70, 58, 70, 40, '#E8524A', 2.6, 4) + (tx(45 + i * 70, 87, i + 1, 27, '#fff') if num else '')
    if end: s += ln(10, 2, 10, 106, BLUE, 4, '7 6') + ln(290, 2, 290, 106, BLUE, 4, '7 6')
    if n < 4 and brown: s += tx(255, 88, 'gap', 22, RED)
    return SV(300, 108, s)


def boat(num=0, done=6):
    """The boat with 6 marbles. num = 1 counts the first done."""
    s = path('M0 118Q38 110 75 118T150 118T225 118T300 118V166H0Z', '#8EC5EE', 0.1, '#8EC5EE') + path('M34 82H266L236 134H64Z', '#D5D9DD')
    for i, c in enumerate('rbgypa'): s += circ(62 + i * 35, 65, 17, CNT[c]) + (tx(62 + i * 35, 38, i + 1, 24) if num and i < done else '')
    return SV(300, 168, s)


# maps
def road(y, W=300, h=34, a=0): return rect(a, y, W - a, h, '#8D949C', 2) + ln(a + 14, y + h / 2, W - 14, y + h / 2, '#fff', 3.4, '14 12')
def townmap(hi=''):
    """The map of the slide: parking lot and garden on top, the road, the path, the school and the playground, the soccer field. hi = 'road', 'path' or 'lot' with a red ring."""
    s = rect(3, 3, 194, 224, '#E9D3A8') + rect(8, 8, 116, 46, '#B9BFC6', 1.8) + ''.join(rect(16 + i * 21, 16, 14, 28, c, 1.6, 4) for i, c in enumerate(('#D9362F', '#2F6FD1', '#F2C230', '#fff', '#4CAF50'))) + rect(130, 8, 62, 46, '#C3E6A0', 1.8) + at(161, 50, PALM, .6)
    s += rect(3, 60, 194, 34, '#5F656C', 1.8) + ln(14, 77, 128, 77, '#fff', 3.4, '14 11') + ''.join(rect(140 + i * 9, 62, 5, 30, '#fff', .3) for i in range(4)) + rect(3, 96, 194, 13, '#F8EBCB', .6)
    s += rect(8, 111, 88, 52, '#FBF6EA', 1.8) + at(52, 160, SCHOOL, .66) + rect(102, 111, 72, 52, '#F08A6A', 1.8) + at(136, 159, SLIDE, .56) + rect(8, 170, 184, 52, '#5DB35F', 1.8) + ln(100, 171, 100, 221, '#fff', 2) + circ(100, 196, 12, 'none', 2, '#fff')
    if hi: s += rect(*{'road': (1, 57, 198, 40), 'path': (1, 94, 198, 17), 'lot': (5, 5, 122, 52)}[hi], 'none', 5, 12, RED)
    return SV(200, 230, s)
def plan(kind='map', hi=''):
    """The small map or its model: a tree, a house, a pond. hi = 'h' (house), 't' (tree) with a ring."""
    s = (rect(3, 3, 150, 112, '#fff', 2.4, 8) + rect(11, 11, 134, 96, '#E3F2D8', .8) if kind == 'map' else rect(3, 3, 150, 112, '#C98B4A', 3.4, 14) + rect(16, 15, 124, 88, '#BCE09A', 2, 6))
    s += at(40, 70, TREE, .5) + at(84, 70, HOUSE, .7) + at(112, 104, POND, .72)
    if hi: s += ring(*((84, 47, 32) if hi == 'h' else (40, 47, 27)), RED)
    return SV(156, 118, s)
def both(a='', b=''): return MM((plan('map', a), 'map'), (plan('model', b), 'model'))
def street(line='', hi='', start=1):
    """The street of the slide: house and trees above the road, shop and school below it. line = 'ok' a red line along the road, 'half' only to the shop, 'bad' off the road. hi = 'house', 'shop', 'trees' or 'school' with a ring."""
    s = rect(3, 3, 294, 194, '#FFFDF2', 2, 8) + road(82, 294, 34, 6) + at(46, 78, HOUSE, .95) + at(176, 78, PALM, .95) + at(122, 176, SHOP, .95) + at(244, 178, SCHOOL, .95)
    if start: s += circ(30, 99, 9, '#2E7D32')
    if line == 'ok': s += ln(42, 99, 236, 99, RED, 6) + path('M254 99l-18 -11v22Z', RED, 1, RED)
    if line == 'half': s += ln(42, 99, 106, 99, RED, 6) + path('M124 99l-18 -11v22Z', RED, 1, RED)
    if hi: x, y = dict(house=(46, 46), shop=(122, 154), trees=(176, 48), school=(244, 148))[hi]; s += ring(x, y, 40)
    return SV(300, 200, s)
def trail(upto='', hi=''):
    """The path of the slide: from the school past the trees, the pond and the shop to the park. upto = 'shop' or 'park' draws a red line so far. hi = a ring."""
    way = {'': '', 'shop': 'M34 118Q74 128 98 88T152 62Q178 66 188 96T218 122', 'park': 'M34 118Q74 128 98 88T152 62Q178 66 188 96T218 122Q246 122 262 74'}
    s = rect(3, 3, 314, 184, '#EAF5DF', 2, 8) + path('M34 118Q74 128 98 88T152 62Q178 66 188 96T218 122Q246 122 262 74', 'none', 20, '#D9C197')
    s += at(42, 92, SCHOOL, .9) + at(92, 172, PALM, .95) + at(158, 52, POND, .9) + at(218, 182, SHOP, .95) + at(274, 72, PARK, .95) + circ(34, 118, 9, '#2E7D32')
    if upto: s += path(way[upto], 'none', 5, RED)
    if upto == 'park': s += circ(262, 74, 7, RED)
    if hi: x, y = dict(school=(42, 62), shop=(218, 160), park=(274, 48))[hi]; s += ring(x, y, 37)
    return SV(320, 190, s)
def top(seat=''):
    """The log and the camel from above, a chair at each side: seat 1 is on the side of the log, seat 2 on the side of the camel."""
    s = at(150, 46, CHAIR, .9) + tx(214, 34, 'seat 2', 22, INK) + at(150, 114, CAMEL, .5) + at(150, 146, LOG, .62) + at(150, 200, CHAIR, .9) + tx(214, 190, 'seat 1', 22, INK)
    if seat: s += rect(120, 2 if seat == 2 else 154, 140, 50, 'none', 4.5, 18, RED)
    return SV(300, 206, s)
SEAT1 = scene((CAMEL, 150, 132, .95), (LOG, 150, 160, .95), H=176)
SEAT2 = scene((LOG, 150, 134, .95), (CAMEL, 150, 170, .95), H=176)
def seats(): return MM((scene((CAMEL, 80, 122, .72), (LOG, 80, 146, .72), W=160), 'seat 1'), (scene((LOG, 80, 124, .72), (CAMEL, 80, 156, .72), W=160), 'seat 2'))
CATB = scene((HOUSE, 226, 142, 1.3), (CAT, 122, 132, 1.05), (TREE, 88, 150, 1.35))
CATF = scene((HOUSE, 226, 142, 1.3), (TREE, 88, 142, 1.35), (CAT, 96, 160, 1.05))
def yard(*x, over=''): return scene((SLIDE, 62, 146, 1.25), (SWING, 240, 146, 1.25), *x, over=over)
def pen(where=''):
    """A pen with a fence. where = 'in' the sheep is inside, 'out' it stands next to it."""
    b = at(120, 104, fence(150, 0, 30)) + (at(120, 134, SHEEP, 1) if where == 'in' else '') + at(120, 156, fence(180, 0, 34)) + (at(264, 154, SHEEP, .9) if where else '') * (where == 'out')
    return SV(304, 170, oval(150, 130, 146, 38, G1, 2, '#6FB54A') + b)


# ================================================================ counting past 10
TRK = 'a number track'
D['pk-continue-patterns-beyond-10-10-13'] = [Q('After 12 comes 13', '13', [
    W('Said 30', 'Mixed up thirteen and thirty', 'The 2 words sound nearly the same. Thir**teen** is 10 and 3. Thirty is much bigger.', 'Thirteen is 10 and 3.', [
        S('Build 10, 11, 12', towers(10, 11, 12), '“Look. 1 more each time.”'), S('Put 1 more', towers(10, 11, 12, 13, last=(13,)), '“12 and 1 more. Say it with me: thir**teen**.”'),
        S('Show 10 and 3', P('YYYYYYYYYY|BBB.......', frame=1), '“10 and 3. After 12 comes **13**.”')], ('Count 12, 13, 14. What comes next?', '15', '50'), use=CUBES),
    W('Said 14', 'Skipped 13', 'Counted 10, 11, 12, 14. The number 13 is missing.', '1 step each time.', [
        S('Touch and say', track(['10', '11', '12', '?'], [2]), '“10, 11, 12 ... What is next?”'), S('Put only 1 more', towers(12, 13, 14, last=(13, 14)), '“12. 1 more is **13**. Then 14.”'),
        S('Fill the box', track(['10', '11', '12', '13'], [3], [(2, 3, '')]), '“10, 11, 12, **13**.”')], ('Count 9, 10, 11. What comes next?', '12', '13'), use=CUBES + ' and ' + TRK),
    W('Said 11', 'Went back', 'Said the number before 12. “Next” means go on.', 'Next: go on, not back.', [
        S('Walk on the track', track(['10', '11', '12', '?'], [2]), '“I stand on 12. Which way is **next**?”'), S('Jump on', track(['10', '11', '12', '?'], [3], [(2, 3, 'next')]), '“Next is this way. 1 more.”'),
        S('Put 1 more cube', towers(11, 12, 13, last=(13,)), '“12 and 1 more is **13**.”')], ('Count 7, 8, 9. What comes next?', '10', '8'), use='a number track on the floor')])]

D['pk-build-numbers-beyond-10-14-20'] = [Q('16 has 10 and 6', '10 and 6', [
    W('Colored 6 cubes', 'Forgot the 10', 'Heard six in sixteen and colored only 6. The 10 is missing.', 'First 10. Then 6 more.', [
        S('Look at 6 cubes', P('BBBBBB....', frame=1), '“This is **6**. Is it sixteen?” (No)'), S('Fill a full row first', P('YYYYYYYYYY|..........', frame=1), '“First **10**.”'),
        S('Put 6 more', P('YYYYYYYYYY|BBBBBB....', frame=1), '“10 and **6**. That is 16.”')], ('Build 14 with cubes.', '10 and 4 cubes', '4 cubes'), use=CUBES),
    W('Colored 10 cubes', 'Stopped at 10', 'Filled the first row and stopped. 16 is more than 10.', 'After 10, go on: 11, 12 ... 16.', [
        S('Count the full row', P('YYYYYYYYYY|..........', frame=1), '“This is 10. Are we done?” (No)'), S('Go on in row 2', P('YYYYYYYYYY|BBBBBB....', (10, 11), frame=1), '“11, 12, 13, 14, 15, **16**. Stop!”'),
        S('Say the 2 parts', P('YYYYYYYYYY|BBBBBB....', frame=1, words=('10', '6')), '“16 has 10 and **6**.”')], ('Build 13 with cubes.', '10 and 3 cubes', '10 cubes'), use=CUBES),
    W('Said “10 and 16”', 'Said all of them again', 'Built 16, but said 16 for the second part. 16 is all the cubes.', 'How many after the 10?', [
        S('Show all 16', P('YYYYYYYYYY|BBBBBB....', frame=1), '“All of these are 16.”'), S('Hide the 10', P('..........|BBBBBB....', 1, frame=1), '“I hide 10. How many do you see? **6**.”'),
        S('Say the sentence', P('YYYYYYYYYY|BBBBBB....', frame=1, words=('10', '6')), '“16 has 10 and **6**.”')], ('Build 15. Say: “15 has 10 and _.”', '5', '15'), use='cubes and a sheet of paper')])]

D['pk-continue-patterns-beyond-10-14-20'] = [Q('The missing tower is 13', '13', [
    W('Said 14', 'Said the tower after the gap', '14 is here already. The gap is before 14.', 'What comes after 12?', [
        S('Touch and say', towers(11, 12, 0, 14, 15), '“11, 12, oh! 1 is missing.”'), S('Build 12 and 1 more', towers(12, 13, last=(13,)), '“12 and 1 more is **13**.”'),
        S('Put it in the gap', towers(11, 12, 13, 14, 15, last=(13,)), '“**13** comes after 12.”')], ('Show towers 15, 16, a gap, 18. What is missing?', '17', '18'), use='towers of cubes'),
    W('Said 12', 'Said the tower before the gap', '12 is here already. The missing tower is 1 taller.', 'The next tower is 1 taller.', [
        S('Touch the 12', towers(11, 12, 0, 14, 15), '“This is 12. It is not missing.”'), S('Make it 1 taller', towers(12, 13, last=(13,)), '“12 ... **13**.”'),
        S('Read all the towers', towers(11, 12, 13, 14, 15, last=(13,)), '“11, 12, **13**, 14, 15.”')], ('Show towers 13, a gap, 15, 16. What is missing?', '14', '13'), use='towers of cubes'),
    W('Said 13 is after 14', 'Mixed up before and after', 'Found 13, but 13 is **before** 14. It comes after 12.', 'After: 1 step on.', [
        S('Climb the steps', towers(12, 13, 14), '“Up we go: 12, 13, 14.”'), S('Stand on 12. Jump on', track(['12', '13', '14'], [1], [(0, 1, 'after')]), '“After 12 I say **13**.”'),
        S('Say the sentence', towers(11, 12, 13, 14, 15, last=(13,)), '“**13** comes after 12.”')], ('Show towers 16, 17, 18. What does 17 come after?', '16', '18'), use='towers of cubes')])]

D['pk-verbal-counting-beyond-20'] = [Q('After 24 comes 25', '25', [
    W('Circled 52', 'Swapped the 2 digits', '25 and 52 have the same digits. In 25 the 2 is first: **twenty**-five.', 'Twenty-five: 2 first, then 5.', [
        S('Count on', track(['22', '23', '24', '?']), '“Twenty-two, twenty-three, twenty-four ... twenty-**five**.”'), S('Show twenty-five', B(25), '“**Twenty** ... and **five**.”'),
        S('Look at the 2 cards', TB(['25', '52'], z=44, hi=[(0, 0)]), '“Twenty starts with **2**. This one: **25**.”')], ('Show cards 23 and 32. Which one is twenty-three?', '23', '32'), use='number cards and cubes'),
    W('Said 26', 'Skipped 25', 'Said the number after the gap. 26 is on the track already.', 'Fill the gap: 1 after 24.', [
        S('Touch 24 and 26', track(['23', '24', '?', '26'], [1, 3]), '“24 is here. 26 is here. Who is missing?”'), S('Jump 1 from 24', track(['23', '24', '?', '26'], [2], [(1, 2, '1 more')]), '“24, and 1 more.”'),
        S('Say them all', track(['23', '24', '25', '26'], [2]), '“23, 24, **25**, 26.”')], ('Say 21, 22, a clap, 24. What is the clap?', '23', '24'), use=TRK),
    W('Said 23', 'Went back', 'Said the number before 24. “After” means go on.', 'After: go on, not back.', [
        S('Stand on 24', track(['22', '23', '24', '?'], [2]), '“I am on 24. Where do I go?”'), S('Jump on', track(['22', '23', '24', '?'], [3], [(2, 3, 'after')]), '“After is this way.”'),
        S('Count on from 22', track(['22', '23', '24', '25'], [3]), '“22, 23, 24, **25**.”')], ('What comes after 21?', '22', '20'), use='a number track on the floor')])]

D['pk-verbal-counting-patterns'] = [Q('19, then 20. 29, then 30', '20, then 30', [
    W('Said twenty-ten', 'Went on with twenty', 'Counted twenty-eight, twenty-nine, twenty-ten. After 29 a new word starts.', 'After 29 say thirty.', [
        S('Show 29', B(29), '“Twenty-nine. 1 more, and we have a new ten.”'), S('Put 1 more', B((0, 2, 10), r=1), '“10 ones. That is a new **ten**!”'),
        S('Say the new ten', B(30), '“Not twenty-ten. We say **thirty**.”')], ('Count 37, 38, 39. What comes next?', '40', 'thirty-ten'), use='cubes in sticks of 10'),
    W('Circled 20 after 29', 'Went back to 20', 'Circled 20 two times. 20 is the start of the twenties. We are at the end.', '29 is the end. Go on to 30.', [
        S('Find 20', HC(17, 32, hi=[20], c=4), '“20 is here. It comes after **19**.”'), S('Find 29', HC(17, 32, hi=[29], c=4), '“We are here, at 29. Go on. Do not go back.”'),
        S('Say the next one', track(['27', '28', '29', '30'], [3], [(2, 3, '')]), '“27, 28, 29, **30**.”')], ('What comes after 39: 30 or 40?', '40', '30'), use='a number chart'),
    W('Circled 10 after 19', 'Picked any number with 0', '10 ends in 0, but we said 10 long ago. After 19 comes 20.', 'Say the numbers in order.', [
        S('Find 10', HC(9, 20, hi=[10], c=4), '“10 is here. 19 is much later.”'), S('Find 19', HC(9, 20, hi=[19], c=4), '“We are on 19. What is next?”'),
        S('Say the next one', track(['17', '18', '19', '20'], [3], [(2, 3, '')]), '“17, 18, 19, **20**.”')], ('What comes after 39: 10 or 40?', '40', '10'), use='a number chart')])]

# ================================================================ more and take away
D['pk-add-more'] = [Q('4 and 3 more is 7', '7', [
    W('Circled 3', 'Counted only the new ones', 'Said how many came. The question is: how many **now**?', 'Now means all of them.', [
        S('First', P('rrrr.|.....', frame=1), '“First there were **4**.”'), S('Then 3 more', P('rrrry|yy...', hi=(4, 7), frame=1), '“3 more came. Did the 4 go away?” (No)'),
        S('Count them all now', P('rrrry|yy...', 1, frame=1), '“1, 2, 3, 4, 5, 6, 7. Now there are **7**.”')], ('Show 5 cubes. Put 2 more. How many now?', '7', '2'), show=2, use=FRAME),
    W('Circled 4', 'Counted only the first ones', 'Counted the 4 red counters and stopped. The 3 new ones count too.', 'Go on: 5, 6, 7.', [
        S('Count the red ones', P('rrrr.|.....', 1, frame=1), '“1, 2, 3, 4. Then 3 more come.”'), S('Put 3 more', P('rrrry|yy...', (4, 5), frame=1), '“5, 6, **7**.”'),
        S('Push them together', groups('rrrryyy', kind='ring', num=1), '“4 and 3 more. **7** in all.”')], ('Show 2 cubes. Put 3 more. How many now?', '5', '2'), use=FRAME),
    W('Circled 6', 'Said 4 again', 'Counted the new ones 4, 5, 6. But we said 4 already.', 'The first new one is 5.', [
        S('Say 4', P('rrrr.|.....', frame=1, w={3: '4'}), '“We have **4**.”'), S('Put 1. Say 5', P('rrrry|.....', frame=1, w={3: '4', 4: '5'}), '“1 more. Now I say **5**.”'),
        S('Put 2 more', P('rrrry|yy...', (4, 5), frame=1), '“5, 6, 7. Now there are **7**.”')], ('Show 6 cubes. Put 2 more. How many now?', '8', '7'), use=FRAME)])]

D['pk-how-many-did-i-add'] = [Q('4, now 7: 3 were added', '3', [
    W('Said 7', 'Said how many now', '7 is all the counters. The question is about the **new** ones.', 'Count only the yellow ones.', [
        S('Show all', P('rrrry|yy...', frame=1), '“Now there are 7. That is **all** of them.”'), S('Find the new ones', P('rrrry|yy...', hi=(4, 7), frame=1), '“Which ones are new? The **yellow** ones.”'),
        S('Count the new ones', P('yyy', 1), '“1, 2, 3. I added **3**.”')], ('Show 5 cubes. Make it 8. How many did you add?', '3', '8'), use=FRAME),
    W('Said 4', 'Said how many first', '4 red counters were there first. We did not add them.', 'Red was first. Yellow is new.', [
        S('First', P('rrrr.|.....', frame=1), '“These 4 were here first.”'), S('Put more. Stop at 7', P('rrrry|yy...', (4, 5), frame=1), '“5, 6, 7. Stop!”'),
        S('Count the new ones', P('rrrryyy', (4, 1), hi=(4, 7)), '“1, 2, 3. I added **3**.”')], ('Show 2 cubes. Make it 6. How many did you add?', '4', '2'), show=2, use=FRAME),
    W('Added 6', 'Filled the frame', 'Put a counter in every empty box. That makes 10, not 7.', 'Count as you go. Stop at 7.', [
        S('Look at the number', TB(['7'], z=60), '“We want **7**. Not 10.”'), S('Put 1, say 1', P('rrrry|yy...', (4, 5), frame=1), '“5, 6, **7**. Stop. Some boxes stay empty.”'),
        S('Count the new ones', P('yyy', 1), '“1, 2, 3. I added **3**.”')], ('Put 3 on a ten frame. Make it 5. How many did you add?', '2', '7'), use=FRAME)])]

D['pk-take-away'] = [Q('7 buns, take away 3: 4 are left', '4', [
    W('Circled 3', 'Counted the ones that went', '3 is how many we took away. We want the ones **left**.', 'Left: still on the plate.', [
        S('Take 3 away', P('uuuu|uuu', x=3), '“Bye, bye, bye! These 3 are gone.”'), S('Find the ones left', P('uuuu|uuu', x=3, hi=(0, 4)), '“Which buns can I still eat? **These**.”'),
        S('Count the ones left', P('uuuu', 1), '“1, 2, 3, 4. **4** are left.”')], ('Put out 8 cubes. Take away 2. How many are left?', '6', '2'), use='7 cubes or toy buns'),
    W('Circled 7', 'Counted all of them', 'Counted the crossed-out buns too. They are not on the plate now.', 'Take them off. Then count.', [
        S('First', P('uuuu|uuu', 1), '“First there were 7 buns.”'), S('Take 3 off the plate', P('uuuu|uuu', x=3), '“3 are gone. Put them in the box.”'),
        S('Count what you see', P('uuuu', 1), '“1, 2, 3, 4. Now **4** are left.”')], ('Put out 5 cubes. Take away 1. How many are left?', '4', '5'), use='7 cubes and a box')])]

D['pk-how-many-did-i-take-away'] = [Q('First 5, now 2: 3 went away', '3', [
    W('Circled 2', 'Said how many now', '2 is how many are left. The question is how many **went away**.', 'Count the empty places.', [
        S('First', P('rrrrr', 1), '“First there were **5**.”'), S('Some went away', P('rrqqq'), '“Now there are 2. Look at the empty places.”'),
        S('Count the empty places', P('rrqqq', (2, 1), hi=(2, 5)), '“1, 2, 3. **3** went away.”')], ('Show 6 cubes. Hide 2. How many went away?', '2', '4'), show=2, use='5 counters'),
    W('Circled 5', 'Said how many first', '5 is how many we had first. Not all of them went away.', 'First 5. 2 are still here.', [
        S('First', P('rrrrr', 1), '“First there were 5.”'), S('See who is still here', P('rrqqq', hi=(0, 2)), '“2 are still here. So not all 5 went away.”'),
        S('Count the ones that went', P('rrqqq', (2, 1), hi=(2, 5)), '“1, 2, 3. **3** went away.”')], ('Show 7 cubes. Hide 4. How many went away?', '4', '7'), show=2, use='5 counters')])]

# ================================================================ shapes
SQ1, SQT = dict(t='square', c='o'), dict(t='square', c='o', rot=45)
D['pk-select-shapes-for-a-purpose'] = [Q('Yes, both shapes are squares', 'yes', [
    W('Circled no', 'Thought a turned square is new', 'One square stands on its corner. It looks new, but we only turned it.', 'Turn it back. It is a square.', [
        S('Look at both', SH(SQ1, SQT), '“This one stands on a corner. Is it a new shape?”'), S('Turn it back slowly', SH(SQT, dict(t='square', c='o', rot=20), SQ1), '“Turn ... turn ... Look! A **square**.”'),
        S('Say both names', SH(dict(t='square', c='o', l='square'), dict(t='square', c='o', rot=45, l='square')), '“They are the same shape. **Yes**.”')], ('Turn a triangle block upside down. Is it a triangle?', 'yes', 'no'), use='2 square blocks the same size'),
    W('Said “diamond”', 'Gave it a new name', 'A turned square is still a square. It has 4 equal sides and 4 square corners.', 'Check the sides and the corners.', [
        S('Count the sides', SH(dict(t='square', c='o', sides=1), dict(t='square', c='o', rot=45, sides=1)), '“1, 2, 3, 4 sides. 4 sides here too.”'), S('Touch the corners', SH(dict(t='square', c='o', dots=1), dict(t='square', c='o', rot=45, dots=1)), '“4 square corners. 4 square corners.”'),
        S('Turn it back', SH(SQT, dict(t='square', c='o', rot=20), SQ1), '“It was a square all the time. **Yes**, the same.”')], ('Stand a rectangle block up. What shape is it?', 'a rectangle', 'a new name'), show=0, use='2 square blocks')])]

D['pk-rotate-shapes'] = [Q('The rectangle fits the door', 'the rectangle', [
    W('Picked the triangle', 'Did not turn the rectangle', 'The rectangle lies down, so the child thinks it cannot fit. But we can turn it.', 'Turn it. Now it stands up.', [
        S('Count the sides of the door', door(), '“The door has 4 sides. A triangle has 3.”'), S('Turn the rectangle', door(turn=1), '“It lies down. I **turn** it. Now it stands.”'),
        S('Put it in the door', door(1), '“It fits! It is the **rectangle**.”')], ('Draw a tall box. What fits: a flat rectangle or a triangle?', 'the rectangle', 'the triangle'), use='a rectangle block and a triangle block'),
    W('Picked the circle', 'Did not look at the corners', 'The door has straight sides and 4 corners. A circle is round.', 'Look for corners.', [
        S('Touch the corners of the door', door(), '“1, 2, 3, 4 corners.”'), S('Touch the corners of each shape', SH(dict(t='rectangle', c='o', dots=1, l='4 corners'), dict(t='circle', c='y', l='0 corners')), '“The circle has no corners. It cannot fit.”'),
        S('Turn it and put it in', door(1), '“4 corners and 4 corners. The **rectangle** fits.”')], ('Draw a triangle. What fits: a circle or a triangle?', 'the triangle', 'the circle'), use='blocks')])]

D['pk-manipulate-shapes'] = [Q('The triangle fits the space', 'the triangle', [
    W('Picked the square', 'Did not count the sides', 'The empty space has 3 sides. A square has 4 sides.', 'Count the sides of the space.', [
        S('Go around the space', half('low'), '“1, 2, 3 sides. What shape has 3 sides?”'), S('Count the sides of each block', SIDES, '“4 sides. Too many. **3** sides. Yes!”'),
        S('Turn the triangle. Put it in', half('both'), '“It fits. It is the **triangle**.”')], ('Draw a triangle. What fits: a square or a triangle?', 'the triangle', 'the square'), use='2 paper triangles and a paper square'),
    W('Said “It does not fit”', 'Did not turn the piece', 'Picked the triangle, but held it the wrong way. Turn it and it fits.', 'Turn it, then try again.', [
        S('Try it this way', half('low'), '“It does not fit yet. Do I throw it away?” (No)'), S('Turn the triangle around', half('apart'), '“Turn, turn, turn. The long sides look at each other.”'),
        S('Push it in', half('both'), '“I turned it. The **triangle** fits!”')], ('Cut a paper rectangle corner to corner. Make it again.', 'turns a piece, it fits', 'does not turn it'), use='a paper rectangle cut into 2 triangles')])]

D['pk-explain-shape-arrangements'] = [Q('The square is below the triangle', 'below the triangle', [
    W('Said “there”', 'Used no position word', 'Pointed and said “there”. A friend who cannot see the picture does not know where.', 'Say below, above or next to.', [
        S('Close your eyes', board(), '“My eyes are closed. “There” does not help me.”'), S('Find a shape above it', board('ts', 'down'), '“Go down from the triangle. The square is **below** it.”'),
        S('Say it all', board('ts'), '“The square is **below the triangle**.”')], ('Put a cube under a chair. Where is the cube?', 'under the chair', '“there”'), use='4 paper shapes'),
    W('Said “It is blue”', 'Told the color', 'The square is blue, but the question is **where** it is.', 'Where: say a place.', [
        S('Ask 2 questions', TB(['What color?', 'blue'], ['Where?', '___'], z=26, hi=[(1, 1)]), '“Blue is the color. **Where** is the square?”'), S('Look at its neighbor', board('rs', 'side'), '“It is **next to** the green rectangle.”'),
        S('Look up', board('ts', 'down'), '“And it is **below the triangle**.”')], ('Put a red ball next to a bag. Where is the ball?', 'next to the bag', '“It is red”'), use='4 paper shapes'),
    W('Said “above”', 'Mixed up above and below', 'The triangle is above. The square is below it.', 'Above is up. Below is down.', [
        S('Show up and down', board('', '', 'ts'), '“Hand up: **above**. Hand down: **below**.”'), S('Start at the triangle', board('ts', 'down'), '“From the triangle to the square: up or down? **Down**.”'),
        S('Say it all', board('ts'), '“The square is **below the triangle**.”')], ('Hold a cup below a book. Where is the cup?', 'below the book', 'above the book'), use='4 paper shapes')])]

D['pk-compose-shapes'] = [Q('Red shape and 1 triangle fill it', 'the red shape, a triangle', [
    W('Picked the blue shape', 'Left a gap', 'Blue and 1 green triangle do not fill it. 1 small triangle is still empty.', 'No gaps. Try a bigger shape.', [
        S('Try blue and green', big('blue', 'right', gap='gap'), '“Is it full? No. I see a **gap**.”'), S('Try red', big('red'), '“Red fills all of the bottom.”'),
        S('Put a green triangle on top', big('red', 'top'), '“No gaps! **Red** and **1 green triangle**.”')], ('Cover a red pattern block with 2 other blocks.', 'blue and 1 green', '2 greens, with a gap'), show=2, use='pattern blocks'),
    W('Picked 2 triangles', 'Used shapes that are too small', 'The big shape is a triangle, so the child picked triangles. 2 small ones do not fill it.', 'Put them on top and look.', [
        S('Put 2 green triangles on it', big('left', 'right', gap='gap'), '“2 triangles. Is it full?” (No)'), S('Find a bigger block', big('red'), '“Red fills all of the bottom.”'),
        S('Fill the top', big('red', 'top'), '“1, 2 blocks. **Red** and **green**. It is full!”')], ('Cover a yellow pattern block with 2 blocks the same.', '2 red blocks', '2 green blocks'), show=2, use='pattern blocks')])]

D['pk-decompose-shapes'] = [Q('Cut on the line: 2 triangles', '2 triangles', [
    W('Said “halves”', 'Told the size, not the shape', 'They **are** 2 halves. But we asked for the shape of each piece.', 'What shape? Count the sides.', [
        S('Look at the line', cutrect(0), '“I cut from corner to corner.”'), S('Count the sides of 1 piece', cutrect(2), '“1, 2, 3 sides. What shape has 3 sides?”'),
        S('Name both pieces', cutrect(1), '“A triangle and a triangle. **2 triangles**.”')], ('Cut a paper rectangle across the middle. What shapes?', '2 rectangles', '2 halves'), use='a paper rectangle and scissors'),
    W('Picked 2 rectangles', 'Thought of a straight cut', 'That is a cut down the middle. This line goes from corner to corner.', 'Follow the line with a finger.', [
        S('Follow the line', cutrect(0), '“Start at this corner. Go to **that** corner.”'), S('Cut and pull apart', cutrect(1), '“Snip! Look at the pieces.”'),
        S('Count the sides', cutrect(2), '“3 sides and 3 sides. **2 triangles**.”')], ('Cut a paper square from corner to corner. What shapes?', '2 triangles', '2 rectangles'), use='a paper rectangle and scissors')])]

D['pk-copy-2-d-shape-pictures'] = [Q('A triangle on top, a circle in the square', 'triangle roof and circle', [
    W('Drew the roof below', 'Put it in the wrong place', 'Drew the triangle under the square. In the picture it is **on top**.', 'Point: where is the roof?', [
        S('Look at the picture', home(), '“Where is the triangle? **On top** of the square.”'), S('Move the roof', home('low', 0), '“Low is wrong. **Up** it goes.”'),
        S('Add the window', home(), '“Triangle on top. Circle in the square. **The same!**”')], ('Put a triangle block on a square block. Copy it.', 'triangle on top', 'triangle below'), show=0, use='paper shapes'),
    W('Drew only the roof', 'Missed the window', 'The picture has 3 shapes. The small circle is missing.', 'Count the shapes: 3.', [
        S('Count the shapes', SH(dict(t='triangle', c='r', l='1'), dict(t='square', c='o', l='2'), dict(t='circle', c='b', l='3', z=.5)), '“1, 2, 3 shapes.”'), S('Look at the copy', home(win=0), '“I have 2 shapes. Which one is missing?”'),
        S('Draw the circle', home(), '“A circle **in** the square. Now I have 3.”')], ('Put a ball in a box and a book on it. Copy it.', '3 things', '2 things'), show=2, use='paper shapes')])]

D['pk-find-2-d-shapes-within-3-d-shapes-summer'] = [Q('The flat face of a cone is a circle', 'the circle', [
    W('Circled the triangle', 'Looked at the side of the cone', 'From the side a cone looks like a triangle. The flat face is under it.', 'Turn it over. Touch the flat part.', [
        S('Stand the cone up', SH(dict(t='cone', c='o', l='from the side')), '“From here I see a point. Where is it **flat**?”'), S('Turn it over', SV(210, 126, FACE), '“Feel it. This part is flat. It is **round**.”'),
        S('Press it in play dough', STAMP, '“Look at the mark! The flat face is a **circle**.”')], ('Hold up a can. What shape is its flat face?', 'a circle', 'a rectangle'), use='a cone and play dough'),
    W('Circled the square', 'Thought of a cube', 'A cube has square faces. A cone has a round one.', 'Feel it: corners or round?', [
        S('Touch 2 solids', SH(dict(t='cube', c='b', l='cube'), dict(t='cone', c='o', l='cone')), '“The cube has square faces. Does the cone?” (No)'), S('Feel the flat face', SV(210, 126, FACE), '“No corners. It goes round and **round**.”'),
        S('Press it in play dough', STAMP, '“The mark is a **circle**.”')], ('Hold up a can. What shape is its flat face?', 'a circle', 'a square'), use='a cone, a cube and play dough')])]

# ================================================================ sharing, grouping, doubles
D['pk-explore-sharing'] = [Q('5 and 2 is not fair', 'no', [
    W('Said yes', 'Thought “some” is fair', 'Both plates have some. But fair means the **same** number.', 'Fair: the same number on each plate.', [
        S('Count each plate', P('wwwww|ww', w={4: '5', 6: '2'}), '“5 here. 2 here.”'), S('Match them, 1 to 1', OB((5, 'c', 'r'), (2, 'c', 'r'), match=1, z=38), '“1 and 1, 2 and 2. These 3 have no partner.”'),
        S('Say if it is fair', groups('wwwww', 'ww', w=('5', '2')), '“5 and 2 are not the same. **No**, not fair.”')], ('Put 4 cubes here and 1 cube there. Is it fair?', 'no', 'yes'), use='2 plates and cubes')], short='5 and 2: is it fair?'),
    Q('Share 4 between 2 friends', '2 and 2', [
    W('Gave 3 and 1', 'Did not share one by one', 'Both friends got some, but 1 friend got more.', 'One for you, one for me.', [
        S('Look at 3 and 1', groups('RRR', 'R', who='e', w=('3', '1')), '“Is it fair?” (No)'), S('Start again: 1 each', groups('R', 'R', who='e', gap='RR'), '“One for you. One for me.”'),
        S('Go on: 1 more each', groups('RR', 'RR', who='e', w=('2', '2')), '“**2 and 2**. The same! It is fair.”')], ('Share 6 cubes between 2 friends.', '3 and 3', '4 and 2'), use='4 cubes and 2 plates')], short='Share 4')]

D['pk-sharing'] = [Q('Share 8 cookies: 4 and 4', '4 on each plate', [
    W('Drew 5 and 3', 'Did not share one by one', 'Put some here and some there. 1 teddy has more.', 'One for you, one for you.', [
        S('Give 1 to each', groups('o', 'o', who='e', gap='oooooo'), '“One for you. One for you.”'), S('Go on until all are gone', groups('ooo', 'ooo', who='e', gap='oo'), '“One for you, one for you. 2 are left. Go on!”'),
        S('Count each plate', groups('oooo', 'oooo', who='e', num=1), '“**4** here and **4** here. Fair!”')], ('Share 6 cubes between 2 teddies.', '3 and 3', '4 and 2'), use='2 teddies, 2 plates, 8 cubes'),
    W('Drew 3 and 3', 'Stopped too soon', 'It is the same on both plates, but 2 cookies are not shared yet.', 'Share until none are left.', [
        S('Look: are any left?', groups('ooo', 'ooo', who='e', gap='oo'), '“3 and 3. But 2 cookies are still here!”'), S('Give 1 more to each', groups('oooo', 'oooo', who='e'), '“One for you. One for you. All gone.”'),
        S('Count each plate', groups('oooo', 'oooo', who='e', num=1), '“**4** and **4**. All 8 are shared.”')], ('Share 10 cubes between 2 teddies.', '5 and 5', '4 and 4, 2 are left'), show=0, use='2 teddies, 2 plates, 8 cubes'),
    W('Drew 8 and 8', 'Gave all 8 to each teddy', 'We have only 8 cookies in all. Each teddy cannot have 8.', 'When 1 goes on a plate, cross it out.', [
        S('Count the cookies', P('oooo|oooo', 1), '“We have 8. No more.”'), S('Move them. Do not draw new ones', groups('oo', 'oo', who='e', gap='oooo'), '“This one goes here. Now it is not up there.”'),
        S('Count each plate', groups('oooo', 'oooo', who='e', num=1), '“4 and 4. **4** on each plate.”')], ('Draw 4 dates shared on 2 plates.', '2 and 2', '4 and 4'), show=2, use='2 plates and 8 cubes')])]

D['pk-explore-grouping'] = [Q('6 sheep, 2 in a field: 3 fields', '3', [
    W('Put 3 in a field', 'Mixed up the 2 numbers', 'Made 2 fields with 3 sheep. But the 2 is how many **in** each field.', '2 in, then the next field.', [
        S('Show 2 sheep', groups('ss', kind='field'), '“**2** sheep in a field. Full! Close the gate.”'), S('Fill the next field', groups('ss', 'ss', kind='field', gap='ss'), '“2 sheep. Full! 2 are still waiting.”'),
        S('Count the fields', groups('ss', 'ss', 'ss', kind='field', per=3, w=('1', '2', '3')), '“1, 2, 3. We use **3** fields.”')], ('Put 8 cubes in cups, 2 in each. How many cups?', '4 cups', '2 cups, 4 in each'), show=2, use='6 cubes and 4 paper fields'),
    W('Circled 4', 'Counted the empty field', 'There are 4 fields in the picture, but 1 field has no sheep.', 'Count only the fields with sheep.', [
        S('Put 2 in a field', groups('ss', 'ss', 'ss', '', kind='field'), '“2, 2, 2. No more sheep.”'), S('Look for the empty one', groups('ss', 'ss', 'ss', '', kind='field', w=('yes', 'yes', 'yes', 'no')), '“Any sheep here? Yes, yes, yes, **no**.”'),
        S('Count the fields with sheep', groups('ss', 'ss', 'ss', kind='field', per=3, w=('1', '2', '3')), '“1, 2, 3. **3** fields.”')], ('5 cups. Put 4 cubes in, 2 in a cup. How many cups?', '2', '5'), use='6 cubes and 4 paper fields'),
    W('Circled 2', 'Said how many in each field', '2 is the sheep in **1** field. The question is how many fields.', 'Point to the fields, not the sheep.', [
        S('Count the sheep in 1 field', groups('ss', kind='field', w=('2 sheep',)), '“2 sheep in here. But how many **fields**?”'), S('Put all the sheep in', groups('ss', 'ss', 'ss', kind='field', per=3), '“2 here, 2 here, 2 here.”'),
        S('Count the fields', groups('ss', 'ss', 'ss', kind='field', per=3, w=('1', '2', '3')), '“Field 1, field 2, field 3. **3** fields.”')], ('Put 10 cubes in cups, 2 in each. How many cups?', '5', '2'), show=2, use='6 cubes and 4 paper fields')])]

D['pk-grouping'] = [Q('3 cookies have 3 raisins', '3', [
    W('Used all 4 cookies', 'Shared the raisins out', 'Put raisins on every cookie: 3, 2, 2, 2. But we want **3** on a cookie.', 'Make 3 first. Then the next cookie.', [
        S('Fill 1 cookie', groups('iii', kind='cookie', num=1), '“1, 2, 3. This cookie is done.”'), S('Fill the next cookie', groups('iii', 'iii', kind='cookie', gap='iii'), '“1, 2, 3. Done. 3 raisins are left.”'),
        S('Fill 1 more. Stop', groups('iii', 'iii', 'iii', '', kind='cookie', w=('1', '2', '3', 'none')), '“No raisins left. **3** cookies have 3.”')], ('3 cups, 6 cubes. Put 3 in a cup. How many cups?', '2 cups', '3 cups, 2 in each'), show=2, use='9 cubes and 4 paper circles'),
    W('Said 4', 'Counted the empty cookie', 'There are 4 cookies, but 1 cookie has no raisins.', 'Count only the cookies with 3.', [
        S('Look at each cookie', groups('iii', 'iii', 'iii', '', kind='cookie'), '“Does this one have 3 raisins?”'), S('Say yes or no', groups('iii', 'iii', 'iii', '', kind='cookie', w=('yes', 'yes', 'yes', 'no')), '“Yes, yes, yes, **no**.”'),
        S('Count the yes cookies', groups('iii', 'iii', 'iii', kind='cookie', per=3, w=('1', '2', '3')), '“1, 2, 3. **3** cookies.”')], ('3 cups, 4 cubes. Put 2 in a cup. How many cups have 2?', '2', '3'), use='9 cubes and 4 paper circles'),
    W('Said 9', 'Counted the raisins', '9 is all the raisins. The question is how many **cookies**.', 'Point to the cookies.', [
        S('Count the raisins', groups('iii', 'iii', 'iii', kind='cookie', per=3, num=2), '“9 raisins. But I want the **cookies**.”'), S('Touch 1 whole cookie', groups('iii', kind='cookie', w=('1 cookie',)), '“This is 1 cookie with 3 raisins.”'),
        S('Count the cookies', groups('iii', 'iii', 'iii', kind='cookie', per=3, w=('1', '2', '3')), '“1, 2, 3. **3** cookies.”')], ('Put 8 cubes in cups, 2 in each. How many cups?', '4', '8'), show=2, use='9 cubes and 4 paper circles')])]

D['pk-even-and-odd-sharing'] = [Q('10 is 5 and 5: even', 'even', [
    W('Said odd', 'Counted 1 plate as 6', 'Touched a counter 2 times and said 5 and 6. Then the plates do not match.', 'Match them, 1 to 1.', [
        S('Share 1 by 1', groups('rrrrr', 'rrrrr'), '“One here, one here ... All gone.”'), S('Match the 2 plates', OB((5, 'c', 'r'), (5, 'c', 'r'), match=1, z=38), '“Every counter has a partner. None is left.”'),
        S('Count each plate', groups('rrrrr', 'rrrrr', num=1), '“**5** and **5**. The same! 10 is **even**.”')], ('Put 8 cubes in 2 groups. Is 8 odd or even?', 'even', 'odd'), use='10 counters and 2 plates'),
    W('Made 6 and 4', 'Did not share one by one', 'The 2 groups are not the same. Sharing one by one gives 5 and 5.', 'One here, one there.', [
        S('Look at 6 and 4', groups('rrrrrr', 'rrrr', w=('6', '4')), '“Are they the same?” (No)'), S('Move 1 counter', groups('rrrrr', 'rrrr', gap='r'), '“Take 1 from here. Put it there.”'),
        S('Count again', groups('rrrrr', 'rrrrr', w=('5', '5')), '“5 and 5. The same! 10 is **even**.”')], ('Put 6 cubes in 2 groups. Is 6 odd or even?', '3 and 3, even', '4 and 2, odd'), use='10 counters and 2 plates')])]

D['pk-play-with-and-build-doubles'] = [Q('Double 4 is 8', '8', [
    W('Circled 10', 'Filled the whole frame', 'Put a counter in every box. But double 4 needs only 4 more.', 'Double: the same again. Then stop.', [
        S('Show 4', P('rrrr.|.....', 1, frame=1), '“1, 2, 3, 4. I want the **same** again.”'), S('Put 4 under them', P('rrrr.|yyyy.', frame=1), '“4 on top. 4 below. **Stop**.”'),
        S('Count them all', P('rrrr.|yyyy.', 1, frame=1), '“1, 2, 3 ... 8. Double 4 is **8**.”')], ('Double 3 on a ten frame. How many?', '6', '10'), use=FRAME),
    W('Circled 6', 'Put 2 more', 'Thought double means 2 more. Double means the **same number** again.', 'Double 4: 4 and 4.', [
        S('Build a tower of 4', P('RRRR'), '“4. Double means 4 **and** 4. Not 4 and 2.”'), S('Build the same tower', P('RRRR|YYYY'), '“4 and 4. They match. It is a double.”'),
        S('Count them all', P('RRRR|YYYY', 1), '“1, 2, 3 ... 8. Double 4 is **8**.”')], ('Build double 5 with cubes. How many?', '10', '7'), use='cubes in 2 colors'),
    W('Said 4', 'Counted only 1 row', 'Counted the 4 on top and stopped. Double is both rows.', 'Count both rows.', [
        S('Count the top row', P('rrrr|yyyy', hi=(0, 4)), '“4 here. Is that all?” (No)'), S('Look at the row below', P('rrrr|yyyy', (4, 5), hi=(4, 8)), '“4 ... 5, 6, 7, **8**.”'),
        S('Say the sentence', P('rrrr|yyyy', words=('4', '4')), '“4 and 4. Double 4 is **8**.”')], ('Show double 2 on your hands. How many fingers?', '4', '2'), use=FRAME)])]

# ================================================================ patterns
RBB = 'RBBRBBRBB'
D['pk-identify-units-of-repeating-patterns'] = [Q('The repeat: red, blue, blue', 'red, blue, blue', [
    W('Said “red, blue”', 'Missed the second blue', 'Stopped 1 cube too soon. There are 2 blue cubes before the next red.', 'Go until red comes again.', [
        S('Read the cubes', P(RBB), '“Red, blue, blue. Red, blue, blue. Red, blue, blue.”'), S('Stop when red comes again', U('RBBR', 3, 1), '“Red, blue, blue ... red! It starts **again** here.”'),
        S('Ring each repeat', U(RBB, 3, words=1), '“3 times the same. The repeat is **red, blue, blue**.”')], ('Cubes: yellow, green, green, yellow, green, green. The repeat?', 'yellow, green, green', 'yellow, green'), use='red and blue cubes'),
    W('Showed all 9 cubes', 'Showed the whole pattern', 'The whole line is the pattern. The repeat is the **small part** that comes again.', 'Break the line into equal parts.', [
        S('Show the whole line', P(RBB), '“This is all of it. Which small part comes again and again?”'), S('Break it before each red', U(RBB, 3, words=1), '“Snap! Snap! 3 parts. They are all the same.”'),
        S('Hold up 1 part', P('RBB'), '“This is the repeat: **red, blue, blue**.”')], ('Cubes: red, yellow, red, yellow, red, yellow. The repeat?', 'red, yellow', 'all 6 cubes'), use='red and blue cubes')])]

D['pk-create-own-pattern-rules'] = [Q('A rule that repeats: red, red, blue', 'red, red, blue', [
    W('Colored with no rule', 'Nothing repeats', 'The colors are nice, but no part comes again. We cannot say what is next.', 'Pick a small part. Do it again.', [
        S('Make 1 small part', P('RRB'), '“My rule is red, red, blue.”'), S('Say it and make it again', U('RRBRRB', 3), '“Red, red, blue. **Again**: red, red, blue.”'),
        S('Go all around', neck('rrb' * 4, 3), '“4 times the same. My rule is **red, red, blue**.”')], ('Make a cube train with a rule. Say your rule.', 'a part that repeats', 'cubes with no rule'), use='red and blue cubes'),
    W('Changed the rule', 'Started well, then changed', 'The first part was red, red, blue. Then came other colors. A rule stays the same.', 'Say the rule each time.', [
        S('Look for the change', U('RRBRBB', 3), '“Red, red, blue. Red, **blue** ... Oh! It changed.”'), S('Put the parts side by side', P('RRB|RRB'), '“Each part must match the first one.”'),
        S('Say the rule as you color', neck('rrb' * 4, 3), '“**Red, red, blue**. Red, red, blue. Red, red, blue ...”')], ('Put cubes: blue, blue, red, 2 times. Go on.', 'blue, blue, red', 'blue, red, red'), use='red and blue cubes')])]

D['pk-explore-own-pattern-rules'] = [Q('The rule: stone, shell, shell', 'stone, shell, shell', [
    W('Put stone, shell', 'Missed the second shell', 'Copied only 1 shell. There are 2 shells after each stone.', 'Say it and touch it.', [
        S('Touch and say', P('thhthh'), '“Stone, shell, shell. Stone, shell, shell.”'), S('Match 1 part', P('thh|th.', frame=1), '“Stone and stone. Shell and shell. One is **missing**.”'),
        S('Make 2 parts', U('thhthh', 3), '“The rule is **stone, shell, shell**.”')], ('Put cup, spoon, spoon, cup, spoon, spoon. The rule?', 'cup, spoon, spoon', 'cup, spoon'), use='stones and shells, or cubes'),
    W('Put the stones first', 'Sorted, did not copy', 'Put all the stones, then all the shells. The things are right, the **order** is not.', 'Look: what comes next?', [
        S('Point to the first 3', U('thhthh', 3, 1), '“First a stone. Then a shell. Then a shell.”'), S('Put 1 thing under each', P('thhthh|thh...', frame=1), '“Under a stone, a stone. Under a shell, a shell.”'),
        S('Say the rule', U('thhthh', 3), '“**Stone, shell, shell**. Then again.”')], ('Put cubes red, yellow, red, yellow. Copy them.', 'red, yellow, 2 times', 'red, red, yellow, yellow'), use='stones and shells, or cubes')])]

# ================================================================ where is it?
D['pk-replicate-and-build-scenes-and-constructions'] = [Q('In picture 2 the cat is behind the tree', 'the second picture', [
    W('Picked picture 1', 'Mixed up in front and behind', 'In picture 1 we see all of the cat. So the cat is **in front**.', 'Behind: the tree covers it a little.', [
        S('Look at picture 1', CATF, '“I see all of the cat. It is **in front** of the tree.”'), S('Look at picture 2', CATB, '“The tree covers the cat a little. It is **behind** the tree.”'),
        S('Pick the picture', MM((scene((TREE, 70, 142, 1.35), (CAT, 78, 160, 1.05), W=150), 'in front'), (scene((CAT, 98, 132, 1.05), (TREE, 64, 150, 1.35), W=150), 'behind')), '“Behind is the **second** picture.”')], ('Put a toy behind a cup. Where is the toy?', 'behind the cup', 'in front of the cup'), use='a toy cat and a toy tree'),
    W('Said “next to”', 'Saw the cat at the side', 'The cat looks out at the side of the tree. But the tree covers a part of it.', 'Can you see all of it?', [
        S('Show next to', scene((TREE, 88, 146, 1.35), (CAT, 200, 152, 1.05)), '“Next to: I see all of the cat.”'), S('Move the cat behind', CATB, '“Now the tree covers a part. The cat is **behind**.”'),
        S('Say the sentence', scene((CAT, 176, 128, 1.05), (TREE, 142, 148, 1.45)), '“The cat is behind the tree. It is the **second** picture.”')], ('Hide half of a toy behind a box. Where is the toy?', 'behind the box', 'next to the box'), use='a toy cat and a toy tree')])]

D['pk-visualise-from-different-positions'] = [Q('From seat 2 the camel is in front', 'seat 2', [
    W('Said “behind” 2 times', 'Used 1 word for both seats', 'Nothing moved, but the seat is different. From seat 2 the camel is **in front**.', 'Walk to the other seat. Look again.', [
        S('Sit in seat 1', SEAT1, '“The log is near me. The camel is **behind** the log.”'), S('Walk to seat 2', top(2), '“I walk around. The toys do not move.”'),
        S('Sit in seat 2', SEAT2, '“Now the camel is near me. It is **in front** of the log.”')], ('Put a cup behind a box. Walk around. Where is the cup?', 'in front of the box', 'behind the box'), show=2, use='a toy camel, a log and 2 chairs'),
    W('Picked seat 1', 'Mixed up in front and behind', 'From seat 1 the log covers the feet of the camel. So the camel is behind.', 'In front: it is near me.', [
        S('Look from seat 1', SEAT1, '“Can I see the feet? No. The camel is **behind** the log.”'), S('Look from seat 2', SEAT2, '“I see all of the camel. It is **in front**.”'),
        S('Pick the seat', seats(), '“In front of the log: **seat 2**.”')], ('Put a ball in front of a chair. Where is the ball?', 'in front of the chair', 'behind the chair'), use='a toy camel, a log and 2 chairs')])]

D['pk-describe-positions'] = [Q('Ball: between the slide and the swing', 'the slide and the swing', [
    W('Said only “the slide”', 'Named only 1 thing', 'In between needs 2 things: 1 on this side and 1 on that side.', 'In between: 2 names.', [
        S('Point to one side', yard((BALL, 150, 152, 1.3), over=ring(66, 98, 58)), '“On this side: the **slide**.”'), S('Point to the other side', yard((BALL, 150, 152, 1.3), over=ring(240, 98, 58)), '“On that side: the **swing**.”'),
        S('Say both', yard((BALL, 150, 152, 1.3), over=ring(150, 132, 30, RED)), '“In between **the slide and the swing**.”')], ('Put a cube between a cup and a book. Where is it?', 'between cup and book', 'next to the cup'), show=2, use='3 toys'),
    W('Said “on the grass”', 'Right, not finished', 'It is true. But the grass is big. **In between** tells us the place.', 'What is on each side of it?', [
        S('Look for the ball', yard((BALL, 150, 152, 1.3)), '“The grass is big. Where on the grass?”'), S('Open your arms', yard((BALL, 150, 152, 1.3), over=ln(128, 132, 96, 132, RED, 6) + path('M84 132l14 -9v18Z', RED, 1, RED) + ln(172, 132, 196, 132, RED, 6) + path('M208 132l-14 -9v18Z', RED, 1, RED)), '“What is on this side? What is on that side?”'),
        S('Say the sentence', yard((BALL, 150, 152, 1.3), over=ring(150, 132, 30, RED)), '“It is in between **the slide and the swing**.”')], ('Put a cube between a bag and a shoe. Where is it?', 'between bag and shoe', 'on the floor'), show=1, use='3 toys')])]

D['pk-give-instructions-to-build'] = [Q('Put the sheep inside the fence', 'inside the fence', [
    W('Said “there”', 'Used no position word', 'Pointed and said “Put it there”. A builder who does not look cannot do it.', 'Say inside, next to, on top.', [
        S('Turn your back', pen(), '“I do not see your finger. **Where** do I put the sheep?”'), S('Try one place', pen('out'), '“Here? This is **next to** the fence. I want it inside.”'),
        S('Say it all', pen('in'), '“Put the sheep **inside** the fence.”')], ('Show a spoon and a cup. Tell me where to put the spoon.', 'in the cup', '“there”'), show=2, use='a toy sheep and blocks')], short='Say it: the sheep'),
    Q('The hen is on top of the hay', 'on top of the hay', [
    W('Drew it by the hay', 'Mixed up on top and next to', 'The hen stands on the ground. On top means up, on the hay.', 'On top: the hay is under it.', [
        S('Look at next to', scene((HAY, 110, 146, 1.7), (HEN, 210, 146, 1.5), W=280), '“The hen is **next to** the hay. Is she on top?” (No)'), S('Lift the hen up', scene((HAY, 140, 156, 1.7), (HEN, 140, 72, 1.3), W=280, over=path('M200 120V84', 'none', 5, BLUE) + path('M200 70l-10 15h20Z', BLUE, 1, BLUE)), '“Up, up, up!”'),
        S('Put her on the hay', scene((HAY, 140, 156, 1.7), (HEN, 140, 96, 1.5), W=280), '“Now the hen is **on top of** the hay.”')], ('Put a toy on top of a box.', 'on top of the box', 'next to the box'), show=2, use='a toy hen and a block')], short='Draw the hen')]

# ================================================================ maps
D['pk-explore-mapping'] = [Q('The road is below the parking lot', 'the road', [
    W('Pointed to the path', 'Mixed up road and path', 'The path is for feet. The road is for cars: wide and gray, with white lines.', 'Road: cars. Path: feet.', [
        S('Drive a toy car', townmap(), '“Where can the car drive?”'), S('Point to the path', townmap('path'), '“People **walk** here. This is the path.”'),
        S('Point to the road', townmap('road'), '“Gray, with white lines. This is the **road**.”')], ('Draw a road and a path. Which one is for cars?', 'the road', 'the path'), show=2, use='the map and a toy car'),
    W('Pointed to the cars', 'Found the parking lot', 'The cars are in the parking lot. They stand still there. On the road they drive.', 'Look for the long gray line.', [
        S('Look at the cars', townmap('lot'), '“These cars stand still. This is the **parking lot**.”'), S('Go down with your finger', townmap(), '“Below the parking lot: long and gray, with white lines.”'),
        S('Drive on it', townmap('road'), '“Brrrm! This is the **road**.”')], ('Draw a road and a parking lot. Where do cars drive?', 'on the road', 'in the parking lot'), show=2, use='the map and a toy car')])]

D['pk-represent-maps-with-models'] = [Q('The same house: map and model', 'the house on both', [
    W('Pointed to the tree', 'Lost the house on the model', 'Found the house on the map. On the model the finger went to the tree next to it.', 'Find it on the map. Find the same.', [
        S('Find the house on the map', both('h', ''), '“Red roof. It is **next to** the tree.”'), S('Look for the same on the model', both('', ''), '“Red roof, next to the tree. Where is it here?”'),
        S('Point with 2 hands', both('h', 'h'), '“**House** and **house**. The same!”')], ('Draw a cup by a book. Put both out. Find the real cup.', 'the cup', 'the book'), show=2, use='the map and toys'),
    W('Circled only 1 house', 'Did only the map', 'Circled the house on the map and stopped. The model has the same house.', '1 on the map, 1 on the model.', [
        S('Find it on the map', plan('map', 'h'), '“Here is the house on the **map**.”'), S('Find it on the model', plan('model', 'h'), '“Here is the house on the **model**.”'),
        S('Point with 2 hands', both('h', 'h'), '“2 rings. The same **house**.”')], ('Draw a ball and a box. Put both out. Find the ball 2 times.', 'on paper and for real', 'only on paper'), show=2, use='the map and toys')])]

D['pk-create-own-maps-from-familiar-places'] = [Q('The way: from the house to the school', 'house to school', [
    W('Started at the school', 'Went the other way', 'Drew from the school to the house. **From** the house means: start there.', 'From: start. To: end.', [
        S('Find the start', street(hi='house'), '“**From** the house. Put your finger here.”'), S('Find the end', street(hi='school'), '“**To** the school. We stop there.”'),
        S('Go along the road', street('ok'), '“Start at the **house**. Go, go, go ... the **school**!”')], ('Walk from the door to the sink. Where do you start?', 'at the door', 'at the sink'), show=2, use='a toy person and the map'),
    W('Stopped at the shop', 'Did not go to the end', 'The line ends at the shop. But we go **to the school**.', 'Go on until the school.', [
        S('Look at the line', street('half'), '“We are at the shop. Is this the school?” (No)'), S('Find the end', street(hi='school'), '“The school is **here**. Go on.”'),
        S('Go on along the road', street('ok'), '“Past the trees ... to the **school**. Stop!”')], ('Tape a road from a chair past a bag to a box. Walk it.', 'stops at the box', 'stops at the bag'), show=2, use='a toy person and the map')], short='Draw the way'),
    Q('First, I pass the shop', 'the shop', [
    W('Circled the trees', 'Mixed up first and next', 'We pass the trees too, but after the shop.', 'Walk with a finger. Stop at the first thing.', [
        S('Start at the green dot', street(hi='house'), '“I go out of the house. I walk ...”'), S('Stop at the first thing', street('half', hi='shop'), '“Stop! What is here? The **shop**.”'),
        S('Go on', street('ok', hi='trees'), '“**First** the shop. Next, the trees.”')], ('Walk past a chair, then a table. What is first?', 'the chair', 'the table'), use='a toy person and the map')], short='What is first?')]

D['pk-create-own-maps-and-plans-from-story-situations'] = [Q('The path ends at the park', 'the park', [
    W('Said the shop', 'Stopped too soon', 'The shop is next to the path. But the path goes on.', 'Follow the path until it stops.', [
        S('Follow the path to the shop', trail('shop'), '“Here is the shop. Does the path stop?” (No)'), S('Go on with your finger', trail('park'), '“Go on, go on ... Now it stops.”'),
        S('Look at the end', trail('park', 'park'), '“The path ends at **the park**.”')], ('Tape a path past a chair to a box. Where does it end?', 'at the box', 'at the chair'), use='the map and a finger'),
    W('Said the school', 'Named the start', 'The green dot at the school is where we **start**.', 'Green dot: start. Go to the other end.', [
        S('Find the start', trail('', 'school'), '“The green dot says: **start** here.”'), S('Follow the path', trail('park'), '“Walk, walk, walk. Where do I stop?”'),
        S('Name the end', trail('park', 'park'), '“The start is the school. The end is **the park**.”')], ('Walk from the rug to the door. Where is the end?', 'at the door', 'at the rug'), show=2, use='the map and a finger')])]

# ================================================================ counting and matching again
D['pk-deepen-understanding'] = [Q('There are 6 marbles', '6', [
    W('Said 5', 'Missed 1 marble', 'Did not touch every marble. 1 marble got no number.', '1 marble, 1 number.', [
        S('Start at the end', boat(1, 1), '“Start here. **1**.”'), S('Touch each marble', boat(1), '“1, 2, 3, 4, 5, **6**.”'),
        S('Color 1 box for each', P('RRRRR|R....', 1, frame=1), '“6 marbles. **6** boxes.”')], ('Put 8 cubes in a line. How many?', '8', '7'), use='6 marbles or cubes'),
    W('Said 7', 'Counted 1 marble twice', 'Touched 1 marble 2 times and said 2 numbers for it.', 'Move it when you count it.', [
        S('Take the marbles out', P('rbgypa'), '“Put them in a line.”'), S('Move 1, say 1 number', P('rbg ypa', w={0: '1', 1: '2', 2: '3'}), '“1, 2, 3. These are done. I do not touch them again.”'),
        S('Count to the end', P('rbgypa', 1), '“4, 5, 6. There are **6**.”')], ('Put 9 cubes in a line. How many?', '9', '10'), use='6 marbles or cubes'),
    W('Colored 10 boxes', 'Colored every box', 'Colored all the boxes. But we need only 1 box for each marble.', '1 marble, 1 box. Then stop.', [
        S('Count the marbles', boat(1), '“**6** marbles in the boat.”'), S('Put 1 marble in each box', P('rbgyp|a....', 1, frame=1), '“1 marble, 1 box. No more marbles? **Stop**.”'),
        S('Color 6 boxes', P('RRRRR|R....', frame=1), '“**6** boxes. The others stay white.”')], ('Show 4 cubes. Color 1 box for each on a ten frame.', '4 boxes', '10 boxes'), use='6 marbles and a ten frame')])]

D['pk-patterns-and-relationships'] = [Q('4 red rods match 1 brown rod', '4', [
    W('Said 5', 'Counted the brown rod too', 'There are 5 rods in all, but the question is about the **red** ones.', 'Count only the red rods.', [
        S('Point to the brown rod', rods(4), '“This long one is **brown**. We do not count it.”'), S('Point to the red rods', rods(4, brown=0), '“These are **red**. We count these.”'),
        S('Count the red rods', rods(4, 1), '“1, 2, 3, **4** red rods.”')], ('Lay 3 cubes along a crayon. How many cubes?', '3', '4'), show=2, use='1 brown rod and 4 red rods'),
    W('Said 3', 'Stopped too soon', '3 red rods are not as long as the brown rod. The ends do not match.', 'Match both ends.', [
        S('Put 3 red rods', rods(3), '“Look at the end. There is a gap.”'), S('Put 1 more. Look at the ends', rods(4, end=1), '“Start and start. End and end. They **match**.”'),
        S('Count the red rods', rods(4, 1), '“1, 2, 3, 4. **4** red rods match 1 brown rod.”')], ('Lay 5 cubes along a book. How many cubes?', '5', '4'), use='1 brown rod and 4 red rods')])]
