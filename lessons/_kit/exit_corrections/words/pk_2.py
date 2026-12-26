"""PK4, second batch: mass, capacity, 6 to 10, parts and wholes, doubles, odd and even, length, height, time, 3-D shapes, patterns, 10 to 13."""
import math
from kit import *

D = {}
INK, RED, BLUE, GRAY, WATER = '#1A1614', '#C62828', '#0D47A1', '#A9A29A', '#8EC5EE'
CUBES, COUNT, FRAME, SCALE = 'cubes', 'counters', 'a ten frame and counters', 'a balance scale'


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z:g}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3, d=''): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def rect(x, y, w, h, f, k=2.4, r=0, c=INK): return f"<rect x='{x:g}' y='{y:g}' width='{w:g}' height='{h:g}' rx='{r}' fill='{f}' stroke='{c}' stroke-width='{k}'/>"
def circ(x, y, r, f, k=2.4, c=INK): return f"<circle cx='{x:g}' cy='{y:g}' r='{r:g}' fill='{f}' stroke='{c}' stroke-width='{k}'/>"
def path(d, f, k=2.4, c=INK): return f"<path d='{d}' fill='{f}' stroke='{c}' stroke-width='{k}' stroke-linejoin='round' stroke-linecap='round'/>"
def at(x, y, s, k=1): return f"<g transform='translate({x:g} {y:g}) scale({k:g})'>{s}</g>"
def cross(x, y, z): return ln(x, y, x + z, y + z, RED, 5) + ln(x + z, y, x, y + z, RED, 5)
def side(*i, gap=26, H=0):
    """Pictures side by side on 1 line: side((SV, word, color)...). A word alone ('→') is drawn as it is."""
    H = H or max(p['h'] for p, *_ in i if isinstance(p, dict)); x = 2; s = ''; wd = any(len(q) > 1 and q[1] for q in i)
    for p, *t in i:
        if isinstance(p, str): s += tx(x + 16, H / 2 + 14, p, 40, INK); x += 32 + gap; continue
        w = max(p['w'], len(t[0]) * 13 if t else 0); s += at(x + (w - p['w']) / 2, H - p['h'], p['s']) + (tx(x + w / 2, H + 27, t[0], 24, t[1] if len(t) > 1 else INK) if t and t[0] else ''); x += w + gap
    return SV(x - gap + 4, H + (36 if wd else 2), s)


CNT = dict(r='#DB4A4A', y='#F2C230', b='#5B8FD0', g='#6DB56F')
MITT = path('M8 34V24Q2 20 4 15Q8 12 11 17V7Q14 3 17 6V4Q20 0 23 4Q27 3 27 8V24Q27 34 20 34Z', '#F2C9A0', 1.6)
def item(c):
    """One thing, 40 by 40. r y b g counters, R Y B G cubes, k black dot, * star, m moon, s strawberry, o cookie, C clap, S stamp, _ an empty place."""
    if c in CNT: return circ(20, 20, 18, CNT[c])
    if c.lower() in CNT and c != '_': return rect(3, 3, 34, 34, CNT[c.lower()], 2.4, 3)
    if c == 'k': return circ(20, 20, 13, '#222', 1)
    if c == '*':
        p = [(20 + (19 if i % 2 == 0 else 8.5) * math.sin(i * math.pi / 5), 21 - (19 if i % 2 == 0 else 8.5) * math.cos(i * math.pi / 5)) for i in range(10)]
        return path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in p) + 'Z', CNT['y'], 2)
    if c == 'm': return path('M27 4A17 17 0 1 0 34 31A15 15 0 0 1 27 4Z', '#DDE6F0', 2)
    if c == 'o': return circ(20, 20, 18, '#C98B4A') + ''.join(f"<circle cx='{x}' cy='{y}' r='2.6' fill='#4E2A10'/>" for x, y in ((13, 13), (25, 12), (20, 21), (11, 25), (28, 25)))
    if c == 's': return path('M20 37Q4 26 6 14Q12 8 20 11Q28 8 34 14Q36 26 20 37Z', '#D9362F', 2) + path('M20 11L10 8L18 6L20 1L22 6L30 8Z', '#4C9A4F', 1.4) + ''.join(f"<circle cx='{x}' cy='{y}' r='1.6' fill='#FFE79A'/>" for x, y in ((13, 18), (21, 17), (28, 19), (16, 25), (24, 26)))
    if c == 'C': return f"<g transform='translate(2 8) rotate(12 10 20) scale(.72)'>{MITT}</g><g transform='translate(38 8) rotate(-12 -10 20) scale(-.72 .72)'>{MITT}</g>" + ln(14, 5, 12, 0, INK, 2) + ln(20, 4, 20, -2, INK, 2) + ln(26, 5, 28, 0, INK, 2)
    if c == 'S': return path('M12 2H25V20Q36 21 36 30H12Z', '#7B4BB5', 2) + ln(13, 35, 11, 39, INK, 2) + ln(23, 35, 22, 39, INK, 2) + ln(33, 35, 33, 39, INK, 2)
    if c == '_': return f"<circle cx='20' cy='20' r='17' fill='#fff' stroke='{GRAY}' stroke-width='2.4' stroke-dasharray='5 4'/>"
    return ''


def P(s, n=None, x=0, hi=None, frame=0, w=None, lab=None, cap='', ring=(), z=None):
    """Things to count: '|' = a new line, '.' an empty place, ' ' a gap. n = 1 counts them all from 1; n = (6, 7) counts from the thing with number 6 (from 0) and says 7 there. w = {4: '5'} a word under one thing.
    x = the last x are crossed out. hi = (3, 6) yellow behind those things. frame = 1 a ten frame. lab = words before the lines, cap = words under it all. ring = [(first, last, color)] a ring round things on 1 line."""
    if n == 1: n = (0, 1)
    w = w or {}; c = 48; H = c + (24 if n or w else 0) + (6 if ring else 0); rows = s.split('|'); lw = max(len(q) for q in lab) * 14 + 12 if lab else 0
    tot = sum(ch not in '. ' for ch in s if ch != '|'); k = 0; a = b = ''; W = 0; pos = []
    for j, r in enumerate(rows):
        X = 4 + lw; y = 4 + j * H
        if lab: b += tx(lw / 2, y + 31, lab[j], 23, INK)
        for ch in r:
            if ch == ' ': X += 20; continue
            if frame: a += rect(X, y, c, c, '#fff', 2.6)
            if ch != '.':
                if hi and hi[0] <= k < hi[1]: a += f"<rect x='{X}' y='{y}' width='{c}' height='{c}' rx='8' fill='#FFE79A'/>"
                b += at(X + 4, y + 4, item(ch)); pos.append((X, y))
                if k >= tot - x: b += cross(X + 6, y + 6, c - 12)
                t = w.get(k, k - n[0] + n[1] if n and k >= n[0] else '')
                if t != '': b += tx(X + c / 2, y + c + 19, t, 24)
                k += 1
            X += c
        W = max(W, X)
    for f, l, *q in ring: (X, y), (U, V) = pos[f], pos[l]; b += rect(X + 1, y - 1, U - X + c - 2, V - y + c + 2, 'none', 4, 16, q[0] if q else BLUE)
    e = 4 + len(rows) * H + 2; z = z or min(30, W / 6)
    return SV(W + 4, e + (z + 14 if cap else 0), a + b + (tx(W / 2 + 2, e + z + 2, cap, round(z), INK) if cap else ''))
def TF(s, **k):
    """A ten frame: TF('rrrrryy')."""
    s = s.ljust(10, '.'); return P(s[:5] + '|' + s[5:], frame=1, **k)


# dots on plates and dominoes, from -1 to 1
DOT = {0: [], 1: [(0, 0)], 2: [(-.5, -.5), (.5, .5)], '2r': [(-.4, 0), (.4, 0)], 3: [(-.6, -.6), (0, 0), (.6, .6)], '3t': [(0, -.5), (-.45, .35), (.45, .35)], 4: [(-.5, -.5), (.5, -.5), (-.5, .5), (.5, .5)],
       5: [(-.55, -.55), (.55, -.55), (0, 0), (-.55, .55), (.55, .55)], 6: [(-.4, -.65), (.4, -.65), (-.4, 0), (.4, 0), (-.4, .65), (.4, .65)], '6o': [(-.35, -.6), (.35, -.6), (.7, 0), (.35, .6), (-.35, .6), (-.7, 0)]}
def plate(p, num=0, r=62, w='', dot=11, done=99, start=0, ring=()):
    """A plate with dots: a name in DOT or a list of places. num = the first number on the dots, done = only so many are counted, start = 1 a red ring round the first dot, ring = [(x, y, half width, half height)]."""
    p = DOT[p] if not isinstance(p, list) else p; dot = 15 if num else dot; q = lambda a: r + 3 + a * r * .86; s = circ(r + 3, r + 3, r, '#fff', 3) + circ(r + 3, r + 3, r * .87, 'none', 1.4, '#C9C3B8')
    for i, (x, y) in enumerate(p): on = num and i < done; s += circ(q(x), q(y), dot, '#FFE79A' if on else '#222', 2) + (tx(q(x), q(y) + 7, num + i, 20, INK) if on else '')
    if start: s += circ(q(p[0][0]), q(p[0][1]), dot + 6, 'none', 4, RED)
    s += ''.join(rect(q(x) - a, q(y) - b, 2 * a, 2 * b, 'none', 4, 16, BLUE) for x, y, a, b in ring)
    return SV(2 * r + 6, 2 * r + 6 + (30 if w else 0), s + (tx(r + 3, 2 * r + 32, w, 25, INK) if w else ''))
def domino(a, b, words=1, x=0, ring=0, num=0):
    """A domino. words = 1 writes the 2 numbers under it, x = a red cross, ring = 1 a blue ring, num = 1 counts the dots."""
    s = rect(5, 5, 170, 84, '#fff', 3.4, 12) + ln(90, 13, 90, 81, INK, 3); k = 0
    for cx, n in ((48, a), (132, b)):
        for u, v in DOT[n]: k += 1; s += circ(cx + u * 38, 47 + v * 38, 13 if num else 9, '#FFE79A' if num else '#222', 2) + (tx(cx + u * 38, 54 + v * 38, k, 18, INK) if num else '')
        if words: s += tx(cx, 118, n, 27, BLUE if a == b else INK)
    if ring: s += rect(1, 1, 178, 92, 'none', 5, 16, BLUE)
    if x: s += cross(150, 96, 24)
    return SV(180, 126 if words else 94, s)
def over(*p, gap=10):
    """Pictures one under the other."""
    W = max(q['w'] for q in p); y = 0; s = ''
    for q in p: s += at((W - q['w']) / 2, y, q['s']); y += q['h'] + gap
    return SV(W, y - gap, s)
def bug(l, r, num=0, new=0, words=()):
    """The ladybug: l spots on the left wing, r on the right. num = 1 counts them, new = 1 the right ones are yellow. words = under the wings ('?' is red)."""
    L = [(46, 48), (62, 74), (42, 100), (64, 122)]; R = [(108, 48), (92, 74), (112, 100), (90, 122)]; k = 0
    s = ''.join(ln(14, y, 0, y + d, INK, 3) + ln(140, y, 154, y + d, INK, 3) for y, d in ((62, -6), (86, 0), (110, 6))) + circ(77, 24, 17, '#222') + f"<ellipse cx='77' cy='86' rx='66' ry='66' fill='#E5433D' stroke='{INK}' stroke-width='3'/>" + ln(77, 20, 77, 152)
    for n, Q0, y in ((l, L, 0), (r, R, new)):
        for u, v in Q0[:n]: k += 1; s += circ(u, v, 12 if num or y else 9, '#FFE79A' if y or num else '#222', 2) + (tx(u, v + 6, k, 17, INK) if num else '')
    for u, w in zip((42, 112), words): s += tx(u, 182, w, 28, RED if w == '?' else BLUE)
    return SV(154, 190 if words else 156, s)
