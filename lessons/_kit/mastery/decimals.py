"""Mastery Practice: decimals, Grades 3 to 5 (15 lessons): a fraction as a decimal and back, comparing and ordering decimals, and
making 1 whole. A decimal is kept as whole parts: (n, p) = n parts of size 1/10^p, so 0.35 = (35, 2). LIST says each lesson's kind
and numbers; the numbers are picked by the lesson's own name (always the same ones) and worked out here."""
import random
from math import gcd
from draw import *
from content import Pn as P, F
from column import WHO, two, index
from fracadd import PN
from fraccmp import change

NAME = {0: 'ones', 1: 'tenths', 2: 'hundredths', 3: 'thousandths'}; ONE = {0: 'one', 1: 'tenth', 2: 'hundredth', 3: 'thousandth'}
SG = {'<': '&lt;', '>': '&gt;'}
def dec(x):
    n, p = x; s = str(n).rjust(p + 1, '0'); return s[:-p] + '.' + s[-p:] if p else s
def frac(x): n, p = x; w, r = divmod(n, 10 ** p); return (f'{w} ' if w else '') + f'{r}/{10 ** p}'
def low(x): f = F(x[0], 10 ** x[1]); return f'{f.numerator}/{f.denominator}'
def val(x): return F(x[0], 10 ** x[1])
def pad(x, p): return (x[0] * 10 ** (p - x[1]), p)
def fw(x): n, p = x; w, r = divmod(n, 10 ** p); return (w, r, 10 ** p)
def summed(p, t, a, fin=''): p['sum'] = [t, a, fin]; return p
def nparts(n, p): return f'{n} {NAME[p] if n != 1 else ONE[p]}'


# ------------------------------------------------------------------ pictures
def table(L, y=16, hi=None, C=(BL, OR, GR), rank=(), h=32, zeros=()):
    """the digits in their places, one number under the other; hi = the place in yellow; zeros = the rows with a zero added"""
    p = max(x[1] for x in L); w = 44 if p < 3 else 40; W = w * (p + 1) + 10; x0 = (220 - W - (24 if rank else 0)) / 2; at = lambda i: x0 + i * w + (10 if i else 0); o = ''
    N = ['ones', 'tenths', 'hundr.', 'thous.']
    for i in range(p + 1): o += (hl(at(i) + 1, y + 6, w - 2, len(L) * h + 2) if i == hi else '') + tx(at(i) + w / 2, y, N[i], 11.5 if p < 3 else 10, '#333')
    for j, v in enumerate(L):
        s = dec(v).replace('.', '').rjust(v[1] + 1, '0'); Y = y + 7 + j * h
        for i, c in enumerate(s): o += f'<rect x="{at(i)}" y="{Y}" width="{w}" height="{h}" fill="none" stroke="#444" stroke-width="1.6"/>' + tx(at(i) + w / 2, Y + h * .76, c, h * .72, RE if j in zeros and i == p else C[j])
        for i in range(len(s), p + 1): o += f'<rect x="{at(i)}" y="{Y}" width="{w}" height="{h}" fill="none" stroke="#444" stroke-width="1.6"/>'
        o += f'<circle cx="{x0 + w + 5}" cy="{Y + h * .7}" r="3.2" fill="#111"/>'
        if rank: o += f'<circle cx="{x0 + W + 16}" cy="{Y + h / 2}" r="11" fill="{RE}"/>' + tx(x0 + W + 16, Y + h / 2 + 5.5, rank[j], 16, '#fff')
    return o


def grid(x, y, z, n, rest='#fff', c=B5):
    s = z / 10; return ''.join(f'<rect x="{x + (i // 10) * s:.1f}" y="{y + (i % 10) * s:.1f}" width="{s:.1f}" height="{s:.1f}" fill="{c if i < n else rest}" stroke="#444" stroke-width=".8"/>' for i in range(100)) + f'<rect x="{x}" y="{y}" width="{z}" height="{z}" fill="none" stroke="#111" stroke-width="1.8"/>'


def show(x, y, rest='#fff'):
    """the amount: tenths on a strip, hundredths on a square, thousandths in their places; the picture's height is about 90"""
    n, p = x; w, r = divmod(n, 10 ** p)
    if p == 1: return wholes(y + 18, 44, 10, [B5] * n + ([rest] * (10 - r) if rest != '#fff' else []), max(1, w + (r > 0)))
    if p == 2: k = w + 1; z = min(92, 206 / k - 6); return ''.join(grid(110 - (k * (z + 6) - 6) / 2 + i * (z + 6), y, z, 100 if i < w else r, rest) for i in range(k))
    return table([x], y + 20, C=('#111',)) if rest == '#fff' else f'<rect x="10" y="{y + 22}" width="{200 * n / 1000:.1f}" height="38" fill="{B5}" stroke="#222"/><rect x="{10 + 200 * n / 1000:.1f}" y="{y + 22}" width="{200 - 200 * n / 1000:.1f}" height="38" fill="{rest}" stroke="#222"/>'


def T1(x, z=30, c='#111'): return lambda X, Y: tx(X, Y, dec(x), z, c)
def pair(y, x, back=False, z=30, C=(BL, '#111')):
    """a fraction = a decimal, the zeros of the bottom and the places after the point in yellow"""
    w, r, d = fw(x); s = dec(x); z = min(z, 26) if x[1] > 2 else z; k = z * .6; W = len(s) * k * .95; Fw = mxw(w, r, d, z); tot = Fw + 34 + W; a = 110 - tot / 2; fx = a + Fw / 2 if not back else a + W + 34 + Fw / 2; dx = a + Fw + 34 if not back else a; t = s.index('.') + 1
    sx = lambda i: dx + k * .95 * (i - (.55 if i >= t else 0) + (.5 if i != t - 1 else .22))
    return mx(fx, y, w, r, d, z, C[0], None, YE) + tx(a + (Fw if not back else W) + 17, y + z * .34, '=', z) + hl(sx(t) - k * .5, y - z * .56, k * .95 * (len(s) - t) + 3, z * 1.12) + ''.join(tx(sx(i), y + z * .36, c, z, C[1]) for i, c in enumerate(s))


