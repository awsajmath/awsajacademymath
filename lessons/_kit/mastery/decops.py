"""Mastery Practice: add, subtract, multiply and divide decimals, and bar model word problems, Grades 3 to 5 (11 lessons).
Every number is a Decimal, so nothing is rounded. A class = one kind of problem: its steps, tools, pictures, chart and usual mistake.
LIST says each lesson's kinds; the numbers are picked by the lesson's own name."""
import random
from decimal import Decimal as D
from draw import *
from content import Pn as P, M
import column
from column import WHO, index
from decimals import summed, vs, chartR, grid as square

def n(x): x = D(x); s = format(x.normalize(), 'f'); w, _, r = s.partition('.'); return f'{int(w):,}' + ('.' + r if r else '')
def fl(x): v = float(x); return int(v) if v == int(v) else v
def pt(x): return max(0, -D(x).normalize().as_tuple().exponent)          # how many digits after the point
NM = {0: 'ones', 1: 'tenths', 2: 'hundredths', 3: 'thousandths'}
def nm(k, p): return NM[p] if k != 1 else NM[p][:-1]
def fig(p, a, b): p['fig'] = [svg(130, a), svg(130, b)]; return p
def lines(*r, z=26, y=44, g=42):
    """lines of text, each (text, color[, yellow])"""
    o = ''
    for i, t in enumerate(r):
        k = min(z, 205 / max(1, len(t[0])) / .53); Y = y + i * g
        if len(t) > 2: w = min(216, len(t[0]) * k * .56 + 14); o += hl(110 - w / 2, Y - k * .92, w, k * 1.28)
        o += tx(110, Y, t[0], round(k, 1), t[1])
    return o
def rect(x, w, y, h, c, t='', col='#111', z=19): return f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{c}" stroke="#222" stroke-width="1.6"/>' + (tx(round(x + w / 2, 1), y + h / 2 + z * .36, t, z, col) if t else '')
def top(x1, x2, y, t, z=18, c='#111', q=False): m = (x1 + x2) / 2; w = len(t) * z * .58 + 8; return f'<path d="M{x1:.1f} {y} v-7 h{x2 - x1:.1f} v7" fill="none" stroke="#111" stroke-width="1.8"/>' + (hl(m - w / 2, y - 12 - z, w, z * 1.25) if q else '') + tx(m, y - 12, t, z, c)
def two_bar(a, b, whole, y=54, q=None):
    """a bar with 2 parts; q = 'a', 'b' or 'w': the part we do not know"""
    s = float(D(a) + D(b)); k = max(56, min(144, 200 * float(a) / s)); t = lambda v, w: '?' if q == w else n(v)
    return rect(10, k, y, 38, YE if q == 'a' else LB, t(a, 'a'), BL if q != 'a' else '#111') + rect(10 + k, 200 - k, y, 38, YE if q == 'b' else LO, t(b, 'b'), OR if q != 'b' else '#111') + top(10, 210, y - 6, t(whole, 'w'), q=q == 'w')
def equal_bar(k, each, whole, y=54, q=None):
    c = 200 / k; t = '?' if q == 'e' else n(each); z = min(19, c / len(t) * 1.55)
    return ''.join(rect(10 + i * c, c, y, 38, YE if q == 'e' else LB, t if z >= 9 or not i else '', '#111' if q == 'e' else BL, max(9, z)) for i in range(k)) + top(10, 210, y - 6, '?' if q == 'w' else n(whole), q=q == 'w') + tx(110, y + 60, f'{k} equal parts', 16, OR)
def hops(p, y=74, lab=True, ends=()):
    """a number line with jumps through the points p; the numbers under the line"""
    a, b = float(min(p)), float(max(p)); d = b - a; X = lambda v: 24 + 172 * (float(v) - a) / d; o = f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>'
    for i, v in enumerate(p):
        o += f'<path d="M{X(v):.1f} {y - 7}v14" stroke="#222" stroke-width="2.2"/>'
        if i in ends: o += hl(X(v) - 19, y + 11, 38, 24)
        o += tx(round(X(v), 1), y + 30, n(v), 17, BL if not i else '#111')
        if i: u = p[i - 1]; o += arc(round(X(u), 1), round(X(v), 1), y - 8, True, ('+' if v > u else M) + n(abs(v - u)) if lab else '', OR)
    return o


# ------------------------------------------------------------------ what every kind has
class K:
    q = False; swhy = 'I solve it myself. / Then I compare.'
    def text(s): return f'{s.e} ='
    def sq(s): return f'{s.e} = ?'
    def fin(s): return f'{s.e} = {s.a}'
    def pic0(s): return ''
    def drawn(s): return ''          # what step 1 draws, as on the chart: in Work here when step 1 is ticked
    def key(s): return s.e
    def ok(s): return True

def prob(s, done=0, pic=False):
    p = P(s.text(), s.how(), s.a, s.tools(), (s.say(), f'{s.fin()[:-len(s.a)]}[{s.a}].' if s.fin().endswith(s.a) else s.fin() + '.'), s.cv(), q=s.q, done=done, pic=svg(130, s.drawn()) if done and s.drawn() else svg(100, s.pic0()) if pic and s.pic0() else '')
    return fig(summed(p, s.sq(), s.a, s.fin() + '.'), *s.figs())
def right(s, who, ok, done=0):
    w, why = s.wrong(); assert w != s.a and s.a, s.e; y = 'My answer is the same.' if ok else f'{who} {why}.'; eqn = lambda v: s.fin().replace(f'= {s.a}', f'= {v}') if s.fin().endswith(s.a) else s.fill(v)
    p = P(f'{who} says {eqn(s.a if ok else w)}. Is {who} right?', [f'Solve it{"" if "/" in s.a else " yourself"}: {eqn("[[" + s.a + "]]")}', 'Compare: [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{y}]]'], f'Yes. {eqn(s.a)}.' if ok else f'No. {eqn(s.a)}. {y}',
          s.tools(), (s.swhy, f'{eqn("[" + s.a + "]")}. / {who} is [{"right" if ok else "not right"}].'), s.cv(), q=True, done=done, pic=svg(130, s.figs()[1]) if done and type(s).__module__ == __name__ else '')
    return fig(summed(p, s.sq(), s.a, f'So {eqn(s.a)}. {who} is {"right" if ok else "not right"}.'), *s.figs())
def chR(s):
    w, why = s.wrong(); eqn = lambda v: s.fin().replace(f'= {s.a}', f'= {v}') if s.fin().endswith(s.a) else s.fill(v); t = eqn(s.a)
    f = lambda v: (0, *map(int, v.split('/')))
    if '/' in s.a:                               # stacked fractions
        i = [('+' if k == '+' else (*f(k), '#0D47A1')) for k in s.e.split()] + ['=', (*f(s.a), '#0D47A1')]
        return chartR(eq(46, i, 15, 128, 160), eqn(w), why, s.fix, s.figs()[1], tx(30, 48, 'Omar', 17) + mx(116, 40, *f(w), 24, RE, YE, YE) + tx(30, 114, 'Me', 17) + mx(116, 106, *f(s.a), 24, BL, YE, YE) + tx(188, 80, '✗', 34, RE), first='Solve it')
    return chartR(tx(122, 48, t, min(17, 158 / len(t) / .53), '#0D47A1'), eqn(w), why, s.fix, s.figs()[1], vs(w, s.a))
def chA(s): c, bad, sy = s.cards(); return chart(s.title, s.show(), [(t, w, svg(140, v)) for t, w, v in c], bad, sy)


# ------------------------------------------------------------------ past 1: make 1 first
class Up(K):
    title = 'Make 1, then add'
    def __init__(s, a, b): s.A, s.B = D(a), D(b); s.r = s.A + s.B; s.x = 1 - s.A; s.y = s.r - 1; s.a = n(s.r); s.e = f'{n(a)} + {n(b)}'
    def show(s): return s.e
    def ok(s): return s.A < 1 and s.B < 1 and s.r > 1 and s.A >= s.B and s.y > 0
    def how(s): return [f'Make 1: {n(s.A)} + [[{n(s.x)}]] = 1', f'Split the second number: {n(s.B)} = {n(s.x)} + [[{n(s.y)}]]', f'Add what is left: 1 + {n(s.y)} = [[{s.a}]]']
    def say(s): return f'{n(s.A)} needs {n(s.x)} to make 1. / Then I add the {n(s.y)} that is left.'
    def cv(s): return ([f'Show {n(s.A)} on a strip or a square.', f'Show {n(s.B)} in a new color. Fill the first one to make 1.', 'Count what is left.'], [f'Draw a number line from 0 to 2. Start at {n(s.A)}.', f'Jump {n(s.x)} to 1.', f'Jump {n(s.y)} more.'])
    def tools(s): p = max(pt(s.A), pt(s.B)); return [dict(k='numberline', **{'from': 0}, to=2, step=.1, decimals=p, labels=[0, 1, 2], jumps=[[fl(s.A), 1, '+' + n(s.x)], [1, fl(s.r), '+' + n(s.y)]]), dict(k='column', op='+', a=n(s.A), b=n(s.B), mode='steps'), dict(k='barmodel', mode='partwhole', whole='?', parts=[fl(s.A), fl(s.B)], answer=fl(s.r))]
    def drawn(s): return hops([s.A, D(1)], ends=(1,))
    def figs(s): return hops([s.A, D(1)]), hops([s.A, D(1), s.r], ends=(2,))
    def cards(s):
        A, B, x, y = n(s.A), n(s.B), n(s.x), n(s.y)
        return [('Make 1', f'{{b:{A}}} needs {{y:{x}}} more to make 1.', hops([s.A, D(1)], ends=(1,))), ('Split the second number', f'{{o:{B}}} is {{y:{x}}} and {{r:{y}}}.', bond(110, 34, B, x, y, OR, BL, RE, 46, 24, 18)), ('Add what is left', f'1 + {{r:{y}}} = {{y:{s.a}}}. {{g:✓}}', hops([s.A, D(1), s.r], ends=(2,)))], f'{s.e} is <b>not</b> {s.wrong()[0]}. 10 {NM[max(pt(s.A), pt(s.B))]} make 1 {"whole" if pt(s.A) < 2 else "tenth"}.', f'“{A} and {x} make 1. Then {y} more: {s.a}.”'
    fix = 'Make 1 whole first.'
    def wrong(s): p = max(pt(s.A), pt(s.B)); k = int((s.A + s.B) * 10 ** p); return (f'0.{k}', 'did not make 1 whole') if p == 1 else (n(s.r - 1), 'forgot the 1 whole')