def pairs(n, c='r', ring=99, num=0, left=1, sq=0):
    """n things in 2 rows, a blue ring round each pair, the one with no partner in red. ring = only so many pairs, num = 1 counts the pairs."""
    s = ''; k = 50; w = (n + 1) // 2 * k + 12; it = [item(q.upper() if sq else q) for q in (c * 2)[:2]]
    for i in range(n): s += at(10 + i // 2 * k, 10 + i % 2 * 44, it[i % 2])
    for i in range(n // 2):
        if i < ring: s += rect(7 + i * k, 6, 46, 92, 'none', 4, 18, BLUE) + (tx(30 + i * k, 124, i + 1, 24) if num else '')
    if n % 2 and left: s += circ(30 + n // 2 * k, 30, 24, 'none', 5, RED)
    return SV(w + 6, 130 if num else 104, s)


SKIN = '#C98E62'
def hand(n, w='', num=0, k=0):
    """A hand with n fingers up; the others are folded. num = the number on the first finger. n under 5: no thumb."""
    s = ''; X = [20, 37, 54, 71]; H = [44, 52, 48, 36]
    for i in range(4):
        up = i < min(n, 4); h = H[i] if up else 8; s += rect(X[i], 66 - h, 16, h + 14, SKIN, 2, 8) + (tx(X[i] + 8, 60 - h, num + i, 19) if num and up else '')
    s += (path('M22 98L2 74Q0 64 10 66L26 78Z', SKIN, 2) if n > 4 else '') + rect(19, 68, 69, 48, SKIN, 2, 12) + (path('M24 98Q34 84 52 92', 'none', 2) if n < 5 else '')
    if num and n > 4: s += tx(6, 58, num + 4, 19)
    u = 22 if num else 0; return SV(92, 120 + u + (32 if w else 0), at(0, u, s) + (tx(52, 146 + u, w, 27, INK) if w else ''))


def towers(*t, num=0, floor=1):
    """Towers of cubes on one line: towers((2, '2'), (5, '5', 'y')). num = 1 counts the cubes."""
    m = max(a[0] for a in t); c = min(30, 160 / m); g = max(84, max(len(a[1]) for a in t) * 13 + 16); s = ''
    for i, a in enumerate(t):
        x = 4 + i * g + (g - c) / 2
        for k in range(a[0]): y = 6 + (m - k - 1) * c; s += rect(x, y, c, c, CNT[a[2] if len(a) > 2 else 'b'], 2) + (tx(x + c / 2, y + c * .76, k + 1, c * .68, INK) if num else '')
        s += tx(x + c / 2, 6 + m * c + 29, a[1], 25, INK)
    return SV(len(t) * g + 8, m * c + 44, s + ln(6, 6 + m * c, len(t) * g + 2, 6 + m * c, INK, 3))


# a balance scale with things on it
BRICK = rect(-26, -30, 52, 30, '#C4552D', 2.4, 2) + ln(-26, -15, 26, -15, INK, 1.6) + ln(0, -30, 0, -15, INK, 1.6) + ln(-12, -15, -12, 0, INK, 1.6) + ln(13, -15, 13, 0, INK, 1.6)
BALL = circ(0, -21, 20, '#F2C230') + path('M-18 -29Q0 -16 18 -29M-18 -13Q0 -26 18 -13', 'none', 1.8)
PLUM = circ(0, -20, 20, '#6A2C91') + ln(0, -40, 3, -48, '#6B4423', 3) + path('M3 -45Q12 -54 20 -47Q12 -40 3 -45Z', '#4C9A4F', 1.4)
def cubes(n, num=0, c=17): return ''.join(rect(-c / 2, -(j + 1) * c, c, c, '#DB4A4A', 1.8) + (tx(0, -(j + 1) * c + c * .78, j + 1, c * .8, '#fff') if num else '') for j in range(n))
def scale(l, r, t='', words=('', ''), c=RED):
    """t = 'l' or 'r': that side is down."""
    d = 20 if t == 'l' else -20 if t == 'r' else 0; Y = 92
    s = path('M150 88L172 158H128Z', GRAY) + ln(62, Y + d, 238, Y - d, INK, 6) + circ(150, Y, 6, INK)
    for x, y, i, w in ((62, Y + d, l, words[0]), (238, Y - d, r, words[1])):
        s += path(f'M{x - 48} {y}H{x + 48}Q{x} {y + 26} {x - 48} {y}Z', '#D5D9DD') + at(x, y - 1, i, 1.2) + (tx(x, 184, w, 24, c) if w else '')
    return SV(300, 192 if words[0] or words[1] else 164, s)


# containers
STONES = [(-20, -17), (17, -18), (-14, -50), (20, -52), (-18, -82), (16, -84)]
def mug(n, w='', top=0):
    """The cup with n stones in it (4 = full). top = 1 a red line at the top."""
    s = f"<path d='M42 -76Q74 -76 74 -48T42 -20' fill='none' stroke='{INK}' stroke-width='5'/>" + rect(-42, -92, 84, 92, '#EEF7FE', 4) + ''.join(circ(x, y, 19, '#A08F7D', 2) for x, y in [(-20, -22), (21, -23), (-19, -64), (20, -66)][:n])
    if top: s += ln(-56, -92, 56, -92, RED, 4, '8 6')
    return SV(136, 104 + (34 if w else 0), at(56, 100, s) + (tx(56, 132, w, 25, INK) if w else ''))
def bowl(n, w='', ring=0):
    """The bowl with n stones in it (8 = full)."""
    s = path('M-90 -92H90Q86 0 0 0Q-86 0 -90 -92Z', '#EEF7FE', 4) + ''.join(circ(x, y, 19, '#A08F7D', 2) for x, y in [(-20, -23), (21, -23), (-41, -56), (0, -62), (42, -56), (-62, -86), (-22, -96), (22, -96)][:n])
    if ring: s += rect(-98, -122, 196, 130, 'none', 5, 22, BLUE)
    return SV(200, 134 + (34 if w else 0), at(100, 124, s) + (tx(100, 160, w, 25, INK) if w else ''))


def pots(n=(2, 4, 3), num=0, ring=-1, only=None, words=()):
    """The glass, the pitcher and the bottle with their little cups under them. num = 1 counts the cups, ring = the place of the one with a ring, only = places that are drawn."""
    big = [path('M-22 -58H22L16 0H-16Z', WATER, 3), path('M26 -48Q46 -48 46 -28T26 -12', 'none', 4) + rect(-28, -62, 54, 62, WATER, 3), path('M-7 -70H7V-52Q17 -46 17 -36V0H-17V-36Q-17 -46 -7 -52Z', WATER, 3)]
    ids = only or [0, 1, 2]; s = ''; m = max(n[i] for i in ids); H = 84 + m * 30
    for j, i in enumerate(ids):
        x = 48 + j * 92; s += at(x, H - n[i] * 30 - 6, big[i])
        for k in range(n[i]): y = H - (n[i] - k) * 30; s += path(f'M{x - 15} {y}H{x + 15}L{x + 10} {y + 26}H{x - 10}Z', '#D9ECFA', 2) + (tx(x, y + 20, k + 1, 19) if num else '')
        if i == ring: s += rect(x - 38, H - n[i] * 30 - 78, 88 if i == 1 else 76, n[i] * 30 + 80, 'none', 5, 18, BLUE)
        if words: s += tx(x, H + 30, words[j], 26, INK)
    return SV(len(ids) * 92 + 10, H + (38 if words else 6), s)


def num(n, w=70): return SV(w, 100, rect(3, 3, w - 6, 90, '#FCE4EE', 3, 10) + tx(w / 2, 66, n, 50, INK))


# length and height
SCARF = lambda W=300: ''.join(ln(4, y, 12, y, '#7B4BB5', 2.4) + ln(W - 12, y, W - 4, y, '#7B4BB5', 2.4) for y in (6, 13, 20, 27)) + ''.join(f"<rect x='{12 + i * (W - 24) / 8:g}' y='2' width='{(W - 24) / 8:g}' height='29' fill='{'#7B4BB5' if i % 2 else '#B79ADB'}'/>" for i in range(8)) + rect(12, 2, W - 24, 29, 'none', 2.4, 4)
CLIP = path('M14 24H54A8 8 0 0 0 54 8H12A8 8 0 0 0 12 30H50', 'none', 3.4, '#6E767D')
PENCIL = lambda W=200: rect(2, 3, 16, 28, '#F1A7B5', 2.4, 4) + rect(18, 3, W - 52, 28, '#EE8A2B') + path(f'M{W - 34} 3L{W - 2} 17L{W - 34} 31Z', '#F2D7A6') + path(f'M{W - 13} 12L{W - 2} 17L{W - 13} 22Z', INK, 1)
RIBBON = lambda W=300: path(f'M2 2H{W - 2}L{W - 16} 17L{W - 2} 32H2L14 17Z', '#7B4BB5') + ''.join(f"<rect x='{36 + i * (W - 60) / 3.4:g}' y='3.4' width='{(W - 60) / 7:g}' height='27' fill='#CDB6E8'/>" for i in range(3))
def lay(*r, start=0, ends=(), words=(), ring=-1):
    """Long things one under the other, all from the same left end. start = 1 a red line at the left ends, ends = places of the right ends (red lines)."""
    s = ''; H = len(r) * 62 + 4; W = 312
    for i, d in enumerate(r): s += at(6, 14 + i * 62, d) + (tx(6 + len(words[i]) * 6.4 + 4, 14 + i * 62 + 56, words[i], 21, INK) if words and words[i] else '')
    if start: s += ln(8, 2, 8, H, RED, 4, '8 6')
    for e in ends: s += ln(6 + e, 2, 6 + e, H, RED, 4, '8 6')
    if ring >= 0: s += rect(0, 5 + ring * 62, 312, 50, 'none', 5, 20, BLUE)
    return SV(W, H + (14 if words else 0), s)
def kid(k, shirt, face, scarf='', hair='#6B4423'):
    """A child k times 140 high, the feet at y = 0."""
    s = rect(-15, -42, 12, 38, face if scarf else '#2F3F66', 2, 4) + rect(3, -42, 12, 38, face if scarf else '#2F3F66', 2, 4) + "<ellipse cx='-10' cy='-3' rx='10' ry='5' fill='#3A3A3A'/><ellipse cx='10' cy='-3' rx='10' ry='5' fill='#3A3A3A'/>"
    s += ln(-20, -84, -30, -50, shirt, 11) + ln(20, -84, 30, -50, shirt, 11) + (path('M-19 -90H19L28 -34H-28Z', shirt, 2) if scarf else rect(-20, -90, 40, 52, shirt, 2, 6))
    s += (path('M-24 -82Q-32 -142 0 -140Q32 -142 24 -82Z', scarf, 2) + circ(0, -112, 17, face, 1.6) if scarf else circ(0, -110, 21, face, 2) + path('M-21 -112Q-22 -134 0 -133Q22 -134 21 -112Q8 -124 -21 -112Z', hair, 1.6))
    return at(0, 0, s + circ(-7, -110, 2.4, INK, 1) + circ(7, -110, 2.4, INK, 1) + path('M-7 -102Q0 -96 7 -102', 'none', 2), k)
BOY = kid(.95, '#D9362F', '#C68B5E'); GIRL = kid(1.4, '#3F9B3A', '#E9B98F', '#E56A9B')
def pair(words=('', ''), line=0, ring=-1):
    """The boy and the girl of the exit slide on 1 floor. line = 1 red lines at their heads."""
    s = ln(6, 206, 254, 206) + at(70, 205, BOY) + at(190, 205, GIRL)
    if line: s += ln(6, 78, 120, 78, RED, 4, '8 6') + ln(6, 8, 250, 8, RED, 4, '8 6')
    if ring >= 0: s += rect(*((22, 68, 96, 144) if ring == 0 else (134, 2, 112, 210)), 'none', 5, 20, BLUE)
    return SV(260, 212 + (32 if words[0] or words[1] else 0), s + tx(70, 238, words[0], 24, INK) + tx(190, 238, words[1], 24, INK))
def tow(words=('', ''), n=(5, 1), arrow=0, ring=-1):
    """The green tower and the yellow one. arrow = 1 a red arrow from the floor to the top of each."""
    s = ln(6, 176, 234, 176)
    for x, h, c in ((70, n[0], 'g'), (170, n[1], 'y')): s += ''.join(rect(x - 16, 176 - 33 * (i + 1), 32, 33, CNT[c], 2.4) for i in range(h)) + (ln(x + 32, 172, x + 32, 176 - 33 * h + 6, RED, 5) + path(f'M{x + 32} {176 - 33 * h}l-8 13h16Z', RED, 1, RED) if arrow and h else '')
    if ring >= 0: x, h = ((70, n[0]), (170, n[1]))[ring]; s += rect(x - 26, 176 - 33 * h - 9, 52, 33 * h + 18, 'none', 5, 16, BLUE)
    return SV(240, 184 + (32 if words[0] or words[1] else 0), s + tx(70, 210, words[0], 26, INK) + tx(170, 210, words[1], 26, INK))


# time
DAY = 'Sun Mon Tue Wed Thu Fri Sat'.split()
def week(a=0, b=6, today=None, words=(), jump=None, ring=None):
    """Days a to b in boxes (0 = Sunday). today is yellow, words = [(day, word)], jump = (from, to, word), ring = a day with a blue ring."""
    c = 106 if b - a < 3 else 82 if b - a < 5 else 60; y = 52 if jump else 8; s = ''; X = lambda d: 10 + (d - a + .5) * c
    for d in range(a, b + 1): s += rect(X(d) - c / 2, y, c, 62, '#FFE79A' if d == today else '#fff', 3) + tx(X(d), y + 40, DAY[d], 26 if c > 60 else 21, INK)
    if ring is not None: s += rect(X(ring) - c / 2 - 2, y - 3, c + 4, 68, 'none', 6, 14, BLUE)
    if jump:
        u, v = X(jump[0]), X(jump[1]); k = 1 if v > u else -1
        s += path(f'M{u:g} {y - 5}Q{(u + v) / 2:g} {y - 42} {v - k * 5:g} {y - 11}', 'none', 4, RED) + path(f'M{v:g} {y - 4}l{-k * 15} -6l{k * 10} -9Z', RED, 1, RED) + (tx((u + v) / 2, y - 30, jump[2], 22, RED) if len(jump) > 2 else '')
    for d, w in words: s += tx(X(d), y + 88, w, 20, INK)
    return SV((b - a + 1) * c + 20, y + (100 if words else 70), s)
BREAD = path('M21 96V51Q10 19 39 19Q55 9 71 19Q100 19 89 51V96Z', '#F3DCA6', 4, '#B0743C')
CHEESE = BREAD + path('M33 42H79L77 75H35Z', '#FFD54A', 2)
SAND = rect(14, 66, 82, 16, '#F3DCA6', 4, 6, '#B0743C') + path('M12 66H98L93 58L75 64L55 57L35 64L16 58Z', '#FFD54A', 1.8) + path('M14 58V48Q14 33 55 33Q96 33 96 48V58Z', '#F3DCA6', 4, '#B0743C')
def food(s, words=('First', 'Then', 'Finally'), x=()):
    """Cards in a row: b bread, c bread with cheese, s sandwich, ? an empty card, and an arrow between them. x = cards with a red cross."""
    o = ''
    for i, c in enumerate(s):
        u = 4 + i * 128; o += rect(u, 4, 110, 110, '#fff', 3, 12, GRAY if c != '?' else RED) + ({'b': BREAD, 'c': CHEESE, 's': SAND}[c].join((f"<g transform='translate({u} 4)'>", '</g>')) if c != '?' else tx(u + 55, 78, '?', 50, RED)) + (tx(u + 55, 144, words[i], 26, INK) if words else '')
        if i < len(s) - 1: o += path(f'M{u + 113} 52l11 7l-11 7Z', INK, 1)
        if i in x: o += cross(u + 35, 39, 40)
    return SV(len(s) * 128 - 10, 154 if words else 118, o)


# 3-D shapes, 100 by 100
F3 = dict(cube='#5B8FD0', prism='#5B8FD0', cylinder='#9B72CF', cone='#6DB56F', sphere='#DB4A4A')
def sol(t, f=''):
    f = f or F3[t]
    if t == 'cube': return path('M8 32H68V92H8Z', f) + path('M8 32L30 10H90L68 32Z', '#EAF1FB') + path('M68 32L90 10V70L68 92Z', '#C9D9EE')
    if t == 'prism': return path('M2 52H74V88H2Z', f) + path('M2 52L22 32H96L74 52Z', '#EAF1FB') + path('M74 52L96 32V68L74 88Z', '#C9D9EE')
    if t == 'cylinder': return path('M20 18V82A30 11 0 0 0 80 82V18', f) + f"<ellipse cx='50' cy='18' rx='30' ry='11' fill='#F1EAFB' stroke='{INK}' stroke-width='2.4'/>"
    if t == 'cone': return path('M50 6L86 82A36 11 0 0 1 14 82Z', f)
    return circ(50, 50, 42, f) + "<ellipse cx='34' cy='32' rx='9' ry='6' fill='#fff' opacity='.8' transform='rotate(-35 34 32)'/>"
CAN3 = sol('cylinder', '#D9362F') + path('M20 38V66A30 11 0 0 0 80 66V38A30 11 0 0 1 20 38Z', '#FFF4CC', 2)
BALL3 = circ(50, 50, 42, '#fff') + path('M50 8A28 42 0 0 0 50 92A42 42 0 0 1 50 8Z', '#D9362F', 2) + path('M50 8A9 42 0 0 1 50 92A9 42 0 0 1 50 8Z', '#5B8FD0', 2) + path('M50 8A42 42 0 0 1 50 92A28 42 0 0 0 50 8Z', '#F2C230', 2) + circ(50, 50, 42, 'none')
DIE = path('M8 32H68V92H8Z', '#fff') + path('M8 32L30 10H90L68 32Z', '#F3F0EA') + path('M68 32L90 10V70L68 92Z', '#E3DED4') + ''.join(circ(x, y, 5.5, '#222', 1) for x, y in ((22, 46), (54, 46), (38, 62), (22, 78), (54, 78)))
FLAT = dict(circle=circ(50, 50, 38, '#8EC5EE', 3), square=rect(14, 14, 72, 72, '#8EC5EE', 3), rectangle=rect(4, 24, 92, 52, '#8EC5EE', 3))
def SO(*q, z=96, per=0):
    """3-D shapes in a row: (name or drawing, word, 'o' = a ring, 'x' = a red cross)."""
    per = per or len(q); w = max(z + 18, *(len(a[1]) * 12.5 + 10 if len(a) > 1 else 0 for a in q)); wd = any(len(a) > 1 and a[1] for a in q); H = z + 16 + (34 if wd else 0); s = ''
    for i, (d, *a) in enumerate(q):
        x, y = 4 + i % per * w, 4 + i // per * H; u = x + (w - z) / 2; m = a[1] if len(a) > 1 else ''
        if m == 'o': s += rect(u - 6, y - 1, z + 12, z + 10, '#FFF1C9', 5, 16, BLUE)
        s += at(u, y + 4, FLAT.get(d) or (sol(d) if d in F3 else d), z / 100) + (tx(x + w / 2, y + z + 34, a[0], 23, INK) if a and a[0] else '')
        if m == 'x': s += cross(u + z * .2, y + 4 + z * .2, z * .6)
    return SV(per * w + 8, ((len(q) - 1) // per + 1) * H + 6, s)
def roll(d='sphere', w='rolls'):
    """A shape that rolls down a ramp."""
    s = path('M10 80L200 158H10Z', '#D9C4A1') + ln(200, 158, 262, 158, INK, 3) + f"<g transform='translate(48 14) rotate(22) scale(.76)'>{sol(d) if d in F3 else d}</g>" + path('M130 58Q176 66 196 104', 'none', 5, RED) + path('M202 118L186 104L206 98Z', RED, 1, RED)
    return SV(268, 194, s + tx(130, 188, w, 26, INK))
def stack(*q, x=0, w=''):
    """Shapes on top of each other, from the bottom up. x = 1 a red cross next to them."""
    z = 74; st = dict(cube=.6, cylinder=.68, sphere=.84, cone=.86, prism=.36); n = len(q); y = 0; pos = []
    for d in q: pos.append(y); y += st[d] * z
    H = y + z * .5; s = ''.join(at(60, H - p - z * {'sphere': .92, 'cone': .93, 'cylinder': .93, 'prism': .88}.get(d, .92), sol(d), z / 100) for d, p in zip(q, pos))
    return SV(196, H + 40, s + ln(20, H + 2, 176, H + 2) + (cross(148, H / 2 - 14, 32) if x else '') + (tx(98, H + 34, w, 25, INK) if w else ''))
def prints(d, f, w=('', '')):
    """A 3-D shape and the print it makes."""
    s = at(4, 4, sol(d), 1.1) + path('M126 56H156M146 44L160 56L146 68', 'none', 5, RED) + rect(172, 4, 112, 112, '#fff', 2.4, 10, GRAY) + at(178, 10, FLAT[f])
    return SV(290, 156 if w[0] else 122, s + (tx(59, 146, w[0], 24, INK) + tx(228, 146, w[1], 24, INK) if w[0] else ''))


def fab(*i, ring='', z=92, words=1):
    """The fabrics of the exit slide: A lines, B star and moon, C spots."""
    o = ''
    for j, c in enumerate(i):
        s = rect(2, 2, 96, 96, '#FFF7E0', 3, 8)
        if c == 'A': s += ln(12, 20, 88, 28, '#E56A9B', 8) + path('M12 44Q50 30 88 50', 'none', 4, '#E56A9B') + path('M12 68Q40 50 88 64', 'none', 4, '#2E9C86') + path('M12 88Q50 74 88 86', 'none', 4, '#3B4AA0')
        elif c == 'B': s += ''.join(at(9 + u * 29, 9 + v * 29, item('*' if (u + v) % 2 == 0 else 'm'), .62) for v in range(3) for u in range(3))
        else: s += ''.join(circ(x, y, r, f, 1.4) for x, y, r, f in ((28, 22, 13, '#5B8FD0'), (20, 36, 9, '#DB4A4A'), (74, 28, 6, '#6DB56F'), (52, 34, 7, '#6DB56F'), (78, 62, 11, '#DB4A4A'), (58, 58, 13, '#9B72CF'), (30, 66, 6, '#DB4A4A'), (46, 80, 12, '#6DB56F'), (74, 84, 7, '#6DB56F')))
        x = 8 + j * (z + 22); o += at(x, 8, s, z / 100) + (tx(x + z / 2, z + 40, c, 26, INK) if words else '')
        if c == ring: o += rect(x - 5, 3, z + 10, z + 10, 'none', 5, 16, BLUE)
    return SV(len(i) * (z + 22) - 6, z + (50 if words else 18), o)
def frames(*f, words=()):
    """2 ten frames side by side."""
    s = ''; c = 30
    for i, q in enumerate(f):
        q = q.ljust(10, '.'); x0 = 4 + i * (5 * c + 16)
        for j in range(10): x, y = x0 + j % 5 * c, 4 + j // 5 * c; s += rect(x, y, c, c, '#fff', 2) + (at(x + 3, y + 3, item(q[j]), .6) if q[j] != '.' else '')
        if words: s += tx(x0 + 2.5 * c, 2 * c + 36, words[i], 28)
    return SV(len(f) * (5 * c + 16) - 8, 2 * c + (46 if words else 8), s)


# ================================================================ mass and capacity
D['pk-compare-mass-spring'] = [Q('The brick is heavier than the ball', 'the brick', [
    W('Circled the ball', 'Thinks high means heavy', 'Picked the high side. The heavy side goes **down**.', 'The heavy side goes down.', [
        S('Start with nothing', scale('', ''), '“It is flat. Nothing is heavy.”'), S('Put the brick on', scale(BRICK, '', 'l'), '“The brick goes **down**. It is heavy.”'),
        S('Put the ball on', scale(BRICK, BALL, 'l', ('down', 'up')), '“The **brick** is down. It is heavier.”')], ('Put a book and a crayon on the scale. Which is heavier?', 'the book', 'the crayon'), use=SCALE + ', a brick, a ball'),
    W('Said the same', 'Did not look at the 2 sides', 'The same means the scale is flat. Here 1 side is down.', 'Flat is the same. Not flat is different.', [
        S('Show the same', scale(cubes(2), cubes(2), '', ('2', '2'), INK), '“Flat. This is **the same**.”'), S('Look at our scale', scale(BRICK, BALL, 'l'), '“Is it flat? **No**.”'),
        S('Point to the low side', scale(BRICK, BALL, 'l', ('heavier', '')), '“The **brick** is down. It is heavier.”')], ('Put 5 cubes on 1 side, 1 cube on the other. The same?', 'No, 5 is heavier', 'The same'), show=2, use=SCALE + ' and cubes')])]

D['pk-find-a-balance'] = [Q('The plum is as heavy as 3 cubes', '3', [
    W('Said 4', 'Counted a cube twice', 'Touched 1 cube two times. Said 4 numbers for 3 cubes.', '1 touch, 1 number.', [
        S('Look at the cubes', scale(PLUM, cubes(3)), '“The scale is flat. How many cubes?”'), S('Take the cubes off. Count.', P('RRR', 1), '“1, 2, 3. I move each cube.”'),
        S('Say how many', scale(PLUM, cubes(3, 1), '', ('plum', '3'), BLUE), '“The plum is **3** cubes.”')], ('Make a tower of 5 cubes. How many cubes?', '5', '6'), use=SCALE + ' and cubes'),
    W('Said 2', 'Missed 1 cube', 'Did not touch every cube. 1 cube got no number.', 'Touch every cube.', [
        S('Touch the bottom cube', towers((3, '', 'r')), '“Start here. Go up.”'), S('Touch every cube', towers((3, '3', 'r'), num=1), '“1, 2, **3**. No cube is left.”'),
        S('Point to the number', scale(PLUM, cubes(3, 1), '', ('plum', '3'), BLUE), '“The plum is **3** cubes.”')], ('Make a tower of 4 cubes. How many cubes?', '4', '3'), use=SCALE + ' and cubes')])]

D['pk-explore-capacity'] = [Q('The cup holds about 4 stones', '3 or 4 stones', [
    W('Stopped at 2 stones', 'Did not fill the cup', 'Put in 2 stones and said full. There is room at the top.', 'Full: no room at the top.', [
        S('Look at the top', mug(2, top=1), '“Is there room? **Yes**.”'), S('Put in 1 more. And 1 more.', side((mug(3, '3'),), (mug(4, '4'),), gap=8), '“More room? Put 1 more in.”'),
        S('Count the stones', mug(4, 'full: 4', top=1), '“No room. It is full. **4** stones.”')], ('Fill a small box with cubes. Stop when it is full.', 'No room at the top', 'Stops too soon'), use='a cup and stones')], short='Fill the cup'),
    Q('The bowl holds more than the cup', 'the bowl', [
    W('Circled the cup', 'Thinks full means more', 'The cup is full, so it looks like more. But the bowl has more room.', 'Pour the cup into the bowl.', [
        S('Fill the cup', mug(4, '4 stones'), '“The cup is full.”'), S('Pour it into the bowl', bowl(4, '4 stones'), '“Is the bowl full? **No**. It has more room.”'),
        S('Fill the bowl', side((mug(4, '4'),), (bowl(8, '8'),), gap=6), '“The **bowl** holds more.”')], ('Show a full cup and a big empty box. Which holds more?', 'the box', 'the cup'), use='a cup, a bowl and stones')], short='Which holds more')]

D['pk-compare-capacity-spring'] = [Q('The pitcher holds the most: 4 cups', 'the pitcher', [
    W('Picked the bottle', 'Counted a cup twice', 'Said 4 cups for the bottle. It has only 3 cups.', '1 touch, 1 number.', [
        S('Count the bottle', pots(num=1, only=[2], words=['3']), '“1, 2, **3**. 3 cups.”'), S('Count the pitcher', pots(num=1, only=[2, 1], words=['3', '4']), '“1, 2, 3, **4**. 4 cups.”'),
        S('Find the most', pots(num=1, ring=1, words=['2', '4', '3']), '“4 is the most. The **pitcher**.”')], ('Put 3 cups next to a jar. How many cups?', '3', '4'), use='small cups'),
    W('Picked the glass', 'Mixed up most and least', 'The glass holds 2 cups. That is the least, not the most.', 'The most: the biggest number.', [
        S('Show a lot with your arms', towers((2, '2'), (4, '4', 'y'), (3, '3')), '“**The most** is the tall tower.”'), S('Count the cups', pots(num=1, words=['2', '4', '3']), '“2 cups. 4 cups. 3 cups.”'),
        S('Circle the most', pots(ring=1, words=['2', '4', '3']), '“4 is the most. The **pitcher**.”')], ('A pot fills 5 cups. A bowl fills 2. Which holds the most?', 'the pot', 'the bowl'), use='small cups and cubes')])]

# ================================================================ 6, 7 and 8
D['pk-find-6-7-and-8'] = [Q('There are 6 dots', '6', [
    W('Pointed to 7', 'Lost the start', 'Went around the ring and counted the first dot again.', 'Put a finger on the first dot.', [
        S('Hold the first dot', plate('6o', start=1), '“Start **here**. My finger stays.”'), S('Count around', plate('6o', num=1, start=1), '“1, 2, 3, 4, 5, 6. **Stop** at my finger.”'),
        S('Check in a line', P('kkkkkk', 1), '“The last number is **6**.”')], ('Put 7 cubes in a ring. How many?', '7', '8'), use='a plate and counters'),
    W('Pointed to 8', 'Mixed up 6 and 8', 'Counted 6, but the cards 6 and 8 look almost the same.', '6 has 1 loop. 8 has 2 loops.', [
        S('Look at 6 and 8', side((SV(90, 172, tx(45, 158, 6, 130, INK)), '1 loop'), (SV(90, 172, tx(45, 158, 8, 130, INK)), '2 loops')), '“6 has 1 loop. 8 has 2.”'),
        S('Show 6 and 8', towers((6, '6', 'y'), (8, '8')), '“8 is more than 6.”'),
        S('Find 6', side((plate('6o', num=1),), ('→',), (SV(70, 100, rect(3, 3, 64, 90, '#FCE4EE', 3, 10) + tx(35, 68, 6, 54, INK)),), gap=10, H=128), '“6 dots. This is **6**.”')],
      ('Show 8 cubes. Show cards 6, 7, 8. Which number?', '8', '6'), show=0, use='number cards and cubes')])]

D['pk-represent-6-7-and-8'] = [Q('7 counters: 5 on top, 2 below', '7', [
    W('Left gaps', 'Put them anywhere', 'There can be 7, but we cannot see it fast.', 'Fill the top row first.', [
        S('Look at the gaps', TF('r.rr.rr.rr'), '“How many? It is hard to see.”'), S('Fill the top row', TF('rrrrr'), '“No gaps. This is **5**.”'),
        S('Put 2 below', TF('rrrrryy'), '“5 and 2. That is **7**.”')], ('Put 8 counters on a ten frame.', '5 on top, 3 below', '8 with gaps'), use=FRAME),
    W('Drew 5', 'Stopped after the top row', 'Filled the top row and stopped. 7 is 5 and 2 more.', 'After 5, go on: 6, 7.', [
        S('Count the top row', TF('rrrrr', n=1), '“1, 2, 3, 4, **5**. I need 7.”'), S('Go on below', TF('rrrrryy', n=(5, 6)), '“5 ... 6, **7**. Stop.”'),
        S('Check with the plate', side((plate([(-.35, -.55), (.35, -.55), (-.7, 0), (0, 0), (.7, 0), (-.35, .55), (.35, .55)], num=1),), (TF('rrrrryy'),), gap=16), '“7 dots. **7** counters.”')], ('Put 6 counters on a ten frame.', '6', '5'), use=FRAME),
    W('Drew 10', 'Filled every box', 'Put a counter in every box. We need only 7.', 'Count and stop at 7.', [
        S('Show 7 fingers', side((hand(5, num=1),), (hand(2, num=6),), gap=14), '“How many? **7**.”'), S('Count and stop', TF('rrrrryy', n=1), '“1, 2, 3, 4, 5, 6, **7**. Stop!”'),
        S('Look at the empty boxes', TF('rrrrryy'), '“**7** counters. These boxes stay empty.”')], ('Put 9 counters on a ten frame.', '9', '10'), use=FRAME)])]

D['pk-composition-of-6-7-and-8'] = [Q('6 is 4 and 2', '2', [
    W('Said 6', 'Said the whole', '6 is all the spots, on both wings. We want only the other wing.', '6 is all. Count on from 4.', [
        S('Look at 1 wing', bug(4, 0, words=('4', '?')), '“4 spots here. 6 in all.”'), S('Put spots until 6', bug(4, 2, num=1), '“4 ... 5, **6**. Stop.”'),
        S('Look at the other wing', bug(4, 2, new=1, words=('4', '2')), '“4 here and **2** here.”')], ('Hold 5 cubes. Show 3, hide 2. How many are hidden?', '2', '5'), use='a paper ladybug and counters'),
    W('Said 4', 'Made the wings the same', 'Put 4 on the other wing too. 4 and 4 is 8. We need 6.', 'Stop when you have 6.', [
        S('Take 6 counters', P('rrrrrr', 1), '“These are all my spots: **6**.”'), S('Put 4 on this wing', P('rrrr yy', ring=[(0, 3)]), '“4 go here. What is left?”'),
        S('Put the rest on the other wing', bug(4, 2, new=1, words=('4', '2')), '“**2** go here.”')], ('Hold 7 cubes. Show 5, hide 2. How many are hidden?', '2', '5'), use='a paper ladybug and 6 counters')])]

# ================================================================ pairs, doubles, 2 groups
D['pk-make-pairs-odd-and-even'] = [Q('6 is even', 'even', [
    W('Said odd', 'Did not make pairs', 'Guessed. We cannot know before we make pairs.', 'Pairs first. Then say it.', [
        S('Put out 6 cubes', P('RRRRRR'), '“Odd or even? Let us **make pairs**.”'), S('Make pairs', pairs(6, sq=1, num=1), '“2 and 2 and 2. **3** pairs.”'),
        S('Look for 1 left over', pairs(6, sq=1), '“No one is alone. 6 is **even**.”')], ('Put out 8 cubes. Odd or even?', 'even', 'odd'), use=CUBES),
    W('Left 2 cubes alone', 'Made pairs in each row', 'Made a pair on top and a pair below. 2 cubes were left. They can be a pair too.', 'The 2 left over are a pair.', [
        S('Look at the pairs', P('RRR|RRR', ring=[(0, 1), (3, 4)]), '“2 pairs. Who is alone?”'), S('Put the 2 cubes together', P('RR RR|RR', ring=[(0, 1), (2, 3, RED), (4, 5)]), '“Now they have a **partner**.”'),
        S('Look again', pairs(6, sq=1), '“Everyone has a partner. 6 is **even**.”')], ('Put out 2 rows of 5 cubes. Odd or even?', 'even', 'odd'), use=CUBES)])]

D['pk-double-to-8-find-a-double'] = [Q('3 and 3 is a double', '3 and 3', [
    W('Pointed to 2 and 4', 'Not the same on 2 sides', '2 and 4 make 6 too. But a double has the same on each side.', 'A double: the same 2 times.', [
        S('Look at the 2 sides', domino(2, 4), '“2 here. 4 here. The same? **No**.”'), S('Look at the other domino', domino(3, 3), '“3 here. 3 here. The same? **Yes**.”'),
        S('Match with cubes', towers((3, '3', 'r'), (3, '3', 'r')), '“**3 and 3** is a double.”')], ('Show dominoes 4 and 4, 3 and 5. Which is the double?', '4 and 4', '3 and 5'), use='dominoes and cubes'),
    W('Pointed to both', 'Both have 6 dots', 'Each domino has 6 dots in all. That does not make it a double.', 'Look at the sides, not at all the dots.', [
        S('Count all the dots', over(domino(3, 3, 0, num=1), domino(2, 4, 0, num=1)), '“6 dots. 6 dots. But look at the **sides**.”'), S('Make 2 and 4', towers((2, '2'), (4, '4')), '“Not the same. **Not** a double.”'),
        S('Make 3 and 3', towers((3, '3', 'r'), (3, '3', 'r')), '“The same! **3 and 3** is the double.”')], ('Show dominoes 2 and 2, 1 and 3. Which is the double?', '2 and 2', 'both'), use='dominoes and cubes')])]

D['pk-double-to-8-make-a-double'] = [Q('Double 4 is 8', '8', [
    W('Said 5', 'Put only 1 more', 'Added 1 counter. 4 and 1 is 5. Double means 4 again.', 'Double: the same again.', [
        S('Show 4', TF('rrrr'), '“How many? **4**.”'), S('Put 4 again', TF('rrrr.yyyy'), '“1 under each one. **The same again**.”'),
        S('Count all', TF('rrrr.yyyy', n=1), '“4 and 4. Double 4 is **8**.”')], ('Put 3 counters. Make the double. How many?', '6', '4'), use=FRAME),
    W('Said 4', 'Counted only the top row', 'Made the double but counted 1 row. Count both rows.', 'Count both rows.', [
        S('Count the top row', TF('rrrr.yyyy', n=1, w={4: ' ', 5: ' ', 6: ' ', 7: ' '}), '“1, 2, 3, 4. Do not stop.”'), S('Count on', TF('rrrr.yyyy', n=(4, 5)), '“4 ... 5, 6, 7, **8**.”'),
        S('Show 2 hands', side((hand(4, '4'),), (hand(4, '4'),)), '“4 and 4. Double 4 is **8**.”')], ('Put 2 counters. Make the double. How many?', '4', '2'), use=FRAME),
    W('Said 10', 'Filled every box', 'Put counters in all the boxes. Stop when the 2 rows match.', '1 under each red one. Stop.', [
        S('Point to each red one', TF('rrrr'), '“1 goes under this one. And this one.”'), S('Match 1 to 1', pairs(8, 'ry'), '“Each one has a partner. **Stop**.”'),
        S('Count all', TF('rrrr.yyyy', n=1), '“Double 4 is **8**.”')], ('Put 1 on a ten frame. Make the double. How many?', '2', '10'), use=FRAME)])]

D['pk-combine-2-groups'] = [Q('2 and 5 make 7', '7', [
    W('Said 5', 'Said the bigger group', '5 is only the yellow ones. In all means every one.', 'In all: every one.', [
        S('Show the 2 groups', side((P('rr', cap='2', z=30),), (P('yyyyy', cap='5', z=30),), gap=10), '“2 here. 5 here.”'), S('Push them together', P('rr yyyyy', ring=[(0, 6)]), '“Now it is **1** group.”'),
        S('Count all', P('rryyyyy', 1), '“1, 2 ... 3, 4, 5, 6, **7**. 7 in all.”')], ('Put 3 cubes here, 4 there. How many in all?', '7', '4'), use=COUNT),
    W('Said 6', 'Said 2 again', 'Counted 1, 2. Then said 2 again for the first yellow one.', 'After 2 comes 3.', [
        S('Count the red ones', P('rr yyyyy', w={0: '1', 1: '2'}), '“1, **2**. What is next?”'), S('Touch the first yellow one', P('rr yyyyy', w={0: '1', 1: '2', 2: '3'}, hi=(2, 3)), '“It is **3**.”'),
        S('Go on to the end', P('rr yyyyy', 1), '“3, 4, 5, 6, **7**. 7 in all.”')], ('Put 2 cubes here, 6 there. How many in all?', '8', '7'), use=COUNT),
    W('Said 8', 'Counted one twice', 'Touched 1 counter two times. There are 7, not 8.', 'Move each one when you count.', [
        S('Put them in a line', P('rryyyyy'), '“I start **here**.”'), S('Move 1, say 1 number', over(P('yyyy', cap='next'), P('rry', 1)), '“1, 2, 3. These are done.”'),
        S('Count to the end', P('rryyyyy', 1), '“The last number is **7**. 7 in all.”')], ('Put 3 cubes here, 3 there. How many in all?', '6', '7'), use=COUNT)])]

D['pk-conceptual-subitising'] = [Q('6 and 1. The whole is 7.', '6 and 1. 7 in all', [
    W('Counted every dot', 'Did not look for parts', '7 is right. But we want to **see** 6 and 1.', 'Look. Say the parts. Do not count.', [
        S('Show it, then hide it', plate(6, r=66), '“What did you see? **6**.”'), S('Show 6 and 1', side((plate(6, w='6'),), (plate(1, w='1'),), gap=14), '“6 here. **1** here.”'),
        S('Say the whole', side((plate(6, w='6'),), (plate(1, w='1'),), (num(7),), gap=10), '“**6 and 1**. The whole is **7**.”')], ('Show 5 fingers and 2 fingers, fast.', '5 and 2', 'Counts 1 to 7'), use='dot cards'),
    W('Said 6', 'Left out the part of 1', 'Saw the big part only. The 1 dot is a part too.', 'Look for the other part.', [
        S('Look at the big part', plate(6, w='6'), '“This is **6**. Is there more?”'), S('Look at the small part', side((plate(6, w='6'),), (plate(1, w='1'),), gap=14), '“Yes! **1** more.”'),
        S('Put them together', P('kkkkkk k', 1), '“**6 and 1**. The whole is **7**.”')], ('Show 5 cubes here and 1 there. What is the whole?', '6', '5'), use='dot cards')], short='Say the parts'),
    Q('7 is 4 and 3 too', '4 and 3', [
    W('Showed 1 and 6', 'Same parts, turned around', '1 and 6 are the same 2 parts. We want new parts.', 'Move 1 more counter over.', [
        S('Look at 6 and 1', P('rrrrrr y'), '“6 and 1. 1 and 6. The same parts.”'), S('Move some counters', P('rrrrr yy'), '“Now 5 and 2. **New** parts!”'),
        S('Move 1 more', P('rrrr yyy'), '“**4 and 3**. The whole is still 7.”')], ('Show 8 cubes as 6 and 2. Show 8 a new way.', '5 and 3', '2 and 6'), use=COUNT)], short='A different way')]

# ================================================================ length, height, time
D['pk-explore-length'] = [Q('The scarf is long. The clip is short.', 'the scarf is long', [
    W('Swapped long and short', 'Mixed up the 2 words', 'Said the clip is long and the scarf is short.', 'Long: arms wide. Short: hands close.', [
        S('Show long with your arms', lay(SCARF(300), words=['long']), '“**Long**! Arms wide.”'), S('Show short with your hands', lay(CLIP, words=['short']), '“**Short**! Hands close.”'),
        S('Put them together', lay(SCARF(300), CLIP, words=['long', 'short']), '“The **scarf** is long. The clip is short.”')], ('Show a ruler and a crayon. Which one is long?', 'the ruler', 'the crayon'), show=2, use='a scarf and a clip'),
    W('Said both are long', 'Knows only 1 word', 'Called everything long. The clip is **short**.', 'Say the 2 words: long, short.', [
        S('Go from end to end', lay(SCARF(300), ends=(4, 296)), '“My finger goes and goes. **Long**.”'), S('Do the same with the clip', lay(CLIP, ends=(3, 63)), '“My finger stops soon. **Short**.”'),
        S('Say the 2 words', lay(SCARF(300), CLIP, words=['long', 'short']), '“The **scarf** is long. The clip is short.”')], ('Show a belt and a key. Is the key long?', 'No, it is short', 'Yes, long'), use='a scarf and a clip')])]

D['pk-compare-length'] = [Q('The ribbon is longer than the pencil', 'the ribbon', [
    W('Circled the pencil', 'Picked the one on top', 'The pencil is on top. That does not make it longer.', 'Look at the ends, not at the top.', [
        S('Look at the start', lay(PENCIL(200), RIBBON(300), start=1), '“They start at **the same line**.”'), S('Find the ends', lay(PENCIL(200), RIBBON(300), ends=(200, 300)), '“The pencil stops here. The ribbon goes **on**.”'),
        S('Put the ribbon on top', lay(RIBBON(300), PENCIL(200), ring=0), '“The **ribbon** is longer. Up or down is the same.”')], ('Put a crayon over a ruler. Which one is longer?', 'the ruler', 'the crayon'), use='a pencil and a ribbon'),
    W('Said the same', 'Looked only at the start', 'They start at the same line. But they do not stop at the same line.', 'Look at the other end too.', [
        S('Look at this end', lay(PENCIL(200), RIBBON(300), start=1), '“The same **here**.”'), S('Look at the other end', lay(PENCIL(200), RIBBON(300), ends=(200, 300)), '“The same here? **No**.”'),
        S('Circle the longer one', lay(PENCIL(200), RIBBON(300), ring=1), '“The **ribbon** goes on. It is longer.”')], ('Start a spoon and a ruler at 1 line. The same?', 'No, ruler is longer', 'The same'), use='a pencil and a ribbon')])]

D['pk-explore-height'] = [Q('The green tower is tall', 'the green tower', [
    W('Swapped tall and short', 'Mixed up the 2 words', 'Said the yellow tower is tall and the green one is short.', 'Tall: reach up. Short: go down low.', [
        S('Reach up', tow(('tall', ''), n=(5, 0)), '“**Tall**! Reach up high.”'), S('Go down low', tow(('', 'short'), n=(0, 1)), '“**Short**! Go down low.”'),
        S('Point to the tall one', tow(('tall', 'short'), ring=0), '“The **green** tower is tall.”')], ('Build 6 cubes up and 2 cubes up. Which is tall?', 'the 6 cubes', 'the 2 cubes'), show=2, use=CUBES),
    W('Said it is long', 'Used the word for lying down', 'Long is from end to end. For how high it stands, we say **tall**.', 'It stands up: we say tall.', [
        S('Lay the tower down', P('GGGGG', cap='long'), '“It lies down. It is **long**.”'), S('Stand it up', tow(('tall', ''), n=(5, 0), arrow=1), '“It stands up. It is **tall**.”'),
        S('Look at the 2 towers', tow(('tall', 'short'), arrow=1), '“The **green** tower is tall.”')], ('Stand a broom up. What is the word?', 'tall', 'long'), use=CUBES)])]

D['pk-compare-height'] = [Q('The girl is taller than the boy', 'The girl is taller', [
    W('Said only taller', 'Did not say who', 'Taller is right. But who is taller? Say the name.', 'Point. Then say who.', [
        S('Ask who', pair(), '“Taller! **Who** is taller?”'), S('Look at the heads', pair(('', ''), line=1), '“This head is higher. Who is it? **The girl**.”'),
        S('Say all of it', pair(('the boy', 'the girl'), ring=1), '“**The girl is taller** than the boy.”')], ('Stand next to a student. Who is taller?', 'The teacher is taller', 'Taller'), show=2, use='2 students'),
    W('Picked the boy', 'Mixed up taller and shorter', 'The boy is shorter. The girl is higher at the top.', 'Same floor. Who is higher?', [
        S('Look at the feet', pair(('the boy', 'the girl')), '“They stand on the same floor.”'), S('Look at the heads', pair(('lower', 'higher'), line=1), '“This head is low. This head is **high**.”'),
        S('Point to the taller one', pair(('shorter', 'taller'), ring=1), '“**The girl is taller**.”')], ('Put a bottle next to a cup. Which is taller?', 'the bottle', 'the cup'), use='2 students')])]

D['pk-talk-about-time'] = [Q('Today is Wednesday. Yesterday: Tuesday', 'Tuesday', [
    W('Circled Thursday', 'Mixed up with tomorrow', 'Thursday is tomorrow, the day after today. Yesterday is the day before.', 'Yesterday: 1 day back.', [
        S('Point to today', week(2, 4, 3, [(3, 'today')]), '“**Today** is Wednesday.”'), S('Go 1 day back', week(2, 4, 3, [(2, 'yesterday'), (3, 'today')], jump=(3, 2)), '“**Yesterday** is before today.”'),
        S('Look at the 3 days', week(2, 4, 3, [(2, 'yesterday'), (3, 'today'), (4, 'tomorrow')], ring=2), '“Yesterday was **Tuesday**.”')], ('Today is Monday. Which day was yesterday?', 'Sunday', 'Tuesday'), use='day cards'),
    W('Circled Wednesday', 'Circled today', 'Wednesday is today. It is the yellow day. Yesterday is over.', 'Today is now. Yesterday is over.', [
        S('Point to now', week(1, 4, 3), '“The yellow day is **today**.”'), S('Step back 1 day', week(1, 4, 3, jump=(3, 2)), '“Yesterday we slept. Then came today.”'),
        S('Circle yesterday', week(1, 4, 3, ring=2), '“Yesterday was **Tuesday**.”')], ('Today is Friday. Which day was yesterday?', 'Thursday', 'Friday'), use='day cards')])]

D['pk-order-and-sequence-time'] = [Q('First bread, then cheese, finally the sandwich', 'bread, cheese, sandwich', [
    W('Kept the mixed order', 'Did not move the pictures', 'Said the pictures as they are: sandwich, bread, cheese.', 'What do we do first?', [
        S('Ask what is first', food('sbc', words=()), '“Can we eat it **first**? No.”'), S('Find the first picture', food('b??'), '“**First** we take the bread.”'),
        S('Put in the others', food('bcs'), '“**First** bread, **then** cheese, **finally** the sandwich.”')], ('Act: shoe, bare foot, sock. What is the order?', 'foot, sock, shoe', 'shoe, foot, sock'), use='bread and cheese, or the pictures'),
    W('Put the cheese first', 'Swapped the first 2', 'The cheese is **on** the bread. So the bread comes before it.', 'The bread is there before the cheese.', [
        S('Look at the cheese picture', food('c', words=('cheese',)), '“What is under the cheese? **Bread**.”'), S('Put the bread first', food('bc', words=('First', 'Then')), '“**First** the bread. **Then** the cheese.”'),
        S('Put the sandwich last', food('bcs'), '“First bread, then cheese, **finally** the sandwich.”')], ('Act: put on a sock and a shoe. Which is first?', 'the sock', 'the shoe'), use='bread and cheese, or the pictures'),
    W('Went from end to start', 'Told it backward', 'Said sandwich, cheese, bread. The sandwich is the end.', 'Start with the bread.', [
        S('Find the end', food('s', words=('Finally',)), '“We are done! This is **finally**.”'), S('Find the start', food('b?s'), '“What do we need **first**? Bread.”'),
        S('Do it for real', food('bcs'), '“First bread, then cheese, **finally** the sandwich.”')], ('Draw a seed, a small plant, a flower. Say the order.', 'seed, plant, flower', 'flower, plant, seed'), use='bread and cheese, or the pictures')])]

# ================================================================ 9 and 10
S9 = 'sssss|ssss'
D['pk-find-9-and-10'] = [Q('There are 9 strawberries', '9', [
    W('Said 10', 'Counted one twice', 'Touched 1 strawberry two times. There are only 9.', '1 touch, 1 number.', [
        S('Count the top row', P(S9, n=1, w={5: ' ', 6: ' ', 7: ' ', 8: ' '}), '“1, 2, 3, 4, **5**.”'), S('Go on below', P(S9, n=(5, 6)), '“6, 7, 8, **9**. Stop. No more.”'),
        S('Put them on a ten frame', TF('sssssssss'), '“1 box is empty. **9**, not 10.”')], ('Put out 8 cubes. How many?', '8', '9'), use='counters and a ten frame'),
    W('Said 8', 'Missed 1 strawberry', 'Did not touch every strawberry. 1 got no number.', 'Touch every one.', [
        S('Look at the 2 rows', P(S9), '“Start here. Go to the end.”'), S('Touch every one', P(S9, 1), '“1, 2, 3, 4, 5, 6, 7, 8, **9**.”'),
        S('Show 9 fingers', side((hand(5, '5'),), (hand(4, '4'),)), '“5 and 4. **9**.”')], ('Put out 10 cubes. How many?', '10', '9'), use=COUNT)], short='Count'),
    Q('The full ten frame shows 10', 'the full ten frame', [
    W('Picked the hands', 'Did not count the fingers', '2 hands can show 10. But here only 3 fingers are up on 1 hand.', 'Count the fingers that are up.', [
        S('Count the fingers', side((hand(5, num=1),), (hand(3, num=6),), gap=14), '“1 to 5 ... 6, 7, **8**. Not 10.”'), S('Look at the ten frame', TF('rrrrrrrrrr'), '“No empty box. It is **full**.”'),
        S('Count to 10', TF('rrrrrrrrrr', n=1), '“The full ten frame shows **10**.”')], ('Show 5 and 4 fingers. Is it 10?', 'No, 9', 'Yes, 10'), use='fingers and a ten frame')], short='Find 10')]

CS = lambda **k: P('ssssss..|oooooooo', **k)
D['pk-compare-numbers-to-10'] = [Q('8 cookies is more than 6 strawberries', '8 cookies', [
    W('Picked 6 strawberries', 'Mixed up more and fewer', '6 is fewer than 8. More means the bigger number.', 'More: some are left over.', [
        S('Put them in 2 rows', CS(), '“Strawberries on top. Cookies below.”'), S('Match them 1 to 1', CS(hi=(12, 14)), '“These 2 cookies have no partner.”'),
        S('Count both rows', CS(n=1, w={i: i - 5 for i in range(6, 14)}), '“6 and 8. **8 cookies** is more.”')], ('Put out 5 cups and 7 spoons. Which is more?', 'the spoons', 'the cups'), use=COUNT)], short='Which is more'),
    Q('5 stars and 5 stars: the same', 'the same', [
    W('Said different', 'Did not match them', 'Looked at 2 rows and guessed. Match top to bottom.', '1 on top, 1 below. Any left?', [
        S('Look at the 2 rows', P('*****|*****'), '“Same or different? Let us match.”'), S('Match top to bottom', pairs(10, '*'), '“1 and 1. 1 and 1. No one is left.”'),
        S('Count both rows', P('*****|*****', n=1, w={i: i - 4 for i in range(5, 10)}), '“5 and 5. They are **the same**.”')], ('Put 4 red cubes over 4 blue cubes. Same?', 'the same', 'different'), use=COUNT),
    W('Said 1 row is more', 'Looked at the spaces', 'A row that is spread out looks like more. Count, do not guess.', 'Match, do not guess.', [
        S('Spread out 1 row', P('*****|*.*.*.*.*'), '“It looks like more. Is it?”'), S('Push it together', P('*****|*****'), '“Now match them. No one is left.”'),
        S('Say how many', P('*****|*****', lab=['5', '5']), '“5 and 5. They are **the same**.”')], ('6 cubes close, 6 cubes spread out. Same?', 'the same', 'the long row is more'), use=COUNT)], short='The stars')]

D['pk-represent-9-and-10'] = [Q('9 counters: 5 and 4', '9', [
    W('Drew 10', 'Filled every box', 'Put a counter in all the boxes. That is 10.', '9: 1 box stays empty.', [
        S('Fill the frame', TF('rrrrrrrrrr'), '“Full! This is **10**.”'), S('Take 1 off', TF('rrrrrrrrr', hi=None), '“1 less. Now it is **9**.”'),
        S('Count them', TF('rrrrrrrrr', n=1), '“**9** counters. 1 box is empty.”')], ('Put 8 counters on a ten frame.', '8', '10'), use=FRAME),
    W('Drew 8', 'Skipped a number', 'Counted 1, 2, 3, 4, 5, 7, 8, 9. The 6 is missing.', 'After 5 comes 6.', [
        S('Fill the top row', TF('rrrrr', n=1), '“1, 2, 3, 4, **5**. What is next?”'), S('Say 6', TF('rrrrry', n=(5, 6)), '“After 5 comes **6**.”'),
        S('Go on to 9', TF('rrrrryyyy', n=(5, 6)), '“6, 7, 8, **9**. Stop.”')], ('Put 7 counters on a ten frame.', '7', '6'), use=FRAME),
    W('Drew 5', 'Stopped after the top row', 'Filled the top row and stopped. 9 is 5 and 4 more.', 'After 5, go on below.', [
        S('Show 9 fingers', side((hand(5, '5'),), (hand(4, '4'),)), '“1 hand is not all. 5 and **4**.”'), S('Fill the top row', TF('rrrrr'), '“This is 5. I need 9.”'),
        S('Put 4 below', TF('rrrrryyyy'), '“5 and 4. That is **9**.”')], ('Put 6 counters on a ten frame.', '6', '5'), show=2, use=FRAME)])]

E6, E2 = plate(6, w='6'), plate(2, w='2')
P62 = [(-.68, -.42), (-.26, -.42), (-.68, 0), (-.26, 0), (-.68, .42), (-.26, .42), (.3, 0), (.72, 0)]
D['pk-conceptual-subitising-to-10'] = [Q('I see 6 and 2. There are 8.', '6 and 2. 8 in all', [
    W('Counted every dot', 'Did not look for parts', '8 is right. But we want to **see** 6 and 2.', 'Look. Say the parts.', [
        S('Show it, then hide it', plate(P62, r=70), '“What did you see?”'), S('Look at the 2 parts', plate(P62, r=70, ring=[(-.47, 0, 28, 41), (.51, 0, 28, 17)]), '“**6** here. **2** here.”'),
        S('Say the whole', side((E6,), (E2,), (num(8),), gap=10), '“I see **6 and 2**. There are **8**.”')], ('Show 5 fingers and 1 finger, fast.', '5 and 1', 'Counts 1 to 6'), use='dot cards'),
    W('Said 7', 'Said 6 two times', 'Saw 6. Then said 6, 7 for the 2 other dots.', 'After 6 comes 7.', [
        S('Say the big part', E6, '“This is **6**. I do not count it.”'), S('Go on from 6', P('kkkkkk kk', n=(6, 7), hi=(6, 8)), '“6 ... 7, **8**.”'),
        S('Say the parts', side((E6,), (E2,), (num(8),), gap=10), '“**6 and 2**. There are **8**.”')], ('Show 5 cubes here, 3 there. How many?', '8', '7'), use='dot cards and counters')], short='The plate'),
    Q('10 is 9 and 1', '9 and 1', [
    W('Colored 5 and 4', 'Left 1 box white', '5 and 4 is 9. 1 box has no color.', '10: the frame is full.', [
        S('Look for a white box', TF('rrrrrbbbb'), '“Is it full? **No**. 1 box is white.”'), S('Color the last box', TF('rrrrrbbbbb'), '“Now it is full: **10**.”'),
        S('Try 2 other parts', TF('rrrrrrrrrb'), '“5 and 5 is right. **9 and 1** is right too.”')], ('Show 10 cubes in 2 parts.', '10 in all', '9 in all'), use=FRAME),
    W('Used only 1 color', 'Showed 1 part', 'All red. We cannot see 2 parts.', '2 parts, 2 colors.', [
        S('Look at 1 color', TF('rrrrrrrrrr'), '“10 red. That is **1** part.”'), S('Change 1 counter', TF('rrrrrrrrrb'), '“Now I see red **and** blue.”'),
        S('Say the 2 parts', P('rrrrrrrrr b', cap='9 and 1', z=40), '“**9 and 1**. The whole is 10.”')], ('Show 6 cubes in 2 colors.', '5 and 1', '6 red cubes'), show=1, use=FRAME)], short='10 in 2 parts')]

p3, p4, p5 = plate('3t', w='3'), plate(4, w='4'), plate(5, w='5')
D['pk-composition-to-10'] = [Q('3 and 5 make 8', '3 and 5', [
    W('Picked 3 and 4', 'Counted a dot twice', '3 and 4 make 7. Touched 1 dot two times and said 8.', 'Put a cube on each dot.', [
        S('Count 3 and 4', P('kkk kkkk', 1), '“1, 2, 3 ... 4, 5, 6, **7**. Not 8.”'), S('We need 1 more', P('kkk kkkky', 1), '“7 and 1 more is **8**. So not 4, but 5.”'),
        S('Take the 5 plate', side((p3,), (p5,), gap=14), '“The whole is 8. I see **3 and 5**.”')], ('Plates with 2, 3 and 4 dots. Which 2 make 6?', '2 and 4', '2 and 3'), use='plates and cubes'),
    W('Picked 4 and 5', 'Said 4 again', '4 and 5 make 9. Said 4, then 4, 5, 6, 7, 8 for the next plate.', 'After 4 comes 5.', [
        S('Look at 4 and 5', side((p4,), (p5,), gap=14), '“**4** here. What comes after 4? **5**.”'), S('Go on from 4', P('kkkk kkkkk', n=(4, 5)), '“5, 6, 7, 8, **9**. Too many.”'),
        S('Take the 3 plate', P('kkk kkkkk', n=(3, 4), cap='3 and 5', z=36), '“3 ... 4, 5, 6, 7, **8**. **3 and 5**.”')], ('Plates with 3, 4 and 5 dots. Which 2 make 7?', '3 and 4', '3 and 5'), show=2, use='plates and cubes')])]

D['pk-bonds-to-10-2-parts'] = [Q('6 and 4 make 10', '6 and 4', [
    W('Colored 6 and 3', 'Stopped too soon', '6 and 3 is 9. 1 box has no color.', '10: every box has a color.', [
        S('Look for an empty box', TF('rrrrrryyy'), '“Is it full? **No**.”'), S('Color 1 more', TF('rrrrrryyyy'), '“Now it is full. That is **10**.”'),
        S('Count each color', P('rrrrrr|yyyy', lab=['6', '4']), '“**6 and 4** make 10.”')], ('Put 5 red counters. Fill the frame with blue. How many?', '5 blue', '4 blue'), use=FRAME)], short='2 parts of 10'),
    Q('8 and 2 make 10', '2', [
    W('Said 8', 'Copied the part we see', '8 is the red part. We want the other part.', 'Count the empty boxes.', [
        S('Count the red ones', TF('rrrrrrrr'), '“**8** red. This part we know.”'), S('Count the empty boxes', TF('rrrrrrrr__', w={8: '1', 9: '2'}), '“1, **2** empty boxes.”'),
        S('Fill them', TF('rrrrrrrryy'), '“8 and **2** make 10.”')], ('Put 7 counters on a ten frame. How many more to 10?', '3', '7'), use=FRAME),
    W('Said 10', 'Said the whole', '10 is all of them. We want only the part that is missing.', '10 is all. How many more?', [
        S('Show 10 fingers', side((hand(5, '5'),), (hand(5, '5'),)), '“This is all: **10**.”'), S('Hide 2 fingers', side((hand(5, '5'),), (hand(3, '3'),)), '“8 are up. How many are down?”'),
        S('Put 2 more', TF('rrrrrrrryy', n=(8, 9)), '“9, 10. 8 and **2** make 10.”')], ('Put 6 counters on a ten frame. How many more to 10?', '4', '10'), show=2, use=FRAME)], short='8 and ?')]

def ring10(num=0, start=0):
    """The 10 pom-poms in a ring. num = 1 counts them, start = 1 a red ring round the first one."""
    s = ''
    for i, c in enumerate('gbbggygbyg'):
        x, y = 100 + 74 * math.sin(i * math.pi / 5), 100 - 74 * math.cos(i * math.pi / 5); s += circ(x, y, 17, '#FFE79A' if num else CNT[c]) + (tx(x, y + 7, i + 1, 20, INK) if num else '')
    return SV(200, 200, s + (circ(100, 26, 23, 'none', 4, RED) if start else ''))
G64 = P('gb gb|bg yg|gy ', cap='6 and 4', z=30)
D['pk-make-arrangements-of-10'] = [Q('6 and 4. 10 in all. Still 10.', '10', [
    W('Said 11', 'Counted the first one again', 'Went around the ring and did not stop at the start.', 'Hold the first one.', [
        S('Hold the first one', ring10(start=1), '“Start **here**. My finger stays.”'), S('Count around', ring10(1, 1), '“1, 2, 3 ... 9, 10. **Stop**.”'),
        S('Check on a ten frame', TF('gbbggygbyg'), '“It is full. Still **10**.”')], ('Put 8 cubes in a ring. How many?', '8', '9'), use='10 pom-poms or cubes'),
    W('Said it is more now', 'Thinks moving makes more', 'The ring looks big. But we only moved them.', 'We moved them. No new ones.', [
        S('Count 6 and 4', G64, '“6 and 4. **10** in all.”'), S('Move them. Add nothing.', ring10(), '“Did I put more? **No**. Did I take any? **No**.”'),
        S('Count again', ring10(1, 1), '“Still **10**.”')], ('Put 5 cubes in a line. Spread them out. How many?', '5', 'more than 5'), use='10 pom-poms or cubes')])]

G631 = lambda **k: P('rrr yyy b|rrr', **k)
D['pk-bonds-to-10-3-parts'] = [Q('6, 3 and 1. 10 in all.', '10', [
    W('Said 9', 'Missed the part of 1', 'Counted 6 and 3. The 1 blue counter is a part too.', '1 is a part too.', [
        S('Find all the parts', G631(ring=[(0, 9), (3, 5), (6, 6, RED)]), '“Red. Yellow. And **blue**!”'), S('Count each part', P('rrrrrr|yyy|b', lab=['6', '3', '1']), '“6 here, 3 there and **1** there.”'),
        S('Put them on a ten frame', TF('rrrrrryyyb'), '“It is full. **10** in all.”')], ('Put 5 cubes here, 2 there, 1 there. How many?', '8', '7'), use=COUNT),
    W('Said 3', 'Counted the groups', 'There are 3 groups. In all means every counter.', 'In all: count every counter.', [
        S('Count the groups', P('rrrrrr|yyy|b', lab=['1.', '2.', '3.']), '“3 **groups**. But how many counters?”'), S('Count every counter', P('rrrrrr|yyy|b', 1), '“1, 2, 3, 4, 5, 6, 7, 8, 9, **10**.”'),
        S('Put them on a ten frame', TF('rrrrrryyyb'), '“6, 3 and 1. **10** in all.”')], ('Put 4 cubes here, 3 there, 2 there. How many?', '9', '3'), use=COUNT)])]

D['pk-doubles-to-10-find-a-double'] = [Q('4 and 4. Double 4 is 8.', '4 and 4', [
    W('Showed 4 and 1', 'Put only 1 more', '4 and 1 is 5. Double means 4 on the other hand too.', 'Double: the same on 2 hands.', [
        S('Show 4 on 1 hand', hand(4, '4'), '“1 hand: **4**.”'), S('Show 4 on the other hand', side((hand(4, '4'),), (hand(4, '4'),)), '“The same again: **4**.”'),
        S('Count all', side((hand(4, num=1),), (hand(4, num=5),), gap=14), '“**4 and 4**. Double 4 is **8**.”')], ('Show double 3 on your fingers.', '3 and 3', '3 and 1'), use='fingers'),
    W('Showed only 4', 'Used only 1 hand', 'Showed 4 one time. Double means 2 times.', 'Double: 2 hands.', [
        S('Ask for the other hand', hand(4, '4'), '“4 one time. We need **2** times.”'), S('Make 2 towers of 4', towers((4, '4'), (4, '4')), '“4 and 4. The same!”'),
        S('Show it on 2 hands', side((hand(4, '4'),), (hand(4, '4'),)), '“**4 and 4**. Double 4 is **8**.”')], ('Show double 2 on your fingers.', '2 and 2', '2'), use='fingers and cubes')], short='Double 4'),
    Q('2 and 2 is a double', '2 and 2', [
    W('Pointed to 1 and 2', 'Not the same on 2 sides', '1 and 2 are not the same. One side has more.', 'A double: the same on 2 sides.', [
        S('Look at the 2 sides', domino(1, 2), '“1 here. 2 here. The same? **No**.”'), S('Look at the other card', domino(2, 2), '“2 here. 2 here. The same? **Yes**.”'),
        S('Make it with cubes', towers((2, '2'), (2, '2')), '“**2 and 2** is the double.”')], ('Show cards 3 and 3, 3 and 4. Which is the double?', '3 and 3', '3 and 4'), use='domino cards and cubes')], short='The double card')]

D['pk-doubles-to-10-make-a-double'] = [Q('Double 3 is 6', '6', [
    W('Put 3 and 2', 'Stopped before the rows match', '3 and 2 is 5. 1 red counter has no partner.', '1 under each one.', [
        S('Look at the 2 rows', TF('rrr..yy'), '“Do they match? **No**. This one is alone.”'), S('Put 1 more', TF('rrr..yyy'), '“Now each one has a partner.”'),
        S('Count all', TF('rrr..yyy', n=1), '“3 and 3. Double 3 is **6**.”')], ('Show double 4 with counters.', '4 and 4', '4 and 3'), use=FRAME),
    W('Said 3', 'Counted only the top row', 'Made 3 and 3 but counted 1 row. Count both rows.', 'Count both rows.', [
        S('Count the top row', TF('rrr..yyy', w={0: '1', 1: '2', 2: '3'}), '“1, 2, 3. Do not stop.”'), S('Count on', TF('rrr..yyy', n=(3, 4)), '“3 ... 4, 5, **6**.”'),
        S('Show it on 2 hands', side((hand(3, '3'),), (hand(3, '3'),)), '“3 and 3. Double 3 is **6**.”')], ('Make double 5 with counters. How many?', '10', '5'), use=FRAME)])]

D['pk-explore-even-and-odd'] = [Q('4 is even', 'even', [
    W('Said 4 is odd', 'Mixed up the 2 words', 'Made 2 pairs, but used the wrong word. No one is left, so it is even.', 'No one left over: even.', [
        S('Make pairs', pairs(4, num=1), '“1 pair. 2 pairs.”'), S('Look for 1 left over', pairs(4), '“Is anyone alone? **No**.”'),
        S('Say the word', side((pairs(4), 'even', BLUE), (pairs(3), 'odd', RED), gap=20), '“No one alone: 4 is **even**.”')], ('Put out 2 cubes. Odd or even?', 'even', 'odd'), show=2, use=COUNT)], short='4'),
    Q('5 is odd', 'odd', [
    W('Said 5 is even', 'Did not see the one left', 'Made 2 pairs and stopped looking. 1 counter has no partner.', '1 left over: odd.', [
        S('Make pairs', pairs(5, 'b', left=0), '“1 pair. 2 pairs. Is that all?”'), S('Find the one left', pairs(5, 'b'), '“This one has **no** partner.”'),
        S('Say the word', side((pairs(5, 'b'), '1 left over: odd'),), '“1 left over. 5 is **odd**.”')], ('Put out 7 cubes. Odd or even?', 'odd', 'even'), use=COUNT),
    W('Made a group of 3', 'Put 3 in 1 pair', 'Made 2 and 3 so that no one is alone. A pair is only 2.', 'A pair is 2.', [
        S('Look at the groups', P('bb bbb', ring=[(0, 1), (2, 4, RED)]), '“Is this a pair? No, this is **3**.”'), S('Hold 2 in your hand', P('bb', cap='a pair is 2', z=20), '“A pair is **2**. Only 2.”'),
        S('Make pairs again', pairs(5, 'b'), '“2, and 2, and 1 left over. 5 is **odd**.”')], ('Put out 3 cubes. Odd or even?', 'odd', 'even'), show=2, use=COUNT)], short='5')]

# ================================================================ 3-D shapes
D['pk-recognise-and-name-3-d-shapes'] = [Q('The red ball shape is the sphere', 'the sphere', [
    W('Picked the cylinder', 'Both have a curved part', 'A cylinder is curved, but it has 2 flat ends too. A sphere has no flat face.', 'A sphere is round all over.', [
        S('Touch the cylinder', SO(('cylinder', 'flat ends'), z=130), '“Here it is **flat**. Not a sphere.”'), S('Touch the sphere', SO(('sphere', 'round all over'), z=130), '“No flat part. This is a **sphere**. Say it.”'),
        S('Find the sphere', SO(('cube',), ('cylinder',), ('sphere', '', 'o'), ('cone',), per=2), '“Round all over: **the sphere**.”')], ('Show a can and a ball. Which is the sphere?', 'the ball', 'the can'), use='a ball and a can'),
    W('Said circle', 'Used the flat word', 'A circle is flat, like a drawing. A sphere is a shape we can hold.', 'Flat: circle. Ball: sphere.', [
        S('Draw a circle', SO(('circle', 'circle: flat'), z=130), '“This is flat. It is a **circle**.”'), S('Hold a ball', SO((BALL3, 'sphere'), z=130), '“I can hold it. It is a **sphere**.”'),
        S('Point and say', SO(('circle', 'circle'), ('sphere', 'sphere', 'o')), '“Point to **the sphere**. Say it.”')], ('Hold up an orange. What shape is it?', 'a sphere', 'a circle'), use='a ball and paper')], short='Find the sphere'),
    Q('The sphere rolls', 'it rolls', [
    W('Said it stacks', 'Mixed up roll and stack', 'Stack means one on top of another. A sphere falls off.', 'Curved: rolls. Flat: stacks.', [
        S('Try to stack it', stack('cube', 'sphere', x=1, w='falls off'), '“Does it stay? **No**.”'), S('Stack 2 cubes', stack('cube', 'cube', w='stacks'), '“This is **stack**. Flat on flat.”'),
        S('Roll the sphere', roll('sphere'), '“**It rolls**! It is curved.”')], ('Hold up a ball. Does it roll or stack?', 'It rolls', 'It stacks'), show=2, use='a ball and cubes')], short='Roll or stack')]

D['pk-find-2-d-shapes-within-3-d-shapes'] = [Q('A face of the cube is a square', 'a square face', [
    W('Said cube', 'Named the whole shape', 'Cube is the name of all of it. 1 flat face is a square.', 'The whole: cube. 1 face: square.', [
        S('Hold the cube', SO(('cube', 'cube'), z=130), '“All of this is a **cube**.”'), S('Press 1 face in paint', prints('cube', 'square'), '“This is the print of 1 **face**.”'),
        S('Name the face', prints('cube', 'square', ('cube', 'square')), '“The face is a **square**.”')], ('Touch the flat end of a can. What shape is it?', 'a circle', 'a cylinder'), use='a cube, paint and paper')], short='A face of the cube'),
    Q('The cone made the circle print', 'the cone', [
    W('Picked the cube', 'Did not look at the faces', 'All the faces of a cube are squares. A cube cannot make a circle.', 'Look under the shape.', [
        S('Print the cube', prints('cube', 'square', ('cube', 'square')), '“A square. Not a circle.”'), S('Print the prism', prints('prism', 'rectangle', ('prism', 'rectangle')), '“A rectangle. Not a circle.”'),
        S('Print the cone', prints('cone', 'circle', ('cone', 'circle')), '“A circle! It was **the cone**.”')], ('Show a box and a can. Which makes a circle print?', 'the can', 'the box'), show=2, use='shapes, paint and paper'),
    W('Said no shape', 'Saw only the point', 'Saw the point on top of the cone. The flat face is under it.', 'Turn the cone over.', [
        S('Touch the point', SO(('cone', 'point on top'), z=130), '“A point. Where is it flat?”'), S('Turn it over', SV(170, 160, f"<g transform='translate(20 0)'>" + path('M65 126L16 40A49 16 0 0 1 114 40Z', '#6DB56F') + f"<ellipse cx='65' cy='38' rx='49' ry='18' fill='#8EC5EE' stroke='{INK}' stroke-width='3'/></g>" + tx(85, 154, 'flat face', 24, INK)), '“Here! A flat face. It is a **circle**.”'),
        S('Print it', prints('cone', 'circle', ('cone', 'circle')), '“**The cone** made the circle print.”')], ('Turn a paper cup over. What print does it make?', 'a circle', 'no print'), use='a cone, paint and paper')], short='The circle print')]

D['pk-use-3-d-shapes-for-tasks'] = [Q('The cube stacks: it has flat faces', 'the cube or the prism', [
    W('Chose the sphere', 'Did not think of the job', 'A sphere rolls away. A tower needs flat faces.', 'Try it: does it stay?', [
        S('Try the sphere', stack('sphere', 'sphere', x=1, w='rolls away'), '“Does it stay? **No**. It is curved.”'), S('Touch a flat face', SO(('cube', 'flat'), ('prism', 'flat')), '“Flat on top. Flat below.”'),
        S('Build with cubes', stack('cube', 'cube', 'cube', w='stays'), '“I chose **the cube** because it has flat faces.”')], ('Show a ball and a box. Which one for a tower?', 'the box', 'the ball'), use='3-D shapes'),
    W('Chose the cone', 'Looked only at the bottom', 'The cone stands up, but it has a point on top. Nothing stays on a point.', 'Flat on top and flat below.', [
        S('Touch the bottom and the top', SO(('cone', 'a point'), z=130), '“Flat below. A **point** on top.”'), S('Try to put a cube on it', stack('cone', 'cube', x=1, w='falls off'), '“Does it stay? **No**.”'),
        S('Build with prisms', stack('prism', 'prism', 'prism', w='stays'), '“**The prism** is flat on top and below.”')], ('A party hat and a can. Which goes under a tower?', 'the can', 'the hat'), use='3-D shapes'),
    W('Said I like it', 'Right shape, wrong reason', '“I like it” does not tell why it stacks. Say something about the shape.', 'Because it has flat faces.', [
        S('Touch the faces', SO(('cube', 'flat faces'), z=130), '“What do you feel? **Flat**.”'), S('Try flat and curved', side((stack('cube', 'cube'),), (stack('cube', 'sphere', x=1),), gap=0), '“Flat stays. Curved falls.”'),
        S('Say why', stack('cube', 'cube', 'cube', w='flat faces'), '“I chose **the cube** because it has flat faces.”')], ('Show a book. Why is it good for a tower?', 'It has flat faces', 'I like it'), show=2, use='3-D shapes')])]

D['pk-3-d-shapes-in-the-environment'] = [Q('The can is a cylinder', 'the can', [
    W('Circled the cone', 'Both have a circle face', 'A cone has 1 circle face and a point. A cylinder has 2 circle faces and no point.', 'A cylinder has no point.', [
        S('Touch the top', SO(('cone', 'a point'), (CAN3, 'flat')), '“A point here. **Flat** here.”'), S('Count the circle faces', SO(('cone', '1 circle'), (CAN3, '2 circles')), '“1 circle. **2** circles.”'),
        S('Circle the cylinder', SO((BALL3, ''), (CAN3, '', 'o'), ('cone', '')), '“2 circles, no point: **the can**.”')], ('Show a party hat and a glue stick. Which is a cylinder?', 'the glue stick', 'the party hat'), use='a can and a party hat'),
    W('Circled the ball', 'Both can roll', 'A ball is a sphere. It has no flat face. A cylinder has 2.', 'Look for 2 flat ends.', [
        S('Roll the 2 things', SO((BALL3, 'rolls'), (CAN3, 'rolls')), '“Both roll. What is **different**?”'), S('Stand them up', SO((BALL3, 'no flat end'), (CAN3, 'flat ends'), z=84), '“The can stands on its **flat** end.”'),
        S('Circle the cylinder', SO((BALL3, ''), (CAN3, '', 'o'), ('cone', '')), '“**The can** is the cylinder.”')], ('Show an orange and a paper roll. Which is a cylinder?', 'the paper roll', 'the orange'), use='a can and a ball')], short='The cylinder'),
    Q('A die is a cube', 'a die', [
    W('Pointed to a long box', 'Did not look at the faces', 'A long box has long faces. A cube has only square faces.', 'A cube: all faces are squares.', [
        S('Look at the long box', prints('prism', 'rectangle', ('long box', 'rectangle')), '“This face is long. **Not** a square.”'), S('Look at a cube', prints('cube', 'square', ('cube', 'square')), '“This face is a **square**.”'),
        S('Find a cube in the room', SO((DIE, 'a die', 'o'), ('prism', 'long box')), '“All the faces are squares. **A die** is a cube.”')], ('Show a long box and a cube block. Which is a cube?', 'the block', 'the long box'), use='a die and a long box')], short='A cube in the room')]

# ================================================================ patterns, 10 to 13
CCS = 'CCSCCS'
D['pk-identify-more-complex-patterns'] = [Q('Clap, clap, stamp repeats', 'clap, clap, stamp', [
    W('Circled clap, stamp', 'Left out 1 clap', 'Said clap, stamp. But there are 2 claps before each stamp.', 'Do it: clap, clap, stamp.', [
        S('Count the claps', P('CCS', n=None, w={0: '1', 1: '2'}), '“How many claps? **2**.”'), S('Do it with your hands', P('CCS|CCS'), '“**Clap, clap, stamp**. Clap, clap, stamp.”'),
        S('Circle the part', P('CCS CCS', ring=[(0, 2)]), '“This part repeats: **clap, clap, stamp**.”')], ('Do: tap, tap, jump, tap, tap, jump. What repeats?', 'tap, tap, jump', 'tap, jump'), show=2, use='hands and feet'),
    W('Circled clap, clap', 'Stopped before the stamp', 'Took only the 2 that are the same. The stamp is a part of it too.', 'Go on until it starts again.', [
        S('Say it from the start', P('CCS'), '“Clap, clap ... **stamp**.”'), S('Find where it starts again', P('CCS C', hi=(3, 4)), '“Clap! Here it starts **again**.”'),
        S('Circle all before it', P('CCS CCS', ring=[(0, 2)]), '“**Clap, clap, stamp**. Then again.”')], ('Red, red, blue, red, red, blue cubes. What repeats?', 'red, red, blue', 'red, red'), show=2, use='hands and feet'),
    W('Circled all 6 cards', 'Did not see it 2 times', 'The part comes 2 times in the row. We circle it 1 time.', 'Circle it 1 time.', [
        S('Say it slowly', P('CCS|CCS'), '“Clap, clap, stamp. And **again**!”'), S('Find both parts', P('CCS CCS', ring=[(0, 2), (3, 5)]), '“1 time. 2 times. The **same** part.”'),
        S('Circle 1 part', P('CCS CCS', ring=[(0, 2)]), '“This is the part: **clap, clap, stamp**.”')], ('Do: sit, stand, sit, stand. What part repeats?', 'sit, stand', 'all 4'), use='hands and feet')])]

D['pk-copy-and-continue-patterns'] = [Q('The pattern: red, blue, blue', 'red, blue, blue', [
    W('Copied red, blue', 'Left out 1 blue', 'Made red, blue, red, blue. There are 2 blues after each red.', 'Say it: red, blue, blue.', [
        S('Touch and say', P('rbb rbb rbb'), '“Red, blue, blue. Red, blue, blue.”'), S('Put 1 under each one', P('rbbrbb|rbb___'), '“Red under red. Blue under blue.”'),
        S('Copy it all', P('rbb rbb rbb|rbb rbb rbb'), '“The same: **red, blue, blue**.”')], ('Make green, yellow, yellow 2 times. Copy it.', 'green, yellow, yellow', 'green, yellow'), use='beads or cubes')], short='Copy it'),
    Q('The next 2: red, blue', 'red, blue', [
    W('Added blue, red', 'Put 1 more blue', 'There are 2 blues already. After 2 blues comes red.', 'After blue, blue comes red.', [
        S('Look at the last part', P('rbb|rbb|rbb', hi=(6, 9)), '“Red, blue, blue. This part is **done**.”'), S('Start again with red', P('rbb|rbb|rbb|r', hi=(9, 10)), '“After blue, blue comes **red**.”'),
        S('Put the next one', P('rbb|rbb|rbb|rb', hi=(9, 11)), '“The next 2: **red, blue**.”')], ('Yellow, green, green, yellow, green, green. Next 2?', 'yellow, green', 'green, yellow'), use='beads or cubes'),
    W('Added blue, blue', 'Copied the last 2', 'Put the last 2 beads again. The pattern starts again with red.', 'Go back to the start of the part.', [
        S('Say it out loud', P('rbb|rbb|rbb'), '“Red, blue, blue ... what do you hear next?”'), S('Do it with claps', P('CSS|CSS|CSS|C', hi=(9, 10)), '“Clap, stamp, stamp. Now **clap** again.”'),
        S('Put the next 2', P('rbb|rbb|rbb|rb', hi=(9, 11)), '“The next 2: **red, blue**.”')], ('Clap, stamp, stamp, clap, stamp, stamp. Next 2?', 'clap, stamp', 'stamp, stamp'), show=2, use='beads or cubes')], short='The next 2')]

D['pk-patterns-in-the-environment'] = [Q('Star, moon, star, moon: a pattern', 'B: star, moon', [
    W('Circled the spots', 'No part repeats', 'The spots have a lot of colors, but they are mixed. Nothing comes again and again.', 'Can you say what comes next?', [
        S('Try to say what is next', fab('C', z=120), '“Blue, red, green ... what is next? I **do not know**.”'), S('Try the stars', P('*m*m*m'), '“Star, moon, star, moon. I **know** what is next!”'),
        S('Circle the pattern', fab('A', 'B', 'C', ring='B'), '“This is a **star, moon** pattern.”')], ('Red, blue, red, blue cubes and a mixed pile. Which is a pattern?', 'red, blue, red, blue', 'the mixed pile'), use='cloth, stars and moons'),
    W('Circled the lines', 'Thinks lines are a pattern', 'Lines can be a pattern when they repeat. Here each line is different.', 'Look for a part that comes again.', [
        S('Look at the lines', fab('A', z=120), '“Is this line the same as that one? **No**.”'), S('Find the part that repeats', P('*m *m *m', ring=[(0, 1), (2, 3), (4, 5)]), '“Star, moon. **Again**. And again.”'),
        S('Circle the pattern', fab('A', 'B', 'C', ring='B'), '“This is a **star, moon** pattern.”')], ('Draw line, dot, line, dot. Draw 4 mixed lines. Which repeats?', 'line, dot', 'the 4 lines'), use='cloth, stars and moons')])]

D['pk-build-numbers-beyond-10-10-13'] = [Q('13 has 10 and 3', '10 and 3', [
    W('Put out 13 loose', 'Did not make a full ten', 'There are 13 counters, but we cannot see the 10.', 'Fill 1 ten frame first.', [
        S('Look at the loose ones', P('rrr.r.r|r.rr.r|.rr.rr'), '“How many? It is hard to see.”'), S('Fill 1 ten frame', frames('r' * 10, '', words=('10', ' ')), '“No empty box. This is **10**.”'),
        S('Put the 3 in the other one', frames('r' * 10, 'yyy', words=('10', '3')), '“13 has **10 and 3**.”')], ('Build 12 with 2 ten frames.', '10 and 2', '12 loose ones'), use='2 ten frames and counters'),
    W('Put 1 and 3', 'Read a 1 and a 3', 'Saw 1 and 3 in 13 and put 1 and 3. That is only 4. The 1 means **1 ten**.', 'The 1 in 13 is a full ten.', [
        S('Count 1 and 3', P('r yyy', 1), '“1, 2, 3, **4**. This is not 13.”'), S('Put a full ten', frames('r' * 10, '', words=('10', ' ')), '“The 1 means **1 full ten frame**.”'),
        S('Put 3 more', frames('r' * 10, 'yyy', words=('10', '3')), '“13 has **10 and 3**.”')], ('Build 11 with 2 ten frames.', '10 and 1', '1 and 1'), use='2 ten frames and counters'),
    W('Filled both frames', 'Did not stop at 13', '2 full frames is 20. After 10 we need only 3 more.', '10, then 11, 12, 13. Stop.', [
        S('Fill the first frame', frames('r' * 10, '', words=('10', ' ')), '“This is **10**. How many more?”'), S('Count on from 10', P('yyy', n=(0, 11)), '“10 ... 11, 12, **13**. Stop!”'),
        S('Look at both frames', frames('r' * 10, 'yyy', words=('10', '3')), '“13 has **10 and 3**.”')], ('Build 10 and 2 more. Is the other frame full?', 'No, only 2', 'Yes, full'), use='2 ten frames and counters')])]
