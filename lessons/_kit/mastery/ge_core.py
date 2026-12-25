"""Mastery Practice, Grade 1: the pictures, the lesson builder and the word problems that ge_ops, ge_num, ge_groups and ge_more share.
(No lessons here.) A kind of problem = a class with its text, steps, tools, pictures, cards and usual mistake; decops.K shows how."""
import random, re
from draw import *
from content import P, M
from column import WHO, index
from decimals import summed, vs, chartR
import decops
from decops import K, W, hops, lines, rect, two_bar, equal_bar, fig, chR, chA, qr, un
def top(x1, x2, y, t, **k): return decops.top(x1, x2, y, str(t), **k)

HU = dict(k='hundred', start=1, end=100)
def bar(**k): return dict(k='barmodel', **k)
def pw(w, p, a): return dict(k='partwhole', whole=w, parts=p, answer=a)
def b10(a, b=None, op='+'): return dict(k='base10', a=a, **(dict(b=b, op=op) if b else {}))
def eg(g, e, **k): return dict(k='equalgroups', groups=g, each=e, **k)
def nl(pts, lo=None, hi=None, step=1):
    """a number line with jumps through the points pts"""
    lo = min(pts) // 10 * 10 if lo is None else lo; hi = -(-max(pts) // 10) * 10 if hi is None else hi
    return dict(k='numberline', **{'from': lo}, to=max(hi, lo + 10), step=step, jumps=[[a, b, ('+' if b > a else M) + str(abs(b - a))] for a, b in zip(pts, pts[1:])])