class Dn(K):
    title = 'Go down to 1, then subtract'
    def __init__(s, a, b): s.A, s.B = D(a), D(b); s.r = s.A - s.B; s.x = s.A - 1; s.y = s.B - s.x; s.a = n(s.r); s.e = f'{n(a)} {M} {n(b)}'
    def show(s): return s.e
    def ok(s): return 1 < s.A < 2 and s.B < 1 and 0 < s.r < 1 and s.y > 0
    def how(s): return [f'Go down to 1: {n(s.A)} {M} [[{n(s.x)}]] = 1', f'Split what you take away: {n(s.B)} = {n(s.x)} + [[{n(s.y)}]]', f'Take away what is left: 1 {M} {n(s.y)} = [[{s.a}]]']
    def say(s): return f'I take away {n(s.x)} to get to 1. / Then I take away {n(s.y)} more.'
    def cv(s): return ([f'Show {n(s.A)} on strips or squares.', f'Take away {n(s.x)}. Now you have 1.', f'Take away {n(s.y)} more.'], [f'Draw a number line from 0 to 2. Start at {n(s.A)}.', f'Jump back {n(s.x)} to 1.', f'Jump back {n(s.y)} more.'])
    def tools(s): p = max(pt(s.A), pt(s.B)); return [dict(k='numberline', **{'from': 0}, to=2, step=.1, decimals=p, labels=[0, 1, 2], jumps=[[fl(s.A), 1, M + n(s.x)], [1, fl(s.r), M + n(s.y)]]), dict(k='column', op='-', a=n(s.A), b=n(s.B), mode='steps'), dict(k='barmodel', mode='partwhole', whole=fl(s.A), parts=[fl(s.B), '?'], answer=fl(s.r))]
    def drawn(s): return hops([s.A, D(1)], ends=(1,))
    def figs(s): return hops([s.A, D(1)]), hops([s.A, D(1), s.r], ends=(2,))
    def cards(s):
        A, B, x, y = n(s.A), n(s.B), n(s.x), n(s.y)
        return [('Go down to 1', f'{{b:{A}}} take away {{y:{x}}} is 1.', hops([s.A, D(1)], ends=(1,))), ('Split what you take away', f'{{o:{B}}} is {{y:{x}}} and {{r:{y}}}.', bond(110, 34, B, x, y, OR, BL, RE, 46, 24, 18)), ('Take away what is left', f'1 {M} {{r:{y}}} = {{y:{s.a}}}. {{g:✓}}', hops([s.A, D(1), s.r], ends=(2,)))], f'{s.e} is <b>not</b> {s.wrong()[0]}. Do not turn the digits around.', f'“First I go down to 1. Then I take away {y} more. {s.e} = {s.a}.”'
    fix = 'Go down to 1 first.'
    def wrong(s): p = max(pt(s.A), pt(s.B)); return n(1 + (s.B - s.x)) if s.B - s.x < 1 else '', 'turned the digits around'


# ------------------------------------------------------------------ tenths and hundredths as fractions
class Ren(K):
    fix = 'Rename the tenths first.'
    def __init__(s, t, h, back=False): s.t, s.h, s.back = t, h, back; s.r = t * 10 + h; s.a = f'{s.r}/100'; s.T, s.H = f'{t}/10', f'{h}/100'; s.e = f'{s.H} + {s.T}' if back else f'{s.T} + {s.H}'; s.title = 'Hundredths plus tenths' if back else 'Tenths plus hundredths'
    def show(s): return s.e
    def key(s): return s.t, s.h
    def ok(s): return s.r < 100 and s.h % 10
    def how(s): return [f'Rename: {s.T} = [[{s.t * 10}/100]]', 'Add: ' + (f'{s.H} + {s.t * 10}/100' if s.back else f'{s.t * 10}/100 + {s.H}') + f' = [[{s.a}]]', f'Check: ' + (f'{n(D(s.h) / 100)} + {n(D(s.t) / 10)}' if s.back else f'{n(D(s.t) / 10)} + {n(D(s.h) / 100)}') + f' = [[{n(D(s.r) / 100)}]]']
    def say(s): return f'1 tenth is 10 hundredths. / So {s.t} tenths is {s.t * 10} hundredths.'
    def cv(s): return ([f'Color {s.t} full columns on a hundred square.', f'Color {s.h} more small squares.', 'Count all the hundredths.'], ['Draw a hundred square.', f'Shade {s.t} columns: {s.t * 10} hundredths.', f'Shade {s.h} more.'])
    def tools(s): return [dict(k='decimalgrid', shaded=s.t * 10, shaded2=s.h), dict(k='fractionbar', den=100, shaded=s.r), dict(k='fractionstrips', dens=[10, 100], shade={'10': s.t})]
    def sq2(s, x, y, z, b): q = z / 10; return ''.join(f'<rect x="{x + (i // 10) * q:.1f}" y="{y + (i % 10) * q:.1f}" width="{q:.1f}" height="{q:.1f}" fill="{B5 if i < s.t * 10 else O5 if b and i < s.r else "#fff"}" stroke="#444" stroke-width=".8"/>' for i in range(100)) + f'<rect x="{x}" y="{y}" width="{z}" height="{z}" fill="none" stroke="#111" stroke-width="1.8"/>'
    def figs(s): return s.sq2(56, 10, 108, False), s.sq2(14, 12, 104, True) + mx(168, 62, 0, s.r, 100, 28, '#111', YE)
    def drawn(s): return eq(66, [(0, s.t, 10, BL), '=', (0, s.t * 10, 100, BL, YE, YE)], 32) + tx(110, 16, '× 10', 17, RE) + arr(84, 23, 140, 23) + tx(110, 128, '× 10', 17, RE) + arr(84, 111, 140, 111)
    def cards(s):
        return [('Rename', f'1 tenth is 10 hundredths. {{b:{s.T}}} = {{b:{s.t * 10}/100}}.', eq(70, [(0, s.t, 10, BL), '=', (0, s.t * 10, 100, BL, YE, YE)], 32) + tx(110, 18, '× 10', 17, RE) + arr(84, 26, 140, 26) + tx(110, 134, '× 10', 17, RE) + arr(84, 116, 140, 116)),
                ('Add', f'{{b:{s.t} columns}} and {{o:{s.h} small square{"s" * (s.h > 1)}}}: {{b:{s.t * 10}}} + {{o:{s.h}}} = {{y:{s.r}}} hundredths.', s.sq2(14, 14, 112, True) + mx(172, 70, 0, s.r, 100, 30, '#111', YE)),
                ('Check', f'{{b:{s.t} tenths}} is {{b:{n(D(s.t) / 10)}}}. {{o:{s.h} hundredth{"s" * (s.h > 1)}}} is {{o:{n(D(s.h) / 100)}}}. {{g:✓}}', lines((f'{n(D(s.h) / 100)} + {n(D(s.t) / 10)}' if s.back else f'{n(D(s.t) / 10)} + {n(D(s.h) / 100)}', '#111'), (f'= {n(D(s.r) / 100)}', '#111', 1), z=28, y=54, g=52))], f'{s.e} is <b>not</b> {s.t + s.h}/100. Rename the tenths before you add.', f'“{s.t} tenths is {s.t * 10} hundredths. {s.t * 10} and {s.h} make {s.r} hundredths.”'
    def wrong(s): return f'{s.t + s.h}/100', 'did not rename the tenths'


# ------------------------------------------------------------------ quick ways
class Jump(K):
    title = 'Jump the decimal part, then the ones'
    def __init__(s, a, b, o): s.A, s.B, s.o = D(a), D(b), o; k = 1 if o == '+' else -1; s.w = D(int(s.B)); s.f = s.B - s.w; s.m = s.A + k * s.f; s.r = s.A + k * s.B; s.a = n(s.r); s.S = '+' if o == '+' else M; s.e = f'{n(a)} {s.S} {n(b)}'; s.k = k      # the smallest part first (Ana, 28 Dec)
    def show(s): return s.e
    def ok(s): return s.f > 0 and s.w > 0 and s.r > 0 and s.m > 0
    def how(s): W = 'Add' if s.k > 0 else 'Take away'; return [f'Split the second number: {n(s.B)} = {n(s.w)} + [[{n(s.f)}]]', f'{W} the decimal part: {n(s.A)} {s.S} {n(s.f)} = [[{n(s.m)}]]', f'{W} the ones: {n(s.m)} {s.S} {n(s.w)} = [[{s.a}]]']
    def drawn(s): return bond(110, 34, n(s.B), n(s.w), n(s.f), OR, OR, RE, 46, 24, 18).replace(YE, LO)
    def say(s): return f'{n(s.B)} is {n(s.w)} and {n(s.f)}. / I {"add" if s.k > 0 else "take away"} the decimal part first.'
    def cv(s): return ([f'Make {n(s.A)} with place value counters.', f'{"Add" if s.k > 0 else "Take away"} {n(s.f)}.', f'{"Add" if s.k > 0 else "Take away"} {n(s.w)}.'], [f'Draw a number line. Start at {n(s.A)}.', f'Jump {"" if s.k > 0 else "back "}{n(s.f)}.', f'Jump {"" if s.k > 0 else "back "}{n(s.w)}.'])
    def tools(s): lo, hi = int(min(s.A, s.r)), int(max(s.A, s.r)) + 1; p = max(pt(s.A), pt(s.B)); return [dict(k='numberline', **{'from': lo}, to=hi, step=1 if hi - lo > 2 else .5, decimals=p, labels='ends', jumps=[[fl(s.A), fl(s.m), s.S + n(s.f)], [fl(s.m), fl(s.r), s.S + n(s.w)]]), dict(k='column', op=s.o, a=n(s.A), b=n(s.B), mode='steps'), dict(k='barmodel', mode='partwhole', whole='?', parts=[fl(s.A), fl(s.B)], answer=fl(s.r)) if s.k > 0 else dict(k='barmodel', mode='partwhole', whole=fl(s.A), parts=[fl(s.B), '?'], answer=fl(s.r))]
    def path(s, j): L = [s.A, s.m, s.r][:j + 1]; return s.line(L)
    def line(s, L, y=74):
        x = [30, 102, 194] if s.k > 0 else [194, 122, 26]; o = f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>'          # an open number line: the small jump stays readable
        for i, v in enumerate(L): o += f'<path d="M{x[i]} {y - 7}v14" stroke="#222" stroke-width="2.2"/>' + (hl(x[i] - 24, y + 11, 48, 24) if i == 2 else '') + tx(x[i], y + 30, n(v), 18, BL if not i else '#111') + (arc(x[i - 1], x[i], y - 8, True, s.S + n([0, s.f, s.w][i]), RE if i < 2 else OR) if i else '')
        return o
    def figs(s): return s.path(0), s.path(2)
    def cards(s):
        B, w, f = n(s.B), n(s.w), n(s.f); W = 'Add' if s.k > 0 else 'Take away'
        return [('Split the second number', f'{{o:{B}}} is {{o:{w}}} and {{r:{f}}}.', bond(110, 34, B, w, f, OR, OR, RE, 46, 24, 18).replace(YE, LO)), (f'{W} the decimal part', f'{{b:{n(s.A)}}} {s.S} {{r:{f}}} = {{y:{n(s.m)}}}.', s.path(1)), (f'{W} the ones', f'{n(s.m)} {s.S} {{o:{w}}} = {{y:{s.a}}}. {{g:✓}}', s.path(2))], f'Do not stop at {n(s.m)}. {W} the {w} too.', f'“{W} {f}, then {w}. {s.e} = {s.a}.”'
    fix = 'Jump the decimal part, then the ones.'
    def wrong(s): return n(s.A + s.k * s.w), f'forgot the {n(s.f)}'


