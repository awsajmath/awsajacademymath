"""Mastery Practice: compare and change units (cm and m, g and kg, mL and L, m and km, days and weeks, hours and days, months and years),
compare without numbers (longer, taller, heavier), use a string, estimate capacity."""
from qf_base import *
from qf_base import Dial, Jug
from qf_best import cards, unitT
from qf_count import us, Count, balance, icon, cmpT, ordT, vessel, cup
from qf_ruler import Ruler, twoT

def mk(q, how, ans, tools, say, cv, pic, key, short='', done=0, tall=False): return make(q, how, ans, tools, say, cv, done, pic, key, short or ans, [pic, key], tall)
fit = lambda t, w, z: round(min(z, w / len(t) / .6), 1)

# ------------------------------------------------------------------ 2 units: big and small. k small ones make 1 big one
class Unit:
    def __init__(s, big_, small, k, word=False, tk=10): s.b, s.s, s.k, s.w, s.tk = big_, small, k, word, tk
    def B(s, n): return pl(n, s.b) if s.w else f'{co(n)} {s.b}'
    def S(s, n): return pl(n, s.s) if s.w else f'{co(n)} {s.s}'
    def mix(s, v): a, b = divmod(v, s.k); return ' '.join(([s.B(a)] if a else []) + ([s.S(b)] if b else [])) or s.S(0)
    @property
    def one(s): return f'{s.B(1)} = {s.S(s.k)}'
CM, KG, LI, KM = Unit('m', 'cm', 100), Unit('kg', 'g', 1000), Unit('L', 'mL', 1000), Unit('km', 'm', 1000)
WK, DY, YR = Unit('week', 'day', 7, True, 7), Unit('day', 'hour', 24, True, 4), Unit('year', 'month', 12, True, 12)

def tx2(x, y, t, w, z):
    """words in a box: 1 line, or 2 lines when they are long (2 days / 14 hours; 5 / months)"""
    W = t.split(' '); one = fit(t, w, z)
    if one > 13.4 or len(W) < 2: return tx(round(x, 1), round(y + 6, 1), t, one)
    a, b = (' '.join(W[:2]), ' '.join(W[2:])) if len(W) > 2 else (W[0], W[1]); q = min(fit(a, w, min(z, 17)), fit(b, w, min(z, 17))); return tx(round(x, 1), round(y - 3, 1), a, q) + tx(round(x, 1), round(y + 15, 1), b, q)
def comp(a, b, sg='', col=False):
    """2 cards with a circle for the sign between them"""
    o = ''
    for x, t, c in ((4, a, LB), (128, b, '#FBD9B8')): o += rect_(x, 22, 88, 50, c if col else '#fff', r=6) + tx2(x + 44, 47, t, 80, 19)
    return svg(96, o + f'<circle cx="110" cy="47" r="15" fill="{YE if sg else "#fff"}" stroke="#222" stroke-width="2"/>' + (tx(110, 55, {'<': '&lt;', '>': '&gt;'}.get(sg, sg), 24) if sg else ''))
def uline(u, n, A=None, B=None, col=False):
    """a line from 0 to n big units with small marks; A and B = marks on it"""
    s = 190 / n; x0 = 14; o = ln(x0, 84, x0 + 190, 84, '#111', 3)
    for i in range(n * u.tk + 1): j = i % u.tk == 0; o += ln(x0 + i * s / u.tk, 74 if j else 79, x0 + i * s / u.tk, 94 if j else 89, '#111', 2.4 if j else 1.2)
    for i in range(n + 1): o += tx(round(min(x0 + i * s, 198), 1), 113, '0' if not i else str(i) if u.w or n > 3 else f'{i} {u.b}', 15)
    if u.w: o += tx(110, 131, u.b + 's', 14, '#333', 'middle', 400)
    push = max(0, 18 - abs(A - B) / u.k * s) / 2 if A is not None and B is not None and A != B else 0      # 2 marks close together: their letters move apart
    for v, nm, c, w in ((A, 'A', BL, B), (B, 'B', OR, A)):
        if v is not None: x = x0 + v / u.k * s; o += ln(x, 58, x, 82, c, 3) + tx(round(x + (0 if not push else push if v > w else -push), 1), 50, nm, 20, c)
    return svg(138 if u.w else 122, o)
