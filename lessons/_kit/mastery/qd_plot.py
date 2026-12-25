"""Mastery Practice: line plots, Grades 2 to 5 (4 lessons). 2 plots are read; on 2 the student draws the X marks.
g = dict(th, lo, hi, den (parts in 1), c = {place: how many X}, raw (2/4 stays 2/4)). A place k is the number k / den."""
from fractions import Fraction as F
from qd_base import *
from decimals import summed
from draw import mx as mixed, mxw

class W_:
    """what is measured: many, one, the title, the title of the number line, the unit (one, many), the words for one and for all"""
    def __init__(s, many, one, x, u, us, adj, big, small): s.many, s.one, s.x, s.u, s.us, s.adj, s.big, s.small = many, one, x, u, us, adj, big, small; s.title = f'{x} of the {many}'
IN = [W_(m, o, 'Length', 'inch', 'inches', 'long', 'longest', 'shortest') for m, o in (('pencils', 'pencil'), ('crayons', 'crayon'), ('leaves', 'leaf'), ('shells', 'shell'), ('sticks', 'stick'), ('straws', 'straw'))]
KG = [W_(m, o, 'Weight', 'kg', 'kg', '', 'heaviest', 'lightest') for m, o in (('bags', 'bag'), ('boxes', 'box'))]
LI = [W_(m, o, 'Water', 'liter', 'liters', '', 'fullest', 'emptiest') for m, o in (('cups', 'cup'), ('bottles', 'bottle'), ('jars', 'jar'))]
for t in LI: t.title = f'Water in the {t.many}'

def vt(k, d, raw=False):
    """the number k / d in words that can be drawn: 3, 3/4, 1 1/2 (raw: 2/4 stays 2/4)"""
    w, r = divmod(k, d)
    if not r: return str(w)
    f = F(r, d); a, b = (r, d) if raw else (f.numerator, f.denominator); return (f'{w} ' if w else '') + f'{a}/{b}'
def parts_(t):
    a = t.split(' '); w = a[0] if '/' not in a[0] else 0; f = a[-1].split('/') if '/' in t else (0, 1); return int(w), int(f[0]), int(f[1])
def num(x, y, t, z=14, c='#111', hi=None): w, n, d = parts_(t); return (hl(x - mxw(w, n, d, z) / 2 - 1, y - z * 1.15, mxw(w, n, d, z) + 2, z * 2.35) if hi and n else hl(x - 9, y - 9, 18, 18) if hi else '') + mixed(round(x, 1), round(y, 1), w, n, d, z, c)
V = lambda g, k: vt(k, g['den'], g['raw'])
def xm(x, y, c='#111', r=5.4, w=2.6): return f'<path d="M{x - r:.1f} {y - r:.1f}L{x + r:.1f} {y + r:.1f}M{x + r:.1f} {y - r:.1f}L{x - r:.1f} {y + r:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'

def plot(g, c=None, col=None, lab=(), lit=(), over=None, W=220, gap=None, rows=None, tight=False, title=True):
    """a line plot. c = the X marks shown; col = {place: color}; lab = places with their count; lit = numbers in yellow; over = 'table' or 'list' above it"""
    t = g['th']; c = g['c'] if c is None else c; n = g['hi'] - g['lo']; o = ''; y = 0; fr_ = g['den'] > 1
    if over: o, y = data(g, over, W); y += 6
    m = rows or max(list(g['c'].values()) + list(c.values())); s = 15.2 if m < 6 else 13.6; y += 15 if title else 2; o += tx(W / 2, y, t.title, fit(t.title, W - 6, 15)) if title else ''; yl = y + 10 + (14 if lab else 0) + m * s + 4; x0, x1 = 17, W - 17; X = lambda k: x0 + (k - g['lo']) * (x1 - x0) / n
    o += ln(4, yl, W - 4, yl, '#111', 2.2)
    for k in range(g['lo'], g['hi'] + 1):
        v = V(g, k); w, a, b = parts_(v); z = 15 if not fr_ else 14.5 if not a else min(13, 13 * (x1 - x0) / n / (mxw(w, a, b, 13) + 1)); o += ln(X(k), yl - 5, X(k), yl + 5, '#111', 1.8) + num(X(k), yl + (17 if not fr_ else 22), v, round(z, 1), '#111', k in lit)
        for j in range(c.get(k, 0)): o += xm(X(k), yl - 11 - j * s, (col or {}).get(k, BL if col is not None else '#111'), min(5.4, (x1 - x0) / n * .3))
        if k in lab: o += tx(round(X(k), 1), round(yl - 9 - c[k] * s, 1), c[k], 14, OK)
    if gap: a, b = gap; yy = yl - 13; o += ln(X(a) + 7, yy, X(b) - 9, yy, RE, 2.2, '5 3') + f'<path d="M{X(b) - 12:.1f} {yy - 5:.1f}l7 5l-7 5" fill="none" stroke="{RE}" stroke-width="2.2"/>'
    yl += 30 if not fr_ else 46; u = t.us if t.u != 'liter' else 'liters'; a = f'{t.x} ({u})'; k_ = f'= 1 {t.one}'; w = 14 + wide(k_, 14); wa = wide(a, 13)
    if over or tight: x = (W - w - wa - 22) / 2 + wa + 22; o += tx(round(x - 22 - wa / 2, 1), yl + 7, a, 13); yl += 8          # the key next to the label: more room for the graph
    else: o += tx(W / 2, yl + 7, a, 13); yl += 25; x = (W - w) / 2
    return svg(round(yl + 6), o + xm(x + 2, yl - 5, '#111', 5) + tx(round(x + 13, 1), yl, k_, 14, a='start'), W)
def data(g, how, W=220):
    """the numbers as a table (number, how many) or as a list with 1 box for each thing"""
    t = g['th']; ks = sorted(g['c']); fr_ = g['den'] > 1; o = ''; h = 33 if fr_ else 22
    if how == 'table':
        a = 66; w = (W - 3 - a) / len(ks)
        for r, (nm, hh) in enumerate(((f'{t.x}', h), (t.many.capitalize(), 22))):
            y = 1 + r * h; o += bx(1.5, y, a, hh, '#EEF2F7', '#555', 1.2) + tx(1.5 + a / 2, y + hh / 2 + 5, nm, fit(nm, a - 6, 14))
            for i, k in enumerate(ks): x = 1.5 + a + i * w; o += bx(x, y, w, hh, '#fff', '#555', 1.2) + (tx(round(x + w / 2, 1), y + 16, g['c'][k], 15) if r else num(x + w / 2, y + hh / 2, V(g, k), 13 if fr_ else 13.6))
        return o, h + 24
    L = g['list']; n = len(L); q = (n + 1) // 2; w = (W - 3) / q; h = 32 if fr_ else 23
    for i, k in enumerate(L): x, y = 1.5 + i % q * w, 1 + i // q * h; o += bx(x, y, w, h, '#fff', '#555', 1.2) + num(x + w / 2, y + h / 2, V(g, k), 13 if fr_ else 13.6)
    return o, 2 * h + 2