class Near(K):
    title = 'Round, then fix'
    def __init__(s, a, b, o): s.A, s.B, s.o = D(a), D(b), o; s.k = 1 if o == '+' else -1; s.N = D(int(s.B) + 1); s.d = s.N - s.B; s.m = s.A + s.k * s.N; s.r = s.A + s.k * s.B; s.a = n(s.r); s.S = '+' if o == '+' else M; s.e = f'{n(a)} {s.S} {n(b)}'; s.V = M if s.k > 0 else '+'
    def show(s): return s.e
    def ok(s): return s.m > 0
    def how(s): return [f'Round the hard number: {n(s.B)} is close to [[{n(s.N)}]]', f'Use the easy number: {n(s.A)} {s.S} {n(s.N)} = [[{n(s.m)}]]', f'Fix it: {n(s.m)} {s.V} {n(s.d)} = [[{s.a}]]']
    def say(s): return f'{n(s.B)} is close to {n(s.N)}. / I {"added" if s.k > 0 else "took away"} {n(s.d)} too much, / so I {"take it away" if s.k > 0 else "add it back"}.'
    def cv(s): return ([f'Make {n(s.A)} with place value counters.', f'{"Add" if s.k > 0 else "Take away"} {n(s.N)}.', f'{"Take away" if s.k > 0 else "Put back"} {n(s.d)}.'], [f'Draw a number line. Start at {n(s.A)}.', f'Jump {"" if s.k > 0 else "back "}{n(s.N)}.', f'Jump {"back " if s.k > 0 else "on "}{n(s.d)}.'])
    def tools(s): lo, hi = int(min(s.A, s.m)), int(max(s.A, s.m)) + 1; return [dict(k='column', op=s.o, a=n(s.A), b=n(s.B), mode='steps'), dict(k='numberline', **{'from': lo}, to=hi, step=1 if hi - lo > 2 else .5, decimals=2, labels='ends', jumps=[[fl(s.A), fl(s.m), s.S + n(s.N)], [fl(s.m), fl(s.r), s.V + n(s.d)]]), dict(k='barmodel', mode='partwhole', whole='?', parts=[fl(s.A), fl(s.B)], answer=fl(s.r)) if s.k > 0 else dict(k='barmodel', mode='partwhole', whole=fl(s.A), parts=[fl(s.B), '?'], answer=fl(s.r))]
    def line(s, j, y=74):
        x = [28, 188, 150] if s.k > 0 else [192, 30, 70]; o = f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>'
        for i, v in enumerate([s.A, s.m, s.r][:j + 1]):
            o += f'<path d="M{x[i]} {y - 7}v14" stroke="#222" stroke-width="2.2"/>'
            if i == 2: o += hl(x[2] - 26, y + 34, 52, 24) + tx(x[2], y + 53, n(v), 18) + arr(x[2], y + 8, x[2], y + 32, RE) + tx(x[2] + (-34 if s.k > 0 else 36), y + 27, s.V + n(s.d), 15, RE)
            else: o += tx(x[i], y + 27, n(v), 18, BL if not i else '#111')
            if i == 1: o += arc(x[0], x[1], y - 8, True, s.S + n(s.N), OR)
        return o
    def figs(s): return s.line(0), s.line(2)
    def cards(s):
        B, N, d = n(s.B), n(s.N), n(s.d); W = 'Add' if s.k > 0 else 'Subtract'
        return [('Round the hard number', f'{{o:{B}}} is only {{r:{d}}} less than {{y:{N}}}.', lines((B, OR), (f'+ {d} = {N}', RE), z=32, y=56, g=48)), ('Use the easy number', f'{W}: {{b:{n(s.A)}}} {s.S} {{y:{N}}} = {n(s.m)}.', s.line(1)), ('Fix it', f'I {"added" if s.k > 0 else "took away"} {{r:{d}}} too much. {"Take it away" if s.k > 0 else "Add it back"}: {{y:{s.a}}}. {{g:✓}}', s.line(2))], f'Do not stop at {n(s.m)}. Fix the {d}.', f'“{B} is close to {N}. I fix the {d} at the end.”'
    fix = 'Round, then fix.'
    def wrong(s): return n(s.m), f'did not fix the {n(s.d)}'


# ------------------------------------------------------------------ × and ÷ by 10, 100, 1,000 with a missing number
class Pow(K):
    title = 'Find the missing 10, 100 or 1,000'; q = False
    def __init__(s, x, k, o): s.x, s.k, s.o = D(x), k, o; s.p = 10 ** k; s.y = s.x * s.p if o == '×' else s.x / s.p; s.a = n(s.p); s.e = f'{n(s.x)} {o} ___ = {n(s.y)}'; s.W = 'left' if o == '×' else 'right'; s.pl = f'{k} place' + ('' if k == 1 else 's')
    def show(s): return s.e
    def ok(s): return pt(s.y) < 4 and s.y < 100000
    def text(s): return s.e
    def sq(s): return s.e.replace('___', '?')
    def fill(s, v): return f'{n(s.x)} {s.o} {v} = {n(s.y)}'
    def fin(s): return s.fill(s.a) + ''
    def how(s): return [f'Write both numbers in places: {n(s.x)} and {n(s.y)}', f'Count the places: [[{s.k}]] to the {s.W}', f'Name the number: {s.pl} {s.W} is {s.o} [[{s.a}]]']
    def drawn(s): return s.table()
    def say(s): return f'The digits moved {s.pl} to the {s.W}. / So I {"multiply" if s.o == "×" else "divide"} by {s.a}.'
    def cv(s): return ([f'Make {n(s.x)} with number cards on a place value chart.', f'Move the digits to make {n(s.y)}.', 'Count the places.'], ['Draw a place value chart.', f'Write {n(s.x)}. Write {n(s.y)} under it.', 'Count how many places the digits moved.'])
    def ch(s): return dict(k='pvchart', cols=[c for i, c in s.span()], digits=n(s.x).replace(',', ''))
    def span(s): L = (s.x, s.y); t = max(len(str(int(v))) for v in L) - 1; b = max(pt(v) for v in L); return [(i, {5: 'HTh', 4: 'TTh', 3: 'Th', 2: 'H', 1: 'T', 0: 'O', -1: 't', -2: 'h', -3: 'th'}[i]) for i in range(t, -b - 1, -1)]
    def tools(s): f = f'{n(s.x)} {s.o} {s.a}'.replace(',', ''); return [s.ch(), dict(k='pvslide', n=n(s.x).replace(',', ''), op=s.o, by=s.p)]
    def table(s, two=True, y=20, h=40, A=None):
        S = s.span(); N = len(S); w = min(44, 200 / N); g = 8 if S[-1][0] < 0 else 0; x0 = 110 - (w * N + g) / 2; at = lambda i: x0 + (S[0][0] - i) * w + (g if i < 0 else 0); o = ''
        for i, c in S: o += tx(at(i) + w / 2, y, c, 13, '#333')
        for j, v in enumerate((s.x, s.y)):
            Y = y + 7 + j * (h + 16); d = dig(v)
            for i, c in S: o += f'<rect x="{at(i):.1f}" y="{Y}" width="{w:.1f}" height="{h}" fill="none" stroke="#444" stroke-width="1.6"/>' + (tx(round(at(i) + w / 2, 1), Y + h * .74, d[i], min(26, w * .8), BL if not j else RE) if i in d and (two or not j) else '')
            if g: o += f'<circle cx="{at(0) + w + 4:.1f}" cy="{Y + h * .72:.1f}" r="3" fill="#111"/>'
        if two: f = next(i for i, c in sorted(dig(s.x).items(), reverse=True) if c != '0'); t = f + (s.k if s.o == '×' else -s.k); o += arr(at(f) + w / 2, y + 8 + h, at(t) + w / 2, y + 22 + h, OR)
        return o
    def figs(s): return s.table(False), s.table()
    def cards(s):
        return [('Write both numbers in places', f'{{b:{n(s.x)}}} is first. {{r:{n(s.y)}}} is under it.', s.table()), ('Count the places', f'{{o:{s.pl}}} to the {{y:{s.W}}}. {{b:{n(s.x)}}} became {{r:{n(s.y)}}}.', lines((n(s.x), BL), (f'{s.pl} {s.W}', OR), (n(s.y), RE), z=27, y=38, g=42)),
                ('Name the number', f'{s.pl.capitalize()} {s.W} is {{y:{s.o} {s.a}}}. {{g:✓}}', lines(('× 10 : 1 place' if s.o == '×' else '÷ 10 : 1 place', '#111', *([1] if s.k == 1 else [])), ('× 100 : 2 places' if s.o == '×' else '÷ 100 : 2 places', '#111', *([1] if s.k == 2 else [])), ('× 1,000 : 3 places' if s.o == '×' else '÷ 1,000 : 3 places', '#111', *([1] if s.k == 3 else [])), z=22, y=36, g=42))], 'Count the places the <b>digits</b> move. Do not count zeros in the answer.', f'“{s.pl.capitalize()} {s.W}: {"multiply" if s.o == "×" else "divide"} by {s.a}.”'
    fix = 'Count the places again.'
    def wrong(s): k = s.k - 1 if s.k > 1 else 2; return n(10 ** k), 'did not count the places right'

def dig(v): t = n(v).replace(',', ''); w, _, f = t.partition('.'); return {**{len(w) - 1 - i: c for i, c in enumerate(w)}, **{-1 - i: c for i, c in enumerate(f)}}

class Start(Pow):
    title = 'Find the start number'
    def __init__(s, x, k, o): Pow.__init__(s, x, k, o); s.p_ = n(s.p); s.a = n(s.x); s.O = '÷' if o == '×' else '×'; s.e = f'___ {o} {s.p_} = {n(s.y)}'; s.R = 'right' if o == '×' else 'left'
    def fill(s, v): return f'{v} {s.o} {s.p_} = {n(s.y)}'
    def fin(s): return s.fill(s.a)
    def how(s): return [f'Think: go back from {n(s.y)} with [[{s.O} {s.p_}]]', f'Move the digits back: {n(s.y)} {s.O} {s.p_} = [[{s.a}]]', f'Check: {s.a} {s.o} {s.p_} = [[{n(s.y)}]]']
    def drawn(s): return ''
    def say(s): return f'I know the answer, not the start. / I go back: {s.O} {s.p_}.'
    def cv(s): return ([f'Make {n(s.y)} with number cards on a place value chart.', f'Move the digits {s.pl} to the {s.R}.', 'Read the start number.'], ['Draw a place value chart.', f'Write {n(s.y)}.', f'Move each digit {s.pl} to the {s.R}.'])
    def tools(s): return [dict(k='pvchart', cols=[c for i, c in s.span()], digits=n(s.y).replace(',', '')), dict(k='pvslide', n=n(s.y).replace(',', ''), op=s.O, by=s.p)]
    def back(s): t = Pow(s.y, s.k, s.O); return t
    def figs(s): return s.back().table(False), s.back().table()
    def cards(s):
        return [('Think: go back', f'We know the end. {{o:{s.o} {s.p_}}} goes back with {{y:{s.O} {s.p_}}}.', tx(34, 76, '?', 34) + hl(150, 48, 66, 40, LB) + tx(183, 77, n(s.y), 24 if len(n(s.y)) < 5 else 19, BL) + arc(46, 172, 46, True, f'{s.o} {s.p_}', OR) + arc(172, 46, 94, False, f'{s.O} {s.p_}', RE)), ('Move the digits back', f'{{r:{s.O} {s.p_}}}: {s.pl} to the {{y:{s.R}}}.', s.back().table()),
                ('Check', f'{{y:{s.a}}} {s.o} {s.p_} = {{b:{n(s.y)}}}. {{g:✓}}', lines((s.a, '#111', 1), (f'{s.o} {s.p_}', OR), (n(s.y), BL), z=27, y=38, g=42))], f'Do not {"multiply" if s.o == "×" else "divide"} again. Go back with {s.O}.', f'“I know the end, so I go back. {n(s.y)} {s.O} {s.p_} = {s.a}.”'
    fix = 'Use the opposite.'
    def wrong(s): v = s.y * s.p if s.o == '×' else s.y / s.p; return n(v), 'did not go back'


