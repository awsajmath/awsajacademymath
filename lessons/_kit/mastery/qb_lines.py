"""Mastery Practice: lines and shapes on a grid (Grade 2 and 3): horizontal and vertical, parallel and perpendicular, polygons,
quadrilaterals, triangles. A scene = a grid with parts [kind, id, ...]; the same parts make the plain picture, the answer's picture and
the steps of the grid tool (player/tk/gridmap.js, job 'grid'), so all three always show the same thing."""
from qb_base import *
from qb_measure import angs, cap, pl, shuf
CO = {'k': ('#fff', '#111'), 'b': (LB, BL), 'o': (LO, OR), 'g': ('#D6ECD0', GR), 'y': ('#FFF3B0', '#8A6D00'), 'r': ('#FBDDDA', RE), 'n': ('#bdbdbd', '#111')}
NM = {3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 8: 'octagon'}
AB = 'ABCDE'
def lst(L): L = list(map(str, L)); return L[0] if len(L) == 1 else ', '.join(L[:-1]) + ' and ' + L[-1]
# ------------------------------------------------------------------ parts and scenes
class AxGrid(Grid):
    """squares with numbers on the 2 axes"""
    def __init__(s, c, r, H, W): super().__init__(c, r, False, H, W, min((W - 34) / c, (H - 30) / r)); s.x0, s.y0 = (W - c * s.u) / 2 + 4, H - 20
    def bg(s): return super().bg() + ln(s.at(0, 0), s.at(s.c, 0), '#111', 2) + ln(s.at(0, 0), s.at(0, s.r), '#111', 2) + ''.join(tx(round(s.at(i, 0)[0], 1), s.y0 + 15, i, 13) for i in range(s.c + 1)) + ''.join(tx(s.x0 - 10, round(s.at(0, j)[1] + 4.5, 1), j, 13) for j in range(1, s.r + 1))
HALO = lambda v: v.replace('<text ', '<text paint-order="stroke" stroke="#fff" stroke-width="5" stroke-linejoin="round" ')
def scene(c, r, parts, H=150, dots=True, z=16, W=220, ax=False):
    """dots: True = dots, False = squares, None = nothing behind the drawing; a row of letters on top has no dots"""
    g = Grid(c, r, dots, H, W) if not ax else AxGrid(c, r, H, W); lt = any(p[0] == 'tx' and str(p[1]).startswith('t') and p[3] > r - .6 for p in parts); o = [] if dots is None else [''.join(dotv(g.at(i, j), 2, '#444') for i in range(c + 1) for j in range(r + (not lt)))] if dots else [g.bg()]; ls = []; now = {}
    for p in parts:
        if p[0] == '-': [now.pop(i, None) for i in p[1:]]
        else: now[p[1]] = p
    R = dict(sh=1, ln=2, jn=2, go=3, pt=5, tx=6)
    for t, i, *a in sorted(now.values(), key=lambda p: R[p[0]]):
        if t == 'sh': P, k = a[0], a[1]; q = a[2] if len(a) > 2 else {}; o.append(poly([g.at(*p) for p in P], CO[k][1], 2.8, CO[k][0] if not (q.get('nf') or q.get('o')) else 'none'))
        elif t == 'ln': x, y, x2, y2, k, *d = a; o.append(ln(g.at(x, y), g.at(x2, y2), CO[k][1], 3 if k == 'k' else 3.8, '7 6' if d and d[0] else ''))
        elif t == 'jn': P, k = a; o.append('<path d="M' + 'L'.join('%.1f %.1f' % g.at(*p) for p in P) + f'" fill="none" stroke="{CO[k][1]}" stroke-width="{2.8 if k == "k" else 3.4}" stroke-linejoin="round" stroke-linecap="round"/>')
        elif t == 'go':
            x, y, x2, y2, k, *d = a; p, q = g.at(x, y), g.at(x2, y2); c1 = CO[k][1]; an_ = math.atan2(q[1] - p[1], q[0] - p[0]); e = lambda u, s: (q[0] - s * math.cos(an_ + u), q[1] - s * math.sin(an_ + u)); o.append(ln(p, e(0, 8), c1, 3) + '<path d="M' + 'L'.join('%.1f %.1f' % v for v in (q, e(.45, 14), e(-.45, 14))) + f'Z" fill="{c1}"/>')
            if d and d[0] == 'count':
                m = round(max(abs(x2 - x), abs(y2 - y))); hz = abs(x2 - x) > abs(y2 - y); o += [put((p[0] + (q[0] - p[0]) * (j + .5) / m + (0 if hz else 10), p[1] + (q[1] - p[1]) * (j + .5) / m - (10 if hz else 0)), str(j + 1), 14, c1) for j in range(m)]
        elif t == 'pt': x, y, lab, k, *d = a; p = g.at(x, y); s = d[0] if d else 'u'; ls.append(dotv(p, 4, CO[k][1])); f = dict(u=(0, -14), d=(0, 15), l=(-8 - tw(lab, z) / 2, 0), r=(8 + tw(lab, z) / 2, 0))[s]; ls.append(put((p[0] + f[0], p[1] + f[1]), lab, z, CO[k][1]) if lab else ''); ls[-1] = HALO(ls[-1])
        elif t == 'tx': x, y, s, k = a; ls.append(HALO(put(g.at(x, y), s, z if len(str(s)) < 3 else z - 1, CO[k][1] if k != 'k' else '#111')))
    return svg(H, ''.join(o + ls), W)
def totool(p):
    """a part for the grid tool: plain shapes are yellow there"""
    p = list(p)
    if p[0] == 'sh': p[3] = 'y' if p[3] in 'kn' else p[3]; p = p[:4] + [{k: v for k, v in q.items() if k == 'o'} for q in p[4:5] if 'o' in q]
    if p[0] == 'tx': p[5] = 'w' if p[5] == 'k' else p[5]
    if p[0] == 'pt': p[5] = 'y' if p[5] == 'k' else p[5]
    if p[0] in ('ln', 'jn', 'go'): p = [x for x in p]
    return [round(x, 2) if isinstance(x, float) else [[round(a, 2) for a in q] for q in x] if isinstance(x, list) else x for x in p]
def gt(c, r, steps, eq, **k): return dict(k='coordgrid', job='grid', x1=c, y1=r, nums=False, steps=[[s, *map(totool, P)] for s, *P in ([x] if isinstance(x, str) else x for x in steps)], eq=list(eq), **k)
def gp(q, how, ans, short, c, r, plain, st, eq, say, cv, tools=(), s=None, done=0, H=150, dots=True, big=False, given=None, W=220, key=None, ax=False, did=()):
    """a problem on a grid. did = the parts that step 1 draws. plain = the given parts; st = [(words, part, ...), ...] the tool's steps after the first look: [[words]] of the last one end on the answer"""
    if any(t['k'] == 'geoboard' for t in tools): s = 'How many sides does the shape have?'
    A = scene(c, r, plain if given is None else given, H, dots, W=W, ax=ax); K = key or scene(c, r, list(plain) + [p for x in st for p in x[1:]], H, dots, W=W, ax=ax); st = [list(x) for x in st]; st[0][1:1] = [list(p) for p in plain]
    return mk(q, how, ans, short, [dict(gt(c, r, st, eq), nums=ax)] + list(tools), say, cv, A, K, None, s, done, big, did=scene(c, r, list(plain) + list(did), H, dots, W=W, ax=ax) if done and did else '')
