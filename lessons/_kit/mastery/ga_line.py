"""Mastery Practice: Grade 3 fractions, mixed numbers and decimals on a number line and in parts. A class = one kind of problem; lesson() says each lesson's kinds."""
from ga_kit import *
from fracadd import PN, S
from fracmul import NM
from decimals import dec
from skill import again
import place
D_ = lambda k, **w: dict(k=k, **w)
nline = lambda a, b, **w: dict(k='numberline', **{'from': a}, to=b, **w)
def nm(v, d): return S((v // d, v % d, d)) if v % d else str(v // d)
def h2(v): s = f'{v // 100}.{v % 100:02d}'; return s[:-1] if s[-1] == '0' and v % 10 == 0 and v % 100 else str(v // 100) if v % 100 == 0 else s
def t1(v): return str(v // 10) if v % 10 == 0 else f'{v // 10}.{v % 10}'
def ordn(k): return f'{k}{"th" if 10 < k < 14 else {1: "st", 2: "nd", 3: "rd"}.get(k % 10, "th")}'
def pl_(n, u): return f'{n} {u}' if n != 1 else f'1 {u[:-1]}'


# ------------------------------------------------------------------ pictures
def put(x, y, t, z=20, c='#111', q=False):
    """a number in the middle of x, y: 12, 0.45, 3/4 or 2 3/4; '?' or q = yellow behind it"""
    t = str(t); m = re.fullmatch(r'(?:(\d+) )?(\d+)/(\d+)', t); w = max(z * 1.1, len(t) * z * .6 + 6) if not m else (z * .66 * len(m[1] or '') + z * .62 * max(len(m[2]), len(m[3])) + 12)
    o = hl(x - w / 2, y - z * (1.08 if m else .62), w, z * (2.2 if m else 1.24)) if q or t == '?' else ''
    return o + (mx(x, y, int(m[1] or 0), int(m[2]), int(m[3]), z, c) if m else tx(round(x, 1), y + z * .36, t, z, c))
def ln(a, b, d, k=None, lab=None, y=82, nums=(), hi=(), jump=0, ends=None, seg=None, mid=False, c=RE):
    """a line from a to b; each whole is cut in d parts; an arrow at mark k with lab over it; nums = {mark: number under it}; jump = arcs from 0 to jump; seg = one interval in color"""
    n = (b - a) * d; X = lambda i: 20 + 180 * i / n; o = (f'<path d="M{X(seg)} {y}H{X(seg + 1)}" stroke="{YE}" stroke-width="13"/>' if seg is not None else '') + f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>'
    for i in range(n + 1): h = 10 if i % d == 0 else 6; o += f'<path d="M{X(i):.1f} {y - h}V{y + h}" stroke="{BL if i in hi else "#222"}" stroke-width="{3 if i in hi else 2 if h > 6 else 1.5}"/>'
    for i in range(b - a + 1): o += tx(round(X(i * d), 1), y + 28, (ends or [str(v) for v in range(a, b + 1)])[i], 18)
    for i, t in dict(nums).items(): o += put(X(i), y + 30 if '/' in t else y + 21, t, 14, BL)
    if mid: o += f'<path d="M{X(n / 2):.1f} {y - 14}V{y + 14}" stroke="{OR}" stroke-width="3" stroke-dasharray="4 3"/>'
    for i in range(jump): o += f'<path d="M{X(i):.1f} {y - 10}Q{X(i + .5):.1f} {y - 26} {X(i + 1):.1f} {y - 10}" fill="none" stroke="{OR}" stroke-width="2.2"/>' + (tx(round(X(i + .5), 1), y - 21, i + 1, 13, OR) if n < 13 else '')
    if k is not None: t = 24 if jump else 0; o += arr(round(X(k), 1), y - 32 - t * .3, round(X(k), 1), y - 12, c) + (put(X(k), y - (54 if '/' in str(lab) else 46) - t * .3, lab, 18, c if lab != '?' else '#111', lab == '?') if lab else '')
    return o
def brk(w, ps, q=None, y=24, g=68):
    """a number and its parts under it; q = the part we do not know (w = the whole)"""
    k = len(ps); X = [58, 162] if k == 2 else [38, 110, 182]; f = [(BL, LB), (OR, LO), (GR, HH)]; o = ''.join(f'<path d="M110 {y + 10}L{x} {y + g - 16}" stroke="#222" stroke-width="2"/>' for x in X)
    def b(x, y, t, c, F): t = str(t); fr_ = '/' in t; W = max(46, len(t) * (8 if fr_ else 11) + 14); H = 44 if fr_ else 32; return f'<rect x="{x - W / 2:.1f}" y="{y - H / 2:.1f}" width="{W:.1f}" height="{H}" rx="8" fill="{F}" stroke="#222" stroke-width="1.6"/>' + (put(x, y, t, 17, c) if fr_ else tx(x, y + 7, t, 20, c))
    return o + b(110, y, '?' if q == 'w' else w, '#111', YE if q == 'w' else '#fff') + ''.join(b(x, y + g, '?' if q == i else p, *(('#111', YE) if q == i else f[i])) for i, (x, p) in enumerate(zip(X, ps)))
def bars(n, d, y=54, h=36, C=None, W=None, x=10, w=200): return wholes(y, h, d, C or [B5] * n, W or max(1, -(-n // d)), x, w)
def step4(L, js, y=78, q=(), c=OR):
    """4 numbers side by side on a line with a jump between them"""
    X = [30 + 53.3 * i for i in range(len(L))]; o = f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>'
    for i, v in enumerate(L):
        o += f'<path d="M{X[i]:.1f} {y - 7}v14" stroke="#222" stroke-width="2.2"/>' + put(X[i], y + (29 if any('/' in str(t) for t in L) else 24), v, 17, BL if i < 2 else '#111', i in q)
        if i: o += f'<path d="M{X[i - 1]:.1f} {y - 9}Q{(X[i] + X[i - 1]) / 2:.1f} {y - 28} {X[i]:.1f} {y - 9}" fill="none" stroke="{c}" stroke-width="2.3"/>' + put((X[i] + X[i - 1]) / 2, y - (36 if '/' in js else 30), js, 14, c)
    return o


# ------------------------------------------------------------------ kinds with a blank in the line
class Bl(G):
    def text(s): return s.e
    def fill(s, v): return s.e.replace('___', v)
    def show(s): return s.e.replace('___', '{y:?}')


class Cnt(G):
    """count on (or back) in k/d: the first number is a parts"""
    q = True; swhy = ''
    def __init__(s, a, d, k=1, back=False): s.x, s.d, s.k, s.b = a, d, k, back; j = -k if back else k; s.v = [a + i * j for i in range(4)]; s.L = [nm(v, d) for v in s.v] if min(s.v) >= 0 else []; s.a = f'{s.L[2]} and {s.L[3]}' if s.L else ''; s.j = nm(k, d); s.u = PN[d] if k == 1 else s.j; s.title = f'Count {"back" if back else "on"} {"in jumps" if k > 1 else "past 1" if not back else "past 1"}'; s.e = s.text()
    def ok(s): return bool(s.L) and min(s.v) > 0 and not (s.b and s.v[2] == s.d != 8)   # the tools read "1 and 4/5" as 1 4/5
    def key(s): return 'c', s.d, s.v[0], s.k, s.b
    def text(s): return f'Count {"back" if s.b else "on"} by {s.u}. Write the next 2 numbers: {", ".join(s.L[:2])}'
    def show(s): return f'Count {"back" if s.b else "on"} by {{o:{s.u}}}. {{y:Write the next 2 numbers:}} {{b:{s.L[0]}}}, {{b:{s.L[1]}}}'
    o = property(lambda s: M if s.b else '+')
    def sq(s): return f'{s.L[1]} {s.o} {s.j} = ?' if s.k > 1 or s.d == 10 and '.' in s.j else f'Count {"back" if s.b else "on"} by {s.j}: {s.L[0]}, {s.L[1]}, ___, ___'
    def fin(s): return f'The next 2 numbers are {s.a}'
    def said(s): return f'The next 2 numbers are [{s.L[2]}] and [{s.L[3]}].'
    def how(s): return [f'Find the jump: [[{s.o}{s.j}]]', f'Know 1 whole: [[{s.d}]] {PN[s.d]}', f'Make 2 jumps: [[{s.L[2]}]] and [[{s.L[3]}]]']
    def say(s): return f'{s.d} {PN[s.d]} make 1 whole. / I {"take away" if s.b else "add"} {s.j} each time.'
    def cv(s): return ([f'Make {s.L[0]} with fraction pieces.', f'{"Take away" if s.b else "Add"} {s.j} each time.', 'Say each number out loud.'], [f'Draw a number line. Cut each whole into {s.d} equal parts.', f'Draw jumps of {s.j}.', 'Write the numbers you land on.'])
    def tools(s): W = max(2, -(-max(s.v) // s.d)); f = lambda v: round(v / s.d, 5); return [nline(0, W, den=s.d, labels='ends', marks=s.L[:2], jumps=[[f(s.v[1]), f(s.v[2]), s.o + s.j], [f(s.v[2]), f(s.v[3]), s.o + s.j]]), D_('fractionbar', den=s.d, shaded=s.v[2], bars=W)][:1 if s.k > 1 else 2]
    def pic0(s): return step4(s.L[:2] + ['?', '?'], s.o + s.j, 52)
    def figs(s): return step4(s.L[:2] + ['?', '?'], s.o + s.j), step4(s.L, s.o + s.j, q=(2, 3))
    def cards(s):
        d, u = s.d, PN[s.d]; W = max(2, -(-max(s.v) // d)); w3 = s.L[3]
        return [('Find the jump', f'From {{b:{s.L[0]}}} to {{b:{s.L[1]}}} is 1 jump. Each jump is {{o:{s.o}{s.j}}}.', step4(s.L[:2] + ['?', '?'], s.o + s.j)), ('Know 1 whole', f'{{y:{d} {u}}} make {{r:1 whole}}. {s.L[1]} is {s.v[1]} {u}.', bars(s.v[1], d, W=W) + tx(110, 116, f'1 whole = {d}/{d}', 18, RE)), ('Make 2 jumps', f'{s.L[1]} {{o:{s.o} {s.j}}} = {{y:{s.L[2]}}}. {s.L[2]} {{o:{s.o} {s.j}}} = {{y:{s.L[3]}}}. {{g:✓}}', step4(s.L, s.o + s.j, q=(2, 3)))], s.bad(), f'“I count {"back" if s.b else "on"} by {s.u}: {", ".join(s.L)}.”'
    def bad(s): return f'Look at the jump first. It is {s.j}, <b>not</b> 1/{s.d}.' if s.k > 1 else f'Do not stop at 1. Before {s.L[2]} comes {s.L[3]}.' if s.b else f'After 1 comes {nm(s.d + 1, s.d)}, <b>not</b> 1/{s.d}. Keep the 1 whole.'


# ------------------------------------------------------------------ the number line
class Fi(G):
    """what is each interval?"""
    q = True; title = 'Name each interval'
    def __init__(s, d): s.d = d; s.a = f'1/{d}'; s.e = f'1 ÷ {d}'
    def key(s): return 'i', s.d
    def text(s): return f'A line from 0 to 1 has {s.d} equal intervals. Find the size of each interval.'
    def show(s): return f'A line from 0 to 1 has {{b:{s.d}}} equal intervals. {{y:Find the size of each interval.}}'
    def fin(s): return f'Each interval is {s.a}'
    def said(s): return f'Each interval is [{s.a}].'
    def how(s): return [f'Find the whole: from 0 to [[1]]', f'Count the intervals: [[{s.d}]]', f'Name 1 interval: [[{s.a}]]']
    def say(s): return f'The whole is cut into {s.d} equal parts. / Each part is 1/{s.d}.'
    def cv(s): return (['Take a paper strip. It is 1 whole.', f'Mark {s.d} equal parts on it.', 'Name 1 part.'], ['Draw a line from 0 to 1.', f'Cut it into {s.d} equal intervals.', 'Write the fraction over 1 interval.'])
    def tools(s): return [nline(0, 1, den=s.d, labels='ends'), D_('fractionbar', den=s.d, shaded=1), D_('fractionstrips', dens=[1, s.d], shade={str(s.d): 1})]
    def pic0(s): return ln(0, 1, s.d, y=50)
    def figs(s): return ln(0, 1, s.d, y=66), ln(0, 1, s.d, y=82, seg=0) + put(20 + 90 / s.d, 44, s.a, 19, BL)
    def cards(s): return [('Find the whole', 'The whole is the line from {r:0} to {r:1}.', ln(0, 1, 1) + tx(110, 62, '1 whole', 20, RE)), ('Count the intervals', f'There are {{b:{s.d}}} equal intervals. Count the {{b:spaces}}.', ln(0, 1, s.d, jump=s.d)), ('Name 1 interval', f'1 out of {{b:{s.d}}} equal parts is {{y:{s.a}}}. {{g:✓}}', s.figs()[1])], f'Count the spaces, <b>not</b> the marks. There are {s.d} spaces.', f'“{s.d} equal intervals. Each interval is 1 {NM[s.d]}.”'
class Mk(Fi):
    """how many marks do we draw?"""
    title = 'Draw the marks'
    def __init__(s, d): s.d = d; s.r = d - 1; s.a = pl_(d - 1, 'marks'); s.e = f'{d} {M} 1'
    def key(s): return 'm', s.d
    def text(s): return f'You want {s.d} equal intervals from 0 to 1. How many marks go between 0 and 1?'
    def show(s): return f'You want {{b:{s.d}}} equal intervals from 0 to 1. {{y:How many marks go between 0 and 1?}}'
    def fin(s): return f'{s.d} {M} 1 = {s.r}, so you draw {s.a}'
    def said(s): return f'I draw [{s.a}].'
    def how(s): return [f'Draw the line: from 0 to [[1]]', f'Draw the marks: make {s.d} equal intervals', f'Count and check: {s.d} {M} 1 = [[{s.r}]]']
    def say(s): return f'{s.d} intervals. / I need 1 mark less: {s.r}.'
    def cv(s): return (['Take a paper strip from 0 to 1.', f'Fold it into {s.d} equal parts.', 'Count the folds.'], ['Draw a line from 0 to 1.', f'Draw marks to make {s.d} equal intervals.', 'Count the marks between 0 and 1.'])
    def tools(s): return [D_('fractionbar', den=s.d), D_('fractionlines', dens=[s.d])]
    def pic0(s): return ln(0, 1, 1, y=50)
    def figs(s): return ln(0, 1, 1, y=66), ln(0, 1, s.d, y=74, hi=range(1, s.d), jump=s.d) + tx(110, 38, s.a, 18, BL)
    def cards(s): return [('Draw the line', f'0 and 1 are on the line. We want {{o:{s.d} equal intervals}}.', ln(0, 1, 1)), ('Draw the marks', f'1 mark makes 2 intervals. {{b:{s.r}}} marks make {{o:{s.d}}}.', ln(0, 1, s.d, hi=range(1, s.d))), ('Count and check', f'{{o:{s.d} intervals}}, so {{y:{s.a}}}. {{g:✓}}', s.figs()[1])], f'{s.d} intervals do <b>not</b> need {s.d} marks. They need 1 mark less.', f'“{s.d} intervals need {s.a}.”'
class Ar(G):
    """the arrow is k intervals after a: a line from a to b with d parts in each whole"""
    q = True
    def __init__(s, a, b, d, k): s.A, s.B, s.d, s.k = a, b, d, k; s.a = nm(a * d + k, d); s.e = s.a; s.w, s.n = divmod(k, d); s.title = 'Find the number at the arrow' if b - a < 2 else 'Go past a whole number'
    def key(s): return 'a', s.A, s.d, s.k
    def ok(s): return 0 < s.k < (s.B - s.A) * s.d and s.n
    def z(s, c=False): f = (lambda t, k: f'{{{k}:{t}}}') if c else (lambda t, k: t); return f'Each whole from {s.A} to {s.B} has {f(s.d, "b")} equal intervals. {f("What number", "y")} is {f(pl_(s.k, "intervals"), "o")} after {s.A}?' if s.B - s.A > 1 else f'A line from {s.A} to {s.B} has {f(s.d, "b")} equal intervals. The arrow is {f(pl_(s.k, "intervals"), "o")} after {s.A}. ' + f('Find the number at the arrow.', 'y')
    def text(s): return s.z()
    def show(s): return s.z(True)
    def sq(s): return f'{s.A} + {s.k}/{s.d} = ?' if s.A else f'{s.k} × 1/{s.d} = ?'
    def fin(s): return f'The number is {s.a}'
    def said(s): return f'The number is [{s.a}].'
    def how(s):
        return [f'Name each interval: [[1/{s.d}]]', f'Count the jumps: [[{s.k}]]', f'Write the number: [[{s.a}]]']
    def say(s): return f'Each interval is 1 {NM[s.d]}. / I count {pl_(s.k, "intervals")} from {s.A}.'
    def cv(s): return ([f'Lay fraction pieces of 1/{s.d} on a line from {s.A}.', f'Count {pl_(s.k, "pieces")}.', 'Name the number at the end.'], [f'Draw a line from {s.A} to {s.B}.', f'Cut {"each whole" if s.B - s.A > 1 else "it"} into {s.d} equal intervals.', f'Count {s.k} from {s.A}. Write the number.'])
    def tools(s): v = s.A * s.d + s.k; return [nline(s.A, s.B, den=s.d, labels='ends', marks=[dict(at=round(v / s.d, 5), show='?', answer=s.a)]), D_('fractionbar', den=s.d, shaded=v, bars=s.B)] * (v < 61) + [D_('paperfold', shape='strip', parts=s.d, shade=s.k)] * (not s.A)
    def pic0(s): return ln(s.A, s.B, s.d, y=56)
    def figs(s): return ln(s.A, s.B, s.d, s.k, '?'), ln(s.A, s.B, s.d, s.k, s.a)
    def cards(s):
        u = PN[s.d]; far = s.B - s.A > 1
        return [('Name each interval', f'{{b:{s.d} equal intervals}} in 1 whole. Each interval is {{b:1/{s.d}}}.', ln(s.A, s.B, s.d, seg=0) + put(20 + 90 / s.d / (s.B - s.A), 42, f'1/{s.d}', 17, BL)), ('Count the jumps', f'Start at {s.A}. Count {{o:{s.k} intervals}}.' + (f' After {s.d} we are at {{r:{s.A + 1}}}.' if far else ''), ln(s.A, s.B, s.d, jump=s.k)),
                ('Write the number', (f'{s.k} {u} is 1 whole and {s.n}/{s.d}. The number is {{y:{s.a}}}.' if far else f'{s.A} and {s.k} {u} is {{y:{s.a}}}.' if s.A else f'{s.k} {u} is {{y:{s.a}}}.') + ' {g:✓}', s.figs()[1])], (f'The number is <b>not</b> {s.k}/{s.d}. The line starts at {s.A}, not at 0.' if s.A else f'Count the jumps, <b>not</b> the marks. Do not count the mark at 0.'), f'“I start at {s.A}. I count {s.k} {u}. The number is {s.a}.”'
class Mid(G):
    """to the right of the midpoint?"""
    q = True; title = 'Use the midpoint'
    def __init__(s, w, n, d): s.w, s.n, s.d = w, n, d; s.x = nm(w * d + n, d); s.yes = 2 * n > d; s.m = f'{w} 1/2'; s.wd = 'more' if s.yes else 'less'; s.a = f'{"Yes" if s.yes else "No"}. {s.x} is {s.wd} than {s.m}'; s.e = s.x
    def key(s): return 'mid', s.w, s.n, s.d
    def ok(s): return s.d % 2 == 0 and 0 < s.n < s.d and 2 * s.n != s.d
    def text(s): return f'Is {s.x} to the right of the midpoint of {s.w} and {s.w + 1}?'
    def show(s): return f'Is {{b:{s.x}}} to the right of the {{o:midpoint}} of {s.w} and {s.w + 1}?'
    def sq(s): return f'{s.x} ○ {s.m}'
    def ans(s): return s.a + '.'
    def fin(s): return s.a
    def said(s): return ('Yes' if s.yes else 'No') + f'. {s.x} is [{s.wd}] than {s.m}.'
    def how(s): return [f'Find the midpoint: [[{s.m}]]', f'Count the intervals: half of {s.d} is [[{s.d // 2}]]', f'Compare: {s.n} is [[{s.wd}]] than {s.d // 2}. [[{"Yes" if s.yes else "No"}]]']
    def say(s): return f'The midpoint is {s.m}. / It is {s.d // 2} intervals after {s.w}.'
    def cv(s): return ([f'Make a strip with {s.d} equal parts.', 'Fold it in half. Open it.', f'Count {s.n} parts. Are you past the fold?'], [f'Draw a line from {s.w} to {s.w + 1} with {s.d} equal intervals.', 'Draw a red mark in the middle.', f'Mark {s.x}. Look: left or right?'])
    def tools(s): return [nline(s.w, s.w + 1, den=s.d, labels='ends', marks=[s.x])] + [D_('fractionlines', dens=[2, s.d], to=s.w + 1, marks=[s.x]), D_('fractionbar', den=s.d, shaded=s.w * s.d + s.n, bars=s.w + 1)] * (s.w < 5)
    def pic0(s): return ln(s.w, s.w + 1, s.d, y=56, mid=True)
    def figs(s): return ln(s.w, s.w + 1, s.d, y=74), ln(s.w, s.w + 1, s.d, s.n, s.x, y=76, mid=True, c=BL) + put(110, 109, s.m, 15, OR)
    def cards(s): return [('Find the midpoint', f'The {{o:midpoint}} is in the middle. It is {{o:{s.m}}}.', ln(s.w, s.w + 1, s.d, y=66, mid=True) + put(110, 108, s.m, 17, OR)), ('Count the intervals', f'Half of {s.d} is {{o:{s.d // 2}}}. Count {{b:{s.n}}} for {{b:{s.x}}}.', ln(s.w, s.w + 1, s.d, jump=s.n, mid=True)), ('Compare', f'{{b:{s.n}}} is {s.wd} than {{o:{s.d // 2}}}. So {{b:{s.x}}} is on the {{y:{"right" if s.yes else "left"}}}. {{g:✓}}', s.figs()[1])], f'Look at the top <b>and</b> the bottom. Half of {s.d} is {s.d // 2}.', f'“{s.x} is {s.wd} than {s.m}, so it is on the {"right" if s.yes else "left"}.”'
class Tn(Ar):
    """tenths: the k-th mark after a; or a line from 0 to b with 10 intervals (each is b tenths)"""
    def __init__(s, a, b, k): s.A, s.B, s.k, s.d = a, b, k, 10; s.u = b - a; s.v = a * 10 + k * s.u; s.a = t1(s.v); s.j = t1(s.u); s.e = s.a; s.title = 'Find the number at the arrow' if s.u == 1 else 'Find what each interval is worth'
    def key(s): return 't', s.A, s.B, s.k
    def ok(s): return 0 < s.k < 10 and s.v % 10
    def z(s, c=False): f = (lambda t, k: f'{{{k}:{t}}}') if c else (lambda t, k: t); return f'A line from {s.A} to {s.B} has {f(10, "b")} equal intervals. The arrow is at the {f(ordn(s.k) + " mark", "o")} after {s.A}. ' + f('Find the number at the arrow.', 'y')
    def sq(s): return f'{s.A} + {t1(s.k)} = ?' if s.u == 1 else f'{s.k} × {s.j} = ?'
    def how(s): return [f'Name each interval: [[{s.j}]]', f'Count the jumps: [[{s.k}]]', f'Write the number: [[{s.a}]]']
    def say(s): return f'Each interval is {s.j}. / I count {pl_(s.k, "intervals")} from {s.A}.'
    def cv(s): return (['Lay 10 equal strips side by side on a line.', f'Each strip is worth {s.j}.', f'Count {pl_(s.k, "strips")} from {s.A}.'], [f'Draw a line from {s.A} to {s.B}.', 'Cut it into 10 equal intervals.', f'Count on by {s.j} from {s.A}.'])
    def tools(s):
        l = nline(s.A, s.B, step=.1 * s.u if s.u == 1 else round(s.u / 10, 1), decimals=1, labels='ends', marks=[dict(at=s.v / 10, show='?', answer=s.a)])
        return [l, D_('decimalgrid', grid=10, shaded=s.v), D_('pvchart', cols=['O', 't'], digits=s.a)][:3 if s.A < 5 else 1] + [D_('pvchart', cols=['O', 't'], digits=s.a)] * (s.A > 4) if s.u == 1 else [D_('barmodel', mode='equal', groups=s.k, each=s.u / 10, total='?', answer=s.v / 10)]
    def L(s, **k): return ln(0, 1, 10, ends=[str(s.A), str(s.B)], **k)
    def pic0(s): return s.L(y=56)
    def figs(s): return s.L(k=s.k, lab='?'), s.L(k=s.k, lab=s.a)
    def cards(s): return [('Name each interval', f'From {s.A} to {s.B} is {s.u}. {s.u} ÷ {{b:10}} = {{b:{s.j}}}. Each interval is {{b:{s.j}}}.', s.L(seg=0) + tx(34, 60, s.j, 18, BL)), ('Count the jumps', f'Start at {s.A}. Count {{o:{pl_(s.k, "intervals")}}}. That is {s.k} × {{b:{s.j}}} = {t1(s.k * s.u)}.', s.L(jump=s.k)), ('Write the number', f'The number at the arrow is {{y:{s.a}}}. {{g:✓}}', s.figs()[1])], (f'The number is <b>not</b> {t1(s.k)}. The line starts at {s.A}.' if s.A else f'Each interval is <b>not</b> 0.1. The line goes to {s.B}, so each interval is {s.j}.'), f'“Each interval is {s.j}. The arrow is at {s.a}.”'
class Ct(Cnt):
    """count on in tenths"""
    def __init__(s, a, back=False): j = -1 if back else 1; s.x, s.b, s.d, s.k = a, back, 10, 1; s.v = [a + i * j for i in range(4)]; s.L = [t1(v) for v in s.v]; s.a = f'{s.L[2]} and {s.L[3]}'; s.j = '0.1'; s.u = 'tenths'; s.title = 'Count by tenths'; s.e = s.text()
    def say(s): return f'10 tenths make 1 whole. / I {"take away" if s.b else "add"} 0.1 each time.'
    def cv(s): return ([f'Make {s.L[0]} with place value counters.', f'{"Take away" if s.b else "Add"} 1 tenth each time.', 'Say each number out loud.'], ['Draw a number line. Cut each whole into 10 equal parts.', 'Draw jumps of 0.1.', 'Write the numbers you land on.'])
    def tools(s): lo, hi = min(s.v) // 10, -(-max(s.v) // 10); return [nline(lo, hi, step=.1, decimals=1, labels='ends', marks=[v / 10 for v in s.v[:2]], jumps=[[s.v[1] / 10, s.v[2] / 10, s.o + '0.1'], [s.v[2] / 10, s.v[3] / 10, s.o + '0.1']])]
    def cards(s): return [('Find the jump', f'We count {"back" if s.b else "on"} by tenths. Each jump is {{o:{s.o}0.1}}.', step4(s.L[:2] + ['?', '?'], s.o + s.j)), ('Know 1 whole', f'{{y:10 tenths}} make {{r:1 whole}}. {s.L[1]} is {s.v[1]} tenths.', ln(s.v[1] // 10, s.v[1] // 10 + 1, 10, s.v[1] % 10, s.L[1], c=BL)), ('Make 2 jumps', f'{s.L[1]} {{o:{s.o} 0.1}} = {{y:{s.L[2]}}}. {s.L[2]} {{o:{s.o} 0.1}} = {{y:{s.L[3]}}}. {{g:✓}}', step4(s.L, s.o + s.j, q=(2, 3)))], s.bad(), f'“I count {"back" if s.b else "on"} by tenths: {", ".join(s.L)}.”'
    def bad(s): w = s.v[1] // 10; return f'After {w}.9 comes {w + 1}, <b>not</b> {w}.10.'


# ------------------------------------------------------------------ decimals and mixed numbers in parts
class Fd(Bl):
    """x = a + ___ in hundredths"""
    title = 'Find the missing part'; fix = 'Use tenths and hundredths.'
    def __init__(s, x, a, first=False): s.x, s.y, s.b = x, a, x - a; s.a = h2(s.b) if s.b > 0 else ''; s.e = f'{h2(x)} = ___ + {h2(a)}' if first else f'{h2(x)} = {h2(a)} + ___'
    def key(s): return s.x, s.y
    def ok(s): return 0 < s.y < s.x and s.b != s.y
    def sq(s): return f'{h2(s.x)} {M} {h2(s.y)} = ?'
    n = staticmethod(lambda v: f'{v // 10} tenths' if v % 10 == 0 else f'{v} hundredths')
    def how(s): return [f'Draw the model: the whole is [[{h2(s.x)}]]', f'Take away the part: {h2(s.x)} {M} {h2(s.y)} = [[{s.a}]]', f'Write and check: {h2(s.y)} + [[{s.a}]] = {h2(s.x)}']
    def say(s): return 'I know the whole and 1 part. / I subtract to find the other part.'
    def cv(s): return ([f'Make {h2(s.x)} with place value counters.', f'Move {h2(s.y)} to one side.', 'Read the part that is left.'], [f'Draw a part-whole model. Write {h2(s.x)} on top.', f'Write {h2(s.y)} in one part.', 'Subtract. Write the other part.'])
    def tools(s): return [D_('partwhole', whole=h2(s.x), parts=[h2(s.y), '?'], answer=s.a), D_('column', op=M, a=f'{s.x / 100:.2f}', b=f'{s.y / 100:.2f}', mode='steps')] + ([D_('decimalgrid', shaded=s.x)] if s.x < 100 else [])
    def pic0(s): return brk(h2(s.x), [h2(s.y), ''], 1, 18, 62)
    def figs(s): return brk(h2(s.x), [h2(s.y), ''], 1), brk(h2(s.x), [h2(s.y), s.a])
    def cards(s): return [('Draw the model', f'The whole is {h2(s.x)}. One part is {{b:{h2(s.y)}}}.', brk(h2(s.x), [h2(s.y), ''], 1)), ('Take away the part', f'{s.x} hundredths {M} {{b:{s.y}}} hundredths = {{o:{s.b}}} hundredths.', eqs((h2(s.x), '#111'), (f'{M} {h2(s.y)}', BL), (f'= {s.a}', OR, 1), y=40, g=40)), ('Write and check', f'{{b:{h2(s.y)}}} + {{y:{s.a}}} = {h2(s.x)}. {{g:✓}}', s.figs()[1])], f'Do not forget the tenths. The part is <b>not</b> {h2(s.b % 10)}.' if s.b % 10 and s.b > 9 else f'The part is {s.a}. Look at the place of each digit.', f'“{h2(s.x)} is {h2(s.y)} and {s.a}.”'
    def wrong(s): return (h2(s.b % 10), f'forgot {pl_(s.b // 10, "tenths")}') if s.b % 10 and s.b > 9 else ('', '')
class F3(Fd):
    """x = a + b + ___"""
    title = 'Find the last part of 3'
    def __init__(s, x, a, c): s.x, s.p, s.c = x, a, c; s.y = a + c; s.b = x - a - c; s.a = h2(s.b) if s.b > 0 else ''; s.e = f'{h2(x)} = {h2(a)} + {h2(c)} + ___'
    def key(s): return s.x, *sorted((s.p, s.c, s.b))
    def ok(s): return s.b > 0 and s.p != s.c and s.b not in (s.p, s.c)
    def sq(s): return f'{h2(s.x)} {M} {h2(s.p)} {M} {h2(s.c)} = ?'
    def how(s): return [f'Draw the model: the whole is [[{h2(s.x)}]]', f'Add the 2 parts: {h2(s.p)} + {h2(s.c)} = [[{h2(s.y)}]]', f'Find the last part: {h2(s.x)} {M} {h2(s.y)} = [[{s.a}]]']
    def say(s): return 'I add the 2 parts I know. / Then I subtract from the whole.'
    def cv(s): return ([f'Make {h2(s.x)} with place value counters.', f'Move {h2(s.p)} and {h2(s.c)} away.', 'Read the part that is left.'], [f'Draw a part-whole model with 3 parts.', f'Write {h2(s.x)} on top. Write {h2(s.p)} and {h2(s.c)}.', 'Find the last part.'])
    def tools(s): return [D_('partwhole', whole=h2(s.x), parts=[h2(s.p), h2(s.c), '?'], answer=s.a), D_('barmodel', mode='partwhole', whole=s.x / 100, parts=[s.p / 100, s.c / 100, '?'], answer=s.b / 100)]
    def pic0(s): return brk(h2(s.x), [h2(s.p), h2(s.c), ''], 2, 18, 62)
    def figs(s): return brk(h2(s.x), [h2(s.p), h2(s.c), ''], 2), brk(h2(s.x), [h2(s.p), h2(s.c), s.a])
    def cards(s): return [('Draw the model', f'The whole is {h2(s.x)}. We know {{b:{h2(s.p)}}} and {{o:{h2(s.c)}}}.', s.figs()[0]), ('Add the 2 parts', f'{{b:{h2(s.p)}}} + {{o:{h2(s.c)}}} = {{r:{h2(s.y)}}}.', eqs((f'{h2(s.p)} + {h2(s.c)}', '#111'), (f'= {h2(s.y)}', RE), y=56, g=48)), ('Find the last part', f'{h2(s.x)} {M} {{r:{h2(s.y)}}} = {{y:{s.a}}}. {{g:✓}}', s.figs()[1])], f'Use <b>both</b> parts. {h2(s.x)} {M} {h2(s.p)} is {h2(s.x - s.p)}. That is not the end.', f'“{h2(s.p)}, {h2(s.c)} and {s.a} make {h2(s.x)}.”'
class Pm(Bl):
    """a mixed number in 2 parts: x = p + ___ (or ___ + p = x); numbers in d-ths"""
    def __init__(s, x, p, d, last=False): s.x, s.p, s.d, s.b = x, p, d, x - p; s.X, s.P, s.a = nm(x, d), nm(p, d), nm(max(0, x - p), d); s.e = f'___ + {s.P} = {s.X}' if last else f'{s.X} = {s.P} + ___'; s.title = 'Whole number and fraction' if (p % d == 0) != (s.b % d == 0) and (s.b < d or p < d) else 'Break off some wholes' if p % d == 0 else 'Split the fraction part'
    def key(s): return s.X, *sorted((s.P, s.a))
    def ok(s): return 0 < s.p < s.x and s.p != s.b
    def sq(s): return f'{s.X} {M} {s.P} = ?'
    def how(s):
        return [f'Draw the model: the whole is {s.X}', f'Color the bars: the rest is [[{s.a}]]', f'Write the part: [[{s.a}]]']
    def say(s): return 'I look at the wholes. / Then I look at the fraction parts. / I find the part that is missing.'
    def cv(s): return ([f'Make {s.X} with fraction circles.', f'Move {s.P} to one side.', 'Name the part that is left.'], [f'Draw a part-whole model. Write {s.X} on top.', f'Write {s.P} in one part.', 'Find the other part.'])
    def tools(s): W = -(-s.x // s.d); return [D_('partwhole', whole=s.X, parts=[s.P, '?'], answer=s.a), D_('mixedfrac', whole=s.x // s.d, num=s.x % s.d, den=s.d), D_('fractionbar', den=s.d, shaded=s.x, bars=W)][:3 if W < 6 else 2]
    def pic0(s): return brk(s.X, [s.P, ''], 1, 23, 54)
    def figs(s): return brk(s.X, [s.P, ''], 1), brk(s.X, [s.P, s.a])
    def B(s, y=50): return bars(s.x, s.d, y, 36, [B5] * s.p + [O5] * s.b)
    def cards(s): return [('Draw the model', f'The whole is {s.X}. One part is {{b:{s.P}}}.', brk(s.X, [s.P, ''], 1)), ('Color the bars', f'Color {{b:{s.P}}} blue. Color the rest {{o:orange}}. The rest is {{o:{s.a}}}.', s.B() + put(110, 114, s.X, 18)), ('Write the part', f'{{b:{s.P}}} + {{y:{s.a}}} = {s.X}. {{g:✓}}', s.figs()[1])], s.bad(), f'“{s.X} is {s.P} and {s.a}.”'
    def bad(s): return f'Both parts must make {s.X}. {s.X} is <b>not</b> {s.x // s.d} × {s.x % s.d}/{s.d}.' if s.b < s.d and s.p % s.d == 0 else f'Keep the fraction. The part is <b>not</b> only {s.b // s.d}.' if s.p % s.d == 0 else f'The bottom number stays {s.d}. Do not subtract the bottom numbers.'
class Ms(Bl):
    """x = 8 + ___ + 0.05"""
    title = 'Find the missing part'
    def __init__(s, x, i): s.x, s.i = x, i; s.ps = [h2(x // 100 * 100), h2(x // 10 % 10 * 10), h2(x % 10)]; s.a = s.ps[i]; s.e = f'{h2(x)} = ' + ' + '.join('___' if k == i else p for k, p in enumerate(s.ps)); s.N = ['ones', 'tenths', 'hundredths'][i]; s.g = str(x).zfill(3)[-3:][i] if x < 1000 else str(x)[i]
    def key(s): return s.x
    def ok(s): return '0' not in str(s.x) and len(set(str(s.x))) == 3
    def sq(s): return s.e.replace('___', '?')
    def how(s): return [f'Put it in places: use a chart', f'Find the place: the [[{s.N}]] are missing', f'Write the value: {s.g} {s.N if s.g != "1" else s.N[:-1]} = [[{s.a}]]']
    def say(s): return f'I look for the {s.N}. / The digit is {s.g}. Its value is {s.a}.'
    def cv(s): return ([f'Make {h2(s.x)} with place value counters.', 'Take away the parts you know.', 'Read the counters that are left.'], ['Draw a place value chart.', f'Write the digits of {h2(s.x)}.', 'Cross out the parts you know.'])
    def tools(s): return [D_('partwhole', whole=h2(s.x), parts=['?' if k == s.i else p for k, p in enumerate(s.ps)], answer=s.a), D_('pvchart', cols=['O', 't', 'h'], digits=h2(s.x))]
    def pic0(s): return brk(h2(s.x), s.ps, s.i, 18, 62)
    def figs(s): return brk(h2(s.x), s.ps, s.i), brk(h2(s.x), s.ps)
    def cards(s): return [('Put it in places', f'{h2(s.x)} has ones, tenths and hundredths.', place.places([(s.x, 2)], 40, h=50)), ('Find the place', f'We have the other 2 parts. The {{y:{s.N}}} are missing.', brk(h2(s.x), s.ps, s.i)), ('Write the value', f'{s.g} {s.N} is {{y:{s.a}}}. {{g:✓}}', s.figs()[1])], f'The missing part is <b>not</b> {s.g}. It is {s.g} {s.N}.' if s.i else 'The ones are before the point.', f'“{h2(s.x)} is ' + ', '.join(s.ps[:2]) + f' and {s.ps[2]}.”'


# ------------------------------------------------------------------ halves and fourths as decimals
class Hf(G):
    """a number in hundredths and its fraction; back = decimal to fraction"""
    q = True; HF = {25: '1/4', 50: '1/2', 75: '3/4'}
    def __init__(s, x, back=False): s.x, s.bk = x, back; w, r = divmod(x, 100); s.w, s.r = w, r; s.f = s.HF.get(r); s.fr = s.f or f'{r}/100'; s.F = (f'{w} ' if w else '') + s.fr; s.dc = h2(x); s.a = s.F if back else s.dc; s.Q = s.dc if back else s.F; s.e = s.Q; s.title = 'Decimal to fraction' if back else 'Fraction to decimal'
    def key(s): return s.x
    def text(s): return f'Write {s.F} as a decimal.' if not s.bk else f'Write {s.dc} as a {"mixed number" if s.w else "fraction"}.' + (' Use halves or fourths.' if s.f else '')
    def show(s): return s.text().replace(s.Q, f'{{b:{s.Q}}}')
    def sq(s): return s.text().replace(' Use halves or fourths.', '')
    def fin(s): return f'{s.Q} = {s.a}'
    def said(s): return f'{s.Q} = [{s.a}].'
    def how(s):
        h = f'{s.r}/100'
        if s.bk: return [f'Read the decimal: {f"{s.w} and " if s.w else ""}[[{s.r}]] hundredths', f'See the equal parts: [[{s.fr}]]', f'Write the fraction: [[{s.F}]]']
        return [f'Shade the fraction: {s.fr}', f'Count the squares: [[{s.r}]] out of 100', f'Write the decimal: [[{s.dc}]]']
    def say(s): return f'{s.fr} of 100 is {s.r}. / {s.r} hundredths is {h2(s.r)}.' if s.f else f'{s.r} hundredths is {h2(s.r)}.'
    def cv(s): return (['Take a hundred square. It is 1 whole.', f'Cover {s.r} squares{f" for {s.fr}" if s.f else ""}.', 'Say the fraction and the decimal.'], ['Draw a hundred square.', f'Shade {s.r} squares.' + (f' That is {s.fr}.' if s.f else ''), 'Write the fraction and the decimal.'])
    def tools(s):
        pv = D_('pvchart', cols=['O', 't', 'h'], digits=f'{s.x / 100:.2f}'); g = D_('decimalgrid', shaded=s.x)
        if s.bk and s.w: return [pv, D_('zoomline', n=s.dc, **{'from': s.w}, to=s.w + 1, levels=2)]
        return [g, pv] + ([D_('fractionbar', den=int(s.f[-1]), shaded=s.x * int(s.f[-1]) // 100, bars=s.w + 1)] if s.f and not s.bk else [])
    def sqr(s, x=14, y=20, z=96): return place.grid(x, y, z, s.r)
    def pic0(s): return f'<g transform="translate(66 4) scale(.9)">{place.grid(0, 0, 100, s.r)}</g>'
    def figs(s): W = f'{s.w} and' if s.w else ''; g = lambda t: s.sqr(6, 24, 92) + (tx(108, 60, W, 16, '#111', 'start') if W else '') + (put(166, 76, t, 26, BL) if t else tx(166, 86, '?', 30)); return g(''), s.sqr(6, 24, 92) + put(136, 72, s.F, 21, BL) + tx(166, 80, '=', 20) + tx(196, 79, s.dc, 19, OR)
    def cards(s):
        h = f'{s.r}/100'; d = s.fr[-1]
        if s.bk: return [('Read the decimal', f'{{b:{s.dc}}} is {{b:{s.r} hundredths}}.', s.sqr(62, 18, 100)), ('See the equal parts', f'{s.r} out of 100 squares is {{o:{s.fr}}} of the square.', s.sqr(8, 20, 100) + put(132, 72, h, 19, BL) + tx(166, 80, '=', 20) + put(194, 72, s.fr, 24, OR)), ('Write the fraction', f'{{b:{s.dc}}} = {{y:{s.F}}}. {{g:✓}}', put(60, 70, s.dc, 30, BL) + tx(112, 80, '=', 28) + put(164, 70, s.F, 32, '#111', True))], f'0.25 is <b>not</b> 2/5. It is 25 hundredths.', f'“{s.dc} is {s.r} hundredths. That is {s.fr}.”'
        return [('Shade the fraction', f'Shade {{b:{s.fr}}} of the hundred square.', s.sqr(8, 20, 100) + put(166, 70, s.fr, 28, BL)), ('Count the squares', f'{{b:{s.r}}} out of 100 squares: {{b:{h}}}.', s.sqr(8, 20, 100) + put(166, 70, h, 28, BL)), ('Write the decimal', f'{{b:{s.r} hundredths}} is {{y:{s.dc}}}. {{g:✓}}', put(56, 70, s.fr, 32, BL) + tx(100, 80, '=', 28) + put(158, 70, s.dc, 32, '#111', True))], f'1/4 is <b>not</b> 1.4 or 0.4. It is 25 hundredths.', f'“{s.fr} is {s.r} hundredths. I write {s.dc}.”'
class Hw(G):
    """a story about 1 whole (or 2): the part, or what is left"""
    q = True; title = 'Solve a word problem'
    def __init__(s, t): s.t = t; s.f, s.left, s.u, s.W = t[2], t[3], t[4], t[5]; s.p = dict((b, a) for a, b in Hf.HF.items())[s.f]; s.v = s.W * 100 - s.p if s.left else s.p; m = lambda v: f'{v / 100:.2f}' if s.u == 'QR' else h2(v); s.P = m(s.p); s.R = m(s.v); s.a = un(s.R, s.u) if s.u != 'QR' else 'QR ' + s.R; s.e = f'{s.W} {M} {s.P}' if s.left else s.f
    def key(s): return 's', s.t[0]
    def text(s): return s.t[0] + ' ' + s.t[1]
    def show(s): return s.t[0].replace(s.f, f'{{b:{s.f}}}') + ' {y:' + s.t[1] + '}'
    def sq(s): return s.e + ' = ?' if s.left else f'Write {s.f} as a decimal.'
    def fin(s): return f'{s.e} = {s.a}'
    def said(s): return f'{s.f} is {s.P}. / The answer is [{s.a}].'
    def how(s): return [f'Draw 1 whole: shade {s.f}', f'Write the decimal: [[{s.P}]]', 'Answer the question: ' + (f'{s.W} {M} {s.P} = ' if s.left else '') + f'[[{s.a}]]']
    def say(s): return f'{s.f} is {s.p} hundredths. / That is {s.P}.' + (' / I subtract to find what is left.' if s.left else '')
    def cv(s): return ([f'Take a hundred square for 1.', f'Cover {s.p} squares for {s.f}.', 'Count the covered squares' + (' and the rest.' if s.left else '.')], [f'Draw a bar for 1. Cut it into {s.f[-1]} equal parts.', f'Shade {s.f}.', 'Write the part as a decimal.'])
    def tools(s): return ([D_('partwhole', whole=str(s.W), parts=[s.P, '?'], answer=s.R)] if s.left else []) + ([D_('decimalgrid', shaded=s.p)] if not s.left or s.W == 1 else [D_('barmodel', mode='partwhole', whole=s.W, parts=[s.p / 100, '?'], answer=s.v / 100)]) + ([] if s.left else [D_('fractionstrips', dens=[1, int(s.f[-1])], shade={s.f[-1]: int(s.f[0])})])
    def bar(s, q=0):
        n = int(s.f[-1]); k = int(s.f[0]); w = 200 / s.W; o = parts(10, 44, w, 40, n, [B5] * k + ['#fff'] * (n - k)) + (rect(10 + w, 200 - w, 44, 40, '#fff', '1') if s.W > 1 else ''); x = 10 + w * k / n
        return o + top(10, 210, 38, f'QR {s.W}' if s.u == 'QR' else f'{s.W} {s.u}') + (put((10 + x) / 2, 104, s.f if not q else s.P, 18, BL, q and not s.left) + (tx(round((x + 210) / 2, 1), 111, '?' if q < 2 else s.R, 18, OR) if s.left else ''))
    def figs(s): return s.bar(), s.bar(2)
    def cards(s): return [('Draw 1 whole', f'The whole is {s.a.split()[0] + " " if s.u == "QR" else ""}{s.W}{"" if s.u == "QR" else " " + s.u}. Shade {{b:{s.f}}}.', s.bar()), ('Write the decimal', f'{{b:{s.f}}} is {{b:{s.p} hundredths}}. That is {{b:{s.P}}}.', place.grid(8, 20, 100, s.p) + put(166, 70, s.P, 26, BL)), ('Answer the question', (f'We need what is left. {s.W} {M} {{b:{s.P}}} = {{o:{s.R}}}. ' if s.left else 'We need the shaded part. ') + f'The answer is {{y:{s.a}}}. {{g:✓}}', s.bar(2))], f'Read the question again. It asks for what is <b>{"left" if s.left else "used"}</b>.', f'“{s.f} is {s.P}. The answer is {s.a}.”'


# ------------------------------------------------------------------ improper fractions, numerators
class Fo(G):
    """how many parts are in w wholes?"""
    q = True; title = 'Count the parts in the wholes'
    def __init__(s, w, d): s.w, s.d, s.r = w, d, w * d; s.u = PN[d]; s.a = f'{s.r} {s.u}'; s.F_ = f'{s.r}/{d}'; s.e = f'{w} × {d}'
    def key(s): return 'p', s.w, s.d
    def text(s): return f'There are {s.d} {s.u} in 1 whole. How many {s.u} are in {s.w} wholes?'
    def show(s): return f'There are {{b:{s.d}}} {s.u} in 1 whole. {{y:How many {s.u} are in {s.w} wholes?}}'
    def how(s): return [f'Look at 1 whole: [[{s.d}]] {s.u}', f'See all the wholes: [[{s.w}]] wholes', f'Multiply: {s.w} × {s.d} = [[{s.r}]] {s.u}']
    def fin(s): return f'{s.e} = {s.a}'
    def said(s): return f'{s.e} = [{s.r}]. / There are [{s.a}].'
    def say(s): return f'1 whole has {s.d} {s.u}. / I multiply by {s.w} wholes.'
    def cv(s): return ([f'Make {s.w} whole circles with pieces of 1/{s.d}.', 'Count the pieces in 1 circle.', 'Count all the pieces.'], [f'Draw {s.w} bars.', f'Cut each bar into {s.d} equal parts.', 'Count all the parts.'])
    def tools(s): return [D_('equalgroups', groups=s.w, each=s.d, total='?'), D_('barmodel', mode='equal', groups=s.w, each=s.d, total='?', answer=s.r), nline(0, s.w, den=s.d, marks=[s.F_])][:3 if s.d > 2 and s.w < 5 else 2]
    def nums(s, y, all_=False): w = (200 - 8 * (s.w - 1)) / s.w; return ''.join(tx(round(10 + i * (w + 8) + w / 2, 1), y, s.d * (i + 1) if all_ else s.d, 18, OR) for i in range(s.w))
    def pic0(s): return bars(0, s.d, 34, 34, W=s.w)
    def figs(s): return bars(0, s.d, W=s.w), bars(s.r, s.d) + s.nums(112, True)
    def cards(s): return [('Look at 1 whole', f'1 whole has {{b:{s.d} {s.u}}}. {{b:{s.d}/{s.d}}} = 1.', bars(s.d, s.d, W=s.w) + put(110, 114, f'{s.d}/{s.d}', 18, BL)), ('See all the wholes', f'There are {{o:{s.w} wholes}}. Each one has {{b:{s.d}}} parts.', bars(s.r, s.d) + s.nums(112)), ('Multiply', f'{{o:{s.w}}} × {{b:{s.d}}} = {{y:{s.r}}}. So {s.w} wholes = {{y:{s.r}/{s.d}}}. {{g:✓}}', s.figs()[1])], f'Do <b>not</b> add {s.w} and {s.d}. Each whole has {s.d} parts.', f'“{s.w} wholes have {s.a}.”'
class Wh(Fo):
    """how many wholes are in t/d?"""
    title = 'Find the wholes'
    def __init__(s, w, d): Fo.__init__(s, w, d); s.f = f'{s.r}/{d}'; s.a = f'{w} wholes'; s.e = f'{s.r} ÷ {d}'
    def key(s): return 'w', s.w, s.d
    def text(s): return f'How many wholes are in {s.f}?'
    def show(s): return f'How many wholes are in {{b:{s.f}}}?'
    def how(s): return [f'Look at the bottom: [[{s.d}]] {s.u} make 1', f'Make groups: put [[{s.d}]] in each', f'Count the wholes: {s.r} ÷ {s.d} = [[{s.w}]]']
    def fin(s): return f'{s.f} = {s.a}'
    def said(s): return f'{s.f} = [{s.a}].'
    def say(s): return f'{s.d} {s.u} make 1 whole. / I make groups of {s.d}.'
    def cv(s): return ([f'Take {s.r} pieces of 1/{s.d}.', f'Put {s.d} pieces together for each whole.', 'Count the wholes.'], [f'Draw bars with {s.d} equal parts.', f'Shade {s.r} parts.', 'Count the full bars.'])
    def tools(s): return [D_('fractionbar', den=s.d, shaded=s.r, bars=s.w), D_('mixedfrac', num=s.r, den=s.d), D_('barmodel', mode='group', total=s.r, each=s.d, answer=s.w)]
    def pic0(s): return bars(s.r, s.d, 34, 34)
    def figs(s): w = (200 - 8 * (s.w - 1)) / s.w; return bars(s.d, s.d, W=1), bars(s.r, s.d) + ''.join(tx(round(10 + i * (w + 8) + w / 2, 1), 112, i + 1, 18, RE) for i in range(s.w))
    def cards(s): return [('Look at the bottom', f'The bottom is {{o:{s.d}}}. So {{o:{s.d} {s.u}}} make 1 whole.', put(48, 70, s.f, 32, BL) + bars(s.d, s.d, 52, 36, x=94, w=116)), ('Make groups', f'Put the {{b:{s.r}}} parts in groups of {{o:{s.d}}}.', bars(s.r, s.d)), ('Count the wholes', f'{{b:{s.r}}} ÷ {{o:{s.d}}} = {{y:{s.w}}}. {s.f} = {{y:{s.a}}}. {{g:✓}}', s.figs()[1])], f'{s.f} is <b>not</b> {s.r} wholes. The {s.r} counts small parts.', f'“{s.d} {s.u} make 1 whole. {s.r} {s.u} make {s.a}.”'
class Ni(G):
    """w full bars and n more parts: name the improper fraction"""
    q = True; title = 'Name the improper fraction'
    def __init__(s, w, n, d): s.w, s.n, s.d = w, n, d; s.t = w * d + n; s.a = f'{s.t}/{d}'; s.e = s.a
    def key(s): return 'n', s.t, s.d
    def ok(s): return 0 < s.n < s.d
    def z(s, c=False): f = (lambda t, k: f'{{{k}:{t}}}') if c else (lambda t, k: t); return f'Each bar has {s.d} equal parts. {f(pl_(s.w, "bars"), "b")} {"is" if s.w == 1 else "are"} full. {f(s.n, "o")} more {"part is" if s.n == 1 else "parts are"} shaded. ' + f('What improper fraction is shaded?', 'y')
    def text(s): return s.z()
    def show(s): return s.z(True)
    def sq(s): return f'Write {s.w} {s.n}/{s.d} as an improper fraction.'
    def fin(s): return f'The shaded part is {s.a}'
    def said(s): return f'The shaded part is [{s.a}].'
    def how(s): return [f'Count full bars: [[{s.w * s.d}]] parts', f'Add the rest: {s.w * s.d} + {s.n} = [[{s.t}]]', f'Write the fraction: [[{s.a}]]']
    def say(s): return f'Each full bar has {s.d} parts. / I count all the shaded parts. / The bottom stays {s.d}.'
    def cv(s): return ([f'Take strips cut into {PN[s.d]}.', f'Cover {pl_(s.w, "strips")} and {s.n} more part{"s" * (s.n > 1)}.', 'Count all the covered parts.'], [f'Draw {s.w + 1} bars. Cut each one into {s.d} equal parts.', f'Shade {s.w} full bar{"s" * (s.w > 1)} and {s.n} more.', 'Count all the shaded parts.'])
    def tools(s): return [D_('fractionbar', den=s.d, shaded=s.t, bars=s.w + 1), D_('mixedfrac', whole=s.w, num=s.n, den=s.d, show='improper')]
    def C(s): return [B5] * (s.w * s.d) + [O5] * s.n
    def pic0(s): return bars(s.t, s.d, 34, 34, s.C())
    def figs(s): return bars(0, s.d, W=s.w + 1), bars(s.t, s.d, 30, 34, s.C()) + put(110, 100, s.a, 24, '#111', True)
    def cards(s): return [('Count full bars', f'1 bar has {s.d} parts. {{b:{pl_(s.w, "bars")}}} = {{b:{s.w * s.d} parts}}.', bars(s.w * s.d, s.d, W=s.w + 1) + tx(110, 116, f'{s.w * s.d} parts', 18, BL)), ('Add the rest', f'{{b:{s.w * s.d}}} + {{o:{s.n}}} = {{y:{s.t}}} shaded parts.', bars(s.t, s.d, C=s.C()) + tx(110, 116, f'{s.w * s.d} + {s.n} = {s.t}', 18)), ('Write the fraction', f'{{y:{s.t}}} on top. The bottom stays {s.d}: {{y:{s.a}}}. {{g:✓}}', s.figs()[1])], f'The bottom is <b>not</b> {(s.w + 1) * s.d}. 1 whole has {s.d} parts, so the bottom is {s.d}.', f'“I count {s.t} {PN[s.d]}. The top is bigger than the bottom. It is more than 1.”'
class Sh(G):
    """n of d parts are shaded: the shaded part, or the part that is not shaded"""
    q = True
    def __init__(s, n, d, rest=False, t='shape'): s.n, s.d, s.rest, s.t = n, d, rest, t; s.m = d - n if rest else n; s.a = f'{s.m}/{d}'; s.e = s.a; s.title = 'Find the part that is not shaded' if rest else 'Write the shaded fraction'
    def key(s): return 's', s.n, s.d, s.rest
    def ok(s): return 1 < s.n < s.d and s.m > 1 and 2 * s.n != s.d
    def z(s, c=False): f = (lambda t, k: f'{{{k}:{t}}}') if c else (lambda t, k: t); return f'A {s.t} has {f(s.d, "o")} equal parts. {f(s.n, "b")} parts are shaded. ' + f('What fraction is not shaded?' if s.rest else 'What fraction is shaded?', 'y')
    def text(s): return s.z()
    def show(s): return s.z(True)
    def sq(s): return f'1 {M} {s.n}/{s.d} = ?' if s.rest else f'{s.n} of {s.d} parts = ?'
    def fin(s): return f'The part that is not shaded is {s.a}' if s.rest else f'The shaded part is {s.a}'
    def said(s): return f'The fraction is [{s.a}].'
    def how(s): return [f'Count all the parts: [[{s.d}]]', f'Count the rest: {s.d} {M} {s.n} = [[{s.m}]]' if s.rest else f'Count shaded parts: [[{s.n}]]', f'Write the fraction: [[{s.a}]]']
    def say(s): return f'The bottom tells how many equal parts. / The top tells how many parts are {"not " if s.rest else ""}shaded.'
    def cv(s): return ([f'Fold a paper strip into {s.d} equal parts.', f'Color {s.n} parts.', f'Count the parts {"with no color" if s.rest else "with color"}.'], [f'Draw a bar with {s.d} equal parts.', f'Shade {s.n} parts.', f'Write the fraction that is {"not " if s.rest else ""}shaded.'])
    def tools(s): return [D_('fractionbar', den=s.d, shaded=s.n), D_('partwhole', whole='1', parts=[f'{s.n}/{s.d}', '?'], answer=s.a)] if s.rest else [D_('fractionbar', den=s.d, shaded=s.n), D_('fractioncircles', den=s.d, shaded=s.n), D_('fractionstrips', dens=[1, s.d], shade={str(s.d): s.n})]
    def B(s, k=0, y=50): return parts(10, y, 200, 40, s.d, [B5 if k else '#fff'] * s.n + ([O5] * (s.d - s.n) if s.rest and k > 1 else []))
    def pic0(s): return s.B(0, 30)
    def figs(s): return s.B(0), s.B(2, 22) + put(110, 100, s.a, 26, OR if s.rest else BL)
    def cards(s): return [('Count all the parts', f'There are {{o:{s.d}}} equal parts. The bottom number is {{o:{s.d}}}.', s.B(0) + tx(110, 118, f'{s.d} equal parts', 18, OR)), ('Count the rest' if s.rest else 'Count shaded parts', f'{{b:{s.n}}} parts are shaded.' + (f' {s.d} {M} {{b:{s.n}}} = {{y:{s.m}}} are not shaded.' if s.rest else f' The top number is {{b:{s.n}}}.'), s.B(2) + tx(110, 118, f'{s.m} not shaded' if s.rest else f'{s.n} shaded', 18, OR if s.rest else BL)), ('Write the fraction', f'{s.m} out of {s.d} equal parts is {{y:{s.a}}}. {{g:✓}}', s.figs()[1])], (f'The answer is <b>not</b> {s.n}/{s.d}. That is the shaded part.' if s.rest else f'The bottom is <b>not</b> {s.d - s.n}. Count <b>all</b> the parts.'), f'“{s.m} out of {s.d} equal parts. {s.a} is {"not " if s.rest else ""}shaded.”'
class Nu(G):
    """find the non-unit fraction"""
    q = True; title = 'Unit or non-unit'
    def __init__(s, n, d, us, at): s.n, s.d, s.us = n, d, us; s.a = f'{n}/{d}'; s.L = [f'1/{u}' for u in us]; s.L.insert(at, s.a); s.e = s.a
    def key(s): return 'u', s.n, s.d
    def ok(s): return 1 < s.n < s.d and len(set(s.us)) == len(s.us)
    def j(s, L): return ', '.join(L[:-1]) + ' or ' + L[-1]
    def text(s): return f'Which one is the non-unit fraction: {s.j(s.L)}?'
    def show(s): return f'Which one is the {{y:non-unit fraction}}: {s.j(s.L)}?'
    def sq(s): return 'Find the non-unit fraction: ' + ', '.join(s.L)
    def fin(s): return f'{s.a} is the non-unit fraction'
    def said(s): return f'[{s.a}] is the non-unit fraction.'
    def how(s): return ['Look at the top: read each top number', 'Know the 2 names: a unit fraction has [[1]] on top', f'Choose: [[{s.a}]]']
    def say(s): return f'A unit fraction has 1 on top. / {s.a} has {s.n} on top.'
    def cv(s): return (['Make each fraction with fraction pieces.', 'Count the pieces in each one.', 'Which one has more than 1 piece?'], ['Draw a bar for each fraction.', 'Shade the top number of parts.', 'Which bar has more than 1 part shaded?'])
    def tools(s): D = {}; [D.setdefault(x.split('/')[1], int(x.split('/')[0])) for x in sorted(s.L, reverse=True, key=lambda x: int(x.split('/')[0]))]; return [D_('fractionstrips', dens=[1] + sorted(map(int, D)), shade=D), D_('fractionbar', den=s.d, shaded=s.n)]
    def rows(s, C=False): k = len(s.L); h = 24; g = 34 if k == 3 else 44; return ''.join((lambda n, d, y: ('' if C else hl(17, y - 4, 22, 17)) + parts(56, y, 154, h, d, [(O5 if n > 1 else B5) if C else '#fff'] * n) + fr(28, y + 13, n, d, 14, OR if n > 1 and C else '#111'))(*map(int, f.split('/')), 14 + i * g + (8 if k == 2 else 0)) for i, f in enumerate(s.L))
    def figs(s): return s.rows(), s.rows(True)
    def pic0(s): return ''
    def cards(s): return [('Look at the top', 'The top number counts the parts we have.', s.rows()), ('Know the 2 names', 'Unit fraction: {b:1} part. Non-unit fraction: {o:more than 1} part.', s.rows(True)), ('Choose', f'{{o:{s.a}}} has {{o:{s.n}}} on top. It is the {{y:non-unit fraction}}. {{g:✓}}', put(110, 58, s.a, 40, OR, True) + tx(110, 122, f'{s.n} parts of 1/{s.d}', 18))], f'Look at the <b>top</b> number, not the bottom number. A big bottom number does not matter.', f'“{s.n} is on top, so {s.a} is a non-unit fraction.”'


# ------------------------------------------------------------------ ones, tenths and hundredths: like place.py, in this lesson's words
def swap(o): return json.loads(json.dumps(o, ensure_ascii=False).replace('Write in expanded form', 'Break apart a decimal'))
def De(x, done=0, pic=False):
    p = swap(place.expand((x, 2), done=done, pic=pic)); p['prompt'] = f'Break apart {x / 100:.2f}. Write it in expanded form.'; return p


# ------------------------------------------------------------------ the stories
PART = [('Omar has QR 1. Omar spends 1/4 of it.', 'How much money is left?', '1/4', 1, 'QR', 1), ('A ribbon is 1 m long. Reem uses 3/4 of it.', 'How much ribbon does Reem use?', '3/4', 0, 'm', 1), ('A bottle holds 1 L of water. Sara drinks 1/2 of it.', 'How much water is left?', '1/2', 1, 'L', 1), ('Huda has QR 1. Huda saves 1/4 of it.', 'How much money does Huda save?', '1/4', 0, 'QR', 1),
        ('A cake needs 1 kg of flour. Noor has 1/2 of it.', 'How much flour does Noor have?', '1/2', 0, 'kg', 1), ('A path is 1 km long. Ali walks 3/4 of it.', 'How much of the path is left?', '3/4', 1, 'km', 1), ('A pitcher holds 2 L of juice. Aisha pours out 3/4 L.', 'How much juice is left?', '3/4', 1, 'L', 2)]


def lesson(slug, info):
    m = Make(slug); R, r, pick, cyc = m.R, m.r, m.pick, m.cyc; S_ = slug[3:]; p1 = lambda f, g=lambda x: True: prob(pick(f, g))
    if S_ == 'count-beyond-1':
        c1, c2 = cyc([5, 3, 6, 4, 8, 10, 5]), cyc([8, 4, 6, 3, 5, 10, 8])
        def on(): d = c1(); w = int(r.random() < .15); return Cnt(w * d + d - R(1, 3), d)
        def bk(): d = c2(); w = 1 + (r.random() < .2); return Cnt(w * d + R(1, 3), d, 1, True)
        def jp(): d, k = r.choice([(5, 2), (5, 3), (5, 4), (8, 3), (8, 5), (8, 2), (10, 2), (10, 3), (10, 4)]); return Cnt(R(1, 4) * k if r.random() < .5 else R(1, d), d, k)
        far = lambda x: max(x.v); ty = [m.three(on, c=lambda x: x.d == 5 and x.v[2] == 5, order=far), m.three(bk, c=lambda x: x.v[2] == x.d and x.d == 8, order=far), m.three(jp, lambda x: x.v[1] <= x.d < x.v[3], c=lambda x: x.d == 8 and x.k == 3 and x.v[1] < 8 < x.v[2], order=lambda x: x.k)]; ex = [p1(lambda: Cnt(R(6, 8), 8)), p1(jp, lambda x: x.v[1] < x.d < x.v[3])]
    elif S_ == 'flexibly-partition-decimals':
        a = lambda: (lambda x: Fd(x, R(1, x // 10) * 10))(R(31, 99)); b = lambda: (lambda x: F3(x, *r.sample([10, 20, 30, 40, 50], 2)))(R(41, 99)); c = lambda: (lambda x: Fd(x, R(1, x // 10) * 10, True))(R(31, 99)); big = lambda: (lambda x: Fd(x, R(6, x // 10) * 10))(R(111, 199)); L2 = lambda x: x.x % 10
        x = pick(a, lambda x: x.b > 11 and x.b % 10); L = [pick(a, lambda x: L2(x) and x.b < 30) for _ in range(2)] + [pick(a, lambda x: L2(x) and x.b > 11) for _ in range(2)] + [pick(big, lambda x: L2(x) and x.b > 11) for _ in range(2)]
        ty = [m.type(x.title, chA(x), lambda i: prob(L[i], 1 - i, True), lambda i: prob(L[2 + i])), m.three(b, lambda x: L2(x) and x.b < 40, order=lambda x: x.b), m.right(c, lambda x: x.x % 10)]; ex = [p1(a, lambda x: L2(x) and x.b > 11), p1(big, lambda x: L2(x) and x.b > 11)]
    elif S_ == 'fractions-on-a-number-line':
        i1, i2 = cyc([5, 4, 3, 6, 8, 10, 12]), cyc([4, 3, 6, 5, 8, 10, 12]); ar = lambda: Ar(0, 1, r.choice([4, 5, 6, 7, 8, 9, 10]), R(2, 9)); ty = [m.three(lambda: Fi(i1())), m.three(lambda: Mk(i2())), m.three(ar, c=lambda x: x.d == 5 and x.k == 3, order=lambda x: (x.d, x.k))]; ex = [prob(pick(lambda: Fi(7))), p1(ar)]
    elif S_ == 'halves-and-quarters-as-decimals':
        f = cyc([25, 75, 50, r.choice([31, 37, 39, 43, 47]), 150, 225, 175]); g = cyc([25, 75, 50, r.choice([51, 52, 57, 63, 69]), 125, 250, 375]); s1 = pick(lambda: Hf(25)); A = [pick(lambda: Hf(v)) for v in (75, 50, r.choice([31, 37, 39, 43, 47]), 150, 225, 175)]; m.seen.clear(); s2 = pick(lambda: Hf(25, True)); B = [pick(lambda: Hf(v, True)) for v in (50, 75, r.choice([51, 52, 57, 63, 69]), 125, 250, 375)]; W = [Hw(t) for t in PART]
        ty = [m.type(s1.title, chA(s1), lambda i: prob(A[i], 1 - i, True), lambda i: prob(A[2 + i])), m.type(s2.title, chA(s2), lambda i: prob(B[i], 1 - i, True), lambda i: prob(B[2 + i])), m.type(W[0].title, chA(W[0]), lambda i: prob(W[1 + i], 1 - i), lambda i: prob(W[3 + i]))]; ex = [prob(Hf(275)), prob(Hf(350, True))]
    elif S_ == 'number-lines-with-mixed-numbers':
        ar = lambda: (lambda a, d: Ar(a, a + 1, d, R(1, d)))(R(2, 9), r.choice([3, 4, 5, 6, 8, 10])); fa = lambda: (lambda a, d: Ar(a, a + 2, d, d + R(1, d)))(R(1, 7), r.choice([3, 4, 5, 6, 8])); c = cyc([0, 1, 0, 1, 0, 0, 1]); md = lambda: Mid(R(2, 9), R(1, 10), r.choice([4, 6, 8, 10])); half = lambda x: 2 * x.n != x.d
        ty = [m.three(ar, half, c=lambda x: x.d == 5 and x.k == 3, order=lambda x: x.d), m.three(fa, half, c=lambda x: x.d == 4 and x.n == 1, order=lambda x: x.d), m.three(md, lambda x: x.yes == bool(c()), c=lambda x: x.d == 8 and x.n == 3)]; ex = [p1(ar, lambda x: x.d == 6 and x.k == 4), p1(md)]
    elif S_ == 'partition-a-mixed-number':
        D = [3, 4, 5, 6, 7, 8, 9]; c0 = cyc([0, 0, 1, 0, 1, 0, 1])
        def wf(): d = r.choice(D); w = R(2, 9); n = R(1, d); return Pm(w * d + n, *((w * d, d) if not c0() else (n, d, True)))
        def br(): d = r.choice(D); w = R(3, 8); return Pm(w * d + R(1, d), R(1, w) * d, d)
        def sp(): d = r.choice([5, 6, 7, 8, 9, 10]); w = R(1, 7); n = R(3, d); return Pm(w * d + n, w * d + R(1, n), d)
        ty = [m.three(wf, c=lambda x: x.d == 4 and x.x < 16), m.three(br, lambda x: x.b > x.d, c=lambda x: x.d == 5 and x.x < 20 and x.p == 5, order=lambda x: x.x // x.d), m.three(sp, c=lambda x: x.d == 7 and x.x < 21, order=lambda x: x.d)]; ex = [prob(pick(lambda: (lambda n: Pm(12 + n, 12, 3))(R(1, 3)))), p1(br, lambda x: x.b > x.d)]
    elif S_ == 'partition-decimals':
        z = lambda x: '0' in str(x); seen = set(); far = lambda f: next(x for x in iter(lambda: R(111, 999), None) if x % 10 and len(set(str(x))) == 3 and f(x) and x not in seen and not seen.add(x)); full = lambda x: not z(x); K = lambda n, f=full: [far(f) for _ in range(n)]
        a, A = far(full), K(5) + K(1, z); b, B = far(z), K(1) + K(1, z) + K(2) + K(2, z); q = cyc([1, 2, 1, 0, 2, 1, 2]); g = lambda: Ms(R(123, 999), q())
        fd = lambda i: 1 - i; ty = [m.type('Break apart a decimal', swap(place.chE((a, 2))), lambda i: De(A[i], fd(i), True), lambda i: De(A[2 + i])), m.type('Write the number', place.chN((b, 2)), lambda i: place.compose((B[i], 2), fd(i), True), lambda i: place.compose((B[2 + i], 2))), m.three(g, lambda x: x.x not in seen)]; ex = [De(far(full)), prob(pick(lambda: Ms(R(123, 999), 1), lambda x: x.x not in seen))]
    elif S_ == 'tenths-on-a-number-line':
        a = lambda: (lambda w: Tn(w, w + 1, R(2, 10)))(R(1, 9)); ct = lambda: Ct(R(1, 9) * 10 + R(7, 10)); wide = lambda: Tn(0, R(2, 8), R(2, 6)); go = lambda x: any(v % 10 == 0 for v in x.v[1:4])
        ty = [m.three(a, c=lambda x: x.A == 1, order=lambda x: x.A), m.three(ct, go, c=lambda x: x.x % 10 == 8, order=lambda x: x.x), m.three(wide, c=lambda x: x.B == 3 and x.k == 3, order=lambda x: x.v)]; ex = [p1(a), p1(ct, go)]
    elif S_ == 'understand-improper-fractions':
        D = [2, 3, 4, 5, 6, 8, 10]; sz = lambda x: x.w * x.d; fo = lambda: Fo(R(2, 6), r.choice(D)); wh = lambda: Wh(R(2, 6), r.choice(D)); ni = lambda: (lambda d: Ni(R(1, 4), R(1, d), d))(r.choice([3, 4, 5, 6, 8])); lo = lambda x: x.r < 31
        ty = [m.three(fo, lo, c=lambda x: x.d == 4 and x.w == 2, order=lambda x: x.r), m.three(wh, lo, c=lambda x: x.d == 3 and x.w == 4, order=lambda x: x.r), m.three(ni, lambda x: x.t < 26, c=lambda x: x.d == 5 and x.w == 2 and x.n == 3, order=lambda x: x.t)]; ex = [p1(fo, lambda x: lo(x) and x.w > 2), p1(ni, lambda x: x.w == 1)]
    else:
        T_ = cyc(['shape', 'bar', 'circle', 'shape', 'square', 'bar', 'flag']); T2 = cyc(['bar', 'shape', 'circle', 'flag', 'bar', 'square', 'shape']); a = lambda: Sh(R(2, 10), r.choice([5, 6, 7, 8, 9, 10]), False, T_()); b = lambda: Sh(R(2, 10), r.choice([5, 6, 7, 8, 9, 10]), True, T2()); k = cyc([2, 1, 1, 2, 2, 2, 2])
        nu = lambda: (lambda d, k: Nu(R(2, d), d, r.sample([2, 3, 4, 5, 6, 7, 8, 9, 10], k), R(0, k + 1)))(r.choice([3, 4, 5, 6, 7, 8, 9, 10]), k()); u = lambda x: len({x.d, *x.us}) == len(x.us) + 1
        ty = [m.three(a, c=lambda x: x.d == 5 and x.n == 2, order=lambda x: x.d), m.three(b, c=lambda x: x.d == 8 and x.n == 3, order=lambda x: x.d), m.three(nu, u, order=lambda x: len(x.us))]; ex = [prob(pick(lambda: Sh(5, 7, False, 'shape'))), p1(b)]
    return m.out(ty, ex, info)


L3 = ['g3-count-beyond-1', 'g3-flexibly-partition-decimals', 'g3-fractions-on-a-number-line', 'g3-halves-and-quarters-as-decimals', 'g3-number-lines-with-mixed-numbers', 'g3-partition-a-mixed-number', 'g3-partition-decimals', 'g3-tenths-on-a-number-line', 'g3-understand-improper-fractions', 'g3-understand-the-numerators-of-non-unit-fractions']
def lessons(): I = index(); return {s: lesson(s, I[s]) for s in L3}


# ------------------------------------------------------------------ the skill pages (skill.py): new problems for each type
def skill_more():
    more = [('Saad has QR 1. Saad spends 3/4 of it.', 'How much money is left?', '3/4', 1, 'QR', 1), ('A rope is 1 m long. Ali cuts off 1/4 of it.', 'How much rope is left?', '1/4', 1, 'm', 1), ('A jug holds 1 L of milk. Huda pours out 3/4 of it.', 'How much milk does Huda pour out?', '3/4', 0, 'L', 1),
            ('A bag has 1 kg of rice. Noor uses 1/4 of it.', 'How much rice does Noor use?', '1/4', 0, 'kg', 1), ('A road is 1 km long. Sara runs 1/2 of it.', 'How far does Sara run?', '1/2', 0, 'km', 1), ('Reem has QR 2. Reem spends QR 1/2.', 'How much money is left?', '1/2', 1, 'QR', 2)]
    return {'g3-fractions-on-a-number-line': [again([prob(Fi(d)) for d in (2, 9, 6, 7, 3, 8)]), again([prob(Mk(d)) for d in (2, 7, 9, 5, 8, 6)]), []],
            'g3-halves-and-quarters-as-decimals': [[], [], [prob(Hw(t)) for t in more]]}