# ------------------------------------------------------------------ a fact I know
class Fact(K):
    q = 'm'
    def __init__(s, a, b, o, p): s.i, s.j, s.o, s.p = a, b, o, p; s.k = a + b if o == '+' else a - b; T = D(10) ** p; s.A, s.B, s.r = a / T, b / T, s.k / T; s.a = n(s.r); s.S = '+' if o == '+' else M; s.f = f'{a} {s.S} {b} = {s.k}'; s.e = f'{n(s.A)} {s.S} {n(s.B)}'; s.title = f'Use a fact to {"add" if o == "+" else "subtract"}'
    def show(s): return f'{s.f}. Find {s.e}.'
    def ok(s): return s.k > 0 and s.k < 10 ** s.p and s.i % 10 and s.j % 10 and s.k % 10 and s.i != s.j
    def text(s): return f'{s.f}<br>Find {s.e}.'
    def how(s): return [f'Say the parts: {s.i} and [[{s.j}]] {NM[s.p]}', f'Use the fact: {s.i} {s.S} {s.j} = [[{s.k}]] {nm(s.k, s.p)}', f'Write the decimal: [[{s.a}]]']
    def say(s): return f'{n(s.A)} is {s.i} {NM[s.p]}. / I use the fact I know. / The parts stay {NM[s.p]}.'
    def cv(s): t = 'strip with 10 parts' if s.p == 1 else 'hundred square'; return ([f'Color {s.i} parts on a {t}.', f'{"Color" if s.o == "+" else "Take away"} {s.j}{" more" if s.o == "+" else ""}.', f'Count: {s.k} {nm(s.k, s.p)}.'], [f'Draw a {t}.', f'Shade {n(s.A)}.', f'{"Shade" if s.o == "+" else "Cross out"} {n(s.B)}.'])
    def tools(s): return [dict(k='column', op=s.o, a=n(s.A), b=n(s.B), mode='steps'), dict(k='barmodel', mode='partwhole', whole='?', parts=[fl(s.A), fl(s.B)], answer=fl(s.r)) if s.o == '+' else dict(k='barmodel', mode='partwhole', whole=fl(s.A), parts=[fl(s.B), '?'], answer=fl(s.r)), dict(k='numberline', **{'from': 0}, to=1, step=.1, decimals=s.p, labels=[0, 1], jumps=[[fl(s.A), fl(s.r), s.S + n(s.B)]])]
    def show_(s, y, two, x=None):
        a = s.i if s.o == '+' else s.k; b = s.j
        if s.p == 1: return wholes(y + 20, 46, 10, ([B5] * a + [O5] * b if two else [B5] * s.i) if s.o == '+' else [B5] * a + [(LO if two else B5)] * b, 1, cross=range(a, a + b) if two and s.o == '-' else ())
        z = 100; q = 10; x = 60 if x is None else x; o = ''
        for i in range(100): o += f'<rect x="{x + (i // 10) * q}" y="{y + (i % 10) * q}" width="{q}" height="{q}" fill="{(B5 if i < s.i else O5 if two and i < s.k else "#fff") if s.o == "+" else (B5 if i < s.k else (LO if two else B5) if i < s.i else "#fff")}" stroke="#444" stroke-width=".8"/>' + (f'<path d="M{x + (i // 10) * q + 1} {y + (i % 10) * q + 9}l8 -8" stroke="{RE}" stroke-width="1.6"/>' if two and s.o == '-' and s.k <= i < s.i else '')
        return o + f'<rect x="{x}" y="{y}" width="{z}" height="{z}" fill="none" stroke="#111" stroke-width="1.8"/>'
    def figs(s): return s.show_(14, False), s.show_(14, True) if s.p > 1 else s.show_(4, True) + tx(110, 104, f'{s.k} {nm(s.k, 1)} = {s.a}', 20, BL)
    def cards(s):
        N = NM[s.p]; return [('Say the parts', f'{{b:{n(s.A)}}} is {{b:{s.i} {N}}}. {{o:{n(s.B)}}} is {{o:{s.j} {nm(s.j, s.p)}}}.', lines((f'{n(s.A)} = {s.i} {N}', BL), (f'{n(s.B)} = {s.j} {nm(s.j, s.p)}', OR), z=24, y=54, g=48)), ('Use the fact', f'{{b:{s.i}}} {s.S} {{o:{s.j}}} = {{y:{s.k}}}. So it is {{y:{s.k} {nm(s.k, s.p)}}}.', s.show_(20 if s.p > 1 else 24, True)),
            ('Write the decimal', f'{s.k} {nm(s.k, s.p)} is {{y:{s.a}}}. {{g:✓}}', lines((s.f, '#111'), (f'{s.e} = {s.a}', '#111', 1), z=24, y=54, g=52))], f'The answer is <b>not</b> {s.k}. The parts are {N}.', f'“{s.i} {N} {"and" if s.o == "+" else "take away"} {s.j} {nm(s.j, s.p)} is {s.k} {nm(s.k, s.p)}.”'


class Pad(Fact):
    """hundredths and tenths together: write a 0 first"""
    q = False; fix = 'Write a 0 first, then add or subtract.'
    def __init__(s, a, t, o): Fact.__init__(s, a, t * 10, o, 2); s.t = t; s.title = 'Hundredths and tenths together'
    def show(s): return s.e
    def ok(s): return 0 < s.k < 100 and s.i % 10 and s.i > 10 and s.t != s.i // 10
    def text(s): return s.e + ' ='
    def how(s): return [f'Write a 0: {n(s.B)} = [[0.{s.t}0]]', f'Add or subtract: {s.i} {s.S} {s.j} = [[{s.k}]] {nm(s.k, 2)}', f'Write the decimal: [[{s.a}]]']
    def say(s): return f'{s.t} tenths is {s.j} hundredths. / Now both are hundredths.'
    def cards(s): return [('Write a 0', f'{{o:{n(s.B)}}} is {{o:{s.t} tenths}}. That is {{y:{s.j} hundredths}}.', lines((n(s.B), OR), (f'0.{s.t}0', OR, 1), z=34, y=54, g=56) + arr(110, 64, 110, 80, RE)), ('Add or subtract', f'{{b:{s.i}}} {s.S} {{o:{s.j}}} = {{y:{s.k}}} hundredths.', s.show_(20, True)), ('Write the decimal', f'{s.k} hundredths is {{y:{s.a}}}. {{g:✓}}', lines((f'0.{s.i} {s.S} 0.{s.j}', '#111'), (f'= {s.a}', '#111', 1), z=28, y=54, g=52))], f'{s.e} is <b>not</b> {s.wrong()[0]}. Tenths go with tenths.', f'“{n(s.B)} is the same as 0.{s.j}. Now I can {"add" if s.o == "+" else "subtract"}.”'
    def wrong(s): return n(D(s.i + s.t if s.o == '+' else s.i - s.t) / 100), f'used {s.t} hundredths, not {s.t} tenths'


# ------------------------------------------------------------------ divide by a decimal
class By(K):
    """a ÷ b with b less than 1: both numbers are made 10 or 100 times bigger"""
    title = 'Make the divisor a whole number'; fix = 'Multiply both numbers.'
    def __init__(s, b, q): s.B = D(b); s.Q = q; s.A = s.B * q; s.p = pt(s.B); s.m = 10 ** s.p; s.i, s.j = int(s.A * s.m), int(s.B * s.m); s.a = n(q); s.e = f'{n(s.A)} ÷ {n(s.B)}'
    def show(s): return s.e
    def how(s): return [f'Think of groups: how many {n(s.B)}s are in {n(s.A)}?', f'Multiply both by {s.m}: {s.e} = {s.i} ÷ [[{s.j}]]', f'Divide: {s.i} ÷ {s.j} = [[{s.a}]]']
    def say(s): return f'I multiply both numbers by {s.m}. / The answer stays the same.'
    def cv(s): return ([f'Make {n(s.A)} with {"tenths strips" if s.p == 1 else "a hundred square"}.', f'Circle groups of {n(s.B)}.', 'Count the groups.'], [f'Draw a number line from 0 to {n(s.A)}.', f'Jump {n(s.B)} each time.', 'Count the jumps.'])
    def tools(s):
        t = [dict(k='barmodel', mode='group', total=fl(s.A), each=fl(s.B), groups='?', answer=s.Q), dict(k='column', op='÷', a=s.i, b=s.j, layout='short')]
        if s.Q <= 12: t.insert(1, dict(k='numberline', **{'from': 0}, to=fl(s.A), step=fl(s.B), decimals=max(1, s.p), labels='ends', jumps=[[fl(s.B * i), fl(s.B * (i + 1)), n(s.B)] for i in range(s.Q)]))
        return t
    def groups(s, y, lit=False): c = 200 / s.Q; t = n(s.B); z = min(18, c / len(t) * 1.6); return ''.join(rect(10 + i * c, c, y, 36, (LB, LO)[i % 2] if lit else '#fff', (t if z > 8 else '') if lit else '', '#111', z) for i in range(s.Q if lit else 1)) if lit else rect(10, 200, y, 36, LB, n(s.A), BL)
    def figs(s): return s.groups(56) + tx(110, 40, f'How many {n(s.B)}s?', 18), top(10, 210, 40, n(s.A), c=BL) + s.groups(46, True) + tx(110, 112, f'{s.a} groups of {n(s.B)}', 18, OR)
    def cards(s):
        A, B = n(s.A), n(s.B); w = lambda y, a, b, c: tx(52, y, a, 28, BL) + tx(104, y, '÷', 26) + tx(150, y, b, 28, OR)
        return [('Think of groups', f'How many {{o:{B}s}} are in {{b:{A}}}?', top(10, 210, 44, A, c=BL) + (s.groups(50, True) if s.Q <= 10 else rect(10, 200, 50, 36, LB) + rect(10, 26, 50, 36, LO)) + tx(110, 122, f'groups of {B}', 17, OR)), (f'Multiply both by {s.m}', f'{{b:{A}}} becomes {{b:{s.i}}}. {{o:{B}}} becomes {{o:{s.j}}}.', w(40, A, B, 0) + arr(52, 52, 52, 88) + arr(150, 52, 150, 88) + tx(101, 76, f'× {s.m}', 19, RE) + w(118, str(s.i), str(s.j), 0)),
                ('Divide', f'{s.i} ÷ {s.j} = {{y:{s.a}}}, so {A} ÷ {B} = {{y:{s.a}}}. {{g:✓}}', lines((f'{s.i} ÷ {s.j} = {s.a}', '#111', 1), (f'{s.a} × {B} = {A}', GR), z=24, y=54, g=50))], f'Do not multiply only {B}. Do the same to <b>both</b> numbers.', f'“Both times {s.m}. {s.i} divided by {s.j} is {s.a}.”'
    def wrong(s): return n(s.A / s.j), f'did not multiply {n(s.A)} by {s.m}'


