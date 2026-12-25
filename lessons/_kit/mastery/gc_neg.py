"""Mastery Practice: negative numbers, Grade 4: read and count, compare and order, find the difference."""
from gc_base import *
from gc_calc import val
from gc_line import Seq
from gc_place import cprob, Ord

def deg(v): return f'{c(v)} °C'
def line(lo, hi, st=1, dots=(), jumps=(), lab=None, zero=True, hide=(), y=80):
    """a number line with 0 in it; jumps = [(from, to, words)]"""
    n = (hi - lo) // st
    if lab is None and 11 < n < 14 and not hide:       # too many numbers to read: every number with a dot or a jump, and the even ones that are not beside it
        K_ = {v for v, _ in dots} | {v for j in jumps for v in j[:2]} | {0}; lab = K_ | {v for v in range(lo, hi + 1) if v % 2 == 0 and not {v - 1, v + 1} & K_}
    X = lambda v: 14 + 192 * (v - lo) / (hi - lo); z = 15 if 192 / n > 23 or lo > -2 and n < 11 else 13 if n < 11 else 12 if lab else 11 if n < 13 else 10.5; o = f'<path d="M4 {y}H216" stroke="#222" stroke-width="2.2"/>' + (hl(X(0) - 10, y + 10, 20, 22) if zero and lo <= 0 <= hi else '')
    for v in range(lo, hi + 1, st):
        o += f'<path d="M{X(v):.1f} {y - 6}v12" stroke="#222" stroke-width="2"/>'
        if lab is None and (n < 14 or v % 2 == 0) or lab is not None and v in lab: o += tx(round(X(v), 1), y + 27, '?' if v in hide else c(v), z, RE if v < 0 and v not in hide else '#111')
    for a, b, w in jumps: o += arc(round(X(a), 1), round(X(b), 1), y - 8, True, w, OR)
    for v, k in dots: o += dot(X(v), y, '', k, 6)
    return o
def scope(*v): lo, hi = min(v), max(v); lo, hi = min(lo, 0) - 1, max(hi, 0) + 1; return lo, hi
def lab_(lo, hi, *v): return None if hi - lo < 14 else set(v) | {0}
CVN = lambda a, w: ([f'Stand on {c(a)} on a floor number line.', w, 'Read the number under your feet.'], ['Draw a number line with 0 in the middle.', f'Put a dot on {c(a)}.', w])
def N1(lo, hi, **k): return nl(lo, hi, 1, **k)


class NSeq(Seq):
    def __init__(s, a, up): Seq.__init__(s, a, 1, up); s.title = 'Count on past 0' if up else 'Count back past 0'
    def ok(s): return min(s.t) < 0
    def how(s): return [f'Find the rule: [[{"add" if s.up else "subtract"} 1]]', f'Use the rule: 1 {"more" if s.up else "less"} than {c(s.t[2])} is [[{c(s.t[3])}]]', f'Use it again: 1 {"more" if s.up else "less"} is [[{c(s.t[4])}]]']
    def tools(s): lo, hi = scope(*s.t); return [N1(lo, hi, jumps=[[s.t[i], s.t[i + 1], s.S + '1'] for i in range(2, 4)]), dict(k='numbertrack', **{'from': s.t[0], 'to': s.t[-1]}, hide=s.t[3:]) if 0 else N1(min(-10, lo), max(10, hi), jumps=[[s.t[i], s.t[i + 1], s.S + '1'] for i in range(4)])]
    def cards(s):
        lo, hi = scope(*s.t); J = lambda k: line(lo, hi, 1, [(s.t[0], B5)], [(s.t[i], s.t[i + 1], '') for i in range(k)], hide=s.t[k + 1:])
        return [('Find the rule', f'The numbers go {"up" if s.up else "down"} by {{o:1}}.', J(2)), ('Use the rule', f'1 {"more" if s.up else "less"} than {c(s.t[2])} is {{r:{c(s.t[3])}}}.', J(3)), ('Use it again', f'1 {"more" if s.up else "less"} than {c(s.t[3])} is {{r:{c(s.t[4])}}}. {{g:✓}}', J(4))], ('When we count back past 0, we get −1, then −2. The digit gets <b>bigger</b>.' if not s.up else 'When we count on, −3 comes before −2. Up to 0, the digit gets <b>smaller</b>.'), '“' + cap(", ".join(c(x).replace(M, "negative ") for x in s.t)) + '.”'
    def figs(s): lo, hi = scope(*s.t); J = lambda k: line(lo, hi, 1, [(s.t[0], B5)], [(s.t[i], s.t[i + 1], '') for i in range(k)], hide=s.t[k + 1:]); return J(2), J(4)