def right(P, i, k=.5):
    """the square mark of the corner i"""
    v, a, b = P[i], P[(i + 1) % len(P)], P[i - 1]; u = [((x - v[0]) / math.dist(v, (x, y)) * k, (y - v[1]) / math.dist(v, (x, y)) * k) for x, y in (a, b)]
    return [[v[0] + u[0][0], v[1] + u[0][1]], [v[0] + u[0][0] + u[1][0], v[1] + u[0][1] + u[1][1]], [v[0] + u[1][0], v[1] + u[1][1]]]
def rts(P): return [i for i, d in enumerate(angs(P)) if abs(d - 90) < .6]
def prs(P):
    n = len(P); d = [(P[(i + 1) % n][0] - P[i][0], P[(i + 1) % n][1] - P[i][1]) for i in range(n)]
    return [(i, j) for i in range(n) for j in range(i + 1, n) if abs(d[i][0] * d[j][1] - d[i][1] * d[j][0]) < 1e-9 and not (d[i][0] * d[j][0] + d[i][1] * d[j][1] > 0 and n == 4)]
def lens(P): return [math.dist(P[i], P[(i + 1) % len(P)]) for i in range(len(P))]
def ccw(P): return P if sum(P[i - 1][0] * P[i][1] - P[i][0] * P[i - 1][1] for i in range(len(P))) > 0 else P[::-1]
def norm(P): x, y = min(p[0] for p in P), min(p[1] for p in P); return ccw([(a - x, b - y) for a, b in P])
def var(P, r):
    """the same shape, turned or flipped"""
    for _ in range(r.randrange(4)): P = [(-y, x) for x, y in P]
    return norm([(-x, y) for x, y in P] if r.random() < .5 else P)
