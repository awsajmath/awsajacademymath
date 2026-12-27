"""Mastery Practice for Pre-K: put shapes together, cut them, fold them, copy a picture (4 lessons)."""
from ps_kit import *
from ps_flat import match_, mark
from qg_kit import poly

Q = 'stroke="#111" stroke-width="2.4" stroke-linejoin="round"'
def pg(P, f=W, dash=False, w=2.4, c='#111'): return f'<path d="M{"L".join(f"{a:.1f} {b:.1f}" for a, b in P)}Z" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"{" stroke-dasharray=" + chr(34) + "7 5" + chr(34) if dash else ""}/>'
def rc(x, y, w, h): return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
def ci(x, y, r): return ('c', x, y, r)
def shp_(p, f=W, dash=False): return (f'<circle cx="{p[1]}" cy="{p[2]}" r="{p[3]}" fill="{f}" {Q}{" stroke-dasharray=" + chr(34) + "7 5" + chr(34) if dash else ""}/>' if p[0] == 'c' else pg(p, f, dash))
# pictures made of shapes, in a box 100 wide and 100 high: name: [(shape, its points)]
PIC = dict(
    house=[('square', rc(22, 42, 56, 56)), ('triangle', [(12, 42), (50, 4), (88, 42)]), ('circle', ci(50, 68, 12))],
    boat=[('rectangle', rc(10, 74, 80, 22)), ('triangle', [(48, 6), (48, 74), (88, 74)]), ('square', rc(24, 52, 22, 22))],
    rocket=[('rectangle', rc(34, 30, 32, 56)), ('triangle', [(34, 30), (50, 2), (66, 30)]), ('circle', ci(50, 50, 9)), ('triangle', [(34, 60), (34, 86), (12, 86)]), ('triangle', [(66, 60), (66, 86), (88, 86)])],
    tree=[('rectangle', rc(42, 70, 16, 28)), ('triangle', [(14, 70), (50, 30), (86, 70)]), ('triangle', [(24, 36), (50, 2), (76, 36)])],
    truck=[('square', rc(6, 30, 46, 46)), ('square', rc(52, 46, 30, 30)), ('circle', ci(24, 80, 12)), ('circle', ci(66, 80, 12))],
    robot=[('square', rc(34, 4, 32, 32)), ('rectangle', rc(26, 36, 48, 36)), ('rectangle', rc(30, 72, 14, 26)), ('rectangle', rc(56, 72, 14, 26))],
    lollipop=[('circle', ci(50, 30, 28)), ('rectangle', rc(45, 58, 10, 40))],
    fish=[('circle', ci(40, 50, 30)), ('triangle', [(68, 50), (96, 26), (96, 74)])],
    face=[('circle', ci(50, 52, 44)), ('circle', ci(34, 42, 6)), ('circle', ci(66, 42, 6)), ('triangle', [(50, 50), (58, 64), (42, 64)])])
def cen(p): return (p[1], p[2]) if p[0] == 'c' else (sum(a for a, _ in p) / len(p), sum(b for _, b in p) / len(p))
def spots(n, miss=()):
    """where each part's number goes: its middle, or the free place in it that is farthest from the other numbers when a later part
    lies on its middle (the window on the house), so that no number hides another"""
    C = {i: cen(p) for i, (_, p) in enumerate(PIC[n]) if i not in miss}; d = lambda a, b: ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** .5
    for i in list(C):
        p = PIC[n][i][1]; rest = [C[j] for j in C if j != i]
        if not rest or min(d(C[i], q) for q in rest) >= 20: continue
        if not any(j > i and d(C[i], C[j]) < 20 for j in C): continue
        if p[0] == 'c': G = [(p[1] + dx, p[2] + dy) for dx in range(-50, 51, 2) for dy in range(-50, 51, 2) if d((dx, dy), (0, 0)) <= p[3] - 11]
        else:
            X, Y = [a for a, _ in p], [b for _, b in p]; G = [(x, y) for x in range(int(min(X)) + 11, int(max(X)) - 10) for y in range(int(min(Y)) + 11, int(max(Y)) - 10)]
        if G: C[i] = max(G, key=lambda g: (round(min(d(g, q) for q in rest), 1), -abs(g[0] - cen(p)[0])))
    return C
