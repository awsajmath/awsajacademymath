"""Pictures for perimeter, area, volume and arrays (Mastery Practice, "Two of each"). Real proportions always; plain = black on white,
the same drawing with colors is for the charts, the Steps and the answer key. No problems here."""
import math
from draw import *

GY = '#8A8A8A'
def tw(t, z): return len(t) * z * .56
def cap(t, y, c='#111', z=19, lit=False, x=110):
    """one line of text in the middle, on yellow when lit; made smaller when it is too long"""
    z = min(z, 206 / max(1, len(t)) / .56); w = tw(t, z) + 12
    return (hl(round(x - w / 2, 1), round(y - z * .98, 1), round(w, 1), round(z * 1.34, 1)) if lit else '') + tx(x, y, t, round(z, 1), c)
def lens(v): return [math.dist(v[i], v[(i + 1) % len(v)]) for i in range(len(v))]
def area2(v): return sum(v[i][0] * v[(i + 1) % len(v)][1] - v[(i + 1) % len(v)][0] * v[i][1] for i in range(len(v)))

def poly(v, lab, z=16, box=(2, 2, 216, 126), cols=None, fill='#fff', lit=(), extra=None, wide=2, tight=False, gap=7):
    """a shape with its corners v (clockwise on the page), drawn to scale; lab[i] = the words outside side i (None: nothing).
    cols[i] = the color of side i and its words; lit = the sides with yellow words; extra(X, Y, k) = more drawing on top.
    Returns the picture, or None when tight and 2 labels are too close."""
    n = len(v); bx, by, bw, bh = box; xs, ys = [p[0] for p in v], [p[1] for p in v]; sg = 1 if area2(v) > 0 else -1
    nor = []
    for i in range(n):
        (a, b), (c, d) = v[i], v[(i + 1) % n]; L = math.dist(v[i], v[(i + 1) % n]); nor.append((sg * (d - b) / L, -sg * (c - a) / L))
    m = [4, 4, 4, 4]                                        # left, top, right, bottom room for the words
    for i, t in enumerate(lab):
        if not t: continue
        x, y = nor[i]; w = tw(t, z) + 9
        if x < -.4: m[0] = max(m[0], w)
        if x > .4: m[2] = max(m[2], w)
        if y < -.4: m[1] = max(m[1], z + 6)
        if y > .4: m[3] = max(m[3], z + 9)
    k = min((bw - m[0] - m[2]) / (max(xs) - min(xs)), (bh - m[1] - m[3]) / (max(ys) - min(ys)))
    ox = bx + m[0] + (bw - m[0] - m[2] - k * (max(xs) - min(xs))) / 2 - k * min(xs); oy = by + m[1] + (bh - m[1] - m[3] - k * (max(ys) - min(ys))) / 2 - k * min(ys)
    X, Y = lambda x: round(ox + k * x, 1), lambda y: round(oy + k * y, 1)
    o = f'<polygon points="{" ".join(f"{X(a)},{Y(b)}" for a, b in v)}" fill="{fill}" stroke="#222" stroke-width="{wide}" stroke-linejoin="round"/>'
    for i in range(n):
        if cols and cols[i]: (a, b), (c, d) = v[i], v[(i + 1) % n]; o += f'<path d="M{X(a)} {Y(b)}L{X(c)} {Y(d)}" stroke="{cols[i]}" stroke-width="4.5" stroke-linecap="round"/>'
    def later(i):                                           # where the words of the flat sides after side i will stand
        r = []
        for j in range(i + 1, n):
            if lab[j] and abs(nor[j][0]) < .4: g = .5 + (.17 if turn(j) < 0 else 0) - (.17 if turn((j + 1) % n) < 0 else 0); mx = X(v[j][0]) + (X(v[(j + 1) % n][0]) - X(v[j][0])) * g; q = Y(v[j][1]) + nor[j][1] * gap + (z * .75 if nor[j][1] > 0 else -1); w = tw(lab[j], z); r.append((mx - w / 2, q - z * .8, mx + w / 2, q + z * .12))
        return r
    B = []; turn = lambda i: sg * ((v[i][0] - v[i - 1][0]) * (v[(i + 1) % n][1] - v[i][1]) - (v[i][1] - v[i - 1][1]) * (v[(i + 1) % n][0] - v[i][0]))
    for i, t in enumerate(lab):
        if not t: continue
        (a, b), (c, d) = v[i], v[(i + 1) % n]; x, y = nor[i]; w = tw(t, z); f = .5 + (.17 if turn(i) < 0 else 0) - (.17 if turn((i + 1) % n) < 0 else 0); mx_, my = X(a) + (X(c) - X(a)) * f, Y(b) + (Y(d) - Y(b)) * f        # away from an inside corner
        A = 'start' if x > .4 else 'end' if x < -.4 else 'middle'
        px, py = mx_ + x * gap, my + y * gap + (z * .36 if abs(y) < .4 else z * .75 if y > 0 else -1 if abs(x) < .4 else z * .1)
        l = px if A == 'start' else px - w if A == 'end' else px - w / 2; B.append((l, py - z * .8, l + w, py + z * .12, i))
        if not tight and abs(y) < .4 and any(l < q[2] and q[0] < l + w and B[-1][1] < q[3] and q[1] < B[-1][3] for q in B[:-1] + later(i)):      # the words of a short side stand on the words of the side next to it: go inside the shape
            A = 'end' if x > .4 else 'start'; px = mx_ - x * gap; l = px if A == 'start' else px - w; B[-1] = (l, B[-1][1], l + w, B[-1][3], i)
        if i in lit: o += hl(round(l - 3, 1), round(py - z * .95, 1), round(w + 6, 1), round(z * 1.25, 1))
        o += tx(round(px, 1), round(py, 1), t, z, cols[i] if cols and cols[i] else '#111', A)
    if tight:
        for i, a in enumerate(B):
            for b in B[:i]:
                if a[0] < b[2] + 3 and b[0] < a[2] + 3 and a[1] < b[3] + 5 and b[1] < a[3] + 5: return None
            for j in range(n):                              # no words on a line
                (p, q), (r, s) = v[j], v[(j + 1) % n]
                for f in range(41):
                    x, y = X(p) + (X(r) - X(p)) * f / 40, Y(q) + (Y(s) - Y(q)) * f / 40
                    if a[0] - 2 < x < a[2] + 2 and a[1] - 1 < y < a[3] + 1: return None
    return o + (extra(X, Y, k) if extra else '')