def at(P, x, y): return [(a + x, b + y) for a, b in P]
def box(P, m=1, c=9, r=6):
    """a grid with the shape in the middle"""
    w, h = max(p[0] for p in P), max(p[1] for p in P); c, r = max(c, w + 2 * m), max(r, h + 2 * m); return c, r, at(P, (c - w) // 2, (r - h) // 2)
def whole(P): return all(float(v).is_integer() for p in P for v in p)
def fbox(P, c=9, r=6):
    """box() for a shape whose corners are not on the dots"""
    if whole(P): return box(P, c=c, r=r)
    w, h = max(p[0] for p in P), max(p[1] for p in P); return c, r, at(P, (c - w) / 2, (r - h) / 2)
def sh(P, k='k', i='s'): return ['sh', i, [list(p) for p in P], k]
def nums(P, k='o', i='n'):
    n = len(P); o = []
    for j in range(n): a, b = P[j], P[(j + 1) % n]; L = math.dist(a, b); o.append(['tx', f'{i}{j}', (a[0] + b[0]) / 2 + (b[1] - a[1]) / L * .5, (a[1] + b[1]) / 2 - (b[0] - a[0]) / L * .5, str(j + 1), k])
    return o
def marks(P, i='q'): return [['jn', f'{i}{j}', right(P, j), 'g'] for j in rts(P)]
def pairs(P, i='p'): return [['ln', f'{i}{n}{h}', *P[e], *P[(e + 1) % len(P)], 'rbo'[n % 3]] for n, q in enumerate(prs(P)) for h, e in enumerate(q)]
def rowof(Ps, gap=1, names=AB):
    """shapes in 1 row with their letters"""
    h = max(p[1] for P in Ps for p in P); x = 0; Q = []; T = []
    for i, P in enumerate(Ps): w = max(p[0] for p in P); Q.append(at(P, x, 0)); T.append(['tx', 't' + names[i], x + w / 2, h + .95, names[i], 'k']); x += w + gap
    return x - gap, h + 1, Q, T
def ring(Q, i): x0, x1, y0, y1 = min(p[0] for p in Q), max(p[0] for p in Q), min(p[1] for p in Q), max(p[1] for p in Q); return ['sh', 'w' + str(i), [list(p) for p in Q], 'g']
def geo(P, show='sides'): z = max(5, max(max(p) for p in P) + 1); return dict(k='geoboard', size=z, shapes=[[[x, z - 1 - y] for x, y in P]], show=[show])
BANK = {3: [[(0, 0), (4, 0), (2, 3)], [(0, 0), (4, 0), (0, 3)], [(0, 0), (3, 0), (5, 3)], [(0, 0), (4, 1), (1, 4)]], 4: [[(0, 0), (4, 0), (5, 3), (1, 3)], [(0, 0), (5, 0), (4, 3), (1, 3)], [(0, 0), (4, 1), (3, 4), (1, 3)], [(2, 0), (4, 3), (2, 4), (0, 3)]],
        5: [[(0, 0), (4, 0), (4, 2), (2, 4), (0, 2)], [(0, 0), (3, 0), (5, 2), (3, 4), (0, 3)], [(1, 0), (4, 0), (5, 3), (2, 4), (0, 2)]], 6: [[(1, 0), (4, 0), (5, 2), (4, 4), (1, 4), (0, 2)], [(0, 0), (4, 0), (4, 2), (2, 2), (2, 4), (0, 4)], [(0, 0), (2, 1), (4, 0), (5, 3), (3, 4), (0, 3)]],
        8: [[(1, 0), (3, 0), (4, 1), (4, 3), (3, 4), (1, 4), (0, 3), (0, 1)], [(1, 0), (3, 0), (3, 3), (4, 3), (4, 4), (0, 4), (0, 3), (1, 3)]]}
class Take:
    """a shape with n sides, never the same one 2 times"""
    def __init__(s, r): s.r, s.u = r, set()
    def __call__(s, n, v=True): return uniq(s.u, lambda: norm(var(s.r.choice(BANK[n]), s.r)) if v else norm(s.r.choice(BANK[n])))
CVS = (['Make the shape with straws.', 'Touch 1 side at a time. Count.', 'Say the name.'], ['Mark each side with a small line.', 'Count the marks.', 'Write the name.'])
def chP(name, ex, cards, bad, say): return chart(name, ex, cards, bad, say)
def one_(P, parts=(), k='k', H=140, m=1, **o): c, r, Q = box(P, m, **o); return c, r, Q
# ------------------------------------------------------------------ horizontal and vertical
WAYS = {'h': 'horizontal', 'v': 'vertical', 'n': 'neither'}
def slot(kinds, r):
    """lines in 1 row, each with its letter"""
    o, L = [], []
    for i, k in enumerate(kinds):
        x = 1 + i * 4; n = r.choice([2, 3]); a, b = {'h': ((x, 1 + r.randrange(2)), None), 'v': ((x + 1, 0), (x + 1, n)), 'n': None or ((x, 0), (x + n, r.choice([1, 2, 3])))}[k]
        if k == 'h': b = (x + n, a[1])
        if k == 'n' and r.random() < .5: a, b = (a[0], b[1]), (b[0], a[1])
        L.append((a, b)); o += [['ln', 'l' + AB[i], *a, *b, 'k'], ['tx', 't' + AB[i], x + 1.2, 3.75, AB[i], 'k']]
    return len(kinds) * 4 + 1, 4, L, o
CVL = (['Hold a pencil flat, like the floor. It is horizontal.', 'Hold it straight up. It is vertical.', 'Match each line.'], ['Follow the grid lines.', 'Across: write H. Up and down: write V.', 'Slanted: write N.'])
def whichl(r, kinds, w, done=0):
    c, h, L, pl_ = slot(kinds, r); hit = [i for i, k in enumerate(kinds) if k == w]; a = lst(AB[i] for i in hit); W = WAYS[w]; go = 'across' if w == 'h' else 'straight up and down'
    return gp(f'Which lines are {W}?', ['Look across: that is [[horizontal]]', 'Look up and down: that is [[vertical]]', f'Check: the {W} lines are [[{a}]]'], f'{a} are {W}.', a, c, h, pl_, [(f'{{{cap(W)}}} lines go {go}. Look at each line.',), (f'Lines |{a}| go {go}.', *[['ln', 'l' + AB[i], *L[i][0], *L[i][1], 'b'] for i in hit]), (f'The {W} lines are [{a}]. // They go {go}. // {cap(go)}: *{W}*.',)], [cap(W) + ':', a],
              (f'I look for lines that go {go}. / I check A, B, C and D.', f'The {W} lines are [{a}].'), CVL, [dict(k='shapes2d', task=dict(t='lines', ask='dia', say=['{Horizontal} goes across. |Vertical| goes straight up and down.', 'Look which way each line goes.'], sets=[dict(l=AB[i], a=[[p[0], 4 - p[1]] for p in l]) for i, l in enumerate(L)], eq=[cap(W) + ':', a], fin=f'[{a}] go {go}.', why=f'{cap(go)} is {W}.', echo=f'{cap(W)}.', pick=[AB[i] for i in hit]))], done=done, H=120)
def namel(r, kinds, done=0):
    c, h, L, pl_ = slot(kinds, r); K = [WAYS[k] for k in kinds]; a = ', '.join(f'{AB[i]} {k}' for i, k in enumerate(K)); C = dict(horizontal='b', vertical='o', neither='n')
    return gp('Write horizontal, vertical or neither for each line.', [f'{t}: ' + (f'[[{lst(z)}]]' if (z := [AB[i] for i, k in enumerate(K) if k == w]) else '[[no line]]') for t, w in (('Find across', 'horizontal'), ('Find straight up', 'vertical'), ('Find slanted', 'neither'))], a + '.', a, c, h, pl_, [('{Horizontal} goes across. {Vertical} goes straight up and down.',), ('Look at each line.', *[['ln', 'l' + AB[i], *L[i][0], *L[i][1], C[K[i]]] for i in range(len(K))]), (f'Lines: [{a}]. // A slanted line is neither. // Look which way it goes.',)], ['Lines:', a],
              ('Across is horizontal. / Straight up and down is vertical. / Slanted is neither.', f'[{a}].'), CVL, [dict(k='shapes2d', task=dict(t='lines', ask='dia', say=['{Horizontal} goes across. |Vertical| goes straight up and down.', 'Look which way each line goes.'], sets=[dict(l=AB[i], a=[[p[0], 4 - p[1]] for p in l]) for i, l in enumerate(L)], eq=['Lines:', a], fin=f'[{a}].', why='A slanted line is neither.', echo='Look which way it goes.'))], done=done, H=120, did=[['ln', 'l' + AB[i], *L[i][0], *L[i][1], 'b'] for i, k in enumerate(K) if k == 'horizontal'])
def drawl(w, n, done=0):
    W = WAYS[w]; c, h = (10, 6); s = (c - n) // 2 if w == 'h' else 4, 3 if w == 'h' else (h - n) // 2 + (n % 2 == 0) * 0; e = (s[0] + n, s[1]) if w == 'h' else (s[0], s[1] + n); go = 'across' if w == 'h' else 'straight up'; a = f'{n} squares'; d = ['pt', 'a', *s, '', 'k']
    return gp(f'Draw a {W} line {n} squares long. Start at the dot.', [f'{cap(W)} lines go [[{go if w == "h" else "straight up and down"}]]', f'Count the squares: [[{n}]]', f'Stop. The line is [[{a}]] long'], f'The {W} line is {n} squares long.', a, c, h, [d], [(f'Start at the dot. {{{cap(W)}}} is {go}.',), (f'Go {go}. Count |{n} squares|.', ['go', 'g', *s, *e, 'o', 'count']), (f'Stop at [{a}]. // The line goes {go}. // {cap(W)}: *{go}*.', ['pt', 'b', *e, '', 'b'])], ['Length:', a],
              (f'I go {go}. / I count {n} squares.', f'The line is [{a}] long.'), CVL, [dict(k='numberline', min=0, max=10)], s=f'Start at 0. Jump {n}.', done=done, dots=False)
def cross(r, nh, nv):
    c, h = 10, 6; H_ = [2, 4, 5][:nh]; V_ = [3, 6, 8][:nv]; a = f'{nh} horizontal, {nv} vertical'; ps = [['ln', f'h{y}', 1, y, 9, y, 'b'] for y in H_], [['ln', f'v{x}', x, 1, x, 5, 'o'] for x in V_]
    return gp(f'Draw {pl(nh, "horizontal line")} and {pl(nv, "vertical line")}. Make them cross.', [f'Draw {nh} [[across]]', f'Draw {nv} straight up and down', f'Check: [[w|{a}]]'], f'{pl(nh, "line")} across and {pl(nv, "line")} up and down.', a, c, h, [], [('Horizontal is across.', *ps[0]), ('Vertical is straight up and down.', *ps[1]), (f'Check: [{a}]. // The lines cross. // Across and up.',)], ['Lines:', a],
              ('First I draw across. / Then I draw up and down.', f'I have [{a}].'), CVL, [dict(k='shapes2d', task=dict(t='lines', ask='dia', say=['{Horizontal} goes across. |Vertical| goes straight up and down.', 'Look which way each line goes.'], sets=[dict(l='1', a=[[0, 2], [3, 2]]), dict(l='2', a=[[2, 0], [2, 3]])], eq=['Lines:', a], fin=f'[{a}].', why='Across and up.', echo='Across and up.'))], dots=False)
def hv(P): n = len(P); d = [(P[i], P[(i + 1) % n]) for i in range(n)]; return [i for i, (a, b) in enumerate(d) if a[1] == b[1]], [i for i, (a, b) in enumerate(d) if a[0] == b[0]]
def sidesw(P, done=0):
    c, r, Q = box(P); h, v = hv(P); a = f'{len(h)} horizontal, {len(v)} vertical'; S = lambda L, k: [['ln', f'e{i}', *Q[i], *Q[(i + 1) % len(Q)], k] for i in L]
    return gp('Count the horizontal sides and the vertical sides.', [f'Look across: [[{len(h)}]] horizontal', f'Look up and down: [[{len(v)}]] vertical', f'Write both: [[w|{a}]]'], a + '.', a, c, r, [sh(Q)], [('Find the sides that go across. They are {horizontal}.', *S(h, 'b')), ('Find the sides that go straight up and down. They are |vertical|.', *S(v, 'o')), (f'Count: [{a}]. // Slanted sides do not count. // Across, then up and down.',)], ['Sides:', a],
              ('Blue: the sides that go across. / Orange: the sides that go up and down.', f'The shape has [{a}].'), CVL, [dict(gt(c, r, [('Go around the shape. Look at each side.', sh(Q)), (f'Straight up and down: |{len(v)}|.', *S(v, 'o')), (f'Straight across: ~{len(h)}~.', *S(h, 'g')), f'The shape has [{a}]. // Check: no side is counted 2 times. // *Across*: horizontal. *Up and down*: vertical.'], ['Sides:', a]), k='gridmap')], done=done, did=S(h, 'b'))
def drawhv(w, h):
    P = [(0, 0), (w, 0), (w, h), (0, h)]; c, r, Q = box(P, c=10); a = 'square' if w == h else 'rectangle'; e = lambda i, k: ['go', f'e{i}', *Q[i], *Q[(i + 1) % 4], k, 'count']
    return gp(f'Draw a shape with 2 horizontal sides of {w} squares and 2 vertical sides of {h} squares. Name it.', [f'Draw {w} squares [[across]]', f'Draw {h} squares straight [[up]]', f'Close it. It is a [[{a}]]'], f'It is a {a}.', a, c, r, [], [(f'Draw a horizontal side: |{w} squares|.', e(0, 'o')), (f'Draw a vertical side: ~{h} squares~.', e(1, 'g')), (f'Draw the other 2 sides. It is a [{a}]. // 2 sides go across. 2 go up and down. // *4 right angles*.', ['sh', 's', [list(p) for p in Q], 'b', dict(nf=1)])], ['The shape:', a],
              (f'I draw {w} across. / I draw {h} up. / I close the shape.', f'It is a [{a}].'), CVL, [dict(k='shapes2d', shapes=[a])], s=f'Name the shape. 4 sides, 4 right angles.', dots=False)
def g2hv(slug, r):
    L3 = lambda i, k: scene(9, 5, [['ln', 'a', 2, 2, 7, 2, 'b' if k > 0 else 'k'], *([['ln', 'b', 4, 0, 4, 5, 'o']] if k > 1 else [])], 140, False)
    t1 = ty('Horizontal lines and vertical lines', chart('Horizontal or vertical?', 'which way does the line go?', [('Look across', '{b:Horizontal} lines go across, like the floor.', scene(9, 5, [['ln', 'a', 2, 2, 7, 2, 'b']], 140, False)), ('Look up and down', '{o:Vertical} lines go straight up and down, like a door.', scene(9, 5, [['ln', 'a', 4, 0, 4, 5, 'o']], 140, False)), ('Check', 'A slanted line is not horizontal and not vertical.', scene(9, 5, [['ln', 'a', 2, 1, 7, 4, 'n']], 140, False))], 'Long or short does not matter. Look which way the line goes.', '“Horizontal goes across. Vertical goes up and down.”'),
            [whichl(r, 'hvnh', 'h', 1), whichl(r, 'vnvh', 'v')], [whichl(r, 'nhhv', 'h'), whichl(r, 'hvnv', 'v'), drawl('h', 6), drawl('v', 4)])
    t2 = ty('Horizontal, vertical or neither?', chart('Horizontal, vertical or neither?', '3 lines', [('Find across', 'It goes across: write {b:horizontal}.', scene(9, 5, [['ln', 'a', 2, 2, 7, 2, 'b']], 140, False)), ('Find straight up', 'It goes straight up and down: write {o:vertical}.', scene(9, 5, [['ln', 'a', 4, 0, 4, 5, 'o']], 140, False)), ('Find slanted', 'It is slanted: write {y:neither}.', scene(9, 5, [['ln', 'a', 2, 4, 7, 1, 'n']], 140, False))], 'Look at the grid lines. A line that is a little slanted is still slanted.', '“Slanted is neither.”'),
            [namel(r, 'nh', 1), namel(r, 'vnh')], [namel(r, 'hnv'), namel(r, 'nvn'), cross(r, 1, 2), cross(r, 2, 3)])
    X = [(0, 0), (4, 0), (4, 3), (0, 3)]; c, h, Q = box(X); t3 = ty('Sides of a shape', chart('Sides of a shape', 'count the sides that go {b:across} and {o:up and down}', [('Look across', '{b:2} sides are horizontal.', scene(c, h, [sh(Q), ['ln', 'a', *Q[0], *Q[1], 'b'], ['ln', 'b', *Q[2], *Q[3], 'b']], 140)), ('Look up and down', '{o:2} sides are vertical.', scene(c, h, [sh(Q), ['ln', 'a', *Q[1], *Q[2], 'o'], ['ln', 'b', *Q[3], *Q[0], 'o']], 140)), ('Write both', '{y:2 horizontal, 2 vertical} {g:✓}', boxed(['{b:2} horizontal', '{o:2} vertical'], 140, 22))], 'Do not count the slanted sides.', '“2 sides go across. 2 sides go up and down.”'),
            [sidesw([(0, 0), (5, 0), (5, 3), (0, 3)], 1), sidesw([(0, 0), (4, 0), (0, 3)])], [sidesw([(0, 0), (5, 0), (3, 3), (0, 3)]), sidesw([(0, 0), (4, 0), (4, 2), (2, 2), (2, 4), (0, 4)]), drawhv(5, 2), drawhv(4, 4)])
    return [t1, t2, t3], [whichl(r, 'vhnv', 'v'), drawl('h', 5)]
# ------------------------------------------------------------------ parallel and perpendicular
def pair(k, r):
    """2 lines in 3 by 3 squares"""
    z = r.randrange(4)
    if k == 'par': return [((0, 0), (3, 0)), ((0, 2), (3, 2))], [((0, 0), (0, 3)), ((2, 0), (2, 3))], [((0, 0), (2, 3)), ((1.5 * 2 / 1.5 - 1, 0), (3, 3))], [((0, 2), (3, 3)), ((0, 0), (3, 1))]
    if k == 'perp': return [((0, 1), (3, 1)), ((1, 0), (1, 3))], [((0, 0), (3, 0)), ((2, 0), (2, 3))], [((0, 0), (3, 3)), ((0, 3), (3, 0))], [((0, 1), (3, 2)), ((1, 3), (2, 0))]
    return [((0, 0), (3, 0)), ((0, 1), (3, 3))], [((0, 0), (2, 3)), ((3, 0), (2, 3))], [((0, 0), (0, 3)), ((1, 0), (3, 3))], [((0, 3), (3, 1)), ((0, 0), (3, 1))]
def prow(kinds, r, u):
    o, L, u = [], [], set()
    for i, k in enumerate(kinds):
        q = uniq(u, lambda: (k, r.randrange(4))); a, b = pair(k, r)[q[1]]; x = i * 5 + .5; a, b = [tuple((p[0] + x, p[1]) for p in l) for l in (a, b)]; L.append((a, b)); o += [['ln', 'a' + AB[i], *a[0], *a[1], 'k'], ['ln', 'b' + AB[i], *b[0], *b[1], 'k'], ['tx', 't' + AB[i], x + 1.5, 3.75, AB[i], 'k']]
    return len(kinds) * 5 - 1, 4, L, o
CVP = (['Use 2 pencils. Put one on each line.', 'Do they go the same way? Parallel.', 'Do they make a square corner? Perpendicular.'], ['Mark 1 line. Look at the other one.', 'Try a paper corner where they meet.', 'Write the word.'])
FA = dict(par=('parallel', 'stay the same distance apart', 'They never meet.'), perp=('perpendicular', 'meet at a right angle', 'A paper corner fits.'))
def meet(a, b):
    """do the 2 drawn lines touch?"""
    o = lambda p, q, r: round((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]), 6); return o(*a, b[0]) * o(*a, b[1]) <= 0 and o(*b, a[0]) * o(*b, a[1]) <= 0