def pict(n, x, y, z, only=None, miss=(), col=None, num=False, hole=(), swap=None, f=W):
    """a picture round x, y; miss = parts left out; hole = parts only as a dashed place; col = {part: color}; swap = {part: (shape, points)}"""
    o = ''
    for i, (s, p) in enumerate(PIC[n]):
        if swap and i in swap: s, p = swap[i]
        if i in miss: continue
        o += shp_(p, (col or {}).get(i, '#ddd' if i in hole else f), i in hole)
    if num: o += ''.join(nb(round(a, 1), round(b, 1), i + 1) for i, (a, b) in spots(n, miss).items())
    q = z / 100; return f'<g transform="translate({x - z / 2:.1f} {y - z / 2:.1f}) scale({q:.3f})">{o}</g>'
def nb(x, y, n, c=RE): return f'<circle cx="{x}" cy="{y}" r="9.5" fill="#fff" stroke="{c}" stroke-width="1.6"/>' + tx(x, y + 6, n, 16, c)
CC_ = (LB, LO, HH, TT, OO)

# ---------------------------------------------------------------- how many pieces?
def pieces(n, nums, done=0, miss=()):
    k = len(PIC[n]) - len(miss); f = lambda c: svg(128, pict(n, 110, 64, 118, miss=miss, col=dict(enumerate(CC_)) if c else None, num=c))
    return number(f'How many shapes make the {n}? Circle.', f(0), f(1), [f'Touch and count: [[{upto(k)}]]', f'Circle [[{k}]].'], k, 'shapes', 'I touch each shape 1 time.', nums, done)
def chPieces(): f = lambda m: svg(110, pict('house', 110, 55, 104, miss=(2,), col={i: LB for i in range(m)}, num=False) + (''.join(nb(x, y, i + 1) for i, (x, y) in enumerate([(110, 73), (110, 30)]) if i < m))); return ch('Count the shapes', 'How many shapes make the house?', [('Touch', 'A square. Say {r:1}.', f(1)), ('Count', 'A triangle. Say {r:2}.', f(2)), ('Circle', '{y:2} shapes make the house.', svg(110, body(chs((1, 2, 3), 2))))], 'Touch each shape <b>1 time</b>.', '2 shapes make a house.')
def chs(nums, hit=None):
    from pa_count import choose
    return svg(110, choose(nums, hit, 55))
# ---------------------------------------------------------------- which 2 shapes make it?
def which2(n, L, done=0, miss=()):
    S_ = [s for i, (s, _) in enumerate(PIC[n]) if i not in miss]; N = [base(x) for x in L]; hit = [i for i, x in enumerate(N) if x in S_]; a = ands([f'the {N[i]}' for i in hit]); wh = {x: f'It is in the {n}' if x in S_ else f'It is not in the {n}' for x in N}
    f = lambda k: svg(182, pict(n, 110, 46, 86, miss=miss, col=dict(enumerate((LB, LO))) if k else None) + g_(0, 92, body(show(L, hit if k else [], col={h: (LB, LO)[S_.index(N[h])] for h in hit} if k else None)))); T = [toolname(x, i) for i, x in enumerate(L)]; short = ands([N[i] for i in hit]); r = f'The {n} has a {S_[0]} and a {S_[1]}.'
    return pic(f'Circle the 2 shapes in the {n}.', f(0), f(1), [f'I see a [[{N[hit[0]]}]].', 'Circle 2 shapes.'], cap(a) + '.', short, [asktool(f'Is it in the {n}?', T, hit, [f'in the {n}', 'no'], f'Circle [{short}].', r, f'We use <b>{short}</b>.', (f'The {n}:', short), names=N), boxtool([(T[i], 0 if i in hit else 1, wh[N[i]], N[i]) for i in range(len(L))], [f'in the {n}', 'not used'], f'Look at the [{n}].', f'Circle [{short}].', r, f'We use <b>{short}</b>.', (f'The {n}:', short))], r, f'Circle [{short}].', (['Take paper shapes.', f'Make the {n}.', f'Use {a}.'], [f'Look at the {n}.', 'Find each shape.', 'Circle 2 shapes.']), done)