def R4(C, R): return [(0, 0), (C, 0), (C, R), (0, R)]
def rectp(C, R, u, all4=False, col=False, lit=(), **k):
    """a rectangle: 2 sides with their length (bottom and right), or all 4"""
    a, b = f'{C} {u}'.strip(), f'{R} {u}'.strip(); return poly(R4(C, R), [a if all4 else None, b, a, b if all4 else None], cols=[BL, OR, BL, OR] if col else None, lit=lit, **k)
def ngon(n, r=10, turn=None):
    """a regular shape, flat at the bottom, clockwise"""
    t = -90 + (180 / n if n % 2 == 0 else 0) if turn is None else turn
    v = [(r * math.cos(math.radians(t + i * 360 / n)), r * math.sin(math.radians(t + i * 360 / n))) for i in range(n)]; return v

# ------------------------------------------------------------------ square paper
class Paper:
    """C by R squares; X, Y = where a corner of the paper is"""
    def __init__(s, C, R, box=(3, 3, 214, 124)):
        x, y, w, h = box; s.C, s.R, s.s = C, R, round(min(w / C, h / R), 2); s.x, s.y = round(x + (w - C * s.s) / 2, 2), round(y + (h - R * s.s) / 2, 2)
    def X(s, c): return round(s.x + c * s.s, 1)
    def Y(s, r): return round(s.y + r * s.s, 1)
    def lines(s, c='#9A9A9A', w=1): return f'<path d="' + ''.join(f'M{s.X(i)} {s.Y(0)}V{s.Y(s.R)}' for i in range(s.C + 1)) + ''.join(f'M{s.X(0)} {s.Y(j)}H{s.X(s.C)}' for j in range(s.R + 1)) + f'" stroke="{c}" stroke-width="{w}" fill="none"/>'
    def cell(s, c, r, f): return f'<rect x="{s.X(c)}" y="{s.Y(r)}" width="{s.s}" height="{s.s}" fill="{f}"/>'
    def pts(s, v): return ' '.join(f'{s.X(a)},{s.Y(b)}' for a, b in v)
    def shape(s, v, f='#E4E4E4', c='#111', w=2.6): return f'<polygon points="{s.pts(v)}" fill="{f}"/>', f'<polygon points="{s.pts(v)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
    def num(s, c, r, t, z=None, col='#111'): z = z or min(16, s.s * .62); return tx(round(s.X(c) + s.s / 2, 1), round(s.Y(r) + s.s / 2 + z * .36, 1), t, round(z, 1), col)