def crossp(a, b):
    """the point where 2 lines meet"""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = *a, *b; D = (x2 - x1) * (y4 - y3) - (y2 - y1) * (x4 - x3); t = ((x3 - x1) * (y4 - y3) - (y3 - y1) * (x4 - x3)) / D; return x1 + t * (x2 - x1), y1 + t * (y2 - y1)
def whichp(r, u, kinds, w, done=0):
    c, h, L, pl_ = prow(kinds, r, u); i = kinds.index(w); W, f, y = FA[w]; a = AB[i]; col_ = [['ln', 'a' + a, *L[i][0][0], *L[i][0][1], 'b'], ['ln', 'b' + a, *L[i][1][0], *L[i][1][1], 'o']]
    how = ['Look which way: they go the [[same]] way', 'Look at the space: it stays the [[same]]', f'Decide: [[{a}]] is parallel'] if w == 'par' else [f'Find where they meet: look at [[{lst(AB[j] for j, l in enumerate(L) if meet(*l))}]]', 'Try a square corner: it must [[fit]]', f'Decide: [[{a}]] is perpendicular']
    return gp(f'Find the {W} lines: A, B or C.', how, f'Pair {a}. {y}', a, c, h, pl_, [(f'{{{cap(W)}}} lines {f}.',), (f'Check each pair. The lines in |{a}| {f}.', *col_), (f'It is pair [{a}]. // {y} // {cap(W)}: *{f}*.',)], [cap(W) + ':', a],
              (f'I look for lines that {f}.', f'Pair [{a}] is {W}.'), CVP, [dict(k='shapes2d', task=dict(t='lines', ask=w, sets=[dict(l=AB[j], a=[[p[0], 4 - p[1]] for p in l[0]], b=[[p[0], 4 - p[1]] for p in l[1]]) for j, l in enumerate(L)], eq=[cap(W) + ':', a], fin=f'Pair [{a}].', why=y, echo=f'{cap(W)}.', pick=[a]))], done=done, H=120, did=[] if w == 'par' else [['pt', f'm{j}', *crossp(*l), '', 'r'] for j, l in enumerate(L) if meet(*l)])