def missing(n, i, done=0, what='', verb='Draw'):
    """draw the shape that is not there: the whole picture is next to it, or a dashed place"""
    s, p = PIC[n][i]; f = lambda k: svg(130, pict(n, 56, 65, 100, col={i: YE} if k else None) + ar(110, 65, 124, 65, '#111', 3) + pict(n, 170, 65, 100, miss=() if k else (i,), col={i: L5} if k else None)); r = f'The {n} has a {s}.'
    return pic(f'Copy the {n}. Draw what is missing.', f(0), f(1), [f'The [[{s}]] is missing.', f'Draw the {s}.'], f'Draw the {s}.', s, [lookup(['Shape', f'the {n}', 'the copy'], [[q, 'yes', ('yes' if j != i else 'no') + ''] for j, (q, _) in enumerate(PIC[n]) if j < 3 and (q != s or j == i)], [f'Look at the [{n}].', 'Look at the copy. Find each shape.', f'We draw the [{s}].'], ('Missing:', s), r, f'The *{s}* was missing.'), dict(k='shapes2d', shapes=[dict(name=s)], show=['sides'])], r, f'I draw the [{s}].', (['Take paper shapes.', f'Make the same {n}.', f'Add the {s}.'], ['Look at the first picture.', 'Look at the copy.', f'Draw the {s}.']), done)
def part(n, i, L, done=0):
    """circle the shape that is missing"""
    s = PIC[n][i][0]; j = L.index(s); f = lambda k: svg(182, pict(n, 60, 46, 88, col={i: YE} if k else None) + ar(102, 46, 118, 46, '#111', 3) + pict(n, 160, 46, 88, miss=() if k else (i,), col={i: L5} if k else None) + g_(0, 92, body(show(L, [j] if k else [])))); r = f'The {n} has a {s}. The copy has no {s}.'; T = [toolname(x, q) for q, x in enumerate(L)]; a = f'the {s}'
    return pic('What is missing? Circle the shape.', f(0), f(1), ['Look at the [[2]] pictures.', f'Circle {a}.'], cap(a) + '.', a, [asktool('Is it missing?', T, [j], ['missing', 'no'], f'Circle [{a}].', r.split('. ')[0] + '.', f'<b>{cap(a)}</b> is missing.', ('Missing:', a), names=L), match_(s, L, j, r)], r.replace('. T', '. / T'), f'Circle [{a}].', (['Take paper shapes.', f'Make the {n}.', 'See which shape is left.'], ['Look at the first picture.', 'Look at the second picture.', f'Circle {a}.']), done)