def outline(cells):
    """the corners round joined squares, clockwise; cells = {(column, row)}"""
    S = set(cells); E = {}
    for c, r in S:
        if (c, r - 1) not in S: E[(c, r)] = (c + 1, r)
        if (c + 1, r) not in S: E[(c + 1, r)] = (c + 1, r + 1) if (c + 1, r) not in E else E[(c + 1, r)]
        if (c, r + 1) not in S: E[(c + 1, r + 1)] = (c, r + 1)
        if (c - 1, r) not in S: E[(c, r + 1)] = (c, r)
    p = min(E, key=lambda q: (q[1], q[0])); v = [p]
    while E[v[-1]] != p:
        v.append(E[v[-1]])
        if len(v) > len(E): return []      # 2 squares that touch only at a corner, or a hole: not one outline
    return [v[i] for i in range(len(v)) if (v[i][0] - v[i - 1][0]) * (v[(i + 1) % len(v)][1] - v[i][1]) != (v[i][1] - v[i - 1][1]) * (v[(i + 1) % len(v)][0] - v[i][0])]
def inside(v):
    """the whole squares inside a shape with square corners"""
    if not v: return set()
    xs, ys = [p[0] for p in v], [p[1] for p in v]; S = set()
    for r in range(min(ys), max(ys)):
        for c in range(min(xs), max(xs)):
            n = sum(1 for i in range(len(v)) if v[i][0] == v[(i + 1) % len(v)][0] and v[i][0] > c and min(v[i][1], v[(i + 1) % len(v)][1]) <= r < max(v[i][1], v[(i + 1) % len(v)][1]))
            if n % 2: S.add((c, r))
    return S
