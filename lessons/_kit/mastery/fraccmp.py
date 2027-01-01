"""Mastery Practice: equivalent fractions and simplifying (7 lessons), comparing and ordering fractions and mixed numbers (7 lessons),
Grades 3 to 5. Equivalent fractions = 2 kinds for fracmul.py's own lesson(); comparing has its own types here:
Compare, Put in order, Solve a word problem. A number = (w, n, d). Every answer is worked out here with Fraction."""
import random
from math import gcd
import fracmul
from draw import *
from content import Pn as P, bl, og, F
from column import WHO, index
from fracadd import PN, S, top, to, lcm
from fracmul import K, I, val, ww, WP, WHY, SAY, over


def change(y, x, z, c, light, x0=58, up=None):
    """x = z with its 2 arrows: × k or ÷ k"""
    k = z[2] // x[2] if z[2] > x[2] else x[2] // z[2]; s = '×' if z[2] > x[2] else '÷'; a = x0 + 10
    return fr(x0, y, *x[1:], 26, c) + tx(x0 + 52, y + 9, '=', 26) + fr(x0 + 104, y, *z[1:], 26, c, light, YE) + arc(a, a + 82, y - 30, True, f'{s} {k}') + arc(a, a + 82, y + 30, False, f'{s} {k}')


def line(y, d, W, marks, x=16, w=188, lab=True):
    """a number line from 0 to W cut in d parts; marks = [(count, color, label)]"""
    st = w / (W * d); o = f'<line x1="{x}" x2="{x + w}" y1="{y}" y2="{y}" stroke="#111" stroke-width="2.2"/>'
    for i in range(W * d + 1): h = 9 if i % d == 0 else 5; o += f'<line x1="{x + i * st:.1f}" x2="{x + i * st:.1f}" y1="{y - h}" y2="{y + h}" stroke="#111" stroke-width="{2 if h == 9 else 1.3}"/>'
    if lab:
        for i in range(W + 1): o += tx(x + i * w / W, y + 24, i, 14)
    for i, c, t in marks: o += f'<circle cx="{x + i * st:.1f}" cy="{y}" r="5.5" fill="{c}" stroke="#fff" stroke-width="1.2"/>' + (fr(x + i * st, y - 27, *t[1:], 15, c) if t else '')
    return o