# the same picture: each copy can have 1 change
CHG = dict(house=[('no window', dict(miss=(2,))), ('a square window', dict(swap={2: ('square', rc(38, 56, 24, 24))}))], boat=[('no sail', dict(miss=(1,))), ('no small square', dict(miss=(2,)))], rocket=[('no window', dict(miss=(2,))), ('no top', dict(miss=(1,)))], face=[('1 eye', dict(miss=(1,))), ('no nose', dict(miss=(3,)))], tree=[('no top', dict(miss=(2,))), ('no trunk', dict(miss=(0,)))], truck=[('1 wheel', dict(miss=(3,))), ('no front', dict(miss=(1,)))])
def same(n, at_, done=0, k_=2):
    """circle the copy that is the same; at_ = its place"""
    C = [dict(z=c, t=t) for t, c in CHG[n]][:k_]; O = [(t, c) for t, c in CHG[n]][:k_]; O.insert(at_, ('the same', {})); P_ = ['the first one', 'the second one', 'the third one'] if k_ == 2 else ['the first one', 'the second one']; m = len(O); xs = (38, 110, 182) if m == 3 else (60, 160); z = 66 if m == 3 else 80; a = P_[at_]
    f = lambda k: svg(182, pict(n, 110, 45, 84, f=YE if k else W) + '<path d="M14 94H206" stroke="#999" stroke-width="1.6"/>' + ''.join(pict(n, x, 140, z, f=L5 if k and i == at_ else W, **c) for i, (x, (t, c)) in enumerate(zip(xs, O))) + (f'<rect x="{xs[at_] - z / 2 - 1.5}" y="{140 - z / 2 - 5}" width="{z + 3}" height="{z + 9}" rx="14" fill="none" stroke="{GR}" stroke-width="4"/>' if k else '')); r = 'Each shape is the same.'
    return pic(f'Circle the {n} that is the same.', f(0), f(1), ['Look at the [[top]] picture.', f'Circle {a}.'], cap(a) + ' is the same.', a, [lookup(['Copy', 'What we see'], [[P_[i].replace('the ', ''), t + f'@{1 if i != at_ else 2}'] for i, (t, _) in enumerate(O)], [f'Look at the [{n}]. Then look at each copy.', 'These are not the same: ' + ' / '.join(t for t, _ in O if t != 'the same').replace(' / ', ', ') + '.', f'All the shapes are there. Circle [{a}].'], ('The same:', a), r, f'*{cap(a)}* is the same.'), asktool('Is it the same?', [f'word {i + 1}' for i in range(m)], [at_], ['the same', 'not the same'], f'Circle [{a}].', r, f'<b>{cap(a)}</b> is the same.', ('The same:', a), names=[str(i + 1) for i in range(m)])], r, f'Circle [{a}].', (['Take paper shapes.', f'Make the same {n}.', 'Look at each shape.'], ['Look at the top picture.', 'Look at each copy.', 'Find the same one.']), done)
def chSame3(): f = lambda c, h=0: svg(118, pict('boat', 56, 59, 92, f=YE if c == 1 else W) + pict('boat', 164, 59, 92, miss=(2,) if c == 2 else (), col={0: LB, 1: LB, 2: LB} if c == 3 else {}) + (f'<rect x="112" y="4" width="104" height="110" rx="16" fill="none" stroke="{GR}" stroke-width="4.5"/>' if c == 3 else f'<path d="M126 52L156 84M156 52L126 84" stroke="{RE}" stroke-width="5"/>' if c == 2 else '')); return ch('Find the same picture', 'Which copy is the same?', [('Look', 'Look at the {y:first} boat.', svg(118, pict('boat', 110, 59, 104, f=YE))), ('Check', 'No small square. {r:Not the same.}', f(2)), ('Circle', 'All the shapes: {g:the same}.', f(3))], 'Look at <b>each</b> shape.', 'This one is the same.')
def chMiss(): f = lambda c: svg(118, pict('house', 56, 59, 92, col={2: YE} if c else {}) + pict('house', 164, 59, 92, miss=() if c == 2 else (2,), col={2: L5})); return ch('Copy a picture', 'What is missing in the copy?', [('Look', 'Look at the 2 houses.', f(0)), ('Find', 'I see a {y:circle} here.', f(1)), ('Draw', 'Draw the {b:circle}.', f(2))], 'Put it in the <b>same place</b>.', 'The circle is missing. I draw it.')