def onpaper(v, pad=1, C=0, R=0, f='#E4E4E4', c='#111', color=None, nums=False, dots=(), edges=None, box=(3, 3, 214, 124), empty=False, start=None, labs=None, lw=2.6):
    """a shape on square paper with `pad` squares around it. color(c, r) = the color of a square; nums = count them; edges = [color of side i];
    labs = [words of side i] in the squares outside; empty = only the paper; start = a corner with a dot"""
    x0, y0 = min(p[0] for p in v), min(p[1] for p in v); v = [(a - x0 + pad, b - y0 + pad) for a, b in v]; C = C or max(p[0] for p in v) + pad; R = R or max(p[1] for p in v) + pad
    P = Paper(C, R, box); a, b = P.shape(v, f, c, lw); o = ''
    if empty: return P.lines() + (dot(P.X(v[0][0]), P.Y(v[0][1]), '', '#111', 4) if start is not None else '')
    cs = sorted(inside(v), key=lambda q: (q[1], q[0])) if all(isinstance(q, int) for p in v for q in p) and (color or nums) else []
    o += ''.join(P.cell(*q, color(q[0] - pad, q[1] - pad)) for q in cs) if color else a
    o += P.lines() + ''.join(P.num(*q, i + 1, z=min(15, P.s * (.62 if len(cs) < 10 else .54))) for i, q in enumerate(cs) if nums) + b
    for i, e in enumerate((edges or [])[:len(v)]):
        if e: (p, q), (r, t) = v[i], v[(i + 1) % len(v)]; o += f'<path d="M{P.X(p)} {P.Y(q)}L{P.X(r)} {P.Y(t)}" stroke="{e}" stroke-width="4.5" stroke-linecap="round"/>'
    for i, t in enumerate(labs or []):
        if t: (p, q), (r, u) = v[i], v[(i + 1) % len(v)]; dx, dy = (r > p) - (r < p), (u > q) - (u < q); z = min(17, P.s * .8); X, Y = (P.X(p) + P.X(r)) / 2 + dy * P.s * .5, (P.Y(q) + P.Y(u)) / 2 - dx * P.s * .5; o += f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{z * .62:.1f}" fill="#fff"/>' + tx(round(X, 1), round(Y + z * .36, 1), t, round(z, 1), (edges or {i: '#111'})[i] or '#111')
    if start is not None: o += dot(P.X(v[start][0]), P.Y(v[start][1]), '', GR if edges else '#111', 4.5)
    return o

# ------------------------------------------------------------------ dots in rows
def rows(R, C, y=4, H=122, x=6, W=208, c=None, lit=None, by='r', cols=(B5, O5), ring=False, num=False, rmax=13, skip=()):
    """R rows of C dots. c = the color ('' = every row its own); lit = how many rows (columns) have color; ring = a loop round each row"""
    s = min(W / C, H / R, rmax * 2 + 8); r = s * .37; X = lambda j: round(x + W / 2 + (j - (C - 1) / 2) * s, 1); Y = lambda i: round(y + H / 2 + (i - (R - 1) / 2) * s, 1); o = ''
    for i in range(R):
        for j in range(C):
            if (i, j) in skip: continue
            k = i if by == 'r' else j; f = c if c else cols[k % 2]
            if lit is not None and k >= lit: f = '#E3E3E3'
            o += f'<circle cx="{X(j)}" cy="{Y(i)}" r="{r:.1f}" fill="{f}" stroke="#222" stroke-width="1.5"/>'
        if ring and by == 'r': o += f'<rect x="{X(0) - s * .48:.1f}" y="{Y(i) - s * .47:.1f}" width="{s * (C - 1) + s * .96:.1f}" height="{s * .94:.1f}" rx="{s * .4:.1f}" fill="none" stroke="{RE}" stroke-width="2"/>'
    if ring and by == 'c':
        for j in range(C): o += f'<rect x="{X(j) - s * .47:.1f}" y="{Y(0) - s * .48:.1f}" width="{s * .94:.1f}" height="{s * (R - 1) + s * .96:.1f}" rx="{s * .4:.1f}" fill="none" stroke="{RE}" stroke-width="2"/>'
    if num:
        if by == 'r': o += ''.join(tx(round(X(C - 1) + s * .55 + 6, 1), Y(i) + 5, str((i + 1) * C), 15, RE, 'start') for i in range(R) if lit is None or i < lit)
        else: o += ''.join(tx(X(j), round(Y(R - 1) + s * .5 + 15, 1), str((j + 1) * R), 15, RE) for j in range(C) if lit is None or j < lit)
    return o

