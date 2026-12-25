"""Mastery Practice, Grade 1: count, read, write, split, compare and order numbers to 120. See ge_core.py."""
from ge_core import *
from ge_core import L as Les
from ge_ops import Bal

X = lambda t: str(t).replace('<', '&lt;').replace('>', '&gt;')
sg = lambda a, b: '<' if a < b else '>' if a > b else '='
WD = {'<': 'less than', '>': 'greater than', '=': 'the same as'}
nl0 = lambda lo, hi, step=1: dict(k='numberline', **{'from': lo}, to=hi, step=step, jumps=[])
arrow = lambda n: dict(k='arrowcards', n=n, split=[n // 10 * 10, n % 10])
pv = lambda n: dict(k='pvchart', cols=['T', 'O'], digits=str(n))
bnd = lambda n: dict(k='bundles', tens=n // 10, ones=n % 10)
tens = lambda n: s_(n, 'ten')
ones = lambda n: s_(n, 'one')
def TOx(t, n, y=22, lit=(), h=56):
    """a T O chart with the digits t and n"""
    o = ''
    for i, (c, v) in enumerate((('T', t), ('O', n))): x = 60 + 50 * i; o += rect(x, 50, y, 26, '#F4E58F' if not i else '#F7C9C9', c, '#111', 17) + rect(x, 50, y + 26, h, YE if i in lit else '#fff', v, BL if not i else OR, 34)
    return o
def two(a, b, sign='', y=24, h=56): 
    """two numbers in blocks, with the sign between them"""
    q = h / 10; k = lambda v: v // 10 * (q + 3) + (4 if v // 10 and v % 10 else 0) + -(-(v % 10) // 5) * (q + 2); g = 26 if a > 39 and b > 39 else 46; T_ = k(a) + k(b) + g
    if T_ > 212: return two(a, b, sign, y + 2, h - 3)
    return blocks(y, [(a // 10, a % 10, B5), (b // 10, b % 10, O5)], h=h, gap=g) + (hl(110 - T_ / 2 + k(a) + g / 2 - 11, y + h + 4, 22, 24) + tx(110 - T_ / 2 + k(a) + g / 2, y + h + 23, X(sign), 22) if sign else '')


# ------------------------------------------------------------------ counting on and back
class Seq(G):
    """5 numbers with the same jump k; hide = which places are not there"""
    q = 'm'
    def __init__(s, a, k, hide=(3, 4), n=5): s.v = [a + k * i for i in range(n)]; s.k, s.h = k, hide; s.i = hide[0]; s.a = ', '.join(str(s.v[i]) for i in hide); s.e = ''; s.d = abs(k); s.w = 'more' if k > 0 else 'less'; s.title = 'Find the missing number' if len(hide) == 1 else ('Count on' if k > 0 else 'Count back') + (f' by {s.d}s' if s.d < 4 else ''); s.r = s.v[s.i]
    def ok(s): return min(s.v) >= 0 and max(s.v) <= 120
    def key(s): return s.v[0], s.k, s.h
    def lv(s): return s.d * 0 + max(s.v)
    def st(s, q='___'): return ', '.join(q if i in s.h else str(x) for i, x in enumerate(s.v))
    def text(s): return f'Find the missing number: <br>{s.st()}' if len(s.h) == 1 else 'Write the next 2 numbers: <br>' + ', '.join(map(str, s.v[:s.i]))
    def show(s): return s.st('?')
    def sq(s): return f'{s.v[s.i - 1]} {"+" if s.k > 0 else M} {s.d} = ?'
    sa = property(lambda s: str(s.v[s.i]))
    def fin(s): return f'So the {"missing number is" if len(s.h) == 1 else "next 2 numbers are"} {s.a}'
    S = property(lambda s: '+' if s.k > 0 else M)
    def how(s):
        a = s.v[s.i - 1]; r = s.v[s.i]; z = [f'Find the jump: [[{s.d}]] {s.w}', f'Make the next jump: {a} {s.S} {s.d} = [[{r}]]']
        return z + ([f'Jump again: {r} {s.S} {s.d} = [[{s.v[s.i + 1]}]]'] if len(s.h) > 1 else [f'Check: {r} {s.S} {s.d} = [[{s.v[s.i + 1]}]]'] if s.i + 1 < len(s.v) else [])
    def say(s): return f'Each number is {s.d} {s.w}. / So I count {"on" if s.k > 0 else "back"} by {s.d}s.'
    def cv(s):
        r = {1: 'Use a number track.', 2: 'Put counters in groups of 2.', 3: 'Put cubes in towers of 3.', 5: 'Put counters in groups of 5.', 10: 'Use tens rods.'}[s.d]
        return ([r, f'Start at {s.v[0]}.', f'{"Put 1 more" if s.d == 1 and s.k > 0 else f"Add {s.d}" if s.k > 0 else f"Take away {s.d}"} each time. Say the number.'], ['Draw a number line.', f'Start at {s.v[0]}. Jump {"on" if s.k > 0 else "back"} {s.d} each time.', 'Write the number where you land.'])
    def tools(s):
        d = s.d; lo, hi = min(s.v), max(s.v); a, r = s.v[s.i - 1], s.v[s.i]; q = {1: 10, 2: 10, 3: 15, 5: 25, 10: 50}[d]; L_ = lo // q * q if d != 3 else lo // 3 * 3 // 15 * 15; H_ = -(-hi // q) * q; H_ = H_ if H_ > L_ else H_ + q; H_ = H_ if (H_ - L_) // d > 8 else H_ + q
        if d == 3: r_ = lo % 3; L_, H_ = max(0, lo - 3), hi + 3
        return [t for t in [nl0(L_, H_, d), b10(a, d, '+' if s.k > 0 else '-'), dict(HU) if max(s.v) <= 100 and len(s.h) == 1 and s.k > 0 else dict(k='numcards', **{'from': lo - 1}, to=hi + 1) if d == 1 and len(s.h) == 1 and lo else dict(k="countingstick", step=d, **{"from": min(s.v)}) if s.k > 0 else None] if t]
    def path(s, n, q=(), y=78, lit=()):
        """the numbers with their jumps: n jumps are drawn"""
        V = s.v; g = 186 / (len(V) - 1); o = ''; z = 17 if max(V) < 100 else 15
        for i, v in enumerate(V):
            x = 17 + g * i; o += (hl(x - 16, y - 17, 32, 24) if i in lit or i in q else '') + tx(round(x, 1), y, '?' if i in q else v, z)
            if 0 < i <= n: o += arc(round(x - g + 2, 1), round(x - 3, 1), y - 21, True, s.S + str(s.d), RE)
        return o
    def figs(s): return s.path(0, s.h), s.path(len(s.v) - 1, (), lit=s.h)
    def cards(s):
        V, i, d = s.v, s.i, s.d; a, r = V[i - 1], V[i]; j = 0 if i > 1 else i + 1; f = 'Count on' if s.k > 0 else 'Count back'
        c = [('Find the jump', f'{{b:{V[j]}}} to {{b:{V[j + 1]}}} is {{r:{d} {s.w}}}. Each jump is the same.', s.path(i - 1, s.h) if i > 1 else s.path(0, s.h)), ('Make the next jump', f'{{b:{a}}} {s.S} {{r:{d}}} = {{y:{r}}}.', s.path(i, s.h[1:], lit=(i,)))]
        c += [('Jump again', f'{r} {s.S} {{r:{d}}} = {{y:{V[i + 1]}}}. {{g:✓}}', s.path(i + 1, (), lit=s.h))] if len(s.h) > 1 else [('Check', f'{{y:{r}}} {s.S} {{r:{d}}} = {V[i + 1]}. It fits. {{g:✓}}', s.path(i + 1, (), lit=s.h))]
        w, why = s.wrong(); return c, f'{f} by {d}s each time. After {a} comes {r}, <b>not</b> {s.bad(i)}.', f'“{f} by {d}s: {", ".join(map(str, V))}.”'
    def bad(s, i):
        a = s.v[i - 1]; k = s.k
        if s.d == 1: return a + (11 if k > 0 else -10 if a >= 10 else -2) if (a % 10 == (9 if k > 0 else 0)) else a + 2 * k
        return a + (k - 1 if k > 0 else k + 1) if s.d < 4 else a + 2 * k if a + 2 * k >= 0 else a - 1
    def wrong(s):
        i = len(s.v) - 1; b = s.bad(i); r = s.v[i]
        if s.d == 1 and s.v[i - 1] % 10 not in (0, 9): return str(b), f'skipped {r}'
        return str(b), f'skipped the {r}s' if s.d == 1 and s.k > 0 else 'jumped back 10, not 1' if s.d == 1 else f'{"added" if s.k > 0 else "took away"} {s.d - 1}, not {s.d}' if s.d < 4 else f'skipped {r}'
class SeqR(Seq):
    """Is it right: the last number"""
    fix = 'Make the same jump each time.'
    def __init__(s, a, k): Seq.__init__(s, a, k, (3,), 4); s.a = str(s.v[3]); s.solve = f'{s.v[2]} {s.S} {s.d} = [[{s.a}]]'; s.eqn = f'{s.v[2]} {s.S} {s.d} = {s.a}'
    def key(s): return s.v[0], s.k
    def claim(s, who, v): return f'{who} counts {"" if s.k > 0 else "back "}by {s.d}s: {", ".join(map(str, s.v[:3]))}, {v}.'
    def fill(s, v): return f'{", ".join(map(str, s.v[:3]))}, {v}'
    def sq(s): return s.eqn.replace(f'= {s.a}', '= ?')
    def tools(s): return Seq.tools(s)[:2]
    def path(s, n, q=(), **k): return Seq.path(s, n, q, **k)


# ------------------------------------------------------------------ where a number is on the line
class Btw(G):
    title = 'Find the tens on each side'
    def __init__(s, n): s.n = n; s.lo = n // 10 * 10; s.hi = s.lo + 10; s.a = f'{s.lo} and {s.hi}'; s.e = ''
    def ok(s): return s.n % 10 and 10 < s.n < 100
    def key(s): return s.n
    def lv(s): return s.n
    def text(s): return f'Which 2 tens is {s.n} between?'
    def show(s): return f'{s.n} is between ? and ?'
    def fin(s): return f'{s.n} is between {s.a}'
    def how(s): return [f'Look at the tens: the ten before is [[{s.lo}]]', f'Find the next ten: [[{s.hi}]]', f'Put it on the line: between {s.lo} and [[{s.hi}]]']
    def say(s): return f'{s.n} is more than {s.lo}. / {s.n} is less than {s.hi}.'
    def cv(s): return ([f'Make {s.n} with base 10.', f'Take away the ones. Now you have {s.lo}.', f'Put 1 more ten. Now you have {s.hi}.'], ['Draw a line with 10 small spaces.', f'Write {s.lo} and {s.hi} at the ends.', f'Mark {s.n}.'])
    def tools(s): return [nl0(0, 100, 10), b10(s.lo, 10)]
    def sq(s): return f'{s.lo} + 10 = ?'
    sa = property(lambda s: str(s.hi) if type(s) is Btw else s.a)
    def line(s, m=True, ends=True, y=66, lit=()):
        X_ = lambda v: 24 + 17.2 * (v - s.lo); o = f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>'
        for i in range(11): t = i in (0, 10); o += f'<path d="M{X_(s.lo + i):.1f} {y - (9 if t else 7 if i == 5 else 5)}v{18 if t else 14 if i == 5 else 10}" stroke="#222" stroke-width="{2.4 if t else 1.5}"/>'
        for v in (s.lo, s.hi): o += (hl(X_(v) - 20, y + 12, 40, 25) if v in lit or not ends else '') + tx(X_(v), y + 32, v if ends else '?', 19)
        return o + (f'<circle cx="{X_(s.n):.1f}" cy="{y}" r="6" fill="{BL}"/>' + tx(round(X_(s.n), 1), y - 16, s.n, 20, BL) if m else '')
    def figs(s): return s.line(True, False), s.line(True, True, lit=(s.lo, s.hi))
    def cards(s):
        t = s.n // 10; return [('Look at the tens', f'{{b:{s.n}}} has {{y:{tens(t)}}}. So the ten before is {{y:{s.lo}}}.', TOx(t, s.n % 10, 16, (0,))), ('Find the next ten', f'1 more ten is {{y:{s.hi}}}.', tline((s.lo, s.hi), y=54, lo=max(0, s.lo - 10), hi=min(100, s.hi + 10) if s.lo else 30)), ('Put it on the line', f'{{b:{s.n}}} is between {{y:{s.lo}}} and {{y:{s.hi}}}. {{g:✓}}', s.line(lit=(s.lo, s.hi)))], f'{s.n} is <b>not</b> between {s.hi} and {s.hi + 10}. It has only {tens(t)}.' if s.hi < 100 else f'{s.n} is less than 100, so 100 is the ten after it.', f'“{s.n} is between {s.lo} and {s.hi}.”'
class Near(Btw):
    title = 'Find the closer ten'
    def __init__(s, n): Btw.__init__(s, n); u = n % 10; s.c = s.lo if u < 5 else s.hi; s.far = s.hi if u < 5 else s.lo; s.x, s.y = min(u, 10 - u), max(u, 10 - u); s.a = str(s.c)
    def ok(s): return s.n % 5 and 10 < s.n < 100
    def text(s): return f'Which ten is {s.n} closer to?'
    show = text; q = True
    def fin(s): return f'{s.n} is closer to {s.a}'
    def sq(s): return f'Round {s.n} to the nearest 10.'
    def how(s): return [f'Find the 2 tens: {s.lo} and [[{s.hi}]]', f'Count to each ten: [[{s.x}]] to {s.c}, {s.y} to {s.far}', f'Choose the closer ten: [[{s.c}]]']
    def say(s): return f'{s.n} is only {s.x} from {s.c}. / It is {s.y} from {s.far}.'
    def cv(s): return ([f'Make {s.n} with base 10.', f'Find how many you need to get to {s.hi}. Find how many you take away to get to {s.lo}.', 'Choose the smaller number.'], ['Draw a line with 10 small spaces.', f'Write {s.lo} and {s.hi} at the ends. Mark {s.n}.', 'Count the spaces to each end.'])
    def tools(s): return [nl0(s.lo, s.hi, 1), dict(k='rounding', n=s.n, to=10)]
    def gap(s, both=True):
        X_ = lambda v: 24 + 17.2 * (v - s.lo); o = s.line(False, lit=(s.c,) if both else ()) + f'<circle cx="{X_(s.n):.1f}" cy="66" r="6" fill="{BL}"/>' + tx(round(X_(s.n), 1), 24, s.n, 20, BL)
        if both: o += f'<path d="M{X_(s.lo)} 48H{X_(s.n) - 2:.1f}" stroke="{RE if s.c == s.lo else OR}" stroke-width="3.5"/><path d="M{X_(s.n) + 2:.1f} 48H{X_(s.hi)}" stroke="{RE if s.c == s.hi else OR}" stroke-width="3.5"/>' + tx(X_((s.lo + s.n) / 2) - (10 if s.n % 10 < 9 else 14), 41, s.n - s.lo, 17, RE if s.c == s.lo else OR) + tx(X_((s.hi + s.n) / 2) + (10 if s.n % 10 > 1 else 14), 41, s.hi - s.n, 17, RE if s.c == s.hi else OR)
        return o
    def figs(s): return s.gap(False), s.gap()
    def cards(s): return [('Find the 2 tens', f'{{b:{s.n}}} is between {s.lo} and {s.hi}.', s.line()), ('Count to each ten', f'{{r:{s.x}}} to {s.c}. {{o:{s.y}}} to {s.far}.', s.gap()), ('Choose the closer ten', f'{s.x} is less than {s.y}. So {{y:{s.c}}} is closer. {{g:✓}}', lines((f'{s.n} is closer', '#111'), (f'to {s.c}', '#111', 1), z=25, y=54, g=48))], 'Look at both tens. Then choose the closer one.', f'“{s.n} is {s.x} from {s.c}. So {s.c} is closer.”'
class Half(Btw):
    title = 'Find the number halfway'; q = True
    def __init__(s, a, b): s.lo, s.hi = a, b; s.n = (a + b) // 2; s.a = str(s.n); s.e = ''; s.d = (b - a) // 2
    def ok(s): return 0 <= s.lo and s.hi <= 100
    def key(s): return s.lo, s.hi
    def lv(s): return s.d
    def text(s): return f'Which number is halfway between {s.lo} and {s.hi}?'
    show = text
    def fin(s): return f'{s.n} is halfway between {s.lo} and {s.hi}'
    def how(s): return [f'Look at the ends: {s.lo} to {s.hi} is [[{2 * s.d}]]', f'Find the middle: half of {2 * s.d} is [[{s.d}]]', f'Name the number: {s.lo} + {s.d} = [[{s.n}]]']
    def say(s): return f'Halfway is in the middle. / It is {s.d} from {s.lo} and {s.d} from {s.hi}.'
    def cv(s): return ([f'Put a card with {s.lo} and a card with {s.hi} on the ends of a string.', 'Fold the string in half.', f'Put the card {s.n} on the fold.'], [f'Draw a line from {s.lo} to {s.hi}.', 'Mark the middle.', f'Count from {s.lo}: it is {s.n}.'])
    def tools(s): u = 1 if 2 * s.d <= 20 else 10; return [nl0(s.lo, s.hi, u), nl([s.lo, s.n, s.hi], s.lo, s.hi, u)][:1] + [b10(s.lo, s.d, '+') if s.lo else pw(s.hi, [s.d, '?'], s.d)]
    def sq(s): return f'{s.lo} + {s.d} = ?' if s.lo else s.text()
    def ln(s, m, y=66):
        o = f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>'
        for i in range(11): t = i in (0, 10); o += f'<path d="M{24 + 17.2 * i:.1f} {y - (9 if t else 7 if i == 5 else 5)}v{18 if t else 14 if i == 5 else 10}" stroke="#222" stroke-width="{2.4 if t else 1.5}"/>'
        o += tx(24, y + 32, s.lo, 19) + tx(196, y + 32, s.hi, 19)
        if m: o += hl(90, y + 12, 40, 25) + tx(110, y + 32, s.n if m > 1 else '?', 19) + arc(26, 107, y - 11, True, f'+{s.d}' if m > 1 else '', RE) + arc(112, 193, y - 11, True, f'+{s.d}' if m > 1 else '', OR)
        return o
    def figs(s): return s.ln(0), s.ln(2)
    def cards(s): return [('Look at the ends', f'The line goes from {{b:{s.lo}}} to {{b:{s.hi}}}. That is {2 * s.d}.', s.ln(0)), ('Find the middle', f'The middle makes 2 equal jumps. Half of {2 * s.d} is {{r:{s.d}}}.', s.ln(1)), ('Name the number', f'{s.lo} + {{r:{s.d}}} = {{y:{s.n}}}. {{g:✓}}', s.ln(2))], f'Halfway is <b>not</b> always 5 more. Look at both ends.', f'“{s.n} is {s.d} from {s.lo} and {s.d} from {s.hi}.”'


# ------------------------------------------------------------------ compare and order
class Cmp(G):
    """a ___ b; T = the tens are the same"""
    def __init__(s, a, b): s.A, s.B = a, b; s.g = sg(a, b); s.a = f'{a} {s.g} {b}'; s.e = ''; s.T = a // 10 == b // 10; s.title = 'The tens are the same' if s.T else 'Compare the tens'
    def ok(s): return 10 < s.A < 100 and 10 < s.B < 100
    def key(s): return min(s.A, s.B), max(s.A, s.B)
    def lv(s): return s.A + s.B
    def text(s): return f'{s.A} ___ {s.B}'
    def show(s): return f'{s.A} ? {s.B}'
    def sq(s): return s.text()
    def fin(s): return s.a
    def how(s):
        A, B, g = s.A, s.B, s.g; t, u = A // 10, B // 10
        if A == B: return [f'Compare the tens: {t} and {u} are [[the same]]', f'Compare the ones: {A % 10} and {B % 10} are [[the same]]', f'Write the sign: {A} [[=]] {B}']
        return [f'Compare the tens: {t} and {u} are [[the same]]', f'Compare the ones: {A % 10} [[{g}]] {B % 10}', f'Write the sign: {A} [[{g}]] {B}'] if s.T else [f'Make both numbers: {A} and {B}', f'Compare the tens: {t} [[{g}]] {u}', f'Write the sign: {A} [[{g}]] {B}']
    def say(s): t, u = s.A // 10, s.B // 10; return ('The tens and the ones are the same.' if s.A == s.B else f'The tens are the same. / {ones(s.A % 10)} is {WD[s.g].replace("less", "less")} {ones(s.B % 10)}.') if s.T else f'I look at the tens first. / {tens(t)} is {WD[s.g]} {tens(u)}.'
    def cv(s): return ([f'Make {s.A} and {s.B} with base 10.', 'Compare the tens rods first.', 'If the tens are the same, compare the ones.'], [f'Draw the tens and ones for {s.A}.', f'Draw the tens and ones for {s.B}.', 'Compare the tens, then the ones.'])
    def tools(s): lo, hi = sorted((s.A, s.B)); L_, H_ = lo // 10 * 10, -(-hi // 10) * 10; H_ = H_ if H_ > L_ else L_ + 10; return [dict(k='compare', a=s.A, b=s.B), nl0(L_, H_, 1 if H_ - L_ <= 30 else 10), bar(mode='compare', a=s.A, b=s.B)][::1 if s.A != s.B else 2]
    def figs(s): return two(s.A, s.B), two(s.A, s.B, s.g)
    def cards(s):
        A, B, g = s.A, s.B, s.g; t, u, m, k = A // 10, B // 10, A % 10, B % 10
        if s.T: c = [('Compare the tens', f'{{b:{A}}} and {{o:{B}}} have {{y:{tens(t)}}}. The tens are the same.', two(A, B)), ('Compare the ones', f'{{b:{ones(m)}}} is {WD[g]} {{o:{ones(k)}}}.', big(f'{m} {X(g)} {k}', 74, 40)), ('Write the sign', f'{{b:{A}}} {{y:{g}}} {{o:{B}}}. {{g:✓}}', two(A, B, g))]; return c, 'The open side of the sign goes to the greater number.', f'“The tens are the same. {A} is {WD[g]} {B}.”'
        c = [('Make both numbers', f'{{b:{A}}} has {tens(t)}. {{o:{B}}} has {tens(u)}.', two(A, B)), ('Compare the tens', f'{{b:{tens(t)}}} is {WD[g]} {{o:{tens(u)}}}.', big(f'{t}0 {X(g)} {u}0', 74, 40)), ('Write the sign', f'{{b:{A}}} {{y:{g}}} {{o:{B}}}. {{g:✓}}', two(A, B, g))]
        return c, 'Look at the tens first, not the ones.', f'“{tens(t)} is {WD[g]} {tens(u)}. So {A} is {WD[g]} {B}.”'
class CmpS(G):
    q = 'm'
    """two sums: the sign between them. L, R = (a, op, b) or a number"""
    def __init__(s, L_, R_):
        f = lambda t: (str(t), t) if isinstance(t, int) else (f'{t[0]} {"+" if t[1] == "+" else M} {t[2]}', t[0] + t[2] if t[1] == '+' else t[0] - t[2]); (s.l, s.x), (s.m, s.y) = f(L_), f(R_); s.L, s.R = L_, R_; s.g = sg(s.x, s.y); s.a = f'{s.l} {s.g} {s.m}'; s.e = ''
        s.same = isinstance(L_, tuple) and isinstance(R_, tuple) and L_[1] == R_[1] == '+' and len(set((L_[0], L_[2])) & set((R_[0], R_[2]))) == 1; s.title = 'One part is the same' if s.same else 'Find each side'
        if s.same: s.c = (set((L_[0], L_[2])) & set((R_[0], R_[2]))).pop(); s.p = L_[2] if L_[0] == s.c else L_[0]; s.q_ = R_[2] if R_[0] == s.c else R_[0]
    def ok(s): return s.x > 0 and s.y > 0 and s.x <= 40 and s.y <= 40
    def key(s): return tuple(sorted((s.l, s.m)))
    def lv(s): return s.x
    def text(s): return f'Write <, > or =. <br>{s.l} ___ {s.m}'
    def show(s): return f'{s.l} ? {s.m}'
    def sq(s): return f'{s.x} ___ {s.y}'
    def fin(s): return s.a
    def how(s):
        if s.same: return [f'Find the same part: [[{s.c}]]', f'Compare the other parts: {s.p} [[{s.g}]] {s.q_}', f'Write the sign: {s.l} [[{s.g}]] {s.m}']
        e = lambda t, w, v: f'{w} = [[{v}]]' if isinstance(t, tuple) else f'[[{v}]]'
        return ['Find the left side: ' + e(s.L, s.l, s.x), 'Find the right side: ' + e(s.R, s.m, s.y), f'Compare: {s.x} [[{s.g}]] {s.y}']
    def say(s): return f'Both sides have {s.c}. / So I compare {s.p} and {s.q_}.' if s.same else f'I find each side first. / Then I compare {s.x} and {s.y}.'
    def cv(s): return ([f'Make {s.l} with cubes.', f'Make {s.m} with cubes.', 'Put the towers side by side.'], [f'Draw a bar for {s.l}.', f'Draw a bar for {s.m} under it.', 'See which bar is longer.'])
    def tools(s): return [dict(k='compare', a=s.x, b=s.y), nl0(min(s.x, s.y) // 10 * 10, max(-(-max(s.x, s.y) // 10) * 10, min(s.x, s.y) // 10 * 10 + 10), 1), bar(mode='compare', a=s.x, b=s.y)][::1 if s.l.count('+') and s.m.count('+') else 2][:2]
    def bars(s, n=2):
        m = max(s.x, s.y); W_ = lambda v: 200 * v / m; o = ''
        for i, (t, v, w) in enumerate(((s.L, s.x, s.l), (s.R, s.y, s.m))):
            y = 14 + i * 54
            if isinstance(t, tuple) and t[1] == '+': a, b = t[0], t[2]; o += rect(10, W_(a), y, 36, LB, a if W_(a) > 16 else '', BL) + rect(10 + W_(a), W_(b), y, 36, LO, b if W_(b) > 11 else '', OR, min(19, W_(b) * .9))
            else: o += rect(10, W_(v), y, 36, LB if not i else LO, w, BL if not i else OR)
        return o
    def eq_(s, g='?', y=66): t = f'{s.l} {g} {s.m}'; z = min(26, 205 / len(t) / .54); return lines((X(t), '#111'), z=z, y=y)
    def figs(s): return s.bars(), s.bars() + lines((X(s.a), '#111', 1), z=22, y=130)
    def cards(s):
        if s.same: return [('Find the same part', f'Both sides have {{y:{s.c}}}.', s.bars()), ('Compare the other parts', f'{{b:{s.p}}} is {WD[s.g]} {{o:{s.q_}}}.', big(f'{s.p} {X(s.g)} {s.q_}', 76, 38)), ('Write the sign', f'{s.l} {{y:{s.g}}} {s.m}. {{g:✓}}', lines((X(s.a), '#111', 1), z=24, y=76))], 'You do not need to add. Look for the same part.', f'“Both sides have {s.c}. {s.p} is {WD[s.g]} {s.q_}.”'
        f = lambda t, v, n: f'{t} = {{y:{v}}}.' if '+' in t or M in t else f'This side is {{y:{v}}}.'
        return [('Find the left side', f(s.l, s.x, 0), lines((s.l, BL), (f'= {s.x}', '#111', 1), z=32, y=54, g=52) if isinstance(s.L, tuple) else big(s.l, 76, 40, BL)), ('Find the right side', f(s.m, s.y, 1), lines((s.m, OR), (f'= {s.y}', '#111', 1), z=32, y=54, g=52) if isinstance(s.R, tuple) else big(s.m, 76, 40, OR)), ('Compare', f'{s.x} is {WD[s.g]} {s.y}. Write {{y:{s.g}}}. {{g:✓}}', lines((X(f'{s.x} {s.g} {s.y}'), '#111'), (X(s.a), '#111', 1), z=28, y=52, g=54))], 'Find both sides first. Then compare the answers.', f'“{s.x} is {WD[s.g]} {s.y}. So I write {X(s.g)}.”'
class Ord(G):
    q = True
    """3 numbers in order; u = a unit; dn = from greatest to smallest"""
    def __init__(s, L_, dn=False, u='', w=('smallest', 'greatest')): s.L, s.dn, s.u = L_, dn, (' ' + u if u else ''); s.o = sorted(L_, reverse=dn); s.a = ', '.join(f'{v}{s.u}' for v in s.o); s.e = ''; s.w = w[::-1] if dn else w; s.title = f'From {s.w[0]} to {s.w[1]}'; s.th = 'lengths' if u else 'numbers'
    def ok(s): return len(set(s.L)) == 3 and list(s.L) != s.o and len(set(v // 10 for v in s.L)) in (2, 3)
    def key(s): return tuple(sorted(s.L))
    def lv(s): return -len(set(v // 10 for v in s.L))
    def text(s): return f'Put the {s.th} in order from {s.w[0]} to {s.w[1]}: <br>' + ', '.join(f'{v}{s.u}' for v in s.L)
    def show(s): return ', '.join(f'{v}{s.u}' for v in s.L)
    def sq(s): return f'Put the numbers in order from {"greatest to smallest" if s.dn else "smallest to greatest"}: ' + ', '.join(map(str, s.L))
    def fin(s): return f'The order is {s.a}'
    def how(s): return [f'Compare the tens: {s.L[0] // 10}, {s.L[1] // 10} and [[{s.L[2] // 10}]]', f'Find the {s.w[0]}: [[{s.o[0]}{s.u}]]', f'Put them in order: [[{s.a}]]']
    def say(s): t = [v // 10 for v in s.o]; return f'I look at the tens first. / {"The tens are the same for 2 numbers, so I look at the ones too." if len(set(t)) < 3 else f"{s.o[0]} has the {"most" if s.dn else "fewest"} tens."}'
    def cv(s): return ([f'Make {s.L[0]}, {s.L[1]} and {s.L[2]} with base 10.', 'Compare the tens, then the ones.', f'Put them in a line from {s.w[0]} to {s.w[1]}.'], ['Draw a number line.', f'Mark {s.L[0]}, {s.L[1]} and {s.L[2]}.', f'Read from {"right to left" if s.dn else "left to right"}.'])
    def tools(s): lo, hi = min(s.L) // 10 * 10, -(-max(s.L) // 10) * 10; return [nl0(lo, hi, 10 if hi - lo > 30 else 1), dict(HU)] if not s.dn else [nl0(lo, hi, 10 if hi - lo > 30 else 1), dict(k='compare', a=s.o[0], b=s.o[1])]
    def boxes(s, L_, y=40, lit=()): return ''.join(rect(8 + 70 * i, 64, y, 40, YE if i in lit else '#fff', f'{v}{s.u}' if v != '?' else v, '#111', 24 if not s.u else 17) for i, v in enumerate(L_))
    def line(s):
        lo, hi = min(s.L) // 10 * 10, -(-max(s.L) // 10) * 10; X_ = lambda v: 20 + 180 * (v - lo) / (hi - lo); o = '<path d="M8 72H212" stroke="#222" stroke-width="2.2"/>'
        for v in range(lo, hi + 1, 10): o += f'<path d="M{X_(v):.1f} 65v14" stroke="#222" stroke-width="2"/>' + tx(round(X_(v), 1), 99, v, 16 if (hi - lo) < 70 else 13 if hi - lo < 90 else 11.5)
        for i, v in enumerate(sorted(s.L)): p = [X_(z) for z in sorted(s.L)]; q = p[1]; xs = [min(p[0], q - 30), q, max(p[2], q + 30)]; sh = max(0, 16 - xs[0]) - max(0, xs[2] - 204); o += f'<circle cx="{p[i]:.1f}" cy="72" r="5.5" fill="{BL}"/><path d="M{xs[i] + sh:.1f} 40L{p[i]:.1f} 64" stroke="{BL}" stroke-width="1.6"/>' + tx(round(xs[i] + sh, 1), 34, v, 19, BL)
        return o
    def figs(s): return s.boxes(s.L), s.line() + tx(110, 128, s.a, 20 if not s.u else 17)
    def cards(s):
        t = 'right to left' if s.dn else 'left to right'; o = s.o
        return [('Compare the tens', f'{", ".join(str(v) for v in s.L[:2])} and {s.L[2]} have {s.L[0] // 10}, {s.L[1] // 10} and {tens(s.L[2] // 10)}.', s.boxes(s.L)), (f'Find the {s.w[0]}', f'{{y:{o[0]}}} is the {s.w[0]}. Then look at the other two.', s.boxes([f'{o[0]}', '?', '?'] if not s.u else [o[0], '?', '?'], lit=(0,))), ('Put them in order', f'On a number line, read from {t}. {{g:✓}}', s.line())], f'Read the question. It says from <b>{s.w[0]} to {s.w[1]}</b>.', f'“The order is {", ".join(map(str, o))}{s.u and " centimeters" if s.u == " cm" else s.u and " meters" if s.u == " m" else ""}.”'
WH = [('{0} has {a} cards. {1} has {b} cards.', 'Who has {m} cards?'), ('{0} reads {a} pages. {1} reads {b} pages.', 'Who reads {m} pages?'), ('{0} gets {a} points. {1} gets {b} points.', 'Who gets {m} points?'), ('{0} finds {a} shells. {1} finds {b} shells.', 'Who finds {m} shells?'), ('{0} has {a} beads. {1} has {b} beads.', 'Who has {m} beads?'), ('{0} jumps {a} times. {1} jumps {b} times.', 'Who jumps {m} times?'), ('{0} picks {a} dates. {1} picks {b} dates.', 'Who picks {m} dates?')]
class Who(G):
    """a story with 2 or 3 children: who has more, fewer, the most, the fewest"""
    q = True
    def __init__(s, N, L_, few, t):
        s.N, s.L, s.f = N, L_, few; k = len(L_); s.v = (min if few else max)(L_); s.a = N[L_.index(s.v)]; s.m = ('the fewest' if few else 'the most') if k == 3 else ('fewer' if few else 'more'); s.e = ''; S1, Q = t; s.title = 'Who has ' + s.m + '?'
        p = S1.split('. ')[0] + '.'; s.S = [p.replace('{0}', n).replace('{a}', '{v}') for n in N]; s.Q = Q.replace('{m}', s.m); s.u = re.search(r'(\w+)\?$', Q)[1]; s.vb = re.match(r'Who (\w+)', Q)[1]
    def ok(s): return len(set(s.L)) == len(s.L) and max(s.L) < 100
    def key(s): return tuple(s.L)
    def words(s, c): return ' '.join(p.replace('{v}', '{' + 'bor'[i] + ':' + str(v) + '}' if c else str(v)) for i, (p, v) in enumerate(zip(s.S, s.L))) + ' ' + ('{y:' + s.Q + '}' if c else s.Q)
    def text(s): return s.words(False)
    def show(s): return s.words(True)
    def sq(s): return f'{s.L[0]} ___ {s.L[1]}' if len(s.L) == 2 else 'Put the numbers in order from smallest to greatest: ' + ', '.join(map(str, s.L))
    sa = property(lambda s: s.a if len(s.L) == 2 else ', '.join(map(str, sorted(s.L))))
    def fin(s): return f'So {s.a} {s.vb} {s.m} {s.u}'
    def how(s):
        A = s.L; return ['Write each name.', 'Compare: ' + (f'{A[0]} [[{sg(*A)}]] {A[1]}' if len(A) == 2 else f'[[{", ".join(map(str, sorted(A)))}]]'), f'Write the name: [[{s.a}]]']
    def say(s): return f'{s.v} is the {("smaller" if s.f else "greater") if len(s.L) == 2 else ("smallest" if s.f else "greatest")} number. / So {s.a} {s.vb} {s.m}.'
    def cv(s): return (['Make each number with base 10.', 'Compare the tens, then the ones.', 'Say the name.'], ['Draw a number line.', 'Mark each number. Write the name next to it.', f'Find the number that is farthest to the {"left" if s.f else "right"}.'])
    def tools(s): lo, hi = min(s.L) // 10 * 10, -(-max(s.L) // 10) * 10; hi = max(hi, lo + 10); n_ = nl0(lo, hi, 1 if hi - lo <= 30 else 10); return [dict(k='compare', a=s.L[0], b=s.L[1]), bar(mode='compare', a=s.L[0], b=s.L[1])] if len(s.L) == 2 else [dict(HU), (lambda A: dict(k='compare', a=A[0], b=A[1]))(sorted(s.L)[:2] if s.f else sorted(s.L)[-2:])]
    def tab(s, lit=False, y=16):
        o = ''; h = 40 if len(s.L) == 2 else 33
        for i, (n, v) in enumerate(zip(s.N, s.L)): Y = y + i * (h + 6); o += rect(18, 104, Y, h, '#fff', n, '#111', 18) + rect(122, 80, Y, h, YE if lit and v == s.v else [LB, LO, '#FBD9D3'][i], v, [BL, OR, RE][i], 22)
        return o
    def figs(s): return s.tab(), s.tab(True)
    def cards(s):
        A = s.L; g = ("smaller" if s.f else "greater") if len(A) == 2 else ("smallest" if s.f else "greatest")
        return [('Write each name', 'Put each name with its number.', s.tab()), ('Compare', f'Tens first, then ones. The {g} number is {{y:{s.v}}}.', lines((X(f'{A[0]} {sg(*A)} {A[1]}') if len(A) == 2 else ', '.join(map(str, sorted(A))), '#111'), z=32, y=74)), ('Write the name', f'{s.v} goes with {{y:{s.a}}}. {{g:✓}}', s.tab(True))], f'The question asks <b>who</b>. Write the name, not the number.', f'“{s.v} is the {g} number. So {s.a} {s.vb} {s.m}.”'


# ------------------------------------------------------------------ tens and ones
class TO(G):
    """num: tens and ones to a number · to: a number to tens and ones · grp: groups of 10 in a number · st: a story"""
    def __init__(s, n, m, rev=False, t=None):
        s.n, s.m, s.rev, s.st = n, m, rev, t; s.t, s.u = divmod(n, 10); s.eqn = f'{n - s.u} + {s.u} = {n}'; s.e = ''; s.a = {'num': str(n), 'to': f'{tens(s.t)} and {ones(s.u)}', 'grp': f'{s.t} {"group" if s.t == 1 else "groups"} of 10 and {ones(s.u)}', 'st': f'{n} {t and t[1]}'}[m]
        s.title = {'num': 'Write the number', 'to': 'Say the tens and ones', 'grp': 'Make groups of 10', 'st': 'Count tens, then ones'}[m]; s.q = m in ('grp', 'st'); s.p = f'{ones(s.u)} and {tens(s.t)}' if rev else f'{tens(s.t)} and {ones(s.u)}'
    def ok(s): return s.t > 0 and s.u > 0
    def key(s): return s.n
    def lv(s): return s.n + 200 * s.rev
    def text(s): return {'num': f'Write the number: {s.p}.', 'to': f'Write {s.n} as tens and ones.', 'grp': f'Write {s.n} straws as groups of 10 and ones.', 'st': s.st and s.st[0].format(t=s.t, u=s.u)}[s.m]
    def show(s): return s.p if s.m == 'num' else {'to': f'{s.n} = ? tens and ? ones', 'grp': f'{s.n} straws', 'st': s.text()}[s.m]
    def fill(s, v): return f'{s.p} is {v}'
    def sq(s): return s.text() if s.m == 'num' else f'{s.t * 10} + {s.u} = ?' if s.m == 'st' else f'{s.t * 10} + {s.u} = ?' if s.m == 'grp' else f'{s.n} = {s.t * 10} + ?'
    sa = property(lambda s: str(s.n) if s.m == 'grp' else s.a)
    def fin(s): return {'num': s.fill(s.n), 'to': f'So {s.n} = {s.a}', 'grp': f'So {s.n} is {s.a}', 'st': f'So the answer is {s.a}'}[s.m]
    def how(s):
        t, u, n = s.t, s.u, s.n
        if s.m == 'num': return [f'Count the tens: {tens(t)} is [[{t * 10}]]', f'Count the ones: [[{u}]]', f'Write the number: {t * 10} + {u} = [[{n}]]']
        if s.m == 'st': return [f'Count the tens: {t} groups of 10 is [[{t * 10}]]', f'Count the ones: [[{u}]] more', f'Put them together: {t * 10} + {u} = [[{s.a}]]']
        return [f'Look at the places in {n}.', f'Read the tens: [[{t}]] {"ten" if t == 1 else "tens"}', f'Read the ones: [[{u}]] {"one" if u == 1 else "ones"}'] if s.m == 'to' else [f'Make groups of 10 from {n} straws.', f'Count the groups: [[{t}]] {"group" if t == 1 else "groups"} of 10', f'Count what is left: [[{u}]] {"one" if u == 1 else "ones"}']
    def say(s): return f'I count the tens first. / Then I count the ones.' if s.m in ('num', 'st') else f'The {s.t} means {tens(s.t)}. / The {s.u} means {ones(s.u)}.'
    def cv(s): w = 'straws' if s.m == 'grp' else 'base 10'; return ([f'Take {tens(s.t)} and {ones(s.u)} of {w}.' if s.m != 'grp' else f'Take {s.n} straws.', f'Count the tens: {", ".join(str(10 * i) for i in range(1, s.t + 1))}.' if s.m != 'grp' else 'Put a band on each group of 10.', f'Count on the ones to {s.n}.' if s.m != 'grp' else 'Count the groups. Count the straws that are left.'], [f'Draw {s.t} long lines for the tens.' if s.t > 1 else 'Draw 1 long line for the ten.', f'Draw {s.u} small dots for the ones.' if s.u > 1 else 'Draw 1 small dot for the one.', f'Write {s.n} in a T O chart.'])
    def tools(s): return [b10(s.t * 10, s.u, '+'), bnd(s.n), pw('?', [s.t * 10, s.u], s.n)] if s.m == 'st' else [b10(s.n), bnd(s.n), arrow(s.n)] if s.m in ('to', 'grp') else [pw('?', [s.t * 10, s.u], s.n), arrow(s.n), bnd(s.n)]
    def figs(s): b = lambda l: blocks(20, [(s.t, s.u, B5, 0, 0, l)], h=74); return (blocks(20, [(s.t, 0, B5), (0, s.u, O5)], h=74, lab=False), blocks(20, [(s.t, 0, B5), (0, s.u, O5)], h=74, lab=False) + hl(90, 100, 40, 28) + tx(110, 121, s.n, 23)) if s.m in ('num', 'st') else (TOx(s.t, s.u) if s.m == 'to' else blocks(20, [(s.t, s.u, B5)], h=74), blocks(20, [(s.t, 0, B5, 0, 0, tens(s.t)), (0, s.u, O5, 0, 0, ones(s.u))], h=74, gap=36))
    def cards(s):
        t, u, n = s.t, s.u, s.n; bl = lambda k: blocks(24, [(t, 0, B5, 0, 0, t * 10)] + ([(0, u, O5)] if k else []), h=70, gap=30)
        if s.m in ('num', 'st'):
            c = [('Count the tens', f'{{b:{tens(t)}}} is {{b:{t * 10}}}.' if s.m == 'num' else f'{{b:{t} groups of 10}} is {{b:{t * 10}}}.', bl(0)), ('Count the ones', f'{{o:{ones(u)}}} is {{o:{u}}}.' if s.m == 'num' else f'There are {{o:{u} more}}.', bl(1)), ('Write the number' if s.m == 'num' else 'Put them together', f'{{b:{t * 10}}} + {{o:{u}}} = {{y:{n}}}. {{g:✓}}' if s.m == 'num' else f'{{b:{t * 10}}} + {{o:{u}}} = {{y:{n}}}. The answer is {s.a}. {{g:✓}}', TOx(t, u))]
            return c, f'Tens go first. The number is <b>not</b> {u}{t}.' if s.m == 'num' and u != t else f'Each group has 10. Do not add {t} and {u}.', f'“{tens(t)} and {ones(u)} is {n}.”'
        if s.m == 'to': c = [('Look at the places', f'{{b:{t}}} is in the tens place. {{o:{u}}} is in the ones place.', TOx(t, u)), ('Read the tens', f'{{b:{t}}} means {{b:{tens(t)}}}. That is {t * 10}.', bl(0)), ('Read the ones', f'{{o:{u}}} means {{o:{ones(u)}}}. {{g:✓}}', bl(1))]
        else: c = [('Make groups of 10', f'Count 10 straws. Put a band on them. Do it again and again.', blocks(24, [(t, 0, B5), (0, u, O5)], h=70, gap=30, lab=False)), ('Count the groups', f'{n} makes {{b:{t} groups of 10}}.', bl(0)), ('Count what is left', f'{{o:{ones(u)}}} {"is" if u == 1 else "are"} left. {{g:✓}}', bl(1))]
        return c, f'The {t} is {tens(t)}. It is worth {t * 10}, <b>not</b> {t}.', f'“{n} is {tens(t)} and {ones(u)}.”'
    fix = 'Tens go first, then ones.'
    def wrong(s): return (f'{s.u}{s.t}', 'turned the digits around') if s.u != s.t else ('', '')
class TG(TO):
    """Is it right: groups of 10 and more"""
    def __init__(s, n): TO.__init__(s, n, 'num'); s.p = f'{s.t} groups of 10 and {s.u} more'
    def ok(s): return s.t > 1 and s.u > 0 and s.t != s.u
    def tools(s): return [bnd(s.n), pw('?', [s.t * 10, s.u], s.n), arrow(s.n)]
    def sq(s): return f'{s.t * 10} + {s.u} = ?'
    def wrong(s): return (str(s.t + s.u), 'counted each group as 1') if s.n % 3 else TO.wrong(s)
    fix = 'Count each group as 10.'


# ------------------------------------------------------------------ split a number
class Sp(G):
    """w = a + b. f: 0 w = a + _, 1 w = _ + b, 'ex' expanded form, 'jo' a + b ="""
    def __init__(s, w, a, f): s.w, s.A, s.B, s.f = w, a, w - a, f; s.e = f'{a} + {s.B}' if f == 'jo' else ''; s.r = {0: s.B, 1: a, 'jo': w}.get(f, 0); s.a = f'{a} + {s.B}' if f == 'ex' else str(s.r); s.blank = f in (0, 1); s.std = a == w // 10 * 10; s.title = {'ex': 'Write the expanded form', 'jo': 'Write the number'}.get(f) or ('Find the ones' if f == 0 else 'Find the tens') * s.std or ('Split in a new way' if f == 0 else 'Find the first part')
    def ok(s): return s.B > 0 and s.A > 0 and s.w % 10
    def key(s): return (s.w, s.f) if s.w < 20 else (s.w,) if s.std else (s.w, s.A)
    def lv(s): return s.w
    def fill(s, v): return {0: f'{s.w} = {s.A} + {v}', 1: f'{s.w} = {v} + {s.B}', 'ex': f'{s.w} = {v}', 'jo': f'{s.e} = {v}'}[s.f]
    def text(s): return f'Write {s.w} in expanded form.' if s.f == 'ex' else f'{s.e} =' if s.f == 'jo' else s.fill('___')
    def show(s): return str(s.w) if s.f == 'ex' else s.e if s.f == 'jo' else s.fill('?')
    def sq(s): return f'{s.w} = {s.A} + ?' if s.f in (0, 'ex') else s.fill('?')
    def fin(s): return s.fill(s.a)
    def how(s):
        w, A, B = s.w, s.A, s.B; t, u = divmod(w, 10)
        if s.f == 'jo': return [f'Look at the tens: {A} is [[{A // 10}]] {"ten" if A == 10 else "tens"}', f'Look at the ones: {B} is [[{B}]] {"one" if B == 1 else "ones"}', f'Write the number: [[{w}]]']
        if s.f == 'ex': return [f'Look at the places in {w}.', f'Write the value: {tens(t)} is [[{A}]]', f'Add the values: {w} = [[{s.a}]]']
        if s.std: return [f'Make the number: {w}', f'Split it: {A} and [[{B}]]' if s.f == 0 else f'Split it: [[{A}]] and {B}', f'Find the missing part: [[{s.a}]]']
        return [f'Make the number: {w}', f'Move {B if s.f else A} to one side.', f'Count what is left: [[{s.a}]]']
    def say(s): return f'{s.w} has {tens(s.w // 10)} and {ones(s.w % 10)}. / ' + (f'{s.A} and {s.B} make {s.w}.')
    def cv(s): return ([f'Make {s.w} with base 10.', f'Move {tens(s.A // 10)} to one side.', 'Count what is left.'], ['Draw a part-whole model.', f'Write {s.w} at the top.', f'Write {s.A} in one part and {s.B} in the other part.']) if s.f != 'jo' else ([f'Take {tens(s.A // 10)}.', f'Take {ones(s.B)}.', 'Say the number.'], ['Draw a T O chart.', f'Write {s.A // 10} in the tens and {s.B} in the ones.', 'Read the number.'])
    def tools(s):
        if s.f == 'jo': return [b10(s.A, s.B, '+'), arrow(s.w), pw('?', [s.A, s.B], s.w)]
        p = pw(s.w, [s.A, '?'] if s.f != 1 else ['?', s.B], s.r) if s.f != 'ex' else pw(s.w, [s.A, s.B], s.w)
        return ([b10(s.w), p, arrow(s.w)] if s.w > 20 else [dict(k='tenframe', count=s.w), p, dict(k='rekenrek', a=s.w)]) if s.std else [p, bar(mode='partwhole', whole=s.w, parts=[s.A, '?'] if s.f == 0 else ['?', s.B], answer=s.r), b10(s.w, s.A if s.f == 0 else s.B, '-')]
    def bl(s, l=True, h=70): return blocks(18, [(s.A // 10, 0, B5, 0, 0, s.A if l or s.f != 1 else '?'), (s.B // 10, s.B % 10, O5, 0, 0, s.B if l or s.f in (1, 'jo') else '?')], h=h, gap=28)
    def figs(s): return blocks(18, [(s.w // 10, s.w % 10, B5)], h=74) if s.f != 'jo' else blocks(18, [(s.A // 10, 0, B5), (0, s.B, O5)], h=70, gap=28), s.bl(h=62) + tx(110, 128, s.fin(), 17) if s.f != 'jo' else TOx(s.A // 10, s.B)
    def cards(s):
        w, A, B = s.w, s.A, s.B; t, u = divmod(w, 10); bd = bond(110, 34, w, A if s.f != 1 else '?', B if s.f != 0 else '?', '#111', BL, OR, 44, 22, 20); bd2 = bond(110, 34, w, A, B, '#111', BL, OR, 44, 22, 20)
        if s.f == 'jo': return [('Look at the tens', f'{{b:{A}}} is {{b:{tens(t)}}}.', blocks(24, [(t, 0, B5)], h=70)), ('Look at the ones', f'{{o:{B}}} is {{o:{ones(u)}}}.', blocks(24, [(t, 0, B5), (0, u, O5)], h=70, gap=30)), ('Write the number', f'{{b:{t}}} goes in the tens. {{o:{u}}} goes in the ones. {{g:✓}}', TOx(t, u))], f'{A} + {B} is <b>not</b> {A}{B}. The ones take the place of the 0.', f'“{tens(t)} and {ones(u)} is {w}.”'
        if s.f == 'ex': return [('Look at the places', f'{{b:{t}}} is in the tens. {{o:{u}}} is in the ones.', TOx(t, u)), ('Write the value', f'{{b:{tens(t)}}} is {{b:{A}}}. {{o:{ones(u)}}} is {{o:{B}}}.', s.bl()), ('Add the values', f'{w} = {{b:{A}}} + {{o:{B}}}. {{g:✓}}', lines((f'{w} =', '#111'), (s.a, '#111', 1), z=32, y=54, g=52))], f'{w} is <b>not</b> {t} + {u}. The {t} is worth {A}.', f'“{w} is {A} plus {B}.”'
        if s.std: return [('Make the number', f'Make {w}. It has {tens(t)} and {ones(u)}.', blocks(24, [(t, u, B5)], h=70)), ('Split it', f'{{b:{tens(t)}}} is {{b:{A}}}. {{o:{ones(u)}}} is {{o:{B}}}.', s.bl()), ('Find the missing part', f'We see {{o:{B}}}. So {{y:{A}}} is missing. {{g:✓}}' if s.f == 1 else f'We see {{b:{A}}}. So {{y:{B}}} is missing. {{g:✓}}', bd2)], f'The {t} in {w} is worth {A}, <b>not</b> {t}.', f'“{w} is {A} and {B}.”'
        x = A // 10; k, m = (A, B) if s.f == 0 else (B, A)
        return [('Make the number', f'Make {w}. It has {tens(t)} and {ones(u)}.', blocks(24, [(t, u, B5)], h=70)), (f'Move {k} to one side', (f'{{b:{A}}} is {tens(x)}.' if s.f == 0 else f'{{o:{B}}} is {tens(B // 10)} and {ones(u)}.') + ' Move them.', s.bl(False)), ('Count what is left', f'{{y:{m}}} is left. {w} = {A} + {B}. {{g:✓}}', bd2)], f'Count all that is left. The ones stay with the tens: {w} is <b>not</b> {A} + {u}.' if s.f == 0 else f'Count tens. {t} tens take away {tens(B // 10)} is {tens(x)}, so write {A}.', f'“{A} and {B} make {w}.”'
    fix = 'Count the tens and the ones.'
    def wrong(s):
        if s.f == 'ex': return f'{s.A // 10} + {s.B}', f'wrote {s.A // 10}, but it is {tens(s.A // 10)}'
        if s.f == 'jo': return f'{s.A}{s.B}', 'wrote the 0 too'
        return (str(s.w % 10), 'forgot the other tens') if s.f == 0 and not s.std else (str(s.r + 10), 'counted 1 ten too many') if not s.std else (str(s.A // 10), f'wrote {s.A // 10}, but it is {tens(s.A // 10)}') if s.f else ('', '')


# ------------------------------------------------------------------ number words
class WN(G):
    """f: 'w' write the words, 'n' write the number"""
    def __init__(s, n, f): s.n, s.f = n, f; s.t, s.u = divmod(n, 10); s.w = wd(n); s.a = s.w if f == 'w' else str(n); s.e = ''; s.title = 'Write the words' if f == 'w' else 'Write the number'
    def ok(s): return s.n > 10
    def key(s): return s.n, s.f
    def lv(s): return s.n
    def text(s): return f'Write {s.n} in words.' if s.f == 'w' else f'Write the number {s.w}.'
    def show(s): return str(s.n) if s.f == 'w' else s.w
    def fill(s, v): return f'{s.w} is {v}'
    def sq(s): return s.text()
    def fin(s): return f'So {s.n} is {s.w}'
    T1 = property(lambda s: s.n < 20 or not s.u)
    def how(s):
        t, u = s.t, s.u; T_ = TN[t]
        if s.f == 'w': return [f'Look at the tens: {tens(t)} is [[{T_}]]', f'Look at the ones: {ones(u)} is [[{ON[u]}]]' if u else 'Look at the ones: there are [[0]]', f'Write the word: [[{s.w}]]']
        return [f'Read the first word: {T_} is [[{t}]] tens', f'Read the next word: {ON[u]} is [[{u}]] {"one" if u == 1 else "ones"}' if u else 'Read the next word: no word means [[0]] ones', f'Write the digits: [[{s.n}]]']
    def say(s): return f'{s.n} has {tens(s.t)}' + (f' and {ones(s.u)}.' if s.u else ' and no ones.') + (f' / I say {TN[s.t]}' + (f' and then {ON[s.u]}.' if s.u else '.') if s.n > 19 else f' / I say {s.w}.')
    def cv(s): return ([f'Make {s.n} with base 10.', 'Say the tens. Then say the ones.', 'Find the word cards.'], ['Draw a T O chart.', f'Write {s.t} in the tens and {s.u} in the ones.', 'Write the word for each part.'])
    def tools(s): return [b10(s.n), arrow(s.n) if s.u else pv(s.n), pv(s.n) if s.u else bnd(s.n)][:3 if s.u else 2]
    def wl(s, y=54):
        return lines((s.w, '#111', 1), z=25, y=y) if s.T1 else lines((TN[s.t], BL), (f'{s.w}', '#111', 1), z=25, y=y, g=48)
    def figs(s): return TOx(s.t, s.u), TOx(s.t, s.u, 6, h=50) + lines((s.w if s.f == 'w' else f'{s.w}', '#111', 1), z=22, y=118)
    def cards(s):
        t, u, n = s.t, s.u, s.n; c1 = ('Look at the tens', f'{{b:{tens(t)}}} is {{b:{TN[t]}}}.', TOx(t, u, 16, (0,))); c2 = ('Look at the ones', f'{{o:{ones(u)}}} is {{o:{ON[u]}}}.', TOx(t, u, 16, (1,)))
        if s.f == 'w': return [c1, c2, ('Write the word', f'Put a small line between the 2 words: {{y:{s.w}}}. {{g:✓}}', lines((s.w, '#111', 1), z=26, y=76))], f'We say the tens first. {n} is <b>not</b> {wd(u * 10 + t)}.', f'“{n} is {s.w}.”'
        return [('Read the first word', f'{{b:{TN[t]}}} is {{b:{tens(t)}}}.', lines((TN[t], BL), (f'{t}0', BL), z=30, y=54, g=50)), ('Read the next word', f'{{o:{ON[u]}}} is {{o:{ones(u)}}}.', lines((ON[u], OR), (u, OR), z=30, y=54, g=50) if 0 else lines((ON[u], OR), (str(u), OR), z=30, y=54, g=50)), ('Write the digits', f'{{b:{t}}} in the tens. {{o:{u}}} in the ones. {{g:✓}}', TOx(t, u))], f'{s.w.capitalize()} is <b>not</b> {t}0{u}. Write 2 digits only.', f'“{s.w.capitalize()} is {tens(t)} and {ones(u)}.”'
    fix = 'Read the tens word first.'
    def wrong(s):
        if 12 < s.n < 20: return f'{s.u}0', f'mixed up {s.w} and {TN[s.u]}'
        if s.n > 20 and s.u and s.n % 4 == 1: return f'{s.t}0{s.u}', 'wrote the 0 too'
        return (f'{s.u}{s.t}', 'turned the digits around') if s.u and s.n > 20 and s.u != s.t else ('', '')


def f20(n): return frame(6, 46, [B5] * 10, 21) + ''.join(dot(126 + 19 * (i % 5), 57 + 21 * (i // 5), '', O5, 7.5) for i in range(n - 10))
class W20(WN):
    """the words from eleven to twenty: 10 and more"""
    def how(s): return [f'Think 10 and more: {s.n if s.f == "w" else s.w} is 10 and [[{s.n - 10}]]', f'Listen for teen: [[{"Yes" if 12 < s.n < 20 else "No"}]]', f'Write it: [[{s.a}]]']
    def work1(s): return f20(s.n)


# ------------------------------------------------------------------ odd and even
par = lambda v: 'odd' if v % 2 else 'even'
class Od(G):
    title = 'Is it odd or even?'; q = True; EV = '0, 2, 4, 6 or 8'; OD = '1, 3, 5, 7 or 9'
    def __init__(s, n): s.n = n; s.a = par(n); s.e = ''; s.verd = f'{n} is {s.a}.'; s.eqn = s.verd; s.solve = f'{n} is [[{s.a}]]'
    def ok(s): return s.n > 3
    def key(s): return s.n
    def lv(s): return s.n
    def text(s): return f'Is {s.n} odd or even?'
    show = text
    def sq(s): return s.text()
    def fill(s, v): return f'{s.n} is {v}'
    def claim(s, who, v): return f'{who} says {s.n} is {v}.'
    def fin(s): return f'{s.n} is {s.a}'
    def how(s): return [f'Look at the ones: [[{s.n % 10}]]', f'Make pairs: [[{s.n % 2}]] left over', f'Say odd or even: {s.n} is [[{s.a}]]']
    def work1(s): return TOx(s.n // 10 or '', s.n % 10, 16, (1,))
    def say(s): return f'{s.n} makes pairs with {"none" if s.a == "even" else "1"} left over. / So {s.n} is {s.a}.' if s.n < 20 else f'{s.n} ends in {s.n % 10}. / So {s.n} is {s.a}.'
    def cv(s): return ([f'Take {s.n} counters.' if s.n < 21 else f'Make {s.n} with base 10. Look at the ones.', 'Put them in pairs.', 'See if 1 is left over.'], [f'Draw {s.n % 10 if s.n > 20 else s.n} dots in 2 rows.' if s.n % 10 or s.n < 21 else 'Write the ones digit: 0.', 'Join the pairs.', 'If 1 is alone, the number is odd.'])
    def tools(s): t = dict(k='sorter', items=[s.n], groups=['odd', 'even'], sort='even'); return [t, b10(s.n), dict(HU)] if s.n > 10 else [dict(k='tenframe', count=s.n), t]
    def dots(s, v=None, y=30):
        v = s.n if v is None else v; c = -(-v // 2); g = min(26, 200 / c); x = 110 - g * (c - 1) / 2; o = ''
        for i in range(v): X_ = x + i // 2 * g; a = v % 2 and i == v - 1; o += (f'<rect x="{X_ - g * .45:.1f}" y="{y - 14}" width="{g * .9:.1f}" height="54" rx="7" fill="none" stroke="#555" stroke-width="1.5"/>' if i % 2 else '') + f'<circle cx="{X_:.1f}" cy="{y + i % 2 * 26}" r="{min(9, g * .36):.1f}" fill="{RE if a else B5}" stroke="#222" stroke-width="1.2"/>'
        return o
    def loose(s): m = min(s.n, 10); return ''.join(f'<circle cx="{20 + 180 / 9 * (i % 10) + (10 - (m if i < 10 else s.n - 10)) * 10:.1f}" cy="{40 + i // 10 * 30}" r="8" fill="{B5}" stroke="#222" stroke-width="1.2"/>' for i in range(s.n)) + tx(110, 112, f'{s.n} dots', 20)
    def figs(s): p = s.n if s.n < 21 else s.n % 10; return (TOx(s.n // 10, s.n % 10) if s.n > 20 else s.loose()), (s.dots(p) if p else TOx(s.n // 10, 0, 6, (1,), 44)) + tx(110, 112, f'{s.n} is {s.a}', 20)
    def cards(s):
        n, u = s.n, s.n % 10; return [('Look at the ones', f'{{b:{n}}} ends in {{y:{u}}}. The tens always make pairs.', TOx(n // 10, u, 16, (1,))), ('Make pairs', f'{u} dots make pairs with {{r:{"1 left over" if u % 2 else "none left over"}}}.', s.dots(u, 44)), ('Say odd or even', f'{{y:{"1 left over" if u % 2 else "None left over"}}} means {s.a}. {{g:✓}}', lines(('even: ' + '0 2 4 6 8', '#111', *([1] if s.a == 'even' else [])), ('odd: ' + '1 3 5 7 9', '#111', *([1] if s.a == 'odd' else [])), z=22, y=54, g=48))], f'Do not look at the {n // 10}. Only the ones digit tells you.', f'“{n} ends in {u}, so {n} is {s.a}.”'
    fix = 'Look at the ones.'
    def wrong(s): return ('even' if s.a == 'odd' else 'odd', 'looked at the tens digit') if s.n > 10 and s.n // 10 % 2 != s.n % 2 else ('', '')
class Evs(Od):
    """the even (or odd) numbers in a list"""
    q = 'm'
    def __init__(s, L_, w): s.L, s.w = L_, w; s.o = [v for v in L_ if par(v) == w]; s.a = ', '.join(map(str, s.o)); s.e = ''; s.title = 'Find odd and even numbers'
    def ok(s): return len(set(s.L)) == 4 and len(s.o) == 2 and s.L == sorted(s.L)
    def key(s): return tuple(s.L)
    def lv(s): return max(s.L)
    def text(s): return f'Find the {s.w} numbers: <br>' + ', '.join(map(str, s.L))
    show = text
    def fin(s): return f'The {s.w} numbers are {s.a}'
    def how(s): return [f'Look at the ones: {", ".join(str(v % 10) for v in s.L[:3])} and [[{s.L[3] % 10}]]', f'Use the list: {"0, 2, 4, 6, 8" if s.w == "even" else "1, 3, 5, 7, 9"}', f'Write the numbers: [[{s.a}]]']
    def work1(s): return s.cards()[0][0][2]
    def say(s): return f'{s.w.capitalize()} numbers end in {s.EV if s.w == "even" else s.OD}. / So I look at the ones digit only.'
    def cv(s): return (['Write each number on a card.', 'Look at the ones digit.', 'Make 2 piles: odd and even.'], ['Write the numbers.', 'Put a line under each ones digit.', f'Put a ring around the {s.w} numbers.'])
    def tools(s): return [dict(k='sorter', items=s.L, groups=['odd', 'even'], sort='even'), dict(HU)]
    def bx(s, m, y=40): return ''.join(rect(8 + 52 * i, 48, y, 42, YE if m and v in s.o else '#fff', v, '#111', 22) for i, v in enumerate(s.L))
    def figs(s): return s.bx(0), s.bx(1) + tx(110, 112, f'{s.w}: {s.a}', 20)
    def cards(s): return [('Look at the ones', 'Look at the last digit of each number.', s.bx(0) + ''.join(f'<path d="M{34 + 52 * i} 76h12" stroke="{RE}" stroke-width="3"/>' for i in range(4))), ('Use the list', f'{s.w.capitalize()} numbers end in {s.EV if s.w == "even" else s.OD}.', lines(('even: 0 2 4 6 8', '#111', *([1] if s.w == 'even' else [])), ('odd: 1 3 5 7 9', '#111', *([1] if s.w == 'odd' else [])), z=22, y=54, g=48)), ('Write the numbers', f'{{y:{s.o[0]}}} and {{y:{s.o[1]}}} are {s.w}. {{g:✓}}', s.bx(1))], f'Do not look at the first digit. {s.o[0]} is {s.w} because it ends in {s.o[0] % 10}.', f'“{s.o[0]} and {s.o[1]} are {s.w}.”'


# ------------------------------------------------------------------ the stories
TEN = [('A shop has {t} boxes of 10 pens and {u} more pens. How many pens in all?', 'pens'), ('Sara has {t} bags of 10 dates and {u} more dates. How many dates in all?', 'dates'), ('There are {t} rows of 10 chairs and {u} more chairs. How many chairs in all?', 'chairs'), ('Ali has {t} packs of 10 cards and {u} more cards. How many cards in all?', 'cards'), ('Noor makes {t} chains of 10 beads. {u} beads are left. How many beads in all?', 'beads'), ('There are {t} teams of 10 children and {u} more children. How many children in all?', 'children'), ('A farm has {t} trays of 10 eggs and {u} more eggs. How many eggs in all?', 'eggs')]
PART = [('A shop has {a} pens. {b} pens are in boxes.', 'How many pens are not in boxes?', 'pens'), ('Ali has {a} cards. {b} cards are in packs.', 'How many cards are not in packs?', 'cards'), ('There are {a} children. {b} children are on buses.', 'How many children are not on buses?', 'children'), ('Sara has {a} beads. {b} beads are blue.', 'How many beads are not blue?', 'beads'),
        ('A farm has {a} eggs. {b} eggs are in trays.', 'How many eggs are not in trays?', 'eggs'), ('Noor has {a} stickers. {b} stickers are in a book.', 'How many stickers are not in the book?', 'stickers'), ('A hall has {a} chairs. {b} chairs are in rows.', 'How many chairs are not in rows?', 'chairs')]
def who_(L, k, mk): N = L.r.sample([w for w in WHO if w != 'Omar'], k); return N


def lesson(slug):
    L = Les(slug); R = L.r.randrange; C = L.r.choice; t = slug[3:]; n2 = lambda a=11, b=100: R(a, b)
    seq = lambda k, lo, hi, h=(3, 4): lambda: (lambda k_: Seq(R(lo, hi) // (abs(k_) if abs(k_) in (5, 10, 2, 3) else 1) * (abs(k_) if abs(k_) in (5, 10, 2, 3) else 1), k_, h))(C(k))
    mis = lambda k, lo, hi: lambda: seq(k, lo, hi, (C([1, 2, 3]),))()
    sr = lambda k, lo, hi: lambda: (lambda k_: SeqR(R(lo, hi) // abs(k_) * abs(k_), k_))(C(k))
    mul = lambda E, lo=3, hi=8: lambda S_: Wc(C(E), R(lo, hi), S_)
    who = lambda k, few, lo=12, hi=99: lambda S_: Who(who_(L, k, 0), [R(lo, hi) for _ in range(k)], C(few), S_)
    cross = lambda s: any(x // 10 != y // 10 for x, y in zip(s.v, s.v[1:])) and s.v[2] % 10 == (9 if s.k > 0 else 0)
    def stories(cls, pool, name=None, **k): p = pool[:]; L.r.shuffle(p); return L.three([lambda S_=S_: cls(S_) for S_ in p], name=name, **k)
    if t == '10s-on-the-number-line-to-100':
        a, b = mis([10], 0, 61), mis([-10], 40, 101); ty = [L.three(a), L.three(b, name='Count back by 10s'), L.rt(lambda: C([sr([10], 0, 61), sr([-10], 50, 101)])(), lambda s: s.k > 0)]; ex = [prob(L.pick(a)), prob(L.pick(b))]
    elif t == '10s-and-1s-on-the-number-line-to-100':
        a, b = mis([1], 20, 96), seq([-1], 24, 100); g = lambda s: any(v % 10 == 0 for v in s.v[1:]); ty = [L.three(a, lambda s: s.v[0] % 10 < 5, f=lambda s: s.v[0] % 10 != 0), L.three(b, name='Count back by 1s', f=lambda s: s.v[3] % 10 in (0, 9) or s.v[4] % 10 == 9), L.rt(lambda: C([sr([1], 20, 97), sr([-1], 23, 99)])(), lambda s: s.k > 0, f=lambda s: s.v[2] % 10 == (9 if s.k > 0 else 0))]; ex = [prob(L.pick(a)), prob(L.pick(b, lambda s: s.v[3] % 10 == 9))]
    elif t == 'count-in-2s-5s-and-10s':
        a, b = [seq([k], *q) for k, q in zip((5, 2, 10, 5, 2, 10, 5), ((5, 30), (6, 20), (10, 50), (30, 70), (22, 40), (20, 61), (20, 80)))], [seq([-k], *q) for k, q in zip((5, 2, 10, 5, 2, 10, 5), ((25, 50), (12, 30), (50, 90), (40, 90), (30, 60), (60, 101), (55, 101)))]
        ty = [L.three(a, name='Count on'), L.three(b, name='Count back'), L.words(MUL, mul([2, 5, 10]), 'Count equal groups')]; ex = [prob(L.pick(seq([5, 2], 10, 40))), prob(L.pick(seq([-10], 50, 101)))]
    elif t == 'count-in-3s':
        a, b = seq([3], 0, 25), seq([-3], 15, 40); ty = [L.three(a), L.three(b), L.words(MUL, mul([3], 3, 10), 'Count equal groups of 3')]; ex = [prob(L.pick(a)), prob(L.pick(b))]
    elif t == 'count-on-to-120':
        a, b = seq([1], 95, 117), mis([1], 97, 117); ty = [L.three(a, lambda s: s.v[2] == 99, name='Count on to 120', f=lambda s: s.v[4] > 100), L.three(b), L.rt(lambda: SeqR(C([97, 107, 87, 67, 77, 112, 114, 101, 104, 115, 57]), 1), lambda s: s.v[2] == 109)]; ex = [prob(L.pick(a)), prob(L.pick(b))]
    elif t == 'estimate-numbers-on-a-number-line':
        a, b = (lambda: Btw(n2())), (lambda: Near(n2())); h = lambda: (lambda d, a_: Half(a_ * 10, a_ * 10 + d))(C([10, 10, 20, 20, 40, 100]), R(0, 10)); ty = [L.three(a, lambda s: 30 < s.n < 80), L.three(b, lambda s: s.n % 10 in (7, 8, 3)), L.three(h, lambda s: s.d == 10)]; ex = [prob(L.pick(a)), prob(L.pick(b))]
    elif t == 'compare-numbers':
        a = lambda: Cmp(n2(), n2()); b = lambda: (lambda x: Cmp(x * 10 + R(0, 10), x * 10 + R(0, 10)))(R(1, 10)); p = WH[:]; L.r.shuffle(p)
        fa = lambda s: not s.T and s.A % 10 and s.B % 10; ty = [L.three(a, lambda s: s.g == '>' and s.A % 10 < s.B % 10, f=fa), L.three([b] * 5 + [lambda: (lambda x: Cmp(x, x))(n2()), b], f=lambda s: True, name='The tens are the same', c=lambda s: s.g == '<' and s.A % 10 > 0), L.three([lambda S_=S_: who(2, [0, 0, 1])(S_) for S_ in p], lambda s: not s.f, name='Who has more?')]; ex = [prob(L.pick(a, fa)), prob(L.pick(b, lambda s: s.A != s.B))]
    elif t == 'compare-number-sentences':
        a = lambda: (lambda c, x, y, f, g: CmpS((x, '+', c) if f else (c, '+', x), (y, '+', c) if g or f else (c, '+', y)))(R(3, 23), R(1, 10), R(1, 10), R(0, 2), 0)
        b = lambda: C([lambda: CmpS((R(6, 16), '+', R(2, 9)), R(9, 21)), lambda: CmpS((R(11, 21), '-', R(2, 9)), R(5, 19)), lambda: CmpS(R(9, 21), (R(6, 16), '+', R(2, 9))), lambda: CmpS((R(6, 13), '+', R(2, 9)), (R(12, 21), '-', R(1, 6)))])(); nb = lambda s: abs(s.x - s.y) < 4
        c = lambda: Bal(R(6, 21), R(3, 10), R(5, 21), '+', '+'); fc = lambda s: abs(s.A - s.C) < 6 and s.r < 13 and s.t < 31
        ty = [L.three(a, lambda s: s.L[0] != s.c and s.c < 13, f=lambda s: s.same and s.p != s.q_ and min(s.p, s.q_) > 2), L.three(b, lambda s: isinstance(s.R, int) and s.g == '>', f=nb), L.three(c, f=fc, name='Make both sides the same')]; ex = [prob(L.pick(a, lambda s: s.same and s.p != s.q_)), prob(L.pick(b, nb))]
    elif t == 'order-objects-and-numbers':
        a = lambda dn: lambda: Ord([n2(), n2(), n2()], dn); p = WH[:]; L.r.shuffle(p); near = lambda s: len(set(v // 10 for v in s.L)) == 3
        ty = [L.three(a(False), near), L.three(a(True), near), L.three([lambda S_=S_: who(3, [0, 0, 1])(S_) for S_ in p], lambda s: not s.f, name='Who has the most?')]; ex = [prob(L.pick(a(False))), prob(L.pick(a(True)))]
    elif t == 'count-objects-to-100-by-making-10s':
        a = lambda: TO(n2(21), 'grp'); p = TEN[:]; L.r.shuffle(p); ty = [L.three(a, lambda s: 2 < s.t < 6), L.three([lambda S_=S_: TO(n2(21), 'st', t=S_) for S_ in p], lambda s: 2 < s.t < 7), L.rt(lambda: TG(n2(21)), lambda s: s.t < 7 and s.wrong()[1].startswith('counted'))]; ex = [prob(L.pick(a)), prob(L.pick(lambda: TO(n2(21), 'st', t=('There are {t} bags of 10 apples and {u} more apples. How many apples in all?', 'apples'))))]
    elif t == 'recognise-tens-and-ones':
        a = lambda: TO(n2(), 'num', C([0, 0, 0, 1])); b = lambda: TO(n2(21), 'to'); ty = [L.three(a, lambda s: not s.rev and s.t != s.u and 2 < s.t < 8), L.three(b, lambda s: s.t != s.u and 2 < s.t < 8, f=lambda s: s.u > 1), L.rt(lambda: TO(n2(), 'num'), lambda s: 2 < s.t < 8)]; ex = [prob(L.pick(a)), prob(L.pick(b, lambda s: s.u > 1))]
    elif t in ('partition-numbers-to-100', 'write-numbers-to-100-in-expanded-form'):
        z = lambda f: lambda: (lambda w: Sp(w, w // 10 * 10, f))(n2(21)); g = lambda s: 2 < s.A // 10 < 8 and s.A // 10 != s.B
        if t[0] == 'p': ty = [L.three(z(0), g, 'Find the ones'), L.three(z(1), g, 'Find the tens'), L.words(PART, lambda S_: (lambda w: Wd(w, w // 10 * 10, '-', S_) if w % 10 > 1 else None)(n2(21)), 'Solve a word problem')]; ex = [prob(L.pick(z(0))), prob(L.pick(z(1)))]
        else: ty = [L.three(z('ex'), g), L.three(z('jo'), g), L.rt(z('ex'), g)]; ex = [prob(L.pick(z('ex'))), prob(L.pick(z('jo')))]
    elif t == 'flexibly-partition-numbers-to-100':
        z = lambda f: lambda: (lambda w: Sp(w, R(1, w // 10) * 10, f))(n2(31)); g = lambda s: 3 < s.w // 10 < 8 and s.w // 10 - s.A // 10 > 1
        ty = [L.three(z(0), g), L.three(z(1), g), L.words(PART, lambda S_: (lambda w: Wd(w, R(1, w // 10) * 10, '-', S_) if w % 10 else None)(n2(31)))]; ex = [prob(L.pick(z(0))), prob(L.pick(z(1)))]
    elif t == 'numbers-to-20':
        z = lambda f: lambda: (lambda w: Sp(w, 10, f))(R(11, 20)); w = [lambda f=f: W20(R(11, 21), f) for f in 'wnwnnww']; ty = [L.three(z('jo'), lambda s: s.w > 12), L.three([z(0)] * 7, lambda s: s.w > 12, 'Find the ones'), L.type('Number words', None, None, None)]
        x = [L.pick(lambda: W20(R(13, 20), 'w'))] + [L.pick(k) for k in w[1:]]; W1 = x[0]; ty[2] = L.type('Number words to 20', chart('Number words to 20', str(W1.n), [('Think 10 and more', f'{W1.n} is {{b:10}} and {{o:{W1.u}}}.', svg(140, f20(W1.n))), ('Listen for teen', 'Most of these words end in {y:teen}. Teen means 1 ten.', svg(140, lines(('thirteen, fourteen', '#111'), ('fifteen, sixteen', '#111'), ('seventeen, eighteen', '#111'), ('nineteen', '#111'), z=18, y=32, g=30))), ('Write it', f'{W1.n} is {{y:{W1.w}}}. {{g:✓}}', svg(140, lines((str(W1.n), BL), (W1.w, '#111', 1), z=30, y=54, g=50)))], 'Eleven and twelve do not end in teen. Learn these 2 words.', f'“{W1.n} is {W1.w}.”'), [prob(x[1], 1, True), prob(x[2])], [prob(v) for v in x[3:]]); ex = [prob(L.pick(z('jo'))), prob(L.pick(lambda: W20(R(11, 20), 'w')))]
    elif t == 'write-numbers-to-100-in-words':
        a, b = (lambda: WN(n2(20), 'w')), (lambda: WN(n2(20), 'n')); g = lambda s: s.n > 30 and s.u > 1 and s.u != s.t; ty = [L.three([a, a, a, lambda: WN(R(2, 10) * 10, 'w'), a, a, a], g), L.three(b, g, f=lambda s: s.u), L.rt(lambda: WN(n2(13), 'n'), lambda s: s.n > 30)]; ex = [prob(L.pick(a)), prob(L.pick(b))]
    elif t == 'odd-and-even-numbers':
        a = [lambda lo=lo, hi=hi: Od(R(lo, hi)) for lo, hi in ((23, 60), (5, 10), (5, 10), (11, 20), (21, 60), (41, 80), (60, 100))]; b = lambda w: lambda: Evs(sorted(R(11, 60) for _ in range(4)), w)
        ty = [L.three(a, lambda s: s.wrong()[0]), L.three([b(w) for w in ('even', 'even', 'odd', 'even', 'odd', 'even', 'odd')], lambda s: s.o[0] // 10 % 2, f=lambda s: s.L[-1] < 60, name='Find the even numbers and the odd numbers'), L.rt(lambda: Od(R(11, 100)))]; ex = [prob(L.pick(lambda: Od(R(21, 100)))), prob(L.pick(b('even')))]
    return L.done(ty, ex)

LIST = ['10s-and-1s-on-the-number-line-to-100', '10s-on-the-number-line-to-100', 'compare-number-sentences', 'compare-numbers', 'count-in-2s-5s-and-10s', 'count-in-3s', 'count-objects-to-100-by-making-10s', 'count-on-to-120', 'estimate-numbers-on-a-number-line', 'flexibly-partition-numbers-to-100', 'numbers-to-20', 'odd-and-even-numbers',
        'order-objects-and-numbers', 'partition-numbers-to-100', 'recognise-tens-and-ones', 'write-numbers-to-100-in-expanded-form', 'write-numbers-to-100-in-words']
def lessons(): return {'g1-' + t: lesson('g1-' + t) for t in LIST}