def drawp(a, b, w):
    """draw a line parallel or perpendicular to a"""
    W, f, y = FA[w]; c, h = 10, 6; dash = [['jn', 'q', right([b[0], X, a[1]], 1, .6) if False else mark(a, b), 'g']] if w == 'perp' else []; m = ((a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2)
    st = [(f'{{{cap(W)}}} lines {f}. Look which way the line goes.',), ('Draw a second line ' + ('that goes the same way.' if w == 'par' else 'that crosses it. Make a square corner.'), ['ln', 'b', *b[0], *b[1], 'o'], *dash), (f'The lines are [{W}]. // {y} // {cap(W)}: *{f}*.',)]
    return gp(f'Draw a line {W} to this line.', [f'{cap(W)} lines [[{f}]]', 'Draw the second line', f'Check: the lines are [[{W}]]'], f'Any line {W} to it is right. This is 1 way.', W, c, h, [['ln', 'a', *a[0], *a[1], 'k']], st, ['The lines are:', W], ('I look which way the line goes. / ' + ('I count the same squares at each end.' if w == 'par' else 'I use the corner of a paper.'), f'My lines are [{W}].'), CVP,
              [dict(k='shapes2d', task=dict(t='lines', ask=w, grid=[c, h], sets=[dict(a=[[p[0], h - p[1]] for p in a], b=[[p[0], h - p[1]] for p in b], hide=True)], eq=['The lines are:', W], fin=f'The lines are [{W}].', why=y, echo=f'{cap(W)}.'))], dots=False)
def mark(a, b):
    """the square mark where a and b cross"""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = *a, *b; D = (x2 - x1) * (y4 - y3) - (y2 - y1) * (x4 - x3); t = ((x3 - x1) * (y4 - y3) - (y3 - y1) * (x4 - x3)) / D; X = (x1 + t * (x2 - x1), y1 + t * (y2 - y1)); f = lambda q: max(q, key=lambda p: math.dist(p, X))
    return right([X, f(a), f(b)], 0, .6)
CVF = (['Trace the shape. Cut it out.', 'Put a pencil on each side.', 'Find the sides that go the same way.'], ['Color 1 pair of sides red.', 'Color the next pair blue.', 'Count the pairs.'])
def howpar(P, done=0):
    c, r, Q = box(P); n = len(prs(P)); a = pl(n, 'pair')
    return gp('How many pairs of parallel sides does the shape have?', ['Look at the sides: find 2 that go the [[same]] way', 'Color the pair: this is pair [[1]]' if n else 'Color the pair: there is [[no]] pair', f'Look for more: [[{n}]] pair{"" if n == 1 else "s"} in all'], a + ' of parallel sides.', str(n), c, r, [sh(Q)], [('{Parallel} sides go the same way.',), ('Color each pair.' if n else 'No 2 sides go the same way.', *pairs(Q)), (f'There ' + ('is' if n == 1 else 'are') + f' [{a}]. // Parallel sides never meet. // *{a}*.',)], ['Pairs:', str(n)],
              ('I look for sides that go the same way. / I color each pair.', f'I count [{n}] pair{"" if n == 1 else "s"}.'), CVF, [dict(k='shapes2d', task=dict(t='props', S=[dict(l='A', p=[[x, r - y] for x, y in Q])], look=['par'], eq=['Pairs:', str(n)], fin=f'[{a}].', why='Parallel sides never meet.', echo='Count the pairs.'))], done=done)
def drawpar(n, P, words):
    c, r, Q = box(P, c=10); assert len(prs(P)) == n; a = pl(n, 'pair')
    return gp(f'Draw a shape with 4 sides and {words} of parallel sides. Join the dots.', ['Draw 2 sides that go the [[same]] way', 'Join the ends', f'Count the pairs: [[{n}]]'], f'Example: it has {a} of parallel sides.', str(n), c, r, [], [('Draw 2 sides that go the same way.', ['ln', 'p00', *Q[0], *Q[1], 'r'], ['ln', 'p01', *Q[2], *Q[3], 'r']), ('Join the ends.', sh(Q), *pairs(Q)), (f'It has [{a}]. // Parallel sides never meet. // *{a}*.',)], ['Pairs:', str(n)],
              ('I draw 2 sides that go the same way. / I close the shape.', f'It has [{n}] pair{"" if n == 1 else "s"}.'), CVF, [dict(k='shapes2d', task=dict(t='props', S=[dict(l='A', p=[[x, r - y] for x, y in Q])], look=['par'], eq=['Pairs:', str(n)], fin=f'[{a}].', why='Parallel sides never meet.', echo='Count the pairs.'))])
def g2pp(slug, r):
    u = set(); mk2 = lambda L, H=140: scene(9, 5, L, H, False); A = ['ln', 'a', 1, 1, 7, 1, 'b']
    t1 = ty('Parallel lines', chart('Parallel lines', 'which lines are {b:parallel}?', [('Look which way', '{b:Line 1} and {o:line 2} go the same way.', mk2([A, ['ln', 'b', 1, 4, 7, 4, 'o']])), ('Look at the space', 'It is {g:3 squares} here and {g:3 squares} there. It stays the same.', mk2([A, ['ln', 'b', 1, 4, 7, 4, 'o'], ['go', 'c', 2, 1, 2, 4, 'g', 'count'], ['go', 'd', 6, 1, 6, 4, 'g', 'count']])), ('Decide', 'They never meet. The lines are {y:parallel}. {g:✓}', mk2([['ln', 'a', 0, 1, 9, 1, 'b'], ['ln', 'b', 0, 4, 9, 4, 'o']]))], 'Parallel lines do not need the same length. They need to go the same way.', '“Same distance apart. They never meet.”'),
            [whichp(r, u, ['no', 'par', 'perp'], 'par', 1), whichp(r, u, ['par', 'no', 'no'], 'par')], [whichp(r, u, ['perp', 'no', 'par'], 'par'), whichp(r, u, ['no', 'par', 'perp'], 'par'), drawp(((2, 2), (8, 2)), ((2, 4), (8, 4)), 'par'), drawp(((2, 1), (5, 5)), ((5, 1), (8, 5)), 'par')])
    B = ['ln', 'b', 3, 0, 3, 5, 'o']; u = {x for x in u if x[0] == 'x'}
    t2 = ty('Perpendicular lines', chart('Perpendicular lines', 'which lines are {o:perpendicular}?', [('Find where they meet', 'The lines meet {y:here}.', mk2([A, B, ['pt', 'x', 3, 1, '', 'r']])), ('Try a square corner', 'Put a paper corner there. Does it fit?', mk2([A, B, ['sh', 'q', [[3, 1], [5, 1], [5, 3], [3, 3]], 'g']])), ('Decide', 'It fits. The lines are {y:perpendicular}. {g:✓}', mk2([A, B, ['jn', 'q', [[3.7, 1], [3.7, 1.7], [3, 1.7]], 'g']]))], 'Lines that meet are not always perpendicular. They must make a right angle.', '“Perpendicular lines make a square corner.”'),
            [whichp(r, u, ['perp', 'no', 'par'], 'perp', 1), whichp(r, u, ['no', 'no', 'perp'], 'perp')], [whichp(r, u, ['par', 'perp', 'no'], 'perp'), whichp(r, u, ['perp', 'par', 'no'], 'perp'), drawp(((4, 1), (4, 5)), ((2, 2), (8, 2)), 'perp'), drawp(((2, 4), (8, 4)), ((6, 1), (6, 5)), 'perp')])
    X = [(0, 0), (5, 0), (4, 3), (1, 3)]; c, h, Q = box(X); Pq = [(0, 0), (4, 0), (4, 2), (0, 2)]
    t3 = ty('Parallel sides', chart('Parallel sides', 'how many pairs?', [('Look at the sides', 'Find 2 sides that go the {r:same way}.', scene(c, h, [sh(Q)], 140)), ('Color the pair', 'The 2 {r:red} sides are parallel. This is pair 1.', scene(c, h, [sh(Q), *pairs(Q)], 140)), ('Look for more', 'The other 2 sides do not go the same way. {y:1 pair} {g:✓}', boxed(['{y:1 pair}'], 140, 28))], 'Check all the sides. Slanted sides can be parallel, too.', '“2 sides that go the same way are 1 pair.”'),
            [howpar([(0, 0), (5, 0), (5, 3), (0, 3)], 1), howpar([(0, 0), (5, 0), (3, 3), (0, 3)])], [howpar([(0, 0), (4, 0), (6, 3), (2, 3)]), howpar([(2, 0), (4, 3), (2, 4), (0, 3)]), drawpar(2, [(0, 0), (5, 0), (5, 2), (0, 2)], '2 pairs'), drawpar(1, [(0, 0), (6, 0), (4, 3), (1, 3)], 'only 1 pair')])
    u = set(); return [t1, t2, t3], [whichp(random.Random(slug + 'x'), u, ['perp', 'par', 'no'], 'perp'), drawp(((3, 1), (3, 5)), ((6, 1), (6, 5)), 'par')]
# ------------------------------------------------------------------ polygons
def names(P, done=0, opts=''):
    n = len(P); c, r, Q = box(P); a = NM[n]
    return gp('Count the sides. Write the name of the shape.', ['Start at 1 side: mark it', f'Count the sides: [[{n}]]', f'Say the name: {"an" if a[0] in "aeiou" else "a"} [[{a}]]'], f'{n} sides. It is {an(a)}.', a, c, r, [sh(Q)], [('Start at 1 side. Go around the shape.',), (f'Count the sides: |{", ".join(map(str, range(1, n + 1)))}|.', *nums(Q)), (f'{n} sides: it is {an(a).split()[0]} [{a}]. // The number of sides gives the name. // *{n} sides*: {a}.',)], ['The shape:', a], (f'I count the sides: {n}.', f'It is {an(a).split()[0]} [{a}].'), CVS, [geo(P)], done=done, did=[['ln', 'm', *Q[0], *Q[1], 'o']])
def drawn(n, P, extra='', done=0):
    c, r, Q = box(P, c=10); a = NM[n]; aa = an(a).split()[0]
    return gp(f'Draw {an(a)}{extra}. Join the dots.', [f'{cap(an(a))} has [[{n}]] sides', f'Draw {n} straight sides', f'Close it. It is {aa} [[{a}]]'], f'Any closed shape with {n} straight sides is right.', a, c, r, [], [(f'{cap(an(a))} has {{{n} sides}}.', *[['pt', f'd{i}', *q, '', 'o'] for i, q in enumerate(Q)]), (f'Join the dots. Count |{n} straight sides|.', sh(Q, 'k'), *nums(Q)), (f'The last side meets the first side. It is {aa} [{a}]. // It is closed. // *{n} sides*: {a}.',)], ['The shape:', a], (f'I need {n} straight sides. / The last side meets the first side.', f'I drew {aa} [{a}].'), CVS, [geo(P)], done=done)
def size(P, done=0):
    w, h = max(p[0] for p in P), max(p[1] for p in P); c, r, Q = box(P, c=10); a = f'{w} and {h} squares' if w != h else f'{w} squares'; q = 'Find the lengths of the sides of the rectangle.' if w != h else 'Find the length of each side of the square.'
    return gp(q, [f'Count across: [[{w}]] squares', f'Count up: [[{h}]] squares', f'Write the size: [[w|{a}]]'], (f'The sides are {w} squares and {h} squares long.' if w != h else f'Each side is {w} squares long.'), a, c, r, [sh(Q)], [('Start at 1 corner.', ['pt', 'a', *Q[0], '', 'o']), (f'Count across: |{w}|.', ['go', 'x', *Q[0], *Q[1], 'o', 'count']), (f'Count up: ~{h}~.', ['go', 'y', *Q[1], *Q[2], 'g', 'count']), (f'The sides: [{a}]. // Count the spaces, not the dots. // Opposite sides are *equal*.',)], ['Sides:', a],
              ('I count the spaces between the dots.', f'The sides are [{a}] long.'), CVZ, [dict(gt(c, r, [('The spaces between the dots are 1 square long.', sh(Q), ['pt', 'a', *Q[0], '', 'o']), (f'This side is |{w}| long. The opposite side is the same.', ['go', 'x', *Q[0], *Q[1], 'o', 'count'], ['go', 'z', *Q[3], *Q[2], 'o', 'count']), (f'This side is ~{h}~ long. The opposite side is the same.', ['go', 'y', *Q[1], *Q[2], 'g', 'count'], ['go', 'v', *Q[0], *Q[3], 'g', 'count']), f'The sides: [{a}]. // Each jump is 1 square. // Opposite sides are *equal*.'], ['Sides:', a]), k='gridmap')], done=done, did=[['go', 'x', *Q[0], *Q[1], 'o', 'count']])
CVZ = (['Put your finger on a corner.', 'Jump from dot to dot. Count the jumps.', 'Do the next side.'], ['Draw a small jump for each square.', 'Write the number on the side.', 'Do the next side.'])
def drawz(w, h):
    P = [(0, 0), (w, 0), (w, h), (0, h)]; c, r, Q = box(P, c=10); s = w == h; a = 'square' if s else 'rectangle'; e = lambda i, k: ['go', f'e{i}', *Q[i], *Q[(i + 1) % 4], k, 'count']
    return gp(f'Draw a {a}. ' + (f'Each side is {w} squares long.' if s else f'It is {w} squares long and {h} squares wide.'), [f'Draw {w} squares [[across]]', f'Draw {h} squares [[up]]', f'Close it. It is a [[{a}]]'], f'It is a {w} by {h} {a}.', a, c, r, [], [(f'Go across: |{w} squares|.', e(0, 'o')), (f'Go up: ~{h} squares~.', e(1, 'g')), (f'Draw the last 2 sides. It is a [{a}]. // Opposite sides are equal. // *4 right angles*.', ['sh', 's', [list(p) for p in Q], 'b', dict(nf=1)])], ['The shape:', a], (f'I count {w} across. / I count {h} up.', f'I drew a [{a}].'), CVZ, [dict(k='shapes2d', shapes=[a])], s='Name the shape. 4 sides, 4 right angles.')
def arcp(a, b, bulge=1.1, n=14):
    """a curved side from a to b"""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); L = math.dist(a, b); u = ((b[1] - a[1]) / L, -(b[0] - a[0]) / L); return [[a[0] + (b[0] - a[0]) * t / n + u[0] * bulge * math.sin(math.pi * t / n), a[1] + (b[1] - a[1]) * t / n + u[1] * bulge * math.sin(math.pi * t / n)] for t in range(n + 1)]