# ------------------------------------------------------------------ solids
DX, DY = .46, .40
def boxes(st, box=(4, 4, 212, 122), color=None, plain=True, smax=34):
    """solids of cubes: st[row][column] = how tall each place is, front row first. color(col, row, level) = a color or None"""
    W, D = len(st[0]), len(st); xs, ys = [], []
    for d in range(D):
        for c in range(W):
            if st[d][c]: xs += [c + d * DX, c + 1 + (d + 1) * DX]; ys += [-d * DY, -st[d][c] - (d + 1) * DY]
    x, y, w, h = box; s = min(w / (max(xs) - min(xs)), h / (max(ys) - min(ys)), smax); ox = x + (w - s * (max(xs) - min(xs))) / 2 - s * min(xs); oy = y + (h + s * (max(ys) - min(ys))) / 2 - s * max(ys)
    P = lambda a, d, l: (round(ox + s * (a + d * DX), 1), round(oy - s * (l + d * DY), 1)); o = ''
    pg = lambda q, f: f'<polygon points="{" ".join(f"{a},{b}" for a, b in q)}" fill="{f}" stroke="#222" stroke-width="1.5" stroke-linejoin="round"/>'
    for d in reversed(range(D)):
        for c in range(W):
            for l in range(st[d][c]):
                k = color(c, d, l) if color else None; F, T, S = {None: ('#fff', '#F1F1F1', '#D9D9D9'), 'b': ('#8EC1F2', '#CFE3FA', '#5AA2E8'), 'o': ('#F7BE86', '#FFDDBD', '#F2A45C'), 'y': ('#FFE45C', '#FFF3B0', '#E8C93A'), 'g': ('#9CCF93', '#D6ECD0', '#6FB165'), 'x': ('#EDEDED', '#F5F5F5', '#DCDCDC')}[k]
                o += pg([P(c, d, l), P(c + 1, d, l), P(c + 1, d, l + 1), P(c, d, l + 1)], F) + pg([P(c, d, l + 1), P(c + 1, d, l + 1), P(c + 1, d + 1, l + 1), P(c, d + 1, l + 1)], T) + pg([P(c + 1, d, l), P(c + 1, d + 1, l), P(c + 1, d + 1, l + 1), P(c + 1, d, l + 1)], S)
    return o
def block3(l, w, h): return [[h] * l for _ in range(w)]
def prism(l, w, h, u='cm', box=(4, 4, 212, 122), labs=True, cols=None, fill=None, z=16, water=None, base=False):
    """a box to scale with its hidden edges dashed; labs = the 3 lengths (or 3 texts: length, width, height)"""
    t = (f'{l} {u}', f'{w} {u}', f'{h} {u}') if labs is True else labs or ('', '', ''); x, y, bw, bh = box; mL = tw(t[2], z) + 9 if t[2] else 4; mB = z + 8 if t[0] or t[1] else 4; dw = w * .62
    mR = max(4, tw(t[1], z) + 8 - 0) if t[1] else 4
    s = min((bw - mL - mR) / (l + dw * DX * 1.4), (bh - mB - 4) / (h + dw * DY * 1.4)); px, py = dw * DX * 1.4 * s, dw * DY * 1.4 * s; A, H = l * s, h * s
    ox = x + mL + (bw - mL - mR - A - px) / 2; oy = y + 4 + py + H + (bh - mB - 4 - H - py) / 2; f = lambda a, b: f'{a:.1f} {b:.1f}'; c = cols or ('#111',) * 3; o = ''
    if fill: o += f'<path d="M{f(ox, oy)}V{oy - H:.1f}l{f(px, -py)}H{ox + A + px:.1f}V{oy - py:.1f}L{f(ox + A, oy)}Z" fill="{fill}"/>'
    if base: o += f'<path d="M{f(ox, oy)}H{ox + A:.1f}l{f(px, -py)}H{ox + px:.1f}Z" fill="{YE}"/>'
    if water is not None: q = water * s; o += f'<path d="M{f(ox, oy)}V{oy - q:.1f}l{f(px, -py)}H{ox + A + px:.1f}V{oy - py:.1f}L{f(ox + A, oy)}Z" fill="#CFE3FA"/><path d="M{f(ox, oy - q)}H{ox + A:.1f}l{f(px, -py)}" fill="none" stroke="{BL}" stroke-width="1.8"/>'
    o += f'<path d="M{f(ox, oy)}l{f(px, -py)}V{oy - py - H:.1f}M{f(ox + px, oy - py)}H{ox + px + A:.1f}" fill="none" stroke="#777" stroke-width="1.5" stroke-dasharray="5 4"/>'
    o += f'<path d="M{f(ox, oy)}H{ox + A:.1f}V{oy - H:.1f}H{ox:.1f}ZM{f(ox, oy - H)}l{f(px, -py)}H{ox + A + px:.1f}L{f(ox + A, oy - H)}M{f(ox + A + px, oy - py - H)}V{oy - py:.1f}L{f(ox + A, oy)}" fill="none" stroke="#222" stroke-width="2" stroke-linejoin="round"/>'
    if cols: o += f'<path d="M{f(ox, oy)}H{ox + A:.1f}" stroke="{c[0]}" stroke-width="4.5"/><path d="M{f(ox + A, oy)}l{f(px, -py)}" stroke="{c[1]}" stroke-width="4.5"/><path d="M{f(ox, oy)}v{-H:.1f}" stroke="{c[2]}" stroke-width="4.5"/>'
    if t[0]: o += tx(round(ox + A / 2, 1), round(oy + z + 2, 1), t[0], z, c[0])
    if t[1]: o += tx(round(ox + A + px / 2 + 6, 1), round(oy - py / 2 + z * .8, 1), t[1], z, c[1], 'start')
    if t[2]: o += tx(round(ox - 6, 1), round(oy - H / 2 + z * .36, 1), t[2], z, c[2], 'end')
    return o