def step1(n, up, k=1):
    """1 less than -3; k jumps"""
    r = n + k if up else n - k; w = 'more' if up else 'less'
    if n >= 0 and r >= 0 or n < 0 and up and r > 0 and k == 1: return None
    lo, hi = scope(n, r); e = f'{k} {w} than {c(n)}'; o = lambda q: line(lo, hi, 1, [(n, B5)] + ([] if q else [(r, O5)]), [(n, r, ('+' if up else M) + str(k))] if not q else [], hide=[r] if q else [])
    return G(title=f'Find 1 {w}' if k == 1 else f'Count {"on" if up else "back"} from a number', e=e, t=f'What is {e}?', S=e, V=lambda v: f'{e} is {v}', Z=f'The number is {c(r)}' if 0 else None, a=c(r), h=[f'Find the start: put a dot on {c(n)}', f'Choose the way: go [[{"right" if up else "left"}]]', f'Jump {k}: land on [[{c(r)}]]'], T=[N1(lo, hi, jumps=[[n, r, ('+' if up else M) + str(k)]]), N1(min(lo, -10), max(hi, 10), jumps=[[n, r, ('+' if up else M) + str(k)]])], f=(o(1), o(0)), Q=f'What is {e}?',
             y=f'{cap(w)} means I go {"right" if up else "left"}. / I jump {k}.', v=CVN(n, f'Jump {k} to the {"right" if up else "left"}.'), C=[('Find the start', f'Put a dot on {{b:{c(n)}}}.', o(1)), ('Choose the way', f'{cap(w)} means go {{y:{"right" if up else "left"}}}.', line(lo, hi, 1, [(n, B5)]) + arr(110, 30, 170 if up else 50, 30, RE)), (f'Jump {k}', f'We land on {{y:{c(r)}}}. {{g:✓}}', o(0))], bad=f'It is <b>not</b> {c(n - k if up else n + k)}. That is {k} {"less" if up else "more"}.', si=f'“{cap(e)} is {c(r)}.”'.replace(M, 'negative '), w=(c(n - k if up else n + k), 'went the wrong way on the number line'), fix='Look at the number line.')