# ------------------------------------------------------------------ equivalent fractions
class Eqv(K):
    """a/b = ?/D"""
    title = 'Find an equal fraction'; verb = 'Change'; ln = False
    def __init__(s, *v): s.set(*v); s.r = S(s.R)
    def set(s, a, b, D): s.a, s.b, s.D = a, b, D; s.up = D > b; s.k = D // b if s.up else b // D; s.N = a * s.k if s.up else a // s.k; s.R = (0, s.N, D); s.cnt = s.N; s.e = f'{a}/{b}'; s.items = [(0, a, b, BL)]; s.key = (a, b)
    def true(s): return F(s.a, s.b)
    @staticmethod
    def make(r, L):
        b = r.choice(L['d']); a = r.choice(L['a']); k = r.choice(L['k'])
        return (a * k, b * k, b) if L['way'] == 'down' or L['way'] == 'both' and r.random() < .5 else (a, b, b * k)
    def ok(s): return s.a < s.b and gcd(s.N if not s.up else s.a, s.D if not s.up else s.b) == 1 and max(s.b, s.D) <= s.mx
    mx = 100
    def neat(s): return max(s.b, s.D) <= 12 and min(s.N, s.a) >= 1
    def ask(s): return f'{s.e} = ?/{s.D}'
    def tools(s):
        d, D = min(s.b, s.D), max(s.b, s.D); n, N = min(s.a, s.N), max(s.a, s.N)
        return [dict(k='fractionstrips', dens=[1, d, D], shade={str(d): n, str(D): N}), dict(k='fractionbar', den=s.b, shaded=s.a), dict(k='fractionlines', dens=[d, D], to=1, marks=[f'{n}/{d}'])]
    def how(s): o = '×' if s.up else '÷'; return [f'Look at the bottoms: {s.b} {o} [[{s.k}]] = {s.D}', f'Do the same to the top: {s.a} {o} {s.k} = [[{s.N}]]', f'Check: {s.e} = [[{s.r}]]']
    def say(s): return f'{s.b} {"times" if s.up else "divided by"} {s.k} is {s.D}. / I do the same to the top.'
    def cv(s):
        if s.up: return ([f'Make a strip with {s.b} equal parts. Color {s.a}.', f'Fold each part into {s.k}.', f'Count the parts now: {s.D}. Count the colored parts.'], [f'Draw a bar with {s.b} equal parts. Shade {s.a}.', f'Cut each part into {s.k}.', f'Count the shaded parts out of {s.D}.'])
        return ([f'Make a strip with {s.b} equal parts. Color {s.a}.', f'Put the parts in groups of {s.k}.', f'Count the groups: {s.D}. Count the colored groups.'], [f'Draw a bar with {s.b} equal parts. Shade {s.a}.', f'Circle groups of {s.k} parts.', f'Count the shaded groups out of {s.D}.'])
    def pair(s, y, second=True):
        """the 2 fractions, one under the other: the same length"""
        if s.ln: return line(y + 12, s.b, 1, [(s.a, BL, None)], lab=False) + (line(y + 46, s.D, 1, [(s.N, OR, None)]) + f'<path d="M{16 + 188 * s.a / s.b:.1f} {y + 18} v22" stroke="{RE}" stroke-width="2" stroke-dasharray="4 3"/>' if second else '')
        x = 10 + 200 * s.a / s.b
        return parts(10, y, 200, 26, s.b, bl(s.a)) + (parts(10, y + 34, 200, 26, s.D, og(s.N)) + f'<path d="M{x:.1f} {y - 4} v68" stroke="{RE}" stroke-width="2.4" stroke-dasharray="5 3"/>' if second else '')
    def bar(s, y=70, h=36): return line(y + 16, s.b, 1, [(s.a, BL, None)]) if s.ln else parts(10, y, 200, h, s.b, bl(s.a))
    def cards(s):
        o, a, b, D, k, N = '×' if s.up else '÷', s.a, s.b, s.D, s.k, s.N; w = 'times' if s.up else 'divided by'
        q = fr(60, 44, a, b, 28, BL, None, YE) + tx(110, 53, '=', 27) + fr(160, 44, '?', D, 28, '#111', None, YE)
        return ([('Look at the bottoms', f'{{y:{b}}} {o} {{r:{k}}} = {{y:{D}}}. ' + (f'Cut each part into {{r:{k}}}.' if s.up else f'Put the parts in groups of {{r:{k}}}.'), svg(150, q + arc(72, 148, 84, False, f'{o} {k}'))),
                 ('Do the same to the top', f'{{b:{a}}} {o} {{r:{k}}} = {{o:{N}}}. Same number, top <b>and</b> bottom.', svg(150, change(74, (0, a, b), (0, N, D), BL, LO))),
                 ('Check', f'{{b:{s.e}}} and {{o:{s.r}}} are the {{y:same {"point" if s.ln else "length"}}}. {{g:✓}}', svg(150, eq(30, [(0, a, b, BL), '=', (0, N, D, OR, YE, YE)], 25) + s.pair(78)))],
                f'{s.e} is <b>not</b> {S(s.wrong()[0])}. ' + ('Multiply, do not add.' if s.up else 'Divide, do not subtract.') if s.okw() else f'{s.e} is <b>not</b> {a}/{D}. Change the top too.', f'“{b} {w} {k} is {D}. {a} {w} {k} is {N}.”')
    def wrong(s): x = abs(s.D - s.b); return (0, s.a + x if s.up else s.a - x, s.D), (f'added {x} to the top and the bottom' if s.up else f'subtracted {x} from the top and the bottom'), ('Multiply, do not add.' if s.up else 'Divide, do not subtract.')
    def okw(s): v = s.wrong()[0]; return v[1] > 0 and v[1] != s.N


class EqvL(Eqv): ln = True; title = 'Find an equal fraction on a line'
class Eqv12(Eqv): mx = 16      # 23 different problems need a little more than twelfths
class EqvL12(EqvL): mx = 12