# ------------------------------------------------------------------ glasses of water
def glass(x, y, w, h, f, name='', col=False, z=20, half=False):
    """a glass; f = how full (0 to 1)"""
    q = f * (h - 5); o = (f'<path d="M{x} {y + h - q:.1f}H{x + w}V{y + h}H{x}Z" fill="{"#8EC1F2" if col else "#BFD9EE"}"/><path d="M{x} {y + h - q:.1f}h{w}" stroke="{BL if col else "#222"}" stroke-width="2.4"/>') if f else ''
    if half: o += f'<path d="M{x - 7} {y + h - (h - 5) / 2:.1f}h{w + 14}" stroke="{RE}" stroke-width="2.4" stroke-dasharray="5 4"/>'
    return o + f'<path d="M{x} {y}V{y + h}H{x + w}V{y}" fill="none" stroke="#222" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>' + (tx(x + w / 2, y + h + z + 2, name, z) if name else '')

# ------------------------------------------------------------------ an In / Out table
def table(I, O, y=26, lit=(), rule='', qs='?', h=36, names=('In', 'Out'), hide=()):
    """2 rows: In and Out. A missing number = None (an empty box to write in, or ? in yellow when lit)"""
    n = len(I); x0 = 46; w = min(40, 168 / n); W = x0 + n * w; o = f'<g transform="translate({(220 - W) / 2:.1f} 0)">'
    for r, (nm, L) in enumerate(((names[0], I), (names[1], O))):
        o += f'<rect x="2" y="{y + r * h}" width="{x0 - 2}" height="{h}" fill="#EFEFEF" stroke="#222" stroke-width="1.5"/>' + tx(2 + (x0 - 2) / 2, y + r * h + h * .64, nm, 15 if len(nm) < 5 else 12)
        for i, v in enumerate(L):
            k = (r, i) in lit; o += f'<rect x="{x0 + i * w:.1f}" y="{y + r * h}" width="{w:.1f}" height="{h}" fill="{YE if k else "#fff"}" stroke="#222" stroke-width="1.5"/>'
            if v is not None: o += tx(round(x0 + (i + .5) * w, 1), y + r * h + h * .66, v, 19 if len(str(v)) < 3 else 15, BL if k is False and rule and r == 0 else '#111')
    if rule: o += ''.join(f'<path d="M{x0 + (i + .5) * w:.1f} {y - 2}" />' for i in range(0))
    return o + '</g>'

def lessons(): return {}
