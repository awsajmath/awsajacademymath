"""Kindergarten, third batch: doubles, counting back, missing numbers, order in time, equal groups, halves and fourths, counting in 2s, 5s and 10s, coins, clocks, solids."""
import math
from kit import *

D = {}
INK, RED, BLUE, YEL = '#1A1614', '#C62828', '#0D47A1', '#F6C96A'
CNT = dict(r='#DB4A4A', y='#F2C230', b='#5B8FD0', g='#6DB56F')
COUNT, LINE, FR2, PAPER, CLOCK, PLATES = 'counters', 'a number line', '2 ten frames and counters', 'paper to fold', 'a paper clock', 'plates and counters'


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z:g}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3, d=''): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def rect(x, y, w, h, f, k=2.4, c=INK, r=0): return f"<rect x='{x:g}' y='{y:g}' width='{w:g}' height='{h:g}' rx='{r}' fill='{f}' stroke='{c}' stroke-width='{k}'/>"
def circ(x, y, r, f, k=2.4, c=INK): return f"<circle cx='{x:g}' cy='{y:g}' r='{r:g}' fill='{f}' stroke='{c}' stroke-width='{k}'/>"
def path(d, f, k=2.4): return f"<path d='{d}' fill='{f}' stroke='{INK}' stroke-width='{k}' stroke-linejoin='round'/>"
def at(x, y, s, k=1): return f"<g transform='translate({x:g} {y:g}) scale({k:g})'>{s}</g>"
def cross(x, y, z): return ln(x, y, x + z, y + z, RED, 4.5) + ln(x + z, y, x, y + z, RED, 4.5)


def lines(L, w, c=INK): return f"<path d='" + ''.join(f'M{a:.4g} {b:.4g}L{u:.4g} {v:.4g}' for a, b, u, v in L) + f"' fill='none' stroke='{c}' stroke-width='{w}'/>"
def car(f): return path('M2 30V18h7l6 -11h15l6 11h5v12Z', f, 2) + circ(11, 31, 5, INK) + circ(32, 31, 5, INK)
def item(c):
    """One thing, 40 by 40. r y b g counters, * star, e bear, l yellow ball, a apple, m red car, n blue car, s candy, d button with 2 dots."""
    if c in CNT: return circ(20, 20, 17, CNT[c])
    if c == '*': return path('M' + 'L'.join(f'{20 + (19 if i % 2 == 0 else 8.5) * math.sin(i * math.pi / 5):.1f} {21 - (19 if i % 2 == 0 else 8.5) * math.cos(i * math.pi / 5):.1f}' for i in range(10)) + 'Z', CNT['y'], 2)
    if c == 'e': return circ(9, 9, 6, '#8A5A2B', 2) + circ(31, 9, 6, '#8A5A2B', 2) + circ(20, 21, 16, '#8A5A2B') + "<ellipse cx='20' cy='27' rx='7' ry='5.5' fill='#E2BC8C'/><circle cx='14' cy='18' r='2' fill='#1A1614'/><circle cx='26' cy='18' r='2' fill='#1A1614'/><circle cx='20' cy='25' r='2.4' fill='#1A1614'/>"
    if c == 'l': return circ(20, 20, 17, CNT['y']) + f"<path d='M5 13Q20 25 35 13M5 27Q20 15 35 27' fill='none' stroke='{INK}' stroke-width='1.8'/>"
    if c == 'a': return path('M20 11C4 2 -4 32 20 38C44 32 36 2 20 11', '#E0503F', 2) + ln(20, 11, 24, 2, '#2E7D32', 3)
    if c in 'mn': return car('#D9413C' if c == 'm' else '#5B8FD0')
    if c == 's': return path('M10 20L1 11V29ZM30 20L39 11V29Z', '#F06CA8', 2) + f"<ellipse cx='20' cy='20' rx='12' ry='9' fill='#F06CA8' stroke='{INK}' stroke-width='2'/>"
    if c == 'd': return circ(20, 20, 18, '#FCEBC2') + circ(14, 20, 3, INK) + circ(26, 20, 3, INK)
    return ''


def P(s, n=None, x=0, hi=None, w=None, lab=None, ring=(), c=48):
    """Things to count: '|' = a new line, '.' an empty place, ' ' a gap. n = 1 counts them all; n = (6, 7) counts from the thing with number 6 (from 0) and says 7 there. w = {4: '5'} a word under one thing.
    x = the last x are crossed out, hi = (3, 6) yellow behind those things, lab = words before the lines, ring = [(line, first place, how many)] rings."""
    if n == 1: n = (0, 1)
    w = w or {}; H = c + (28 if ring and (n or w) else 24 if n or w else 4); rows = s.split('|'); lw = max(len(q) for q in lab) * 14 + 12 if lab else 0; tot = sum(ch not in '. |' for ch in s); k = 0; b = ''; W = 0
    for j, r in enumerate(rows):
        X = 6 + lw; y = 6 + j * H; pos = []
        if lab: b += tx(lw / 2, y + 31, lab[j], 23, INK)
        for ch in r:
            if ch == ' ': X += 20; continue
            pos.append(X)
            if ch != '.':
                if hi and hi[0] <= k < hi[1]: b += f"<rect x='{X}' y='{y}' width='{c}' height='{c}' rx='8' fill='#FFE79A'/>"
                b += at(X + 4, y + 4, item(ch), (c - 8) / 40)
                if k >= tot - x: b += cross(X + 7, y + 7, c - 14)
                t = w.get(k, k - n[0] + n[1] if n and k >= n[0] else '')
                if t != '': b += tx(X + c / 2, y + c + (21 if ring else 18), t, 20 if ring else 22)
                k += 1
            X += c
        for q, a, m in ring:
            if q == j: b += rect(pos[a] - 1, y - 2, m * c + 2, c + 4, 'none', 3.6, BLUE, 20)
        W = max(W, X)
    return SV(W + 6, 8 + len(rows) * H, b)


def hop(a, b, lo=0, hi=10, **o):
    """Jumps of 1 from a to b, counted 1, 2, 3 over the jumps."""
    d = 1 if b > a else -1
    return NL(lo, hi, 1, W=280, t=[(i, str(i)) for i in range(lo, hi + 1)], j=[(a + i * d, a + (i + 1) * d, str(i + 1)) for i in range(abs(b - a))], **o)
def spot(a, w='', lo=0, hi=10, **o): return NL(lo, hi, 1, W=280, t=[(i, str(i)) for i in range(lo, hi + 1)], m=[(a, w or str(a), 'r')], **o)


def fr(*fs, lab=(), num=0, x=0, c=28):
    """Ten frames side by side: fr('rrrrrrr') has 7 red counters. lab = words under each frame, num = (place, number): counts on from that counter. x = the last x are crossed out."""
    W, H = 5 * c + 14, 2 * c + (34 if lab else 12); s = ''; k = 0; tot = sum(map(len, fs))
    for i, f in enumerate(fs):
        for j in range(10):
            X, y = 4 + i * W + j % 5 * c, 4 + j // 5 * c; s += rect(X, y, c, c, '#fff', 1.8)
            if j < len(f):
                s += circ(X + c / 2, y + c / 2, c * .4, CNT[f[j]], 1.6)
                if num and k >= num[0]: s += tx(X + c / 2, y + c * .67, k - num[0] + num[1], c * .48, INK)
                if k >= tot - x: s += cross(X + 5, y + 5, c - 10)
                k += 1
        if lab: s += tx(4 + i * W + 2.5 * c, 2 * c + 28, lab[i], 23)
    return SV(len(fs) * W - 6, H, s)


def track(v, hi=(), arr=()):
    """A number track. hi = boxes in yellow (places from 0), arr = [(from, to, word)] jumps over the boxes, '?' is red."""
    W = 58; up = 46 if arr else 4; s = ''; X = lambda i: 4 + (i + .5) * W
    for i, n in enumerate(v): s += rect(4 + i * W, up, W, 50, YEL if i in hi else '#fff', 2.6) + tx(X(i), up + 34, n, 26, RED if n == '?' else INK)
    for a, b, w in arr:
        x, y = X(a), X(b); d = 1 if y > x else -1; m = (x + y) / 2
        s += f"<path d='M{x:g} {up - 3}Q{m:g} {up - 40} {y - d * 5:g} {up - 8}' fill='none' stroke='#1F4E8C' stroke-width='3.5'/><path d='M{y:g} {up - 1}l{-d * 14} -5l{d * 9} -10Z' fill='#1F4E8C'/>" + tx(m, up - 27, w, 17)
    return SV(8 + len(v) * W, up + 54, s)