def temp(n, k, up, who=''):
    r = n + k if up else n - k; d = 'warmer' if up else 'colder'; e = f'{c(n)} {"+" if up else M} {k}'; lo, hi = scope(n, r)
    if (n < 0) == (r < 0) or r == 0 or n == 0: return None
    o = lambda q: line(lo, hi, 1, [(n, B5)] + ([] if q else [(r, O5)]), [(n, 0, str(abs(n))), (0, r, str(abs(r)))] if not q else [], hide=[r] if q else [], lab=lab_(lo, hi, n, r)); T_ = f'It is {{b:{deg(n)}}}. It gets {{o:{k}}} degrees {d}. {{y:Find the new temperature.}}'
    return G(title='Find the new temperature', e=e, k=(n, k, up), t=T_, a=deg(r), A=c(r), F=f'It is {deg(r)} now', q=True, h=[f'Go to 0: from {c(n)} to 0 is [[{abs(n)}]]', f'What is left? {k} {M} {abs(n)} = [[{abs(r)}]]', f'Go past 0: it is now [[{deg(r)}]]'], T=[N1(lo, hi, jumps=[[n, 0, ('+' if up else M) + str(abs(n))], [0, r, ('+' if up else M) + str(abs(r))]]), N1(lo, hi, jumps=[[n, r, ('+' if up else M) + str(k)]])], f=(o(1), o(0)), Q=f'{n} {"+" if up else M} {k} = ?'.replace('-', M),
             y=f'{cap(d)} means the number goes {"up" if up else "down"}. / I stop at 0, then I go on.', v=CVN(n, f'Jump {k} {"right" if up else "left"}. Stop at 0 first.'), C=[('Go to 0', f'From {{b:{c(n)}}} to {{y:0}} is {{o:{abs(n)}}}.', line(lo, hi, 1, [(n, B5)], [(n, 0, str(abs(n)))], lab=lab_(lo, hi, n))), ('What is left?', f'{{o:{k}}} {M} {{o:{abs(n)}}} = {{o:{abs(r)}}}. We still go {{o:{abs(r)}}}.', L3(f'{k} {M} {abs(n)}', (f'= {abs(r)}', OR, 1))), ('Go past 0', f'{{y:{abs(r)}}} {"after" if up else "before"} 0 is {{y:{c(r)}}}. It is {deg(r)}. {{g:✓}}', o(0))], bad=f'{cap(d)} means go {"right (up)" if up else "left (down)"} on the line.' + (' Write the − sign.' if r < 0 else ''), si=f'“I go {abs(n)} to 0. Then I go {abs(r)} more. It is {c(r)} degrees.”'.replace(M, 'negative '))


class NCmp(G): pass
def ncmp(a, b):
    if a == b or min(a, b) >= 0 or max(a, b) > 0 > min(a, b) and abs(a) == abs(b): return None
    S = '<' if a < b else '>'; g = S.replace('<', '&lt;').replace('>', '&gt;'); lo, hi = scope(a, b); sm, bg = min(a, b), max(a, b); L = lambda q: line(lo, hi, 1, [(a, B5), (b, O5)], lab=lab_(lo, hi, a, b)) + tx(110, 34, f'{c(a)} {"○" if q else g} {c(b)}', 26)
    x = G(title='Compare 2 numbers', e=f'{c(a)} and {c(b)}', k=frozenset((a, b)), t=f'Write <, > or =. <br>{c(a)} ___ {c(b)}', S=f'{c(a)} and {c(b)}', a=f'{c(a)} {S} {c(b)}', q=False, h=[f'Put dots on a line: {c(a)} and {c(b)}', f'Look right: the dot on the right is [[{c(bg)}]]', f'Write the sign: {c(a)} [[{S}]] {c(b)}'], T=[N1(lo, hi, marks=[a, b]), N1(min(lo - 2, -10), max(hi + 2, 10), marks=[a, b])], f=(L(1), L(0)), Q=f'Compare {c(a)} and {c(b)}.', F=f'{c(a)} {S} {c(b)}', y='I use the number line. / The number on the right is greater.', v=(['Stand on the 2 numbers on a floor number line.', 'See who is more to the right.', 'That number is greater.'], ['Draw a number line with 0.', f'Put dots on {c(a)} and {c(b)}.', 'The dot on the right is greater.']),
             C=[('Put dots on a line', f'Put {{b:{c(a)}}} and {{o:{c(b)}}} on the line.', line(lo, hi, 1, [(a, B5), (b, O5)], lab=lab_(lo, hi, a, b))), ('Look right', f'{{y:{c(bg)}}} is more to the right. It is {{y:greater}}.', line(lo, hi, 1, [(bg, YE)], lab=lab_(lo, hi, a, b)) + arr(80, 34, 150, 34, RE)), ('Write the sign', f'The open side goes to {{y:{c(bg)}}}. {{g:✓}}', L(0))], bad=(f'{abs(sm)} is more than {abs(bg)}, but {c(sm)} is <b>less</b> than {c(bg)}.' if bg < 0 else 'A negative number is always <b>less</b> than 0.' if bg == 0 else 'A negative number is always <b>less</b> than a positive number.'), si='“' + cap(f'{c(sm)} is less than {c(bg)}.”'.replace(M, 'negative ')), V=lambda v: f'{c(a)} {v} {c(b)}')
    x.sy2 = (x.y, f'{c(a)} is [{"less" if S == "<" else "greater"}] than {c(b)}.'); return x