WHY = {'ok': 'It has straight sides and it is closed.', 'curve': 'It has a curved side.', 'open': 'It is not closed.', 'cross': 'Its sides cross.'}
def isit(P, bad, name='', done=0):
    """is the shape a polygon (or a triangle)? bad = ok, curve or open"""
    c, r, Q = box(P); n = len(P); W = name or 'polygon'; ok = bad == 'ok'; a = 'Yes' if ok else 'No'
    path = [list(q) for q in Q] + [list(Q[0])]
    if bad == 'curve': path = [list(q) for q in Q[:-1]] + arcp(Q[-1], Q[0])
    if bad == 'open': path = [list(q) for q in Q] + [[Q[-1][0] + (Q[0][0] - Q[-1][0]) * .45, Q[-1][1] + (Q[0][1] - Q[-1][1]) * .45]]
    hot = ['jn', 'h', arcp(Q[-1], Q[0]), 'r'] if bad == 'curve' else ['pt', 'h', *path[-1], '', 'r'] if bad == 'open' else None
    how = [f'Check the sides: all straight? [[{"No" if bad == "curve" else "Yes"}]]', f'Look for a gap: is it closed? [[{"No" if bad == "open" else "Yes"}]]', f'Decide: a {W}? [[{a}]]']
    if name: how = [f'Check the sides: 3 straight sides? [[{"No" if bad in ("curve", "n") else "Yes"}]]'] + how[1:]
    y = WHY[bad] if bad != 'n' else f'It has {n} sides.'
    s = [(f'A {{{W}}} has {"3 " if name else ""}straight sides. It is closed.',), (f'Look at each side. {y}', *([hot] if hot else nums(Q) if bad == 'n' else [['jn', 's', path, 'g']])), (f'Is it a {W}? [{a}]. // {y} // {"3 s" if name else "S"}traight sides, *closed*.',)]
    return gp(f'Is this shape a {W}? Circle Yes or No. Write why.', how, f'{a}. {y}', a, c, r, [['jn', 's', path, 'k']], s, [cap(W) + '?', a], ('I check the sides. / I check that it is closed.', f'[{a}]. {y}'), (['Trace the shape with your finger.', 'Is there a curve? Is there a hole?', f'No curve and no hole: a {W}.'], ['Mark each straight side.', 'Circle a curve or a hole.', 'Write Yes or No.']), [dict(gt(c, r, [(f'This is a {W}. Its sides are straight. It is closed.', sh(Q, 'g')), (f'Now look at our shape. {y}', ['-', 's'], ['jn', 't', path, 'k'], *([hot] if hot else [])), (f'Is it a {W}? [{a}]. // {y} // *Straight* sides, *closed*.',)], [cap(W) + '?', a]), k='gridmap')], done=done, did=[hot] if bad == 'curve' else [])