# ---------------------------------------------------------------- 2 shapes together, cut, fold
T_ = lambda k: [(0, 0), (56, 56), (0, 56)] if k == 0 else [(0, 0), (56, 0), (56, 56)]
mv = lambda P, x, y: [(a + x, b + y) for a, b in P]
PAIR = dict(squares=('2 squares', 'rectangle', [rc(0, 0, 50, 50), rc(50, 0, 50, 50)]), triangles=('2 triangles', 'square', [[(0, 0), (64, 64), (0, 64)], [(0, 0), (64, 0), (64, 64)]]), rectangles=('2 rectangles', 'square', [rc(0, 0, 32, 64), rc(32, 0, 32, 64)]))
def pr_(n, k=0, x=110, y=40, gap=26, line=True):
    """the 2 shapes, apart (k = 0) or together"""
    P = PAIR[n][2]; w = max(a for p in P for a, _ in p); h = max(b for p in P for _, b in p); g = 0 if k else gap; o = ''
    for i, p in enumerate(P): o += pg(mv(p, x - w / 2 + (i - .5) * g, y - h / 2 + (0 if n != 'triangles' else -(i - .5) * g * .0)), (LB, LO)[i] if k is not None and k else W)
    return o
def together(n, L, done=0):
    nm_, w, _ = PAIR[n]; N = [base(x) for x in L]; i = N.index(w); a = f'the {w}'; r = f'{cap(nm_)} make a {w}.'; f = lambda k: svg(176, (pr_(n, 0, 110, 40, 36 if n == 'triangles' else 26) if not k else pr_(n, 1, 110, 40)) + '<path d="M14 82H206" stroke="#999" stroke-width="1.6"/>' + g_(0, 82, body(show(L, [i] if k else []))))
    return pic('Push them together. Circle the shape.', f(0), f(1), [f'I see [[{nm_}]].', f'Circle {a}.'], r, a, [match_(w, N, i, r), asktool(f'Do {nm_} make it?', [toolname(x, j) for j, x in enumerate(L)], [i], ['yes', 'no'], f'Circle [{a}].', r, f'{cap(nm_)} make <b>{a}</b>.', ('They make', a), names=N, plain=1)], r, f'Circle [{a}].', ([f'Take {nm_}.', 'Push them together.', f'See {a}.'], [f'Look at the {nm_}.', 'Think: no gap.', f'Circle {a}.']), done)
CUT = dict(diag=(rc(0, 0, 72, 72), [(0, 0, 72, 72)], 'triangle', '2 triangles', 'square'), half=(rc(0, 0, 72, 72), [(36, 0, 36, 72)], 'rectangle', '2 rectangles', 'square'), sq=(rc(0, 0, 120, 60), [(60, 0, 60, 60)], 'square', '2 squares', 'rectangle'), rdiag=(rc(0, 0, 112, 60), [(0, 0, 112, 60)], 'triangle', '2 triangles', 'rectangle'), tri=([(0, 70), (44, 0), (88, 70)], [(44, 0, 44, 70)], 'triangle', '2 triangles', 'triangle'))
def cutp(n, k=0, x=110, y=44, f=W, line=True, z=1, sc=True):
    P, L, *_ = CUT[n]; w = max(a for a, _ in P); h = max(b for _, b in P); o = pg(P, f) + (''.join(f'<path d="M{a} {b}L{c} {d}" stroke="{OR if k else "#111"}" stroke-width="{3.4 if k else 2.4}" stroke-dasharray="7 6"/>' for a, b, c, d in L) if line else '')
    return f'<g transform="translate({x - w * z / 2:.1f} {y - h * z / 2:.1f}) scale({z})">{o}</g>'
def pairpic(n):
    """2 small shapes next to each other: what we get"""
    def g(x, y, z, f):
        s = {'2 triangles': [[(0, 0), (30, 40), (0, 40)], [(8, 0), (38, 0), (38, 40)]], '2 squares': [rc(0, 0, 34, 34), rc(40, 0, 34, 34)], '2 rectangles': [rc(0, 0, 22, 44), rc(32, 0, 22, 44)], '2 circles': None}[n]
        if not s: return D('circle', x - z * .24, y, z * .52, f) + D('circle', x + z * .24, y, z * .52, f)
        w = max(a for p in s for a, _ in p); h = max(b for p in s for _, b in p); q = z / 70; return ''.join(pg([((a - w / 2) * q + x, (b - h / 2) * q + y) for a, b in p], f) for p in s)
    return g