class NOrd(Ord):
    def __init__(s, L, up, T=False): Ord.__init__(s, L, up); s.T = T; s.d = deg if T else c; s.w = ('coldest' if up else 'warmest') if T else s.w; s.a = ', '.join(s.d(x) for x in s.R); s.e = ', '.join(s.d(x) for x in L); s.title = f'Order: {s.w} first'
    def ok(s): return Ord.ok(s) and min(s.L) < 0 and sum(x < 0 for x in s.L) > 1
    def sq(s): return f'Order from {"smallest to greatest" if s.up else "greatest to smallest"}: {", ".join(c(x) for x in s.L)}.'
    def sa(s): return ', '.join(c(x) for x in s.R)
    def tools(s): lo, hi = scope(*s.L); return [N1(lo, hi, marks=list(s.L)), N1(min(lo, -10), max(hi, 10), marks=list(s.L))]
    def how(s): return ['Put dots on a line: 1 dot for each', f'Read the dots: {s.w} is [[{s.d(s.R[0])}]]', f'Write them in order: [[{s.a}]]']
    def say(s): return 'I use a number line. / Numbers get greater to the right.'
    def cv(s): return (['Write each number on a card.', 'Put the cards on a floor number line.', f'Read the cards from the {"left" if s.up else "right"}.'], ['Draw a number line with 0.', 'Put a dot on each number.', f'Read the dots from the {"left" if s.up else "right"}.'])
    def ln(s, q=True): lo, hi = scope(*s.L); return line(lo, hi, 1, [(x, k) for x, k in zip(s.L, (B5, O5, G5, RE))], lab=lab_(lo, hi, *s.L), y=64)
    def figs(s): return s.ln(), s.ln() + tx(110, 124, s.a, fit(s.a, 206, 21))
    def cards(s): return [('Put dots on a line', 'Put a dot on each number.', s.ln()), ('Read the dots', f'{cap(s.w)} is on the {{y:{"left" if s.up else "right"}}}. Read to the {"right" if s.up else "left"}.', s.ln() + (arr(50, 24, 170, 24, RE) if s.up else arr(170, 24, 50, 24, RE))), ('Write them in order', f'Start with the {s.w}: {{y:{s.d(s.R[0])}}}. {{g:✓}}', lines((s.a, '#111', 1), z=24, y=78))], (f'{c(min(s.L))} is the <b>smallest</b>. It is the most to the left.' if not s.T else f'{c(min(s.L))} is the <b>coldest</b>. It is the most below 0.'), f'“{cap(s.w)} first. I read {"left to right" if s.up else "right to left"}.”'
G5 = '#4CAF50'