class Simp(Eqv):
    """a/b in its simplest form"""
    title = 'Simplify a fraction'; verb = 'Simplify'
    def set(s, a, b): super().set(a, b, b // gcd(a, b)); s.cnt = None
    @staticmethod
    def make(r, L): b = r.choice(L['d']); a = r.choice(L['a']); k = r.choice(L['k']); return a * k, b * k
    def neat(s): return s.b <= 24 and s.N > 1
    def ok(s): return s.a < s.b and s.k > 1 and s.b <= 60 and s.k != 11
    def ask(s): return f'Simplify {s.e}.'
    def how(s): return [f'Find the biggest number: [[{s.k}]] divides both', f'Divide both: {s.e} = [[{s.r}]]', 'Check: only [[1]] divides both now']
    def say(s): return f'{s.k} goes into {s.a} and {s.b}. / I divide the top and the bottom.'
    def cards(s):
        a, b, D, k, N = s.a, s.b, s.D, s.k, s.N
        f = lambda n: [i for i in range(1, n + 1) if n % i == 0]
        def row(n, y, c):
            L = f(n); st = 184 / len(L); return tx(8, y - 22, f'{n}:', 15, c, 'start') + ''.join((hl(18 + st * j, y - 16, st, 22) if v == k else '') + tx(18 + st * (j + .5), y, v, min(19, st * .7)) for j, v in enumerate(L))
        return ([('Find the biggest number', f'Which numbers divide {{b:{a}}} and {{o:{b}}}? The biggest in both is {{y:{k}}}.', svg(150, row(a, 50, BL) + row(b, 112, OR))),
                 ('Divide both', f'{{b:{a}}} ÷ {{r:{k}}} = {N} and {{o:{b}}} ÷ {{r:{k}}} = {D}.', svg(150, change(74, (0, a, b), (0, N, D), '#111', YE))),
                 ('Check', f'Only 1 divides {N} and {D} now, so {{y:{s.r}}} is the simplest form. {{g:✓}}', svg(150, eq(30, [(0, a, b, BL), '=', (0, N, D, OR, YE, YE)], 25) + s.pair(78)))],
                f'Do the same to the top and the bottom. {s.e} is <b>not</b> {N}/{b}.', f'“{k} goes into {a} and {b}. {s.e} is {s.r}.”')
    def wrong(s): return (0, s.N, s.b), 'divided only the top', 'Divide the bottom too.'
    def okw(s): return True


for c in ('Eqv', 'EqvL', 'Eqv12', 'EqvL12'):
    WP[c] = [('Sara colors <b:{a}/{b}> of a bar. Reem colors the same amount on a bar with <o:{D} parts>.', 'How many parts does Reem color?', 'parts'), ('Ali walks <b:{a}/{b}> of a path. The path has <o:{D} equal parts>.', 'How many parts does Ali walk?', 'parts'),
             ('Noor fills <b:{a}/{b}> of a tray. The tray has <o:{D} equal spaces>.', 'How many spaces does Noor fill?', 'spaces'), ('A pitcher is <b:{a}/{b}> full. It fills <o:{D} small cups> when it is full.', 'How many cups can it fill now?', 'cups'),
             ('Huda paints <b:{a}/{b}> of a wall. The wall has <o:{D} equal squares>.', 'How many squares does Huda paint?', 'squares'), ('Yusuf reads <b:{a}/{b}> of a book. The book has <o:{D} equal chapters>.', 'How many chapters does Yusuf read?', 'chapters'),
             ('Omar plants <b:{a}/{b}> of a garden. The garden has <o:{D} equal rows>.', 'How many rows does Omar plant?', 'rows'), ('Khalid runs <b:{a}/{b}> of a race. The race has <o:{D} equal laps>.', 'How many laps does Khalid run?', 'laps')]
WP['Simp'] = [('A class has <o:{b} students>. <b:{a} students> walk to school.', 'What fraction walks? Simplify.', 'of the class'), ('A box has <o:{b} pencils>. <b:{a} pencils> are red.', 'What fraction is red? Simplify.', 'of the pencils'),
              ('A book has <o:{b} pages>. Huda reads <b:{a} pages>.', 'What fraction does Huda read? Simplify.', 'of the book'), ('A farm has <o:{b} animals>. <b:{a} animals> are sheep.', 'What fraction is sheep? Simplify.', 'of the animals'),
              ('A shop has <o:{b} eggs>. It sells <b:{a} eggs>.', 'What fraction does it sell? Simplify.', 'of the eggs'), ('A trip is <o:{b} km> long. <b:{a} km> are by bus.', 'What fraction is by bus? Simplify.', 'of the trip'),
              ('Yusuf has <o:{b} stickers>. Yusuf gives away <b:{a} stickers>.', 'What fraction is given away? Simplify.', 'of the stickers'), ('A wall has <o:{b} tiles>. <b:{a} tiles> are blue.', 'What fraction is blue? Simplify.', 'of the tiles')]
WHY.update(Eqv='The amount is the same, so we find an equal fraction.', Simp='The part is on top. The whole is on the bottom.')
SAY.update(Eqv='The amount is the same. / I find an equal fraction.', Simp='The part is on top. / The whole is on the bottom.')


# ------------------------------------------------------------------ comparing. A mode says how the numbers are alike
def neq(x): return f'{x[1]}/{x[2]}'
def sg(a, b): return '<' if val(a) < val(b) else '>'
SMALL = lambda x: S(x)


def ready(L, mode):
    """the same numbers with the same bottom (rel) or the same top (num)"""
    if mode == 'rel': D = 1; [D := lcm(D, x[2]) for x in L]; return [to(x, D) for x in L]
    if mode == 'num': N = 1; [N := lcm(N, x[1]) for x in L]; return [(0, N, x[2] * N // x[1]) for x in L]
    return L


def label(y, x, c, z=17): return mx(24, y, *x, z, c)
def rows(L, y=20, h=26, gap=14, C=(BL, OR, GR), lit=(), rank=()):
    """the numbers as bars, one under the other"""
    W = max(-(-top(x) // x[2]) for x in L); o = ''; f = {BL: B5, OR: O5, GR: '#8CC98F'}
    for i, x in enumerate(L):
        yy = y + i * (h + gap); o += (hl(4, yy - 4, 40, h + 8) if i in lit else '') + label(yy + h / 2, x, C[i]) + wholes(yy, h, x[2], [f[C[i]]] * top(x), W, 48, 144 if rank else 162)
        if rank: o += f'<circle cx="207" cy="{yy + h / 2}" r="10" fill="{RE}"/>' + tx(207, yy + h / 2 + 5.5, rank[i], 15, '#fff')
    return o


def sign(a, b, y=60, z=36): return eq(y, [(*a, BL), sg(a, b).replace('<', '&lt;').replace('>', '&gt;'), (*b, OR)], z)


def how2(a, b, m):
    s = sg(a, b); A, B = ready([a, b], m); w = f'Write the sign: {S(a)} [[{s}]] {S(b)}'
    if m == 'same': return [f'Look at the bottoms: both are [[{PN[a[2]]}]]', f'Compare the tops: {a[1]} [[{s}]] {b[1]}', w]
    if m == 'top': return [f'Same tops: both are [[{a[1]}]]', f'Which parts are bigger? [[{PN[min(a[2], b[2])]}]]', w]
    if m == 'mix': return [f'Compare wholes: {a[0]} [[{sg(I(a[0]), I(b[0])) if a[0] != b[0] else "="}]] {b[0]}', (f'Compare parts: {neq(a)} [[{s}]] {neq(b)}' if a[0] == b[0] else 'Compare parts: [[not needed]]'), w]
    ch = [(x, y) for x, y in ((a, A), (b, B)) if x != y]; t = 'Same tops' if m == 'num' else 'Same parts'
    one = f'{t}: ' + (f'{S(ch[0][0])} = [[{S(ch[0][1])}]]' if len(ch) == 1 else f'[[{S(A)}]] and [[{S(B)}]]')
    return [one, f'Compare the tops: {top(A)} [[{s}]] {top(B)}' if m == 'rel' else f'Which parts are bigger? [[{PN.get(min(A[2], B[2]), str(min(A[2], B[2])) + "ths")}]]', w]


def tools(L):
    D = sorted({x[2] for x in L}); W = max(-(-top(x) // x[2]) for x in L); mk = [S(x) for x in L]; one = W == 1
    t = [dict(k='fractionlines', dens=D, to=W, marks=mk)]
    t += [dict(k='fractionstrips', dens=[1] + D, compare=mk)] if one else [dict(k='numberline', **{'from': 0}, to=W, den=max(D), marks=mk)] if len(D) == 1 else [dict(k='fractionstrips', dens=[1] + D, line=mk[0])]
    if any(x[0] for x in L) and len(L) == 2: return t + [dict(k='fractionstrips', dens=[1] + D, compare=mk)]      # Compare reads no mixed numbers
    return t + [dict(k='compare', a=mk[0], b=mk[1])] if len(L) == 2 else t + [dict(k='fractionbar', den=L[0][2], shaded=top(L[0]))]


SY = {'same': 'The parts are the same size. / I compare the tops.', 'top': 'The tops are the same. / Fewer parts means bigger parts.', 'rel': 'I make the bottoms the same. / Then I compare the tops.', 'num': 'I make the tops the same. / Fewer parts means bigger parts.', 'mix': 'I compare the wholes first. / Then I compare the parts.'}
def cv(L): n = ', '.join(S(x) for x in L[:-1]) + ' and ' + S(L[-1]); return ([f'Make {n} with strips. Use the same whole.', 'Put the strips side by side, starting at the same place.', 'Look for the longest strip.'], [f'Draw {len(L)} bars of the same length.', f'Shade {n}.', 'Look for the longest shaded part.'])
def summed(p, t, a, fin=''): p['sum'] = [t, a, fin]; return p


def comp(a, b, m, done=0):
    s = f'{S(a)} {sg(a, b)} {S(b)}'
    return summed(P(f'{S(a)} ___ {S(b)}', how2(a, b, m), s, tools([a, b]), (SY[m], f'{S(a)} is [{"less" if sg(a, b) == "<" else "greater"}] than {S(b)}.'), cv([a, b]), done=done, pic=step1([a, b], m)[2] if done else ''), f'Compare {S(a)} and {S(b)}.', s)


def order(L, m, up, done=0):
    A = ready(L, m); R = sorted(L, key=val, reverse=not up); RA = sorted(A, key=val, reverse=not up); j = lambda X: ', '.join(S(x) for x in X); a = j(R)
    if m == 'same': h = f'Look at the bottoms: all are [[{PN[L[0][2]]}]]'
    elif m == 'top': h = f'Same tops: all are [[{L[0][1]}]]'
    elif m == 'mix': h = f'Order the wholes: [[{", ".join(str(x[0]) for x in R)}]]'
    elif m == 'num': h = f'Same tops: [[{j(A)}]]'
    else: h = f'Same parts: [[{j(A)}]]'
    rk = sorted(L, key=val); h = [h, f'Number them: [[{", ".join(str(rk.index(x) + 1) for x in L)}]]']
    w = 'smallest' if up else 'greatest'
    return summed(P(f'Put in order, {w} first: ' + j(L), h + [f'Write them in order: [[{a}]]'], a, tools(L), (SY[m].replace('compare', 'order', 1) if m in ('same',) else SY[m], f'In order: [{a}].'), cv(L), q=True, done=done, pic=step1(L, m)[2] if done else ''), f'Order from {"smallest to greatest" if up else "greatest to smallest"}: {j(L)}.', a, f'In order: {a}.')


CW = [('{A} walks <b:{a} km>. {B} walks <o:{b} km>.', 'Who walks farther?', 1), ('{A} drinks <b:{a} L> of water. {B} drinks <o:{b} L>.', 'Who drinks more?', 1), ('{A} has <b:{a} kg> of dates. {B} has <o:{b} kg>.', 'Who has less?', 0),
      ('{A} reads for <b:{a} hours>. {B} reads for <o:{b} hours>.', 'Who reads longer?', 1), ('{A} jumps <b:{a} m>. {B} jumps <o:{b} m>.', 'Who jumps farther?', 1), ('{A} uses <b:{a} m> of rope. {B} uses <o:{b} m>.', 'Who uses less rope?', 0),
      ('{A} paints <b:{a} m> of a wall. {B} paints <o:{b} m>.', 'Who paints more?', 1), ('{A} runs <b:{a} km>. {B} runs <o:{b} km>.', 'Who runs a shorter way?', 0)]


def story(a, b, t, who, m, done=0):
    A, B = who; s, q, big = t; y = {S(a), S(b)}; x = (s + ' ').format(A=A, B=B, a=S(a), b=S(b)); import re
    for v in (a, b): x = re.sub(r'(?<!\d )(?<![\d/])' + S(v) + ' hours', S(v) + (' hour' if val(v) <= 1 else ' hours'), x)
    x = re.sub(r'<([bo]):([^>]*)>', r'{\1:\2}' if done else r'\2', x) + ('{y:' + q + '}' if done else q)
    w = A if (val(a) > val(b)) == bool(big) else B; c = f'{S(a)} {sg(a, b)} {S(b)}'
    return summed(P(x, ['Read and color: draw 2 bars', f'Compare: {S(a)} [[{sg(a, b)}]] {S(b)}', f'Answer the question: [[{w}]]'], f'{w}. {c}', tools([a, b]), (SY[m], f'{S(a)} is [{"less" if sg(a, b) == "<" else "greater"}] than {S(b)}. / The answer is [{w}].'), cv([a, b]), q=True, done=done, pic=svg(130, rows([a, b], 14, 32, 22)) if done else ''), f'Compare {S(a)} and {S(b)}.', c, f'The answer is {w}.')


def step1(L, m):
    """the first card: how the numbers are alike, or how to make them alike"""
    a, b = L[:2]; A = ready(L, m); n3 = len(L) > 2; h = 150; r = rows(L, 14, 30 if not n3 else 24, 26 if not n3 else 20)
    if m == 'same': return ('Look at the bottoms', f'The bottoms are {{y:the same}}: {PN[a[2]]}. All the parts are the same size.', svg(h, r))
    if m == 'top': return ('Same tops', f'The tops are {{y:the same}}. We have {{y:{a[1]} parts}} each time.', svg(h, r))
    if m == 'mix': return ('Compare wholes' if not n3 else 'Order the wholes', ('The wholes are {y:the same}. Go to the parts. If they are not the same, stop: more wholes is bigger.' if len({x[0] for x in L}) == 1 else 'More wholes is the bigger number.') if not n3 else 'Order the {y:wholes} first. Some wholes are the same.', svg(h, r))
    i = next(i for i in range(len(L)) if A[i] != L[i]); x, y = L[i], A[i]; c = (BL, OR, GR)[i]; lt = (LB, LO, '#D6ECD0')[i]
    if m == 'rel':
        if n3: return ('Same parts', f'Change all to {{y:{PN[y[2]]}}}. Multiply top <b>and</b> bottom.', svg(h, ''.join(eq(28 + 48 * j, [(*L[j], (BL, OR, GR)[j]), '=', (*A[j], '#111', None, YE)], 21) for j in range(3))))
        return ('Same parts', f'Change to {{y:{PN[y[2]]}}}. Multiply top <b>and</b> bottom by {{r:{y[2] // x[2]}}}.', svg(h, change(74, x, y, c, lt)))
    if n3: return ('Same tops', f'Make every top {{y:{y[1]}}}. Multiply top <b>and</b> bottom.', svg(h, ''.join(eq(28 + 48 * j, [(*L[j], (BL, OR, GR)[j]), '=', (*A[j], '#111', YE)], 21) for j in range(3))))
    return ('Same tops', f'Make the top {{y:{y[1]}}}. Multiply top <b>and</b> bottom by {{r:{y[1] // x[1]}}}.', svg(h, change(74, x, y, c, YE).replace(YE + '"/>', YE + '"/>', 1)))


def chart2(a, b, m):
    A, B = ready([a, b], m); s = sg(a, b); lo, hi = (a, b) if s == '<' else (b, a); less = 'less' if s == '<' else 'greater'; ta, tb = top(A), top(B)
    if m in ('same', 'rel'): c2 = ('Compare the tops', f'{{b:{ta} part{"s" * (ta > 1)}}} is {less} than {{o:{tb} part{"s" * (tb > 1)}}}.', svg(150, rows([A, B], 24, 36, 26)))
    elif m == 'mix': c2 = ('Compare parts', (f'{{b:{neq(a)}}} is {less} than {{o:{neq(b)}}}.' if a[0] == b[0] else f'{{b:{a[0]}}} and {{o:{b[0]}}} are not the same, so we stop.'), svg(150, eq(75, [(0, a[1], a[2], BL, LB), s.replace('<', '&lt;').replace('>', '&gt;'), (0, b[1], b[2], OR, LO)], 36)))
    else: k = min(A[2], B[2]); c2 = ('Which parts are bigger?', f'{{y:{PN.get(k, str(k) + "ths")}}} are bigger. Fewer parts means bigger parts.'.replace('{y:' + PN.get(k, 'x'), '{y:' + PN.get(k, 'x').capitalize()), svg(150, rows([A, B], 24, 36, 26, lit=(0 if A[2] == k else 1,))))
    c3 = ('Write the sign', f'The open side goes to the {{y:bigger}} number: {S(hi)}. {{g:✓}}', svg(150, sign(a, b, 74, 40)))
    bad = {'same': 'The bottoms are the same, so do not compare them. Compare the <b>tops</b>.', 'top': f'{max(a[2], b[2])} is more than {min(a[2], b[2])}, but {PN[max(a[2], b[2])]} are <b>smaller</b> parts.', 'rel': f'Do not compare {a[1]} and {b[1]} yet. The parts are not the same size.', 'num': f'Do not compare {a[2]} and {b[2]} yet. The tops are not the same.', 'mix': 'Do not start with the parts. Look at the wholes first.'}[m]
    return chart({'same': 'Same bottoms', 'top': 'Same tops', 'rel': 'Compare 2 fractions', 'num': 'Make the tops the same', 'mix': 'Compare mixed numbers'}[m], f'{S(a)} and {S(b)}', [step1([a, b], m), c2, c3], bad, f'“{S(a)} is {less} than {S(b)}.”')


def chart3(L, m, up):
    A = ready(L, m); R = sorted(L, key=val); rk = [R.index(x) + 1 for x in L]
    if m in ('top', 'num'): t2 = 'Fewer parts means bigger parts. Write {r:1} on the smallest.'
    else: t2 = 'Write {r:1} on the smallest, {r:2} on the next and {r:3} on the greatest.'
    it = []; C = {S(x): c for x, c in zip(L, (BL, OR, GR))}
    for x in (R if up else R[::-1]): it += [(*x, C[S(x)]), ',']
    W = max(-(-top(x) // x[2]) for x in L)
    c3 = ('Write them in order', f'{"Smallest" if up else "Greatest"} first: ' + ', '.join(f'{{y:{S(x)}}}' for x in (R if up else R[::-1])) + '. {g:✓}', svg(150, eq(52, it[:-1], 30) + ''.join(f'<circle cx="{16 + 188 * float(val(x)) / W:.1f}" cy="116" r="6" fill="{C[S(x)]}"/>' for x in L) + line(116, 1, W, [])))
    c3 = (c3[0], c3[1], c3[2].replace('</svg>', ''.join(f'<circle cx="{16 + 188 * float(val(x)) / W:.1f}" cy="116" r="6" fill="{C[S(x)]}"/>' for x in L) + '</svg>'))
    return chart('Put 3 numbers in order', ', '.join(S(x) for x in L), [step1(L, m), ('Number them', t2, svg(150, rows(A if m != 'mix' else L, 12, 30, 18, rank=rk))), c3], f'Read the question. Is it {{y:smallest}} first or {{y:greatest}} first?', f'“In order: ' + ', '.join(S(x) for x in (R if up else R[::-1])) + '.”')


def chartW(a, b, t, who, m):
    x = story(a, b, t, who, m, 1); A = ready([a, b], m); w = x['how'][2].split('[[')[1][:-2]; big = t[2]; s = sg(a, b)
    L = [eq(40, [(*a, BL), s.replace('<', '&lt;').replace('>', '&gt;'), (*b, OR)], 32)]
    if m in ('rel', 'num'): L = [eq(36, [(*A[0], BL), s.replace('<', '&lt;').replace('>', '&gt;'), (*A[1], OR)], 25), eq(100, [(*a, BL), s.replace('<', '&lt;').replace('>', '&gt;'), (*b, OR)], 29)]
    return chart('Solve a word problem', x['prompt'], [('Read and color', 'Color the {b:first number} and the {o:second number}. Draw 2 bars.', svg(130, rows([a, b], 14, 32, 22))),
                 ('Compare', {'same': 'The parts are the same. Compare the tops.', 'top': 'The tops are the same. Fewer parts means bigger parts.', 'rel': 'Make the bottoms the same. Then compare.', 'num': 'Make the tops the same. Then compare.', 'mix': 'Compare the wholes first, then the parts.'}[m], svg(136, ''.join(L))),
                 ('Answer the question', f'The question asks for {{y:{"the bigger number" if big else "the smaller number"}}}. {{g:✓}}', svg(130, hl(110 - len(w) * 10 - 10, 40, len(w) * 20 + 20, 44) + tx(110, 72, w, 32)))],
                 f'Do not write only a number. The question asks <b>who</b>.', f'“{S(a)} is {"less" if s == "<" else "greater"} than {S(b)}. The answer is {w}.”')


SM = [3, 4, 5, 6, 7, 8, 9, 10]
CMP = {
    'g3-compare-and-order-non-unit-fractions': dict(modes=['same', 'top'], d=SM),
    'g3-compare-and-order-mixed-numbers': dict(modes=['mix'], d=SM),
    'g4-compare-fractions-less-than-1': dict(modes=['rel'], d=[2, 3, 4, 5, 6, 8, 9, 10, 12]),
    'g4-order-fractions-less-than-1': dict(modes=['rel'], d=[2, 3, 4, 5, 6, 8, 9, 10, 12]),
    'g4-compare-and-order-fractions-greater-than-1': dict(modes=['rel'], d=[2, 3, 4, 5, 6, 8, 10], over=1),
    'g5-compare-and-order-denominator': dict(modes=['rel'], d=[2, 3, 4, 5, 6, 8, 9, 10, 12], any=1),
    'g5-compare-and-order-numerator': dict(modes=['top', 'num'], d=[3, 4, 5, 6, 7, 8, 9, 10, 12]),
}


def group(r, m, L, k):
    """k numbers alike in the way of the mode"""
    f = lambda d, lo=1: (0, r.randrange(max(lo, 1), d), d)
    if m == 'same': d = r.choice([x for x in L['d'] if x > k + 1]); return [(0, n, d) for n in r.sample(range(1, d), k)]
    if m == 'top': ds = r.sample(L['d'], k); n = r.randrange(2, max(3, min(ds))); return [(0, n, d) for d in ds]
    if m == 'mix':
        d = r.choice(L['d']); w = r.randrange(1, 4); ws = [w] * k if k == 2 and r.random() < .6 else [w] * (k - 1) + [w + r.choice((-1, 1))]; r.shuffle(ws)
        return [(x, r.randrange(1, d), d) for x in ws]
    if m == 'num':
        ds = r.sample(L['d'], k); return [f(d, 2) for d in ds]
    ds = r.sample(L['d'], k) if k == 2 or L.get('any') or r.random() < .7 else (lambda x: [x[0], x[1], x[1]])(r.sample(L['d'], 2))
    return [(0, r.randrange(d + 1, 2 * d), d) if L.get('over') else f(d) for d in ds]


def fits(X, m, L):
    if len({val(x) for x in X}) < len(X) or any(x[1] and gcd(x[1], x[2]) > 1 and m not in ('same', 'mix', 'top') for x in X) or len({S(x) for x in X}) < len(X): return False
    if m == 'mix' and min(x[0] for x in X) < 1: return False
    if m == 'rel':
        D = ready(X, m)[0][2]; mx_ = max(x[2] for x in X)
        return D <= (24 if L.get('any') else 12) and len({x[2] for x in X}) > 1 and (D == mx_ or bool(L.get('any'))) and D in PN and len({x[1] for x in X}) > (1 if len(X) < 3 else 1)
    if m == 'num': A = ready(X, m); return len({x[1] for x in X}) == 2 and A[0][1] == max(x[1] for x in X) and max(x[2] for x in A) <= 24 and len({x[2] for x in A}) == len(X)
    return True


def lesson(slug, L, info):
    r = random.Random(slug); seen = set(); M = L['modes']
    def nx(m, k=2, f=lambda X: True):
        for i in range(200000):
            X = group(r, m, L, k); t = tuple(sorted(S(x) for x in X))
            if not fits(X, m, L) or t in seen or not f(X) or (i < 5000 and any(S(x) in used and used[S(x)] > 1 for x in X)): continue
            seen.add(t)
            for x in X: used[S(x)] = used.get(S(x), 0) + 1
            return X
        raise SystemExit(f'no numbers for {slug} {m} {k}')
    used = {}; clear = lambda X: abs(val(X[0]) - val(X[1])) > F(1, 12) and ready(X, M[-1])[0][2] <= 15
    one = lambda X: sum(x != y for x, y in zip(X, ready(X, M[-1]))) == 1 if M[-1] in ('rel', 'num') else True
    ty = []; sgn = {'n': 0}
    def turn(X): sgn['n'] += 1; X = sorted(X, key=val); return X if r.random() < .5 else X[::-1]
    for m in M:
        c = turn(nx(m, 2, lambda X: clear(X) and (m not in ('rel', 'num') or sum(x != y for x, y in zip(X, ready(X, m))) == 1) and (m != 'mix' or X[0][0] == X[1][0] < 3 and X[0][2] < 7)))
        ty.append(dict(name={'same': 'Same bottoms', 'top': 'Same tops', 'rel': 'Compare 2 fractions', 'num': 'Make the tops the same', 'mix': 'Compare mixed numbers'}[m], chart=chart2(*c, m), finish=[comp(*turn(nx(m, 2, clear)), m, 1 - i) for i in range(2)], own=[comp(*turn(nx(m)), m) for _ in range(4)]))
    m = M[-1]; ups = [True, False, True, False, True, False]
    mo = lambda i: M[i % len(M)]; fm = lambda i: m if 'same' in M else mo(i)      # the steps go with the chart
    def sh(X): X = X[:]; r.shuffle(X); return X if X != sorted(X, key=val) and X != sorted(X, key=val, reverse=True) else sh(X)
    wide = lambda X: min(abs(val(p) - val(q)) for p in X for q in X if p != q) >= F(1, 12)
    ty.append(dict(name='Put 3 numbers in order', chart=chart3(sh(nx(m, 3, wide)), m, True), finish=[order(sh(nx(fm(i), 3, wide)), fm(i), ups[i], 1 - i) for i in range(2)], own=[order(sh(nx(mo(i), 3)), mo(i), ups[i]) for i in range(2, 6)]))
    st = CW[:]; r.shuffle(st); who = [w for w in WHO]; r.shuffle(who); pr = lambda: (who.pop(), who.pop()) if len(who) > 1 else (who.extend(WHO), r.shuffle(who), (who.pop(), who.pop()))[2]
    if len(M) == 1:
        ty.append(dict(name='Solve a word problem', chart=chartW(*nx(m, 2, clear), st.pop(), pr(), m), finish=[story(*nx(m, 2, clear), st.pop(), pr(), m, 1 - i) for i in range(2)], own=[story(*nx(m), st.pop(), pr(), m) for _ in range(4)]))
    return dict(grade=slug[1], cls='g' + slug[1], std=info['ccss'].replace(', ', ' · '), title=info['title'], types=ty, exit=[comp(*nx(m), m), story(*nx(m), st.pop(), pr(), m) if len(M) == 1 else order(sh(nx(M[0], 3)), M[0], True)])


EQV = {
    'g3-equivalent-fraction-families': (Eqv12, dict(way='up', a=range(1, 6), d=[2, 3, 4, 5, 6], k=range(2, 7))),
    'g3-equivalent-fractions-on-a-number-line': (EqvL12, dict(way='both', a=range(1, 6), d=[2, 3, 4, 5, 6], k=range(2, 6))),
    'g4-find-fractions-equivalent-to-a-unit-fraction': (Eqv, dict(way='both', a=[1], d=[2, 3, 4, 5, 6, 7, 8, 9, 10], k=range(2, 7))),
    'g4-find-fractions-equivalent-to-a-non-unit-fraction': (Eqv, dict(way='up', a=range(2, 8), d=[3, 4, 5, 6, 7, 8, 9, 10], k=range(2, 7))),
    'g4-recognise-equivalent-fractions': (Eqv, dict(way='both', a=range(1, 8), d=[2, 3, 4, 5, 6, 7, 8, 9, 10], k=range(2, 7))),
    'g5-equivalent-fractions-on-a-number-line': (EqvL12, dict(way='both', a=range(1, 6), d=[2, 3, 4, 5, 6], k=range(2, 7))),
    'g5-equivalent-fractions-and-simplifying': (Simp, dict(a=range(1, 10), d=[2, 3, 4, 5, 6, 7, 8, 9, 10], k=range(2, 13))),
}


def lessons():
    from benchmark import TYPES          # compare with 1/2 and with 1 (Tim, 23 Dec: both added to this lesson)
    I_ = index(); o = {s: fracmul.lesson(s, C, L, I_[s]) for s, (C, L) in EQV.items()}
    o.update({s: lesson(s, L, I_[s]) for s, L in CMP.items()}); o['g4-compare-fractions-less-than-1']['types'] += TYPES; return o


# ------------------------------------------------------------------ the skill pages (skill.py): new problems for each type
def skill_more():
    from benchmark import halfq, oneq
    return {'g4-compare-fractions-less-than-1': [[], [], [], [halfq(a, b) for a, b in (((1, 4), (4, 6)), ((5, 8), (2, 5)), ((3, 8), (6, 12)), ((7, 10), (4, 9)), ((5, 10), (3, 5)), ((2, 8), (4, 5)), ((8, 12), (3, 6)), ((1, 3), (6, 8)))],
                                                 [oneq(a, b) for a, b in (((2, 3), (3, 4)), ((7, 8), (5, 6)), ((9, 10), (4, 5)), ((8, 10), (5, 6)), ((4, 5), (11, 12)), ((6, 8), (4, 5)), ((8, 9), (9, 10)), ((3, 5), (6, 8)))]]}