# ------------------------------------------------------------------ a fraction as a decimal, a decimal as a fraction
class Conv:
    """x = (n, p); src = the fraction the problem starts from when its bottom is not 10, 100 or 1000 (3/4)"""
    def __init__(s, x, back=False, src=None, simple=False):
        s.x, s.back, s.src = x, back, src; s.n, s.p = x; s.d = 10 ** s.p; s.dec = dec(x); s.fr = frac(x); s.simple = simple and low(x) != s.fr
        s.q = s.dec if back else src or s.fr; s.a = (low(x) if s.simple else s.fr) if back else s.dec; s.w = s.n // s.d
    def ask(s): return f'Write {s.q} as a ' + ('fraction.' if s.back else 'decimal.')
    def tools(s):
        n, p, d, w = s.n, s.p, s.d, s.w; pv = dict(k='pvchart', cols=['O', 't', 'h', 'th'][:p + 1], digits=s.dec); W = w + 1; zl = dict(k='zoomline', n=s.dec, **{'from': w}, to=W, levels=p)
        if p == 1: return ([dict(k='decimalgrid', grid=10, shaded=n)] if n < 10 else []) + [pv, dict(k='fractionbar', den=10, shaded=n, bars=W)] + ([zl] if s.back and n > 10 else [dict(k='numberline', **{'from': w}, to=W, decimals=1, labels='ends', marks=[dict(at=float(s.dec), show='?', answer=s.dec)])] if n > 10 else [])
        if p == 2: return ([dict(k='decimalgrid', shaded=n)] if n < 100 else []) + [pv, zl if s.back else dict(k='numberline', **{'from': float(dec((n // 10, 1)))}, to=float(dec((n // 10 + 1, 1))), decimals=2, labels='ends', marks=[dict(at=float(s.dec), show='?', answer=s.dec)])]
        return [pv] + ([dict(k='thousandgrid', shaded=n)] if n < 1000 else []) + ([] if s.back else [dict(k='numberline', **{'from': float(dec((n // 10, 2)))}, to=float(dec((n // 10 + 1, 2))), decimals=3, labels='ends', marks=[dict(at=float(s.dec), show='?', answer=s.dec)])])
    def how(s):
        r = s.n % s.d; N = NAME[s.p]
        if not s.back: return [f'Make tenths or hundredths: {s.src} = [[{s.fr}]]' if s.src else f'Look at the bottom: {s.d:,} means [[{N}]]', f'Put the digits in: [[{s.n % 10}]] in the {N}', f'Write the decimal: {s.q} = [[{s.a}]]']
        if s.simple: return [f'Look at the last place: [[{N}]]', f'Count the parts: {s.dec} = [[{s.fr}]]', f'Simplify: {s.fr} = [[{s.a}]]']
        return [f'Look at the last place: [[{N}]]', f'Count the parts: write [[{r}]] on top', f'Write the fraction: {s.dec} = [[{s.fr}]]']
    def say(s): return (f'The last place is {NAME[s.p]}. / The bottom is {s.d}.' if s.back else f'{s.d} means {NAME[s.p]}. / I write {s.p} digit{"s" * (s.p > 1)} after the point.')
    def cv(s):
        if s.p == 1: return ([f'Make {s.dec} with strips cut in 10 equal parts.', 'Count the colored tenths.', 'Say the number 2 ways.'], ['Draw a bar with 10 equal parts for each whole.', f'Shade {s.fr}.', 'Write the fraction and the decimal.'])
        return ([f'Make {s.dec} with place value counters.', 'Put the counters in their places.', 'Read the number 2 ways.'], ['Draw a place value chart: ones, tenths, hundredths' + (', thousandths' if s.p > 2 else '') + '.', f'Write the digits of {s.dec}.', 'Write the fraction and the decimal.'])
    def wrong(s):
        """the digits one place too far to the left or to the right"""
        p, w, r = s.p, s.w, s.n % s.d
        if p == 1 or s.back and p == 2 and r >= 10: return (w * 10 ** (p + 1) + r, p + 1)
        return (w * 10 ** (p - 1) + r, p - 1) if r % 10 and r < 10 ** (p - 1) else None
    def fin(s): return f'{s.fr} = {s.a}, so {s.q} = {s.a}.' if s.back and s.simple else f'{s.src} = {s.fr}, so {s.src} = {s.a}.' if s.src else f'{s.q} = {s.a}.'
    def said(s): y = s.wrong(); return f'{s.q} = {frac(y) if s.back else dec(y)}'
    def why(s): y = s.wrong(); return f'used {NAME[y[1]]}, not {NAME[s.p]}'
    def cards(s):
        n, p, d = s.x[0], s.p, s.d; N = NAME[p]; r = n % d; y = '. {g:✓}'
        if not s.back:
            if s.src: a, b = map(int, s.src.split('/')); c1 = ('Make tenths or hundredths', f'Change the bottom to {{y:{d}}}. Multiply top <b>and</b> bottom by {{r:{d // b}}}.', svg(150, change(74, (0, a, b), (0, n, d), BL, LB)))
            else: c1 = ('Look at the bottom', f'{{y:{d:,}}} means {{y:{N}}}. We have {{b:{nparts(n, p)}}}.' if not s.w else f'{{y:{d:,}}} means {{y:{N}}}. We have {s.w} whole and {{b:{nparts(r, p)}}}.', svg(150, fr(30, 74, r, d, 26, BL, None, YE) + (f'<g transform="translate(52,34) scale(.76)">{show(s.x, 0)}</g>' if p == 1 else grid(92, 24, 104, r)) if p < 3 else fr(110, 56, r, d, 30, BL, None, YE) + tx(110, 122, nparts(r, p), 22, BL)))
            return ([c1, ('Put the digits in', f'{N.capitalize()} is the last place. The last digit goes there.', svg(150, table([s.x], 40, hi=p, C=(BL,), h=48))),
                     ('Write the decimal', f'{{y:{p} digit{"s" * (p > 1)}}} after the point: {{y:{s.dec}}}{y}', svg(150, eq(34, [(*[0, *map(int, s.src.split('/'))], BL), '=', (*fw(s.x), BL)], 24) + pair(108, s.x) if s.src else pair(74, s.x, z=34)))],
                    (f'{s.q} is <b>not</b> {s.src.replace("/", ".")}. Make {N} first.' if s.src else f'{s.q} is <b>not</b> {dec(s.wrong())}. Use the {N} place.' if s.wrong() else f'Write the last digit in the {N} place.'), f'“{nparts(r, p).capitalize()}. {p} digit{"s" * (p > 1)} after the point.”' if not s.w else f'“{s.w} and {nparts(r, p)}.”')
        c3 = ('Simplify', f'Divide top <b>and</b> bottom by {{r:{gcd(n, d)}}}: {{y:{s.a}}}{y}', svg(150, change(74, (0, n, d), (0, *map(int, s.a.split('/'))), BL, LB))) if s.simple else ('Write the fraction', f'{{y:{p} digit{"s" * (p > 1)}}} after the point, {{y:{p} zero{"s" * (p > 1)}}} on the bottom{y}', svg(150, pair(74, s.x, True, 32, ('#111', BL))))
        return ([('Look at the last place', f'The last digit is in the {{y:{N}}} place. The bottom is {{y:{d:,}}}.', svg(150, table([s.x], 40, hi=p, C=(BL,), h=48))),
                 ('Count the parts', f'{s.dec} is {{b:{nparts(n, p)}}}. Write {{b:{r}}} on top.' if not s.w else f'{s.dec} is {s.w} whole and {{b:{nparts(r, p)}}}. Write {{b:{r}}} on top.', svg(150, (f'<g transform="translate(-6,34) scale(.72)">{show(s.x, 0)}</g>' + tx(166, 80, '=', 24) + fr(194, 74, r, d, 22, BL, LB, YE)) if p == 1 else grid(8, 24, 104, r) + tx(134, 82, '=', 24) + fr(178, 74, r, d, 27, BL, LB, YE) if p == 2 else tx(110, 36, nparts(r, p), 22, BL) + fr(110, 92, r, d, 30, BL, LB, YE))), c3],
                f'{s.dec} is <b>not</b> {frac(s.wrong())}. The last digit is in the {N} place.' if s.wrong() else f'Look at the <b>last</b> digit. It is in the {N} place.', f'“{s.dec} is ' + (f'{s.w} and ' if s.w else '') + f'{nparts(r, p)}.”')


def conv(c, done=0, pic=False):
    r = summed(P(c.ask(), c.how(), c.a, c.tools(), (c.say(), f'{c.q} = [{c.a}].'), c.cv(), q=True, done=done, pic=(svg(100, show(c.x, 4) if c.p < 3 or c.back else table([(0, 3)], 24, C=('#fff',))) if not c.src else svg(110, change(54, (0, *map(int, c.src.split('/'))), (0, c.n, c.d), BL, LB)) if done else svg(70, parts(10, 20, 200, 38, int(c.src.split('/')[1]), [B5] * int(c.src.split('/')[0])))) if pic else ''), c.ask(), c.a, c.fin()); return r


def right(c, who, ok, done=0):
    y = 'My answer is the same.' if ok else f'{who} {c.why()}.'
    return summed(P(f'{who} says {c.q + " = " + c.a if ok else c.said()}. Is {who} right?', [f'Solve it yourself: {c.q} = [[{c.a}]]', 'Compare: [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{y}]]'],
                    f'Yes. {c.q} = {c.a}.' if ok else f'No. {c.q} = {c.a}. {y}', c.tools(), ('I solve it myself. / Then I compare.', f'{c.q} = [{c.a}]. / {who} is [{"right" if ok else "not right"}].'), c.cv(), q=True, done=done, pic=svg(150, conv_mine(c)) if done else ''), c.ask(), c.a, c.fin() + f' {who} is {"right" if ok else "not right"}.')


def chartR(eqs, said, why, fix, mine, his, tools=None, first='Solve it yourself'):
    c = [(first, 'Use the steps. Do not look at Omar’s answer first.', svg(150, mine)), ('Compare', 'Look at each digit. The {y:answers} do not match.', svg(150, his)),
         ('Say why', f'Find the step that went wrong. {{r:Omar {why}.}} {fix}', svg(122, '<rect x="4" y="12" width="212" height="100" rx="8" fill="#FFF8DC" stroke="#999"/>' + tx(28, 48, 'No.', 18, '#0D47A1') + eqs + ''.join(tx(110, 84 + 20 * i, t, 15, '#0D47A1') for i, t in enumerate(two('', f'Omar {why}.')[1:]))))]
    return chart('Is it right?', f'Omar says {said}.', c, 'Do not only write “no”. Show the right answer and say why.', f'“Omar is not right. Omar {why}.”')


def vs(a, b): return tx(30, 48, 'Omar', 17) + hl(66, 24, 104, 34, YE) + tx(118, 50, a, 25, RE) + tx(30, 112, 'Me', 17) + hl(66, 88, 104, 34, YE) + tx(118, 114, b, 25, BL) + tx(194, 86, '✗', 34, RE)
def conv_mine(c): return table([c.x], 20, hi=c.p, C=(BL,), h=36) + pair(114, c.x, c.back, 28)
def convR(c): b = c.wrong(); return chartR('<g transform="translate(%d 0)">' % (14 if c.p > 1 else 0) + pair(44, c.x, c.back, {3: 17, 2: 19}.get(c.p, 21), ('#0D47A1', '#0D47A1')) + '</g>', c.said(), c.why(), f'Use {NAME[c.p]}.', conv_mine(c), vs(dec(b), c.dec) if not c.back else tx(30, 48, 'Omar', 17) + mx(110, 42, *fw(b), 24, RE, YE, YE) + tx(30, 112, 'Me', 17) + mx(110, 106, *fw(c.x), 24, BL, YE, YE) + tx(186, 86, '✗', 34, RE))


# ------------------------------------------------------------------ comparing and ordering
def sg(a, b): return '<' if val(a) < val(b) else '>'
def same(L): p = max(x[1] for x in L); return [pad(x, p) for x in L]
def first(L):
    """the first place, from the left, where the numbers differ"""
    A = [dec(x).replace('.', '') for x in same(L)]; m = max(map(len, A)); A = [a.rjust(m, '0') for a in A]; p = max(x[1] for x in L); return next(i for i in range(m) if len({a[i] for a in A}) > 1) - (m - 1 - p)
def dig(x, i, p): s = dec(pad(x, p)).replace('.', ''); return int(s[i + len(s) - p - 1])
def how2(a, b):
    p = max(a[1], b[1]); i = first([a, b]); x = a if a[1] < p else b
    return ['Line up the points: ' + (f'{dec(x)} = [[{dec(pad(x, p))}]]' if a[1] != b[1] else f'{dec(b)} under {dec(a)}'), f'Find the different place: [[{NAME[i]}]]', f'Write the sign: {dec(a)} [[{sg(a, b)}]] {dec(b)}']
def lined(L, done):
    """the numbers in their places, as step 1 lines them up; not done: the empty chart"""
    A = same(L); C = (BL, OR, GR) if done else ('none',) * 3; return svg(100 if len(L) < 3 else 124, table(A, 16, zeros=[i for i, x in enumerate(L) if x != A[i]] if done else (), C=C))
def ctools(L):
    p = max(x[1] for x in L); lo = min(val(x) for x in L); hi = max(val(x) for x in L); a, b = int(lo), int(hi) + 1; pv = dict(k='pvchart', cols=['O', 't', 'h', 'th'][:p + 1], digits=dec(L[0]))
    nl = dict(k='numberline', **{'from': a}, to=b, step=.1, decimals=p, marks=[dec(x) for x in L]) if b - a < 4 else dict(k='numberline', **{'from': a}, to=b, step=1, decimals=p, marks=[dec(x) for x in L])
    return [pv, nl] + ([dict(k='compare', a=dec(L[0]), b=dec(L[1]))] if len(L) == 2 else [dict(k='decimalgrid', shaded=pad(L[0], 2)[0])] if p < 3 and hi < 1 else [])
def ccv(L): j = ', '.join(dec(x) for x in L[:-1]) + ' and ' + dec(L[-1]); return ([f'Make {j} with place value counters.', 'Put the numbers one under the other.', 'Start at the ones. Find the first different place.'], ['Draw a place value chart.', f'Write {j}, one under the other.', 'Circle the first different place.'])
SAYC = 'I start from the left. / I find the first different place.'
def less(a, b): return 'less' if sg(a, b) == '<' else 'greater'


def comp(a, b, done=0, pic=False):
    s = f'{dec(a)} {sg(a, b)} {dec(b)}'
    return summed(P(f'{dec(a)} ___ {dec(b)}', how2(a, b), s, ctools([a, b]), (SAYC, f'{dec(a)} is [{less(a, b)}] than {dec(b)}.'), ccv([a, b]), done=done, pic=lined([a, b], done) if pic else ''), f'Compare {dec(a)} and {dec(b)}.', s)


def order(L, up, done=0, fin=False):
    A = same(L); R = sorted(L, key=val, reverse=not up); j = lambda X: ', '.join(dec(x) for x in X); a = j(R); w = 'smallest' if up else 'greatest'; W = f'Write them in order: [[w|{a}]]'
    h = ['Line up the points: ' + (f'[[w|{j(A)}]]' if any(x[1] != A[0][1] for x in L) else 'one under the other'), f'Number them: the {w} is [[{dec(R[0])}]]', W]
    return summed(P(f'Put in order, {w} first: {j(L)}', h, a, ctools(L), ('I line up the points. / I start from the left.', f'In order: [{a}].'), ccv(L), q=True, done=done, pic=lined(L, done) if fin else ''), f'Order from {"smallest to greatest" if up else "greatest to smallest"}: {j(L)}.', a, f'In order: {a}.')


CW = [('{A} walks <b:{a} km>. {B} walks <o:{b} km>.', 'Who walks farther?', 1), ('{A} buys <b:{a} kg> of rice. {B} buys <o:{b} kg>.', 'Who buys more?', 1), ('{A} has <b:{a} kg> of dates. {B} has <o:{b} kg>.', 'Who has less?', 0), ('{A} paints <b:{a} m> of a wall. {B} paints <o:{b} m>.', 'Who paints more?', 1),
      ('{A} runs <b:{a} km>. {B} runs <o:{b} km>.', 'Who runs a shorter way?', 0), ('{A} uses <b:{a} m> of rope. {B} uses <o:{b} m>.', 'Who uses less rope?', 0), ('{A} bikes <b:{a} km>. {B} bikes <o:{b} km>.', 'Who bikes farther?', 1), ('{A} fills a tank with <b:{a} L>. {B} uses <o:{b} L>.', 'Who uses more water?', 1)]
def story(a, b, t, who, done=0):
    import re
    A, B = who; s, q, big = t; x = (s + ' ').format(A=A, B=B, a=dec(a), b=dec(b)); x = re.sub(r'<([bo]):([^>]*)>', r'{\1:\2}' if done else r'\2', x) + ('{y:' + q + '}' if done else q)
    w = A if (val(a) > val(b)) == bool(big) else B; c = f'{dec(a)} {sg(a, b)} {dec(b)}'
    return summed(P(x, ['Read and color: line up the points', f'Compare: {dec(a)} [[{sg(a, b)}]] {dec(b)}', f'Answer the question: [[{w}]]'], f'{w}. {c}', ctools([a, b]), (SAYC, f'{dec(a)} is [{less(a, b)}] than {dec(b)}. / The answer is [{w}].'), ccv([a, b]), q=True, done=done, pic=lined([a, b], 1) if done else ''), f'Compare {dec(a)} and {dec(b)}.', c, f'The answer is {w}.')


def dsign(a, b, y=74, z=34): return tx(108, y + z * .36, SG[sg(a, b)], z) + tx(92, y + z * .36, dec(a), z, BL, 'end') + tx(126, y + z * .36, dec(b), z, OR, 'start') if len(dec(a) + dec(b)) < 9 else dsign(a, b, y, 25) if z > 25 else tx(110, y + 9, SG[sg(a, b)], z) + tx(96, y + 9, dec(a), z, BL, 'end') + tx(124, y + 9, dec(b), z, OR, 'start')
def lineup(L, h=32):
    A = same(L); z = [i for i, x in enumerate(L) if x != A[i]]; r = table(A, 24 if len(L) < 3 else 16, zeros=z, h=h + 6 if len(L) < 3 else h)
    return ('Line up the points', 'Write the numbers one under the other. ' + ('Add {r:zeros} so they have the same places.' if z else 'The {y:points} line up.'), svg(150, r))
def chart2(a, b):
    p = max(a[1], b[1]); A = same([a, b]); i = first([a, b]); x, y = dig(a, i, p), dig(b, i, p); hi = a if sg(a, b) == '>' else b
    return chart('Compare 2 decimals', f'{dec(a)} and {dec(b)}', [lineup([a, b]), ('Find the different place', f'Start from the left. Stop at the {{y:{NAME[i]}}}: {{b:{x}}} is {"less" if x < y else "more"} than {{o:{y}}}.', svg(150, table(A, 24, hi=i, h=38))), ('Write the sign', f'The open side goes to the {{y:bigger}} number: {dec(hi)}. {{g:✓}}', svg(150, dsign(a, b)))],
                 'More digits does <b>not</b> mean a bigger number. Look at the places.', f'“{NAME[i].capitalize()}: {x} is {"less" if x < y else "more"} than {y}. {dec(a)} is {less(a, b)}.”')
def chart3(L, up=True):
    R = sorted(L, key=val); rk = [R.index(x) + 1 for x in L]; C = {dec(x): c for x, c in zip(L, (BL, OR, GR))}
    c3 = svg(150, ''.join(tx(110, 40 + 40 * i, dec(x), 28, C[dec(x)]) + tx(40, 40 + 40 * i, f'{i + 1}.', 20, RE) for i, x in enumerate(R)))
    return chart('Put 3 decimals in order', ', '.join(dec(x) for x in L), [lineup(L), ('Number them', 'Start from the left. Write {r:1} on the smallest, {r:2} on the next and {r:3} on the greatest.', svg(136, table(same(L), 16, rank=rk))), ('Write them in order', 'Smallest first: ' + ', '.join(f'{{y:{dec(x)}}}' for x in R) + '. {g:✓}', c3)], 'Read the question. Is it {y:smallest} first or {y:greatest} first?', f'“The smallest is {dec(R[0])}. The greatest is {dec(R[-1])}.”')
def chartW(a, b, t, who):
    x = story(a, b, t, who, 1); w = x['how'][2].split('[[')[1][:-2]; i = first([a, b])
    return chart('Solve a word problem', x['prompt'], [('Read and color', 'Color the {b:first number} and the {o:second number}. Line up the points.', svg(120, table(same([a, b]), 24, h=36))), ('Compare', f'Look at the {{y:{NAME[i]}}}. That is the first different place.', svg(120, dsign(a, b, 60))),
                 ('Answer the question', f'The question asks for {{y:{"the bigger number" if t[2] else "the smaller number"}}}. {{g:✓}}', svg(120, hl(110 - len(w) * 10 - 10, 40, len(w) * 20 + 20, 44) + tx(110, 72, w, 32)))], 'Do not write only a number. The question asks <b>who</b>.', f'“{dec(a)} is {less(a, b)} than {dec(b)}. The answer is {w}.”')


# ------------------------------------------------------------------ making 1 whole
def rest(x): return (10 ** x[1] - x[0], x[1])
def whow(x): n, p = x; d = 10 ** p; return [f'Count the whole: [[{d:,}]] {NAME[p]}', f'Subtract: {d:,} − {n} = [[{d - n}]]', f'Write and check: {dec(x)} + [[{dec(rest(x))}]] = 1']
def wtools(x):
    n, p = x; g = dict(k='decimalgrid', shaded=n, **({'grid': 10} if p == 1 else {})); b = dict(k='barmodel', mode='partwhole', whole=1, parts=[float(dec(x)), '?'], answer=float(dec(rest(x))))
    return ([g] if p < 3 else [dict(k='thousandgrid', shaded=n)]) + [b, dict(k='partwhole', whole=1, parts=[dec(x), '?'])]
def wcv(x): n, p = x; return ([f'Show {dec(x)} on a strip or a square with {10 ** p} parts.', 'Use a new color for the parts that are left.', f'Count the new color: {10 ** p - n} {NAME[p]}.'], ['Draw a bar for 1 whole.', f'Shade {dec(x)}. Write ? on the part that is left.', f'Subtract from {10 ** p} {NAME[p]}.'])
def wsay(x): return f'1 whole is {10 ** x[1]:,} {NAME[x[1]]}. / I subtract {x[0]}.'
def wq(x): return f'{dec(x)} + ? = 1'
def make1(x, done=0, pic=False): return summed(P(f'{dec(x)} + ___ = 1', whow(x), dec(rest(x)), wtools(x), (wsay(x), f'{dec(x)} + [{dec(rest(x))}] = 1.'), wcv(x), done=done, pic=svg(100, show(x, 4) if x[1] < 3 else show(x, 0, '#fffffe')) if pic else ''), wq(x), dec(rest(x)))
def bad1(x):
    """the usual mistake: 10 made in every place (0.36 + 0.74), or for tenths the parts in the wrong place (0.3 + 0.07)"""
    n, p = x
    if p == 1: return (10 - n, 2), 'wrote hundredths, not tenths', 'Keep tenths.'
    return (int(''.join(str(10 - int(c)) for c in str(n).rjust(p, '0'))), p) if all(0 < int(c) for c in str(n).rjust(p, '0')) else None, 'made 10 in every place', 'Only the last place makes 10.'
def one_mine(x): return tx(110, 50, f'{dec(x)} + ? = 1', 25, BL) + hl(60, 82, 100, 40) + tx(110, 112, dec(rest(x)), 28)
def right1(x, who, ok, done=0):
    b, why, _ = bad1(x); y = 'It makes 1.' if ok else f'{who} {why}.'; a = dec(rest(x)); q = f'{dec(x)} + {a} = 1'
    return summed(P(f'{who} says {dec(x)} + {a if ok else dec(b)} = 1. Is {who} right?', [f'Solve it yourself: {dec(x)} + [[{a}]] = 1', 'Compare: [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{y}]]'], f'Yes. {q}.' if ok else f'No. {q}. {y}', wtools(x), ('I solve it myself. / Then I compare.', f'{dec(x)} + [{a}] = 1. / {who} is [{"right" if ok else "not right"}].'), wcv(x), q=True, done=done, pic=svg(130, one_mine(x)) if done else ''), wq(x), a, f'{who} is {"right" if ok else "not right"}.')
WS = [('A pitcher holds <o:1 L>. It has <b:{a} L> of water.', 'How much more fills it?', 'L'), ('A path is <o:1 km> long. Ali walks <b:{a} km>.', 'How far is left?', 'km'), ('A rope is <o:1 m> long. Sara uses <b:{a} m>.', 'How much rope is left?', 'm'),
      ('A bag holds <o:1 kg>. It has <b:{a} kg> of rice.', 'How much more fits?', 'kg'), ('A cook needs <o:1 kg> of flour. The cook has <b:{a} kg>.', 'How much more is needed?', 'kg'), ('A bottle has <o:1 L> of juice. Reem drinks <b:{a} L>.', 'How much is left?', 'L'),
      ('A plank is <o:1 m> long. Omar cuts off <b:{a} m>.', 'How long is the other piece?', 'm'), ('A plant must grow to <o:1 m>. It is <b:{a} m> tall.', 'How much more must it grow?', 'm')]
def wb1(x): return f'<rect x="10" y="40" width="{200 * float(val(x)):.1f}" height="40" fill="{B5}" stroke="#222"/><rect x="{10 + 200 * float(val(x)):.1f}" y="40" width="{200 - 200 * float(val(x)):.1f}" height="40" fill="#fff" stroke="#222"/>' + tx(10 + 100 * float(val(x)), 66, dec(x), 17) + tx(110 + 100 * float(val(x)), 66, '?', 20) + '<path d="M10 34 v-7 h200 v7" fill="none" stroke="#111" stroke-width="1.8"/>' + tx(110, 22, 1, 18, OR)
def wstory(x, t, done=0):
    import re
    s, q, u = t; z = re.sub(r'<([bo]):([^>]*)>', r'{\1:\2}' if done else r'\2', s.format(a=dec(x))) + ' ' + ('{y:' + q + '}' if done else q); a = dec(rest(x))
    return summed(P(z, ['Read and color: draw a bar', f'Subtract: 1 − {dec(x)} = [[{a}]]', f'Write the unit: [[{a} {u}]]'], f'{a} {u}', wtools(x), ('The whole is 1. / I find the other part.', f'1 − {dec(x)} = [{a}]. / The answer is [{a} {u}].'), wcv(x), q=True, done=done, pic=svg(100, wb1(x)) if done else ''), wq(x), a, f'The answer is {a} {u}.')
def two2(x): n, p = x; return show(x, 40, O5)
def chart1(x):
    n, p = x; d = 10 ** p; r = d - n; N = NAME[p]; e = dec(rest(x))
    return chart('Make 1 whole', f'{dec(x)} + ___ = 1', [('Count the whole', f'1 whole is {{y:{d:,} {N}}}. {dec(x)} is {{b:{nparts(n, p)}}}.', svg(150, show(x, 40) if p < 3 else tx(110, 30, f'1 = {d:,} {N}', 19) + show(x, 40, '#fffffe') + tx(10 + 100 * n / d, 88, n, 18))),
                 ('Subtract', f'{{y:{d:,}}} − {{b:{n}}} = {{o:{r}}}. So {{o:{nparts(r, p)}}} are left.', svg(150, tx(110, 28, f'{d:,} − {n} = {r}', 23) + two2(x) + (tx(10 + 100 * n / d, 88, n, 18) + tx(10 + 100 * (n + d) / d, 88, r, 18) if p > 2 else ''))),
                 ('Write and check', f'{{o:{nparts(r, p)}}} is {{y:{e}}}. Add to check: it makes 1. {{g:✓}}', svg(150, tx(104, 44, dec(x), 28, BL, 'end') + tx(104, 84, '+ ' + e, 28, OR, 'end') + '<path d="M14 96 h94" stroke="#111" stroke-width="2.4"/>' + tx(104, 128, dec((d, p)), 28, '#111', 'end') + tx(166, 128, '= 1', 28, GR)))],
                 f'{dec(x)} + {dec(bad1(x)[0])} is <b>not</b> 1. {bad1(x)[2]}', f'“{n} and {r} make {d:,}. {dec(x)} and {e} make 1.”')
def chart1R(x):
    b, why, fix = bad1(x); e = dec(rest(x)); return chartR(tx(124, 48, f'{dec(x)} + {e} = 1', 19 if x[1] < 3 else 16.5, '#0D47A1'), f'{dec(x)} + {dec(b)} = 1', why, fix, one_mine(x), vs(dec(b), e))
def chart1W(x, t):
    q = wstory(x, t, 1); e = dec(rest(x)); u = t[2]
    return chart('Solve a word problem', q['prompt'], [('Read and color', 'Color the {b:part} and the {o:whole}. Draw a bar.', svg(120, wb1(x))),
                 ('Subtract', 'We know the whole and one part, so we subtract.', svg(120, tx(110, 50, f'1 − {dec(x)}', 27) + hl(56, 70, 108, 38) + tx(110, 99, f'= {e}', 27))), ('Write the unit', f'The question asks for {{y:{dict(km="kilometers (km)", m="meters (m)", kg="kilograms (kg)", L="liters (L)")[u]}}}. {{g:✓}}', svg(120, tx(100, 72, e, 32, '#111', 'end') + hl(108, 42, 26 + 14 * len(u), 40) + tx(121 + 7 * len(u), 72, u, 28)))],
                 f'Do not stop at the number. Write {e} <b>{u}</b>.', f'“The answer is {e} {u}.”')


# ------------------------------------------------------------------ the lessons
LIST = {
    'g3-tenths-as-decimals': ('conv', dict(p=[1], w=3)),
    'g3-hundredths-as-decimals': ('conv', dict(p=[2], w=1)),
    'g4-equivalent-fractions-and-decimals-tenths': ('conv', dict(p=[1], w=3)),
    'g4-equivalent-fractions-and-decimals-hundredths': ('conv', dict(p=[2], w=2)),
    'g4-equivalent-fractions-and-decimals': ('conv', dict(p=[1, 2], src=[2, 4, 5, 10, 20, 25, 50], simple=1)),
    'g4-thousandths-as-decimals': ('conv', dict(p=[3], w=1)),
    'g4-thousandths-as-fractions': ('conv', dict(p=[3], w=1, back=1)),
    'g5-decimal-and-fraction-equivalents': ('conv', dict(p=[1, 2], src=[2, 4, 5, 20, 25, 50], simple=1)),
    'g3-compare-decimals': ('cmp', dict(p=[2], mix=.3, w=5)),
    'g3-order-decimals': ('cmp', dict(p=[1, 2], mix=.3, w=5)),
    'g4-order-and-compare-decimals-same-number-of-decimal-places': ('cmp', dict(p=[2, 3], mix=0, w=9)),
    'g4-order-and-compare-any-decimals-with-up-to-3-decimal-places': ('cmp', dict(p=[2, 3], mix=1, w=9)),
    'g3-make-a-whole-with-tenths': ('one', dict(p=1)),
    'g3-make-a-whole-with-hundredths': ('one', dict(p=2)),
    'g4-complements-to-1': ('one', dict(p=3)),
}


def lesson(slug, k, L, info):
    r = random.Random(slug); seen = set(); who = [w for w in WHO if w != 'Omar']; r.shuffle(who); oks = [False, True] + r.sample([False, True, True, False], 4)
    def pick(make, key, f=lambda x: True):
        for _ in range(200000):
            x = make()
            if x is None or key(x) in seen or not f(x): continue
            seen.add(key(x)); return x
        raise SystemExit(f'no numbers for {slug}')
    if k == 'conv':
        def mk(back):
            def g():
                if L.get('src') and not back:
                    b = r.choice(L['src']); a = r.randrange(1, b); 
                    if gcd(a, b) > 1: return None
                    p = 1 if 10 % b == 0 else 2; return Conv((a * 10 ** p // b, p), False, None if b in (10, 100) else f'{a}/{b}')
                p = r.choice(L['p']); n = r.randrange(1, 10 ** p) if r.random() < .75 or p == 1 else r.randrange(1, 10 ** (p - 1))
                if p > 1 and n % 10 == 0: return None
                w = 0 if L.get('src') or r.random() < .55 else r.randrange(0, L['w']); return Conv((n + w * 10 ** p, p), back, None, bool(L.get('simple')))
            return g
        key = lambda c: c.ask(); nx = lambda b, f=lambda c: True: pick(mk(b), key, f); A = bool(L.get('back')); D = [A, not A]; nm = {False: 'Write a fraction as a decimal', True: 'Write a decimal as a fraction'}
        S1 = bool(L.get('src')); easy = lambda c: not c.w and (not S1 or c.src and 4 < c.n and int(c.src.split('/')[1]) < 6 if not c.back else c.simple if S1 else True) and (c.p > 1 or c.n > 1) and (c.p == 1 or S1 or c.n < 10 ** (c.p - 1) or c.p == 2 and c.n > 10)
        ty = [dict(name=nm[b], chart=chart(nm[b], *(lambda c: ((c.q, *c.cards())))(nx(b, easy))), finish=[conv(nx(b, easy), 1 - i, True) for i in range(2)], own=[conv(nx(b)) for _ in range(4)]) for b in D]
        # the mistake: a wrong place; in the "make 10 or 100" lessons 3/4 = 3.4 is on the chart and the claims start from decimals
        ok2 = lambda c: c.wrong() is not None; rn = lambda b, f=ok2: pick(mk(b), lambda c: 'R' + c.ask(), f); B = True if S1 else A
        ty.append(dict(name='Is it right?', chart=convR(Conv(rn(B, lambda c: ok2(c) and not c.w).x, B)), finish=[right(rn(B), who[i], oks[i], 1 - i) for i in range(2)], own=[right(rn(B if i % 2 or S1 or L['p'] == [1] else not B), who[i], oks[i]) for i in range(2, 6)]))
        ex = [conv(nx(D[0])), conv(nx(D[1]))]
    elif k == 'cmp':
        def grp(m):
            def g():
                p = r.choice(L['p']); mixd = r.random() < L['mix']; w = r.randrange(0, L['w']); X = []
                for _ in range(m):
                    q = r.choice([1, 2, 3][:p]) if mixd else p; keep_ = r.random(); n = r.randrange(1, 10 ** q)
                    if n % 10 == 0: return None
                    X.append((n + (w if keep_ < .94 else r.randrange(0, L['w'])) * 10 ** q, q))
                if mixd and len({x[1] for x in X}) == 1 or len({val(x) for x in X}) < m: return None
                if m == 2 and r.random() < .5 and first(X) < 2 or max(val(x) for x in X) - min(val(x) for x in X) > 4: return None
                return X
            return g
        key = lambda X: tuple(sorted(dec(x) for x in X)); nx = lambda m=2, f=lambda X: True: pick(grp(m), key, f); mixed = lambda X: not L['mix'] or len({x[1] for x in X}) > 1; sh = lambda X: X if X != sorted(X, key=val) and X != sorted(X, key=val, reverse=True) else sh(r.sample(X, len(X)))
        long = lambda X: mixed(X) and first(X) in (1, 2) and int(val(X[0])) == int(val(X[1])) and max(X, key=lambda x: x[1]) != max(X, key=val) if L['mix'] else first(X) == 2
        st = CW[:]; r.shuffle(st); wh = WHO[:]; r.shuffle(wh); wh = wh + wh; pr = lambda: (wh.pop(), wh.pop())
        ty = [dict(name='Compare 2 decimals', chart=chart2(*nx(2, long)), finish=[comp(*nx(), 1 - i, True) for i in range(2)], own=[comp(*nx()) for _ in range(4)]),
              dict(name='Put 3 decimals in order', chart=chart3(sh(nx(3, mixed))), finish=[order(sh(nx(3)), not i, 1 - i, True) for i in range(2)], own=[order(sh(nx(3)), i % 2 == 0) for i in range(4)]),
              dict(name='Solve a word problem', chart=chartW(*nx(2, long), st.pop(), pr()), finish=[story(*nx(), st.pop(), pr(), 1 - i) for i in range(2)], own=[story(*nx(), st.pop(), pr()) for _ in range(4)])]
        ex = [comp(*nx()), story(*nx(), st.pop(), pr())]
    else:
        p = L['p']; nx = lambda f=lambda x: True: pick(lambda: (lambda q: (r.randrange(1, 10 ** q), q))(p if p < 3 or r.random() < .55 else 2), key1, f); tag = ['a']; key1 = lambda x: (tag[0] if p == 1 else '', x); full = lambda x: x[1] == p and (p == 1 or x[0] % 10 and bad1(x)[0] is not None)
        good = lambda x: x[1] == 1 or x[0] % 10; b = lambda x: good(x) and (x[1] == 1 or bad1(x)[0] is not None); st = WS[:]; r.shuffle(st); any_ = good
        ty = [dict(name='Make 1 whole', chart=chart1(nx(lambda x: full(x) and x[0] != 5)), finish=[make1(nx(full), 1 - i, True) for i in range(2)], own=[make1(nx(any_)) for _ in range(4)])]; ex = [make1(nx(any_))]; tag[0] = 'b'
        ty.append(dict(name='Is it right?', chart=chart1R(nx(lambda x: full(x) and x[0] != 5)), finish=[right1(nx(b), who[i], oks[i], 1 - i) for i in range(2)], own=[right1(nx(b), who[i], oks[i]) for i in range(2, 6)])); tag[0] = 'c'
        ty.append(dict(name='Solve a word problem', chart=chart1W(nx(lambda x: full(x) and .25 < val(x) < .75), st.pop()), finish=[wstory(nx(any_), st.pop(), 1 - i) for i in range(2)], own=[wstory(nx(any_), st.pop()) for _ in range(4)])); ex.append(wstory(nx(any_), st.pop()))
    return dict(grade=slug[1], cls='g' + slug[1], std=info['ccss'].replace(', ', ' · '), title=info['title'], types=ty, exit=ex)


def lessons():
    I_ = index(); return {s: lesson(s, k, L, I_[s]) for s, (k, L) in LIST.items()}