def last(P, k=1):
    """k sides are missing: draw them, name the shape"""
    n = len(P); c, r, Q = box(P, c=10); a = NM[n]; aa = an(a).split()[0]; o = [['jn', 's', [list(q) for q in (Q if k == 1 else Q[:-1])], 'k']]; new = [['ln', 'm', *Q[-1], *Q[0], 'r']] + ([['ln', 'm2', *Q[-2], *Q[-1], 'r']] if k == 2 else [])
    return gp(('1 side is missing. Draw it.' if k == 1 else f'Draw 2 more sides to make {an(a)}.') + ' Name the shape.' * (k == 1), [f'Join the [[2]] ends' + (' with a straight line' if k == 1 else ''), f'Count the sides: [[{n}]]', f'It is {aa} [[{a}]]'], f'It is {an(a)}. It has {n} sides.', a, c, r, o, [('The shape is not closed. Find the 2 ends.', ['pt', 'e1', *Q[0], '', 'o'], ['pt', 'e2', *(Q[-1] if k == 1 else Q[-2]), '', 'o']), ('Draw the missing side.' if k == 1 else 'Draw 2 sides. Close the shape.', ['-', 'e1', 'e2'], *new), (f'Count {n} sides. It is {aa} [{a}]. // Now it is closed. // *{n} sides*: {a}.', *nums(Q))], ['The shape:', a], (f'I close the shape. / I count {n} sides.', f'It is {aa} [{a}].'), CVS, [geo(P)])
def chPoly(big=False):
    P = BANK[5][0]; c, h, Q = box(P); C = [list(q) for q in Q]
    return chart('Is it a polygon?', '3 shapes', [('Check the sides', 'A {r:curved} side: not a polygon.', scene(c, h, [['jn', 's', C[:4] + arcp(Q[3], Q[4]) + [C[0]], 'k'], ['jn', 'h', arcp(Q[3], Q[4]), 'r']], 140)), ('Look for a gap', 'A {r:gap}: it is not closed. It is not a polygon.', scene(c, h, [['jn', 's', C + [[Q[4][0], 2]], 'k'], ['pt', 'a', Q[4][0], 2, '', 'r']], 140)), ('Decide', 'Straight sides, no gap: it is a {g:polygon}. {g:✓}', scene(c, h, [sh(Q, 'g')], 140))], 'A circle is closed, but it is curved. It is not a polygon.', '“Straight sides, all closed: a polygon.”')
def chName(G3=False):
    P = BANK[5][1] if G3 else BANK[6][0]; n = len(P); c, h, Q = box(P); a = NM[n]
    return chart('Name the shape', 'how many sides?', [('Start at 1 side', 'Mark it. Go around the shape.', scene(c, h, [sh(Q), ['ln', 'a', *Q[0], *Q[1], 'o']], 140)), ('Count the sides', f'{{o:{", ".join(map(str, range(1, n + 1)))}}}. There are {n} sides.', scene(c, h, [sh(Q), *nums(Q)], 140)), ('Say the name', f'{n} sides: {{y:{a}}} {{g:✓}}', boxed(['3 triangle', '4 quadrilateral', '5 pentagon', '6 hexagon'] + ['8 octagon'] * G3, 140, 18))], 'Count each side 1 time. Stop where you started.', f'“It has {n} sides. It is {an(a)}.”')
def g2poly(slug, r):
    K = Take(r); t1 = ty('Name the shape', chName(), [names(K(5), 1), names(K(4))], [names(K(3)), names(K(6)), drawn(3, K(3)), drawn(6, K(6))])
    R = lambda w, h: [(0, 0), (w, 0), (w, h), (0, h)]; c, h, Q = box(R(5, 3), c=10); e = lambda i, k: ['go', f'e{i}', *Q[i], *Q[(i + 1) % 4], k, 'count']
    t2 = ty('The right size', chart('The right size', 'a rectangle {o:5} squares long and {g:3} squares wide', [('Count across', 'Start at a corner. Count {o:5} spaces.', scene(c, h, [e(0, 'o')], 140)), ('Count up', 'Count {g:3} spaces.', scene(c, h, [e(0, 'o'), e(1, 'g')], 140)), ('Write the size', '{o:5} squares and {g:3} squares. The opposite sides are equal. {g:✓}', scene(c, h, [sh(Q, 'b'), ['tx', 'a', Q[0][0] + 2.5, Q[0][1] - .55, '5', 'o'], ['tx', 'b', Q[1][0] + .5, Q[1][1] + 1.5, '3', 'g']], 140))], 'Count the spaces between the dots, not the dots.', '“5 across and 3 up. The opposite sides are equal.”'), [size(R(5, 2), 1), size(R(3, 3))], [size(R(4, 3)), size(R(6, 2)), drawz(4, 4), drawz(6, 3)])
    t3 = ty('Is it a polygon?', chPoly(), [isit(K(4), 'curve', done=1), isit(K(5), 'ok')], [isit(K(3), 'open'), isit(K(6), 'curve'), last(K(4)), last(K(5))])
    return [t1, t2, t3], [names(K(5)), drawz(5, 2)]