CW = {'m': ('longer', 'shorter', 'Which is longer?', 'long'), 'kg': ('heavier', 'lighter', 'Which is heavier?', 'heavy'), 'L': ('more', 'less', 'Which is more?', 'much'), 'km': ('longer', 'shorter', 'Which is longer?', 'long')}
def cvT(u, r, vals, gap, name='How to compare with 2 units', top=None):
    """< > =: change to the same unit first. gap = how far the other one is"""
    U = set(); q = []; more, less, wq, _ = CW.get(u.b, ('longer', 'shorter', 'Which is longer?', 'long')); gap = list(gap); g3 = [-1, 1, 0, 1, -1, 1, -1, 1, 1]; r.shuffle(g3)
    while g3[0] == 0 or 0 in g3[5:7] or g3[8] == 0: r.shuffle(g3)
    vals = [v for v in vals if v % u.k and v > u.k]; n = top or max(vals) // u.k + 1; st = u.k // u.tk
    while len(q) < 9:
        i = len(q); a = r.choice(vals); b = a + g3[i] * r.choice(gap)
        if i in (5, 6, 8): a = a // st * st; b = b // st * st
        if a in U or b <= 0 or b > n * u.k or a % u.k == 0 or a < u.k or (i in (5, 6, 8) and a == b): continue
        U.add(a); q.append((a, b, r.random() < .5))
    def nl(a, b, A, h):
        lo = min(a, b) // u.k * u.k; hi = -(-max(a, b) // u.k) * u.k; big1 = [[lo, u.B(lo // u.k) if lo else '0', None, 'y']] + [[hi, u.B(hi // u.k), None, 'y']] if hi != lo else [[lo, u.B(lo // u.k), None, 'y']]
        return nline(lo, hi, st if (hi - lo) // st < 41 else u.k, big1 + ([[a, u.S(a), 'A', 'o', 1], [b, u.S(b), 'B', 'g']] if a != b else [[a, u.S(a), 'A and B', 'g', 1]]), [], [(f'[y:{u.one}]. Change to {u.s}{"s" if u.w else ""}.', len(big1), 0), (f'{u.mix(a)} = [o:{u.S(a)}].', len(big1) + 1, 0), (f'The answer is [a:{A}].', len(big1) + (2 if a != b else 1), 0, 'We can compare when the unit is the same.', f'*{A}*')], A, h, k='timeline' if u.b == 'L' else 'numberline')
    cv = lambda a, b: ([f'Say it together: {u.one}.', f'Write both in {u.s}{"s" if u.w else ""}.', 'Now compare the numbers.'], ['Draw 1 line.', f'Put on {u.S(a)} and {u.S(b)}.', 'The one on the right is more.'])
    steps = lambda a: f'Same unit: {u.mix(a)} = [[{u.S(a)}]]'
    def sg(a, b, f, done=0):
        x, y = (u.mix(a), u.S(b)) if f else (u.S(b), u.mix(a)); m, k = (a, b) if f else (b, a); s = '<' if m < k else '>' if m > k else '='; A = f'{x} {s} {y}'
        return mk('Write >, < or =.', [steps(a), f'Compare: {co(m)} and [[{co(k)}]]', f'Write the sign: [[{s}]]'], A, [nl(m, k, A, 'Compare:')], (f'{u.one}. / I change {u.mix(a)} to {u.s}{"s" if u.w else ""}.', f'It is [{A}].'), cv(a, b), comp(x, y), comp(x, y, s, True), A, done)
    def dr(a, b, f, done=0):
        x, y = (u.mix(a), u.S(b)) if f else (u.S(b), u.mix(a)); m, k = (a, b) if f else (b, a); W = 'A' if m > k else 'B'; v = 'is'; A = f'{W} is {more}'
        return mk(f'A is {x}. B is {y}. Put A and B on the line. ' + ('Find which is longer.' if u.w else wq), [steps(a), f'Put on [[A and B]]', f'[[{W}]] is {more}'], A, [nl(m, k, A, wq)], (f'{u.one}. / I put A and B on the line.', f'[{A}].'), cv(a, b), uline(u, n), uline(u, n, m, k, True), A, done)
    a, b, f = q[0]; x, y = (u.mix(a), u.S(b)) if f else (u.S(b), u.mix(a)); m, k = (a, b) if f else (b, a); s = '<' if m < k else '>'
    ch = chart(name, f'Write >, < or =: {x} and {y}', [('Same unit', f'{{b:{u.one}}}. So {u.mix(a)} = {{o:{u.S(a)}}}.', svg(120, tx(110, 44, u.mix(a), fit(u.mix(a), 200, 24)) + big('= ' + u.S(a), 26, 62, OR))), ('Compare', f'{co(m)} is {"less" if m < k else "more"} than {co(k)}.', svg(120, tx(110, 76, f'{co(m)} {"&lt;" if s == "<" else "&gt;"} {co(k)}', 30))), ('Write the sign', f'{{y:{x} {s} {y}}} {{g:✓}}', comp(x, y, s, True))], f'Do not only look at the numbers. {u.B(1)} is more than {u.S(u.k - 1)}.', f'“{u.one}. {u.mix(a)} is {u.S(a)}.”')
    return typ(name, ch, [sg(*q[1], 1), sg(*q[2]), sg(*q[3]), sg(*q[4]), dr(*q[5]), dr(*q[6])], [sg(*q[7]), dr(*q[8])])

def boxes(u, v, col=False, W=None):
    """a big box for each big unit, a small one for the small units that are left"""
    n, d = divmod(v, u.k); w = min(58, 150 / max(n, 1)); o = ''; t = u.B(1)
    if d: o_ = max(34, min(62, 17 + len(u.S(d)) * 7.4)); 
    else: o_ = 0
    x = (220 - n * w - o_) / 2
    for i in range(n): o += rect_(x + i * w, 30, w, 46, B5 if col else '#fff') + tx2(x + (i + .5) * w, 53, t, w - 6, 17) + (tx(round(x + (i + .5) * w, 1), 97, co(u.k), 16, BL) if col else '')
    if d: o += rect_(x + n * w, 30, o_, 46, O5 if col else '#fff') + tx2(x + n * w + o_ / 2, 53, u.S(d), o_ - 6, 17) + (tx(round(x + n * w + o_ / 2, 1), 97, co(d), 16, OR) if col else '')
    return svg(108 if col else 90, o)
def bkey(u): t = f'1 box = {u.B(1)}'; return svg(120, rect_(6, 4, 44, 42) + tx2(28, 25, u.B(1), 38, 15) + tx(58, 31, f'= {u.S(u.k)}', 17, '#111', 'start') + ln(6, 112, 214, 112, '#111', 2.5))
def boxT(u, r, vals, name=None):
    q = []; vals = list(vals)
    while len(q) < 9:
        v = r.choice(vals)
        if v not in q and v % u.k and v > u.k and (len(q) < 7 or v // u.k in (1, 2, 3)): q.append(v)
    P_ = lambda v: divmod(v, u.k); S1, B1 = (u.s + 's', u.b + 's') if u.w else (u.s, u.b); full = {'cm': 'centimeters', 'g': 'grams', 'mL': 'milliliters', 'm': 'meters'}.get(u.s, S1)
    def nl(v, A):
        n, d = P_(v); return nline(0, (n + 1) * u.k, 1 if u.k < 13 and n < 4 else u.k, [[0, '0', None, 'y']] + [[(i + 1) * u.k, u.S((i + 1) * u.k), u.B(i + 1), 'y'] for i in range(n)] + [[v, u.S(v), None, 'g', 1]], [[i * u.k, (i + 1) * u.k, u.B(1), 'y'] for i in range(n)] + [[n * u.k, v, u.S(d), 'o']], [(f'[y:{u.one}].', 2, 1), (f'{u.B(n)}: [y:{u.S(n * u.k)}]. Then [o:{u.S(d)}].', n + 1, n), (f'It is [a:{A}].', n + 2, n + 1, f'Each {u.b} has {co(u.k)} {S1}.', f'{u.mix(v)} is the same as *{u.S(v)}*.')], A)
    cv = lambda v: ([f'Say it together: {u.one}.', f'Make {P_(v)[0]} big piles for the {B1}.', f'Then add {u.S(P_(v)[1])}.'], ['Look at each box.', f'Each big box is {u.S(u.k)}.', 'Add them all.'])
    def rd(v, done=0):
        n, d = P_(v); A = u.S(v); sm = ' + '.join([co(u.k)] * n + [co(d)]); return mk(f'How many {full} is this?', [f'Know this: {u.B(1)} = [[{u.S(u.k)}]]', f'Change each one: {u.B(n)} = [[{co(n * u.k)}]]', f'Add: {co(n * u.k)} + {co(d)} = [[{A}]]'], A, [nl(v, A)], (f'{u.one}. / {sm} = {co(v)}.', f'It is [{A}].'), cv(v), boxes(u, v), boxes(u, v, True), A, done)
    def dr(v, done=0):
        n, d = P_(v); A = u.mix(v); return mk(f'Draw boxes for {u.S(v)}. Write {B1} and {S1}.', [f'{u.B(1)} = [[{u.S(u.k)}]]', f'{u.S(v)}: [[{u.B(n)}]] and [[{u.S(d)}]] left', f'Write: [[{A}]]'], A, [nl(v, A)], (f'I take out {u.S(u.k)} again and again. / I get {u.B(n)}.', f'It is [{A}].'), cv(v), bkey(u), boxes(u, v, True), A, done)
    v = q[0]; n, d = P_(v)
    ch = chart(name or (f'{cap(B1)} and {S1}' if u.w else f'Change {B1} to {S1}'), f'How many {full} are there in {u.mix(v)}?', [('Know this', f'{{b:{u.one}}}.', svg(108, rect_(66, 22, 88, 50, B5) + tx(110, 54, u.B(1), 21) + tx(110, 95, u.S(u.k), 19, BL))), ('Change each one', f'{u.B(n)}: ' + (f'{{b:{" + ".join([co(u.k)] * n)}}} = {{b:{co(n * u.k)}}}.' if n > 1 else f'{{b:{co(u.k)}}}.') + f' Then {{o:{co(d)}}} more.', boxes(u, v, True)), ('Add', f'{{b:{co(n * u.k)}}} + {{o:{co(d)}}} = {{y:{u.S(v)}}}. {{g:✓}}', svg(108, big(u.S(v), 32, 34)))], f'{u.B(1)} is {co(u.k)} {S1}, not {dict(week=5, day=12, year=10).get(u.b, 10 if u.k == 100 else 100)}.', f'“{u.one}. {u.mix(v)} is {u.S(v)}.”')
    return typ(name or (f'{cap(B1)} and {S1}' if u.w else f'Change {B1} to {S1}'), ch, [rd(q[1], 1), rd(q[2]), rd(q[3]), rd(q[4]), dr(q[5]), dr(q[6])], [rd(q[7]), dr(q[8])])

# ------------------------------------------------------------------ no numbers: longer, taller
def bars(L, t='long', col=False, nm='ABC', string=None):
    o = ''; C = (B5, O5, '#8FCB95'); n = len(L)
    if t == 'tall':
        for i, v in enumerate(L):
            x = 60 + i * 100 if n == 2 else 40 + i * 70; o += (rect_(x - 17, 122 - v * 11, 34, v * 11, C[i] if col else '#fff', r=2) if v else '') + tx(x, 143, nm[i], 19)
        return svg(150, o + ln(10, 122, 210, 122, '#222', 2.5))
    y = 6
    if string: o += strg(30, y, string * 17, col) + tx(214, y + 2, '', 12); y += 36
    for i, v in enumerate(L): o += tx(13, y + 21, nm[i], 19) + (rect_(30, y, v * 17, 28, C[i] if col else '#fff', r=4) if v else ''); y += 42
    return svg(y + 2, o + ('' if string else ln(30, 0, 30, y - 6, '#222', 2.5)))
def strg(x, y, w, col=False): m = y + 12; return f'<path d="M{f1(x)} {f1(m)}H{f1(x + w)}" stroke="{RE if col else "#111"}" stroke-width="4" fill="none" stroke-dasharray="9 2.5"/>' + ''.join(f'<circle cx="{f1(q)}" cy="{f1(m)}" r="5" fill="{RE if col else "#111"}"/>' for q in (x, x + w))
def longT(r, t='long', name=None):
    """2 things, no numbers"""
    more, less = ('taller', 'shorter') if t == 'tall' else ('longer', 'shorter'); th = 'tower' if t == 'tall' else 'ribbon'; U = set(); far = 'higher' if t == 'tall' else 'farther'; low = 'lower' if t == 'tall' else 'sooner'
    def pick(lo=2, hi=9):
        while True:
            a, b = r.sample(range(lo, hi + 1), 2)
            if (a, b) not in U: U.add((a, b)); return a, b
    def tl(a, b, A, w): m, n = max(a, b), min(a, b); x, y = ('A', 'B') if a > b else ('B', 'A'); e = 'top' if t == 'tall' else 'end'; return nline(0, 10, 10, [[0, 'start', None, 'y'], [n, y, None, 'o'], [m, x, None, 'g']], [[0, n, None, 'o'], [0, m, None, 'g']], [('Both start at the [y:same place].', 1, 0), (f'{y} ends here: [o:{y}]. {x} goes {far}: [g:{x}].', 3, 2), (f'The answer is [a:{A}].', 3, 2, f'The {more} one goes {far}.', f'*{A}* is {w}.')], A, cap(w) + ':')
    cv = (['Take 2 real things.', 'Make them start at the same place.' if t != 'tall' else 'Stand them on the same table.', f'Look at the other end. Say {more} or {less}.'], ['Put your finger on the end of A.', 'Put your finger on the end of B.', f'Which one goes {far}?'])
    def wh(w, done=0):
        a, b = pick(); W = 'A' if (a > b) == (w == more) else 'B'; p, k = bars((a, b), t), bars((a, b), t, True)
        return mk(f'Which {th} is {w}, A or B?', ['Same start? [[Yes]]', f'Look at the end: [[{"A" if a > b else "B"}]] goes {far}', f'Write the letter: [[{W}]] is {w}'], f'{W} is {w}', [tl(a, b, W, w)], ('They start at the same place. / I look at the other end.', f'[{W}] is {w}.'), cv, p, k, W, done, t == 'tall')
    def dr(w, done=0):
        while True:
            a = pick(4, 7)[0]
            if ('d', a, w) not in U: U.add(('d', a, w)); break
        b = a + 2 if w == more else a - 2; p, k = bars((a, 0), t), bars((a, b), t, True); g = far if w == more else low
        return mk(f'Draw {th} B. B is {w} than A.', ['Start at the [[same]] place', f'{cap(w)} means B ends [[{g}]]', f'Draw B. It is [[{w}]] than A'], f'Any {th} that is {w} than A is right.', [tl(a, b, w, w) if 0 else nline(0, 10, 10, [[0, 'start', None, 'y'], [a, 'A', None, 'o'], [b, 'B', None, 'g']], [[0, a, None, 'o'], [0, b, None, 'g']], [('Both start at the [y:same place].', 1, 0), ('A ends here: [o:A].', 2, 1), (f'B is [a:{w}]. B ends {g}. This is 1 way.', 3, 2, f'{cap(w)} means it ends {g}.', f'B is *{w}* than A.')], w, 'B is:')], (f'I start at the same place. / {cap(w)} means it ends {g}.', f'B is [{w}] than A.'), cv, p, k, w, done, t == 'tall')
    a, b = pick(); W = 'A' if a > b else 'B'; V = 'B' if a > b else 'A'
    ch = chart(name or f'Which one is {more}?', f'Which {th} is {more}?', [('Same start?', 'Yes. They start at the {b:same place}.', bars((a, b), t, True)), ('Look at the end', f'{{o:{W}}} goes {far}.', bars((a, b), t, True)), ('Write the letter', f'{W} is {{y:{more}}}. {V} is {{y:{less}}}. {{g:✓}}', svg(130, big(W, 44, 34)))], 'If they do not start at the same place, move one first.', f'“{W} is {more} than {V}.”')
    return typ(name or cap(more) + ' or shorter', ch, [wh(more, 1), wh(less), wh(less), wh(more), dr(more), dr(less)], [wh(more), dr(less)])
def shapeS(L, order=None): return bars(L)

# ------------------------------------------------------------------ a string
def bend(k, x, y, w, col=False):
    """a line that is not straight, so that a string is needed: length w along the path (zigzag)"""
    n = 6; s = w / n; a = s * .8; h = s * .6; o = f'M{f1(x)} {f1(y + h)}'
    for i in range(n): o += f'L{f1(x + (i + 1) * a)} {f1(y + (0 if i % 2 == 0 else h))}'
    return f'<path d="{o}" fill="none" stroke="{BL if col else "#111"}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>'
def strP(a, b, col=False, B=True):
    """A is a bent path; the string is as long as A; B is a straight ribbon under the string"""
    s = 17; o = tx(13, 26, 'A', 19) + bend('z', 32, 6, a * s, col) + strg(30, 42, a * s, col) + tx(13, 97, 'B', 19) + (rect_(30, 76, b * s, 28, O5 if col else '#fff', r=4) if B else '')
    return svg(110, o)
def strT(r):
    U = set()
    def pick(lo=4, hi=10):
        while True:
            a, b = r.sample(range(lo, hi + 1), 2)
            if (a, b) not in U and abs(a - b) > 1 - 0: U.add((a, b)); return a, b
    def tl(a, b, A, h, w=None): return nline(0, 11, 11, [[0, 'start', None, 'y'], [a, 'A', 'string', 'o'], [b, 'B', None, 'g']], [[0, a, 'string', 'o'], [0, b, None, 'g']], [('Put the string on A. Cut it at the end. The string is [o:as long as A].', 2, 1), ('Put the string next to B. Start at the [y:same place].', 3, 2), (f'The answer is [a:{A}].', 3, 2, 'The string and A have the same length.', f'*{A}* is {w}.')], A, h)
    cv = (['Put a string along A. Hold the 2 ends.', 'Move the string next to B.', 'Look at the ends. Say longer or shorter.'], ['Look at the string. It is as long as A.', 'Look at B.', 'Compare the string and B.'])
    def wh(w, done=0):
        a, b = pick(); W = 'A' if (a > b) == (w == 'longer') else 'B'; c = 'longer' if b > a else 'shorter'
        return mk(f'The string is as long as A. Find which is {w}, A or B.', ['Put a string on A: as long as [[A]]', f'Move the string to B: B is [[{c}]]', f'Compare: [[{W}]] is {w}'], f'{W} is {w}', [tl(a, b, W, cap(w) + ':', w)], (f'The string is as long as A. / B is {c} than the string.', f'[{W}] is {w}.'), cv, strP(a, b), strP(a, b, True), W, done)
    def dr(w, done=0):
        while True:
            a = r.randint(5, 9)
            if ('d', a, w) not in U: U.add(('d', a, w)); break
        b = a + 2 if w == 'longer' else a - 2; g = 'after' if w == 'longer' else 'before'
        return mk(f'The string is as long as A. Draw B. B is {w} than A.', ['The string is as long as [[A]]', f'{cap(w)} means B ends [[{g}]] the string ends', f'Draw B. It is [[{w}]] than A'], f'Any straight line that is {w} than the string is right.', [tl(a, b, w, 'B is:', 'the word for B')], (f'I look at the string. / {cap(w)} means B ends {g} the string ends.', f'B is [{w}] than A.'), cv, strP(a, 0, B=False), strP(a, b, True), w, done)
    a, b = pick(); W = 'A' if a > b else 'B'; V = 'B' if a > b else 'A'
    ch = chart('Use a string', 'Which is longer, A or B?', [('Put a string on A', 'A is not straight. The {r:string} bends with it. Cut the string.', svg(110, bend('z', 32, 16, a * 17, True) + strg(30, 62, a * 17, True))), ('Move the string to B', 'The string is {b:as long as A}. Start at the same place.', strP(a, b, True)), ('Compare', f'{{y:{W}}} is longer. {V} is shorter. {{g:✓}}', svg(130, big(W, 44, 34)))], 'Pull the string straight. A loose string gives a wrong answer.', f'“The string is as long as A. {W} is longer.”')
    return typ('Use a string', ch, [wh('longer', 1), wh('shorter'), wh('shorter'), wh('longer'), dr('longer'), dr('shorter')], [wh('longer'), dr('shorter')])
class StrC(Count):
    """a string next to cubes: the number of cubes is the length of the thing"""
    def beside(s, v): return 'string'
    def ask(s, v): return f'The string is as long as the {s.n(v)}. How many cubes long is the {s.n(v)}?'
    def askd(s, v): return f'Draw a string that is {pl(v, "cube")} long.'
    def pic(s, v, col=False, hint=False, k=None):
        o = strg(8, 2, v * 20.4, col) + ''.join(rect_(8 + i * 20.4, 32, 20.4, 20.4, B5 if col else '#fff', k=1.8) + (tx(round(8 + (i + .5) * 20.4, 1), 47, str(i + 1), 12) if hint else '') for i in range(v)); return svg(60, o)
    def blank(s, v=5): return svg(60, '<circle cx="8" cy="14" r="5" fill="#111"/>' + ''.join(rect_(8 + i * 20.4, 32, 20.4, 20.4, k=1.8) for i in range(10)))
    def keyd(s, v): return svg(60, strg(8, 2, v * 20.4, True) + ''.join(rect_(8 + i * 20.4, 32, 20.4, 20.4, B5 if i < v else '#fff', k=1.8) for i in range(10)))
    def howd(s, v): return [f'Count to {v}: [[{", ".join(map(str, range(1, v + 1))) if v < 7 else f"1, 2, 3 ... {v}"}]]', f'Draw the string above [[{s.say(v)}]]']
def sortT(r):
    """which ones are longer than the string: 3 ribbons"""
    U = set()
    def pick():
        while True:
            s = r.randint(5, 8); L = tuple(r.sample([v for v in range(2, 11) if v != s], 3)); n = sum(v > s for v in L)
            if n in (1, 2) and (s, L) not in U: U.add((s, L)); return s, L
    nm = 'ABC'; cv = (['Cut a string.', 'Put it next to each thing.', 'Make 2 groups: longer and shorter.'], ['Look at the end of the string.', 'Look at A, B and C.', 'Which ones go farther?'])
    def tl(s, L, A, w): O = sorted(range(3), key=lambda i: L[i]); return nline(0, 11, 11, [[s, 'string', None, 'y']] + [[L[i], nm[i], None, 'g' if (L[i] > s) == (w == 'longer') else 'o', 1] for i in O], [], [('The string ends here: [y:string].', 1, 0), ('Put on A, B and C.', 4, 0), (f'{cap(w)} than the string: [a:{A}].', 4, 0, 'They all start at the same place.', f'*{A}*: {w} than the string.')], A, cap(w) + ':')
    def one(w, done=0):
        s, L = pick(); G = [nm[i] for i in range(3) if (L[i] > s) == (w == 'longer')]; A = ' and '.join(G); no = [c for c in nm if c not in G]
        return mk(f'Find each letter that {"goes past" if w == "longer" else "stops before"} the end of the string.', [f'Goes past: [[{" and ".join(nm[i] for i in range(3) if L[i] > s)}]]', f'Stops before: [[{" and ".join(nm[i] for i in range(3) if L[i] < s)}]]', f'Write the letters: [[{A}]]'], A, [tl(s, L, A, w)], ('I look at the end of the string. / I look at A, B and C.', f'{cap(w)}: [{A}].'), cv, bars(L, string=s), bars(L, col=True, nm=nm, string=s), A, done)
    def dr(w, done=0):
        while True:
            s = r.randint(5, 8); o = 'shorter' if w == 'longer' else 'longer'
            if (s, w) not in U: U.add((s, w)); break
        L = (s + 2, s - 2) if w == 'longer' else (s - 2, s + 2)
        return mk(f'Draw A {w} than the string. Draw B {o} than the string.', ['Start at the [[same]] place', f'A [[{"goes past" if w == "longer" else "stops before"}]] the end of the string', f'A is {w}. B is [[{o}]]'], f'A is {w} than the string. B is {o}.', [nline(0, 11, 11, [[s, 'string', None, 'y'], [L[0], 'A', w, 'o'], [L[1], 'B', o, 'g']], [], [('The string ends here: [y:string].', 1, 0), (f'A is [o:{w}].', 2, 0), (f'B is [a:{o}]. This is 1 way.', 3, 0, 'Longer goes past the string. Shorter stops before it.', f'A is {w}. B is *{o}*.')], o, 'B is:')], (f'A is {w}. / A {"goes past the string" if w == "longer" else "stops before the string ends"}.', f'B is [{o}].'), cv, bars((0, 0), string=s), bars(L, col=True, string=s), o, done)
    s, L = pick(); G = [nm[i] for i in range(3) if L[i] > s]; A = ' and '.join(G)
    ch = chart('Longer than the string?', 'Which are longer than the string?', [('Goes past', f'{{b:{A}}}: past the end of the {{r:string}}.', bars(L, col=True, nm=nm, string=s)), ('Stops before', f'{{o:{" and ".join(nm[i] for i in range(3) if L[i] < s)}}}: before the end of the {{r:string}}.', bars(L, col=True, nm=nm, string=s)), ('Write the letters', f'Longer than the string: {{y:{A}}}. {{g:✓}}', svg(140, big(A, 36, 44)))], 'Goes past means longer. Stops before means shorter.', f'“{A} {"are" if " and " in A else "is"} longer than the string.”')
    return typ('Longer than the string?', ch, [one('longer', 1), one('shorter'), one('shorter'), one('longer'), dr('longer'), dr('shorter')], [one('longer'), dr('shorter')])

# ------------------------------------------------------------------ heavier and lighter: the scale tips
HV = ['feather', 'clip', 'pencil', 'key', 'spoon', 'cup', 'apple', 'can', 'book', 'melon', 'brick']          # light to heavy
def tipP(a, b, col=False, words=False):
    """a and b on a scale that tips to the heavier one"""
    t = -1 if HV.index(a) > HV.index(b) else 1; s = balance(a, b, t, col); return svg(170, re.sub(r'</?svg[^>]*>', '', s) + tx(45, 166, NM(a), fit(NM(a), 90, 18)) + tx(175, 166, NM(b), fit(NM(b), 90, 18)))
NM = lambda k: {'clip': 'paper clip'}.get(k, k)
def tipB(side_, col=False, L='', R=''):
    """a tipped scale with 2 empty boxes; side_ = the low side"""
    s = balance(None, None, side_, col); a = side_ * .16; o = re.sub(r'</?svg[^>]*>', '', s)
    for x, y in ((48, 48 - 62 * math.sin(a) + 58), (172, 48 + 62 * math.sin(a) + 58)): o += rect_(x - 23, y - 40, 46, 40, '#fff', '#222', 1.6, 3)
    for x, y, k in ((48, 48 - 62 * math.sin(a) + 58, L), (172, 48 + 62 * math.sin(a) + 58, R)): o += icon(k, x, y - 4, 1, col) if k else ''
    return svg(150, o)
def tipT(r, who=None, mode='which'):
    U = set()
    def pick(gap=3):
        while True:
            i, j = r.sample(range(len(HV)), 2)
            if abs(i - j) >= gap and frozenset((i, j)) not in U: U.add(frozenset((i, j))); return HV[i], HV[j]
    hv = lambda a, b: a if HV.index(a) > HV.index(b) else b
    def tl(a, b, A, h, w): H = hv(a, b); L_ = b if H == a else a; return nline(0, 10, 10, [[3, NM(L_), 'goes up', 'y'], [8, NM(H), 'goes down', 'g']], [], [('Put both on the scale. One side goes down.', 0, 0), (f'The {NM(H)} goes down: [g:heavier]. The {NM(L_)} goes up: [y:lighter].', 2, 0), (f'The answer is [a:{A}].', 2, 0, 'The heavier side goes down.', f'It is *{A}*.')], A, h)
    cv = lambda a, b: (['Hold 1 thing in each hand.', 'Which hand goes down?', 'That thing is heavier.'], ['Look at the 2 sides.', 'Point to the low side. Say: heavier.', 'Point to the high side. Say: lighter.'])
    def wh(w, done=0):
        a, b = pick(); H = hv(a, b); L_ = b if H == a else a; A = NM(H if w == 'heavier' else L_)
        return mk(f'Find which is {w}, the {NM(a)} or the {NM(b)}.', [f'Which goes down? [[{NM(H)}]]', f'Which goes up? [[{NM(L_)}]]', f'Write the name: [[{A}]]'], f'the {A}', [tl(a, b, A, cap(w) + ':', w)], (f'I look at the scale. / The {NM(H)} goes down.', f'The [{A}] is {w}.'), cv(a, b), tipP(a, b), tipP(a, b, True), A, done, True)
    def word(done=0):
        a, b = pick(); A = 'heavier' if hv(a, b) == a else 'lighter'; d = 'down' if A == 'heavier' else 'up'
        return mk(f'Is the {NM(a)} heavier or lighter than the {NM(b)}?', [f'Find the thing: [[{NM(a)}]]', f'Up or down? [[{d}]]', f'Write the word: [[{A}]]'], A, [tl(a, b, A, f'The {NM(a)} is:', A)], (f'I look at the {NM(a)}. / It goes {d}.', f'It is [{A}].'), cv(a, b), tipP(a, b), tipP(a, b, True), A, done, True)
    def put(w, done=0):
        a, b = pick(); H = hv(a, b); L_ = b if H == a else a; x = H if w == 'heavier' else L_; y = L_ if x == H else H; t = r.choice((-1, 1)); lo = f'Low side: the [[{NM(H)}]]'; k = tipB(t, True, H if t < 0 else L_, L_ if t < 0 else H)
        return mk(f'The {NM(x)} is {w} than the {NM(y)}. Draw or write each one on its side.', [f'Heavier: the [[{NM(H)}]]', lo, f'High side: the [[{NM(L_)}]]'], f'The {NM(H)} is on the low side. The {NM(L_)} is on the high side.', [tl(a, b, NM(H), 'Low side:', 'heavier')], (f'The {NM(H)} is heavier. / The heavier side goes down.', f'The [{NM(H)}] is on the low side.'), cv(a, b), tipB(t), k, NM(H), done, True)
    def right(done=0, ok=True):
        a, b = pick(); H = hv(a, b); L_ = b if H == a else a; W = who.pop(); w = r.choice(('heavier', 'lighter')); x = (H if w == 'heavier' else L_); x = x if ok else (L_ if x == H else H); real = 'heavier' if x == H else 'lighter'; dn = 'down' if x == H else 'up'; Y = f'The {NM(x)} goes {dn}, so it is {real}.'
        return mk(f'{W} says the {NM(x)} is {w}. Is {W} right?', [f'Up or down? [[{dn}]]', f'What does it mean? [[{real}]]', f'Is {W} right? [[{"Yes" if ok else "No"}]]'], f'{"Yes" if ok else "No"}. {Y}', [tl(a, b, real, f'The {NM(x)} is:', real)], (f'I look at the {NM(x)}. / It goes {dn}.', f'It is [{real}].'), cv(a, b), tipP(a, b), tipP(a, b, True), real, done, True)
    a, b = pick(); H = hv(a, b); L_ = b if H == a else a; blank = svg(150, big('heavier' if mode == 'word' and H == a else 'lighter' if mode == 'word' else NM(H), 32, 50))
    if mode == 'which': ch = chart('The heavy side goes down', f'Which is heavier, the {NM(a)} or the {NM(b)}?', [('Which goes down?', f'The {{o:{NM(H)}}} goes down. It is {{o:heavier}}.', tipP(a, b, True)), ('Which goes up?', f'The {{b:{NM(L_)}}} goes up. It is {{b:lighter}}.', tipP(a, b, True)), ('Write the name', f'Which is heavier? The {{y:{NM(H)}}}. {{g:✓}}', blank)], 'A big thing can be light. Look at the scale, not at the size.', f'“The {NM(H)} goes down. It is heavier.”')
    elif mode == 'word': A = 'heavier' if H == a else 'lighter'; d = 'down' if A == 'heavier' else 'up'; ch = chart('Heavier or lighter?', f'Is the {NM(a)} heavier or lighter than the {NM(b)}?', [('Find the thing', f'Look at the {{b:{NM(a)}}}.', tipP(a, b, True)), ('Up or down?', f'The {NM(a)} goes {{o:{d}}}.', tipP(a, b, True)), ('Write the word', f'{cap(d)} means {{y:{A}}}. {{g:✓}}', blank)], 'Up does not mean heavy. The heavier side goes down.', f'“The {NM(a)} goes {d}. It is {A}.”')
    else: ch = chart('Is it right?', f'Omar says the {NM(L_)} is heavier.', [('Up or down?', f'Look at the {NM(L_)}. It goes {{o:up}}.', tipP(a, b, True)), ('What does it mean?', 'Up means {b:lighter}. Down means heavier.', svg(150, tx(110, 50, 'up', 26, OR) + big('lighter', 28, 70))), ('Is Omar right?', f'{{r:No.}} The {NM(L_)} is {{r:not heavier}}. It is lighter.', svg(150, tx(110, 54, 'No.', 30, RE) + big('lighter', 30, 76)))], 'Look at the scale first. Then say yes or no.', f'“The {NM(L_)} goes up. It is lighter.”')
    if mode == 'which': return typ('Which is heavier?', ch, [wh('heavier', 1), wh('lighter'), wh('lighter'), wh('heavier'), put('heavier'), put('lighter')], [wh('heavier'), put('heavier')])
    if mode == 'word': return typ('Heavier or lighter?', ch, [word(1), word(), word(), word(), put('lighter'), put('heavier')], [word(), put('lighter')])
    return typ('Is it right?', ch, [right(1, False), right(0, True), right(0, r.random() < .5), right(0, True), put('heavier'), put('lighter')], [])

# ------------------------------------------------------------------ estimate capacity (grade 4)
class Guess(Dev):
    """v = (what the container holds in mL, how full in fourths)"""
    big = True; ref = 'The water'; K = {200: 'glass', 400: 'cup', 800: 'jug', 1000: 'bottle', 1200: 'jug', 2000: 'jug', 4000: 'pot', 8000: 'bucket', 12000: 'bucket'}; Q = {1: 'one fourth', 2: 'half', 3: 'three fourths'}
    def hold(s, v): c = v[0]; return f'{c // 1000} L' if c % 1000 == 0 else f'{co(c)} mL'
    def val(s, v): return v[0] * v[1] // 4
    def say(s, v): x = s.val(v); return f'{x // 1000} L' if v[0] > 2000 and x % 1000 == 0 else f'{co(x)} mL'
    def k(s, v): return s.K[v[0]]
    def ask(s, v): return f'The {us(s.k(v))} holds {s.hold(v)}. About how much water is in it?'
    def askd(s, v): return f'The {us(s.k(v))} holds {s.hold(v)}. Draw about {s.say(v)} of water.'
    def pic(s, v, col=False, hint=False):
        k = s.k(v); z = 1.55 if k in ('glass', 'cup') else 1.3 if k in ('jug', 'bucket') else 1.1; z = 2.2 if k == 'cup' else 1.9 if k == 'pot' else z; h = dict(glass=62, jug=70, bottle=88, bucket=66, pot=48, cup=34)[k] * z; w = dict(glass=40, jug=54, bottle=36, bucket=72, pot=84, cup=34)[k] * z; o = vessel(k, 90, 124, z, v[1] / 4, col)
        if hint:
            for i in (1, 2, 3): y = 124 - h * i / 4; o += ln(90 + w / 2 + 4, y, 90 + w / 2 + 22, y, RE, 2) + (tx(90 + w / 2 + 28, y + 5, {1: '¼', 2: '½', 3: '¾'}[i], 16, RE, 'start'))
        return svg(132, o)
    def blank(s, v=(1000, 0)): return s.pic((v[0], 0))
    def read(s, v, done=0):
        p = super().read(v, done)
        if done: p['art'] = s.pic(v, False, True)
        return p
    def draw(s, v, done=0): p = super().draw(v, done); p['art'] = s.blank(v); p['fig'] = [p['art'], s.pic(v, True, True)]; return p
    def qt(s, v): c = v[0] // 4; return f'{c // 1000} L' if v[0] > 2000 else f'{co(c)} mL'
    def hf(s, v): c = v[0] // 2; return f'{c // 1000} L' if v[0] > 2000 else f'{co(c)} mL'
    def mth(s, v): return f'{s.hold(v)} ÷ 2 = [[{s.hf(v)}]]' if v[1] == 2 else f'{s.hold(v)} ÷ 4 = [[{s.qt(v)}]]' if v[1] == 1 else f'3 × {s.qt(v)} = [[{s.say(v)}]]'
    def how(s, v): return [f'Cut it into parts: [[{s.Q[v[1]]}]] full', f'Use what it holds: {s.mth(v)}', f'Write “about”: [[about {s.say(v)}]]']
    def howd(s, v): return [s.mth(v), f'{s.say(v)} is [[{s.Q[v[1]]}]] of {s.hold(v)}', f'Draw the water line for [[{s.say(v)}]]']
    def first(s, v): return f'The {us(s.k(v))} is about {s.Q[v[1]]} full. / ' + (f'Half of {s.hold(v)} is {s.hf(v)}.' if v[1] == 2 else f'One fourth is {s.qt(v)}.')
    def firstd(s, v): return f'I think: {s.say(v)} is {s.Q[v[1]]} of {s.hold(v)}. / I cut the {us(s.k(v))} into 4 equal parts.'
    def said(s, v): return (s.first(v), f'It is about [{s.say(v)}].')
    def tools(s, v):
        c, x, A = v[0], s.val(v), s.say(v); h = s.hf(v); n = lambda y: f'{y // 1000} L' if c > 2000 else f'{co(y)} mL'
        return [nline(0, c, c // 4, [[0, '0', 'empty', 'y'], [c, s.hold(v), 'full', 'y']] + ([[c // 2, h, 'half', 'o']] if v[1] != 2 else []) + [[x, A, s.Q[v[1]], 'g', 1]], [[0, x, None, 'g']], [(f'Full is [y:{s.hold(v)}].', 2, 0), (f'Half is [o:{h}].' if v[1] != 2 else 'The water is in the [o:middle].', 3 if v[1] != 2 else 2, 0), (f'It is about [a:{A}].', 4 if v[1] != 2 else 3, 1, f'The {us(s.k(v))} is about {s.Q[v[1]]} full.', f'It is about *{A}*.')], A, 'About:')]
    def toold(s, v): return s.tools(v)
    def cv(s, v): return (['Fill a real container to the top. Read how much it holds.', f'Pour out water until it is {s.Q[v[1]]} full.', 'Say about how much is left.'], ['Cut the container into 4 equal parts.', f'Find the water: {s.Q[v[1]]}.', f'Write {s.say(v)}.'])
    def chart(s, v):
        A = s.say(v); return chart('Use what it holds', s.ask(v).split('. ')[0] + '. About how much water?', [('Cut it into parts', f'The water is about {{o:{s.Q[v[1]]}}} full.', s.pic(v, True, True)), ('Use what it holds', f'Full is {{b:{s.hold(v)}}}. ' + (f'Half is {{b:{s.hf(v)}}}.' if v[1] == 2 else f'One fourth is {{b:{s.qt(v)}}}.' + (f' 3 × {s.qt(v)} = {s.say(v)}.' if v[1] == 3 else '')), svg(132, tx(110, 50, s.hold(v) + (' ÷ 2' if v[1] == 2 else ' ÷ 4'), 26) + big('= ' + (s.hf(v) if v[1] == 2 else s.qt(v)), 26, 70))), ('Write “about”', f'It is about {{y:{A}}}. {{g:✓}}', svg(132, big(A, 32, 48)))], 'An estimate is not a wild guess. Use what the container holds.', f'“It is about {s.Q[v[1]]} full. It is about {A}.”')
def glassP(big_, small, bk, sk, n=0, col=False):
    o = vessel(bk, 50, 108, 1 if bk != 'pot' else .85, .95 if n or not col else 0, col) + tx(50, 130, big_, 16) + vessel(sk, 128, 108, .72 if sk == 'glass' else 1, .9, col) + tx(134, 130, small, 15)
    if n: o = vessel(bk, 32, 108, .62 if bk == 'pot' else .8, .95, col) + tx(34, 130, big_, 15) + ''.join(cup(74 + (i % 5) * 28, 20 + (i // 5) * 34, 20, 26, True, col) + (tx(84 + (i % 5) * 28, 39 + (i // 5) * 34, str(i + 1), 12) if col else '') for i in range(n)) + tx(142, 130, f'{small} each', 15)
    return svg(136, o)
def pourT(r):
    """how many glasses does it fill"""
    B = [(1000, 'bottle'), (2000, 'jug'), (3000, 'pot'), (1500, 'jug'), (1200, 'bottle'), (800, 'bottle'), (600, 'bottle')]; S = [200, 250, 100, 300, 500, 150]; U = [(b, k, s) for b, k in B for s in S if b % s == 0 and 3 <= b // s <= 10]; r.shuffle(U); w = lambda x: f'{x // 1000} L' if x % 1000 == 0 else f'{co(x)} mL'; seen = set(); q = []
    for b, k, s in U:
        if len(q) < 9 and sum(1 for x in q if x[0] == b) < 2: q.append((b, k, s))
    assert len(q) == 9; one = lambda n: pl(n, 'glass').replace('glasss', 'glasses')
    def tl(b, k, s, A): n = b // s; return nline(0, b, s, [[0, '0', None, 'y'], [s, w(s), None, 'o', 1], [b, w(b), A, 'g']], [[i * s, (i + 1) * s, str(i + 1), 'o'] for i in range(n)], [(f'1 glass takes [o:{w(s)}].', 2, 1), (f'Pour again and again. Stop at [g:{w(b)}].', 3, n), (f'It fills [a:{A}].', 3, n, f'{n} × {co(s)} = {co(b)}.', f'The {us(k)} fills *{A}*.')], A, 'It fills:')
    cv = lambda b, k, s: (['Fill a big bottle with water.', 'Pour 1 glass. Then 1 more.', 'Count the glasses until it is empty.'], [f'Start with {w(b)}.', f'Count by {co(s)}s.', f'Stop at {co(b)}.'])
    def how(b, s): return [f'Same unit: {w(b)} = [[{co(b)} mL]]' if b % 1000 == 0 else f'Same unit: [[{co(b)} mL]]', f'Divide: {co(b)} ÷ {co(s)} = [[{b // s}]]']
    def rd(b, k, s, done=0): A = one(b // s); return mk(f'About how many glasses can you fill from the full {us(k)}?', how(b, s) + [f'Write it: [[{A}]]'], A, [tl(b, k, s, A)], (f'1 glass is {w(s)}. / I count by {co(s)}s to {co(b)}.', f'It fills [{A}].'), cv(b, k, s), glassP(w(b), w(s), k, 'glass'), glassP(w(b), w(s), k, 'glass', b // s, True), A, done, True)
    def dr(b, k, s, done=0): A = one(b // s); return mk(f'The {us(k)} holds {w(b)}. 1 glass holds {w(s)}. Draw the glasses that the {us(k)} fills.', how(b, s) + [f'Draw [[{A}]]'], A, [tl(b, k, s, A)], (f'1 glass is {w(s)}. / I count by {co(s)}s to {co(b)}.', f'I draw [{A}].'), cv(b, k, s), svg(120, vessel(k, 40, 112, .85, .95)), glassP(w(b), w(s), k, 'glass', b // s, True), A, done, True)
    b, k, s = q[0]; A = one(b // s)
    ch = chart('How many glasses?', f'How many glasses of {w(s)} does the {w(b)} {us(k)} fill?', [('Same unit', f'The {us(k)} holds {{b:{co(b)} mL}}. 1 glass holds {{o:{w(s)}}}.', glassP(w(b), w(s), k, 'glass', 0, True) if 0 else svg(136, vessel(k, 60, 108, .95, .95, True) + tx(60, 130, w(b), 16) + vessel('glass', 150, 108, .75, .9, True) + tx(150, 130, w(s), 16))), ('Divide', f'{co(b)} ÷ {co(s)} = {{y:{b // s}}}', glassP(w(b), w(s), k, 'glass', b // s, True)), ('Write it', f'It fills {{y:{A}}}. {{g:✓}}', svg(136, big(A, 32, 50)))], 'Use the same unit first. 1 L = 1,000 mL.', f'“{co(b)} divided by {co(s)} is {b // s}. It fills {A}.”')
    return typ('How many glasses?', ch, [rd(*q[1], 1), rd(*q[2]), rd(*q[3]), rd(*q[4]), dr(*q[5]), dr(*q[6])], [rd(*q[7]), dr(*q[8])])

# ------------------------------------------------------------------ a road with km
class Road(Dev):
    """v in meters on a road of 5 km; each small space is 100 m"""
    ref = 'The distance'
    P_ = ('school', 'park', 'shop', 'library')
    def __init__(s, top=3): s.top = top
    def say(s, v): return KM.mix(v)
    def place(s, v): return s.P_[v // 100 % 4]
    def ask(s, v): return f'How far is the {s.place(v)} from home? Write km and m.'
    def askd(s, v): return f'The {s.place(v)} is {s.say(v)} from home. Put an X on the road.'
    def pic(s, v, col=False, hint=False):
        w = 192 / s.top; X = lambda q: 12 + q / 1000 * w; o = ln(12, 70, 204, 70, '#111', 4)
        for i in range(s.top * 10 + 1): j = i % 10 == 0; o += ln(X(i * 100), 60 if j else 66, X(i * 100), 82 if j else 74, '#111', 2.4 if j else 1.1)
        for i in range(s.top + 1): o += tx(round(X(i * 1000), 1), 100, str(i), 16)
        o += tx(110, 120, 'km', 15, '#333') + f'<path d="M4 46L12 36L20 46V56H4z" fill="none" stroke="#222" stroke-width="2"/>'
        if v is not None:
            x = X(v); o += (tx(round(x, 1), 62, '✗', 22, RE) if hint == 'x' else f'<path d="M{f1(x)} 66l-6 -13h12z" fill="{OR if col else "#111"}"/>') + tx(round(min(max(x, 48), 186), 1), 44, s.place(v), 16)
            if hint is True: a = v // 1000 * 1000; o += ln(12, 24, X(a), 24, BL, 5) + ln(X(a), 24, x, 24, OR, 5) if a else ''
        return svg(126, o)
    def blank(s): return s.pic(None)
    def draw(s, v, done=0): p = super().draw(v, done); p['key'] = s.pic(v, True, 'x'); p['fig'] = [s.blank(), p['key']]; return p
    def how(s, v): a, b = divmod(v, 1000); return [f'Find the whole km: [[{a} km]]', f'Count the small spaces: [[{b} m]]', f'Write both: [[{s.say(v)}]]']
    def howd(s, v): a, b = divmod(v, 1000); return [f'Go to [[{a} km]]', f'Go on {b} m. That is [[{b // 100}]] small space' + ('s' if b > 100 else ''), f'Put the X at [[{s.say(v)}]]']
    def first(s, v): a, b = divmod(v, 1000); return f'It is past {a} km. / I count the small spaces: {b} m.'
    def firstd(s, v): a, b = divmod(v, 1000); return f'I go to {a} km. / I go on {b} m.'
    def saidd(s, v): return (s.firstd(v), f'The X is at [{s.say(v)}].')
    def tools(s, v): a, b = divmod(v, 1000); A = s.say(v); return [nline(a * 1000, a * 1000 + 1000, 100, [[a * 1000, KM.B(a), None, 'y'], [a * 1000 + 1000, KM.B(a + 1), None, 'y'], [v, A, None, 'g', 1]], [[a * 1000, v, f'{b} m', 'o']], [(f'It is between [y:{a} km] and [y:{a + 1} km].', 2, 0), (f'Each small space is 100 m. Count: [o:{b} m].', 2, 1), (f'It is [a:{A}].', 3, 1, '1 km = 1,000 m. It has 10 small spaces of 100 m.', f'It is *{A}*.')], A, 'Distance:')]
    def cv(s, v): return (['Draw a long road on the board.', 'Write 0, 1, 2, 3 for the km.', f'Walk to {s.say(v)}.'], ['Find the last whole km.', 'Count the small spaces: 100 m, 200 m ...', f'Write {s.say(v)}.'])
    def chart(s, v): a, b = divmod(v, 1000); A = s.say(v); return chart('Read the road', s.ask(v), [('Find the whole km', f'It is past {{b:{a} km}}.', s.pic(v, True)), ('Count the small spaces', f'1 small space is 100 m. Count: {{o:{b} m}}.', s.pic(v, True, True)), ('Write both', f'It is {{y:{A}}}. {{g:✓}}', svg(126, big(A, 30, 44)))], f'{b // 100} small space{"s are" if b > 100 else " is"} {b} m, not {b // 100} m.', f'“It is {a} km and {b} m from home.”')

L_ = {
    'k-compare-lengths-and-heights': lambda r, w: [longT(r, 'long'), longT(r, 'tall'), cmpT('cube', r, range(2, 9), False, 'How many cubes longer?')],
    'k-heavier-and-lighter': lambda r, w: [tipT(r), tipT(r, mode='word'), tipT(r, w, 'right')],
    'g1-compare-lengths-with-a-string': lambda r, w: [strT(r), readT(StrC('cube', ('desk', 'shelf', 'mat', 'box')), supply(r, range(2, 11)), 'Count the cubes'), sortT(r)],
    'g2-compare-lengths': lambda r, w: [twoT(Ruler(L=11), r, list(range(3, 12))), cvT(CM, r, range(105, 295, 5), (5, 10, 20, 30, 50)), ordT('cube', r, range(30, 95, 5), un='cm')],
    'g2-compare-mass': lambda r, w: [diffT(Dial(10, 1, 'kg', 1), r, range(1, 11)), cvT(KG, r, range(1050, 2950, 50), (50, 100, 200, 300)), ordT('mass', r, range(100, 950, 50), un='g')],
    'g2-compare-capacity-and-volume': lambda r, w: [diffT(Jug(1000, 100, 'mL', lab=200), r, range(100, 1001, 100)), cvT(LI, r, range(1050, 2950, 50), (50, 100, 200, 300)), ordT('cups', r, range(100, 950, 50), un='mL')],
    'g3-measure-in-kilometres-and-metres': lambda r, w: [readT(Road(), supply(r, [v for v in range(1100, 3000, 100) if v % 1000]), 'Read the road'), boxT(KM, r, range(1050, 4000, 50)), cvT(KM, r, range(1050, 2950, 50), (50, 100, 200, 300))],
    'g4-estimate-capacity': lambda r, w: [readT(Guess(), supply(r, [(c, q) for c in Guess.K for q in (1, 2, 3) if not (c == 2000 and q != 2 and 0)]), 'Use what it holds'), pourT(r), unitT('mL', r)],
}
def lessons():
    I = index(); O = {}
    for g, f in L_.items(): r = random.Random(g); O[g] = lesson(g, I[g], f(r, names(r)))
    return O