ROWS = {1: [1], 2: [2], 3: [2, 1], 4: [2, 2], 5: [3, 2], 6: [3, 3], 8: [3, 3, 2], 9: [3, 3, 3], 10: [3, 4, 3]}
def plates(*g, t='r', num=0, w=(), hi=(), per=0, lay=None):
    """Plates with counters. num = 1 counts on each plate from 1, num = 2 counts them all. w = words under the plates, hi = plates (from 0) with a thick red ring, lay = other rows for one count."""
    big = max(g); q = 40 if t == 's' else 26; R = 54 if big > 6 else 46; per = per or (2 if len(g) == 4 else len(g)); H = 2 * R + (40 if w else 12); s = ''; k = 0
    for i, n in enumerate(g):
        X, Y = 6 + R + i % per * (2 * R + 12), 6 + R + i // per * H; s += circ(X, Y, R, '#FBFAF6', 6 if i in hi else 2.6, RED if i in hi else INK) + circ(X, Y, R - 7, 'none', 1.2, '#B9B2A6'); m = 0
        rw = (lay or {}).get(n) or ROWS.get(n, [n] if n else [])
        for a, c in enumerate(rw):
            for b in range(c):
                x, y = X + (b - (c - 1) / 2) * q, Y + (a - (len(rw) - 1) / 2) * 25; k += 1; m += 1; s += at(x - q / 2, y - q / 2, item(t), q / 40) + (tx(x, y + 6, k if num == 2 else m, 16, '#fff') if num else '')
        if w: s += tx(X, Y + R + 27, w[i], 24)
    return SV(per * (2 * R + 12), ((len(g) - 1) // per + 1) * H + 2, s)


def cut(v=(), h=(), on=(), w=170, H=100, lab=(), red=(), fill='#fff', ring=0):
    """A rectangle with lines at v (from the left) and h (from the top), 0 to 1. on = colored parts (column, row), lab = {(column, row): word}, red = 'v' or 'h': these lines are red and dashed (a fold)."""
    xs, ys = [0, *v, 1], [0, *h, 1]; s = ''; lab = dict(lab)
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            a, b, c, d = 6 + xs[i] * w, 6 + ys[j] * H, (xs[i + 1] - xs[i]) * w, (ys[j + 1] - ys[j]) * H
            s += f"<rect x='{a:g}' y='{b:g}' width='{c:g}' height='{d:g}' fill='{'#8EC5EE' if (i, j) in on else fill}'/>" + (tx(a + c / 2, b + d / 2 + 9, lab[(i, j)], 25) if (i, j) in lab else '')
    dv, dh = (RED, 4, '8 6') if 'v' in red else (INK, 3, ''), (RED, 4, '8 6') if 'h' in red else (INK, 3, '')
    s += ''.join(ln(6 + a * w, 6, 6 + a * w, 6 + H, *dv) for a in v) + ''.join(ln(6, 6 + b * H, 6 + w, 6 + b * H, *dh) for b in h)
    return SV(w + 12, H + 12, s + rect(6, 6, w, H, 'none', 3.4))
def disc(x=.5, on=1, w=('', '')):
    """A circle with a line from top to bottom at x (0 to 1); on = the right part is colored."""
    R = 62; X = 6 + 2 * R * x; h = math.sqrt(R * R - (X - 6 - R) ** 2); a, b = 6 + R - h, 6 + R + h; big = 1 if x < .5 else 0
    s = circ(6 + R, 6 + R, R, '#fff', 3.4) + (f"<path d='M{X:g} {a:.1f}A{R} {R} 0 {big} 1 {X:g} {b:.1f}Z' fill='#8EC5EE' stroke='{INK}' stroke-width='3.4'/>" if on else ln(X, a, X, b, INK, 3.4))
    return SV(2 * R + 12, 2 * R + 12, s + tx((6 + X) / 2, 6 + R + 9, w[0], 24) + tx((X + 6 + 2 * R) / 2, 6 + R + 9, w[1], 24))
def parts2(a, b, H=90):
    """2 pieces cut out and put one on the other: widths a and b."""
    s = rect(6, 6, max(a, b), H, '#fff') + rect(6, 6, min(a, b), H, '#8EC5EE'); return SV(max(a, b) + 12, H + 12, s)


def cards(ws, hi=(), under={}, arr=(), W=0, no=()):
    """Word cards in a row. hi = yellow cards, under = {1: 'today'}, arr = [(1, 2, 'next')] arrows over them, no = cards with a red cross."""
    W = W or max(66, max(len(w) for w in ws) * 13 + 14); up = 48 if arr else 4; s = ''; X = lambda i: 4 + (i + .5) * W
    for i, w in enumerate(ws): s += rect(4 + i * W, up, W, 54, YEL if i in hi else '#fff', 2.8) + tx(X(i), up + 36, w, 23, RED if w == '?' else INK) + (tx(X(i), up + 80, under[i], 20, BLUE) if i in under else '') + (cross(X(i) - 21, up + 6, 42) if i in no else '')
    for a, b, w in arr:
        x, y = X(a), X(b); d = 1 if y > x else -1
        s += f"<path d='M{x:g} {up - 4}Q{(x + y) / 2:g} {up - 38} {y - d * 5:g} {up - 9}' fill='none' stroke='#1F4E8C' stroke-width='3.5'/><path d='M{y:g} {up - 2}l{-d * 14} -5l{d * 9} -10Z' fill='#1F4E8C'/>" + tx((x + y) / 2, up - 27, w, 18)
    return SV(8 + len(ws) * W, up + (90 if under else 60), s)


def queue(words=(), hi=(), ring=(), back=0):
    """The line of the exit slide: flag, bear, ball, apple, car. hi = things with yellow behind, ring = things in a ring (from 0), words = under each thing, back = an arrow the other way."""
    s = ln(18, 6, 18, 92, INK, 4) + path('M18 8L46 20L18 32Z', '#5FA463', 2) + tx(27, 122, 'front', 20, INK)
    for i, c in enumerate('elam'):
        x = 62 + i * 72; s += (f"<rect x='{x - 4}' y='28' width='68' height='66' rx='10' fill='#FFE79A'/>" if i in hi else '') + at(x, 31, item(c), 1.5) + (rect(x - 6, 24, 72, 74, 'none', 4, RED, 20) if i in ring else '')
        if i < len(words): s += tx(x + 30, 122, words[i], 22)
    return SV(352, 132, s)


def scene(k):
    """wake, school, bed: 104 by 96."""
    s = rect(2, 2, 100, 92, '#1F2A5C' if k == 'bed' else '#D6EBFA', 2.8, INK, 8)
    if k == 'school': return s + circ(84, 20, 9, YEL, 1.6) + rect(16, 44, 72, 42, '#F3D9A8') + path('M10 44L52 18L94 44Z', '#D9413C') + rect(44, 60, 16, 26, '#7A5230', 2) + rect(22, 54, 14, 14, '#fff', 1.8) + rect(68, 54, 14, 14, '#fff', 1.8)
    s += (path('M86 10A11 11 0 1 0 94 28A9 9 0 0 1 86 10Z', '#F9E79F', 1) + ''.join(circ(x, y, 1.8, '#F9E79F', 0) for x, y in ((18, 16), (40, 24), (58, 12)))) if k == 'bed' else circ(82, 20, 10, YEL, 1.8) + ''.join(ln(82 + 14 * math.cos(a), 20 + 14 * math.sin(a), 82 + 18 * math.cos(a), 20 + 18 * math.sin(a), '#E0912F', 2.4) for a in (i * math.pi / 4 for i in range(8)))
    bed = ln(12, 46, 12, 88, '#7A5230', 6) + ln(92, 58, 92, 88, '#7A5230', 6) + rect(12, 68, 80, 12, '#C98B4A', 2)
    if k == 'bed': return s + bed + circ(27, 60, 8, '#F0C49A', 2) + rect(36, 56, 54, 13, '#5B8FD0', 2, INK, 6)
    return s + bed + circ(46, 34, 9, '#F0C49A', 2) + path('M34 68V52Q46 38 58 52V68Z', '#2F66C9', 2)
def story(*k, words=(), hi=(), no=(), names=None):
    """Scenes in a row with arrows between them."""
    s = ''; n = len(k)
    for i, q in enumerate(k):
        x = 4 + i * 128; s += (f"<rect x='{x - 4}' y='0' width='112' height='104' rx='12' fill='{YEL}'/>" if i in hi else '') + at(x, 4, scene(q)) + (tx(x + 52, 128, words[i], 22, INK) if words else '') + (cross(x + 24, 24, 56) if i in no else '')
        if i < n - 1: s += path(f'M{x + 107} 47h8v-7l10 11l-10 11v-7h-8Z', RED, 1)
    return SV(n * 128 - 16, 138 if words else 104, s)


def rods(n):
    t, o = divmod(n, 10); s = ''
    for i in range(t): s += rect(i * 13, 0, 11, 90, '#7A9AC2', 1.6)
    if t: s += lines([(i * 13, k * 9, i * 13 + 11, k * 9) for i in range(t) for k in range(1, 10)], .8)
    for i in range(o): s += rect(t * 13 + 5 + i // 5 * 13, 79 - i % 5 * 12, 11, 11, YEL, 1.6)
    return s, t * 13 + ((o + 4) // 5 * 13 + 5 if o else 0)
def cmpr(a, b, sign='', only='', w=None):
    """2 numbers in tens and ones with the sign between them. only = 'o': the ones only."""
    k = ''
    if only: g = lambda n: (''.join(rect(i % 5 * 26, 66 - i // 5 * 26, 24, 24, YEL, 2) for i in range(n % 10)), 130)
    else: g = rods
    (p, u), (q, v) = g(a), g(b); w = w or (a, b); m = max(u, v, 40, *(len(str(q)) * 13 for q in w)); x2 = 6 + m + 76
    s = at(6 + (m - u) / 2, 6, p) + at(x2 + (m - v) / 2, 6, q) + tx(6 + m / 2, 126, w[0], 25, INK) + tx(x2 + m / 2, 126, w[1], 25, INK)
    c = 6 + m + 38
    if sign == '=': s += ln(c - 20, 42, c + 20, 42, RED, 7) + ln(c - 20, 62, c + 20, 62, RED, 7)
    elif sign: d = 20 if sign == '<' else -20; s += ln(c - d, 52, c + d, 28, RED, 7) + ln(c - d, 52, c + d, 76, RED, 7)
    return SV(x2 + m + 6, 136, s)


def hands(ws, hi=()):
    """Open hands, 5 fingers each, with a number under each one."""
    s = ''
    for i, w in enumerate(ws):
        h = ''.join(rect(16 + j * 13, y, 11, 44, '#F0C49A', 2, INK, 5.5) for j, y in enumerate((16, 6, 2, 9))) + f"<g transform='rotate(-42 16 62)'>{rect(6, 34, 11, 32, '#F0C49A', 2, INK, 5.5)}</g>" + rect(14, 42, 54, 44, '#F0C49A', 2, INK, 12)
        s += at(13 + i * 80, 0, h) + tx(13 + i * 80 + 42, 116, w, 26, RED if w == '?' else BLUE)
    return SV(len(ws) * 80 + (20 if len(str(ws[-1])) > 3 else 6), 126, s)


def coins(n, ws=(), v=10, hi=()):
    """n dirham coins with a word under each."""
    s = ''
    for i in range(n): s += coin(30 + i * 58, 30, v, 26) + (tx(30 + i * 58, 84, ws[i], 23) if i < len(ws) else '')
    return SV(n * 58 + 4, 94 if ws else 62, s)
def coin(x, y, v, r):
    f, g = ('#F3D5B5', '#E3B27C') if v < 25 else ('#ECEFF4', '#C9CED8')
    return circ(x, y, r, g, 2.4) + circ(x, y, r * .82, f, 1.2) + tx(x, y + r * .15, v, r * .78, INK) + tx(x, y + r * .55, 'dh', r * .4, INK)
def three(ring=None, hide=0):
    """The 3 coins of the exit slide."""
    s = ''
    for i, (v, x, r) in enumerate(((5, 54, 40), (50, 158, 48), (10, 262, 41))): s += coin(x, 60, v, r) + (circ(x, 60, r + 7, 'none', 5, RED) if ring == i else '')
    return SV(316, 120, s)
def notes(*v): return SV(112, 6 + len(v) * 56, ''.join(rect(4, 4 + i * 56, 104, 50, '#D5EBD0' if n == 10 else '#EFE6D2', 2.6, INK, 5) + tx(56, 38 + i * 56, f'QR {n}', 25, INK) for i, n in enumerate(v)))
def nums(*v, hi=()): return SV(len(v) * 96, 92, ''.join(rect(6 + i * 96, 6, 84, 78, YEL if i in hi else '#fff', 3, INK, 8) + tx(48 + i * 96, 62, n, 44, INK) for i, n in enumerate(v)))


def clk(h, m, show='hm', w='', pie=0):
    """A clock like on the exit slide: the short hand is blue, the long hand is red. show = the hands to draw, pie = 1 the first half in yellow."""
    c, R = 92, 86; s = circ(c, c, R, '#fff', 4) + (f"<path d='M{c} {c}V{c - R + 2}A{R - 2} {R - 2} 0 0 1 {c} {c + R - 2}Z' fill='#FFE79A'/>" if pie else ''); pt = lambda a, r: (c + r * math.sin(math.radians(a)), c - r * math.cos(math.radians(a)))
    s += lines([(*pt(i * 6, R - 3), *pt(i * 6, R - 6)) for i in range(60) if i % 5], 1) + lines([(*pt(i * 6, R - 3), *pt(i * 6, R - 9)) for i in range(0, 60, 5)], 2.4)
    for i in range(1, 13): x, y = pt(i * 30, R - 22); s += tx(x, y + 7, i, 20, INK)
    if 'h' in show: s += ln(c, c, *pt(h % 12 * 30 + m / 2, 38), '#1565C0', 9)
    if 'm' in show: s += ln(c, c, *pt(m * 6, 53), RED, 5)
    return SV(184, 184 + (32 if w else 0), s + circ(c, c, 6, INK) + (tx(c, 208, w, 24, INK) if w else ''))
def sweep():
    """60 seconds: the thin hand goes all the way round."""
    c = 92; s = circ(c, c, 86, '#FFE79A', 4) + ''.join(ln(c + 82 * math.sin(math.radians(i * 6)), c - 82 * math.cos(math.radians(i * 6)), c + (74 if i % 5 else 68) * math.sin(math.radians(i * 6)), c - (74 if i % 5 else 68) * math.cos(math.radians(i * 6)), INK, 1.4 if i % 5 else 3) for i in range(60))
    s += f"<path d='M{c + 12} {c - 48}A50 50 0 1 1 {c - 14} {c - 48}' fill='none' stroke='{BLUE}' stroke-width='4'/><path d='M{c - 4} {c - 53}l-16 -3l6 14Z' fill='{BLUE}'/>" + ln(c, c, c, c - 78, RED, 3) + tx(c, c + 24, '60', 26) + tx(c, c + 39, 'seconds', 14)
    return SV(184, 184, s)
def jump(w=''):
    """A child who jumps."""
    s = circ(60, 24, 14, '#F0C49A') + path('M46 42H74V74H46Z', '#2F66C9') + ln(46, 46, 24, 26, INK, 6) + ln(74, 46, 96, 26, INK, 6) + ln(52, 76, 42, 100, INK, 6) + ln(68, 76, 80, 98, INK, 6) + ln(8, 124, 112, 124, INK, 3) + ln(30, 116, 30, 108, BLUE, 3) + ln(60, 116, 60, 108, BLUE, 3) + ln(90, 116, 90, 108, BLUE, 3)
    return SV(120, 158 if w else 128, s + (tx(60, 152, w, 23) if w else ''))
def brush(): return SV(120, 128, rect(10, 60, 100, 12, '#5B8FD0', 2.4, INK, 6) + ''.join(rect(14 + i * 7, 42, 6, 18, '#fff', 1.6) for i in range(5)) + path('M12 42Q20 26 30 36Q40 24 50 42Z', '#CFE8F7', 1.8))
def big(s): return SV(108, 100, at(2, 2, s))


# ================================================================ doubles, counting back, missing numbers
D['k-doubles'] = [Q('Double 3 is 6', '6', [
    W('33', 'Wrote 3 two times', 'Wrote 3 and 3 next to each other. But 33 is a much bigger number.', 'Double: 3 and 3 more. Count them.', [
        S('Put out 3 counters', P('rrr', 1), '“1, 2, **3**.”'), S('Put out the same again', P('rrr|bbb'), '“**Double** means the same again. 3 and 3.”'),
        S('Count them all', P('rrr|bbb', 1), '“1, 2, 3, 4, 5, 6. Double 3 is **6**.”')], ('Put out 4 counters. Double 4 is ?', '8', '44'), show=2, use=COUNT),
    W('4', 'Added 1 more', 'Put 1 more counter, not 3 more: **3 + 1 = 4**.', 'The same again: 3 more, not 1 more.', [
        S('Show 1 more', P('rrr|b'), '“3 and 1. Are the lines the same?” (No)'), S('Make the lines the same', P('rrr|bbb'), '“3 on top. **3** below. Now they are the same.”'),
        S('Count them all', P('rrr|bbb', 1), '“4, 5, 6. Double 3 is **6**.”')], ('Put out 5 counters. Double 5 is ?', '10', '6'), use=COUNT),
    W('3', 'Counted only 1 line', 'Counted the red counters and stopped. The blue ones count too.', 'Count both lines.', [
        S('Count the red line', P('rrr|bbb', w={0: '1', 1: '2', 2: '3'}), '“1, 2, 3. Are we done?” (No)'), S('Count on', P('rrr|bbb', 1, hi=(3, 6)), '“3 ... **4, 5, 6**.”'),
        S('Say it', PW(6, 3, 3), '“3 and 3 make 6. Double 3 is **6**.”')], ('Put out 2 red and 2 blue counters. Double 2 is ?', '4', '2'), use=COUNT)])]

D['k-subtraction-counting-back'] = [Q('10 − 7 = 3', '3', [
    W('4', 'Counted the 10 as a jump', 'Said 1 at the 10. So the last jump was missing.', 'Say 1 when you land on 9.', [
        S('Put a finger on 10', spot(10, 'start', 2, 11), '“I start here. I did **not** jump yet.”'), S('Jump 1 time', hop(10, 9, 2, 11), '“Jump! I land on 9. That is **1** jump.”'),
        S('Jump 7 times', hop(10, 3, 2, 11), '“1, 2, 3, 4, 5, 6, 7. I land on **3**.”')], ('9 − 5 =', '4', '5'), show=2, use=LINE),
    W('2', 'Jumped 1 too many', 'Made 8 jumps, not 7.', 'Say 7. Stop.', [
        S('Put out 7 counters', P('yyyyy|yy', 1), '“How many jumps? **7**.”'), S('Jump and count', hop(10, 3, 2, 11), '“1, 2, 3, 4, 5, 6, 7. **Stop!**”'),
        S('Look where you are', spot(3, 'stop', 2, 11), '“I am on **3**. So **10 − 7 = 3**.”')], ('9 − 5 =', '4', '3'), use=LINE)], short='10 − 7'),
    Q('8 − 4 = 4', '4', [
    W('5', 'Counted the numbers', 'Counted 8, 7, 6, 5, 4. That is 5 numbers, but only 4 jumps.', 'Count the jumps, not the numbers.', [
        S('Find 8 and 4', NL(3, 9, 1, W=250, m=[(8, 'start', 'r'), (4, 'stop', 'b')]), '“Start on 8. Stop on 4.”'), S('Count each jump', hop(8, 4, 3, 9), '“1, 2, 3, **4** jumps.”'),
        S('Check with counters', P('rrrr|rrrr', x=4), '“8. Take away 4. 4 are left. **8 − 4 = 4**.”')], ('Jump from 9 back to 6. 9 − ? = 6', '3', '4'), use=LINE),
    W('12', 'Added 8 and 4', 'Put the 2 numbers together: **8 + 4 = 12**.', 'Minus: we go back. It gets smaller.', [
        S('Look at the sign', E('8 ((−)) ? = 4'), '“**Minus**. We take away.”'), S('Start with 8', P('rrrr|rrrr', 1), '“I have 8. I want to have only 4.”'),
        S('Take away until 4 are left', P('rrrr|rrrr', x=4), '“I took away **4**. So **8 − 4 = 4**.”')], ('Jump from 9 back to 6. 9 − ? = 6', '3', '15'), use='counters and a number line')], short='8 back to 4')]

CARS = 'toy cars or cubes'
D['k-subtraction-finding-the-difference'] = [Q('9 cars and 5 cars: 4 more', '4', [
    W('14', 'Added 5 and 9', 'Counted all the cars together: **5 + 9 = 14**.', 'How many more: match, then count the rest.', [
        S('Put the cars in 2 lines', P('mmmmm|nnnnnnnnn', lab=['Mo', 'Ali'], c=38), '“Who has more? **Ali**.”'), S('Look past the ones that match', P('mmmmm....|nnnnnnnnn', lab=['Mo', 'Ali'], hi=(10, 14), c=38), '“5 here, 5 here. Same. Look at the **extra** cars.”'),
        S('Count the extra cars', P('mmmmm....|nnnnnnnnn', w={10: '1', 11: '2', 12: '3', 13: '4'}, lab=['Mo', 'Ali'], hi=(10, 14), c=38), '“1, 2, 3, 4. Ali has **4** more.”')], ('Mo has 3 cubes. Ali has 8. How many more has Ali?', '5', '11'), use=CARS),
    W('9', 'Counted all of Ali’s cars', 'Ali has 9 cars. But 5 of them match Mo’s cars.', '“More” is only the extra cars.', [
        S('Count Ali’s cars', P('nnnnnnnnn', 1, c=38), '“Ali **has** 9. How many **more** than Mo?”'), S('Match the cars', OB((5, 'sq', 'r', 'Mo'), (9, 'sq', 'b', 'Ali'), match=1, z=24), '“These cars have a partner.”'),
        S('Count the cars with no partner', P('mmmmm....|nnnnnnnnn', w={10: '1', 11: '2', 12: '3', 13: '4'}, lab=['Mo', 'Ali'], hi=(10, 14), c=38), '“1, 2, 3, 4. Ali has **4** more.”')], ('Mo has 3 cubes. Ali has 8. How many more has Ali?', '5', '8'), use=CARS),
    W('5', 'Counted the 5 too', 'Counted on from 5 but said 1 at the 5: 5, 6, 7, 8, 9.', 'Start at 5. Say 1 when you land on 6.', [
        S('Start at 5', spot(5, 'Mo'), '“Mo has 5. I start here.”'), S('Jump to 9', hop(5, 9), '“1, 2, 3, **4** jumps.”'),
        S('Check with the cars', P('mmmmm....|nnnnnnnnn', lab=['Mo', 'Ali'], hi=(10, 14), c=38), '“4 extra cars. Ali has **4** more.”')], ('Mo has 3 cubes. Ali has 8. How many more has Ali?', '5', '6'), use='a number line')])]

D['k-missing-number-problems'] = [Q('2 + 7 = 9', '7', [
    W('11', 'Added 2 and 9', 'Put the 2 numbers together: **2 + 9 = 11**. But 9 is all of it.', '9 is all of it. Find the other part.', [
        S('Show 9. 2 are red', P('rryyy|yyyy'), '“**9** in all. **2** are red.”'), S('Hide the yellow part', PW(9, 2, '?'), '“9 is the whole. 2 is a part. What is missing?”'),
        S('Count the yellow part', P('rryyy|yyyy', (2, 1)), '“1, 2, 3, 4, 5, 6, 7. **2 + 7 = 9**.”')], ('3 + ? = 8', '5', '11'), show=2, use=COUNT),
    W('8', 'Counted the 2 too', 'Said 1 at the 2: 2, 3, 4, 5, 6, 7, 8, 9 is 8 numbers.', 'Say 1 when you land on 3.', [
        S('Put a finger on 2', spot(2, 'start'), '“I start here. I did **not** jump yet.”'), S('Jump 1 time', hop(2, 3), '“Jump! I land on 3. That is **1**.”'),
        S('Jump to 9', hop(2, 9), '“**7** jumps. **2 + 7 = 9**.”')], ('3 + ? = 8', '5', '6'), show=2, use=LINE),
    W('9', 'Wrote the total', 'Wrote the 9 again. But we have 2 already.', '2 and how many more make 9?', [
        S('Start with 2', P('rr...|....', 1), '“I have 2. I want 9.”'), S('Put more until 9', P('rryyy|yyyy', 1), '“3, 4, 5, 6, 7, 8, **9**. Stop.”'),
        S('Count only the new ones', P('rryyy|yyyy', (2, 1)), '“I put **7** more. **2 + 7 = 9**.”')], ('3 + ? = 8', '5', '8'), show=2, use=COUNT)])]

D['k-make-doubles'] = [Q('Double 5 is 10', '10', [
    W('6', 'Drew only 1 more star', 'Drew 1 more, not 5 more: **5 + 1 = 6**.', 'Draw the same again: 5 more.', [
        S('Look at 5 and 1', P('*****|*'), '“Are the 2 lines the same?” (No)'), S('Match each star', OB((5, 'star', 'y'), (5, 'star', 'y'), match=1), '“A star for this one, and this one ... **5** more.”'),
        S('Count them all', P('*****|*****', 1), '“1, 2, 3 ... 10. Double 5 is **10**.”')], ('Draw 4 stars. Draw the same again. Double 4 is ?', '8', '5'), use='counters or paper stars'),
    W('5', 'Counted only 1 group', 'Counted the 5 stars that were there. The new stars count too.', 'Count both groups.', [
        S('Show 1 hand', hands(['5']), '“5 fingers.”'), S('Show the other hand', hands(['5', '5 more']), '“The same again. **Double** 5.”'),
        S('Count all the stars', P('*****|*****', 1), '“1, 2, 3 ... 10. Double 5 is **10**.”')], ('Draw 3 stars. Draw the same again. Double 3 is ?', '6', '3'), use='your hands'),
    W('55', 'Wrote 5 two times', 'Wrote 5 and 5 next to each other. But 55 is a much bigger number.', 'Count the stars. Then write.', [
        S('Put 5 in the frame', fr('yyyyy', c=36), '“1 line is full. **5**.”'), S('Put 5 more', fr('yyyyybbbbb', c=36), '“The frame is full. A full frame is **10**.”'),
        S('Count and write', P('*****|*****', 1), '“1, 2, 3 ... 10. Double 5 is **10**.”')], ('Draw 4 stars. Draw the same again. Double 4 is ?', '8', '44'), use='a ten frame and counters')])]

# ================================================================ order and time words
D['k-ordinal-numbers'] = [Q('The 3rd one is the apple', 'the apple', [
    W('Circled 3 things', 'Counted 3, not the 3rd', '3 means 3 things. 3rd means only 1 thing: the one in place 3.', '3rd is 1 thing.', [
        S('Start at the front', queue(['1st']), '“Point to the flag. The bear is **1st**.”'), S('Say each place', queue(['1st', '2nd', '3rd']), '“1st, 2nd, **3rd**. Stop!”'),
        S('Circle only the 3rd', queue(['1st', '2nd', '3rd'], ring=(2,)), '“Only 1 ring. The **apple** is 3rd.”')], ('Put 5 toys in a line. Touch the 2nd one.', '1 toy', '2 toys'), show=2, use='4 toys in a line'),
    W('Circled the ball', 'Started at the wrong place', 'Started at the back: car, apple, ball. Or counted the flag as 1st.', 'Start at the front.', [
        S('Find the front', queue(), '“Where is the front? By the **flag**. The flag is not a toy.”'), S('Touch the 1st one', queue(['1st'], hi=(0,)), '“The **bear** is next to the flag. The bear is 1st.”'),
        S('Go on to the 3rd', queue(['1st', '2nd', '3rd'], ring=(2,)), '“Bear, ball, apple. The **apple** is 3rd.”')], ('In a line: cup (front), pen, book, key. Which is 3rd?', 'the book', 'the pen'), use='4 toys in a line')])]

BA = ['wake up', 'school', 'bed']
D['k-before-and-after'] = [Q('Before school I wake up', 'wake up', [
    W('Circled go to bed', 'Mixed up before and after', 'Going to bed at night comes after school.', 'Before is first. After is later.', [
        S('Put school in the middle', big(scene('school')), '“This is **school**.”'), S('What comes after?', story('school', 'bed', words=['school', 'after']), '“Bed is at night. That is **after** school.”'),
        S('What comes before?', story('wake', 'school', 'bed', words=['before', 'school', 'after'], hi=(0,)), '“**Before** school I **wake up**.”')], ('I wash my hands, eat, then brush my teeth. What is before eat?', 'wash my hands', 'brush my teeth'), show=2, use='3 picture cards'),
    W('Circled both', 'Did not use “before”', 'I do both every day. But only 1 of them comes before school.', 'Which one is first?', [
        S('Show the 2 pictures', XT(0), '“I do both. Which one is in the **morning**?”'), S('Put them in order', story('wake', 'school', 'bed', words=BA), '“Wake up, school, bed.”'),
        S('Point to “before”', story('wake', 'school', words=['before', 'school'], hi=(0,)), '“This one comes first. I **wake up** before school.”')], ('I wash my hands, eat, then brush my teeth. What is before eat?', 'wash my hands', 'both'), use='3 picture cards')])]

WK = ['Sun', 'Mon', 'Tue', 'Wed']
D['k-days-of-the-week'] = [Q('Today is Monday. Tomorrow is Tuesday.', 'Tuesday', [
    W('Circled Sunday', 'Picked yesterday', 'Went back 1 day. Sunday was yesterday.', 'Tomorrow is the next day. Go this way →', [
        S('Find today', cards(WK, (1,), {1: 'today'}), '“Today is **Monday**.”'), S('Find yesterday', cards(WK, (1,), {0: 'yesterday', 1: 'today'}, [(1, 0, 'back')], 100), '“Sunday is **over**. That was yesterday.”'),
        S('Go 1 day on', cards(WK, (1, 2), {1: 'today', 2: 'tomorrow'}, [(1, 2, 'next')], 100), '“Next comes **Tuesday**. That is tomorrow.”')], ('Today is Thursday. What day is tomorrow?', 'Friday', 'Wednesday'), show=2, use='day cards'),
    W('Said Monday', 'Said today again', 'Monday is today. Tomorrow is the day after today.', 'Sleep 1 night. Then it is tomorrow.', [
        S('Point to today', cards(WK, (1,), {1: 'today'}), '“**Today** is now. Today is Monday.”'), S('Go to sleep, wake up', story('bed', 'wake', words=['tonight', 'tomorrow']), '“Sleep. Wake up. Now it is a **new** day.”'),
        S('Move 1 card', cards(WK, (2,), {1: 'today', 2: 'tomorrow'}, [(1, 2, 'next')], 100), '“Tomorrow is **Tuesday**.”')], ('Today is Wednesday. What day is tomorrow?', 'Thursday', 'Wednesday'), show=2, use='day cards')])]

MOS = ['March', 'April', 'May', 'June']
D['k-months-of-the-year'] = [Q('After May comes June', 'June', [
    W('Circled March', 'Mixed up May and March', 'March and May both start with M. March comes before April.', 'Say the months in order.', [
        S('Look at the 2 words', cards(['March', 'May']), '“Both start with M. Are they the same month?” (No)'), S('Put the months in order', cards(MOS, (0, 2)), '“**March**, April, **May**.”'),
        S('Go 1 more', cards(MOS, (3,), arr=[(2, 3, 'next')]), '“March, April, May, **June**.”')], ('What comes after June: July or January?', 'July', 'January'), show=2, use='month cards'),
    W('Said April', 'Went back, not on', 'April comes before May. After means the next one.', 'After: go on 1 month.', [
        S('Find May', cards(MOS, (2,)), '“Put a finger on **May**.”'), S('Say the 2 words', cards(['April', 'May', '?'], (1,), {0: 'before', 2: 'after'}, W=88), '“April is **before** May. What is after?”'),
        S('Go on 1 month', cards(MOS, (3,), arr=[(2, 3, 'next')]), '“After May comes **June**.”')], ('What month comes after August?', 'September', 'July'), show=2, use='month cards'),
    W('Said July', 'Skipped a month', 'Jumped over June. After May is the very next month.', 'Do not skip a card.', [
        S('Touch each card', cards(['April', 'May', 'June', 'July']), '“April, May, June, July.”'), S('Start at May', cards(['April', 'May', 'June', 'July'], (1,), arr=[(1, 2, 'next')]), '“May. Move **1** card.”'),
        S('Say the next month', cards(['April', 'May', 'June'], (2,), {2: 'after'}, W=88), '“After May comes **June**.”')], ('What month comes after August?', 'September', 'October'), use='month cards')])]

# ================================================================ equal groups, teen numbers
D['k-add-equal-groups'] = [Q('2 + 2 + 2 = 6', '2 + 2 + 2 = 6', [
    W('3 + 2 = 5', 'Added the plates', '3 is how many plates. 2 is the candies on 1 plate. We do not add plates and candies.', 'Write 1 number for each plate.', [
        S('Count the candies', plates(2, 2, 2, t='s'), '“3 plates. We want to count the **candies**.”'), S('Write a number for each plate', plates(2, 2, 2, t='s', w=['2', '2', '2']), '“2 here, and 2 here, and 2 here.”'),
        S('Add the 2s', P('ss ss ss', 1, c=42), '“**2 + 2 + 2 = 6**. 6 candies.”')], ('Draw 4 plates with 2 dots each. Write the sentence.', '2 + 2 + 2 + 2 = 8', '4 + 2 = 6'), use=PLATES),
    W('2 + 2 = 4', 'Missed 1 plate', 'Added only 2 of the 3 plates.', '3 plates: write 2 three times.', [
        S('Touch 2 plates', plates(2, 2, 2, t='s', w=['2', '2', ''], hi=(2,)), '“2 and 2. Is a plate left?” (Yes)'), S('Write a 2 for each plate', plates(2, 2, 2, t='s', w=['2', '2', '2']), '“3 plates, so **three** 2s.”'),
        S('Count all the candies', P('ss ss ss', 1, c=42), '“**2 + 2 + 2 = 6**.”')], ('Draw 4 plates with 2 dots each. Write the sentence.', '2 + 2 + 2 + 2 = 8', '2 + 2 + 2 = 6'), use=PLATES),
    W('3 + 3 = 6', 'Right total, wrong groups', '6 is right. But 3 + 3 is 2 plates with 3 candies.', 'Say what is on each plate.', [
        S('Show 3 + 3', plates(3, 3, t='s', w=['3', '3']), '“2 plates with 3. Is this our picture?” (No)'), S('Look at our picture', plates(2, 2, 2, t='s', w=['2', '2', '2']), '“3 plates. **2** on each plate.”'),
        S('Write what you see', E('**2 + 2 + 2 = 6**'), '“2 and 2 and 2 make 6.”')], ('Draw 4 plates with 2 dots each. Write the sentence.', '2 + 2 + 2 + 2 = 8', '4 + 4 = 8'), use=PLATES)])]

T10, S6 = 'r' * 10, 'r' * 6
D['k-add-ones-using-number-bonds'] = [Q('16 + 3 = 19', '19', [
    W('9', 'Forgot the ten', 'Added **6 + 3 = 9** and forgot the full frame. 16 has 1 ten.', 'Do not forget the 10.', [
        S('Show 16', fr(T10, S6, lab=['10', '6']), '“16 is **10** and 6.”'), S('Put 3 more', fr(T10, S6 + 'yyy', lab=['10', '9']), '“6 and 3 make 9. The **10** is still here.”'),
        S('Put them together', PW(19, 10, 9), '“10 and 9 make 19. **16 + 3 = 19**.”')], ('14 + 5 =', '19', '9'), use=FR2),
    W('18', 'Counted the 16 again', 'Counted on but said 16 first: 16, 17, 18.', 'Start at 16. The next one is 17.', [
        S('Say 16', fr(T10, S6, lab=['10', '6']), '“I have **16** already.”'), S('Put 1 more', fr(T10, S6 + 'y', num=(16, 17)), '“The next one is **17**.”'),
        S('Put 2 more', fr(T10, S6 + 'yyy', num=(16, 17)), '“17, 18, 19. **16 + 3 = 19**.”')], ('14 + 5 =', '19', '18'), show=2, use=FR2),
    W('109', 'Wrote 10, then 9', '10 and 9 is right. But 10 and 9 is written 19.', '1 ten and 9 ones is 19.', [
        S('Look at the frames', fr(T10, S6 + 'yyy', lab=['1 ten', '9 ones']), '“1 ten and 9 ones.”'), S('Put 9 on the 0', nums('10', '9', '19', hi=(2,)), '“The 9 goes **on top of** the 0.”'),
        S('Write it', V(['1', '9']), '“1 ten, 9 ones. It is **19**.”')], ('14 + 5 =', '19', '109'), use='2 ten frames and number cards')])]

STR = 'base-ten blocks and 2 straws'
D['k-compare-any-two-numbers'] = [Q('9 tens > 2 tens', '>', [
    W('=', 'Looked only at “tens”', 'Both say tens. But 9 tens and 2 tens are not the same.', 'How many tens? Count them.', [
        S('Make 9 tens', B(90), '“1, 2, 3 ... **9** tens.”'), S('Make 2 tens next to it', cmpr(90, 20, w=('9 tens', '2 tens')), '“Are they the same?” (No)'),
        S('Open the sign to 9 tens', cmpr(90, 20, '>', w=('9 tens', '2 tens')), '“9 tens is **greater than** 2 tens.”')], ('6 tens ? 3 tens', '>', '='), use=STR)], short='9 tens and 2 tens'),
    Q('70 < 80', '<', [
    W('>', 'Turned the sign around', 'Put the open side next to 70. But 80 is greater.', 'The open side is next to 80.', [
        S('Make 70 and 80', cmpr(70, 80), '“Which is greater? **80**.”'), S('Open the sign to 80', cmpr(70, 80, '<'), '“The **open** side is next to 80.”'),
        S('Read it', E('70 ((<)) 80'), '“70 is **less than** 80.”')], ('50 ? 90', '<', '>'), use=STR),
    W('=', 'Looked only at the 0', 'Both end in 0. But 7 tens and 8 tens are not the same.', 'Look at the tens first.', [
        S('Look at the tens', V(['7', '0'], ['8', '0'], hi=0), '“**7** tens. **8** tens.”'), S('Make both', cmpr(70, 80), '“8 tens has 1 more. It is **not** equal.”'),
        S('Write the sign', cmpr(70, 80, '<'), '“70 is less than 80. I write **<**.”')], ('40 ? 60', '<', '='), use=STR)], short='70 and 80')]

D['k-compare-numbers-with-the-same-number-of-tens'] = [Q('85 < 87', '<', [
    W('>', 'Turned the sign around', 'Put the open side next to 85. But 87 is greater.', 'The open side is next to 87.', [
        S('Make 85 and 87', cmpr(85, 87), '“8 tens. 8 tens. Same! Look at the **ones**.”'), S('Compare the ones', cmpr(85, 87, '<', 'o', ('5 ones', '7 ones')), '“7 is more. The **open** side is next to 7.”'),
        S('Read it', E('85 ((<)) 87'), '“85 is **less than** 87.”')], ('62 ? 68', '<', '>'), use=STR),
    W('=', 'Looked only at the tens', 'Both have 8 tens. But the ones are not the same: 5 and 7.', 'Same tens? Look at the ones.', [
        S('Look at the tens', V(['8', '5'], ['8', '7'], hi=0), '“8 tens and 8 tens. **Same**.”'), S('Look at the ones', V(['8', '5'], ['8', '7'], hi=1), '“5 ones and 7 ones. **Not** the same.”'),
        S('Write the sign', cmpr(85, 87, '<'), '“85 is less than 87. I write **<**.”')], ('62 ? 68', '<', '='), use=STR)], short='85 and 87'),
    Q('99 > 91', '>', [
    W('<', 'Copied the sign above', 'Wrote < again. But this time the greater number comes first.', 'Look at both numbers each time.', [
        S('Make 99 and 91', cmpr(99, 91), '“9 tens. 9 tens. Same! Look at the **ones**.”'), S('Compare the ones', cmpr(99, 91, '>', 'o', ('9 ones', '1 one')), '“9 is more. The **open** side is next to 9.”'),
        S('Read it', E('99 ((>)) 91'), '“99 is **greater than** 91.”')], ('First 62 ? 64. Then 78 ? 73.', '<, then >', '<, then <'), use=STR)], short='99 and 91')]

# ================================================================ counting in 2s, 5s and 10s
D['k-count-in-2s'] = [Q('8, 10, 12, 14, 16, 18', '12, 14, 18', [
    W('12, 13, 18', 'Went on in 1s', 'Went from 10 to 12, then said 13. That is only 1 more.', 'Every jump is 2.', [
        S('Put counters in 2s', P('rr rr rr', w={1: '2', 3: '4', 5: '6'}), '“2, 4, 6. I say a number for each **pair**.”'), S('Jump 2 from 12', NL(8, 18, 1, W=290, j=[(10, 12, '+ 2'), (12, 14, '+ 2')]), '“12. Jump over 13. Land on **14**.”'),
        S('Fill the track', track([8, 10, 12, 14, 16, 18], (2, 3, 5)), '“8, 10, **12, 14**, 16, **18**.”')], ('Count in 2s: 4, 6, ?, ?, 12', '8, 10', '8, 9'), use='counters in pairs')], short='Count on in 2s'),
    Q('20, 18, 16, 14, 12', '16, 14', [
    W('20, 22', 'Counted up, not back', 'Added 2 after 18. But the numbers go down.', '20, 18: it gets smaller.', [
        S('Look at 20 and 18', track([20, 18, '?', '?', 12], (0, 1)), '“20, then 18. Smaller. We go **back**.”'), S('Jump back 2', NL(12, 20, 1, W=280, j=[(20, 18, '− 2'), (18, 16, '− 2')]), '“18. Back 2. I land on **16**.”'),
        S('Go back 2 again', track([20, 18, 16, 14, 12], (2, 3)), '“20, 18, **16, 14**, 12.”')], ('Count back in 2s: 14, 12, ?, ?, 6', '10, 8', '14, 16'), use=LINE),
    W('17, 16', 'Went back in 1s', 'Took away 1 each time, not 2.', 'Take away 2 each time.', [
        S('Show 18 in 2s', P('rr rr rr|rr rr rr|rr rr rr', c=34), '“18 counters. All in **pairs**.”'), S('Take 1 pair away', P('rr rr rr|rr rr rr|rr rr rr', x=2, c=34), '“Take away **2**. 16 are left.”'),
        S('Fill the track', track([20, 18, 16, 14, 12], (2, 3)), '“20, 18, **16, 14**, 12.”')], ('Count back in 2s: 14, 12, ?, ?, 6', '10, 8', '11, 10'), use='counters in pairs')], short='Count back in 2s')]

D['k-count-in-5s'] = [Q('10, 15, 20, 25, 30', '20, 30', [
    W('16, 26', 'Counted on by 1', 'Said the very next number: 16 after 15, and 26 after 25.', 'Every jump is 5: 1 more hand.', [
        S('Count in hands', hands([5, 10, 15]), '“5, 10, 15. 1 hand is **5**.”'), S('Show 1 more hand', hands([5, 10, 15, 20]), '“1 more hand. 5 more. **20**.”'),
        S('Fill the track', track([10, 15, 20, 25, 30], (2, 4)), '“10, 15, **20**, 25, **30**.”')], ('Count in 5s: 20, 25, ?, 35, ?', '30, 40', '26, 36'), use='your hands'),
    W('19, 29', 'Counted the 15 too', 'Counted 5 numbers but began with 15: 15, 16, 17, 18, 19.', 'Say 1 when you land on 16.', [
        S('Start at 15', NL(14, 21, 1, W=280, m=[(15, 'start', 'r')]), '“I am on 15. I did **not** jump yet.”'), S('Count 5 jumps', NL(14, 21, 1, W=280, j=[(15 + i, 16 + i, str(i + 1)) for i in range(5)]), '“1, 2, 3, 4, 5. I land on **20**.”'),
        S('Look at the last digit', track([10, 15, 20, 25, 30], (2, 4)), '“0, 5, 0, 5, 0. So **20** and **30**.”')], ('Count in 5s: 20, 25, ?, 35, ?', '30, 40', '29, 39'), use=LINE)])]

D['k-count-in-coins'] = [Q('5 coins of 10 dh are 50 dirhams', '50 dirhams', [
    W('5', 'Counted the coins', 'There are 5 coins. But each coin is worth 10 dirhams.', '1 coin is 10. Count in 10s.', [
        S('Look at 1 coin', SV(120, 110, coin(60, 55, 10, 50)), '“How many coins? 1. How much is it? **10** dirhams.”'), S('Put 10 counters for 1', MM((SV(64, 64, coin(32, 32, 10, 28)), '1 coin'), (fr('yyyyyyyyyy'), '10 dirhams')), '“This 1 coin is the same as **10**.”'),
        S('Count in 10s', coins(5, [10, 20, 30, 40, 50]), '“10, 20, 30, 40, **50** dirhams.”')], ('Draw 4 coins of 10 dh. What is the total?', '40 dirhams', '4'), show=2, use='10 dirham coins'),
    W('14', 'Said 10, then counted in 1s', 'Started with 10, then went on: 11, 12, 13, 14.', 'Each coin is 10 more.', [
        S('Touch 2 coins', coins(2, [10, 20]), '“10 and 10 more is **20**. Not 11.”'), S('Show the tens', B(50), '“1 ten for each coin. **5** tens.”'),
        S('Count in 10s', coins(5, [10, 20, 30, 40, 50]), '“10, 20, 30, 40, **50** dirhams.”')], ('Draw 4 coins of 10 dh. What is the total?', '40 dirhams', '13'), show=2, use='10 dirham coins and tens'),
    W('40', 'Missed 1 coin', 'Counted in 10s, but 1 coin got no number.', 'Touch every coin.', [
        S('Put the coins in a line', coins(5), '“Start here. Go this way.”'), S('Move each coin', coins(5, [10, 20, 30, 40]), '“10, 20, 30, 40. Is a coin left?” (Yes)'),
        S('Count the last coin', coins(5, [10, 20, 30, 40, 50]), '“40 ... **50** dirhams.”')], ('Draw 6 coins of 10 dh. What is the total?', '60 dirhams', '50'), show=2, use='10 dirham coins')])]

# ================================================================ halves and fourths
UN, EQ = dict(v=(.25,), w=100, H=100, fill='#8EC5EE'), dict(v=(.5,), w=100, H=100, fill='#8EC5EE')
D['k-equal-parts'] = [Q('B has equal parts', 'B', [
    W('Circled A', 'Saw 2 parts', 'A has 2 parts. But 1 part is small and 1 part is big.', 'Equal parts are the same size.', [
        S('Look at A', MM((cut(**UN, lab={(1, 0): 'big'}), 'A')), '“2 parts. Are they the same size?” (No)'), S('Fold A on the line', MM((parts2(25, 75), 'A: not the same')), '“The small part does **not** cover the big part.”'),
        S('Compare A and B', MM((cut(**UN), 'A: not equal'), (cut(**EQ), 'B: equal')), '“In B the 2 parts are the same. **B** has equal parts.”')], ('Fold a paper near the edge. Open it. Are the 2 parts equal?', 'No', 'Yes'), use=PAPER),
    W('Circled both', 'Counted 2 and 2', 'Both shapes have 2 parts. But only 1 shape has parts of the same size.', 'Do not only count. Look at the size.', [
        S('Look at both', MM((cut(**UN), 'A'), (cut(**EQ), 'B')), '“2 parts here. 2 parts here. Now look at the **size**.”'), S('Put 1 part on the other', MM((parts2(25, 75), 'A'), (parts2(50, 50), 'B')), '“A: a piece is left. B: they **match**.”'),
        S('Circle 1 shape', MM((cut(**EQ, lab={(0, 0): '1', (1, 0): '2'}), 'B: same size')), '“Only **B** has equal parts.”')], ('Fold paper 1 in the middle, paper 2 near the edge. Which is equal?', 'paper 1', 'both'), use=PAPER)])]

H20 = 'rrrrrrrrrr|rrrrrrrrrr'
D['k-find-a-half-of-a-quantity'] = [Q('Half of 20 is 10', '10', [
    W('20', 'Counted all of them', 'Counted all the counters. Half is only 1 of the 2 equal groups.', 'Make 2 equal groups. Count 1.', [
        S('Look at all 20', P(H20, c=30), '“20 is **all** of them.”'), S('Share them on 2 plates', plates(10, 10), '“1 here, 1 here ... 2 **equal** groups.”'),
        S('Count 1 plate', plates(10, 10, num=1, hi=(0,)), '“1 plate has 10. Half of 20 is **10**.”')], ('Put out 8 counters. Half of 8 is ?', '4', '8'), show=2, use='20 counters and 2 plates'),
    W('2', 'Counted the groups', 'There are 2 groups. But half is how many are **in** 1 group.', 'Count in 1 group.', [
        S('Count the groups', plates(10, 10, w=['1', '2']), '“2 groups. That is not the answer yet.”'), S('Cover 1 group', plates(10, num=1), '“Look only at **1** group. How many?”'),
        S('Say half', plates(10, 10, w=['10', '10']), '“10 and 10. Half of 20 is **10**.”')], ('Put out 8 counters. Half of 8 is ?', '4', '2'), use='20 counters and 2 plates')], short='Half of 20'),
    Q('4 is half of 8', '8', [
    W('2', 'Found half of 4', 'Split the 4. But 4 is already the half.', '4 is 1 half. Add the other half.', [
        S('Show 1 half', plates(4, 0, w=['4', '?']), '“This is half. **4**. What is on the other plate?”'), S('Make the other half', plates(4, 4, w=['4', '4']), '“2 halves are the same. 4 and **4**.”'),
        S('Count them all', plates(4, 4, num=2), '“1, 2, 3 ... 8. 4 is half of **8**.”')], ('2 is half of ?', '4', '1'), use='counters and 2 plates')], short='4 is half of')]

RB = '#CFE3F5'
D['k-find-a-half-of-an-object-or-a-shape'] = [Q('Half: a line in the middle', 'a line through the middle', [
    W('Drew near the edge', 'The 2 parts are not equal', 'Made 2 parts, but 1 is small and 1 is big. Halves are the same size.', 'The line goes in the middle.', [
        S('Look at the 2 parts', cut(v=(.2,), fill=RB, lab={(1, 0): 'big'}), '“1 small part, 1 big part. **Not** halves.”'), S('Fold the paper', cut(v=(.5,), fill=RB, red='v'), '“Put the 2 sides together. Press. The fold is in the **middle**.”'),
        S('Draw on the fold', cut(v=(.5,), fill=RB, lab={(0, 0): 'half', (1, 0): 'half'}), '“2 parts, the same size. A line in the **middle**.”')], ('Draw a circle. Draw a line to split it in half.', '2 equal parts', '1 small, 1 big part'), use=PAPER),
    W('Drew 2 lines', 'Made 3 parts', 'Thought half is 2, so drew 2 lines. 2 lines make 3 parts.', 'Half: 2 parts, 1 line.', [
        S('Count the parts', cut(v=(1 / 3, 2 / 3), fill=RB, lab={(0, 0): '1', (1, 0): '2', (2, 0): '3'}), '“1, 2, 3 parts. Halves are only **2** parts.”'), S('Fold 1 time', cut(v=(.5,), fill=RB, red='v'), '“1 fold. **1** line.”'),
        S('Count again', cut(v=(.5,), fill=RB, lab={(0, 0): '1', (1, 0): '2'}), '“1, 2. 2 equal parts. 1 line in the **middle**.”')], ('Draw a square. Split it in half.', '1 line, 2 parts', '2 lines, 3 parts'), use=PAPER)])]

D['k-find-a-quarter-of-a-quantity'] = [Q('A fourth of 16 is 4', '4', [
    W('8', 'Made 2 groups', 'Shared into 2 groups. That is half. A fourth needs 4 groups.', 'Fourth: 4 equal groups.', [
        S('Look at 2 groups', plates(8, 8), '“2 groups of 8. This is **half**.”'), S('Get 4 plates', plates(0, 0, 0, 0, w=['1', '2', '3', '4']), '“A fourth: we need **4** plates.”'),
        S('Share the 16', plates(4, 4, 4, 4, num=1), '“4 on each plate. A fourth of 16 is **4**.”')], ('Put out 8 counters. A fourth of 8 is ?', '2', '4'), show=2, use='16 counters and 4 plates'),
    W('16', 'Counted all of them', 'Counted all the counters. A fourth is only 1 of the 4 groups.', 'Share. Then count 1 plate.', [
        S('Look at all 16', P('rrrrrrrr|rrrrrrrr', c=36), '“16 is **all** of them.”'), S('Share on 4 plates', plates(4, 4, 4, 4), '“1 here, 1 here, 1 here, 1 here ... all gone.”'),
        S('Count 1 plate', plates(4, 4, 4, 4, num=1, hi=(0,)), '“1 plate is a fourth. A fourth of 16 is **4**.”')], ('Put out 12 counters. A fourth of 12 is ?', '3', '12'), show=2, use='16 counters and 4 plates')])]

Q4 = dict(v=(.5,), h=(.5,))
D['k-find-a-quarter-of-an-object-or-a-shape'] = [Q('4 equal parts, 1 colored', '4 equal parts, 1 colored', [
    W('Drew 4 unequal parts', 'The parts are not equal', 'Made 4 parts, but some are big and some are small.', 'Fold 2 times: 4 equal parts.', [
        S('Look at the parts', cut(v=(.12, .24, .36), lab={(3, 0): 'big'}), '“4 parts. Are they the same size?” (No)'), S('Fold in half, then again', cut(**Q4, red='vh'), '“Fold. Fold again. Open it. **4** parts, all the same.”'),
        S('Color 1 part', cut(**Q4, on=[(0, 0)]), '“4 equal parts. I color **1**. That is a fourth.”')], ('Draw a square. Split it into 4 equal parts.', '4 same parts', '1 big, 3 small parts'), use=PAPER),
    W('Colored all 4 parts', 'Thinks a fourth is 4', 'Heard “four” and colored 4 parts. A fourth is 1 of the 4 parts.', 'A fourth is 1 part.', [
        S('Count the parts', cut(**Q4, lab={(0, 0): '1', (1, 0): '2', (0, 1): '3', (1, 1): '4'}), '“1, 2, 3, 4. 4 equal parts.”'), S('Give 1 part to a friend', cut(**Q4, on=[(1, 0)]), '“1 part for you. That is **a fourth**.”'),
        S('Compare', MM((cut(**Q4, w=100, on=[(0, 0), (1, 0), (0, 1), (1, 1)]), 'all'), (cut(**Q4, w=100, on=[(0, 0)]), 'a fourth')), '“4 equal parts. I color only **1**.”')], ('Draw a circle in 4 equal parts. Color a fourth.', '1 part colored', '4 parts colored'), use=PAPER)], short='Color a fourth'),
    Q('Yes. 1 of 4 equal parts.', 'Yes', [
    W('Circled No', 'Saw only 1 colored part', 'Saw 1 colored part and thought that a fourth must be 4 parts.', '1 of 4 equal parts is a fourth.', [
        S('Count all the parts', cut(**Q4, w=110, H=110, lab={(0, 0): '1', (1, 0): '2', (0, 1): '3', (1, 1): '4'}), '“4 parts. All the **same size**.”'), S('Count the colored part', cut(**Q4, w=110, H=110, on=[(1, 0)]), '“**1** part is colored.”'),
        S('Say it', FR((1, 4, '1/4')), '“1 of 4 equal parts is a fourth. **Yes**.”')], ('Draw a circle in 4 equal parts. Color 1. Is a fourth colored?', 'Yes', 'No'), use=PAPER)], short='Is it a fourth?')]

# ================================================================ time units, sharing and grouping
UNITS = lambda *h: TB(['seconds', 'jump'], ['minutes', 'brush teeth'], ['hours', 'sleep'], z=25, hi=list(h))
D['k-hours-minutes-and-seconds'] = [Q('Jump 1 time: seconds', 'seconds', [
    W('Circled minutes', 'Thinks short is minutes', 'A jump is short. But a minute is long: you can jump many times in 1 minute.', '1 jump is seconds.', [
        S('Jump and count', jump('1 ... done!'), '“Jump 1 time. I count: 1. **Done!**”'), S('Now brush your teeth', MM((jump(), 'seconds'), (brush(), 'minutes')), '“That takes much longer. That is **minutes**.”'),
        S('Match the words', UNITS((0, 0), (0, 1)), '“1 jump takes **seconds**.”')], ('Clap 1 time. Seconds, minutes or hours?', 'seconds', 'minutes'), use='a clock with a second hand'),
    W('Circled hours', 'Does not know the word', 'An hour is very long. We sleep for hours.', 'Hours are long. Seconds are short.', [
        S('Show something long', MM((big(scene('bed')), 'hours')), '“We sleep all night. That is **hours**.”'), S('Jump 1 time', jump('seconds'), '“Is that as long as a night?” (No)'),
        S('Match the words', UNITS((0, 0), (0, 1)), '“Short: **seconds**. 1 jump takes seconds.”')], ('Say your name. Seconds, minutes or hours?', 'seconds', 'hours'), use='3 picture cards')], short='Jump 1 time'),
    Q('1 minute is 60 seconds: True', 'True', [
    W('Circled False', 'Does not know 60 seconds', 'Does not know that 1 minute is 60 seconds, or thinks 60 is too many.', '1 time round is 60 seconds.', [
        S('Watch the thin hand', sweep(), '“It goes round 1 time. We count: 1, 2, 3 ...”'), S('Count to 60', HC(1, 60, hi=[60]), '“1 number for each second. We stop at **60**.”'),
        S('Say it', E('1 minute', '= **60 seconds**'), '“It is **True**.”')], ('True or false: 60 seconds make 1 minute.', 'True', 'False'), show=0, use='a clock with a second hand')], short='1 minute')]

R15 = 'rrrrr|rrrrr|rrrrr'; RING = [(0, 0, 5), (1, 0, 5), (2, 0, 5)]
D['k-make-equal-groups-grouping'] = [Q('15 counters: 3 groups of 5', '3', [
    W('15', 'Counted the counters', '15 is all the counters. The question asks for the groups.', 'Count the rings.', [
        S('Circle 5 counters', P(R15, w={0: '1', 1: '2', 2: '3', 3: '4', 4: '5'}, ring=RING[:1], c=36), '“1, 2, 3, 4, 5. Ring! That is **1** group.”'), S('Circle the rest', P(R15, ring=RING, c=42), '“5 more, ring. 5 more, ring.”'),
        S('Count the rings', plates(5, 5, 5, w=['1', '2', '3']), '“1, 2, 3. **3** groups of 5.”')], ('Put out 8 counters. Make groups of 2. How many groups?', '4', '8'), show=2, use='15 counters and string'),
    W('5', 'Wrote the size of a group', 'Each group has 5. Or circled down, in 3s: that makes 5 groups of 3.', '5 in each group. How many groups?', [
        S('Look at 1 group', P('rrrrr', 1, ring=RING[:1]), '“**5** is in 1 group.”'), S('Circle all the 5s', P(R15, ring=RING, c=42), '“Go **across**. Every ring has 5.”'),
        S('Count the groups', plates(5, 5, 5, w=['1', '2', '3']), '“1, 2, 3. There are **3** groups of 5.”')], ('Put out 8 counters. Make groups of 2. How many groups?', '4', '2'), show=2, use='15 counters and string')])]

D['k-make-equal-groups-sharing'] = [Q('12 shared into 3 groups: 4 each', '4', [
    W('3', 'Wrote how many groups', '3 is the number of plates. The question asks how many on each plate.', 'In each group: count on 1 plate.', [
        S('Count the plates', plates(0, 0, 0, w=['1', '2', '3']), '“**3** plates. That is 3 groups.”'), S('Share 12 counters', plates(4, 4, 4), '“1 for you, 1 for you, 1 for you ... all gone.”'),
        S('Count 1 plate', plates(4, 4, 4, num=1, hi=(0,)), '“1, 2, 3, 4. **4** in each group.”')], ('Share 8 counters into 2 groups. How many in each?', '4', '2'), show=2, use='12 counters and 3 plates'),
    W('12', 'Wrote all the counters', '12 is all of them. Each plate gets only some.', 'Share first. Then count 1 plate.', [
        S('Count them all', P('rrrrrr|rrrrrr', 1, c=40), '“12 counters **in all**.”'), S('Share 1 at a time', plates(1, 1, 1), '“1, 1, 1. Then 1, 1, 1 again.”'),
        S('Count 1 plate', plates(4, 4, 4, num=1, hi=(0,)), '“**4** in each group.”')], ('Share 8 counters into 2 groups. How many in each?', '4', '8'), show=2, use='12 counters and 3 plates'),
    W('5', 'Did not share equally', 'Put 5, 4 and 3 on the plates and wrote 5. The groups must be equal.', 'Every plate gets the same.', [
        S('Look at 5, 4 and 3', plates(5, 4, 3, w=['5', '4', '3']), '“Is this fair?” (No)'), S('Move 1 counter', plates(4, 4, 4, w=['4', '4', '4']), '“1 goes from here to there. Now all are the **same**.”'),
        S('Check', plates(4, 4, 4, num=1), '“4, 4, 4. **4** in each group.”')], ('Share 8 counters into 2 groups. How many in each?', '4', '5'), use='12 counters and 3 plates')])]

# ================================================================ length, halves and fourths of groups
def ruler(end=11, hi=None, start=0, n=15):
    """The straw and ruler of the exit slide. hi = a number in a red ring, start = 1 a red ring at 0."""
    c = 21; X = lambda i: 20 + i * c; s = rect(X(0), 6, end * c, 18, '#8DBB8F') + ''.join(ln(X(0) + 8 + i * 14, 22, X(0) + 14 + i * 14, 8, '#fff', 3) for i in range(int((end * c - 16) / 14)))
    s += ln(X(0), 26, X(0), 48, RED, 2.6, '5 4') + ln(X(end), 26, X(end), 48, RED, 2.6, '5 4') + rect(6, 48, n * c + 28, 52, '#FFF1B8', 2.6)
    for i in range(n + 1): s += ln(X(i), 50, X(i), 66, INK, 2.2) + tx(X(i), 87, i, 13.5, INK)
    for q in ([hi] if hi is not None else []) + ([0] if start else []): s += circ(X(q), 82, 11.5, 'none', 2.6, RED)
    return SV(n * c + 42, 104, s)
D['k-measure-length-in-centimetres'] = [Q('The straw is 11 cm long', '11', [
    W('12', 'Read 1 number too far', 'Read the number after the end. Or said 1 at the 0.', 'Go down from the end of the straw.', [
        S('Check the start', ruler(start=1), '“The straw starts at **0**. Good.”'), S('Go down from the end', ruler(hi=11), '“Put a finger on the end. Go **down**. Read it: 11.”'),
        S('Count the spaces', NL(0, 11, 1, W=290, j=[(i, i + 1, str(i + 1)) for i in range(11)]), '“11 jumps. The straw is **11** cm long.”')], ('Put a straw on a ruler from 0 to 7. How long is it?', '7 cm', '8 cm'), use='a straw and a ruler'),
    W('15', 'Read the end of the ruler', '15 is how long the ruler is. The straw stops before it.', 'Look at the end of the straw.', [
        S('Touch the end of the ruler', ruler(hi=15), '“The ruler goes to 15. Does the straw?” (No)'), S('Touch the end of the straw', ruler(hi=11), '“The straw stops **here**.”'),
        S('Read the number', LB(('ruler', 15, 'y', '15 cm'), ('straw', 11, 'g', '11 cm')), '“The straw is **11** cm long.”')], ('A pen goes from 0 to 9 on a 15 cm ruler. How long is it?', '9 cm', '15 cm'), use='a straw and a ruler')])]

D['k-recognise-a-half-of-a-quantity'] = [Q('2 equal groups of 6: each is half', 'Yes', [
    W('Circled No', 'Did not count each group', 'Did not check that the 2 groups are the same.', 'Same and same: each one is half.', [
        S('Count group 1', plates(6, 6, t='g', w=['6', '?'], hi=(0,)), '“1, 2, 3, 4, 5, **6**.”'), S('Match the 2 groups', OB((6, 'c', 'g'), (6, 'c', 'g'), match=1), '“Every grape has a partner. The groups are **equal**.”'),
        S('Say it', plates(6, 6, t='g', w=['half', 'half']), '“2 equal groups. Each group is half. **Yes**.”')], ('Make 2 groups of 5 cubes. Is each group half?', 'Yes', 'No'), use='12 counters'),
    W('Said half is 2', 'Counted the groups', 'There are 2 groups. But half is how many are in 1 group.', 'Half is what is in 1 group.', [
        S('Count the groups', plates(6, 6, t='g', w=['1', '2']), '“2 groups. Halves are **2 equal groups**.”'), S('Count in 1 group', plates(6, t='g', num=1), '“1, 2, 3, 4, 5, 6. This is **1 half**.”'),
        S('Say it', plates(6, 6, t='g', w=['6', '6']), '“Half of 12 is 6. Is each group half? **Yes**.”')], ('Make 2 groups of 4 cubes. What is half of 8?', '4', '2'), use='12 counters')])]

D['k-recognise-a-half-of-an-object-or-a-shape'] = [Q('B shows a half', 'B', [
    W('Circled A', 'Did not check the size', 'A has 1 colored part. But the 2 parts are not the same size.', 'Half: 2 parts, the same size.', [
        S('Look at A', MM((disc(.75, w=('big', '')), 'A')), '“A small part and a big part. **Not** the same.”'), S('Fold a paper circle', MM((disc(.5, 0), 'fold in the middle')), '“The 2 sides meet. The line is in the **middle**.”'),
        S('Find the same line', MM((disc(.5), 'B')), '“The line is in the middle. **B** shows a half.”')], ('Draw a circle. Draw a line near the edge. Is 1 part a half?', 'No', 'Yes'), show=2, use='a paper circle'),
    W('Circled both', 'Saw 1 colored part in both', 'Both have 2 parts and 1 is colored. But only B has equal parts.', '1 colored part is not always half.', [
        S('Look at both', MM((disc(.75), 'A'), (disc(.5), 'B')), '“1 colored part here, and here. Are they the same?” (No)'), S('Compare the 2 sides', MM((disc(.75, w=('big', '')), 'A: not equal'), (disc(.5), 'B: equal')), '“In A they are not the same. In B they **are**.”'),
        S('Circle 1 shape', MM((disc(.5, w=('half', 'half')), 'B')), '“Only **B** shows a half.”')], ('Circle 1: a line in the middle. Circle 2: near the edge. Which is half?', 'circle 1', 'both'), use='2 paper circles')])]

P20 = lambda **k: plates(5, 5, 5, 5, **k)
D['k-recognise-a-quarter-of-a-quantity'] = [Q('A fourth of 20 is 5', '5', [
    W('4', 'Counted the groups', 'There are 4 groups. But a fourth is how many are in 1 group.', 'A fourth is what is in 1 group.', [
        S('Count the plates', P20(w=['1', '2', '3', '4']), '“4 equal groups. So these are **fourths**.”'), S('Look at 1 plate', P20(hi=(0,)), '“**1** plate is a fourth.”'),
        S('Count on 1 plate', plates(5, num=1), '“1, 2, 3, 4, 5. A fourth of 20 is **5**.”')], ('Make 4 groups of 3 counters. A fourth of 12 is ?', '3', '4'), show=2, use=PLATES),
    W('20', 'Counted all of them', 'Counted every plate. A fourth is only 1 plate.', 'Count only 1 plate.', [
        S('Count them all', P20(num=2), '“20 is **all** of them. That is not a fourth.”'), S('Take 1 plate', P20(hi=(0,)), '“4 plates. I take **1**. That is a fourth.”'),
        S('Count on this plate', plates(5, num=1), '“1, 2, 3, 4, 5. A fourth of 20 is **5**.”')], ('Make 4 groups of 3 counters. A fourth of 12 is ?', '3', '12'), show=2, use=PLATES),
    W('10', 'Counted 2 plates', '2 of the 4 plates is half. A fourth is 1 plate.', 'Half: 2 plates. A fourth: 1 plate.', [
        S('Take 2 plates', P20(hi=(0, 1)), '“2 of 4 plates. That is **half**.”'), S('Take 1 plate', P20(hi=(0,)), '“1 of 4 plates. That is **a fourth**.”'),
        S('Count on this plate', plates(5, num=1), '“1, 2, 3, 4, 5. A fourth of 20 is **5**.”')], ('Make 4 groups of 3 counters. A fourth of 12 is ?', '3', '6'), use=PLATES)])]

SA, SB = dict(v=(.3,), h=(.3,), w=100, H=100), dict(v=(.5,), h=(.5,), w=100, H=100)
D['k-recognise-a-quarter-of-an-object-or-a-shape'] = [Q('B is split into fourths', 'B', [
    W('Circled A', 'Saw 4 parts', 'A has 4 parts. But they are not the same size.', 'Fourths: 4 parts, the same size.', [
        S('Look at A', MM((cut(**SA, lab={(1, 1): 'big'}), 'A')), '“4 parts. 1 is big, 1 is very small. **Not** equal.”'), S('Fold a paper 2 times', MM((cut(**SB, red='vh'), 'fold, fold')), '“Fold in the middle. Fold again. All the **same**.”'),
        S('Find the same lines', MM((cut(**SB), 'B: 4 equal parts')), '“**B** is split into fourths.”')], ('Draw a square with 1 big part and 3 small parts. Is it in fourths?', 'No', 'Yes'), show=2, use='a paper square'),
    W('Circled both', 'Counted 4 and 4', 'Both have 4 parts. But only B has equal parts.', 'Count, then look at the size.', [
        S('Count the parts', MM((cut(**SA), 'A: 4 parts'), (cut(**SB), 'B: 4 parts')), '“4 parts and 4 parts. Now look at the **size**.”'), S('Color 1 part in each', MM((cut(**SA, on=[(0, 0)]), 'A: too small'), (cut(**SB, on=[(0, 0)]), 'B: a fourth')), '“In A this part is smaller than the others.”'),
        S('Circle 1 shape', MM((cut(**SB, lab={(0, 0): '1', (1, 0): '2', (0, 1): '3', (1, 1): '4'}), 'B: 4 equal parts')), '“Only **B** is split into fourths.”')], ('Paper 1: 4 equal parts. Paper 2: 1 big, 3 small. Which is in fourths?', 'paper 1', 'both'), use='2 paper squares')], short='Which shape?'),
    Q('Fourths are 4 equal parts', '4', [
    W('Circled 2', 'Mixed up half and fourth', '2 equal parts are halves. Fourths are 4 equal parts.', 'Fourth sounds like four.', [
        S('Fold 1 time', cut(v=(.5,), w=110, H=110, lab={(0, 0): '1', (1, 0): '2'}), '“2 equal parts. These are **halves**.”'), S('Fold 1 more time', cut(**SB, red='h'), '“Every half is cut in 2.”'),
        S('Count the parts', cut(v=(.5,), h=(.5,), w=110, H=110, lab={(0, 0): '1', (1, 0): '2', (0, 1): '3', (1, 1): '4'}), '“1, 2, 3, 4. Fourths are **4** equal parts.”')], ('Cut a circle into fourths. How many parts?', '4', '2'), show=2, use='a paper square')], short='How many parts?')]

# ================================================================ coins, notes, groups, facts
D['k-recognise-coins'] = [Q('The 50 dh coin is the big one', 'the 50 dh coin', [
    W('Circled 5 dh', 'Saw only the 5', 'Saw the 5 in 50. But 50 has a 5 and a 0.', 'Look for 5 and 0.', [
        S('Look at 5 and 50', nums('5', '50'), '“5 has 1 digit. 50 has **2** digits.”'), S('Say how much', MM((B(5), '5'), (B(50), '50')), '“5 is a little. **50** is a lot more.”'),
        S('Find 5 and 0 on a coin', three(1), '“5 and 0. This is the **50** dh coin.”')], ('Write 2, 20 and 12 on cards. Touch 20.', '20', '2'), show=2, use='5, 10 and 50 dirham coins'),
    W('Circled 10 dh', 'Saw only the 0', 'Saw the 0 in 10. But 50 starts with a 5.', 'Look at the first digit.', [
        S('Look at 10 and 50', nums('10', '50'), '“Both end in 0. Look at the **first** digit.”'), S('Show the tens', MM((B(10), '10: 1 ten'), (B(50), '50: 5 tens')), '“10 is 1 ten. 50 is **5** tens.”'),
        S('Find 5 and 0 on a coin', three(1), '“It starts with 5. This is the **50** dh coin.”')], ('Write 10, 20 and 2 on cards. Touch 20.', '20', '10'), show=2, use='5, 10 and 50 dirham coins')])]

L4 = {4: [3, 1]}
D['k-recognise-equal-groups'] = [Q('5, 4 and 5 are not equal groups', 'No', [
    W('Circled Yes', 'Did not count the middle', 'Counted 5 and 5, but not the middle plate. It has only 4.', 'Count every plate.', [
        S('Look at the plates', plates(5, 4, 5, lay=L4), '“They look the same. Let us **count**.”'), S('Count each plate', plates(5, 4, 5, lay=L4, num=1, w=['5', '4', '5']), '“5. **4**! 5.”'),
        S('Match 2 plates', OB((5, 'c', 'r'), (4, 'c', 'r'), match=1), '“1 has no partner. The groups are not equal. **No**.”')], ('Draw 3 plates: 3 dots, 2 dots, 3 dots. Are the groups equal?', 'No', 'Yes'), use=PLATES),
    W('Said yes, 3 plates', 'Looked at the plates', 'The plates are the same. But the counters on them are not.', 'Equal: the same number on each plate.', [
        S('Show equal groups', plates(5, 5, 5, w=['5', '5', '5']), '“The same number on each plate. This is **equal**.”'), S('Look at our picture', plates(5, 4, 5, lay=L4, w=['5', '4', '5']), '“5, 4, 5. Is it the same number?” (No)'),
        S('Find the odd plate', plates(5, 4, 5, lay=L4, w=['', '1 less', ''], hi=(1,)), '“This one has only 4. The groups are not equal: **No**.”')], ('Draw 3 boxes: 2 dots, 2 dots, 4 dots. Are the groups equal?', 'No', 'Yes'), use=PLATES)])]

D['k-recognise-notes-us-dollars-cents'] = [Q('10 riyals is more than 3 riyals', 'A', [
    W('Circled B', 'Counted the notes', 'B has 3 notes and A has 1. But the 10 riyal note is worth more.', 'Read the number on the note.', [
        S('Read each note', MM((notes(10), 'A'), (notes(1, 1, 1), 'B')), '“A says **10**. B says 1, 1, 1.”'), S('Put 1 cube for each riyal', OB((10, 'cube', 'g', 'A'), (3, 'cube', 'y', 'B'), z=22), '“A is **10** cubes. B is only 3 cubes.”'),
        S('Say which is more', cmpr(10, 3, '>', w=('A: 10', 'B: 3')), '“10 riyals is more than 3 riyals. **A**.”')], ('1 note of 5 riyals, or 2 notes of 1 riyal. Which is more?', 'the 5 riyal note', 'the 2 notes'), use='play money and cubes'),
    W('Said A is 1 riyal', 'Read 10 as 1', 'Saw the 1 and not the 0. So A looks like 1 riyal.', '1 and 0 together is ten.', [
        S('Compare the 2 numbers', nums('1', '10'), '“This is one. A 1 **and a 0** is ten.”'), S('Compare the 2 notes', MM((notes(1), 'one'), (notes(10), 'ten')), '“1 riyal. **10** riyals.”'),
        S('Now look at A and B', OB((10, 'cube', 'g', 'A'), (3, 'cube', 'y', 'B'), z=22), '“A is 10. B is 3. **A** is more.”')], ('Show a 10 riyal note. How much is it?', '10 riyals', '1 riyal'), use='play money and cubes')])]

D['k-related-facts'] = [Q('Facts for 6 + 2 = 8', 'True, True, False', [
    W('True for 6 − 8', 'Mixed up the order', 'Thinks we can turn around a minus too. But we cannot take 8 from 6 counters.', 'Minus: start with the biggest, 8.', [
        S('Put out 6. Take away 8?', P('rrrrrr', 1), '“I have only 6. Can I take away 8?” (No)'), S('Start with all 8', P('rrrr|rrbb'), '“**8** is all of them. We start with 8.”'),
        S('Take away 6 from 8', P('bbrr|rrrr', x=6), '“8 − 6 = 2 is true. 6 − 8 is not 2. **False**.”')], ('3 + 5 = 8. True or false: 3 − 8 is 5?', 'False', 'True'), show=0, use='8 counters'),
    W('False for 2 + 6', 'Thinks the order matters', 'Saw that the numbers changed places. In adding, the total stays the same.', 'Turn it around: still 8.', [
        S('Make 6 and 2', P('rrrrrr bb', 1, c=38), '“6 and 2. **8** in all.”'), S('Turn it around', P('bb rrrrrr', 1, c=38), '“2 and 6. Still **8**.”'),
        S('Say it', E('6 + 2 = 8', '2 + 6 = 8'), '“The same counters. **2 + 6 = 8** is **True**.”')], ('4 + 1 = 5. True or false: 1 + 4 = 5?', 'True', 'False'), use='8 counters'),
    W('False for 8 − 6', 'Saw a new sign', 'The first fact has a plus. Thought that a minus fact cannot go with it.', '8 is 6 and 2. Take 6, 2 are left.', [
        S('Show the parts', PW(8, 6, 2), '“**8** is all. 6 and 2 are the parts.”'), S('Take away the 6', P('bbrr|rrrr', x=6), '“8. Take away 6. How many are left? **2**.”'),
        S('Say both facts', E('6 + 2 = 8', '8 − 6 = 2'), '“The same 3 numbers. **8 − 6 = 2** is **True**.”')], ('4 + 3 = 7. True or false: 7 − 4 = 3?', 'True', 'False'), use='8 counters')])]

# ================================================================ solids, teen numbers, clocks, 2s
CB, CY, SP = dict(t='cube', c='g'), dict(t='cylinder', c='g'), dict(t='sphere', c='y')
def solids(**k): return SH(CB, CB, CB, dict(CY, **k), z=70)
D['k-sort-3d-shapes'] = [Q('The odd one out is the cylinder', 'the cylinder', [
    W('Said all the same', 'Looked at the color', 'All 4 are green. But look at the shape: 1 is not like the others.', 'Not the color. Look at the shape.', [
        S('Look at the color', solids(), '“All green. The color does not help. Look at the **shape**.”'), S('Feel 2 shapes', SH(dict(CB, l='flat'), dict(CY, l='curved')), '“This one is flat all round. This one is **curved**.”'),
        S('Circle the odd one', solids(ring=1), '“Cube, cube, cube, **cylinder**. The cylinder is odd.”')], ('Show 3 red blocks and 1 red ball. Which is the odd one out?', 'the ball', 'all the same'), show=2, use='3 blocks and a can'),
    W('Circled a cube', 'Did not know “odd one out”', 'Picked a shape they like. The odd one is **not** like the others.', 'Odd one out: not like the others.', [
        S('Show it with things', P('rrrb'), '“Same, same, same, **not** the same. This is the odd one.”'), S('Find the ones that match', SH(CB, CB, CB, z=80), '“Cube, cube, cube. They are the **same**.”'),
        S('Circle the odd one', solids(ring=1), '“This one is not a cube. It is the **cylinder**.”')], ('Show 3 cups and 1 spoon. Which is the odd one out?', 'the spoon', 'a cup'), show=2, use='3 blocks and a can')], short='Odd one out'),
    Q('Spheres: A, C. Cylinders: B, D.', 'spheres: A, C', [
    W('Put A with cylinders', 'Saw that both roll', 'A sphere and a cylinder both roll. But a cylinder has 2 flat ends.', 'Flat ends? Cylinder. No flat face? Sphere.', [
        S('Roll them both', SH(dict(SP, l='rolls'), dict(CY, c='b', l='rolls')), '“Both roll. Now **feel** them.”'), S('Find the flat ends', SH(dict(SP, l='no flat face'), dict(CY, c='b', l='2 flat ends')), '“The can stands up on its **flat** end. The ball does not.”'),
        S('Sort them', SH(dict(t='sphere', c='y', l='A'), dict(t='sphere', c='p', l='C'), dict(CY, c='b', l='B'), dict(CY, c='o', l='D'), per=2, z=62), '“Spheres: **A, C**. Cylinders: B, D.”')], ('Show a ball and a can. An orange goes with the ...?', 'ball', 'can'), use='a ball and a can')], short='Sort the shapes')]

D['k-subtract-ones-using-number-bonds'] = [Q('16 − 3 = 13', '13', [
    W('3', 'Forgot the ten', 'Knew **6 − 3 = 3** and forgot the full frame. 16 has 1 ten.', 'Do not forget the 10.', [
        S('Show 16', fr(T10, S6, lab=['10', '6']), '“16 is **10** and 6.”'), S('Take away 3', fr(T10, S6, lab=['10', '3'], x=3), '“6 take away 3 is 3. The **10** is still here.”'),
        S('Put them together', PW(13, 10, 3), '“10 and 3 make 13. **16 − 3 = 13**.”')], ('18 − 5 =', '13', '3'), use=FR2),
    W('19', 'Added 3', 'Put 3 more: **16 + 3 = 19**. The sign says take away.', 'Minus: take away.', [
        S('Look at the sign', E('16 ((−)) 3'), '“**Minus**. Take away. It gets smaller.”'), S('Take 3 off the frame', fr(T10, S6, x=3), '“1, 2, 3. Off they go.”'),
        S('Count what is left', fr(T10, 'rrr', lab=['10', '3']), '“10 and 3. **16 − 3 = 13**.”')], ('18 − 5 =', '13', '23'), use=FR2),
    W('14', 'Counted the 16 too', 'Counted back but said 16 first: 16, 15, 14.', 'The first jump lands on 15.', [
        S('Put a finger on 16', NL(10, 20, 1, W=290, m=[(16, 'start', 'r')]), '“I start here. I did **not** jump yet.”'), S('Jump 1 back', NL(10, 20, 1, W=290, j=[(16, 15, '1')]), '“I land on 15. That is **1** jump.”'),
        S('Jump 3 times', NL(10, 20, 1, W=290, j=[(16, 15, '1'), (15, 14, '2'), (14, 13, '3')]), '“15, 14, 13. **16 − 3 = 13**.”')], ('18 − 5 =', '13', '14'), show=2, use=LINE)])]

D['k-tell-the-time-to-the-half-hour'] = [Q('It is half past 8', '8', [
    W('9', 'Read the next number', 'The short hand is between 8 and 9. It is not at 9 yet.', 'Between 2 numbers: say the one it passed.', [
        S('Show 8 o’clock', clk(8, 0), '“The short hand is **on** 8.”'), S('Move to half past', clk(8, 30), '“The long hand goes down to 6. The short hand goes **past** 8.”'),
        S('Look at the short hand', clk(8, 30, 'h'), '“It is past 8, not at 9. It is half past **8**.”')], ('Make a clock show 3:30. What time is it?', 'half past 3', 'half past 4'), show=2, use=CLOCK),
    W('6', 'Read the long hand', 'The long hand is at 6. That tells us “half past”, not the hour.', 'The short hand tells the hour.', [
        S('Look at the long hand', clk(8, 30, 'm', pie=1), '“It went **half** way round. We say half past.”'), S('Look at the short hand', clk(8, 30, 'h'), '“This hand tells the hour. It is past **8**.”'),
        S('Say it all', clk(8, 30, w='half past 8'), '“Long hand: half past. Short hand: **8**.”')], ('Make a clock show 3:30. What time is it?', 'half past 3', 'half past 6'), use=CLOCK)])]

D['k-tell-the-time-to-the-hour'] = [Q('It is 7 o’clock', '7', [
    W('Said 12 o’clock', 'Read the long hand', 'The long hand is at 12. That tells us “o’clock”, not the hour.', 'The short hand tells the hour.', [
        S('Look at the long hand', clk(7, 0, 'm', w='o’clock'), '“Long hand at 12. We say **o’clock**.”'), S('Look at the short hand', clk(7, 0, 'h', w='7'), '“The short hand tells the hour. It is at **7**.”'),
        S('Say it all', clk(7, 0, w='7 o’clock'), '“It is **7** o’clock.”')], ('Make a clock show 4:00. What time is it?', '4 o’clock', '12 o’clock'), use=CLOCK),
    W('Said half past 7', 'Mixed up top and bottom', 'The hour is right. But the long hand is at the top. Half past is at the bottom.', 'Top is o’clock. Bottom is half past.', [
        S('Point to the top', clk(7, 0, 'm', w='top: o’clock'), '“Long hand **up**: o’clock.”'), S('Show both clocks', MM((clk(7, 0), '7 o’clock'), (clk(7, 30), 'half past 7')), '“Up is o’clock. Down is half past.”'),
        S('Say our time', clk(7, 0, w='7 o’clock'), '“Our long hand is up. It is **7** o’clock.”')], ('Make a clock show 4:00. What time is it?', '4 o’clock', 'half past 4'), use=CLOCK)])]

DOTS = lambda **k: P('ddddd', c=60, **k)
D['k-unitising'] = [Q('5 counters of 2 make 10', '10', [
    W('5', 'Counted the counters', 'There are 5 counters. But each one is worth 2.', '1 counter is 2. Count in 2s.', [
        S('Look at 1 counter', P('d', c=110), '“1 counter. How many dots? **2**.”'), S('Put out 2 for each one', P('rr rr rr|rr rr', c=40), '“2 for this one, 2 for this one ...”'),
        S('Count in 2s', DOTS(w={i: str(2 * i + 2) for i in range(5)}), '“2, 4, 6, 8, 10. The total is **10**.”')], ('Draw 4 circles with 2 dots each. What is the total?', '8', '4'), show=2, use='counters with 2 dots'),
    W('6', 'Said 2, then counted in 1s', 'Started with 2, then went on: 3, 4, 5, 6.', 'Each counter is 2 more.', [
        S('Touch 2 counters', P('dd', w={0: '2', 1: '4'}, c=80), '“2 and 2 more is **4**. Not 3.”'), S('Jump in 2s', NL(0, 10, 1, W=290, j=[(i, i + 2, '+ 2') for i in range(0, 10, 2)]), '“1 jump for each counter. **5** jumps of 2.”'),
        S('Count in 2s', DOTS(w={i: str(2 * i + 2) for i in range(5)}), '“2, 4, 6, 8, **10**.”')], ('Draw 4 circles with 2 dots each. What is the total?', '8', '5'), show=2, use='counters with 2 dots'),
    W('8', 'Missed 1 counter', 'Counted in 2s, but 1 counter got no number.', 'Touch every counter.', [
        S('Put them in a line', DOTS(), '“Start here. Go this way.”'), S('Count 4 of them', DOTS(w={i: str(2 * i + 2) for i in range(4)}), '“2, 4, 6, 8. Is one left?” (Yes)'),
        S('Count the last one', DOTS(w={i: str(2 * i + 2) for i in range(5)}, hi=(4, 5)), '“8 ... **10**. The total is 10.”')], ('Draw 6 circles with 2 dots each. What is the total?', '12', '10'), show=2, use='counters with 2 dots')])]