def dif(a, b, t=None):
    """the difference between a negative and a positive number; t = a story"""
    lo_, hi_ = min(a, b), max(a, b)
    if not lo_ < 0 <= hi_: return None
    p, q, r = -lo_, hi_, hi_ - lo_; lo, hi = scope(a, b); z = q == 0; e = f'{p} + {q}'; st = 1 if hi - lo < 24 else 10; J = lambda k: line(lo if st == 1 else lo // 10 * 10, hi if st == 1 else -(-hi // 10) * 10, st, [(lo_, B5), (hi_, O5)], [(lo_, 0, str(p)), (0, hi_, str(q))][:k], lab=lab_(lo, hi, lo_, hi_) if hi - lo < 24 else {0}) + ('' if hi - lo < 24 else tx(round(14 + 192 * (lo_ - lo // 10 * 10) / (-(-hi // 10) * 10 - lo // 10 * 10), 1), 107, c(lo_), 14, RE) + tx(round(14 + 192 * (hi_ - lo // 10 * 10) / (-(-hi // 10) * 10 - lo // 10 * 10), 1), 107, c(hi_), 14))
    if z: return None
    k = dict(title='Jump to 0, then add', e=e, k=(lo_, hi_, bool(t)), T=[nl(lo, hi, 1, jumps=[[lo_, 0, f'+{p}'], [0, hi_, f'+{q}']], **({'labels': 'ends'} if hi - lo > 20 else {})), bar('+', p, q), col('+', p, q) if r > 20 else jump('+', p, q)], f=(J(0), J(2)), Q=f'{p} + {q} = ?', y='The numbers are on 2 sides of 0. / I jump to 0, then I add.', v=([f'Stand on {c(lo_)} on a floor number line.', 'Walk to 0. Count the steps.', f'Walk to {hi_}. Add the steps.'], ['Draw a number line with 0.', f'Jump from {c(lo_)} to 0, then to {hi_}.', 'Add the 2 jumps.']),
             C=[('Jump to 0', f'From {{b:{c(lo_)}}} to {{y:0}} is {{o:{p}}}.', J(1)), ('Jump from 0', f'From {{y:0}} to {{b:{hi_}}} is {{o:{q}}}.', J(2)), ('Add the jumps', f'{{o:{p}}} + {{o:{q}}} = {{y:{r}}}. {{g:✓}}', L3(e, (f'= {r}', '#111', 1)))], bad=f'It is <b>not</b> {abs(q - p)}. The numbers are on 2 sides of 0, so add.', si=f'“It is {p} to 0 and {q} more. The difference is {r}.”')
    H = [f'Jump to 0: from {c(lo_)} to 0 is [[{p}]]', f'Jump from 0: from 0 to {hi_} is [[{q}]]', f'Add the jumps: {p} + {q} = [[{r}]]']
    if not t: e_ = f'the difference between {c(a)} and {c(b)}'; return G(**{**k, 'e': e_}, t=f'Find {e_}.', S=f'{c(a)} and {c(b)}', V=lambda v: f'{e_} is {v}', F=f'{e} = {r}', Z=f'{e} = {r}', a=str(r), q=False, h=H, w=(str(abs(q - p)) if q != p else '0', 'subtracted, but had to add'), sv=lambda v: f'Solve it yourself: {e} = [[{r}]]', fix='Jump to 0 first.')
    return G(**{**k, 'title': 'Solve a word problem'}, t=t[0].replace('{a}', '{b:' + (deg(a) if t[2] == 'degrees' else c(a)) + '}').replace('{b}', '{o:' + (deg(b) if t[2] == 'degrees' else c(b)) + '}') + ' {y:' + t[1] + '}', a=f'{r} {t[2]}', A=str(r), F=f'{e} = {r}', u=1, q=True, h=H[:2] + [f'Add the jumps: {p} + {q} = [[{r} {t[2]}]]'])
DS = [('It is {a} in the morning. It is {b} in the afternoon.', 'Find how many degrees warmer the afternoon is.', 'degrees'), ('City A is {a}. City B is {b}.', 'Find how many degrees warmer City B is.', 'degrees'), ('A freezer is {a}. A fridge is {b}.', 'Find the difference.', 'degrees'), ('A car is on floor {a}. A shop is on floor {b}.', 'Find how many floors up the shop is.', 'floors'), ('It is {a} on a mountain. It is {b} in the town.', 'Find how many degrees warmer the town is.', 'degrees'), ('An elevator goes from floor {a} to floor {b}.', 'How many floors does it go up?', 'floors'), ('It is {a} at night. It is {b} at noon.', 'How many degrees does it go up?', 'degrees')]


def lesson(slug):
    m = Mk(slug); r, R = m.r, m.R
    sq = lambda up, lo, hi: lambda: NSeq(R(lo, hi), up); no = lambda up, T, k, a=-9, b=9: lambda: NOrd(r.sample(range(a, b), k), up, T); nc = lambda a, b, c_, d: lambda: ncmp(R(a, b), R(c_, d)); tp = lambda up, h=8: lambda: temp(-R(1, h) if up else R(1, h), R(3, h + 6), up); s1 = lambda up, lo, hi, k=1: lambda: step1(R(lo, hi), up, k)
    if 'count-through' in slug: t = [m.three([sq(0, 0, 4), sq(0, 0, 4), sq(0, -4, 0), sq(0, -9, -3), sq(0, 0, 4), sq(0, -20, -9)], lambda s: s.t[0] == 2), m.three([sq(1, -5, 0), sq(1, -5, 0), sq(1, -8, -4), sq(1, -5, 0), sq(1, -12, -8), sq(1, -20, -11)]), m.three([tp(0), tp(1), tp(0), tp(1), tp(0, 10), tp(1, 10)], lambda s: 1)]; ex = [prob(m.pick(sq(0, -4, 0))), prob(m.pick(tp(0)))]
    elif 'understand' in slug: t = [m.three([s1(0, -6, 1), s1(1, -8, -1), s1(0, -9, 1), s1(1, -9, -1), s1(0, -3, 2, 4), s1(1, -9, -4, 3)], name='Find 1 more or 1 less'), m.three([no(1, True, 3), no(0, True, 3), no(1, True, 3), no(0, True, 3), no(1, True, 4), no(0, True, 4)], name='Order temperatures'), m.three([tp(0), tp(1), tp(0), tp(1), tp(0, 10), tp(1, 10)])]; ex = [prob(m.pick(s1(0, -9, -1))), prob(m.pick(tp(0)))]
    elif 'compare' in slug:
        L = [nc(-9, 0, -9, 0), nc(-9, 0, 1, 9), nc(-9, 0, -9, 0), nc(-9, 1, -9, 6), nc(-15, -4, -15, -4), nc(-20, -9, -20, -9)]; t = [m.three(L, lambda s: '○' and s.e.count(M) == 2), m.three([no(1, False, 3), no(1, False, 3), no(1, False, 4), no(1, False, 4), no(1, False, 4), no(1, False, 4, -20, 10)]), m.three([no(0, False, 3), no(0, False, 3), no(0, False, 4), no(0, True, 3), no(0, True, 4), no(0, False, 4, -20, 10)], name='Order: greatest or warmest first')]; ex = [prob(m.pick(L[0])), prob(m.pick(no(1, False, 4)))]
    else:
        d = lambda h, k: lambda: (lambda a, b: dif(a, b) if r.random() < .5 else dif(b, a))(-R(1, h), R(1, k)); it = iter(r.sample(range(7), 7) * 2)
        def ds(lo, hi):
            i = next(it); return lambda: dif(-R(1, 6) if DS[i][2] == 'floors' else -(18 if i == 2 else R(2, lo)), (R(2, 6) if i == 2 else R(3, hi)), DS[i])
        t = [m.three([d(6, 7), d(7, 9), d(9, 11), d(11, 13), d(31, 41), d(41, 71)]), m.rt([d(6, 7), d(7, 9), d(9, 11), d(11, 13), d(9, 11), d(21, 41)]), m.three([ds(8, 13) for _ in range(6)])]; ex = [prob(m.pick(d(8, 10))), prob(m.pick(ds(8, 13)))]
    return m.out(t, ex)


LIST = ['g4-understand-negative-numbers', 'g4-count-through-zero-in-1s', 'g4-compare-and-order-negative-numbers', 'g4-find-the-difference']
def lessons(): return {s: lesson(s) for s in LIST}