def cut(n, L, done=0):
    P, _, sh_, w, whole = CUT[n]; i = L.index(w); r = f'I cut the {whole}. I get {w}.'; f = lambda k: svg(176, cutp(n, k, 110, 42, LB if k else W) + '<path d="M14 84H206" stroke="#999" stroke-width="1.6"/>' + g_(0, 84, body(show([pairpic(x) for x in L], [i] if k else []))))
    word = lambda x: x.split()[1][:-1]; return pic('Cut on the line. Circle what you get.', f(0), f(1), ['The line makes [[2]] parts.', f'Circle {w}.'], cap(w) + '.', w, [asktool('Do we get these?', [f'blue {word(x)}' for x in L], [i], ['yes', 'no'], f'Circle [{w}].', r, f'We get <b>{w}</b>.', ('We get', w), names=L, plain=1), lookup(['Cut', 'We get'], [[f'the {whole}', f'{w}@1']], [f'Look at the [{whole}] and the line.', f'Cut on the line. We get [{w}].'], ('We get', w), r, f'We get *{w}*.')], r.replace('. I', '. / I'), f'Circle [{w}].', ([f'Take a paper {whole}.', 'Cut on the line.', f'We get {w}.'], ['Look at the line.', 'Look at each part.', f'Circle {w}.']), done)
def cutline(n, q=''):
    _, L, s, w, whole = CUT[n]; z = 1.4 if n != 'sq' else 1.5; f = lambda k: svg(124, cutp(n, k, 110, 62, LB if k else W, bool(k), z)); r = f'1 line makes 2 parts.'
    return pic(f'Draw a line. Make {w}.', f(0), f(1), ['Draw [[1]] straight line.' , f'Look: {w}.'], f'1 line makes {w}. This is 1 way.', w, [lookup(['Cut', 'We get'], [[f'the {whole}', f'{w}@1']], [f'Look at the [{whole}].', f'Cut it on 1 line. We get [{w}].'], ('We get', w), r, f'We get *{w}*.'), asktool('What do we want?', [f'blue {s}', 'red circle'], [0], ['yes', 'no'], f'1 line makes [{w}].', r, f'We make <b>{w}</b>.', ('We get', w), names=[w, '2 circles'], plain=1)], r, f'I make [{w}].', ([f'Take a paper {whole}.', 'Fold it.', f'We get {w}.'], [f'Look at the {whole}.', 'Draw 1 line.', f'See {w}.']))
def fold(n, L, done=0):
    """fold on the line: what shape is it now?"""
    P, _, w, _, whole = CUT[n]; N = [base(x) for x in L]; i = N.index(w); a = f'the {w}'; r = f'I fold the {whole} in half. It is a {w}.'; arw = {'diag': (110, 8), 'half': (110, 8), 'sq': (110, 8)}[n]
    f = lambda k: svg(186, cutp(n, k, 110, 54, LB if k else W) + (f'<path d="M{110 + 26} 14C{110 + 18} -2 {110 - 14} -2 {110 - 22} 10" fill="none" stroke="#111" stroke-width="3"/><path d="M{110 - 26} 17l-3 -11l12 3z" fill="#111"/>' if n != 'diag' else '<path d="M158 30C176 50 160 92 122 98" fill="none" stroke="#111" stroke-width="3"/><path d="M114 99l11 -8l1 13z" fill="#111"/>') + '<path d="M14 100H206" stroke="#999" stroke-width="1.6"/>'.replace('100', '102' if n == 'diag' else '96') + g_(0, 96, body(show(L, [i] if k else []))))
    return pic('Fold on the line. Circle the new shape.', f(0), f(1), ['The line makes [[2]] halves.', f'Circle {a}.'], r, a, [match_(w, N, i, f'Half of the {whole} is a {w}.'), asktool('Is it the new shape?', [toolname(x, j) for j, x in enumerate(L)], [i], ['yes', 'no'], f'Circle [{a}].', r, f'We fold. We see <b>{a}</b>.', ('Now it is', a), names=N, plain=1)], r.replace('. I', '. / I'), f'Circle [{a}].', ([f'Take a paper {whole}.', 'Fold it on the line.', f'It is a {w}.'], ['Look at the line.', 'Look at 1 half.', f'Circle {a}.']), done)