# ------------------------------------------------------------------ a decimal ÷ a whole number, short division
class Sh(K):
    title = 'Short division with a decimal'; fix = 'Go one place at a time.'
    def __init__(s, a, b):
        s.A, s.b = D(a), b; s.p = pt(a); s.i = int(s.A * 10 ** s.p); s.r = s.A / b; s.a = n(s.r); s.e = f'{n(a)} ÷ {b}'; s.st = []; c = 0; t = str(s.i).rjust(s.p + 1, '0')
        for k, d in enumerate(t): v = c * 10 + int(d); s.st.append((len(t) - 1 - k - s.p, int(d), c, v, v // b, v % b)); c = v % b
        s.left = c
    def show(s): return s.e
    def ok(s): return not s.left and s.b > 1 and s.i % 10
    def steps(s): L = s.st[:]; return L[1:] if L[0][4] == 0 and L[0][0] > 0 else L
    def how(s):
        f, j = s.two(); e, d, c, v, q, r = s.st[f]; g = s.st[j]
        return [f'Share the { {1: "tens", 0: "ones", -1: "tenths", -2: "hundredths"}[e]}: {v} ÷ {s.b} = [[{q}]]' + (f', {{r:{r}}} left' if r else ''), f'Carry what is left: {g[3]} ÷ {s.b} = [[{g[4]}]]', f'Finish and check: [[{s.a}]] × {s.b} = {n(s.A)}']
    def two(s):
        """the 2 places that the chart shows: the first one that gives a digit, and the first one after it with something carried"""
        f = next(i for i, x in enumerate(s.st) if x[4] or x[0] == 0); return f, next((i for i in range(f + 1, len(s.st)) if s.st[i][2]), f + 1)
    def drawn(s): return s.bus(s.two()[0] + 1, 44)
    def say(s): return 'I start on the left. / I carry what is left to the next place. / The point stays in line.'
    def cv(s): return ([f'Build {n(s.A)} with place value counters.', f'Share each place between {s.b} groups. Start on the left.', 'Exchange what is left for 10 of the next place.'], [f'Draw a bar with {s.b} equal parts. The whole is {n(s.A)}.', 'Use short division.', f'Write {s.a} in each part.'])
    def tools(s): return [dict(k='column', op='÷', a=n(s.A), b=s.b, layout='short'), dict(k='barmodel', mode='share', total=fl(s.A), groups=s.b, each='?', answer=fl(s.r))] 
    def bus(s, k, y=30, lit=None):
        """the short division layout with k places done"""
        N = len(s.st); w = min(42, 150 / N); x0 = 66; at = lambda i: x0 + i * w + (10 if s.st[i][0] < 0 else 0); g = lambda i: at(i) + w * .56; o = ''; t0 = s.st[0]; end = at(N - 1) + w + 4; X = [i for i in range(N) if s.st[i][0] < 0]
        if lit is not None: o += hl(at(lit) + 2, y - 26, w - 2, 82)
        o += tx(x0 - 24, y + 42, s.b, 30, OR) + f'<path d="M{x0 - 8} {y + 52} V{y + 10} H{end:.1f}" stroke="#111" stroke-width="2.6" fill="none"/>'
        for i, (e, d, c, v, q, r) in enumerate(s.st):
            o += tx(round(g(i), 1), y + 42, d, 28, BL)
            if i < k and not (i == 0 and q == 0 and e > 0): o += tx(round(g(i), 1), y + 2, q, 28)
            if c and i <= k: o += tx(round(at(i) + w * .1, 1), y + 28, c, 15, RE)
        if X: q = at(X[0]) - 4; o += f'<circle cx="{q:.1f}" cy="{y + 40}" r="3" fill="#111"/><circle cx="{q:.1f}" cy="{y}" r="3" fill="#111"/>'
        return o
    def figs(s): return s.bus(0, 44), s.bus(9, 44)
    def pic0(s): return s.bus(0, 34)
    def cards(s):
        f, j = s.two(); e, d, c, v, q, r = s.st[f]; N = {1: 'tens', 0: 'ones', -1: 'tenths', -2: 'hundredths'}; g = s.st[j]
        return [(f'Share the {N[e]}', f'{v} ÷ {{o:{s.b}}} = {{y:{q}}}' + (f', and {{r:{r} left}}.' if r else '.') + ' The points are in line.', s.bus(f + 1, 48, f)), ('Carry what is left', f'{{r:{g[2]} {N[g[0] + 1] if g[2] > 1 else N[g[0] + 1][:-1]}}} is {g[2] * 10} {N[g[0]]}. Now there are {g[3]}: {g[3]} ÷ {{o:{s.b}}} = {{y:{g[4]}}}.', s.bus(j + 1, 48, j)),
                ('Finish and check', f'{s.e} = {{y:{s.a}}}. Check: {s.a} × {s.b} = {n(s.A)}. {{g:✓}}', s.bus(9, 48))], 'Do not lose a 0 or the point. Every place needs a digit.', f'“Share, then carry what is left. {s.e} = {s.a}.”'
    def wrong(s):
        z = [i for i, x in enumerate(s.st[1:], 1) if x[4] == 0 and x[0] < 0]
        if z: t = s.a.replace('.0', '.', 1); return t, 'lost the 0'
        return n(s.r * 10) if s.r < 10 else n(s.r / 10), 'put the point in the wrong place'


# ------------------------------------------------------------------ decimal × decimal
class Tt(K):
    fix = 'Tenths × tenths = hundredths.'
    def __init__(s, i, j): s.i, s.j = i, j; s.k = i * j; s.A, s.B = D(i) / 10, D(j) / 10; s.r = s.A * s.B; s.a = n(s.r); s.e = f'{n(s.A)} × {n(s.B)}'; s.title = 'Tenths × tenths' if i < 10 else 'Bigger decimals'
    def show(s): return s.e
    def key(s): return min(s.i, s.j), max(s.i, s.j)
    def ok(s): return s.i % 10 and s.j % 10 and s.i > 1 and s.j > 1
    def how(s): return [f'Use whole numbers: {s.i} × {s.j} = [[{s.k}]]', 'Name the parts: tenths × tenths = [[hundredths]]', f'Write the decimal: {s.k} hundredths = [[{s.a}]]']
    def say(s): return f'{s.i} times {s.j} is {s.k}. / Tenths times tenths is hundredths.'
    def cv(s):
        if s.i < 10: return (['Use a hundred square.', f'Color {s.i} columns. Shade {s.j} rows in a new color.', 'Count the squares with both colors.'], ['Draw a hundred square.', f'Mark {n(s.A)} across and {n(s.B)} down.', f'Count the squares inside: {s.k}.'])
        return ([f'Make {n(s.A)} with place value counters.', f'Find {n(s.B)} of it: {s.j} parts of 10.', f'Exchange: {s.k} hundredths.'], [f'Draw a box. Split {n(s.A)} into {s.i // 10} and 0.{s.i % 10}.', f'Multiply each part by {n(s.B)}.', 'Add the parts.'])
    def tools(s):          # × j tenths = j groups of one tenth of the first number
        t = [dict(k='barmodel', mode='equal', groups=s.j, each=fl(s.A / 10), total='?', answer=fl(s.r))]
        if s.i < 30: t.insert(0, dict(k='areamodel', mode='fraction', a=f'{s.i}/10', b=f'{s.j}/10'))
        if s.i < 10: return t + [dict(k='decimalgrid', shaded=s.k)]
        return t + [dict(k='numberline', **{'from': 0}, to=int(s.r) + 1, step=.5, decimals=2, labels='ends', jumps=[[fl(s.A / 10 * q), fl(s.A / 10 * (q + 1)), n(s.A / 10)] for q in range(s.j)])]
    def sqr(s, x, y, z, j):
        q = z / 10; c = lambda a, b: ('#7CB45C' if j == 2 else B5) if a < s.i and b < s.j else (LB if a < s.i and j else '#fff') if not (b < s.j and j == 2) else LO
        if not j: c = lambda a, b: LB if a < s.i else '#fff'
        return ''.join(f'<rect x="{x + a * q:.1f}" y="{y + b * q:.1f}" width="{q:.1f}" height="{q:.1f}" fill="{c(a, b)}" stroke="#444" stroke-width=".8"/>' for a in range(10) for b in range(10)) + f'<rect x="{x}" y="{y}" width="{z}" height="{z}" fill="none" stroke="#111" stroke-width="1.8"/>'
    def box(s, y=46, j=1): w, r = s.i // 10 * 10, s.i % 10; k = 200 * .62; b = n(s.B); return tx(10 + k / 2 + 12, y - 8, n(D(w) / 10), 19, BL) + tx(22 + k + 32, y - 8, f'0.{r}', 19, BL) + tx(13, y + 33, b, 15, OR) + rect(27, k - 7, y, 54, LB, n(D(w * s.j) / 100) if j else '', '#111', 21) + rect(20 + k, 200 - k - 6, y, 54, LO, n(D(r * s.j) / 100) if j else '', '#111', 18)
    def figs(s):
        if s.i > 9: return s.box(40, 0), s.box(28) + tx(110, 114, f'{n(D(s.i // 10 * s.j) / 10)} + {n(D(s.i % 10 * s.j) / 100)} = {s.a}', 18, BL)
        return s.sqr(56, 12, 106, 0), s.sqr(12, 12, 106, 2) + lines2(170, (f'{s.k}', '#111'), ('hundredths', '#111'), (f'= {s.a}', BL))
    def cards(s):
        c = [('Use whole numbers', f'Think {{b:{s.i}}} × {{o:{s.j}}} = {{y:{s.k}}}.', lines((s.e, '#111'), (f'{s.i} × {s.j} = {s.k}', '#111', 1), z=28, y=54, g=52)),
             ('Name the parts', f'{{b:{s.i} tenths}} × {{o:{s.j} tenths}} = {{y:{s.k} hundredths}}.', s.sqr(50, 14, 120, 2) if s.i < 10 else s.box(52)),
             ('Write the decimal', f'{s.k} hundredths is {{y:{s.a}}}. {{g:✓}}', lines((f'{s.k} hundredths', '#111'), (f'= {s.a}', '#111', 1), z=26, y=54, g=52))]
        return c, f'{s.e} is <b>not</b> {n(s.r * 10)}. ' + (f'{n(s.B)} is less than 1, so the answer is less than {n(s.A)}.'), f'“Tenths times tenths is hundredths. {s.e} = {s.a}.”'
    
    def wrong(s): return n(s.r * 10), 'wrote tenths, not hundredths'
def lines2(x, *r): return ''.join(tx(x, 44 + i * 28, t, 18 if len(t) < 8 else 16, c) for i, (t, c) in enumerate(r))


# ------------------------------------------------------------------ word problems: (story, question, unit, op)
def un(v, u): return ('QR ' + (f'{D(v):,.2f}' if pt(v) else n(v))) if u == 'QR' else f'{n(v)} {u}'
def qr(v, u): return f'{D(v):,.2f}' if u == 'QR' and pt(v) else n(v)
class W(K):
    """one step: a op b"""
    q = True; name = 'Solve a word problem'; mixed = False          # mixed: some stories of this type add and some subtract
    def verb(s): return ('Add or subtract' if s.o in '+-' else 'Multiply or divide') if s.mixed else s.N
    col = reason = ''          # other words for the first and the second card of the chart
    def __init__(s, a, b, o, t):
        s.A, s.B, s.o, s.t = D(a), D(b), o, t; s.r = {'+': s.A + s.B, '-': s.A - s.B, '×': s.A * s.B, '÷': s.A / s.B}[o]; s.u = t[2]; s.a = un(s.r, s.u); s.S = M if o == '-' else o; F_ = lambda v: qr(v, s.u if o != '×' or v is s.A else ''); s.e = f'{qr(s.A, s.u)} {s.S} {qr(s.B, s.u) if o in "+-" else n(s.B)}'
        s.N = {'+': 'Add', '-': 'Subtract', '×': 'Multiply', '÷': 'Divide'}[o]
    def key(s): return s.A, s.B
    def words(s, c):
        f = lambda x: re.sub(r'(QR )?\{([ab])\}( (?:km|kg|cm|m|L|g)\b)?', lambda m: (lambda v: '{' + ('b' if m[2] == 'a' else 'o') + ':' + v + '}' if c else v)((m[1] or '') + (qr(s.A, 'QR' if m[1] else '') if m[2] == 'a' else qr(s.B, 'QR' if m[1] else '')) + (m[3] or '')), x)
        return f(s.t[0]) + ' ' + ('{y:' + plain(f(s.t[1])) + '}' if c else f(s.t[1]))
    def sq(s): return f'{n(s.A)} {s.S} {n(s.B)} = ?'
    def fin(s): return f'{s.e} = {qr(s.r, s.u)}'
    def why(s): return {'+': 'I put 2 amounts together, / so I add.', '-': 'I find the difference, / so I subtract.' if column.re_more(s.t[1]) else 'I know the whole and 1 part, / so I subtract.', '×': 'The groups are equal, / so I multiply.', '÷': 'I share the whole equally, / so I divide.'}[s.o]
    def how(s): return ['Read and color: ' + ('draw 2 bars' if s.more() else 'draw equal parts' if s.o in '×÷' else 'draw a bar'), f'{s.verb()}: {s.e} = [[{qr(s.r, s.u)}]]', f'Write the unit: [[{s.a}]]']
    def more(s): return s.o == '-' and column.re_more(s.t[1])
    def cv(s):
        if s.o == '×': return ([f'Make {n(s.B)} equal groups of {n(s.A)}.', 'Put the groups together.', 'Count or multiply.'], [f'Draw a bar with {n(s.B)} equal parts.', f'Write {n(s.A)} in each part.', 'Find the whole.'])
        if s.o == '÷': return ([f'Make {n(s.A)} with place value counters.', f'Share between {n(s.B)} groups.', 'Read 1 group.'], [f'Draw a bar with {n(s.B)} equal parts.', f'The whole is {n(s.A)}.', 'Find 1 part.'])
        if s.more(): return ([f'Make {n(s.A)} and {n(s.B)}.', 'Put one under the other.', 'Find how much is extra.'], [f'Draw 2 bars: {n(s.A)} and {n(s.B)}.', 'Line them up on the left.', 'The extra part is the difference.'])
        return column.cv(dict(p=0), s.o, 0, 0) if False else ([f'Make {n(s.A)}.', f'{"Add" if s.o == "+" else "Take away"} {n(s.B)}.', 'Read the number you have now.'], [f'Draw a bar with 2 parts.', f'Write {n(s.A)} and {n(s.B)} on it.', 'Put ? on the part you do not know.'])
    def tools(s):
        A, B, r = fl(s.A), fl(s.B), fl(s.r)
        bar = {'+': dict(mode='partwhole', whole='?', parts=[A, B]), '-': dict(mode='partwhole', whole=A, parts=[B, '?']), '×': dict(mode='equal', groups=B, each=A, total='?'), '÷': dict(mode='share', total=A, groups=B, each='?')}[s.o]
        c = dict(k='column', op=s.o, a=n(s.A).replace(',', ''), b=n(s.B).replace(',', ''), **(dict(layout='short') if s.o == '÷' else dict(mode='steps')))
        t = [dict(k='barmodel', **bar, answer=r), c]
        if s.o in '+-' and not pt(s.A) and not pt(s.B): t.append(dict(k='base10', a=A, b=B, op=s.o))
        elif s.o in '+-': hi = int(max(s.A, s.r)) + 1; t.append(dict(k='numberline', **{'from': 0}, to=hi, step=1 if hi > 2 else .1, decimals=max(pt(s.A), pt(s.B)), labels='ends', jumps=[[A, r, s.S + n(s.B)]]))
        return t
    def bar(s, y=54, q=True):
        o = s.bar_(y, q)
        for v in (s.A, s.B, s.r) if s.u == 'QR' else (): o = o.replace(f'>{n(v)}</text>', f'>{qr(v, s.u)}</text>') if s.o in '+-' or v is not s.B else o          # money has 2 places
        return o
    def bar_(s, y=54, q=True):
        if s.o == '+': return two_bar(s.A, s.B, s.r, y, 'w' if q else None)
        if s.o == '-' and s.more():
            k = max(80, min(150, 200 * float(s.B / s.A))); z = 18; return rect(10, 200, y - 26, 34, LB, n(s.A), BL, z) + rect(10, k, y + 14, 34, LO, n(s.B), OR, z) + f'<rect x="{10 + k:.1f}" y="{y + 14}" width="{200 - k:.1f}" height="34" fill="{YE}" stroke="#222" stroke-dasharray="5 4"/>' + tx(110 + k / 2, y + 37, '?' if q else n(s.r), z if q else 16)
        if s.o == '-': return two_bar(s.B, s.r, s.A, y, 'b' if q else None).replace(LB, '@1').replace(LO, LB).replace('@1', LO).replace(f'fill="{BL}"', '@2').replace(f'fill="{OR}"', f'fill="{BL}"').replace('@2', f'fill="{OR}"')
        return equal_bar(int(s.B), s.A if s.o == '×' else s.r, s.r if s.o == '×' else s.A, y, ('w' if s.o == '×' else 'e') if q else None)
    def figs(s): return s.bar(), s.bar(q=False)
    def chart(s, name):
        R = s.a; col = {'+': 'the {b:first amount} and the {o:second amount}. Draw a bar with 2 parts.', '-': 'both {b:amo}{o:unts}. Draw 2 bars and line them up.' if s.more() else 'the {b:whole amount} and the {o:part} we know. Draw a bar.', '×': 'the {o:groups} and {b:how m@ in each}. Draw equal parts.', '÷': 'the {b:whole} and the {o:groups}. Draw equal parts.'}[s.o].replace('how m@', 'how many' if s.u.islower() and len(s.u) > 2 and not pt(s.A) else 'how much').replace('{b:amo}{o:unts}', 'the {b:bigger} and the {o:smaller} amount')
        why = {'+': 'We put 2 amounts together, so we {y:add}.', '-': 'We want the {y:difference}, so we subtract.' if s.more() else 'We know the whole and one part, so we {y:subtract}.', '×': 'The groups are equal, so we {y:multiply}.', '÷': 'We share equally, so we {y:divide}.'}[s.o]
        return chart(name, s.words(True), [('Read and color', s.col or 'Color ' + col, svg(130, s.bar())), (s.verb(), s.reason or why + {'+': ' A part taken away: {y:subtract}.', '-': ' 2 amounts together: {y:add}.', '×': ' We know the whole and make groups: {y:divide}.', '÷': ' Equal groups put together: {y:multiply}.'}[s.o] * s.mixed, svg(130, lines((s.e, '#111'), (f'= {qr(s.r, s.u)}', '#111', 1), z=28, y=50, g=50))), ('Write the unit', f'Look at the question again. The answer is {{y:{R}}}. {{g:✓}}', svg(130, s.bar(q=False)))], f'Do not stop at the number. Write the unit: {R}.', f'“{s.e} = {qr(s.r, s.u)}. The answer is {R}.”')
def word(s, done=0):
    p = P(s.words(bool(done)), s.how(), s.a, s.tools(), (s.why(), f'{s.e} = [{qr(s.r, s.u)}]. / The answer is [{s.a}].'), s.cv(), q=True, done=done, pic=svg(130, s.bar()) if done else ''); return fig(summed(p, s.sq(), n(s.r), f'{s.fin()}.'), *s.figs())


class W2(K):
    """two steps: k × a, then take it from c"""
    def __init__(s, a, b, c, t): s.A, s.B, s.C, s.t = D(a), b, D(c), t; s.m = s.A * b; s.r = s.C - s.m; s.u = t[2]; s.a = un(s.r, s.u); s.e = f'{n(a)} × {b}'
    def ok(s): return s.r > 0
    def words(s, c):
        g = {'a': ('b', qr(s.A, s.u)), 'b': ('o', str(s.B)), 'c': ('r', n(s.C))}; f = lambda x: re.sub(r'(QR )?\{([abc])\}( (?:km|kg|m|L)\b)?', lambda m: (lambda v: '{' + g[m[2]][0] + ':' + v + '}' if c else v)((m[1] or '') + g[m[2]][1] + (m[3] or '')), x)
        return f(s.t[0]) + ' ' + ('{y:' + s.t[1] + '}' if c else s.t[1])
    def how(s): return [f'Read and draw: {s.B} parts of {qr(s.A, s.u)}', f'Multiply: {qr(s.A, s.u)} × {s.B} = [[{qr(s.m, s.u)}]]', f'Subtract: {n(s.C)} {M} {qr(s.m, s.u)} = [[{s.a}]]']
    def tools(s): return [dict(k='barmodel', mode='equal', groups=s.B, each=fl(s.A), total='?', answer=fl(s.m)), dict(k='column', op='-', a=n(s.C), b=n(s.m), mode='steps'), dict(k='barmodel', mode='partwhole', whole=fl(s.C), parts=[fl(s.m), '?'], answer=fl(s.r))]
    def cv(s): return ([f'Make {s.B} equal groups of {n(s.A)}.', f'Put them together: {n(s.m)}.', f'Take {n(s.m)} away from {n(s.C)}.'], [f'Draw a bar with {s.B} equal parts of {n(s.A)}.', f'Draw a longer bar: {n(s.C)}.', 'The extra part is what is left.'])
    def bar(s, q=True, y=46):
        o = s.bar_(q, y)
        for v in (s.A, s.m, s.r) if s.u == 'QR' else (): o = o.replace(f'>{n(v)}</text>', f'>{qr(v, s.u)}</text>')
        return o
    def bar_(s, q=True, y=46):
        k = max(90, min(150, 200 * float(s.m / s.C))); c = k / s.B; z = min(17, c / len(n(s.A)) * 1.55); return top(10, 210, y - 4, n(s.C), c=RE) + ''.join(rect(10 + i * c, c, y, 38, LB, n(s.A) if z > 8 else '', BL, z) for i in range(s.B)) + rect(10 + k, 200 - k, y, 38, YE, '?' if q else n(s.r), '#111', 17 if len(n(s.r)) < 5 else 14) + (tx(10 + k / 2, y + 62, n(s.m), 17, OR) if not q else tx(10 + k / 2, y + 62, f'{s.B} parts', 16, OR))
    def figs(s): return s.bar(), s.bar(False)
    def chart(s):
        return chart('Solve in 2 steps', s.words(True), [('Read and draw', 'Color the numbers. Draw the {o:equal parts} inside the {r:whole}.', svg(130, s.bar())), ('Multiply', f'Find the cost of all {{o:{s.B}}}: {{b:{qr(s.A, s.u)}}} × {{o:{s.B}}} = {{y:{qr(s.m, s.u)}}}.' if s.u == 'QR' else f'{{b:{n(s.A)}}} × {{o:{s.B}}} = {{y:{n(s.m)}}}.', svg(130, lines((f'{qr(s.A, s.u)} × {s.B}', '#111'), (f'= {qr(s.m, s.u)}', '#111', 1), z=28, y=50, g=50))), ('Subtract', f'{{r:{n(s.C)}}} {M} {qr(s.m, s.u)} = {{y:{qr(s.r, s.u)}}}. The answer is {s.a}. {{g:✓}}', svg(130, s.bar(False)))], f'Do not stop at {un(s.m, s.u)}. The question asks what is left.', f'“First I multiply. Then I subtract. The answer is {s.a}.”')
def word2(s, done=0):
    p = P(s.words(bool(done)), s.how(), s.a, s.tools(), ('First I find all the equal parts. / Then I subtract from the whole.', f'{qr(s.A, s.u)} × {s.B} = [{qr(s.m, s.u)}]. / The answer is [{s.a}].'), s.cv(), q=True, done=done, pic=svg(130, s.bar()) if done else '')
    return fig(summed(p, f'{n(s.C)} {M} {n(s.m)} = ?', n(s.r), f'{n(s.C)} {M} {n(s.m)} = {n(s.r)}.'), *s.figs())


# ------------------------------------------------------------------ the stories
S1 = {'+': [('A bottle has {a} L of water. Ali adds {b} L.', 'How much water is there now?', 'L'), ('Sara runs {a} km. Then Sara runs {b} km more.', 'How far does Sara run in all?', 'km'), ('One bag has a mass of {a} kg. Another bag has a mass of {b} kg.', 'What is the total mass?', 'kg'), ('A ribbon is {a} m long. Another ribbon is {b} m long.', 'How long are they in all?', 'm')],
      '-': [('A rope is {a} m long. Omar cuts off {b} m.', 'How much rope is left?', 'm'), ('A pitcher has {a} L of juice. Noor drinks {b} L.', 'How much juice is left?', 'L'), ('A bag has {a} kg of rice. Huda uses {b} kg.', 'How much rice is left?', 'kg'), ('Hamad walks {a} km. Reem walks {b} km.', 'How much farther does Hamad walk?', 'km')]}
PAY = [('Noor has QR {a}. Noor buys a book for QR {b}.', 'How much is left?', 'QR'), ('Ali has QR {a}. Ali buys a ball for QR {b}.', 'How much is left?', 'QR'), ('Sara has QR {a}. Sara buys a lunch for QR {b}.', 'How much is left?', 'QR'), ('Hamad has QR {a}. Hamad buys a pen for QR {b}.', 'How much is left?', 'QR')]
COST = [('A cake costs QR {a}. A juice costs QR {b}.', 'How much do they cost in all?', 'QR'), ('A bag costs QR {a}. A pen costs QR {b}.', 'How much do they cost in all?', 'QR'), ('A shirt costs QR {a}. A hat costs QR {b}.', 'How much do they cost in all?', 'QR')]
MUL = [('One bag has {a} kg of rice.', 'How much rice is in {b} bags?', 'kg'), ('A ticket costs QR {a}.', 'How much do {b} tickets cost?', 'QR'), ('Yusuf runs {a} km every day.', 'How far does Yusuf run in {b} days?', 'km'), ('One bottle holds {a} L.', 'How much do {b} bottles hold?', 'L'), ('One shelf is {a} m long. There are {b} shelves in a line.', 'How long are they in all?', 'm'), ('A notebook costs QR {a}.', 'How much do {b} notebooks cost?', 'QR'), ('One box has a mass of {a} kg.', 'What is the mass of {b} boxes?', 'kg')]
DIV = [('{b} friends share QR {a} equally.', 'How much does each friend get?', 'QR'), ('A rope is {a} m long. It is cut into {b} equal pieces.', 'How long is each piece?', 'm'), ('{b} cans of paint cost QR {a}.', 'How much does 1 can cost?', 'QR'), ('{b} tanks hold {a} L of water. Each tank holds the same.', 'How much does 1 tank hold?', 'L'), ('{b} boxes have a mass of {a} kg. The boxes are the same.', 'What is the mass of 1 box?', 'kg'), ('A runner goes {a} km in {b} equal parts.', 'How long is each part?', 'km'), ('{b} pens cost QR {a}.', 'How much does 1 pen cost?', 'QR'), ('A path is {a} km long. It has {b} equal parts.', 'How long is 1 part?', 'km')]
BIG5 = [('+', ('A road is {a} km long. Workers build {b} km more.', 'How long is the road now?', 'km')), ('-', ('A rope is {a} m long. Omar cuts off {b} m.', 'How much rope is left?', 'm')), ('+', ('A coat costs QR {a}. Shoes cost QR {b}.', 'How much do they cost in all?', 'QR')), ('-', ('Huda has QR {a}. Huda spends QR {b}.', 'How much is left?', 'QR')),
        ('+', ('One box has a mass of {a} kg. Another box has a mass of {b} kg.', 'What is the total mass?', 'kg')), ('-', ('A bus trip is {a} km. The bus has gone {b} km.', 'How many km are left?', 'km'))]
TWO = [('Mariam buys {b} pens. Each pen costs QR {a}. Mariam pays with QR {c}.', 'How much change does Mariam get?', 'QR'), ('A rope is {c} m long. Khalid cuts {b} pieces. Each piece is {a} m.', 'How much rope is left?', 'm'), ('A tank has {c} L of water. Aisha fills {b} bottles. Each bottle holds {a} L.', 'How much water is left?', 'L'), ('Nasser buys {b} juices. Each juice costs QR {a}. Nasser pays with QR {c}.', 'How much change does Nasser get?', 'QR'), ('A bag has {c} kg of flour. A baker makes {b} cakes. Each cake needs {a} kg.', 'How much flour is left?', 'kg'), ('Sara buys {b} notebooks. Each notebook costs QR {a}. Sara pays with QR {c}.', 'How much change does Sara get?', 'QR'), ('A road is {c} km long. Workers fix {a} km each day for {b} days.', 'How many km are left?', 'km')]
G3 = {'+': [('A parking lot has {a} red cars and {b} blue cars.', 'How many cars in all?', 'cars'), ('A school has {a} books. It buys {b} more books.', 'How many books are there now?', 'books'), ('Ali has {a} stickers. Ali gets {b} more.', 'How many stickers does Ali have now?', 'stickers'), ('A farm has {a} sheep and {b} goats.', 'How many animals in all?', 'animals'), ('A baker makes {a} loaves on Sunday and {b} loaves on Monday.', 'How many loaves in all?', 'loaves'), ('A bus goes {a} km. Then it goes {b} km more.', 'How far does it go in all?', 'km'), ('A shop sells {a} apples and {b} oranges.', 'How many pieces of fruit in all?', 'pieces')],
      '-': [('A plane has {a} seats. {b} people sit down.', 'How many seats are empty?', 'seats'), ('A shop has {a} pens. It sells {b} pens.', 'How many pens are left?', 'pens'), ('A farm has {a} eggs. It sells {b} eggs.', 'How many eggs are left?', 'eggs'), ('A book has {a} pages. Noor reads {b} pages.', 'How many pages are left?', 'pages'), ('A school has {a} students. {b} of them are girls.', 'How many are boys?', 'boys'), ('A rope is {a} cm long. Omar cuts off {b} cm.', 'How much rope is left?', 'cm'), ('Huda has QR {a}. Huda spends QR {b}.', 'How much is left?', 'QR')],
      '>': [('Huda has {a} stickers. Noor has {b} stickers.', 'How many more stickers does Huda have?', 'stickers'), ('A red rope is {a} cm long. A blue rope is {b} cm long.', 'How much longer is the red rope?', 'cm'), ('Team A scores {a} points. Team B scores {b} points.', 'How many more points does Team A score?', 'points'), ('A farm has {a} sheep and {b} goats.', 'How many more sheep than goats?', 'sheep'), ('A bike costs QR {a}. A ball costs QR {b}.', 'How much more does the bike cost?', 'QR'), ('Ali reads {a} pages. Sara reads {b} pages.', 'How many more pages does Ali read?', 'pages'), ('A shop has {a} pens and {b} pencils.', 'How many more pens than pencils?', 'pens')]}


# ------------------------------------------------------------------ the lessons
LIST = ['g4-add-and-subtract-decimals-across-1', 'g4-add-tenths-and-hundredths-rename-tenths-as-hundredths', 'g4-efficient-strategies-for-adding-and-subtracting-decimals', 'g4-multiply-and-divide-decimals-missing-values', 'g4-use-known-facts-to-add-and-subtract-decimals-within-1',
        'g5-add-and-subtract-decimals', 'g5-divide-by-a-decimal', 'g5-divide-decimals-by-integers', 'g5-multiply-decimals-by-decimals', 'g5-multiply-and-divide-decimals-in-context', 'g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models']


def lesson(slug, info):
    r = random.Random(slug); R = r.randrange; seen = set(); who = [w for w in WHO if w != 'Omar']; r.shuffle(who); oks = [False, True] + r.sample([False, True, True, False], 4)
    def pick(make, f=lambda s: True):
        for _ in range(100000):
            s = make()
            if s is None or not s.ok() or s.key() in seen or not f(s): continue
            seen.add(s.key()); return s
        raise SystemExit(f'no numbers for {slug}')
    T3 = lambda name, ch, fin, own: dict(name=name, chart=ch, finish=[fin(0), fin(1)], own=[own(i) for i in range(4)])
    three = lambda mk, f=lambda s: True, c=lambda s: True: (lambda s: T3(s.title, chA(s), lambda i: prob(pick(mk, f), 1 - i, True), lambda i: prob(pick(mk, f))))(pick(mk, lambda s: f(s) and c(s)))
    rt = lambda mk, f=lambda s: True, c=lambda s: True: T3('Is it right?', chR(pick(mk, lambda s: bad(s) and f(s) and c(s))), lambda i: right(pick(mk, lambda s: bad(s) and f(s)), who[i], oks[i], 1 - i), lambda i: right(pick(mk, lambda s: bad(s) and f(s)), who[i + 2], oks[i + 2]))
    bad = lambda s: s.wrong()[0] not in ('', '0', s.a)
    def stories(name, L, mk):
        """L = 7 stories with their sign: the chart, 2 to finish, 4 to do"""
        x = [pick(lambda: mk(t, o)) for t, o in L]
        for s in x: s.mixed = len({o for _, o in L}) > 1
        return T3(name, x[0].chart(name), lambda i: word(x[1 + i], 1 - i), lambda i: word(x[3 + i]))
    d = lambda k, p: D(k) / 10 ** p
    if 'across-1' in slug:
        up = lambda p: lambda: Up(d(R(2, 10 ** p), p), d(R(2, 10 ** p), p)); dn = lambda p: lambda: Dn(1 + d(R(1, 10 ** p), p), d(R(2, 10 ** p), p)); mix = lambda m: lambda: m(1 if r.random() < .6 else 2)(); g = lambda s: pt(s.A) == pt(s.B)
        st = [(S1['+'][0], '+'), (S1['+'][1], '+'), (S1['-'][0], '-'), (S1['+'][2], '+'), (S1['-'][1], '-'), (S1['+'][3], '+'), (S1['-'][2], '-')]
        def mk(t, o): s = (up(1) if o == '+' else dn(1))(); return W(s.A, s.B, o, t) if s.ok() else None
        ty = [three(mix(up), g, lambda s: pt(s.A) == 1 and s.y > D('.1')), three(mix(dn), g, lambda s: pt(s.A) == 1 and s.y > D('.1')), stories('Solve a word problem', st, mk)]; ex = [prob(pick(up(1))), prob(pick(dn(1)))]
    elif 'rename' in slug:
        f = lambda b: lambda: Ren(R(1, 9), R(1, 10) if not b and r.random() < .5 else R(11, 60), b); one = lambda s: s.h < 10
        ty = [three(f(False), lambda s: s.t > 1, one), three(f(True), lambda s: s.t > 1, lambda s: s.h > 10), rt(f(False), lambda s: s.t > 1, one)]; ex = [prob(pick(f(False))), prob(pick(f(True)))]
    elif 'efficient' in slug:
        def jm():
            if r.random() < .5: return Jump(R(8, 21), d(R(21, 69), 1) if r.random() < .6 else d(R(4, 27) * 25, 2), '-')
            a, b = R(21, 80), R(21, 69); return Jump(d(a, 1), d(b, 1), '+') if a % 10 and b % 10 and a % 10 + b % 10 < 13 else None
        nr = lambda: (lambda o, c: Near(d(R(11, 95), 1) if o == '+' else d(R(60, 160), 1), R(2, 7) - (D('.01') if c else D('.02')), o))(r.choice('+-'), r.random() < .8)
        st = [(PAY[0], '-'), (COST[0], '+'), (PAY[1], '-'), (COST[1], '+'), (PAY[2], '-'), (COST[2], '+'), (PAY[3], '-')]
        def mk(t, o): b = R(2, 9) - r.choice([D('.01'), D('.25'), D('.5')]); a = r.choice([10, 20]) if o == '-' else R(9, 25) + D('.5'); s = W(a, b, o, t); return s if s.r > 0 else None
        ty = [three(jm, c=lambda s: s.k < 0 and pt(s.B) == 1), three(nr, lambda s: pt(s.A) == 1, lambda s: s.k > 0), stories('Solve a word problem', st, mk)]; ex = [prob(pick(jm)), prob(pick(nr))]
    elif 'missing-values' in slug:
        def num(): p = r.choice([0, 1, 1, 1, 2]); k = R(2, 100) if p < 2 else R(11, 100); return d(k, p) if k % 10 else None
        f = lambda C: lambda: (lambda x: C(x, r.choice([1, 2, 2, 3]), r.choice('×÷')) if x else None)(num()); nice = lambda s: s.o == '×' and s.k == 2 and pt(s.x) == 1 and s.x > 1
        few = lambda s: len(s.span()) < 7
        ty = [three(f(Pow), few, nice), three(f(Start), few, nice), rt(lambda: f(r.choice([Pow, Start]))(), lambda s: few(s) and pt(s.wrong()[0].replace(',', '')) < 4 and len(s.wrong()[0]) < 7, lambda s: isinstance(s, Pow) and not isinstance(s, Start))]; ex = [prob(pick(f(Pow), few)), prob(pick(f(Start), few))]
    elif 'known-facts' in slug:
        def f(o, p):
            q = []                              # tenths or hundredths is chosen once for each problem
            def g():
                if not q or q[0][1] != len(seen): q[:] = [(p(), len(seen))]
                return mkf(o, q[0][0])
            return g
        def mkf(o, p): a, b = (R(2, 10), R(1, 9)) if p == 1 else (R(12, 90), R(3, 80)); return Fact(a, b, o, p) if (a > b if o == '-' else True) and (p == 1 or (a % 10 + b % 10 < 10 if o == '+' else a % 10 > b % 10)) else None
        pp = lambda: 1 if r.random() < .34 else 2; two_ = lambda s: s.p == 2 and s.j > 10
        ty = [three(f('+', pp), c=two_), three(f('-', pp), c=two_), three(lambda: Pad(R(12, 99), R(1, 8), r.choice('+-')), c=lambda s: s.o == '+')]; ex = [prob(pick(f('+', lambda: 2))), prob(pick(lambda: Pad(R(12, 99), R(1, 8), '-')))]
    elif slug == 'g5-add-and-subtract-decimals':
        A = lambda o, m=False: dict(op=o, a=4, b=[3, 4], p=2, ex=[1, 2], grow=1, **(dict(mix=1) if m else {})); cs = set(); nx = lambda o, m=False: column.pick(r, A(o, m), cs); C = column.calc
        def two(o, nm_): n0 = nx(o); return dict(name=nm_, chart=column.chartA(A(o), n0), finish=[C(A(o), nx(o), 1, True), C(A(o, True), nx(o, True), 0, True)], own=[C(A(o, bool(i % 2)), nx(o, bool(i % 2))) for i in range(4)])
        w = [column.word(dict(A(o), mixed=1), nx(o), t, *([1] if k == 0 else [])) for k, (o, t) in enumerate(BIG5)]
        ty = [two('+', 'Add in columns'), two('-', 'Subtract in columns'), dict(name='Solve a word problem', chart=column.chartC(dict(A('-'), mixed=1), nx('-'), ('A tank holds {a} L of water. {b} L are used.', 'How much water is left?', 'L')), finish=w[:2], own=w[2:])]; ex = [C(A('+'), nx('+')), C(A('-', True), nx('-', True))]
    elif 'divide-by-a-decimal' in slug:
        te = lambda: By(d(R(2, 10), 1), R(2, 10)); wh = lambda: By(r.choice([D('.2'), D('.4'), D('.5'), D('.1'), D('.3'), D('.6')]), R(5, 41)); hu = lambda: By(d(R(3, 13), 2), R(2, 10)); i_ = lambda s: s.A == int(s.A)
        t2 = lambda i: prob(pick(wh, lambda s: i_(s) and s.i < 100) if i % 2 == 0 else pick(hu, lambda s: s.j % 10 and not i_(s))); c2 = pick(wh, lambda s: i_(s) and s.Q == 10 * int(s.Q / 10) and s.Q > 5)
        t = lambda s: s.i > 9 and not i_(s); ch = By('.2', 15)
        ty = [three(te, t, lambda s: 3 < s.Q < 9), dict(name='Whole numbers and hundredths', chart=chart('Whole numbers and hundredths', *chA_args(c2)), finish=[prob(pick(wh, lambda s: i_(s) and s.i < 100), 1, True), prob(pick(hu, lambda s: s.j % 10 and not i_(s)), 0, True)], own=[t2(i) for i in range(4)]), rt(te, t)]; ex = [prob(pick(te, t)), prob(pick(wh, lambda s: i_(s) and s.i < 100))]
    elif 'by-integers' in slug:
        def f(): b = R(2, 10); p = r.choice([1, 2]); q = R(12, 99) if p == 1 else R(102, 460); s = Sh(d(q * b, p), b); return s if s.A < 100 and pt(s.A) == p else None
        zero = lambda: (lambda b, w, k: Sh(d((w * 100 + k) * b, 2), b))(R(2, 7), R(1, 9), R(1, 10)); c = lambda s: any(x[2] for x in s.st[1:]); z = lambda s: s.a[-2] == '0' and s.a[-3] == '.'
        g3 = lambda s: c(s) and len(s.steps()) < 4 and not z(s) and '0' not in s.a
        def mk(t, o): p = 2 if t[2] == 'QR' else r.choice([1, 2]); b = R(3, 9); q = R(12, 99) if p == 1 else R(105, 900); s = W(d(q * b, p), b, '÷', t); return s if q % 10 and s.A < 100 and s.A > 1 else None
        ty = [three(f, g3, lambda s: s.p == 2 and s.st[0][4] and s.st[1][2] and s.st[2][2]), rt(lambda: zero() if r.random() < .75 else f(), lambda s: s.i % 10 and (z(s) or g3(s)), z), stories('Solve a word problem', [(t, '÷') for t in DIV[:7]], mk)]; ex = [prob(pick(f, g3)), prob(pick(f, g3))]
    elif 'decimals-by-decimals' in slug:
        sm = lambda: Tt(R(2, 10), R(2, 10)); bg = lambda: Tt(R(11, 50), R(2, 10)); nz = lambda s: s.k % 10
        ty = [three(sm, c=lambda s: s.k > 9 and s.i != s.j and nz(s)), three(bg, c=lambda s: nz(s) and s.i < 30), rt(sm, nz, lambda s: s.k < 10)]; ex = [prob(pick(sm)), prob(pick(bg))]
    elif 'in-context' in slug:
        def mk(t, o):
            q = t[2] == 'QR'; b = R(3, 9)
            if o == '×': s = W(d(R(3, 40) * (25 if q else 1), 2 if q else 1), b, o, t); return s if pt(s.A) and s.A > (1 if q else 0) else None
            k = R(13, 90) if not q else R(5, 40) * 25; s = W(d(k * b, 2 if q else r.choice([1, 2])), b, o, t); return s if pt(s.A) and s.A > 1 and s.r > D('.1') else None
        def m2(t):
            q = t[2] == 'QR'; a = d(R(5, 26) * 25, 2) if q else d(R(3, 26), 1); b = R(3, 7); c = r.choice([20, 50]) if q else R(5, 20); s = W2(a, b, c, t); return s if pt(a) and s.ok() and (s.m < s.C * D('.9')) and pt(s.m) else None
        z = [pick(lambda: m2(t), lambda s: s.key() not in seen) for t in TWO]
        ty = [stories('Equal groups: multiply', [(t, '×') for t in MUL], mk), stories('Share equally: divide', [(t, '÷') for t in DIV[1:]], mk), T3('Solve in 2 steps', z[0].chart(), lambda i: word2(z[1 + i], 1 - i), lambda i: word2(z[3 + i]))]; ex = [word(pick(lambda: mk(('A juice costs QR {a}.', 'How much do {b} juices cost?', 'QR'), '×'))), word(pick(lambda: mk(DIV[0], '÷')))]
    else:
        def mk(t, o):
            a, b = R(125, 900), R(115, 480); s = W(a, b, '+' if o == '+' else '-', t); c = a % 10 + b % 10 > 9 or a // 10 % 10 + b // 10 % 10 > 9 if o == '+' else a % 10 < b % 10
            return s if a % 10 and b % 10 and (s.r < 1000 and a > b if o == '+' else a > b + 60 and s.r > 60) and (c or r.random() < .3) else None
        S = lambda k: [(t, k) for t in G3[k]]
        ty = [stories('Find the total', S('+'), mk), stories('Find the part that is left', S('-'), mk), stories('Find how many more', S('>'), mk)]; ex = [word(pick(lambda: mk(('A museum has {a} visitors on Friday and {b} on Saturday.', 'How many visitors in all?', 'visitors'), '+'))), word(pick(lambda: mk(('A hall has {a} seats. {b} seats are full.', 'How many seats are empty?', 'seats'), '-')))]
    return dict(grade=slug[1], cls='g' + slug[1], std=info['ccss'].replace(', ', ' · '), title=info['title'], types=ty, exit=ex)


def chA_args(s): c, bad, sy = s.cards(); return s.show(), [(t, w, svg(140, v)) for t, w, v in c], bad, sy


def lessons():
    I_ = index(); return {s: lesson(s, I_[s]) for s in LIST}