def col(op, a, b): return dict(k='column', op=op, a=str(a), b=str(b), mode='steps')
def s_(n, w): return f'{n} {w}' + ('' if n == 1 else 's')
ON = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TN = '_ ten twenty thirty forty fifty sixty seventy eighty ninety'.split()
def wd(n):
    if n >= 100: return 'one hundred' + (' ' + wd(n - 100) if n > 100 else '')
    return ON[n] if n < 20 else TN[n // 10] + ('-' + ON[n % 10] if n % 10 else '')


# ------------------------------------------------------------------ pictures
def blocks(y, G, h=70, gap=16, lab=True, W=214):
    """tens rods and ones: G = [(tens, ones, color, how many tens are crossed, how many ones are crossed, label)]"""
    q = h / 10; k = lambda t, o: t * (q + 3) + (4 if t and o else 0) + -(-o // 5) * (q + 2)
    G = [(*g, *(0, 0, None)[len(g) - 3:]) for g in G]; tot = sum(k(*g[:2]) for g in G) + gap * (len(G) - 1); x = 110 - tot / 2; o = ''
    assert tot <= W, (G, tot)
    for t, n, c, ct, cn, l in G:
        x0 = x
        for i in range(t):
            o += f'<rect x="{x:.1f}" y="{y}" width="{q:.1f}" height="{h}" fill="{c}" stroke="#222" stroke-width="1.2"/>' + ''.join(f'<path d="M{x:.1f} {y + q * j:.1f}h{q:.1f}" stroke="#222" stroke-width=".7"/>' for j in range(1, 10))
            if i >= t - ct: o += f'<path d="M{x - 2:.1f} {y + h - 6}L{x + q + 2:.1f} {y + 6}" stroke="{RE}" stroke-width="2.6"/>'
            x += q + 3
        if t and n: x += 4
        for i in range(n):
            X, Y = x + i // 5 * (q + 2), y + h - q - i % 5 * (q + 2)
            o += f'<rect x="{X:.1f}" y="{Y:.1f}" width="{q:.1f}" height="{q:.1f}" fill="{c}" stroke="#222" stroke-width="1.2"/>' + (f'<path d="M{X - 1:.1f} {Y + q + 1:.1f}L{X + q + 1:.1f} {Y - 1:.1f}" stroke="{RE}" stroke-width="2.4"/>' if i >= n - cn else '')
        x += -(-n // 5) * (q + 2)
        if lab: o += tx(round((x0 + x) / 2, 1), y + h + 23, l if l is not None else t * 10 + n, 19, BL if c == B5 else OR if c == O5 else '#111')
        x += gap
    return o
def groups(k, n, y=8, H=100, c=B5, lit=None, num=False):
    """k rings with n dots in each (a number in the ring when there are too many dots)"""
    R = 1 if k <= 4 else 2; C = -(-k // R); cw = 212 / C; rh = H / R; r = min(cw / 2 - 3, rh / 2 - 3, 40); o = ''
    for i in range(k):
        q = i // C; m = min(C, k - q * C); cx = 110 + (i % C - (m - 1) / 2) * cw; cy = y + rh * (q + .5)
        o += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{YE if lit == i else "#fff"}" stroke="#222" stroke-width="1.8"/>'
        if not n: continue
        if num or n > 6 or n * 4 > r * 2: o += tx(round(cx, 1), round(cy + r * .3, 1), n, round(min(r * .85, 26), 1), BL); continue
        L = {1: '4', 2: '35', 3: '168', 4: '0268', 5: '02468', 6: '035268'}[n]; d = r * .42
        for z in L: z = int(z); o += f'<circle cx="{cx + (z % 3 - 1) * d:.1f}" cy="{cy + (z // 3 - 1) * d:.1f}" r="{max(2.6, r * .17):.1f}" fill="{c}" stroke="#222" stroke-width="1"/>'
    return o
def array(k, n, y=6, H=100, c=B5):
    """k rows of n dots"""
    q = min(H / k, 200 / n, 24); x = 110 - q * n / 2; Y = y + (H - q * k) / 2; return ''.join(f'<circle cx="{x + q * (j + .5):.1f}" cy="{Y + q * (i + .5):.1f}" r="{q * .38:.1f}" fill="{c}" stroke="#222" stroke-width="1"/>' for i in range(k) for j in range(n))
def track(v, y=40, lit=(), q=(), per=5, h=36, blue=()):
    """numbers in boxes; lit = yellow boxes, q = boxes with ? """
    R = -(-len(v) // per); w = min(42, 212 / per); o = ''
    for i, t in enumerate(v):
        m = min(per, len(v) - i // per * per); x = 110 - w * m / 2 + i % per * w; Y = y + i // per * (h + 8)
        t = '?' if i in q else str(t); o += rect(x, w, Y, h, YE if i in lit or i in q else LB if i in blue else '#fff', t, '#111', min(20, w / max(2, len(t)) / .6))
    return o
def tens2(n, y=30, lit=None, mark=True, s=0):
    """a number line from ten to ten with n on it"""
    a = n // 10 * 10; X = lambda v: 20 + 18 * (v - a); o = f'<path d="M10 {y}H210" stroke="#222" stroke-width="2.2"/>' + ''.join(f'<path d="M{X(a + i)} {y - (9 if i in (0, 10) else 7 if i == 5 else 5)}v{18 if i in (0, 10) else 14 if i == 5 else 10}" stroke="#222" stroke-width="{2.4 if i in (0, 10) else 1.5}"/>' for i in range(11))
    for v in (a, a + 10): o += (hl(X(v) - 17, y + 12, 34, 24) if v == lit else '') + tx(X(v), y + 31, v, 19)
    return o + (f'<circle cx="{X(n)}" cy="{y}" r="6" fill="{BL}"/>' + tx(X(n), y - 16, n, 19, BL) if mark else '')
def tline(lit=(), q=(), y=60, lo=0, hi=100, mark=None):
    """a number line that counts by tens"""
    k = (hi - lo) // 10; X = lambda v: 14 + 192 * (v - lo) / (hi - lo); z = 14 if k > 7 else 17; o = f'<path d="M6 {y}H214" stroke="#222" stroke-width="2.2"/>'
    for v in range(lo, hi + 1, 10): o += f'<path d="M{X(v):.1f} {y - 7}v14" stroke="#222" stroke-width="2"/>' + (hl(X(v) - (13 if k < 8 else 9.5), y + 11, 26 if k < 8 else 19, 21) if v in lit or v in q else '') + tx(round(X(v), 1), y + 27, '?' if v in q else v, z if v < 100 else min(z, 12.5))
    return o + (f'<circle cx="{X(mark):.1f}" cy="{y}" r="6" fill="{BL}"/>' + tx(round(X(mark), 1), y - 16, mark, 19, BL) if mark is not None else '')
def coin(x, y, v, r=17, c='#E9D9A6'): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="#7A6420" stroke-width="1.8"/>' + tx(round(x, 1), y + r * .3, v, round(r * .8, 1)) if v else ''
def coins(L, y=40, r=17): k = len(L); w = min(2 * r + 6, 212 / k); return ''.join(coin(110 + (i - (k - 1) / 2) * w, y, v, r) for i, v in enumerate(L))
def big(t, y=70, z=30, c='#111', lit=False): return lines((t, c, 1) if lit else (t, c), z=z, y=y)
def colm(op, a, b, show=0, ex=False):
    """the column method for 2-digit numbers: show = how many places are done"""
    r = a + b if op == '+' else a - b; s = f'{r:>2}'; R = [str(a), f'{b:>2}', (' ' * (2 - show) + s[2 - show:]) if show else '  ']; tt = {1: '1'} if op == '+' and ex and show else {}
    o = cols(R, op if op == '+' else M, names='TO', x=76, under=tt, lit=(2 - show,) if show else ())
    if op == '-' and ex: o += f'<path d="M84 49L102 27" stroke="{RE}" stroke-width="2.4"/>' + tx(66, 44, a // 10 - 1, 19, RE) + tx(158, 44, f'{a % 10 + 10}', 19, RE) + f'<path d="M118 49L136 27" stroke="{RE}" stroke-width="2.4"/>'
    return o


# ------------------------------------------------------------------ one problem, and "Is it right?" when the sentence has no = sign
def sa(s, p):
    """s.sa = the answer of the bare sum s.sq(), when it is not the answer of the problem"""
    if hasattr(s, 'sa') and p.get('sum'): p['sum'] = [p['sum'][0], s.sa, p['sum'][2]]
    return p
def prob(s, done=0, pic=False):
    p = sa(s, decops.prob(s, done))
    if pic: p['pic'] = svg(130, s.work1() if hasattr(s, 'work1') else s.cards()[0][0][2])          # step 1 is done, so its picture is there, the same as on the chart
    return p
def right(s, who, ok, done=0):
    """s.claim(who, v) = its own words; s.solve = its own Solve line; s.verd = its own true sentence (default "The number is ...")"""
    if s.fin().endswith(f'= {s.a}') and not hasattr(s, 'claim'): p = decops.right(s, who, ok, done); p['how'][0] = p['how'][0].replace('Solve: ', 'Solve it yourself: ', 1); return p
    w, why = s.wrong(); y = 'My answer is the same.' if ok else f'{who} {why}.'; f = lambda v: s.fill(v); v = s.a if ok else w; V = getattr(s, 'verd', f'The number is {s.a}.')
    q = s.claim(who, v) if hasattr(s, 'claim') else f'{s.fill("___")}. {who} says the missing number is {v}.' if s.blank else f'{who} says {f(v)}.'
    e = f'{who} is {"right" if ok else "not right"}.'
    p = P(f'{q} Is {who} right?', [f'Solve it yourself: {getattr(s, "solve", None) or f("[[" + s.a + "]]")}', 'Compare: [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{y}]]'], f'{"Yes" if ok else "No"}. {V} {y}',
          [c for c in s.tools() if ok or c['k'] != getattr(s, 'rt_skip', '')], (s.swhy, f'{V} / {who} is [{"right" if ok else "not right"}].'), s.cv(), q=True, done=done)
    return fig(sa(s, summed(p, s.sq(), s.a, (f'{"Yes" if ok else "No"}. {V} {e}' if hasattr(s, 'verd') else f'The number is {s.a}. {e}' if hasattr(s, 'claim') else f'So {f(s.a)}. {e}'))), *s.figs())


class G(K):
    """the usual parts of a Grade 1 kind; s.e = the sum without its answer"""
    fix = 'Use the steps.'; blank = False
    def lv(s): return 0
    def fill(s, v): return s.fin().replace(s.a, v)


# ------------------------------------------------------------------ word problems
class Wd(W):
    """W with Grade 1 tools; 3 groups of 4 is 3 × 4"""
    def __init__(s, a, b, o, t):
        W.__init__(s, a, b, o, t)
        if o == '×': s.e = f'{b} × {qr(s.A, s.u)}'
    def sq(s): return f'{int(s.B)} × {int(s.A)} = ?' if s.o == '×' else W.sq(s)
    def lv(s): return 0
    def how(s): return ['Read and color.', f'{s.N}: {s.e} = [[{qr(s.r, s.u)}]]', f'Write the unit: [[{s.a}]]']
    def tools(s):
        A, B, r = int(s.A), int(s.B), int(s.r); o = s.o
        if o in '+-':
            t = [bar(mode='partwhole', whole='?', parts=[A, B], answer=r) if o == '+' else bar(mode='partwhole', whole=A, parts=[B, '?'], answer=r)]
            t += [col(o, A, B)] if B > 9 and A > 9 and A <= 100 and (A % 10 or B % 10) else []
            if A == 100: return t[:1] + [nl([A, r], 0, 100, 10 if B % 10 == 0 else 5 if B % 5 == 0 else 1), pw(A, [B, '?'], r)]
            return t + [b10(A, B, o) if A > 20 or B > 10 else nl([A, r], 0, 20)] + ([nl([A, r])] if len(t) < 2 and A > 20 else [pw('?', [A, B], r) if o == '+' else pw(A, [B, '?'], r)] if A <= 20 else [])
        if o == '×': return [eg(B, A), bar(mode='equal', groups=B, each=A, total='?', answer=r), dict(k='array', rows=B, cols=A)]
        return [bar(mode='share', total=A, groups=B, each='?', answer=r), eg(B, '?', total=A, answer=r), dict(k='sharemat', total=A, groups=B)]
class Wc(Wd):
    """equal groups, counted by 2s, 3s, 5s or 10s (no × sign yet)"""
    def __init__(s, a, b, t): Wd.__init__(s, a, b, '×', t); s.e = f'{b} groups of {a}'; s.c = f'Count by {a}s'
    def how(s): return ['Read and color.', f'{s.c}, {int(s.B)} times: [[{int(s.r)}]]', f'Write the unit: [[{s.a}]]']
    def why(s): return f'There are {int(s.B)} equal groups of {int(s.A)}. / So I count by {int(s.A)}s.'
    def cv(s): a, b = int(s.A), int(s.B); return ([f'Make {b} equal groups of {a}.', f'Touch each group. Count by {a}s.', 'Say the last number.'], [f'Draw {b} rings.', f'Draw {a} dots in each ring.', f'Count by {a}s. Write each number.'])
    def tools(s): a, b, r = int(s.A), int(s.B), int(s.r); return [eg(b, a), dict(k='countingstick', step=a, **{'from': 0}), dict(k='array', rows=b, cols=a)][:: 2 if b > 10 else 1]
    def chart(s, name):
        a, b = int(s.A), int(s.B); t = f'There are {{o:{b} groups}}, so say {b} numbers: {", ".join(str(a * i) for i in range(1, b))}, {{y:{int(s.r)}}}.'
        return re.sub(r'(</i>)Multiply(</h4><p>).*?(</p>)', lambda m: m[1] + s.c + m[2] + T(t) + m[3], Wd.chart(s, name), count=1)
class Wg(Wd):
    """how many groups: a in groups of b"""
    def __init__(s, a, b, t): Wd.__init__(s, a, b, '÷', t)
    def tools(s): A, B, r = int(s.A), int(s.B), int(s.r); return [bar(mode='group', total=A, each=B, groups='?', answer=r), eg('?', B, total=A, answer=r), dict(k='sharemat', mode='group', total=A, each=B)]
    def why(s): return f'I make equal groups of {int(s.B)}. / I count the groups, so I divide.'
    def cv(s): B = int(s.B); return ([f'Take {int(s.A)} counters.', f'Make groups of {B}.', 'Count the groups.'], [f'Draw {B} dots in a ring.', f'Draw more rings of {B}. Stop at {int(s.A)} dots.', 'Count the rings.'])
    def bar(s, y=54, q=True):
        r, B = int(s.r), int(s.B); c = min(200 / r, 66); L = c * r
        if q: return rect(10, 46, y, 38, LO, B, OR) + rect(56, 154, y, 38, YE, 'How many parts?', '#111', 15) + top(10, 210, y - 6, int(s.A))
        return ''.join(rect(110 - L / 2 + i * c, c, y, 38, LO, B if c > 17 or not i else '', OR, min(19, c / len(str(B)) * 1.5)) for i in range(r)) + top(110 - L / 2, 110 + L / 2, y - 6, int(s.A)) + tx(110, y + 60, f'{r} parts', 17, '#111')
    def chart(s, name):
        A, B, R = int(s.A), int(s.B), s.a
        return chart(name, s.words(True), [('Read and color', f'Color the {{b:whole}} and {{o:how many in each group}}. Draw 1 part.', svg(130, s.bar())), (s.N, f'Make groups of {{o:{B}}} until you have {{b:{A}}}. Count the {{y:groups}}.', svg(130, s.bar(q=False))), ('Write the unit', f'Look at the question again. The answer is {{y:{R}}}. {{g:✓}}', svg(130, lines((s.e, '#111'), (f'= {R}', '#111', 1), z=26, y=50, g=50)))], f'Do not stop at the number. Write the unit: {R}.', f'“{A} is {int(s.r)} groups of {B}. The answer is {R}.”')
def word(s, done=0):
    p = decops.word(s, done)
    if done: p['pic'] = svg(130, s.bar())          # "Read and color" is done, so the bar of the chart is there
    return p

class W2(G):
    """two steps with + and −: a o1 b, then o2 c. t = (story, question, unit); {{a}} {{b}} {{c}}"""
    q = True; name = 'Solve in 2 steps'
    def __init__(s, a, o1, b, o2, c, t):
        s.A, s.B, s.C, s.o1, s.o2, s.t = a, b, c, o1, o2, t; f = lambda x, o, y: x + y if o == '+' else x - y; s.m = f(a, o1, b); s.r = f(s.m, o2, c); s.u = t[2]; s.a = un(s.r, s.u); S = lambda o: '+' if o == '+' else M
        s.e1 = f'{a} {S(o1)} {b}'; s.e2 = f'{s.m} {S(o2)} {c}'
    def ok(s): return s.m > 0 and s.r > 0 and len({s.A, s.B, s.C, s.m, s.r}) == 5 and s.m <= 100
    def key(s): return s.A, s.B, s.C
    def words(s, c):
        g = dict(a=('b', s.A), b=('o', s.B), c=('r', s.C)); f = lambda x: re.sub(r'(QR )?\{([abc])\}( (?:dh|kg|cm|mL|m|L|g)\b)?', lambda m: (lambda v: '{' + g[m[2]][0] + ':' + v + '}' if c else v)((m[1] or '') + str(g[m[2]][1]) + (m[3] or '')), x)
        return f(s.t[0]) + ' ' + ('{y:' + s.t[1] + '}' if c else s.t[1])
    def how(s): return ['Read and color.', f'Do step 1: {s.e1} = [[{s.m}]]', f'Do step 2: {s.e2} = [[{s.a}]]']
    def tools(s):
        L = [s.A, s.m, s.r]; t = [bar(mode='partwhole', whole='?', parts=[s.m, s.C], answer=s.r) if s.o2 == '+' else bar(mode='partwhole', whole=s.m, parts=[s.C, '?'], answer=s.r)]
        return t + ([col(s.o2, s.m, s.C)] if s.m > 9 and s.C > 9 and (s.m % 10 or s.C % 10) else [pw('?', [s.m, s.C], s.r) if s.o2 == '+' else pw(s.m, [s.C, '?'], s.r)]) + [nl([s.m, s.r], None if s.m > 20 else 0, None if s.m > 20 else max(20, s.r))]
    def cv(s): w = lambda o, v: f'{"Add" if o == "+" else "Take away"} {v}.'; return ([f'Make {s.A}.', w(s.o1, s.B), w(s.o2, s.C)], [f'Draw a number line. Start at {s.A}.', f'Jump {"on" if s.o1 == "+" else "back"} {s.B} to {s.m}.', f'Jump {"on" if s.o2 == "+" else "back"} {s.C} to {s.r}.'])
    def road(s, j, y=66):
        """an open number line: the jumps in the order of the story"""
        L = [s.A, s.m, s.r]; X = {v: 28 + 82 * i for i, v in enumerate(sorted(L))}; o = f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>'
        for i in range(j + 1):
            v = L[i]; o += f'<path d="M{X[v]} {y - 7}v14" stroke="#222" stroke-width="2.2"/>' + (hl(X[v] - 17, y + 11, 34, 24) if i == j and i else '') + tx(X[v], y + 30, v, 19, BL if not i else '#111')
            if i == 1: o += arc(X[L[0]], X[L[1]], y - 9, True, ('+' if s.o1 == '+' else M) + str(s.B), OR)
            if i == 2: o += arc(X[L[1]], X[L[2]], y + 36, False, ('+' if s.o2 == '+' else M) + str(s.C), RE)
        return o
    def figs(s): return s.road(0, 50), s.road(2, 50)
    def chart(s):
        w = lambda o: 'add' if o == '+' else 'subtract'
        return chart(s.name, s.words(True), [('Read and color', 'Color the {b:first number}. What happens {o:first}? What happens {r:next}?', svg(130, s.road(0))), ('Do step 1', f'First {w(s.o1)}. {{b:{s.A}}} {"+" if s.o1 == "+" else M} {{o:{s.B}}} = {{y:{s.m}}}.', svg(130, s.road(1))), ('Do step 2', f'Then {w(s.o2)}. {s.m} {"+" if s.o2 == "+" else M} {{r:{s.C}}} = {{y:{s.r}}}. The answer is {s.a}. {{g:✓}}', svg(130, s.road(2, 50)))], f'Do not stop at {s.m}. There is one more step.', f'“First I {w(s.o1)}. Then I {w(s.o2)}. The answer is {s.a}.”')
class W3(W2):
    """3 parts to add; 2 of them make 10. L = the 3 numbers in the order of the story"""
    name = 'Solve a word problem'
    def __init__(s, L, t):
        s.L = L; i, j = next(((i, j) for i, j in ((0, 1), (1, 2), (0, 2)) if L[i] + L[j] == 10), (0, 1)); k = 3 - i - j; W2.__init__(s, L[i], '+', L[j], '+', L[k], t); s.g = {'abc'[i]: ('b', L[i]), 'abc'[j]: ('o', L[j]), 'abc'[k]: ('r', L[k])}
    def ok(s): return s.m == 10 and s.r < 21 and len(set(s.L)) == 3
    def key(s): return tuple(sorted(s.L))
    def words(s, c): g = s.g; f = lambda m: '{' + g[m[1]][0] + ':' + str(g[m[1]][1]) + '}' if c else str(g[m[1]][1]); return re.sub(r'\{([abc])\}', f, s.t[0]) + ' ' + ('{y:' + s.t[1] + '}' if c else s.t[1])
    def how(s): return [f'Look for a 10: {s.A} + [[{s.B}]] = 10', f'Add the rest: 10 + {s.C} = [[{s.r}]]', f'Write the unit: [[{s.a}]]']
    def chart(s):
        return chart(s.name, s.words(True), [('Look for a 10', f'{{b:{s.A}}} + {{o:{s.B}}} = 10. Add these first.', svg(130, s.road(1))), ('Add the rest', f'10 + {{r:{s.C}}} = {{y:{s.r}}}.', svg(130, s.road(2, 50))), ('Write the unit', f'The question asks for {{y:{s.u}}}. The answer is {s.a}. {{g:✓}}', svg(130, lines((f'{s.L[0]} + {s.L[1]} + {s.L[2]}', '#111'), (f'= {s.a}', '#111', 1), z=26, y=50, g=50)))], 'Add all 3 numbers. Do not stop at 10.', f'“{s.A} and {s.B} make 10. 10 and {s.C} make {s.r}.”')
def word2(s, done=0):
    p = P(s.words(bool(done)), s.how(), s.a, s.tools(), (f'I add 3 numbers. / {s.A} and {s.B} make 10, so I add them first.' if isinstance(s, W3) else f'The story has 2 steps. / First I {"add" if s.o1 == "+" else "subtract"}. Then I {"add" if s.o2 == "+" else "subtract"}.', f'{s.e2} = [{s.r}]. / The answer is [{s.a}].'), s.cv(), q=True, done=done)
    if done: p['pic'] = svg(130, s.road(int(isinstance(s, W3))))
    return fig(summed(p, f'{s.e2} = ?', str(s.r), f'{s.e1} = {s.m}. Then {s.e2} = {s.r}.'), *s.figs())


# ------------------------------------------------------------------ the stories. {a} {b}: the numbers
ADD = [('{a} boys and {b} girls are in the park.', 'How many children in all?', 'children'), ('Ali has {a} stickers. Ali gets {b} more.', 'How many stickers does Ali have now?', 'stickers'), ('A bowl has {a} red apples and {b} green apples.', 'How many apples in all?', 'apples'), ('{a} birds are in a tree. {b} more birds come.', 'How many birds are there now?', 'birds'),
       ('Sara reads {a} pages. Then Sara reads {b} more pages.', 'How many pages in all?', 'pages'), ('Hamad has {a} toy cars. Reem has {b} toy cars.', 'How many toy cars in all?', 'toy cars'), ('A shop sells {a} pens in the morning and {b} pens at night.', 'How many pens in all?', 'pens'), ('{a} camels are on a farm. {b} more camels come.', 'How many camels are there now?', 'camels'), ('A box has {a} blue beads and {b} white beads.', 'How many beads in all?', 'beads'), ('Noor has {a} shells. Noor finds {b} more.', 'How many shells does Noor have now?', 'shells')]
SUB = [('A bag has {a} dates. A family eats {b} dates.', 'How many dates are left?', 'dates'), ('{a} birds are in a tree. {b} birds fly away.', 'How many birds are left?', 'birds'), ('There are {a} children. {b} are boys.', 'How many are girls?', 'girls'), ('A party has {a} balloons. {b} balloons pop.', 'How many balloons are left?', 'balloons'),
       ('A shop has {a} pens. It sells {b} pens.', 'How many pens are left?', 'pens'), ('A book has {a} pages. Yusuf reads {b} pages.', 'How many pages are left?', 'pages'), ('A bus has {a} people. {b} people get off.', 'How many people are left?', 'people'), ('Mariam has {a} cards. Mariam gives away {b} cards.', 'How many cards are left?', 'cards'), ('A box has {a} eggs. {b} eggs are white. The other eggs are brown.', 'How many eggs are brown?', 'eggs')]
MORE = [('Ali has {a} stickers. Sara has {b} stickers.', 'How many more stickers does Ali have?', 'stickers'), ('Team A has {a} points. Team B has {b} points.', 'How many more points does Team A have?', 'points'), ('There are {a} sheep and {b} goats.', 'How many more sheep than goats?', 'sheep'), ('Khalid reads {a} pages. Aisha reads {b} pages.', 'How many more pages does Khalid read?', 'pages'),
        ('A shop has {a} red pens and {b} blue pens.', 'How many more red pens than blue pens?', 'pens'), ('Noor finds {a} shells. Omar finds {b} shells.', 'How many more shells does Noor find?', 'shells'), ('There are {a} cars and {b} buses.', 'How many more cars than buses?', 'cars')]
MUL = [('There are {b} bags. Each bag has {a} dates.', 'How many dates in all?', 'dates'), ('There are {b} plates. Each plate has {a} cookies.', 'How many cookies in all?', 'cookies'), ('There are {b} boxes. Each box has {a} pens.', 'How many pens in all?', 'pens'), ('{b} children have {a} balloons each.', 'How many balloons in all?', 'balloons'), ('There are {b} tables. Each table has {a} chairs.', 'How many chairs in all?', 'chairs'), ('There are {b} vases. Each vase has {a} flowers.', 'How many flowers in all?', 'flowers'),
       ('There are {b} teams. Each team has {a} players.', 'How many players in all?', 'players'), ('There are {b} shelves. Each shelf has {a} books.', 'How many books in all?', 'books'), ('A page has {b} rows of {a} stars.', 'How many stars in all?', 'stars')]
SHARE = [('{b} children share {a} dates equally.', 'How many dates does each child get?', 'dates'), ('{a} pens are shared equally into {b} pots.', 'How many pens are in each pot?', 'pens'), ('{a} cookies are shared equally onto {b} plates.', 'How many cookies are on each plate?', 'cookies'), ('{a} books are shared equally onto {b} shelves.', 'How many books are on each shelf?', 'books'), ('{a} children make {b} equal teams.', 'How many children are in each team?', 'children'), ('{b} friends share {a} stickers equally.', 'How many stickers does each friend get?', 'stickers'), ('{a} flowers are shared equally into {b} vases.', 'How many flowers are in each vase?', 'flowers'), ('{a} eggs are shared equally into {b} boxes.', 'How many eggs are in each box?', 'eggs')]
GROUP = [('There are {a} crayons. {b} crayons go in each pack.', 'How many packs?', 'packs'), ('There are {a} apples. {b} apples go in each bag.', 'How many bags?', 'bags'), ('{a} children stand in groups of {b}.', 'How many groups?', 'groups'), ('There are {a} balls. {b} balls go in each box.', 'How many boxes?', 'boxes'), ('There are {a} stickers. {b} stickers go on each page.', 'How many pages?', 'pages'), ('A baker has {a} rolls. {b} rolls go on each tray.', 'How many trays?', 'trays'), ('There are {a} flowers. {b} flowers go in each vase.', 'How many vases?', 'vases'), ('{a} people go in cars. {b} people go in each car.', 'How many cars?', 'cars')]


# ------------------------------------------------------------------ the lesson builder
class L:
    def __init__(s, slug): s.r = random.Random(slug); s.seen = set(); s.sums = set(); s.who = [w for w in WHO if w != 'Omar']; s.r.shuffle(s.who); s.oks = [False, True] + s.r.sample([False, True, True, False], 4); s.slug = slug; s.nr = 0
    def pick(s, make, f=lambda x: True):
        for i in range(60000):
            x = make()
            if x is None or not x.ok() or (type(x).__name__, x.key()) in s.seen or not f(x): continue
            m = re.fullmatch(r'(\d+) ([+×−÷]) (\d+)', getattr(x, 'e', '')); g = m and ((m[2], *sorted((m[1], m[3]))) if m[2] in '+×' else (m[2], m[1], m[3]))
            if g and g in s.sums and i < 4000: continue          # a story does not repeat a plain sum, as long as there are other numbers
            s.sums.add(g); s.seen.add((type(x).__name__, x.key())); return x
        raise SystemExit(f'no numbers for {s.slug}')
    def type(s, name, ch, fin, own): return dict(name=name, chart=ch, finish=fin, own=own)
    def three(s, mk, c=lambda x: True, name=None, f=lambda x: True, sort=True, like=None):
        """a chart, 2 to finish and 4 to do; mk = a maker or a list of 7 makers. like(s) = it goes the same way as the chart: these come first, on the front"""
        m = mk if isinstance(mk, list) else [mk] * 7; x = [s.pick(m[0], lambda v: f(v) and c(v))] + [s.pick(k, f) for k in m[1:]]; x[1:] = sorted(x[1:], key=lambda v: not like(v)) if like else x[1:]; own = x[3:]
        if sort: own.sort(key=lambda v: v.lv())
        x[0].title = name or x[0].title; return s.type(x[0].title, chA(x[0]), [prob(x[1], 1, True), prob(x[2], 0)], [prob(v) for v in own])
    def rt(s, mk, c=lambda x: True, f=lambda x: True):
        bad = lambda v: v.wrong()[0] not in ('', '0', v.a) and f(v); C = s.pick(mk, lambda v: bad(v) and c(v)); x = [s.pick(mk, bad) for _ in range(6)]; x[2:] = sorted(x[2:], key=lambda v: v.lv())
        return s.type('Is it right?', chRt(C), [right(x[i], s.who[i], s.oks[i], 1 - i) for i in range(2)], [right(x[i], s.who[i], s.oks[i]) for i in range(2, 6)])
    def words(s, pool, mk, name='Solve a word problem', keep=False, cf=None):
        """pool = stories (or (sign, story)); mk(story, sign) makes the problem"""
        p = list(pool); keep or s.r.shuffle(p); assert len(p) > 6, (s.slug, len(p)); x = [s.pick(lambda t=t: mk(t), cf if i == 0 and cf else (lambda z: True)) for i, t in enumerate(p[:7])]; s.left = p[7:]
        if len({getattr(v, 'N', '') for v in x}) > 1:          # + and − (or × and ÷) in one set: one name for the step, so that the steps follow the cards
            for v in x: v.N = 'Work it out'
        two = isinstance(x[0], W2); x[0].name = name if two and name != 'Solve a word problem' else getattr(x[0], 'name', name); w = word2 if two else word; return s.type(name, x[0].chart() if two else x[0].chart(name), [w(x[1], 1), w(x[2], 0)], [w(v) for v in x[3:]])
    def done(s, types, ex):
        for p in [p for t in types for p in [*t['finish'], *t['own']]] + ex: p['tools'] = p['tools'][:3]
        i = index()[s.slug]; return dict(grade='1', cls='g1', std=i['ccss'].replace(', ', ' · '), title=i['title'], types=types, exit=ex)

def chRt(s):
    if s.fin().endswith(f'= {s.a}') and not hasattr(s, 'claim'): return chR(s)
    w, why = s.wrong(); t = getattr(s, 'eqn', None) or s.fill(s.a) + '.'; c = chartR(tx(122, 48, t, min(17, 158 / len(t) / .53), '#0D47A1'), s.fill(w), why, s.fix, s.figs()[1], vs(w, s.a))
    return c.replace(T(f'Omar says {s.fill(w)}.'), T(s.claim('Omar', w)), 1) if hasattr(s, 'claim') else c

def lessons(): return {}