def chTog(): return ch('2 shapes make 1', 'Push 2 squares together.', [('Look', 'We have {b:2 squares}.', svg(100, pr_('squares', 0, 110, 50, 30))), ('Push', 'Push them {o:together}.', svg(100, pr_('squares', 1, 110, 50) + ar(22, 50, 54, 50, OR) + ar(198, 50, 166, 50, OR))), ('New', 'It is a {g:rectangle}.', svg(100, mk4(rc(50, 20, 120, 60))))], 'Leave <b>no</b> gap.', '2 squares make a rectangle.')
def mk4(P): return pg(P, L5) + f'<rect x="38" y="8" width="144" height="84" rx="18" fill="none" stroke="{GR}" stroke-width="4.5"/>'
def chFold(): return ch('Fold a shape', 'Fold the square in half.', [('Look', 'This is a {b:square}.', svg(110, cutp('half', 0, 110, 56, LB, True, 1.2))), ('Fold', 'Fold on the {o:line}.', svg(110, cutp('half', 1, 110, 60, LB, True, 1.15) + f'<path d="M142 14C134 2 96 2 86 12" fill="none" stroke="{OR}" stroke-width="4"/><path d="M80 18l0 -13l13 7z" fill="{OR}"/>')), ('New', 'It is a {g:rectangle}.', svg(110, pg(rc(88, 12, 43, 86), L5) + f'<rect x="72" y="4" width="75" height="102" rx="16" fill="none" stroke="{GR}" stroke-width="4.5"/>'))], 'The 2 halves are the <b>same</b> size.', 'I fold the square. It is a rectangle.')
def chCut(): return ch('Cut a shape', 'Cut the square on the line.', [('Look', 'This is a {b:square}.', svg(110, cutp('diag', 0, 110, 55, LB, True, 1.2))), ('Cut', 'Cut on the {o:line}.', svg(110, cutp('diag', 1, 110, 55, LB, True, 1.2))), ('See', 'We get {g:2 triangles}.', svg(110, pg([(50, 12), (136, 98), (50, 98)], LB) + pg([(84, 12), (170, 12), (170, 98)], LO)))], 'Cut <b>on</b> the line.', 'I cut the square. I get 2 triangles.')
DIV = dict(four=('square', rc(0, 0, 100, 100), [(50, 0, 50, 100), (0, 50, 100, 50)], [(25, 25), (75, 25), (25, 75), (75, 75)]), three=('rectangle', rc(0, 0, 150, 60), [(50, 0, 50, 60), (100, 0, 100, 60)], [(25, 30), (75, 30), (125, 30)]), two=('triangle', [(0, 90), (55, 0), (110, 90)], [(55, 0, 55, 90)], [(38, 62), (72, 62)]), circ4=('circle', None, [(50, 0, 50, 100), (0, 50, 100, 50)], [(29, 29), (71, 29), (29, 71), (71, 71)]))
def div(n, k=0, m=9, H=126, line=True):
    w, P, L, C = DIV[n]; W_, h = (100, 100) if not P else (max(a for a, _ in P), max(b for _, b in P)); o = pg(P, LB if k else W) if P else f'<circle cx="50" cy="50" r="50" fill="{LB if k else W}" {Q}/>'
    return svg(H, g_(110 - W_ / 2, (H - h) / 2, o + (''.join(f'<path d="M{a} {b}L{c} {d}" stroke="#111" stroke-width="2.4"/>' for a, b, c, d in L) if line else '') + (''.join(nb(x, y, i + 1) for i, (x, y) in enumerate(C[:m])) if k else '')))
def parts_(n, nums, done=0):
    k = len(DIV[n][3]); return number('How many parts? Circle the number.', div(n), div(n, 1), [f'Touch and count: [[{upto(k)}]]', f'Circle [[{k}]].'], k, 'parts', 'I touch each part 1 time.', nums, done)