def reg(P, done=0, name=''):
    """regular or irregular, on dots: a square has 4 equal sides and 4 right angles"""
    c, r, Q = fbox(P); S = lens(P); A = angs(P); eq = max(S) - min(S) < .01; ea = max(A) - min(A) < .6; ok = eq and ea; a = 'regular' if ok else 'irregular'; nm = name or 'shape'
    return gp(f'Is this {nm} regular or irregular?', [f'Check the sides: all equal? [[{"Yes" if eq else "No"}]]', f'Check the angles: all equal? [[{"Yes" if ea else "No"}]]', f'Decide: it is [[{a}]]'], f'It is {a}. ' + ('The sides are equal and the angles are equal.' if ok else 'The sides are not all equal.' if not eq else 'The angles are not all equal.'), a, c, r, [sh(Q)],
              [('{Regular}: all the sides are equal and all the angles are equal.',), (f'Check the sides. They are |{"" if eq else "not "}all equal|.', *([['ln', f'e{i}', *Q[i], *Q[(i + 1) % len(Q)], 'o'] for i in (range(len(Q)) if eq else (S.index(max(S)), S.index(min(S))))])), (f'Check the angles. They are ~{"" if ea else "not "}all equal~.', *marks(Q)), (f'It is [{a}]. // A regular shape needs both. // Equal sides *and* equal angles.',)], ['The shape:', a], ('I check the sides. / I check the angles.', f'The shape is [{a}].'), CVR, [geo(P) if whole(P) else dict(k='shapes2d', shapes=[dict(name=NM[len(P)], regular=ok)])], done=done, dots=True if whole(P) else None, s=f'Is this shape regular or irregular?', did=[['ln', f'e{i}', *Q[i], *Q[(i + 1) % len(Q)], 'o'] for i in (range(len(Q)) if eq else (S.index(max(S)), S.index(min(S))))])
CVR = (['Measure each side with a paper strip.', 'Check each corner.', 'All the same? It is regular.'], ['Mark the equal sides.', 'Mark the equal angles.', 'Write regular or irregular.'])
def drawreg(n, P, ok, done=0):
    c, r, Q = box(P, c=10); a = 'regular' if ok else 'irregular'; nm = NM[n]
    return gp(f'Draw {an(a)} {nm}. Join the dots.', [f'{cap(an(nm))} has [[{n}]] sides', 'Make all the sides and angles equal' if ok else 'Make some sides longer', f'Check: it is [[{a}]]'], 'It is a square: equal sides, equal angles.' if ok else f'Any {nm} with sides that are not all equal is right.', a, c, r, [], [(f'{cap(an(nm))} has {{{n} sides}}.', *[['pt', f'd{i}', *q, '', 'o'] for i, q in enumerate(Q)]), ('Make 4 equal sides and 4 right angles.' if ok else 'Make some sides long and some sides short.', sh(Q)), (f'It is [{a}]. // {"A square is a regular quadrilateral." if ok else "The sides are not all equal."} // Regular: *all equal*.', *nums(Q))], ['The shape:', a], (f'I need {n} sides. / ' + ('All the sides are equal.' if ok else 'The sides are not all equal.'), f'My {nm} is [{a}].'), CVR, [geo(P)], done=done)
def g3poly(slug, r):
    K = Take(r); t1 = ty('Name the polygon', chName(True), [names(K(6), 1), names(K(5))], [names(K(8)), names(K(4)), drawn(5, K(5)), drawn(8, K(8))])
    t2 = ty('Is it a polygon?', chPoly(), [isit(K(5), 'curve', done=1), isit(K(6), 'ok')], [isit(K(4), 'open'), isit(K(3), 'curve'), last(K(6)), last(K(5))])
    Rr = lambda w, h: [(0, 0), (w, 0), (w, h), (0, h)]; c, h, Q = box(Rr(5, 3)); E = lambda k, I: [['ln', f'e{i}', *Q[i], *Q[(i + 1) % 4], k] for i in I]
    t3 = ty('Regular or irregular?', chart('Regular or irregular?', 'a rectangle', [('Check the sides', 'Are they {o:all equal}? No. 2 are long, 2 are short.', scene(c, h, [sh(Q), *E('o', (0, 2)), *E('b', (1, 3))], 140)), ('Check the angles', 'Are they {g:all equal}? Yes. 4 right angles.', scene(c, h, [sh(Q), *marks(Q)], 140)), ('Decide', 'Regular needs both. This is {y:irregular}. {g:✓}', boxed(['equal sides: no', 'equal angles: yes', '{y:irregular}'], 140, 20))], 'Equal angles are not enough. The sides must be equal, too.', '“All sides equal and all angles equal: regular.”'),
            [reg(Rr(3, 3), 1), reg(K(5))], [reg(Rr(5, 2), name='rectangle'), reg([(2, 0), (4, 2), (2, 4), (0, 2)]), drawreg(4, K(4), False), drawreg(4, Rr(4, 4), True)])
    return [t1, t2, t3], [names(K(6)), drawreg(6, K(6), False)]
def lessons(): I = index(); return {s: build(s, *f(s, random.Random(s)), I) for s, f in MAKE.items()}
MAKE = {'g2-horizontal-and-vertical': g2hv, 'g2-parallel-and-perpendicular': g2pp, 'g2-draw-polygons': g2poly, 'g3-polygons': g3poly}


# ------------------------------------------------------------------ the skill pages (skill.py): new problems for each type
def skill_more():
    R = lambda w, h: [(0, 0), (w, 0), (w, h), (0, h)]
    return {
        'g2-horizontal-and-vertical': [[], [], [sidesw(R(3, 3)), sidesw([(0, 0), (4, 0), (4, 3)]), sidesw([(0, 0), (5, 0), (4, 3), (1, 3)]), sidesw([(0, 0), (4, 0), (4, 2), (2, 4), (0, 2)]), sidesw([(0, 0), (3, 0), (3, 2), (5, 2), (5, 4), (0, 4)]), sidesw([(0, 0), (3, 2), (3, 4), (0, 4)]), sidesw([(2, 0), (4, 2), (2, 4), (0, 2)]), drawhv(3, 3), drawhv(4, 2), drawhv(6, 3), drawhv(2, 4)]],
        'g2-parallel-and-perpendicular': [[], [], [howpar(R(4, 4)), howpar([(0, 0), (6, 0), (4, 3), (2, 3)]), howpar([(0, 0), (4, 0), (2, 3)]), howpar([(0, 0), (3, 0), (5, 4), (2, 4)]), howpar([(0, 0), (4, 0), (5, 3), (0, 3)]), howpar([(0, 0), (4, 1), (3, 4), (0, 3)]), howpar([(1, 0), (4, 0), (5, 2), (4, 4), (1, 4), (0, 2)]), drawpar(2, R(3, 3), '2 pairs'), drawpar(1, [(0, 0), (5, 0), (3, 3), (0, 3)], 'only 1 pair'), drawpar(2, [(0, 0), (4, 0), (6, 3), (2, 3)], '2 pairs')]],
        'g2-draw-polygons': [[], [size(R(5, 3)), size(R(2, 2)), size(R(3, 2)), size(R(4, 4)), size(R(6, 4)), size(R(4, 2)), drawz(5, 4), drawz(3, 3), drawz(6, 2), drawz(4, 3), drawz(2, 2)], []]}