def rule(k, d, L, obj, y=0, col=None, W=220, cap=''):
    """an object of k / d inches on a ruler of L inches, with a mark for each part"""
    x0, x1 = 12, W - 12; u = (x1 - x0) / L; e = x0 + k / d * u; f = '#D5DAE1' if col is None else col; o = ''
    if obj == 'crayon': o += bx(x0, y + 8, e - x0 - 14, 18, f) + f'<path d="M{e - 14:.1f} {y + 11}L{e:.1f} {y + 15}V{y + 19}L{e - 14:.1f} {y + 23}Z" fill="{f}" stroke="#222" stroke-width="1.5"/>' + ln(x0 + 9, y + 8, x0 + 9, y + 26) + ln(e - 22, y + 8, e - 22, y + 26)
    elif obj == 'pencil': o += bx(x0, y + 9, e - x0 - 17, 16, f) + f'<path d="M{e - 17:.1f} {y + 9}L{e:.1f} {y + 17}L{e - 17:.1f} {y + 25}Z" fill="#fff" stroke="#222" stroke-width="1.5"/><path d="M{e - 6:.1f} {y + 14.2:.1f}L{e:.1f} {y + 17}L{e - 6:.1f} {y + 19.8:.1f}Z" fill="#222"/>' + ln(x0 + 8, y + 9, x0 + 8, y + 25)
    else: o += bx(x0, y + 11, e - x0, 12, f) + ''.join(ln(x0 + i * 16, y + 11, x0 + i * 16, y + 23, '#888', 1) for i in range(1, int((e - x0 - 4) // 16) + 1))
    if col: o += ln(e, y + 4, e, y + 50, RE, 2, '4 3')
    o += bx(x0 - 6, y + 32, x1 - x0 + 12, 42, '#fff')
    for i in range(L * d + 1): x = x0 + i * u / d; q = 17 if i % d == 0 else 12 if d == 4 and i % 2 == 0 or d == 2 else 8; o += ln(x, y + 32, x, y + 32 + q, '#222', 1.7 if i % d == 0 else 1.2)
    for i in range(L + 1): o += tx(round(x0 + i * u, 1), y + 63, i, 14)
    return o + tx(W / 2, y + 88, 'inches', 12.5) + (cap and tx(W / 2, y + 88, cap, 14, OK))
def shift(o, dy): return f'<g transform="translate(0 {dy})">{o}</g>'
def inner(s): return re.sub(r'^<svg[^>]*>|</svg>$', '', s.strip())
def hgt(s): return float(re.search(r'viewBox="0 0 [\d.]+ ([\d.]+)"', s)[1])
import re

class K_:
    def __init__(s, grade, ths, dens, raw, kinds, exit_, lists=False): s.grade, s.ths, s.dens, s.raw, s.kinds, s.ex, s.lists = grade, ths, dens, raw, kinds, exit_, lists
    def start(s, slug): s.r = random.Random(slug); s.q = []; s.i = 0; s.seen = set()
    def g(s, ok=lambda g: True, ths=None, den=None, n=(4, 5), most=4, tot=(7, 10), lo0=False, top=None):
        """a new plot; ok = what it must be good for"""
        r = s.r; s.q = s.q if s.q else r.sample(s.ths, len(s.ths)); t = s.q.pop() if not ths else r.choice(ths); s.i += 1; d = den or s.dens[s.i % len(s.dens)]
        for _ in range(60000):
            if d == 1: lo = r.randint(2, 5); hi = lo + r.choice([4, 5])
            elif s.grade == 3: lo = r.randint(1, 4) * d; hi = lo + 6
            else: lo = 0; hi = d if d == 8 else 6
            P_ = [k for k in range(lo + (0 if lo else 1), hi + 1)]; ks = sorted(r.sample(P_, min(r.choice(n), len(P_)))); c = {k: r.randint(1, most) for k in ks}; T = sum(c.values()); m = max(c.values())
            if not tot[0] <= T <= tot[1] or list(c.values()).count(m) > 1 or len(set(c.values())) < 2 or ks[-1] - ks[0] < 3: continue
            g = dict(th=t, lo=lo, hi=hi, den=d, c=c, raw=s.raw); x = ok(g)
            if not x or (lo, tuple(c.items())) in s.seen: continue
            s.seen.add((lo, tuple(c.items()))); L = [k for k in ks for _ in range(c[k])]; r.shuffle(L); g['list'] = L; g['x'] = x; return g
        raise AssertionError(('no plot', s.grade, d))
    # ---- words
    def U(s, g, k): t = g['th']; return f'{V(g, k)} {t.u if k <= g["den"] else t.us}'
    def are(s, g, k): t = g['th']; return f'are {s.U(g, k)}' + (f' {t.adj}' if t.adj else '')
    def tool(s, g, c=None): d = g['den']; c = g['c'] if c is None else c; return dict(k='lineplot', **{'from': g['lo'] // d}, to=-(-g['hi'] // d), den=d, data=[V(g, k) for k in sorted(c) for _ in range(c[k])], title=g['th'].x, unit=g['th'].us, **({'raw': True} if g['raw'] and d > 1 else {}))
    def tly(s, g, k, n): return dict(k='tally', cats=[V(g, k)], counts=[n], head=g['th'].x)
    def cv(s, g): m = g['th'].many; return ([f'Put 1 cube above the number for each of the {m}.', 'Make a tower on each number.', 'Look at your towers. Talk about the numbers.'], ['Put a finger on the number.', 'Move up. Touch each X.', 'Count the X marks out loud.'])
    XS = staticmethod(lambda n: f'{n} X' + ('' if n == 1 else 's'))
    # ---- read
    def count(s, g, done=0):
        k = g['x']; n = g['c'][k]; t = g['th']
        p = P(f'Find how many {t.many} {s.are(g, k)}.', [f'Find the number: {V(g, k)}', f'Count the X marks: [[{n}]]', f'Write how many: [[{n} {t.many if n > 1 else t.one}]]'], f'{n} {t.many if n > 1 else t.one}', [s.tool(g), s.tly(g, k, n)], (f'I find {V(g, k)}. / Each X is 1 {t.one}.', f'I count [{n}].'), s.cv(g), q=True, done=done)
        A = plot(g); Z = plot(g, col={k: OR}, lit=(k,), lab=(k,)); p['st'] = plot(g, lit=(k,)); p['fig'] = [plot(g, lit=(k,)), Z]; return art(p, A, Z, str(n), True)
    def most(s, g, done=0):
        t = g['th']; m = max(g['c'].values()); k = next(k for k in g['c'] if g['c'][k] == m); a = s.U(g, k)
        p = P(f'Find the most common {t.x.lower()}.', ['Look for the tallest stack of X marks', f'It has [[{m}]] X marks', f'Read the number under it: [[{a}]]'], a, [s.tool(g), dict(k='datatable', cols=[t.many.capitalize()], rows=[V(g, q) for q in sorted(g['c'])], data=[[g['c'][q]] for q in sorted(g['c'])], corner=t.x)][:1], ('I look for the most X marks. / I read the number under them.', f'It is [{a}].'), s.cv(g), q=True, done=done)
        A = plot(g); Z = plot(g, col={k: OR}, lit=(k,), lab=tuple(g['c'])); p['fig'] = [A, Z]; return art(p, A, Z, V(g, k), True)
    def total(s, g, done=0):
        t = g['th']; T = sum(g['c'].values()); L = [g['c'][k] for k in sorted(g['c'])]
        p = P(f'How many {t.many} are there in all?', [f'Count each stack: [[{", ".join(map(str, L))}]]', f'Add: {" + ".join(map(str, L))} = [[{T}]]', f'Write: [[{T} {t.many}]]'], f'{T} {t.many}', [s.tool(g)], (f'Each X is 1 {t.one}. / I count every X.', f'There are [{T}] in all.'), s.cv(g), q=True, done=done)
        summed(p, ' + '.join(map(str, L)) + ' =', str(T)); p['tools'] += [dict(k='partwhole', whole='?', parts=L, answer=T)] if len(L) < 5 else [dict(k='barmodel', mode='partwhole', whole='?', parts=L, answer=T)]
        A = plot(g); Z = plot(g, col={}, lab=tuple(g['c'])); p['fig'] = [A, Z]; return art(p, A, Z, str(T), True)
    def past(s, g, done=0):
        k, up_ = g['x']; t = g['th']; I = [q for q in sorted(g['c']) if (q > k if up_ else q < k)]; L = [g['c'][q] for q in I]; n = sum(L); w = {'long': ('longer', 'shorter')}.get(t.adj, ('heavier', 'lighter'))[0 if up_ else 1]
        p = P(f'Find how many {t.many} are {w} than {s.U(g, k)}.', [f'Find {V(g, k)}. Do not count its X marks', f'Look to the {"right" if up_ else "left"}. Count: [[{", ".join(map(str, range(1, n + 1)))}]]', f'Write: [[{n} {t.many}]]'], f'{n} {t.many}', [s.tool(g)], (f'{V(g, k)} is not {w} than {V(g, k)}. / I look to the {"right" if up_ else "left"}.', f'I count [{n}].'), s.cv(g), q=True, done=done)
        summed(p, ' + '.join(map(str, L)) + ' =', str(n)); p['tools'] += [dict(k='partwhole', whole='?', parts=L, answer=n)]
        A = plot(g); Z = plot(g, col={q: OR if q in I else '#B8BEC7' for q in g['c']}, lit=(k,), lab=I); p['fig'] = [plot(g, lit=(k,)), Z]; return art(p, A, Z, str(n), True)
    def more(s, g, done=0):
        a, b = g['x']; x, y = g['c'][a], g['c'][b]; t = g['th']; d = x - y
        p = P(f'Find how many more {t.many} are {s.U(g, a)} than {s.U(g, b)}.', [f'Count the first stack: {V(g, a)} has [[{x}]]', f'Count the second stack: {V(g, b)} has [[{y}]]', f'Subtract: {x} − {y} = [[{d}]]'], f'{x} − {y} = {d}', [s.tool(g)], (f'{V(g, a)} has {s.XS(x)}. / {V(g, b)} has {s.XS(y)}.', f'{x} − {y} = [{d}].'), s.cv(g), q=True, done=done)
        summed(p, f'{x} − {y} =', str(d)); p['tools'] += [dict(k='barmodel', mode='compare', a=x, b=y)]
        A = plot(g); Z = plot(g, col={a: BL, b: OR, **{q: '#B8BEC7' for q in g['c'] if q not in (a, b)}}, lit=(a, b), lab=(a, b)); p['st'] = plot(g, col={a: BL, **{q: '#B8BEC7' for q in g['c'] if q != a}}, lit=(a,), lab=(a,)); p['fig'] = [plot(g, lit=(a, b)), Z]; return art(p, A, Z, str(d), True)
    # ---- draw
    def rest(s, g, k): return {q: n for q, n in g['c'].items() if q != k}
    def dfig(s, p, g, k, short, big=True):
        A = plot(g, s.rest(g, k)); Z = plot(g, col={k: OR}, lit=(k,), lab=(k,)); p['fig'] = [plot(g, s.rest(g, k), lit=(k,)), Z]; return art(p, A, Z, short, big)
    def one(s, g, done=0):
        k = g['x']; n = g['c'][k]; t = g['th']
        p = P(f'{n} {t.many} {s.are(g, k)}. Draw an X for each one.', [f'Find {V(g, k)} on the line', f'Each X is 1 {t.one}. Draw [[{s.XS(n)}]]'], f'{V(g, k)} has {s.XS(n)}.', [s.tool(g, {k: n}), s.tly(g, k, n)], (f'Each X is 1 {t.one}. / I find {V(g, k)}.', f'I draw [{n}] X marks.'), s.cv(g), q=True, done=done)
        return s.dfig(p, g, k, str(n))
    def dmore(s, g, done=0):
        a, b = g['x']; x, y = g['c'][a], g['c'][b]; t = g['th']; d = x - y
        p = P(f'{d} more {t.many} {s.are(g, a)} than {s.U(g, b)} {t.adj}. Draw the X marks for {s.U(g, a)}.', [f'{V(g, b)}: [[{s.XS(y)}]]', f'Add: {y} + {d} = [[{x}]]', f'Draw [[{s.XS(x)}]] above {V(g, a)}'], f'{s.XS(x)} above {V(g, a)}', [], (f'{V(g, b)} has {s.XS(y)}. / I add {d}.', f'I draw [{x}] X marks.'), s.cv(g), q=True, done=done)
        summed(p, f'{y} + {d} =', str(x)); p['tools'] = [dict(k='numberline', **{'from': 0}, to=10, step=1, jumps=[[y, x, f'+{d}']]), dict(k='partwhole', whole='?', parts=[y, d], answer=x)]; s.dfig(p, g, a, str(x))
        p['key'] = plot(g, col={a: OR, b: BL}, lit=(a,), lab=(a, b)); p['fig'] = [plot(g, s.rest(g, a), lit=(b,)), p['key']]; return p
    def dtotal(s, g, done=0):
        k = g['x']; n = g['c'][k]; t = g['th']; T = sum(g['c'].values()); R = [g['c'][q] for q in sorted(g['c']) if q != k]; q = sum(R)
        p = P(f'There are {T} {t.many} in all. Draw the X marks for {s.U(g, k)}.', [f'Count the X marks: {" + ".join(map(str, R))} = [[{q}]]', f'{T} − {q} = [[{n}]]', f'Draw [[{s.XS(n)}]] above {V(g, k)}'], f'{s.XS(n)} above {V(g, k)}', [], (f'I count {q} X marks. / {T} − {q} = {n}.', f'I draw [{n}] X marks.'), s.cv(g), q=True, done=done)
        summed(p, f'{T} − {q} =', str(n)); p['tools'] = [dict(k='numberline', **{'from': 0}, to=10 if T <= 10 else 20, step=1, jumps=[[q, T, f'+{n}']]), dict(k='partwhole', whole=T, parts=[q, '?'], answer=n)]
        return s.dfig(p, g, k, str(n))
    def all_(s, g, how='table', done=0):
        t = g['th']; ks = sorted(g['c']); T = sum(g['c'].values()); L = ', '.join(f'{V(g, k)} has {g["c"][k]}' for k in ks)
        p = P(f'Draw an X for each {t.one}. Use the {how}.', [f'Read the numbers: {V(g, ks[0])} has [[{g["c"][ks[0]]}]]' if how == 'table' else f'Read the numbers: {V(g, ks[0])} is there [[{g["c"][ks[0]]}]] time' + 's' * (g["c"][ks[0]] > 1), 'Draw the X marks: do every number', f'Check: [[{T}]] Xs in all'], f'{L}. {T} Xs in all.', [s.tool(g)], (f'1 X is 1 {t.one}. / I draw it above the number.', f'I check. There are [{T}] X marks.'), s.cv(g), q=True, done=done)
        L = [g['c'][k] for k in ks]; summed(p, ' + '.join(map(str, L)) + ' =', str(T)); p['tools'] += [dict(k='barmodel', mode='partwhole', whole='?', parts=L, answer=T)]
        A = plot(g, {}, over=how); A = low(A) if g['den'] == 1 else A; Z = plot(g, col={}, lab=tuple(ks), over=how); p['fig'] = [A, Z]; return art(p, A, Z, str(T), True)
    # ---- measure with a ruler (Grade 3)
    def meas(s, d, draw=False, done=0, k0=0):
        r = s.r; o = r.choice(['crayon', 'pencil', 'ribbon']); Lr = 5
        while True:
            k = k0 or r.randint(d + 1, 5 * d - 1)
            if k % d and (d == 2 or k % 2 or r.random() < .3) and (k0 or ('m', F(k, d)) not in s.seen): s.seen.add(('m', F(k, d))); break
        v = vt(k, d); w = k // d; a = f'{v} inches'; T = [dict(k='ruler', unit='in', length=6, start=0, end=k / d, object=o, marks=d), dict(k='numberline', **{'from': 0}, to=5, den=F(k, d).denominator, labels='ends', marks=[dict(at=w)], jumps=[[str(w), str(F(k, d)), f'+{F(k % d, d)}']])]
        cv = ([f'Get an inch ruler and a {o}.', 'Put the end of it at 0.', 'Read the mark at the other end.'], ['Put your finger at 0.', f'Move along the {o} to the end.', 'Read the ruler there.'])
        if draw: h2 = ['Start at 0: the end is at 0', f'Read the end: [[{v}]] inches', f'Draw an X above [[{v}]]']
        h1 = ['Start at 0. Go to the end', f'The whole inches: [[{w}]]', f'Count the {"half" if d == 2 else "quarter"} inch marks after {w}: [[{k % d}]]', f'Write: [[{a}]]']
        g1 = f'The {o} starts at 0. / It ends at {v}.'
        if not draw:
            p = P(f'Find how long the {o} is.', h1, a, T, (g1, f'It is [{a}] long.'), cv, q=True, done=done); A = svg(104, rule(k, d, Lr, o)); Z = svg(104, rule(k, d, Lr, o, col=O5, cap=a)); p['fig'] = [A, Z]; return art(p, A, Z, v, True)
        lo = d if d == 2 else max(4, min(12, k // 4 * 4)); hi = lo + (8 if d == 2 else 6)
        while True:
            c = {q: r.randint(1, 3) for q in r.sample(range(lo, hi + 1), 4)}; c[k] = c.get(k, 0) + 1
            if len(c) > 3 and max(c.values()) < 4 and sum(c.values()) > 5: break
        g = dict(th=next((t for t in IN if t.one == o), W_('ribbons', 'ribbon', 'Length', 'inch', 'inches', 'long', '', '')), lo=lo, hi=hi, den=d, c=c, raw=False); b = dict(c); b[k] -= 1
        def two(rc, c_, box='', **q): a_ = plot(g, c_, rows=3, **q); h = hgt(a_); return svg(round(94 + h), rule(k, d, Lr, o, col=rc) + box + shift(inner(a_), 95))
        p = P(f'Measure the {o}. Draw an X for it.', h2, f'It is {a} long. Draw 1 X there.', T, (g1, f'I draw 1 X above [{v}].'), cv, q=True, done=done)
        A, Z = two(None, b), two(O5, c, col={k: OR}, lit=(k,)); p['st'] = two(None, b, bx(5, 32, 14, 42, 'none', BL, 2.4)); p['fig'] = [A, Z]; return art(p, A, Z, v, True)
    # ---- the difference
    def fl(s, g, a, b, t): d = g['den']; return dict(k='numberline', **{'from': 0}, to=-(-g['hi'] // d), den=d, labels='ends', marks=[dict(at=str(F(a, d)))], jumps=[[str(F(a, d)), str(F(b, d)), t]])
    def diff(s, g, done=0):
        a, b = min(g['c']), max(g['c']); t = g['th']; d = V(g, b - a); u = s.U(g, b - a)
        p = P(f'What is the difference between the {t.big} and the {t.small} {t.one}?', [f'Find the last X: [[{V(g, b)}]]', f'Find the first X: [[{V(g, a)}]]', f'Subtract: {V(g, b)} − {V(g, a)} = [[{d}]]'], f'{V(g, b)} − {V(g, a)} = {u}', [s.tool(g)], (f'The last X is {V(g, b)}. / The first X is {V(g, a)}.', f'{V(g, b)} − {V(g, a)} = [{d}].'), s.cv(g), q=True, done=done)
        summed(p, f'{V(g, b)} − {V(g, a)} =', d); p['tools'] += [s.fl(g, a, b, f'+{d}')]
        A = plot(g); Z = plot(g, col={a: OR, b: BL, **{q: '#B8BEC7' for q in g['c'] if q not in (a, b)}}, lit=(a, b)); p['st'] = plot(g, col={b: BL, **{q: '#B8BEC7' for q in g['c'] if q != b}}, lit=(b,)); p['fig'] = [plot(g, lit=(a, b)), Z]; return art(p, A, Z, d, True)
    def ddiff(s, g, done=0):
        a, b = min(g['c']), max(g['c']); t = g['th']; d = V(g, b - a); u = s.U(g, b - a)
        p = P(f'The {t.big} {t.one} is {u} {"longer" if t.adj else "more"} than the {t.small}. Draw its X.', [f'The {t.small} is the first X: [[{V(g, a)}]]', f'Add: {V(g, a)} + {d} = [[{V(g, b)}]]', f'Draw 1 X above [[{V(g, b)}]]'], f'{V(g, a)} + {d} = {s.U(g, b)}. 1 X above {V(g, b)}', [], (f'The {t.small} is {V(g, a)}. / I add {d}.', f'I draw the X at [{V(g, b)}].'), s.cv(g), q=True, done=done)
        summed(p, f'{V(g, a)} + {d} =', V(g, b)); p['tools'] = [s.fl(g, a, b, f'+{d}'), dict(k='fractionbar', den=g['den'], shaded=b, **({'bars': 2} if b > g['den'] else {}))]
        s.dfig(p, g, b, V(g, b)); p['fig'][0] = plot(g, s.rest(g, b), lit=(a,)); return p
    # ---- the total of 1 stack
    def mix(s, g, t): w, r = divmod(t, g['den']); return vt(t, g['den'], g['raw']) if t >= g['den'] else f'{t}/{g["den"]}'
    def stack(s, g, done=0):
        k = g['x']; n = g['c'][k]; t = g['th']; T = n * k; d = g['den']; z = s.mix(g, T) if not s.fin(T, d) else s.fin(T, d); im = f'{T}/{d}'; u = t.u if T <= d else t.us; fz = f'{im}' + (f' = {z}' if z != im else '')
        ad = ' + '.join([V(g, k)] * n)
        p = P(f'Find the total {t.x.lower()} in the {V(g, k)} {t.u} {t.many}.', [f'Count the X marks: [[{n}]]', f'Multiply: {n} × {V(g, k)} = [[{im}]]', f'Write it another way: [[{z} {u}]]'], f'{ad} = {fz} {u}', [s.tool(g)], (f'There are {n} X marks above {V(g, k)}. / I add {V(g, k)} {n} times.', f'The total is [{z}] {u}.'), s.cv(g), q=True, done=done)
        summed(p, f'{n} × {V(g, k)} =', z); p['tools'] += [dict(k='numberline', **{'from': 0}, to=-(-T // d), den=d, labels='ends', jumps=[[str(F(k * j, d)), str(F(k * j + k, d)), f'+{V(g, k)}'] for j in range(n)])] if T > d else [dict(k='fractionbar', den=d, shaded=T)]
        A = plot(g); Z = plot(g, col={k: OR, **{q: '#B8BEC7' for q in g['c'] if q != k}}, lit=(k,), lab=(k,)); p['st'] = Z; p['fig'] = [plot(g, lit=(k,)), Z]; return art(p, A, Z, z, True)
    def fin(s, T, d): f = F(T, d); w, r = divmod(f.numerator, f.denominator); return (f'{w} ' if w and r else str(w) if w else '') + (f'{r}/{f.denominator}' if r else '')
    def dstack(s, g, done=0):
        k = g['x']; n = g['c'][k]; t = g['th']; T = n * k; d = g['den']; im = f'{T}/{d}'; v = V(g, k); w = dict(kg='weigh the same', liter='have the same amount').get(t.u, 'have the same length')
        p = P(f'{n} {t.many} {w}. They have {im} {t.u} in all. Draw an X for each one.', [f'Share {T} eighths by {n}: {T} ÷ {n} = [[{k}]]' if d == 8 else f'Share {T} fourths by {n}: {T} ÷ {n} = [[{k}]]', f'Each {t.one} is [[{v} {t.u}]]', f'Draw {s.XS(n)} above [[{v}]]'], f'{n} Xs above {v}', [], (f'{im} is {n} equal parts. / {T} ÷ {n} = {k}.', f'Each one is [{v}].'), s.cv(g), q=True, done=done)
        summed(p, f'{im} ÷ {n} =', v); p['tools'] = [dict(k='barmodel', mode='equal', total=im, groups=n, each='?', answer=v)] + ([dict(k='fractionstrips', dens=[1, d], shade={str(d): k})] if T < d else [])
        s.dfig(p, g, k, v); p['fig'][0] = plot(g, s.rest(g, k)); return p
    # ---- the total of all, and equal shares (Grade 5)
    def every(s, g, done=0):
        t = g['th']; d = g['den']; L = [k for k in sorted(g['c']) for _ in range(g['c'][k])]; T = sum(L); z = s.fin(T, d); im = f'{T}/{d}'; u = t.u if T <= d else t.us
        p = P(f'What is the total {t.x.lower()} in all the {t.many}?', [f'Read every X: [[w|{", ".join(V(g, k) for k in L)}]]', f'Add the top numbers: {" + ".join(map(str, L))} = [[{T}]]', f'Write it another way: {im} = [[{z}]]'], f'{im} = {z} {u}', [s.tool(g)], (f'Each X is 1 {t.one}. / I add every amount.', f'The total is [{z}] {u}.'), s.cv(g), q=True, done=done)
        A = plot(g); Z = plot(g, col={}, lab=tuple(g['c'])); p['st'] = Z; p['fig'] = [A, Z]; return art(p, A, Z, z, True)
    def devery(s, g, done=0):
        t = g['th']; d = g['den']; k = g['x']; R = [q for q in sorted(g['c']) for _ in range(g['c'][q] if q != k else 0)]; T = sum(R) + k; w = T // d; v = V(g, k); q = sum(R)
        p = P(f'The total in all the {t.many} is {w} {t.u if w == 1 else t.us}. Draw the X that is missing.', [f'Add: {" + ".join(map(str, R))} = [[{q}]]. That is [[{q}/{d}]]', f'{w} is {T}/{d}. {T}/{d} − {q}/{d} = [[{v}]]', f'Draw 1 X above [[{v}]]'], f'{T}/{d} − {q}/{d} = {v} {t.u}. 1 X above {v}', [], (f'The X marks have {q}/{d} in all. / I need {T}/{d}.', f'I draw the X at [{v}].'), s.cv(g), q=True, done=done)
        summed(p, f'{T}/{d} − {q}/{d} =', v); p['tools'] = [s.fl(dict(g, hi=T), q, T, f'+{v}'), dict(k='fractionbar', den=d, shaded=k)]
        s.dfig(p, g, k, v); p['fig'][0] = plot(g, s.rest(g, k)); return p
    def share(s, g, draw=False, done=0):
        t = g['th']; d = g['den']; L = [k for k in sorted(g['c']) for _ in range(g['c'][k])]; T = sum(L); n = len(L); k = T // n; v = V(g, k); im = f'{T}/{d}'
        q = f'Find the total. Then share it equally between the {n} {t.many}. ' + (f'Draw an X for each one.' if draw else f'How much is in each {t.one}?')
        p = P(q, [f'Find the total: {" + ".join(map(str, L))} = [[{T}]], so [[{im}]]', f'Share it: {im} ÷ {n} = [[{v}]]'] + ([f'Draw it: {n} Xs above [[{v}]]'] if draw else [f'Write: [[{v} {t.u}]]']), f'{n} Xs above {v}' if draw else f'{im} ÷ {n} = {v} {t.u}', [s.tool(g)], (f'The total is {im}. / I share it by {n}.', f'Each one has [{v}] {t.u}.'), s.cv(g), q=True, done=done)
        summed(p, f'{im} ÷ {n} =', v); p['tools'] = [s.tool(g)][:not draw] + [dict(k='barmodel', mode='equal', total=im, groups=n, each='?', answer=v)]; g2 = dict(g, c={k: n}, x=k)
        A = plot(g, rows=n if draw else None) if not draw else two2(plot(g, tight=True), plot(g2, {}, rows=n, tight=True, title=False)); Z0 = plot(g2, col={k: OR}, lit=(k,), lab=(k,), rows=n, tight=draw, title=not draw); Z = Z0 if not draw else two2(plot(g, col={}, tight=True), Z0); p['fig'] = [A, Z]; return art(p, A, Z, v, True)
    # ---- what a plot must be good for
    def pick(s, kind):
        r = s.r; far = lambda g: [k for k in g['c'] if g['c'][k] > 1]
        if kind in ('count', 'one'): return s.g(lambda g: next((k for k in r.sample(list(g['c']), len(g['c'])) if g['c'][k] > 1 and (kind != 'one' or g['c'][k] < 5)), 0))
        if kind == 'dtotal': return s.g(lambda g: r.choice(far(g)) if far(g) else 0)
        if kind in ('most', 'total', 'all'): return s.g(lambda g: 1, tot=(7, 10) if kind != 'total' else (7, 12))
        if kind == 'list': return s.g(lambda g: sum(g['c'].values()) % 2 == 0, tot=(8, 10))
        if kind == 'past':
            def f(g): k = r.choice(sorted(g['c'])[1:-1]); up_ = r.random() < .6; n = [g['c'][q] for q in g['c'] if (q > k if up_ else q < k)]; return (k, up_) if len(n) > 1 and k > g['den'] - (g['den'] > 1) * 99 else 0
            return s.g(f, ths=IN)
        if kind in ('more', 'dmore'):
            def f(g): L = [(a, b) for a in g['c'] for b in g['c'] if g['c'][a] - g['c'][b] > 1]; return r.choice(L) if L else 0
            return s.g(f, most=5)
        if kind in ('diff', 'ddiff'): return s.g(lambda g: (max(g['c']) - min(g['c'])) % 2 and max(g['c']) - min(g['c']) < 8 and max(g['c']) <= g['den'] and (kind == 'diff' or g['c'][max(g['c'])] == 1), den=8, n=(4, 5))
        if kind == 'stack': return s.g(lambda g: next((k for k in g['c'] if g['c'][k] > 1 and k % 2 and 1 < k < g['den'] and g['c'][k] * k > g['den'] and g['c'][k] * k % g['den'] % 2), 0), den=8, ths=KG + LI)
        if kind == 'dstack': return s.g(lambda g: next((k for k in g['c'] if 1 < g['c'][k] < 4 and k % 2 and 1 < k < g['den'] and g['c'][k] * k < 2 * g['den'] and list(g['c'].values()).count(g['c'][k])), 0), den=8, ths=KG + LI)
        if kind == 'every': return s.g(lambda g: sum(k * n for k, n in g['c'].items()) % g['den'] and all(k % 2 or g['den'] == 8 for k in g['c']) and 1, ths=KG + LI, den=8, n=(3, 4), most=2, tot=(4, 6))
        if kind == 'devery': return s.g(lambda g: next((k for k in g['c'] if g['c'][k] == 1 and k % 2 and sum(q * n for q, n in g['c'].items()) % g['den'] == 0), 0), ths=KG + LI, den=8, n=(3, 4), most=2, tot=(4, 6))
        if kind == 'share':
            def f(g): L = [k for k in g['c'] for _ in range(g['c'][k])]; T = sum(L); return T % len(L) == 0 and T // len(L) < g['den'] and T // len(L) % 2 and g['c'].get(T // len(L), 0) < 2
            return s.g(f, ths=LI, den=8, n=(2, 3, 4), most=2, tot=(3, 5))
    def do(s, kind, done=0):
        if kind[0] == 'm': 
            if kind in ('m2', 'm4', 'd2', 'd4'): return s.meas(int(kind[1]), False, done)
        if kind in ('d2', 'd4'): return s.meas(int(kind[1]), True, done)
        if kind == 'sharedraw': return s.share(s.pick('share'), True, done)
        if kind == 'list': return s.all_(s.pick('list'), 'list', done)
        return getattr(s, {'all': 'all_'}.get(kind, kind))(s.pick(kind), done=done)
    # ---- charts
    def chart(s, kind):
        B = '#111'; G_ = '#B8BEC7'; k0 = {'measure': 0, 'count': 'count', 'draw': 'all', 'more': 'more', 'diff': 'diff', 'stack': 'stack', 'every': 'every', 'share': 'share'}[kind]; g = s.pick(k0) if k0 else None; r = s.r
        if kind == 'measure':
            k, d = 5, 2; q = 'Find how long the crayon is.'
            cd = [('Start at 0', 'Put {b:0} at the end of the crayon.', svg(94, rule(k, d, 4, 'crayon') + bx(5, 32, 14, 42, 'none', BL, 2.4))), ('Read the end', 'It is past {o:2}. It is at the {y:half} mark: {o:2 1/2}.', svg(94, rule(k, d, 4, 'crayon', col=O5))), ('Draw an X', 'Draw 1 X above {y:2 1/2} on the line plot. {g:✓}', plot(dict(th=IN[1], lo=2, hi=8, den=2, c={4: 1, 5: 1, 7: 2}, raw=False), col={5: OR}, lit=(5,)))]
            return chart('Measure, then draw an X', q, cd, 'Start at 0 on the ruler, not at 1.', '“The crayon is 2 1/2 inches long.”')
        t = g['th']; ks = sorted(g['c']); O = {q: G_ for q in ks}; ax = f'{ks[0]}'
        if kind == 'count':
            k = g['x']; n = g['c'][k]; cd = [('Find the number', f'Find {{y:{V(g, k)}}} on the line.', plot(g, lit=(k,))), ('Count the X marks', f'Go up. Count: {{o:{", ".join(map(str, range(1, n + 1)))}}}.', plot(g, col={**O, k: OR}, lit=(k,))), ('Write how many', f'1 X is 1 {t.one}. {{o:{n}}} X marks are {{o:{n}}} {t.many}. {{g:✓}}', eqp([[(s.XS(n), OR)], [('=', B), (f'{n} {t.many}', OR, 1)]]))]
            return chart('Read a line plot', f'Find how many {t.many} {s.are(g, k)}.', cd, f'{V(g, k)} is the {t.x.lower()}. The answer is how many X marks.', f'“{n} {t.many} {s.are(g, k)}.”')
        if kind == 'draw':
            a, b = ks[:2]; na = g['c'][a]; T = sum(g['c'].values()); cd = [('Read the numbers', f'The table says {{y:{V(g, a)}}}: {{o:{na}}} {t.many if na > 1 else t.one}.', (lambda q: svg(q[1] + 2, q[0]))(data(g, 'table'))), ('Draw the X marks', f'Draw {{o:{s.XS(na)}}} above {{y:{V(g, a)}}}. Do the same for every number.', plot(g, {a: na}, col={a: OR}, lit=(a,))), ('Check', f'Count every X. There are {{o:{T}}} {t.many} and {{o:{T}}} X marks. {{g:✓}}', plot(g, col={}, lab=ks))]
            return chart('Draw a line plot', f'{V(g, a)}: {na}, {V(g, b)}: {g["c"][b]} ...', cd, f'Draw 1 X for each {t.one}. Do not write the number.', f'“{na} {t.many if na > 1 else t.one} {s.are(g, a) if na > 1 else s.are(g, a).replace("are", "is", 1)}.”')
        if kind == 'more':
            a, b = g['x']; x, y = g['c'][a], g['c'][b]; cd = [('Count the first stack', f'{{b:{V(g, a)}}} has {{b:{s.XS(x)}}}.', plot(g, col={**O, a: BL}, lab=(a,), lit=(a,))), ('Count the second stack', f'{{o:{V(g, b)}}} has {{o:{s.XS(y)}}}.', plot(g, col={**O, a: BL, b: OR}, lab=(a, b), lit=(b,))), ('Subtract', f'{{b:{x}}} − {{o:{y}}} = {{y:{x - y}}}. {{g:✓}}', eqp([[(x, BL), ('−', B), (y, OR)], [('=', B), (x - y, B, 1)]]))]
            return chart('How many more?', f'Find how many more {t.many} are {s.U(g, a)} than {s.U(g, b)}.', cd, f'Count the X marks. Do not subtract {V(g, b)} from {V(g, a)}.', f'“{x} is {x - y} more than {y}.”')
        if kind == 'diff':
            a, b = ks[0], ks[-1]; d = V(g, b - a); cd = [('Find the last X', f'The {t.big} is {{b:{V(g, b)}}}.', plot(g, col={**O, b: BL}, lit=(b,))), ('Find the first X', f'The {t.small} is {{o:{V(g, a)}}}.', plot(g, col={**O, a: OR, b: BL}, lit=(a,))), ('Subtract', f'{{b:{V(g, b)}}} − {{o:{V(g, a)}}} = {{y:{d}}}. The bottom number stays {g["den"]}. {{g:✓}}', eqf(V(g, b), '−', V(g, a), d))]
            return chart('Find the difference', f'What is the difference between the {t.big} and the {t.small} {t.one}?', cd, f'Read the numbers under the X marks. Do not count the X marks.', f'“The difference is {s.U(g, b - a)}.”')
        d = g['den']
        if kind == 'stack':
            k = g['x']; n = g['c'][k]; T = n * k; z = s.fin(T, d); v = V(g, k); cd = [('Count the X marks', f'There are {{o:{n}}} X marks above {{y:{v}}}.', plot(g, col={**O, k: OR}, lit=(k,), lab=(k,))), ('Multiply', f'{{o:{n}}} × {{b:{k}}} eighths = {{b:{T}}} eighths, so the total is {{b:{T}/{d}}}.', eqf(f'{T}/{d}', '', '', '', top=f'{n} × {k} = {T}')), ('Write it another way', f'{d}/{d} is 1. So {{b:{T}/{d}}} = {{y:{z}}}. {{g:✓}}', eqf(f'{T}/{d}', '', '', z))]
            return chart('The total of 1 stack', f'Find the total {t.x.lower()} in the {v} {t.u} {t.many}.', cd, f'The answer is not {n}. Each X is {v} {t.u}.', f'“{n} times {v} is {T}/{d}.”')
        L = [k for k in ks for _ in range(g['c'][k])]; T = sum(L); n = len(L)
        if kind == 'every':
            z = s.fin(T, d); cd = [('Read every X', f'Each X is 1 {t.one}: {{b:{", ".join(V(g, k) for k in L)}}}', plot(g, col={}, lab=ks)), ('Add the top numbers', f'{" + ".join(map(str, L))} = {{o:{T}}}. The total is {{o:{T}/{d}}}.', eqf(f'{T}/{d}', '', '', '', top=' + '.join(map(str, L)) + f' = {T}')), ('Write it another way', f'{d}/{d} is 1. So {{o:{T}/{d}}} = {{y:{z}}}. {{g:✓}}', eqf(f'{T}/{d}', '', '', z))]
            return chart('The total of all', f'What is the total {t.x.lower()} in all the {t.many}?', cd, 'A number with 2 X marks is added 2 times.', f'“The total is {z} {t.us}.”')
        k = T // n; v = V(g, k); g2 = dict(g, c={k: n}); cd = [('Find the total', f'{" + ".join(map(str, L))} = {{o:{T}}}. The total is {{o:{T}/{d}}}.', plot(g, col={}, lab=ks)), ('Share it', f'{{o:{T}/{d}}} ÷ {{b:{n}}} = {{y:{v}}}. Each {t.one} gets {{y:{v}}}.', eqf(f'{T}/{d}', '÷', str(n), v)), ('Draw it', f'Now all {{b:{n}}} X marks are above {{y:{v}}}. {{g:✓}}', plot(g2, col={k: OR}, lit=(k,)))]
        return chart('Share it equally', f'Share the water equally between the {n} {t.many}.', cd, f'Divide by {n} because there are {n} X marks, not by {len(ks)}.', f'“Each {t.one} has {v} {t.u}.”')
    FRONT = {'count': ('count', 'count'), 'more': ('more', 'more'), 'diff': ('diff', 'diff'), 'stack': ('stack', 'stack'), 'every': ('every', 'every'), 'share': ('sharedraw', 'sharedraw'), 'measure': ('d2', 'd2')}
    def ends(s, T):
        E = [s.do(s.ex[0], 2), s.do(s.ex[1])]
        for t, (_, ch, F_, _) in zip(T, s.kinds):          # both problems to finish are the kind on the chart
            for i, k in enumerate(s.FRONT.get(ch, ('all', F_[1]))):
                if F_[i] != k: t['finish'][i] = s.meas(2, True, 1 - i, round(t['finish'][i]['tools'][0]['end'] * 2)) if k == 'd2' else s.do(k, 1 - i)
        ticked(T); return E
    def lesson(s, slug, info):
        s.start(slug); T = [dict(name=nm, chart=s.chart(ch), finish=[s.do(F_[0], 1), s.do(F_[1])], own=[s.do(k) for k in O]) for nm, ch, F_, O in s.kinds]
        return dict(grade=str(s.grade), cls=f'g{s.grade}', std=info['ccss'].replace(', ', ' · '), title=info['title'], types=T, exit=s.ends(T))
def two2(a, b): h = hgt(a); return svg(round(h + hgt(b) + 4), inner(a) + shift(inner(b), h + 4))
def eqf(a, op, b, c, top=''):
    """a big sum with fractions: a op b = c"""
    I = [(a, BL)] + ([op, (b, OR)] if op else []) + (['=', (c, '#111', 1)] if c else []); z = 30; o = tx(110, 34, top, fit(top, 210, 26)) if top else ''; y = 92 if top else 72; w = lambda q: mxw(*parts_(q[0]), z) + 8 if not isinstance(q, str) else 24
    while sum(map(w, I)) > 212: z -= 1
    x = 110 - sum(map(w, I)) / 2
    for q in I: k = w(q); o += tx(round(x + k / 2, 1), y + z * .33, q, z) if isinstance(q, str) else (hl(x + 1, y - z * 1.2, k - 2, z * 2.45) if len(q) > 2 else '') + num(x + k / 2, y, q[0], z, q[1]); x += k
    return svg(140, o)

LIST = {
 'g2-show-measurement-data-on-a-line-plot': K_(2, IN, (1,), False, [('Read a line plot', 'count', ('count', 'one'), ('count', 'count', 'one', 'one')), ('Draw a line plot', 'draw', ('all', 'all'), ('most', 'total', 'all', 'list')), ('How many more?', 'more', ('more', 'dmore'), ('more', 'past', 'dmore', 'dtotal'))], ('count', 'one')),
 'g3-build-a-line-plot-from-inch-measurements': K_(3, IN, (2, 4), False, [('Measure, then draw an X', 'measure', ('m2', 'd2'), ('m2', 'm4', 'd2', 'd4')), ('Read a line plot', 'count', ('count', 'one'), ('count', 'past', 'one', 'dtotal')), ('Draw a line plot', 'draw', ('all', 'all'), ('most', 'more', 'all', 'list'))], ('m4', 'one')),
 'g4-line-plots-with-fractions': K_(4, IN, (8, 4), True, [('Draw a line plot', 'draw', ('one', 'all'), ('count', 'most', 'list', 'list')), ('Find the difference', 'diff', ('diff', 'ddiff'), ('diff', 'diff', 'ddiff', 'ddiff')), ('The total of 1 stack', 'stack', ('stack', 'dstack'), ('stack', 'stack', 'dstack', 'dstack'))], ('diff', 'one')),
 'g5-fraction-line-plots': K_(5, IN + LI, (8, 4), True, [('Draw a line plot', 'draw', ('all', 'list'), ('past', 'diff', 'list', 'list')), ('The total of all', 'every', ('every', 'devery'), ('stack', 'every', 'devery', 'devery')), ('Share it equally', 'share', ('share', 'sharedraw'), ('share', 'share', 'sharedraw', 'sharedraw'))], ('every', 'one'))}
def lessons(): I = index(); return {k: v.lesson(k, I[k]) for k, v in LIST.items()}