def chParts(): return ch('Count the parts', 'How many parts are there?', [('Look', 'The square is cut.', div('four', H=114)), ('Count', '{r:1, 2, 3, 4}', div('four', 1, H=114)), ('Circle', 'There are {y:4} parts.', chs((2, 3, 4), 4))], 'Touch each part <b>1 time</b>.', 'There are 4 parts.')

def lessons():
    O = {}
    def add(s, n1, c1, a, n2, c2, b, ex): O[s] = pk(s, [ty(n1, c1, [a[0]], a[1:]), ty(n2, c2, [b[0]], b[1:])], [ex])
    add('pk-compose-shapes', 'How many shapes?', chPieces(), [pieces('tree', (2, 3, 4), 1), pieces('truck', (3, 4, 5)), missing('fish', 1)],
        'Which 2 shapes?', chWhich2(), [which2('fish', ['square', 'circle', 'triangle'], 1), which2('lollipop', ['circle', 'triangle', 'rectangle@90']), missing('house', 1)], pieces('rocket', (3, 4, 5)))
    add('pk-combine-shapes-with-4-sides', '2 shapes together', chTog(), [together('squares', ['circle', 'rectangle', 'triangle'], 1), together('triangles', ['square', 'circle', 'rectangle']), cutline('sq')],
        'Fold a shape', chFold(), [fold('half', ['rectangle@90', 'triangle', 'circle'], 1), fold('sq', ['triangle', 'square', 'circle']), cutline('half')], together('rectangles', ['triangle', 'circle', 'square']))
    add('pk-decompose-shapes', 'Cut on the line', chCut(), [cut('sq', ['2 triangles', '2 squares'], 1), cut('rdiag', ['2 squares', '2 circles', '2 triangles']), cutline('diag')],
        'How many parts?', chParts(), [parts_('two', (1, 2, 3), 1), parts_('three', (2, 3, 4)), cutline('tri')], parts_('circ4', (3, 4, 5)))
    add('pk-copy-2-d-shape-pictures', 'Find the same picture', chSame3(), [same('house', 1, 1, 1), same('rocket', 2), missing('boat', 1)],
        'What is missing?', chMiss(), [missing('tree', 0, 1), part('boat', 2, ['triangle', 'circle', 'square']), missing('house', 2)], same('face', 0))
    # the skill page (skill.py): new problems for each type
    m = lambda s, *T: new(O, s, *T)
    m('pk-compose-shapes', [pieces('boat', (2, 3, 4)), pieces('house', (2, 3, 4))], [which2('fish', ['triangle', 'circle', 'square']), missing('rocket', 1)])
    m('pk-combine-shapes-with-4-sides', [together('squares', ['triangle', 'rectangle', 'circle']), together('triangles', ['circle', 'rectangle', 'square'])], [fold('half', ['circle', 'rectangle@90', 'triangle']), fold('sq', ['square', 'circle', 'triangle'])])
    m('pk-decompose-shapes', [cut('half', ['2 rectangles', '2 triangles', '2 circles']), cut('sq', ['2 circles', '2 triangles', '2 squares'])], [parts_('four', (3, 4, 5)), parts_('circ4', (2, 3, 4))])
    m('pk-copy-2-d-shape-pictures', [same('boat', 1), same('tree', 2)], [missing('boat', 2), missing('rocket', 2)])
    return O
def chWhich2(): f = lambda c: svg(110, pict('lollipop', 110, 55, 104, col={0: LB, 1: LO} if c else {})); L = ['circle', 'triangle', 'rectangle@90']; return ch('Which 2 shapes?', 'Look at the lollipop.', [('Look', 'It has 2 shapes.', f(0)), ('Find', 'A {b:circle} and a {o:rectangle}.', f(1)), ('Circle', 'Put a {g:ring} on them.', show(L, [0, 2], col={0: LB, 2: LO}))], 'Look at the <b>sides</b> of each shape.', 'A circle and a rectangle make a lollipop.')
